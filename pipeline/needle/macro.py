"""Macro layer: the 22-indicator dashboard reduced to a regime per country
book (GREEN / AMBER / RED / BLOOD), following
reports/Macro layer for needle hunting.md.

Design rule from the research: only TREND (small-cap index vs its 10-month
SMA) and CREDIT confirmation can move a book to RED. Everything else only
adds Amber points. Macro sets exposure and the buy bar; it never picks or
vetoes a single stock on its own (except via the macro-survival gate)."""

from __future__ import annotations

from dataclasses import dataclass, field, fields
from datetime import date, timedelta
from typing import Optional

from .config import DEFAULT


@dataclass
class MacroReading:
    as_of: Optional[date] = None
    # trend (indicator 1)
    trend_symbol: Optional[str] = None
    trend_deviation: Optional[float] = None   # month-end close / 10-mo SMA - 1
    trend_on: Optional[bool] = None
    # credit (2-4, 16)
    hy_oas: Optional[float] = None
    hy_oas_rise_bp: Optional[float] = None    # vs 12-month low
    ccc_rise_bp: Optional[float] = None
    local_credit_event: Optional[bool] = None
    sip_falling_3m: Optional[bool] = None
    # local panic (India rule: smallcap -40% with P/E below 10-yr median)
    local_smallcap_drawdown: Optional[float] = None
    local_pe_below_median: Optional[bool] = None
    # amplifiers
    margin_debt_yoy: Optional[float] = None
    ipo_froth: Optional[bool] = None
    smallcap_pe_vs_median: Optional[float] = None   # e.g. 1.20 = 20% above 10-yr median
    cape: Optional[float] = None
    top10_concentration: Optional[float] = None
    fed_hiking: Optional[bool] = None
    local_cb_hiking: Optional[bool] = None
    local_cpi_above_target: Optional[bool] = None
    first_cut_no_recession: Optional[bool] = None
    ten_year: Optional[float] = None
    real_yield_rise_bp_6m: Optional[float] = None
    dollar_yoy: Optional[float] = None
    dxy_level: Optional[float] = None
    currency_record_low: Optional[bool] = None
    fpi_selling_bn_qtr: Optional[float] = None
    oil_yoy: Optional[float] = None
    oil_stress_local: Optional[bool] = None
    smallcap_regulation: Optional[bool] = None
    # context only (never triggers)
    gold_yoy: Optional[float] = None
    curve_2s10s: Optional[float] = None
    sahm: Optional[float] = None
    sources: list = field(default_factory=list)

    def merge(self, overrides: dict):
        names = {f.name for f in fields(self)}
        for k, v in overrides.items():
            if k in names and v is not None:
                setattr(self, k, v)
                self.sources.append(f"{k}=manual")
        return self


@dataclass
class Regime:
    name: str
    amber_points: int
    reasons: list
    equity_band: str
    cash_band: str
    sleeve_mix: str
    full_bar: Optional[int]
    starter_bar: Optional[int]
    confidence: str


REGIME_TABLE = {
    "GREEN": ("90-100%", "0-10%", "A 30 / B 50-55 / C 5-15"),
    "AMBER": ("75-85%", "15-25%", "A 30-35 / B 35-40 / C 10-20"),
    "RED": ("50-65%", "35-50%", "A 25-30 / B 20-25 (existing winners only) / C 10-15"),
    "BLOOD": ("ramp to 100% in thirds", "0-5%", "A 35-40 / B 45-50 / C 5-10"),
}


# ---------------------------------------------------------------- computations
def month_end_closes(prices) -> list:
    out = {}
    for p in prices:
        out[(p.day.year, p.day.month)] = p
    return [out[k] for k in sorted(out)]


