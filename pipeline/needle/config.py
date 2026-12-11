"""Every threshold the pipeline uses, in one place.

Each value carries the evidence tag from the research reports in ../reports/:
  E = evidence-backed (peer-reviewed or primary data)
  S = secondary or unverified source
  J = judgment call: a starting parameter to backtest, not a law

Change numbers here, never inside the scoring code, so a backtest can sweep
them and the Deflated Sharpe / multiple-testing caveat stays honest: count
every variant you try.
"""

from dataclasses import dataclass, field


@dataclass
class Thresholds:
    # --- Universe / size (Sleeve B needle band) ---------------------------
    needle_mcap_min_usd: float = 20e6    # S Yartseva / MO; band J
    needle_mcap_max_usd: float = 350e6   # S Yartseva avg start ~$348M
    neglect_mcap_usd: float = 250e6      # E size/coverage; J cutoff
    india_needle_mcap_max_inr: float = 3_000e7  # ₹3,000 cr, S MO; J

    # --- Valuation ----------------------------------------------------------
    fcf_yield_min: float = 0.08          # S Yartseva
    fcf_yield_full: float = 0.10         # J points
    pe_needle_max: float = 15.0          # S MO (12-15)
    pe_full_marks: float = 10.0          # J
    pe_hard_cap: float = 25.0            # J
    pe_never: float = 50.0               # S MO: >=50x wealth-destroying
    ev_ebit_max: float = 10.0            # J
    ncav_buy: float = 1.0                # E Oppenheimer: price <= NCAV
    ncav_best: float = 0.67              # E Graham 2/3 rule
    pb_deep_value: float = 0.7           # J
    pb_top30_proxy: float = 1.5          # J proxy for "top 30% book-to-market" without a cross-section
    pb_top_decile_proxy: float = 0.8     # J proxy for "top decile book-to-market"

    # --- Quality / F-score ---------------------------------------------------
    fscore_min: int = 6                  # E (small, low-coverage names); cutoff J
    fscore_full: int = 7
    fscore_exclude_at_or_below: int = 3  # E as loser filter; cutoff J

    # --- Balance sheet / survival -------------------------------------------
    net_debt_ebitda_max: float = 2.0     # J
    interest_cover_min: float = 4.0      # J
    fcf_over_interest_min: float = 1.2   # J (levered but deleveraging)
    stress_revenue_drop: float = 0.30    # J (survives -30% revenue)
    stress_rate_bp: float = 200          # J macro-survival gate
    stress_fx_drop: float = 0.15         # J
    max_dilution_needle: float = 0.02    # S/J 2%/yr
    serial_diluter: float = 0.10         # J fail integrity gate above 10%/yr
    ocf_ni_min: float = 0.7              # E accruals red flag; cutoff J
    receivables_vs_sales_gap: float = 0.20  # E forensic accrual flag; gap J
    promoter_pledge_max_pct: float = 5.0    # J (India)

    # --- Price action / lottery ------------------------------------------------
    runup_exclude: float = 0.50          # S Yartseva (short-term momentum negative)
    max_daily_proxy: float = 0.10        # E Bali-Cakici-Whitelaw MAX; absolute proxy J
    basing_days: int = 63                # J "no new low for a quarter"
    beaten_down: float = 0.40            # E Bessembinder prior drawdown; J

    # --- Tradability ------------------------------------------------------------
    adv_multiple: float = 10.0           # J median daily value >= 10x daily order
    accumulate_days: int = 5             # J
    position_size: float = 0.04          # J (3-5% needles)

    # --- Sector (Greenwood-Shleifer-You) ---------------------------------------
    gsy_overheat_net_runup: float = 1.00  # E ~50% crash odds in 2 years
    gsy_extreme_net_runup: float = 1.50   # E ~80%
    overheated_override_score: float = 85.0  # J starter <=2% only

    # --- Macro regime -------------------------------------------------------------
    trend_band: float = 0.02             # J 2% band around 10-month SMA
    trend_months: int = 10               # E Faber
    hy_stress_rise_bp: float = 150       # J
    hy_blood_level: float = 6.5          # S Verdad via Idea Farm
    ccc_stress_rise_bp: float = 300      # J
    ten_year_amber: float = 5.0          # J
    real_yield_rise_bp_6m: float = 75    # J
    dollar_yoy_amber: float = 0.05       # S UBS
    oil_yoy_amber: float = 0.50          # E Hamilton; threshold J
    margin_debt_yoy_amber: float = 0.40  # S Leuthold
    concentration_amber: float = 0.35    # J
    cape_amber: float = 35.0             # J
    amber_cap: int = 6

    # --- Decision rules by regime (scorecard v2) ------------------------------
    full_bar: dict = field(default_factory=lambda: {"GREEN": 70, "AMBER": 75, "RED": None, "BLOOD": 65})
    starter_bar: dict = field(default_factory=lambda: {"GREEN": 60, "AMBER": 65, "RED": None, "BLOOD": 55})
    sleeve_a_min_fraction: float = 0.60  # 30 of 50 points in the original card

    # --- Data quality -------------------------------------------------------------
    min_confidence: float = 0.55         # below this, classify as INSUFFICIENT_DATA
    report_lag_days: int = 90            # non-PIT providers: assume a filing lag after fiscal year end


DEFAULT = Thresholds()

# Portfolio-level base rates from the research (NOT single-stock probabilities).
# They describe what a diversified basket of names in a class did historically,
# so a single stock's dispersion is much wider. Replace with your own numbers
# from `needle calibrate` once you have a point-in-time backtest.
BASE_RATES = {
    "NEEDLE_FULL": "Basket of small, cheap, FCF-rich names: ~15-22%/yr compounded after costs; "
                   "~33-41% of years above +30%, ~7-15% below -20%; 40-75% drawdowns in crises "
                   "[S/J: Yartseva, Oppenheimer, Nifty Microcap 250, modelled].",
    "NEEDLE_STARTER": "Same profile as NEEDLE_FULL with weaker evidence for this name; size as a starter.",
    "DEEP_VALUE": "Net-net / low-P/B + F-score basket: US net-nets 28.2%/yr 1970-83 (gross), Japan ~20%/yr "
                  "2010-24 (gross); edge is at basket level and decayed after ~2004 [E/S].",
    "SPECIAL_SITUATION": "Event-driven, lower market beta; outcome depends on the event, not the market [E/S].",
    "QUALIFIES_REGIME_BLOCKED": "Stock qualifies, but the macro regime is RED: no new needles until AMBER/BLOOD.",
    "WATCH": "No measurable edge yet: expect roughly market-like returns with stock-specific noise.",
    "PASS": "Fails the cheapness or quality bar: no evidence-based edge.",
    "AVOID_LOTTERY": "Lottery / froth profile (MAX, >50% short-term run-up, P/E >= 50): historically "
                     "below-average returns with high volatility [E Bali et al.; S Yartseva, MO].",
    "AVOID_OVERHEATED": "Industry up >=100% net of market in 2 years: ~50% odds of a 40% crash within 2 years "
                        "(~80% at 150%), average returns not lower [E Greenwood-Shleifer-You].",
    "AVOID_PERMANENT_LOSS": "Fails survival or integrity: the Bessembinder loser profile "
                            "(levered, unprofitable) - risk of permanent capital loss [E].",
    "INSUFFICIENT_DATA": "Too many inputs missing to classify honestly; supply more data.",
}
