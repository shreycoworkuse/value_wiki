"""Build point-in-time valuation snapshots from cached raw data.

For every (ticker, valuation date) the snapshot holds only information the
market could have known on that date:
  * XBRL facts are filtered to filed <= valuation date (latest filed version
    of each period wins, i.e. restatements count only once they were public).
  * Flow items are trailing-twelve-months: last 10-K + current YTD 10-Q
    - prior-year YTD (Damodaran uses TTM numbers).
  * Balance-sheet items are the latest instant filed before the date.
  * Price is the UNADJUSTED close (Yahoo split-adjusted close x later split
    ratios) so it is on the same basis as as-filed share counts.
  * Riskfree = FRED 10y on the date; ERP = Damodaran implied ERP at the start
    of that calendar year; industry data = Damodaran file published that
    January.
"""
import datetime as dt
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from universe import UNIVERSE, VALUATION_DATES  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")
RAW = os.path.join(ROOT, "data", "raw")
PROC = os.path.join(ROOT, "data", "processed")

TAGS = {
    "revenue": ["OilAndGasRevenue", "Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax",
                "RevenueFromContractWithCustomerIncludingAssessedTax", "SalesRevenueNet",
                "SalesRevenueGoodsNet", "SalesRevenueServicesNet", "RegulatedAndUnregulatedOperatingRevenue",
                "RefiningAndMarketingRevenue"],
    "ebit": ["OperatingIncomeLoss"],
    "pretax": ["IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest",
               "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments",
               "IncomeLossFromContinuingOperationsBeforeIncomeTaxesDomestic"],
    "tax": ["IncomeTaxExpenseBenefit"],
    "interest": ["InterestExpense", "InterestExpenseNonoperating", "InterestExpenseDebt",
                 "InterestAndDebtExpense", "InterestExpenseNet"],
    "rnd": ["ResearchAndDevelopmentExpense", "ResearchAndDevelopmentExpenseExcludingAcquiredInProcessCost"],
    "dna": ["DepreciationDepletionAndAmortization", "DepreciationAmortizationAndAccretionNet",
            "DepreciationAndAmortization", "Depreciation"],
    "capex": ["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets"],
    "net_income": ["NetIncomeLoss"],
    "dividends": ["PaymentsOfDividendsCommonStock", "PaymentsOfDividends", "DividendsCommonStockCash",
                  "DividendsCommonStock"],
    # instants
    "cash": ["CashAndCashEquivalentsAtCarryingValue", "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents",
             "CashAndDueFromBanks", "Cash"],
    "st_inv": ["ShortTermInvestments", "MarketableSecuritiesCurrent", "AvailableForSaleSecuritiesDebtSecuritiesCurrent",
               "AvailableForSaleSecuritiesCurrent"],
    "lt_inv": ["MarketableSecuritiesNoncurrent", "AvailableForSaleSecuritiesDebtSecuritiesNoncurrent",
               "AvailableForSaleSecuritiesNoncurrent", "LongTermInvestments"],
    "ltd_total": ["LongTermDebt", "LongTermDebtAndCapitalLeaseObligationsIncludingCurrentMaturities",
                  "DebtAndCapitalLeaseObligations", "DebtLongtermAndShorttermCombinedAmount"],
    "ltd_noncur": ["LongTermDebtNoncurrent", "LongTermDebtAndCapitalLeaseObligations", "LongTermDebtAndFinanceLeaseObligationsNoncurrent"],
    "ltd_cur": ["LongTermDebtCurrent", "LongTermDebtAndCapitalLeaseObligationsCurrent", "DebtCurrent"],
    "st_debt": ["ShortTermBorrowings", "CommercialPaper", "OtherShortTermBorrowings"],
    "op_lease": ["OperatingLeaseLiability"],
    "op_lease_noncur": ["OperatingLeaseLiabilityNoncurrent"],
    "op_lease_cur": ["OperatingLeaseLiabilityCurrent"],
    "lease_commit_total": ["OperatingLeasesFutureMinimumPaymentsDue"],
    "lease_commit_y1": ["OperatingLeasesFutureMinimumPaymentsDueCurrent"],
    "equity": ["StockholdersEquity", "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest"],
    "minority": ["MinorityInterest"],
    "equity_inv": ["EquityMethodInvestments", "LongTermInvestmentsAndReceivablesNet"],
    # non-recurring write-downs inside operating income (v2: added back)
    "impair": ["AssetImpairmentCharges", "GoodwillAndIntangibleAssetImpairment", "GoodwillImpairmentLoss",
               "ImpairmentOfLongLivedAssetsHeldForUse", "ImpairmentOfOilAndGasProperties",
               "ImpairmentOfIntangibleAssetsExcludingGoodwill", ],
}
FLOW = {"revenue", "ebit", "pretax", "tax", "interest", "rnd", "dna", "capex", "net_income", "dividends",
        "impair"}
