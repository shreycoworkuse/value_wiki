"""6. Quick in-sample experiments (NOT out-of-sample; see overfitting warning)."""
from common import *
from universe import TRAIN_YEARS, is_test_ticker
pd.set_option("display.width", 250)
s, p = load()
train = (p.year.isin(list(TRAIN_YEARS)) & ~p.ticker.map(is_test_ticker)).values
nu = ~p.utility.values
mc = p.mktcap.values
def ev(v):
    l = log_err(v, mc)
    a = summ(l)
    return dict(all_med_abs=a["med_abs"], all_bias=a["bias"], w25=a["w25"], floored=int((l < -4.6).sum()),
                train=np.median(np.abs(l[train])), test=np.median(np.abs(l[~train])),
                nonutil_med_abs=np.median(np.abs(l[nu])), test_bias=np.median(l[~train]))
def C(base, **kw):
    c = dict(base); c.update(kw); return c
ref_fix = np.where(p.ticker.isin(["MPC", "VLO", "PSX"]), p.firm_s2c, np.nan)
pm1 = p.copy(); pm1["wacc"] = p.wacc - 0.01; pm1["erp"] = p.erp - 0.01
res = {}
U = UNT
res["U0 untuned (baseline)"] = ev(value_ext(p, U))
res["T0 tuned (repo)"] = ev(value_ext(p, TUN))
res["U1 hold effective tax (tax_conv off)"] = ev(value_ext(p, C(U, tax_conv=False)))
res["U2 ROIC_T = WACC_T + 50% current excess"] = ev(value_ext(p, C(U, roic_k=0.5)))
res["U3 ROIC_T = current ROIC (no fade)"] = ev(value_ext(p, C(U, roic_k=1.0)))
res["U4 terminal g = rf+1pp (ROIC_T=WACC)"] = ev(value_ext(p, C(U, g_add=0.01)))
res["U5 terminal g = rf+1pp, ROIC_T=current"] = ev(value_ext(p, C(U, g_add=0.01, roic_k=1.0)))
res["U6 S2C = max(firm, industry)"] = ev(value_ext(p, C(U, s2c="max")))
res["U7 S2C floor: marginal ROIC >= WACC_T"] = ev(value_ext(p, U, mroic_floor=True))
res["U8 refiners: firm S2C (mapping fix)"] = ev(value_ext(p, U, s2c_override=ref_fix))
res["U9 target margin 50/50 industry"] = ev(value_ext(p, C(U, m_weight=0.5)))
res["U10 50/50 only if below industry"] = ev(value_ext(p, C(U, m_weight=0.5), margin_keep_above_ind=True))
res["U11 cyclical normalisation off"] = ev(value_ext(p, C(U, cyc_norm=False)))
res["U12 growth 50/50 hist & rf"] = ev(value_ext(p, C(U, g_weight=0.5)))
res["U13 15-yr horizon (5 high + 10 fade)"] = ev(value_ext(p, U, N=15))
res["U14 15-yr horizon (10 high + 5 fade)"] = ev(value_ext(p, C(U, hg_years=10), N=15))
res["U15 WACC -1pp (initial & terminal)"] = ev(value_ext(pm1, U))
res["U16 terminal WACC = firm WACC"] = ev(value_ext(p, C(U, term_wacc="firm")))
R1 = pd.DataFrame(res).T
print("== one-at-a-time from UNTUNED (all 1240 rows unless noted) ==")
print(R1.round(3).to_string())

# cumulative build
steps = []
c = dict(U); kw = {}
steps.append(("untuned", c.copy(), dict(kw)))
c["tax_conv"] = False; steps.append(("+ hold effective tax", c.copy(), dict(kw)))
kw["mroic_floor"] = True; steps.append(("+ S2C floor (mROIC>=WACC_T)", c.copy(), dict(kw)))
kw["s2c_override"] = ref_fix; steps.append(("+ refiner S2C fix", c.copy(), dict(kw)))
c["roic_k"] = 0.5; steps.append(("+ ROIC_T keeps 50% excess", c.copy(), dict(kw)))
c["cyc_norm"] = False; steps.append(("+ cyclical norm off", c.copy(), dict(kw)))
kw["N"] = 15; steps.append(("+ 15-yr horizon", c.copy(), dict(kw)))
c["roic_k"] = 1.0; steps.append(("+ ROIC_T = current ROIC", c.copy(), dict(kw)))
rows = {}
for nm, cc, kk in steps:
    rows[nm] = ev(value_ext(p, cc, **kk))
