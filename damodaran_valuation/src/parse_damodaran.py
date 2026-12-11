"""Parse Damodaran's archived US industry datasets into one tidy table.

Point-in-time convention (verified from file stamps, see research notes):
archive file with suffix YY holds data compiled in early January of year
20YY+1. A valuation dated June of year Y therefore uses file YY = Y-1.

Output: data/processed/industry_by_year.csv with, per (data_year, industry):
  unlev_beta      unlevered beta corrected for cash   (betasYY)
  pretax_margin   pre-tax unadjusted operating margin (marginYY; EBIT/Sales in older files)
  sales_to_cap    sales / invested capital            (capexYY)
  ev_sales        EV / sales                           (psdataYY)
  ev_ebitda       EV / EBITDA                          (vebitdaYY)
data_year = calendar year whose January the data describes (= 2000+YY+1).
"""
import difflib
import os
import sys
import warnings

import pandas as pd

warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(__file__))
from universe import UNIVERSE  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")
ARCH = os.path.join(ROOT, "data", "raw", "archives")

COLS = {
    "betas": [("unlev_beta", ["unlevered beta corrected for cash"])],
    "margin": [("pretax_margin", ["pre-tax unadjusted operating margin", "ebit/sales"])],
    "capex": [("sales_to_cap", ["sales/ invested capital", "sales/capital", "sales/ capital"])],
    "psdata": [("ev_sales", ["ev/sales"])],
    "vebitda": [("ev_ebitda", ["ev/ebitda"])],
}


def read_table(path):
    book = pd.read_excel(path, sheet_name=None, header=None)
    for name, df in book.items():
        for i in range(min(20, len(df))):
            row = [str(v).strip() for v in df.iloc[i].tolist()]
            if row and " ".join(row[0].split()).lower() in ("industry name", "industry"):
                out = df.iloc[i + 1:].copy()
                cols, seen = [], {}
                for c in row:  # make duplicate header names unique (keep first)
                    seen[c] = seen.get(c, 0) + 1
                    cols.append(c if seen[c] == 1 else f"{c}__{seen[c]}")
                cols[0] = "Industry Name"
                out.columns = cols
                out = out[out["Industry Name"].notna()]
                out["Industry Name"] = out["Industry Name"].astype(str).str.strip()
                return out
    raise ValueError("no header in " + path)


def pick(df, candidates):
    low = {c.lower().strip(): c for c in df.columns}
    for cand in candidates:
        for k, c in low.items():
            if k.startswith(cand):
                return c
    raise KeyError(candidates)


def main():
    rows = []
    for yy in range(11, 26):  # data years 2012-2026 (valuation dates 2012-2026)
        data_year = 2000 + yy + 1
        merged = None
        for fam, specs in COLS.items():
            df = read_table(os.path.join(ARCH, f"{fam}{yy}.xls"))
            part = pd.DataFrame({"industry": df["Industry Name"]})
            for out_name, cands in specs:
                if fam == "vebitda":
                    # several EV/EBITDA columns exist (with/without R&D, leases); first = plain
                    col = [c for c in df.columns if str(c).lower().replace(" ", "").startswith("ev/ebitda")][0]
                else:
                    col = pick(df, cands)
                part[out_name] = pd.to_numeric(df[col], errors="coerce").values
            part = part.drop_duplicates("industry")
            merged = part if merged is None else merged.merge(part, on="industry", how="outer")
        merged["data_year"] = data_year
        rows.append(merged)
    ind = pd.concat(rows, ignore_index=True)

    # build the lookup actually used: (data_year, universe industry) -> values
    from universe import damodaran_name
    look, missing = [], []
    for year, g in ind.groupby("data_year"):
        g = g.set_index("industry")
        for want in sorted({v[1] for v in UNIVERSE.values()}):
            name = damodaran_name(want, year)
            if name in g.index:
                r = g.loc[name].to_dict()
                r.update(data_year=year, industry=want, source_name=name)
                look.append(r)
            else:
                missing.append((year, want, name))
        tm = g.loc["Total Market"].to_dict()
        tm.update(data_year=year, industry="Total Market", source_name="Total Market")
        look.append(tm)
    log = pd.DataFrame(look).sort_values(["industry", "data_year"])
    # normalised industry margin: mean of this and the two prior January files
    # (point-in-time; smooths shock years such as airlines in Jan 2021)
    log["pretax_margin_3y"] = log.groupby("industry")["pretax_margin"].transform(
        lambda x: x.rolling(3, min_periods=1).mean())
    if missing:
        raise SystemExit(f"unmapped industries: {missing}")
    out = os.path.join(ROOT, "data", "processed")
    os.makedirs(out, exist_ok=True)
    ind.to_csv(os.path.join(out, "industry_by_year.csv"), index=False)
    log.to_csv(os.path.join(out, "industry_lookup.csv"), index=False)
    print(ind.shape, log.shape)
    print(log[log.isna().any(axis=1)].to_string())
    tm = ind[ind.industry.str.startswith("Total Market")]
    print(tm[tm.industry == "Total Market"].to_string())


if __name__ == "__main__":
    main()
