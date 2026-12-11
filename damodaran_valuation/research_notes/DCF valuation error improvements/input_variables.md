# Forecast input variables and estimation methods for large-cap DCF (growth, margin, reinvestment, ROIC, mean reversion)

Context: mechanical Damodaran-style FCFF DCF, 105 US large caps, 2012-2023, values biased 20-30% low, median abs error ~45%. Research note on which inputs and estimation methods have evidence behind them.

Research limitation: during this session most full-text hosts (mckinsey.com, arxiv, the hosted Base Rate Book PDF copies) could not be reached from the sandbox, so many findings come from search-result abstracts and summaries rather than the primary text. Where an exact number was not confirmed, it is listed under Gaps rather than reported as fact. Hosts that must be allowed to verify: www.mckinsey.com, josephnoko.com (Base Rate Book PDF copy), ar5iv.arxiv.org, rogermontgomery.com.

## 1. Analyst consensus vs historical growth vs random walk: forecast accuracy

### Takeaway
Long-run earnings growth has essentially no persistence beyond chance. Historical-CAGR extrapolation (the current model) and analyst LTG forecasts are both weak predictors of growth beyond 1-2 years, and LTG forecasts are systematically optimistic. Sales growth persists somewhat more than earnings growth. Analysts beat random walk mainly at short horizons and for large, mature firms, which is this sample.