# v2 data fix: income-statement items must describe the same period as revenue
# (the audit found EBIT facts reused for years, e.g. JNJ FY2015 EBIT in 2016-23)
SAME_PERIOD = {"ebit", "pretax", "tax", "interest", "net_income", "impair"}


def _d(s):
    return dt.date.fromisoformat(s)


class Facts:
    def __init__(self, ticker):
        j = json.load(open(os.path.join(RAW, "companyfacts", f"{ticker}.json")))
        self.gaap = j["facts"].get("us-gaap", {})
        self.dei = j["facts"].get("dei", {})
        # companies that re-registered under a new CIK after a reorganisation
        # (Alphabet 2015, Disney 2019, Exxon 2025): merge the predecessor's facts
        old = os.path.join(RAW, "companyfacts", f"{ticker}__old.json")
        if os.path.exists(old):
            jo = json.load(open(old))["facts"]
            for ns, mine in (("us-gaap", self.gaap), ("dei", self.dei)):
                for tag, body in jo.get(ns, {}).items():
                    tgt = mine.setdefault(tag, {"units": {}})
                    for unit, facts in body["units"].items():
                        tgt["units"].setdefault(unit, [])
                        tgt["units"][unit] = facts + tgt["units"][unit]

    def series(self, tag, unit="USD"):
        if tag not in self.gaap:
            return []
        return self.gaap[tag]["units"].get(unit, [])

    # ---- generic point-in-time pickers -------------------------------
    @staticmethod
    def _known(facts, asof):
        out = [f for f in facts if f["filed"] <= asof and f.get("form", "").startswith(("10-K", "10-Q", "8-K", "20-F", "10-KT"))]
        return out

    def instant(self, key, asof):
        best = None  # (end, priority, filed, value)
        for pri, tag in enumerate(TAGS[key]):
            for f in self._known(self.series(tag), asof):
                if "start" in f:
                    continue
                cand = (f["end"], -pri, f["filed"], f["val"])
                if best is None or cand[:3] > best[:3]:
                    best = cand
        if best is None or (_d(asof) - _d(best[0])).days > 400:  # discontinued tag
            return np.nan, None
        return float(best[3]), best[0]

    def _durations(self, tag, asof):
        """dict (start,end) -> value, latest filed version known at asof."""
        best = {}
        for f in self._known(self.series(tag), asof):
            if "start" not in f:
                continue
            k = (f["start"], f["end"])
            if k not in best or f["filed"] > best[k][0]:
                best[k] = (f["filed"], f["val"])
        return {k: v[1] for k, v in best.items()}

    def annual_history(self, key, asof, n=6):
        """{fiscal_year_end: value} of full-year values, newest last; first tag
        that has the most recent year wins, gaps filled from other tags."""
        merged, oil = {}, {}
        for tag in TAGS[key]:
            d = self._durations(tag, asof)
            for (s, e), v in d.items():
                days = (_d(e) - _d(s)).days
                if not 350 <= days <= 380:
                    continue
                if key in ("revenue", "impair"):
                    if tag == "OilAndGasRevenue":
                        oil[e] = float(v)
                    merged[e] = max(merged.get(e, -np.inf), float(v))
                elif e not in merged:
                    merged[e] = float(v)
        merged.update(oil)
        ends = sorted(merged)[-n:]
        return {e: merged[e] for e in ends}

    def _ttm_one(self, tag, asof):
        d = self._durations(tag, asof)
        annual = {e: v for (s, e), v in d.items() if 350 <= (_d(e) - _d(s)).days <= 380}
        if not annual:
            return None
        ea = max(annual)
        val, end = float(annual[ea]), ea
        # year-to-date periods must START right after the last fiscal year
        # (otherwise a stand-alone quarter would be mistaken for YTD)
        ytd = [(e, s, v) for (s, e), v in d.items()
               if e > ea and 80 <= (_d(e) - _d(s)).days <= 290 and abs((_d(s) - _d(ea)).days) <= 10]
        if ytd:
            e, s, v = max(ytd)
            dur = (_d(e) - _d(s)).days
            prior = [pv for (ps, pe), pv in d.items()
                     if abs((_d(e) - _d(pe)).days - 365) <= 10 and abs((_d(pe) - _d(ps)).days - dur) <= 15]
            if prior:
                val, end = float(annual[ea]) + float(v) - float(prior[0]), e
        return end, val

    def ttm(self, key, asof):
        cands = []
        for pri, tag in enumerate(TAGS[key]):
            r = self._ttm_one(tag, asof)
            if r:
                cands.append((r[0], -pri, r[1], tag))
        if not cands:
            return np.nan, None
        latest = max(c[0] for c in cands)
        same = [c for c in cands if c[0] == latest]
        if key == "revenue":
            # revenue: oil majors' sales tag beats "revenues and other income";
            # otherwise the largest revenue tag is the total (others are parts)
            oil = [c for c in same if c[3] == "OilAndGasRevenue"]
            pick = oil[0] if oil else max(same, key=lambda c: c[2])
        elif key == "impair":
            pick = max(same, key=lambda c: c[2])
        else:
            pick = max(same, key=lambda c: c[1])  # tag priority
        return pick[2], pick[0]

    def shares(self, asof):
        """Shares outstanding from the cover page of the latest filing (all
        classes summed), falling back to balance-sheet / diluted counts."""
        facts = self.dei.get("EntityCommonStockSharesOutstanding", {}).get("units", {}).get("shares", [])
        facts = [f for f in facts if f["filed"] <= asof]
        if facts:
            last_accn = max(facts, key=lambda f: (f["filed"], f["end"]))["accn"]
            sub = [f for f in facts if f["accn"] == last_accn]
            last_end = max(f["end"] for f in sub)
            vals = {}
            for f in sub:
                if f["end"] == last_end:
                    vals[(f.get("frame"), f["val"], len(vals))] = f["val"]
            # identical duplicated rows (same value repeated) are collapsed
            uniq = []
            for f in sub:
                if f["end"] == last_end:
                    uniq.append(f["val"])
            total = float(sum(uniq)) if len(set(uniq)) == len(uniq) else float(sum(set(uniq)))
            filed = max(f["filed"] for f in sub)
            return total, filed, "dei_cover"
        for tag in ["CommonStockSharesOutstanding", "WeightedAverageNumberOfDilutedSharesOutstanding"]:
            fs = [f for f in self.series(tag, "shares") if f["filed"] <= asof]
            if fs:
                f = max(fs, key=lambda f: (f["end"], f["filed"]))
                return float(f["val"]), f["filed"], tag
        return np.nan, None, None

    def eps_implied_shares(self, asof):
        """Diluted shares implied by net income / diluted EPS for the latest
        period (EPS is one non-dimensional fact even for multi-class firms).
        Uses the most recent period whose |EPS| >= 0.25 to limit rounding error."""
        ni = self._durations("NetIncomeLoss", asof)
        eps = {}
        for tag in ("EarningsPerShareDiluted", "EarningsPerShareBasicAndDiluted"):
            for f in self._known(self.series(tag, "USD/shares"), asof):
                if "start" in f:
                    k = (f["start"], f["end"])
                    if k not in eps or f["filed"] > eps[k][0]:
                        eps[k] = (f["filed"], f["val"])
        cands = [(k[1], k) for k in eps if k in ni and abs(eps[k][1]) >= 0.25]
        if not cands:
            return np.nan, None
        _, k = max(cands)
        if (_d(asof) - _d(k[1])).days > 400:  # stale: tag discontinued
            return np.nan, None
        # per-share figures in a filing reflect splits up to its filing date
        return float(ni[k]) / float(eps[k][1]), eps[k][0]

    def diluted_weighted(self, asof):
        """Latest diluted weighted-average share count (non-dimensional only),
        with its filing date. Ignores mis-scaled values (< 1 million)."""
        fs = [f for f in self.series("WeightedAverageNumberOfDilutedSharesOutstanding", "shares")
              if f["filed"] <= asof and "start" in f and f["val"] >= 1e6]
        if not fs:
            return np.nan, None
        f = max(fs, key=lambda f: (f["end"], f["filed"]))
        if (_d(asof) - _d(f["end"])).days > 400:
            return np.nan, None
        return float(f["val"]), f["filed"]


