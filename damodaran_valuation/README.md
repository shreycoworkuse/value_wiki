# Damodaran valuation framework + backtest

A self-contained research folder inside `value_wiki`. It has three parts:

1. A step-by-step, as-deterministic-as-possible stock valuation procedure distilled
   from Aswath Damodaran's books, blog, lectures, spreadsheets and datasets.
2. A point-in-time backtest of that procedure on 105 US large caps (1,240
   company-years, 2012–2023) against the market value on each date, with
   train/test splits.
3. A constrained tuning step, with error rates and one combined tuned-vs-untuned chart.

## Read these first

| File | What it is |
|---|---|
| [`FRAMEWORK.md`](FRAMEWORK.md) | **The procedure.** Steps 0–9, formulas, defaults, and the judgment points with their mechanical defaults. Steps changed by the backtest are marked [TUNED]. |
| [`results/RESULTS.md`](results/RESULTS.md) | **Error rates**, train/test tables, bootstrap intervals, sector breakdown, interpretation and limitations. |
| [`results/tuned_vs_untuned.png`](results/tuned_vs_untuned.png) | The combined chart. |
| [`reports/Damodaran valuation methodology.md`](reports/Damodaran%20valuation%20methodology.md) | The cited research report behind every rule (about 6,500 words). |
| [`results/data_validation.md`](results/data_validation.md) | Data-correctness checks: hand-checked 10-K figures, a market-cap vs public-float cross-check and a riskfree-rate check. |
| [`council_verdict.md`](council_verdict.md) | A five-advisor "council" review of the backtest design, run before any code was written. It shaped the design: no tuning of discount-rate structure, a point-in-time data rule, a pricing baseline and a predictive check. |
| `research_notes/` | The raw research notes from four parallel research threads. |

## Headline (held-out data)

| | Untuned | Tuned | Industry EV/Sales baseline |
|---|---|---|---|
| Median absolute % error | 44.6% | 44.3% | 33.8% |
| Median \|log error\| | 0.533 | 0.501 | 0.356 |
| Within ±25% of market value | 26.2% | 29.5% | 38.1% |

- **On average, tuning helps a little.** It cuts the bias by about a third.
- **The gain doesn't hold everywhere.** On the fully unseen tickers × later years slice, the tuned version is worse. The 95% bootstrap interval for the pooled gain also includes zero.
- **A market multiple tracks price better than any DCF.** That is expected, because a multiple copies the market and a DCF is designed to disagree with it.

See `results/RESULTS.md` for the full discussion.

## How to rerun

```bash
cd damodaran_valuation
pip install pandas numpy matplotlib xlrd openpyxl tabulate
python3 src/fetch_data.py        # downloads + caches raw data (SEC, Yahoo, Damodaran); writes MANIFEST.json hashes
python3 src/parse_damodaran.py   # Damodaran archived industry files -> data/processed/industry_lookup.csv
python3 src/snapshot.py          # point-in-time snapshots -> data/processed/snapshots.csv
python3 src/validate.py          # data checks -> results/data_validation.md
python3 src/backtest.py          # grid search, metrics -> results/*.csv, configs.json
python3 src/report.py            # bootstrap + chart -> results/tuned_vs_untuned.png
```

The archived Damodaran files (`data/raw/archives/`: `betas`, `wacc`, `margin`,
`capex`, `psdata`, `vebitda` for 2011–2023, plus `histimpl`) are committed. The large
per-company downloads (SEC companyfacts and Yahoo prices, about 500 MB) are
git-ignored; `fetch_data.py` re-creates them, and `data/raw/MANIFEST.json` lists
their hashes. Processed tables and results are committed. Data fetched later can
differ slightly where companies have since filed amendments, but the point-in-time
filter discards anything filed after each valuation date.

## Code map

| File | Role |
|---|---|
| `src/universe.py` | Fixed universe, industry map, Damodaran name crosswalk, train/test split, captive-finance rule |
| `src/fetch_data.py` | Downloader with retry, failure log and hash manifest |
| `src/parse_damodaran.py` | Parses 12 years × 5 Damodaran industry datasets; point-in-time mapping |
| `src/snapshot.py` | XBRL extraction: filed-date filter, TTM roll-forward, tag fallbacks, multi-CIK merge, split-consistent shares, unadjusted prices, forward returns |
| `src/model.py` | The FCFF engine (Ginzu-style), R&D and lease adjustments, synthetic rating, utility DDM, pricing baselines |
| `src/backtest.py` | Splits, grid search with guard-rail, metrics |
| `src/report.py` | Ticker-clustered bootstrap and the chart |
| `src/validate.py` | Data-correctness report |

## Data sources

- **SEC EDGAR XBRL companyfacts:** financial statements, with the filing date of every fact.
- **Yahoo Finance chart API:** daily closes, split events and dividend-adjusted closes (for total returns); ^TNX for the 10-year Treasury yield. FRED refused connections from this environment. ^TNX matches Damodaran's year-end T-bond rates to within 0.01%.
- **Damodaran's datasets:** historical implied ERP (`histimpl`), and archived US industry unlevered betas, operating margins, sales-to-capital, EV/Sales and EV/EBITDA.
