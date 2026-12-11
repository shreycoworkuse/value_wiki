import csv
import json
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from needle.classify import classify  # noqa: E402
from needle.evaluate import calibrate  # noqa: E402
from needle.macro import MacroReading, regime, trend_state  # noqa: E402
from needle.metrics import compute, piotroski  # noqa: E402
from needle.models import AnnualFinancials, PriceBar  # noqa: E402
from needle.providers.base import build_snapshot, load_price_csv  # noqa: E402
from needle.providers.jsonfile import JsonProvider  # noqa: E402
from needle.providers.sec import parse_company_facts  # noqa: E402
from needle.sector import SectorInputs  # noqa: E402

FIX = ROOT / "tests" / "fixtures"
COMPANIES = FIX / "companies"
AS_OF = date(2023, 6, 30)


@pytest.fixture(scope="session", autouse=True)
def fixtures():
    subprocess.run([sys.executable, str(FIX / "make_fixtures.py")], check=True, capture_output=True)


def snap(ticker, as_of=AS_OF):
    p = JsonProvider(str(COMPANIES))
    return build_snapshot(p.load(ticker), as_of)


def green():
    return MacroReading(trend_on=True, trend_deviation=0.05, hy_oas=3.5, hy_oas_rise_bp=20, ten_year=4.0)


# ------------------------------------------------------------- point in time
def test_snapshot_excludes_unfiled_annuals_and_future_prices():
    s = snap("NEEDLECO", date(2023, 3, 1))          # FY2022 filed 2023-03-10: not yet public
    assert s.annuals[-1].fiscal_end == date(2021, 12, 31)
    assert all(p.day <= date(2023, 3, 1) for p in s.prices)
    assert all(p.day > date(2023, 3, 1) for p in s.forward_prices)
    s2 = snap("NEEDLECO", date(2023, 3, 10))
    assert s2.annuals[-1].fiscal_end == date(2022, 12, 31)


def test_restatement_used_only_after_it_was_filed():
    from needle.providers.base import RawCompany
    fy = date(2021, 12, 31)
    orig = AnnualFinancials(fiscal_end=fy, available=date(2022, 3, 1), revenue=100.0, cash=5.0)
    restated = AnnualFinancials(fiscal_end=fy, available=date(2023, 3, 1), revenue=80.0)  # comparative without cash
    raw = RawCompany(ticker="X", name="X", annual_versions=[orig, restated])
    a = build_snapshot(raw, date(2022, 6, 1)).annuals[-1]
    b = build_snapshot(raw, date(2023, 6, 1)).annuals[-1]
    assert a.revenue == 100.0
    assert b.revenue == 80.0 and b.cash == 5.0     # later filing overrides, missing field kept


def test_sec_parser_point_in_time_and_tag_switch():
    def fact(val, end, filed, start=None, form="10-K"):
        d = {"val": val, "end": end, "filed": filed, "form": form, "fy": int(end[:4]), "fp": "FY"}
        if start:
            d["start"] = start
        return d
    facts = {"facts": {
        "us-gaap": {
            "Revenues": {"units": {"USD": [fact(100, "2017-12-31", "2018-02-20", "2017-01-01")]}},
            "RevenueFromContractWithCustomerExcludingAssessedTax": {"units": {"USD": [
                fact(120, "2018-12-31", "2019-02-20", "2018-01-01"),
                fact(101, "2017-12-31", "2019-02-20", "2017-01-01"),   # comparative restated
                fact(30, "2018-03-31", "2018-05-01", "2018-01-01", form="10-Q")]}},  # quarterly: ignored
            "NetIncomeLoss": {"units": {"USD": [fact(10, "2017-12-31", "2018-02-20", "2017-01-01"),
                                                fact(12, "2018-12-31", "2019-02-20", "2018-01-01")]}},
            "Assets": {"units": {"USD": [fact(500, "2017-12-31", "2018-02-20"), fact(550, "2018-12-31", "2019-02-20")]}},
        },
        "dei": {"EntityCommonStockSharesOutstanding": {"units": {"shares": [
            {"val": 1000, "end": "2018-02-01", "filed": "2018-02-20", "form": "10-K"}]}}},
    }}
    versions = parse_company_facts(facts)
    from needle.providers.base import RawCompany
    raw = RawCompany(ticker="T", name="T", annual_versions=versions)
    s1 = build_snapshot(raw, date(2018, 6, 30))
    assert [a.fiscal_end for a in s1.annuals] == [date(2017, 12, 31)]
    assert s1.annuals[0].revenue == 100 and s1.annuals[0].shares == 1000
    s2 = build_snapshot(raw, date(2019, 6, 30))
    assert s2.annuals[-1].revenue == 120          # new tag picked up after the switch
    assert s2.annuals[0].revenue == 101           # comparative restatement visible only after 2019 filing


