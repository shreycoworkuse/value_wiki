"""2. Forecast inputs vs realized outcomes from later snapshots (same ticker)."""
from common import *
s, p = load()
cfg = dict(UNT)
d = decompose(p, cfg)
dt = decompose(p, TUN)
p = p.copy()
p["ic"] = p.invested_capital
p["ic_xl"] = p.invested_capital - p.lease_debt  # ex leases (ASC 842 break in 2019)
p["nopat0"] = np.where(p.ebit > 0, p.ebit * (1 - p.t_eff), p.ebit)
key = p.set_index(["ticker", "year"])
def fut(col, h):
    idx = list(zip(p.ticker, p.year + h))
    return key[col].reindex(idx).values
R = pd.DataFrame({"ticker": p.ticker, "year": p.year, "sector": p.sector, "util": p.utility})
R["g_fc"] = d["g_high"]
R["rev3"] = fut("revenue", 3)
R["g_real3"] = (R.rev3 / p.revenue.values) ** (1 / 3) - 1
# margins
mf = d["margins"][:, :3].mean(axis=1)  # untuned forecast yrs1-3
R["m_fc_unt"] = mf
R["m_fc_tun"] = dt["margins"][:, :3].mean(axis=1)
R["m_ind"] = p.ind_margin.values
R["m_now"] = p.margin_now.values
R["m_hist5"] = p.margin_hist.values
R["m_real3"] = np.nanmean(np.vstack([fut("margin_now", h) for h in (1, 2, 3)]), axis=0)
cnt = np.sum(np.isfinite(np.vstack([fut("margin_now", h) for h in (1, 2, 3)])), axis=0)
R.loc[cnt < 3, "m_real3"] = np.nan
# capital
for c in ("ic", "ic_xl"):
    R["d" + c] = fut(c, 3) - p[c].values
R["drev"] = R.rev3 - p.revenue.values
R["s2c_ind"] = p.ind_s2c.values; R["s2c_firm"] = p.firm_s2c.values
nop_f = np.vstack([fut("nopat0", h) for h in (1, 2, 3)])
R["nopat_sum3"] = nop_f.sum(axis=0)
R["rr_real"] = R.dic / R.nopat_sum3
R["rr_real_xl"] = R.dic_xl / R.nopat_sum3
R["rr_fc"] = d["reinv"][:, :3].sum(1) / d["nopat"][:, :3].sum(1)
R["rr_fc_tun"] = dt["reinv"][:, :3].sum(1) / dt["nopat"][:, :3].sum(1)
R["roic_now"] = p.roic_now.values
R["roic_real3"] = np.nanmean(np.vstack([fut("roic_now", h) for h in (1, 2, 3)]), axis=0)
R["lerr"] = le(p, cfg)
R.to_csv("forecast_vs_realized.csv", index=False)

A = R[~R.util & R.g_real3.notna()].copy()
print("rows with 3y-ahead data (non-utility):", len(A))
def fe(name, fc, real):
    e = (fc - real).dropna()
    print(f"{name:42s} n={len(e):4d} median fc {fc[e.index].median():.4f} real {real[e.index].median():.4f} "
          f"bias(med fc-real) {e.median():+.4f} mean {e.mean():+.4f} MAE {e.abs().median():.4f}")
print("\n== revenue growth (annual) ==")
fe("5y hist CAGR (capped) vs realized 3y", A.g_fc, A.g_real3)
fe("riskfree vs realized 3y", pd.Series(p.rf.values, index=R.index)[A.index], A.g_real3)
fe("50/50 blend hist & rf", 0.5 * A.g_fc + 0.5 * pd.Series(p.rf.values, index=R.index)[A.index], A.g_real3)
print("corr(hist, realized) spearman", spearmanr(A.g_fc, A.g_real3))
# optimal shrink: regress realized on forecast
x, y = A.g_fc.values, A.g_real3.values
b = np.polyfit(x, y, 1); print("OLS realized = %.3f + %.3f * hist" % (b[1], b[0]))
print("\n== operating margin (avg yrs 1-3, lease/R&D-adjusted) ==")
B = R[~R.util & R.m_real3.notna()]
fe("untuned forecast (current; cyc=5y avg)", B.m_fc_unt, B.m_real3)
fe("tuned forecast (50/50 industry)", B.m_fc_tun, B.m_real3)
fe("current margin", B.m_now, B.m_real3)
fe("industry margin (3y)", B.m_ind, B.m_real3)
fe("firm 5y avg margin", B.m_hist5, B.m_real3)
print("firm margin above industry: share", (B.m_now > B.m_ind).mean().round(3),
      "| of those, realized-current median", (B.m_real3 - B.m_now)[B.m_now > B.m_ind].median().round(4),
      "| realized-industry", (B.m_real3 - B.m_ind)[B.m_now > B.m_ind].median().round(4))
