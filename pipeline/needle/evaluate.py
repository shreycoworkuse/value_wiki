"""What actually happened in the 12 months after the as-of date. Used only
for walk-forward testing and calibration, never as an input to classify()."""

from __future__ import annotations

import statistics
from collections import defaultdict
from datetime import timedelta


def forward_outcome(snap, horizon_days: int = 365, benchmark_prices=None):
    if not snap.prices or not snap.forward_prices:
        return None
    start = snap.prices[-1].close
    end_day = snap.as_of + timedelta(days=horizon_days)
    window = [p for p in snap.forward_prices if p.day <= end_day]
    if not window:
        return None
    complete = window[-1].day >= end_day - timedelta(days=7)
    ret = window[-1].close / start - 1
    peak, mdd = start, 0.0
    for p in window:
        peak = max(peak, p.close)
        mdd = min(mdd, p.close / peak - 1)
    out = {"return_1y": ret, "max_drawdown": mdd, "complete": complete, "end_date": window[-1].day.isoformat()}
    if benchmark_prices:
        b0 = [p for p in benchmark_prices if p.day <= snap.as_of]
        b1 = [p for p in benchmark_prices if p.day <= window[-1].day]
        if b0 and b1:
            out["benchmark_return"] = b1[-1].close / b0[-1].close - 1
            out["excess_return"] = ret - out["benchmark_return"]
    out["bucket"] = (">+30%" if ret > 0.30 else "0..+30%" if ret >= 0 else "-20..0%" if ret >= -0.20 else "<-20%")
    return out


def calibrate(rows: list) -> dict:
    """rows: dicts with 'label' and 'return_1y' (+ optional 'max_drawdown').
    Returns per-label hit rates: the empirical replacement for BASE_RATES."""
    by = defaultdict(list)
    for r in rows:
        if r.get("return_1y") is None or r.get("complete") in (False, "False"):
            continue
        by[r["label"]].append(r)
    out = {}
    for label, rs in sorted(by.items()):
        rets = [float(r["return_1y"]) for r in rs]
        dds = [float(r["max_drawdown"]) for r in rs if r.get("max_drawdown") not in (None, "")]
        out[label] = {
            "n": len(rets),
            "mean": statistics.mean(rets),
            "median": statistics.median(rets),
            "pct_above_30": sum(x > 0.30 for x in rets) / len(rets),
            "pct_below_minus_20": sum(x < -0.20 for x in rets) / len(rets),
            "median_max_drawdown": statistics.median(dds) if dds else None,
        }
    return out