# ------------------------------------------------------------- metrics
def test_piotroski_counts_nine_signals():
    prev = AnnualFinancials(date(2021, 12, 31), date(2022, 3, 1), revenue=100, gross_profit=30, net_income=5, cfo=6,
                            total_assets=100, current_assets=50, current_liabilities=30, long_term_debt=20, shares=10)
    cur = AnnualFinancials(date(2022, 12, 31), date(2023, 3, 1), revenue=120, gross_profit=40, net_income=8, cfo=10,
                           total_assets=105, current_assets=60, current_liabilities=30, long_term_debt=15, shares=10)
    score, comps, n = piotroski(cur, prev)
    assert n == 9 and score == 9


def test_metrics_needleco():
    m = compute(snap("NEEDLECO"))
    assert m["fscore"] >= 7
    assert m["fcf_yield"] > 0.08
    assert m["net_cash"] is True
    assert m["asset_growth"] < m["ebitda_growth"]


# ------------------------------------------------------------- classification
@pytest.mark.parametrize("ticker,label", [
    ("NEEDLECO", "NEEDLE_FULL"),
    ("LOTTOCO", "AVOID_LOTTERY"),
    ("DEBTCO", "AVOID_PERMANENT_LOSS"),
    ("9999.T", "DEEP_VALUE"),
    ("PLEDGE.NS", "AVOID_INTEGRITY"),
])
def test_fixture_labels(ticker, label):
    assert classify(snap(ticker), green()).label == label


def test_red_regime_blocks_new_needles():
    red = MacroReading(trend_on=False, trend_deviation=-0.08, hy_oas=5.5, hy_oas_rise_bp=220, ten_year=4.0)
    c = classify(snap("NEEDLECO"), red)
    assert c.regime.name == "RED"
    assert c.label == "QUALIFIES_REGIME_BLOCKED"


def test_overheated_industry_avoided_unless_exceptional():
    hot = SectorInputs(runup_2y_override=1.6, momentum_override=0.4, issuance_wave=True, young_firm_gains=True)
    c = classify(snap("9999.T"), green(), hot)
    assert c.label == "AVOID_OVERHEATED"
    from needle.config import Thresholds
    c2 = classify(snap("NEEDLECO"), green(), hot, cfg=Thresholds(overheated_override_score=70))
    assert c2.sector.overheated
    assert c2.label in ("NEEDLE_FULL", "NEEDLE_STARTER")
    assert c2.position_size.startswith("<=2%")


def test_sector_tailwind_adds_points():
    base = classify(snap("NEEDLECO"), green()).score
    wind = SectorInputs(momentum_override=0.10, capex_trend="falling", issuance_wave=False, policy="implementation")
    assert classify(snap("NEEDLECO"), green(), wind).score == pytest.approx(base + 8)


def test_missing_data_is_never_assumed():
    s = snap("NEEDLECO")
    s.annuals = s.annuals[-1:]       # one year only: no F-score, no growth
    s.prices = []
    c = classify(s, green())
    assert c.label == "INSUFFICIENT_DATA"


# ------------------------------------------------------------- macro
def test_regime_rules():
    assert regime(green()).name == "GREEN"
    amber = green()
    amber.fed_hiking, amber.cape = True, 38
    assert regime(amber).name == "AMBER"
    blood = MacroReading(trend_on=False, hy_oas=7.2, hy_oas_rise_bp=400)
    assert regime(blood).name == "BLOOD"
    trend_only = MacroReading(trend_on=False, trend_deviation=-0.1, hy_oas=3.5, hy_oas_rise_bp=30)
    assert regime(trend_only).name == "AMBER"       # trend off without credit is never RED
    unknown = MacroReading()
    assert regime(unknown).name == "AMBER"          # never assume GREEN
    india = MacroReading(trend_on=True, trend_deviation=0.05, oil_stress_local=True)
    assert regime(india, "IN").amber_points == 2    # oil counts double for India


def test_trend_state_band():
    prices = load_price_csv((FIX / "smallcap_index_crash.csv").read_text())
    on_before, _ = trend_state(prices, date(2021, 12, 31))
    off_after, dev = trend_state(prices, date(2022, 11, 30))
    assert on_before is True
    assert off_after is False and dev < -0.02


# ------------------------------------------------------------- evaluation and CLI
def test_calibrate():
    rows = [{"label": "A", "return_1y": 0.5, "max_drawdown": -0.1, "complete": True},
            {"label": "A", "return_1y": -0.3, "max_drawdown": -0.4, "complete": True},
            {"label": "A", "return_1y": 0.1, "max_drawdown": -0.2, "complete": False}]
    s = calibrate(rows)["A"]
    assert s["n"] == 2 and s["pct_above_30"] == 0.5 and s["pct_below_minus_20"] == 0.5


