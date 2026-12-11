# Accuracy of fundamental valuation models in explaining US stock prices (literature notes)

Method note: page fetches failed in this session. business.columbia.edu, nber.org and rpc.cfainstitute.org could not be resolved, so no full-text PDFs were read. Every figure below comes from search-engine extracts of abstracts, author pages, or secondary papers that cite the original. Figures I remember from training but could not confirm in a search result are listed under Gaps and marked UNVERIFIED. Check table-level numbers against the original papers before quoting them externally.

## Q1. DCF vs residual income vs dividend models: price fit (FOO 2000, Penman-Sougiannis 1998, CKR 2001, Lundholm-O'Keefe 2001, Frankel-Lee 1998, DHS 1999)

### Takeaway
Two studies (FOO 2000, Penman-Sougiannis 1998) compare the models using each model's own ad hoc terminal value. In both, residual income (RI/AE) gives the smallest price errors: FOO report median absolute error of about 30% for AE, 41% for FCF and 69% for DIV. The ranking comes mostly from how much of the value sits in the terminal value: 21% for AE, 82% for FCF and 65% for DIV in FOO. With consistent assumptions, or a market-based terminal value, the models are equivalent (Lundholm-O'Keefe 2001; Courteau-Kao-Richardson 2001). With a Value Line terminal price, CKR found DCF slightly more accurate than RI. The lesson is that the terminal-value specification drives accuracy, not the model family.

