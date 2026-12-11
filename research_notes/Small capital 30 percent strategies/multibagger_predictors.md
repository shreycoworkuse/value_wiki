# Multibagger Predictors (Ex-Ante) and Needle-Hunting Portfolio Design

Research date: 2026-12-11. **Method caveat:** In this session, direct page and PDF fetching was blocked by network policy (open-access.bcu.ac.uk, quantseeker.com, ideas.repec.org, stockopedia.com all refused). Every finding below comes from search-engine extracts of the cited pages, not full-text reads. Exact regression coefficients and tables from Yartseva (2025) and Bessembinder (2020) could **not** be verified against the primary PDFs. Treat point estimates as "reported by" the cited source.

**Source-quality legend:** [ACAD] peer-reviewed or academic working paper · [VENDOR] firm or newsletter with a product to sell · [SB] survivorship-biased design (studies only stocks that already won and looks backward for traits) · [BLOG] secondary summary.

---

## 1. Yartseva (2025), "The Alchemy of Multibagger Stocks" (BCU CAFE WP 33): predictors and coefficients

### Takeaway
Among 464 US 10-baggers (NYSE/Nasdaq, 2009–2024), the variables reported to predict next-year returns are **cheapness**: high FCF yield (FCF/P) and high book-to-market. Small size and profitability matter too. Short-term (3–6 month) momentum carries a **negative** sign. Years in which **asset growth outpaced EBITDA growth** were followed by lower returns. Headline earnings, sales and FCF growth were **statistically insignificant**. Winners typically started as small, cheap and profitable firms that improved steadily while the market undervalued them. [ACAD working paper, not peer-reviewed; SB: the sample contains only stocks that became 10-baggers]

