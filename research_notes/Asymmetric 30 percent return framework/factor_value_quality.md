# Fundamentals-Based Equity Factor Strategies (Value, Quality, F-Score, Magic Formula, Net-Nets, Accruals, Composites): Evidence Base

Research notes, compiled 2026-12-11. Method caveat: this session's network blocked direct fetches of several hosts (alphaarchitect.com, finobservatory.org, epub.uni-regensburg.de), so many findings below come from search-result abstracts and snippets of primary papers rather than full-text reads. Specific numbers should be spot-checked against the primary PDFs before publication. Items marked **[vendor/seller]** come from parties selling the strategy or from screening-tool vendors. Items marked **[practitioner/student]** are blogs or master's theses, not peer-reviewed.

## Q1. Which fundamental factors have survived out-of-sample, international, and post-publication tests? How large are they now (post-2000, post-2010)?

### Takeaway
Publication alone cuts anomaly returns roughly in half: McLean-Pontiff find 26% lower out-of-sample and 58% lower after publication. Jacobs-Müller find a reliable post-publication decline only in the US, not across 39 markets. Among the fundamental factors, quality/profitability (QMJ, which is positive in 23 of 24 countries) and the F-score outside the US have the strongest out-of-sample and international records. The Sloan accrual anomaly has largely disappeared in the US since about 2003-04. US book-to-market value (HML) had a roughly two-decade drawdown (about -2%/yr from 2007 to mid-2026) before a sharp 2025-26 rebound. Value has held up much better outside the US.

