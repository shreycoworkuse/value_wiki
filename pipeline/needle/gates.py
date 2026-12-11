"""The five pass/fail gates. A FAIL means no position regardless of score.
UNVERIFIED means the data needed to check it is missing: the pipeline says
so instead of assuming a pass."""

from __future__ import annotations

from dataclasses import dataclass, field

from .config import DEFAULT

PASS, FAIL, UNVERIFIED = "PASS", "FAIL", "UNVERIFIED"


@dataclass
class Gate:
    name: str
    status: str
    reasons: list = field(default_factory=list)


def _stressed_ebitda(m, drop):
    ebitda = m["ebitda"]
    if ebitda is None:
        return None
    if m["gross_profit"] is not None:
        lost = drop * m["gross_profit"]        # gross margin as a proxy for contribution margin
    elif m["revenue"] is not None:
        lost = drop * m["revenue"] * 0.5       # J: assume 50% contribution margin when unknown
    else:
        return None
    return ebitda - lost


def survival(m, cfg=DEFAULT) -> Gate:
    g = Gate("survival", PASS)
    ni, nd = m["net_income"], m["net_debt"]
    if ni is None or nd is None or m["ebitda"] is None:
        g.status = UNVERIFIED
        g.reasons.append("Missing net income, net debt or EBITDA")
        return g
    cfo = m["cfo"]
    if (ni < 0 or (cfo is not None and cfo < 0)) and nd > 0:
        g.status = FAIL
        g.reasons.append("Unprofitable (after adding back impairments) or cash-burning, with net debt: "
                         "Bessembinder's worst-performer profile [E]")
        return g
    if m["impairment"] and m["net_income_gaap"] is not None and m["net_income_gaap"] < 0 <= ni:
        g.reasons.append(f"GAAP loss is due to a {m['impairment']:,.0f} non-cash impairment; underlying profit positive")
    ok_bs = False
    if m["net_cash"]:
        ok_bs = True
        g.reasons.append("Net cash balance sheet")
    elif m["net_debt_ebitda"] is not None and m["net_debt_ebitda"] <= cfg.net_debt_ebitda_max and \
            (m["interest_cover"] is None or m["interest_cover"] >= cfg.interest_cover_min):
        ok_bs = True
        g.reasons.append(f"Net debt/EBITDA {m['net_debt_ebitda']:.1f}x <= {cfg.net_debt_ebitda_max}x with adequate interest cover")
    elif m["fcf_over_interest"] is not None and m["fcf_over_interest"] >= cfg.fcf_over_interest_min and \
            m["net_debt_prev"] is not None and nd < m["net_debt_prev"]:
        ok_bs = True
        g.reasons.append("Levered but deleveraging, FCF covers interest + 20%")
    if not ok_bs:
        g.status = FAIL
        g.reasons.append("Balance sheet fails: net debt/EBITDA > 2x or interest cover < 4x and not deleveraging [J]")
        return g
    se = _stressed_ebitda(m, cfg.stress_revenue_drop)
    interest = m["interest_expense"] or 0.0
    if se is None:
        g.status = UNVERIFIED
        g.reasons.append("Cannot run the -30% revenue stress (no gross profit or revenue)")
    elif se > interest or (m["net_cash"] and (m["cash"] or 0) >= max(0.0, -se)):
        g.reasons.append(f"Survives a {cfg.stress_revenue_drop:.0%} revenue drop (stressed EBITDA {se:,.0f} vs interest {interest:,.0f})")
    else:
        g.status = FAIL
        g.reasons.append(f"Fails the {cfg.stress_revenue_drop:.0%} revenue stress: stressed EBITDA {se:,.0f} < interest {interest:,.0f}")
    return g


def integrity(m, q, country, cfg=DEFAULT) -> Gate:
    g = Gate("integrity", PASS)
    for flag, why in ((q.going_concern, "going-concern note"), (q.auditor_resignation, "auditor resignation"),
                      (q.governance_flag, "governance / integrity red flag")):
        if flag:
            g.status = FAIL
            g.reasons.append(f"{why} [J]")
    if q.promoter_pledge_pct is not None and q.promoter_pledge_pct > cfg.promoter_pledge_max_pct:
        g.status = FAIL
        g.reasons.append(f"Promoter pledge {q.promoter_pledge_pct:.1f}% > {cfg.promoter_pledge_max_pct}% [J]")
    rg, sg = m["receivables_growth"], m["revenue_growth"]
    if rg is not None and sg is not None and rg - sg > cfg.receivables_vs_sales_gap:
        g.status = FAIL
        g.reasons.append(f"Receivables +{rg:.0%} vs sales {sg:+.0%}: forensic accrual flag [E]")
    ig = m["inventory_growth"]
    if ig is not None and sg is not None and ig - sg > cfg.receivables_vs_sales_gap:
        g.status = FAIL
        g.reasons.append(f"Inventory +{ig:.0%} vs sales {sg:+.0%}: forensic flag [E]")
    dil = m["dilution_per_year"]
    if dil is not None and dil > cfg.serial_diluter:
        g.status = FAIL
        g.reasons.append(f"Serial diluter: share count +{dil:.0%}/yr [J]")
    unknown = [n for n, v in (("going concern", q.going_concern), ("auditor", q.auditor_resignation),
                              ("governance", q.governance_flag)) if v is None]
    if country.upper() in ("IN", "INDIA") and q.promoter_pledge_pct is None:
        unknown.append("promoter pledge")
    if g.status == PASS and unknown:
        g.status = UNVERIFIED
        g.reasons.append("Forensic numbers clean; check manually: " + ", ".join(unknown))
    elif g.status == PASS:
        g.reasons.append("No integrity or forensic flags")
    return g


