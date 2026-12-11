"""Daily prices from Yahoo's public chart endpoint (no key, no yfinance
needed). Close is split-adjusted, not dividend-adjusted, which is what a
market-cap calculation wants."""

import json
import time
import urllib.request
from datetime import datetime, timezone

from ..models import PriceBar
from .base import DataUnavailable

# range=max silently downgrades to monthly bars; explicit period1/period2 keeps daily bars.
URL = "https://query1.finance.yahoo.com/v8/finance/chart/{sym}?period1=0&period2={now}&interval=1d&events=split"


def _fetch(url):
    from .base import CACHE_DIR
    import hashlib
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    key = CACHE_DIR / ("yahoo-" + hashlib.sha256(url.split("&period2=")[0].encode()).hexdigest())
    if key.exists() and time.time() - key.stat().st_mtime < 12 * 3600:
        return key.read_text()
    last = None
    for wait in (0, 2, 5, 10):
        time.sleep(wait)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (needle-pipeline)", "Accept": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                text = r.read().decode()
            key.write_text(text)
            return text
        except Exception as exc:  # 429 rate limits: back off and retry
            last = exc
    raise DataUnavailable(f"Yahoo chart failed: {last}")


def yahoo_prices(symbol: str) -> list:
    try:
        data = json.loads(_fetch(URL.format(sym=urllib.request.quote(symbol), now=int(time.time()))))
        res = data["chart"]["result"][0]
        ts = res["timestamp"]
        q = res["indicators"]["quote"][0]
        if res.get("meta", {}).get("dataGranularity") not in (None, "1d"):
            raise DataUnavailable(f"Yahoo returned {res['meta']['dataGranularity']} bars, not daily, for {symbol}")
    except (KeyError, IndexError, TypeError, json.JSONDecodeError) as exc:
        raise DataUnavailable(f"Yahoo chart returned no data for {symbol}") from exc
    out = []
    for t, c, v in zip(ts, q.get("close", []), q.get("volume", [])):
        if c is None:
            continue
        out.append(PriceBar(datetime.fromtimestamp(t, tz=timezone.utc).date(), float(c), float(v) if v else None))
    if not out:
        raise DataUnavailable(f"Yahoo chart returned no rows for {symbol}")
    return out
