"""Data-correctness checks. Writes results/data_validation.md.

1. Hand check: annual figures as published in 10-Ks (values typed from the
   companies' annual reports) vs what the pipeline extracts.
2. Market cap cross-check: the pipeline's market cap on 30 June of year Y
   (unadjusted price x cover-page shares) vs EntityPublicFloat that the
   company itself reported in its 10-K for year Y (public float is measured on
   the last day of Q2 = 30 June for calendar-year filers). Float excludes
   affiliate holdings, so the ratio float / our cap should be a bit below 1.
   (The float figure is used ONLY here, never in the model.)
3. Shares cross-check: cover-page shares vs diluted weighted-average shares.
4. Riskfree rate: ^TNX vs Damodaran's year-end T-bond rate.
"""
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
import snapshot as S  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")

# (ticker, key, fiscal-year-end, value in $ millions as printed in the 10-K, asof)
HAND = [
    ("AAPL", "revenue", "2015-09-26", 233715, "2016-06-30"),
    ("AAPL", "ebit", "2015-09-26", 71230, "2016-06-30"),
    ("MSFT", "revenue", "2015-06-30", 93580, "2016-06-30"),
    ("KO", "revenue", "2015-12-31", 44294, "2016-06-30"),
    ("JNJ", "revenue", "2015-12-31", 70074, "2016-06-30"),
    ("INTC", "revenue", "2015-12-26", 55355, "2016-06-30"),
    ("XOM", "revenue", "2015-12-31", 259488, "2016-06-30"),
    ("HD", "revenue", "2016-01-31", 88519, "2016-06-30"),
    ("WMT", "revenue", "2016-01-31", 482130, "2016-06-30"),
    ("PG", "revenue", "2015-06-30", 70749, "2016-06-30"),
    ("CVX", "revenue", "2015-12-31", 129925, "2016-06-30"),
    ("GOOGL", "revenue", "2015-12-31", 74989, "2016-06-30"),
    ("AMZN", "revenue", "2015-12-31", 107006, "2016-06-30"),
    ("NVDA", "revenue", "2023-01-29", 26974, "2023-06-30"),
    ("NVDA", "ebit", "2023-01-29", 4224, "2023-06-30"),
    ("META", "revenue", "2022-12-31", 116609, "2023-06-30"),
    ("META", "ebit", "2022-12-31", 28944, "2023-06-30"),
]


# trailing-twelve-month checks: (ticker, key, asof, TTM $m computed by hand
# from the 10-K + latest 10-Q + prior-year 10-Q as published)
TTM = [
    ("MSFT", "revenue", "2023-06-30", 198270 + 155726 - 146408),   # FY22 + 9M FY23 - 9M FY22
    ("HD", "revenue", "2018-06-30", 100904 + 24947 - 23887),       # FY17 + Q1 FY18 - Q1 FY17
    ("AAPL", "revenue", "2016-06-30", 233715 + 126429 - 132609),   # FY15 + H1 FY16 - H1 FY15
]


def ttm_checks():
    out = []
    for t, key, asof, val in TTM:
        got = S.Facts(t).ttm(key, asof)[0] / 1e6
        out.append({"ticker": t, "item": f"TTM {key} @ {asof}", "hand ($m)": val,
                    "pipeline ($m)": round(got), "diff %": round(100 * (got / val - 1), 2)})
    return pd.DataFrame(out)


# balance-sheet checks, AAPL 10-K FY2015 (as of 2015-12-15, before the Q1 10-Q)
#  debt = term debt 53,463 + commercial paper 8,499 + current term debt 2,500
#  cash = cash 21,120 + current securities 20,481 + non-current securities 164,065
def balance_checks():
    F = S.Facts("AAPL")
    asof = "2015-12-15"
    g = lambda k: F.instant(k, asof)[0]  # noqa: E731
    tot, tot_end = F.instant("ltd_total", asof)
    comp_end = max(e for e in [F.instant("ltd_noncur", asof)[1], F.instant("ltd_cur", asof)[1], ""] if e is not None)
    ltd = tot if (not np.isnan(tot) and (tot_end or "") >= comp_end) else np.nansum([g("ltd_noncur"), g("ltd_cur")])
    debt = (ltd + np.nan_to_num(g("st_debt"))) / 1e6
    cash = np.nansum([g("cash"), g("st_inv"), g("lt_inv")]) / 1e6
    return pd.DataFrame([
        {"ticker": "AAPL", "item": "total debt FY2015", "10-K ($m)": 64462, "pipeline ($m)": round(debt),
         "diff %": round(100 * (debt / 64462 - 1), 2)},
        {"ticker": "AAPL", "item": "cash + marketable securities FY2015", "10-K ($m)": 205666,
         "pipeline ($m)": round(cash), "diff %": round(100 * (cash / 205666 - 1), 2)}])


