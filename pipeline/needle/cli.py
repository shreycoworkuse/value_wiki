"""Command line.

  python -m needle classify "Company or TICKER" --as-of 2023-06-30 [--to 2025-06-30 --step quarterly]
  python -m needle scan TICKER [TICKER ...] --from 2015-01-01 --to 2024-12-31 --out results.csv
  python -m needle calibrate results.csv

Run `python -m needle classify -h` for all options."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from datetime import date, timedelta
from pathlib import Path

from .classify import classify
from .config import DEFAULT
from .evaluate import calibrate, forward_outcome
from .macro import MacroReading, fetch_macro
from .models import Qualitative
from .providers import DataUnavailable, build_snapshot, get_provider
from .providers.base import load_price_csv, parse_date
from .report import ROW_FIELDS, to_json, to_row, to_text
from .sector import SectorInputs

STEPS = {"monthly": 30, "quarterly": 91, "yearly": 365}


def load_series(spec: str | None):
    """'yahoo:^RUT', 'stooq:^rut', 'yf:^CNXSC', 'csv:path/to/file.csv' -> list[PriceBar]."""
    if not spec:
        return []
    kind, _, sym = spec.partition(":")
    if not sym:
        kind, sym = "yahoo", spec
    if kind == "yahoo":
        from .providers.yahoo import yahoo_prices
        return yahoo_prices(sym)
    if kind == "csv":
        return load_price_csv(Path(sym).read_text())
    if kind == "stooq":
        from .providers.stooq import stooq_prices
        return stooq_prices(sym)
    if kind == "yf":
        from .providers.yf import YFinanceProvider
        return YFinanceProvider().load(sym).prices
    raise DataUnavailable(f"unknown series source in '{spec}'")


def _dates(start: date, end: date | None, step: str):
    if end is None:
        return [start]
    out, d = [], start
    while d <= end:
        out.append(d)
        d += timedelta(days=STEPS[step])
    return out


def _qual_overlay(args):
    q_over, s_over, macro_over = {}, {}, {}
    if args.overlay:
        d = json.loads(Path(args.overlay).read_text())
        q_over = d.get("qualitative", {})
        s_over = d.get("sector", {})
        macro_over = d.get("macro", {})
    if args.macro:
        macro_over.update(json.loads(Path(args.macro).read_text()))
    return q_over, s_over, macro_over


def _common(p):
    p.add_argument("--provider", default="sec", choices=["sec", "yf", "json"],
                   help="sec = US filings (point-in-time); yf = global via yfinance; json = your own file")
    p.add_argument("--data", help="JSON file or folder for --provider json")
    p.add_argument("--capital", type=float, default=100_000, help="your portfolio size in USD (for liquidity)")
    p.add_argument("--macro", help="JSON with manual macro readings (see README); overrides fetched values")
    p.add_argument("--overlay", help="JSON with {qualitative:{...}, sector:{...}, macro:{...}} inputs")
    p.add_argument("--no-fred", action="store_true", help="do not fetch FRED macro series")
    p.add_argument("--trend-symbol", help="small-cap index for the trend switch, e.g. stooq:^rut, yf:^CNXSC, csv:file")
    p.add_argument("--industry-symbol", help="industry index/ETF prices, e.g. yf:XLE or csv:file")
    p.add_argument("--market-symbol", help="broad market prices for sector-relative momentum and benchmark")
    p.add_argument("--lag-days", type=int, default=DEFAULT.report_lag_days,
                   help="assumed filing lag for providers without filing dates")


def _run_one(provider, raw, as_of, args, series_cache):
    snap = build_snapshot(raw, as_of, report_lag_days=args.lag_days)
    q_over, s_over, macro_over = series_cache["overlay"]
    for k, v in q_over.items():
        if k in Qualitative.__dataclass_fields__:
            setattr(snap.qualitative, k, v)
    trend = series_cache["trend"]
    macro = fetch_macro(as_of, trend, args.trend_symbol, use_fred=not args.no_fred) if (trend or not args.no_fred) \
        else MacroReading(as_of=as_of)
    macro.merge(macro_over)
    sector = None
    if series_cache["industry"] or s_over:
        sector = SectorInputs(industry_prices=series_cache["industry"], market_prices=series_cache["market"],
                              **{k: v for k, v in s_over.items() if k in SectorInputs.__dataclass_fields__})
    c = classify(snap, macro, sector, capital_usd=args.capital)
    c.outcome = forward_outcome(snap, benchmark_prices=series_cache["market"] or None)
    return c


def _series_cache(args):
    cache = {"overlay": _qual_overlay(args), "trend": [], "industry": [], "market": []}
    for key, spec in (("trend", args.trend_symbol), ("industry", args.industry_symbol), ("market", args.market_symbol)):
        try:
            cache[key] = load_series(spec)
        except DataUnavailable as exc:
            print(f"warning: {key} series unavailable: {exc}", file=sys.stderr)
    return cache


def cmd_classify(args):
    provider = get_provider(args.provider, args.data)
    symbol = provider.resolve(args.query)
    raw = provider.load(symbol)
    cache = _series_cache(args)
    results = [_run_one(provider, raw, d, args, cache) for d in _dates(parse_date(args.as_of), parse_date(args.to) if args.to else None, args.step)]
    if args.json:
        print("[" + ",\n".join(to_json(c) for c in results) + "]" if len(results) > 1 else to_json(results[0]))
    elif len(results) == 1:
        print(to_text(results[0]))
    else:
        print(to_text(results[-1]) if args.verbose else "")
        print(f"\nWalk-forward: {raw.name} ({symbol})")
        print(f"{'as_of':12}{'class':26}{'score':>6}{'regime':>8}{'1y return':>11}{'max dd':>9}")
        for c in results:
            o = c.outcome or {}
            r = f"{o['return_1y']:+.1%}{'' if o.get('complete') else '*'}" if o.get("return_1y") is not None else "n/a"
            dd = f"{o['max_drawdown']:+.1%}" if o.get("max_drawdown") is not None else "n/a"
            print(f"{c.as_of:12}{c.label:26}{c.score:6.0f}{c.regime.name:>8}{r:>11}{dd:>9}")
        print("* = fewer than 12 months of later prices available. Outcomes are shown for checking only; "
              "they are never used in the classification.")
    return 0


def cmd_scan(args):
    provider = get_provider(args.provider, args.data)
    cache = _series_cache(args)
    rows = []
    tickers = list(args.tickers)
    if args.tickers_file:
        tickers += [t.strip() for t in Path(args.tickers_file).read_text().split() if t.strip()]
    for t in tickers:
        try:
            raw = provider.load(provider.resolve(t))
        except DataUnavailable as exc:
            print(f"skip {t}: {exc}", file=sys.stderr)
            continue
        for d in _dates(parse_date(args.start), parse_date(args.to), args.step):
            c = _run_one(provider, raw, d, args, cache)
            rows.append(to_row(c))
            print(f"{c.ticker:10}{c.as_of:12}{c.label:26}{c.score:5.0f}", file=sys.stderr)
    with open(args.out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=ROW_FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {len(rows)} rows to {args.out}")
    print("Reminder: a list of today's survivors overstates results (survivorship bias). Include delisted names.")
    return 0


def cmd_calibrate(args):
    with open(args.csv) as fh:
        rows = list(csv.DictReader(fh))
    stats = calibrate(rows)
    print(f"{'class':26}{'n':>5}{'mean':>9}{'median':>9}{'>+30%':>8}{'<-20%':>8}{'med dd':>9}")
    for label, s in stats.items():
        dd = f"{s['median_max_drawdown']:+.0%}" if s["median_max_drawdown"] is not None else "n/a"
        print(f"{label:26}{s['n']:5d}{s['mean']:+9.1%}{s['median']:+9.1%}{s['pct_above_30']:8.0%}"
              f"{s['pct_below_minus_20']:8.0%}{dd:>9}")
    print("\nSmall n per class means wide error bars; trust differences only with dozens of independent names.")
    return 0


def build_parser():
    p = argparse.ArgumentParser(prog="needle", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("classify", help="classify one stock on a date (or walk forward over a period)")
    c.add_argument("query", help="ticker or company name")
    c.add_argument("--as-of", required=True, help="YYYY-MM-DD: classify using only data public on this date")
    c.add_argument("--to", help="YYYY-MM-DD: walk forward to this date")
    c.add_argument("--step", default="quarterly", choices=list(STEPS))
    c.add_argument("--json", action="store_true")
    c.add_argument("--verbose", action="store_true", help="with --to, also print the full report for the last date")
    _common(c)
    c.set_defaults(func=cmd_classify)

    s = sub.add_parser("scan", help="walk-forward classification for many tickers -> CSV")
    s.add_argument("tickers", nargs="*")
    s.add_argument("--tickers-file")
    s.add_argument("--from", dest="start", required=True)
    s.add_argument("--to", required=True)
    s.add_argument("--step", default="quarterly", choices=list(STEPS))
    s.add_argument("--out", default="needle_scan.csv")
    _common(s)
    s.set_defaults(func=cmd_scan)

    k = sub.add_parser("calibrate", help="empirical 1-yr outcome rates per class from a scan CSV")
    k.add_argument("csv")
    k.set_defaults(func=cmd_calibrate)
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except DataUnavailable as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
