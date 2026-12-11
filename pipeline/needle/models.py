"""Data model. Everything the scoring code sees is point-in-time: a
CompanySnapshot built for date D contains only facts that were public on D.
Prices after D live in `forward_prices` and are used only by evaluate.py."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from typing import Optional


@dataclass
class AnnualFinancials:
    fiscal_end: date
    available: date                      # first date the figures were public (filed date, or fiscal_end + lag)
    revenue: Optional[float] = None
    gross_profit: Optional[float] = None
    ebit: Optional[float] = None
    ebitda: Optional[float] = None
    depreciation: Optional[float] = None
    net_income: Optional[float] = None
    cfo: Optional[float] = None
    capex: Optional[float] = None        # positive number = cash spent
    total_assets: Optional[float] = None
    current_assets: Optional[float] = None
    total_liabilities: Optional[float] = None
    current_liabilities: Optional[float] = None
    equity: Optional[float] = None
    total_debt: Optional[float] = None
    long_term_debt: Optional[float] = None
    cash: Optional[float] = None
    interest_expense: Optional[float] = None  # positive number
    impairment: Optional[float] = None        # non-cash goodwill/intangible/asset impairment charged in EBIT
    shares: Optional[float] = None
    receivables: Optional[float] = None
    inventory: Optional[float] = None

    def get(self, name):
        return getattr(self, name, None)


@dataclass
class PriceBar:
    day: date
    close: float
    volume: Optional[float] = None


@dataclass
class Qualitative:
    """Inputs no free data feed provides reliably. All optional; anything left
    as None is reported as UNVERIFIED and costs confidence, never points by
    assumption."""
    analyst_count: Optional[int] = None
    institutional_ownership_pct: Optional[float] = None
    insider_buying_12m: Optional[bool] = None       # opportunistic (non-routine) buying
    insider_ownership_pct: Optional[float] = None
    promoter_pledge_pct: Optional[float] = None     # India
    governance_flag: Optional[bool] = None
    auditor_resignation: Optional[bool] = None
    going_concern: Optional[bool] = None
    catalysts: list = field(default_factory=list)   # spin_off, buyback, activist, conversion, post_reorg, structural, odd_lot
    forward_pe: Optional[float] = None
    expected_eps_growth_5y: Optional[float] = None  # your estimate, e.g. 0.15
    rerating_potential: Optional[float] = None      # e.g. 2.0 = P/E can double
    foreign_currency_debt: Optional[bool] = None
    oil_sensitive: Optional[bool] = None
    years_listed: Optional[float] = None
    circle_of_competence: Optional[bool] = None     # can you explain how it makes money and what kills it?


@dataclass
class CompanySnapshot:
    ticker: str
    name: str
    as_of: date
    country: str = "US"
    currency: str = "USD"
    usd_per_unit: float = 1.0               # FX to convert market cap to USD for size bands
    industry: Optional[str] = None
    annuals: list = field(default_factory=list)          # AnnualFinancials, oldest -> newest, all available <= as_of
    prices: list = field(default_factory=list)           # PriceBar <= as_of
    forward_prices: list = field(default_factory=list)   # PriceBar > as_of (evaluation only)
    qualitative: Qualitative = field(default_factory=Qualitative)
    source: str = ""
    pit_fundamentals: bool = True           # False when the provider cannot prove filing dates
    notes: list = field(default_factory=list)