def trend_state(prices, as_of: date, cfg=DEFAULT):
    """Faber 10-month SMA with a 2% band; inside the band keeps last state.
    Uses only completed month-ends on/before as_of."""
    me = [p for p in month_end_closes([p for p in prices if p.day <= as_of])]
    # drop the current, incomplete month
    if me and (me[-1].day.year, me[-1].day.month) == (as_of.year, as_of.month) and (as_of + timedelta(days=1)).month == as_of.month:
        me = me[:-1]
    n = cfg.trend_months
    if len(me) < n + 1:
        return None, None
    state = None
    dev = None
    for i in range(n - 1, len(me)):
        sma = sum(p.close for p in me[i - n + 1:i + 1]) / n
        dev = me[i].close / sma - 1
        if dev > cfg.trend_band:
            state = True
        elif dev < -cfg.trend_band:
            state = False
        elif state is None:
            state = dev >= 0
    return state, dev


def _value_at(series, d):
    past = [v for (t, v) in series if t <= d]
    return past[-1] if past else None


def _yoy(series, as_of):
    now = _value_at(series, as_of)
    then = _value_at(series, as_of - timedelta(days=365))
    if now is None or then is None or then == 0:
        return None
    return now / then - 1


def fetch_macro(as_of: date, trend_prices=None, trend_symbol=None, use_fred=True) -> MacroReading:
    r = MacroReading(as_of=as_of, trend_symbol=trend_symbol)
    if trend_prices:
        r.trend_on, r.trend_deviation = trend_state(trend_prices, as_of)
        r.sources.append(f"trend={trend_symbol}")
    if not use_fred:
        return r
    from .providers.base import DataUnavailable
    from .providers.fred import SERIES, fred_series
    data = {}
    for key, sid in SERIES.items():
        try:
            data[key] = [(t, v) for (t, v) in fred_series(sid) if t <= as_of]
        except DataUnavailable:
            continue
        r.sources.append(f"{key}=FRED:{sid}")
    yr_ago = as_of - timedelta(days=365)
    if data.get("hy_oas"):
        s = data["hy_oas"]
        r.hy_oas = s[-1][1]
        low = min(v for t, v in s if t >= yr_ago)
        r.hy_oas_rise_bp = (r.hy_oas - low) * 100
    if data.get("ccc_oas"):
        s = data["ccc_oas"]
        low = min(v for t, v in s if t >= yr_ago)
        r.ccc_rise_bp = (s[-1][1] - low) * 100
    if data.get("ten_year"):
        r.ten_year = data["ten_year"][-1][1]
    if data.get("real_ten_year"):
        s = data["real_ten_year"]
        then = _value_at(s, as_of - timedelta(days=182))
        if then is not None:
            r.real_yield_rise_bp_6m = (s[-1][1] - then) * 100
    if data.get("fed_funds"):
        s = data["fed_funds"]
        then = _value_at(s, as_of - timedelta(days=182))
        if then is not None:
            r.fed_hiking = s[-1][1] - then > 0.20
    if data.get("dollar_broad"):
        r.dollar_yoy = _yoy(data["dollar_broad"], as_of)
    if data.get("brent"):
        r.oil_yoy = _yoy(data["brent"], as_of)
    if data.get("curve_2s10s"):
        r.curve_2s10s = data["curve_2s10s"][-1][1]
    if data.get("sahm"):
        r.sahm = data["sahm"][-1][1]
    return r