# ---------------------------------------------------------------- prices
class Prices:
    def __init__(self, ticker):
        j = json.load(open(os.path.join(RAW, "prices", f"{ticker}.json")))["chart"]["result"][0]
        ts = pd.to_datetime(j["timestamp"], unit="s").normalize()
        q = j["indicators"]["quote"][0]
        self.df = pd.DataFrame({"close": q["close"], "adj": j["indicators"]["adjclose"][0]["adjclose"]},
                               index=ts).dropna()
        self.df = self.df[~self.df.index.duplicated(keep="last")]
        self.splits = [(pd.to_datetime(s["date"], unit="s").normalize(), s["numerator"] / s["denominator"])
                       for s in j.get("events", {}).get("splits", {}).values()]

    def split_adjust(self, shares, asof_end, date):
        """Restate a share count measured at `asof_end` to the basis of `date`
        by applying splits that happened in between."""
        if shares is None or np.isnan(shares) or asof_end is None:
            return shares
        f = 1.0
        for sd, ratio in self.splits:
            if pd.Timestamp(asof_end) < sd <= pd.Timestamp(date) and self.is_real_split(ratio):
                f *= ratio
        return shares * f

    @staticmethod
    def is_real_split(ratio):
        """Yahoo books some spin-offs as odd 'splits' (e.g. AT&T 1324:1000 for
        WarnerMedia). Those adjust historical prices but not share counts."""
        from fractions import Fraction
        fr = Fraction(ratio).limit_denominator(1000)
        return fr.numerator <= 30 and fr.denominator <= 30

    def at(self, date):
        date = pd.Timestamp(date)
        sub = self.df[self.df.index <= date]
        if sub.empty or (date - sub.index[-1]).days > 7:
            return None
        row = sub.iloc[-1]
        factor = 1.0
        for sd, ratio in self.splits:
            if sd > sub.index[-1]:
                factor *= ratio
        return {"px_date": sub.index[-1].date().isoformat(), "close_unadj": row["close"] * factor,
                "adj": row["adj"]}


