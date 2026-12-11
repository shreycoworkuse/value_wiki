# Replication of Anomaly Research and Base Rates for 30%+ Annual Returns

Research notes, December 2026. Scope: how reliable published stock-return anomaly research is; base rates for sustaining 30%+ CAGR; structural sources of persistent edge. Note: the WebFetch tool could not reach several hosts in this session (awealthofcommonsense.com, pages.stern.nyu.edu), so most findings rest on search-result summaries of primary sources rather than full-text reads. Figures marked "verify" should be checked against the primary document before publication.

---

## Q1. Which research methods are flawed, which anomalies are robust, and which red flags should invalidate a claim?

### Takeaway
Two camps disagree about whether there is a "replication crisis", but they agree on what matters in practice. Most published anomalies can be reproduced mechanically on the original data (Chen & Zimmermann: about 98% of clearly significant predictors). A large share fail, or shrink sharply, once you value-weight, drop microcaps, apply a multiple-testing hurdle (t > 3), subtract trading costs, or look after publication (decay of roughly 32 to 58%). Jensen, Kelly & Pedersen counter that most factors replicate across 93 countries and cluster into 13 themes, but even on their reading the surviving effects are modest, on the order of a few percent a year. None of them supports 30%+.

### Cited Findings

**Multiple testing / data snooping**
- Harvey, Liu & Zhu (RFS 2016) catalogue hundreds of proposed factors (commonly cited as 316 candidates from 313 papers; other counts give 314). They estimate that a newly discovered factor needs a t-ratio above about 3.0, not 2.0, and argue that "most claimed research findings in financial economics are likely false." — [NBER w20592](https://nber.org/papers/w20592); [RFS listing](https://ideas.repec.org/a/oup/rfinst/v29y2016i1p5-68..html)
- A companion analysis of the same candidate set finds that only 24 characteristics are priced with |t| ≥ 3.0. — [NBER w22894](https://www.nber.org/papers/w22894.pdf) (search-snippet attribution; verify)

**Hou, Xue & Zhang "Replicating Anomalies" (RFS 2020)**
- The study covers 452 anomalies. When microcaps are mitigated with NYSE breakpoints and value-weighted returns, 65% fail |t| ≥ 1.96, including 96% of the "trading frictions" category. A multiple-testing hurdle of t = 2.78 raises the failure rate to 82%. The 2017 NBER version reported 286 of 447 (64%). — [NBER w23394](https://nber.org/papers/w23394); [RePEc RFS 33(5):2019-2133](https://econpapers.repec.org/RePEc:oup:rfinst:v:33:y:2020:i:5:p:2019-2133.)
- Microcaps are about 3% of NYSE-Amex-NASDAQ market cap but about 60% of the number of stocks (citing Fama & French 2008). HXZ argue that because these stocks are costly to trade, anomalies in them are "more apparent than real." Even the anomalies that replicate have much smaller magnitudes than originally reported. — [NBER w23394](https://www.nber.org/papers/w23394.pdf); [Alpha Architect summary](https://alphaarchitect.com/2017/10/replicating-anomalies/)

**Counter-view: Jensen, Kelly & Pedersen (JF 2023, vol. 78 no. 5)**
- The authors use a Bayesian model that accounts for publication bias and multiple testing, applied to 153 factors across 93 countries. The majority replicate, cluster into 13 themes, and work out of sample internationally. They argue that the large number of factors strengthens the evidence rather than weakening it. — [NBER w28432](https://nber.org/system/files/working_papers/w28432/w28432.pdf); [CBS publisher version](https://research-api.cbs.dk/ws/portalfiles/portal/95651880/theis_ingerslev_jensen_et_al_is_there_a_replication_crisis_in_finance_publishersversion.pdf)
- They contrast their result with HXZ's roughly 35% replication rate. Summaries cite a Bayesian replication rate of about 82 to 85%; the exact figure should be verified in the paper. The data is public at jkpfactors.com. — [Columbia stat-modeling blog discussion](https://statmodeling.stat.columbia.edu/?p=45279); [Alpha Architect](https://alphaarchitect.com/2024/11/factors-are-global-respectable-and-repeatable/)

**Chen & Zimmermann open-source asset pricing (Critical Finance Review 2022)**
- The project reproduces 319 characteristics. Of the 161 that were clearly significant in the original papers, 98% of the long-short reproductions have t > 1.96. The 44 with mixed original evidence average t of about 2. — [Federal Reserve FEDS 2021-037](https://www.federalreserve.gov/econres/feds/files/2021-037pap.pdf); [SSRN 3604626](https://papers.ssrn.com/abstract=3604626)
- Their separate "Publication Bias in Asset Pricing Research" estimates publication bias at only about 10 to 15% of in-sample returns, and argues it is not dominant. — [arXiv 2209.13623](https://arxiv.org/pdf/2209.13623)
- Reconciliation: reproducibility on the original method (Chen & Zimmermann) is not the same as robustness to value-weighting, microcap exclusion and costs (HXZ). These are different questions.

**Post-publication decay: McLean & Pontiff (JF 2016)**
- The study covers 97 predictors from 79 papers. Returns decline after publication but do not disappear. Different versions and measures give different figures: about 26% decay out of sample (a statistical-bias effect), about 58% post-publication, and an implied publication-driven decline of about 32%. Earlier working papers cited about 35%, and later slides state that "53% remains." Use the 26%/58%/32% trio only with a citation to the published JF paper (doi 10.1111/jofi.12365). — [Gwern PDF of the 2016 paper](https://Www.Gwern.net/doc/economics/2016-mclean.pdf); [RePEc JF 71(1):5-32](https://econpapers.repec.org/RePEc:bla:jfinan:v:71:y:2016:i:1:p:5-32); [NBER slides](https://conference.nber.org/conf_papers/f204830/f204830.slides.pdf)

**Transaction costs: Novy-Marx & Velikov (RFS 2016)**
- Trading costs always reduce profitability and significance. Most anomalies with turnover below 50% per month still earn significant net spreads when built to mitigate costs, but few high-turnover anomalies do. A buy/hold spread (stricter rules for opening a position than for keeping it) is the most effective way to cut costs. Size, value and profitability have the greatest capacity for new capital. — [NBER w20721](https://www.nber.org/papers/w20721); [Author PDF](https://mysimon.rochester.edu/novy-marx/research/ToAatTC.pdf)

**Backtest overfitting: Bailey & López de Prado**
- The Deflated Sharpe Ratio corrects for selection bias under multiple testing and for non-normal returns (skew, kurtosis). It raises the bar for a reported Sharpe ratio as the number of trials grows. — [SSRN 2460551](https://papers.ssrn.com/abstract=2460551)
- The Probability of Backtest Overfitting is estimated through combinatorially symmetric cross-validation (CSCV). — [SSRN 2326253](https://papers.ssrn.com/abstract=2326253)
- Minimum Backtest Length: the expected maximum in-sample Sharpe from pure noise rises with the number of variants tried. A headline example: with a short sample, no more than about 45 variants should be tried before the best one is likely overfit. — [eScholarship PDF](https://escholarship.org/content/qt4w1110bb/qt4w1110bb.pdf) (example figure from search summary; verify)

**Concentration of returns (relevant to "best ideas")**
- Bessembinder (JFE 2018): most CRSP stocks since 1926 have lifetime buy-and-hold returns below one-month T-bills. The best roughly 4% of firms (1,092 of about 26,000) account for all of the net $35 trillion of wealth created in 1926 to 2016. Poorly diversified active strategies therefore usually underperform. Globally, from 1991 to 2020, 55.2% of US and 57.4% of non-US stocks underperformed T-bills. — [ASU W.P. Carey](https://wpcarey.asu.edu/department-finance/faculty-research/do-stocks-outperform-treasury-bills); [JFE RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:129:y:2018:i:3:p:440-457)

### Inferences
- **Robust anomalies:** the most durable themes across HXZ, JKP and Novy-Marx & Velikov are low-turnover, high-capacity ones: value, profitability/quality, investment (asset growth), momentum (net of costs, with buy/hold bands) and low risk. Trading-friction anomalies (short-term reversal, idiosyncratic volatility, illiquidity-based effects) are the most fragile (96% fail in HXZ).
- **Realistic size:** a factor premium after decay and costs is plausibly a low- to mid-single-digit percent a year per factor. Stacking factors does not get you to 30%+ without leverage.
- **Practical test checklist for judging a strategy claim:**
  1. **Hurdle.** Is t ≥ 3, or a deflated Sharpe p < 0.05 after counting all variants tried?
  2. **Weighting.** Does it work value-weighted, excluding microcaps (NYSE 20th-percentile breakpoint)?
  3. **Out of sample.** Does it hold out of sample in time and across countries, after the publication date?
  4. **Costs.** Are returns net of realistic spreads, price impact, borrow fees and shorting constraints? What is monthly turnover (below 50%)?
  5. **Point-in-time data.** Are accounting variables lagged by at least 4 to 6 months, delisting returns included, and the universe free of survivorship bias? Watch for restated fundamentals and index membership at today's date.
  6. **Economic rationale.** Is there a risk or behavioural story the strategy was designed from, rather than fitted afterwards?
  7. **Parameter sensitivity.** Does performance hold across neighbouring parameters, or is it a single peak?
  8. **Concentration of P&L.** Is performance driven by a few stocks or months, or one regime?
  9. **Capacity.** At what AUM does impact erase the edge?
  10. **Live record.** Is there an audited, net-of-fee, live record versus backtest, with any backtest-to-live drop quantified?
- **Red flags that should invalidate a claim:** equal-weighted microcap results; t between 2 and 3 with an undisclosed number of trials; no cost model on high-turnover strategies; unreported delisting returns; fundamentals used at the period-end date; Sharpe above about 2 on monthly long-only equity; and a returns series that starts right after a known regime trough.

### Gaps
- Could not open the full text of HXZ, JKP or McLean & Pontiff. Exact published decay percentages (26/58/32) and JKP's precise replication rate are from summaries and should be verified.
- The MinBTL formula and the "45 variants" example were not verified against the original paper.

---

## Q2. Base rates: is "30%+ per year with high confidence" achievable? What is the honest distribution?

### Takeaway
No. Sustained 30%+ CAGR over 10+ years has been achieved essentially only by:
- a handful of small-capital, concentrated special-situations or value investors (Buffett 1950s, Greenblatt's Gotham at 50% gross / about 30% net 1985 to 1994, possibly Li Lu early on);
- Peter Lynch (29% at Magellan when it was small);
- one capacity-capped quant fund, Medallion (about 66% gross, 39% net, average 1988 to 2018).

Every one of these records decayed with assets, or was deliberately capped. Persistence data says fewer than 1% of top-quartile US equity funds stay top-quartile for five years. Diversified indices give a 30%+ year in roughly one year in five (US), so a single 30% year is common. Compounding 30% for a decade is an extreme tail event.

### Cited Findings

**Fund persistence (SPIVA)**
- **Year-end 2025 US Persistence Scorecard.** Of domestic equity funds in the top quartile in 2021, only 0.46% stayed top quartile through December 2025. None of the top-quartile funds in the reported small-cap categories remained top quartile. Of funds top-quartile in December 2023, about 33% were still top quartile at end-2025 (large cap 28.9%, mid cap 22.7%). — [S&P DJI Persistence Scorecard YE2025 PDF](https://www.spglobal.com/spdji/en/documents/spiva/persistence-scorecard-year-end-2025.pdf); [Advisor Perspectives commentary](https://www.advisorperspectives.com/commentaries/2026/05/08/s-p-persistence-scorecard-reveals-universal-struggles-for-active-strategies)
- 23% of fourth-quartile domestic funds were merged or liquidated within five years, versus 10% of top-quartile funds. This is survivorship that flatters surviving-fund statistics. — [S&P DJI YE2025](https://www.spglobal.com/spdji/en/documents/spiva/persistence-scorecard-year-end-2025.pdf)

**Legendary records and their decay with size**
- **Buffett, 1999 (Businessweek).** "If I was running $1 million today, or $10 million for that matter, I'd be fully invested. … I think I could make you 50% a year on $1 million. No, I know I could. I guarantee that." Also: "it's a huge structural advantage not to have a lot of money," and "the highest rates of return I've ever achieved were in the 1950s." — [AOL/Benzinga coverage](https://www.aol.com/finance/warren-buffett-certain-could-earn-121300309.html); [HedgeFundAlpha](https://hedgefundalpha.com/?p=2008802) (secondary sources disagree on the exact venue; verify against the Businessweek archive)
- **Berkshire.** 1965 to 2024 compounded gain of 19.9% versus 10.4% for the S&P 500. Most of the lead was built in early decades, and since about 2010 the S&P 500 has compounded slightly faster than Berkshire stock. — [Statista](https://www.statista.com/chart/amp/34413/how-berkshire-hathaway-outperformed-the-market-over-60-years); [Webull/Motley Fool-type retrospective](https://www.webull.com/news/16029822567654400) (decade-by-decade table not retrieved; the Berkshire annual letter's performance table is the primary source)
- **Greenblatt, Gotham Capital 1985 to 1994.** About 50.0% annualized before the general partner's incentive allocation, about 30% net to limited partners (one source says 34%). The fund started with about $7M and returned outside capital in 1995. — [Wikipedia](https://en.wikipedia.org/wiki/Joel_Greenblatt); [Hedge Fund Market Wizards ch.15 (O'Reilly)](https://www.oreilly.com/library/view/hedge-fund-market/9781118283615/xhtml/Chapter15.html)
- **Peter Lynch, Magellan 1977 to 1990.** About 29.2% average annual return. He beat the S&P 500 in 11 of 13 years. Magellan was small at the start. — [Wikipedia](https://en.wikipedia.org/wiki/Peter_Lynch); [Fool](https://www.fool.com/investing/how-to-invest/famous-investors/peter-lynch)
- **Walter Schloss 1956 to 2000.** 15.3% compounded (partnership; 15.7% for limited partners per Financial History) versus about 11.2 to 11.5% for the S&P Industrial / S&P 500 (some sources say 10%). He kept assets small deliberately. — [Ivey Ben Graham Centre](https://www.ivey.uwo.ca/bengrahaminvesting/resources/interviews-notes/walter-j-schloss/); [Financial History magazine](https://fhmagazine.org/financial-history-139-fall-2021/0883599001635940960/p29); [Wikipedia](https://en.wikipedia.org/wiki/Walter_Schloss)
- **Mohnish Pabrai, PIF I.** 20.4% annualized July 1999 to June 2008 versus 2.5% for the Dow. Annualized gain fell to 14.8% for 1999 to June 2017 (Dow 6.3%), and returns shrank as assets grew. Cumulative 517% versus 43% for the S&P (circa 2013). — [GuruFocus](https://www.gurufocus.com/news/583117/mohnish-pabrai-learned-well-from-the-masters-and-became-one-himself); [Quartr](https://quartr.com/insights/investment-strategy/mohnish-pabrai-mastering-buffett-s-playbook-to-billion-dollar-success)
- **Li Lu, Himalaya Capital.** 26.4% annualized 1998 to 2010 versus 2.25% for the S&P 500 (Wikipedia). There is no audited public record, and figures of about 30% are described as unverified rumour. — [Wikipedia Himalaya Capital](https://en.wikipedia.org/wiki/Himalaya_Capital); [Yearly Investor Substack](https://yearlyinvestor.substack.com/p/the-great-investors-li-lu-the-worlds)
- **Renaissance Medallion 1988 to 2018.** About 66.1% gross and 39.1% net (Zuckerman appendix). These are simple averages, not CAGR. Fees were 5% management plus up to 44% performance. Bradford Cornell notes that $100 in 1988 would compound to about $399M by 2018. The fund was capacity-capped (about $10B) and closed to outsiders. — [WealthManagement.com](https://www.wealthmanagement.com/alternative-investments/jim-simons-built-the-best-hedge-fund-ever); [Institutional Investor (Cornell)](https://www.institutionalinvestor.com/article/b1k2fymby99nj0/Famed-Medallion-Fund-Stretches-Explanation-to-the-Limit-Professor-Claims); [arXiv 2405.10917](https://arxiv.org/pdf/2405.10917v2)
- **AQR, "Superstar Investors" (Brooks, Tsuji, Villalon, JOI 2019).** Decomposes the records of famous investors including Buffett and Lynch into factor exposures plus residual skill. — [AQR PDF](https://images.aqr.com/-/media/AQR/Documents/Journal-Articles/JOI_Feb19_SuperstarInvestors---Brooks_Tsuji_Villalon.pdf) (not opened; findings not extracted)

**Index frequency of 30%+ years**
- **US.** One count (Ben Carlson, Nov 2024) finds 18 calendar years with 30%+ gains since 1928. For 25%+, the index has done so 23 times since 1926. — [Yahoo Finance](https://finance.yahoo.com/news/p-500-something-only-done-090500401.html); [A Wealth of Common Sense](https://awealthofcommonsense.com/2024/11/30-up-years-in-the-stock-market/) (page not fetchable; snippet only)
- **Conflict on 2024.** One data table lists 2024 S&P 500 total return as +30.03%; the widely reported 2024 total return is about +25%. Treat 2024 as not a 30% year unless verified. 2025 is shown as +15.4%. — [Snowball Analytics table](https://snowball-analytics.com/tools/calculator/sp500/annual-returns)
- **India smallcaps.** Nifty Smallcap 250 returned +48.1% in CY23, +26.4% in CY24 and −6.0% in CY25. Maximum drawdown from the 2018 peak was about 59%. Intra-year declines exceeded 20% in 12 of the 20 calendar years 2005 to 2025. — [Ambit](https://www.ambit.co/?p=5158); [IIFL citing DSP study](https://www.indiainfoline.com/blog/nifty-smallcap-index-history-shows-why-market-timing-is-easier-said-than-done); [Advisorkhoj/Nippon](https://www.advisorkhoj.com/nimf/want-to-invest-in-smallcap-mutual-funds:-consider-nifty-small-cap-250-index)

**Concentrated "best ideas"**
- **Cohen, Polk & Silli (2010).** Managers' highest-conviction holdings outperform, by about 1.2 to 2.6% per quarter depending on specification. The best ideas of small funds outperform those of large funds by about 15% a year (per one version). — [LSE PDF](https://personal.lse.ac.uk/polk/research/BestIdeas.pdf); [HBS Working Knowledge](https://hbswk.hbs.edu/item/best-ideas); [CXO Advisory](https://www.cxoadvisory.com/investing-expertise/best-ideas-of-mutual-fund-managers/)
- **Antón, Cohen & Polk (updated, 37 years of data).** Best-ideas outperformance of about 2.8 to 4.5% a year, depending on benchmark. Results appear to be before transaction costs and fees, and one implementation leaves zero after-fee alpha. — [Top1000funds](https://www.top1000funds.com/research/best-ideas-exist-so-why-do-managers-include-underperformers/); [Behind the Balance Sheet](https://behindthebalancesheet.substack.com/p/do-best-ideas-really-work)

**Kelly / volatility drag**
- Geometric (compound) return is approximately the arithmetic mean minus σ²/2. Doubling volatility quadruples the drag. Kelly maximizes log-wealth growth but assumes known parameters, so estimation error leads to over-betting and ruin. Half-Kelly gives up about 25% of theoretical growth for a large reduction in drawdowns. — [Wikipedia Kelly criterion](https://en.wikipedia.org/wiki/Kelly_criterion); [CFA Institute Enterprising Investor](https://rpc.cfainstitute.org/blogs/enterprising-investor/2018/the-kelly-criterion-you-dont-know-the-half-of-it); [philippdubach "Variance Tax"](https://philippdubach.com/posts/variance-tax/)

### Inferences
- **Honest probability distribution** (my synthesis; not a sourced statistic):
  - For a skilled, disciplined, concentrated small-capital investor, a plausible long-run net CAGR band is about 12 to 20%, with large dispersion. 25%+ over 10+ years is roughly top-1% territory. 30%+ net over 10+ years is achieved by a few dozen documented people across 70 years, almost all with small capital and in specific regimes.
  - "30%+ per year with high confidence" is not supported by any evidence base. Even Medallion's net results came from capacity limits, leverage and massive infrastructure.
- **From memory (unverified in this session).** S&P 500 total-return years of 30% or more include 1927, 1928, 1933, 1935, 1936, 1945, 1950, 1954, 1955, 1958, 1975, 1980, 1985, 1989, 1991, 1995, 1997, 2013 and 2019. That is roughly 19 of about 98 years, about 20%, consistent with Carlson's count of 18. Probability of a 30%+ year is about 1 in 5. The probability of 10 consecutive such years for the index is effectively zero.
- **Concentrated portfolios.**
  - Concentration raises the dispersion of outcomes much more than the expected value. Bessembinder's skewness means the median concentrated portfolio underperforms, while a few hit the right tail.
  - Best-ideas alpha of about 3 to 4.5% a year on top of the market (about 10%) implies an expected 13 to 15% gross. That is not 30%.
  - Higher σ from concentration also raises the volatility drag. For example, at σ = 40% the drag is about 8 percentage points a year.
- **Kelly implications.** With an edge of μ−r = 8% and σ = 30%, full Kelly is about 0.9x exposure, and the expected growth rate g ≈ r + (μ−r)²/(2σ²) is about r + 3.6%. Reaching 30% compound growth requires either a very high Sharpe ratio (about 1 or above sustained) or leverage that Kelly-with-estimation-error does not justify. Recommendation: half-Kelly or less, with position caps.
- **Common pattern of decay.** Every 30%+ record (Buffett partnership, Greenblatt, Lynch, Pabrai, Berkshire) declined as capital grew. Size is the binding constraint.

### Gaps
- Could not retrieve the Berkshire decade-by-decade table, MSCI EM calendar-year frequency of 30%+ years, or a full Nifty Smallcap 250 year-by-year series (needs NSE / MSCI factsheets).
- SPIVA does not report the share of funds with >30% CAGR. No source was found for the number of mutual funds sustaining >30% over 10 years. Expect it to be near zero but undocumented.
- Exact S&P 500 total-return list not verified (Damodaran's site was blocked).
- AQR "Superstar Investors" findings not extracted.

---

## Q3. Behavioural and structural sources of persistent edge

### Takeaway
Edges that persist after publication are those that arbitrageurs cannot or will not exploit. Sources include:
- capital and agency constraints (Shleifer & Vishny);
- noise-trader risk;
- illiquidity and costs (anomalies concentrated in microcaps);
- career and benchmark risk, which deters long-horizon or concentrated bets;
- small-capital advantage (Buffett, Schloss, small-fund best ideas outperforming by about 15% a year).

The same frictions that protect the edge also cap its capacity, so the edge cannot scale.

### Cited Findings
- **Limits of arbitrage.** Real arbitrage is risky and capital-intensive, and is run by agents using outside money. Investors withdraw capital after losses, exactly when mispricing is largest, which limits arbitrage. — [Shleifer & Vishny 1997 PDF](https://ms.mcmaster.ca/%7Egrasselli/ShleiferVishny97.pdf); [NY Fed SR187](https://www.newyorkfed.org/research/staff_reports/sr187.pdf)
- **Noise-trader risk.** This limits arbitrageurs' positions, so prices can stay wrong. — [De Long, Shleifer, Summers & Waldmann 1990](https://gwern.net/doc/economics/1990-delong.pdf)
- **Institutions as a source of anomalies.** Financial institutions not only fail to correct anomalies but can cause them, through agency and constraints. — [Gromb & Vayanos survey, NBER w15821](https://www.nber.org/papers/w15821.pdf)
- **Costs protect anomalies.** Trading-friction anomalies fail value-weighted tests (96% in HXZ), and microcap anomalies are "more apparent than real" because of costs. — [HXZ NBER](https://www.nber.org/papers/w23394.pdf)
- **Small capital advantage.** Buffett: "a huge structural advantage not to have a lot of money" ([AOL](https://www.aol.com/finance/warren-buffett-certain-could-earn-121300309.html)). Best ideas of small funds beat those of large funds by about 15% a year ([Citywire](https://citywire.com/ch/news/why-managers-should-only-buy-5-stocks-and-why-they-shouldn-t/a2392538)). Schloss kept assets small deliberately ([Wikipedia](https://en.wikipedia.org/wiki/Walter_Schloss)).
- **Capacity.** Capacity is inversely related to turnover; size, value and profitability have the most. — [Novy-Marx & Velikov](https://www.nber.org/papers/w20721)

### Inferences
- **Time arbitrage.** Professional managers face quarterly evaluation and redemption risk, so an individual with permanent capital can hold positions through 2 to 3 years of underperformance. This follows from the Shleifer & Vishny capital-withdrawal logic.
- **Where the realistic edge for a small investor lies.** Sources of a realistic, non-replicated edge include:
  - illiquid small and microcaps and special situations (spin-offs, post-bankruptcy, odd-lots, which were Greenblatt's domain);
  - under-covered foreign markets;
  - long-horizon concentrated quality and value.
  The same research shows these areas carry high costs, deep drawdowns (for example, a 59% drawdown in Indian smallcaps) and survivorship-biased hero stories.
- **Tension with Q1.** The arenas where large edges exist (microcaps, illiquid stocks) are precisely where academic backtests are least reliable. A 30% target therefore forces an investor into the domain with the weakest statistical evidence and the highest variance.

### Gaps
- No direct empirical source retrieved on career-risk or benchmark-constraint effects (for example Baker, Bradley & Wurgler on benchmarks and the low-volatility anomaly).
- No source retrieved quantifying time-arbitrage returns, or Greenblatt's "You Can Be a Stock Market Genius" special-situation categories.
