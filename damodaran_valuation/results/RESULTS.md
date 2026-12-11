> **Update:** superseded by [`RESULTS_v2.md`](RESULTS_v2.md) (data bugs fixed, v2 framework, 2024-26 fresh hold-out). Correction from the independent audit: in the untuned model terminal ROIC = WACC makes terminal growth irrelevant, so the "g ≤ rf cap" did not bind there; it matters only once terminal ROIC > WACC.

# Backtest results: Damodaran framework, untuned vs tuned

![Tuned vs untuned](tuned_vs_untuned.png)

## What was tested

- **Universe:** 111 large US non-financial companies, listed in `src/universe.py` before any results were computed. It deliberately includes later decliners (IBM, INTC, T, VZ, MMM, BA, WBA, KHC, BIIB).
- **Removed before the backtest:**
  - WBA has no price history since it was taken private in 2025.
  - Five companies with captive finance arms (F, GM, GE, CAT, DE) are excluded by a framework rule; see FRAMEWORK.md step 0.
- **Backtested:** **105 companies**, valued on 30 June each year from 2012 to 2023: **1,240 company-years**. 19 company-years were dropped (not yet listed or no filings yet), and each is logged with its reason in `data/processed/dropped.csv`.
- **Target:** the market value of equity on the valuation date (unadjusted close × shares outstanding). Error = `ln(framework value / market value)`.
- **Train/test split, fixed before any results:**
  - **TRAIN:** valuation dates 2012–2018 × 68 tickers (a deterministic ~70% hash split).
  - **TEST-time:** dates 2019–2023 × the same 68 tickers.
  - **TEST-ticker:** dates 2012–2018 × 37 tickers never used in tuning.
  - **TEST-both:** dates 2019–2023 × those 37 unseen tickers.
- **Tuning:** a grid search over 144 combinations. It covers only the "story default" knobs and Damodaran's own Ginzu override switches. The structural rules stay fixed: riskfree rate, implied ERP, betas, terminal growth ≤ rf. The objective is the median |log error| on TRAIN, with one guard-rail: a setting may not weaken the link between the value/price gap and later returns.

## Headline error rates (held-out data: all 774 test company-years)

| | Untuned (Damodaran defaults) | **Tuned** | Pricing baseline: industry EV/Sales |
|---|---|---|---|
| Median absolute % error (MdAPE) | 44.6% | **44.3%** | 33.8% |
| Median \|log error\| | 0.533 | **0.501** | 0.356 |
| Bias (median log error) | −0.354 (≈ 30% below market) | **−0.228** (≈ 20% below) | −0.053 |
| Within ±25% of market value | 26.2% | **29.5%** | 38.1% |
| Within ±50% of market value | 55.7% | **56.1%** | 69.0% |
| Rank correlation of (value − price) with next-3-year excess return | −0.03 | **+0.05** | +0.06 |

On the training data tuning looks strong: MdAPE falls from 45.2% to 36.0% and median |log error| from 0.538 to 0.394. Only part of that carries over to unseen data.

### Ticker-clustered bootstrap (2,000 resamples of companies)

| Set | Untuned 95% CI | Tuned 95% CI | Tuned − untuned, 95% CI |
|---|---|---|---|
| ALL TEST | 0.467–0.603 | 0.433–0.576 | −0.080 to +0.028 |
| TEST-time | 0.462–0.674 | 0.420–0.603 | −0.125 to +0.020 |
| TEST-ticker | 0.370–0.642 | 0.362–0.569 | −0.120 to +0.036 |
| TEST-both | 0.451–0.636 | 0.438–0.690 | −0.067 to +0.146 |
| TRAIN | 0.449–0.648 | 0.343–0.447 | −0.237 to −0.072 |

## Full metrics

