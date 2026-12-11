"""Backtest, tune and report.

Error definition (what the user asked for): how far the framework's equity
value is from the value the market put on the company that day
    log error = ln(V_model / market cap)
Negative or zero model values (the DCF says the equity is worthless) are
floored at 1% of market cap so they count as a very large error instead of
being dropped.

Train / test (fixed in universe.py before any results):
    TRAIN       = valuation dates 2012-2018  x  ~70% of tickers (hash split)
    TEST-time   = dates 2019-2023            x  train tickers
    TEST-ticker = dates 2012-2018            x  held-out tickers
    TEST-both   = dates 2019-2023            x  held-out tickers (fully unseen)

Tuning: grid search over the "story default" knobs only (structural rules
fixed). Objective = median |log error| on TRAIN. Guard-rail (council): the
chosen setting may not reduce the TRAIN rank correlation between the
value/price gap and the following 3-year market-relative return by more than
0.02 - i.e. we refuse settings that buy price-fit by destroying the signal.
"""
import itertools
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
import model as M  # noqa: E402
from universe import CAPTIVE_FINANCE, FRESH_YEARS, TRAIN_YEARS, is_test_ticker  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")
RES = os.path.join(ROOT, "results")

GRID = dict(
    # story-default knobs (what a human analyst's narrative would set)
    g_weight=[0.0, 0.5, 1.0],          # own growth history vs riskfree base
    m_weight=[1.0, 0.5],               # own margin vs industry margin
    s2c=["industry", "firm", "max"],   # reinvestment efficiency source
    roic_k=[0.0, 0.5],                 # moat: terminal excess return kept
    # Damodaran's own Ginzu override switch / decision-tree rule
    tax_conv=[True, False],            # converge tax to marginal rate
    cyc_norm=[True, False],            # normalise cyclical margins
)  # 3*2*3*2*2*2 = 144 combinations (council: keep under 200)


def log_err(v, mcap):
    v = np.where(np.isfinite(v), v, 0.0)
    return np.log(np.maximum(v, 0.01 * mcap) / mcap)


def spearman(a, b):
    m = np.isfinite(a) & np.isfinite(b)
    if m.sum() < 10:
        return np.nan
    return pd.Series(a[m]).rank().corr(pd.Series(b[m]).rank())


def _ic_by_group(le, ret, groups):
    """Mean of per-group Spearman ICs (groups with >= 8 valid rows)."""
    out = []
    for g in np.unique(groups):
        m = (groups == g) & np.isfinite(ret) & np.isfinite(le)
        if m.sum() >= 8:
            out.append(spearman(le[m], ret[m]))
    return float(np.nanmean(out)) if out else np.nan


def metrics(le, p):
    ape = np.abs(np.exp(le) - 1)
    excess = (p.ret_3y - p.spy_ret_3y).values
    ex1 = (p.ret_1y - p.spy_ret_1y).values
    ic = spearman(le, excess)  # +ve = "cheap" (V>P) stocks later outperform
    q = pd.qcut(pd.Series(le).rank(method="first"), 3, labels=False)
    ex = pd.Series(excess)
    spread = ex[q.values == 2].mean() - ex[q.values == 0].mean()
    yr = p.year.values
    # bias removed: subtract each valuation date's median error (a level
    # calibration a user could apply), what is left is cross-sectional error
    demeaned = le - pd.Series(le).groupby(yr).transform("median").values
    return {
        "n": int(len(le)),
        "median |log err|": float(np.median(np.abs(le))),
        "MdAPE": float(np.median(ape)),
        "bias (median log err)": float(np.median(le)),
        "within ±25%": float(np.mean(ape <= 0.25)),
        "within ±50%": float(np.mean(ape <= 0.50)),
        "rank IC vs 3y excess return": float(ic),
        "cheap-minus-expensive tercile 3y excess return": float(spread),
        "median |log err| bias-removed": float(np.median(np.abs(demeaned))),
        "rank IC vs 1y excess (mean of yearly ICs)": _ic_by_group(le, ex1, yr),
        "within-sector IC vs 1y excess (mean)": _ic_by_group(le, ex1, yr.astype(str) + p.sector.values),
        "floored rows (V<=0)": int(np.sum(le <= np.log(0.0100001))),
    }


def splits(p):
    fresh = p.year.isin(list(FRESH_YEARS))
    train_year = p.year.isin(list(TRAIN_YEARS))
    test_tk = p.ticker.map(is_test_ticker)
    return {
        "TRAIN": train_year & ~test_tk,
        "TEST-time (2019-23, seen tickers)": ~train_year & ~test_tk & ~fresh,
        "TEST-ticker (2012-18, unseen tickers)": train_year & test_tk,
        "TEST-both (2019-23, unseen tickers)": ~train_year & test_tk & ~fresh,
        "ALL TEST": ~(train_year & ~test_tk) & ~fresh,
        "FRESH (2024-26, all tickers)": fresh,
    }


