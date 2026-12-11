"""Global stocks via yfinance (optional: `pip install yfinance`). Covers
India (.NS / .BO), Japan (.T), Europe, etc.

Limits, stated plainly: yfinance gives ~4 years of annual statements with no
filing dates, so fundamentals are assumed public `report_lag_days` after the
fiscal year end (not strictly point-in-time). Its `info` block (analysts,
ownership) describes today and is ignored for historical as-of dates."""

from __future__ import annotations

from datetime import date

from ..models import AnnualFinancials, PriceBar, Qualitative
from .base import DataUnavailable, Provider, RawCompany

ROWS = {
    "revenue": ["Total Revenue", "Operating Revenue"],
    "gross_profit": ["Gross Profit"],
    "ebit": ["Operating Income", "EBIT"],
    "ebitda": ["EBITDA", "Normalized EBITDA"],
    "depreciation": ["Reconciled Depreciation", "Depreciation And Amortization"],
    "net_income": ["Net Income", "Net Income Common Stockholders"],
    "interest_expense": ["Interest Expense", "Interest Expense Non Operating"],
    "total_assets": ["Total Assets"],
    "current_assets": ["Current Assets"],
    "total_liabilities": ["Total Liabilities Net Minority Interest"],
    "current_liabilities": ["Current Liabilities"],
    "equity": ["Stockholders Equity", "Common Stock Equity"],
    "total_debt": ["Total Debt"],
    "long_term_debt": ["Long Term Debt"],
    "cash": ["Cash And Cash Equivalents", "Cash Cash Equivalents And Short Term Investments"],
    "shares": ["Ordinary Shares Number", "Share Issued"],
    "receivables": ["Accounts Receivable", "Receivables"],
    "inventory": ["Inventory"],
    "cfo": ["Operating Cash Flow", "Cash Flow From Continuing Operating Activities"],
    "capex": ["Capital Expenditure"],
}


def _val(df, names, col):
    if df is None or getattr(df, "empty", True):
        return None
    for n in names:
        if n in df.index:
            v = df.loc[n, col]
            try:
                v = float(v)
            except (TypeError, ValueError):
                continue
            if v == v:  # not NaN
                return v
    return None


class YFinanceProvider(Provider):
    name = "yf"

    def __init__(self):
        try:
            import yfinance  # noqa: F401
        except ImportError as exc:
            raise DataUnavailable("yfinance is not installed: pip install yfinance") from exc

    def resolve(self, query: str) -> str:
        import yfinance as yf
        if "." in query or query.isupper():
            return query
        try:
            quotes = yf.Search(query, max_results=5).quotes
        except Exception as exc:
            raise DataUnavailable(f"search failed for '{query}': {exc}") from exc
        if not quotes:
            raise DataUnavailable(f"no Yahoo symbol matches '{query}'")
        return quotes[0]["symbol"]

    def load(self, symbol: str) -> RawCompany:
        import yfinance as yf
        t = yf.Ticker(symbol)
        try:
            hist = t.history(period="max", auto_adjust=False)
        except Exception as exc:
            raise DataUnavailable(f"price history failed for {symbol}: {exc}") from exc
        prices = [PriceBar(idx.date(), float(row["Close"]), float(row.get("Volume", 0) or 0) or None)
                  for idx, row in hist.iterrows()]

        inc, bal, cf = t.income_stmt, t.balance_sheet, t.cashflow
        cols = set()
        for df in (inc, bal, cf):
            if df is not None and not df.empty:
                cols.update(df.columns)
        versions = []
        for col in sorted(cols):
            a = AnnualFinancials(fiscal_end=col.date(), available=None)
            for fld, names in ROWS.items():
                for df in (inc, bal, cf):
                    v = _val(df, names, col) if df is not None and col in getattr(df, "columns", []) else None
                    if v is not None:
                        setattr(a, fld, v)
                        break
            if a.capex is not None:
                a.capex = abs(a.capex)
            if a.interest_expense is not None:
                a.interest_expense = abs(a.interest_expense)
            versions.append(a)

        info = {}
        try:
            info = t.info or {}
        except Exception:
            pass
        currency = info.get("financialCurrency") or info.get("currency") or "USD"
        fx_series = []
        if currency != "USD":
            try:
                fx = yf.Ticker(f"{currency}USD=X").history(period="max")
                fx_series = [(i.date(), float(r["Close"])) for i, r in fx.iterrows()]
            except Exception:
                pass
        qual = Qualitative(
            analyst_count=info.get("numberOfAnalystOpinions"),
            institutional_ownership_pct=(info.get("heldPercentInstitutions") or 0) * 100 if info.get("heldPercentInstitutions") is not None else None,
            insider_ownership_pct=(info.get("heldPercentInsiders") or 0) * 100 if info.get("heldPercentInsiders") is not None else None,
            forward_pe=info.get("forwardPE"),
        )
        country = {".NS": "IN", ".BO": "IN", ".T": "JP", ".L": "GB", ".KS": "KR", ".HK": "HK"}.get(
            "." + symbol.split(".")[-1] if "." in symbol else "", info.get("country", "US"))
        return RawCompany(
            ticker=symbol, name=info.get("longName") or symbol, country=country, currency=currency,
            fx_series=fx_series, industry=info.get("industry"), annual_versions=versions, prices=prices,
            qualitative=qual, qualitative_as_of=date.today(), pit_fundamentals=False,
            source="yfinance (statements not filing-dated)",
        )
