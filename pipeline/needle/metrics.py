"""Compute every number the gates and scorecard need from a point-in-time
snapshot. Missing inputs stay None; nothing is guessed."""

from __future__ import annotations

import statistics
from dataclasses import dataclass, field
from typing import Optional

from .models import AnnualFinancials, CompanySnapshot


def _div(a, b):
    if a is None or b is None or b == 0:
        return None
    return a / b


def _growth(new, old):
    if new is None or old is None or old <= 0:
        return None
    return new / old - 1


def _ebitda(a: AnnualFinancials):
    """Underlying EBITDA: non-cash impairments added back (normalised earnings)."""
    if a.ebitda is not None:
        base = a.ebitda
    elif a.ebit is not None and a.depreciation is not None:
        base = a.ebit + a.depreciation
    else:
        base = a.ebit  # conservative fallback: EBIT understates EBITDA
    return None if base is None else base + (a.impairment or 0.0)


def _ebit_u(a: AnnualFinancials):
    return None if a.ebit is None else a.ebit + (a.impairment or 0.0)


def _ni_u(a: AnnualFinancials):
    """Net income with impairments added back pre-tax (approximation: the tax effect is ignored)."""
    return None if a.net_income is None else a.net_income + (a.impairment or 0.0)


@dataclass
class Metrics:
    values: dict = field(default_factory=dict)
    missing: list = field(default_factory=list)

    def __getitem__(self, k):
        return self.values.get(k)

    def set(self, k, v):
        self.values[k] = v
        if v is None:
            self.missing.append(k)


def piotroski(cur: AnnualFinancials, prev: AnnualFinancials):
    """Piotroski (2000) 9-point F-score. Returns (score, components, n_computable)."""
    comps = {}
    roa = _div(cur.net_income, prev.total_assets)
    roa_prev = None
    comps["roa_positive"] = None if roa is None else roa > 0
    comps["cfo_positive"] = None if cur.cfo is None else cur.cfo > 0
    # delta ROA needs the year before prev; approximate with ROA on current-year assets
    roa_c = _div(cur.net_income, cur.total_assets)
    roa_p = _div(prev.net_income, prev.total_assets)
    comps["roa_improving"] = None if roa_c is None or roa_p is None else roa_c > roa_p
    comps["accrual_quality"] = None if cur.cfo is None or cur.net_income is None else cur.cfo > cur.net_income
    lev_c = _div(cur.long_term_debt if cur.long_term_debt is not None else cur.total_debt, cur.total_assets)
    lev_p = _div(prev.long_term_debt if prev.long_term_debt is not None else prev.total_debt, prev.total_assets)
    comps["leverage_down"] = None if lev_c is None or lev_p is None else lev_c <= lev_p
    cr_c = _div(cur.current_assets, cur.current_liabilities)
    cr_p = _div(prev.current_assets, prev.current_liabilities)
    comps["liquidity_up"] = None if cr_c is None or cr_p is None else cr_c > cr_p
    comps["no_dilution"] = None if cur.shares is None or prev.shares is None else cur.shares <= prev.shares * 1.005
    gm_c = _div(cur.gross_profit, cur.revenue)
    gm_p = _div(prev.gross_profit, prev.revenue)
    comps["margin_up"] = None if gm_c is None or gm_p is None else gm_c > gm_p
    at_c = _div(cur.revenue, cur.total_assets)
    at_p = _div(prev.revenue, prev.total_assets)
    comps["turnover_up"] = None if at_c is None or at_p is None else at_c > at_p
    n = sum(v is not None for v in comps.values())
    score = sum(bool(v) for v in comps.values())
    del roa_prev
    return score, comps, n


def _price_at_offset(prices, days_back):
    """Close ~days_back calendar days before the last bar."""
    if not prices:
        return None
    target = prices[-1].day.toordinal() - days_back
    cand = [p for p in prices if p.day.toordinal() <= target]
    return cand[-1].close if cand else None