def main():
    snap = pd.read_csv(os.path.join(ROOT, "data", "processed", "snapshots.csv"))
    p = M.prepare(snap)
    ok = p.mktcap.notna() & p.wacc.notna() & (p.revenue > 0) & ~p.ticker.isin(CAPTIVE_FINANCE)
    # tuning never sees FRESH rows (they are not in TRAIN anyway)
    p = p[ok].reset_index(drop=True)
    S = splits(p)
    tr = S["TRAIN"].values

    base = log_err(M.value(p, M.CONFIG_UNTUNED), p.mktcap.values)
    base_ic = spearman(base[tr], (p.ret_3y - p.spy_ret_3y).values[tr])

    rows = []
    keys = list(GRID)
    for combo in itertools.product(*GRID.values()):
        cfg = dict(M.CONFIG_UNTUNED)
        cfg.update(dict(zip(keys, combo)))
        le = log_err(M.value(p, cfg), p.mktcap.values)
        ic = spearman(le[tr], (p.ret_3y - p.spy_ret_3y).values[tr])
        rows.append({**dict(zip(keys, combo)), "train_med_abs": np.median(np.abs(le[tr])),
                     "train_ic": ic})
    grid = pd.DataFrame(rows).sort_values("train_med_abs")
    grid.to_csv(os.path.join(RES, "grid_search.csv"), index=False)
    allowed = grid[grid.train_ic >= base_ic - 0.02]
    best = allowed.iloc[0]
    cfg_t = dict(M.CONFIG_UNTUNED)
    cfg_t.update({k: (best[k].item() if hasattr(best[k], "item") else best[k]) for k in keys})
    tuned = log_err(M.value(p, cfg_t), p.mktcap.values)
    v2 = log_err(M.value(p, M.CONFIG_V2), p.mktcap.values)
    cfg_v2_dcf = dict(M.CONFIG_V2, fallback=None)
    v2_dcf = log_err(M.value(p, cfg_v2_dcf), p.mktcap.values)

    # naive pricing baselines (Damodaran industry multiples that January)
    b_sales = log_err(M.pricing_baseline(p, "ev_sales"), p.mktcap.values)
    b_ebitda = log_err(M.pricing_baseline(p, "ev_ebitda"), p.mktcap.values)

    out = []
    for name, mask in S.items():
        m = mask.values
        for label, le in [("Untuned (Damodaran defaults)", base), ("Tuned", tuned),
                          ("v2 (research + audit)", v2), ("v2 DCF only (no fallback)", v2_dcf),
                          ("Baseline: industry EV/Sales", b_sales),
                          ("Baseline: industry EV/EBITDA", b_ebitda)]:
            out.append({"set": name, "model": label, **metrics(le[m], p[m])})
    res = pd.DataFrame(out)
    res.to_csv(os.path.join(RES, "metrics.csv"), index=False)

    per = p[["ticker", "date", "year", "sector", "industry", "mktcap"]].copy()
    per["value_untuned"] = M.value(p, M.CONFIG_UNTUNED)
    per["value_tuned"] = M.value(p, cfg_t)
    per["value_v2"] = M.value(p, M.CONFIG_V2)
    per["log_err_untuned"], per["log_err_tuned"], per["log_err_v2"] = base, tuned, v2
    per["log_err_v2_dcf"] = v2_dcf
    per["log_err_ev_sales"] = b_sales
    per["set"] = "TRAIN"
    for name, mask in list(S.items())[1:4] + [list(S.items())[5]]:
        per.loc[mask.values, "set"] = name
    per["excess_ret_3y"] = (p.ret_3y - p.spy_ret_3y).values
    per["excess_ret_1y"] = (p.ret_1y - p.spy_ret_1y).values
    per.to_csv(os.path.join(RES, "valuations.csv"), index=False)

    # sector breakdown on all test rows
    test = ~S["TRAIN"].values
    sec = per[test].groupby("sector").agg(
        n=("ticker", "size"),
        untuned=("log_err_untuned", lambda x: np.median(np.abs(x))),
        tuned=("log_err_tuned", lambda x: np.median(np.abs(x))),
        v2=("log_err_v2", lambda x: np.median(np.abs(x))),
        v2_bias=("log_err_v2", "median"))
    sec.to_csv(os.path.join(RES, "sector_breakdown_test.csv"))

    json.dump({"untuned": M.CONFIG_UNTUNED, "tuned": cfg_t, "v2": M.CONFIG_V2,
               "v2_fallback_rows": int(np.sum((M.value(p, cfg_v2_dcf) <= 0) & (M.value(p, M.CONFIG_V2) > 0))), "untuned_train_ic": base_ic,
               "grid_size": len(grid)}, open(os.path.join(RES, "configs.json"), "w"), indent=1)
    pd.set_option("display.width", 220)
    print(json.dumps(cfg_t, indent=1))
    print(grid.head(10).to_string())
    print(res.round(3).to_string())
    print(sec.round(3))


if __name__ == "__main__":
    main()
