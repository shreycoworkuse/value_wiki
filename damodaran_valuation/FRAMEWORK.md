# A deterministic Damodaran valuation procedure (v2, backtest-tuned)

This is the operating manual: a fixed sequence of steps, each with a formula and a
default, distilled from Aswath Damodaran's books, his *Musings on Markets* blog, his
NYU valuation lectures, his `fcffsimpleginzu.xlsx` spreadsheet ("the Ginzu") and his
datasets. The sourced, cited research behind every rule is in
[`reports/Damodaran valuation methodology.md`](reports/Damodaran%20valuation%20methodology.md).

The backtest in this folder runs steps 0–8 mechanically. Where the backtest changed a
default, the step is marked **[TUNED]**, with both settings shown.
Steps marked **[JUDGMENT]** are where Damodaran uses a story. Each has a mechanical
default so the procedure still runs without a human; replace the default when you
have a defensible story.

Notation: `rf` riskfree rate, `ERP` equity risk premium, `t_m` marginal tax rate,
`t_e` effective tax rate, `S2C` sales-to-capital ratio.

---

## Step 0 — Route the company (decision tree)

| If the company is… | Then value it with… | Backtested? |
|---|---|---|
| A bank, insurer or broker (debt is raw material) | FCFE or the excess-return model: equity = book equity + PV of (ROE − cost of equity) × book equity | No |
| An industrial with a captive finance arm (Ford, GM, GE Capital era, Caterpillar, Deere) | FCFF for the industrial business (subtract industrial debt only), plus the finance arm as a bank | No; excluded because filings do not split the debt |
| A REIT | FFO/dividend-based FCFE | No |
| A regulated utility | Stable-growth dividend discount model: `Equity = DPS₁ / (k_e − g)`, with `g = rf` | Yes |
| A cyclical or commodity firm | FCFF; Damodaran says to normalize margins over the cycle | Yes; **[TUNED]** normalization is switched off |
| A young or money-losing firm | FCFF with revenue built from TAM × share, the target margin set to the industry margin, plus a probability of failure | Partly (target margin = industry margin when the current margin ≤ 0) |
| A declining firm | FCFF with negative growth allowed; do not model a turnaround | Yes (the growth path follows history) |
| Everyone else (mature or growth non-financial) | Ginzu-style FCFF (steps 1–8) | Yes |

Model choice inside a firm: use FCFF by default. Use FCFE when leverage is stable, and
a dividend model when dividends run between 80% and 110% of FCFE.

## Step 1 — Gather point-in-time inputs

Use only information public on the valuation date:
- **Financials:** use trailing twelve months (TTM). That is the last 10-K, plus the current year-to-date 10-Q, minus the prior-year year-to-date. Balance-sheet items come from the latest filing. Use a figure only if it was filed on or before the valuation date.
- **Price and shares:** take the close on the valuation date. Shares come from the latest cover page, restated for any split between the filing date and the valuation date.
- **Damodaran's datasets:** an archive file `xxxYY.xls` describes January of year 20YY+1. A valuation in year Y uses file YY = Y−1.

## Step 2 — Clean the base year

1. **Capitalize R&D.** The amortizable life comes from the Ginzu industry table: 2 years (retail, restaurants), 3 (software, consumer), 5 (semiconductors, computers, mining) or 10 (pharma, aerospace, autos, chemicals, utilities).
   - Research asset = Σ R&D₋ₖ × (N−k)/N
   - Adjusted EBIT = EBIT + R&D_current − amortization
   - Add the research asset to invested capital.
2. **Treat leases as debt.**
   - From 2019 (ASC 842): use the operating lease liability.
   - Before 2019: lease debt = PV of the disclosed commitments at the pre-tax cost of debt.
   - Add imputed interest (lease debt × k_d) back to EBIT.
   - Never count leases twice.
