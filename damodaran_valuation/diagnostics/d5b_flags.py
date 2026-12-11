"""5b. Systematic flags: stale EBIT, value-destroying growth, M&A/spin-driven history, refiner mapping."""
from common import *
pd.set_option("display.width", 250)
s, p = load()
d = decompose(p, UNT); L = le(p, UNT); Lt = le(p, TUN)
nu = ~p.utility.values
lag = (pd.to_datetime(s.revenue_end) - pd.to_datetime(s.ebit_end)).dt.days
print("EBIT period older than revenue period by >100 days:", (lag > 100).sum(), "rows;",
      s.loc[lag > 100].ticker.value_counts().to_dict())
print("  median untuned log err on those:", np.median(L[(lag > 100).values]).round(3))
print("ebit_src fallback rows (pretax+interest / NI+tax+int):", (s.ebit_src != "OperatingIncomeLoss").sum(),
      s.loc[s.ebit_src != "OperatingIncomeLoss"].ticker.value_counts().head(20).to_dict())
print("  of which margin_hist NaN (no EBIT history):", np.isnan(p.margin_hist[s.ebit_src != "OperatingIncomeLoss"]).sum())
mroic = d["margins"][:, 0] * (1 - p.t_eff.values) * d["s2c"]
destroy = nu & (d["g_high"] > p.rf.values + 0.01) & (mroic < p.wacc.values)
print("\nrows where growth > rf+1pp but marginal ROIC on new capital (margin*(1-t)*S2C) < WACC:",
      destroy.sum(), "of", nu.sum())
for nm, m in (("value-destroying growth", destroy), ("others", nu & ~destroy)):
    print(f"  {nm:25s} n={m.sum():4d} bias {np.median(L[m]):+.3f} med|le| {np.median(np.abs(L[m])):.3f} "
          f"tuned bias {np.median(Lt[m]):+.3f} med|le| {np.median(np.abs(Lt[m])):.3f}  share floored {(L[m] < -4.6).mean():.2f}")
print("explicit-period marginal ROIC median", np.median(mroic[nu]).round(3), "vs current ROIC median",
      np.nanmedian(p.roic_now[nu]).round(3), "vs WACC", np.median(p.wacc[nu]).round(3))
print("share of rows with marginal ROIC < WACC:", np.mean(mroic[nu] < p.wacc.values[nu]).round(3))
# firm vs industry s2c: inconsistency between ROIC level and incremental ROIC
print("firm s2c / industry s2c median:", np.nanmedian(p.firm_s2c[nu] / p.ind_s2c[nu]).round(3))
# floored rows breakdown
fl = nu & (L < -4.6)
print("\nfloored rows (V<=1% mcap):", fl.sum(), "-> PV(yrs1-10)<0:", (d["pv_fcff"][fl] < 0).sum(),
      " TV<0:", (d["pv_tv"][fl] < 0).sum(), " op assets < net debt:", ((d["pv_fcff"] + d["pv_tv"] + d["nonop"])[fl] <= 0).sum())
print("share of floored rows that are 'value-destroying growth':", destroy[fl].mean().round(2))
# contribution of floored rows to metrics
nf = nu & ~fl
print("non-utility med|le| all %.3f, excluding floored %.3f; bias all %+.3f excl %+.3f" % (
    np.median(np.abs(L[nu])), np.median(np.abs(L[nf])), np.median(L[nu]), np.median(L[nf])))
# refiners
ref = p.ticker.isin(["MPC", "VLO", "PSX"]).values
print("\nrefiners (mapped to 'Oil/Gas Distribution'): industry S2C median %.2f vs firm S2C %.2f; ind margin %.3f vs firm %.3f; untuned bias %+.2f tuned %+.2f" % (
    np.median(p.ind_s2c[ref]), np.nanmedian(p.firm_s2c[ref]), np.median(p.ind_margin[ref]), np.median(p.margin_now[ref]),
    np.median(L[ref]), np.median(Lt[ref])))
# t_eff == 0 rows
z = nu & (p.t_eff.values == 0)
print("rows with t_eff==0 (tax benefit):", z.sum(), "bias", np.median(L[z]).round(3))
