"""Macro series from FRED's public CSV endpoint (no key needed)."""

from .base import DataUnavailable, http_get, parse_date

URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}"

SERIES = {
    "hy_oas": "BAMLH0A0HYM2",        # ICE BofA US High Yield OAS, %
    "ccc_oas": "BAMLH0A3HYC",        # CCC & lower OAS, %
    "ten_year": "DGS10",             # 10-yr Treasury, %
    "real_ten_year": "DFII10",       # 10-yr TIPS, %
    "fed_funds": "DFF",              # effective fed funds, %
    "curve_2s10s": "T10Y2Y",
    "dollar_broad": "DTWEXBGS",      # broad trade-weighted dollar (DXY is not on FRED)
    "brent": "DCOILBRENTEU",
    "sahm": "SAHMREALTIME",
}


def fred_series(sid: str) -> list:
    text = http_get(URL.format(sid=sid), max_age_hours=12)
    out = []
    for line in text.strip().splitlines()[1:]:
        parts = line.split(",")
        if len(parts) < 2 or parts[1] in (".", ""):
            continue
        try:
            out.append((parse_date(parts[0]), float(parts[1])))
        except ValueError:
            continue
    if not out:
        raise DataUnavailable(f"FRED returned no data for {sid}")
    return out
