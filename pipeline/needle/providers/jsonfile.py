"""Load a company from a JSON file you prepare yourself (e.g. from a
Screener.in export, annual reports, or another data vendor). This is the
most reliable path for Indian micro-caps. Schema: see pipeline/README.md and
tests/fixtures/*.json."""

from __future__ import annotations

import json
from pathlib import Path

from ..models import Qualitative
from ..models import PriceBar
from .base import (DataUnavailable, Provider, RawCompany, annual_from_dict, load_price_csv,
                   parse_date)


def raw_from_dict(d: dict, base_dir: Path = Path(".")) -> RawCompany:
    versions = [annual_from_dict(a) for a in d.get("annuals", [])]
    prices = []
    if "prices_csv" in d:
        prices = load_price_csv((base_dir / d["prices_csv"]).read_text())
    for row in d.get("prices", []):
        prices.append(PriceBar(parse_date(row[0]), float(row[1]), float(row[2]) if len(row) > 2 and row[2] is not None else None))
    prices.sort(key=lambda p: p.day)
    qual = Qualitative(**{k: v for k, v in d.get("qualitative", {}).items() if k in Qualitative.__dataclass_fields__})
    fx = [(parse_date(r[0]), float(r[1])) for r in d.get("fx_series", [])]
    any_dated = any(a.available for a in versions)
    return RawCompany(
        ticker=d["ticker"], name=d.get("name", d["ticker"]), country=d.get("country", "US"),
        currency=d.get("currency", "USD"), usd_per_unit=float(d.get("usd_per_unit", 1.0)), fx_series=fx,
        industry=d.get("industry"), annual_versions=versions, prices=prices, qualitative=qual,
        qualitative_as_of=parse_date(d["qualitative_as_of"]) if d.get("qualitative_as_of") else None,
        pit_fundamentals=bool(d.get("pit_fundamentals", any_dated)), source=d.get("source", "JSON file"),
    )


class JsonProvider(Provider):
    name = "json"

    def __init__(self, path_or_dir: str):
        self.path = Path(path_or_dir)

    def _file_for(self, symbol: str) -> Path:
        if self.path.is_file():
            return self.path
        for cand in (self.path / f"{symbol}.json", self.path / f"{symbol.lower()}.json", self.path / f"{symbol.upper()}.json"):
            if cand.exists():
                return cand
        raise DataUnavailable(f"no JSON file for {symbol} in {self.path}")

    def resolve(self, query: str) -> str:
        if self.path.is_file():
            return json.loads(self.path.read_text())["ticker"]
        q = query.lower()
        for f in sorted(self.path.glob("*.json")):
            try:
                d = json.loads(f.read_text())
            except json.JSONDecodeError:
                continue
            if "ticker" in d and (d["ticker"].lower() == q or q in d.get("name", "").lower()):
                return d["ticker"]
        raise DataUnavailable(f"no JSON company matches '{query}' in {self.path}")

    def load(self, symbol: str) -> RawCompany:
        f = self._file_for(symbol)
        return raw_from_dict(json.loads(f.read_text()), f.parent)
