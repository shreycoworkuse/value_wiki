# Damodaran's Discount Rates (Cost of Capital): Rules and Point-in-Time Datasets

Scope: notes that let you compute a cost of capital the way Damodaran does it, for any US stock at any date since about 2008, and that list which of his historical datasets supply each input. All numbers below were read directly from files downloaded on 2026-12-10 from pages.stern.nyu.edu and aswathdamodaran.blogspot.com, unless a line says otherwise.

**Local copies (raw):** `/home/user/value_wiki/damodaran_valuation/data/raw/`
- `histimpl.xls`, `histimpl.html`: annual implied ERP, 1960–2025
- `ERPbymonth.xlsx`: monthly implied ERP, Sep 2008–Dec 2026
- `ERPJan26.xlsx`: implied ERP calculator, Jan 2026
- `betas.xls`: Jan 2026 industry betas
- `wacc.xls`: Jan 2026 industry costs of capital
- `ratings.html`, `ratings.xls`: synthetic rating tables, Jan 2026
- `ctryprem.xlsx`, `ctryprem.html`: country risk premiums, Jan 2026
- `mktcaprisk.xlsx`: risk measures by market-cap decile
- `fcffsimpleginzu.xlsx`: his valuation template, 2026 version
- `dataarchived.html`: the archive index page
- `archives/betasYY.xls` and `archives/waccYY.xls` for YY = 08…25: 36 point-in-time files

**Extracted CSVs:** `/home/user/value_wiki/damodaran_valuation/data/processed/damodaran_histimpl_annual.csv` and `.../damodaran_erp_by_month.csv`

**The point-in-time rule, which matters for any backtest:** an archive file with suffix YY holds data compiled at the **start of year YY+1**. On the archive page, the link labelled "1/09" points to `betas08.xls`, "1/17" to `betas16.xls`, "1/26" to `betas25.xls`, and so on. The files confirm it: `wacc16.xls` says "Date updated: 2017-01-05", and `wacc08.xls` uses T-bond = 2.21%, which was the rate on 31 Dec 2008. The archive page says: "the 1/14 link will take you to the dataset compiled on January 1, 2014" — [dataarchived.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/dataarchived.html). In the same way, the histimpl.xls row labelled "Year 2008" holds **end-of-2008 values**, i.e. the inputs for valuations at the start of 2009.

---

## 1. Riskfree rate: which rate, and currency consistency

### Takeaway
For US-dollar valuations the riskfree rate is the 10-year US Treasury bond rate on the valuation date. He used it unadjusted through the January 2025 update. Moody's downgraded the US to Aa1 on 16 May 2025, so from the January 2026 data the "dollar riskfree rate" is the 10-year T-bond rate minus the Aa1 sovereign default spread (0.23%): 4.18% − 0.23% = 3.95%. The riskfree rate must be in the same currency as the cash flows. Other currencies use the local government bond rate minus that sovereign's default spread.

