# Damodaran's Core Intrinsic (DCF) Valuation Mechanics: Cash Flows, Growth, Terminal Value

Method note: The most authoritative source for the exact mechanics is Damodaran's own spreadsheet, `fcffsimpleginzu.xlsx`. I downloaded the current version on 2026-12-10 and parsed every formula with openpyxl. Its example is Almarai, valuation date 2026-02-01, and its country-ERP sheet says "Updated January 1, 2026". Spreadsheet facts below cite that file by sheet and cell. I supplemented it with his Spring 2023 Valuation class slides (sessions 7–14), the SSRN survey paper "Valuation Approaches and Metrics: A Survey", his R&D paper and his blog.

- Spreadsheet URL: https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx
- Spreadsheet index page: https://pages.stern.nyu.edu/~adamodar/New_Home_Page/spreadsh.htm

---

## 1. FCFF vs FCFE vs dividend discount: which model when, and the exact formulas

### Takeaway
Damodaran uses three cash flows. FCFF is the default for operating businesses. FCFE suits firms with stable leverage. Dividends (DDM) suit firms that pay out close to their FCFE, and financial-services firms, whose FCFE cannot be estimated. He gives explicit switching rules, including a quantitative rule of thumb (dividends below 80% or above 110% of FCFE over five years → use FCFE). Cash flows to equity are discounted at the cost of equity; cash flows to the firm at the cost of capital.

### Cited Findings
- **FCFF formula:** "Free Cash Flow to Firm = After-tax Operating Income – (Capital Expenditures – Depreciation) – Change in non-cash Working Capital", i.e., a "cash flow after taxes and reinvestment needs but before any debt payments" — [Valuation Approaches and Metrics: A Survey](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/valuesurvey.pdf)
- **FCFE formula:** "FCFE = Net Income + Depreciation - Capital Expenditures – Change in non-cash Working Capital – (New Debt Issued – Debt repayments)" — [Survey paper](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/valuesurvey.pdf).
  - Class-slide form: Net Income − (CapEx − Depreciation) − Change in non-cash WC + (New Debt Issues − Debt Repaid) = FCFE — [Session 8 slides, slide 149](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session8slides.pdf)
- **FCFE with stable leverage:** FCFE = Net Income − (1−DR)(CapEx − Depreciation) − (1−DR)(Working Capital Needs), with DR = Debt/Capital. Use the book debt ratio looking back; it "can be replaced with the market value debt to capital ratio, looking forward" — [Session 8 slides, slide 154](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session8slides.pdf)
- **FCFE from the statement of cash flows:** FCFE = CFO − CapEx − Cash Acquisitions − (Debt Repaid − Debt Issued). An alternative: FCFE ≈ Dividends + Stock Buybacks − Stock Issuances + Change in Cash Balance — [Session 8 slides, slide 150](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session8slides.pdf)
- **Equity vs firm valuation:**
  - Use equity valuation "for firms which have stable leverage, whether high or not, and if equity (stock) is being valued".
  - Use firm valuation "for firms which have leverage which is too high or too low, and expect to change the leverage over time", for firms with partial information on leverage, and "in all other cases" — [Session 10 slides, slide 211](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session10slides.pdf)
- **Dividends vs FCFE:**
  - Use the DDM "For firms which pay dividends (and repurchase stock) which are close to the Free Cash Flow to Equity (over a extended period)" and "For firms where FCFE are difficult to estimate (Example: Banks and Financial Service companies)".
  - Use FCFE when dividends differ significantly from FCFE. His rule: "if dividends are less than 80% of FCFE or dividends are greater than 110% of FCFE over a 5-year period, use the FCFE model". Also use FCFE when dividends are unavailable (private firms, IPOs) — [Session 10 slides, slide 212](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session10slides.pdf)
- **Discount rate matching:**
  - Equity cash flows go with the cost of equity; firm cash flows go with the cost of capital.
  - Match the risk-free-rate currency to the cash-flow currency.
  - "If inflation is low (<10%), stick with nominal cash flows… If inflation is high (>10%) switch to real cash flows" — [Session 10 slides, slide 213](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session10slides.pdf)
- **Choosing the growth pattern:**
  - Stable-growth model: the firm is large and growing at or below the economy's rate, or regulated.
  - 2-stage model: the firm is "large & growing at a moderate rate (≤ Overall growth rate + 10%)", or is a single-product firm with finite-life barriers (e.g. patents).
  - 3-stage or n-stage model: the firm is "small and growing at a very high rate (> Overall growth rate + 10%)", has significant barriers to entry, or is very different from the norm — [Session 10 slides, slide 214](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session10slides.pdf)
- **Firm-to-equity bridge in the survey paper:** "Value of Operating Assets = Σ FCFF_t/(1+WACC)^t + [FCFF_{n+1}/(WACC − g_n)]/(1+WACC)^n". Because only operating assets are valued, "Any assets whose earnings are not part of operating income have not been valued yet" — [Survey paper](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/valuesurvey.pdf)
- **FCFE embeds a governance assumption:** the FCFE model assumes FCFE "will be paid out", so there is no cash build-up. "The FCFE model… implicitly assumes that there is a strong corporate governance system in place" — [Survey paper](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/valuesurvey.pdf)
- **Worked DDM case (Con Ed):** a stable-growth DDM was chosen because Con Ed is a regulated utility with a stable debt ratio (~30%) and paid "about 97% of its FCFE as dividends over the last five years" — [Session 13 slides](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session13slides.pdf)
- **Investment-side components** (adjusted net CapEx):
  - "Adjusted Net Capital Expenditures = Net Capital Expenditures + Current year's R&D expenses - Amortization of Research Asset".
  - Acquisitions are added as CapEx, using "a normalized measure of acquisitions (looking at an average over time)" — [Session 8 slides, slide 141](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session8slides.pdf)