print("\n== sales-to-capital / reinvestment (3y window) ==")
C = R[~R.util & R.dic.notna()]
for c in ("dic", "dic_xl"):
    pooled = C.drev.sum() / C[c].sum()
    pos = C[(C.drev > 0)]
    print(f"{c}: pooled marginal dRev/dIC = {pooled:.2f}; median dIC/dRev (rows dRev>0) = {(pos[c] / pos.drev).median():.3f} "
          f"vs median 1/ind_s2c = {(1 / pos.s2c_ind).median():.3f}, 1/firm_s2c = {(1 / pos.s2c_firm).median():.3f}")
    print(f"     share of rows where dIC<0 though dRev>0: {(pos[c] < 0).mean():.2f}")
print("median industry s2c %.2f, firm s2c %.2f" % (C.s2c_ind.median(), C.s2c_firm.median()))
by = C.groupby("sector").apply(lambda g: pd.Series({
    "ind_s2c": g.s2c_ind.median(), "firm_s2c": g.s2c_firm.median(),
    "pooled_marg_s2c": g.drev.sum() / g.dic.sum(), "pooled_marg_s2c_xl": g.drev.sum() / g.dic_xl.sum(),
    "rr_fc_med": g.rr_fc.median(), "rr_real_med": g.rr_real.median(), "rr_real_xl_med": g.rr_real_xl.median(),
    "g_fc": g.g_fc.median(), "g_real3": g.g_real3.median()}), include_groups=False)
print(by.round(3).to_string())
fe("reinvestment rate untuned (yrs1-3) vs realized dIC/NOPAT", C.rr_fc, C.rr_real)
fe("reinvestment rate untuned vs realized ex-lease", C.rr_fc, C.rr_real_xl)
fe("reinvestment rate tuned vs realized ex-lease", C.rr_fc_tun, C.rr_real_xl)
print("\n== ROIC ==")
D = R[~R.util & R.roic_real3.notna()]
fe("current ROIC vs realized yrs1-3 avg", D.roic_now, D.roic_real3)
print("median current ROIC", D.roic_now.median().round(3), "share ROIC> 15%", (D.roic_now > .15).mean().round(2))
# sector table for growth / margin
T = R[~R.util].groupby("sector").agg(g_fc=("g_fc", "median"), g_real3=("g_real3", "median"),
                                     m_fc=("m_fc_unt", "median"), m_real3=("m_real3", "median"),
                                     m_ind=("m_ind", "median"))
print(T.round(3).to_string())
# error vs growth forecast error
A2 = A.assign(gerr=A.g_fc - A.g_real3)
print("spearman(log err, growth fc error)", spearmanr(A2.lerr, A2.gerr))
B2 = B.assign(merr=B.m_fc_unt - B.m_real3)
print("spearman(log err, margin fc error)", spearmanr(B2.lerr, B2.merr))

print("\n== long-horizon persistence: ROIC and growth h years ahead ==")
wT = p.rf.values + p.erp.values
for h in (3, 5, 8, 10):
    rf_ = fut("roic_now", h); rv = fut("revenue", h)
    m = ~p.utility.values & np.isfinite(rf_)
    ex_now = p.roic_now.values[m] - wT[m]; ex_h = rf_[m] - wT[m]
    # model's cumulative revenue growth to year h vs realized
    model_cum = d["rev"][:, h - 1] / p.revenue.values
    real_cum = rv / p.revenue.values
    mm = m & np.isfinite(real_cum)
    print(f"h={h:2d} n={m.sum():4d}: median excess ROIC now {np.nanmedian(ex_now):.3f} -> at t+h {np.nanmedian(ex_h):.3f}; "
          f"share ROIC_t+h > WACC_T: {np.mean(ex_h > 0):.2f}; spearman(now,t+h) {spearmanr(ex_now, ex_h)}; "
          f"rev CAGR model {np.median(model_cum[mm] ** (1 / h) - 1):.3f} realized {np.median(real_cum[mm] ** (1 / h) - 1):.3f}")
