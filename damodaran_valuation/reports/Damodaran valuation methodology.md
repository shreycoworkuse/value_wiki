# Running Damodaran's valuation as an algorithm

Aswath Damodaran values a stock with a short list of drivers: **revenue growth, target operating margin, reinvestment (via a sales-to-capital ratio) and risk (a cost of capital plus a separate probability of failure)**. He feeds them into a fixed free-cash-flow-to-firm (FCFF) skeleton: **five years at the input growth rate, five years of linear fade, then a terminal value growing at the riskfree rate**. His free spreadsheet, `fcffsimpleginzu.xlsx`, encodes this skeleton exactly ([fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)).

Most of the procedure is already mechanical. Each step has a written rule:
- clean up the accounts (capitalize R&D, treat leases as debt, strip one-time items, normalize cyclical earnings, let the effective tax rate drift to the marginal rate, shelter income with NOLs);
- build the cost of capital from his annual January datasets (riskfree rate, implied equity risk premium, bottom-up unlevered industry betas, synthetic-rating default spreads, market-value weights);
- apply the terminal rules (growth ≤ riskfree rate, reinvestment = g/ROIC, ROIC = cost of capital, cost of capital = riskfree rate + mature ERP);
- bridge to equity per share (subtract debt and minority interests, add cash and cross holdings, subtract option value, divide by basic shares plus RSUs).

Judgment is unavoidable at about a dozen points, the "story" inputs. Damodaran himself expresses these as **percentiles of cross-sectional distributions he publishes** (for example "top decile" cost of capital or "75th percentile" margin). That makes it possible to give every judgment point a mechanical default, and the report below does so.

Two caveats frame expectations. First, he regards multiples as **pricing, not valuation**: they are a cross-check, best run as regressions of multiples on fundamentals ([relintro.pdf](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/relintro.pdf)). Second, the academic record says even good DCF models land within ±15% of price only about half the time.

## The story collapses into four numbers inside a fixed ten-year skeleton