- **Working capital:**
  - Valuation definition: "non-cash current assets (inventory and accounts receivable)" minus "non-debt current liabilities (accounts payable)".
  - Year-to-year changes are volatile, so estimate them "as a percent of sales, while keeping an eye on industry averages" — [Session 8 slides, slides 144–145](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session8slides.pdf)
- **The Ginzu spreadsheet does not use CapEx, depreciation or ΔWC line items.**
  - Reinvestment is computed as ΔRevenue ÷ Sales-to-Capital.
  - FCFF_t = EBIT_t(1−t) − Reinvestment_t (Valuation output rows 7–9).
  - The firm, equity and dividend versions are separate files: `fcffsimpleginzu.xlsx`, `fcfeginzu.xls` and `divginzu.xls`. `divginzu.xls` is "your best choice if you are analyzing financial service" firms — [Spreadsheets page](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/spreadsh.htm); [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)

### Inferences
- A deterministic procedure should default to FCFF with the Ginzu sales-to-capital reinvestment. It should branch to a DDM or FCFE model for banks and insurers, and to FCFE when leverage is stable and the target is per-share equity.
- The 80%/110% rule decides between DDM and FCFE. The ±10% versus overall growth rule decides between 2-stage and 3-stage. These are firm rules of thumb in his slides. The Ginzu itself is hard-wired as an n-stage model: 5 years of high growth, 5 years of transition, then terminal.

### Gaps
- I did not parse `fcfeginzu.xls` or `divginzu.xls`, so their exact default switches are not documented here.

---

## 2. Accounting clean-up: R&D, leases, one-time items, normalization, tax rates, NOLs

### Takeaway
Damodaran's clean-up rules are:
- Move financial expenses (leases) out of operating expenses.
- Move capital expenses (R&D, and acquisitions in CapEx) out of operating expenses.
- Strip non-recurring items.
- Normalize cyclical or abnormally low earnings.
- Start with the effective tax rate and move it to the marginal rate by the terminal year.
- Shield income with NOLs until they are used up.

His Ginzu implements R&D capitalization with straight-line amortization over an industry life of 2–10 years. It converts leases to debt at the pre-tax cost of debt. Since 2019 (IFRS 16 / ASC 842), the Ginzu lets you accept the accounting lease debt ("if you trust the accounting calculations") instead of converting leases yourself.

### Cited Findings

**General framework**
- He frames the adjustments as a chain: Update (trailing earnings) → Normalize → Cleanse operating items of financial expenses, capital expenses and non-recurring expenses. In that chain, operating leases are converted into debt and R&D is converted into an asset — [Session 7 slides, slide 118](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session7slides.pdf)
- **Definitions:**
  - Financial expense: "Any commitment that is tax deductible that you have to meet no matter what your operating results: Failure to meet it leads to loss of control of the business."
  - Capital expense: "Any expense that is expected to generate benefits over multiple periods" — [Session 7 slides, slide 120](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session7slides.pdf)

**R&D capitalization**
- Steps: "Specify an amortizable life for R&D (2 - 10 years); Collect past R&D expenses for as long as the amortizable life; Sum up the unamortized R&D… if the amortizable life is 5 years… adding up 1/5th of the R&D expense from five years ago, 2/5th of the R&D expense from four years ago…" — [Session 8 slides, slide 129](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session8slides.pdf)
- **Ginzu "R& D converter" mechanics** (exact):
  - Unamortized fraction for year −k = (N − k)/N. The current year counts at 1.0.
  - Amortization this year = Σ R&D_{−k}/N for k = 1..N.
  - Research asset = Σ R&D_t × unamortized fraction (cell D35).
  - Adjustment to EBIT = current R&D − amortization (D39), added to reported EBIT (Valuation output B5).
  - The research asset is added to invested capital (Valuation output B39).
  - Maximum life is ten years (cell G7: "The maximum allowed is ten years") — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)
- **Ginzu default amortizable lives** (lookup table in "R& D converter"; Value Line-era industry names):

  | Life | Industries |
  |---|---|
  | 2 years | Advertising, Banks, Financial Services, Grocery, Restaurant, Retail (all), Securities Brokerage, Thrift |
  | 3 years | Apparel, Beverages, Computer Software & Svcs, Drugstore, Educational Services, Entertainment, Food Processing, Healthcare Info Systems, Hotel/Gaming, Household Products, Industrial Services, Insurance, Internet, Medical Services, Newspaper, Publishing, REIT, Shoe, Toiletries/Cosmetics |
  | 5 years | Aluminum, Auto Parts, Building Materials, Computer & Peripherals, Diversified Co., Electronics, Environmental, Home Appliance, Homebuilding, Medical Supplies, Metals & Mining, Office Equip, Oilfield Services, Packaging, Petroleum, Precision Instrument, Railroad, Recreation, Semiconductor, Semiconductor Cap Equip, Steel, Telecom Services, Textile, Tire & Rubber, Tobacco, Trucking |
  | 10 years | Aerospace/Defense, Air Transport, Auto & Truck, Cable TV, Cement, Chemicals, Drug (pharma), Electric Utilities, Electrical Equipment, Foreign Telecom, Machinery, Maritime, Metal Fabricating, Natural Gas, Paper & Forest Products, Telecom Equipment, Utility (Foreign), Water Utility |

  Source: [fcffsimpleginzu.xlsx, "R& D converter" rows 42–141](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)
- **Life depends on the time to payoff:**
  - "for pharmaceutical companies where FDA approval can take as long as a decade, the research asset will be amortized over an extended period… for high technology firms where the payoff is much sooner… a shorter period"
  - He used a ten-year life for Boeing — [R&D paper](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/R&D.pdf)