| set | model | n | median \|log err\| | MdAPE | bias (median log err) | within ±25% | within ±50% | rank IC vs 3y excess return | cheap-minus-expensive tercile, 3y excess return |
|:--|:--|--:|--:|:--|--:|:--|:--|--:|:--|
| TRAIN | Untuned | 466 | 0.538 | 45.2% | −0.454 | 26.8% | 56.2% | −0.077 | −6.3% |
| TRAIN | Tuned | 466 | 0.394 | 36.0% | −0.192 | 33.5% | 65.7% | 0.069 | 17.6% |
| TRAIN | EV/Sales baseline | 466 | 0.271 | 26.8% | −0.036 | 47.4% | 77.3% | 0.046 | 16.2% |
| TRAIN | EV/EBITDA baseline | 466 | 0.290 | 27.7% | −0.156 | 46.6% | 74.5% | −0.118 | −17.2% |
| TEST-time | Untuned | 340 | 0.576 | 48.0% | −0.388 | 25.6% | 52.9% | −0.063 | 8.4% |
| TEST-time | Tuned | 340 | 0.517 | 44.3% | −0.237 | 31.8% | 57.1% | −0.017 | 11.3% |
| TEST-time | EV/Sales baseline | 340 | 0.320 | 30.9% | −0.035 | 41.2% | 72.1% | 0.113 | 3.7% |
| TEST-time | EV/EBITDA baseline | 340 | 0.350 | 32.1% | −0.263 | 37.9% | 70.9% | −0.145 | −32.9% |
| TEST-ticker | Untuned | 249 | 0.487 | 41.4% | −0.334 | 30.1% | 60.2% | −0.081 | −0.4% |
| TEST-ticker | Tuned | 249 | 0.438 | 40.6% | −0.168 | 30.5% | 59.0% | 0.035 | 8.6% |
| TEST-ticker | EV/Sales baseline | 249 | 0.345 | 31.7% | −0.111 | 41.4% | 72.7% | 0.029 | 11.3% |
| TEST-ticker | EV/EBITDA baseline | 249 | 0.249 | 24.4% | −0.104 | 51.0% | 79.9% | 0.024 | 0.2% |
| TEST-both | Untuned | 185 | 0.535 | 43.6% | −0.355 | 22.2% | 54.6% | 0.102 | 6.0% |
| TEST-both | Tuned | 185 | 0.567 | 49.9% | −0.309 | 23.8% | 50.3% | 0.144 | −10.4% |
| TEST-both | EV/Sales baseline | 185 | 0.452 | 40.6% | 0.001 | 28.1% | 58.4% | 0.057 | 31.2% |
| TEST-both | EV/EBITDA baseline | 185 | 0.431 | 38.4% | −0.222 | 33.0% | 67.6% | 0.002 | −31.3% |
| ALL TEST | Untuned | 774 | 0.533 | 44.6% | −0.354 | 26.2% | 55.7% | −0.027 | 5.8% |
| ALL TEST | Tuned | 774 | 0.501 | 44.3% | −0.228 | 29.5% | 56.1% | 0.050 | 7.8% |
| ALL TEST | EV/Sales baseline | 774 | 0.356 | 33.8% | −0.053 | 38.1% | 69.0% | 0.064 | 10.5% |
| ALL TEST | EV/EBITDA baseline | 774 | 0.338 | 31.0% | −0.203 | 41.0% | 73.0% | −0.032 | −20.1% |

Machine-readable versions: `metrics.csv`, `valuations.csv` (one row per company-year), `grid_search.csv` (all 144 settings), `configs.json`, `bootstrap.csv`, `sector_breakdown_test.csv`.

## Held-out error by sector (median |log error|)

| Sector | n | Untuned | Tuned |
|---|---|---|---|
| Utilities (dividend model) | 51 | 0.26 | 0.26 |
| Communication | 47 | 0.40 | 0.39 |
| Technology | 122 | 0.42 | 0.44 |
| Industrials | 107 | 0.46 | 0.42 |
| Health Care | 117 | 0.58 | 0.50 |
| Consumer Disc. | 79 | 0.54 | 0.52 |
| Consumer Staples | 117 | 0.61 | 0.57 |
| Materials | 61 | 0.76 | 0.66 |
| Energy | 73 | 1.05 | 1.02 |

