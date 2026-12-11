"""Provider interface, HTTP helper and the point-in-time snapshot builder."""

from __future__ import annotations

import hashlib
import json
import os
import time
import urllib.request
from dataclasses import dataclass, field
from datetime import date, timedelta
from pathlib import Path
from typing import Optional

from ..models import AnnualFinancials, CompanySnapshot, PriceBar, Qualitative

CACHE_DIR = Path(os.environ.get("NEEDLE_CACHE", Path.home() / ".cache" / "needle"))
# SEC asks automated clients to identify themselves. Set NEEDLE_USER_AGENT to
# "your-app your-contact" before using the SEC provider.
USER_AGENT = os.environ.get("NEEDLE_USER_AGENT", "needle-pipeline research-tool contact@example.com")


class DataUnavailable(RuntimeError):
    pass


def http_get(url: str, *, max_age_hours: float = 24, binary: bool = False):
    """GET with a small on-disk cache so repeated scans stay polite."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    key = CACHE_DIR / hashlib.sha256(url.encode()).hexdigest()
    if key.exists() and (time.time() - key.stat().st_mtime) < max_age_hours * 3600:
        data = key.read_bytes()
    else:
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "*/*"})
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = resp.read()
        except Exception as exc:  # network errors, 403s from proxies, etc.
            raise DataUnavailable(f"could not fetch {url}: {exc}") from exc
        key.write_bytes(data)
    return data if binary else data.decode("utf-8", errors="replace")


@dataclass
class RawCompany:
    """Everything a provider knows, across all dates. `annual_versions` may hold
    several versions of the same fiscal year (original filing, restatement,
    next year's comparative); the snapshot builder keeps, per fiscal year, the
    latest version that was public on the as-of date."""
    ticker: str
    name: str
    country: str = "US"
    currency: str = "USD"
    usd_per_unit: float = 1.0
    fx_series: list = field(default_factory=list)   # [(date, usd_per_unit)] optional
    industry: Optional[str] = None
    annual_versions: list = field(default_factory=list)
    prices: list = field(default_factory=list)
    qualitative: Qualitative = field(default_factory=Qualitative)
    qualitative_as_of: Optional[date] = None        # date the qualitative data describes (None = timeless/user-supplied)
    pit_fundamentals: bool = True
    source: str = ""
    notes: list = field(default_factory=list)


class Provider:
    name = "base"

    def resolve(self, query: str) -> str:
        """Turn a company name or ticker into this provider's symbol."""
        return query

    def load(self, symbol: str) -> RawCompany:
        raise NotImplementedError


def build_snapshot(raw: RawCompany, as_of: date, *, report_lag_days: int = 90) -> CompanySnapshot:
    """Cut a RawCompany at `as_of`, keeping only what was public then."""
    # Merge every version public on `as_of`, field by field, later filings
    # overriding earlier ones (restatements, next year's comparatives), so a
    # comparative that omits a field never erases the original value.
    public = []
    for v in raw.annual_versions:
        avail = v.available or (v.fiscal_end + timedelta(days=report_lag_days))
        if avail <= as_of:
            public.append((avail, v))
    public.sort(key=lambda t: t[0])
    by_year: dict = {}
    for avail, v in public:
        cur = by_year.get(v.fiscal_end)
        if cur is None:
            cur = AnnualFinancials(fiscal_end=v.fiscal_end, available=avail)
            by_year[v.fiscal_end] = cur
        for fname in AnnualFinancials.__dataclass_fields__:
            if fname in ("fiscal_end", "available"):
                continue
            val = getattr(v, fname)
            if val is not None:
                setattr(cur, fname, val)
    annuals = [by_year[k] for k in sorted(by_year)]

    prices = [p for p in raw.prices if p.day <= as_of]
    forward = [p for p in raw.prices if p.day > as_of]

    usd = raw.usd_per_unit
    if raw.fx_series:
        past = [r for r in raw.fx_series if r[0] <= as_of]
        if past:
            usd = past[-1][1]

    qual = raw.qualitative
    notes = list(raw.notes)
    if raw.qualitative_as_of is not None and abs((raw.qualitative_as_of - as_of).days) > 120:
        # e.g. yfinance "info" describes today, not the historical as-of date
        qual = Qualitative()
        notes.append("Qualitative data (analysts, ownership) describes today, not the as-of date; ignored.")
    if not raw.pit_fundamentals:
        notes.append(f"Fundamentals are not filing-dated; assumed public {report_lag_days} days after fiscal year end.")

    return CompanySnapshot(
        ticker=raw.ticker, name=raw.name, as_of=as_of, country=raw.country, currency=raw.currency,
        usd_per_unit=usd, industry=raw.industry, annuals=annuals, prices=prices, forward_prices=forward,
        qualitative=qual, source=raw.source, pit_fundamentals=raw.pit_fundamentals, notes=notes,
    )


def parse_date(s) -> date:
    if isinstance(s, date):
        return s
    return date.fromisoformat(str(s)[:10])


def load_price_csv(text: str) -> list:
    """Parse a Date,...,Close[,Volume] CSV (Stooq, Yahoo export, NSE bhavcopy extract...)."""
    lines = [ln for ln in text.strip().splitlines() if ln.strip()]
    if len(lines) < 2:
        return []
    header = [h.strip().lower() for h in lines[0].split(",")]
    di = header.index("date")
    ci = header.index("close") if "close" in header else header.index("adj close")
    vi = header.index("volume") if "volume" in header else None
    out = []
    for ln in lines[1:]:
        cols = ln.split(",")
        try:
            close = float(cols[ci])
            vol = float(cols[vi]) if vi is not None and cols[vi] not in ("", "null") else None
            out.append(PriceBar(parse_date(cols[di]), close, vol))
        except (ValueError, IndexError):
            continue
    out.sort(key=lambda p: p.day)
    return out


def annual_from_dict(d: dict) -> AnnualFinancials:
    fields = {k: v for k, v in d.items() if k in AnnualFinancials.__dataclass_fields__}
    fields["fiscal_end"] = parse_date(d["fiscal_end"])
    fields["available"] = parse_date(d["available"]) if d.get("available") else None
    a = AnnualFinancials(**fields)
    if a.ebitda is None and a.ebit is not None and a.depreciation is not None:
        a.ebitda = a.ebit + a.depreciation
    return a


def dump_json(obj) -> str:
    def default(o):
        if isinstance(o, date):
            return o.isoformat()
        if hasattr(o, "__dataclass_fields__"):
            return o.__dict__
        raise TypeError(type(o))
    return json.dumps(obj, default=default, indent=2)