- **Tax benefit of R&D expensing** (SAP example):
  - Adjusted EBIT(1−t) = EBIT(1−t) after capitalization + (R&D − Amortization) × t.
  - SAP figures: 1,359 + (1,020 − 903)(0.3654) = 1,402.
  - FCFF is unchanged by capitalization (1,283 both ways). Net CapEx rises by R&D − amortization. Book equity and invested capital rise by the research asset, so ROIC changes — [Session 8 slides, slide 131](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session8slides.pdf)
- The Ginzu computes "Tax Effect of R&D Expensing" = EBIT adjustment × marginal tax rate (cell D40). Parsing found no formula elsewhere in the workbook that references it — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)

**Operating leases**
- **Classic conversion** (pre-2019):
  - "Debt Value of Operating Leases = Present value of Operating Lease Commitments at the pre-tax cost of debt."
  - A counter lease asset of the same value is created.
  - "Adjusted Operating Earnings = Operating Earnings + Operating Lease Expenses - Depreciation on Leased Asset". Approximation: "Operating Earnings + Pre-tax cost of Debt * PV of Operating Leases" — [Session 7 slides, slide 122](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session7slides.pdf)
- **Ginzu "Operating lease converter" mechanics** (exact):
  - Discount the year 1–5 commitments at the pre-tax cost of debt, taken from the cost of capital worksheet.
  - The lump sum for "6 and beyond" is spread over n = ROUND(lump / average(yr1–5 commitments)) years.
  - That lump is valued as an n-year annuity discounted back 5 years.
  - Lease debt = sum of the PVs (C28). It is added to debt (Valuation output B25) and to invested capital (B39).
  - Depreciation = lease debt/(5 + n), straight line.
  - EBIT adjustment = current-year lease expense − depreciation, added to EBIT — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)
- **Post-2019 accounting change:** "In 2019, both IFRS and GAAP made a major shift on operating leases, requiring companies to capitalize leases and show the resulting debt (and counter asset) on the balance sheets." The accounting rules "are far more complex than the simple calculations that I have used" because of legacy rules and lobbying — [Session 8 slides, slide 126](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session8slides.pdf)
- **His 2020 data comparison:**
  - In 2019 data he "computed the lease debt, using lease commitments and an estimated cost of debt for each company, rather than trust the accounting estimates… partly because I don't trust accountants yet."
  - "For non-financial firms collectively, my estimate of lease debt is about 60% higher in the aggregate that the accounting estimates."
  - "All lease commitments are debt" — [Data Update 7 for 2020](https://aswathdamodaran.blogspot.com/2020/03/data-update-7-for-2020-debt-delusions.html)
- **Pre-change advocacy:** "converting lease commitments to debt, as I have been doing for close to two decades… discount each lease commitment back to today, using the pre-tax cost of debt as your discount rate (since the lease commitments are pre-tax)" — [January 2019 Data Update 7](https://aswathdamodaran.blogspot.com/2019/02/january-2019-data-update-7-debt-neither.html)
- **Current Ginzu guidance** (2026 file):
  - Cell B15 (Book value of debt): "If your company is capitalizing leases, and you trust the accounting calculations, include those as well."
  - Cell B17 (lease switch): "If your have lease commitments, and accountants are not treating it as debt, or you don't trust the accountants, enter yes… (But make sure then that you do not include the accounting lease debt in total debt… or you will double count)."
  - The default switch is "No" — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)

**One-time items and normalization**
- On one-time charges, he poses a test: a firm reports a $500m loss due to a $1bn one-time charge. Which earnings do you use, and does the answer change if such charges recur every five years? The answer implied by slide 135 is to add back truly one-time charges — [Session 8 slides, slide 133](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session8slides.pdf)
- **Negative or abnormal earnings table** — [Session 8 slides, slide 135](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session8slides.pdf):
  - One-time charge: "Add back the one-time expense".
  - Macro or commodity cycle: "Use earnings across the commodity or economic cycle as normalized earnings".
  - Young company: "Estimate the profit margin that mature companies in the business earn and target that margin in the long term".
  - Structural problems: "Use an industry average margin as a target and move towards that margin over time".
- **Malfeasance warning signals:** income from unspecified sources; asset-sale or financial income at non-financial firms; sudden drops in SG&A or R&D as a percentage of revenue; frequent restatements; accruals consistently running ahead of cash earnings; big gaps between tax income and reported income — [Session 8 slides, slide 134](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session8slides.pdf)
- **Use trailing-12-month numbers.** The Ginzu's base year is "Most Recent 12 months", and it has a separate "Trailing 12 month Worksheet". Last-year growth is annualized: (LTM revenue/last 10-K revenue)^(1/years since 10-K) − 1 (Input sheet I25) — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)

**Tax rates**
- Using the marginal rate understates early after-tax income. Using the effective rate overstates later after-tax income "as effective tax rates move toward the marginal tax rate. You can have your cake and eat it too, by starting with the effective tax rate, and adjusting towards the marginal tax rate over time" — [Session 8 slides, slide 138](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session8slides.pdf)
- **Ginzu tax path** (exact formulas, Valuation output row 6):
  - Years 1–5 = effective tax rate.
  - Years 6–10 step linearly: t_y = t_{y−1} + (t_terminal − t_5)/5.
  - Terminal = marginal rate, or effective rate if the override in B59 is "Yes".
- **Ginzu tax-rate input guidance:**
  - Marginal rate: "I use the tax rate of the country the company is domiciled in."
  - Effective rate: "If the effective tax rate is less than zero, or if you have a money losing company, don't enter zero but enter the marginal tax rate."
  - Keep the effective rate permanently only where it "comes from structural factors (revenues from low-tax locales), rather than tax deferral" (B59 note) — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)
