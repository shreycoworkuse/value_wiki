"""Deterministic Damodaran FCFF valuation (Ginzu-style), vectorised over rows.

prepare(snapshots) -> DataFrame of cleaned inputs (one row per ticker-date)
value(prep, cfg)   -> equity value per row for a configuration of the
                      "story default" knobs (see CONFIG_UNTUNED).

Structural rules (fixed, never tuned):
  * riskfree = 10y Treasury on the valuation date
  * ERP = Damodaran implied ERP published at the start of that year
  * beta = Damodaran industry unlevered beta (that January), relevered with
    the firm's market D/E (leases counted as debt) and marginal tax rate
  * cost of debt = riskfree + spread from synthetic rating (interest coverage)
  * 10-year explicit forecast; growth fades linearly to riskfree in years 6-10
  * tax: effective -> marginal over years 6-10
  * cost of capital: initial (yrs 1-5) -> terminal rf + ERP (yrs 6-10)
  * terminal growth = riskfree; terminal reinvestment = g / terminal ROIC
  * reinvestment_t = (Revenue_{t+1} - Revenue_t) / sales-to-capital (Ginzu lag)
  * equity = operating assets - debt - lease debt - minority + cash
             + equity-method investments
"""
import json

import numpy as np
import pandas as pd

# ---------------------------------------------------------------- constants
# Damodaran synthetic rating table (large non-financial firms), Jan 2026
# spreads. Historical tables are not archived (documented limitation).
COVERAGE_BOUNDS = [-1e9, 0.2, 0.65, 0.8, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 3.0, 4.25, 5.5, 6.5, 8.5]
SPREADS = [0.19, 0.16, 0.1261, 0.0885, 0.0509, 0.0321, 0.0275, 0.0184, 0.0138, 0.0111, 0.0089,
           0.0078, 0.0070, 0.0055, 0.0040]

# Ginzu R&D amortizable-life lookup mapped to the universe's industries
RND_LIFE = {
    "Retail (General)": 2, "Retail (Building Supply)": 2, "Retail (Special Lines)": 2,
    "Retail (Online)": 2, "Retail (Grocery and Food)": 2, "Restaurant/Dining": 2, "Food Wholesalers": 2,
    "Software (System & Application)": 3, "Software (Internet)": 3, "Beverage (Soft)": 3,
    "Entertainment": 3, "Household Products": 3, "Shoe": 3, "Healthcare Support Services": 3,
    "Computer Services": 3, "Food Processing": 3, "Tobacco": 3, "Cable TV": 3, "Hotel/Gaming": 3,
    "Semiconductor": 5, "Semiconductor Equip": 5, "Computers/Peripherals": 5, "Oilfield Svcs/Equip.": 5,
    "Metals & Mining": 5, "Precious Metals": 5, "Telecom. Services": 5, "Information Services": 5,
    "Electrical Equipment": 5, "Healthcare Products": 5,
    "Drugs (Pharmaceutical)": 10, "Drugs (Biotechnology)": 10, "Aerospace/Defense": 10,
    "Auto & Truck": 10, "Chemical (Specialty)": 10, "Machinery": 10, "Farming/Agriculture": 10,
    "Utility (General)": 10, "Power": 10, "Telecom. Equipment": 10, "Diversified": 10,
}


def marginal_tax(year):
    # US federal + state marginal rate Damodaran used: ~40% before the 2017
    # Tax Cuts and Jobs Act, 25% from Jan 2018 on.
    return 0.40 if year < 2018 else 0.25


def synthetic_spread(coverage):
    idx = np.searchsorted(COVERAGE_BOUNDS, coverage, side="right") - 1
    idx = np.clip(idx, 0, len(SPREADS) - 1)
    return np.array(SPREADS)[idx]


def _cagr(hist_json, years=5):
    h = json.loads(hist_json) if isinstance(hist_json, str) else {}
    vals = [v for _, v in sorted(h.items())]
    if len(vals) < 3:
        return np.nan
    vals = vals[-(years + 1):]
    a, b, n = vals[0], vals[-1], len(vals) - 1
    if a <= 0 or b <= 0:
        return np.nan
    return (b / a) ** (1 / n) - 1


