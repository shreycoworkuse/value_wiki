"""3. Effective vs marginal tax and value impact."""
from common import *
s, p = load()
nu = ~p.utility.values
raw_eff = (s.tax / s.pretax).where(s.pretax > 0)
T = pd.DataFrame({"year": p.year, "sector": p.sector, "t_marg": p.t_marg, "t_eff_used": p.t_eff,
                  "t_eff_raw": raw_eff, "pretax_missing": s.pretax.isna(), "tax_missing": s.tax.isna()})[nu]
print("raw effective tax (tax/pretax, pretax>0) by period:")
T["period"] = np.where(T.year < 2018, "2012-17 (t_m=40%)", "2018-23 (t_m=25%)")
print(T.groupby("period").agg(n=("year", "size"), raw_eff_med=("t_eff_raw", "median"),
      raw_p25=("t_eff_raw", lambda x: x.quantile(.25)), raw_p75=("t_eff_raw", lambda x: x.quantile(.75)),
      used_med=("t_eff_used", "median"), share_raw_gt_marg=("t_eff_raw", lambda x: np.nan),
      pretax_missing=("pretax_missing", "mean")).round(3))
for per, g in T.groupby("period"):
    print(per, "share raw eff > marginal:", np.round((g.t_eff_raw > g.t_marg).mean(), 3),
          "| share t_eff defaulted to marginal (pretax missing/<=0):", np.round(g.t_eff_raw.isna().mean(), 3))
print(T.groupby("year").t_eff_raw.median().round(3).to_dict())
print(T.groupby("sector").t_eff_used.median().round(3).to_dict())
# value impact
base = le(p, UNT)
def run(name, cfg, pm=None):
    l = le(pm if pm is not None else p, cfg)
    dlt = (l - base)[nu]
    S = summ(l[nu]); print(f"{name:55s} med|le| {S['med_abs']:.3f} bias {S['bias']:+.3f} | median dlog V {np.median(dlt):+.3f} "
                          f"pre-2018 {np.median(dlt[p.year.values[nu] < 2018]):+.3f} post {np.median(dlt[p.year.values[nu] >= 2018]):+.3f}")
    return l
print("\nnon-utility rows; untuned baseline:"); run("untuned", UNT)
c = dict(UNT); c["tax_conv"] = False; run("hold effective tax throughout (tax_conv=False)", c)
# effective tax recomputed with 3y average? not available -> use statutory-ish 'cash-like' scenario:
q = p.copy(); q["t_marg"] = np.where(p.year < 2018, 0.35, 0.21); c = dict(UNT)
run("marginal = federal statutory only (35%/21%), converge", c, q)
q = p.copy(); q["t_marg"] = q.t_eff; run("t_marg := t_eff (also in WACC relevering? no - WACC fixed)", c, q)
# tax in WACC: p.wacc computed in prepare with t_marg (not touched above). Note: q.wacc unchanged.
q = p.copy(); q["t_eff"] = np.where(p.year < 2018, 0.26, 0.17); q["t_marg"] = q["t_eff"]
run("flat 'cash-tax' proxy 26% pre-2018 / 17% post", dict(UNT), q)
