"""Shared helpers for diagnostics (read-only use of src/)."""
import os, sys
import numpy as np, pandas as pd
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "src"))
import model as M  # noqa
from universe import CAPTIVE_FINANCE  # noqa
from backtest import log_err  # noqa

UNT = dict(M.CONFIG_UNTUNED)
import json
TUN = json.load(open(os.path.join(ROOT, "results", "configs.json")))["tuned"]


def load():
    snap = pd.read_csv(os.path.join(ROOT, "data", "processed", "snapshots.csv"))
    p = M.prepare(snap)
    ok = p.mktcap.notna() & p.wacc.notna() & (p.revenue > 0) & ~p.ticker.isin(CAPTIVE_FINANCE)
    snap = snap[ok.values].reset_index(drop=True)
    p = p[ok].reset_index(drop=True)
    return snap, p


def le(p, cfg):
    return log_err(M.value(p, cfg), p.mktcap.values)


def summ(x):
    x = np.asarray(x)
    return dict(n=len(x), med_abs=np.median(np.abs(x)), bias=np.median(x), mean=np.mean(x),
                sd=np.std(x), w25=np.mean(np.abs(np.exp(x) - 1) <= .25))


def decompose(p, cfg):
    """Re-implementation of model.value returning components (checked == M.value)."""
    n = len(p); rf = p.rf.values
    g_hist = np.clip(np.nan_to_num(p.g_hist.values, nan=0.0), -cfg["g_cap"], cfg["g_cap"])
    g_high = cfg["g_weight"] * g_hist + (1 - cfg["g_weight"]) * rf
    H = cfg["hg_years"]; years = np.arange(1, 11)
    growth = np.zeros((n, 10))
    for i, t in enumerate(years):
        growth[:, i] = g_high if t <= H else g_high * (1 - (t - H) / (10 - H)) + rf * (t - H) / (10 - H)
    rev = p.revenue.values[:, None] * np.cumprod(1 + growth, axis=1)
    rev11 = rev[:, -1] * (1 + rf)
    m_now = p.margin_now.values
    m_hist = np.where(np.isnan(p.margin_hist.values), m_now, p.margin_hist.values)
    m_firm = (1 - cfg["m_hist"]) * m_now + cfg["m_hist"] * m_hist
    if cfg.get("cyc_norm"):
        cyc = p.cyclical.values
        m_firm = np.where(cyc, m_hist, m_firm); m_now = np.where(cyc, m_hist, m_now)
    m_ind = np.nan_to_num(p.ind_margin.values, nan=0.1)
    m_target = cfg["m_weight"] * m_firm + (1 - cfg["m_weight"]) * m_ind
    m_target = np.where(m_firm <= 0, m_ind, m_target)
    margins = np.array([m_now * (1 - min(t / cfg["m_conv"], 1)) + m_target * min(t / cfg["m_conv"], 1) for t in years]).T
    ebit = rev * margins
    te, tm = p.t_eff.values, p.t_marg.values
    tax = np.array([te * (1 - (0 if (t <= 5 or not cfg.get("tax_conv", True)) else (t - 5) / 5)) +
                    tm * (0 if (t <= 5 or not cfg.get("tax_conv", True)) else (t - 5) / 5) for t in years]).T
    nopat = np.where(ebit > 0, ebit * (1 - tax), ebit)
    if cfg["s2c"] == "industry": s2c = p.ind_s2c.values
    else:
        f = np.where(np.isnan(p.firm_s2c.values), p.ind_s2c.values, p.firm_s2c.values)
        s2c = {"firm": f, "max": np.maximum(f, p.ind_s2c.values)}.get(cfg["s2c"], 0.5 * f + 0.5 * p.ind_s2c.values)
    s2c = np.clip(s2c, 0.2, 10.0)
    rev_next = np.concatenate([rev[:, 1:], rev11[:, None]], axis=1)
    reinv = (rev_next - rev) / s2c[:, None]
    fcff = nopat - reinv
    wacc0 = p.wacc.values
    wacc_T = rf + p.erp.values if cfg.get("term_wacc", "mature") == "mature" else wacc0
    wacc = np.array([wacc0 * (1 - (0 if t <= 5 else (t - 5) / 5)) + wacc_T * (0 if t <= 5 else (t - 5) / 5) for t in years]).T
    disc = np.cumprod(1 / (1 + wacc), axis=1)
    pv_fcff = (fcff * disc).sum(axis=1)
    g = rf + cfg.get("g_add", 0.0)
    roic_now = np.nan_to_num(p.roic_now.values, nan=0.0)
    roic_T = wacc_T + cfg["roic_k"] * np.maximum(roic_now - wacc_T, 0)
    t_term = tm if cfg.get("tax_conv", True) else te
    nopat11 = rev11 * margins[:, -1] * (1 - t_term)
    rr = np.where(g > 0, g / roic_T, 0.0)
    tv = nopat11 * (1 - rr) / (wacc_T - g)
    pv_tv = tv * disc[:, -1]
    nonop = -p.debt.values - p.lease_debt.values - p.minority.values + p.cash.values + p.equity_inv.values
    eq = pv_fcff + pv_tv + nonop
    return dict(pv_fcff=pv_fcff, pv_tv=pv_tv, nonop=nonop, equity=eq, fcff=fcff, nopat=nopat, reinv=reinv,
                rev=rev, margins=margins, s2c=s2c, wacc_T=wacc_T, g=g, roic_T=roic_T, rr=rr, disc=disc,
                g_high=g_high, m_target=m_target, nopat11=nopat11, tv=tv)


def spearmanr(a, b):
    a, b = np.asarray(a), np.asarray(b); m = np.isfinite(a) & np.isfinite(b)
    return round(pd.Series(a[m]).rank().corr(pd.Series(b[m]).rank()), 3)
