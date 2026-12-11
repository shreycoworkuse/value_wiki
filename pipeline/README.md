# needle: one-year stock classifier for the needle-hunting framework

Give it a company and a date. It rebuilds what was knowable on that date and
runs it through the framework from the research reports:

- `reports/Small capital 30 percent strategies.md` (sleeves, screens, gates, scorecard)
- `reports/Macro layer for needle hunting.md` (regimes, sector winds, scorecard v2)

It returns a class and the expected shape of the next 12 months. If later
prices exist, it also shows what actually happened; that outcome is never an
input to the classification.

```
company + date
  -> point-in-time snapshot     only filings and prices public on that date
  -> metrics                    FCF yield, P/E, EV/EBIT, P/B, NCAV, F-score, asset vs EBITDA growth,
                                dilution, momentum, MAX, drawdown, liquidity
  -> 5 gates (pass/fail)        survival, integrity, tradability, not-a-lottery, macro survival
  -> catalysts                  capex digested, FCF inflection, deleveraging, value buyback,
                                insider buying, structural event
  -> scorecard v2 (100 pts)     cheapness 22, turning point 18, profitability 13, neglect 8,
                                insiders 9, capital allocation 9, runway 9, sector wind 8,
                                macro fit 4, GSY overheat penalty -10
  -> macro regime               GREEN / AMBER / RED / BLOOD: sets the buy bar
  -> sleeve screens             A deep value, B needle, C special situation
  -> class + 1-year outlook + base rate + position size
```

## Classes

| Class | 1-year expectation | Action |
|---|---|---|
| `NEEDLE_FULL` | Right-skewed: small, cheap, FCF-rich, turning | 4-5% at cost |
| `NEEDLE_STARTER` | Right-skewed, weaker evidence | 2-3% |
| `DEEP_VALUE` | Mean reversion over 1-3 years, basket-level edge | 2-3% basket position |
| `SPECIAL_SITUATION` | Event-driven, low market beta | Review the event; 3-8% if downside is bounded |
| `QUALIFIES_REGIME_BLOCKED` | Qualifies, but the regime is RED | Wait for AMBER or BLOOD |
| `WATCH` | Market-like: good score, fails a needle screen | Watchlist |
| `PASS` | No edge at this price | None |
| `TOO_ILLIQUID` | Untradable at your size | None |
| `MACRO_FRAGILE` | Breaks under +200bp rates, -15% FX, +$30 oil, or -30% revenue | None |
| `AVOID_LOTTERY` | Left-skewed: MAX spike, >50% run-up, or P/E >= 50 | Avoid |
| `AVOID_OVERHEATED` | Industry up >= 100% net of market in 2 years: ~50% crash odds | Avoid unless the score is >= 85 (then <= 2%) |
| `AVOID_INTEGRITY` | Pledges, auditor, going concern, forensic accrual flags, dilution | Avoid |
| `AVOID_PERMANENT_LOSS` | Levered and unprofitable, or fails the -30% revenue stress | Avoid |
| `INSUFFICIENT_DATA` | Fewer than 55% of key inputs available | Supply more data |

The class describes a **new purchase** on that date. For a stock you already
hold, use the sell rules (thesis break, integrity breach, P/E >= 40-50x), not
this label. Winners often trip `AVOID_LOTTERY` after a big run, and that is
not a reason to sell.

## Install and run

Only the standard library is needed. yfinance is optional, for non-US stocks.

```bash
cd pipeline
```

```bash
pip install -e ".[global,test]"
```

The SEC asks automated clients to identify themselves:

```bash
export NEEDLE_USER_AGENT="needle-research your-contact"
```

**US stock (SEC filings, truly point-in-time), one date:**

```bash
python -m needle classify "Ethan Allen" --as-of 2023-06-30 --trend-symbol stooq:^rut --market-symbol stooq:^spx
```

**Classify each quarter across a period:**

```bash
python -m needle classify ETD --as-of 2018-01-01 --to 2024-12-31 --step quarterly --trend-symbol stooq:^rut
```

**Indian or Japanese stock via yfinance, with your manual macro readings and qualitative overlay:**

```bash
python -m needle classify "KPIT" --provider yf --as-of 2026-12-01 --macro examples/macro_dec2026_india.json --overlay examples/overlay_template.json --trend-symbol yf:^CNXSC --capital 60000
```

**Your own data** (for example a Screener.in export converted to JSON; see `tests/fixtures/companies/*.json` for the schema):

```bash
python -m needle classify NEEDLECO --provider json --data tests/fixtures/companies --as-of 2023-06-30 --no-fred
```

**Backtest a list, then measure what each class actually did:**

```bash
python -m needle scan --tickers-file my_universe.txt --from 2012-01-01 --to 2024-12-31 --step quarterly --out scan.csv
```

```bash
python -m needle calibrate scan.csv
```

`calibrate` prints, per class, the count, mean and median 1-year return, the
share above +30% and below -20%, and the median drawdown. Those empirical
rates are what should replace the base-rate text in `needle/config.py`.

## Data sources and how point-in-time each is

| Provider | Markets | Fundamentals | Point-in-time? |
|---|---|---|---|
| `sec` (default) | US filers | SEC EDGAR XBRL company facts | **Yes**: each fact's filing date is used, and restatements appear only after they were filed |
| `yf` | Global (`.NS`, `.BO`, `.T`, `.L`, ...) | yfinance, about 4 annual years | **No**: assumed public 90 days after fiscal year end (`--lag-days`). Analyst and ownership data describe today and are ignored for old dates |
| `json` | Anything | Your file; add `available` dates to make it point-in-time | Only if you supply filing dates |
| FRED | Macro | HY OAS, CCC OAS, 10-yr, TIPS, fed funds, broad dollar, Brent, 2s10s, Sahm | Values up to the as-of date (rare revisions ignored) |
| Stooq / yf / csv | Index and sector prices | `--trend-symbol`, `--industry-symbol`, `--market-symbol` | Yes (prices) |

Inputs no free feed provides go in the `--overlay` JSON (template in
`examples/`): analyst count, insider buying, promoter pledges, governance
flags, catalysts, your runway estimate, sector capex and policy. **Missing
inputs never earn points and never pass a gate by assumption.** They show as
UNVERIFIED and lower the confidence figure.

## What this tool cannot do

- **It is not calibrated yet.** The base rates printed with each class are
  portfolio-level figures from the research, several from secondary sources.
  They are not single-stock probabilities. Run `scan` and `calibrate` on a
  point-in-time universe before trusting any class.
- **Survivorship bias.** A ticker list made from today's survivors will flatter
  every class. Include delisted companies.
- **Thresholds tagged [J] are untested judgment calls**, all set in
  `needle/config.py`. Every variant you try counts toward multiple testing.
- **No forward estimates** unless you supply them. P/E is trailing by default.
- **Cross-sectional ranks use absolute proxies:** "top-decile MAX" is a 10%
  one-day gain and "top-30% book-to-market" is P/B <= 1.5. A universe-wide scan
  would rank them properly.
- Educational research tool, not investment advice.

## Tests

```bash
python -m pytest -q
```

The tests use synthetic companies generated by
`tests/fixtures/make_fixtures.py`, made-up firms that exercise each branch.
They cover:
- the point-in-time cut, including restatements and SEC tag switches
- the F-score
- every class
- the regime rules, including that a trend break without credit stress is never RED
- the GSY override
- that missing data is never assumed
- the CLI
- a stubbed yfinance provider
