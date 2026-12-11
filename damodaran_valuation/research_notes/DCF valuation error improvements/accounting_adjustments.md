# Accounting adjustments to base-year financials that materially change DCF value (US large caps, 2010-2025)

Scope note: These notes cover adjustments to base-year EBIT, taxes, invested capital and the equity bridge, for a mechanical Damodaran-style FCFF DCF. Budget: about 16 tool calls. Several primary sources were unreachable from this session because their hosts are not on the network allowlist: eatonvance.com (Mauboussin/Callahan SBC and ROIC papers), brookings.edu (Dyreng-Hanlon cash ETR chapter) and pure.psu.edu (Green-Hand-Zhang). Claims that rest only on search snippets are marked as such. Anything with no source is in Inferences or Gaps.

## Summary table (for the report writer)

| # | Adjustment | How to compute | Direction on value vs. the current model | Typical size | Evidence |
|---|---|---|---|---|---|
| 1 | Tax rate on base and forecast EBIT | Effective or cash rate in early years, moving to the marginal rate by the terminal year. Marginal rate only in the terminal value. | Up (current model applies a flat 40% from year 1 before 2018) | Moving the NOPAT tax rate from 40% to 25% multiplies NOPAT by 0.75/0.60 = 1.25, i.e. +25% before reinvestment effects | Damodaran taxrate.htm |
| 2 | SBC: keep as an expense, never add back | GAAP EBIT already deducts SBC, so leave it alone. If R&D is capitalized, add back only the R&D-embedded SBC (see Q1). | Neutral vs. current; adding back would raise value | Median tech SBC about 3.8% of revenue (snippet) | Damodaran 2014 blog |
| 3 | Options and RSUs outstanding | Subtract the option-pricing value of options outstanding from equity value. Put RSUs and restricted shares in the share count. | Down | Twitter 2013: options were $2.18B of $13.6B equity (16%). Much smaller for mature large caps (inference). | Damodaran 2014 blog |
| 4 | R&D capitalization (already done) | Life table. Consider industry-specific lives (avg 4.8 yrs). | Usually up for growing R&D spenders | Industry book value +91% pharma | Iqbal et al. 2025 |
| 5 | SG&A / organization capital | Capitalize a share of SG&A (about 20-30%, industry-specific), amortize over about 3.4 years | Ambiguous on value; lowers ROIC and sales-to-capital | Book value +54% business services, +61% medical equipment | Iqbal et al. 2025; Peters-Taylor; Ewens-Peters-Wang |
| 6 | Operating leases | Pre-2019: PV of commitments at the pre-tax cost of debt. Post-2019: ASC 842 liability. Add imputed interest (PV x Kd) back to EBIT. | Small up or down; ROIC falls, debt rises | Gap 2003: lease debt $4.4B | Damodaran lease paper/slides |
| 7 | Goodwill / acquisitions | Count acquisitions as reinvestment. Include goodwill in invested capital for ROIC and sales-to-capital. | Down where growth is acquisition-fed | — | Inference / McKinsey practice (not verified) |
| 8 | NOLs, deferred taxes | Zero tax while NOLs shelter income, or add the PV of NOL savings separately | Up for NOL holders | — | Damodaran taxrate.htm |
| 9 | Non-operating claims and assets | Add cash and cross-holdings. Subtract debt, after-tax pension underfunding, minorities, preferred. | Mixed | — | Gap: not sourced this session |
| 10 | Normalizing EBIT | Add back one-time charges; use average margins for cyclicals | Usually up | — | Gap |

---

## 1. Stock-based compensation: expense vs. add-back, dilution, effect on value

### Takeaway
Damodaran treats SBC as an operating expense at the time of grant and calls adding it back indefensible. GAAP EBIT from XBRL already deducts SBC, so the current model is already "Damodaran-correct" on flow SBC. What it is missing is the stock-side claim: options outstanding should be valued and subtracted from equity, and RSUs and restricted shares belong in the share count. That adjustment lowers value, so SBC cannot explain the 20-30% undervaluation. If anything, the market may be pricing companies as if SBC were partly added back, the way many non-GAAP figures treat it.

