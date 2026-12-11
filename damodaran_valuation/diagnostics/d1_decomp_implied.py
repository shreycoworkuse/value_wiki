"""1. TV share decomposition + market-implied single levers (untuned base)."""
import sys
from common import *

s, p = load()
BASE = sys.argv[1] if len(sys.argv) > 1 else "untuned"
cfg = dict(UNT if BASE == "untuned" else TUN)
print("BASE CONFIG:", BASE)
d = decompose(p, cfg)
L = le(p, cfg)
fl = (M.value(p, cfg) < 0.01 * p.mktcap.values)
print("rows floored at 1% mcap:", fl.sum(), "negative equity:", (M.value(p, cfg) <= 0).sum())
nu = ~p.utility.values
opa = d["pv_fcff"] + d["pv_tv"]
tvs = d["pv_tv"] / opa
mkt_ev_op = p.mktcap.values - d["nonop"]  # market-implied operating assets
print("\n== TV share (non-utility rows, opa>0) ==")
m = nu & (opa > 0)
print(pd.Series(tvs[m]).describe(percentiles=[.1, .25, .5, .75, .9]).round(3))
print("PV(yrs1-10)/market-implied op. assets: median", np.median(d["pv_fcff"][m] / mkt_ev_op[m]).round(3))
print("PV(TV)/market-implied op. assets: median", np.median(d["pv_tv"][m] / mkt_ev_op[m]).round(3))
print("Spearman(TV share, log err)", spearmanr(tvs[m], L[m]))
print("Spearman(TV share, |log err|)", spearmanr(tvs[m], np.abs(L[m])))
q = pd.qcut(tvs[m], 5)
t = pd.DataFrame({"q": q, "le": L[m]}).groupby("q", observed=True).le.agg(
    n="size", bias="median", med_abs=lambda x: np.median(np.abs(x)))
print(t.round(3))
# by sector
df = pd.DataFrame({"sector": p.sector[m].values, "tvs": tvs[m], "le": L[m],
                   "pv10_share_mkt": d["pv_fcff"][m] / mkt_ev_op[m]})
print(df.groupby("sector").agg(n=("le", "size"), tv_share=("tvs", "median"),
      pv10_over_mktEV=("pv10_share_mkt", "median"), bias=("le", "median")).round(3))
# rows with negative PV of yrs 1-10
print("rows with PV(yrs1-10)<0:", (d["pv_fcff"][nu] < 0).sum(), "of", nu.sum())

# ---------------- implied levers
def scan(make, grid):
    """make(x)->(p_mod,cfg_mod); returns matrix n x K of V - mcap."""
    out = np.full((len(p), len(grid)), np.nan)
    for k, x in enumerate(grid):
        pm, cm, valid = make(x)
        v = M.value(pm, cm)
        out[:, k] = np.where(valid, v - p.mktcap.values, np.nan)
    return out


def solve(F, grid, base):
    """For each row the root nearest base (linear interp); censor flags."""
    n = F.shape[0]
    res = np.full(n, np.nan); cen = np.array([""] * n, dtype=object)
    G = np.broadcast_to(grid, F.shape) if grid.ndim == 1 else grid
    for i in range(n):
        f = F[i]; g = G[i]
        ok = np.isfinite(f)
        if ok.sum() < 2:
            cen[i] = "na"; continue
        f, g = f[ok], g[ok]
        sc = np.where(np.sign(f[:-1]) * np.sign(f[1:]) <= 0)[0]
        if len(sc) == 0:
            # censored: if V>mcap everywhere -> lever beyond the 'low-value' end
            cen[i] = "V>P all" if f[0] > 0 else "V<P all"
            continue
        roots = [g[j] - f[j] * (g[j + 1] - g[j]) / (f[j + 1] - f[j]) if f[j + 1] != f[j] else g[j] for j in sc]
        res[i] = min(roots, key=lambda r: abs(r - base[i]))
    return res, cen

rf = p.rf.values; wT = rf + p.erp.values
levers = {}
# terminal growth (absolute g)
grid = np.linspace(-0.04, 0.12, 321)
def mk_g(x):
    c = dict(cfg); c["g_add"] = x - rf
    return p, c, (x < wT - 0.0025)