def _rnd_adjust(hist_json, life):
    """Research asset and amortization from annual R&D history (Ginzu)."""
    h = json.loads(hist_json) if isinstance(hist_json, str) else {}
    vals = [v for _, v in sorted(h.items())][::-1]  # newest first
    if not vals or life is None:
        return 0.0, 0.0, 0.0
    cur = vals[0]
    asset = sum(vals[k] * (life - k) / life for k in range(min(life, len(vals))))
    amort = sum(vals[k] / life for k in range(1, min(life + 1, len(vals))))
    if len(vals) < life + 1:  # short history: assume earlier years = oldest observed
        oldest = vals[-1]
        for k in range(len(vals), life + 1):
            if k < life:
                asset += oldest * (life - k) / life
            amort += oldest / life
    return cur, asset, amort


def _avg_margin(rev_json, ebit_json, n=5):
    r = json.loads(rev_json) if isinstance(rev_json, str) else {}
    e = json.loads(ebit_json) if isinstance(ebit_json, str) else {}
    ks = [k for k in sorted(r) if k in e and r[k] > 0][-n:]
    if len(ks) < 2:
        return np.nan
    return float(np.mean([e[k] / r[k] for k in ks]))


def _median_growth(hist_json, years=5):
    """Median of the last `years` annual revenue growth rates (v2). Robust to a
    single acquisition jump or spin-off drop, unlike the end-to-end CAGR."""
    h = json.loads(hist_json) if isinstance(hist_json, str) else {}
    vals = [v for _, v in sorted(h.items())][-(years + 1):]
    g = [b / a - 1 for a, b in zip(vals[:-1], vals[1:]) if a > 0 and b > 0]
    return float(np.median(g)) if len(g) >= 2 else np.nan


def _avg_margin_ximp(rev_json, ebit_json, imp_json, n=5):
    """5-yr average operating margin with impairment charges added back (v2)."""
    r = json.loads(rev_json) if isinstance(rev_json, str) else {}
    e = json.loads(ebit_json) if isinstance(ebit_json, str) else {}
    i = json.loads(imp_json) if isinstance(imp_json, str) else {}
    ks = [k for k in sorted(r) if k in e and r[k] > 0][-n:]
    if len(ks) < 2:
        return np.nan
    return float(np.mean([(e[k] + max(i.get(k, 0.0), 0.0)) / r[k] for k in ks]))


def _tax_3y(tax_json, pretax_json, n=3):
    """Effective tax rate over the last n fiscal years: sum(tax)/sum(pretax) (v2)."""
    t = json.loads(tax_json) if isinstance(tax_json, str) else {}
    pt = json.loads(pretax_json) if isinstance(pretax_json, str) else {}
    ks = [k for k in sorted(pt) if k in t][-n:]
    if not ks:
        return np.nan
    den = sum(pt[k] for k in ks)
    return sum(t[k] for k in ks) / den if den > 0 else np.nan


# Refiners: Damodaran's closest group ("Oil/Gas Distribution") is pipelines,
# whose capital intensity is ~6x a refiner's (audit: industry S2C 0.56 vs firm
# 3.5). v2 uses the firm's own sales-to-capital for them.
FIRM_S2C_TICKERS = {"MPC", "VLO", "PSX"}