- **The marginal rate drives the debt tax shield.** His cost-of-capital recap reads "Marginal tax rate, reflecting tax benefits of debt". The Ginzu cost of capital worksheet uses tax rate = marginal (B38 = 0.25 in the example) — [Session 7 slides, slide 110](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session7slides.pdf); [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)

**NOLs**
- **Ginzu NOL logic** (exact):
  - NOL_0 = input (default 0, unless B61 = "Yes").
  - NOL_t = NOL_{t−1} − EBIT_t if EBIT_t < 0. Otherwise, if NOL_{t−1} > EBIT_t, NOL_t = NOL_{t−1} − EBIT_t; else 0.
  - EBIT(1−t)_t = EBIT_t if EBIT_t ≤ 0 (no negative tax), or if EBIT_t < NOL_{t−1}.
  - Otherwise EBIT(1−t)_t = EBIT_t − (EBIT_t − NOL_{t−1}) × t_t.
  - Terminal year: EBIT × (1 − marginal), with no NOL shield.
  - Input note: "An NOL will shield your income from taxes, even after you start making money" — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)

### Inferences
- Lease handling should be a rule in the procedure. If the company reports IFRS 16 / ASC 842 lease liabilities and you accept them, include them in debt and do not run the converter; otherwise run the converter, but never both. Accepting accounting lease debt is now his stated option in the spreadsheet. His 2020 data showed his own estimates running ~60% higher than accounting's, so whether to "trust the accountants" is a judgment call.
- Under US GAAP (ASC 842), operating-lease cost still sits in operating expenses. Consistency would therefore require adding back lease expense and subtracting depreciation even when the accounting lease liability is used. The Ginzu has no separate switch for this; the converter does it only when B17 = "Yes". I found no explicit Damodaran statement on this in the sources I fetched.
- In the Ginzu, R&D capitalization raises EBIT by (R&D − amortization). Because the R&D tax effect (D40) is unused, the tax benefit of expensing is not added back separately in the FCFF chain; the adjusted EBIT is simply taxed at the effective rate. His slides do add that tax benefit back. A deterministic procedure must pick one convention and document it.

### Gaps
- I found no source documenting whether he still uses the 2–10 year Value Line table or a newer industry list for R&D lives. The table in the 2026 file still uses the old industry names.
- I found no explicit statement of his rule for capitalizing other expenses such as customer acquisition costs or SBC. The B16 comment mentions customer acquisition costs as capitalizable, but there is no default life.
- He has written on "Leases, Debt and Value" (SSRN), but I did not fetch it.

---

## 3. Growth: fundamentals, the sales-to-capital approach, and Ginzu's revenue, margin and reinvestment paths

### Takeaway
When margins and ROIC are stable, Damodaran ties growth to fundamentals: g(EBIT) = Reinvestment Rate × ROC. When margins are changing or earnings are negative, he uses a top-down approach: revenue growth (checked against market size), then a target margin with a convergence year, then reinvestment = ΔRevenue ÷ sales-to-capital.

The Ginzu hard-codes this structure:
- Year 1 growth.
- Years 2–5 growth (compounded).
- Years 6–10: linear fade to the terminal growth rate, which defaults to the risk-free rate.
- Margins converge linearly to the target by a chosen year.
- Sales-to-capital: one value for years 1–5 and one for years 6–10. The example defaults to the global industry average.

### Cited Findings
- **Three fundamental-growth variants:**
  - EPS growth: g = retention ratio × ROE.
  - Non-cash net income growth: g = equity reinvestment rate × non-cash ROE, where equity reinvestment rate = (Net CapEx + ΔWC)(1 − Debt Ratio)/non-cash NI.
  - Operating income growth: g = reinvestment rate × ROC.
  — [Session 10 slides, slides 178–183](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session10slides.pdf)
- **Operating-income definitions:** "Reinvestment Rate = (Net Capital Expenditures + Change in WC)/EBIT(1-t)"; "ROC = EBIT(1-t)/(BV of Debt + BV of Equity-Cash)"; "Expected Growth rate in Operating Income = Reinvestment Rate * ROC" — [Session 10 slides, slide 183](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session10slides.pdf)
- **When ROC changes:** "Expected Growth Rate = ROC_{t+1} × Reinvestment rate + (ROC_{t+1} – ROC_t)/ROC_t". "if return on capital and margins are changing… you are better off not using any of the sustainable growth equations" — [Session 10 slides, slide 186](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session10slides.pdf)
- **Top-down three-step process** (for negative or changing margins):
  1. Revenue growth: "Determine the total market… and estimate the market share", "Decrease the growth rate as the firm becomes larger", "Keep track of absolute revenues".
  2. Margins: "Set a target margin… Adjust the current margin towards the target margin".
  3. Reinvestment: "Estimate a sales to capital ratio that you will use to generate reinvestment needs each year."
  — [Session 10 slides, slide 189](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session10slides.pdf)
- **Ginzu revenue path** (exact, Valuation output row 2):
  - g_1 = B26 (next-year growth).
  - g_2…g_5 = B28 ("Compounded annual revenue growth rate - years 2-5").
  - Years 6–10: g_y = g_5 − ((g_5 − g_terminal)/5) × (y − 5), so year 10 equals g_terminal.
  - g_terminal = override growth (B68) if B67 = "Yes"; else the normalized risk-free rate (B65) if B64 = "Yes"; else the current risk-free rate (B34).
