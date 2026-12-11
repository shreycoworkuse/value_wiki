"""Fixed backtest universe, written down before any results were computed.

Rule: large US-listed, SEC-filing (10-K) non-financial companies spread across
sectors, chosen from names that were large caps in 2012-2014, deliberately
including companies that later did badly (GE, IBM, INTC, WBA, T, VZ, F, KHC,
MMM, BA, BIIB, PARA-type declines) so the sample is not purely winners.

Survivorship limitation: companies acquired or delisted before 2026 (e.g.
Celgene, Twitter, Allergan) cannot be priced from the free data source, so
they are not in the list. This is documented in the README.

Banks, insurers and REITs are excluded from the FCFF backtest because
Damodaran values them with FCFE / excess-return / dividend models; their
procedure is in the framework document but marked "not backtested".

Each entry: ticker -> (sector, damodaran_industry). The Damodaran industry
name is used to look up that year's industry averages (unlevered beta,
pre-tax operating margin, sales-to-capital) from his archived datasets.
"""

UNIVERSE = {
    # Technology
    "AAPL": ("Technology", "Computers/Peripherals"),
    "MSFT": ("Technology", "Software (System & Application)"),
    "ORCL": ("Technology", "Software (System & Application)"),
    "CSCO": ("Technology", "Telecom. Equipment"),
    "INTC": ("Technology", "Semiconductor"),
    "IBM": ("Technology", "Information Services"),
    "QCOM": ("Technology", "Semiconductor"),
    "TXN": ("Technology", "Semiconductor"),
    "ADBE": ("Technology", "Software (System & Application)"),
    "CRM": ("Technology", "Software (System & Application)"),
    "NVDA": ("Technology", "Semiconductor"),
    "AMAT": ("Technology", "Semiconductor Equip"),
    "HPQ": ("Technology", "Computers/Peripherals"),
    "ADP": ("Technology", "Information Services"),
    "MU": ("Technology", "Semiconductor"),
    "ACN": ("Technology", "Computer Services"),
    # Communication
    "GOOGL": ("Communication", "Software (Internet)"),
    "META": ("Communication", "Software (Internet)"),
    "VZ": ("Communication", "Telecom. Services"),
    "T": ("Communication", "Telecom. Services"),
    "CMCSA": ("Communication", "Cable TV"),
    "DIS": ("Communication", "Entertainment"),
    "NFLX": ("Communication", "Entertainment"),
    "CHTR": ("Communication", "Cable TV"),
    # Consumer discretionary
    "AMZN": ("Consumer Disc.", "Retail (General)"),
    "HD": ("Consumer Disc.", "Retail (Building Supply)"),
    "LOW": ("Consumer Disc.", "Retail (Building Supply)"),
    "MCD": ("Consumer Disc.", "Restaurant/Dining"),
    "NKE": ("Consumer Disc.", "Shoe"),
    "SBUX": ("Consumer Disc.", "Restaurant/Dining"),
    "TGT": ("Consumer Disc.", "Retail (General)"),
    "TJX": ("Consumer Disc.", "Retail (Special Lines)"),
    "F": ("Consumer Disc.", "Auto & Truck"),
    "GM": ("Consumer Disc.", "Auto & Truck"),
    "BKNG": ("Consumer Disc.", "Retail (Online)"),
    "ROST": ("Consumer Disc.", "Retail (Special Lines)"),
    "EBAY": ("Consumer Disc.", "Retail (Online)"),
    "MAR": ("Consumer Disc.", "Hotel/Gaming"),
    "YUM": ("Consumer Disc.", "Restaurant/Dining"),
    # Consumer staples
    "PG": ("Consumer Staples", "Household Products"),
    "KO": ("Consumer Staples", "Beverage (Soft)"),
    "PEP": ("Consumer Staples", "Beverage (Soft)"),
    "WMT": ("Consumer Staples", "Retail (General)"),
    "COST": ("Consumer Staples", "Retail (General)"),
    "PM": ("Consumer Staples", "Tobacco"),
    "MO": ("Consumer Staples", "Tobacco"),
    "MDLZ": ("Consumer Staples", "Food Processing"),
    "CL": ("Consumer Staples", "Household Products"),
    "KMB": ("Consumer Staples", "Household Products"),
    "GIS": ("Consumer Staples", "Food Processing"),
    "KHC": ("Consumer Staples", "Food Processing"),
    "WBA": ("Consumer Staples", "Retail (General)"),
    "KR": ("Consumer Staples", "Retail (Grocery and Food)"),
    "SYY": ("Consumer Staples", "Food Wholesalers"),
    "HSY": ("Consumer Staples", "Food Processing"),
    # Health care
    "JNJ": ("Health Care", "Drugs (Pharmaceutical)"),
    "PFE": ("Health Care", "Drugs (Pharmaceutical)"),
    "MRK": ("Health Care", "Drugs (Pharmaceutical)"),
    "ABBV": ("Health Care", "Drugs (Pharmaceutical)"),
    "ABT": ("Health Care", "Healthcare Products"),
    "AMGN": ("Health Care", "Drugs (Biotechnology)"),
    "GILD": ("Health Care", "Drugs (Biotechnology)"),
    "BMY": ("Health Care", "Drugs (Pharmaceutical)"),
    "LLY": ("Health Care", "Drugs (Pharmaceutical)"),
    "UNH": ("Health Care", "Healthcare Support Services"),
    "MDT": ("Health Care", "Healthcare Products"),
    "TMO": ("Health Care", "Healthcare Products"),
    "CVS": ("Health Care", "Healthcare Support Services"),
    "BIIB": ("Health Care", "Drugs (Biotechnology)"),
    "SYK": ("Health Care", "Healthcare Products"),
    "BDX": ("Health Care", "Healthcare Products"),
    # Industrials
    "GE": ("Industrials", "Diversified"),
    "BA": ("Industrials", "Aerospace/Defense"),
    "CAT": ("Industrials", "Machinery"),
    "HON": ("Industrials", "Diversified"),
    "MMM": ("Industrials", "Diversified"),
    "UNP": ("Industrials", "Transportation (Railroads)"),
    "UPS": ("Industrials", "Transportation"),
    "LMT": ("Industrials", "Aerospace/Defense"),
    "DE": ("Industrials", "Farming/Agriculture"),
    "GD": ("Industrials", "Aerospace/Defense"),
    "NOC": ("Industrials", "Aerospace/Defense"),
    "EMR": ("Industrials", "Electrical Equipment"),
    "CSX": ("Industrials", "Transportation (Railroads)"),
    "FDX": ("Industrials", "Transportation"),
    "WM": ("Industrials", "Environmental & Waste Services"),
    "ITW": ("Industrials", "Machinery"),
    # Energy
    "XOM": ("Energy", "Oil/Gas (Integrated)"),
    "CVX": ("Energy", "Oil/Gas (Integrated)"),
    "COP": ("Energy", "Oil/Gas (Production and Exploration)"),
    "SLB": ("Energy", "Oilfield Svcs/Equip."),
    "EOG": ("Energy", "Oil/Gas (Production and Exploration)"),
    "OXY": ("Energy", "Oil/Gas (Production and Exploration)"),
    "PSX": ("Energy", "Oil/Gas Distribution"),
    "MPC": ("Energy", "Oil/Gas Distribution"),
    "KMI": ("Energy", "Oil/Gas Distribution"),
    "VLO": ("Energy", "Oil/Gas Distribution"),
    "HAL": ("Energy", "Oilfield Svcs/Equip."),
    # Materials
    "NEM": ("Materials", "Precious Metals"),
    "FCX": ("Materials", "Metals & Mining"),
    "APD": ("Materials", "Chemical (Specialty)"),
    "SHW": ("Materials", "Chemical (Specialty)"),
    "ECL": ("Materials", "Chemical (Specialty)"),
    "NUE": ("Materials", "Steel"),
    "IP": ("Materials", "Paper/Forest Products"),
    # Utilities
    "NEE": ("Utilities", "Power"),
    "DUK": ("Utilities", "Utility (General)"),
    "SO": ("Utilities", "Utility (General)"),
    "D": ("Utilities", "Utility (General)"),
    "AEP": ("Utilities", "Utility (General)"),
    "EXC": ("Utilities", "Utility (General)"),
}