def prepare(s: pd.DataFrame) -> pd.DataFrame:
    s = s.copy()
    s["year"] = s.date.str[:4].astype(int)
    z = lambda c: s[c].fillna(0.0)  # noqa: E731
    p = pd.DataFrame({"ticker": s.ticker, "date": s.date, "year": s.year, "sector": s.sector,
                      "industry": s.industry})
    p["rf"], p["erp"] = s.rf, s.erp
    p["t_marg"] = s.year.map(marginal_tax)
    # --- debt: total long-term debt (incl. current) + short-term borrowings
    # use the reported total only if it is at least as recent as the components
    comp_end = s[["ltd_noncur_end", "ltd_cur_end"]].max(axis=1)
    total_ok = s.ltd_total.notna() & (s.ltd_total_end.fillna("") >= comp_end.fillna(""))
    ltd = s.ltd_total.where(total_ok, z("ltd_noncur") + z("ltd_cur"))
    p["debt"] = ltd.fillna(0) + z("st_debt")
    p["cash"] = z("cash") + z("st_inv") + z("lt_inv")
    p["equity_inv"] = z("equity_inv")
    p["minority"] = z("minority")
    p["book_equity"] = s.equity
    p["shares"], p["price"], p["mktcap"] = s.shares, s.price, s.mktcap
    p["revenue"] = s.revenue
    # --- R&D capitalization (Ginzu): adjust EBIT and invested capital
    life = s.industry.map(RND_LIFE).fillna(3).astype(int)
    rnd = [_rnd_adjust(h, L) for h, L in zip(s.rnd_hist, life)]
    p["rnd_cur"] = [x[0] for x in rnd]
    p["rnd_asset"] = [x[1] for x in rnd]
    p["rnd_adj"] = [x[0] - x[2] for x in rnd]
    # --- leases as debt: accounting liability post ASC 842; before 2019 the
    # PV of disclosed commitments (Damodaran converter, annuity approximation)
    lease_post = s.op_lease.where(s.op_lease.notna(), z("op_lease_noncur") + z("op_lease_cur"))
    rf = s.rf
    # pre-tax cost of debt for lease PV: rf + spread at an assumed A rating
    kd_lease = rf + 0.0078
    y1 = s.lease_commit_y1
    tot = s.lease_commit_total
    n_years = (tot / y1).clip(1, 25)
    pv_pre = y1 * (1 - (1 + kd_lease) ** (-n_years)) / kd_lease
    use_post = (lease_post > 0) & (s.year >= 2019)
    p["lease_debt"] = np.where(use_post, lease_post, pv_pre.fillna(0)).astype(float)
    p["lease_debt"] = p["lease_debt"].fillna(0.0)
    # --- operating income: reported EBIT + R&D adj + imputed lease interest
    p["ebit_reported"] = s.ebit
    p["ebit"] = s.ebit + p.rnd_adj + p.lease_debt * kd_lease
    p["margin_now"] = p.ebit / p.revenue
    p["margin_hist"] = [_avg_margin(r, e) for r, e in zip(s.rev_hist, s.ebit_hist)]
    p["margin_hist"] = p.margin_hist + (p.rnd_adj + p.lease_debt * kd_lease) / p.revenue
    p["ind_margin"] = s.ind_pretax_margin_3y  # normalised (3 Jan files)
    # v2: non-recurring impairments added back (TTM and history)
    imp = s.impair.clip(lower=0).fillna(0.0) if "impair" in s else 0.0
    p["margin_now_ximp"] = p.margin_now + imp / p.revenue
    if "impair_hist" in s:
        p["margin_hist_ximp"] = [_avg_margin_ximp(r, e, i) for r, e, i in
                                 zip(s.rev_hist, s.ebit_hist, s.impair_hist)]
        p["margin_hist_ximp"] = p.margin_hist_ximp + (p.rnd_adj + p.lease_debt * kd_lease) / p.revenue
    else:
        p["margin_hist_ximp"] = p.margin_hist
    p["ind_s2c"] = s.ind_sales_to_cap
    p["ind_beta_u"] = s.ind_unlev_beta
    p["ind_ev_sales"], p["ind_ev_ebitda"] = s.ind_ev_sales, s.ind_ev_ebitda
    p["dna"] = s.dna
    p["dividends"] = s.dividends
    p["net_income"] = s.net_income
    p["cyclical"] = s.sector.isin(["Energy", "Materials"]) | s.industry.isin(
        ["Auto & Truck", "Steel", "Semiconductor", "Semiconductor Equip", "Machinery", "Farming/Agriculture"])
    p["utility"] = s.sector.eq("Utilities")
    # --- invested capital (book) incl. research asset & leases
    ic = s.equity.fillna(0) + p.debt + p.lease_debt + p.minority - p.cash + p.rnd_asset
    p["invested_capital"] = ic
    p["firm_s2c"] = np.where(ic > 0, p.revenue / ic, np.nan)
    # --- tax
    eff = (s.tax / s.pretax).where(s.pretax > 0)
    p["t_eff"] = eff.clip(0, None).fillna(p.t_marg)
    p["t_eff"] = np.minimum(p.t_eff, p.t_marg)
    # v2: 3-year effective rate, floored at 10% (a one-year tax benefit no
    # longer sets the rate to zero) and capped at the marginal rate
    if "tax_hist" in s:
        t3 = pd.Series([_tax_3y(t, q) for t, q in zip(s.tax_hist, s.pretax_hist)], index=s.index)
    else:
        t3 = pd.Series(np.nan, index=s.index)
    t3 = t3.fillna(eff)
    p["t_eff3"] = np.minimum(t3.clip(0.10, None).fillna(p.t_marg), p.t_marg)
    # --- growth history
    p["g_hist"] = [_cagr(h) for h in s.rev_hist]
    p["g_med"] = [_median_growth(h) for h in s.rev_hist]
    p["firm_s2c_override"] = s.ticker.isin(FIRM_S2C_TICKERS)
    # --- returns for the predictive check
    p["ret_3y"], p["spy_ret_3y"] = s.ret_3y, s.spy_ret_3y
    p["ret_1y"], p["spy_ret_1y"] = s.ret_1y, s.spy_ret_1y
    # --- cost of capital (structural, not tuned)
    D = p.debt + p.lease_debt
    E = p.mktcap
    p["beta_l"] = p.ind_beta_u * (1 + (1 - p.t_marg) * D / E)
    p["ke"] = p.rf + p.beta_l * p.erp
    interest = s.interest.fillna(0) + p.lease_debt * kd_lease
    cov = np.where(interest > 0, p.ebit / interest.replace(0, np.nan), 100.0)
    p["coverage"] = cov
    p["kd"] = p.rf + synthetic_spread(np.nan_to_num(cov, nan=100.0))
    p["wacc"] = E / (D + E) * p.ke + D / (D + E) * p.kd * (1 - p.t_marg)
    # ROIC now (after-tax, on book invested capital)
    p["roic_now"] = np.where(ic > 0, p.ebit * (1 - p.t_eff) / ic, np.nan)
    p["roic_now_v2"] = np.where(ic > 0, p.margin_now_ximp * p.revenue * (1 - p.t_eff3) / ic, np.nan)
    return p