### Cited Findings
- Chan, Karceski & Lakonishok (JF 2003, 58(2):643-684; Compustat 1951-97): median growth in operating performance is close to GDP growth over the sample; only about 1 in 10 firms grows faster than 18%/yr over ten years; there is no persistence in long-term earnings growth beyond chance, and predictability is low even with many predictor variables; sales growth shows some persistence; IBES growth forecasts are overly optimistic and add little predictive power — [NBER w8282](https://www.nber.org/papers/W8282); [LSV copy](https://www.lsvasset.com/pdf/research-papers/Level+Persistence_of_Growth_Rates_FINAL.pdf)
- Morningstar summary of CKL: IBES LTG forecasts averaged 14.5%, about 5.5 percentage points above realized earnings growth (secondary figure, not checked against the paper's tables). A Verdad update for 1997-2022 again found little or no persistence in long-term earnings growth beyond chance — [Morningstar](https://www.morningstar.com/markets/what-stock-analysts-investors-are-getting-wrong-about-market)
- A later citing paper says LTG forecasts beat realized growth by roughly 7 pp per year on average (sample not clearly specified) — [search summary of citing literature, e.g. Lacina, Lee & Xu 2012](https://psc.ky.gov/pscecf/2012-00222/rateintervention@ag.ky.gov/10252012032043/Lacina,_Lee,_and_Xu_-_An_Evaluation_of_Financial_Analysts_and_Naive_Methods_in_Forecasting_Long_-_2012.pdf)
- Lacina, Lee & Xu (2012) restate CKL: analysts' long-term earnings growth forecasts "have little predictive value" — [Lacina, Lee & Xu 2012](https://psc.ky.gov/pscecf/2012-00222/rateintervention@ag.ky.gov/10252012032043/Lacina,_Lee,_and_Xu_-_An_Evaluation_of_Financial_Analysts_and_Naive_Methods_in_Forecasting_Long_-_2012.pdf)
- Bradshaw, Drake, Myers & Myers (Review of Accounting Studies 2012, 17(4):944-968): a simple random-walk EPS forecast beats analysts' forecasts at longer horizons, for smaller or younger firms, and when analysts predict large or negative EPS changes. The authors call the general claim that analysts are superior "incomplete and/or misleading" — [RePEc](https://ideas.repec.org/a/spr/reaccs/v17y2012i4d10.1007_s11142-012-9185-8.html); [2010 draft](https://psc.ky.gov/pscecf/2012-00221/rateintervention@ag.ky.gov/10252012c/Bradshaw_et_al,_A_reexam_of_Analysts_forecasts_relative_to_time_series_-_2010.pdf)
- Bordalo, Gennaioli, La Porta & Shleifer ("Diagnostic Expectations and Stock Returns", JF Dec 2019): with 20 more years of data, they confirm La Porta (1996). Stocks with the lowest LTG forecasts (bottom decile) outperform those with the highest. Analysts extrapolate strong past earnings growth, become too optimistic about high-LTG firms, and those firms show negative forecast errors. Overreaction plays out over about 3 years — [NBER w23863](https://www.nber.org/papers/w23863.pdf)
- Mauboussin: sales growth rates persist more than earnings growth rates — [GuruFocus summary of Mauboussin ROIC/reversion series](https://www.gurufocus.com/news/90665/roic-and-reversion-to-the-mean-part-2)

### Inferences
- A 5-year historical revenue CAGR for years 1-5 is close to a "persistence" assumption the evidence does not support. A shrunk estimate should do better: for example, weight the firm's history with a size-class base rate, or use consensus revenue for years 1-2 (analysts are more accurate at short horizons for large caps) and then fade to the base rate. Extrapolating a negative CAGR from deliberate refranchising (KO, MCD) is the opposite failure. Revenue declines that come from divestitures or refranchising should be treated as structural one-offs, not trends. Margins rose sharply at the same time, so an approach that forecasts operating income or margin explicitly would capture it.
- LTG is biased upward, so if consensus is used it should be haircut, or used only for 1-2 years of revenue, not 5-year EPS growth.
- The evidence shows growth inputs are noisy, but the model's error is mostly a *downward* bias. That suggests growth assumptions explain the dispersion (median absolute error) more than the bias. The bias more likely comes from the margin, reinvestment and terminal-ROIC assumptions (sections 3-5).

### Gaps
- Could not open CKL's tables to confirm the median nominal sales-growth figures by size decile, or to confirm the 14.5% number in the original.
- No source found that directly backtests DCF value accuracy using analyst revenue consensus vs historical CAGR for US large caps in the 2010s. This looks like an open empirical question the user's own backtest could answer.

## 2. Base rates for sales growth by size; speed of mean reversion in growth, ROIC and margins

### Takeaway
Profitability mean-reverts at about 38% per year on average (Fama-French 2000). Reversion is faster when profitability is below the mean or far from it. Extreme-quintile ROIC persists much more than the middle, and margin drives ROIC persistence more than turnover. Sales growth for very large firms converges toward GDP-like rates, and sustained mid-teens growth from a $50-100bn+ base is essentially unobserved.

### Cited Findings
- Fama & French (2000, Journal of Business 73(2):161-175): in a partial-adjustment model, profitability mean-reverts at about 38% per year. Reversion is faster when profitability is below its mean and when it is further from the mean in either direction, so it is nonlinear. Mean reversion in profitability makes earnings changes predictable — [RePEc](https://ideas.repec.org/a/ucp/jnlbus/v73y2000i2p161-75.html); [CXO summary (~40%/yr, avg 2,304 firms 1964-95)](https://www.cxoadvisory.com/fundamental-valuation/classic-research-mean-reversion-in-corporate-profitability/)
- Mauboussin & Callahan, *The Base Rate Book* (Credit Suisse, Sept 26 2016): sales-growth base rates are built from 11 reference classes by starting sales size. Year-to-year correlation of sales growth is low, so forecasts should start from base rates — [Base Rate Book (PDF copy)](https://josephnoko.com/wp-content/uploads/2024/04/The-Base-Rate-Book-Michael-Mauboussin.pdf); [Samvit Patel summary](https://samvitpatel.substack.com/p/base-rates-book)
- Secondary summary of the Base Rate Book: no company starting with $50bn (inflation-adjusted) of revenue reached sustained mid-teens growth. Another summary phrases it as no company with $100bn+ base-year sales — [The Smart Investor](https://thesmartinvestor.com.sg/?p=41175) (the two summaries disagree on the $50bn vs $100bn threshold)
- Mauboussin (2021 follow-up on intangibles): companies and industries with the highest intangible intensity show higher average growth and more dispersion — [MOI Global summary](https://moiglobal.com/a-world-of-accelerating-growth-202201/)
- Mauboussin ROIC persistence: 41% of top-quintile ROIC companies in 1997 were still in the top quintile nine years later, and 39% of bottom-quintile firms were still at the bottom. Serial correlation of ROIC is above 80% in the top and bottom quintiles (Q1, Q5), about 70% in Q2 and Q4, and about 60% in Q3. High-ROIC firms beat the median on NOPAT margin (2.4x) more than on capital turnover (1.9x), so margin is the main driver of persistent ROIC — [req.no summary](https://req.no/2022/03/roic-persistence); [GuruFocus series](https://www.gurufocus.com/news/90665/roic-and-reversion-to-the-mean-part-2); [Mauboussin "ROIC and the Investment Process"](https://eatonvance.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_roicandtheinvestmentprocess.pdf)
- Mauboussin: "companies that sustain high returns over time start with high returns"; factors that predict persistence beyond current level are few — [GuruFocus summary](https://www.gurufocus.com/news/90665/roic-and-reversion-to-the-mean-part-2)
- Amir et al.: persistence of core operating profit margin explains RNOA persistence more than asset-turnover persistence does — [Amir & Kama WP](https://en-coller.tau.ac.il/sites/coller-english.tau.ac.il/files/WP_13-2011_Amir_Kama.pdf)
- Nissim & Penman (2001, RAST 6(1):109-154) sort firms into ROE/RNOA deciles and track them for five years, documenting "long-run steady-state" ratio levels — [RePEc](https://ideas.repec.org/a/spr/reaccs/v6y2001i1d10.1023_a1011338221623.html); [Columbia WP](https://business.columbia.edu/sites/default/files-efs/pubfiles/1063/nissimpenmanratio.pdf)

### Inferences
- Firm-level spread persistence means reversion should target a firm-specific long-run level, or at most a partial move toward the industry, not the full industry mean. Fama-French's 38%/yr is toward the *cross-sectional* mean, yet extreme quintiles keep serial correlation above 0.8. That fits a model where each firm has its own long-run mean plus a transitory component. Fully converging a franchise firm's margin to the industry average by year 5 throws away the persistent part.
- A practical rule consistent with the evidence: target margin = w × firm's own 5-10 year average + (1 − w) × industry median, with w high (around 0.7-0.8) for firms in persistently high ROIC/margin quintiles. Converge at a speed of roughly 30-40% of the gap per year only for the transitory deviation from that firm-specific level. Below-mean firms should revert faster than above-mean firms (Fama-French asymmetry).
- For sales growth, use size-class base rates (Base Rate Book) as the prior, especially for firms with $50bn+ sales.

### Gaps
- Exact Base Rate Book percentiles (mean, standard deviation and share above 10%/20% of 3- and 5-year CAGR for the $50bn+ class) could not be retrieved because the PDF host was blocked. The user should pull them from the report, sales-growth chapter around pp. 19-27.
- Nissim-Penman's exact decile-transition numbers were not retrieved.
- No source here directly tests "industry mean vs firm mean" as the reversion target in a horse race. The inference above rests on quintile persistence.

## 3. ROIC persistence of high-return firms; terminal ROIC above WACC; value-driver formula

### Takeaway
High ROIC persists far more than high growth. McKinsey's long-run data show median ROIC for large US firms is stable at about 9%, and about half of firms with ROIC above 20% stay above 20% ten years later. Setting terminal ROIC (RONIC) = WACC for every firm conflicts with this evidence for moat firms and mechanically biases values low.

### Cited Findings
- McKinsey ("A long-term look at ROIC", 2006): the median ROIC of the 1965 top-500 cohort stayed at about 9% over 40 years, with the same pattern for the 1975, 1985 and 1995 cohorts. Firms with ROIC of 5-10% had a 40% chance of staying in that band ten years later. Firms with ROIC above 20% had a 50% chance of staying above 20% — [McKinsey](https://www.mckinsey.com/capabilities/strategy-and-corporate-finance/our-insights/a-long-term-look-at-roic)
- McKinsey: companies with high ROIC tend to keep that advantage, while high-growth companies rarely keep theirs — [McKinsey "Balancing ROIC and growth"](https://www.mckinsey.com/capabilities/strategy-and-corporate-finance/our-insights/balancing-roic-and-growth-to-build-value)
- Key value driver formula: Value = NOPAT₁ × (1 − g/RONIC) / (WACC − g). The term (1 − g/RONIC) is the share of NOPAT left as free cash flow after reinvestment — [summary](https://www.varsitytutors.com/practice/subjects/corporate-finance/lessons/value-drivers); McKinsey *Valuation* 7th ed. [O'Reilly](https://www.oreilly.com/library/view/valuation-7th-edition/9781119610885/)
- Jennergren's technical note: RONIC on growth projects can be lower than ROIC on existing operations. Continuing value can be split into existing operations (at ROIC) plus growth (at RONIC) — [HHS research](https://research.hhs.se/esploro/outputs/workingPaper/Value-Driver-Formulas-for-Continuing-Value/991001535499306056)
- Damodaran: in stable growth, reinvestment rate = g / stable-period ROC. When ROC is changing, there is an added growth component (positive if returns rise, negative if they fall) — [Damodaran valuation session 10 slides](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session10slides.pdf)

### Inferences
- RONIC = WACC only zeroes the value of *new* growth. In the user's model, the larger damage may be that terminal reinvestment is computed as g/WACC, which applies the low return to the *whole* NOPAT base. That overstates terminal reinvestment for firms whose existing capital earns 25-40%. Using the Jennergren/McKinsey split fixes this: existing capital keeps its ROIC with no reinvestment needed to sustain NOPAT, and only the increment earns RONIC. Alternatively, set terminal RONIC = firm's long-run ROIC faded partway toward WACC (e.g. WACC + 1/2 × current spread for top-quintile firms). Given the McKinsey 50% ten-year retention rate, this is a defensible base rate.
- Quick sensitivity: with g = 3%, WACC = 8% and RONIC = 8%, FCF/NOPAT = 62.5%. With RONIC = 20%, FCF/NOPAT = 85%. That is a 36% higher terminal value from this one assumption, the same order as the observed 20-30% downward bias.

### Gaps
- McKinsey's 7th-edition ROIC-decay charts (e.g. 15-year decay by starting quintile, median ROIC by industry 1963-2017+) could not be retrieved (host blocked). McKinsey's own recommended terminal RONIC guidance (in the book they suggest RONIC = WACC for competitive firms and RONIC = current ROIC for strong brands/patents) is recalled from the book and **not verified** in this session.

## 4. How to estimate reinvestment: marginal sales-to-capital, RONIC, intangibles, SBC, acquisitions

### Takeaway
Book invested capital understates the true capital of intangible-intensive firms (R&D and brand spending are expensed). That raises measured ROIC, but it also means reported "reinvestment" leaves out expensed investment. The fix is internal consistency: either capitalize intangibles in both NOPAT and capital, or keep book figures and estimate reinvestment from a *marginal* sales-to-capital ratio (change in revenue / change in invested capital over several years, including acquisitions). Average book sales-to-capital is usually lower than the marginal ratio for asset-light firms, which makes reinvestment too high.

### Cited Findings
- Damodaran's framework: choose a sales-to-capital ratio to generate reinvestment each year (reinvestment = Δrevenue / sales-to-capital), moving current margins toward a target margin. Industry averages serve as the benchmark — [Damodaran session 10 slides](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr22/session10slides.pdf)
- Damodaran on R&D: expensing R&D is inconsistent with its role as capital spending. Capitalize it with an amortizable life (typically 2-10 years), build a research asset, then recompute operating income and invested capital (SAP example: research asset about €2.9bn, 5-year life) — [Damodaran session 8 slides](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr23/session8slides.pdf); [Damodaran "Return measures" paper](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/returnmeasures.pdf)
- Damodaran: once book values reflect neither original investment nor market value, accounting returns become noisy. Expensing investment depresses early returns and inflates later ones — [returnmeasures.pdf](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/returnmeasures.pdf)
- Mauboussin's "ROIC and the Investment Process" treats R&D and part of non-R&D SG&A as intangible investment when computing adjusted ROIC — [Morgan Stanley/Eaton Vance PDF](https://eatonvance.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_roicandtheinvestmentprocess.pdf)
- McKinsey *Valuation* 7th ed. has a dedicated chapter (ch. 24) on "Measuring Performance in Capital-Light Businesses" — [O'Reilly](https://www.oreilly.com/library/view/valuation-7th-edition/9781119610885/c24.xhtml)

### Inferences
- In a large-cap backtest, a firm-specific *marginal* sales-to-capital ratio is likely to work better than an industry book-based average: Δrevenue over 5 years / Δ(net PP&E + NWC + acquired intangibles and goodwill) over the same 5 years, winsorized. Industry averages mix capital-heavy and asset-light business models (e.g. franchisors vs operators, KO after refranchising its bottlers).
- Consistency check: implied ROIC in the forecast = margin × (1 − t) × sales-to-capital. If that implied ROIC falls far below the firm's historical ROIC, reinvestment is overstated. A simple guardrail is to set sales-to-capital = target after-tax margin / target RONIC.
- SBC: treat it as an operating expense (it is real compensation) rather than adding it back. Do not also count dilution from future grants. Acquisitions: include them in reinvestment, or growth will be overstated relative to capital invested. These are standard Damodaran positions, but **no source was retrieved in this session**; see Gaps.

### Gaps
- No retrieved source quantifies how much average book sales-to-capital overstates reinvestment vs a marginal ratio for asset-light large caps.
- Damodaran's specific blog posts on SBC ("stock-based compensation" as expense) and acquisitions-as-reinvestment were not retrieved.
- Capex/D&A as a maintenance-capex proxy: no evidence on accuracy found.

## 5. Normalizing cyclical and commodity firms (energy, materials)

### Takeaway
Damodaran's recommended approach is to normalize *margins* (not earnings) over a full cycle and apply the average margin to current revenue. For commodity producers, also normalize the commodity price (an inflation-adjusted long-run average), and recognize that immediate normalization overstates value if the reversion will take several years.

### Cited Findings
- Damodaran (Little Book of Valuation, commodity value drivers): average over a period long enough to cover a full cycle; normalize commodity prices with an inflation-adjusted historical average; a normalized price brings in the analyst's own view — [Damodaran Little Book page](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/littlebook/commodityvaluedrivers.htm)
- Damodaran: average margins rather than earnings, and apply them to current revenue. Toyota 2009 example: normalized operating income = 2009 revenue × average operating margin 1998-2009. Averaging earnings understates normalized earnings for a firm whose revenue has grown. Normalizing current earnings assumes the reversion is instantaneous; if it takes several periods, the normalized-earnings value is too high — [Damodaran "More on normalizing earnings"](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valquestions/normearn.htm); [GuruFocus summary (5-10 yr window)](https://www.gurufocus.com/news/752576/valuation-how-to-value-cyclical-and-commodity-companies)
- McKinsey has a dedicated approach for cyclical firms (probability-weighted scenarios built around the cycle) — [McKinsey "How to value cyclical companies"](https://www.mckinsey.com/capabilities/strategy-and-corporate-finance/our-insights/how-to-value-cyclical-companies)

### Inferences
- For energy and materials in the backtest, replace "current margin → industry 3-year average margin" with a firm-specific average margin over 10 years or more (one full commodity cycle), applied to current revenue. Use the futures strip for years 1-2 of revenue if a pure commodity producer's price exposure can be identified. 2012-2023 contains a full oil cycle (2014-16 crash, 2020 negative prices, 2022 spike), so a 3-year industry window will be badly pro-cyclical.

### Gaps
- No academic evidence retrieved comparing strip-price vs historical-average vs spot inputs for valuation accuracy of energy firms.

## 6. What Damodaran says matters most, and how he picks inputs for mature firms

### Takeaway
Damodaran's FCFF framework reduces to four value drivers: revenue growth, target operating margin, sales-to-capital (reinvestment efficiency), and cost of capital/risk. In stable growth, reinvestment = g / ROC, and his practice ties the stable ROC to the firm's competitive advantage rather than mechanically to WACC.

### Cited Findings
- Damodaran's growth identity: growth = reinvestment rate × ROIC, where reinvestment rate = (net capex + ΔWC) / EBIT(1 − t). For firms with changing margins, current margin converges to a target margin and the sales-to-capital ratio generates reinvestment. Terminal reinvestment rate = stable g / stable ROC — [Damodaran session 10 slides](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr21/session10slides.pdf); [UG session 15](https://pages.stern.nyu.edu/~adamodar/podcasts/valUGspr20/session15slides.pdf)
- A third-party Damodaran-framework KO DCF reports that Coca-Cola's sales-to-invested-capital fell from 1.2 (2002) to 0.5 (2020), and assumes a stable 0.55 (implying about a 15% reinvestment rate). The fall is partly an acquisition and goodwill effect (e.g. the 2010 CCE bottler purchase), illustrating how book-based ratios move with M&A — [DCF Investing Substack](https://dcfinvesting.substack.com/p/coca-cola-the-decline-of-a-dividend)

### Inferences
- The user's model departs from Damodaran's own practice in two places that both bias value down: (a) the target margin is the industry average, whereas Damodaran picks a target margin from the firm's story and competitive position; (b) terminal ROIC = WACC for every firm, whereas Damodaran uses it as a default only when no sustainable competitive advantage is assumed.

### Gaps
- Damodaran's actual blog valuations of Coca-Cola, Exxon, McDonald's and similar firms (his chosen inputs) were not surfaced by search, and the blog host was not fetched. His statement that terminal ROIC can exceed WACC for firms with sustainable advantages (e.g. ROIC = WACC + a margin, or industry average) is recalled, **not verified** here.
- Damodaran's annual January industry datasets (margins, sales/capital, ROIC by industry at pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/) were not fetched; these are the natural point-in-time industry inputs, since archived by year.