### Cited Findings
**Post-publication decay (cross-anomaly)**
- McLean & Pontiff (2016, *Journal of Finance*) study 97 return predictors. Portfolio returns are **26% lower out-of-sample** and **58% lower post-publication**. They treat the 26% as an upper bound on data mining and attribute about 32 percentage points to publication-informed trading. — [McLean & Pontiff, JF 2016 (PDF)](https://Www.Gwern.net/doc/economics/2016-mclean.pdf); [Ivey working-paper version](https://ivey.uwo.ca/media/3775549/pontiff.pdf)
- Jacobs & Müller study 241 anomalies across 39 markets. **The US is the only country with a reliable post-publication decline.** In the US, the decline is about 60% (equal-weighted) / 65% (value-weighted) post-publication and 36% post-sample. A general time trend may explain part of it. — [Jacobs & Müller (HU Berlin seminar PDF)](https://www.wiwi.hu-berlin.de/en/Professorships/bwl/finance/seminars/papers-fin-acc-res-seminars/17s/jacobs.pdf); [FoFI 2018 version](https://wp.lancs.ac.uk/fofi2018/files/2018/03/FoFI-2018-0174-Sebastian-M%25C3%25BCller2.pdf)
- A Federal Reserve replication finds McLean-Pontiff's result holds: post-publication returns are about 50% smaller than in-sample. It also estimates how much of the decline comes from publication bias. — [Fed FEDS 2018-033](https://www.federalreserve.gov/econres/feds/files/2018033pap.pdf)

**Value (HML / book-to-market)**
- Fama-French HML has compounded at about 3.6%/yr since 1926. It returned about +5.4%/yr over 1963-2006 and about **-2%/yr from Jan 2007 to May 2026**. Its worst drawdown was about 58%, troughing in September 2020, and it was still about 33% below its December 2006 peak as of mid-2026. — [finobservatory.org factors page (via search snippet; fetch blocked)](https://finobservatory.org/factors). This is a secondary aggregator built on Ken French data; verify against the [Ken French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html).
- Monthly HML in 2025 included +4.88% (Feb), -3.36% (Apr) and +2.36% (Dec). — [YCharts HML series](https://ycharts.com/indicators/fama_french_monthly_hml_benchmark_return)
- Value has worked better outside the US. Verdad, citing Ken French data, reports value beating growth by **11.6% annualized in developed international markets since July 2020**. — [Verdad "Resurgent International Value"](https://mailchi.mp/verdadcap/resurgent-international-value?e=513c9c4eac) **[vendor: Verdad runs international value funds]**. Swedroe attributes US value's underperformance to widening valuation spreads, which did not happen overseas. — [Swedroe Substack](https://larryswedroe.substack.com/p/the-value-premium-reports-of-its); see also [Morningstar: Why value has worked better outside the US](https://www.morningstar.com/stocks/why-value-investing-has-worked-better-outside-us)
- A JFQA paper asks "Is the Value Premium Dead?" and models value-growth cycles as forecastable. — [JFQA 2025 accepted PDF](https://jfqa.org/wp-content/uploads/2025/10/26478-Value-premium.pdf) (abstract-level only)

**Quality / profitability**
- Asness, Frazzini & Pedersen, "Quality Minus Junk" (*Review of Accounting Studies*, 2019). QMJ earns significant risk-adjusted returns with an **information ratio above 1** in the US and across 24 countries (June 1957 to Dec 2016). It is **positive in 23 of 24 countries**; New Zealand is the exception. — [QMJ (Springer)](https://link.springer.com/article/10.1007/s11142-018-9470-2); [QMJ working paper PDF](https://tevgeniou.github.io/EquityRiskFactors/bibliography/QualityMinusJunk.pdf). One summary reports raw gross Sharpe ratios of about 0.41 (US) and 0.61 (global) before costs — [CXO Advisory summary](https://www.cxoadvisory.com/fundamental-valuation/stock-quality-and-future-returns/). A secondary site's claim of "positive in all 24 countries" contradicts the paper — [summitward](https://summitward.com/learn/quality-minus-junk).
- Novy-Marx (2013, *JFE*): gross profits-to-assets predicts returns about as strongly as book-to-market. Because profitable firms tend to be growth stocks, profitability hedges value. — secondary only: [quantdecoded summary](https://quantdecoded.com/en/the-quality-factor-why-profitable-firms-deliver-higher-returns). I did not get the primary-text numbers; see Gaps.

**Accruals (Sloan 1996)**
- Green, Hand & Soliman (2011, *Management Science*), "Going, Going, Gone? The Apparent Demise of the Accruals Anomaly." US hedge returns to the accrual strategy have decayed so much that they are **no longer reliably positive**. The decay began around 2003-04 and is attributed to large-scale hedge-fund arbitrage. — [Penn State record](https://pure.psu.edu/en/publications/going-going-gone-the-apparent-demise-of-the-accruals-anomaly/); [NYU Stern paper on decline](https://www.stern.nyu.edu/sites/default/files/assets/documents/con_033123.pdf)
- Internationally, Pincus, Rajgopal & Venkatachalam (2007) find the accrual effect in Australia, Canada, the UK and the US, but not in many other markets. — cited in [EFMA 2017 paper](https://efmaefm.org/0EFMAMEETINGS/EFMA%20ANNUAL%20MEETINGS/2017-Athens/papers/EFMA2017_0064_fullpaper.pdf)
- Brazil evidence: [SciELO, accrual anomaly in Brazil](https://www.scielo.br/j/bar/a/tQ96hjcxNkjzwPBRhvqfbvn/?lang=en)

**Asset growth / investment (CMA)**
- O'Donovan (2019 draft) argues the asset-growth anomaly's decline is linked to the accrual anomaly through earnings-management accruals. — [Ivey PDF](https://www.ivey.uwo.ca/media/3797068/understanding-the-asset-growth-anomaly.pdf); [Ashton & Wang 2023, Columbia](https://business.columbia.edu/sites/default/files-efs/imce-uploads/ADP/Ashton%20Wang%202023.pdf)

**Mohanram G-score**
- Mohanram (2005, *Review of Accounting Studies*) builds an 8-point score from profitability, naive-extrapolation and conservatism signals, applied to low book-to-market (growth) firms. The hedge goes long G = 6-8 and short G = 0-1, rebalanced annually, over **1979-1999**. — [CXO "Classic paper" summary](https://www.cxoadvisory.com/fundamental-valuation/classic-paper-mohanrams-efficient-growth-investing/)
- A later Ivey replication finds G-score **works best in growth stocks**: hedge returns of 10.92% (growth), 6.63% (medium) and 4.80% (value terciles). It also notes that negative hedge-return years are "not uncommon" for G-score. — [Ivey Mohanram PDF](https://www.ivey.uwo.ca/media/3775546/mohanram.pdf)
- Score-based quality portfolios (F, G and similar scores) have also been tested recently — [Nature HSSC 2024](https://www.nature.com/articles/s41599-024-03888-4.pdf)

### Inferences
- Ranked by survival:
  1. **Strongest:** profitability/quality (international breadth, works in large caps) and international value.
  2. **Moderate, with US weakness:** F-score (strong ex-US, mixed in the US post-2000), G-score, US value.
  3. **Largely arbitraged in the US:** accruals and, likely, asset growth.
- A reasonable planning rule is to haircut in-sample academic spreads by about 50% for US implementation (McLean-Pontiff, Jacobs-Müller). Ex-US haircuts appear smaller, but less capital chases those markets and costs are higher.
- Value and quality are negatively correlated, so a combination survives better than either alone.

### Gaps
- I could not verify the post-2000 and post-2010 RMW/CMA annual premia from French's library, because the fetch was blocked. From my background knowledge (unverified this session): RMW has been positive post-2000 while CMA weakened post-2010. Verify against the French data library.
- Novy-Marx's original GP/A spread (about 0.3%/month value-weighted 1963-2010, from memory) is **unverified** here.
- Beneish M-score: I found **no** primary source with return results. Beneish, Lee & Nichols (2013, *FAJ*, "Earnings Manipulation and Expected Returns") reportedly shows high-M-score firms underperform by about 10%/yr. That figure is from memory and **unverified**. The search found no Beneish return evidence.
- Shareholder yield/buybacks: no primary evidence was gathered (e.g., Ikenberry-Lakonishok-Vermaelen 1995 buyback drift, Boudoukh et al. 2007 net payout yield). This is a gap.
- EV/EBIT vs other value metrics (Gray & Vogel 2012, "Analyzing Valuation Measures") was not retrieved. This is a gap.

## Q2. What is the realistic annual excess return of the best combinations after costs, in large/mid caps vs small/microcaps?

### Takeaway
Book-published composites show top-decile excess returns of about 6%/yr gross. O'Shaughnessy's Value Composite Two returned 17.3% vs 11.1% for All Stocks over 1963-2012. Live and post-publication replications are far lower: a 2010-onward replication found a "complete reversal" for VC2. After costs, decay and the US value drawdown, a realistic expectation for a disciplined value+quality composite is low single digits per year of excess return in large/mid caps. Small/microcap spreads are larger on paper but most exposed to costs and capacity. Every quantitative claim from book authors is gross of costs.

### Cited Findings
- O'Shaughnessy, *What Works on Wall Street* (4th ed.). Value Composite Two (P/B, P/E, P/S, EBITDA/EV, P/CF, shareholder yield) top decile returned **17.3%/yr vs 11.1%** for All Stocks over 1963-2012, about +6.2%/yr. The bottom decile returned **1.5%/yr**. — [AAII review](https://www.aaii.com/files/chapters/WhatWorksOnWallStreet-Review-2017-09-16.pdf); [AAII "Key New Findings"](https://www.aaii.com/journal/article/what-works-key-new-findings-on-stock-selection?printerfriendly=true) **[author is a seller of the strategy (OSAM)]**
- Value Composite One returned 17.18% (decile 1) vs 2.97% (decile 10) over 1965-2009, backtested and excluding trading costs. — [lucid-finance summary](https://lucid-finance.com/2021/08/24/what-works-on-wall-street-how-simple-quantitative-strategies-outperform/) **[secondary]**
- Portfolio123 re-ran VC2 on All Stocks from 2010 with annual rebalancing and found a **"complete reversal"** of the book's results; the 25- and 50-stock versions showed about 13% returns. — [Portfolio123 "Did What Works on Wall Street Stop Working?"](https://blog.portfolio123.com/did-what-works-on-wall-street-stop-working/) **[practitioner/vendor of screening software]**
- Alpha Architect (Gray) found Magic Formula backtest performance "highly unstable": small assumption changes have dramatic effects. — [Alpha Architect "Long cheap, short expensive: buyer beware"](https://alphaarchitect.com/2014/10/31/long-cheap-short-expensive-buyer-beware/) **[Alpha Architect sells a competing quant-value product]**
- Morningstar tested simple stock-picking formulas and found **no single formula dominated** across performance metrics. — [Morningstar "Do Simple Stock-Picking Formulas Still Work?"](https://www.morningstar.com/stocks/do-simple-stock-picking-formulas-still-work)
- Large-cap international value: MSCI EAFE Value rose **36.5% through Nov 2025** in USD, beating EAFE Growth and the broad index. Drivers were restored bank profitability and earnings beats. EAFE Value traded at a **43% forward-P/E discount** to growth. — [AllianceBernstein](https://www.alliancebernstein.com/corporate/en/insights/investment-insights/tracking-the-great-value-shift-in-the-global-equity-landscape.html); [MSCI](https://www.msci.com/research-and-insights/blog-post/international-value-has-outshone-us-growth)

### Inferences
- Before costs, the long-only top-decile excess return of about 6%/yr in O'Shaughnessy-type backtests is the realistic **ceiling**, not the expectation.
- After applying a roughly 50% US post-publication haircut and 1-2%/yr implementation costs for small caps, small/microcap composites plausibly net about 2-4%/yr excess. Large/mid-cap composites plausibly net about 1-3%/yr, with long stretches (5-13 years) of underperformance. This is an inference; no single source in this session reported net-of-cost live numbers by cap tier.
- The ex-US large-cap value opportunity (EAFE, Japan) looked better documented 2020-2025 than US small-cap value.

### Gaps
- Gray & Carlisle *Quantitative Value* (2012) backtest figures were not retrieved. From memory, unverified: the QV strategy returned about 17-18%/yr vs about 10-11% for the S&P 500 over 1974-2011. They are also sellers (Alpha Architect, Acquirers Funds).
- Net-of-cost, cap-tiered estimates from primary sources (e.g., Novy-Marx & Velikov 2016, "A Taxonomy of Anomalies and their Trading Costs") were not retrieved. This is a gap.
- Live track records of OSAM, Alpha Architect QVAL/IVAL, and Acquirers Fund (ZIG) vs benchmarks were not gathered.

## Q3. Piotroski F-score (~23%/yr in 2000): has it held up? Net-nets (Oppenheimer 1986, Carlisle, Montier) and international evidence (Japan etc.)

### Takeaway
Piotroski's 23%/yr is the 1976-1996 long-high/short-low F-score return within the highest book-to-market quintile (the market-adjusted figure for longs alone is smaller). In the US after 2000 the evidence is mixed to negative. Internationally the F-score has held up well: Walkshäusl (2020) finds high-minus-low F-score firms outperform by about 10%/yr across developed ex-US and emerging markets over 2000-2018. Net-nets show high in-sample returns in the US, Japan and the UK. Oppenheimer's widely quoted figures are arithmetic means, the Japan figures overlap the 1980s bubble, and the strategy is microcap-illiquid.

### Cited Findings
**Piotroski F-score**
- The original paper: buying high-F-score and shorting low-F-score stocks within high-BM firms yields about **23% annualized over 1976-1996**; the figure is described as market-adjusted. — [Wikipedia: Joseph Piotroski](https://en.wikipedia.org/wiki/Joseph_Piotroski); [Cardiff thesis summarizing](https://orca.cardiff.ac.uk/id/eprint/189413/1/thesis-1616442.pdf)
- Walkshäusl (2020, *Journal of Asset Management*), "Piotroski's FSCORE: international evidence." Over **2000-2018** across developed non-US and emerging markets, fundamental strength strongly predicts both returns and future profitability. High-FSCORE firms outperform low-FSCORE firms by **about 10% per year**, and the effect is tested across small, mid and large caps. — [Springer](https://link.springer.com/article/10.1057/s41260-020-00157-2); [RePEc](https://ideas.repec.org/a/pal/assmgt/v21y2020i2d10.1057_s41260-020-00157-2.html)
- European evidence (21 countries): the F-score retains its predictive power, and one study finds the effect "somewhat stronger in the post-2000 era in Europe." — [Podgórski 2026 review, Silesian Univ.](https://managementpapers.polsl.pl/wp-content/uploads/2026/05/245-Podgorski.pdf); [quant-investing summary](https://quant-investing.com/blog/piotroski-f-score-improves-global-stock-performance) **[vendor]**
- Mohr (2019, cited in the review): high-F firms beat low-F firms by about 10%/yr in emerging markets. — [Podgórski 2026](https://managementpapers.polsl.pl/wp-content/uploads/2026/05/245-Podgorski.pdf)
- **US decay:** A Cardiff PhD thesis (2026) concludes the F-score "no longer delivers the strong abnormal returns originally documented" since 2000 under simple returns, but **retains robust predictive ability under log returns**. This suggests the remaining effect lives in the short leg / right-skew of losers. — [Cardiff ORCA thesis](https://orca.cardiff.ac.uk/id/eprint/189413/)
- Portfolio123's practitioner backtest says the long-short rules **lost about 9.5%/yr over the prior decade and about 11.75%/yr over 20 years**. — [Portfolio123 "Why Piotroski's F-Score No Longer Works"](https://blog.portfolio123.com/why-piotroskis-f-score-no-longer-works/) **[practitioner/vendor; not peer-reviewed]**
- Mo & Wang (SSE): in the highest B/M quintile, high-F stocks *underperformed* the average firm by 5.5% raw / 4.1% market-adjusted. — [Mo & Wang SSE thesis](http://arc.hhs.se/download.aspx?MediumId=4214) **[student]**
- Contrary: a Lund study finds abnormal returns persist. — [Lund thesis](https://lup.lub.lu.se/luur/download?func=downloadFile&recordOId=8912857&fileOId=8912865) **[student]**
- South Africa: Atwood (2012) finds a full replication not statistically significant on the JSE. — [UCT](https://open.uct.ac.za/bitstreams/a0a1009f-d561-4857-bdae-3b62dc91e8d6/download)
- Krauss, Krüger & Beerstecher (2015) run an adapted out-of-sample US test. — [FAU working paper](https://www.iwf.rw.fau.de/files/2016/03/13-2015.pdf) (results not extracted)
- A 2026 literature review: reported F-score returns "differ substantially depending on sample periods, portfolio construction, and rebalancing frequency." — [Podgórski 2026](https://managementpapers.polsl.pl/wp-content/uploads/2026/05/245-Podgorski.pdf)

**Net-nets (NCAV)**
- Bildersee, Cheh & Zutshi (1993, *Japan and the World Economy*) test Japan from April 1975 to March 1988. The NCAV portfolio returned **20.55%/yr vs 16.63%** for the market index. — [RePEc record](https://ideas.repec.org/a/eee/japwor/v5y1993i3p197-215.html); [Nasdaq/Alpha Architect "Testing Graham's NCAV strategy"](https://www.nasdaq.com/articles/testing-grahams-net-current-asset-value-strategy-part-1-2017-03-02)
- Across multiple markets, "stocks meeting Graham's NCAV criterion outperform a broad market average," though designs differ widely. — [Nasdaq/Alpha Architect](https://www.nasdaq.com/articles/testing-grahams-net-current-asset-value-strategy-part-1-2017-03-02)
- Oppenheimer (1986) covers the US 1970-1983. Alpha Architect argues the figures in Oppenheimer's Table V (as quoted by Montier) are **arithmetic, not geometric, means**. It flags the Japan figures because the sample overlaps the late-1980s bubble. — [Alpha Architect (search snippet; fetch blocked)](https://alphaarchitect.com/ben-grahams-net-current-asset-value-net-net-strategy/); [Alpha Architect "Graham's net-nets: outdated or outstanding?"](https://alphaarchitect.com/an-analysis-of-grahams-net-nets-outdated-or-outstanding/)
- UK: "Testing Benjamin Graham's Net Current Asset Value Strategy in London" (*Journal of Investing*, 2008, Xiao & Arnold). — [Wikipedia NCAV](https://en.wikipedia.org/wiki/Net_current_asset_value). Return figures were not retrieved.

### Inferences
- The US F-score's original long-short alpha appears largely gone in simple-return terms post-2000. The surviving value is as a **loser filter** (avoiding low-F, distressed value traps) and in ex-US markets, where about 10%/yr long-short spreads persisted through 2018.
- Net-nets have consistently strong backtests across countries. However, they are tiny, illiquid, few in number in the US since the 1980s, and quoted returns are often arithmetic means. That overstates compounding and hides a fat left tail.
- Japan's net-net universe is the largest in developed markets, but the cleanest peer-reviewed Japan evidence found here is the 1975-1988 study.

### Gaps
- Oppenheimer's exact figures were not verified from the primary paper. The commonly cited ~29%/yr vs ~11.5% for 1970-83 comes from memory and Montier.
- Carlisle's and Montier's own net-net backtests (e.g., Montier's ~35%/yr global 1985-2007 claim) are unverified.
- Post-2010 Japan net-net performance: no primary source found.
- Xiao & Arnold UK returns: not retrieved.

## Q4. Magic Formula: actual live performance (Gotham funds) and independent backtests (Larkin; Persson & Selander for Europe)

### Takeaway
Greenblatt's book claims about 30.8%/yr vs 12.4% for the S&P 500 over 1988-2004 (some sources say 33% vs 14%). Independent backtests confirm a positive but much smaller and highly specification-sensitive premium. A European study reports top-ranked Magic Formula stocks returned 182.8% cumulative vs 30.5% for the market over June 1999 to June 2011. Live results exist only through Gotham's funds. Alpha Architect reported Gotham Absolute Return outperforming by more than 6.75%/yr after fees over its early life, but that fund uses a long/short structure (top quintile long 120%, bottom quintile short 60%), not the retail screen.

### Cited Findings
- Greenblatt's original backtest: **30.8%/yr vs 12.4%** for the S&P 500, 1988-2004 — [quant-investing](https://quant-investing.com/backtests/backtests/2018/10/29/magic-formula-investment-strategy-back-test) **[vendor]**. Another source says **33% vs 14%** — [Reasonable Deviations critique](https://reasonabledeviations.com/2020/06/08/greenblatt-magic-formula/). The book's numbers are from the strategy's promoter.
- Gotham Absolute Return Fund (the live implementation): Alpha Architect reported after-fee outperformance **above 6.75%/yr annualized** over the period it examined. Structure: long the top quintile (about 200 firms, 120%), short the bottom quintile (60%). The mutual-fund wrapper distributes taxes annually. — [Alpha Architect / Gurufocus repost](https://www.gurufocus.com/news/175088); [Alpha Architect](https://alphaarchitect.com/?p=93653)
- European study "Quantitative Value Investing in Europe" (June 1999 to June 2011): top-ranked Magic Formula stocks returned **182.8% vs 30.5%** for the market cumulatively over 12 years. — [quant-investing summary](https://www.quant-investing.com/blog/magic-formula-complete-guide/) **[vendor]**. The authorship (Persson & Selander?) is **not confirmed**. Persson & Selander (2009) appears to be a Lund master's thesis — [Lund student papers](https://lup.lub.lu.se/student-papers/search/publication/8901228) **[student]**
- Additional theses: Erasmus (Kreft; ten Hoor), NHH. — [Kreft](https://thesis.eur.nl/pub/65582/MasterThesis_MartijnKreft_474788.pdf); [ten Hoor](https://thesis.eur.nl/pub/38619/Hoor-C.-ten-409680-.pdf); [NHH](https://openaccess.nhh.no/nhh-xmlui/bitstream/handle/11250/3052180/masterthesis.pdf?sequence=1); a Polish journal article citing Larkin (2012) — [Poznań REF](https://journals.ue.poznan.pl/REF/article/download/2790/1711/10115)
- Alpha Architect's "ProfitValue vs Magic Formula" (2011) argues EBIT/TEV alone did as well as or better than the combination, and that the backtest is highly unstable. — [Alpha Architect PDF](https://alphaarchitect.com//wp-content/uploads/2011/05/profitvalue_vs_magicformula.pdf); [buyer beware](https://alphaarchitect.com/2014/10/31/long-cheap-short-expensive-buyer-beware/)

### Inferences
- The retail screen's 30%+ backtest should be treated as an in-sample upper bound.
- The live Gotham long/short record shows the ranking (EBIT/EV + ROIC) carried real information in large caps in the late 2000s to early 2010s. Its later underperformance during value's drawdown, and the funds' asset shrinkage, are not documented here.
- Much of the Magic Formula's edge comes from the EBIT/EV (value) leg. The ROC (quality) leg adds modestly.

### Gaps
- Larkin (2009/2012) results were not retrieved.
- Gotham fund performance after 2014 and through 2026 (e.g., Gotham Index Plus, Gotham Enhanced 500) was not retrieved. Several Gotham funds reportedly lagged or closed, but that is unverified.

## Q5. Value's lost decade (2007-2020) and its 2021-2026 recovery: what explains it?

### Takeaway
US HML ran at about -2%/yr from 2007 to mid-2026, with a roughly 58% peak-to-trough drawdown ending in September 2020. Arnott-Harvey-Kalesnik-Linnainmaa attribute the drawdown to (a) the valuation spread between growth and value widening, which explains "the entire drawdown, with room to spare", and (b) book value omitting intangibles. Adjusting for intangibles shortens the drawdown from 13½ to 3½ years. The recovery has been strongest outside the US: EAFE Value +36.5% in 2025 through November, and developed ex-US value about +11.6%/yr over growth since July 2020. In 2026 US large-cap value finally led decisively: Russell 1000 Value +19.3% vs Growth +6.3% year to date at September 30, 2026, and a lead of about 28% by late November per one news source. Valuation spreads remained near their top quartile, leaving room for further mean reversion.

### Cited Findings
- Arnott, Harvey, Kalesnik & Linnainmaa (2021, *FAJ*), "Reports of Value's Death May Be Greatly Exaggerated": the change in the growth-vs-value valuation spread explains the entire drawdown "with room to spare"; capitalizing intangibles outperforms traditional B/P by a wide margin and **shrinks the drawdown from 13½ years to 3½ years**. Both explanations are inconsistent with "value is dead." — [Duke PDF](https://people.duke.edu/~charvey/Research/Published_Papers/P149_Reports_of_values.pdf); [CFA summary](https://rpc.cfainstitute.org/research/financial-analysts-journal/2020/reports-of-values-death-may-be-greatly-exaggerated); [SSRN 3488748](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3488748)
- Amundi: narrowing credit spreads are the most favorable environment for value, and the direction of spreads matters more than their level. — [Amundi "Understanding the Performance of the Equity Value Factor"](https://research-center.amundi.com/files/nuxeo/dl/8a74e59e-d6f9-476d-8199-822b18c347df?inline=)
- MSCI: value-growth valuation gaps are near the top quartile of their long-term range in both the US and international markets. EAFE value's gains came largely from bank profitability. — [MSCI](https://www.msci.com/research-and-insights/blog-post/international-value-has-outshone-us-growth)
- MSCI EAFE Value **+36.5% through Nov 2025** (USD); in the US, growth still led in 2025. — [AllianceBernstein](https://www.alliancebernstein.com/corporate/en/insights/investment-insights/tracking-the-great-value-shift-in-the-global-equity-landscape.html); [IFA](https://www.ifa.com/articles/us-vs-international-value-investment-performance)
- 2026: Russell 1000 Value **+19.3% YTD vs Growth +6.3%** at Sep 30, 2026 (Q3: 2.6% vs 0.9%). — [FTSE Russell US Quarterly Spotlight Q3 2026](https://www.lseg.com/content/dam/ftse-russell/en_us/documents/market-insights/russell-us-index-spotlight/us-russell-quarterly-spotlight-q3-2026.pdf). By November 23, 2026, value led by "nearly 28%" YTD, which would be the widest calendar-year margin since 2000. — [Mitrade news, 2026-11-23](https://www.mitrade.com/insights/news/live-news/article-8-2269999-20261123) **[news aggregator; the measure may differ]**. SSGA: value's YTD lead was about 15 points at July 21, 2026, even though Q1 earnings growth was 19.4% for value vs about 38% for growth. — [SSGA Mind on the Market, 27 July 2026](https://www.ssga.com/us/en/institutional/insights/mind-on-the-market-27-july-2026)
- The Fama-French dashboard gives conflicting late-2026 HML readings, -1.55% vs +3.78% depending on snapshot. — [famafrenchdashboard.com](https://famafrenchdashboard.com/); [value premium explainer](https://famafrenchdashboard.com/learn/value-premium)

### Inferences
- The lost decade looks mainly like **multiple expansion of growth** (rates falling toward zero increased the value of long-duration cash flows) plus **book-value mismeasurement**, not a disappearance of cash-flow-based value. Because of the intangibles issue, earnings- and cash-flow-based value (EV/EBIT, composites) are better choices than pure B/M.
- 2025-26 resembles the spread-compression phase. Because spreads started near the top quartile, the 2026 rebound may still have room. This is speculative.

### Gaps
- Full-year 2025 and 2026 HML / HML-devil (AQR) values could not be verified because fetches were blocked.
- No primary paper retrieved here quantifies the interest-rate channel directly (e.g., duration-based explanations). It is noted only through the Amundi credit-spread finding.

## Q6. Return distribution of selected portfolios: frequency of >30% years, hit rates, downside tail

### Takeaway
I found **no primary source** in this session that tabulates how often value/quality top-decile portfolios return more than 30% in a calendar year. The available evidence is indirect:
- Factor drawdowns are deep: HML about -58%, and Piotroski-style long-shorts lost about 10%/yr over a decade in one practitioner test.
- Negative hedge-return years are "not uncommon" for G-score.
- Net-net and F-score returns are strongly right-skewed. Simple-vs-log return differences change the F-score conclusion, and Oppenheimer's arithmetic means overstate compounding.

### Cited Findings
- HML maximum drawdown is about 58%, troughing in September 2020. — [finobservatory (snippet)](https://finobservatory.org/factors)
- The F-score's post-2000 significance depends on simple vs log returns. That implies a few large winners drive simple-return averages, i.e., right skew. — [Cardiff thesis](https://orca.cardiff.ac.uk/id/eprint/189413/)
- Net-net results are reported as arithmetic means, which overstate geometric compounding when volatility is high. — [Alpha Architect (snippet)](https://alphaarchitect.com/an-analysis-of-grahams-net-nets-outdated-or-outstanding/)
- G-score negative hedge years are "not uncommon." — [Ivey Mohanram](https://www.ivey.uwo.ca/media/3775546/mohanram.pdf)
- Single-year >30% examples: MSCI EAFE Value +36.5% (2025 through November) — [AllianceBernstein](https://www.alliancebernstein.com/corporate/en/insights/investment-insights/tracking-the-great-value-shift-in-the-global-equity-landscape.html). Greenblatt's claimed average of 30.8%/yr implies many >30% years in-sample — [quant-investing](https://quant-investing.com/backtests/backtests/2018/10/29/magic-formula-investment-strategy-back-test) **[vendor]**

### Inferences
- In the original papers, Piotroski's within-high-BM result came largely from avoiding losers, and the winner distribution was right-skewed. Most selected stocks underperform the median while a minority produce big gains, consistent with general stock-return skew. This framing is from my background knowledge of Piotroski (2000), which reported that fewer than half of high-BM stocks earn positive market-adjusted returns. It is **unverified in this session**.
- For a ">30% in a year" framework: diversified value/quality portfolios usually hit >30% only in value-rebound years (e.g., 2000-01, 2003, 2009, 2021, 2025 ex-US). Individual-stock hit rates inside these portfolios are low (roughly 40-50% of stocks beat the market), so the >30% outcome is driven by a minority of positions. This is an inference to verify.

### Gaps
- No calendar-year return distributions (count of years >30%, worst-year returns) were retrieved for: O'Shaughnessy deciles (the book contains base-rate tables, e.g., % of rolling 1-/3-/5-/10-year periods beating All Stocks), Quantitative Value, Magic Formula, or net-nets. Primary-book tables should be consulted directly.
- No source here gives the fraction of individual stocks in Piotroski or net-net portfolios that were winners; that needs the original-paper tables.
- Emerging markets (India, China) evidence for value/quality factor strategies was not reached, beyond the Walkshäusl and Mohr F-score EM results. This is a significant gap given the global scope.