# Untuned = Damodaran's mechanical "status quo / no special story" defaults
CONFIG_UNTUNED = dict(
    g_weight=1.0,      # yrs 1-5 growth = firm's own 5-yr revenue CAGR (status quo)
    g_cap=0.25,        # sanity bound on extrapolated growth (+/-)
    hg_years=5,        # years of high growth before linear fade to riskfree
    m_weight=1.0,      # target margin = current margin (status quo)
    m_hist=0.0,        # weight of the firm's own 5-yr average margin in the "firm" margin
    m_conv=5,          # year by which margin reaches target
    s2c="industry",    # sales-to-capital = Damodaran industry average (Ginzu default)
    roic_k=0.0,        # terminal ROIC = terminal cost of capital (no lasting moat)
    # --- Damodaran's own Ginzu override switches (defaults = his defaults)
    tax_conv=True,     # tax rate converges to marginal in years 6-10 / terminal
    term_wacc="mature",  # terminal cost of capital = rf + ERP ("mature") or firm's own WACC
    g_add=0.0,         # terminal growth = riskfree + g_add (he caps it at riskfree)
    # --- framework decision-tree rules (fixed, part of the framework)
    cyc_norm=True,     # cyclicals/commodity firms: normalised (5-yr average) margin
    util_ddm=True,     # regulated utilities: dividend discount model
)


# v2 = research + audit driven framework, fixed BEFORE it was run on any data
# (see results/RESULTS_v2.md "pre-registration"). Every switch has an evidence
# source that is not "it fitted the price better":
CONFIG_V2 = dict(CONFIG_UNTUNED)
CONFIG_V2.update(
    g_mode="median_shrunk",  # growth = 0.43 x median annual growth + 0.57 x 3.4%
    g_shrink_w=0.43,         #   (OLS of realised next-3y growth on history, TRAIN rows only;
    g_base=0.034,            #    Chan-Karceski-Lakonishok: growth barely persists)
    tax_src="3y",            # 3-yr effective tax rate (floor 10%)...
    tax_conv=False,          # ...held to the terminal year (audit: realised rates 29%/20%)
    add_impair=True,         # impairments are non-recurring: add back to EBIT
    roic_k=0.5,              # terminal ROIC keeps half the current excess return
                             #   (realised excess ROIC persists >10y: McKinsey, Mauboussin, audit)
    s2c_floor=True,          # new capital must earn >= terminal cost of capital
    fallback="ev_sales",     # DCF equity <= 0 for a going concern -> industry EV/Sales
)


