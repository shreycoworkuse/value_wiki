# Statistical, ML and Hybrid Approaches to Fundamental Valuation vs DCF (price-fit and return prediction)

Method note: page fetching was blocked by the session network (wrap.warwick.ac.uk, arxiv.org, auckland.ac.nz, agnosticinvesting.com could not be resolved). Every finding below comes from search-result abstracts or snippets of the cited pages, not from reading the full papers. Exact table values (for example the Bartram-Grinblatt R², or Geertsema-Lu error by multiple) could not be verified and are listed under Gaps.

Context for the reader: our mechanical FCFF DCF (105 US large caps, 2012-2023) has a median absolute log error (MdALE) of about 0.50 against market cap and is biased 20-30% low. Industry EV/Sales gets 0.36 and EV/EBITDA 0.34. The rank IC of V/P against 3-year excess returns is about 0.

---

## 1. Cross-sectional regression valuation (Damodaran market regressions, Bhojraj-Lee warranted multiples, RRV decomposition, Bartram-Grinblatt agnostic)

### Takeaway
Regressing multiples or market value on fundamentals is the standard way to make relative valuation "fundamentals-aware".
- **Damodaran's whole-market regressions** explain about 25-66% of cross-sectional variation in multiples, and the coefficients are unstable from year to year.
- **Bhojraj-Lee warranted multiples** pick better peers than industry or size matching.
- **Bartram-Grinblatt's agnostic regression** (market value on 28 accounting items) produces a mispricing signal worth 4-10% a year in risk-adjusted returns. The signal is partly absorbed by modern factor models.

### Cited Findings

