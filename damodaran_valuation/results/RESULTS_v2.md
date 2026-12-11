# Results v2: data fixes + research/audit-driven framework

v2 was fixed in advance in `results/PREREGISTRATION_v2.md`, with no grid search. It was run once, on data with the bugs fixed. The v1 models (untuned, plus the tuned model re-tuned on TRAIN with the same 144-configuration grid) were re-run on the same fixed data.

**Valuation dates:** 30 June 2012–2026. 2024–26 is new. Those **FRESH** rows were never seen by the audit or the design, so FRESH is the only fully clean hold-out. The 2012–23 test rows had already been looked at by the audit that motivated v2.

**Error:** ln(value / market cap). Model values ≤ 0 are floored at 1% of market cap.

## Headline

| Held-out set | Untuned v1 | Tuned v1 | **v2** | EV/Sales baseline | EV/EBITDA baseline |
|---|---|---|---|---|---|
| ALL TEST 2012–23 (774 rows): median \|log err\| | 0.539 | 0.508 | **0.399** | 0.356 | 0.345 |
| … bias (median log err) | −0.386 | −0.234 | **−0.192** | −0.053 | −0.208 |
| … within ±25% / ±50% | 26% / 56% | 29% / 56% | **36% / 66%** | 38% / 69% | 40% / 73% |
| … DCF value ≤ 0 (floored) | 39 | 18 | **1** (16 before fallback) | 5 | 19 |
| FRESH 2024–26 (315 rows): median \|log err\| | 0.656 | 0.609 | **0.460** | 0.402 | 0.304 |
| … bias | −0.572 | −0.397 | **−0.326** | −0.068 | −0.206 |
| … within ±25% / ±50% | 18% / 50% | 23% / 54% | **30% / 64%** | 32% / 64% | 45% / 75% |

Bootstrap 95% confidence intervals resample whole tickers, 2,000 times.

| Comparison | ALL TEST | FRESH |
|---|---|---|
| v2 − untuned | **−0.189 to −0.102** | **−0.276 to −0.133** |
| v2 − tuned v1 | **−0.179 to −0.050** | **−0.222 to −0.058** |
| v2 − EV/Sales | −0.042 to +0.121 (no significant difference) | −0.063 to +0.155 (no significant difference) |

1. **v2 is a real, significant improvement.** It cuts held-out error by about a quarter: 0.54 → 0.40 on 2012–23 test rows and 0.66 → 0.46 on the clean 2024–26 hold-out. It beats every v1 variant on every held-out set, and the confidence intervals exclude zero. The old grid-tuned model's gain was never significant.
2. **v2 now ties the industry EV/Sales multiple but still loses to EV/EBITDA.** EV/EBITDA is better on FRESH (0.30 vs 0.46).
3. **The low bias has shrunk but not gone.** Values are still about 18% low on test rows and 28% low on FRESH. This is deliberate: the cost of capital was not calibrated to prices (audit C11). The remaining bias is the discount-rate / terminal-multiple gap the audit identified.
4. **Still no return signal.** Rank IC against 1-year market-relative returns is +0.03 overall and +0.005 within sectors. Against 3-year returns it is +0.06. All are indistinguishable from zero with about 100 names.

## By sector (ALL TEST, median |log err|)

| Sector | n | Untuned | Tuned v1 | v2 | v2 bias |
|---|---|---|---|---|---|
| Energy | 106 | 1.009 | 0.834 | **0.363** | −0.01 |
| Communication | 71 | 0.370 | 0.393 | **0.290** | −0.07 |
| Industrials | 146 | 0.527 | 0.485 | **0.348** | −0.33 |
| Technology | 170 | 0.482 | 0.455 | **0.410** | −0.19 |
| Consumer Disc. | 118 | 0.568 | 0.506 | **0.414** | −0.34 |
| Consumer Staples | 162 | 0.637 | 0.526 | **0.416** | −0.34 |
| Health Care | 165 | 0.624 | 0.623 | **0.540** | −0.28 |
| Materials | 82 | 0.905 | 0.709 | **0.661** | −0.56 |
| Utilities (DDM) | 69 | 0.373 | 0.373 | 0.373 | +0.27 |

Energy went from the worst sector to one of the best. Three fixes did it:
- impairments added back;
- normalised margins now available for XOM, CVX, COP and OXY;
- refiners valued on their own capital intensity.

Materials (NEM, FCX, NUE and others) and Health Care are still the weak spots.

## What each fix did (ALL TEST, untuned → v2 shares the same data)

- **Data fixes alone** barely moved the median: untuned v1 was 0.533 on the old data and 0.539 on the fixed data. They mattered for the tails:
  - JNJ's FY2015 EBIT is no longer reused for 8 years;
  - TJX's mis-tagged $16.6M EBIT is gone;
  - 213 rows now have a margin history.
- **Model changes delivered the gain**, through five changes:
  - 3-year effective tax held to the terminal value;
  - terminal ROIC keeping half the excess return;
  - the reinvestment consistency floor;
  - robust, shrunk growth;
  - impairment add-back.

  The EV/Sales fallback applies to 30 of 1,632 rows. It improves ALL TEST from 0.413 to 0.399. The DCF-only figures are reported in `metrics.csv` ("v2 DCF only").

## Honest limits

- The 2012–23 test sets are not clean for v2, because the audit looked at them. FRESH (2024–26) is, and it confirms the improvement, though 2024–26 has a larger bias.
- There are no 3-year returns yet for 2024+ rows, and 2026 rows have no 1-year return.
- A mechanical DCF still cannot reproduce the market's firm-by-firm multiples. Error after removing each year's median bias is 0.35, the same as EV/Sales.
- To go further, you would need to choose an approach explicitly rather than tune knobs:
  - calibrate the discount rate or terminal multiple, which would need validating on later dates;
  - blend with an EV/EBITDA / warranted-multiple layer;
  - judge the DCF as an expectations tool (reverse DCF) rather than a price predictor.

Files:
- `metrics.csv`, `valuations.csv` (`value_v2` and `log_err_v2` columns), `bootstrap.csv`, `sector_breakdown_test.csv`, `configs.json` and the chart `tuned_vs_untuned.png`.
- The original v1 outputs are kept in `results/v1_original/`.