3. **Taxes.** Effective tax rate = tax / pre-tax income, clipped to [0, t_m]. The marginal rate is 40% before 2018 and 25% from 2018.
4. **One-off items.** Add back items flagged as non-recurring unless they recur within 5 years. **[JUDGMENT]** — default: none (the backtest uses reported operating income).

## Step 3 — Cost of capital (structural, never tuned)

- **Riskfree rate:** the 10-year Treasury yield on the valuation date. After the 2025 US downgrade, Damodaran nets out the default spread (−0.23%).
- **ERP:** Damodaran's implied ERP published at the start of that year (`histimpl`).
- **Beta:** the industry's unlevered beta, corrected for cash, from that January's file. Relever it: `β_L = β_U × (1 + (1 − t_m) × D/E)`, with D including leases and E at market value.
- **Cost of equity:** `k_e = rf + β_L × ERP`.
- **Cost of debt:** a synthetic rating from interest coverage (EBIT / interest, both lease-adjusted), using the large-firm table. Pre-tax `k_d = rf + spread`; after-tax `k_d × (1 − t_m)`.
- **WACC:** `E/(D+E) × k_e + D/(D+E) × k_d × (1 − t_m)`, at market weights.
- **Sanity check:** the US cost-of-capital 10th–90th percentile range was 5.3–9.9% in January 2026.

## Step 4 — Revenue growth path [JUDGMENT]

- Years 1–5: `g_high = w × g_hist + (1 − w) × rf`, where g_hist is the firm's own 5-year revenue CAGR, bounded to ±25%.
- Years 6–10: fade linearly to `rf`.
- **Default** (both untuned and tuned): `w = 1`, i.e. the status-quo history. The backtest preferred this over pulling growth toward rf.
- With a story, replace g_high with TAM × market share, checked for the "possible → plausible → probable" test.

## Step 5 — Operating margin path [JUDGMENT] [TUNED]

- The margin moves linearly from the current margin to a target margin by year 5.
- **Untuned:** target = the firm's current margin (status quo).
- **Tuned:** target = 50% firm's current margin + 50% normalized industry margin, where the industry margin is the average of the last three Damodaran January files. This is Damodaran's own instinct: competition pulls margins toward the industry average.
- Money-losing firms: target = the normalized industry margin.
- Cyclicals: the untuned rule uses the firm's 5-year average margin. **Tuned:** this rule is off. It hurt accuracy, because 5-year averages lag commodity cycles (energy error got worse).

## Step 6 — Reinvestment [JUDGMENT] [TUNED]

- `Reinvestment_t = (Revenue_{t+1} − Revenue_t) / S2C`. This is the Ginzu's one-year lag.
- **Untuned:** S2C = the industry average (the Ginzu default).
- **Tuned:** S2C = the higher of the firm's own S2C and the industry's. Book-based industry averages carry acquisition goodwill, which overstates reinvestment for capital-light firms.
- S2C is bounded to [0.2, 10].

## Step 7 — Taxes and discount rates over time [TUNED]

- Taxes: years 1–5 use the effective rate.
  - **Untuned (Ginzu default):** converge to the marginal rate over years 6–10 and in the terminal year.
  - **Tuned:** keep the effective rate. Ginzu switch "tax-rate convergence" = No. At a 40% marginal rate before 2018 this was the largest single source of undervaluation.
- Cost of capital: firm WACC for years 1–5, then linear to the terminal cost of capital, `rf + ERP` (beta 1, the Ginzu default), over years 6–10.

## Step 8 — Terminal value and equity bridge [TUNED]

- Terminal growth `g = rf`, never above it.
- Terminal ROIC:
  - **Untuned:** = terminal cost of capital (no moat).
  - **Tuned:** = terminal cost of capital + 50% of the firm's current excess return (ROIC − cost of capital), if positive. Damodaran allows a lasting advantage to keep part of its excess return.