- **Why year 1 has its own input:** you may have "management guidance or tangible basis (contracts already in place)" (B26 comment). For years 2–5: "Check your revenues in year 10 against the overall market and see what market share are you giving your company… this number can be negative for a declining firm" (B28 comment) — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)
- **Ginzu margin path** (exact, row 4):
  - margin_1 = B27 (next-year margin). The example links it to the current margin.
  - For year y ≤ N (N = convergence year, B30): margin_y = target − ((target − margin_1)/N) × (N − y).
  - For y > N: margin_y = target (B29).
  - Terminal margin = year-10 margin.
  - B29 note: "For mature companies, it can be close to or equal to the current operating margin. For growth companies (including money-losing), it may the industry average margin or a margin that you estimate given the business characteristics." — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)
- **Ginzu reinvestment** (exact, row 8):
  - Default (lag override B56 = "No"): Reinvestment_t = (Revenue_{t+1} − Revenue_t)/(Sales-to-Capital)_t. Reinvestment in year t funds the next year's revenue growth: a one-year lag.
  - Override with lag 0: (Rev_t − Rev_{t−1})/S2C. Lags 2 and 3 are also supported.
  - Year 10 under lag 2 uses Rev_11 × g/S2C; under lag 3 it uses Reinvestment_9 × (1 + g).
- **Documentation conflict on the lag default:**
  - The A55 text says "I assume… there is a one year lag", which matches the formula.
  - The B56/B57 comments say "The default in the spreadsheet is to assume that reinvestment in a year creates growth in the same year" and "The default is set to zero".
  - The formula behavior matches the one-year-lag text — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)
- **Sales-to-capital inputs:**
  - B31 covers years 1–5. The example sets it equal to the Global industry average (K27).
  - B32 covers years 6–10 and defaults to B31: "I give you a second chance… as companies scale up they might need to reinvest less (or more)."
  - B31 note: "The higher you set this number, the more efficiently you are growing… look at your company's current number… Look at the industry averages as well… (If your company has already invested for the growth for the next few years…)."
  - The sheet also displays the company's current S2C (Revenue/Invested Capital), its marginal S2C (ΔRevenue/ΔInvested Capital), and US/Global industry averages with 1st quartile/median/3rd quartile — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)
- **Invested capital in the Ginzu:**
  - IC_0 = BV equity + BV debt − cash (+ lease debt if converted) (+ research asset if capitalized).
  - IC_t = IC_{t−1} + Reinvestment_t.
  - ROIC_t = EBIT(1−t)_t / IC_{t−1}.
  - A diagnostic shows year-10 ROIC "based on your sales/capital ratio" for sanity checks — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)
- **Ginzu Diagnostics sheet checks:**
  - Growth vs industry average and vs the company's recent growth.
  - Dollar revenues in year 10 vs total market ("What type of market share are you forecasting…").
  - Margins vs industry and unit economics.
  - S2C ("bounce-back growth or new growth?", excess capacity).
  - ROIC in year 10 vs stable ROIC.
  - Cost of capital vs industry.
  - Failure rate.
  - Value as a percentage of price, with a table of which lever to move — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)
- **Young-company lessons:**
  - "Lower revenue growth rates, as revenues scale up. Keep track of dollar revenues… measuring against market size."
  - "Don't forget to pay for growth".
  - For the discount rate: "Don't try to incorporate failure risk into the discount rate. Let the cost of capital change over time… If you are desperate, use the cross section of costs of capital… (use the 90th or 95th percentile across all companies)."
  — [Session 14 slides](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session14slides.pdf)
- **Growth has value only with excess returns:** "It is not growth per se that creates value but growth with excess returns." Growth companies with strong, sustainable competitive advantages "are rare" — [Session 11 slides, slide 204](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session11slides.pdf)

### Inferences
- **Ginzu defaults as shipped** (example file): next-year margin = current margin; target margin = next-year margin; convergence year = 5; growth for years 2–5 = year-1 growth; S2C (years 1–5) = global industry average; S2C (years 6–10) = years 1–5 value.
  - These links are example defaults that a user overrides. They are not his rules.
  - His firm rules are structural: a 10-year horizon split 5 + 5, linear fades, terminal growth = risk-free rate, and the one-year reinvestment lag in the formulas.
- The fundamental-growth identity is internally enforced only in the terminal year (reinvestment = g/ROIC). During years 1–10, growth is an input and ROIC is an output, implied by the margin and S2C. Damodaran expects the user to check the implied ROIC for plausibility.

### Gaps
- I found no explicit numeric default rule for picking years 2–5 growth; it is a judgment call anchored on market size.
- I found no rule for choosing between the US and Global industry averages beyond the Input sheet note. That note says that outside US dollars "you should add the inflation differential to the industry averages."

---

## 4. Terminal value: growth cap, ROIC, reinvestment, cost of capital, failure

### Takeaway
Damodaran's terminal-value rules:
- Stable growth g ≤ risk-free rate. The Ginzu default sets g = risk-free rate, in the valuation currency.
- Terminal reinvestment rate = g / terminal ROIC.
- Terminal ROIC = terminal cost of capital by default. You may override it for durable moats.
- Terminal cost of capital = risk-free rate + mature-market ERP, i.e., an average-risk (beta ≈ 1) mature firm. With the January 2026 ERP of 4.23%, that is about rf + 4.23%. The Ginzu label still says "riskfree rate + 4.5%".
- Cost of capital fades linearly from year 6 to year 10.
- Failure risk is handled with a probability-weighted blend of going-concern value and distress proceeds, not in the discount rate.

