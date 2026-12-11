"""Scorecard v2 (100 points: 88 stock-level + 12 macro/sector fit, minus a
10-point GSY penalty), the turning-point catalyst detector, and the sleeve
A / sleeve B screens. Point splits inside each block are [J]."""

from __future__ import annotations

from dataclasses import dataclass, field

from .config import DEFAULT

STRUCTURAL = {"spin_off", "activist", "conversion", "post_reorg", "structural", "odd_lot", "governance_reform"}
SPECIAL_SITS = {"spin_off", "activist", "conversion", "post_reorg", "odd_lot"}


@dataclass
class Block:
    name: str
    points: float
    max_points: float
    reasons: list = field(default_factory=list)


def detect_catalysts(m, q) -> list:
    """Return (name, evidence) tuples for the six turning-point catalysts."""
    out = []
    ag, agp, eg, egp = m["asset_growth"], m["asset_growth_prev"], m["ebitda_growth"], m["ebitda_growth_prev"]
    if None not in (ag, agp, eg, egp) and ag < agp and eg > egp and eg > 0:
        out.append(("capex_digested", f"asset growth slowed {agp:+.0%} -> {ag:+.0%} while EBITDA growth rose {egp:+.0%} -> {eg:+.0%} [S Yartseva]"))
    f, fp, fy = m["fcf"], m["fcf_prev"], m["fcf_yield"]
    if f is not None and fp is not None and f > 0 and (fp <= 0 or f >= 1.5 * fp) and (fy or 0) >= 0.08:
        out.append(("fcf_inflection", f"FCF {fp:,.0f} -> {f:,.0f}, yield {fy:.1%} [S Yartseva]"))
    nd, ndp, ndp2 = m["net_debt"], m["net_debt_prev"], m["net_debt_prev2"]
    if None not in (nd, ndp, ndp2) and ndp > 0 and nd < ndp < ndp2:
        out.append(("deleveraging", f"net debt falling two years running: {ndp2:,.0f} -> {ndp:,.0f} -> {nd:,.0f} [S Verdad; J]"))
    sc, pb = m["share_change_1y"], m["pb"]
    if sc is not None and sc <= -0.01 and pb is not None and pb <= DEFAULT.pb_top30_proxy:
        out.append(("value_buyback", f"share count {sc:+.1%} at P/B {pb:.2f}: value buyback (+45.3% over 4 yrs) [E Ikenberry]"))
    if q.insider_buying_12m:
        out.append(("insider_buying", "opportunistic insider/promoter buying in last 12 months (~82bp/month) [E Cohen-Malloy-Pomorski]"))
    for c in q.catalysts or []:
        if c in STRUCTURAL:
            out.append(("structural:" + c, f"{c.replace('_', ' ')} [E/S]"))
    return out


def needle_screens(m, snap, cfg=DEFAULT) -> dict:
    """Sleeve-B hard screens -> {screen: True/False/None}."""
    mc = m["market_cap_usd"]
    india = snap.country.upper() in ("IN", "INDIA")
    if india and m["market_cap"] is not None and snap.currency == "INR":
        size_ok = m["market_cap"] <= cfg.india_needle_mcap_max_inr and (mc is None or mc >= cfg.needle_mcap_min_usd)
    else:
        size_ok = None if mc is None else cfg.needle_mcap_min_usd <= mc <= cfg.needle_mcap_max_usd
    pe = m["forward_pe"] or m["pe"]
    ag, eg = m["asset_growth"], m["ebitda_growth"]
    return {
        "market_cap_band": size_ok,
        "fcf_yield>=8%": None if m["fcf_yield"] is None else m["fcf_yield"] >= cfg.fcf_yield_min,
        "pe<=15": None if pe is None else pe <= cfg.pe_needle_max,
        "ev_ebit<=10": None if m["ev_ebit"] is None else m["ev_ebit"] <= cfg.ev_ebit_max,
        "fscore>=6": None if m["fscore"] is None else m["fscore"] >= cfg.fscore_min,
        "asset_growth<=ebitda_growth": None if ag is None or eg is None else ag <= eg,
        "dilution<=2%/yr": None if m["dilution_per_year"] is None else m["dilution_per_year"] <= cfg.max_dilution_needle,
    }