def load_rates():
    """10-year Treasury yield. FRED refused downloads from this environment,
    so the CBOE ^TNX index (10y yield x 10) from Yahoo is used; it is checked
    against Damodaran's year-end T-bond rates in validate.py."""
    j = json.load(open(os.path.join(RAW, "prices", "TNX.json")))["chart"]["result"][0]
    ts = pd.to_datetime(j["timestamp"], unit="s").normalize()
    tnx = pd.Series(j["indicators"]["quote"][0]["close"], index=ts).dropna() / 100.0
    tnx = tnx[~tnx.index.duplicated(keep="last")]
    erp = pd.read_csv(os.path.join(PROC, "damodaran_histimpl_annual.csv"))
    return tnx, erp


def erp_for_year(erp, year):
    """Implied ERP (FCFE) published at the start of `year` = end-of-(year-1) row
    of Damodaran's histimpl table."""
    row = erp[erp["Year"] == year - 1]
    return float(row["Implied ERP (FCFE)"].iloc[0])


def build():
    fred, erp = load_rates()
    ind = pd.read_csv(os.path.join(PROC, "industry_lookup.csv"))
    rows, dropped = [], []
    for t, (sector, industry) in UNIVERSE.items():
        if not os.path.exists(os.path.join(RAW, "prices", f"{t}.json")):
            dropped.append({"ticker": t, "date": "all", "reason": "no price history (delisted / taken private)"})
            continue
        F, P = Facts(t), Prices(t)
        for vd in VALUATION_DATES:
            year = int(vd[:4])
            px = P.at(vd)
            if px is None:
                dropped.append({"ticker": t, "date": vd, "reason": "not trading on date"})
                continue
            r = {"ticker": t, "date": vd, "sector": sector, "industry": industry}
            for k in TAGS:
                if k in FLOW:
                    r[k], r[k + "_end"] = F.ttm(k, vd)
                else:
                    r[k], r[k + "_end"] = F.instant(k, vd)
            # same-period guard (v2): drop income-statement facts that are more
            # than ~one quarter older than the revenue period
            if r["revenue_end"] is not None:
                for k in SAME_PERIOD:
                    if r[k + "_end"] is not None and (_d(r["revenue_end"]) - _d(r[k + "_end"])).days > 100:
                        r[k], r[k + "_end"] = np.nan, None
            # operating income fallback: pretax + interest, else net income + tax + interest
            r["ebit_src"] = "OperatingIncomeLoss"
            # mis-tagged operating income (TJX FY2012 reports +/-$16.6M): near-zero
            # EBIT while pretax + interest says a solidly profitable firm
            if not (np.isnan(r["ebit"]) or np.isnan(r["pretax"]) or np.isnan(r["revenue"])):
                pti = r["pretax"] + (0.0 if np.isnan(r["interest"]) else r["interest"])
                if abs(r["ebit"]) < 0.01 * r["revenue"] and pti > 0.05 * r["revenue"]:
                    r["ebit"] = np.nan
            if np.isnan(r["ebit"]):
                intr = 0.0 if np.isnan(r["interest"]) else r["interest"]
                if not np.isnan(r["pretax"]):
                    r["ebit"], r["ebit_src"] = r["pretax"] + intr, "pretax+interest"
                elif not (np.isnan(r["net_income"]) or np.isnan(r["tax"])):
                    r["ebit"], r["ebit_src"] = r["net_income"] + r["tax"] + intr, "NI+tax+interest"
            if np.isnan(r["revenue"]) or np.isnan(r["ebit"]):
                dropped.append({"ticker": t, "date": vd, "reason": "no revenue/operating income filed yet"})
                continue
            # staleness guard: financials must be < 15 months old
            if r["revenue_end"] is None or (_d(vd) - _d(r["revenue_end"])).days > 460:
                dropped.append({"ticker": t, "date": vd, "reason": f"stale financials ({r['revenue_end']})"})
                continue
            r["rev_hist"] = json.dumps(F.annual_history("revenue", vd, 6))
            # EBIT history from the same fallback chain as TTM EBIT (v2), so
            # firms without the OperatingIncomeLoss tag still get a margin history
            eh = F.annual_history("ebit", vd, 6)
            pt, it = F.annual_history("pretax", vd, 8), F.annual_history("interest", vd, 8)
            for e in F.annual_history("revenue", vd, 6):
                if e not in eh and e in pt:
                    eh[e] = pt[e] + it.get(e, 0.0)
            r["ebit_hist"] = json.dumps(dict(sorted(eh.items())))
            r["impair_hist"] = json.dumps(F.annual_history("impair", vd, 8))
            r["tax_hist"] = json.dumps(F.annual_history("tax", vd, 4))
            r["pretax_hist"] = json.dumps(F.annual_history("pretax", vd, 4))
            r["rnd_hist"] = json.dumps(F.annual_history("rnd", vd, 11))
            sh, sh_end, sh_src = F.shares(vd)
            imp, imp_end = F.eps_implied_shares(vd)
            sh = P.split_adjust(sh, sh_end, vd)
            imp = P.split_adjust(imp, imp_end, vd)
            # cover-page count is preferred (most recent, Damodaran uses actual
            # shares outstanding); fall back to EPS-implied diluted shares when
            # the cover count is missing, stale (>270 days) or disagrees by >12%
            # (multi-class firms whose per-class counts are not in companyfacts).
            dw, dw_filed = F.diluted_weighted(vd)
            dw = P.split_adjust(dw, dw_filed, vd)
            if not np.isnan(dw) and not np.isnan(sh) and not (0.5 < dw / sh < 2.0):
                dw = np.nan  # mis-scaled tag (e.g. COP reports in thousands)
            stale = sh_end is None or (_d(vd) - _d(sh_end)).days > 300
            if np.isnan(sh) or stale:
                if not np.isnan(imp):
                    sh, sh_end, sh_src = imp, imp_end, "NI/EPS_diluted"
                elif not np.isnan(dw):
                    sh, sh_end, sh_src = dw, dw_filed, "diluted_wavg"
            elif not np.isnan(imp) and abs(sh / imp - 1) > 0.12:
                # disagreement (usually multi-class firms whose per-class cover
                # counts are missing): the diluted weighted count arbitrates
                if np.isnan(dw) or abs(imp / dw - 1) < abs(sh / dw - 1):
                    sh, sh_end, sh_src = imp, imp_end, "NI/EPS_diluted"
            r.update(shares=sh, shares_filed=sh_end, shares_src=sh_src, eps_implied_shares=imp,
                     diluted_wavg=dw)
            r.update(price=px["close_unadj"], px_date=px["px_date"], adj_close=px["adj"])
            r["mktcap"] = r["price"] * r["shares"]
            # forward total returns (dividends reinvested via adjusted close)
            for h in (1, 3):
                fd = (pd.Timestamp(vd) + pd.DateOffset(years=h)).date().isoformat()
                f = P.at(fd)
                r[f"ret_{h}y"] = f["adj"] / px["adj"] - 1 if f else np.nan
                r[f"fwd_price_{h}y"] = f["close_unadj"] if f else np.nan
            r["rf"] = float(fred[fred.index <= vd].iloc[-1])
            r["erp"] = erp_for_year(erp, year)
            ir = ind[(ind.data_year == year) & (ind.industry == industry)].iloc[0]
            tm = ind[(ind.data_year == year) & (ind.industry == "Total Market")].iloc[0]
            for c in ["unlev_beta", "pretax_margin", "pretax_margin_3y", "sales_to_cap", "ev_sales", "ev_ebitda"]:
                r["ind_" + c] = float(ir[c])
                r["mkt_" + c] = float(tm[c])
            rows.append(r)
    snap = pd.DataFrame(rows)
    # market benchmark returns
    spy = Prices("SPY")
    for h in (1, 3):
        vals = []
        for vd in snap["date"]:
            a = spy.at(vd)
            b = spy.at((pd.Timestamp(vd) + pd.DateOffset(years=h)).date().isoformat())
            vals.append(b["adj"] / a["adj"] - 1 if (a and b) else np.nan)
        snap[f"spy_ret_{h}y"] = vals
    snap.to_csv(os.path.join(PROC, "snapshots.csv"), index=False)
    pd.DataFrame(dropped).to_csv(os.path.join(PROC, "dropped.csv"), index=False)
    print("snapshots", snap.shape, "tickers", snap.ticker.nunique(), "dropped rows", len(dropped))


if __name__ == "__main__":
    build()