### Cited Findings
- Damodaran (Feb 13 2014, Twitter case): SBC is "closer in spirit to an in-kind compensation than a non-cash compensation." Unlike depreciation it should not be added back. Adding it back has "no logical or financial rationale." — [Damodaran blog, 2014](https://aswathdamodaran.blogspot.com/2014/02/stock-based-employee-compensation-value.html)
- In his Tesla dilution slides, Damodaran calls the SBC add-back an "even more indefensible practice." The "non-cash expense" rationale is "a dangerous bending of logic." — [Damodaran, TeslaDilution.pdf](https://pages.stern.nyu.edu/%7Eadamodar/pdfiles/blog/TeslaDilution.pdf)
- If R&D is capitalized, add back only the R&D portion of SBC and subtract depreciation on the resulting research asset. This keeps the R&D adjustment consistent. — [Damodaran blog, 2014](https://aswathdamodaran.blogspot.com/2014/02/stock-based-employee-compensation-value.html)
- Existing options are a "deadweight" claim. Value them with an option pricing model, subtract that value from equity value, and divide by actual shares outstanding. Restricted stock simply goes into shares outstanding. — [Damodaran blog, 2014](https://aswathdamodaran.blogspot.com/2014/02/stock-based-employee-compensation-value.html); [Damodaran, Equity to Employees notes](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/valopt.pdf)
- Expensing future SBC in cash flows and subtracting existing options is not double counting. Damodaran says the second effect "will continue until all of the options either expire or are exercised." — [Damodaran blog, 2014](https://aswathdamodaran.blogspot.com/2014/02/stock-based-employee-compensation-value.html)
- Twitter Q4 2013 numbers: SBC add-back $521.2M turned a GAAP loss above $0.5B into a $9.774M adjusted profit. 42.71M options (average strike $1.84) were valued at $2.182B against $13.6B equity value and 555.2M shares including restricted shares. — [Damodaran blog, 2014](https://aswathdamodaran.blogspot.com/2014/02/stock-based-employee-compensation-value.html)
- For multiples, Damodaran recommends: "Option-adjusted PE = (Market capitalization + Estimated value of options outstanding)/ GAAP Net Income." He says not to use diluted share counts, which get it right "only by accident." — [Damodaran blog, 2014](https://aswathdamodaran.blogspot.com/2014/02/stock-based-employee-compensation-value.html)
- Size, from search snippets that I could not verify against the primary documents:
  - Median S&P 500 tech SBC is about 3.8% of revenue, roughly 3-5 times other sectors. — [Equity Methods](https://www.equitymethods.com/?p=31252)
  - Russell 3000 IT sector SBC/sales was 4.0% in aggregate and 6.4% at the median in 2022. — [Mauboussin/Callahan, Counterpoint Global (via Eaton Vance)](https://eatonvance.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_stockbasedcompensation.pdf)
  - Callahan and Mauboussin (2023) estimate about 16% of buyback cash outflows can be tied to stock compensation. — [search snippet; Morgan Stanley/Counterpoint Global](https://eatonvance.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_stockbasedcompensation.pdf)
- Example: Meta SBC was $16.7B in 2024 vs. $14.0B in 2023 (secondary Substack source). — [Dave Ahern Substack](https://daveahern.substack.com/p/dilution-101-stock-based-compensation)

### Inferences
- Direction for the backtest:
  - Keeping SBC expensed, as GAAP EBIT does now, is correct per Damodaran. Do not add it back.
  - Implement two things: (a) subtract the value of options outstanding, which is in the XBRL option footnote tags; (b) use basic shares plus unvested RSUs and restricted shares. Both lower value.
  - Expect a small effect, likely under 1-3% of equity, for mature large caps that grant mostly RSUs. The effect is larger for option-heavy firms. This is an estimate, not sourced.
- If the goal is price-fit rather than intrinsic correctness, the market may be capitalizing SBC partly as non-cash. A sensitivity case that adds back SBC on 2012-2023 tech names would show how much of the gap SBC "explains." At about 4% of revenue against EBIT margins of 25-30%, add-back would raise NOPAT by roughly 13-16% for tech names.
- Avoid double counting with buybacks: if SBC is expensed, buybacks that offset SBC dilution should not be counted as an extra cost.

### Gaps
- I did not find a study quantifying the SBC effect on DCF price-fit for large caps.
- I could not fetch the Mauboussin SBC paper (eatonvance.com not on the network allowlist), so its numbers are from snippets.

## 2. Marginal vs. effective vs. cash taxes; deferred taxes, foreign earnings, NOLs

### Takeaway
Damodaran's own recommendation is the effective rate in early years, converging to the marginal rate, with the marginal rate in the terminal value. In 2012-2017 he described the US marginal rate as about 40% including state taxes, so the model's 40% terminal rate follows his rule. Applying 40% to the base year and all forecast years is stricter than his guidance, though. Large-cap cash and GAAP effective rates were well below that (the request cites 12-18% cash rates; the post-TCJA average GAAP ETR was just over 20%). Moving the tax rate from 40% to 25% alone raises NOPAT 25%, which is about the size of the observed undervaluation. The market also appears to price persistent low foreign-income tax rates, which the "marginal forever" rule ignores.

### Cited Findings
- "Most U.S. firms face a marginal rate of about 40% or higher once state and local taxes are included" (pre-2018). — [Damodaran, More on effective tax rates](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valquestions/taxrate.htm)
- "It is critical that the tax rate used in perpetuity to compute the terminal value be the marginal tax rate." The effective rate can be used in early years and moved toward the marginal rate over time. — [Damodaran, taxrate.htm](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valquestions/taxrate.htm)
- Damodaran's example starts at a 24% effective rate and raises it to 35% over time. In his Convoy example, using the effective rate forever implicitly assumes deferred taxes will never be paid. — [Damodaran on Valuation, tax effect (O'Reilly excerpt)](https://www.oreilly.com/library/view/damodaran-on-valuation/9780471751212/9780471751212_tax_effect.html)
- Low effective rates come from deferral and credits, and "firms eventually do have to pay their deferred taxes." — [Damodaran, taxrate.htm](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valquestions/taxrate.htm)
- On multinationals, the "safest" approach is to "keep the income from each country separate and apply a different marginal tax rate to each income stream." — [Damodaran, taxrate.htm](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valquestions/taxrate.htm)
- NOLs have two options:
  - Set the tax rate to zero (for both NOPAT and the cost of capital) while NOLs shelter income.
  - Value the firm without the NOL, then add the NOL value. Multiplying NOL by the tax rate "assumes that the tax savings are both guaranteed and instantaneous" and overstates value.
  - [Damodaran, taxrate.htm](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valquestions/taxrate.htm)
- Post-TCJA, the average US corporate ETR is "just over 20%," lower than before the TCJA. Public, multinational and large firms saw substantial ETR cuts on average. — [UNC Kenan Institute, TCJA and ETR distribution](https://www.kenan-flagler.unc.edu/perspectives/how-is-tcja-influencing-the-distribution-of-corporate-effective-tax-rates/)
- Dyreng and Hanlon (Brookings 2019) find that purely domestic firms saw a much sharper drop in cash ETRs after the TCJA. They build on Dyreng, Hanlon, Maydew and Thornock (2017), who found that tax avoidance has risen over 30 years. Snippet only; the PDF host was blocked. — [Dyreng & Hanlon, Brookings](https://www.brookings.edu/wp-content/uploads/2019/12/Dyreng-Hanlon-12.14.19.pdf)
- McKinsey practice is NOPAT = EBITA − operating cash taxes, where cash taxes adjust the tax provision for the change in operating deferred taxes. A growing DTL lowers the cash tax burden and raises NOPAT. Secondary snippets; I could not access McKinsey Valuation 7th ed. ch. 20 "Taxes". — [Mauboussin ROIC paper via Eaton Vance](https://www.eatonvance.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_returnoninvestedcapital.pdf); [McKinsey Valuation 7e, ch. 11](https://oreilly.com/library/view/valuation-7th-edition/9781119610885/c11.xhtml)

### Inferences
- Yes, applying 40% from year 1 pre-2018 is a likely major source of undervaluation:
  - The NOPAT multiplier from 40% to 20% is 0.80/0.60 = 1.33 (+33%). From 40% to 25% it is +25%.
  - If the terminal value is about 60-75% of value and keeps the marginal rate, a corrected path (effective rate in years 1-5, converging to marginal by year 10) recovers maybe a third to a half of that. These are my estimates, not sourced.
- Recommended mechanical rule:
  - Compute base-year tax as max(0, min(marginal, cash taxes paid / pre-tax income)). Use the XBRL tag IncomeTaxesPaidNet, or the GAAP provision minus the change in net DTL.
  - Converge linearly to the marginal rate by the end of the high-growth period.
  - Use a blended marginal rate for foreign income (US share × US marginal + foreign share × foreign statutory rate) in the terminal value. This follows Damodaran's "separate streams" advice.
- Test a version where the terminal rate equals the post-2018 21% federal statutory rate plus about 4% state (25%). That is what the model already does after 2018. Also test a pre-2018 terminal rate of about 30-35% to reflect the deferral of foreign earnings that markets appeared to price.
- Look for evidence the market priced deferral. Before 2017, unrepatriated foreign earnings carried a deferred repatriation tax. Many firms asserted indefinite reinvestment, which let them book no deferred tax liability on those earnings.

### Gaps
- I could not retrieve primary figures for large-cap cash ETRs 2012-2023 (Brookings host blocked). The 12-18% figure in the request is the user's, not verified here.
- I found no paper quantifying DCF error from statutory vs. effective tax assumptions.

## 3. Intangibles: capitalizing SG&A/marketing, effect on ROIC, sales-to-capital, reinvestment

### Takeaway
Academic evidence supports capitalizing part of SG&A as organization capital. Rules of thumb are 30% of SG&A with a 3-year life and 100% of R&D with a 5-year life. Industry-specific estimates (Iqbal et al. 2025) average lives of 4.8 years for R&D and 3.4 years for SG&A, and fit future returns and investment better. Capitalizing raises invested capital and reinvestment and moves NOPAT by the difference between spending and amortization. For a mechanical DCF, the main effect is to lower ROIC and raise reinvestment rates. The value effect depends on how growth is linked to reinvestment.

### Cited Findings
- Iqbal, Rajgopal, Srivastava and Zhao, "A Better Estimate of Internally Generated Intangible Capital," Management Science 71(1):731-752 (2025):
  - They criticize two rules of thumb: "30% of SG&A and 100% of R&D expenses are investments" and useful lives of "three and five years."
  - They estimate industry-specific capitalization and amortization rates, separating investment from maintenance SG&A.
  - Average useful lives are 4.8 years for R&D and 3.4 years for SG&A.
  - Adjusted book values have a "greater association with future returns and investments" than reported values or rule-of-thumb values.
  - Largest book value increases: pharmaceuticals +91%, medical equipment +61%, business services +54%.
  - [Management Science](https://pubsonline.informs.org/doi/fpi/10.1287/mnsc.2022.01703); [IDEAS](https://ideas.repec.org/a/inm/ormnsc/v71y2025i1p731-752.html); [Columbia working paper](https://business.columbia.edu/sites/default/files-efs/imce-uploads/CEASA/Events%20Page/value_internally_generated_intangible_capital.pdf)
  - A Columbia press release says industries are "undervalued by as much as 220%." This is press framing; I did not verify it in the paper. — [Columbia research brief](https://business.columbia.edu/research-brief/valuing-intangible-capital-trillion-dollar-tech-giants)
- Peters and Taylor ("Intangible capital and the investment-q relation," JFE 2017) define total q as market value / (physical + intangible capital). Intangible capital = knowledge capital (from past R&D) + organization capital (a fraction of past SG&A). — [Peters & Taylor](https://www.stern.nyu.edu/sites/default/files/assets/documents/Wharton-Peters_taylor_Intangible%20capital%20%26%20Q.pdf); [Taylor site](https://finance-faculty.wharton.upenn.edu/luket/2015/02/11/intangible-capital-and-the-investment-q-relation/)
- Ewens, Peters and Wang estimate from acquisition prices that R&D capital depreciates at 32% a year and that about 28% of SG&A is investment in organization capital. — [NBER w25960](https://www.nber.org/papers/w25960.pdf)
- Lev and Srivastava, "Explaining the Recent Failure of Value Investing," Critical Finance Review 11(2):333-360 (2022):
  - Expensing intangibles misclassifies glamour stocks.
  - Capitalizing R&D and SG&A reclassifies many glamour stocks as neutral or value.
  - The adjusted strategy's return is higher or less negative "in practically every year" (1993-2017).
  - [paper PDF](https://cfr.ivo-welch.info/published/papers/lev2021explaining.pdf); [IDEAS](https://ideas.repec.org/a/now/jnlcfr/104.00000115.html)
- Damodaran on customer acquisition and brand spending:
  - Capitalizing customer acquisition costs requires amortizing them over the customer's life, and the burden is on the analyst to show customers stay. — [Damodaran blog 2011](https://aswathdamodaran.blogspot.com/2011/06/from-revenues-to-earnings-operating.html)
  - Split advertising into maintenance (expense) and brand-building (capital). — [Damodaran Intangibles slides](https://pages.stern.nyu.edu/~adamodar/pdfiles/country/Intangibles.pdf)

### Inferences
- Mechanics (same as the existing R&D code):
  - Pick a capitalized fraction f of SG&A: 0.3 as a rule of thumb, 0.28 per Ewens-Peters-Wang, or industry-specific per Iqbal et al.
  - Life N is about 3-4 years, straight-line.
  - Adjusted EBIT = EBIT + f·SG&A_t − amortization_t.
  - Invested capital += unamortized organization capital.
  - Reinvestment += f·SG&A_t − amortization.
- Effect on DCF:
  - For steadily growing firms, spending exceeds amortization, so EBIT rises modestly.
  - Invested capital can rise a lot, so ROIC and sales-to-capital fall.
  - If growth = reinvestment rate × ROIC is held fixed, value changes little. If the terminal ROIC is set to the cost of capital, the extra capital mostly does not matter.
  - SG&A capitalization is therefore mainly an ROIC and sales-to-capital "diagnostic" fix, not a level fix, for the 20-30% gap. This is my reasoning, not a sourced estimate.
- Caution: Damodaran's standard models capitalize R&D but not SG&A by default. Use SG&A capitalization only where there is evidence of multi-year benefit.

### Gaps
- I found no study quantifying the DCF value change or price-fit improvement from SG&A capitalization specifically.

## 4. Goodwill and acquisitions as reinvestment; invested capital

### Takeaway
Damodaran and McKinsey practice treat acquisitions as part of reinvestment (cap ex) and include goodwill in invested capital for ROIC. McKinsey reports ROIC both with and without goodwill. The sourcing I could reach this session is thin.

### Cited Findings
- McKinsey's Valuation 7th ed., ch. 11 "Reorganizing the Financial Statements," builds invested capital, NOPAT and FCF from reorganized statements. I could not access the text. — [O'Reilly, McKinsey Valuation 7e ch. 11](https://oreilly.com/library/view/valuation-7th-edition/9781119610885/c11.xhtml)

### Inferences
- In a mechanical FCFF:
  - Reinvestment = net cap ex + Δworking capital + cash acquisitions (XBRL PaymentsToAcquireBusinessesNetOfCashAcquired). Use a multi-year average because acquisitions are lumpy.
  - Invested capital includes goodwill and acquired intangibles, which keeps ROIC and sales-to-capital internally consistent.
  - Leaving acquisitions out of reinvestment while revenue growth includes acquired revenue overstates value. Adding them lowers value for serial acquirers.
- Impairments should not reduce invested capital for ROIC purposes; add back accumulated impairments to measure capital invested.

### Gaps
- I did not retrieve a primary source quantifying the effect on large-cap DCF.

## 5. Non-operating assets and claims

### Takeaway
I did not research the equity bridge items in depth this session. The standard treatments below are the usual Damodaran/McKinsey practice but are unsourced here.

### Cited Findings
- Damodaran values outstanding employee options as a claim on equity (see section 1). — [Damodaran, Equity to Employees](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/valopt.pdf)

### Inferences (standard practice, not sourced here)
- Cash: add all cash and marketable securities. Before 2017, unrepatriated foreign cash arguably carried a repatriation tax of about 35% minus the foreign tax already paid; the TCJA replaced this with a one-time transition tax of 15.5% on cash and 8% on illiquid assets. This is from my own knowledge, not fetched this session.
- Cross-holdings: add equity-method investments at book value (or market value if listed). Remove their income from EBIT.
- Pension and OPEB: subtract (PBO − plan assets) × (1 − t). Remove non-service pension cost from EBIT if XBRL has mixed it in.
- Minority (noncontrolling) interests: subtract, ideally at market value, e.g. book NCI × the parent's P/B.
- Preferred stock: subtract.
- Contingent liabilities: subtract expected after-tax cost.

### Gaps
- No verified sizes or studies this session for pensions, NCI, trapped cash or contingencies.

## 6. Normalizing earnings

### Takeaway
I found no source specifically quantifying one-off normalization in a DCF. In practice, add back restructuring, impairment and litigation charges to base-year EBIT, or average EBIT margins over 3-5 years for cyclicals.

### Inferences
- Restructuring, impairment and other charges are tagged in XBRL (RestructuringCharges, GoodwillImpairmentLoss, AssetImpairmentCharges). Adding them back raises base EBIT, so the direction is up.
- Recurring "one-time" charges (firms that restructure every year) should be left in. One rule: average the charge over 5 years.
- Cyclical normalization: use a 5-10 year average operating margin applied to current revenue.

### Gaps
- No empirical study found.

## 7. Operating leases pre/post ASC 842

### Takeaway
Damodaran's method is unchanged by ASC 842:
- Lease debt is the PV of lease commitments at the pre-tax cost of debt. ASC 842 instead uses the incremental borrowing rate, which is close to it.
- Adjust EBIT either by adding back the lease expense and subtracting depreciation on the right-of-use asset, or approximately by adding PV × pre-tax Kd.
- Lease debt is added to debt in the WACC and in the equity bridge.

### Cited Findings
- "Adjusted Operating Earnings = Operating Earnings + Pre-tax cost of Debt * PV of Operating Leases." Alternatively, "Adjusted Operating Income = Stated OI + OL exp this year − Deprec'n." The Gap (2003) example gives about $4.4B of lease debt. — [Damodaran slides](https://pages.stern.nyu.edu/~adamodar/podcasts/valfall15/valsession7.pdf); [Damodaran slides 2022](https://pages.stern.nyu.edu/~adamodar/podcasts/valUGspr22/session9slides.pdf)
- Converting leases to debt also creates an asset of exactly the same value, so invested capital rises. — [Damodaran, Dealing with Operating Leases in Valuation (1999)](https://archive.nyu.edu/bitstream/2451/26922/2/wpa99023.pdf); [newlease.pdf](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/newlease.pdf)
- Under ASC 842 all leases create assets and liabilities for lessees. — [Stout](https://www.stout.com/en/insights/article/asc-842-impact-business-valuation)

### Inferences
- Common mechanical errors:
  - Adding the lease liability to debt without adding imputed interest back to EBIT. This understates value.
  - Discounting pre-2019 commitments at the WACC instead of Kd, which understates lease debt.
  - Ignoring the "thereafter" bucket. Damodaran spreads it over years at the average annual amount.
  - Double counting after 2019: the ASC 842 operating lease liability (XBRL OperatingLeaseLiability) is not included in reported debt, so add it once.
- The net value effect for most large caps is small (the debt is offset by higher EBIT and lower WACC). It is larger for retailers and airlines.

## 8. Studies quantifying how much adjustments change DCF value or improve price-fit

### Takeaway
Direct evidence is sparse. The closest studies:
- Kaplan-Ruback (1995): DCF within about 10% of transaction values.
- Green, Hand and Zhang (RAST 2016): correcting analysts' DCF errors changes valuations by −2% to 14% per error.
- Iqbal et al. (2025): intangible-adjusted book values associate better with future returns.
- Lev-Srivastava (2022): intangible capitalization improves value-strategy returns.

### Cited Findings
- Kaplan and Ruback (1995, JF): for 51 highly leveraged transactions 1983-1989, DCF estimates from management forecasts were "within 10 percent" of transaction values on average. — [NBER w4724](https://www.nber.org/papers/w4724.pdf)
- Green, Hand and Zhang, "Errors and questionable judgments in analysts' DCF models" (Review of Accounting Studies 2016): correcting major errors changes analysts' mean valuations and target prices by "between −2 and 14% per error." Snippet only; the source page was blocked. — [Penn State Pure listing](https://pure.psu.edu/en/publications/errors-and-questionable-judgments-in-analysts-dcf-models/); [IDEAS](https://ideas.repec.org/a/spr/reaccs/v21y2016i2d10.1007_s11142-016-9352-4.html)
- Francis, Olsson and Oswald (2000, JAR) compare DDM, FCF and residual income value estimates. I could not retrieve the specific accuracy numbers. — [search result](https://www.biz.uiowa.edu/faculty/elie/ValByMult.pdf)
- Iqbal et al. 2025 and Lev-Srivastava 2022: see section 3.

### Inferences
- Rough ranking of likely contributors to the 20-30% median undervaluation, from my reasoning:
  1. Tax rate (40% marginal applied from year 1 pre-2018), up to +25-33% on NOPAT.
  2. Missing normalization add-backs, a few percent.
  3. Lease EBIT interest add-back, if missing, small.
  4. Intangibles and SBC change the capital base and ROIC more than value.
  5. Option dilution and goodwill reinvestment push value down further.
- Suggested test: rerun the backtest with only the tax path changed (cash/effective rate converging to marginal by year 10). Then measure the change in the median value/price ratio separately for 2012-2017 and 2018-2023.

### Gaps
- I found no study quantifying the combined effect of these accounting adjustments on DCF price-fit for US large caps.
- Inaccessible this session: Green-Hand-Zhang full text, the Mauboussin SBC and ROIC papers, the Dyreng-Hanlon Brookings chapter, and McKinsey Valuation ch. 20 (Taxes).