# ---------------------------------------------------------------- regime logic
def regime(r: MacroReading, country: str = "US", cfg=DEFAULT) -> Regime:
    reasons = []
    india = country.upper() in ("IN", "INDIA")

    # Step 2: credit
    credit_confirmed = False
    if r.hy_oas_rise_bp is not None and r.hy_oas_rise_bp >= cfg.hy_stress_rise_bp:
        credit_confirmed = True
        reasons.append(f"Credit stress: US HY OAS +{r.hy_oas_rise_bp:.0f}bp from 12-month low (>= {cfg.hy_stress_rise_bp:.0f}bp) [S/J]")
    if r.local_credit_event:
        credit_confirmed = True
        reasons.append("Credit stress: local credit event (IL&FS-type) [J]")
    if india and r.sip_falling_3m:
        credit_confirmed = True
        reasons.append("Credit stress: India SIP inflows down y/y for 3 months (domestic liquidity floor gone) [S/J]")

    panic = False
    if r.hy_oas is not None and r.hy_oas > cfg.hy_blood_level:
        panic = True
        reasons.append(f"Panic: US HY OAS {r.hy_oas:.2f}% > {cfg.hy_blood_level}% - small-value rebound zone [S Verdad]")
    if india and r.local_smallcap_drawdown is not None and r.local_smallcap_drawdown <= -0.40 and r.local_pe_below_median:
        panic = True
        reasons.append("Panic: Indian small caps down >=40% with P/E below 10-yr median [J]")

    # Step 3: amber points
    pts = 0

    def add(cond, n, why):
        nonlocal pts
        if cond:
            pts += n
            reasons.append(f"+{n} Amber: {why}")

    bubble = any([
        r.margin_debt_yoy is not None and r.margin_debt_yoy > cfg.margin_debt_yoy_amber,
        bool(r.ipo_froth),
        r.smallcap_pe_vs_median is not None and r.smallcap_pe_vs_median > 1.15,
        (not india) and r.cape is not None and r.cape > cfg.cape_amber,
        (not india) and r.top10_concentration is not None and r.top10_concentration > cfg.concentration_amber,
    ])
    add(bubble, 1, "bubble signs (margin debt, IPO froth, valuation > 15% above median, CAPE, concentration)")
    tightening = (r.local_cb_hiking if india else r.fed_hiking) or (r.ten_year is not None and r.ten_year >= cfg.ten_year_amber) \
        or (r.real_yield_rise_bp_6m is not None and r.real_yield_rise_bp_6m > cfg.real_yield_rise_bp_6m)
    if india and r.local_cpi_above_target:
        tightening = True
    add(bool(tightening), 1, "tightening (central bank hiking, 10-yr >= 5% or real yields up > 75bp in 6m)")
    dollar = (r.dollar_yoy is not None and r.dollar_yoy > cfg.dollar_yoy_amber) or (r.dxy_level is not None and r.dxy_level > 105)
    flows = bool(r.currency_record_low) or (r.fpi_selling_bn_qtr is not None and r.fpi_selling_bn_qtr > 5)
    add(bool((dollar and country.upper() != "US") or flows), 1, "dollar strength / record-low currency / heavy foreign selling")
    oil = (r.oil_yoy is not None and r.oil_yoy > cfg.oil_yoy_amber) or bool(r.oil_stress_local)
    add(bool(oil), 2 if india else 1, "oil shock (+50% y/y or local oil stress; counts double for India)")
    add(r.ccc_rise_bp is not None and r.ccc_rise_bp >= cfg.ccc_stress_rise_bp, 1, "CCC spreads +300bp from 12-month low")
    add(bool(r.smallcap_regulation), 1, "regulation aimed at small caps / capital-gains tax shock")
    if r.first_cut_no_recession:
        pts -= 1
        reasons.append("-1 Amber: first rate cut without recession or credit stress")
    pts = max(0, min(pts, cfg.amber_cap))

    # Step 1 + 4: trend and table
    if r.trend_on is None:
        reasons.append("Trend unknown: supply --trend-symbol prices or trend_on in the macro JSON (the master switch)")
    else:
        dev = "" if r.trend_deviation is None else f" {r.trend_deviation:+.1%}"
        if r.trend_on:
            reasons.append(f"Trend ON: small-cap index{dev} vs 10-month SMA [E index-level; J small-cap]")
        else:
            reasons.append(f"Trend OFF: small-cap index{dev} vs 10-month SMA")

    if panic:
        name = "BLOOD"
    elif r.trend_on is False and credit_confirmed:
        name = "RED"
    elif r.trend_on is False or pts >= 2 or (r.trend_on is None and (credit_confirmed or pts >= 1)):
        name = "AMBER"
    elif r.trend_on is None:
        name = "AMBER"  # unknown trend: never assume green
    else:
        name = "GREEN"

    known = sum(v is not None for v in (r.trend_on, r.hy_oas, r.ten_year))
    confidence = "high" if known == 3 else "medium" if known == 2 else "low"
    eq, cash, mix = REGIME_TABLE[name]
    return Regime(name, pts, reasons, eq, cash, mix, cfg.full_bar[name], cfg.starter_bar[name], confidence)
