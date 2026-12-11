"""US companies from SEC EDGAR XBRL company facts: free, no key, and truly
point-in-time, because every fact carries the date it was filed.

Prices come from Stooq's free daily CSV (the same source the Value Wiki site
uses). Set NEEDLE_USER_AGENT to identify yourself to the SEC."""

from __future__ import annotations

import json
from collections import defaultdict
from datetime import date

from ..models import AnnualFinancials
from .base import DataUnavailable, Provider, RawCompany, http_get, parse_date
from .stooq import stooq_prices
from .yahoo import yahoo_prices

TICKERS_URL = "https://www.sec.gov/files/company_tickers.json"
FACTS_URL = "https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json"

ANNUAL_FORMS = {"10-K", "10-K/A", "20-F", "20-F/A", "40-F", "40-F/A", "10-KT"}

# field -> candidate us-gaap tags, first match wins
TAGS = {
    "revenue": ["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax", "SalesRevenueNet",
                "RevenueFromContractWithCustomerIncludingAssessedTax", "SalesRevenueGoodsNet"],
    "gross_profit": ["GrossProfit"],
    "ebit": ["OperatingIncomeLoss"],
    "net_income": ["NetIncomeLoss", "ProfitLoss", "NetIncomeLossAvailableToCommonStockholdersBasic"],
    "cfo": ["NetCashProvidedByUsedInOperatingActivities",
            "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations"],
    "capex": ["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets"],
    "depreciation": ["DepreciationDepletionAndAmortization", "DepreciationAndAmortization",
                     "DepreciationAmortizationAndAccretionNet", "Depreciation"],
    "total_assets": ["Assets"],
    "current_assets": ["AssetsCurrent"],
    "total_liabilities": ["Liabilities"],
    "current_liabilities": ["LiabilitiesCurrent"],
    "equity": ["StockholdersEquity", "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest"],
    "long_term_debt": ["LongTermDebtNoncurrent", "LongTermDebt", "LongTermDebtAndCapitalLeaseObligations"],
    "debt_current": ["LongTermDebtCurrent", "DebtCurrent", "ShortTermBorrowings"],
    "cash": ["CashAndCashEquivalentsAtCarryingValue",
             "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents", "Cash"],
    "interest_expense": ["InterestExpense", "InterestExpenseNonoperating", "InterestExpenseDebt", "InterestPaidNet"],
    "shares_gaap": ["WeightedAverageNumberOfDilutedSharesOutstanding", "CommonStockSharesOutstanding",
                    "WeightedAverageNumberOfSharesOutstandingBasic"],
    "receivables": ["AccountsReceivableNetCurrent", "ReceivablesNetCurrent"],
    "inventory": ["InventoryNet"],
    "liab_and_equity": ["LiabilitiesAndStockholdersEquity"],
    "impairment_total": ["AssetImpairmentCharges", "GoodwillAndIntangibleAssetImpairment"],
    "impairment_goodwill": ["GoodwillImpairmentLoss"],
    "impairment_intangible": ["ImpairmentOfIntangibleAssetsExcludingGoodwill",
                              "ImpairmentOfIntangibleAssetsIndefinitelivedExcludingGoodwill",
                              "ImpairmentOfIntangibleAssetsFinitelived"],
}


def _is_annual_duration(f) -> bool:
    if "start" not in f:
        return True  # instant fact
    days = (parse_date(f["end"]) - parse_date(f["start"])).days
    return 330 <= days <= 400