levers["terminal g"] = (mk_g, grid, rf.copy())
def mk_g2(x):
    q = p.copy(); q["roic_now"] = np.maximum(p.roic_now.fillna(0), wT); c = dict(cfg); c["g_add"] = x - rf; c["roic_k"] = 1.0
    return q, c, (x < wT - 0.0025)
levers["terminal g (ROIC_T=current ROIC)"] = (mk_g2, np.linspace(-0.04, 0.12, 321), rf.copy())
# WACC shift (initial and terminal together)
grid = np.linspace(-0.06, 0.12, 361)
def mk_w(x):
    q = p.copy(); q["wacc"] = p.wacc + x; q["erp"] = p.erp + x
    return q, cfg, (p.erp.values + x > 0.0025) & (p.wacc.values + x > 0.005)
levers["WACC shift (pp, initial+terminal)"] = (mk_w, grid, np.zeros(len(p)))
# target margin
grid = np.linspace(-0.3, 0.9, 481)
def mk_m(x):
    q = p.copy(); q["ind_margin"] = x; c = dict(cfg); c["m_weight"] = 0.0
    return q, c, np.ones(len(p), bool)
d_base = d["m_target"]
levers["target margin"] = (mk_m, grid, d_base)
# sales to capital
grid = np.exp(np.linspace(np.log(0.2), np.log(10), 300))
def mk_s(x):
    q = p.copy(); q["ind_s2c"] = x
    return q, cfg, np.ones(len(p), bool)
levers["sales-to-capital"] = (mk_s, grid, d["s2c"])
# high growth rate yrs 1-5
grid = np.linspace(-0.3, 0.8, 441)
def mk_h(x):
    q = p.copy(); q["g_hist"] = x; c = dict(cfg); c["g_cap"] = 5.0
    return q, c, np.ones(len(p), bool)
levers["high growth yrs1-5"] = (mk_h, grid, d["g_high"])
# terminal ROIC (absolute)
grid = np.linspace(0.0, 1.5, 301)
def mk_r(x):
    q = p.copy(); q["roic_now"] = x; c = dict(cfg); c["roic_k"] = 1.0
    return q, c, (x >= wT)
levers["terminal ROIC"] = (mk_r, grid, d["roic_T"])

rows = []
imp = pd.DataFrame({"ticker": p.ticker, "date": p.date, "sector": p.sector, "le": L})
for name, (mk, grid, base) in levers.items():
    F = scan(mk, grid)
    r, c = solve(F, grid, base)
    hi_end = grid.min() if name.startswith("WACC") else grid.max()
    lo_end = grid.max() if name.startswith("WACC") else grid.min()
    imp[name + "|implied_b"] = np.where(c == "V<P all", hi_end, np.where(c == "V>P all", lo_end, r))
    imp[name + "|implied"] = r; imp[name + "|assumed"] = base; imp[name + "|cens"] = c
sub = imp[nu].copy()
sub.to_csv(f"implied_levers_{BASE}.csv", index=False)
print("\n== implied levers (non-utility, untuned base) ==")
for name in levers:
    a = sub[name + "|assumed"]; i = sub[name + "|implied_b"]; c = sub[name + "|cens"]
    solved = sub[name + "|implied"].notna()
    print(f"{name:38s} assumed med {a.median():.4f} | implied med {i.median():.4f} "
          f"p25 {i.quantile(.25):.4f} p75 {i.quantile(.75):.4f} | gap med {(i - a).median():+.4f} | "
          f"solved {solved.mean():.0%} cens V<P {np.mean(c == 'V<P all'):.0%} V>P {np.mean(c == 'V>P all'):.0%}")
print("\n== by sector: median implied - assumed (censored rows set to grid bound) ==")
gaps = pd.DataFrame({"sector": sub.sector})
for name in levers:
    gaps[name] = sub[name + "|implied_b"] - sub[name + "|assumed"]
print(gaps.groupby("sector").median().round(3).to_string())
print(gaps.groupby("sector").size())
# implied absolute levels by sector
lv = pd.DataFrame({"sector": sub.sector})
for name in levers:
    lv[name + " A"] = sub[name + "|assumed"]; lv[name + " I"] = sub[name + "|implied_b"]
print(lv.groupby("sector").median().round(3).T.to_string())
