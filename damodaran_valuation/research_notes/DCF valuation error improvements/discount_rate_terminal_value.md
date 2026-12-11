# Discount-rate and terminal-value choices as drivers of DCF undervaluation (US large caps, 2012-2023)

Context: a mechanical Damodaran-style FCFF DCF (rf = 10Y at the valuation date; ERP = Damodaran implied FCFE ERP; bottom-up relevered beta; terminal g = rf; terminal WACC = rf + mature ERP; terminal ROIC = WACC; 5 years of high growth plus a 5-year fade). It values the median stock 20-30% below market cap, with the worst gaps in energy/materials and a rank IC of about 0.

Research limits: only Damodaran's sites (pages.stern.nyu.edu, aswathdamodaran.blogspot.com) could be fetched in full. Morgan Stanley/Eaton Vance (Mauboussin), the NY Fed, Cambridge (Levi & Welch), safalniveshak and McKinsey PDFs could not be reached from this environment. Facts from those sources rest on search-result snippets and are marked as such.

## 1. Damodaran's own rules: terminal g <= rf, normalized riskfree rates, implied ERP, terminal ROIC

### Takeaway
Damodaran caps terminal growth at the riskfree rate used in the valuation. He gives three reasons: the riskfree rate is a proxy for nominal growth, it keeps the valuation consistent, and it disciplines the analyst. He explicitly rejected normalizing the riskfree rate during the low-rate years. His alternative was to "leave it alone" but make all other inputs, especially growth and inflation, consistent with it.

His implied ERP was high in 2012-2016 (about 5-6% on 1.8-3% T-bond rates), so the implied expected return on stocks stayed around 7.5-8.6% through most of the decade. It fell to about 5.7% only in 2020-2021.

On terminal ROIC, his textbook explicitly does not insist on ROIC = WACC. For firms with competitive advantages, he moves ROIC "to or toward industry averages", which keeps it above WACC. He notes that "entire industries often earn excess returns over long periods."