### Cited Findings
- **Francis, Olsson & Oswald (2000), JAR 38(1):45-70.** Uses Value Line annual forecasts (5-year horizon) for publicly traded firms. Accuracy is measured as distance from the current price. Median absolute prediction error: AE about 30%, FCF about 41%, DIV about 69%. AE error is "roughly three-quarters" of FCF error and less than half of DIV error. The AE median accuracy is significantly better than FCF, and both beat DIV. — [Duke Scholars abstract](https://scholars.duke.edu/individual/pub771718); [Semantic Scholar](https://www.semanticscholar.org/paper/Comparing-the-Accuracy-and-Explainability-of-Free-Francis-Olsson/c871c67b5d4010d8c14cd779613de92ed8dd6848); figures quoted in [Tilburg thesis, Evaluating the Accuracy of Valuation Models: US firms](http://arno.uvt.nl/show.cgi?fid=192459) and [ResearchGate: How Good are Equity Valuation Models in Predicting Stock Prices?](https://www.researchgate.net/publication/276255863_How_Good_are_Equity_Valuation_Models_in_Predicting_Stock_Prices)
  - Discrepancy: co-author Per Olsson's dissertation gives the FCF figure as 40% instead of 41%. — [Olsson dissertation, SSE](https://ex.hhs.se/dissertations/221736-FULLTEXT01.pdf)
  - Explanation: the terminal value is 21% of the AE value estimate, against 82% for FCF and 65% for DIV. AE anchors on book value, so less of the value depends on the ad hoc perpetuity. — same secondary sources as above
- **Penman & Sougiannis (1998), CAR 15:343-383.** The models are applied to average ex-post realized payoffs (a "perfect foresight" portfolio approach), with and without terminal values, over finite horizons. Accrual-earnings (RI) techniques give lower valuation errors than FCF and dividend discounting. The authors attribute this to GAAP accrual earnings being more informative about value over short horizons than cash flows, which are depressed by investment. — [SSRN abstract](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=15043); [Columbia abstract page](https://business.columbia.edu/faculty/research/comparison-dividend-cash-flow-and-earnings-approaches-equity-valuation); [IDEAS](https://ideas.repec.org/a/wly/coacre/v15y1998i3p343-383.html)
- **Courteau, Kao & Richardson (2001), CAR 18(4):625-661.** Five-year horizon using Value Line forecasts. With Penman's "ideal" terminal value, proxied by the Value Line forecast terminal stock price, DCF and RIM give empirically equivalent values. Within each model class, the version with a price-based terminal value has the lowest prediction errors and beats the non-price-based (arbitrary-growth) versions "by a wide margin". The authors warn that findings from models with ad hoc terminal values must be read with care. — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2288069); [Wiley](https://onlinelibrary.wiley.com/doi/10.1506/77TK-1N3Q-82QU-UATR)
  - A secondary summary says the price-based RIM is "marginally outperformed" by price-based DCF and DDM, both on pricing errors and on explaining current price. This reverses FOO once the terminal value is fixed. — [ResearchGate CKR record](https://www.researchgate.net/publication/229886088_Equity_Valuation_Employing_the_Ideal_versus_Ad_Hoc_Terminal_Value_Expressions)
- **Lundholm & O'Keefe (2001), CAR 18(2):311-335.** Properly implemented DCF and RI give identical values, so comparing their accuracy "is misguided". The gaps reported in earlier studies come from inconsistent assumptions across the models (growth, discount rate, ending balance sheet), where small inconsistencies produce large value differences. The WACC estimate is a major source of the DCF-RI gap. Penman (2001) replied that the two differ in practice, and they responded again. — [IDEAS](https://ideas.repec.org/a/wly/coacre/v18y2001i2p311-335.html); [Wiley reply](https://onlinelibrary.wiley.com/doi/abs/10.1506/Y51R-C3YF-MT0T-BWE2); [Penman response](https://www.researchgate.net/publication/46142184_On_Comparing_Cash_Flow_and_Accrual_Accounting_Models_for_Use_in_Equity_Valuation_A_Response_to_Lundholm_and_O'Keefe_CAR_Summer_2001)
- **Frankel & Lee (1998), JAE 25(3):283-319.** RI value V uses I/B/E/S consensus forecasts with a 3-year horizon, after which year-3 residual income is held flat in perpetuity. V is highly correlated with contemporaneous price and explains a large share of cross-sectional price variation. The V/P ratio predicts long-horizon cross-sectional returns. — [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0165410198000263); [arXiv replication, 2025](https://arxiv.org/html/2506.00206v1)
- **Dechow, Hutton & Sloan (1999), JAE 26:1-34.** Residual income mean-reverts. Persistence is lower for low-quality earnings and higher payout, and is correlated within industry. Adding analysts' forecasts to the information dynamics improves accuracy. The Ohlson-model implementation gives "only minor improvements" over simply capitalizing next-year analyst earnings forecasts in perpetuity, i.e. a forward P/E. Prices only partly reflect mean reversion. — [IDEAS](https://ideas.repec.org/a/eee/jaecon/v26y1999i1-3p1-34.html); [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0165410198000494)

### Inferences
- Our 10-year FCFF DCF has a MdAPE of about 44%. That is in the same range as FOO's FCF result (about 41%) using Value Line forecasts, so the error is not unusual for an FCF model with a formula-driven terminal value.
- With a 10-year horizon and terminal growth equal to the riskfree rate, most of our value probably sits in the terminal value. Per FOO and CKR, the terminal assumption is the main error source. One test is to replace our terminal value with a market-calibrated exit multiple, in the spirit of CKR, and measure how much the error falls.
- DHS's result, that a sophisticated RI model barely beats capitalized forward earnings, matches our finding that a naive multiple beats the DCF.

### Gaps
- Exact FOO "explainability" R² values could not be retrieved. From memory, AE explains about 71% of price variation versus 35-51% for DIV and FCF. UNVERIFIED.
- Exact Penman-Sougiannis error magnitudes and CKR median absolute errors could not be retrieved, so no table numbers are given for them.
- Frankel-Lee R² of V on P: no number was retrieved.

## Q2. Liu, Nissim & Thomas (2002, 2007): accuracy of multiples

### Takeaway
Forward-earnings multiples built on analyst EPS, with industry peers and a harmonic mean, are the most accurate simple valuation method studied in the US. About half of firms are valued within 15% of price. Accuracy runs in this order: forward earnings > historical earnings > cash flow ≈ book > sales. Forward earnings also beat RI models and cash flow or dividend multiples.

### Cited Findings
- **Sample (LNT 2002, JAR 40(1):135-172):** 19,879 US firm-year observations, 1982-1999. Valuation errors are price-scaled, and dispersion is measured by the interquartile range, plus 90-10 and 95-5 ranges. — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=241266); [IDEAS](https://ideas.repec.org/a/bla/joares/v40y2002i1p135-172.html)
- Forward-earnings multiples give pricing errors within 15% of price for about half the sample. The ranking is forward earnings, then historical earnings, then cash flow and book value (tied), then sales (worst). — [SSRN abstract](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=241266); [FAJ 2007 article](https://bpb-us-w2.wpmucdn.com/sites.udel.edu/dist/a/855/files/2020/07/Is-Cash-Flow-King-in-Valuations.pdf)
- Peers from the same industry give much better estimates than peers from all firms, and the harmonic mean beats the mean and median. Forward earnings multiples also beat the residual income (intrinsic value) estimates in the US sample. A UK replication finds the same ranking. — [Exeter/UK replication](https://ore.exeter.ac.uk/rest/bitstreams/38232/retrieve); [Nottingham repository](https://nottingham-repository.worktribe.com/OutputFile/4380913)
- **LNT (2007), FAJ 63(2):56-68, "Is Cash Flow King in Valuations?"** Covers 10 countries. Earnings multiples (reported and forecast) beat operating cash flow and dividend multiples "in every case" studied, across industries and countries. Valuations from forward earnings multiples are "remarkably close to traded prices". "Valuation performance" here means closeness to price, not stock picking. — [SSRN 980679](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=980679); [working paper](http://www.columbia.edu/~dn75/Cash%20Flow%20is%20%20%20%20%20forthcoming%20FAJ%20.pdf)
- **Why forward earnings win (LNT's argument, from abstracts and secondary summaries):** Analyst forward EPS packs consensus expectations about growth and normalized profitability into one number. Accruals remove the timing noise from investment that affects cash flows. Sales and book omit margin and profitability differences. — sources as above

### Inferences
- In our backtest, EV/EBITDA (0.34 median absolute log error) beat EV/Sales (0.36). Both are trailing or current drivers. LNT predict that a forward-EPS industry P/E using the harmonic mean would do better still. This is the obvious benchmark to add.
- A median absolute log error of 0.34-0.36 means roughly 35-40% of firms within ±15%. That is a little below LNT's "about half" for forward EPS, which is consistent with their ranking of driver quality.

### Gaps
- Exact interquartile ranges by driver from LNT Table 2 could not be retrieved. From memory, the 2-year-forward EPS interquartile range is about 0.3 and sales is about 0.6 or more. UNVERIFIED.
- EV/EBITDA is not reported separately in the abstracts. LNT used EBITDA as a cash-flow-type driver.

## Q3. DCF accuracy in transactions (Kaplan-Ruback 1995; Gilson-Hotchkiss-Ruback 2000)

### Takeaway
When the DCF uses detailed management or insider cash-flow forecasts, it can be close to transaction values. Kaplan-Ruback found DCF within 10% on average across 51 HLTs, and as good as or better than comparable multiples. When the forecasts are biased (bankruptcy plans), DCF errors are huge.

### Cited Findings
- **Kaplan & Ruback (1995), JF 50(4):1059-1093.** 51 highly leveraged transactions (MBOs and LBO recaps), 1983-1989, using management cash-flow projections from SEC filings. Valuations are capital-cash-flow DCFs with CAPM discount rates. DCF valuations are within 10%, on average, of the market values of the completed transactions. DCF estimates perform at least as well as comparable-company and comparable-transaction multiples. — [NBER w4724 abstract](https://nber.org/papers/w4724); [EconPapers](https://econpapers.repec.org/RePEc:bla:jfinan:v:50:y:1995:i:4:p:1059-93)
  - One secondary search extract says that with industry-median EBITDA multiples about 21% of estimates fell within 15% of market values. I could not confirm this in the original. It conflicts with my recollection that DCF variants put about half of estimates within 15%, so treat the number as unverified. — [Lie & Lie (2002) PDF, as summarized by search](https://www.biz.uiowa.edu/faculty/elie/ValByMult.pdf)
- **Gilson, Hotchkiss & Ruback (2000), RFS 13(1):43-74.** 63 firms emerging from Chapter 11, using management projections in the disclosure statements and a capital-cash-flow DCF. Value estimates are unbiased on average but very imprecise: estimated-to-market value ratios range from under 20% to over 250%. The errors are linked to incentives to bias the forecasts, such as claimant interests and management equity. — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=181990); [HBS PDF](https://www.hbs.edu/ris/Publication%20Files/Valuation%20of%20Bankrupt%20Firms_ec9b67e7-4286-4581-a1d0-eb2c2a3a7ffe.pdf)

### Inferences
- DCF accuracy depends mainly on the quality of the cash-flow forecasts. Kaplan-Ruback had insider projections in a transaction setting, which is very different from mechanical extrapolation. Our DCF uses mechanical forecasts, so errors well above Kaplan-Ruback's 10% are expected.

### Gaps
- Exact Kaplan-Ruback "% within 15%" by DCF variant (firm, industry and market beta) was not retrieved. From memory it is roughly half. UNVERIFIED.

## Q4. Analyst forecasts vs historical extrapolation

### Takeaway
Analyst-forecast-based drivers consistently beat historical ones: forward vs trailing EPS in LNT 2002, and adding analyst forecasts in DHS 1999. Market-based terminal values beat formula-based ones (CKR 2001). No search result gave an exact size for the improvement.

### Cited Findings
- In LNT 2002, forward-earnings multiples rank above historical-earnings multiples. — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=241266)
- In DHS 1999, adding analyst forecasts to the information dynamics "increases forecast accuracy". — [IDEAS](https://ideas.repec.org/a/eee/jaecon/v26y1999i1-3p1-34.html)
- In CKR 2001, a terminal value based on Value Line's forecast price beats non-price-based terminal values "by a wide margin". — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2288069)
- In Jorgensen-Lee-Yoo (2011), extending the analyst-forecast horizon from 2 to 5 years significantly improves AEG model accuracy. — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1742652)

### Inferences
- Our DCF uses no analyst inputs: margins converge to an industry target and growth fades. Feeding near-term analyst revenue and EBIT forecasts into years 1-3 is likely the largest single available improvement, judging by every study above.

### Gaps
- No exact numeric gap was retrieved. From memory, LNT's interquartile range for trailing EPS is about 0.4 versus about 0.3 for forward EPS. UNVERIFIED.

## Q5. Why mechanical DCFs are biased low, and implied cost of capital

### Takeaway
Implied-cost-of-capital studies find that market prices plus analyst forecasts imply equity premiums of about 2-3% (US, roughly 1979-1998). That is well below historical or CAPM-style premiums of about 5-7%. A model that discounts at a CAPM rate, with a premium above what prices imply, will undervalue systematically. Terminal-value assumptions (growth, mean reversion of returns) are the other main cause, since terminal value is about 80% of an FCF value (FOO).

### Cited Findings
- **Gebhardt, Lee & Swaminathan (2001), JAR 39(1):135-176.** RI-based implied cost of capital using analyst forecasts for 3 years, then linear fade of ROE to the industry median by year 12. Implied market risk premium is about 2-3% over 1979-1995, much lower than ex post estimates, and in line with Claus-Thomas. — [Wiley](https://onlinelibrary.wiley.com/doi/abs/10.1111/1475-679X.00007); [EconPapers](https://econpapers.repec.org/RePEc:bla:joares:v:39:y:2001:i:1:p:135-176); [ResearchGate](https://www.researchgate.net/publication/332694158_Toward_an_Implied_Cost_of_Capital)
- **Claus & Thomas (2001), JF, "Equity Premia as Low as Three Percent?"** RI model with 5 years of analyst forecasts, after which abnormal earnings grow at expected inflation. The implied equity premium is about 3% or less for the US and five other markets, well below historical excess returns. — [ResearchGate](https://www.researchgate.net/publication/280786421_Equity_Premia_as_Low_as_Three_Percent_Empirical_Evidence_from_Analysts_Earnings_Forecasts_for_Domestic_and_International_Stock_Markets)
- Later work treats Claus-Thomas (AEG/RI), GLS (RI), Easton (2004, PEG) and Ohlson-Juettner-Nauroth (2005) as separate ICC estimators and often averages them. — [TUM ICC methodology primer](https://www.fa.mgt.tum.de/fileadmin/w00chf/fm/pdf/ICOC_Methodology_Website_Engl_v8.pdf)
- **Lie & Lie (2002), FAJ 58(2):44-54.** 1998 Compustat. Multiples estimates were negatively biased, i.e. they understate market value. Asset-value (EV/book) multiples were more precise and less biased than sales and earnings multiples. Accuracy varies with size, profitability and the share of intangible value. — [Lie & Lie PDF](https://www.biz.uiowa.edu/faculty/elie/valbymult.pdf)
- **Jorgensen-Lee-Yoo (2011).** The lower accuracy of AEG versus RIV comes from assumptions about earnings growth beyond the horizon. Post-horizon growth assumptions drive error. — [Wiley](https://onlinelibrary.wiley.com/doi/10.1111/j.1468-5957.2011.02241.x)
- **Frankel-Lee (1998) and DHS (1999).** RI values based on analyst forecasts are on average below price: V/P is typically below 1 in Frankel-Lee-style samples. Prices only partly reflect mean reversion of residual income. — [ScienceDirect FL](https://www.sciencedirect.com/science/article/pii/S0165410198000263); [IDEAS DHS](https://ideas.repec.org/a/eee/jaecon/v26y1999i1-3p1-34.html)
  - The point that V/P is below 1 on average is my recollection of the Frankel-Lee summary statistics, with median V/P around 0.6-0.8. UNVERIFIED in a retrieved source.

### Inferences
- Our model shows a 20-30% low bias. That fits (a) a discount rate above the implied rate, and (b) terminal growth equal to the riskfree rate combined with excess returns fading to zero and high reinvestment. We use an implied ERP, which should limit problem (a), so the remaining bias most likely comes from the terminal and steady-state assumptions: the return on capital in the terminal period and the reinvestment rate. The low bias also matches the multiples literature, where moderately biased-low estimates are common (Lie & Lie).
- A useful diagnostic is to compute each firm's implied cost of capital, or implied terminal ROIC, at market price and compare it with what the model assumes. A systematic gap identifies which assumption is biased.

### Gaps
- No academic study was found that isolates the sources of bias in a mechanical Damodaran-style FCFF DCF (terminal growth, reinvestment, discount rate).
- No exact US ICC level versus CAPM-implied cost of equity was retrieved beyond the roughly 2-3% premium figures.

## Q6. Newer studies (2002-2025): Bhojraj-Lee, Nekrasov, Jorgensen-Lee-Yoo, others

### Takeaway
Newer work improves multiples with "warranted" or regression-based peers (Bhojraj-Lee 2002). It finds AEG models less accurate than RI because of post-horizon growth assumptions (Jorgensen-Lee-Yoo 2011). Recent ML and peer studies keep the conclusion that comparables-based estimates are hard to beat for price fit.

### Cited Findings
- **Bhojraj & Lee (2002), JAR 40(2):407-439, "Who Is My Peer?"** Annual cross-sectional regressions of EV/Sales and P/B on eight proxies for profitability, growth and risk. These include the industry harmonic-mean multiple, operating margin, analyst long-term growth, leverage, ROE/RNOA and R&D intensity, and they produce a "warranted multiple". Peers chosen by closest warranted multiple predict 1-3-year-ahead EV/Sales and P/B better than industry-plus-size peers. — [ResearchGate](https://www.researchgate.net/publication/227672139_Who_Is_My_Peer_A_Valuation-Based_Approach_to_the_Selection_of_Comparable_Firms); [Semantic Scholar](https://www.semanticscholar.org/paper/Who-Is-My-Peer-A-Valuation-Based-Approach-to-the-of-Bhojraj-Lee/e48cbeacf33bc8284c75023ed37c76eac8250889); [Ng 2003 summary](https://people.duke.edu/~charvey/Teaching/BA453_2006/Ng_2003_Smart_multiples.pdf)
- **Jorgensen, Lee & Yoo (2011), JBFA 38:446-471.** In the US, Ohlson-Juettner AEG estimates are less accurate than Ohlson (1995) RIV estimates. Extending the horizon from 2 to 5 years helps, but AEG is still worse. The cause is post-horizon growth assumptions. — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1742652); [IDEAS](https://ideas.repec.org/a/bla/jbfnac/v38y2011i3-4p446-471.html)
- **Anesten et al. (2020), JIFMA, Scandinavian evidence.** Compares DDM, RIV, AEG and multiples. Notes that JLY's estimates reflect horizon and growth assumptions rather than a clean test of the model. — [Wiley](https://onlinelibrary.wiley.com/doi/10.1111/jifm.12097)
- **Easton (2009 working paper), "Equity Valuation Using Sales Multiples".** — [Notre Dame PDF](https://care-mendoza.nd.edu/assets/152234/eastonequityvaluationusingsalesmultiples040209.pdf) (contents not retrieved)
- **"Financial vs Industry Comparables: Evidence from Deep Learning and AI" (2026 arXiv).** A recent ML peer-selection study building on Bhojraj-Lee. — [arXiv](https://arxiv.org/html/2612.05014) (contents not retrieved)

### Inferences
- A Bhojraj-Lee-style warranted EV/Sales, regressing EV/Sales on margin, growth, ROIC and risk within industry, is a natural improvement over our naive EV/Sales. It may also serve as a market-calibrated terminal-value anchor for the DCF.

### Gaps
- Nekrasov: no search was run within the time budget, so nothing was retrieved for this study.
- Exact accuracy statistics for Bhojraj-Lee and JLY could not be retrieved. Only abstract-level conclusions are available.