def tradability(m, cfg=DEFAULT) -> Gate:
    g = Gate("tradability", PASS)
    adv, order = m["median_daily_value_usd"], m["daily_order_usd"]
    if adv is None:
        g.status = UNVERIFIED
        g.reasons.append("No volume data")
    elif adv < cfg.adv_multiple * order:
        g.status = FAIL
        g.reasons.append(f"Median daily value ${adv:,.0f} < {cfg.adv_multiple:.0f}x your daily order ${order:,.0f}")
    else:
        g.reasons.append(f"Median daily value ${adv:,.0f} >= {cfg.adv_multiple:.0f}x your daily order ${order:,.0f}")
    return g


def not_lottery(m, q, cfg=DEFAULT) -> Gate:
    g = Gate("not_lottery", PASS)
    mx = m["max_daily_return_1m"]
    if mx is not None and mx >= cfg.max_daily_proxy:
        g.status = FAIL
        g.reasons.append(f"MAX: largest one-day gain in the past month {mx:+.0%} (top-decile proxy) [E Bali et al.]")
    for k, label in (("ret_3m", "3 months"), ("ret_6m", "6 months")):
        r = m[k]
        if r is not None and r > cfg.runup_exclude:
            g.status = FAIL
            g.reasons.append(f"Up {r:+.0%} in {label} (> {cfg.runup_exclude:.0%}): short-term momentum is a negative ten-bagger predictor [S Yartseva]")
    pe = m["forward_pe"] or m["pe"]
    if pe is not None and pe >= cfg.pe_never:
        g.status = FAIL
        g.reasons.append(f"P/E {pe:.0f}x >= {cfg.pe_never:.0f}x: wealth-destroying entry level [S Motilal Oswal]")
    if q.years_listed is not None and q.years_listed < 2 and (m["net_income"] or 0) < 0:
        g.status = FAIL
        g.reasons.append("Recent IPO with no profits [E]")
    if mx is None and m["ret_6m"] is None:
        g.status = UNVERIFIED if g.status == PASS else g.status
        g.reasons.append("No price history to check the lottery profile")
    if g.status == PASS:
        g.reasons.append("Not a lottery profile")
    return g


def macro_survival(m, q, regime_name, sector, cfg=DEFAULT) -> Gate:
    g = Gate("macro_survival", PASS)
    se = _stressed_ebitda(m, cfg.stress_revenue_drop)
    debt = m["debt"] or 0.0
    extra_interest = debt * cfg.stress_rate_bp / 10_000
    interest = (m["interest_expense"] or 0.0) + extra_interest
    if se is None:
        g.status = UNVERIFIED
        g.reasons.append("Cannot run the combined stress (+200bp, -30% revenue)")
    elif se <= interest and not m["net_cash"]:
        g.status = FAIL
        g.reasons.append(f"Fails +{cfg.stress_rate_bp:.0f}bp rates with -30% revenue: stressed EBITDA {se:,.0f} vs interest {interest:,.0f} [J]")
    else:
        g.reasons.append(f"Survives +{cfg.stress_rate_bp:.0f}bp rates and -30% revenue")
    if q.foreign_currency_debt and not m["net_cash"]:
        g.status = FAIL
        g.reasons.append("Foreign-currency debt without net cash: fails the -15% currency stress [J]")
    if q.oil_sensitive and not m["net_cash"] and regime_name in ("AMBER", "RED"):
        g.status = FAIL
        g.reasons.append("Oil-sensitive and levered in an AMBER/RED regime: fails the +$30 oil stress [J]")
    if sector is not None and sector.overheated:
        # handled in classify(): blocked unless score >= overheated_override_score, then <=2% starter only
        g.reasons.append("Industry is GSY-overheated [E]: blocked unless the score clears the override bar")
    return g
