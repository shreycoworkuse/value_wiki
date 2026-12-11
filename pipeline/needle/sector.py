"""Sector winds: industry momentum, capital cycle, policy wind and the
Greenwood-Shleifer-You (2019) overheat flag."""

from __future__ import annotations

import statistics
from dataclasses import dataclass, field
from datetime import date, timedelta
from typing import Optional

from .config import DEFAULT


@dataclass
class SectorInputs:
    industry_prices: list = field(default_factory=list)   # PriceBar of an industry index / ETF / peer basket
    market_prices: list = field(default_factory=list)     # PriceBar of the broad market
    capex_trend: Optional[str] = None       # "falling" | "flat" | "rising" (industry capex/depreciation)
    issuance_wave: Optional[bool] = None    # IPO / secondary issuance surge in the industry
    young_firm_gains: Optional[bool] = None # outsized gains in young firms
    policy: Optional[str] = None            # "implementation" | "announced" | None
    momentum_override: Optional[float] = None   # 6-12m industry return minus market, if you have it
    runup_2y_override: Optional[float] = None   # 2-yr industry return net of market


@dataclass
class SectorResult:
    points: float
    stage: str
    overheated: bool
    extreme: bool
    rel_momentum: Optional[float]
    runup_2y_net: Optional[float]
    reasons: list
    known: bool


def _ret(prices, as_of, days):
    past = [p for p in prices if p.day <= as_of]
    if not past:
        return None
    then = [p for p in past if p.day <= as_of - timedelta(days=days)]
    if not then or then[-1].close <= 0:
        return None
    return past[-1].close / then[-1].close - 1


def _vol(prices, start, end):
    seg = [p for p in prices if start < p.day <= end]
    r = [seg[i].close / seg[i - 1].close - 1 for i in range(1, len(seg)) if seg[i - 1].close > 0]
    return statistics.pstdev(r) if len(r) > 20 else None


def score_sector(s: SectorInputs, as_of: date, cfg=DEFAULT) -> SectorResult:
    reasons = []
    rel = s.momentum_override
    runup = s.runup_2y_override
    accel = vol_up = None
    if s.industry_prices and s.market_prices:
        i12, m12 = _ret(s.industry_prices, as_of, 365), _ret(s.market_prices, as_of, 365)
        i6, m6 = _ret(s.industry_prices, as_of, 182), _ret(s.market_prices, as_of, 182)
        if rel is None and None not in (i12, m12, i6, m6):
            rel = ((i12 - m12) + (i6 - m6)) / 2
        i24, m24 = _ret(s.industry_prices, as_of, 730), _ret(s.market_prices, as_of, 730)
        if runup is None and None not in (i24, m24):
            runup = i24 - m24
        if i6 is not None and i12 is not None:
            first_half = (1 + i12) / (1 + i6) - 1
            accel = i6 > first_half
        v_recent = _vol(s.industry_prices, as_of - timedelta(days=182), as_of)
        v_before = _vol(s.industry_prices, as_of - timedelta(days=547), as_of - timedelta(days=182))
        if v_recent and v_before:
            vol_up = v_recent > v_before * 1.1

    known = rel is not None or s.capex_trend is not None
    pts = 0.0
    # momentum (3 pts): top third ~ > +5% relative; turning up from bottom ~ 6m > 12m
    if rel is not None:
        if rel > 0.05:
            pts += 3
            reasons.append(f"Industry momentum strong: {rel:+.0%} vs market (6-12m) [E Moskowitz-Grinblatt]")
        elif rel > -0.05:
            pts += 1.5
            reasons.append(f"Industry momentum neutral/turning: {rel:+.0%} vs market")
        else:
            reasons.append(f"Industry momentum weak: {rel:+.0%} vs market (headwind)")
    # capital cycle (3 pts)
    if s.capex_trend == "falling" and not s.issuance_wave:
        pts += 3
        reasons.append("Capital cycle disciplined: industry capex falling, no issuance wave [S/E]")
    elif s.capex_trend == "flat":
        pts += 1.5
        reasons.append("Capital cycle neutral")
    elif s.capex_trend == "rising" or s.issuance_wave:
        reasons.append("Capital cycle loose: capex rising or issuance wave (supply coming) [S/E]")
    # policy (2 pts)
    if s.policy == "implementation":
        pts += 2
        reasons.append("Policy tailwind in implementation (not just announced) [J]")
    elif s.policy == "announced":
        reasons.append("Policy only announced: usually priced within days [E Bauer et al.]")

    flags = sum(bool(x) for x in (vol_up, s.issuance_wave, s.young_firm_gains, accel))
    overheated = runup is not None and runup >= cfg.gsy_overheat_net_runup and flags >= 2
    extreme = runup is not None and runup >= cfg.gsy_extreme_net_runup
    if runup is not None and runup >= cfg.gsy_overheat_net_runup and not overheated:
        reasons.append(f"Industry up {runup:+.0%} net of market in 2y, but fewer than 2 bubble features: watch [E GSY]")
    if overheated or extreme:
        overheated = True
        reasons.append(f"GSY OVERHEATED: industry {runup:+.0%} net of market in 2 years "
                       f"(~{'80' if extreme else '50'}% odds of a 40% crash within 2 years) [E]")

    if overheated:
        stage = "overheated"
    elif rel is not None and rel < -0.05:
        stage = "bust/headwind"
    elif rel is not None and rel > 0.05 and s.capex_trend == "rising":
        stage = "mature tailwind"
    elif rel is not None and rel > -0.05:
        stage = "early tailwind" if s.capex_trend in ("falling", "flat", None) else "mature tailwind"
    else:
        stage = "unknown"
    if not known:
        reasons.append("Sector inputs missing: supply --industry-symbol/--market-symbol or sector fields in the qualitative JSON")
    return SectorResult(min(pts, 8.0), stage, overheated, extreme, rel, runup, reasons, known)