# Valuation dates: 30 June each year. By then every calendar-year filer's
# 10-K is public, so the "latest 10-K filed on or before the date" rule is
# point-in-time. 3-year forward returns are measurable up to the 2023 date.
VALUATION_DATES = [f"{y}-06-30" for y in range(2012, 2027)]
# 2024-2026 were added after the error diagnostics (which looked at 2012-2023
# rows only) and form the FRESH hold-out for the v2 framework.
FRESH_YEARS = range(2024, 2027)

# Train / test design (fixed before results):
#   * Time split: dates 2012-2018 are TRAIN, 2019-2023 are TEST.
#   * Ticker split: a deterministic 70/30 hash split; test tickers are never
#     seen in training at any date.
#   Tuning uses only (train dates x train tickers). Results are reported on
#   (a) test dates x train tickers, (b) train dates x test tickers,
#   (c) test dates x test tickers (fully out of sample).
TRAIN_YEARS = range(2012, 2019)


def is_test_ticker(ticker: str) -> bool:
    import hashlib
    h = int(hashlib.sha256(ticker.encode()).hexdigest(), 16)
    return (h % 10) < 3


# Damodaran renamed industries in the Jan-2014 and Jan-2015 datasets.
# Modern name -> name used in the older files (data years 2012-2013, 2014).
CROSSWALK_OLD = {  # data years 2012, 2013
    "Auto & Truck": "Automotive", "Beverage (Soft)": "Beverage",
    "Computer Services": "IT Services", "Diversified": "Diversified Co.",
    "Drugs (Biotechnology)": "Biotechnology", "Drugs (Pharmaceutical)": "Drug",
    "Environmental & Waste Services": "Environmental", "Farming/Agriculture": "Machinery",
    "Food Wholesalers": "Retail/Wholesale Food", "Healthcare Products": "Med Supp Invasive",
    "Healthcare Support Services": "Medical Services", "Metals & Mining": "Metals & Mining (Div.)",
    "Oil/Gas (Integrated)": "Petroleum (Integrated)",
    "Oil/Gas (Production and Exploration)": "Petroleum (Producing)",
    "Restaurant/Dining": "Restaurant", "Retail (Building Supply)": "Retail Building Supply",
    "Retail (General)": "Retail Store", "Retail (Grocery and Food)": "Retail/Wholesale Food",
    "Retail (Online)": "E-Commerce", "Retail (Special Lines)": "Retail (Softlines)",
    "Software (Internet)": "Internet", "Software (System & Application)": "Computer Software",
    "Transportation (Railroads)": "Railroad", "Utility (General)": "Electric Util. (Central)",
    "Transportation": "Air Transport",
}
CROSSWALK_2014 = {
    "Beverage (Soft)": "Beverage", "Drugs (Pharmaceutical)": "Pharma & Drugs",
    "Drugs (Biotechnology)": "Biotechnology", "Restaurant/Dining": "Restaurant",
    "Retail (Online)": "Retail (Internet)", "Software (Internet)": "Internet software and services",
    "Software (System & Application)": "Computer Software",
    "Transportation (Railroads)": "Railroad", "Healthcare Support Services": "Healthcare Services",
}


def damodaran_name(industry: str, data_year: int) -> str:
    if data_year <= 2013:
        return CROSSWALK_OLD.get(industry, industry)
    if data_year == 2014:
        return CROSSWALK_2014.get(industry, industry)
    if data_year >= 2024:
        # Damodaran dropped "Retail (Online)" from the Jan-2024 files onward and
        # folded those firms into the general retail groupings.
        return CROSSWALK_2024.get(industry, industry)
    return industry


CROSSWALK_2024 = {"Retail (Online)": "Retail (General)"}


# Framework rule (Damodaran): a captive finance arm is a financial-services
# business and must be valued separately (as a bank), with only industrial
# debt subtracted from the industrial business. XBRL company facts do not
# separate the two, so these firms are excluded from the FCFF backtest.
CAPTIVE_FINANCE = {"F", "GM", "GE", "CAT", "DE"}