### Cited Findings
- Paper record: Anna Yartseva, *The Alchemy of Multibagger Stocks: An empirical investigation of factors that drive outperformance in the stock market*, CAFE Working Paper 33, Birmingham City University, Feb 2025. Open-access PDF at open-access.bcu.ac.uk record 16180 (fetch blocked this session) — [BCU open access](https://www.open-access.bcu.ac.uk/16180/); [RePEc/IDEAS](https://ideas.repec.org/p/akf/cafewp/33.html); [BCU Pure portal](https://pureportal.bcu.ac.uk/en/publications/the-alchemy-of-multibagger-stocks-an-empirical-investigation-of-f/); Scribd mirror: [Scribd](https://www.scribd.com/document/911723999/The-Alchemy-of-Multibagger-Stocks-Anna-Yartseva-CAFE-Working-Paper-33-2025)
- Sample: 464 companies with at least 10x returns, 2009–2024, NYSE and Nasdaq — [Stablebread](https://stablebread.com/464-10-baggers-research/); [Stockopedia](https://www.stockopedia.com/content/multibaggers-what-a-new-us-study-confirms-about-our-uk-findings-1036614/)
- **FCF yield:** "A 1% increase in free cash flow yield (FCF/P) was associated with a 7% to 52% increase in future share price return." Another summary attributes the same 7–52% range to "book-to-market *or* FCF/P … across all model specifications." The range spans model specifications, so it is not a single coefficient — [Tradicted](https://www.tradicted.com/research/yartseva-multibagger-2025/); [Stablebread newsletter](https://newsletter.stablebread.com/p/research-on-464-10-baggers)
- FCF yield is described as the most important or dominant predictor and stays influential after controlling for book-to-market. Another summary says the strongest predictors were "free cash flow yield and ROA, not revenue or EPS growth" — [Stablebread](https://stablebread.com/464-10-baggers-research/); [quant-investing.com](https://www.quant-investing.com/blog/find-next-10-bagger-using-data-driven-screening)
- **Size and value (portfolio sorts):** small-cap multibaggers (<$250M market value) reportedly beat the S&P 500 by **37.7%/yr**, against 14.5% for mid-caps and 9.7% for large-caps. High-value (high B/M) portfolios beat it by **34.7%/yr**. The study tested 36 portfolios — [Tradicted](https://www.tradicted.com/research/yartseva-multibagger-2025/); [Stockopedia](https://www.stockopedia.com/content/multibaggers-what-a-new-us-study-confirms-about-our-uk-findings-1036614/)
- **Starting size and valuation:** average starting market cap about **$348M** (2009). Average **forecast P/E of about 11x** at the start. "Regardless of starting size, benefited from low valuations" — [Stockopedia](https://www.stockopedia.com/content/multibaggers-what-a-new-us-study-confirms-about-our-uk-findings-1036614/); [Stablebread](https://stablebread.com/multibagger-stock-studies/)
- **Momentum:** "3-month and 6-month price momentum are consistently negative predictors of next-year returns." Momentum reverses quickly for these stocks — [Tradicted](https://www.tradicted.com/research/yartseva-multibagger-2025/)
- **Investment/asset growth:** the paper uses a dummy for years when asset growth exceeded EBITDA growth. Next-year returns reportedly fell by **4–11 percentage points** in those years. One summary contrasts average asset growth of −6.8% in one group with +40% for "aggressive investors," but sources frame the groups inconsistently — [Stablebread newsletter](https://newsletter.stablebread.com/p/research-on-464-10-baggers)
- **Warning sign:** "lower profitability and stopped investing, especially at moderate or premium valuations" — [Stockopedia](https://www.stockopedia.com/content/multibaggers-what-a-new-us-study-confirms-about-our-uk-findings-1036614/)
- **Earnings growth:** "statistically insignificant" in all its forms. Sales, profit and FCF growth did not reliably predict which stocks became multibaggers — [Stablebread newsletter](https://newsletter.stablebread.com/p/research-on-464-10-baggers); [Tradicted](https://www.tradicted.com/research/yartseva-multibagger-2025/)
- **Dividends:** not statistically significant predictors — [Tradicted](https://www.tradicted.com/research/yartseva-multibagger-2025/)
- Macro variables such as interest rates were included in the model. Direction and size not retrieved — [quant-investing.com](https://www.quant-investing.com/blog/find-next-10-bagger-using-data-driven-screening)
- Profile of winners: "steady performers that gradually improve their operations while the market continues to undervalue them" — [Stablebread](https://stablebread.com/multibagger-stock-studies/)

### Inferences
- The predictors match standard factor premia (value, size, profitability, low investment, short-term reversal) **within an already-selected winner set**. The coefficients describe which winners won *more* in a given year, **not** the probability that a random stock becomes a 10-bagger. A screen built on them is still a factor tilt with a higher hit rate, not a needle detector.
- Practical entry template consistent with the reports: market cap < ~$350M (ideally < $250M), positive and high FCF yield, low P/B and P/E (forward P/E ~11x), ROA/EBITDA positive and improving, asset growth not running ahead of EBITDA growth, and **avoid buying after a sharp 3–6 month run-up** (buy after pullbacks, not breakouts).
- 2009–2024 started at a generational low (March 2009), which flatters small/value multiples. The 37.7%/34.7% excess figures are conditional on the 10-bagger sample. They are not achievable returns.

### Gaps
- Exact coefficient tables, t-stats, panel model spec (fixed effects? GMM?), R², the interest-rate coefficient, and median P/B at entry could not be retrieved (PDF fetch blocked).
- Typical holding period or years-to-10x in Yartseva: not found in extracts. By construction, ≤15 years (2009–2024), implying ≥16.6% CAGR for a 10x over 15 years.
- No out-of-sample test of a Yartseva-style screen on the full universe (including non-winners) was found.

---

## 2. Bessembinder: skewness, "Extreme Stock Market Performers" Parts I–IV

### Takeaway
Long-run stock returns are extremely skewed: about 4% of US stocks account for all net wealth creation, and most stocks underperform T-bills. Eventual decade-best performers suffer deep drawdowns along the way: about −32.5% inside the winning decade and about −51.6% in the prior decade. Top performers tend to be **younger, high-R&D, and coming off deep prior drawdowns**. Worst performers are levered, unprofitable and volatile. Observable characteristics explain **less than 2%** of next-decade return variation. [ACAD]

### Cited Findings
- Majority of CRSP stocks since 1926 have lifetime buy-and-hold returns below one-month T-bills. Positive skewness comes from skewed monthly returns plus compounding (JFE 2018, 129(3): 440–457) — [RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:129:y:2018:i:3:p:440-457); [ASU W.P. Carey](https://wpcarey.asu.edu/department-finance/faculty-research/do-stocks-outperform-treasury-bills)
- About 58% of stocks failed to beat T-bills over their lives, 38% beat them modestly, and the top **4%** explain the whole net gain of the US market — [ASU blog](https://blogs.wpcarey.asu.edu/20180917-do-stocks-outperform-treasury-bills); [Alpha Architect](https://alphaarchitect.com/2017/01/26/treasury-bills-outperform-stocks-say/)
- Global follow-up 1991–2020: 55.2% of US and 57.4% of non-US stocks underperform one-month T-bills — [ASU](https://wpcarey.asu.edu/department-finance/faculty-research/do-stocks-outperform-treasury-bills)
- 83 firms (0.32% of all stocks) created 50% of shareholder wealth, 1926–2019 — [CXO Advisory](https://www.cxoadvisory.com/equity-premium/behaviors-and-characteristics-of-top-stocks/); [The Idea Farm](https://theideafarm.com/markets/extreme-stock-market-performers-part-iii-what-are-their-observable-characteristics/)
- **Part I (drawdowns):** for the 100 best stocks in each decade (1950–2019), the average max drawdown *within* the winning decade is **−32.5%, lasting 10 months**. In the *preceding* decade it is **−51.6%, lasting 22 months**. CXO cautions that there are only about 7 independent decade horizons — [The Idea Farm, Part I](https://theideafarm.com/markets/extreme-stock-market-performers-part-i/); [CXO Advisory](https://www.cxoadvisory.com/equity-premium/behaviors-and-characteristics-of-top-stocks/)
- **Part II:** technology stocks appear more often on the worst-performer list than on the best — [Google Books record](https://books.google.com/books/about/Extreme_Stock_Market_Performers_Part_II.html?id=c1r1zgEACAAJ); [Baillie Gifford "Lessons from Bessembinder"](https://media.bailliegifford.com/mws/affgqguh/20240531102652_lessons-from-bessembinder-pdf.pdf) [VENDOR]
- **Part III:** the largest *wealth* creators were older firms with steadier returns. The highest *percentage-return* firms were younger and more volatile — [The Idea Farm, Part III](https://theideafarm.com/markets/extreme-stock-market-performers-part-iii-what-are-their-observable-characteristics/)
- **Part IV:** top-return firms are younger, had larger prior-decade drawdowns and higher R&D. Worst performers are more levered, less profitable, more volatile, and spend less on R&D. "More than 98%" of next-decade variation is unexplained (another secondary source says about 7.6% is explained, a conflict) — [SSRN Part IV](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3657612); [CXO Advisory](https://www.cxoadvisory.com/equity-premium/behaviors-and-characteristics-of-top-stocks/); [Evidence Investor / Klement](https://www.evidenceinvestor.com/post/how-hard-is-it-to-find-the-next-amazon)

### Inferences
- A needle-hunting portfolio **must tolerate −30% to −50% drawdowns in eventual winners**. A tight mechanical stop-loss (e.g. −20%) would have ejected most decade-winners. Loss control should come from **position size and thesis-based exits**, not price stops.
- "Coming off a deep prior drawdown" (Bessembinder) and "negative 3–6 month momentum" (Yartseva) agree: buying beaten-down but fundamentally improving small caps is consistent with both.
- The explained variance is under 2%, so even the best screen leaves outcomes mostly random. Diversification across many needles is mandatory.

### Gaps
- Part I's full-text figures (e.g. the share of winners with >50% drawdown) not retrieved. Exact Part IV regression coefficients not retrieved.

---

## 3. Mayer (*100 Baggers*), Phelps (*100 to 1*): traits and backtests

### Takeaway
Mayer, following Phelps, found about 365 US 100-baggers (1962–2014). The median start was a small company (about $500M market cap, about $170M sales). Reaching 100x typically took about 20–26 years (≈20–26% CAGR). The "twin engines" are earnings growth plus multiple expansion. The book also stresses high ROE with reinvestment runway, owner-operators, and "coffee-can" holding. **I found no rigorous published backtest (Alpha Architect, Validea, Turtle Bay or similar) of a 100-bagger screen.** Online "Mayer screens" publish no performance. [SB; book; BLOG]

### Cited Findings
- About 365 stocks that rose ≥100x, 1962–2014, roughly the same count Phelps had found for his earlier period (1932–1971) — [TheNational](https://www.thenationalnews.com/business/money/are-stocks-that-multiply-100-times-in-value-a-myth-1.621322); [Livewire](https://livewiremarkets.com/wires/100-baggers-common-traits)
- Median market cap at start about **$500M**. Median sales about **$170M** — [Stablebread on Mayer screen](https://stablebread.com/chris-mayer-100-baggers-screen/); [TheNational](https://www.thenationalnews.com/business/money/are-stocks-that-multiply-100-times-in-value-a-myth-1.621322)
- Time to 100x: "on average 26 years" (also called the median elsewhere), against "approximately 17 years … CAGR around 26%" in another summary (a conflict). Mayer: most cases need 20–25 years of high performance — [The Investor's Podcast](https://www.theinvestorspodcast.com/articles/100-bagger-stocks/); [Seedly](https://blog.seedly.sg/100-baggers-by-christopher-mayer)
- Mayer-inspired screen thresholds (vendor tool): ROE ≥20%, sales growth ≥10%, gross margin ≥30%. **No backtest published** — [alphigma 100-Bagger Screener](https://100baggers.alphigma.com/); also [Screener.in Mayer screen](https://www.screener.in/screens/113133/100-baggers-by-mayer/) and [StockInvestorIQ](https://stockinvestoriq.com/multi-bagger-stock-screener/), which says true 100-baggers are "extremely rare"
- Porter & Company mirror of Mayer's book PDF (2023 edition) — [Porter & Co](https://members.porterandcompanyresearch.com/wp-content/uploads/2023/12/100-Baggers-2023.pdf) [VENDOR]

### Inferences
- A 100x in 20–26 years ≈ 19–26% CAGR. A 30%/yr target over 5 years (3.7x) is a **3–5 bagger** pace, not a 100-bagger pace. 100-baggers matter only through very long holding.
- Twin engines: if EPS grows 20%/yr for 10 years (6.2x) and P/E re-rates from 10x to 25x (2.5x), the stock returns ≈15.5x (≈31.5% CAGR). Low entry multiple is the cheapest source of the second engine. This matches Yartseva's low-P/E, high-FCF-yield findings and Motilal Oswal's "P" (below).

### Gaps
- No quantitative out-of-sample backtest of Mayer/Phelps traits found from Alpha Architect, Validea or Turtle Bay. The ROE ≥20% threshold and "owner-operator" frequency were not confirmed from the book text in this session.

---

## 4. Indian multibaggers: Motilal Oswal (SQGLP / QGLP), Marcellus, Ambit Coffee Can

### Takeaway
Motilal Oswal's 19th Wealth Creation Study (2014) found **47 "enduring" Indian 100-baggers** over the 20 years to March 2014, averaging about **12 years to 100x (≈47% CAGR)**. Its SQGLP traits are Size small, high Quality, high Growth, Longevity, favourable Price. It advised not paying more than about 1.5x market P/E (≈25x then). Indian quality-compounder ("coffee can") products have delivered modest excess returns, not multibagger-scale portfolio returns. [VENDOR; SB]

### Cited Findings
- 47 enduring 100x stocks, 20 years ending March 2014. Average about 12 years to 100x, 47% CAGR. Fizzled bubble stocks excluded (dates conflict across summaries) — [Motilal Oswal WCS 2014 PDF](https://www.motilaloswal.com/content/dam/mofsl-website-adobe/investor-relations/wealth-creation/wc19.pdf); [MO WCS series 19](https://www.motilaloswalwcs.com/wcs-series-19); [ValueWalk](https://www.valuewalk.com/100x-power-growth-wealth-creation-motilal-oswal-2009-2014/)
- Price rule: avoid paying more than 1.5x the market P/E of 16–17x, so a ≈25x ceiling. Caveat: cyclicals at the bottom of the cycle show high P/E on depressed earnings — [DNA India column by Agrawal](https://www.dnaindia.com/business/column-100x-the-power-of-growth-in-wealth-creation-2049911); [HedgeFundAlpha](https://hedgefundalpha.com/strategies/100x-power-growth-wealth-creation/)
- Size: small and little-known, with low analyst coverage, low institutional holding and low volumes. A hunting-ground ceiling of about USD0.5bn (INR30bn) comes from a secondary blog, unverified — [Sanjay Meena summary](https://www.sanjaymeena.io/investing/motilal_100x_study/)
- Stocks at an absolute P/E ≥50x were "mostly wealth destroyers" over the next 3 years (edition not specified) — [Value Research](https://www.valueresearchonline.com/stories/46396/raamdeo-agrawal-s-wealth-creation-secrets/)
- QGLP is MO's house philosophy. The 25th study (2020) gave a 25-question QGLP checklist — [MO QGLP booklet](https://www.motilaloswalmf.com/Campaigns/QGLPContest/images/QGLP-Booklet.pdf); [MO wealth creation index](https://www.motilaloswal.com/wealth-creation-study)
- Ambit Coffee Can Portfolio (inception June 2017): since-inception CAGR 16.9% vs Nifty 50 TRI 15.2%, max drawdown −17.1% vs −29.1% (April 2024 deck) — [Ambit PPT](https://www.ambit.co/public/Ambit%20Coffee%20Can%20Portfolio%20PPT.pdf). A third-party review reports a 5-year CAGR of 8.1% vs 10.0% benchmark and a 7-year CAGR of 12.8% vs 11.9% — [Holistic Investment](https://www.holisticinvestment.in/ambit-coffee-can-portfolio-pms-review-good-bad-insights-analysis/)
- Marcellus Consistent Compounders deck shows an illustrative "twin-filter" sample at 20–30% p.a. INR, explicitly not the model portfolio — [Marcellus deck](https://marcellus.in/wp-content/uploads/product-decks/ccp-direct.pdf) [VENDOR, illustrative backtest]

### Inferences
- India's 100x pace (~12 years) was far faster than the US (~20–26 years), helped by high nominal GDP growth and low starting valuations in the 1990s and 2000s. That window may not repeat at today's higher Indian small-cap multiples.
- Quality-at-any-price compounder baskets give index-plus returns. The multibagger edge in the Indian evidence comes from **small size plus a reasonable price at entry**, not quality alone.

### Gaps
- Median entry P/E and market cap of the 47 Indian 100-baggers were not retrieved. Latest (30th, 2025) study P/E guidance not retrieved. Ambit/Marcellus 10-year realised CAGRs not available.

---

## 5. Other markets (UK, global, Japan) and what NOT to buy (lottery/MAX)

### Takeaway
UK and global practitioner studies repeat the pattern: small start, high ROCE, low debt, moderate P/E, simple scalable models, and frequent acquisition-led growth. Japanese evidence is anecdotal (blogs): small cap ≤¥15bn and Growth/Mothers listings. Academic evidence says **avoid lottery-like stocks** (high recent max daily return): the highest-MAX decile underperforms by more than 1%/month.

### Cited Findings
- **UK (Stockopedia, top 10 LSE/AIM performers Apr 2013–Apr 2023, start cap ≥£50M):** traits were High StockRank, small size, high ROCE, low debt and moderate P/E. None of the top ten were tech or biotech. 7 of 10 had very simple scalable models [VENDOR; SB; n=10] — [Stockopedia Makings of a Multibagger](https://www.stockopedia.com/academy/reports/makings-of-a-multibagger); [Stockopedia US/UK comparison](https://www.stockopedia.com/content/multibaggers-what-a-new-us-study-confirms-about-our-uk-findings-1036614/)
- **Global (Alta Fox Capital 2020):** 104 stocks with >350% 5-year TSR, cap $150M–$10B, excluding energy, materials and financials, with positive TTM EBITDA, ADV >$200k and positive revenue growth. Only 15 of 104 started with EBITDA > $50M. Per a secondary blog, 56% used acquisitions as a key driver, about 17% won step-change contracts and about 17% were COVID beneficiaries [VENDOR; SB] — [Alta Fox PDF](https://www.altafoxcapital.com/s/Makings-of-a-MultiBagger.pdf); [Acquirer's Multiple](https://acquirersmultiple.com/2020/11/alta-fox-makings-of-a-multibagger/); [Multibagger Ideas](https://multibaggerideas.substack.com/p/a-masterclass-in-what-actually-drives)
- **Japan:** a blog study of about 50 ten-baggers in the past decade found 80% had a market cap ≤¥15bn at the start. About 30 companies 10x'd in 2020–2024, concentrated in Mothers/Growth. Catalysts were business transformation, new businesses, capital alliances, M&A and policy themes [BLOG; SB; unverified] — [note.com 小型成長株投資](https://note.com/kogatakabufund/n/n1d5d79d5440a?hl=en); [note.com トラオ](https://note.com/torao_aicolumn/n/n36d3caaa327b?hl=en). Japanese small caps look cheaper on PBR partly because of high equity ratios — [IPE](https://www.ipe.com/japan-an-abundance-of-stock-and-plenty-of-value/10003818.article). The governance and activism tailwind is covered in [JRI 2026](https://www.jri.co.jp/en/MediaLibrary/file/english/periodical/jrirj/2026/9/yoshida.pdf)
- **Lottery/MAX:** Bali, Cakici and Whitelaw (JFE 2011, 99(2): 427–446) report that the average raw and risk-adjusted return difference between the lowest- and highest-MAX deciles exceeds **1% per month** — [NBER w14804](https://www.nber.org/papers/w14804.pdf); [RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:99:y:2011:i:2:p:427-446). A replication finds significantly negative risk-adjusted returns driven by high-MAX stocks — [Fong chapter, RePEc](https://econpapers.repec.org/RePEc:pal:palchp:978-1-137-38173-6_7). An alternative explanation is overreaction rather than lottery preference — [Gorman et al.](https://cfr.ivo-welch.info/published/papers/gorman2021could.pdf)

### Inferences
- "What not to buy" list: high-MAX/recent-spike stocks, hot-theme stocks after a run (Yartseva's negative short-term momentum), P/E ≥50 (Motilal Oswal), levered, unprofitable and high-volatility names (Bessembinder Part IV), and asset growth running ahead of EBITDA.
- Acquisition-led roll-ups are a recurring global multibagger archetype (Alta Fox) but also a frequent blow-up source. Capital-allocation track record is the key diligence item.

### Gaps
- No rigorous academic Japan or emerging-markets multibagger study was found (only blogs). No Europe-wide study beyond the UK top-10 and Alta Fox.

---

## 6. Portfolio math for needle hunting (basket size, sizing, return distribution)

### Takeaway
Under honest hit-rate assumptions, an equal-weight, no-averaging-down, let-winners-run basket of 20–30 screened small caps has a **5-year expected CAGR around 10–14%**, not 30%. A 30% CAGR (3.7x in 5 years) requires a 10x hit rate of roughly **25–30%** if the rest average break-even, which no study supports. Needle hunting is a positive-skew tilt. Basket size (≥20) mostly reduces the chance of a total miss, and it does not raise the expected return.

### Cited Findings
- Base rates: most stocks underperform T-bills and about 4% create all net wealth — [ASU](https://blogs.wpcarey.asu.edu/20180917-do-stocks-outperform-treasury-bills). Characteristics explain less than 2% of decade outcomes — [CXO Advisory](https://www.cxoadvisory.com/equity-premium/behaviors-and-characteristics-of-top-stocks/)
- Eventual winners average −32.5% (within-decade) to −51.6% (prior-decade) max drawdowns — [The Idea Farm, Part I](https://theideafarm.com/markets/extreme-stock-market-performers-part-i/)

### Inferences (own Monte Carlo, 20,000 runs, 5-year horizon, equal weight, no rebalancing; outcome distributions are illustrative assumptions, not sourced)
Per-stock 5-year outcome assumptions:
- Scenario B (realistic generic small-cap screen): 10x 2%, 3x 10%, 1.5x 25%, 0.8x 33%, 0.3x 30% → EV 1.23x (4.2% CAGR)
- Scenario A (good Yartseva/SQGLP-style screen): 10x 5%, 3x 15%, 1.5x 25%, 0.8x 30%, 0.3x 25% → EV 1.64x (10.4% CAGR)
- Scenario C (skilled picker): 10x 8%, 3x 17%, 1.5x 25%, 0.8x 28%, 0.2x 22% → EV 1.95x (14.3% CAGR)

| Scen | N | P10 CAGR | Median CAGR | P90 CAGR | P(5y loss) | P(≥30% CAGR) |
|---|---|---|---|---|---|---|
| A | 10 | −1.9% | 8.0% | 20.5% | 15% | 1% |
| A | 20 | 1.6% | 9.7% | 17.9% | 6% | ~0% |
| A | 30 | 3.3% | 9.9% | 16.6% | 2% | ~0% |
| B | 20 | −2.9% | 3.1% | 10.9% | 27% | ~0% |
| C | 10 | 0.8% | 13.5% | 24.9% | 9% | 3% |
| C | 20 | 4.6% | 13.8% | 22.0% | 2% | ~0% |

- Required hit rate: basket multiple = p·10 + (1−p)·m_rest. For 3.71x (30% CAGR × 5y) with m_rest = 1.0, p ≈ 30%. With m_rest = 0.8, p ≈ 32%. Even with 3x outcomes counted, roughly 1 in 3 positions must be a big winner.
- Small N (8–12) widens the distribution: more chance of both 25%+ and of losses. Larger N converges to the screen's EV. **Concentration only pays if the picker's per-stock EV is genuinely higher.**
- Kelly for skewed binary bets: f* = p − (1−p)/b, where b is net odds. For a 10x (b=9) with p=5% and the rest −100%: f* = 0.05 − 0.95/9 ≈ −5.6%, a **negative edge, so do not bet**. With p=15%: f* ≈ 5.6%. Realistic outcome sets are not binary (losers keep about 50–80% of value), which raises f*. Equal-weighting 20–30 positions at 3–5% each is roughly in line with half-Kelly for a moderately positive edge. Averaging down increases exposure to the most common outcome (the loser), and Bessembinder's data show winners also draw down, so the "no averaging down" rule should be paired with "no forced selling on drawdown alone."
- Let winners run: in a skewed distribution, trimming winners truncates the right tail that funds the whole basket. Rebalancing to equal weight systematically sells the eventual 10x.
- Recycling capital from dead-money and thesis-broken positions into fresh screen candidates each year is not modelled above, but raises effective EV if the screen has an edge.

### Gaps
- No published empirical hit rate of "10x within 5 years" for any ex-ante screen (Yartseva-style or SQGLP) on the full universe including losers was found. That is the single most important missing number.

---

## 7. Turning-point signals (margin inflection, operating leverage, capex done, deleveraging, insider/promoter buying)

### Takeaway
Few rigorous studies isolate turning points for multibaggers. The best academic evidence is for **opportunistic insider buying** (about 82 bp/month abnormal return). Yartseva's asset-growth-vs-EBITDA finding supports buying **after** capacity expansion, once EBITDA catches up. Practitioner studies cite acquisitions, step-change contracts and business transformation as catalysts.

### Cited Findings
- Opportunistic (non-routine) insider trades earn a value-weighted abnormal return of **82 bp/month**. Routine trades earn about 0. The most informed are local, non-executive insiders at poorly governed, geographically concentrated firms (1986–2007; JF 67: 1009–1044) — [NBER w16454](https://www.nber.org/papers/w16454); [NBER Digest](https://www.nber.org/digest/apr11/decoding-inside-information)
- Asset growth exceeding EBITDA growth predicts 4–11 pp lower next-year returns — [Stablebread newsletter](https://newsletter.stablebread.com/p/research-on-464-10-baggers)
- Catalysts in global multibaggers were M&A (56%), step-change contracts (~17%) and demand shocks (~17%) — [Multibagger Ideas on Alta Fox](https://multibaggerideas.substack.com/p/a-masterclass-in-what-actually-drives)
- Japanese 10-baggers often re-rated after business transformation, capital alliances or M&A — [note.com トラオ](https://note.com/torao_aicolumn/n/n36d3caaa327b?hl=en)
- Bessembinder: top decade performers came off large prior-decade drawdowns — [CXO Advisory](https://www.cxoadvisory.com/equity-premium/behaviors-and-characteristics-of-top-stocks/)

### Inferences
- A composite "turning point" checklist consistent with the evidence:
  1. Prior deep drawdown, with the stock now basing (not spiking: avoid high MAX).
  2. Capex cycle completed, so asset growth slows while EBITDA growth accelerates (operating leverage).
  3. FCF turning positive, with FCF yield high on the current market cap.
  4. Net debt falling.
  5. Opportunistic insider or promoter buying.
  6. Still low P/E and P/B (≤~11–15x forward P/E, low P/B), small cap, low coverage.

### Gaps
- No quantitative studies were found on margin-inflection or capex-completion signals specifically for multibaggers. Promoter-buying evidence for India was not retrieved. Small-cap-specific insider alpha was not retrieved.