### Cited Findings
- **Growth cap:** "The stable growth rate cannot exceed the growth rate of the economy but it can be lower… can be negative, for companies in declining businesses… should be nominal in the currency in which the valuation is denominated" — [Session 11 slides, slide 200](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session11slides.pdf)
- **Risk-free rate as the cap:**
  - "I use a simpler and more easily observable number as a cap on stable growth: the risk free rate that I have used in the valuation".
  - A looser version allows "your perpetual growth rate to be as much as (but not more than) one percent higher than the risk free rate."
  - "if you believe, the risk free rate today is too low or even negative… you have to keep your growth rate in perpetuity very low or negative."
  — [Myth 5.2 blog post](https://aswathdamodaran.blogspot.com/2016/11/myth-52-as-g-rto-infinity-and-beyond.html)
- **Consistency argument:** "with a low risk free rate, you are assuming low nominal growth in the economy… If you assume high nominal growth in the economy, with a low risk free rate, you will over value businesses" — [Session 11 slides, slide 202](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session11slides.pdf)
- **Ginzu terminal growth default:** "the growth rate in perpetuity will be equal to the risk free rate. This allows for both valuation consistency and prevents 'impossible' growth rates."
  - Override note: "Entering numbers significantly (more than 1%) higher than the risk free rate will render your valuation close to useless."
  - The override "can be negative… or to even liquidate the firm."
  - The normalized risk-free override: "My advice, in most cases is to leave this as no" — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)
- **Terminal value methods:**
  - Liquidation: for businesses built around a key person or a time-limited advantage.
  - Perpetuity: going concerns with long lives (>40 years).
  - Finite going concern: shorter lives.
  - Pricing with a multiple: "Never appropriate in an intrinsic valuation."
  — [Session 11 slides, slide 199](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session11slides.pdf)
- **Reinvestment and ROC in stable growth:** "Reinvestment Rate = Stable growth rate/ Stable period ROC = g/ ROC". Terminal Value = EBIT_{n+1}(1−t)(1 − g/ROC)/(Cost of capital − g).
  - His table shows terminal value is invariant to g when ROC = cost of capital (10%).
  - Value rises with g when ROC > cost of capital and falls when ROC < cost of capital.
  — [Session 11 slides, slide 205](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session11slides.pdf)
- **Internal consistency in stable growth:**
  - Stable firms "Have betas closer to one; Have debt ratios closer to industry averages (or mature company averages)".
  - Country risk premiums should evolve.
  - "The excess returns at stable growth firms should approach (or become) zero. ROC -> Cost of capital".
  - "Stable period payout ratio = 1 - g/ROE; Stable period reinvestment rate = g/ROC".
  — [Session 11 slides, slide 208](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session11slides.pdf)
- **Excess returns can persist:** "There are some (McKinsey, for instance) who argue that the return on capital should always be equal to cost of capital in stable growth. But excess returns seem to persist for very long time periods" — [Session 11 slides, slide 206](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session11slides.pdf)
- **Against "CapEx = depreciation" in stable growth:** he poses the question of what growth rate is consistent with zero net reinvestment. His point is that you can only assume zero growth then — [Session 11 slides, slide 207](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session11slides.pdf); [Excess Returns and Terminal Value](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valquestions/termvalueexreturns.htm)
- **Ginzu terminal mechanics** (exact, Valuation output column M and rows 16–19):
  - Revenue_11 = Revenue_10 × (1 + g).
  - Margin_11 = margin_10.
  - EBIT(1−t)_11 = EBIT_11 × (1 − terminal tax rate), where terminal tax = marginal.
  - Reinvestment_11 = (g / ROIC_terminal) × EBIT(1−t)_11, or 0 if g ≤ 0.
  - FCFF_11 = EBIT(1−t)_11 − Reinvestment_11.
  - TV_10 = FCFF_11/(WACC_terminal − g).
  - PV(TV) = TV × cumulative discount factor of year 10.
- **Ginzu terminal ROIC:** the default is the terminal cost of capital: "I am assuming that whatever competitive advantages you have today will fade over time."
  - Override (B48/B49) note: "Even if you believe your firm has significant competitive advantages, you should expect the return on capital… to come down over time, at least on new projects."
- **Ginzu terminal cost of capital:**
  - Formula: if override (B45) = "Yes" use B46; else if the normalized risk-free override (B64) = "Yes" use normalized rf + mature-market ERP; else current rf + mature-market ERP. The ERP comes from 'Country equity risk premiums'!B1, which is 4.23% in the January 1, 2026 update.
  - The label in A44 still reads "cost of capital similar to that of typical mature companies (riskfree rate + 4.5%)".
  - B46 note offers three alternatives: move to the industry average or median; use the market-wide distribution; or keep the current cost of capital.
  - Path: years 1–5 = initial cost of capital; years 6–10 step linearly, WACC_y = WACC_{y−1} − (WACC_5 − WACC_terminal)/5; discount factors cumulate year by year: DF_y = DF_{y−1}/(1 + WACC_y).
  — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)
- **Failure and distress in the Ginzu:**
  - Value of operating assets = PV(going concern) × (1 − p) + Proceeds × p.
  - Proceeds = (BV equity + BV debt) × % if tied to Book ("B"), or PV(going concern) × % if tied to fair Value ("V").
  - Default p = 0 ("no chance of failure"). The example override values are p = 12%, tied to V, at 50%.
  - Guidance: for "young growth companies, I would tie it to value and with distressed firms (especially ones with significant assets in place), I would use book value". Recovery "may well be zero for a young growth company with no tangible assets."
  — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)
- **Failure Rate worksheet** gives two estimation approaches:
  1. Cumulative default probabilities by bond rating over 1–10 years. The sheet's own example: "the chance of failure for a BB rated firm is 11.78%" over 10 years.
  2. BLS failure rates by firm age and sector.
  - Qualifiers: failure is less likely for larger firms, with access to capital, with higher revenue growth, and with better unit economics — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)
- **Worked example with negative growth** (Heineken, Sept 2019, euros): the Euro risk-free rate was −0.50%, so stable g = −0.5%, cost of capital = 5%, ROC = 5%, reinvestment rate = −0.5%/5% = −10% (negative reinvestment) — [Session 11 slides, slide 203](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session11slides.pdf)
  - Note: the Ginzu formula sets reinvestment to 0 when g ≤ 0 (M8: IF(M2>0, …, 0)). That differs from the negative reinvestment used in the Heineken slide.