### Cited Findings
- **Why g is capped at the riskfree rate.** In "Myth 5.2" Damodaran says perpetual growth "is constrained to be less than equal to the growth rate of the economy". He says this is "not a debatable assumption, since it is mathematical". His simple proxy is "the risk free rate that I have used in the valuation". The proxy builds in currency and inflation automatically and is "a good proxy for the nominal growth rate in the economy." — [Damodaran, To Infinity and Beyond: The Terminal Value Implodes (Myth 5.2)](https://pages.stern.nyu.edu/~adamodar/pdfiles/blog/TermValueMyth2.pdf)
- **Data he gives to support the proxy.** For 1954-2015, the 10Y T-bond averaged 5.93% against nominal GDP growth of 6.67%, a gap of +0.74% (GDP above rates). The gap was +2.15% in 1954-1980 and -0.58% in 1981-2008. — [same source](https://pages.stern.nyu.edu/~adamodar/pdfiles/blog/TermValueMyth2.pdf)
- **Consistency reason.** "If you believe the risk free rate today is too low or even negative (because the central banks have kept it so), you have to keep your growth rate in perpetuity very low or negative to keep your valuation from imploding." Using past growth rates (from higher-inflation periods) with today's low riskfree rates "is inconsistent." — [same source](https://pages.stern.nyu.edu/~adamodar/pdfiles/blog/TermValueMyth2.pdf)
- **Self-control reason.** "There is no number that can have more consequence for value than the growth rate in the terminal value." — [same source](https://pages.stern.nyu.edu/~adamodar/pdfiles/blog/TermValueMyth2.pdf)
- **Normalized riskfree rate, 2011 post.** Damodaran describes practitioners who use "normalized" rates. These are typically historical averages, such as the 30-year average of the 10Y T-bond, which he put at about 4%. He warns that pairing a normalized rate with crisis-era risk premiums and growth gives an internally inconsistent, too-low value. — [Damodaran blog, Sept 2011, "Risk free rates and value: dealing with..."](https://aswathdamodaran.blogspot.com/2011/09/risk-free-rates-and-value-dealing-with.html) (search snippet)
- **Normalized riskfree rate, 2015 post ("Dealing with low interest rates").** He lists four options and favors "leave it alone". His reasons: "normal" is subjective; normalizing the rate forces you to normalize inflation, growth and risk premiums too; and "the risk free rate is what you can earn on your money today." He insists "your other inputs have to be consistent with that risk free rate." — [Damodaran blog, April 2015](https://aswathdamodaran.blogspot.com/2015/04/dealing-with-low-interest-rates.html)
- **"Go intrinsic" option (same post).** Riskfree rate = expected inflation + expected real growth, which gave an intrinsic US rate of 3.08% in 2015. He also says "you cannot deliver a 2% real interest rate in an economy growing at only 1% a year in the long term." — [Damodaran blog, April 2015](https://aswathdamodaran.blogspot.com/2015/04/dealing-with-low-interest-rates.html)
- **Implied expected returns did not track rates.** He shows that implied expected returns on stocks stayed near 8% for much of the five years after 2008, which undercuts a "Fed bubble" story. The ERP rose from 4.37% on 12 Sept 2008 to 6.43% at end-2008. — [Damodaran blog, April 2015](https://aswathdamodaran.blogspot.com/2015/04/dealing-with-low-interest-rates.html)
- **Intrinsic riskfree rate in 2021.** In a March 2021 post, he notes that the Fed's own 2021 forecasts (6.5% real growth, 2.2% inflation) imply an intrinsic riskfree rate of about 8.7%. He adds that "even using a 2-3% real growth yields risk free rates that are much, much higher than today's numbers." The 10Y was 0.93% on 1 Jan 2021. — [Goodreads mirror of Damodaran's blog](https://www.goodreads.com/author/show/3691.Aswath_Damodaran/blog?page=11) (search snippet; original not retrieved)
- **Normalization in his class slides.** His later valuation slides still pose normalization as a choice, with the 30-year average 10Y at about 5-6%. — [Damodaran valuation slides, spring 2023](https://pages.stern.nyu.edu/~adamodar/podcasts/valUGspr23/session5slides.pdf) (search snippet)
- **Implied ERP (FCFE) and T-bond rate by year (year-end values, as listed on his historical implied ERP page):**

  | Year-end | T-bond | Implied ERP (FCFE) | Sum (my calculation) |
  |---|---|---|---|
  | 2011 | 1.88% | 6.01% | 7.89% |
  | 2012 | 1.76% | 5.78% | 7.54% |
  | 2013 | 3.04% | 4.96% | 8.00% |
  | 2014 | 2.17% | 5.78% | 7.95% |
  | 2015 | 2.27% | 6.12% | 8.39% |
  | 2016 | 2.45% | 5.69% | 8.14% |
  | 2017 | 2.41% | 5.08% | 7.49% |
  | 2018 | 2.68% | 5.96% | 8.64% |
  | 2019 | 1.92% | 5.20% | 7.12% |
  | 2020 | 0.93% | 4.72% | 5.65% |
  | 2021 | 1.51% | 4.24% | 5.75% |
  | 2022 | 3.88% | 5.94% | 9.82% |
  | 2023 | 3.88% | 4.60% | 8.48% |
  | 2024 | 4.58% | 4.33% | 8.91% |

  The sums are my own arithmetic (T-bond + ERP), not published figures. — [Damodaran, Historical Implied Equity Risk Premiums](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histimpl.html); 2011-2016 figures also match [implpr.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/implpr.html)
- **The DDM-only implied ERP is much lower.** With dividends only, the implied ERP was 2.03%-2.71% in 2011-2016 (e.g. 2.47% in 2012), against 4.96%-6.12% when buybacks are included. — [Damodaran implpr.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/implpr.html)
- **Terminal ROIC (Investment Valuation, 3rd ed., ch. 12).** "There are some who believe that the only assumption consistent with stable growth is to assume no excess returns... While, in principle, excess returns in perpetuity are not feasible, it is difficult in practice to assume that firms will suddenly lose the capacity to earn excess returns. Since entire industries often earn excess returns over long periods, assuming a firm's returns on equity and capital will move toward industry averages will yield more reasonable estimates of value." — [Damodaran, Investment Valuation 3e, Ch. 12](https://pages.stern.nyu.edu/~adamodar/pdfiles/val3ed/c12.pdf)
- **Same chapter, worked examples.** In the Amgen example, he keeps ROIC above WACC in stable growth. ROIC drops to 10% (3% stable growth, 30% reinvestment), and beta converges "toward but not all the way to the market average." His conclusion: "competitive advantages ... will not disappear in an instant. The excess returns will fade over time, but moving them to or toward industry averages in stable growth seems like a reasonable compromise." The Alloy Mills illustration keeps 20% ROC in stable growth (5% g, so reinvestment = g/ROC = 25%). — [same source](https://pages.stern.nyu.edu/~adamodar/pdfiles/val3ed/c12.pdf)
- **Same chapter, what drives CAP length.** He lists firm size, current growth and excess returns ("firms that are earning high returns on capital and high excess returns in the current period are likely to sustain these excess returns for the next few years"), and the magnitude and sustainability of competitive advantages. — [same source](https://pages.stern.nyu.edu/~adamodar/pdfiles/val3ed/c12.pdf)
- **Effect of excess returns on growth's value.** "If the return on capital is higher than the cost of capital in the stable growth period, increasing the stable growth rate will increase value"; when ROIC equals WACC, growth has no effect. — [Damodaran, Excess Returns and Terminal Value](https://pages.stern.nyu.edu/adamodar/New_Home_Page/valquestions/termvalueexreturns.htm)
- **Practitioner view and persistence.** Search-result summaries of his slides note that "some practitioners, such as McKinsey, argue that ROC should equal the cost of capital in stable growth, but excess returns seem to persist for very long time periods." — [Damodaran slides (search snippet)](https://pages.stern.nyu.edu/~adamodar/podcasts/cfspr19/session25slides.pdf)
- **Disney example.** Perpetual growth of 2.5% was set below the riskfree rate of 2.75%, with a 10% terminal ROC and a 25% reinvestment rate. — [Damodaran terminal value slides (search snippet)](https://pages.stern.nyu.edu/~adamodar/pdfiles/country/TerminalValue.pdf)

### Inferences
- **The model applies Damodaran's two restrictive conventions at once (g = rf and terminal ROIC = WACC), and he does not apply both by default.** For firms with moats he leaves terminal ROIC above WACC, at or toward the industry average.
  - With ROIC = WACC, terminal growth adds no value, so the g = rf cap is not by itself what lowers value in this model. The binding choice is terminal ROIC = WACC.
  - Illustration (my arithmetic): WACC 7.5%, g 2%.
    - ROIC = WACC: TV = NOPAT/WACC = 13.3x NOPAT.
    - RONIC 15%: TV = NOPAT x (1 - 2/15)/0.055 = 15.8x (+18%).
    - RONIC 25%: TV = 0.92/0.055 = 16.7x (+25%).
  - With a terminal value share of 60-80% of total value, this one choice can plausibly explain most of a 20-30% median gap for high-ROIC large caps.
- **The model does not follow his "leave it alone, but stay consistent" rule if growth during years 1-10 reflects historical or analyst growth.** Historical growth comes from a 3-4% nominal-GDP world, while the discount rate uses rf of 1.5-3%. That inconsistency raises value, not lowers it, so it does not explain the undervaluation. It does add noise.
- **Pairing implied ERP with the spot 10Y is internally consistent at index level.** Damodaran's implied ERP is solved from index prices with its own cash-flow and terminal-growth assumptions. (From memory of his method, which I could not re-verify here: perpetual growth equals the T-bond rate, and cash yield includes buybacks.) The implied expected return (rf + ERP) is therefore roughly what equates his index model to price. Systematic firm-level undervaluation with this ERP points to the cash-flow and terminal ROIC assumptions, or to a cash-yield definition (dividends + buybacks) that differs from the firm-level FCFF, rather than to the discount rate.
- **Exception, 2020-2021.** Implied expected returns fell to about 5.7%. A model whose discount rate uses start-of-year ERP with a later spot rf could mismatch in fast-moving years (2020, 2022).

### Gaps
- I could not read the full 2011 blog post or the March 2021 post. The 8.7% figure comes from a Goodreads mirror snippet.
- I could not confirm the precise mechanics of Damodaran's implied ERP spreadsheet (terminal g = T-bond rate; 5-year analyst growth) from a fetched primary source in this session.
- Damodaran gives no numeric rule for how far terminal ROIC may exceed WACC beyond "toward industry averages." His industry ROIC-vs-WACC data (eva.xls) was not retrieved.

## 2. Terminal value share, sensitivity, McKinsey's value-driver formula, and market-implied competitive advantage periods

### Takeaway
Mauboussin & Johnson (1997) estimated the market-implied CAP for the US market at 10-15 years. Individual stocks range from 0-2 years to more than 20 years (e.g. Microsoft and Coca-Cola at more than 20 years), and packaged-food industry MICAPs were consistently 14-16 years. A 5-year growth period plus a 5-year fade, ending at RONIC = WACC, is at or below the low end of what prices imply for large caps.

McKinsey evidence shows that ROIC only partly mean-reverts. The top ROIC quintile was still about 5 points above average 15 years later. That supports RONIC > WACC, or a longer fade, for high-ROIC firms.

### Cited Findings
- **Terminal value share.** Mauboussin & Johnson write that "it is not unusual for 75% or more of a company's value to be attributable to a terminal value", and that most DCFs have a forecast period (CAP) that is too short. — [Mauboussin & Johnson, "Competitive Advantage Period: The Neglected Value Driver," CSFB, 14 Jan 1997 (hosted by Damodaran)](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/cap.pdf)
- **CAP levels.** "The CAP for the U.S. stock market, as a whole, is estimated to be between 10 and 15 years... individual company CAPs can vary from 0-2 years to over 20 years. As a general rule, companies with low multiples tend to have shorter CAPs... companies like Microsoft and Coca-Cola have CAPs well in excess of 20 years." — [same source](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/cap.pdf)
- **How MICAP is computed.** Use consensus expectations (they used Value Line), set the terminal value as the perpetuity NOPAT_CAP/WACC (no value creation after CAP), and extend the forecast horizon until value equals the stock price. Packaged-food industry MICAPs came out at "14-16 years". — [same source](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/cap.pdf)
- **Worked example.** At about $70 a share and an 11% WACC, the market implied roughly 10% cash-flow growth for about 15 years. Microsoft's implied CAP grew from 8-10 years at its IPO to 17-20 years in 1997. Intel's went from about 5 years to about 9 years during 1996. — [same source](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/cap.pdf)
- **Who earns excess returns.** Roughly one-third of US corporations earn returns above the cost of capital, one-third are value-neutral and one-third destroy value. For value-neutral firms CAP is "of little consequence." — [same source](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/cap.pdf)
- **Damodaran's use of the CAP concept.** He adopts it in his textbook: value = capital invested + PV of excess returns over the CAP, and market-implied CAP can be compared across firms in a sector. — [Damodaran, Investment Valuation 3e, Ch. 12](https://pages.stern.nyu.edu/~adamodar/pdfiles/val3ed/c12.pdf)
- **Later Mauboussin work.** The "Measuring the Moat" series (2002-2025 editions; recent ones by Mauboussin & Callahan at Morgan Stanley/Counterpoint Global) frames value creation as the size of the ROIC-WACC spread times its duration (CAP / fade rate). A 2026 Counterpoint piece re-issues "Competitive Advantage Period: The Neglected Value Driver," with steps including market-derived cost of capital and sector-based fade. — [Morgan Stanley "Measuring the Moat"](https://www.morganstanley.com/im/publication/insights/articles/article_measuringthemoat.pdf); [Eaton Vance/Counterpoint "Neglected Value Driver"](https://www.eatonvance.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_theneglectedvaluedriver_ltr.pdf) (search snippets only; PDFs unreachable)
- **ROIC persistence, 1963-2017.** In McKinsey's US study, the top quintile by ROIC declined toward the mean but stayed about 5 points above average 15 years later. — [CFA Institute book review of McKinsey Valuation 7e](https://blogs.cfainstitute.org/investor/2021/04/29/book-review-valuation) (secondary)
- **ROIC transition odds.** Companies with ROIC above 20% had a 50% chance of still being above 20% ten years later, versus 40% for the 5-10% group. High-ROIC companies tend to keep their advantage, while high-growth companies rarely do. — [McKinsey, "Balancing ROIC and growth to build value"](https://www.mckinsey.com/capabilities/strategy-and-corporate-finance/our-insights/balancing-roic-and-growth-to-build-value) (search snippet)
- **Partial convergence.** Across nearly 3,000 nonfinancial companies, "Returns on invested capital (ROIC) partially converge, but the gap never fully closes." — [McKinsey Quarterly, "The strategic yardstick you can't afford to ignore" (2013)](https://www.mckinsey.com/capabilities/strategy-and-corporate-finance/our-insights/the-strategic-yardstick-you-cant-afford-to-ignore) (search snippet)
- **McKinsey value-driver formula.** Continuing value = NOPAT_{t+1} x (1 - g/RONIC)/(WACC - g). With RONIC = WACC this reduces to NOPAT/WACC. Damodaran gives the same algebra with reinvestment = g/ROC. — [Damodaran ch. 12 Alloy Mills example](https://pages.stern.nyu.edu/~adamodar/pdfiles/val3ed/c12.pdf); McKinsey Valuation's own text was not retrieved

### Inferences
- **In a NOPAT/WACC terminal value, excess returns on existing capital already persist forever.** Only new investment earns WACC. The model's undervaluation therefore comes from (a) the short horizon for value-creating growth (5 + 5 years against a market-implied 10-15+ years) and (b) zero value from post-year-10 growth.
- **A market-implied calibration would close the gap by construction:** either extend the CAP to about 12-15 years for the median large cap, or set terminal RONIC between WACC and the firm's or industry's current ROIC. This turns the model into a "price-implied expectations" tool. The interesting signal for rank IC is then the deviation of implied CAP from the firm's history and its industry, as Mauboussin & Johnson recommend, rather than the raw DCF/price ratio.
- **Energy and materials are the low-multiple, short-CAP sectors in Mauboussin's framework,** so a uniform convention should overvalue them relative to others, not undervalue them. Their worst-sector undervaluation more likely comes from cash-flow inputs (cyclical-trough base-year FCFF and heavy capex treated as growth capex) than from the discount rate. This is my inference and is not tested here.

### Gaps
- I could not obtain recent (2012-2023) market-implied CAP estimates by industry from the Mauboussin/Callahan PDFs, which were unreachable. The 10-15 year figure is from 1997.
- I did not retrieve McKinsey's precise 2012-2023 ROIC fade curves or its guidance on RONIC for companies with sustainable advantage.

## 3. Implied cost of capital (ICC) for US large caps, 2012-2023, vs CAPM cost of equity

### Takeaway
Direct published GLS / Claus-Thomas / Easton levels for 2012-2023 were not found in reachable sources. The best available market-wide proxies are these:
- Damodaran's implied expected return on the S&P 500 was about 7.1-8.6% in 2011-2019, about 5.7% in 2020-2021, and about 8.5-9.8% in 2022-2023.
- The NY Fed's 20-model combination put the equity premium in 2012-2013 at its highest level since the 1970s (around 12% on their measure). They attribute this mainly to low Treasury yields, not to high expected cash flows.

The model's CAPM cost of equity (2-3% rf + beta x 5-6% ERP, i.e. about 7-9% for beta near 1) is roughly the same level as the market's implied return. The undervaluation is therefore unlikely to come from the equity discount rate level on average.

### Cited Findings
- **Damodaran implied expected return on the S&P 500 (T-bond + implied FCFE ERP), year-end:** 7.54% (2012), 8.00% (2013), 7.95% (2014), 8.39% (2015), 8.14% (2016), 7.49% (2017), 8.64% (2018), 7.12% (2019), 5.65% (2020), 5.75% (2021), 9.82% (2022), 8.48% (2023). — [Damodaran histimpl](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histimpl.html) (sums computed by me)
- **NY Fed (Duarte & Rosa, Staff Report 714, Feb 2015).** Combining 20 ERP models over 1960-2013, they found the ERP reached "heightened levels in 2012 and 2013 not seen since the 1970s", reported as around 12% on their measure. They conclude the elevation "is mainly because Treasury yields are low," not because expected cash flows are high. — [NY Fed SR714](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr714.pdf); [NY Fed press release](https://www.newyorkfed.org/newsevents/news/research/2015/rp151221) (search snippets; PDF unreachable)
- **Implication of a high premium over low yields.** A high measured premium over very low yields means that expected stock returns did not fall one-for-one with rates. This is consistent with Damodaran's observation that implied expected returns stayed near 8% after 2008. — [Damodaran blog 2015](https://aswathdamodaran.blogspot.com/2015/04/dealing-with-low-interest-rates.html)
- **Older ICC-method premium estimates.** Easton et al. (2002) and Gode & Mohanram (2003) put the ERP at 5-6%, while Claus & Thomas (2001) and Gebhardt-Lee-Swaminathan (2001) found 2-4%. These are pre-2012 samples. — search-result summary of ICC literature ([Nekrasov & Ogneva 2011 SSRN copy](https://psc.ky.gov/pscecf/2012-00221/rateintervention%40ag.ky.gov/10252012f/Nekrasov_and_Ogneva_-_Using_Earnings_forecasts_to_estimate_COE_and_Growth_-_2011_-_SSRN-id1725481[1].pdf))
- **Aggregate S&P 500 ICC series (Li, Ng & Swaminathan).** The series value-weights firm ICCs of S&P 500 members monthly. The published JFE 2013 sample covers 1981-2009, and its later levels are shared privately by the authors. — [Li, Ng & Swaminathan, JFE 2013](https://econpapers.repec.org/RePEc:eee:jfinec:v:110:y:2013:i:2:p:419-436)

### Inferences
- **Market discount rates stayed about 7.5-8.5% while the 10Y was 1.5-3%.** A model that pairs low spot rf with a high implied ERP lands near the market's implied rate on average, so discount-rate level is not the main source of the 20-30% gap.
- **Terminal WACC = rf + mature ERP (cost of equity at beta 1, before the debt blend).** If this is applied as the terminal WACC without blending in cheaper after-tax debt, terminal discount rates are too high. My illustrative arithmetic, assuming the CoE is not blended:
  - CoE of 7.5% vs a blended WACC of about 6.8% (20% debt at 3.5% after tax).
  - With RONIC = WACC, TV = NOPAT/WACC rises about 10%.

  This should be checked in the code.
- **In 2020-2021 the market's implied return was about 5.7%.** A model using start-of-year 2020 ERP (5.20%) with a 2020-21 spot rf of about 0.9-1.5% would be roughly consistent. In early 2022, using the start-of-year ERP (4.24%) with rising rf would understate rates, so value comes out too high, not too low.

### Gaps
- I found no reachable source with GLS, Claus-Thomas or Easton PEG ICC levels specifically for US large caps in 2012-2023. Li-Ng-Swaminathan's extended series and Lee-So-Wang were not retrieved.
- The exact "around 12%" NY Fed figure comes from a snippet. Its definition (horizon, excess over which yield) was not verified.

## 4. Beta estimation: bottom-up vs regression vs Blume/Vasicek vs beta = 1; how narrow cost-of-capital dispersion should be

### Takeaway
Both Damodaran and Levi & Welch argue for heavy shrinkage.
- **Damodaran:** across about 8,000 US firms in early 2016, 80% of costs of capital fell between 5.23% and 10.00% (median 8.00%). "Big mistakes in valuation come almost always from getting cash flows wrong, not discount rates."
- **Levi & Welch (JFQA 2017):** use Vasicek-shrunk daily-return betas, then shrink again, more for small firms and long-horizon projects. They find historical industry-average betas have almost no predictive power.

Narrow, near-market discount rates are therefore defensible. Beta dispersion is unlikely to add useful cross-sectional signal (consistent with rank IC of about 0).

### Cited Findings
- **Narrow dispersion.** "Looking across all publicly traded companies, the spread in costs of capital is surprisingly small... about 80% of the companies (between the 10th and 90th percentile) had costs of capital between 5.23% and 10.00%. If you had to do a valuation in a hurry and used the median cost of capital of 8.00% in your valuation, do you think that you will be very far from fair value?" — [Damodaran, "The Cost of Capital: The Swiss Army Knife of Finance," April 2016](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/costofcapital.pdf)
- **Where errors come from.** "Big mistakes in valuation come almost always from getting cash flows wrong, not discount rates". He also says the cost of capital "is not a receptacle for all your fears and hopes." — [same source](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/costofcapital.pdf)
- **Averaging out noise.** On regression beta noise, "Using an average beta (or betas) across stocks in a sector will yield a more precise value, because it will average out the noise." This is his rationale for bottom-up betas. — [same source](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/costofcapital.pdf)
- **Converging inputs to the market.** For maturing firms, he converges the cost of capital toward the market median (e.g. from 11% toward 8%) and beta "toward but not all the way to the market average." — [same source](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/costofcapital.pdf); [Investment Valuation ch. 12](https://pages.stern.nyu.edu/~adamodar/pdfiles/val3ed/c12.pdf)
- **Levi & Welch, "Best Practice for Cost-of-Capital Estimates" (JFQA 52(2), 2017, pp. 427-463):** start from Vasicek-shrunk betas using 1-4 years of daily returns, then shrink further because betas are time-varying, with more shrinkage for smaller stocks and longer-horizon projects. Cost-of-capital estimates "should be shrunk far more than is common practice." Without own-return history, use market-cap peers. "Historical industry averages have almost no predictive power and should never be used." — [Levi & Welch, JFQA 2017](https://ideas.repec.org/a/cup/jfinqa/v52y2017i02p427-463_00.html); [Cambridge PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/AD8B94381E86DCD7F03A73E1DF472BF4/S0022109017000114a.pdf/best_practice_for_costofcapital_estimates.pdf) (search snippets; PDF unreachable)

### Inferences
- **Levi & Welch's finding conflicts directly with Damodaran's bottom-up industry beta.** Damodaran averages across current sector peers to reduce noise. Levi & Welch find historical industry averages predict future betas poorly. Both agree on heavy shrinkage toward 1.
- **A practical compromise:** 0.5-0.67 x bottom-up beta + 0.33-0.5 x 1.0, or beta = 1 in the terminal period, as the model already does. This narrows WACC dispersion to roughly the 6.5-9% band.
- **Discount-rate dispersion is unlikely to explain sector undervaluation in energy/materials.** Their bottom-up betas (about 1.0-1.3) raise WACC by only about 0.5-1.5 points in the explicit period.

### Gaps
- Levi & Welch's exact shrinkage weights (e.g. the second-stage shrink toward 1 of roughly 20-30%) could not be verified because the PDF was unreachable.
- I did not retrieve direct evidence (e.g. Frazzini-Pedersen, Fama-French) on the flat beta-return relation in 2012-2023.

## 5. Fade and convergence periods: how long high growth and excess returns last

### Takeaway
Evidence points to slow, partial mean reversion of ROIC for large, high-ROIC firms: still about 5 points above average after 15 years, and a 50% chance of staying above 20% ROIC after 10 years. Growth, by contrast, fades fast. This argues for:
- a short growth fade (5-10 years is fine);
- a long or incomplete ROIC fade, meaning terminal RONIC above WACC, toward the industry average;
- a total CAP of roughly 10-15+ years for typical large caps, and 20+ for dominant franchises.

### Cited Findings
- **CAP lengths.** Market CAP is 10-15 years overall, ranges from 0-2 to more than 20 years across firms, and is shorter for low-multiple firms. Packaged-food MICAPs were 14-16 years. — [Mauboussin & Johnson 1997](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/cap.pdf)
- **ROIC decay.** The top ROIC quintile was still about 5 points above the mean 15 years later (US, 1963-2017). — [CFA Institute review of McKinsey Valuation 7e](https://blogs.cfainstitute.org/investor/2021/04/29/book-review-valuation)
- **Persistence by ROIC level.** 50% of firms with ROIC above 20% stay there 10 years later, against 40% for the 5-10% group. High growth rarely persists. — [McKinsey](https://www.mckinsey.com/capabilities/strategy-and-corporate-finance/our-insights/balancing-roic-and-growth-to-build-value)
- **Damodaran on fade.** Fade toward industry averages, not to WACC. Brand-name firms can sustain excess returns and above-stable growth for longer: in a Coca-Cola-style example, "10 years of growth and excess returns" with residual excess returns afterwards. — [Investment Valuation ch. 12](https://pages.stern.nyu.edu/~adamodar/pdfiles/val3ed/c12.pdf)

### Inferences
- **The model's 10-year horizon to RONIC = WACC sits at the short end of the evidence for large caps,** where survivorship into the large-cap universe is itself evidence of durable advantage.
- **A two-speed fade would match the evidence better:**
  - revenue growth fades to g over years 6-10 (as now);
  - ROIC on new investment fades from the current level toward the industry median over 10-20 years, or terminal RONIC is set to WACC + 50% of the current ROIC-WACC spread.

  This is a calibration suggestion, not a sourced rule.

### Gaps
- I found no reachable recent dataset of CAP length by industry for 2012-2023.

## 6. Low-rate regime issues: g vs rf mismatch, inflation consistency, forward rates

### Takeaway
Over 2012-2021 the 10Y (0.9-3%) sat well below nominal GDP growth (about 4%) and below Damodaran's "intrinsic" rate (3.08% in 2015; much higher in 2021). By Damodaran's own consistency logic, a low spot rf requires low perpetual growth. He rejected normalization, but he warned that mixing past growth with current low rates is inconsistent.

Because the model sets terminal RONIC = WACC, g barely matters to its value. The low-rate regime mainly matters through:
- the explicit-period growth/inflation consistency;
- the fact that market expected returns stayed about 7.5-8.5% rather than falling with rf.

### Cited Findings
- **Nominal GDP vs T-bond.** The gap was +0.74% over 1954-2015, +2.15% in 1954-1980 and -0.58% in 1981-2008. — [Damodaran Myth 5.2](https://pages.stern.nyu.edu/~adamodar/pdfiles/blog/TermValueMyth2.pdf)
- **Intrinsic riskfree rate.** 3.08% in April 2015, when the 10Y was about 2%. — [Damodaran blog 2015](https://aswathdamodaran.blogspot.com/2015/04/dealing-with-low-interest-rates.html)
- **2021.** The Fed-forecast-based intrinsic rate was about 8.7%, against a 0.93% 10Y. — [Goodreads mirror](https://www.goodreads.com/author/show/3691.Aswath_Damodaran/blog?page=11) (snippet)
- **Normalization.** Damodaran's position: do not normalize the riskfree rate, but keep inflation and growth consistent with it. His 2011 post warned that normalizing rf while keeping crisis-era premiums double-counts and gives too-low values. — [2015 post](https://aswathdamodaran.blogspot.com/2015/04/dealing-with-low-interest-rates.html); [2011 post](https://aswathdamodaran.blogspot.com/2011/09/risk-free-rates-and-value-dealing-with.html)
- **ERP and yields moved inversely.** The ERP was elevated in 2012-2013 mainly because yields were low. — [NY Fed press release 2015](https://www.newyorkfed.org/newsevents/news/research/2015/rp151221) (snippet)

### Inferences
- **Options consistent with the sources:**
  - (a) Keep spot rf plus Damodaran implied ERP (consistent with how the market priced stocks). Cap g at rf, but let terminal RONIC exceed WACC for firms with an ROIC history above WACC.
  - (b) Use the intrinsic or normalized rf for both rf and g, and lower the ERP so rf + ERP still matches the implied market return of about 8%. This leaves value roughly unchanged at index level but raises g (which matters only if RONIC > WACC).
  - Raising rf alone, without lowering the ERP, would worsen the undervaluation.
- **Forward rates.** Using the forward curve (e.g. the 10Y forward 5-10 years out) for the terminal-period rf and g in 2012-2021 would have put them roughly 0.5-1.5 points above spot. This is my inference from the upward-sloping curve; no source was retrieved. With RONIC = WACC the value effect is negative (higher WACC, no value from g), so it would also worsen the undervaluation unless the ERP is reduced accordingly.

### Gaps
- I found no sourced quantitative study of DCF valuation error versus market price as a function of the rf convention (spot vs normalized vs forward) for 2012-2023.
- Damodaran's 2023 "Riskfree rates" paper ([Riskfree2023.pdf](https://pages.stern.nyu.edu/~adamodar/pdfiles/blog/Riskfree2023.pdf)) was identified but not read.