def test_cli_scan_and_calibrate(tmp_path):
    out = tmp_path / "scan.csv"
    cmd = [sys.executable, "-m", "needle", "scan", "NEEDLECO", "LOTTOCO", "9999.T", "--from", "2021-06-30",
           "--to", "2023-06-30", "--provider", "json", "--data", str(COMPANIES), "--no-fred",
           "--trend-symbol", f"csv:{FIX / 'smallcap_index_up.csv'}", "--out", str(out)]
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    rows = list(csv.DictReader(out.open()))
    assert len(rows) == 27
    r2 = subprocess.run([sys.executable, "-m", "needle", "calibrate", str(out)], cwd=ROOT, capture_output=True, text=True)
    assert r2.returncode == 0 and "class" in r2.stdout


def test_cli_json_output():
    r = subprocess.run([sys.executable, "-m", "needle", "classify", "Needle Test", "--as-of", "2023-06-30",
                        "--provider", "json", "--data", str(COMPANIES), "--no-fred", "--json"],
                       cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    d = json.loads(r.stdout)
    assert d["ticker"] == "NEEDLECO" and d["regime"]["name"] == "AMBER"   # trend unknown -> AMBER


def test_yfinance_provider_parsing_with_fake_module(monkeypatch):
    """yfinance can't be reached from CI; check the row mapping with a stub."""
    import types
    import pandas as pd
    cols = [pd.Timestamp("2023-03-31"), pd.Timestamp("2022-03-31")]
    inc = pd.DataFrame({cols[0]: [500.0, 150.0, 60.0, 40.0, -5.0], cols[1]: [450.0, 130.0, 50.0, 30.0, -6.0]},
                       index=["Total Revenue", "Gross Profit", "Operating Income", "Net Income", "Interest Expense"])
    bal = pd.DataFrame({cols[0]: [800.0, 400.0, 300.0, 150.0, 500.0, 10e6], cols[1]: [780.0, 380.0, 310.0, 140.0, 470.0, 10e6]},
                       index=["Total Assets", "Current Assets", "Total Liabilities Net Minority Interest",
                              "Current Liabilities", "Stockholders Equity", "Ordinary Shares Number"])
    cf = pd.DataFrame({cols[0]: [70.0, -20.0], cols[1]: [55.0, -25.0]}, index=["Operating Cash Flow", "Capital Expenditure"])
    hist = pd.DataFrame({"Close": [100.0, 101.0], "Volume": [1000, 1200]},
                        index=pd.to_datetime(["2023-06-29", "2023-06-30"]))

    class FakeTicker:
        def __init__(self, sym):
            self.sym = sym
            self.income_stmt, self.balance_sheet, self.cashflow = inc, bal, cf
            self.info = {"longName": "Fake India Ltd", "financialCurrency": "INR", "industry": "Chemicals",
                         "numberOfAnalystOpinions": 3}

        def history(self, **kw):
            if self.sym.endswith("=X"):
                return pd.DataFrame({"Close": [0.012]}, index=pd.to_datetime(["2023-06-30"]))
            return hist

    fake = types.ModuleType("yfinance")
    fake.Ticker = FakeTicker
    monkeypatch.setitem(sys.modules, "yfinance", fake)
    from needle.providers.yf import YFinanceProvider
    raw = YFinanceProvider().load("FAKE.NS")
    assert raw.country == "IN" and raw.currency == "INR" and not raw.pit_fundamentals
    s = build_snapshot(raw, date(2023, 6, 30))
    a = s.annuals[-1]
    assert a.fiscal_end == date(2023, 3, 31) and a.capex == 20.0 and a.interest_expense == 5.0
    assert s.usd_per_unit == 0.012
    assert any("not filing-dated" in n for n in s.notes)
    # yfinance 'info' describes today, so a historical as-of date must not see it
    old = build_snapshot(raw, date(2023, 6, 30) - timedelta(days=3 * 365))
    assert old.qualitative.analyst_count is None
    assert any("describes today" in n for n in old.notes)


def test_impairment_added_back_for_valuation_not_fscore():
    s = snap("NEEDLECO")
    s.annuals[-1].impairment = 40e6
    s.annuals[-1].net_income = s.annuals[-1].net_income - 40e6   # GAAP loss from a write-down
    m = compute(s)
    assert m["net_income_gaap"] < 0 < m["net_income"]
    assert m["pe"] is not None and m["pe_gaap"] is None
    c = classify(s, green())
    assert c.label != "AVOID_PERMANENT_LOSS"