def value(p: pd.DataFrame, cfg: dict) -> np.ndarray:
    n = len(p)
    rf = p.rf.values
    # ---------- revenue growth path
    if cfg.get("g_mode") == "median_shrunk":
        gm = np.where(np.isnan(p.g_med.values), np.nan_to_num(p.g_hist.values, nan=0.0), p.g_med.values)
        gm = np.clip(gm, -cfg["g_cap"], cfg["g_cap"])
        g_high = cfg["g_shrink_w"] * gm + (1 - cfg["g_shrink_w"]) * cfg["g_base"]
    else:
        g_hist = np.nan_to_num(p.g_hist.values, nan=0.0)
        g_hist = np.clip(g_hist, -cfg["g_cap"], cfg["g_cap"])
        g_base = rf  # mature-economy default growth
        g_high = cfg["g_weight"] * g_hist + (1 - cfg["g_weight"]) * g_base
    H = cfg["hg_years"]
    years = np.arange(1, 11)
    growth = np.zeros((n, 10))
    for i, t in enumerate(years):
        if t <= H:
            growth[:, i] = g_high
        else:  # linear fade from g_high to rf by year 10
            w = (t - H) / (10 - H)
            growth[:, i] = g_high * (1 - w) + rf * w
    rev = p.revenue.values[:, None] * np.cumprod(1 + growth, axis=1)
    rev11 = rev[:, -1] * (1 + rf)
    # ---------- margin path
    if cfg.get("add_impair"):
        m_now = p.margin_now_ximp.values
        m_hist = np.where(np.isnan(p.margin_hist_ximp.values), m_now, p.margin_hist_ximp.values)
    else:
        m_now = p.margin_now.values
        m_hist = np.where(np.isnan(p.margin_hist.values), m_now, p.margin_hist.values)
    m_firm = (1 - cfg["m_hist"]) * m_now + cfg["m_hist"] * m_hist
    if cfg.get("cyc_norm"):
        cyc = p.cyclical.values
        m_firm = np.where(cyc, m_hist, m_firm)
        m_now = np.where(cyc, m_hist, m_now)  # start from normalised margin too
    m_ind = np.nan_to_num(p.ind_margin.values, nan=0.1)
    m_target = cfg["m_weight"] * m_firm + (1 - cfg["m_weight"]) * m_ind
    # money-losing firms: target is the industry margin (Damodaran default)
    m_target = np.where(m_firm <= 0, m_ind, m_target)
    C = cfg["m_conv"]
    margins = np.zeros((n, 10))
    for i, t in enumerate(years):
        w = min(t / C, 1.0)
        margins[:, i] = m_now * (1 - w) + m_target * w
    ebit = rev * margins
    # ---------- taxes: effective yrs 1-5, linear to marginal by yr 10
    te = p.t_eff3.values if cfg.get("tax_src") == "3y" else p.t_eff.values
    tm = p.t_marg.values
    tax = np.zeros((n, 10))
    for i, t in enumerate(years):
        w = 0 if (t <= 5 or not cfg.get("tax_conv", True)) else (t - 5) / 5
        tax[:, i] = te * (1 - w) + tm * w
    nopat = ebit * (1 - tax)
    nopat = np.where(ebit > 0, nopat, ebit)  # no tax on losses (no NOL bank)
    # ---------- reinvestment via sales-to-capital (one-year lag, Ginzu)
    if cfg["s2c"] == "industry":
        s2c = p.ind_s2c.values
    elif cfg["s2c"] == "firm":
        s2c = np.where(np.isnan(p.firm_s2c.values), p.ind_s2c.values, p.firm_s2c.values)
    elif cfg["s2c"] == "max":  # the more capital-efficient of firm and industry
        f = np.where(np.isnan(p.firm_s2c.values), p.ind_s2c.values, p.firm_s2c.values)
        s2c = np.maximum(f, p.ind_s2c.values)
    else:  # blend
        f = np.where(np.isnan(p.firm_s2c.values), p.ind_s2c.values, p.firm_s2c.values)
        s2c = 0.5 * f + 0.5 * p.ind_s2c.values
    if cfg.get("tax_src") == "3y":  # v2: refiners use their own capital intensity
        f = np.where(np.isnan(p.firm_s2c.values), s2c, p.firm_s2c.values)
        s2c = np.where(p.firm_s2c_override.values, f, s2c)
    if cfg.get("term_wacc", "mature") == "mature":
        wacc_T = rf + p.erp.values
    else:
        wacc_T = p.wacc.values
    if cfg.get("s2c_floor"):
        # consistency: marginal ROIC on new capital = margin x (1-t) x S2C must
        # not fall below the terminal cost of capital (otherwise every dollar of
        # extrapolated growth destroys value - the audit's 72 tail rows)
        at_margin = m_target * (1 - te)
        floor = np.where(at_margin > 0.005, wacc_T / np.maximum(at_margin, 1e-9), 0.0)
        s2c = np.maximum(s2c, floor)
    s2c = np.clip(s2c, 0.2, 10.0)
    rev_next = np.concatenate([rev[:, 1:], rev11[:, None]], axis=1)
    rev_prev = np.concatenate([p.revenue.values[:, None], rev[:, :-1]], axis=1)
    reinv = (rev_next - rev) / s2c[:, None]
    fcff = nopat - reinv
    # ---------- discount rates: initial yrs 1-5 -> terminal over 6-10
    wacc0 = p.wacc.values
    wacc = np.zeros((n, 10))
    for i, t in enumerate(years):
        w = 0 if t <= 5 else (t - 5) / 5
        wacc[:, i] = wacc0 * (1 - w) + wacc_T * w
    disc = np.cumprod(1 / (1 + wacc), axis=1)
    pv_fcff = (fcff * disc).sum(axis=1)
    # ---------- terminal value
    g = rf + cfg.get("g_add", 0.0)
    roic_src = p.roic_now_v2 if cfg.get("add_impair") else p.roic_now
    roic_now = np.nan_to_num(roic_src.values, nan=0.0)
    roic_T = wacc_T + cfg["roic_k"] * np.maximum(roic_now - wacc_T, 0)
    t_term = tm if cfg.get("tax_conv", True) else te
    nopat11 = rev11 * margins[:, -1] * (1 - t_term)
    reinv_rate = np.where(g > 0, g / roic_T, 0.0)
    tv = nopat11 * (1 - reinv_rate) / (wacc_T - g)
    pv_tv = tv * disc[:, -1]
    op_assets = pv_fcff + pv_tv
    equity = (op_assets - p.debt.values - p.lease_debt.values - p.minority.values
              + p.cash.values + p.equity_inv.values)
    if cfg.get("util_ddm"):
        # Damodaran: regulated utilities pay out most of FCFE -> stable-growth
        # dividend discount model, value = DPS1 / (ke - g), g = riskfree
        div = p.dividends.values
        ke = p.ke.values
        ddm = div * (1 + g) / np.maximum(ke - g, 0.005)
        use = p.utility.values & np.isfinite(div) & (div > 0)
        equity = np.where(use, ddm, equity)
    if cfg.get("fallback") == "ev_sales":
        # a going concern whose DCF equity is <= 0 means the mechanical inputs
        # are broken for that firm-year: fall back to relative valuation
        rel = pricing_baseline(p, "ev_sales")
        equity = np.where((equity <= 0) & (rel > 0), rel, equity)
    return equity


def pricing_baseline(p: pd.DataFrame, multiple="ev_sales") -> np.ndarray:
    """Naive relative valuation: Damodaran's industry EV/Sales (or EV/EBITDA)
    published that January x the firm's own sales (EBITDA) -> equity."""
    if multiple == "ev_sales":
        ev = p.ind_ev_sales.values * p.revenue.values
    else:
        ebitda = p.ebit_reported.values + np.nan_to_num(p.dna.values)
        ev = p.ind_ev_ebitda.values * ebitda
    return ev - p.debt.values - p.minority.values + p.cash.values