print("\n== cumulative build (order matters; in-sample) ==")
print(pd.DataFrame(rows).T.round(3).to_string())

# leave-one-out from a 'recommended' package
REC = C(U, tax_conv=False, roic_k=0.5, cyc_norm=False)
RK = dict(mroic_floor=True, s2c_override=ref_fix)
base_rec = ev(value_ext(p, REC, **RK))
loo = {"REC (tax hold, ROIC_T 50%, mROIC floor, refiner fix, cyc off)": base_rec}
loo["  - without tax hold"] = ev(value_ext(p, C(REC, tax_conv=True), **RK))
loo["  - without ROIC_T 50%"] = ev(value_ext(p, C(REC, roic_k=0.0), **RK))
loo["  - without mROIC floor"] = ev(value_ext(p, REC, s2c_override=ref_fix))
loo["  - without refiner fix"] = ev(value_ext(p, REC, mroic_floor=True))
loo["  - with cyc norm on"] = ev(value_ext(p, C(REC, cyc_norm=True), **RK))
loo["  + S2C max(firm,ind)"] = ev(value_ext(p, C(REC, s2c="max"), **RK))
loo["  + 50/50 margin if below industry"] = ev(value_ext(p, C(REC, m_weight=0.5), margin_keep_above_ind=True, **RK))
loo["  + tuned margin rule 50/50 for all"] = ev(value_ext(p, C(REC, m_weight=0.5), **RK))
print("\n== package and leave-one-out ==")
print(pd.DataFrame(loo).T.round(3).to_string())

# ---- perfect foresight (oracle) attribution on rows with 3y future
F = pd.read_csv("forecast_vs_realized.csv")
has = F.g_real3.notna().values & F.m_real3.notna().values
g_or = np.where(has, F.g_real3.values, np.nan)
m_or = np.where(has, F.m_real3.values, np.nan)
r_or = np.where(has, F.roic_real3.values, np.nan)
sub = has
def ev_sub(v, mask=sub):
    l = log_err(v, mc)[mask]; return dict(n=int(mask.sum()), med_abs=np.median(np.abs(l)), bias=np.median(l),
                                         sd=np.std(np.clip(l, -2, 2)), iqr=np.subtract(*np.percentile(l, [75, 25])))
orc = {}
for nm, cc, kk in [("untuned", U, {}), ("REC package", REC, RK)]:
    orc[nm + ": as forecast"] = ev_sub(value_ext(p, cc, **kk))
    orc[nm + ": oracle growth yrs1-5 (realized 3y CAGR)"] = ev_sub(value_ext(p, cc, g_override=g_or, **kk))
    orc[nm + ": oracle target margin (realized yrs1-3)"] = ev_sub(value_ext(p, cc, m_target_override=m_or, **kk))
    orc[nm + ": oracle growth + margin"] = ev_sub(value_ext(p, cc, g_override=g_or, m_target_override=m_or, **kk))
    orc[nm + ": oracle growth + margin + ROIC_T=realized ROIC"] = ev_sub(value_ext(p, cc, g_override=g_or, m_target_override=m_or, roic_T_override=r_or, **kk))
print("\n== perfect-foresight attribution (rows with 3y realized data, n=%d) ==" % sub.sum())
print(pd.DataFrame(orc).T.round(3).to_string())
# residual dispersion after bias removal
l_rec = log_err(value_ext(p, REC, **RK), mc)
print("\nREC package: bias-demeaned med|le| (all rows) = %.3f" % np.median(np.abs(l_rec - np.median(l_rec))))
l_u = log_err(value_ext(p, U), mc)
print("untuned: bias-demeaned med|le| (all rows) = %.3f" % np.median(np.abs(l_u - np.median(l_u))))
print("REC by sector:")
print(pd.DataFrame({"sector": p.sector, "unt": l_u, "rec": l_rec}).groupby("sector").agg(
    n=("unt", "size"), unt_abs=("unt", lambda x: np.median(np.abs(x))), rec_abs=("rec", lambda x: np.median(np.abs(x))),
    unt_bias=("unt", "median"), rec_bias=("rec", "median")).round(3).to_string())