def compute(snap: CompanySnapshot, capital_usd: float = 100_000.0, cfg=None) -> Metrics:
    from .config import DEFAULT
    cfg = cfg or DEFAULT
    m = Metrics()
    A = snap.annuals
    cur = A[-1] if A else None
    prev = A[-2] if len(A) >= 2 else None
    P = snap.prices
    price = P[-1].close if P else None
    m.set("price", price)
    m.set("price_date", P[-1].day if P else None)
    m.set("years_of_data", len(A))
    m.set("latest_fiscal_end", cur.fiscal_end if cur else None)
    stale = None
    if cur and snap.as_of:
        stale = (snap.as_of - cur.fiscal_end).days
    m.set("fundamentals_age_days", stale)

    if cur is None:
        return m

    shares = cur.shares
    mcap = price * shares if price is not None and shares else None
    m.set("market_cap", mcap)
    m.set("market_cap_usd", mcap * snap.usd_per_unit if mcap is not None else None)
    debt = cur.total_debt if cur.total_debt is not None else cur.long_term_debt
    net_debt = (debt or 0.0) - (cur.cash or 0.0) if (debt is not None or cur.cash is not None) else None
    m.set("net_debt", net_debt)
    ev = mcap + net_debt if mcap is not None and net_debt is not None else None
    m.set("ev", ev)
    ebitda = _ebitda(cur)
    m.set("ebitda", ebitda)
    fcf = cur.cfo - cur.capex if cur.cfo is not None and cur.capex is not None else None
    m.set("fcf", fcf)
    m.set("fcf_yield", _div(fcf, mcap))
    ni_u, ebit_u = _ni_u(cur), _ebit_u(cur)
    m.set("impairment", cur.impairment)
    m.set("net_income_gaap", cur.net_income)
    m.set("pe", _div(mcap, ni_u) if ni_u and ni_u > 0 else None)
    m.set("pe_gaap", _div(mcap, cur.net_income) if cur.net_income and cur.net_income > 0 else None)
    m.set("earnings_yield", _div(ni_u, mcap))
    m.set("forward_pe", snap.qualitative.forward_pe)
    m.set("ev_ebit", _div(ev, ebit_u) if ebit_u and ebit_u > 0 else None)
    m.set("pb", _div(mcap, cur.equity) if cur.equity and cur.equity > 0 else None)
    ncav = cur.current_assets - cur.total_liabilities if cur.current_assets is not None and cur.total_liabilities is not None else None
    m.set("ncav", ncav)
    m.set("price_to_ncav", _div(mcap, ncav) if ncav and ncav > 0 else None)
    m.set("net_cash", None if net_debt is None else net_debt < 0)
    m.set("net_debt_ebitda", _div(net_debt, ebitda) if ebitda and ebitda > 0 else None)
    m.set("interest_cover", _div(ebit_u, cur.interest_expense) if cur.interest_expense and cur.interest_expense > 0 else (float("inf") if cur.interest_expense == 0 or (debt == 0) else None))
    m.set("fcf_over_interest", _div(fcf, cur.interest_expense) if cur.interest_expense else None)
    m.set("roa", _div(cur.net_income, cur.total_assets))
    cap_employed = cur.total_assets - cur.current_liabilities if cur.total_assets is not None and cur.current_liabilities is not None else None
    m.set("roce", _div(ebit_u, cap_employed))
    m.set("gross_profitability", _div(cur.gross_profit, cur.total_assets))
    m.set("ocf_ni", _div(cur.cfo, ni_u) if ni_u and ni_u > 0 else None)
    m.set("revenue", cur.revenue)
    m.set("interest_expense", cur.interest_expense)
    m.set("debt", debt)
    m.set("gross_profit", cur.gross_profit)
    m.set("ebit", ebit_u)
    m.set("net_income", ni_u)
    m.set("cfo", cur.cfo)
    m.set("cash", cur.cash)

    roes = [_div(a.net_income, a.equity) for a in A[-10:] if a.equity and a.equity > 0 and a.net_income is not None]
    m.set("roe_avg", statistics.mean(roes) if roes else None)
    fcfs = [a.cfo - a.capex for a in A[-5:] if a.cfo is not None and a.capex is not None]
    m.set("fcf_cum_5y", sum(fcfs) if fcfs else None)

    if prev is not None:
        f, comps, n = piotroski(cur, prev)
        m.set("fscore", f if n >= 7 else None)
        m.set("fscore_n", n)
        m.values["fscore_components"] = comps
        # impairments shrink assets mechanically; measure investment growth before the write-down
        ta_u = cur.total_assets + (cur.impairment or 0.0) if cur.total_assets is not None else None
        m.set("asset_growth", _growth(ta_u, prev.total_assets))
        m.set("ebitda_growth", _growth(ebitda, _ebitda(prev)))
        m.set("revenue_growth", _growth(cur.revenue, prev.revenue))
        m.set("receivables_growth", _growth(cur.receivables, prev.receivables))
        m.set("inventory_growth", _growth(cur.inventory, prev.inventory))
        m.set("roa_prev", _div(prev.net_income, prev.total_assets))
        m.set("roce_prev", _div(_ebit_u(prev), prev.total_assets - prev.current_liabilities) if prev.total_assets is not None and prev.current_liabilities is not None else None)
        fcf_prev = prev.cfo - prev.capex if prev.cfo is not None and prev.capex is not None else None
        m.set("fcf_prev", fcf_prev)
        debt_prev = prev.total_debt if prev.total_debt is not None else prev.long_term_debt
        nd_prev = (debt_prev or 0.0) - (prev.cash or 0.0) if (debt_prev is not None or prev.cash is not None) else None
        m.set("net_debt_prev", nd_prev)
        m.set("share_change_1y", _growth(cur.shares, prev.shares))
    else:
        for k in ("fscore", "asset_growth", "ebitda_growth", "revenue_growth", "share_change_1y"):
            m.set(k, None)

    if len(A) >= 3:
        p2 = A[-3]
        m.set("asset_growth_prev", _growth(A[-2].total_assets, p2.total_assets))
        m.set("ebitda_growth_prev", _growth(_ebitda(A[-2]), _ebitda(p2)))
        d2 = p2.total_debt if p2.total_debt is not None else p2.long_term_debt
        m.set("net_debt_prev2", (d2 or 0.0) - (p2.cash or 0.0) if (d2 is not None or p2.cash is not None) else None)
    old = A[-6] if len(A) >= 6 else A[0]
    years = (cur.fiscal_end - old.fiscal_end).days / 365.25
    if years >= 1 and cur.shares and old.shares:
        m.set("dilution_per_year", (cur.shares / old.shares) ** (1 / years) - 1)
    else:
        m.set("dilution_per_year", m["share_change_1y"])
    if years >= 2 and cur.revenue and old.revenue and old.revenue > 0 and cur.revenue > 0:
        m.set("revenue_cagr", (cur.revenue / old.revenue) ** (1 / years) - 1)
    else:
        m.set("revenue_cagr", None)

    # --- price action -----------------------------------------------------------
    if P:
        m.set("ret_3m", _growth(price, _price_at_offset(P, 91)))
        m.set("ret_6m", _growth(price, _price_at_offset(P, 182)))
        p12 = _price_at_offset(P, 365)
        p1 = _price_at_offset(P, 30)
        m.set("ret_12_1", _growth(p1, p12))
        last_year = [p for p in P if p.day.toordinal() >= P[-1].day.toordinal() - 365]
        hi52 = max(p.close for p in last_year)
        m.set("dist_52w_high", price / hi52 - 1)
        last3 = [p for p in P if p.day.toordinal() >= P[-1].day.toordinal() - 3 * 365]
        hi3 = max(p.close for p in last3)
        m.set("drawdown_3y", price / hi3 - 1)
        # basing: the 1-year low was set more than `basing_days` trading days ago
        low_idx = min(range(len(last_year)), key=lambda i: last_year[i].close)
        m.set("basing", (len(last_year) - 1 - low_idx) >= cfg.basing_days)
        month = P[-22:]
        rets = [month[i].close / month[i - 1].close - 1 for i in range(1, len(month)) if month[i - 1].close > 0]
        m.set("max_daily_return_1m", max(rets) if rets else None)
        yr = [last_year[i].close / last_year[i - 1].close - 1 for i in range(1, len(last_year)) if last_year[i - 1].close > 0]
        m.set("volatility_1y", statistics.pstdev(yr) * (252 ** 0.5) if len(yr) > 20 else None)
        vols = [p.close * p.volume * snap.usd_per_unit for p in P[-63:] if p.volume]
        m.set("median_daily_value_usd", statistics.median(vols) if vols else None)
    else:
        for k in ("ret_3m", "ret_6m", "ret_12_1", "dist_52w_high", "drawdown_3y", "basing",
                  "max_daily_return_1m", "volatility_1y", "median_daily_value_usd"):
            m.set(k, None)
    daily_order = capital_usd * cfg.position_size / cfg.accumulate_days
    m.set("daily_order_usd", daily_order)
    return m