def sleeve_a_eligible(m, cfg=DEFAULT):
    p2n, pb, f = m["price_to_ncav"], m["pb"], m["fscore"]
    if p2n is not None and p2n <= cfg.ncav_buy:
        return True, f"net-net: price {p2n:.2f}x NCAV{' (below 2/3 - best)' if p2n <= cfg.ncav_best else ''} [E Oppenheimer]"
    if pb is not None and pb <= cfg.pb_deep_value and f is not None and f >= cfg.fscore_min:
        return True, f"P/B {pb:.2f} <= {cfg.pb_deep_value} with F-score {f} [E Piotroski]"
    if m["net_cash"] and m["ev"] is not None and m["ebit"] and m["ebit"] > 0 and m["ev"] / m["ebit"] <= 4:
        return True, f"net-cash, EV/EBIT {m['ev'] / m['ebit']:.1f}x [J]"
    return False, "not a net-net, low-P/B + F-score, or net-cash bargain"


def score(m, snap, catalysts, sector, regime_name, cfg=DEFAULT) -> list:
    q = snap.qualitative
    blocks = []

    # 1. Cheapness (22)
    b = Block("cheapness", 0, 22)
    fy = m["fcf_yield"]
    if fy is not None:
        pts = 12 if fy >= cfg.fcf_yield_full else 9 if fy >= cfg.fcf_yield_min else 5 if fy >= 0.05 else 2 if fy > 0 else 0
        b.points += pts
        b.reasons.append(f"FCF yield {fy:.1%} -> {pts}/12")
    else:
        b.reasons.append("FCF yield unknown -> 0/12")
    pe = m["forward_pe"] or m["pe"]
    p2n = m["price_to_ncav"]
    if (pe is not None and pe <= cfg.pe_full_marks) or (p2n is not None and p2n <= 1):
        pts = 6
    elif pe is not None and pe <= cfg.pe_needle_max:
        pts = 4
    elif pe is not None and pe <= cfg.pe_hard_cap:
        pts = 2
    else:
        pts = 0
    b.points += pts
    b.reasons.append(f"P/E {'n/a' if pe is None else f'{pe:.1f}x'}"
                     f"{'' if p2n is None else f', price/NCAV {p2n:.2f}'} -> {pts}/6")
    pb = m["pb"]
    pts = 0 if pb is None else 4 if pb <= cfg.pb_top_decile_proxy else 2.5 if pb <= cfg.pb_top30_proxy else 1 if pb <= 3 else 0
    b.points += pts
    b.reasons.append(f"P/B {'n/a' if pb is None else f'{pb:.2f}'} -> {pts}/4 (book-to-market proxy)")
    blocks.append(b)

    # 2. Turning point (18)
    b = Block("turning_point", 0, 18)
    n = len(catalysts)
    b.points = 18 if n >= 2 else 9 if n == 1 else 0
    b.reasons += [c[1] for c in catalysts] or ["No turning-point catalyst detected"]
    blocks.append(b)

    # 3. Profitability and improvement (13)
    b = Block("profitability", 0, 13)
    f = m["fscore"]
    if f is not None:
        pts = 7 if f >= cfg.fscore_full else 5 if f >= 6 else 3 if f >= 5 else 1 if f >= 4 else 0
        b.points += pts
        b.reasons.append(f"F-score {f}/9 -> {pts}/7")
    else:
        b.reasons.append("F-score not computable (need 2 years) -> 0/7")
    rising = None
    if m["roa"] is not None and m["roa_prev"] is not None:
        rising = m["roa"] > m["roa_prev"]
    if m["roce"] is not None and m["roce_prev"] is not None:
        rising = bool(rising) or m["roce"] > m["roce_prev"]
    if rising:
        b.points += 3
        b.reasons.append("ROA/ROCE rising -> 3/3")
    if m["ebitda"] is not None and m["ebitda"] > 0:
        b.points += 3
        b.reasons.append("Positive EBITDA -> 3/3")
    blocks.append(b)

    # 4. Neglect and size (8)
    b = Block("neglect_size", 0, 8)
    mc = m["market_cap_usd"]
    if mc is not None:
        pts = 4 if mc < cfg.neglect_mcap_usd else 2 if mc < 500e6 else 0
        b.points += pts
        b.reasons.append(f"Market cap ${mc / 1e6:,.0f}M -> {pts}/4")
    if q.analyst_count is not None:
        pts = 2 if q.analyst_count <= 1 else 1 if q.analyst_count <= 3 else 0
        b.points += pts
        b.reasons.append(f"{q.analyst_count} analysts -> {pts}/2")
    else:
        b.reasons.append("Analyst coverage unknown -> 0/2")
    if q.institutional_ownership_pct is not None:
        io = q.institutional_ownership_pct
        pts = 2 if io < 20 else 1 if io < 40 else 0
        b.points += pts
        b.reasons.append(f"Institutional ownership {io:.0f}% -> {pts}/2")
    blocks.append(b)

    # 5. Insider alignment (9)
    b = Block("insider_alignment", 0, 9)
    if q.insider_buying_12m:
        b.points += 5
        b.reasons.append("Opportunistic insider buying -> 5/5 [E]")
    elif q.insider_buying_12m is None:
        b.reasons.append("Insider buying unknown -> 0/5 (check filings / bulk deals)")
    if q.insider_ownership_pct is not None:
        pts = 2 if q.insider_ownership_pct >= 10 else 1 if q.insider_ownership_pct >= 5 else 0
        b.points += pts
        b.reasons.append(f"Insider ownership {q.insider_ownership_pct:.0f}% -> {pts}/2")
    india = snap.country.upper() in ("IN", "INDIA")
    if q.promoter_pledge_pct == 0 or (not india and q.promoter_pledge_pct is None and q.insider_ownership_pct is not None):
        b.points += 2
        b.reasons.append("No pledged shares -> 2/2")
    blocks.append(b)

    # 6. Capital allocation (9)
    b = Block("capital_allocation", 0, 9)
    ag, eg = m["asset_growth"], m["ebitda_growth"]
    if ag is not None and eg is not None:
        if ag <= eg:
            b.points += 5
            b.reasons.append(f"Asset growth {ag:+.0%} <= EBITDA growth {eg:+.0%} -> 5/5 [S Yartseva; E investment factor]")
        else:
            b.reasons.append(f"Asset growth {ag:+.0%} > EBITDA growth {eg:+.0%} -> 0/5 (Yartseva warning sign)")
    d = m["dilution_per_year"]
    if d is not None:
        pts = 4 if d <= 0.005 else 2 if d <= cfg.max_dilution_needle else 0
        b.points += pts
        b.reasons.append(f"Share count {d:+.1%}/yr -> {pts}/4")
    blocks.append(b)

    # 7. Runway (9)
    b = Block("runway", 0, 9)
    if q.expected_eps_growth_5y is not None and q.rerating_potential is not None:
        g, r = q.expected_eps_growth_5y, q.rerating_potential
        pts = 9 if g >= 0.15 and r >= 1.5 else 5 if g >= 0.10 and r >= 1.2 else 2 if g > 0 else 0
        b.points = pts
        b.reasons.append(f"Your runway estimate: EPS {g:.0%}/yr, re-rating {r:.1f}x -> {pts}/9 [J]")
    else:
        rc = m["revenue_cagr"]
        if rc is not None:
            pts = 4 if rc >= 0.15 else 2 if rc >= 0.10 else 0
            b.points += pts
            b.reasons.append(f"Historical revenue CAGR {rc:.0%} -> {pts}/4 (proxy; add your own runway estimate)")
        if pe is not None and pe <= 12:
            b.points += 2
            b.reasons.append("P/E <= 12 leaves room for a 1.5-2.5x re-rating -> 2/5 [J]")
    blocks.append(b)

    # 8. Sector wind (8)
    b = Block("sector_wind", 0, 8)
    if sector is not None and sector.known:
        b.points = sector.points
        b.reasons += sector.reasons
    else:
        b.reasons.append("Sector wind unknown -> 0/8")
    blocks.append(b)

    # 9. Macro fit (4)
    b = Block("macro_fit", 0, 4)
    if regime_name in ("AMBER", "RED"):
        if m["net_cash"]:
            b.points += 2
            b.reasons.append("Net cash in a defensive regime -> 2")
        if q.foreign_currency_debt is False:
            b.points += 1
            b.reasons.append("No foreign-currency debt -> 1")
        if q.oil_sensitive is False:
            b.points += 1
            b.reasons.append("Low oil sensitivity -> 1")
    else:
        if eg is not None and m["revenue_growth"] is not None and eg > m["revenue_growth"] > 0:
            b.points += 4
            b.reasons.append("Operating leverage to recovery (EBITDA growing faster than sales) -> 4")
        elif m["net_cash"]:
            b.points += 2
            b.reasons.append("Net cash -> 2")
    blocks.append(b)

    # GSY penalty
    if sector is not None and sector.overheated:
        blocks.append(Block("gsy_penalty", -10, 0, ["Industry overheated (Greenwood-Shleifer-You) -> -10 [E]"]))
    return blocks
