"""Make the combined tuned-vs-untuned chart and the results tables.

Outputs:
  results/tuned_vs_untuned.png   - the one combined chart
  results/bootstrap.csv          - ticker-clustered bootstrap CIs
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")
RES = os.path.join(ROOT, "results")

BLUE, ORANGE, AQUA, GRAY = "#257de0", "#f47230", "#00b894", "#8c8c8c"  # validated categorical slots 1-3
INK, INK2, GRID = "#1f1f1f", "#5c5c5c", "#e6e6e6"


def cluster_bootstrap(df, n=2000, seed=7):
    """Resample tickers (not rows) to respect within-company correlation."""
    rng = np.random.default_rng(seed)
    groups = {t: g for t, g in df.groupby("ticker")}
    tickers = np.array(list(groups))
    out = []
    for _ in range(n):
        pick = rng.choice(tickers, len(tickers), replace=True)
        d = pd.concat([groups[t] for t in pick])
        u = np.median(np.abs(d.log_err_untuned))
        t = np.median(np.abs(d.log_err_tuned))
        v = np.median(np.abs(d.log_err_v2))
        b = np.median(np.abs(d.log_err_ev_sales))
        out.append((u, t, t - u, v, v - u, v - t, v - b))
    a = np.array(out)
    return {k: (np.percentile(a[:, i], 2.5), np.percentile(a[:, i], 97.5))
            for i, k in enumerate(["untuned", "tuned", "tuned_minus_untuned", "v2", "v2_minus_untuned",
                                   "v2_minus_tuned", "v2_minus_ev_sales"])}


def main():
    v = pd.read_csv(os.path.join(RES, "valuations.csv"))
    m = pd.read_csv(os.path.join(RES, "metrics.csv"))
    fresh = v[v.set.str.startswith("FRESH")]
    test = v[(v.set != "TRAIN") & ~v.set.str.startswith("FRESH")]

    rows = []
    for name, d in [("ALL TEST", test)] + [(s, v[v.set == s]) for s in v.set.unique()]:
        ci = cluster_bootstrap(d)
        rows.append({"set": name, "tickers": d.ticker.nunique(), "rows": len(d),
                     "untuned 95% CI": f"{ci['untuned'][0]:.3f}–{ci['untuned'][1]:.3f}",
                     "tuned 95% CI": f"{ci['tuned'][0]:.3f}–{ci['tuned'][1]:.3f}",
                     "tuned − untuned 95% CI": f"{ci['tuned_minus_untuned'][0]:+.3f} to {ci['tuned_minus_untuned'][1]:+.3f}",
                     "v2 95% CI": f"{ci['v2'][0]:.3f}–{ci['v2'][1]:.3f}",
                     "v2 − untuned 95% CI": f"{ci['v2_minus_untuned'][0]:+.3f} to {ci['v2_minus_untuned'][1]:+.3f}",
                     "v2 − tuned 95% CI": f"{ci['v2_minus_tuned'][0]:+.3f} to {ci['v2_minus_tuned'][1]:+.3f}",
                     "v2 − EV/Sales 95% CI": f"{ci['v2_minus_ev_sales'][0]:+.3f} to {ci['v2_minus_ev_sales'][1]:+.3f}"})
    boot = pd.DataFrame(rows)
    boot.to_csv(os.path.join(RES, "bootstrap.csv"), index=False)
    print(boot.to_string())

    # ------------------------------------------------------------ chart
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": GRID,
                         "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2})
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13, 6.2), gridspec_kw={"width_ratios": [1.15, 1]})
    fig.patch.set_facecolor("white")

    # left: model value vs market value, held-out rows ($bn, log-log)
    held = pd.concat([test, fresh])
    mc = held.mktcap / 1e9
    floor = 0.01 * mc
    vu = np.maximum(held.value_untuned / 1e9, floor)
    vv = np.maximum(held.value_v2 / 1e9, floor)
    a1.scatter(mc, vu, s=20, color=BLUE, alpha=0.5, edgecolor="white", linewidth=0.6,
               marker="o", label="Untuned v1 (Damodaran defaults)", zorder=2)
    a1.scatter(mc, vv, s=24, color=AQUA, alpha=0.6, edgecolor="white", linewidth=0.6,
               marker="D", label="v2 (research + audit fixes)", zorder=3)
    lo, hi = 1, 6000
    xs = np.array([lo, hi])
    a1.plot(xs, xs, color=INK, lw=1.2, zorder=4)
    a1.fill_between(xs, xs * 0.75, xs * 1.25, color=GRID, alpha=0.7, zorder=1, lw=0)
    a1.text(2400, 2400 * 1.08, "value = market", color=INK, fontsize=9, ha="right", va="bottom", rotation=38)
    a1.text(1.6, 1.6 * 0.70, "±25% band", color=INK2, fontsize=8.5, ha="left", va="top", rotation=38)
    a1.set_xscale("log"), a1.set_yscale("log")
    a1.set_xlim(lo, hi), a1.set_ylim(0.1, hi * 3)
    a1.set_xlabel("Market value of equity on valuation date ($bn, log)")
    a1.set_ylabel("Framework value of equity ($bn, log)")
    a1.set_title("Framework value vs market value — all held-out rows", loc="left", color=INK, fontsize=11.5)
    a1.grid(True, which="major", color=GRID, lw=0.8), a1.set_axisbelow(True)
    for sp in ["top", "right"]:
        a1.spines[sp].set_visible(False)
    a1.legend(loc="upper left", frameon=False, fontsize=9)

    # right: median |log error| by split, untuned vs tuned (+ pricing baseline)
    order = ["TRAIN", "TEST-time (2019-23, seen tickers)", "TEST-ticker (2012-18, unseen tickers)",
             "TEST-both (2019-23, unseen tickers)", "ALL TEST", "FRESH (2024-26, all tickers)"]
    labels = ["Train\n2012-18", "Test:\nlater yrs", "Test:\nunseen\ntickers", "Test:\nboth\nunseen",
              "All test\n2012-23", "Fresh\n2024-26"]
    get = lambda mod: [m[(m.set == s) & (m.model == mod)]["median |log err|"].iloc[0] for s in order]  # noqa: E731
    u, t, b = get("Untuned (Damodaran defaults)"), get("Tuned"), get("Baseline: industry EV/Sales")
    vv2 = get("v2 (research + audit)")
    x = np.arange(len(order))
    w = 0.27
    bu = a2.bar(x - w - 0.02, u, w, color=BLUE, label="Untuned v1")
    bt = a2.bar(x, t, w, color=ORANGE, label="Tuned v1 (grid search)")
    bv = a2.bar(x + w + 0.02, vv2, w, color=AQUA, label="v2 (pre-registered)")
    for bars in (bu, bt, bv):
        for r in bars:
            a2.text(r.get_x() + r.get_width() / 2, r.get_height() + 0.008, f"{r.get_height():.2f}",
                    ha="center", va="bottom", fontsize=7.2, color=INK)
    a2.plot(x, b, color=GRAY, lw=0, marker="_", markersize=26, mew=2.2,
            label="Pricing baseline (industry EV/Sales)")
    a2.set_xticks(x, labels, fontsize=8.8)
    a2.set_ylabel("Median |ln(value / market value)|  — lower is better")
    a2.set_ylim(0, max(u + t + vv2) * 1.25)
    a2.set_title("Error by train / test split", loc="left", color=INK, fontsize=11.5)
    a2.grid(True, axis="y", color=GRID, lw=0.8), a2.set_axisbelow(True)
    for sp in ["top", "right"]:
        a2.spines[sp].set_visible(False)
    a2.legend(loc="upper left", frameon=False, fontsize=9, ncol=1)

    n_t, n_r = held.ticker.nunique(), len(held)
    fig.suptitle("Damodaran-style FCFF framework: untuned, tuned and v2 valuations against market values",
                 x=0.01, ha="left", fontsize=13.5, color=INK, y=0.995)
    fig.text(0.01, 0.005,
             f"Held-out = {n_r} company-years from {n_t} US non-financial large caps, valuation dates 30 June 2012-2026 "
             "(2024-26 = fresh hold-out, never used in design). "
             "Error 0.50 ≈ value 39% below or 65% above market.\n"
             "Model values ≤ 1% of market cap (DCF equity ≤ 0) are drawn at 1% (the diagonal streak bottom-left). "
             "Data: SEC XBRL filings, Yahoo prices, Damodaran datasets.",
             fontsize=8, color=INK2, ha="left")
    fig.tight_layout(rect=(0, 0.05, 1, 0.96))
    path = os.path.join(RES, "tuned_vs_untuned.png")  # name kept for continuity
    fig.savefig(path, dpi=150)
    print("saved", path)


if __name__ == "__main__":
    main()