## What changed in the framework (the tuning result)

The tuned settings, chosen on TRAIN only:

1. **Keep the effective tax rate in the terminal value.** Untuned, it converged to the marginal rate (40% before 2018). This was the largest single source of undervaluation.
2. **Target margin = 50% the firm's margin + 50% the normalized industry margin.** Untuned, it was the firm's current margin.
3. **Sales-to-capital = max(firm, industry).** Untuned, it was the industry average.
4. **Terminal ROIC keeps 50% of the current excess return** (a moat). Untuned, it equalled the cost of capital.
5. **Drop cyclical margin normalization.** It hurt in energy and materials.
6. **Leave growth on the firm's own 5-year history.** Pulling growth toward the riskfree rate did worse.

Framework rules added during development and applied to both untuned and tuned:
- the dividend model for regulated utilities, which cut utilities' error from 1.83 to 0.26;
- the 3-year normalized industry margin;
- the captive-finance exclusion.

## How to read this

1. **The tuned framework is better on average, but only a little, and the gain is not statistically secure.** Pooled held-out error fell from 0.533 to 0.501 (−6%). Bias shrank by about a third, and stocks within ±25% of market rose from 26% to 30%. Tuning improved the two holdouts that shared either tickers or years with training. **It got worse on the fully unseen slice** (0.535 → 0.567). The council's acceptance rule — keep a setting only if it wins on every holdout — therefore **fails**, and the bootstrap interval for the pooled gain includes zero (−0.080 to +0.028). In-sample the gain looked large (0.538 → 0.394), and most of it did not carry over. That is overfitting, even with only 144 settings.
2. **A plain industry multiple tracks market prices better than any DCF version** (MdAPE about 34% against about 44%). This is expected. A multiple is pricing: it copies what the market pays for similar firms. Damodaran's DCF is valuation, and its job is to disagree with price when the story says so. If the only goal is to land close to the price, use the multiple. In this test, a small gap to market price is evidence of calibration, not of correctness.
3. **The framework undervalues on average** (−0.23 log points after tuning). Three likely causes:
   - Book-based sales-to-capital overstates reinvestment for asset-light mega-caps.
   - The terminal growth cap of g ≤ rf bit hard during the 2012–2021 low-rate years.
   - The sample is survivors that went on to do well, priced at levels the market later rewarded.
4. **Can the gap predict returns?** Barely. The rank correlation between the gap and the next 3 years' market-relative return is about +0.05 tuned and −0.03 untuned. That is noise-level with about 100 companies. The "cheap" tercile beat the "expensive" one by about 8 percentage points over 3 years, inconsistently across splits. Do not treat the gap as a trading signal from this evidence.
5. **Where the framework works:** utilities (dividend model), communication, technology and industrials. **Where it fails:** energy and materials. Point-in-time commodity cycles defeat both status-quo margins and 5-year averages. Damodaran's own fix is to normalize the commodity price, which needs price-deck data this project does not have.

## Known limitations (not fixed)

- **Survivorship:** firms acquired or delisted before 2026 have no free price history. The sample is "large caps that still exist", which flatters the market's pricing.
- **Rating spreads:** the synthetic-rating spread table is Damodaran's January 2026 table for all years, because historical tables are not archived. The effect is small for mostly investment-grade large caps.
- **Industry assignments** for the 105 companies were made by hand. Damodaran's historical company-to-industry lists are not archived.
- **Implied ERP is market-derived.** It is backed out of S&P 500 prices, so even the "untuned" model is partly anchored to the market.
- **Not modelled:** employee options and probability of failure (both default to 0), NOLs, and one-off items.
- **Banks, insurers, REITs and captive-finance industrials:** their procedures are documented but not backtested.