- Terminal reinvestment rate = `g / ROIC_T`.
- `TV = NOPAT₁₁ × (1 − g/ROIC_T) / (WACC_T − g)`. Discount it with the cumulative year-by-year factors.
- Equity = operating assets − debt − lease debt − minority interests + cash and marketable securities + equity-method investments.
- Per share = equity / shares outstanding (RSUs count as shares).
- Value employee options separately. **[JUDGMENT]** — default: ignore; for mega-caps this is usually <1% of value.
- Probability of failure: **[JUDGMENT]**, default 0. For distressed firms use a bond-rating default table: value = going-concern value × (1 − p) + distress proceeds × p.

## Step 9 — Cross-check with pricing (never replaces the DCF)

- Compare the DCF value with the industry EV/Sales and EV/EBITDA (that January's file) and with Damodaran's regression of the multiple on its companion variables:
  - PE on growth, payout and risk
  - EV/Sales on margin
  - PBV on ROE
  - EV/EBITDA on ROIC and reinvestment
- A large gap is not an error by itself. Write down which story assumption explains it.
- Run a reverse DCF: what growth or margin does the price imply? Decide whether that is plausible.

---

## The 17 judgment points and their mechanical defaults

The research report's "Every judgment point gets a percentile-anchored default"
section lists all 17 (J1–J17), each with its source. The backtest-relevant ones:

| # (report) | Judgment | Mechanical default used (untuned → tuned) | Changed by tuning? |
|---|---|---|---|
| J2–J3 | Revenue growth, years 1–5 | Own 5-year CAGR, bounded to ±25% (backtest uses one rate for years 1–5) | No |
| J4 | Target operating margin (incl. cyclical normalization) | Current margin, cyclicals at their 5-year average → 50/50 with the normalized industry margin, no cyclical averaging | **Yes** |
| J5 | Margin convergence year | 5 | No |
| J6 | Sales-to-capital | Industry average → max(firm, industry) | **Yes** |
| J8 | Terminal ROIC | WACC_T → WACC_T + 50% of current excess return | **Yes** |
| J9 | Probability of failure | 0 | No |
| J13 | Terminal growth | rf | No (rf + 0.5% tested in an earlier grid; not chosen) |
| Ginzu switch | Tax convergence to marginal | Yes → No (keep effective) | **Yes** |

How well the procedure does, and what tuning did and did not achieve, is in [`results/RESULTS.md`](results/RESULTS.md).


---

## v2 changes (current default; see `results/PREREGISTRATION_v2.md`)

v2 keeps steps 0–9 and changes these mechanical defaults:

1. **Base-year EBIT:**
   - Add back impairment charges.
   - Use only income-statement facts from the same period as revenue.
   - If OperatingIncomeLoss is missing or mis-tagged, fall back to pretax + interest, including for the margin history.
2. **Tax:**
   - Use the 3-year effective rate, Σtax / Σpretax, floored at 10% and capped at the marginal rate.
   - Hold it through the terminal value; do not converge to the 40% / 25% marginal rate.
3. **Growth, years 1–5:**
   - Start from the median of the last 5 annual revenue growth rates, which is robust to acquisitions and spin-offs.
   - Shrink it: g = 0.43 × that median + 0.57 × 3.4%. The weights come from realised growth on TRAIN rows.
4. **Terminal ROIC:** WACC_T + 50% of (current ROIC − WACC_T). Terminal growth stays at the riskfree rate.
5. **Reinvestment:**
   - Use industry sales-to-capital.
   - Floor it so that margin × (1 − t) × S2C ≥ WACC_T, so that growth never destroys value mechanically.
   - Refiners (MPC, VLO, PSX) use their own S2C.
6. **Margin:** keep the current margin; cyclical firms use the 5-year normalised margin.
7. **Fallback:** if DCF equity ≤ 0, use the industry EV/Sales value.
8. **Unchanged:** cost of capital (spot riskfree rate, Damodaran implied ERP, bottom-up beta, synthetic rating). It is not calibrated to prices.