Damodaran describes valuation as "a bridge between stories and numbers, where every story becomes a number in the valuation and every number in a valuation has a story behind it." His sequence has five steps ([Narrative and Numbers, 2017](https://aswathdamodaran.blogspot.com/2017/01/narrative-and-numbers-how-number.html)):
1. Tell a story.
2. Run the story through a reality check.
3. Convert the story into inputs.
4. Value the company.
5. Keep a feedback loop open.

The reality check is his **"3P test"**: "Not everything that is possible is plausible, and not all plausible opportunities make the transition to the probable" ([Possible, Plausible and Probable](https://aswathdamodaran.blogspot.com/2014/07/possible-plausible-and-probable-big.html)). The inputs are deliberately few. "My intrinsic valuation models are parsimonious, built around revenue growth, profit margins and reinvestment" ([Nvidia, Sep 2024](https://aswathdamodaran.blogspot.com/2024/09/the-expectations-game-aftermath-of.html)). Risk enters as a fourth driver ([NVIDIA, Jun 2023](https://aswathdamodaran.blogspot.com/2023/06/ais-winners-losers-and-wannabes-nvidia.html)).

He also enforces **internal consistency** between story and numbers. A niche, high-margin story cannot carry mass-market revenues. On Tesla, a niche story justifying higher margins "would be incompatible with it having revenues of $400 billion" ([Tesla, Jan 2023](https://aswathdamodaran.blogspot.com/2023/01/tesla-in-2023-return-to-reality-start.html)). He also criticizes analysts who raise growth "holding all else constant" to reach a target value ([META Lesson 3](https://aswathdamodaran.blogspot.com/2022/11/meta-lesson-3-tell-me-story.html)).

### Choose the cash flow before anything else

His class slides give explicit switching rules between the three cash flows:

| Condition | Model |
|---|---|
| Leverage stable, and equity is being valued | FCFE |
| Leverage "too high or too low" and expected to change, leverage information partial, and "all other cases" | Firm valuation (FCFF) |

Source: [Session 10, slide 211](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session10slides.pdf).

The dividend discount model (DDM) applies in two situations:
- firms whose dividends plus buybacks stay close to FCFE over an extended period;
- banks and financial-service firms, where FCFE is hard to estimate.

The quantitative rule: **"if dividends are less than 80% of FCFE or dividends are greater than 110% of FCFE over a 5-year period, use the FCFE model"** ([slide 212](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session10slides.pdf)).

Currency and inflation must match the discount rate. Cash flows and the riskfree rate must be in the same currency. **If inflation exceeds 10%, switch to real cash flows**; below that, stay nominal ([slide 213](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session10slides.pdf)).

The growth-pattern rules on slide 214 are:
- **Stable-growth model:** the firm grows at or below the economy's rate.
- **Two-stage model:** moderate growth, "≤ Overall growth rate + 10%".
- **Three-stage or n-stage model:** growth more than 10 points above the economy, or high barriers to entry.

Source: [slide 214](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session10slides.pdf).

In practice, his Ginzu hard-wires the n-stage version for every firm. A firm that is already mature simply gets inputs that make the fade trivial. **The deterministic default is therefore FCFF in the Ginzu skeleton.** Branch to FCFE or DDM only under the conditions above.

The core formulas, quoted from his survey paper and slides:

```
FCFF = EBIT(1 − t) − (CapEx − Depreciation) − ΔNon-cash working capital
FCFE = Net income − (CapEx − Dep) − ΔNon-cash WC + (New debt issued − Debt repaid)
FCFE (stable leverage, DR = debt/capital) = NI − (1 − DR)(CapEx − Dep) − (1 − DR)(ΔWC)
Value of operating assets = Σ FCFF_t/(1+WACC)^t + [FCFF_{n+1}/(WACC − g_n)]/(1+WACC)^n
```

Sources: [Survey paper](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/valuesurvey.pdf); [Session 8, slides 149–154](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session8slides.pdf).

The Ginzu skips the CapEx/depreciation/working-capital build entirely. Reinvestment is **ΔRevenue ÷ sales-to-capital**, and FCFF_t = EBIT_t(1−t_t) − Reinvestment_t ([fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx), Valuation output rows 7–9). The FCFE and dividend versions are separate files, `fcfeginzu.xls` and `divginzu.xls`. He calls the latter "your best choice if you are analyzing financial service" firms ([spreadsheets page](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/spreadsh.htm)).

### The skeleton, cell by cell

The 2026 Ginzu (Almarai example, valuation date 1 Feb 2026) fixes the timeline below. It requires Excel's iterative calculation, because the option-dilution adjustment is circular ([fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)).

| Period | Revenue growth | Operating margin | Tax rate | Cost of capital | Reinvestment |
|---|---|---|---|---|---|
| Year 1 | Input g₁ | Input m₁ (example = current) | Effective | Initial WACC | ΔRev/S2C₁₋₅ |
| Years 2–5 | Input g₂₋₅ (compounded) | Linear to target by convergence year N (example N = 5) | Effective | Initial WACC | ΔRev/S2C₁₋₅ |
| Years 6–10 | Linear fade from g₅ to g_terminal | Target | Linear step to marginal | Linear step to terminal WACC | ΔRev/S2C₆₋₁₀ |
| Terminal (yr 11) | g = riskfree rate | Year-10 margin | Marginal | Riskfree + mature ERP | (g/ROIC_terminal) × NOPAT₁₁ |

Every later section fills in one column of this table.

## Step 1: clean the base year before forecasting anything

Damodaran's clean-up chain is **Update → Normalize → Cleanse** ([Session 7, slide 118](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session7slides.pdf)):
- **Update:** use trailing-twelve-month (LTM) numbers.
- **Normalize:** adjust abnormal or cyclical earnings.
- **Cleanse:** move financial expenses (leases) and capital expenses (R&D) out of operating expenses, and strip one-offs.

His definitions drive every classification:
- A **financial expense** is "any commitment that is tax deductible that you have to meet no matter what your operating results."
- A **capital expense** is "any expense that is expected to generate benefits over multiple periods."

Source: [slide 120](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session7slides.pdf).

The Ginzu's base year is "Most Recent 12 months." Last-year revenue growth is annualized as (LTM revenue / last 10-K revenue)^(1/years since 10-K) − 1 ([fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx), Input I25).

### R&D capitalization uses a straight-line research asset

Pick an amortizable life N between 2 and 10 years; the Ginzu caps it at ten. Then:

```
Research asset    = Σ_{k=0..N} R&D_{−k} × (N − k)/N        (current year counts fully)
Amortization      = Σ_{k=1..N} R&D_{−k}/N
Adjusted EBIT     = Reported EBIT + R&D_current − Amortization
Invested capital += Research asset
```

Sources: [Session 8, slide 129](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session8slides.pdf); [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx), "R& D converter".

The deterministic life comes from the spreadsheet's own industry lookup table:

| Life | Industries (Ginzu lookup) |
|---|---|
| 2 years | Retail, restaurants, grocery, banks, financial services, advertising |
| 3 years | Software, internet, apparel, beverages, entertainment, household products, insurance, medical services |
| 5 years | Semiconductors, electronics, computers, auto parts, oilfield services, metals and mining, telecom services |
| 10 years | Pharma ("Drug"), aerospace and defense, autos, chemicals, machinery, utilities, telecom equipment |

Source: [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx), rows 42–141.

The logic behind the lives is time to payoff. Pharma is long because "FDA approval can take as long as a decade," and tech is short ([R&D paper](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/R&D.pdf)).

**Convention conflict to resolve once.** His slides add back the tax benefit of expensing: Adjusted EBIT(1−t) = EBIT(1−t) after capitalization + (R&D − amortization) × t. In the SAP example, FCFF is unchanged by capitalization ([slide 131](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session8slides.pdf)). The Ginzu computes that tax effect in cell D40, but no formula in the workbook references it. It simply taxes the adjusted EBIT. **Default: follow the Ginzu**, which is what his published valuations run on, and record the choice.

### Leases are debt; never count them twice

His classic conversion discounts each lease commitment at the **pre-tax cost of debt**. It then adds back the lease expense and subtracts depreciation on the lease asset ([Session 7, slide 122](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session7slides.pdf)). In the Ginzu converter:
- Years 1–5 are discounted individually.
- The "6 and beyond" lump is spread over n = ROUND(lump / average(years 1–5)) years.
- Depreciation = lease debt / (5 + n).
- The EBIT adjustment = current lease expense − depreciation ([fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)).

Since IFRS 16 and ASC 842 (2019), the 2026 Ginzu lets you put the accounting lease liability into debt "if you trust the accounting calculations." It warns that switching the converter on while also including accounting lease debt will "double count." The converter switch defaults to **"No"** ([fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)).

He has reasons for distrust. In 2020 he found his own lease-debt estimates were **about 60% higher in aggregate than the accounting numbers** for non-financial firms ([Data Update 7, 2020](https://aswathdamodaran.blogspot.com/2020/03/data-update-7-for-2020-debt-delusions.html)).

**Default:**
- After 2019: use the reported lease liability as debt and keep the converter off.
- Before 2019, or for a filer without capitalized leases: run the converter.

### One-offs, normalization, taxes and NOLs

His treatment of abnormal or negative earnings is a lookup table ([Session 8, slide 135](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session8slides.pdf)):

| Cause | Fix |
|---|---|
| One-time charge | Add back the one-time expense |
| Commodity or economic cycle | Use earnings across the cycle as normalized earnings |
| Young company | Target the margin that mature companies in the business earn |
| Structural problems | Move toward the industry average margin over time |

Slide 134 lists malfeasance warning signals: unspecified income sources, sudden drops in SG&A or R&D as a share of revenue, frequent restatements, and accruals running ahead of cash earnings.

Taxes follow a fixed path:
- Years 1–5 use the effective rate.
- Years 6–10 step linearly to the marginal rate: t_y = t_{y−1} + (t_marginal − t_5)/5.
- The terminal year uses the marginal rate.
- The marginal rate is **the statutory rate of the country of domicile**.
- For money-losing firms or negative effective rates, enter the marginal rate as the effective rate, not zero.
- Keep a low effective rate permanently only if it is structural (revenue from low-tax locales), not deferral.

Sources: [Session 8, slide 138](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session8slides.pdf); [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx).

The Ginzu's NOL logic in each forecast year t (t_t is that year's tax rate):

```
NOL_t = NOL_{t−1} − EBIT_t                                       (EBIT_t < 0: the NOL grows)
NOL_t = max(NOL_{t−1} − EBIT_t, 0)                               (EBIT_t ≥ 0: income uses up the NOL)
EBIT(1−t)_t = EBIT_t                                             if EBIT_t ≤ 0 or EBIT_t < NOL_{t−1}
EBIT(1−t)_t = EBIT_t − (EBIT_t − NOL_{t−1}) × t_t                otherwise
```

The terminal year is taxed at the full marginal rate with no NOL shield ([fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)).

## Step 2: build the discount rate from point-in-time datasets

Damodaran publishes the inputs for a cost of capital every January. Archived copies make a historical, look-ahead-free reconstruction possible, provided you respect one dating convention. **An archive file with suffix YY holds data compiled at the start of year YY+1**:
- `betas08.xls` is the January 2009 data, linked as "1/09."
- `wacc16.xls` says "Date updated: 2017-01-05."

The archive page itself says "the 1/14 link will take you to the dataset compiled on January 1, 2014" ([dataarchived.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/dataarchived.html)). Likewise, the histimpl.xls row labelled "2008" holds **end-of-2008 values**, the inputs for valuations at the start of 2009. That file is deliberately not revised afterward: "I would not have had access to them at the end of the year" ([histimpl.xls](https://pages.stern.nyu.edu/~adamodar/pc/datasets/histimpl.xls)).

### Riskfree rate

For US-dollar valuations the riskfree rate is the **10-year Treasury yield on the valuation date**. The wacc archives match the histimpl year-end T-bond rates exactly (for example 2.21% for January 2009 and 4.58% for January 2025).

The rule changed after Moody's downgraded the US to Aa1 on 16 May 2025. From the January 2026 data he subtracts the Aa1 default spread: **4.18% − 0.23% = 3.95%**. ERPbymonth.xlsx carries a "$ Riskfree Rate" column from October 2025 ([ERPJan26.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/implprem/ERPJan26.xlsx); [ERPbymonth.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/implprem/ERPbymonth.xlsx)).

For other currencies, the riskfree rate is the local government bond rate cleaned of the sovereign's default spread (Ginzu cell B34). To convert a dollar cost of capital, he adds the inflation differential. His India example adds **1.76% = 4.00% − 2.24%** ([Data Update 5, 2026](https://aswathdamodaran.blogspot.com/2026/02/data-update-5-for-2026-risk-and-hurdle.html)).

**Default:**
- Dates before 16 May 2025: use the raw T-bond rate.
- Later dates: use T-bond minus 0.23%.
- In a long backtest it is internally consistent to keep the raw T-bond rate throughout, paired with the T-bond-based ERP. Damodaran does this himself for historical comparisons ([Data Update 2, 2026](https://aswathdamodaran.blogspot.com/2026/01/data-update-2-for-2026-equities-get.html)).

### Equity risk premium

He uses a **market-implied ERP** for the S&P 500, not a historical average. It is the internal rate of return that equates the index level to these cash flows:
- the base cash flow is trailing-12-month dividends plus buybacks;
- that cash flow grows for five years at the analysts' top-down earnings growth;
- after year 5 it grows at a rate equal to the T-bond yield.

The ERP is that IRR minus the riskfree rate. In January 2026 the inputs were an index level of 6,845.5, a cash flow of 198.99 and growth of 10.5%. They gave an expected return of 8.41%, so **ERP = 4.23% over the T-bond, or 4.46% over the adjusted 3.95%** ([ERPJan26.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/implprem/ERPJan26.xlsx)). He calls it "entirely a market-driven number and … model-agnostic" ([Data Update 2, 2026](https://aswathdamodaran.blogspot.com/2026/01/data-update-2-for-2026-equities-get.html)).

The ERP he actually used in each January cost-of-capital file:

| Data as of | Riskfree | ERP used | Total-market WACC |
|---|---|---|---|
| Jan 2009 | 2.21% | 6.00% | 7.70% |
| Jan 2013 | 1.76% | 5.80% | 6.80% |
| Jan 2017 | 2.45% | 5.69% | 5.75% |
| Jan 2021 | 0.93% | 4.72% | 4.34% |
| Jan 2023 | 3.88% | 5.94% | 8.44% |
| Jan 2025 | 4.58% | 4.33% | 7.63% |
| Jan 2026 | 3.95% | 4.46% | 6.96% |

Source: [archives/waccYY.xls](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/dataarchived.html); [wacc.xls](https://pages.stern.nyu.edu/~adamodar/pc/datasets/wacc.xls).

These used values diverge from histimpl in a few years, for example Jan 2009 at 6.00% against 6.43% and Jan 2016 at 6.00% against 6.12%. The early monthly series also disagrees with both, for example 7.32% against 6.01% in January 2012 ([ERPbymonth.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/implprem/ERPbymonth.xlsx)).

**Default:**
- Start-of-year valuations: use the ERP in that vintage's wacc file, since it is what he used.
- Mid-year dates: use ERPbymonth "ERP (T12m)" for the start of the month.
- Fix one series as canonical before any backtest.

For foreign exposure, total ERP = mature ERP + country risk premium. The CRP is the sovereign default spread scaled by relative equity-to-bond volatility, weighted by where the company earns revenue ([ctryprem.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/datasets/ctryprem.xlsx)). Country files are archived as `ctrypremYY`, with the same YY+1 dating ([dataarchived.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/dataarchived.html)). His lambda (company-specific country exposure) approach was not verified in a primary source here. **Default: use revenue-weighted ERPs.**

### Beta: bottom-up, unlevered, cash-corrected, relevered

He does not use the company's own regression beta. Starting from his industry file, betas.xls:
1. Take the industry average of firm regression betas. Each firm's beta weights 2-year weekly betas at 2/3 and 5-year weekly betas at 1/3.
2. Unlever with the industry's aggregate market D/E, leases included: βU = β / (1 + (1 − t)·D/E).
3. Correct for cash, which has a beta of zero: βU,cash = βU / (1 − Cash/Firm value).
4. Relever with the company's own market D/E and marginal tax rate: βL = βU·(1 + (1 − t)·D/E).
5. For multi-business firms, take a revenue- or value-weighted average of the business unlevered betas.

Source: [betas.xls](https://pages.stern.nyu.edu/~adamodar/pc/datasets/betas.xls).

The Ginzu worked example: 0.4694 × (1 + 0.75 × 39,954/311,888) = **0.5145** ([fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)).

Archives (`betasYY.xls`) exist from January 1999. Industry categories changed: about 98 Value Line-style names until the 2012 vintage, 94 from 2013 onward. The company-to-industry map (`indname.xls`) is published **only for the current year** ([dataarchived.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/dataarchived.html)). A historical implementation must therefore build its own SIC/GICS crosswalk.

### Cost of debt and weights

The cost of debt comes from a **synthetic rating based on interest coverage**:
1. Interest coverage = EBIT / interest expense, both lease-adjusted from 2019. He calls it "the financial ratio that best explains differences in bond ratings" ([Data Update 7, 2026](https://aswathdamodaran.blogspot.com/2026/02/data-update-7-for-2026-debt-and-taxes.html)).
2. Map coverage to a rating and default spread using the table for the firm's size.
3. Pre-tax Kd = riskfree rate + spread.
4. After-tax Kd = Kd × (1 − marginal tax rate).

Selected rows of the January 2026 tables:

| Rating | Spread | Coverage floor, large firms (≥ $5bn) | Coverage floor, small/risky (< $5bn) |
|---|---|---|---|
| Aaa/AAA | 0.40% | > 8.5 | > 12.5 |
| A2/A | 0.78% | > 4.25 | > 6.0 |
| Baa2/BBB | 1.11% | > 2.5 | > 4.0 |
| Ba2/BB | 1.84% | > 2.0 | > 3.0 |
| B2/B | 3.21% | > 1.5 | > 2.0 |
| Caa/CCC | 8.85% | > 0.8 | > 1.25 |
| D2/D | 19.00% | ≤ 0.2 | ≤ 0.5 |

Source: [ratings.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/ratings.html); [ratings.xls](https://pages.stern.nyu.edu/~adamodar/pc/ratings.xls).

Financial-service firms use a separate, lower coverage scale ([ratings.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/ratings.html)). An actual rating, if one exists, overrides the synthetic rating in his worksheet.

**A historical gap:** the ratings table is not archived. For past years, use the industry cost of debt or the standard-deviation-based spread lookup stored in each `waccYY.xls` ([dataarchived.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/dataarchived.html)).

Weights are market values. Equity is market capitalization. For debt, the Ginzu converts book interest-bearing debt to market value as a bond: interest as a coupon over the average maturity, plus face value, discounted at the pre-tax Kd. Lease debt is then added. The resulting cost of capital is:

```
WACC = Ke·E/(D+E) + Kd(1 − t_marginal)·D/(D+E),   with   Ke = Rf + βL × ERP
```

Source: [wacc.xls](https://pages.stern.nyu.edu/~adamodar/pc/datasets/wacc.xls).

### Sanity bounds from his cost-of-capital distribution

He frequently skips the detailed build and uses either the **industry average WACC** or a **percentile of the cross-sectional distribution**. The Ginzu offers four routes: direct input, detailed calculation, industry average, and market distribution.

The January 2026 US-dollar distribution:

| Region | 10th percentile | Median | 90th percentile |
|---|---|---|---|
| US | 5.26% | 7.79% | 9.88% |
| Global | 6.28% | 8.65% | 11.66% |

Source: [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx).

He says a US dollar WACC of 14% "goes on my suspect list, since that is well above the 90th percentile." He would start a small, newly listed global AI firm at **11.66% (global 90th percentile) and move it toward 8.65% (median)** ([Data Update 5, 2026](https://aswathdamodaran.blogspot.com/2026/02/data-update-5-for-2026-risk-and-hurdle.html)). To move a percentile to another date, add the change in riskfree rate.

Do not over-engineer this step. Damodaran stresses that "changing my assumptions about risk premiums, betas or debt ratios has a much smaller effect" than changing cash-flow assumptions ([Zomato IPO](https://aswathdamodaran.blogspot.com/2021/07/the-zomato-ipo-bet-on-big-markets-and.html)).

## Step 3: forecast, close with a disciplined terminal value, bridge to per-share value

### Growth comes from fundamentals when they are stable, top-down when they are not

When margins and returns are stable, growth must be earned through reinvestment:

```
g(EBIT) = Reinvestment rate × ROC
Reinvestment rate = (Net CapEx + ΔWC) / EBIT(1 − t)
ROC = EBIT(1 − t) / (BV debt + BV equity − cash)
```

Source: [Session 10, slide 183](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session10slides.pdf).

When ROC or margins are changing, "you are better off not using any of the sustainable growth equations" ([slide 186](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session10slides.pdf)). Use the top-down route instead:
1. Total market × market share gives revenues, with growth decreasing as the firm scales.
2. Move the margin from the current level toward a target margin.
3. Derive reinvestment from a sales-to-capital ratio.

Source: [slide 189](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session10slides.pdf).

The Ginzu paths, exactly as the formulas compute them ([fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)):

```
Revenue:   g_1 = B26;  g_2..g_5 = B28;  g_y = g_5 − ((g_5 − g_T)/5)·(y − 5) for y = 6..10
Margin:    m_y = target − ((target − m_1)/N)·(N − y) for y ≤ N;  m_y = target for y > N
Reinvest:  R_t = (Rev_{t+1} − Rev_t)/S2C_t           (one-year lag: this year's capital funds next year's sales)
Capital:   IC_0 = BV equity + BV debt − cash (+ lease debt) (+ research asset);  IC_t = IC_{t−1} + R_t
ROIC_t = EBIT(1−t)_t / IC_{t−1}
```

**A documentation conflict.** Comments in cells B56 and B57 claim the default lag is zero. The A55 text and the actual formulas implement a one-year lag. **Reproduce the formulas**, not the comment.

Note that growth during years 1–10 is an input and ROIC is an output. The Diagnostics sheet therefore asks you to check four things:
- year-10 revenue against total market size (the implied market share);
- year-10 ROIC against the industry;
- margins against industry unit economics;
- whether a high sales-to-capital ratio reflects real excess capacity.

Source: [fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx). His overarching warning: "It is not growth per se that creates value but growth with excess returns" ([Session 11, slide 204](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session11slides.pdf)).

### Terminal value: four firm rules and one override

**Rule 1: stable growth ≤ the riskfree rate.** "I use a simpler and more easily observable number as a cap on stable growth: the risk free rate." He allows at most one point above it ([Myth 5.2](https://aswathdamodaran.blogspot.com/2016/11/myth-52-as-g-rto-infinity-and-beyond.html)). The Ginzu default sets g = rf, and it warns that entering g "significantly (more than 1%) higher than the risk free rate will render your valuation close to useless." Growth may be negative for declining firms ([fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)).

**Rule 2: terminal reinvestment = g / ROIC_terminal.** Ignoring this is a classic error. His Myth 5.3 example shows that simply growing year-5 FCFF yields "only $605 million, about half of the (right) value" ([Myth 5.3](https://aswathdamodaran.blogspot.com/2016/11/myth-53-growth-is-good-more-growth-is.html)). Terminal value is invariant to g when ROIC equals the cost of capital ([Session 11, slide 205](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session11slides.pdf)).

**Rule 3: ROIC_terminal = terminal cost of capital by default**, "assuming that whatever competitive advantages you have today will fade over time" ([fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)). He acknowledges that excess returns "seem to persist for very long time periods" ([slide 206](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session11slides.pdf)). He has used overrides such as **9% for Comcast/TWC** and **10% for Groupon** ([Comcast](https://aswathdamodaran.blogspot.com/2014/02/comcast-bids-for-time-warner-cable.html); [Groupon](https://aswathdamodaran.blogspot.com/2011/11/are-you-ready-to-value-groupon.html)).

**Rule 4: terminal WACC = riskfree rate + mature-market ERP**, the cost of capital of an average-risk mature firm. The initial WACC holds for years 1–5 and then steps down linearly: WACC_y = WACC_{y−1} − (WACC_5 − WACC_T)/5. Discount factors cumulate year by year: DF_y = DF_{y−1}/(1 + WACC_y). In the 2026 example the path is 7.06% → 7.41% … → 8.81% = 4.58% + 4.23%.

One label is stale. The label still reads "riskfree rate + 4.5%", but the formula uses the live mature-ERP cell, 4.23% in 2026 ([fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)). **Use the formula.**

The terminal calculation:

```
Rev_11 = Rev_10 (1 + g);   EBIT_11 = Rev_11 × m_10;   NOPAT_11 = EBIT_11 (1 − t_marginal)
Reinv_11 = (g / ROIC_T) × NOPAT_11      (Ginzu: 0 if g ≤ 0)
TV_10 = (NOPAT_11 − Reinv_11) / (WACC_T − g);   PV(TV) = TV_10 × DF_10
```

**An edge-case inconsistency to flag.** In his Heineken slide, negative euro growth (−0.5%) produces a negative reinvestment rate (−10%). The Ginzu instead floors terminal reinvestment at zero when g ≤ 0 ([slide 203](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session11slides.pdf)). **Default: Ginzu floor.** Alternatively, allow negative reinvestment for explicitly shrinking firms, and document which you chose.

Two other terminal methods are ruled in or out explicitly. Liquidation value suits businesses built around a key person or a time-limited advantage. Exit multiples are "Never appropriate in an intrinsic valuation" ([slide 199](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session11slides.pdf)).

### Failure risk lives outside the discount rate

```
Value of operating assets = PV(going concern) × (1 − p) + Distress proceeds × p
```

Distress proceeds are either:
- a percentage of book capital (BV equity + BV debt), or
- a percentage of the going-concern value.

The Ginzu default is p = 0. The example override is p = 12% with proceeds at 50% of value. His guidance: tie proceeds to value for young growth firms, and to book for distressed firms with assets in place. Proceeds "may well be zero for a young growth company with no tangible assets" ([fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)).

He refuses to fold failure into the discount rate, and he quantifies the alternative: for Anthropic, you would need "a cost of capital of about 11%" to arrive at his value ([Anthropic Feedback Loop](https://aswathdamodaran.blogspot.com/2026/11/the-anthropic-feedback-loop-cost-of.html)).

The Ginzu's Failure Rate sheet estimates p from cumulative default probabilities by rating (BB ≈ 11.78% over 10 years in the sheet) or from failure rates by firm age. His distress paper uses Altman's 10-year cumulative rates ([NewDistress.pdf](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/NewDistress.pdf)):

| Rating | 10-year cumulative default probability |
|---|---|
| BBB | 7.54% |
| BB | 19.63% |
| B | 36.80% |
| CCC | 59.02% |

### From operating assets to value per share

The Ginzu bridge ([fcffsimpleginzu.xlsx](https://pages.stern.nyu.edu/~adamodar/pc/fcffsimpleginzu.xlsx)):

```
Equity = Operating assets (failure-adjusted) − Debt (incl. lease debt) − Minority interests
         + Cash (− trapped-cash tax or mistrust haircut) + Cross holdings / non-operating assets
Common equity = Equity − Value of employee options (dilution-adjusted Black-Scholes)
Value per share = Common equity / (Basic shares + RSUs)
```

The survey paper also subtracts **unfunded pension and health-care obligations** ([valuesurvey.pdf](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/valuesurvey.pdf)). The Ginzu has no line for these, so add them to debt.

Options are valued at their average strike and maturity, counting "vested and non vested, in the money and out," with a dilution-adjusted stock price. He rejects the treasury-stock method because it "fails to consider the time premium" ([Session 13, slides 243–248](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session13slides.pdf)). Future stock grants are an operating expense, not a share-count adjustment: earnings are "after stock based compensation expenses (don't fall for the 'its not a cash expense' ploy)" ([Session 14, slide 293](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session14slides.pdf)).

Cash is added back at face value. The only reason to discount it is mistrust of management, not low returns ([Session 12](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session12slides.pdf)). Trapped cash defaults to "No," because US global taxation ended in 2017. Cross holdings should ideally be valued separately; otherwise, convert book values to market values.

**Never combine diluted shares with an option-value deduction.** That double counts the options.

## Step 0: route the company through a life-cycle and sector decision tree

Damodaran's life cycle has six stages: start-up, young growth, high growth, mature growth, mature stable, and decline. "Corporate age works surprisingly well as a proxy" for the stage. His operating-metric rule treats "high revenue growth, with low/negative profits and negative free cash flows" as young ([The Corporate Life Cycle, Aug 2024](https://aswathdamodaran.blogspot.com/2024/08/the-corporate-life-cycle-corporate.html)). The younger the firm, the more the story drives the numbers and the more pricing dominates market prices.

A mechanical classifier needs thresholds that his sources do not state. **Recommended default:**
1. Negative operating income and revenue growth above 20% → young.
2. Otherwise, revenue growth more than 10 points above riskfree → high growth. This mirrors the "+10%" stage rule.
3. Otherwise, positive margins and growth at or below riskfree + 3% → mature.
4. Otherwise, revenue shrinking over 3 years with margins falling → declining.
5. A distressed flag overrides any of the above: synthetic rating BB or below, or debt with negative EBIT.

The routing table below combines his stage advice with his special-case papers. It changes only the inputs named and keeps the Ginzu skeleton otherwise.

| Stage / sector | Model | Growth inputs | Target margin, S2C | Cost of capital | Failure / terminal | Sources |
|---|---|---|---|---|---|---|
| **Young / start-up** | FCFF Ginzu, top-down | Total market × share × revenue slice; growth decays as revenues scale | Margin of mature, successful peers (a percentile); S2C from industry or asset-light peers (he used 4–5 for platforms) | 90th percentile, fading to the median | p typically 5–20%, proceeds tied to value (0–50%) | [Uber 2014](https://aswathdamodaran.blogspot.com/2014/06/a-disruptive-cab-ride-to-riches-uber.html); [Spotify](https://aswathdamodaran.blogspot.com/2018/03/stream-on-ipo-valuation-of-spotify.html); [younggrowth.pdf](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/younggrowth.pdf) |
| **High growth** | FCFF Ginzu | Years 1–5 high, linear fade over years 6–10 | Target margin reached by about years 5–10; industry S2C | Industry average, fading to the market median | p = 0 if it has market access | [NVIDIA 2023](https://aswathdamodaran.blogspot.com/2023/06/ais-winners-losers-and-wannabes-nvidia.html) |
| **Mature** | FCFF (DDM only if payout is reliable) | Near-economy growth; historical CAGR | Current or historical-average margin | Near the median | ROIC = WACC at terminal | [Apple 2018](https://aswathdamodaran.blogspot.com/2018/09/apple-and-amazon-at-trillion-looking.html); [Nike/Coke](https://aswathdamodaran.blogspot.com/2024/10/just-do-it-brand-name-lessons-from.html) |
| **Declining** | FCFF with negative or low g | Revenue shrinking (Sears used −5%/yr) | Margins under pressure; the industry average is the structural fix | Industry | Max(going concern, liquidation); terminal g may be negative | [NewDistress.pdf](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/NewDistress.pdf); [Intel 2024](https://aswathdamodaran.blogspot.com/2024/09/dealing-with-aging-daignosing-intel.html) |
| **Distressed** | Going-concern DCF + distress blend | As above | As above | Synthetic rating sets Kd | p from rating default table; proceeds as % of book | [NewDistress.pdf](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/NewDistress.pdf) |
| **Cyclical / commodity** | FCFF on normalized numbers | Normalize, do not forecast cycles | Cycle-average margin (e.g. ~6% global autos, 1998–2008) or a long-run inflation-adjusted commodity price; also normalize ROC and reinvestment | Industry | Standard | [commodity.pdf](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/commodity.pdf) |
| **Banks / insurers** | Equity only: FCFE with reinvestment = regulatory capital, excess-return model, or DDM with payout = 1 − g/ROE | ROE path toward cost of equity | Book equity / regulatory capital | Cost of equity only | Undercapitalized → higher Ke | [Good (Bad) Banks](https://aswathdamodaran.blogspot.com/2023/05/good-bad-banks-and-good-bad-investments.html); [finfirm09.pdf](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/finfirm09.pdf) |
| **R&D / intangible-heavy** | Capitalize R&D first, then route by stage | — | R&D-adjusted margins and ROIC | — | — | [intangibles.pdf](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/intangibles.pdf) |

**Banks.** The excess-return model is:

```
Equity value = Current book equity + PV[(ROE − Ke) × Book equity]
```

In his Goldman Sachs example, book equity of $66.0bn and a −$8.2bn PV of excess returns gave **$125.29 per share against a $96.45 price** ([finfirm09.pdf](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/finfirm09.pdf)). For Deutsche Bank he set ROE to the **25th percentile of global banks** (5.85%) in year 5, rising to the 9.44% cost of equity by year 10 ([Deutsche Bank 2016](https://aswathdamodaran.blogspot.com/2016/10/deutsche-bank-greek-tragedy-at-german.html)). That is another percentile-anchored default.

**Commodity companies with committed dividends.** He has used a DDM. Aramco's promised $75bn per year was grown at 1% inflation and discounted at a rate benchmarked to REIT and royalty-trust investors ([Aramco IPO](https://aswathdamodaran.blogspot.com/2019/11/a-coming-out-party-for-worlds-most.html)).

**Gaps.** No REIT- or insurer-specific worked method surfaced in the sources reviewed.

## Every judgment point gets a percentile-anchored default

Damodaran's published valuations show a consistent habit: wherever judgment enters, he names an anchor from his own data. Examples:
- Tesla 2013: margin at the 95th percentile of autos.
- Spotify: sales-to-capital at the 90th percentile of global firms, cost of capital at the 80th percentile.
- Nvidia 2023: the semiconductor industry's 12.21% rather than its own 13.13% cost of capital, drifting to the 8.85% market average.
- Mag Seven 2024: costs of capital at 8.60–9.23%, clustered around the 8.60% US median.

Sources: [Tesla 2013](https://aswathdamodaran.blogspot.com/2013/09/valuation-of-week-1-tesla-test.html); [Spotify](https://aswathdamodaran.blogspot.com/2018/03/stream-on-ipo-valuation-of-spotify.html); [NVIDIA](https://aswathdamodaran.blogspot.com/2023/06/ais-winners-losers-and-wannabes-nvidia.html); [Seven Samurai 2024](https://aswathdamodaran.blogspot.com/2024/02/the-seven-samurai-how-big-tech-rescued.html).

His "no story" fallback, used on GE's businesses, was mechanical: sector cost of capital, five-year growth equal to the last five years' revenue growth, and margins normalized to the business's average ([GE End Game](https://aswathdamodaran.blogspot.com/2018/11/the-ge-end-game-bataan-death-march-or.html)). The registry below turns that habit into defaults.

The "source" column marks each default. **Damodaran's** means it is his stated rule or Ginzu default. **Ginzu example** means the shipped example file's link, which he expects users to override. **Recommended** means this report's codification of his practice where he gives no numeric rule.

| # | Judgment point | Default (runs mechanically) | Source |
|---|---|---|---|
| J1 | Life-cycle classification | Threshold rules in the decision-tree section | Recommended |
| J2 | Year-1 revenue growth | Consensus next-year revenue growth; else annualized LTM growth; clip to the industry interquartile range unless contracted backlog exists | Damodaran (guidance or contracts); clipping recommended |
| J3 | Years 2–5 growth | Firm's trailing 5-year revenue CAGR (his GE/Nike rule), clipped to the industry IQR. For young firms: total-market path, implied year-10 share ≤ the current leader's share | Damodaran (GE, Nike); clip recommended |
| J4 | Target operating margin | Mature: current margin, or the 5-year average if volatile. Growth or money-losing: industry median (R&D-adjusted), raised to the 75th percentile only for a demonstrable moat. Structural problems: industry average. Cyclical: cycle-average margin | Damodaran (slide 135; B29 note); percentile choice recommended |
| J5 | Margin convergence year | 5 | Ginzu example |
| J6 | Sales-to-capital | Global industry average for years 1–5 and 6–10; replace with the firm's marginal S2C if that has been stable for 3+ years | Ginzu example; override recommended |
| J7 | Initial cost of capital | Bottom-up build. Young firms: 90th percentile of the distribution | Damodaran |
| J8 | Terminal ROIC | = terminal WACC. Override only for documented durable advantage, capped at the industry median ROIC | Damodaran default; cap recommended |
| J9 | Probability of failure and proceeds | 0 if investment grade or with market access. Otherwise the 10-year cumulative default rate for the synthetic rating, proceeds at 50% of book (distressed) or of value (young) | Damodaran (rating table, Ginzu guidance); 50% from his Tesla/Spotify cases |
| J10 | R&D amortizable life | Ginzu industry lookup table | Damodaran |
| J11 | Lease treatment | Use the accounting lease liability post-2019; converter otherwise; never both | Damodaran (Ginzu B15/B17) |
| J12 | One-time items | Add back items flagged non-recurring that did not recur within the past 5 years; if they recur, treat them as operating | Recommended, from slide 133's test |
| J13 | Terminal growth | = riskfree rate (negative allowed for decline); never above rf + 1% | Damodaran |
| J14 | Normalized riskfree override | "No" ("My advice, in most cases is to leave this as no") | Damodaran |
| J15 | Trapped cash / cash mistrust | "No" | Damodaran |
| J16 | Minority interests | Book value (as the Ginzu does) | Ginzu; market-value treatment unverified |
| J17 | Industry mapping for historical dates | Map current SIC/GICS to his 94 categories; use a separate crosswalk before 2013 | Recommended (necessity) |

Judgment points J2–J4 and J9 are where his own errors concentrate. His June 2014 Uber valuation came to **$5.9bn of operating assets against a $17bn funding price**; he later called it "first and fatally flawed." The driver was a too-narrow total market, not the discount rate ([Uber 2014](https://aswathdamodaran.blogspot.com/2014/06/a-disruptive-cab-ride-to-riches-uber.html); [Uber IPO 2019](https://aswathdamodaran.blogspot.com/2019/04/ubers-coming-out-party-personal.html)). A mechanical implementation should therefore spend its verification budget on market size, margin and reinvestment. As noted in Step 2, the discount-rate details are second-order.

## Relative valuation checks the price, not the value

Damodaran's relative-valuation notes open with "Price ≠ Value" and "Much of what passes for valuation is pricing." He prescribes four steps ([relintro.pdf](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/relintro.pdf)):
1. **Define** the multiple consistently. The numerator and denominator must refer to the same claimholders.
2. **Describe** its cross-sectional distribution, rather than relying on rules of thumb.
3. **Analyze** the fundamentals that drive it.
4. **Apply** it to comparables while controlling for differences.

Every multiple is a compressed stable-growth DCF, so each has companion variables:

| Multiple | Stable-growth form | Companion fundamentals |
|---|---|---|
| PE | Payout × (1+g)/(r − g) | Growth, payout, risk |
| P/BV | (ROE − g)/(r − g) | ROE |
| EV/Sales | Operating margin × (1 − RIR)(1+g)/(WACC − g) | Operating margin |
| EV/EBIT(1−t) | (1+g)(1 − RIR)/(WACC − g) | Reinvestment rate |

RIR is the reinvestment rate. "The relationship between a fundamental… and a multiple… is seldom linear" ([relintro.pdf](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/relintro.pdf)). His screens look for mismatches, such as low P/BV with high ROE ([packet2.pdf](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/packet2.pdf)).

### The preferred control is a regression

"There is no reason why you cannot bring every firm in the market into your comparable firm list. The simplest way of controlling for differences is with a multiple regression" ([packet2.pdf](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/packet2.pdf)). He publishes market-wide regressions every January. The US 2026 versions, with inputs in decimals:
- **PE** = 13.12 + 10.52·Beta + 36.47·g_EPS + 8.46·Payout (**R² 38.7%**).
- **P/BV** = −0.79 − 0.47·g + 1.49·Beta + 20.90·ROE + 0.17·Payout (**R² 66.2%**).
- **EV/EBITDA** = 18.82 + 39.30·g − 0.20·DFR + 1.77·ROC (**R² 45.9%**).
- **EV/Sales:** R² only **24.1%**.

Source: [MReg26](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/MReg26.html).

Sector-level multiples come from pedata and vebitda (and psdata and pbvdata), again as of January ([pedata.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/pedata.html); [vebitda.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/vebitda.html)).

Choose the multiple by sector ([relintro.pdf](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/relintro.pdf)):

| Sector | Multiple |
|---|---|
| Cyclical manufacturing | PE on normalized earnings |
| Growth firms | PEG |
| Young loss-makers | Revenue multiples |
| Infrastructure | EV/EBITDA |
| REITs | P/CFE |
| Financial services | P/BV |
| Retail | Revenue multiples |

Within a sector, prefer the multiple with the highest R² against fundamentals, but he warns that the top R² "is not necessarily" the best estimate. He also warns against picking whichever multiple gives the value you want ([packet2.pdf](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/packet2.pdf)). He recommends running both a sector view and a market-wide view.

**The mechanical cross-check:**
1. Fix the sector multiple from the table above.
2. Compute a sector harmonic-mean multiple. Liu, Nissim and Thomas found the harmonic mean beats the mean and median ([SSRN 241266](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=241266)).
3. Compute the same-vintage regression-predicted multiple.
4. Multiply each by the company's scaling variable.
5. Report both alongside the DCF.

A large DCF-versus-relative gap is a prompt to recheck J3, J4 and J6. It is not a reason to average the numbers.

### How close to price "good" really is

Expect noise. Damodaran's own regressions leave most cross-sectional variation unexplained, and the academic literature sets modest benchmarks:
- Forward-earnings multiples land within ±15% of price for about half of firms ([Liu, Nissim & Thomas](https://onlinelibrary.wiley.com/doi/abs/10.1111/1475-679X.00042)).
- Kaplan and Ruback's DCFs of management forecasts came within 10% on average of transaction values ([NBER w4724](https://nber.org/papers/w4724)).
- Median absolute errors run about 30% for residual-income models and about 40% for FCF models on Value Line forecasts ([Olsson dissertation](https://ex.hhs.se/dissertations/221736-FULLTEXT01.pdf)).
- Only about a quarter of bankrupt-firm DCFs fell within 15% ([Gilson, Hotchkiss & Ruback](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=181990)).

These figures come from abstracts and secondary summaries, not verified tables.

Damodaran does not assume convergence of price to value. He asks whether there is a gap, whether it will close, and what will close it. His remedies are longer horizons and catalysts ([Price and value deck](https://pages.stern.nyu.edu/~adamodar/pdfiles/country/valueversuspriceShort2024.pdf)). In November 2026 he set an explicit buy point **about 30% below** his Nvidia value ([Nvidia, Nov 2026](https://aswathdamodaran.blogspot.com/2026/11/the-cost-of-human-frailty-nvidias.html)). That is a margin of safety sized to the uncertainty in the story inputs.

## Conclusion

The Damodaran procedure is more automatable than its storytelling reputation suggests. The skeleton, clean-up, discount rate, terminal rules and equity bridge are fully specified by his spreadsheet and slides. What remains is a small set of story inputs, and he habitually anchors those to percentiles of his own annual datasets. Codifying those anchors, as the judgment registry does, preserves his logic rather than replacing it.

The real implementation risks are mundane and easy to miss:
- the YY → YY+1 dating of archive files;
- the post-May-2025 change in the riskfree rate;
- the missing historical ratings tables and industry maps;
- documented-but-wrong spreadsheet comments (the reinvestment lag, the "+4.5%" label);
- the double count of accounting lease debt.

The second implication concerns evaluation. Because Damodaran treats the gap between value and price as partly mispricing, judging a mechanical Damodaran model by how closely it matches today's price misses half the question. A fair test pairs contemporaneous error, where ±15% for half the sample is already literature-grade, with whether ln(value/price) predicts subsequent returns. It should also report results separately by life-cycle stage, since his own misses concentrate in young firms whose total market he misjudged.