def hand_checks():
    out = []
    for t, key, fye, val, asof in HAND:
        F = S.Facts(t)
        hist = F.annual_history(key, asof, 11)
        got = hist.get(fye)
        if got is None:  # 52/53-week year-ends can differ by a few days
            near = [e for e in hist if abs((S._d(e) - S._d(fye)).days) <= 7]
            got = hist[near[0]] if near else np.nan
        got_m = got / 1e6
        out.append({"ticker": t, "item": key, "fiscal_year_end": fye, "10-K ($m)": val,
                    "pipeline ($m)": round(got_m), "diff %": round(100 * (got_m / val - 1), 2)})
    return pd.DataFrame(out)


def float_checks(snap):
    out = []
    for t in snap.ticker.unique():
        F = S.Facts(t)
        pf = F.dei.get("EntityPublicFloat", {}).get("units", {}).get("USD", [])
        for f in pf:
            if f["end"][5:] != "06-30" or f.get("form") != "10-K":
                continue
            row = snap[(snap.ticker == t) & (snap.date == f["end"])]
            if row.empty:
                continue
            out.append({"ticker": t, "date": f["end"], "public_float": f["val"],
                        "our_mktcap": float(row.mktcap.iloc[0])})
    df = pd.DataFrame(out).drop_duplicates(["ticker", "date"])
    df["ratio"] = df.public_float / df.our_mktcap
    return df


def main():
    snap = pd.read_csv(os.path.join(ROOT, "data", "processed", "snapshots.csv"))
    h = hand_checks()
    fl = float_checks(snap)
    snap["sh_ratio"] = snap.shares / snap.diluted_wavg
    tnx, erp = S.load_rates()
    rf = []
    for y in range(2011, 2024):
        v = tnx[tnx.index <= f"{y}-12-31"].iloc[-1]
        d = float(erp[erp.Year == y]["T.Bond Rate"].iloc[0])
        rf.append({"year_end": y, "TNX": round(v * 100, 2), "Damodaran T.Bond": round(d * 100, 2)})
    rf = pd.DataFrame(rf)

    lines = ["# Data validation", ""]
    lines += ["## 1. Hand check against published 10-K figures", "",
              h.to_markdown(index=False), "",
              f"Max absolute difference: {h['diff %'].abs().max():.2f}%", ""]
    tt = pd.concat([ttm_checks(), balance_checks()], ignore_index=True)
    print(tt.to_string())
    lines += ["### Trailing-twelve-month roll-forward checks", "", tt.to_markdown(index=False), ""]
    lines += ["## 2. Market cap vs company-reported public float (same 30 June date)", "",
              f"Pairs compared: {len(fl)} (calendar-year filers whose float date = our valuation date).", "",
              f"Median float/market-cap ratio: {fl.ratio.median():.3f}; "
              f"share of pairs with ratio in [0.80, 1.02]: {((fl.ratio >= 0.80) & (fl.ratio <= 1.02)).mean():.1%}", "",
              "Outliers (ratio outside [0.80, 1.02]). Public float leaves out shares held by\naffiliates, so a ratio well below 1 is expected where insiders or affiliates hold\nlarge stakes:\n- Charter: Liberty Broadband and Advance/Newhouse\n- UPS: the unlisted class A shares\n- Kraft Heinz: 3G and Berkshire\n- Hershey: Hershey Trust\n- Kinder Morgan: Richard Kinder\n- Marriott: the Marriott family\n- GM 2012–13: the US Treasury\n- Alphabet: the founders' class B shares\n\nZero or tiny floats (GOOGL 2015, DUK 2022) and the HAL rows are tagging errors in\nthe companies' own filings. Ratios above 1 mostly reflect share-count changes\nbetween 30 June and the float measurement (e.g. VZ issuing shares to Vodafone\nin 2014, ABBV issuing shares for Allergan in 2020). None of these rows feed the\nmodel: public float is used only for this check.", "",
              fl[(fl.ratio < 0.80) | (fl.ratio > 1.02)].sort_values("ratio").to_markdown(index=False), ""]
    lines += ["## 3. Cover-page shares vs diluted weighted-average shares", "",
              f"Median ratio {snap.sh_ratio.median():.3f}; rows outside [0.85, 1.15]: "
              f"{((snap.sh_ratio < 0.85) | (snap.sh_ratio > 1.15)).sum()} of {snap.sh_ratio.notna().sum()}", "",
              snap[(snap.sh_ratio < 0.85) | (snap.sh_ratio > 1.15)][["ticker", "date", "shares", "diluted_wavg", "sh_ratio"]]
              .to_markdown(index=False), ""]
    lines += ["## 4. Riskfree rate source check (%, year end)", "", rf.to_markdown(index=False), ""]
    path = os.path.join(ROOT, "results", "data_validation.md")
    open(path, "w").write("\n".join(lines))
    print(h.to_string())
    print(fl.ratio.describe())
    print(fl[(fl.ratio < 0.80) | (fl.ratio > 1.02)].sort_values("ratio").to_string())
    print(snap[(snap.sh_ratio < 0.85) | (snap.sh_ratio > 1.15)][["ticker", "date", "shares", "diluted_wavg", "sh_ratio"]].to_string())


if __name__ == "__main__":
    main()
