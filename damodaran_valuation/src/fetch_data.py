"""Download and cache raw data (run once). Every raw file is stored under
data/raw/ and its SHA-256 recorded in data/raw/MANIFEST.json so a rerun can
verify it is using the same inputs.

Sources (all free, public):
  * SEC EDGAR XBRL companyfacts  - financial statements with filing dates
  * SEC EDGAR submissions        - SIC code, fiscal year end
  * Yahoo Finance chart API      - daily prices (split-adjusted close), split
                                   and dividend events
  * FRED DGS10                   - 10-year Treasury constant-maturity yield
  * Damodaran histimpl           - historical implied ERP (start of year)
"""
import hashlib
import json
import os
import sys
import time
import urllib.request

sys.path.insert(0, os.path.dirname(__file__))
from universe import UNIVERSE  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")
RAW = os.path.join(ROOT, "data", "raw")
UA_SEC = "value-wiki-research-bot admin@example.com"
UA_WEB = "Mozilla/5.0 (X11; Linux x86_64)"


def get(url, ua, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": ua})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            if i == tries - 1:
                raise
            time.sleep(2 ** i)
            print("  retry", url, e)


def save(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)


def main():
    tick = json.load(open(os.path.join(RAW, "company_tickers.json")))
    cik_of = {v["ticker"]: str(v["cik_str"]).zfill(10) for v in tick.values()}
    missing = [t for t in UNIVERSE if t not in cik_of]
    print("tickers without CIK:", missing)
    json.dump({t: cik_of.get(t) for t in UNIVERSE},
              open(os.path.join(RAW, "cik_map.json"), "w"), indent=1)

    p1, p2 = 1230768000, 1798761600  # 2009-01-01 .. 2027-01-01
    failures = {}
    for t in list(UNIVERSE) + ["^GSPC", "SPY"]:
      try:
          cf = os.path.join(RAW, "companyfacts", f"{t}.json")
          sb = os.path.join(RAW, "submissions", f"{t}.json")
          pr = os.path.join(RAW, "prices", f"{t}.json")
          if t in cik_of:
              if not os.path.exists(cf):
                  save(cf, get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik_of[t]}.json", UA_SEC))
                  time.sleep(0.15)
              if not os.path.exists(sb):
                  save(sb, get(f"https://data.sec.gov/submissions/CIK{cik_of[t]}.json", UA_SEC))
                  time.sleep(0.15)
          if not os.path.exists(pr):
              sym = urllib.parse.quote(t)
              save(pr, get(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?period1={p1}&period2={p2}"
                           f"&interval=1d&events=split%7Cdiv", UA_WEB))
              time.sleep(0.3)
          print("ok", t)
      except Exception as e:  # noqa: BLE001
        failures[t] = repr(e)
        print("FAILED", t, e)
    json.dump(failures, open(os.path.join(RAW, "download_failures.json"), "w"), indent=1)

    f = os.path.join(RAW, "DGS10.csv")
    if not os.path.exists(f):
        save(f, get("https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10", UA_WEB))
    f = os.path.join(RAW, "histimpl.html")
    if not os.path.exists(f):
        save(f, get("https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histimpl.html", UA_WEB))

    manifest = {}
    for d, _, files in os.walk(RAW):
        for fn in files:
            if fn == "MANIFEST.json":
                continue
            p = os.path.join(d, fn)
            manifest[os.path.relpath(p, RAW)] = hashlib.sha256(open(p, "rb").read()).hexdigest()
    json.dump(dict(sorted(manifest.items())), open(os.path.join(RAW, "MANIFEST.json"), "w"), indent=1)
    print("files:", len(manifest))


if __name__ == "__main__":
    import urllib.parse  # noqa: F401
    main()