- **Don't wait too long:** "Most growth firms have difficulty sustaining their growth for long periods, especially while earning excess returns" — [Session 11 slides, slide 204](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session11slides.pdf)

### Inferences
- The procedure should be: g_terminal = rf (firm rule, overridable down; never more than rf + 1%). ROIC_terminal = WACC_terminal by default (judgment override for moats). WACC_terminal = rf + mature ERP. Reinvestment = g/ROIC × NOPAT_11. TV = FCFF_11/(WACC_terminal − g).
- Fading WACC to "rf + mature ERP" amounts to assuming beta ≈ 1 and no country risk premium in perpetuity. For emerging-market firms valued in local currency, this embeds the assumption that country risk fades. That is consistent with slide 208's "Country risk premiums… should evolve over time."

### Gaps
- I found no updated wording explaining the "4.5%" label versus the 4.23% ERP the formula uses; the label is likely legacy text.
- His specific default for terminal ROIC in moat cases (e.g., industry ROIC) appears only as a user override; I found no numeric rule.

---

## 5. From operating asset value to equity value per share

### Takeaway
The Ginzu bridge is:

Value of operating assets (failure-adjusted) − Debt (including lease debt) − Minority interests + Cash (less any trapped-cash tax or mistrust haircut) + Non-operating assets (cross holdings) = Value of equity

Then subtract the value of employee options (dilution-adjusted Black-Scholes) and divide by current shares outstanding. Restricted stock units are counted as shares. Damodaran rejects the treasury-stock and fully-diluted approaches for options. Expected future grants are treated as operating expenses.

### Cited Findings
- **Ginzu bridge** (exact, Valuation output B24–B33):
  - Equity = OpAssets − Debt − Minority + Cash + NonOp.
  - Debt = BV debt (+ converted lease debt if the lease switch = "Yes").
  - Cash = cash − trapped cash × (marginal tax − foreign tax) if the trapped-cash override is "Yes".
  - Equity in common stock = Equity − option value (0 if no options).
  - Value/share = Equity in common stock / shares outstanding.
  - Price as % of value = price ÷ value — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)
- **Input definitions in the Ginzu:**
  - Book debt: "interest bearing debt (short and long term)… Do not include accounts payable, supplier credit or other non-interest bearing liabilities."
  - Cross holdings: "If it is book value, see if you can convert it to a market value."
  - Shares: "Count restricted stock units (RSUs) as shares but don't count shares underlying employee options."
  - Book equity: include minority interests in book equity, for invested capital.
  - Trapped cash: "US tax law no longer has the global taxation feature that it used to have prior to 2017. So, no is the better answer." The same override can apply a management-mistrust discount to all cash.
  — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)
- **Non-operating assets and claims in the survey paper:** add cash, minority holdings in other companies, and idle assets. Subtract "not only all debt, but all capitalized leases as well as unfunded pension plan and health care obligations" — [Survey paper](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/valuesurvey.pdf)
- **The full list of loose-end questions** (cash, cross holdings, other assets, what counts as debt, book vs market debt, pensions, contingent liabilities, minority interests, options, primary vs diluted shares, discounts) — [Session 12 slides, slide 217](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session12slides.pdf)
- **Cash:**
  - "keep it out of the valuation… Once the operating assets have been valued, you should add back the value of cash".
  - Discounting cash merely for low returns "is the wrong reason". The "right reason… Managers can do stupid things with cash… and you have to discount for this possibility" — [Session 12 slides, slides 218, 220](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session12slides.pdf)
- **Cross holdings:** the "right" way is to value the parent on unconsolidated statements, value each holding separately ("If you use the market values of the cross holdings, you will build in errors the market makes"), then add the pro-rata values — [Session 12 slides, slides 224–225](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session12slides.pdf)
- **Restricted stock:** "count the restricted stock that have already been granted in shares outstanding today… To account for expected stock grants in the future, estimate the value of these grants as a percent of revenue and forecast that as expense" — [Session 13 slides, slide 239](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session13slides.pdf)
- **Treasury stock approach:** it "adds the proceeds from the exercise of options to the value of the equity before dividing by the diluted number of shares… fails to consider the time premium on the options… also has problems with out-of-the-money options" — [Session 13 slides, slide 243](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session13slides.pdf)
- **His preferred "Option Value Drag" approach:**
  - Value the firm and subtract debt.
  - Subtract the value of warrants, conversion options, and employee options valued "using the average exercise price and maturity".
  - Divide by shares outstanding.
  - Use a dilution-adjusted Black-Scholes model; the resulting value "can be adjusted for the probability that the employee will not be vested."
  - For future grants, forecast them as a percentage of revenues and treat them as an operating expense — [Session 13 slides, slides 244–248](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session13slides.pdf)
- **Ginzu option worksheet** (exact):
  - Adjusted S = (S × shares + option value × options)/(shares + options). This is circular, which is why the sheet requires iterative calculation.
  - K = weighted average strike; T = weighted average maturity; σ = stock or industry standard deviation; dividend yield input defaults to 0; r = risk-free rate.
  - Value = Σ Black-Scholes call × number of options.
  - Options to count: "vested and non vested, in the money and out…" (B38 note) — [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)
- **Future dilution needs no share-count adjustment:**
  - "Both effects are already incorporated into the value per share, even though we use the current number of shares".
  - Negative early FCFF captures future equity issuance.
  - Existing options are netted out.
  - Future earnings are "after stock based compensation expenses (don't fall for the 'its not a cash expense' ploy)" — [Session 14 slides, slide 293](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session14slides.pdf)
