"""4. Cost of capital diagnostics."""
from common import *
s, p = load()
nu = ~p.utility.values
q = p[nu]
print("WACC (yrs1-5) distribution:", q.wacc.describe(percentiles=[.1, .25, .5, .75, .9]).round(4).to_dict())
wT = q.rf + q.erp
print("terminal WACC rf+ERP:", wT.describe(percentiles=[.1, .5, .9]).round(4).to_dict())
print(pd.DataFrame({"year": q.year, "rf": q.rf, "erp": q.erp, "wacc": q.wacc, "wT": wT}).groupby("year").median().round(4).to_string())
print(pd.DataFrame({"sector": q.sector, "wacc": q.wacc, "beta_u": q.ind_beta_u, "beta_l": q.beta_l}).groupby("sector").median().round(3).to_string())
base = le(p, UNT)[nu]
# (a) uniform shift of wacc0 and terminal
print("\n(a) uniform shift of WACC (initial and terminal, terminal via ERP):")
res = []
for dlt in np.arange(-0.03, 0.0151, 0.0025):
    pm = p.copy(); pm["wacc"] = p.wacc + dlt; pm["erp"] = p.erp + dlt
    for name, cfg in (("untuned", UNT), ("tuned", TUN)):
        l = le(pm, cfg)[nu]; S = summ(l); res.append(dict(cfg=name, shift=round(dlt, 4), med_abs=S["med_abs"], bias=S["bias"]))
R = pd.DataFrame(res)
print(R.pivot(index="shift", columns="cfg", values=["med_abs", "bias"]).round(3).to_string())
# (b) one constant WACC for every firm-year (initial = terminal = W)
print("\n(b) constant WACC W for all rows (initial and terminal):")
res = []
for W in np.arange(0.05, 0.1001, 0.0025):
    pm = p.copy(); pm["wacc"] = W; pm["erp"] = W - p.rf
    for name, cfg in (("untuned", UNT), ("tuned", TUN)):
        l = le(pm, cfg)[nu]; S = summ(l); res.append(dict(cfg=name, W=round(W, 4), med_abs=S["med_abs"], bias=S["bias"]))
R = pd.DataFrame(res)
print(R.pivot(index="W", columns="cfg", values=["med_abs", "bias"]).round(3).to_string())
# (c) per-year optimal shift (does a time-varying error in rf/ERP explain bias?)
print("\n(c) by year: untuned bias and bias-zeroing uniform shift")
imp = pd.read_csv("implied_levers_untuned.csv")
imp["year"] = imp.date.str[:4].astype(int)
print(imp.groupby("year").agg(bias=("le", "median"), implied_shift=("WACC shift (pp, initial+terminal)|implied_b", "median")).round(3).to_string())
# (d) terminal WACC only: firm WACC kept to terminal
c = dict(UNT); c["term_wacc"] = "firm"; l = le(p, c)[nu]; print("\nterm_wacc=firm (no move to rf+ERP):", {k: round(v, 3) for k, v in summ(l).items()})
# (e) rf floor/normalized: rf=max(rf, 3.5%) in growth & discount? (Damodaran 'normalized rf' variant)
