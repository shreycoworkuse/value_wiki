"""Generate the synthetic test companies. These are made-up firms with
made-up numbers, built to exercise each branch of the pipeline; they are
not real stocks. Run: python tests/fixtures/make_fixtures.py"""

import json
import math
import random
from datetime import date, timedelta
from pathlib import Path

OUT = Path(__file__).parent


def path(start, days, s0, drift, vol, seed, shocks=None, vol_base=200_000):
    rnd = random.Random(seed)
    out, p, d = [], s0, start
    i = 0
    while i < days:
        d += timedelta(days=1)
        if d.weekday() >= 5:
            continue
        mu = drift
        for (a, b, m) in shocks or []:
            if a <= d <= b:
                mu = m
        p *= math.exp(mu / 252 + vol / math.sqrt(252) * rnd.gauss(0, 1))
        out.append([d.isoformat(), round(p, 4), int(vol_base * (0.5 + rnd.random()))])
        i += 1
    return out


def year(fy, avail, **kw):
    d = {"fiscal_end": fy, "available": avail}
    d.update(kw)
    return d


def needleco():
    # small, cheap, FCF-rich, capex digested, buying back stock, net cash
    ann = []
    shares = [10.0e6, 10.0e6, 9.9e6, 9.7e6, 9.5e6]
    rev = [100e6, 104e6, 108e6, 112e6, 121e6]
    assets = [80e6, 92e6, 104e6, 108e6, 110e6]          # heavy expansion, now slowing
    ebit = [9e6, 9.3e6, 9.6e6, 11.5e6, 15e6]           # EBITDA accelerating
    for i, y in enumerate(range(2018, 2023)):
        ann.append(year(f"{y}-12-31", f"{y + 1}-03-10", revenue=rev[i], gross_profit=rev[i] * 0.35, ebit=ebit[i],
                        depreciation=4e6, net_income=ebit[i] * 0.75, cfo=ebit[i] * 0.75 + 4e6 + (1e6 if i == 4 else 0),
                        capex=[12e6, 12e6, 12e6, 7e6, 3.5e6][i], total_assets=assets[i], current_assets=45e6 + i * 2e6,
                        total_liabilities=30e6, current_liabilities=15e6, equity=assets[i] - 30e6,
                        total_debt=5e6, long_term_debt=5e6, cash=[8e6, 7e6, 7e6, 9e6, 14e6][i],
                        interest_expense=0.3e6, shares=shares[i], receivables=12e6 + i * 0.3e6, inventory=10e6 + i * 0.2e6))
    prices = path(date(2019, 1, 1), 1600, 15.0, -0.10, 0.35, seed=1,
                  shocks=[(date(2022, 1, 1), date(2022, 12, 31), -0.15), (date(2023, 1, 1), date(2025, 1, 1), 0.45)])
    # make the stock base: flat-ish for the 6 months before the 2023-06-30 test date
    return {"ticker": "NEEDLECO", "name": "Needle Test Industries (synthetic)", "country": "US", "currency": "USD",
            "industry": "Industrial machinery", "annuals": ann, "prices": prices,
            "qualitative": {"analyst_count": 1, "institutional_ownership_pct": 15, "insider_buying_12m": True,
                            "insider_ownership_pct": 18, "governance_flag": False, "auditor_resignation": False,
                            "going_concern": False, "foreign_currency_debt": False, "oil_sensitive": False}}


def lottoco():
    ann = []
    for i, y in enumerate(range(2020, 2023)):
        ann.append(year(f"{y}-12-31", f"{y + 1}-03-01", revenue=50e6 + i * 10e6, gross_profit=30e6, ebit=3e6,
                        depreciation=1e6, net_income=2e6, cfo=2.5e6, capex=1e6, total_assets=60e6, current_assets=30e6,
                        total_liabilities=20e6, current_liabilities=10e6, equity=40e6, total_debt=0, long_term_debt=0,
                        cash=20e6, interest_expense=0, shares=20e6, receivables=5e6, inventory=2e6))
    prices = path(date(2020, 6, 1), 900, 5.0, 0.0, 0.5, seed=2,
                  shocks=[(date(2023, 3, 1), date(2023, 6, 30), 3.0)])
    return {"ticker": "LOTTOCO", "name": "Lotto Story Corp (synthetic)", "country": "US", "currency": "USD",
            "annuals": ann, "prices": prices,
            "qualitative": {"governance_flag": False, "auditor_resignation": False, "going_concern": False}}


