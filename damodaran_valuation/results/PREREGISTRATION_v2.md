# Pre-registration: framework v2 (written before any v2 metric was computed on a split)

Fixed configuration: `CONFIG_V2` in `src/model.py`. It will not be changed after
the backtest is run. Each choice comes from the research report
(`reports/DCF valuation error improvements.md`) or the independent audit
(`diagnostics/DIAGNOSTICS.md`), and is justified by realised fundamentals or the
literature, not by fit to price:

| Switch | v2 setting | Evidence |
|---|---|---|
| Growth yrs 1-5 | 0.43 x median annual revenue growth (last 5y) + 0.57 x 3.4% | Median growth strips one-off M&A/spin-off jumps; shrinkage fitted by OLS of realised next-3y growth on history using TRAIN rows only (slope 0.43, intercept 1.9%); growth persistence is weak (Chan-Karceski-Lakonishok 2003) |
| Tax | 3-yr effective rate (floor 10%, cap marginal), held through the terminal value | Realised effective rates 29% (2012-17) and 20% (2018-23), never 40% |
| One-offs | Impairment charges added back to EBIT (TTM and history) | Non-recurring; audit tail rows FCX/OXY/HAL/MPC |
| Terminal ROIC | WACC_T + 50% of current excess return | Realised excess ROIC still ~8pp at t+10 (audit), McKinsey/Mauboussin persistence |
| Reinvestment | Industry sales-to-capital, floored so new capital earns >= WACC_T; refiners use own S2C | Audit: 72 value-destroying-growth rows; refiners mapped to pipeline industry |
| Margin | Current margin (cyclicals: 5-yr normalised, now available for all firms) | Current margin is the best 3-yr predictor (audit) |
| Negative DCF equity | Fall back to industry EV/Sales | A going concern is not worth <= 0; reported separately |
| Cost of capital | Unchanged (spot rf, Damodaran implied ERP, bottom-up beta) | Deliberately NOT calibrated to price (audit C11) |

Data fixes applied to all models (v1 re-run on the same fixed data):
same-period guard on income-statement facts, mis-tagged EBIT guard, EBIT history
from the fallback chain, 3-yr tax history, impairment history, Damodaran
"Retail (Online)" crosswalk for 2024+.

Evaluation:
- Splits as before (TRAIN, TEST-time, TEST-ticker, TEST-both, ALL TEST) plus
  **FRESH = valuation dates 2024-2026, never seen by the audit or the design**.
  Caveat: the 2012-2023 test rows were seen by the audit that motivated v2, so
  only FRESH is a clean hold-out.
- Price fit: median |log error|, bias, within +/-25%, bias-removed error
  (each year's median error subtracted).
- Signal: rank IC vs 1-year (non-overlapping annual) and 3-year excess return,
  plus within-sector IC.
- No grid search for v2.