- **Convertibles and preferred:** split a convertible into straight debt (PV of coupons and face at the straight-debt rate) and an equity conversion option. Keep preferred stock separate; if it is under 5% of firm value, lumping it with debt makes no significant difference — [Session 7 slides, slides 108–109](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session7slides.pdf)

### Inferences
- The Ginzu subtracts the book value of minority interests. The slides raise "What about minority interests?" as a question, and I did not find his preferred market-value adjustment in the fetched sources.
- Use the current basic share count plus RSUs. Never use diluted shares and option value at the same time.

### Gaps
- I found no explicit Ginzu line for pensions, health care obligations or contingent liabilities; the survey paper says to subtract them. A procedure must add them to "Debt" manually.
- Damodaran's recommended handling of minority interests at market value (e.g., book value × industry price-to-book) was not confirmed in the fetched sources.

---

## 6. Exact structure and default settings of fcffsimpleginzu.xlsx (2026 version)

### Takeaway
The workbook has 17 sheets. The Input sheet has:
- about 20 base-year inputs;
- 8 value-driver inputs (growth, margins, convergence, sales-to-capital);
- risk-free rate and cost of capital;
- option inputs;
- 9 "default assumption" switches, all defaulting to "No".

The Valuation output runs a fixed 10-year-plus-terminal FCFF model with linear fades. Iterative calculation must be enabled.

### Cited Findings
All findings in this section come from [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx).

- **Sheets:** Input sheet; Valuation output; Stories to Numbers; Valuation as picture; Diagnostics; Option value; Synthetic rating; R& D converter; Operating lease converter; Cost of capital worksheet; Failure Rate worksheet; Country equity risk premiums; Industry Averages(US); Industry Averages (Global); Input Stat Distributions; Trailing 12 month Worksheet; Answer keys.
- **Setup instruction:** "go into preferences in Excel… There should be a check against the iteration box. If there is not, you will get circular reasoning errors."
- **Base-year inputs** (LTM and last 10-K columns):
  - Date, company name, country of incorporation, US industry, Global industry.
  - Revenues; EBIT; interest expense; book equity; book debt.
  - R&D switch; lease switch.
  - Cash; cross holdings and non-operating assets; minority interests.
  - Shares; price; effective tax rate; marginal tax rate.
- **Value drivers:**
  - B26: revenue growth, next year.
  - B27: operating margin, next year (example = current margin).
  - B28: compounded annual revenue growth, years 2–5.
  - B29: target pre-tax operating margin.
  - B30: year of convergence for the margin (example = 5).
  - B31: sales-to-capital, years 1–5 (example = Global industry average).
  - B32: sales-to-capital, years 6–10 (= B31).
- **Market inputs:**
  - B34: risk-free rate, today's long-term rate, cleaned of sovereign default spread for currencies with default risk.
  - B35: initial cost of capital, from the cost of capital worksheet.
  - That worksheet offers four approaches: direct input, detailed calculation, industry average, or market distribution. Within it, beta can be single-business US/Global, multi-business, or direct input. The ERP can come from country of incorporation, operating countries, operating regions, or direct input. The cost of debt can come from an actual rating, a synthetic rating, or direct input.
- **Options:** yes/no switch, number of options, average strike, average maturity, standard deviation.
- **Default-assumption switches** (all default "No"):
  1. Terminal cost of capital = rf + mature ERP; override with your own (B45/B46).
  2. Terminal ROIC = terminal cost of capital; override (B48/B49).
  3. No probability of failure; override with p, proceeds tied to Book or Value, and a recovery percentage (B51–B54).
  4. Reinvestment lag: the formula default is a one-year lag; override with 0–3 years (B56/B57).
  5. Effective tax rate converges to marginal by the terminal year; override keeps the effective rate (B59).
  6. No NOL; override with an NOL amount (B61/B62).
  7. Today's risk-free rate holds in perpetuity; override with a normalized rf after year 10 (B64/B65).
  8. Perpetual growth = risk-free rate; override with your own g, which may be negative (B67/B68).
  9. No trapped cash; override with the trapped amount and the foreign tax rate or a mistrust discount (B70–B72).
- **Output feedback on the Input sheet:**
  - Revenues in year 10 (to compare with market size).
  - Pre-tax operating income in year 10.
  - ROIC in year 10.
  - Company vs US/Global industry averages and global quartiles for growth, margin, S2C, ROIC, standard deviation and cost of capital.
- **Timeline summary** (exact):

  | Period | Revenue growth | Margin | Tax rate | Cost of capital | Sales-to-capital |
  |---|---|---|---|---|---|
  | Year 1 | B26 | B27 | effective | initial | B31 |
  | Years 2–5 | B28 | linear convergence to B29 by year B30 | effective | initial | B31 |
  | Years 6–10 | linear decline to g_terminal in year 10 | target (after convergence) | linear to marginal | linear to terminal | B32 |
  | Terminal | g = rf | year-10 margin | marginal | rf + mature ERP | reinvestment = g/ROIC_terminal |

### Inferences
- A deterministic reproduction must reproduce:
  - the one-year-lag reinvestment, so year-10 reinvestment uses Revenue_11;
  - the cumulative discount factor using each year's WACC;
  - the NOL logic;
  - the failure blend applied to the sum of PVs before adding cash and other non-operating assets;
  - the "g ≤ 0 → terminal reinvestment 0" rule.

### Gaps
- I did not document the "Stories to Numbers", "Synthetic rating" (interest coverage → rating table) and "Input Stat Distributions" sheets in detail.
- The 2026 file contains a documentation inconsistency on the lag default (see section 3).
- I did not inspect a separate "Corona" variant (fcffsimpleginzuCorona.xlsx) or the full fcffginzu.xlsx, which have more switches.
