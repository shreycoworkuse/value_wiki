"""Human-readable and JSON output."""

from __future__ import annotations

import json
from dataclasses import asdict, is_dataclass
from datetime import date


def _fmt(v):
    if v is None:
        return "n/a"
    if isinstance(v, bool):
        return "yes" if v else "no"
    if isinstance(v, float):
        if abs(v) >= 1e6:
            return f"{v / 1e6:,.1f}M"
        return f"{v:.3f}" if abs(v) < 10 else f"{v:,.1f}"
    return str(v)


PCT = {"fcf_yield", "earnings_yield", "roa", "roce", "gross_profitability", "asset_growth", "ebitda_growth",
       "revenue_growth", "ret_3m", "ret_6m", "ret_12_1", "dist_52w_high", "drawdown_3y", "max_daily_return_1m",
       "dilution_per_year", "revenue_cagr", "roe_avg", "share_change_1y"}


def to_text(c) -> str:
    L = []
    L.append(f"{c.name} ({c.ticker}) as of {c.as_of}")
    L.append("=" * len(L[0]))
    L.append(f"CLASS:      {c.label}")
    L.append(f"1-yr view:  {c.outlook}")
    if c.one_sigma_range:
        L.append(f"Range:      {c.one_sigma_range}")
    L.append(f"Score:      {c.score:.0f}/100   Sleeve: {c.sleeve or '-'}   Size: {c.position_size}")
    L.append(f"Confidence: {c.confidence:.0%} of key inputs available")
    L.append(f"Base rate:  {c.base_rate}")
    for r in c.reasons:
        L.append(f"  - {r}")
    if c.regime:
        g = c.regime
        L.append("")
        L.append(f"MACRO REGIME: {g.name} (amber points {g.amber_points}, confidence {g.confidence})")
        L.append(f"  equity {g.equity_band}, cash {g.cash_band}, sleeves {g.sleeve_mix}; "
                 f"full-position bar {g.full_bar}, starter bar {g.starter_bar}")
        for r in g.reasons:
            L.append(f"  - {r}")
    if c.sector:
        s = c.sector
        L.append("")
        L.append(f"SECTOR: stage {s.stage}, {s.points:.1f}/8 points{' - OVERHEATED' if s.overheated else ''}")
    L.append("")
    L.append("GATES")
    for g in c.gates:
        L.append(f"  [{g.status:10}] {g.name}: " + "; ".join(g.reasons))
    L.append("")
    L.append("NEEDLE SCREENS")
    for k, v in c.screens.items():
        L.append(f"  {'PASS' if v else 'FAIL' if v is False else ' ?  '}  {k}")
    L.append("")
    L.append("SCORECARD")
    for b in c.blocks:
        L.append(f"  {b.name:20} {b.points:5.1f} / {b.max_points:g}")
        for r in b.reasons:
            L.append(f"      {r}")
    L.append("")
    L.append("KEY METRICS")
    for k in ("price", "market_cap_usd", "fcf_yield", "pe", "pe_gaap", "impairment", "forward_pe", "ev_ebit", "pb", "price_to_ncav", "fscore",
              "net_debt_ebitda", "interest_cover", "roce", "asset_growth", "ebitda_growth", "dilution_per_year",
              "ret_3m", "ret_6m", "drawdown_3y", "max_daily_return_1m", "volatility_1y", "median_daily_value_usd"):
        v = c.metrics.get(k)
        if k == "volatility_1y" and isinstance(v, float):
            s = f"{v:.1%}"
        else:
            s = f"{v:+.1%}" if (k in PCT and isinstance(v, (int, float))) else _fmt(v)
        L.append(f"  {k:24} {s}")
    if c.outcome:
        o = c.outcome
        L.append("")
        L.append("WHAT HAPPENED NEXT (not used in the classification)")
        L.append(f"  1-yr return {o['return_1y']:+.1%} ({o['bucket']}), max drawdown {o['max_drawdown']:+.1%}"
                 + (f"; benchmark {o['benchmark_return']:+.1%}, excess {o['excess_return']:+.1%}" if "excess_return" in o else "")
                 + ("" if o["complete"] else f"  [incomplete: data to {o['end_date']}]"))
    if c.notes:
        L.append("")
        L.append("NOTES")
        for n in c.notes:
            L.append(f"  - {n}")
    L.append("")
    L.append("The class is for a NEW purchase on this date. For a stock you already hold, use the sell rules "
             "(thesis break, integrity breach, P/E >= 40-50x), not this label.")
    L.append("Educational research tool, not investment advice. Thresholds tagged [J] are untested judgment calls.")
    return "\n".join(L)


def _default(o):
    if isinstance(o, date):
        return o.isoformat()
    if is_dataclass(o):
        return asdict(o)
    if o == float("inf"):
        return "inf"
    return str(o)


def to_json(c) -> str:
    return json.dumps(asdict(c), default=_default, indent=2)


ROW_FIELDS = ["ticker", "as_of", "label", "score", "confidence", "regime", "sleeve", "fcf_yield", "pe", "pb",
              "fscore", "market_cap_usd", "return_1y", "max_drawdown", "excess_return", "complete"]


def to_row(c) -> dict:
    o = c.outcome or {}
    return {
        "ticker": c.ticker, "as_of": c.as_of, "label": c.label, "score": c.score, "confidence": c.confidence,
        "regime": c.regime.name if c.regime else None, "sleeve": c.sleeve,
        "fcf_yield": c.metrics.get("fcf_yield"), "pe": c.metrics.get("pe"), "pb": c.metrics.get("pb"),
        "fscore": c.metrics.get("fscore"), "market_cap_usd": c.metrics.get("market_cap_usd"),
        "return_1y": o.get("return_1y"), "max_drawdown": o.get("max_drawdown"),
        "excess_return": o.get("excess_return"), "complete": o.get("complete"),
    }