def debtco():
    ann = []
    for i, y in enumerate(range(2019, 2023)):
        ann.append(year(f"{y}-12-31", f"{y + 1}-03-20", revenue=200e6, gross_profit=40e6, ebit=-5e6 - i * 2e6,
                        depreciation=10e6, net_income=-15e6 - i * 3e6, cfo=-2e6, capex=8e6, total_assets=300e6,
                        current_assets=60e6, total_liabilities=260e6, current_liabilities=70e6, equity=40e6,
                        total_debt=180e6, long_term_debt=170e6, cash=10e6, interest_expense=12e6, shares=30e6 + i * 4e6,
                        receivables=30e6, inventory=25e6))
    prices = path(date(2019, 1, 1), 1200, 8.0, -0.3, 0.6, seed=3)
    return {"ticker": "DEBTCO", "name": "Leveraged Losses Inc (synthetic)", "country": "US", "currency": "USD",
            "annuals": ann, "prices": prices, "qualitative": {}}


def netnet_jp():
    ann = []
    for i, y in enumerate(range(2019, 2024)):
        ann.append(year(f"{y}-03-31", f"{y}-06-25", revenue=8.0e9, gross_profit=2.0e9, ebit=0.30e9 + i * 0.02e9,
                        depreciation=0.1e9, net_income=0.2e9 + i * 0.02e9, cfo=0.35e9, capex=0.1e9, total_assets=12e9,
                        current_assets=9.5e9 + i * 0.1e9, total_liabilities=3e9, current_liabilities=2.5e9, equity=9e9,
                        total_debt=0.2e9, long_term_debt=0.2e9, cash=5e9 + i * 0.2e9, interest_expense=0.002e9,
                        shares=10e6, receivables=1.5e9, inventory=1.0e9))
    prices = path(date(2019, 1, 1), 1500, 420.0, 0.02, 0.22, seed=4, vol_base=30_000)
    return {"ticker": "9999.T", "name": "Kabushiki Net-Net (synthetic)", "country": "JP", "currency": "JPY",
            "usd_per_unit": 0.0072, "annuals": ann, "prices": prices,
            "qualitative": {"analyst_count": 0, "governance_flag": False, "auditor_resignation": False,
                            "going_concern": False}}


def pledged_in():
    ann = []
    for i, y in enumerate(range(2019, 2024)):
        ann.append(year(f"{y}-03-31", f"{y}-05-30", revenue=400e7 + i * 40e7, gross_profit=120e7, ebit=50e7,
                        depreciation=10e7, net_income=35e7, cfo=45e7, capex=10e7, total_assets=600e7,
                        current_assets=300e7, total_liabilities=200e7, current_liabilities=120e7, equity=400e7,
                        total_debt=50e7, long_term_debt=40e7, cash=60e7, interest_expense=4e7, shares=5e7,
                        receivables=80e7, inventory=60e7))
    prices = path(date(2019, 1, 1), 1300, 50.0, 0.05, 0.35, seed=5, vol_base=400_000)
    return {"ticker": "PLEDGE.NS", "name": "Pledged Promoter Ltd (synthetic)", "country": "IN", "currency": "INR",
            "usd_per_unit": 0.012, "annuals": ann, "prices": prices,
            "qualitative": {"promoter_pledge_pct": 22, "governance_flag": False, "auditor_resignation": False,
                            "going_concern": False}}


def index_csv(name, drift_shocks, seed):
    rows = path(date(2015, 1, 1), 2600, 1000.0, 0.08, 0.18, seed=seed, shocks=drift_shocks)
    lines = ["Date,Close,Volume"] + [f"{d},{c},{v}" for d, c, v in rows]
    (OUT / name).write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    companies = OUT / "companies"
    companies.mkdir(exist_ok=True)
    for f in (needleco, lottoco, debtco, netnet_jp, pledged_in):
        d = f()
        (companies / f"{d['ticker']}.json").write_text(json.dumps(d, indent=1))
    index_csv("smallcap_index_up.csv", [], seed=10)
    index_csv("smallcap_index_crash.csv", [(date(2022, 1, 1), date(2022, 12, 31), -0.9)], seed=11)
    print("fixtures written")
