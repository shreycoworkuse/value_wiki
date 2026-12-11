"""Orchestrates the pipeline for one stock on one date:
snapshot -> metrics -> gates -> catalysts -> scorecard -> macro regime ->
sector -> sleeve screens -> class + expected one-year behaviour."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

from . import gates as G
from .config import BASE_RATES, DEFAULT
from .macro import MacroReading, Regime, regime as compute_regime
from .metrics import Metrics, compute
from .models import CompanySnapshot
from .scorecard import SPECIAL_SITS, detect_catalysts, needle_screens, score, sleeve_a_eligible
from .sector import SectorInputs, SectorResult, score_sector

KEY_METRICS = ["price", "market_cap", "fcf_yield", "pe", "ev_ebit", "pb", "fscore", "net_debt", "ebitda",
               "asset_growth", "ebitda_growth", "ret_6m", "max_daily_return_1m", "median_daily_value_usd",
               "dilution_per_year"]

OUTLOOK = {
    "NEEDLE_FULL": "Right-skewed: asymmetric upside, capped by valuation floor and balance sheet",
    "NEEDLE_STARTER": "Right-skewed but less certain: starter size",
    "DEEP_VALUE": "Mean-reverting upward over 1-3 years (basket-level edge)",
    "SPECIAL_SITUATION": "Event-driven: outcome tied to the catalyst, lower market beta",
    "QUALIFIES_REGIME_BLOCKED": "Qualifies, but the regime says wait (RED): likely buyable cheaper",
    "WATCH": "Roughly market-like: no measurable edge yet",
    "PASS": "No edge at this price",
    "TOO_ILLIQUID": "Possibly attractive but untradable at your size",
    "MACRO_FRAGILE": "Left-tail risk if rates, currency, oil or demand turn: fragile in a downturn",
    "AVOID_LOTTERY": "Left-skewed: below-average expected return, high volatility",
    "AVOID_OVERHEATED": "Crash-prone: high odds of a 40% drawdown within 2 years",
    "AVOID_PERMANENT_LOSS": "Left tail: risk of permanent capital loss",
    "AVOID_INTEGRITY": "Left tail: governance, forensic-accounting or dilution risk the numbers cannot price",
    "INSUFFICIENT_DATA": "Unknown: not enough data",
}
BASE_RATES.setdefault("AVOID_INTEGRITY", "Fails the integrity gate (pledges, auditor, going concern, forensic accrual flags, "
                                        "serial dilution): excluded outright by the framework [E accruals; J rest].")
BASE_RATES.setdefault("TOO_ILLIQUID", "Liquidity, not value, is the binding constraint: you would move the price.")
BASE_RATES.setdefault("MACRO_FRAGILE", "Fails the macro-survival stress: in AMBER/RED regimes this is first on the sell list.")


@dataclass
class Classification:
    ticker: str
    name: str
    as_of: str
    label: str
    outlook: str
    base_rate: str
    score: float
    max_score: float
    position_size: str
    sleeve: Optional[str]
    confidence: float
    regime: Optional[Regime]
    sector: Optional[SectorResult]
    gates: list
    blocks: list
    screens: dict
    catalysts: list
    metrics: dict
    reasons: list = field(default_factory=list)
    notes: list = field(default_factory=list)
    one_sigma_range: Optional[str] = None
    outcome: Optional[dict] = None


def _confidence(m: Metrics, gate_list) -> float:
    have = sum(m[k] is not None for k in KEY_METRICS)
    frac = have / len(KEY_METRICS)
    unverified = sum(g.status == G.UNVERIFIED for g in gate_list)
    return max(0.0, round(frac - 0.05 * unverified, 2))


def classify(snap: CompanySnapshot, macro: Optional[MacroReading] = None, sector_in: Optional[SectorInputs] = None,
             capital_usd: float = 100_000.0, cfg=DEFAULT) -> Classification:
    m = compute(snap, capital_usd, cfg)
    q = snap.qualitative
    reg = compute_regime(macro or MacroReading(as_of=snap.as_of), snap.country, cfg)
    sec = score_sector(sector_in, snap.as_of, cfg) if sector_in is not None else None

    gate_list = [
        G.survival(m, cfg),
        G.integrity(m, q, snap.country, cfg),
        G.tradability(m, cfg),
        G.not_lottery(m, q, cfg),
        G.macro_survival(m, q, reg.name, sec, cfg),
    ]
    gmap = {g.name: g for g in gate_list}
    cats = detect_catalysts(m, q)
    blocks = score(m, snap, cats, sec, reg.name, cfg)
    total = round(sum(b.points for b in blocks), 1)
    screens = needle_screens(m, snap, cfg)
    a_ok, a_why = sleeve_a_eligible(m, cfg)
    a_points = sum(b.points for b in blocks if b.name in ("cheapness", "profitability", "capital_allocation"))
    a_max = 22 + 13 + 9
    conf = _confidence(m, gate_list)
    reasons, notes = [], list(snap.notes)
    if m["fundamentals_age_days"] is not None and m["fundamentals_age_days"] > 550:
        notes.append(f"Latest annual figures are {m['fundamentals_age_days']} days old at the as-of date.")
    if not snap.prices:
        notes.append("No price data on or before the as-of date.")

    full_bar, starter_bar = reg.full_bar, reg.starter_bar
    needle_known = [v for v in screens.values() if v is not None]
    needle_pass = len(needle_known) >= 5 and all(needle_known)
    failed_screens = [k for k, v in screens.items() if v is False]
    special = [c for c in (q.catalysts or []) if c in SPECIAL_SITS]

    label, size, sleeve = "PASS", "none", None
    if conf < cfg.min_confidence:
        label = "INSUFFICIENT_DATA"
        reasons.append(f"Only {conf:.0%} of key inputs available (need {cfg.min_confidence:.0%}).")
    elif gmap["survival"].status == G.FAIL:
        label = "AVOID_PERMANENT_LOSS"
        reasons += gmap["survival"].reasons
    elif gmap["integrity"].status == G.FAIL:
        label = "AVOID_INTEGRITY"
        reasons += [r for r in gmap["integrity"].reasons if "check manually" not in r]
    elif gmap["not_lottery"].status == G.FAIL:
        label = "AVOID_LOTTERY"
        reasons += gmap["not_lottery"].reasons
    elif sec is not None and sec.overheated and total < cfg.overheated_override_score:
        label = "AVOID_OVERHEATED"
        reasons.append(f"Overheated industry and score {total} < {cfg.overheated_override_score} override bar.")
    elif special and gmap["survival"].status != G.FAIL:
        label, sleeve, size = "SPECIAL_SITUATION", "C", "3-8% if the downside is bounded (review the event)"
        reasons.append("Special-situation catalyst: " + ", ".join(special))
    elif gmap["tradability"].status == G.FAIL:
        label = "TOO_ILLIQUID"
        reasons += gmap["tradability"].reasons
    elif gmap["macro_survival"].status == G.FAIL:
        label = "MACRO_FRAGILE"
        reasons += [r for r in gmap["macro_survival"].reasons if "Fails" in r or "fails" in r or "GSY" in r]
    elif needle_pass and full_bar is None and total >= cfg.starter_bar["AMBER"]:
        label, sleeve = "QUALIFIES_REGIME_BLOCKED", "B"
        reasons.append(f"Passes needle screens with {total} points, but regime is RED: no new needles.")
    elif needle_pass and full_bar is not None and total >= full_bar:
        label, sleeve, size = "NEEDLE_FULL", "B", "4-5% at cost (add up to 2x on confirmed results)"
        reasons.append(f"Passes all needle screens; score {total} >= {full_bar} ({reg.name} bar).")
    elif needle_pass and starter_bar is not None and total >= starter_bar:
        label, sleeve, size = "NEEDLE_STARTER", "B", "2-3% starter"
        reasons.append(f"Passes needle screens; score {total} between {starter_bar} and {full_bar}.")
    elif a_ok and a_points >= cfg.sleeve_a_min_fraction * a_max:
        label, sleeve, size = "DEEP_VALUE", "A", "2-3% (mechanical basket position)"
        reasons.append(f"Sleeve A: {a_why}; cheapness+profitability+capital allocation {a_points:.0f}/{a_max} points.")
        if reg.name == "RED":
            notes.append("RED regime: prefer names below 2/3 of NCAV; sleeve A is trimmed above NCAV first.")
    elif starter_bar is not None and total >= starter_bar:
        label = "WATCH"
        reasons.append(f"Score {total} is high but needle screens fail or are unknown: {', '.join(failed_screens) or 'too many unknowns'}.")
    else:
        label = "PASS"
        if failed_screens:
            reasons.append("Fails needle screens: " + ", ".join(failed_screens))
        reasons.append(f"Score {total} below the {reg.name} starter bar ({starter_bar}).")

    if sec is not None and sec.overheated and label in ("NEEDLE_FULL", "NEEDLE_STARTER"):
        size = "<=2% starter only (overheated industry override)"
    if gmap["integrity"].status == G.UNVERIFIED and label in ("NEEDLE_FULL", "NEEDLE_STARTER", "DEEP_VALUE", "SPECIAL_SITUATION"):
        notes.append("Integrity gate UNVERIFIED: check auditor, governance and pledges before buying.")

    vol = m["volatility_1y"]
    sigma = f"about ±{vol:.0%} (1 s.d., from trailing 1-yr volatility)" if vol else None

    return Classification(
        ticker=snap.ticker, name=snap.name, as_of=snap.as_of.isoformat(), label=label, outlook=OUTLOOK[label],
        base_rate=BASE_RATES[label], score=total, max_score=100, position_size=size, sleeve=sleeve,
        confidence=conf, regime=reg, sector=sec, gates=gate_list, blocks=blocks, screens=screens,
        catalysts=cats, metrics={k: v for k, v in m.values.items() if k != "fscore_components"},
        reasons=reasons, notes=notes, one_sigma_range=sigma,
    )
