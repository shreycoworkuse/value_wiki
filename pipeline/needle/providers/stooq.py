"""Daily prices from Stooq's free CSV export (no key). Symbols: aapl.us,
^spx, ^rut (check stooq.com for the exact index symbol you need)."""

from .base import DataUnavailable, http_get, load_price_csv

URL = "https://stooq.com/q/d/l/?s={sym}&i=d"


def stooq_prices(symbol: str) -> list:
    text = http_get(URL.format(sym=symbol.lower()), max_age_hours=12)
    if text.lstrip().startswith("<"):
        raise DataUnavailable(f"Stooq returned a web page (bot check), not CSV, for {symbol}")
    rows = load_price_csv(text)
    if not rows:
        raise DataUnavailable(f"Stooq returned no rows for {symbol}")
    return rows