**Damodaran market regressions (US)**
- January 2016 US PE regression: PE = 8.76 + 75.24 × g(EPS) + 19.73 × Payout – 4.08 × Beta, R² = 40.5%. The January 2015 version had R² = 35.5% and a much larger growth coefficient. — [Damodaran valuation session slides 2015](https://pages.stern.nyu.edu/~adamodar/podcasts/valspr15/valsession19.pdf); [Damodaran, othermults notes](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/othermults.pdf)
- US EV/Sales regressions on growth, operating margin, leverage and tax rate:
  - one release: R² = 24.1%, operating-margin coefficient 0.36 — [Damodaran Market Regressions page](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/MReg26.html)
  - an older release (after-tax operating margin, coefficient 0.198): R² = 41.2% — [Damodaran Regressions of Multiples (older)](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/MReg05.html)
- US PBV regressions with ROE: R² of 50.2% to 66.2%, depending on the release. — [othermults](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/othermults.pdf); [MReg26](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/MReg26.html)
- Damodaran himself cautions that multicollinearity among growth, risk and payout makes the coefficients unstable from period to period. The approach is "relative valuation across the entire market". — [Damodaran othermults](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/othermults.pdf); summary of these pages in search results
- His revenue-multiple chapters model EV/Sales as driven mainly by operating margin, growth, reinvestment and risk. — [Investment Valuation ch. 20, Revenue multiples](https://pages.stern.nyu.edu/~adamodar/pdfiles/val3ed/c20.pdf); [revmult.pdf](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/revmult.pdf)

**Bhojraj & Lee (2002), "Who Is My Peer?"**
- Published in Journal of Accounting Research 40(2):407-439.
- Builds a "warranted multiple" for each firm and selects peers as the firms with the closest warranted multiples.
- Tested on future EV/Sales and P/B; this peer selection gives "sharp improvements" over other peer-selection methods. — [IDEAS/RePEc](https://ideas.repec.org/a/bla/joares/v40y2002i2p407-439.html)
- A secondary source says the warranted multiples come from annual cross-sectional regressions of EV/S or P/B on eight explanatory variables over 1982-1998. — [EUR thesis citing B&L](https://thesis.eur.nl/pub/73192/617777.pdf) (secondary)
- A follow-on international "smart multiples" study by Bhojraj, Lee and Ng reports adjusted R² "typically more than double" that of industry-plus-size matching. This is a different study, not the 2002 paper. — [Ng 2003 Smart multiples](https://people.duke.edu/~charvey/Teaching/BA453_2006/Ng_2003_Smart_multiples.pdf)

**Rhodes-Kropf, Robinson & Viswanathan (2005), JFE 77(3):561-603**
- Decomposes log market-to-book into three parts:
  - firm-specific error: the deviation from the valuation implied by contemporaneous sector regression multiples
  - time-series sector error
  - long-run value-to-book
- Higher firm-specific error raises the probability of being an acquirer and of paying with stock. Cash targets have negative firm-specific error.
- — [ScienceDirect abstract](https://www.sciencedirect.com/science/article/abs/pii/S0304405X05000760); [Columbia copy](https://business.columbia.edu/sites/default/files-efs/pubfiles/1706/mergers_jfe_copyedit.pdf)
- A 2026 independent replication confirms the firm-specific-error result. The sector-error difference becomes statistically insignificant. — [dmurav replication](https://dmurav.com/replications/releases/v2026-09-06/reports/paper-3b985342887e.pdf)

**Bartram & Grinblatt (2018), "Agnostic fundamental analysis works", JFE 128(1):125-147**
- Method:
  - Monthly cross-sectional regression of market value on 28 most-recent quarterly Compustat accounting items.
  - The fitted value is the "peer-implied fair value"; two firms with identical statements get identical fair values.
  - Mispricing is the gap between fair value and market value.
  - A Theil-Sen robust estimator handles outliers.
  - — [IDEAS](https://ideas.repec.org/a/eee/jfinec/v128y2018i1p125-147.html); [ResearchGate](https://www.researchgate.net/publication/321829069_Agnostic_fundamental_analysis_works); [SSRN 2802478](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2802478)
- Returns:
  - The convergence trade earns risk-adjusted returns "of up to 10% per year", economically significant for both large and small caps.
  - The conclusion says abnormal spreads range from 4-10% a year.
  - Results also hold with regular quarterly Compustat data back to 1977.
  - — [SSRN abstract](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2802478); [1library conclusion excerpt](https://1library.net/article/conclusion-agnostic-fundamental-analysis-works.yj7opwmy)
- Caveats:
  - One specification notes that after controlling for SMB and other factors "we no longer find risk-adjusted returns" (snippet; context unclear). — [1library excerpt](https://1library.net/article/conclusion-agnostic-fundamental-analysis-works.yj7opwmy)
  - A third-party replication reports high-minus-low mispricing quintile spreads of 0.92%, 0.50% and 0.46% a month for micro, small and big stocks. In Hou et al.'s q5 model the alphas fall to 0.48%, 0.27% and 0.42% and become insignificant. — [NBER w26060](https://www.nber.org/system/files/working_papers/w26060/w26060.pdf) (as summarized in search results)
- **Bartram & Grinblatt (2021), "Global Market Inefficiencies", JFE 139(1):234-259**:
  - Covers 36 countries and more than 25,000 stocks, using point-in-time data.
  - Working-paper version: quintile 5 beats quintile 1 by 24-43 bp a month, with t-stats from 3.44 to 6.55.
  - Gross alphas rise with transaction costs but exceed institutional trading costs, notably in Asia-Pacific and emerging markets.
  - — [Warwick publications list](https://warwick.ac.uk/fac/soc/wbs/subjects/finance/faculty1/sohnke_bartram/publications/); [Semantic Scholar WP](https://pdfs.semanticscholar.org/85ee/787fa58ee6c78403c20155f929b877617de6.pdf); [ResearchGate](https://www.researchgate.net/publication/327029915_Global_Market_Inefficiencies)

### Inferences
- Bartram-Grinblatt is the closest "agnostic" analogue to what we could build from SEC XBRL data: regress log market cap (or EV) on 20-30 balance-sheet, income and cash-flow items each month or year. By construction it fits price far better than a DCF, because it is fitted to price. Its value lies in the residual as a return signal, not in the level.
- Damodaran-style regressions with R² of 25-60% imply sizable residual errors. Our industry-multiple MdALE of 0.34-0.36 is roughly what these methods achieve, so regressions should help mainly by adding margin, growth and ROIC conditioning to EV/Sales.

### Gaps
- Not verified: the exact cross-sectional R² of the Bartram-Grinblatt fair-value regression (commonly cited as very high, around 0.8-0.9, but no source confirmed), and their exact sample period (the 1987-2012 window could not be confirmed).
- Not found: the 2002 Bhojraj-Lee R² values and error tables.

---

## 2. ML valuation (Geertsema & Lu 2023; Gu-Kelly-Xiu 2020; others) and the errors achieved

### Takeaway
- Gradient-boosted multiples cut median absolute valuation error by roughly 17-50% against the best traditional multiple model.
- Independent replications put boosted-tree MdAPE near 30%, against about 47% for the industry median.
- Geertsema-Lu's direct firm-value model reaches an MdAPE of about 17%.
- ML mispricing residuals predict next-month returns. ML return-prediction models (Gu-Kelly-Xiu) are a different objective, focused on returns rather than value levels.

### Cited Findings

**Geertsema & Lu (2023), "Relative Valuation with Machine Learning", JAR 61(1):329-376**
- Gradient boosting machines predict valuation multiples, and the prediction can be expressed as a weighted average of peer multiples; the weights give a peer-comparability measure.
- Sample: 1,811,785 firm-months across 16,201 firms.
- Out of sample, the ML models "substantially outperform traditional models", and the edge persists over time and across firm types.
- Profitability, growth and efficiency ratios are the most important value drivers.
- Overvalued stocks fall and undervalued stocks rise in the following month.
- — [IDEAS](https://ideas.repec.org/a/bla/joares/v61y2023i1p329-376.html); [vLex abstract](https://law-journals-books.vlex.com/vid/relative-valuation-machine-learning-1042471396)
- Error reduction: for each multiple, ML cuts median absolute valuation error by 17-50% against the best traditional model. Another version reports a 5.6-31.4 percentage-point reduction; the versions disagree. — [Geertsema & Lu WP (ResearchGate)](https://www.researchgate.net/profile/Helen-Lu-11/publication/347725579_Relative_Valuation_with_Machine_Learning/links/60b18e3c92851cd0d980c2ae/Relative-Valuation-with-Machine-Learning.pdf); [ResearchGate 364234664](https://www.researchgate.net/publication/364234664_Relative_Valuation_with_Machine_Learning)
- Geertsema & Lu's "Machine Valuation" paper, which predicts firm value directly, reports an out-of-sample MdAPE of 17.2%. — [ResearchGate "Machine Valuation"](https://www.researchgate.net/publication/335618580_Machine_Valuation)

**Independent replications**
- A 2026 arXiv paper reimplements the GBM approach with 97 characteristics. Median absolute valuation error:

  | Method | Median absolute valuation error |
  |---|---|
  | Industry median | 47% |
  | Industry + profitability | 42% |
  | Gradient boosting | 31% |
  | "Forma-Comps" (deep learning / AI) | 29% |

  — [arXiv 2612.05014, "Financial Versus Industry Comparables: Evidence from Deep Learning and AI"](https://arxiv.org/html/2612.05014)
- "(Out)smart the Peer Group": GBDT lowers median absolute percentage error by 24 percentage points on average against peer-group multiples. The GICS-median EV/Sales error is 47%. — [ResearchGate 387645749](https://www.researchgate.net/publication/387645749_Outsmart_the_Peer_Group_in_Market_Comparison_Building_Business_Valuation_Multiples_by_Machine_Learning)

**ML versions of agnostic fundamental analysis**
- Hanauer, Kononova & Rapp (2022), Finance Research Letters 48:102856, on Europe:
  - Fair values estimated from 21 accounting variables.
  - Value-weighted alphas: tree-based ML strategies earn 48-66 bp a month, against 11-36 bp for linear regression.
  - A commentary notes that the absolute level of the mispricing signal is still not meaningful, although ML fits better and gives less extreme estimates.
  - — [IDEAS](https://ideas.repec.org/a/eee/finlet/v48y2022ics1544612322001465.html); [CBS publisher version](https://research.cbs.dk/files/74322598/matthias_x_hanauer_et_al_boosting_agnostic_fundamental_analysis_publishersversion.pdf)
- Long et al. (2025), Accounting & Finance, "Agnostic Fundamental Analysis via Machine Learning": signals from boosted trees and neural networks predict returns and beat linear benchmarks. — [Wiley](https://onlinelibrary.wiley.com/doi/10.1111/acfi.70013)

**Gu, Kelly & Xiu (2020), RFS 33(5):2223-2273**
- Trees and neural networks are best; the gains come from nonlinear predictor interactions.
- A value-weighted long-short decile strategy on NN forecasts earns an out-of-sample Sharpe ratio of 1.35.
- S&P 500 timing: Sharpe 0.77 against 0.51 for the benchmark.
- — [NBER w25398](https://nber.org/papers/w25398); [SSRN 3159577](https://papers.ssrn.com/abstract=3159577)
- This model predicts returns directly from about 94 characteristics plus macro variables. It is not a valuation-level model.

### Inferences
- Benchmarks for our errors:
  - Literature industry-median EV/Sales MdAPE is about 47%; our 0.36 log error is roughly 30-36% in percentage terms, plausible for large caps, which are easier to value.
  - GBM-quality models reach about 30% MdAPE broadly, and about 17% for direct firm-value models in a large panel.
  - A target of 0.20-0.25 MdALE is realistic for a GBM over XBRL fundamentals. It cannot be trained well on only 105 firms; it needs the broad cross-section, which XBRL frames provide.
- A key design point from Geertsema-Lu: ML predictions can be written as peer-weighted multiples. This keeps interpretability ("which peers") while gaining accuracy.

### Gaps
- Not obtained: the per-multiple error tables in Geertsema-Lu (EV/Sales, EV/EBITDA, P/B, P/E) and their exact sample period. The commonly cited period is roughly 1980s-2019; not confirmed.
- Not verified: Gu-Kelly-Xiu's monthly OOS R² (about 0.40%).

---

## 3. Reverse DCF / market-implied expectations (Mauboussin & Rappaport)

### Takeaway
Expectations Investing inverts the DCF: it solves for the growth, margin or competitive-advantage period (the market-implied forecast period, MIFP) that justifies the current price, then judges plausibility against base rates. Historically the MIFP ranges from 5 to 15 years, and sustained high revenue growth is rare.

### Cited Findings
- The MIFP is found by taking consensus FCF forecasts plus a continuing value and a cost of capital, then solving for the number of years needed to justify the price. — [Motley Fool Q&A with Mauboussin & Rappaport](https://www.fool.com/investing/2022/01/19/expectations-investing-qanda-mauboussin-rappaport/); book copy via [perpustakaan.usni.ac.id](https://www.perpustakaan.usni.ac.id/index.php?p=fstream-pdf&fid=350&bid=7822) (provenance unverified)
- Historical market prices imply an MIFP of 5 to 15 years. A secondary summary says up to about 30 years for firms with strong moats. — [Expectations Investing book copy](https://www.perpustakaan.usni.ac.id/index.php?p=fstream-pdf&fid=350&bid=7822); [Pursuit of Compounding](https://thepursuitofcompounding.substack.com/p/invert-the-model-decode-the-price) (secondary)
- The MIFP overstates the correct period for companies laden with options. The authors advise looking for expectation gaps in operating value drivers (sales, margins), not in the cost of capital or the MIFP. — [book copy](https://www.perpustakaan.usni.ac.id/index.php?p=fstream-pdf&fid=350&bid=7822)
- Base rates (Mauboussin, Callahan & Majd, The Base Rate Book, Credit Suisse 2016):
  - Sample: about 1,000 largest firms by market value each year, 1950-2014, inflation-adjusted.
  - 10-year sales CAGR: median 4.7%; about 35% of firms fall in the 0-5% bucket; only about 4 in 100 grow 20% or more a year.
  - Analysts are systematically too optimistic on sales growth, and growth declines with size.
  - — [Base Rate Book PDF](https://sorfis.com/wp-content/uploads/2021/09/The-Base-Rate-Book-Integrating-the-Past-to-Better-Anticipate-the-Future-September-2016.pdf); [Morgan Stanley "Bayes and Base Rates 2.0"](https://www.morganstanley.com/im/publication/insights/articles/article_bayesandbaserates2_ltr.pdf); [Safal Niveshak summary](https://www.safalniveshak.com/overpaying-for-greatness-base-rate-check/) (secondary)

### Inferences
- Our DCF is 20-30% low. Inverting it per firm and year (solving for the implied revenue growth, terminal ROIC, or excess-return years) would turn the bias into a diagnostic. If implied growth or excess-return periods exceed our mechanical assumptions systematically, the DCF's fade and terminal assumptions are too conservative relative to the market.
- Implied growth percentile against base rates (for example, above the 90th percentile of the 10-year sales CAGR distribution for the firm's size class) can itself be tested as a return signal.

### Gaps
- Found no peer-reviewed tests showing that reverse-DCF implied-expectation gaps predict US returns.
- Did not get exact percentiles of the base-rate distribution at the 10% growth threshold.

---

## 4. Is price-fit the right benchmark? V/P return predictability and evaluation design

### Takeaway
The accounting literature separates two goals:
- **Explaining price (fit):** multiples and regressions win.
- **Predicting returns (V/P):** a valuation that correlates highly with price but deviates from it in informative ways earns abnormal returns.

Frankel-Lee and Lee-Myers-Swaminathan show that RIM V/P predicts returns over 1 month to 3 years, whereas traditional value ratios did not. Evaluate an intrinsic-value model on both criteria, plus fit to future price.

### Cited Findings
- Frankel & Lee (1998), JAE 25(3):
  - RIM value V is built from I/B/E/S consensus forecasts; residual income after year 3 is held flat in perpetuity.
  - V is highly correlated with contemporaneous price.
  - V/P predicts long-horizon cross-sectional returns (up to 3 years), and the effect is not explained by beta, B/P or size.
  - The authors acknowledge that unknown risk factors could explain it.
  - — [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0165410198000263); [Arizona summary of follow-up](https://experts.arizona.edu/en/publications/residual-income-based-valuation-predicts-future-stock-returns-evi/)
- Follow-ups dispute the explanation: some find the V/P effect may be driven by risk rather than mispricing (Ali, Hwang & Trombley line of work). — [ResearchGate: Risk or Mispricing?](https://www.researchgate.net/publication/260416594_Stock_Return_Predictability_of_Residual-Income-Based_Valuation_Risk_or_Mispricing); [NBER w30967 RIM value premium](https://www.nber.org/system/files/working_papers/w30967/w30967.pdf)
- A 2025-26 replication finds a V/P strategy still produces returns. — [Haboub, Financial Review 2026](https://onlinelibrary.wiley.com/doi/10.1111/fire.70059); [arXiv 2506.00206](https://arxiv.org/pdf/2506.00206)
- Lee, Myers & Swaminathan (1999), JF 54(5):1693-1741:
  - RIM V/P for the Dow 30 reliably predicts aggregate returns at horizons as short as 1 month.
  - Since 1978, B/P, E/P and D/P had "little predictive power".
  - The result is robust to including B/P, D/P and E/P, and to controls for term and default spreads.
  - Price and value are modelled as cointegrated (long-run convergent).
  - Time-varying discount rates and forward-looking earnings matter.
  - — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=376&form_name=Jel&code=J1&lim=false); [Semantic Scholar](https://www.semanticscholar.org/paper/What-is-the-Intrinsic-Value-of-the-Dow-Lee-Myers/50f01e4bb607dbcd7055c4eae177167ad8ebcc70)
- Dechow, Hutton & Sloan (1999), JAE 26:1-34:
  - Empirical assessment of the Ohlson RIM.
  - Later papers report that the estimated intrinsic value averages 25.9% below market value. Accounting-based values are typically negatively biased.
  - — [IDEAS](https://ideas.repec.org/a/eee/jaecon/v26y1999i1-3p1-34.html); bias figure via citing papers in [Lancaster eprint](https://eprints.lancs.ac.uk/id/eprint/133495/1/11003605.pdf) (secondary)
- Liu, Nissim & Thomas (2002), JAR:
  - Forward-earnings multiples price within 15% for about half the sample.
  - Accuracy ranking: forward earnings > historical earnings > cash flow ≈ book value > sales.
  - Short-cut RIM intrinsic-value measures do worse than simple forward-earnings multiples at fitting price.
  - — [SSRN 241266](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=241266); [Wiley](https://onlinelibrary.wiley.com/doi/abs/10.1111/1475-679X.00042)
- Kaplan & Ruback (1995):
  - Sample: 51 highly leveraged transactions, 1983-1989.
  - DCF and EBITDA-multiple estimates had comparable accuracy, with about half within 15% of transaction value.
  - Sources disagree on exact figures; one says 37-47% of multiple-based estimates were within 15%.
  - — [Lie & Lie, valbymult](https://www.biz.uiowa.edu/faculty/elie/valbymult.pdf); [Business Valuation Digest](https://professional.sauder.ubc.ca/re_creditprogram/course_resources/courses/content/452/lie-multiples.pdf) (secondary)
- Gilson, Hotchkiss & Ruback (2000): only about 21% of industry-median EBITDA multiple valuations of firms emerging from bankruptcy fell within 15% of market value. — [same secondary sources](https://www.biz.uiowa.edu/faculty/elie/valbymult.pdf)
- Price-fit residuals as signals: Bartram-Grinblatt, Geertsema-Lu and Hanauer et al. all treat the deviation of model value from price as the tradable signal, and report next-month to multi-month return predictability (see sections 1-2).

### Inferences
- A good intrinsic-value model should have:
  - a moderate-to-high correlation with price (it captures fundamentals)
  - a V/P residual that predicts future returns or future price (rank IC > 0), after controlling for B/M, size, momentum and profitability
- Being far from price (our MdALE 0.50) with IC ≈ 0 means the deviation is noise. Being close to price with zero IC would mean the model is a disguised multiple.
- Proposed evaluation suite:
  1. Contemporaneous fit: MdALE and log bias.
  2. Fit to future price: |log V_t − log P_{t+h}| compared with |log P_t − log P_{t+h}|. Does V help forecast where price goes?
  3. Rank IC and quintile spreads of V/P against 1-, 12- and 36-month excess returns, with factor-adjusted alphas.
  4. Partial IC after controlling for B/M, EV/EBITDA and other plain value factors.
- With 105 large caps, return-predictability power is very low: about 105 × 12 yearly cross-sections, overlapping 3-year windows. An IC of about 0 is not surprising even for a real signal of IC 0.03-0.05, which is typical for the literature's monthly ICs.

### Gaps
- Did not obtain Frankel-Lee's exact V/P quintile return spreads or the price-V correlation coefficient.
- Did not obtain Francis, Olsson & Oswald (2000) DCF vs RIM vs dividend-model error statistics.

---

## 5. Analyst target prices as a benchmark (Bradshaw, Brown & Huang 2013)

### Takeaway
Sell-side 12-month target prices are poor price forecasters: about 38% are met at the 12-month horizon and about 64% at any point during it, with large average errors. This is a sober benchmark for any "fit to future price" test.

### Cited Findings
- Bradshaw, Brown & Huang (2013), Review of Accounting Studies 18(4):930-955:
  - US 12-month targets, 2000-2009.
  - About 38% are met at the end of the horizon; about 64% are met at some point during the year.
  - There is little evidence of persistent differential ability across analysts.
  - — [ResearchGate](https://www.researchgate.net/publication/314905880_Target_Price_Accuracy_in_Equity_Research); [ResearchGate: differential ability](https://www.researchgate.net/publication/228227797_Do_Sell-Side_Analysts_Exhibit_Differential_Target_Price_Forecasting_Ability)
- One secondary summary gives a 45% mean absolute forecast error; this is unconfirmed. Other papers cite "around 50%" achieved within 12 months, citing BBH and Asquith et al. — [MDPI European target prices](https://www.mdpi.com/1911-8074/14/9/443); secondary blog figures ([exent.ai](https://www.exent.ai/resources/are-analyst-price-targets-accurate)) are of low reliability.

### Inferences
- Analysts' average target prices imply that the 12-month error of a professional "intrinsic" value against future price is of the same order as our DCF's error against current price. A mechanical model with about 0.35-0.45 absolute log error against the 12-month-ahead price would be in line with the sell side.

### Gaps
- Could not verify the 45% mean absolute error figure from the primary paper.

---

## 6. Practical hybrid recommendations (blending DCF and multiples, market calibration, shrinkage)

### Takeaway
- Combining estimates (Bayesian / precision-weighted averaging of DCF, multiples and market price) reliably beats any single method.
- Damodaran-style "market-calibrated" DCF inputs (implied ERP, terminal multiples consistent with sector pricing) remove level bias.
- ML-fitted multiples are the strongest single price-fit anchor.

### Cited Findings
- Yee (2004), FAJ 60(4):23-28, "Combining Value Estimates to Increase Accuracy":
  - Draws on Bayesian decision theory, the Delaware Block Method and forecasting research.
  - Gives five rules for combining two or more estimates into a superior estimate.
  - Weights should be proportional to each estimate's reliability (precision).
  - — [SSRN 574723](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=574723); [ResearchGate](https://www.researchgate.net/publication/228302665_Combining_Value_Estimates_to_Increase_Accuracy)
- Yee (2007/2008), "A Bayesian Framework for Combining Valuation Estimates", Review of Quantitative Finance and Accounting:
  - Formalizes the combination and justifies averaging several estimates.
  - Market price is itself one noisy estimate to be combined with fundamental estimates.
  - — [SSRN 1000747](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1000747); [arXiv 0707.3482](https://arxiv.org/pdf/0707.3482)
- Damodaran's market regressions give "fundamentals-controlled" multiples that can serve as terminal-value cross-checks and as a whole-market alternative to small peer groups. — [Damodaran othermults](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/othermults.pdf)
- RIM-based valuations are typically negatively biased against price, about 26% low in Dechow-Hutton-Sloan follow-ups. This parallels our 20-30% low DCF bias. Mechanical intrinsic models systematically understate market values, consistent with omitted growth options, conservative fades, or discount rates that are too high. — [Lancaster eprint citing DHS](https://eprints.lancs.ac.uk/id/eprint/133495/1/11003605.pdf) (secondary)

### Inferences (recommendations for our pipeline)
1. **Level calibration.** Each year, estimate the implied ERP or terminal multiple that zeroes the median log error across the cross-section (or across the S&P 500, as Damodaran does with the implied ERP). Then measure dispersion only. This removes the 20-30% bias without per-firm fitting to price.
2. **Fundamental-regression or GBM multiple layer.** Fit log(EV/Sales) on margin, growth, ROIC, reinvestment, beta and sector over the full XBRL cross-section, not just 105 firms. Expect MdALE below the 0.34-0.36 of industry multiples; the literature suggests 20-35% relative reductions.
3. **Precision-weighted blend.** Combine as V = w1·DCF + w2·regression multiple (+ w3·price), with weights inversely proportional to each method's historical error variance (Yee). Equivalently, shrink the DCF toward the regression value, with more shrinkage where the DCF inputs are noisy.
4. **Return signal from residuals.** Test both (DCF − regression value) and (regression value − price) as signals, controlling for standard factors. Literature residual signals (Bartram-Grinblatt, Geertsema-Lu) earn 4-10% a year, but are partly spanned by factor models.
5. **Reverse DCF diagnostics.** Report the implied growth or CAP per firm and its base-rate percentile, as an interpretability layer rather than a value estimate.

### Gaps
- Found no published study that directly compares a mechanical point-in-time DCF against GBM multiples on the same US sample for both price fit and returns. That comparison would be our novel contribution.
- Did not find quantitative accuracy gains for specific DCF-plus-multiple blend weights in US large caps.
