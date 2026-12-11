"""5. Worst rows by |log error| (untuned) with diagnostics."""
from common import *
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 60)
s, p = load()
d = decompose(p, UNT)
L = le(p, UNT); Lt = le(p, TUN)
W = pd.DataFrame({"ticker": p.ticker, "date": p.date.str[:4], "sector": p.sector, "le": L, "le_tuned": Lt,
                  "mcap_bn": p.mktcap / 1e9, "V_bn": M.value(p, UNT) / 1e9, "rev_bn": p.revenue / 1e9,
                  "ebit_rep_bn": p.ebit_reported / 1e9, "m_now": p.margin_now, "m_hist": p.margin_hist,
                  "cyc": p.cyclical, "g_hist": p.g_hist, "s2c": d["s2c"], "wacc": p.wacc, "t_eff": p.t_eff,
                  "pv10_bn": d["pv_fcff"] / 1e9, "pvtv_bn": d["pv_tv"] / 1e9, "nonop_bn": d["nonop"] / 1e9,
                  "debt_bn": p.debt / 1e9, "lease_bn": p.lease_debt / 1e9, "cash_bn": p.cash / 1e9,
                  "rnd_adj_bn": p.rnd_adj / 1e9, "ebit_src": s.ebit_src, "sh_src": s.shares_src,
                  "sh_vs_eps": s.shares / s.eps_implied_shares, "rev_end": s.revenue_end, "ebit_end": s.ebit_end,
                  "ev_sales_le": np.log(np.maximum(M.pricing_baseline(p), .01 * p.mktcap) / p.mktcap)})
W["abs"] = W["le"].abs()
w = W.sort_values("abs", ascending=False).head(15)
print(w.drop(columns="abs").round(3).to_string())
W.to_csv("all_rows_diag.csv", index=False)
# overall data checks
print("\n== data sanity flags (all rows) ==")
print("ebit source counts:", s.ebit_src.value_counts().to_dict())
print("shares source counts:", s.shares_src.value_counts().to_dict())
print("rows |shares/eps_implied - 1| > 15%:", (np.abs(W.sh_vs_eps - 1) > .15).sum())
print("rows ebit_end != revenue_end:", (s.ebit_end != s.revenue_end).sum())
print("rows where revenue y/y jump >60% or < -40% vs prior snapshot:")
pp = W.sort_values(["ticker", "date"]).copy(); pp["rev_chg"] = pp.groupby("ticker").rev_bn.pct_change()
print(pp[(pp.rev_chg > .6) | (pp.rev_chg < -.4)][["ticker", "date", "rev_bn", "rev_chg", "le"]].round(3).to_string())
print("rows with negative V (floored):", (W.V_bn <= 0).sum(), W[W.V_bn <= 0].ticker.value_counts().to_dict())
print("rows where |nonop| > 50% of mcap:", (np.abs(W.nonop_bn) > .5 * W.mcap_bn).sum())
# mktcap jumps
pp["mc_chg"] = pp.groupby("ticker").mcap_bn.pct_change()
print("mcap y/y jumps >150% or < -60%:")
print(pp[(pp.mc_chg > 1.5) | (pp.mc_chg < -.6)][["ticker", "date", "mcap_bn", "mc_chg", "sh_src", "le"]].round(3).to_string())
# worst tickers (average)
print(W.groupby("ticker").agg(n=("le", "size"), bias=("le", "median"), mabs=("abs", "median")).sort_values("mabs", ascending=False).head(15).round(3).to_string())
