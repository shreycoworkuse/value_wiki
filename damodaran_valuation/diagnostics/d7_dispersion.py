"""7. What explains dispersion? Fixed-effect variance shares and characteristic regressions."""
from common import *
s, p = load()
nu = ~p.utility.values
def r2(y, X):
    X = np.column_stack([np.ones(len(y)), X]); b, *_ = np.linalg.lstsq(X, y, rcond=None)
    return 1 - np.var(y - X @ b) / np.var(y), b
REC = dict(UNT); REC.update(tax_conv=False, roic_k=0.5, cyc_norm=False)
ref_fix = np.where(p.ticker.isin(["MPC", "VLO", "PSX"]), p.firm_s2c, np.nan)
for nm, v in (("untuned", value_ext(p, UNT)), ("REC", value_ext(p, REC, mroic_floor=True, s2c_override=ref_fix))):
    l = log_err(v, p.mktcap.values)
    m = nu & (l > -4.6)
    y = np.clip(l[m], -2.5, 2.5); q = p[m]
    out = {}
    for fe in ("ticker", "year", "sector"):
        D = pd.get_dummies(q[fe], drop_first=True).values.astype(float)
        out[fe + " FE R2"] = r2(y, D)[0]
    D = np.column_stack([pd.get_dummies(q.ticker, drop_first=True).values, pd.get_dummies(q.year, drop_first=True).values]).astype(float)
    out["ticker+year FE R2"] = r2(y, D)[0]
    X = np.column_stack([np.nan_to_num(q.roic_now.clip(-0.5, 1)), q.margin_now.clip(-0.5, 1), np.nan_to_num(q.g_hist),
                         q.wacc, q.t_eff, np.log(q.mktcap)])
    rr, b = r2(y, X)
    out["chars R2 (roic,margin,g_hist,wacc,t_eff,log mcap)"] = rr
    print(nm, "n=%d sd=%.3f" % (m.sum(), y.std()), {k: round(v_, 3) for k, v_ in out.items()})
    print("   coefs const,roic,margin,g_hist,wacc,t_eff,logmcap:", np.round(b, 3))
    # market EV/NOPAT vs model
    nopat = np.where(q.ebit > 0, q.ebit * (1 - q.t_eff), np.nan)
    ev_mkt = q.mktcap + q.debt + q.lease_debt + q.minority - q.cash - q.equity_inv
    print("   median market EV/NOPAT %.1f; spearman(EV/NOPAT, log err) %.3f; spearman(roic, log err) %.3f" % (
        np.nanmedian(ev_mkt / nopat), spearmanr(ev_mkt / nopat, y), spearmanr(q.roic_now, y)))
# year-level bias vs rf and ERP
l = log_err(value_ext(p, UNT), p.mktcap.values)
Y = pd.DataFrame({"year": p.year, "l": l, "rf": p.rf, "erp": p.erp})[nu].groupby("year").agg(bias=("l", "median"), rf=("rf", "median"), erp=("erp", "median"))
print(Y.round(3).to_string()); print("corr(year bias, rf)", np.corrcoef(Y.bias, Y.rf)[0, 1].round(2), "corr(year bias, erp)", np.corrcoef(Y.bias, Y.erp)[0, 1].round(2))
# model vs market EV/NOPAT multiple
d = decompose(p, UNT)
nopat = np.where(p.ebit > 0, p.ebit * (1 - p.t_eff), np.nan)
ev_mkt = p.mktcap + p.debt + p.lease_debt + p.minority - p.cash - p.equity_inv
ev_mod = d["pv_fcff"] + d["pv_tv"]
m = nu & np.isfinite(nopat)
mk, md = (ev_mkt / nopat)[m], (ev_mod / nopat)[m]
print("EV/NOPAT market: p10 %.1f p50 %.1f p90 %.1f | model untuned: p10 %.1f p50 %.1f p90 %.1f" % (
    *np.nanpercentile(mk, [10, 50, 90]), *np.nanpercentile(md, [10, 50, 90])))
print("IQR of log multiple: market %.2f model %.2f; spearman(market mult, model mult) %.3f" % (
    np.subtract(*np.nanpercentile(np.log(mk[mk > 0]), [75, 25])), np.subtract(*np.nanpercentile(np.log(md[md > 0]), [75, 25])), spearmanr(mk, md)))
print("untuned TV multiple of NOPAT_11 = 1/WACC_T: median %.1f" % np.median(1 / d["wacc_T"][nu]))
