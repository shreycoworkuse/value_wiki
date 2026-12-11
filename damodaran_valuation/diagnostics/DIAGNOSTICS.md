# DCF error diagnostics: where and why the Damodaran FCFF backtest misses market value

Independent audit of `src/model.py` on `data/processed/snapshots.csv`. The sample is the backtest's 1,240 company-years: 1,168 FCFF rows plus 72 utility rows valued with the DDM. Nothing under `src/` or `results/` was changed. All scripts are in this folder and run with `python3 dN_*.py`. Their raw output is in `dN_out*.txt`.
`common.py` re-implements `model.value` with the parts exposed, and checks that it reproduces `M.value` exactly. `value_ext()` is a generalised copy (horizon N, S2C floor, overrides) that also reproduces `M.value` at the defaults.

Error = ln(V / market cap). Unless a line says otherwise, figures are the untuned config on all rows, or on the non-utility rows where the DDM does not apply.

> **Overfitting warning.** Everything here is in-sample. The levers and the experiment package were chosen after looking at all 1,240 rows, test sets included. The tables show TRAIN and TEST columns only so that you can see stability. They are not a fresh hold-out. Treat the improvements as upper bounds. The fixes backed by evidence that does not come from price fit are less exposed to overfitting: observed effective tax, observed ROIC persistence, the internal-consistency floor on S2C, and the data-bug fixes. Rules chosen because they fit price are more exposed: the margin rule, the horizon and the WACC level.

---

## 0. Headline

1. **The forecast inputs are not the problem.** The 5-year revenue CAGR, the current margin and the industry sales-to-capital are almost unbiased against what actually happened over the next 3 years:
   - growth: forecast 4.4% vs realized 4.2%;
   - margin: forecast 15.9% vs realized 16.2%;
   - reinvestment rate: forecast 0.24 vs realized 0.24–0.26.

   Even giving the model the realized growth and margins (perfect foresight) cuts median |log error| by only about 0.03–0.05. The bias does not move.
2. **The bias sits in the value of cash flows after year 10.** Three structural choices compound there:
   - the discount rate is about 2pp too high relative to market pricing;
   - terminal ROIC = WACC turns the terminal value into a no-growth perpetuity, NOPAT/WACC_T ≈ 12.6×;
   - pre-2018 the tax rate converges to 40%.

   The market paid a median **21× EV/NOPAT**. The model's median is **14.6×**.
3. **Dispersion comes from the market's cross-section of multiples, which the model does not reproduce.** The rank correlation between the model's EV/NOPAT and the market's is **0.07**. Ticker fixed effects explain **37%** of the error variance, so firm-level premia are persistent. Bias accounts for only about 0.10 of the 0.535 median |log error|. Removing the bias still leaves about 0.44.
4. **The tails come from mechanical failures and data bugs.** Reinvestment that destroys value combines extrapolated M&A-driven or price-driven growth with a tiny industry S2C. Data bugs include stale EBIT, a wrong refiner industry mapping, and missing EBIT history for 213 rows. Together they produce most of the 69 rows floored at −4.6.

---

## 1. Error attribution: PV(years 1–10) vs terminal value, and market-implied levers (`d1_decomp_implied.py`)

### TV share

| | Untuned | Tuned |
|---|---|---|
| Median TV share of model operating assets | 0.565 (IQR 0.50–0.65) | 0.610 |
| PV(yrs 1–10) / market-implied operating assets | **0.30** | 0.30 |
| PV(TV) / market-implied operating assets | **0.40** | 0.49 |
| Spearman(TV share, log error) | +0.21 | +0.39 |
| Spearman(TV share, \|log error\|) | −0.09 | −0.16 |

The market's operating value is roughly 30% explicit cash flows, 40% the model's TV, and **30% missing**. Section 2 shows the explicit-period inputs are unbiased, so the missing 30% is almost all terminal value. A *larger* TV share goes with *less* undervaluation. The quintile with the lowest TV share has a bias of −0.83. Those are rows where heavy reinvestment makes PV(yrs 1–10) small or negative (see §5). TV share therefore does not cause the error. The cause is that the TV multiple is too low.

### Market-implied single levers (non-utility rows; one lever moved, all others held at untuned)

Rows are solved with `model.value` on a grid. Rows that cannot be solved inside the grid are set to the bound, and the table gives the share of such rows.