class SecProvider(Provider):
    name = "sec"

    def __init__(self):
        self._tickers = None

    def _ticker_index(self):
        if self._tickers is None:
            self._tickers = json.loads(http_get(TICKERS_URL, max_age_hours=168))
        return self._tickers

    def resolve(self, query: str) -> str:
        q = query.strip().lower()
        rows = list(self._ticker_index().values())
        for r in rows:
            if r["ticker"].lower() == q:
                return r["ticker"]
        hits = [r for r in rows if q in r["title"].lower()]
        if not hits:
            raise DataUnavailable(f"no SEC registrant matches '{query}'")
        hits.sort(key=lambda r: len(r["title"]))
        return hits[0]["ticker"]

    def load(self, symbol: str) -> RawCompany:
        row = next((r for r in self._ticker_index().values() if r["ticker"].upper() == symbol.upper()), None)
        if row is None:
            raise DataUnavailable(f"ticker {symbol} not in SEC list")
        facts = json.loads(http_get(FACTS_URL.format(cik=int(row["cik_str"]))))
        versions = parse_company_facts(facts)
        prices, note = [], None
        try:
            prices = yahoo_prices(symbol.upper().replace(".", "-"))
        except DataUnavailable:
            try:
                prices = stooq_prices(f"{symbol.lower().replace('.', '-')}.us")
            except DataUnavailable as exc:
                note = f"price data unavailable: {exc}"
        raw = RawCompany(ticker=symbol.upper(), name=row["title"], country="US", currency="USD",
                         annual_versions=versions, prices=prices, pit_fundamentals=True,
                         source="SEC EDGAR companyfacts + Yahoo/Stooq prices")
        if note:
            raw.notes.append(note)
        return raw


def parse_company_facts(facts: dict) -> list:
    """Return AnnualFinancials versions keyed by (fiscal_end, filed date)."""
    gaap = facts.get("facts", {}).get("us-gaap", {})
    dei = facts.get("facts", {}).get("dei", {})

    # values[(end, filed)][field] = val
    values = defaultdict(dict)
    fiscal_ends = set()
    for fld, tags in TAGS.items():
        for tag in tags:
            node = gaap.get(tag)
            if not node:
                continue
            units = node.get("units", {})
            series = units.get("USD") or units.get("shares") or next(iter(units.values()), [])
            for f in series:
                if f.get("form") not in ANNUAL_FORMS or not _is_annual_duration(f):
                    continue
                key = (parse_date(f["end"]), parse_date(f["filed"]))
                if fld not in values[key]:  # tags iterate in priority order, so the best tag wins per period
                    values[key][fld] = float(f["val"])
                if fld in ("revenue", "net_income") and "start" in f:
                    fiscal_ends.add(parse_date(f["end"]))

    # cover-page shares outstanding (most current count at filing)
    cover = {}
    for f in dei.get("EntityCommonStockSharesOutstanding", {}).get("units", {}).get("shares", []):
        if f.get("form") in ANNUAL_FORMS:
            cover[parse_date(f["filed"])] = float(f["val"])

    out = []
    for (end, filed), v in sorted(values.items()):
        if end not in fiscal_ends:
            continue
        a = AnnualFinancials(fiscal_end=end, available=filed)
        for fld in ("revenue", "gross_profit", "ebit", "net_income", "cfo", "capex", "depreciation",
                    "total_assets", "current_assets", "total_liabilities", "current_liabilities", "equity",
                    "long_term_debt", "cash", "interest_expense", "receivables", "inventory"):
            if fld in v:
                setattr(a, fld, v[fld])
        if a.total_liabilities is None and "liab_and_equity" in v and a.equity is not None:
            a.total_liabilities = v["liab_and_equity"] - a.equity
        if a.long_term_debt is not None or "debt_current" in v:
            a.total_debt = (a.long_term_debt or 0.0) + v.get("debt_current", 0.0)
        parts = v.get("impairment_goodwill", 0.0) + v.get("impairment_intangible", 0.0)
        a.impairment = max(v.get("impairment_total", 0.0), parts) if ("impairment_total" in v or parts) else None
        if a.ebit is not None and a.depreciation is not None:
            a.ebitda = a.ebit + a.depreciation
        a.shares = cover.get(filed, v.get("shares_gaap"))
        out.append(a)
    return out