### Cited Findings
- The year-end 10-year T-bond rates in histimpl.xls (these become the start-of-next-year riskfree rates):

  | Year end | T-bond rate |
  |---|---|
  | 2007 | 4.02% |
  | 2008 | 2.21% |
  | 2009 | 3.84% |
  | 2010 | 3.29% |
  | 2011 | 1.88% |
  | 2012 | 1.76% |
  | 2013 | 3.04% |
  | 2014 | 2.17% |
  | 2015 | 2.27% |
  | 2016 | 2.45% |
  | 2017 | 2.41% |
  | 2018 | 2.68% |
  | 2019 | 1.92% |
  | 2020 | 0.93% |
  | 2021 | 1.51% |
  | 2022 | 3.88% |
  | 2023 | 3.88% |
  | 2024 | 4.58% |
  | 2025 | 4.18% |

  Source: [histimpl.xls](https://pages.stern.nyu.edu/~adamodar/pc/datasets/histimpl.xls) and [histimpl.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histimpl.html)
- The "Long Term Treasury bond rate" input in each archived wacc file matches these values exactly: wacc08 = 2.21%, wacc09 = 3.84%, wacc10 = 3.29%, wacc11 = 1.87%, wacc12 = 1.76%, wacc13 = 3.04%, wacc14 = 2.17%, wacc15 = 2.27%, wacc16 = 2.45%, wacc17 = 2.41%, wacc18 = 2.68%, wacc19 = 1.92%, wacc20 = 0.93%, wacc21 = 1.51%, wacc22 = 3.88%, wacc23 = 3.88%, wacc24 = 4.58%. wacc25 (Jan 2026) is the exception, with **3.95%**. — [archives/waccYY.xls](https://pages.stern.nyu.edu/~adamodar/pc/archives/wacc25.xls)
- His January 2026 data update: "Subtracting out the US T. Bond rate (dollar riskfree rate) of 4.18% (3.95%) on that day yields an equity risk premium of 4.23% (4.46%)". He reverts to 4.23% for historical comparisons "since my historical numbers did use the US treasury bond rate as the riskfree rate". — [Data Update 2 for 2026](https://aswathdamodaran.blogspot.com/2026/01/data-update-2-for-2026-equities-get.html)
- The ERPJan26 calculator labels the inputs "Default spread for Aa1 rating (US sovereign rating) = 0.23%", "Default risk adjusted US dollar riskfree rate = 3.95%" and "US 10-year treasury rate = 4.18%". Its note says Moody's downgrade on May 16, 2025 raised "questions about whether the US 10-year treasury rate is really a riskfree rate". — [ERPJan26.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/implprem/ERPJan26.xlsx)
- From Oct 2025, ERPbymonth.xlsx carries a separate "$ Riskfree Rate" column (T-bond minus 0.22–0.23%). Examples:

  | Start of month | T-bond | $ riskfree rate |
  |---|---|---|
  | Jan 2026 | 4.18% | 3.95% |
  | Dec 2026 | 4.96% | 4.74% |

  Source: [ERPbymonth.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/implprem/ERPbymonth.xlsx)
- On currency, ctryprem.xlsx explains that the mature-market ERP is a premium over a default-free rate, and that CDS-based country spreads are netted against the lowest sovereign CDS (Switzerland). — [ctryprem.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/datasets/ctryprem.xlsx)
- To convert a dollar cost of capital to another currency he uses the inflation differential: "if you use the expected inflation rates of 2.24% and 4.00% for the United States and India … add 1.76% to each … dollar cost of capital". — [Data Update 5 for 2026](https://aswathdamodaran.blogspot.com/2026/02/data-update-5-for-2026-risk-and-hurdle.html)
- His valuation template assumes "today's risk free rate will prevail in perpetuity" unless the user overrides it. — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx), Input sheet

### Inferences
- **Deterministic rule for a backtest:**
  - Use the 10-year Treasury constant-maturity yield on the valuation date (e.g. FRED DGS10).
  - For dates before 16 May 2025, it is the riskfree rate with no adjustment.
  - For later dates, Damodaran's own convention is T-bond minus the Aa1 spread, 0.23% in his Jan 2026 table.
  - A backtest that wants one consistent historical series can keep the raw T-bond rate throughout and pair it with the T-bond-based ERP (he does this himself for history).
- For a start-of-year valuation, the wacc archive T-bond input equals the histimpl year-end value. For mid-year dates, use the ERPbymonth "T.Bond Rate" column (start of month) or daily FRED data.

### Gaps
- His paper "What is the riskfree rate?" was not fetched, so the general rule for other currencies (local government bond minus the sovereign default spread) is given here from his ctryprem methodology and standard practice, not quoted from that paper.

---

## 2. Equity risk premium: the implied ERP method and its history

### Takeaway
He uses a market-implied ERP for the S&P 500, solved by finding the discount rate that sets the index level equal to the present value of expected cash flows:
- **Cash flows:** dividends plus buybacks over the trailing 12 months.
- **First 5 years:** grown at the analysts' top-down expected earnings growth rate.
- **After year 5:** grown at a stable rate equal to the 10-year T-bond rate.

The ERP is that discount rate minus the T-bond rate. Annual values back to 1960 are in histimpl.xls, and monthly values from Sep 2008 are in ERPbymonth.xlsx.

### Cited Findings
- **How the calculator works** (ERPJan26.xlsx, "Impl premium calculator" sheet):
  - Index level 6845.5.
  - Base cash flow choice "C" = dividends + buybacks over the last four quarters = 198.99.
  - Expected growth for the next 5 years = "TD" (top-down forecast) = 10.5%.
  - Payout ratio (77.85%) held constant.
  - Terminal year cash flow = 362.81, which is 348.25 × 1.0418, so the stable growth rate equals the T-bond rate of 4.18%.
  - Results: "Implied expected return on S&P 500 = 8.41%"; "Implied ERP (with default-risk adjusted US dollar riskfree rate) = 4.46%"; "Implied ERP (with US treasury rate as riskfree rate) = 4.23%".
  - Alternative cash-flow choices in the same sheet: average yield over the last 10 years or 5 years, average payout, normalized earnings, and net of stock issuance. Alternative growth choices: historical, bottom-up, and fundamental (ROE-based).
  - Source: [ERPJan26.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/implprem/ERPJan26.xlsx)
- He describes the result as "entirely a market-driven number and is model-agnostic". — [Data Update 2 for 2026](https://aswathdamodaran.blogspot.com/2026/01/data-update-2-for-2026-equities-get.html)
- A footnote in histimpl.xls says earnings and dividends are "estimated numbers as of the end of the year … I do not update the numbers in this spreadsheet, since I would not have had access to them at the end of the year". The file is therefore free of look-ahead. — [histimpl.xls](https://pages.stern.nyu.edu/~adamodar/pc/datasets/histimpl.xls)
- **Values from histimpl.xls**, by year-end (use them as start-of-next-year inputs). The ERP column is "Implied ERP (FCFE)". The "Sust. payout ERP" column is "Implied Premium (FCFE with sustainable payout)". Growth is the analyst growth estimate.

  | Year end | S&P 500 | T-bond | ERP | Sust. payout ERP | Growth |
  |---|---|---|---|---|---|
  | 2007 | 1468.36 | 4.02% | 4.37% | 4.59% | 5.00% |
  | 2008 | 903.25 | 2.21% | 6.43% | 6.92% | 4.00% |
  | 2009 | 1115.10 | 3.84% | 4.36% | 4.64% | 7.20% |
  | 2010 | 1257.64 | 3.29% | 5.20% | 6.09% | 6.95% |
  | 2011 | 1257.60 | 1.88% | 6.01% | 8.34% | 7.18% |
  | 2012 | 1426.19 | 1.76% | 5.78% | 7.30% | 5.27% |
  | 2013 | 1848.36 | 3.04% | 4.96% | 4.99% | 4.28% |
  | 2014 | 2058.90 | 2.17% | 5.78% | 5.48% | 5.58% |
  | 2015 | 2043.94 | 2.27% | 6.12% | 5.16% | 5.51% |
  | 2016 | 2238.83 | 2.45% | 5.69% | 4.50% | 5.54% |
  | 2017 | 2673.61 | 2.41% | 5.08% | 4.75% | 7.05% |
  | 2018 | 2506.85 | 2.68% | 5.96% | 5.55% | 4.12% |
  | 2019 | 3230.78 | 1.92% | 5.20% | 5.06% | 3.96% |
  | 2020 | 3756.07 | 0.93% | 4.72% | 4.94% | 5.42% |
  | 2021 | 4766.18 | 1.51% | 4.24% | 4.90% | 6.47% |
  | 2022 | 3839.50 | 3.88% | 5.94% | 5.11% | 6.41% |
  | 2023 | 4769.83 | 3.88% | 4.60% | 4.57% | 8.74% |
  | 2024 | 5881.63 | 4.58% | 4.33% | 4.00% | 9.57% |
  | 2025 | 6845.50 | 4.18% | 4.23% | 4.18% | 10.50% |

  For 2025, the "ERP with risk adjusted riskfree rate" is 4.46%. Summary averages in the file: 1960–2025 = 4.25%, 2006–2025 = 5.16%, 2016–2025 = 5.00%. — [histimpl.xls](https://pages.stern.nyu.edu/~adamodar/pc/datasets/histimpl.xls); the 1/2026 version of [histimpl.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histimpl.html) shows the same ERP and T-bond values.
- **ERP actually used in his January wacc files** ("Risk Premium to Use for Equity"):

  | File | Data as of | ERP used |
  |---|---|---|
  | wacc08 | Jan 2009 | 6.00% |
  | wacc09 | Jan 2010 | 4.36% |
  | wacc10 | Jan 2011 | 4.74% |
  | wacc11 | Jan 2012 | 6.04% |
  | wacc12 | Jan 2013 | 5.80% |
  | wacc13 | Jan 2014 | 5.00% |
  | wacc14 | Jan 2015 | 5.75% |
  | wacc15 | Jan 2016 | 6.00% |
  | wacc16 | Jan 2017 | 5.69% |
  | wacc17 | Jan 2018 | 5.08% |
  | wacc18 | Jan 2019 | 5.96% |
  | wacc19 | Jan 2020 | 5.20% |
  | wacc20 | Jan 2021 | 4.72% |
  | wacc21 | Jan 2022 | 4.24% |
  | wacc22 | Jan 2023 | 5.94% |
  | wacc23 | Jan 2024 | 4.60% |
  | wacc24 | Jan 2025 | 4.33% |
  | wacc25 | Jan 2026 | 4.46% (over the 3.95% adjusted rate) |

  Source: [archives/waccYY.xls](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/dataarchived.html). These differ from histimpl in three early years: Jan 2009 (6.00% vs 6.43%), Jan 2011 (4.74% vs 5.20%) and Jan 2016 (6.00% vs 6.12%). Several others differ by 0.02–0.04 points.
- **Monthly series:** ERPbymonth.xlsx covers start of month from 2008-09-01 to 2026-12-01. Columns: S&P 500, T.Bond Rate, $ Riskfree Rate (from Oct 2025), CF (trailing 12 months), expected growth, ERP (T12m), ERP (T12m) with adjusted riskfree rate, and smoothed, normalized, net cash yield and sustainable-payout variants. Recent values of ERP (T12m):

  | Start of month | ERP (T12m) |
  |---|---|
  | Jan 2026 | 4.23% |
  | Apr 2026 | 4.77% |
  | Oct 2026 | 3.70% |
  | Dec 2026 | 3.97% (4.19% over the adjusted rate) |

  Source: [ERPbymonth.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/implprem/ERPbymonth.xlsx)
- The archive page says the implied ERP file "Has annual ERP going back to 1960 and monthly ERP to September 2008". — [dataarchived.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/dataarchived.html)

### Inferences
- **Deterministic rule:**
  - At a start-of-year date, use histimpl "Implied ERP (FCFE)" from the prior year-end row. Alternatively use the ERP in that year's wacc archive, which is the number he actually used in his own cost-of-capital tables.
  - At other dates, use ERPbymonth "ERP (T12m)" for the start of that month.
- In ERPbymonth, the January ERP (T12m) mostly matches histimpl, with exceptions: Jan 2012 shows 7.32% against the 6.01% annual value, and Jan 2013 shows 6.00% against 5.78%. The early monthly series may have used a different cash-flow basis. Decide which series is canonical before running a backtest.

### Gaps
- The SSRN ERP paper (annual editions) was not fetched, so its narrative on why the stable growth rate equals the riskfree rate is not quoted. That rule is confirmed numerically from the calculator.

---

## 3. Betas: bottom-up, relevered, cash-adjusted, from point-in-time industry files

### Takeaway
1. Take the industry average regression beta.
2. Unlever it with the industry's aggregate market D/E (leases included): βU = β / (1 + (1 − t)·D/E).
3. Correct for cash: βU,cash-adj = βU / (1 − Cash/Firm value).
4. Relever with the company's own market D/E and marginal tax rate: βL = βU·(1 + (1 − t)·D/E).
5. For a company in several businesses, take a revenue- or value-weighted average of the business unlevered betas.

Point-in-time industry files exist for every January from 1999 to 2026.

### Cited Findings
- **Definitions in betas.xls (Jan 2026):**
  - Beta = "Simple average across firms of each firm's beta, taken as a weighted average of 2-year and 5-year weekly return regression betas, with 2-year betas weighted 2/3rds".
  - D/E = "Total debt, including lease debt / Market Value of equity … aggregate".
  - Unlevered beta = "Beta / (1 + (1 − tax rate)(D/E)). You can use either a marginal or effective tax rate". The file's toggle is set to "Marginal", 25%.
  - Unlevered beta corrected for cash = "Unlevered Beta / (1 − Cash/Firm Value). Cash has a beta of zero".
  - Source: [betas.xls](https://pages.stern.nyu.edu/~adamodar/pc/datasets/betas.xls) and [Betas.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/Betas.html)
- **Jan 2026 aggregates:**

  | Group | Firms | Avg beta | D/E | Unlevered beta | Cash-adjusted unlevered beta |
  |---|---|---|---|---|---|
  | Total Market | 5,994 | 0.912 | 35.2% | 0.722 | 0.756 |
  | Total Market without financials | 4,822 | 0.991 | 17.3% | 0.878 | 0.901 |

  Source: [betas.xls](https://pages.stern.nyu.edu/~adamodar/pc/datasets/betas.xls)
- **Archive URLs.** Pattern: `https://pages.stern.nyu.edu/~adamodar/pc/archives/betasYY.xls`, with YY = 98…25 meaning data as of January of year YY+1. The current file, `pc/datasets/betas.xls`, is the "1/26" data. There are parallel regional files, `betaEuropeYY`, `betaJapanYY`, `betaemergYY` and `betaGlobalYY` (YY = 11…25), and `totalbetaYY.xls` for total beta (the total-beta link labelled "1/18" is missing from the listing). — [dataarchived.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/dataarchived.html)
- **File format changes across vintages** (checked in the downloaded files):
  - betas08–betas12: single "Sheet1", header on row 0, about 98–99 industries (includes sub-groups such as "Bank (Midwest)" and "Bank (Canadian)"). Columns: Industry Name, Number of Firms, Average Beta, Market D/E Ratio, Tax Rate, Unlevered Beta, Cash/Firm Value, Unlevered Beta corrected for cash.
  - betas16 and betas17: metadata block at the top (Date updated, …), 94 industries, plus HiLo Risk and standard deviation columns.
  - From betas18 on: sheet named "Industry Averages", 94 industries.
  - Jan 2009 total market (betas08): 6,753 firms, average beta 1.19, D/E 65.7%, cash-adjusted unlevered beta 0.859.
  - The archive page warns: "Since I have had to change the raw data source multiple times in the last 15 years, the industry categories may vary over time." — [dataarchived.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/dataarchived.html)
- **Industry membership** (which company is in which industry) is published only for the current year, in `pc/datasets/indname.xls` (linked from the betas.xls header). — [betas.xls](https://pages.stern.nyu.edu/~adamodar/pc/datasets/betas.xls)
- **Worked example in his template** (cost of capital worksheet):

  | Input or result | Value |
  |---|---|
  | Unlevered beta | 0.4694 |
  | Market value of equity | 311,888 |
  | Market value of debt | 39,954 |
  | Tax rate | 25% |
  | Levered beta | 0.5145 |

  Check: 0.4694 × (1 + 0.75 × 39,954 / 311,888) = 0.5145. — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)

### Inferences
- **Backtest procedure:**
  1. For valuation year Y, load `betas{Y−1:02d}.xls`.
  2. Map the company to one of his industry names. You must build this mapping yourself for past years, because historical indname files are not archived. Mapping current SIC/GICS codes to his 94 post-2013 categories is the practical route. Pre-2013 vintages use about 98 Value Line–style names that need a separate crosswalk.
  3. Take the "Unlevered beta corrected for cash".
  4. Relever with the firm's market D/E (debt including leases) at the valuation date, using the marginal tax rate.
- Marginal tax rates he used: 35% in Jan 2009 (wacc08), 40% for Jan 2010–Jan 2018 (wacc09–wacc16), then 24–27% from Jan 2019 (wacc17 and later; wacc20 and wacc21 used 27%). The 40% appears to be federal plus state.

### Gaps
- Not verified: whether the betas in pre-2013 files used the same 2-year/5-year weighting (the older files carry no FAQ), and the exact year he switched data providers. Historical company-to-industry assignments are not available in the archive.

---

## 4. Cost of debt: synthetic rating from interest coverage

### Takeaway
1. Interest coverage = EBIT / interest expense. Since 2019, both are adjusted for leases.
2. Map coverage to a synthetic rating. There are separate tables for large firms (market cap ≥ $5 billion) and for smaller or riskier firms, plus a financial-services table.
3. Pre-tax cost of debt = riskfree rate + default spread for that rating.
4. After-tax cost of debt = pre-tax cost × (1 − marginal tax rate).

The spreads are refreshed every January. The coverage breakpoints have been stable for years.

### Cited Findings
- **Jan 2026 table for large non-financial firms** (spreads as of January 2026):

  | Coverage > | Coverage ≤ | Rating | Spread |
  |---|---|---|---|
  | −100000 | 0.199999 | D2/D | 19.00% |
  | 0.2 | 0.649999 | C2/C | 16.00% |
  | 0.65 | 0.799999 | Ca2/CC | 12.61% |
  | 0.8 | 1.249999 | Caa/CCC | 8.85% |
  | 1.25 | 1.499999 | B3/B− | 5.09% |
  | 1.5 | 1.749999 | B2/B | 3.21% |
  | 1.75 | 1.999999 | B1/B+ | 2.75% |
  | 2.0 | 2.2499999 | Ba2/BB | 1.84% |
  | 2.25 | 2.49999 | Ba1/BB+ | 1.38% |
  | 2.5 | 2.999999 | Baa2/BBB | 1.11% |
  | 3.0 | 4.249999 | A3/A− | 0.89% |
  | 4.25 | 5.499999 | A2/A | 0.78% |
  | 5.5 | 6.499999 | A1/A+ | 0.70% |
  | 6.5 | 8.499999 | Aa2/AA | 0.55% |
  | 8.5 | 100000 | Aaa/AAA | 0.40% |

  Source: [ratings.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/ratings.html) and [ratings.xls](https://pages.stern.nyu.edu/~adamodar/pc/ratings.xls)
- **Smaller and riskier firms** ("Small: <$5 billion" market cap), same spreads, with these lower coverage bounds:

  | Coverage > | Rating |
  |---|---|
  | −100000 | D2/D |
  | 0.5 | C2/C |
  | 0.8 | Ca2/CC |
  | 1.25 | Caa/CCC |
  | 1.5 | B3/B− |
  | 2.0 | B2/B |
  | 2.5 | B1/B+ |
  | 3.0 | Ba2/BB |
  | 3.5 | Ba1/BB+ |
  | 4.0 | Baa2/BBB |
  | 4.5 | A3/A− |
  | 6.0 | A2/A |
  | 7.5 | A1/A+ |
  | 9.5 | Aa2/AA |
  | 12.5 | Aaa/AAA |

  Source: [ratings.xls](https://pages.stern.nyu.edu/~adamodar/pc/ratings.xls), "Start here Ratings sheet" (firm type 1 = large manufacturing, 2 = smaller or riskier, 3 = financial service)
- **Financial-service firms** use long-term interest coverage with lower bounds: D below 0.05, C at 0.05, CC at 0.1, CCC at 0.2, B− at 0.3, B at 0.4, B+ at 0.5, BB at 0.6, BB+ at 0.75, BBB at 0.9, A− at 1.2, A at 1.5, A+ at 2.0, AA at 2.5, AAA at 3.0. The spreads are the same. — [ratings.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/ratings.html)
- ratings.html: "The link between interest coverage ratios and ratings was developed by looking at all rated companies in the United States. The default spreads are obtained from traded bonds. Adding that number to a riskfree rate should yield the pre-tax cost of borrowing". — [ratings.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/ratings.html)
- He calls interest coverage "the financial ratio that best explains differences in bond ratings across non-financial service companies, and I use it to estimate synthetic bond ratings". — [Data Update 7 for 2026](https://aswathdamodaran.blogspot.com/2026/02/data-update-7-for-2026-debt-and-taxes.html)
- **Industry-level shortcut in wacc.xls:** the "Cost of Debt Lookup Table (based on std dev in stock prices)" maps an industry's stock standard deviation to a spread. Examples:

  | File (data as of) | Std dev band → spread |
  |---|---|
  | wacc08 (Jan 2009) | 0–20% → 0.50%; 20–25% → 1.0%; 25–30% → 1.5%; 30–40% → 2.0%; 40–50% → 2.5%; 50–60% → 3.0%; above 60% → 4.0% |
  | wacc25 (Jan 2026) | 0–30% → 0.55%; 30–45% → 0.89%; 45–65% → 1.11%; 65–80% → 1.84%; 80–90% → 3.21%; 90–100% → 5.09%; above 100% → 8.85% |

  The Jan 2026 file also adds a "Global Default Spread to add to cost of debt" of 0.23% (the US sovereign spread), and uses the marginal tax rate (25%) for the after-tax cost of debt. The lookup is stored in every wacc archive from 2008 to 2025. — [archives/waccYY.xls](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/dataarchived.html)
- **Template conventions:**
  - Market value of debt is estimated as a bond: PV of interest over the average maturity plus face value, discounted at the pre-tax cost of debt. Worked example: 493.4 interest, 45,063 book debt, 3-year maturity and 5.28% → 39,953.6.
  - With an actual rating of A1/A+, the pre-tax cost is riskfree + spread (5.28%).
  - Source: [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx), cost of capital worksheet

### Inferences
- **Deterministic rule:**
  1. Coverage = EBIT (TTM, lease-adjusted from 2019) / interest expense (lease-adjusted).
  2. Pick the table by market cap: ≥ $5bn uses the large table, otherwise the small table.
  3. Read the rating and spread from that table.
  4. Kd = riskfree + spread (+ CRP-type spread for foreign operations if applicable).
  5. After-tax Kd = Kd × (1 − marginal tax rate).
  - Negative EBIT maps to D (19%), which is the table's literal output. He applies judgment to such firms; a backtest may want to cap the spread or use the industry cost of debt instead.
- **Historical spreads:** the ratings table is **not archived** on his archive page. Two options for point-in-time spreads by year:
  - the std-dev-based lookup table stored in each waccYY.xls (an industry-level proxy);
  - the industry "Cost of Debt" column in each waccYY.xls.

### Gaps
- No archived copies of ratings.html or ratings.xls were found for 2008–2025, and web.archive.org was not reachable from this environment. The year-by-year coverage→spread tables are therefore missing. His annual January blog posts and the ERP paper sometimes reproduce the table; they were not fetched.
- The coverage breakpoints for earlier years were not verified. They are believed to be largely unchanged, but this is unconfirmed.

---

## 5. Debt weights, leases, and terminal debt ratios

### Takeaway
Weights are market values: market cap for equity, and for debt an estimated market value of interest-bearing debt plus lease liabilities. His industry tables aggregate debt including leases over market cap. In stable growth he moves the debt ratio toward an industry or mature-firm level, which in practice is the template's terminal cost of capital.

### Cited Findings
- **wacc.xls definitions:**
  - D/(D+E) = "Total Debt (including lease debt)/ (Total Debt (including lease debt)+ Market Cap), aggregated across all firms in group".
  - Cost of capital = "Cost of Equity × (E/(D+E)) + Cost of Debt (1 − Marginal tax rate) × (D/(D+E))".
  - Source: [wacc.xls](https://pages.stern.nyu.edu/~adamodar/pc/datasets/wacc.xls)
- He has "argued for three decades that lease commitments should be treated as debt … my calculations have always reflected those views", and mentions the 2019 accounting change. — [Data Update 1 for 2026](https://aswathdamodaran.blogspot.com/2026/01/data-update-1-for-2026-push-and-pull-of.html)
- ratings.xls has an "Operating Leases" sheet that converts commitments to debt. It discounts commitments at the pre-tax cost of debt and treats the "6 and beyond" commitment as an annuity over the number of years implied by average lease expense. It then adjusts EBIT by adding the current lease expense and subtracting depreciation on the leased asset. — [ratings.xls](https://pages.stern.nyu.edu/~adamodar/pc/ratings.xls)
- **Total Market debt ratios** D/(D+E), from the wacc archives:

  | Data as of | D/(D+E) |
  |---|---|
  | Jan 2009 | 39.7% |
  | Jan 2011 | 30.7% |
  | Jan 2015 | 39.8% |
  | Jan 2019 | 40.0% |
  | Jan 2021 | 32.6% |
  | Jan 2023 | 34.9% |
  | Jan 2025 | 28.2% |
  | Jan 2026 | 26.0% |

  Excluding financials in Jan 2026: 14.7%. — [archives/waccYY.xls](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/dataarchived.html)

### Inferences
- **Backtest rule:**
  - E = market cap at the date.
  - D = book interest-bearing debt converted to market value with the bond formula (or simply book debt) plus lease liabilities (post-2019, from the balance sheet).
  - For the terminal period, he does not set a separate target debt ratio. The template sets the terminal cost of capital directly (see section 7). Anyone modelling the terminal weights explicitly can use the industry D/(D+E) from the same-vintage wacc file.

### Gaps
- No explicit Damodaran text quoting a "target/industry debt ratio in terminal" rule was retrieved in this session. The template's approach (cost of capital converging to a mature level) is what is documented here.

---

## 6. Country risk premium and lambda (brief)

### Takeaway
Total ERP = mature-market ERP + country risk premium (CRP). The CRP is the sovereign default spread (from the Moody's rating, or a CDS net of Switzerland) scaled by relative equity volatility. For a company, the ERP is weighted by where it operates (revenue-weighted country or regional ERPs). The lambda approach scales a company's CRP exposure by its operations relative to the average company. For purely domestic US firms, the CRP is zero before 2025.

### Cited Findings
- ctryprem.xlsx (Jan 2026), methodology:
  - Mature market premium = ERP for the S&P 500 minus (default spread for the US sovereign rating × relative equity volatility).
  - Worked example: 4.61% − 0.23% × 1.52 = 4.23%. The text also says 4.59% for the same S&P ERP, an internal inconsistency in his note.
  - Until the January 2025 update, he used the S&P ERP directly as the mature premium, because of the US Aaa rating.
  - CRP = country default spread × scaling (equity vs bond volatility), or set the scaling to 1.
  - Source: [ctryprem.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/datasets/ctryprem.xlsx)
- The template's mature market ERP cell: "Mature Market ERP = 4.23%, Updated January 1, 2026". The cost of capital worksheet offers an "Operating Countries ERP calculator" and an "Operating Regions ERP calculator" with revenue weights, e.g. United States 193,636 and China 500. — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)
- **Country premium archives:**
  - `https://pages.stern.nyu.edu/~adamodar/pc/archives/ctrypremYY.xls`, with YY = 00…20 as .xls and 21…25 as .xlsx; YY again means January of YY+1.
  - Mid-year updates for the current year: `pc/datasets/ctrypremJuly26.xlsx`, `ctrypremApr26.xlsx`, `ctrypremJuly25.xlsx`.
  - Source: [dataarchived.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/dataarchived.html) and [datacurrent.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datacurrent.html)

### Inferences
- For US stocks before mid-2025: ERP = S&P implied ERP and CRP = 0, unless the firm has material foreign revenue, in which case use operation-weighted ERPs from the same-vintage ctryprem file.
- After the downgrade, his US ERP comes to about 4.46% over the 3.95% adjusted riskfree rate. This equals the mature 4.23% plus a small US CRP of roughly 0.23–0.35%, depending on the scaling.

### Gaps
- The lambda regression/ratio formula (company share of revenue from a country ÷ average company's share) was not retrieved in a primary source this session; this description is from general knowledge of his work and is not verified here.

---

## 7. Cost of capital in stable growth

### Takeaway
His template keeps the initial cost of capital for years 1–5 and moves it linearly toward the terminal cost of capital over years 6–10. The terminal cost of capital defaults to the riskfree rate plus the mature-market ERP. The template's text describes this as "typical mature companies (riskfree rate + 4.5%)", but the 2026 formula uses the current mature ERP cell (4.23%). His stated rationale is that mature firms' risk approaches the average, i.e. beta near 1.

### Cited Findings
- The Input sheet says:
  - "In stable growth, I will assume that your firm will have a cost of capital similar to that of typical mature companies (riskfree rate + 4.5%)".
  - Comment: "Mature companies generally see their risk levels approach the average … Though some sectors, even in stable growth, may have higher risk."
  - Return on capital equals the cost of capital after year 10 by default ("competitive advantages … fade").
  - The effective tax rate moves to the marginal rate by the terminal year.
  - Source: [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)
- **The actual formula** in "Valuation output" row 12:
  - Years 2–5 = year 1 (initial cost of capital).
  - Years 6–10: each year = previous − (year-5 cost of capital − terminal) / 5.
  - Terminal, M12: `=IF(override, user value, IF(riskfree override, new Rf + 'Country equity risk premiums'!B1, 'Input sheet'!B34 + 'Country equity risk premiums'!B1))`, where B1 = mature market ERP = 4.23%.
  - In the example file: 7.06% for years 1–5, then 7.41%, 7.76%, 8.11%, 8.46%, 8.81%, and a terminal of 8.81% (= 4.58% riskfree + 4.23%).
  - "Stories to Numbers" labels it "Cost of capital close to median company".
  - Source: [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)
- "If I am valuing a small, AI firm that has just gone public and has global operations, in US dollars, I will start the valuation with a cost of capital of 11.66% and move that cost of capital over time towards 8.65%." These are the 90th percentile and the median of the global distribution. — [Data Update 5 for 2026](https://aswathdamodaran.blogspot.com/2026/02/data-update-5-for-2026-risk-and-hurdle.html)

### Inferences
- **Deterministic terminal rule:** terminal WACC = riskfree (at the valuation date) + mature ERP (the implied ERP at that date). This is the cost of capital of a beta-1 company with mostly equity funding. Moving linearly from the current WACC over years 6–10 reproduces his template.
- With the older "+4.5%" wording, a simpler fixed rule is riskfree + 4.5%. Pick one rule and keep it constant across the backtest.

### Gaps
- Not checked: whether pre-2020 versions of the template used a fixed +4.5% rather than the current-ERP cell. Old template versions are not archived on his site.

---

## 8. Industry costs of capital (wacc.xls) and the cost of capital distribution (deciles)

### Takeaway
Every January he publishes industry costs of equity, debt and capital, computed as:
- Cost of equity = riskfree + β × ERP
- Cost of debt = riskfree + a spread based on the industry's stock std dev
- Weights = aggregate market D/(D+E)
- Tax = marginal rate

These are archived as waccYY.xls. He also publishes a distribution of costs of capital across all firms (deciles and quartiles), which is useful as a plausibility check and as a default.

### Cited Findings
- **Total Market rows from the wacc archives:**

  | File (data as of) | Rf | ERP | Beta | Ke | Kd pre-tax | D/(D+E) | WACC |
  |---|---|---|---|---|---|---|---|
  | wacc08 (Jan 09) | 2.21% | 6.00% | 1.19 | 9.36% | 6.21% | 39.7% | 7.70% |
  | wacc09 (Jan 10) | 3.84% | 4.36% | 1.17 | 8.93% | 7.84% | 33.3% | 8.20% |
  | wacc10 (Jan 11) | 3.29% | 4.74% | 1.15 | 8.72% | 5.29% | 30.7% | 7.42% |
  | wacc11 (Jan 12) | 1.87% | 6.04% | 1.15 | 8.81% | 3.87% | 31.8% | 7.05% |
  | wacc12 (Jan 13) | 1.76% | 5.80% | 1.17 | 8.53% | 3.26% | 30.0% | 6.80% |
  | wacc13 (Jan 14) | 3.04% | 5.00% | 1.01 | 8.07% | 6.04% | 42.6% | 6.94% |
  | wacc14 (Jan 15) | 2.17% | 5.75% | 1.06 | 8.29% | 3.67% | 39.8% | 5.87% |
  | wacc15 (Jan 16) | 2.27% | 6.00% | 1.13 | 9.06% | 4.02% | 41.7% | 6.29% |
  | wacc16 (Jan 17) | 2.45% | 5.69% | 1.00 | 8.15% | 3.70% | 40.4% | 5.75% |
  | wacc17 (Jan 18) | 2.41% | 5.08% | 1.00 | 7.49% | 3.91% | 37.1% | 5.81% |
  | wacc18 (Jan 19) | 2.68% | 5.96% | 1.12 | 9.38% | 4.56% | 40.0% | 7.00% |
  | wacc19 (Jan 20) | 1.92% | 5.20% | 1.13 | 7.79% | 3.67% | 36.7% | 5.94% |
  | wacc20 (Jan 21) | 0.93% | 4.72% | 0.94 | 5.37% | 3.00% | 32.6% | 4.34% |
  | wacc21 (Jan 22) | 1.51% | 4.24% | 1.09 | 6.15% | 3.58% | 28.6% | 5.14% |
  | wacc22 (Jan 23) | 3.88% | 5.94% | 1.16 | 10.75% | 5.50% | 34.9% | 8.44% |
  | wacc23 (Jan 24) | 3.88% | 4.60% | 1.00 | 8.48% | 5.09% | 31.7% | 7.00% |
  | wacc24 (Jan 25) | 4.58% | 4.33% | 1.00 | 8.92% | 5.78% | 28.2% | 7.63% |
  | wacc25 (Jan 26) | 3.95% | 4.46% | 0.91 | 8.02% | 5.29% | 26.0% | 6.96% |

  Excluding financials, Jan 2026 = 7.72%. Check: Ke = 3.95% + 0.9121 × 4.46% = 8.02%. — [wacc.xls](https://pages.stern.nyu.edu/~adamodar/pc/datasets/wacc.xls); [archives](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/dataarchived.html)
- **Format notes:**
  - wacc08–wacc12: header block at rows 0–8, table header "Industry Name" at row 11, single "Sheet1".
  - From wacc13: a "Date updated" metadata block.
  - From wacc19: sheet "Industry Averages", plus a "Cost of Capital (Local Currency)" column.
  - Columns: Industry Name, Number of Firms, Beta, Cost of Equity, E/(D+E), Std Dev in Stock, Cost of Debt, Tax Rate, After-tax Cost of Debt, D/(D+E), Cost of Capital.
  - URL pattern: `https://pages.stern.nyu.edu/~adamodar/pc/archives/waccYY.xls` (YY = 98…25), plus regional `waccEuropeYY`, `waccJapanYY`, `waccemergYY`, `waccGlobalYY` from YY = 13.
  - Source: [dataarchived.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/dataarchived.html)
- **Cost of capital distribution at the start of 2026** (US-dollar, all publicly traded firms), from the template's "Approach 3":

  | Region | 10th pct | 25th pct | Median | 75th pct | 90th pct |
  |---|---|---|---|---|---|
  | US | 5.26% | 6.41% | 7.79% | 9.16% | 9.88% |
  | Global | 6.28% | 7.24% | 8.65% | 10.03% | 11.66% |
  | Europe | 5.99% | 6.83% | 8.22% | 9.57% | 11.02% |
  | Japan | 6.30% | 7.07% | 8.24% | 9.43% | 10.73% |
  | Emerging | 6.65% | 7.63% | 8.95% | 10.69% | 12.55% |

  The template notes: "all in US dollars and reflect the US dollar riskfree rate at the start of the year … I will adjust the rate by the difference in riskfree rates". — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx). The blog confirms the US 10–90 range of 5.26%–9.88% and the global 6.28%–11.66%, and says a US dollar WACC of 14% "goes on my suspect list, since that is well above the 90th percentile". — [Data Update 5 for 2026](https://aswathdamodaran.blogspot.com/2026/02/data-update-5-for-2026-risk-and-hurdle.html)
- The template also carries industry first-quartile/median/third-quartile costs of capital (global industries). Examples: Advertising 8.77%/9.31%/9.50%; Food Processing 6.62%/7.18%/7.91%. — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx), "Input Stat Distributioons" sheet
- mktcaprisk.xlsx (Jan 2026) gives risk and liquidity measures by US market-cap decile for firms with market cap above $10 million. — [mktcaprisk.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/datasets/mktcaprisk.xlsx)

### Inferences
- To convert a percentile from the Jan 2026 distribution to another date, add the change in riskfree rate (e.g. median US ≈ 7.79% + (Rf_now − 3.95%)). This is the adjustment his template applies.
- For earlier years, the distribution itself is not archived. The same-vintage wacc Total Market WACC (4.3%–8.4% across 2009–2026) is the available point-in-time anchor.

### Gaps
- The cost of capital decile tables for years before 2026 were not found in the archive. The blog's histogram images (blogger.googleusercontent.com) were blocked by the network proxy, so only the numbers quoted in the post text and the template were captured.
- Industry names in the wacc and betas files change between the 2012 and 2013 vintages (about 98 vs 94 industries), so a crosswalk is needed.