| Lever | Assumed (median) | Implied (median) | IQR implied | Rows not solvable even at grid extreme | Realized evidence (§2) |
|---|---|---|---|---|---|
| WACC (initial + terminal shift) | 0 | **−2.1pp** | −3.9 to −0.2pp | 11% | — |
| Target operating margin | 16.3% | 25.0% | 15.5–38.1% | 2% | realized next-3y margin 16.2% → margin not mis-set |
| High growth, years 1–5 | 4.7% | 14.2% | 6.1–26.6% | 13% | realized 3y 4.2%, 10y 4.1% → growth not mis-set |
| Sales-to-capital | 1.38 | >10 | — | **66%** (even S2C = 10 can't close) | realized marginal ≈ industry → not the lever |
| Terminal ROIC (g = rf) | 7.9% (= WACC_T) | ∞ | — | **64%** (no-reinvestment cap too small) | realized ROIC stays ≈ 7.5pp above WACC_T at t+10 |
| Terminal g, with ROIC_T = WACC_T | rf (2.3%) | undefined | — | 77% | **g has zero effect when ROIC_T = WACC_T** |
| Terminal g, with ROIC_T = current ROIC | 2.3% | **4.9%** | 0.5–7.3% | 20% | — |

By sector, the implied minus assumed gaps are in `d1_out_untuned.txt`:
- WACC gap: −1.2pp (Communication) to −2.9pp (Materials).
- Implied growth: 8% (Energy) to 24% (Materials).
- Implied margins: roughly 1.5× assumed in Staples, Health Care and Materials.

**Which lever is most mis-set?**
- Moving margin or growth alone needs values that the realized data contradict: 25% margin vs 16% realized, and 14% growth vs 4% realized.
- Reinvestment and terminal ROIC alone cannot close the gap.
- The only single lever that closes it within a plausible range is the **discount-rate / terminal-multiple complex**: about 2pp lower WACC, or excess returns that persist with g ≈ rf + 2.7pp.

**Code finding.** Under the untuned default, `TV = NOPAT·(1 − g/WACC_T)/(WACC_T − g) ≡ NOPAT/WACC_T`. Terminal growth is therefore irrelevant. Experiment U4 confirms this: g = rf + 1pp does not change any non-utility value. RESULTS.md cause #2, "the g ≤ rf cap bit hard", is **wrong for the untuned model**. It matters only once ROIC_T > WACC_T, as in the tuned model.

## 2. Reinvestment, growth and margin: forecast vs realized (`d2_forecast_vs_realized.py`)

The test set is 870 non-utility rows with a snapshot 3 years later.

| Quantity | Forecast (median) | Realized (median) | Median bias (fc − real) | Median abs. error |
|---|---|---|---|---|
| Revenue growth, 5y-hist CAGR vs next-3y CAGR | 4.41% | 4.22% | −0.03pp | 5.4pp |
| … riskfree as the growth forecast | 2.30% | 4.22% | −2.2pp | 5.3pp |
| Margin yrs 1–3, untuned (current; cyclicals 5y avg) | 15.9% | 16.2% | −0.4pp | 2.1pp |
| … tuned (50/50 industry) | 16.0% | 16.2% | −0.7pp | 2.3pp |
| … industry margin | 15.4% | 16.2% | −2.4pp | 5.2pp |
| Reinvestment rate yrs 1–3 (reinv/NOPAT) vs realized ΔIC/ΣNOPAT | 0.238 | 0.259 (ex-lease 0.237) | +0.02 | 0.44 |
| Tuned reinvestment rate | 0.198 | 0.237 | −0.03 | 0.41 |
| Capital per $ of new revenue: 1/ind S2C vs realized ΔIC/ΔRev | 0.71 | 0.68 (ex-lease 0.59) | ≈0 | — |
| ROIC: current vs realized avg t+1..t+3 | 14.6% | 14.8% | −0.3pp | 3.4pp |

- **Growth.** Historical CAGR is unbiased but noisy. Realized = 0.029 + 0.39 × hist, Spearman 0.24, so the best linear forecast shrinks history about 60% toward roughly 3%. Over a 10-year horizon, model and realized CAGR are both 4.1% (n = 181).
- **Margins.** The current margin is the best 3-year predictor (MAE 2.1pp). The industry margin is the worst (5.2pp). Firms above the industry margin (63% of rows) did **not** revert: realized minus current is −0.2pp, and they stayed 5.5pp above industry.
- **Sales-to-capital.** The industry S2C is right on the median. Pooled marginal S2C is 0.93 vs median industry 1.41. It is noisy at sector level:
  - Industrials reinvested *more* than assumed: marginal 0.66 vs industry 2.2.
  - Consumer Discretionary reinvested less: 3.5 vs 2.4.
  - In 22% of rows invested capital *fell* while revenue grew, through write-downs and spin-offs.

  RESULTS.md cause #1 ("book S2C overstates reinvestment") is **not supported on average**.
- **Excess returns persist.** Median ROIC − WACC_T is 7.5pp at t+3, t+5 and t+8, and 8.7pp at t+10. At each horizon, 82–88% of firms are still above WACC_T. Rank persistence is 0.64 at 3 years and 0.43 at 10 years. Survivorship flatters these numbers, but they directly contradict "ROIC_T = WACC_T by year 10".
- Error correlates with forecast error in the right direction (Spearman with log error: margin +0.42, growth +0.27), but even perfect foresight barely helps (§6).

## 3. Tax (`d3_tax.py`)

| Period | Marginal used | Raw effective tax/pretax (median, IQR) | Effective used (clipped ≤ marginal) |
|---|---|---|---|
| 2012–17 | 40% | 29.1% | ~29% (only 8% of rows above 40%) |
| 2018–23 | 25% | 20.3% | ≤25% (24% of rows clipped down to 25%) |

The yearly median effective rate falls from 31.5% (2012) to 18.5–21% (2019–23). There are no cash-tax tags in the data, so cash tax was approximated by a flat 26% / 17% proxy.

| Tax variant (untuned otherwise, non-utility) | med\|le\| | bias | median Δln V | pre-2018 | post-2018 |
|---|---|---|---|---|---|
| Untuned (converge to 40% / 25%) | 0.550 | −0.436 | 0 | 0 | 0 |
| Hold effective tax throughout | 0.486 | −0.334 | **+0.084** | +0.130 | +0.042 |
| Converge to federal statutory 35% / 21% | 0.510 | −0.383 | +0.052 | +0.063 | +0.044 |
| Flat cash-tax proxy 26% / 17% | 0.472 | −0.279 | +0.124 | +0.187 | +0.101 |

Convergence to a 40% marginal rate costs about 13% of value pre-2018 and about 4% after. Note that `t_eff` is also clipped at the marginal rate, and a tax-benefit year sets `t_eff` to 0 (57 rows, bias −0.57). Both should use a multi-year average instead.

## 4. Cost of capital (`d4_wacc.py`)

- **Distribution.** WACC for years 1–5 is p10 5.3%, median 7.3%, p90 10.0%. Terminal rf + ERP is 5.9–9.8%, median 7.9%. By sector the median runs from 6.5% (Staples) to 8.2% (Tech). By year it runs from 5.3% (2021) to 10.4% (2023, rf 3.8% + ERP 5.9%).
- **Best uniform shift.** Untuned has zero bias at **−2.0pp**, where med|le| = 0.411 (from 0.535). Tuned has zero bias at −1.0 to −1.25pp, where med|le| = 0.426.
- **Best single constant WACC for every firm-year** (initial = terminal):

| Constant WACC | 5.25% | **5.5%** | 6.0% | 6.25% | 6.5% | 7.0% | 7.5% |
|---|---|---|---|---|---|---|---|
| Untuned med\|le\| | 0.413 | **0.404** | 0.426 | 0.435 | 0.460 | 0.514 | 0.566 |
| Untuned bias | +0.03 | −0.03 | −0.14 | −0.19 | −0.24 | −0.34 | −0.43 |
| Tuned med\|le\| | 0.536 | 0.507 | 0.436 | **0.423** | 0.425 | 0.444 | 0.482 |

**How much does the WACC level explain?**
- A constant 5.5% removes essentially **all** of the bias: −0.38 → −0.03.
- It cuts med|le| by 0.13, which is about the same as the best uniform shift.
- A *constant* WACC does slightly better than firm-specific WACCs, so the beta and leverage cross-section adds no pricing information here.

**Year pattern.** Yearly bias correlates with Damodaran's implied ERP at −0.61 and with rf at −0.38. The worst years are 2023 (−0.81, ERP 5.9%, rf 3.8%), 2017 (−0.69) and 2016 (−0.60).

**Caveats.**
- A lower WACC is a stand-in for anything that raises the terminal multiple, such as persistent excess returns or longer growth. §1 shows these levers are close substitutes.
- The ERP is the S&P-500 implied ERP applied with industry betas around 1.1. The quality mega-caps in this sample earn ROIC well above the index.
- Switching to the firm's own WACC in the terminal period (`term_wacc = firm`) gives 0.505, bias −0.34.

## 5. The 15 worst rows (`d5_worst.py`, `d5b_flags.py`)

69 rows are floored at V ≤ 1% of market cap; 68 of them have negative equity. Ranked by most negative V/market cap:

| # | Row | V / mcap | Proximate cause | Type |
|---|---|---|---|---|
| 1 | MPC 2012 | −28.7 | 31% hist growth (2011 spin/acquisition) × industry S2C 0.47 ("Oil/Gas Distribution") → PV(1–10) = −$495bn. Firm S2C is 3.5. | **Data: wrong industry mapping** + model |
| 2 | MPC 2013 | −12.0 | same | Data mapping + model |
| 3 | VLO 2012 | −10.7 | same mapping; margin 2.4% vs "industry" 18% | Data mapping |
| 4–5 | MPC 2023 / 2022 | −8.5 | Andeavor-merger and price-driven growth × S2C 0.46–0.71 | Data mapping + model |
| 6 | VLO 2013 | −7.8 | same | Data mapping |
| 7 | VLO 2023 | −4.4 | same | Data mapping |
| 8 | PSX 2013 | −3.7 | same; also EBIT = pretax + interest fallback, no EBIT history | Data |
| 9 | VLO 2022 | −3.5 | same | Data mapping |
| 10 | MPC 2014 | −2.7 | same | Data mapping |
| 11 | OXY 2021 | −2.3 | −70% margin (impairments in pretax+interest fallback EBIT); Anadarko debt | Data (one-offs) + model |
| 12 | PSX 2022 | −2.1 | mapping + fallback EBIT | Data |
| 13 | OXY 2020 | −1.4 | trough margin, $38bn debt | Model (no normalisation, because m_hist is NaN) |
| 14 | FCX 2016 | −1.3 | EBIT margin −94% (oil & gas impairments); 5y average 3.6% | Data/one-off + model |
| 15 | MPC 2020 | −1.2 | COVID quarter plus $12bn goodwill impairment in EBIT | Data/one-off |

Other names that are wrong throughout:
- **CHTR**: floored 7 of 11 years. Hist growth of 31–40% (TWC merger) × cable S2C of about 0.8 gives large negative PV(1–10), alongside $63–98bn of debt.
- **CRM**: floored or below −2.4 in 11 of 12 years. Growth of about 25–33% × S2C of about 0.75–1.8 at a 4–10% GAAP margin gives a marginal ROIC of 2–7%, below WACC.
- **AMZN 2012–18**: 1–3% margin × 25%+ growth.
- **EOG 2014–21**: industry S2C of 0.21–0.52, and a negative industry margin in 2017–19 gives a negative TV.
- **HAL 2017–23**: impairment-hit margins.
- **TJX 2012–14**: stale and wrong EBIT. See bug 1.

### Likely data and engineering bugs (flagged; nothing in `src/` was changed)

1. **Stale EBIT, because `Facts.ttm()` has no staleness guard.** The revenue check catches stale revenue only. 29 rows carry an EBIT that is years older than the revenue period, with median error −0.31:
   - JNJ 2016–23 uses FY2015 EBIT for 8 years;
   - TGT 2014–18 uses 2013;
   - IP 2017–23 uses 2016;
   - TJX 2013–14 uses a 2012 fact of **$16.6M / −$16.6M**, clearly not operating income;
   - TJX 2020–23 uses 2019, plus SHW and BIIB.

   Fix: apply the 460-day guard to every flow item. On failure, fall back to pretax + interest.
2. **Refiners MPC, VLO and PSX are mapped to "Oil/Gas Distribution"**, Damodaran's midstream/pipeline industry. That gives industry S2C 0.56 vs firm 3.54, and industry margin 15% vs firm 4%. Untuned bias is −0.80. The tuned `s2c=max` choice flips this to **+1.50**, so these 35 rows move the tuning result.
3. **213 rows have no `OperatingIncomeLoss` tag**: XOM, CVX, COP, OXY, PFE, MRK, BMY, LLY, IBM, HON, EMR, NUE, PSX, NKE, ROST, ADP and others. These rows use EBIT = pretax + interest, which includes impairments, gains, pension items and equity income. **All 213 also have `margin_hist = NaN`**, because the EBIT history uses only that one tag. Cyclical normalisation therefore silently does nothing for XOM, CVX, COP, OXY, NUE and PSX.
4. **Revenue history is not adjusted for spin-offs or mergers.** IBM 2023 shows −5.2% CAGR after the Kyndryl spin-off. CHTR, MPC and NEM show acquisition-inflated CAGRs that are then charged reinvestment at S2C.
5. **Non-recurring items stay in EBIT**: FCX 2016, EOG 2016, HAL 2017/2021, MPC 2020 and OXY. The framework's "one-off items" default is "none".
6. **A one-year tax benefit sets `t_eff` to 0** (57 rows), and a TCJA-distorted TTM affects 2018.
7. Not bugs, but worth noting: 164 rows have both `lt_inv` and `equity_inv` > 0 (only 1 exactly equal), so a double count is possible but not confirmed. `src/__pycache__/backtest.*.pyc` was created by importing `backtest`; it is gitignored.

### Systematic model failure behind the tails: reinvestment that destroys value

In 72 non-utility rows, g_high > rf + 1pp while the marginal ROIC on new capital, margin × (1 − t) × S2C, is below WACC. That combination makes every extra unit of growth reduce value.

| Group | n | Bias | med\|le\| | Share floored |
|---|---|---|---|---|
| Growth that destroys value | 72 | −4.61 | 4.61 | 57% |
| Everything else | 1,096 | −0.39 | 0.52 | 3% |

59% of all floored rows fall in this group. Most of these rows have growth driven by commodity prices or acquisitions, which needs little organic capital, combined with a book-based S2C that is too low.

## 6. Experiments (`d6_experiments.py`; all 1,240 rows; IN-SAMPLE)

### One change at a time from untuned

| Experiment | med\|le\| ALL | bias | within ±25% | floored | TRAIN | TEST |
|---|---|---|---|---|---|---|
| U0 untuned | 0.535 | −0.384 | 26.5% | 69 | 0.538 | 0.533 |
| T0 tuned (repo) | 0.447 | −0.216 | 31.0% | 31 | **0.394** | **0.501** |
| U1 hold effective tax | 0.475 | −0.293 | 28.9% | 62 | 0.449 | 0.486 |
| U2 ROIC_T = WACC_T + 50% of current excess ("halfway fade") | 0.496 | −0.305 | 29.1% | 69 | 0.509 | 0.489 |
| U3 ROIC_T = current ROIC | 0.480 | −0.274 | 29.8% | 69 | 0.487 | 0.476 |
| U4 g = rf + 1pp (ROIC_T = WACC_T) | 0.552* | −0.376 | 24.9% | 69 | | |
| U5 g = rf + 1pp **and** ROIC_T = current | 0.480 | **−0.184** | 28.5% | 68 | 0.473 | 0.484 |
| U6 S2C = max(firm, industry) | 0.498 | −0.354 | 27.7% | 49 | 0.489 | 0.503 |
| U7 S2C floor so that marginal ROIC ≥ WACC_T | 0.525 | −0.366 | 27.2% | **44** | 0.529 | 0.522 |
| U8 refiner S2C fix only | 0.525 | −0.368 | 26.7% | 57 | | |
| U9 target margin 50/50 with industry (all firms) | 0.565 | −0.466 | 23.4% | 41 | | |
| U10 50/50 only for firms *below* industry; keep firm margin if above | 0.488 | −0.332 | 27.8% | 35 | 0.464 | 0.518 |
| U11 cyclical normalisation off | 0.519 | −0.366 | 26.3% | 65 | | |
| U12 growth = 50/50 hist and rf | 0.531 | −0.450 | 25.7% | 63 | | |
| U13 15-year horizon (5 high + 10 fade) | 0.523 | −0.308 | 27.8% | 81 | | |
| U14 15-year horizon (10 high + 5 fade) | 0.551 | −0.302 | 26.5% | 85 | | |
| U15 WACC −1pp | **0.446** | −0.205 | **32.3%** | 60 | 0.443 | 0.452 |
| U16 terminal WACC = firm WACC | 0.505 | −0.336 | 28.8% | 66 | | |

\*U4 changes only the utility DDM rows. FCFF values are unchanged, as §1 says they must be.

### Package and leave-one-out

REC = hold effective tax + ROIC_T keeps 50% of excess + S2C floor (marginal ROIC ≥ WACC_T) + refiner S2C fix + no cyclical normalisation.

| | med\|le\| ALL | bias | within ±25% | TRAIN | TEST | TEST bias |
|---|---|---|---|---|---|---|
| REC | 0.447 | −0.175 | 31.5% | 0.437 | **0.461** | −0.148 |
| − tax hold | 0.480 | −0.279 | | 0.486 | 0.471 | |
| − ROIC_T 50% | 0.461 | −0.259 | | 0.441 | 0.480 | |
| − S2C floor | 0.452 | −0.175 | (floored 49) | | | |
| + 50/50 margin only if below industry | 0.419 | −0.113 | 32.7% | 0.375 | 0.452 | |
| + 15-year horizon, then ROIC_T = current | 0.459 | −0.119 | | 0.433 | 0.474 | |

REC has the same ALL-row med|le| as the repo's tuned config (0.447). It has a smaller TRAIN–TEST gap (0.437/0.461 vs 0.394/0.501) and a smaller bias (−0.18 vs −0.22). Most of its parts are motivated by observed data rather than by fit.

### Perfect-foresight attribution (922 rows with 3 years of realized data)

| | med\|le\| | bias | IQR |
|---|---|---|---|
| Untuned as forecast | 0.526 | −0.369 | 0.87 |
| + realized growth (yrs 1–5) | 0.536 | −0.414 | 0.88 |
| + realized margin | 0.478 | −0.366 | 0.77 |
| + both + realized ROIC as ROIC_T | 0.455 | −0.288 | 0.82 |
| REC as forecast | 0.432 | −0.165 | 0.79 |
| REC + realized growth + margin + ROIC | 0.392 | −0.155 | 0.82 |

Knowing the next 3 years of fundamentals is worth only 0.04–0.07 of median |log error|. **The residual error is the market's valuation multiple, not forecasting error.**

### What explains the dispersion (`d7_dispersion.py`; non-floored rows; log error clipped to ±2.5)

| | R² (share of error variance explained) |
|---|---|
| Ticker fixed effects | **0.37** |
| Year fixed effects | 0.06 |
| Sector fixed effects | 0.05 |
| Ticker + year | 0.44 |
| ROIC, margin, g_hist, WACC, t_eff, log mcap | 0.18 (0.28 under REC) |

Market EV/NOPAT runs p10 11.5×, median 21.3×, p90 39.7×. The model's runs p10 9.8×, median 14.6×, p90 24.5×, and the model's terminal multiple is 1/WACC_T = 12.6×. The two multiples are nearly unrelated: Spearman(model multiple, market multiple) = **0.07**, and Spearman(market multiple, log error) = **−0.71**. Error is positively related to ROIC (Spearman +0.33): the model undervalues low-ROIC firms the most, relative to what the market pays.

---

## 7. Ranked error sources

Contributions come from one-at-a-time and leave-one-out experiments on all rows. They overlap, so they are not additive.

| Rank | Source | Contribution to bias (Δ median log error when fixed) | Contribution to dispersion (Δ med\|le\|) | Evidence |
|---|---|---|---|---|
| 1 | **Discount-rate level / terminal multiple too low.** WACC is about 2pp above market-implied; TV = NOPAT/WACC_T. | Closes all of the bias (−0.38 → ≈0 at −2pp or a constant 5.5%) | −0.12 to −0.13 | Implied WACC −2.1pp; model EV/NOPAT 14.6× vs market 21× |
| 2 | **No excess returns after year 10** (ROIC_T = WACC_T, which also makes g irrelevant) | +0.11 (current ROIC); +0.20 with g = rf + 1pp | −0.055 | Realized ROIC − WACC_T ≈ +7.5–8.7pp still at t+5…t+10; 82–88% of firms above WACC_T |
| 3 | **Tax converges to the 40% marginal rate (pre-2018)** | +0.09 (+0.13 pre-2018) | −0.06 | Effective tax 29% pre-2018 and 20% post |
| 4 | **Growth that destroys value: extrapolated growth × low book S2C** (tails) | +0.02 on the median; large on the mean | −0.01 on median; removes 25 of 69 floored rows | 72 rows: bias −4.6, 57% floored |
| 5 | **Data bugs**: stale EBIT (29 rows), refiner mapping (35), no EBIT history or fallback EBIT (213), spin/merger history, impairments | small on the median | tails; refiners alone flip from −0.8 to +1.5 under tuned S2C rule | §5 |
| 6 | Margin rule for firms below industry | +0.05 | −0.047 (in-sample; TEST gain smaller) | The industry margin is a *poor* 3-year predictor, so this is likely price-fitting |
| 7 | Year-1–5 growth and margin forecast error | ≈0 | −0.03 to −0.05 even with perfect foresight | Forecasts unbiased (§2) |
| — | **Cross-sectional multiple dispersion not captured** (firm-specific premia) | — | Remaining med\|le\| ≈ 0.40–0.44 after the bias is removed; ticker FE explain 37% of variance | Model and market multiples are uncorrelated (ρ = 0.07) |

## 8. Recommended fixes

### A. Data fixes (do first; no overfitting risk)

1. Add a staleness guard to every TTM flow item in `snapshot.py`, as revenue already has. Fall back to pretax + interest, or drop the row.
2. Remap MPC, VLO and PSX to a refining-appropriate Damodaran industry. If none fits, use firm S2C and the firm's average margin for them.
3. Build the EBIT history from the same fallback chain as TTM EBIT, so that `margin_hist` exists for the 213 fallback rows. Strip impairments and restructuring where XBRL tags exist (`AssetImpairmentCharges`, `GoodwillImpairmentLoss`, `RestructuringCharges`).
4. Use a 3-year average effective tax rate, floored at about 10%, instead of a single TTM year that can be 0.
5. Mark spin-offs and major mergers (IBM/Kyndryl, CHTR/TWC, MPC/Andeavor, NEM/Goldcorp). Use organic or pro-forma growth for those firms.

### B. Model fixes (supported by realized data, not only by price fit)

6. **Hold the effective tax rate.** If you converge, converge to the statutory federal rate plus a realistic state rate (about 35%/21%), not 40%.
7. **Terminal ROIC above WACC.** Use ROIC_T = WACC_T + about 50% of the current excess return. Once that is in place, consider terminal g slightly above rf. Realized excess ROIC showed no fade over 10 years in this (survivor) sample.
8. **Consistency floor on reinvestment.** Never let the marginal ROIC on new capital, margin × (1 − t) × S2C, fall below WACC_T for a going concern. Better still, base g_high on organic or volume growth so that price-driven revenue swings for commodity firms are not charged reinvestment. Floored rows fall from 69 to about 40.
9. Shrink the historical growth forecast toward about 3%. A 0.4 × history + 0.6 × 3% blend matches realized growth better (OLS slope 0.39). The effect on price fit is neutral to slightly negative, so do it for forecast quality, not for price fit.
10. Keep the current margin as the target for firms *above* their industry. The data show no reversion over 3 years. Do not use the tuned 50/50 rule for all firms.

### C. Calibration choices (decide explicitly; these mostly buy price fit)

11. **Discount rate.** The −2pp gap is the largest single source of bias. Before lowering WACC, choose and document the cause:
    - a lower ERP (for example the FCFE ERP net of buybacks, or the trailing-12-month cash-yield version);
    - quality or size betas below industry averages for mega-caps;
    - leaving WACC alone and accepting the gap as the DCF's "disagreement" with price.

    Do not tune WACC to fit price on the test years.
12. Report error **after removing the bias** (about 0.43–0.44) next to raw error. Most of the remaining dispersion comes from firm-specific market premia (ticker FE R² 0.37) that a mechanical DCF is not designed to reproduce.

Expected effect of A + B (in-sample estimate): med|le| on all rows falls from about 0.53 to 0.45, bias from −0.38 to about −0.17, and floored rows from 69 to about 40, with TEST about 0.46. Getting further mostly requires calibrating the discount rate or terminal multiple (C11). That has to be validated on data not used here, such as valuation dates 2024–25.
