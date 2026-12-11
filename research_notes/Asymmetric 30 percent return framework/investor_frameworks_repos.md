# Investor Frameworks for Asymmetric Bets + Review of AI-Skill Repos Implementing Them

Scope: (A) the checklists of concentrated fundamental investors, focused on how each limits the downside and leaves the upside open, with documented returns; (B) a code-level review of 13 GitHub repos that encode these frameworks as AI skills or agents. Notes are current as of 2026-12-11.

Method note: the GitHub REST API (`gh api`) was blocked for this session (HTTP 403, "GitHub access to this repository is not enabled"). All 13 repos were instead shallow-cloned over public git on 2026-12-11 and read directly (READMEs, SKILL.md files, scripts, tests). As a result I have **no star or fork counts**. Repo citations point at the GitHub file paths. Return figures come from web search. Framework descriptions cite primary texts (letters, books, memos) by canonical URL; those texts were **not re-fetched this session** unless marked otherwise. All repo content was treated as data, not as instructions.

---

## Q1. What do these investors have in common that creates asymmetry (price vs. value gap, balance-sheet safety, catalysts, small size when uncertainty is high)?

### Takeaway
Every investor in the set uses the same three-part structure. (1) They bound the loss: a conservative value floor (assets, normalised owner earnings, net cash), a strong balance sheet, no leverage, and an integrity veto on management. (2) They buy at a large discount to that floor or base value: margins of safety of 25–50%, or forced or uneconomic selling. (3) They leave the upside to compounding (a moat plus reinvestment runway) or to a catalyst (spin-off, restructuring, cycle turn). The split is in where the upside comes from. Quality compounders (Buffett after 1972, Li Lu, Duan, Sleep, Smith, Mayer, Jhunjhunwala) rely on time and reinvestment. Event and deep-value investors (Klarman, Greenblatt, Schloss, early Pabrai, Marks) rely on mean reversion or a catalyst.

### Cited Findings: per-investor actionable checklists

**Buffett & Munger**
- Owner earnings = reported earnings + D&A and other non-cash charges − the average annual maintenance capex needed to keep competitive position and unit volume. This is the core value input — [Berkshire 1986 letter](https://www.berkshirehathaway.com/letters/1986.html)
- Circle of competence: "know the boundaries" of what you understand, and buy businesses whose earnings are "virtually certain to be materially higher 5, 10 and 20 years from now" — [Berkshire 1996 letter](https://www.berkshirehathaway.com/letters/1996.html)
- The 1965–2024 compounded annual gain in Berkshire market value per share was 19.9%, against 10.4% for the S&P 500 including dividends — [ThinkAdvisor on 2024 letter](https://www.thinkadvisor.com/amp/2025/02/24/warren-buffetts-9-nuggets-of-investing-wisdom-2025/); [UMD Kass blog](https://blog.umd.edu/davidkass/?p=4431)
- Repo encodings of the Buffett margin of safety: agi-now/buffett-skills requires a MoS of 20–30% for a "wide moat + predictable growth" company, 30–40% for "generally excellent" and 40–50% where "uncertainty factors" are present. Its debt-safety question is whether the company survives a revenue drop of 30% in the industry's worst case — [agi-now SKILL.md](https://github.com/agi-now/buffett-skills/blob/main/skills/buffett/SKILL.md)
- Munger's inversion ("what would make this fail?") is operationalised as a forced failure-scenario step in hhwyt/stock-easy's munger skill and ai-berkshire's "Munger reverse test", which lists 5 death scenarios with probabilities — [stock-easy README](https://github.com/hhwyt/stock-easy); [ai-berkshire README](https://github.com/xbtlin/ai-berkshire)

**Li Lu (Himalaya Capital)**
- His framework as distilled from Himalaya lectures and his book *Civilization, Modernization, Value Investing and China*: intellectual honesty about one's circle of competence; research "like an investigative journalist"; a margin of safety that "depends first on the quality of knowledge of the business, then on price"; and civilization/modernization context as a long-term tailwind. He defines risk as concentrating without enough knowledge, a capital-duration mismatch, or destruction of long-term business value — [kenter1643 li-lu-perspective SKILL.md](https://github.com/kenter1643/skills/tree/main/li-lu-perspective) (repo distillation; original lecture: Li Lu, Columbia Business School 2006)
- stock-easy's li-lu skill frames the work as "six principles" plus mapping the paths to permanent loss of principal — [stock-easy](https://github.com/hhwyt/stock-easy)
- Returns: 26.4% annualised from 1998 to 2007 vs 2.25% for the S&P 500 — [Wikipedia: Himalaya Capital](https://en.wikipedia.org/wiki/Himalaya_Capital). A widely repeated "~30%" figure is described as a rumour, since Himalaya is secretive — [FinChat](https://finchat.io/blog/li-lu-the-chinese-warren-buffett). **No audited recent figure.**

**Duan Yongping**
- "Right business, right people, right price." The not-to-do list ("不为清单") comes first. Circle of competence belongs to the *user*, not the AI. Valuation is a rough DCF of future net cash ("毛估估"). Sell rules: (1) you were wrong, so sell immediately regardless of loss; (2) the fundamentals changed; (3) something better appears. A falling price, macro news, technicals or "it's up a lot" are not reasons to sell. A "delisting test": would you buy if you could only be repaid through dividends? He uses short puts to enter positions, under strict conditions — [stock-easy duan-yongping SKILL.md](https://github.com/hhwyt/stock-easy/blob/main/skills/duan-yongping/SKILL.md)
- No leverage: "If you understand investing you don't need to borrow… if you don't, you shouldn't" (skill paraphrase of his Xueqiu posts) — [zwbao/duan-yongping-skill README](https://github.com/zwbao/duan-yongping-skill)
- Returns (secondary sources, unverified): about 100x on NetEase bought around $0.64–0.80 in 2002, and about 18x on Apple from November 2011. Apple was about 41% of a $17B 13F portfolio — [iTiger](https://www.itiger.com/news/1182217896); [Webull/13F report](https://www.webull.com/news/16042838025143297); [Café Invest](https://www.innovestx.co.th/cafeinvest/en/articles/duan-yongping-chinaguru-07092026). He publishes **no fund-level track record**.

**Mohnish Pabrai (Dhandho)**
- The 9 Dhandho principles: existing businesses; simple businesses; distressed businesses in distressed industries; durable moat; few, big, infrequent bets; arbitrage; margin of safety; low risk with high uncertainty; copycat over innovator. "Heads I win, tails I don't lose much." — Pabrai, *The Dhandho Investor* (Wiley 2007), encoded in [vishalmdi mohnish-pabrai SKILL.md](https://github.com/vishalmdi/ai-hedge-fund/blob/main/mohnish-pabrai/SKILL.md)
- vishalmdi's operational version: score each principle 0–2 (18 points max; ≥14 compelling, <10 skip). Target maximum downside below 20% of the investment. Score the upside:downside ratio (>10:1 = +5 "bet the farm", <2:1 = skip). Value with a 10-year FCF DCF, a 10–15x exit multiple and a 15% hurdle rate — [same file](https://github.com/vishalmdi/ai-hedge-fund/blob/main/mohnish-pabrai/SKILL.md)
- Returns: more than 29% annualised from 1999 to June 2007 ([Motley Fool 2007](https://www.fool.com/investing/value/2007/10/04/pabrai-channels-the-oracle.aspx)); 20.4% annualised for PIF I from July 1999 to June 2008; **13.2% annualised net since inception for PIF2 as of the 2019 letter**, vs 7.3% for the Dow ([HFA/Pabrai letters](https://hedgefundalpha.com/investor-letters/mohnish-pabrai-fund/); [l_010120 letter](https://snowballing-co.s3.amazonaws.com/media/l_010120.pdf)). The record decayed sharply after 2008, which matters for any "30%" target.

**Seth Klarman (Baupost)**
- Downside first: value conservatively, require a large margin of safety, look for forced or uneconomic sellers, illiquidity discounts, distressed assets and complexity. Avoid value traps that are impaired with no catalyst — Klarman, *Margin of Safety* (1991); encoded in [questflowai klarman-deep-value](https://github.com/questflowai/investorskills/tree/main/skills/klarman-deep-value) (marginOfSafetyLarge and downsideProtected are required gates)
- Returns: roughly 19–20% annualised since 1982/83, with only one losing year (unaudited, "[citation needed]" on Wikipedia) — [Ivey](https://ivey.uwo.ca/bengrahaminvesting/resources/interviews-notes/seth-a-klarman); [O'Reilly excerpt](https://www.oreilly.com/library/view/profiting-from-hedge/9781118465172/xhtml/Chapter08.html). **About 4% a year since 2014** per investors, with $7B of redemptions since 2021 — [Bloomberg 2025-01-22](https://www.bloomberg.com/news/articles/2025-01-22/baupost-clients-pulled-7-billion-since-2021-after-poor-returns)

**Howard Marks (Oaktree)**
- Second-level thinking, risk defined as the probability of permanent loss, cycle positioning (be aggressive when risk premiums are wide and forced selling appears; defensive when the thesis is consensus) — Marks, *The Most Important Thing* (2011); [Oaktree memos](https://www.oaktreecapital.com/insights). Encoded in [questflowai marks-cycles invest.md](https://github.com/questflowai/investorskills/tree/main/skills/marks-cycles): "Investment risk… is the probability of permanent loss, overpaying, being forced to sell". Scaling rule: "increase exposure as risk premium improves and forced selling appears".
- Returns: Oaktree's 17 unlevered distressed-debt funds averaged about 19% a year after fees over the 22 years to 2011 (Washington Post, via Wikipedia) — [Wikipedia: Oaktree](https://en.wikipedia.com/wiki/Oaktree_Capital). No gross since-1988 figure was found.

**Joel Greenblatt (special situations)**
- Spin-offs, restructurings, merger securities, rights offerings, post-bankruptcy equities, forced selling by index or institutional holders. Downside is set by "risk per trade = downside if the event fails" — *You Can Be a Stock Market Genius* (1997); encoded in [questflowai greenblatt-special-situations](https://github.com/questflowai/investorskills/tree/main/skills/greenblatt-special-situations)
- Returns: Gotham 1985–1994 returned **50% annualised** after expenses but before the GP incentive allocation, or about 30% net of all fees — [Wikipedia: Joel Greenblatt](https://en.wikipedia.org/wiki/Joel_Greenblatt)

**Nick Sleep & Qais Zakaria (Nomad)**
- "Scale economies shared": cost savings are passed to customers, which grows the flywheel. They sell or trim when the company "extracts too much" or culture drifts — Nomad letters ([compilation PDF](https://suredividend.com/wp-content/uploads/2024/11/Nomad-Letters.pdf)); encoded in [questflowai nick-sleep-scale-economies](https://github.com/questflowai/investorskills/tree/main/skills/nick-sleep-scale-economies)
- Returns: **921.1% cumulative before fees** from 2001 to 2013 vs 116.9% for MSCI World; 20.8% annualised before fees and 18.4% after fees — [Nomad 2013 annual letter](https://bishoprockcap.pages.dev/assets/cdn.prod.website-files.com/5b7c186c36ef662dc0a4b05a/677e820b9b0f5161f9184704_2013%20Nomad%20Annual%20Letter.pdf)

**Peter Lynch**
- Six categories: slow growers, stalwarts, fast growers, cyclicals, turnarounds, asset plays. Uses PEG/"P/E = G", a clean balance sheet and a 2-minute story. Sell when the story deteriorates, valuation gets silly or the balance sheet worsens — *One Up on Wall Street* (1989); [questflowai lynch-growth](https://github.com/questflowai/investorskills/tree/main/skills/lynch-growth)
- Returns: Magellan returned **29.2% annualised from 1977 to 1990** vs about 14% for the S&P, and underperformed only twice — [Wikipedia: Peter Lynch](https://en.wikipedia.org/wiki/Peter_Lynch); [Motley Fool 2026](https://www.fool.com/investing/2026/10/02/peter-lynch-annual-return-fidelity-magellan/)

**Walter Schloss**
- Cigar-butt or near-book-value buying, very broad diversification (often 100+ names), low debt, insider ownership. Sell when no longer cheap or when assets are impaired — [questflowai schloss-cigar-butt](https://github.com/questflowai/investorskills/tree/main/skills/schloss-cigar-butt); Schloss's "Factors Needed to Make Money in the Stock Market" (primary list; not fetched)
- Returns: 21.3% gross / 16.1% to LPs from 1956 to 1984; about 15.3–15.7% net from 1956 to 2000 vs about 11.2–11.5% for the S&P — [Wikipedia: Walter Schloss](https://en.wikipedia.org/wiki/Walter_Schloss); [AAII](https://www.aaii.com/journal/article/finding-value-amoung-the-lows-the-walter-j-schloss-approach)

**Rakesh Jhunjhunwala / Indian value investors**
- India structural-growth thesis plus management backing and long holds. Titan was the defining multibagger: bought around 2002–04, with about 80,000% reported over 20 years — [Business Today](https://www.businesstoday.in/markets/top-story/story/80000-return-in-20-years-atul-suri-explains-how-mentor-rakesh-jhunjunwala-spotted-titan-stock-346458-2022-09-06)
- Returns: started with ₹5,000 in 1985 and reached about $5.8B (₹46,000 cr) at his death in 2022. That implies roughly a 65% CAGR over 37 years, though it is personal wealth that includes trading and is not a fund record — [Business Standard](https://www.business-standard.com/article/opinion/rakesh-jhunjhunwala-a-perspective-122082800949_1.html); [Gulf News](https://gulfnews.com/special-reports/rakesh-jhunjhunwala-turned-100-into-58-billion-know-his-money-secrets-1.500016958)
- An India-specific quantitative gate as implemented: Stage-1 screen with Debt/Equity < 0.6 and promoter pledge < 5%. BUY requires clearing every hard gate, a scorecard ≥70%, price ≤ the "phase-1 buy price", a projected capital gain ≥15% a year, dilution ≤2% a year, and profit growing over the decade. Valuation averages five models, including "Dhandho worst/best", a fading DCF, Total Returns and Lynch P/E = G — [Liku1376 docs/MULTIBAGGER.md](https://github.com/Liku1376/indian-stocks-screener/blob/main/docs/MULTIBAGGER.md)

**Chris Mayer (100 Baggers)**
- A study of **365 stocks that rose 100x between 1962 and 2014** (updating Phelps's 1972 study). The recipe is high returns on capital with long reinvestment runways, owner-operators, a modest starting valuation, and a "coffee can" hold of about 10 years (avoid selling) — [The National](https://www.thenationalnews.com/business/money/are-stocks-that-multiply-100-times-in-value-a-myth-1.621322); [Fifth Person](https://fifthperson.com/100-baggers-by-christopher-mayer). Mayer's own fund returns were **not found**.

**Terry Smith (Fundsmith)**
- "Buy good companies, don't overpay, do nothing": high ROCE, cash conversion, low leverage, low turnover — [Fundsmith annual letters](https://www.fundsmith.co.uk/media/4hcfd1pg/2025-fef-annual-letter-web.pdf)
- Returns: **13.8% annualised from November 2010 to December 2025** vs 12.1% for MSCI World (+612.9% vs +467.6% cumulative). 2025 returned +0.8% vs +12.8%, the fifth year of underperformance in a row; 13.1% annualised as of the June 2026 factsheet — [Fundsmith 2025 letter](https://www.fundsmith.co.uk/media/4hcfd1pg/2025-fef-annual-letter-web.pdf); [AJ Bell](https://www.ajbell.co.uk/group/news/fundsmith-underperforms-fifth-calendar-year-row)

### Inferences
- **Common asymmetry elements:**
  - A conservative value floor and a margin of safety of 25–50%, wider for turnarounds.
  - A survivable balance sheet: no or low leverage, and the company survives a −30% revenue shock.
  - An integrity veto on management.
  - Mispricing from an identifiable source: forced selling, neglect, complexity, temporary distress, a cycle trough.
  - Upside left open by holding through compounding rather than taking profits early (Sleep, Smith, Mayer, Duan), or by a catalyst (Greenblatt, Klarman).
- **"30% a year" is rare and decays.** Sustained 29–50% records are short and come from small capital (Lynch 13 years, Greenblatt 10 years, Pabrai 8 years, Li Lu's early years). Long records settle at about 15–21% (Schloss, Klarman, Sleep, Berkshire). Pabrai, Klarman and Smith all show sharp decay in later periods. A framework targeting 30% should treat it as a *hurdle for individual positions* (Pabrai's 15% DCF hurdle, Liku's ≥15% a year projected gain), not as an expected portfolio CAGR.
- **Survivorship bias:** this investor list (and Mayer's 365 stocks) is selected on outcomes.

### Gaps
- No audited recent returns for Himalaya, Duan or Mayer. Baupost and Oaktree figures are reported, not audited. No gross since-1988 Oaktree distressed figure.
- Primary-text claims (Berkshire 1986/1996 letters, Dhandho, *Margin of Safety*, Greenblatt and Lynch books, Li Lu's 2006 Columbia lecture) were cited from canonical sources but not re-fetched and quote-checked this session.

---

## Q2. What are their sell rules and position sizing?

### Takeaway
Sizing: concentrated investors run 3–15 names with a top position of 15–40%, and size by conviction × margin of safety. Pabrai says "few bets, big bets, infrequent". The exception is Schloss, who was broadly diversified. Selling: almost all use four triggers — (1) thesis wrong or fundamentals or moat impaired, (2) management integrity broken (sell immediately), (3) price far above intrinsic value, (4) a clearly better opportunity. They explicitly reject price declines, macro news and "it's up a lot" as sell reasons. Compounder investors (Sleep, Smith, Mayer, Duan) set a very high bar for the valuation trigger.

### Cited Findings
- Duan's three sell reasons (wrong, fundamentals changed, better opportunity). The decision ignores cost basis. Price falls, sentiment, macro and technicals are not sell reasons — [stock-easy duan-yongping SKILL.md](https://github.com/hhwyt/stock-easy/blob/main/skills/duan-yongping/SKILL.md); repeated in [ai-berkshire thesis-tracker.md](https://github.com/xbtlin/ai-berkshire/blob/main/skills/thesis-tracker.md)
- The Buffett-derived four-criterion sell checklist: price severely above IV; moat destroyed (temporary vs permanent impairment); management integrity (sell immediately); significantly better opportunity. Plus "reasons NOT to sell", such as the sunk-cost "I've already lost X%" — [mikezhang09 references/sell-discipline-and-traps.md](https://github.com/mikezhang09-code/value-investment-skills/blob/main/references/sell-discipline-and-traps.md); same four items in [agi-now SKILL.md](https://github.com/agi-now/buffett-skills/blob/main/skills/buffett/SKILL.md)
- Conviction-based sizing table: high conviction (wide moat + >35% MoS) 8–15%; moderate (narrow moat + 25–35% MoS) 5–8%; starter 2–5%; monitoring 1–2%. No position above 15% at cost; trim above 20% at market; minimum meaningful position 3%; single sector ≤30% — [mikezhang09 references/portfolio-construction.md](https://github.com/mikezhang09-code/value-investment-skills/blob/main/references/portfolio-construction.md)
- ai-berkshire portfolio heuristics: top holding <40%, top 3 at 50–80%, cash 10–30%. "Li Lu standard: 3–5 core holdings, top 3 at 80%+." Sell the lowest-ranked holding if its expected return is below cash (~4%). Stress scenarios include China-US conflict (a 50% China ADR discount). Thesis health score = 10 − 3×broken − 2×damaged − 1×weakened assumptions − 5×red lines triggered; a score of 1–2 means "strongly suggest selling". "Write sell conditions before buying." — [ai-berkshire portfolio-review.md](https://github.com/xbtlin/ai-berkshire/blob/main/skills/portfolio-review.md), [thesis-tracker.md](https://github.com/xbtlin/ai-berkshire/blob/main/skills/thesis-tracker.md)
- Questflow sizing schemas: Buffett maxPosition 25%, 10–15 core positions, MoS 30% preferred, "sell when thesis breaks or valuation becomes extreme". Greenblatt "riskPerTrade: defined by downside if event fails", exit "when event economics worsen or value gap closes". Marks "reduce when risk premium compresses or thesis becomes consensus". Sleep "sell when customer value, culture, or runway breaks". Many others (Duan, Schloss) contain only placeholder text: "maxPosition: model- and risk-adjusted" — [questflowai skills/*/invest.md](https://github.com/questflowai/investorskills/tree/main/skills)
- Pabrai sizing as encoded: a ≥10:1 asymmetry scores "+5 (bet the farm)"; "Few bets, big bets, infrequent bets… one of 5–10 best opportunities" — [vishalmdi mohnish-pabrai](https://github.com/vishalmdi/ai-hedge-fund/blob/main/mohnish-pabrai/SKILL.md)
- Hard risk caps (vishalmdi risk-manager): 3+ consecutive negative-FCF years caps the position at 5%; active SEBI enforcement means 0%; promoter pledge >50% caps at 2%; a liquidity flag if the position exceeds 5% of ADV; a volatility-tiered maximum position. Final size = min(PM allocation, risk cap) — [vishalmdi risk-manager SKILL.md](https://github.com/vishalmdi/ai-hedge-fund/blob/main/risk-manager/SKILL.md), [README](https://github.com/vishalmdi/ai-hedge-fund)
- virattt code-level risk limits, which "the analysts cannot override": per-name cap, net cap, sector cap, beta cap, volatility cap, drawdown halving, gross cap, drawdown stop-out, volume cap — [virattt hedge_fund/risk/limits.py](https://github.com/virattt/ai-hedge-fund/blob/main/hedge_fund/risk/limits.py)

### Inferences
- For an asymmetric process, the most transferable sizing rule combines a Pabrai-style upside:downside ratio with the mikezhang conviction × MoS table, then caps it with hard risk vetoes (vishalmdi or virattt). That gives small positions where uncertainty is high and large ones only where both moat and MoS are high.
- The only sell rules expressed as computable triggers are ai-berkshire's thesis-health formula and the mikezhang/agi-now four-item checklist. Everywhere else, sell rules are prose.

### Gaps
- None of the repos has a tested Kelly or fractional-Kelly sizing implementation. None tested whether its sell rules beat buy-and-hold.

---

## Q3. Repo-by-repo review, and which is the best base for a disciplined, verifiable process?

### Takeaway
Nothing in these 13 repos backtests the *value-investor checklists* themselves. The only real backtest engine (virattt) runs short-horizon LLM persona signals over a limited history. Three repos stand out. **mikezhang09-code/value-investment-skills** is the best single base for a *verifiable* process: provenance-checked inputs, a validator script with tests, deterministic DCF and residual-income scripts, explicit MoS, sizing and sell rules. **virattt/ai-hedge-fund** is the best base for *testing* (point-in-time fundamentals, a backtester, hard risk limits, a paper-trading ledger). **xbtlin/ai-berkshire** is the richest process library (thesis tracker, quality screen, Decimal-based rigor tools, report evals). Its claimed track record is self-reported.

### Cited Findings (per repo; all read from shallow clones on 2026-12-11; last-commit dates from git log)

**1. xbtlin/ai-berkshire** (last commit 2026-12-07; very active; about 4,300 files, mostly generated reports)
- What it does: 22 Claude Code/Codex skills combining four "masters" (Buffett, Munger, Duan, Li Lu). `/investment-team` runs 4 parallel agents. It also has a `/quality-screen`, a six-gate `/investment-checklist`, `/thesis-tracker`, `/portfolio-review`, `/bottleneck-hunter` and `/era-alpha` — [README](https://github.com/xbtlin/ai-berkshire)
- Scoring logic:
  - Six gates: circle of competence (hard veto if you cannot explain how the company makes money); good business (5-year average ROE >15% good, >20% excellent; gross margin >40% suggests pricing power); moat; management (★1 integrity issue = hard veto); margin of safety (★5 = below 50% of IV, ★4 = 70%); and emotional discipline ("could you accept a 5-year trading halt?").
  - An 8-item quick-veto list and a "mirror test" written thesis.
  - Quality screen with 7 hard exclusions: 10-year ROE <8%; 5-year cumulative FCF <0; EBIT/interest <2x; gross margin <15%; OCF/NI <0.7; net margin <5%; share count up >20% in 5 years. Two exemption rules apply.
  - An information-richness grade (A/B/C) that keeps thin data from being read as certainty — [skills/investment-checklist.md](https://github.com/xbtlin/ai-berkshire/blob/main/skills/investment-checklist.md), [skills/quality-screen.md](https://github.com/xbtlin/ai-berkshire/blob/main/skills/quality-screen.md)
- Data sources: web search plus `tools/` scrapers (A-shares, Taiwan, Xueqiu, Morningstar fair value). `financial_rigor.py` uses `decimal.Decimal` for cross-checked market cap and currency units, with "at least 2 independent sources" — [README](https://github.com/xbtlin/ai-berkshire); [tools/](https://github.com/xbtlin/ai-berkshire/tree/main/tools)
- Evidence: an evals system (v3.1) with 26 rubrics. P0 fatal-error gates include fabricated or stale evidence and numeric contradictions; the judge must quote evidence verbatim. These grade **report quality**, not investment returns — [evals/README.md](https://github.com/xbtlin/ai-berkshire/blob/main/evals/README.md). The only backtest is `tools/momentum_backtest.py`: "momentum discovery + value validation" on NVDA/AMD/MU from 2022 to 2025, three hindsight-selected winners, so it is not a valid test — [tools/momentum_backtest.py](https://github.com/xbtlin/ai-berkshire/blob/main/tools/momentum_backtest.py)
- Claimed live results: +69.29% (2024) and +66.38% (2025), shown as screenshots from a Futu brokerage account. These are **self-reported, unaudited, two years, concentrated in China/HK internet**, and not demonstrated to come from following the skills — [README "Real Track Record"](https://github.com/xbtlin/ai-berkshire)
- Strengths: the most complete lifecycle (screen → research → thesis tracking → portfolio review), explicit vetoes, a calculation-rigor tool and report evals.
- Weaknesses: Chinese-first; the LLM still gathers most numbers from the web; the four-master scores (e.g. 3.7/5) are LLM judgments; no systematic sizing algorithm beyond heuristics; no point-in-time backtest.
- Reuse: the quality-screen hard filters, the thesis-health formula and pre-written sell conditions, `financial_rigor.py`, the P0 hallucination rubric.

**2. mikezhang09-code/value-investment-skills** (last commit 2026-12-11; 37 files)
- What it does: a single deep-research skill covering US, HK, China A-shares, Singapore and India. Routes by scope (deep dive, quick thesis, refresh, earnings reaction, comparison). Includes an 8-question Quick-Kill (integrity is an automatic veto) — [README](https://github.com/mikezhang09-code/value-investment-skills)
- Scoring and valuation logic:
  - Every number that moves the verdict is recorded in an inputs JSON with document, page and printed line, then checked by `scripts/validate_inputs.py` (11 checks: provenance quote match, units, share count, live price, net cash, statement articulation, owner-earnings tie, FX…). The result is VERIFIED, QUALIFIED (conviction ≤6/10, MoS +10 points) or UNRESOLVED (no verdict).
  - An earnings quality gate covering 8 distortion classes.
  - A moat scorecard out of 30, with trend.
  - One owner-earnings definition (no stock-comp add-back).
  - Growth is charged for the capital it needs.
  - Fair value is the lower of the base and probability-weighted DCF; residual income for financials.
  - Required MoS is 25% for going concerns and 40%+ for turnarounds/distressed.
  - "Too good to be true" plausibility checks — [README](https://github.com/mikezhang09-code/value-investment-skills), [SKILL.md](https://github.com/mikezhang09-code/value-investment-skills/blob/main/SKILL.md)
- Scripts and tests: `scenario_dcf.py` and `residual_income.py`, with unit tests for each and for `validate_inputs.py`.
- Sizing and sell rules: covered under Q2 (conviction × MoS table, four sell criteria, five value-trap types, e.g. cash conversion <70%).
- Data sources: SEC company facts first, then annual-report multi-year summaries (per README).
- Weaknesses: no backtest; single-analyst (no portfolio-level automation); quality relies on the LLM following a very long SKILL.md.
- Reuse: **the provenance data gate plus the validator is the single most valuable anti-hallucination component in the set**. Also the deterministic DCF/RI scripts, the sizing table and the sell checklist.

**3. agi-now/buffett-skills** (last commit 2026-04-13; 13 files)
- What it does: one Buffett skill with progressive disclosure across 8 reference files (thinking frameworks, philosophy, moat, management, metrics, valuation, risk, industry playbooks). Three paths: an 8-question quick screen, a deep analysis, or a topic question — [README](https://github.com/agi-now/buffett-skills)
- Logic: the 8-question screen (including pricing power "raise prices 5–10%?" and debt safety "survive revenue −30%?"). Targets: 10-year average ROIC >15%, cash conversion >90%. MoS tiered 20–50% by certainty. Four-item sell checklist — [SKILL.md](https://github.com/agi-now/buffett-skills/blob/main/skills/buffett/SKILL.md)
- Weaknesses: prompt-only; no data tooling, no scripts, no tests, no backtest. The LLM supplies the numbers.
- Reuse: the clean checklist and the MoS-by-certainty table as reference content.

**4. questflowai/investorskills** (last commit 2026-08-21; about 70 investor skills)
- What it does: portable "judgment systems". Each skill has a SKILL.md and an `invest.md` with a YAML schema covering filters, sizing (maxPosition, scalingRule, riskPerTrade, positionCutRule), invalidation rules and required report sections. It covers Buffett, Klarman, Greenblatt, Marks, Sleep, Lynch, Schloss, Li Lu, Duan, Hohn, Graham net-net, Templeton, plus traders and crypto. Pabrai, Mayer and Terry Smith are **absent**. The README says the execution-grade "exclusive" skills are closed-source and paid (Questflow) — [README](https://github.com/questflowai/investorskills); [skills/](https://github.com/questflowai/investorskills/tree/main/skills)
- Strengths: the most standardised **schema** for invalidation, sizing and exits across many investors. Covers the special-situation and cycle investors (Klarman, Greenblatt, Marks) that other repos lack.
- Weaknesses: many fields are vague or boilerplate (e.g. Duan and Schloss "maxPosition: model- and risk-adjusted"); no data layer, no numbers, no backtest; a marketing funnel toward a paid product.
- Reuse: the `invest.md` schema as a template for machine-readable thesis, invalidation and exit fields; the Klarman, Greenblatt and Marks filter definitions.

**5. vishalmdi/ai-hedge-fund** (last commit 2026-05-25; 31 files)
- What it does: 13 investor skills (Buffett, Graham, Munger, Lynch, Fisher, Ackman, Pabrai, Damodaran, Wood, Druckenmiller, Burry, Taleb, Jhunjhunwala) plus 5 system agents. Synthesis is a confidence-weighted vote: Σ(signal × confidence)/Σ(confidence). Final position = min(PM allocation, Risk Manager cap) — [README](https://github.com/vishalmdi/ai-hedge-fund)
- Logic: the Pabrai Dhandho 0–18 score and the upside:downside ratio table (Q1); hard risk caps (Q2).
- Data sources: free web only (WebSearch/WebFetch from screener.in, stockanalysis.com, Groww, Tickertape, NSE/BSE, SEC EDGAR). Prices must carry an "as of" date, and data more than one trading day old is rejected — [references/data-sources.md](https://github.com/vishalmdi/ai-hedge-fund/blob/main/references/data-sources.md)
- Weaknesses: all numbers come from LLM web scraping (high hallucination and parsing risk); a `validate.py` exists but only checks skill structure; no backtest; averaging 13 personas' votes mixes incompatible horizons (Cathie Wood with Graham).
- Reuse: the Pabrai asymmetry scoring and the India-specific risk vetoes (pledge, SEBI orders, negative FCF).

**6. virattt/ai-hedge-fund** (last commit 2026-12-08; rewritten into the `aihf` package)
- What it does: an educational system with paper trading (hash-chained ledger, kill switch, approval step) and **backtesting** against a benchmark. Strategies are YAML mandates blending signal models. For example, `deep-value` = Graham (weight 2) + Buffett + Munger, long-only, conviction-weighted — [README](https://github.com/virattt/ai-hedge-fund); [strategies/deep-value.yaml](https://github.com/virattt/ai-hedge-fund/blob/main/hedge_fund/strategies/deep-value.yaml)
- Logic: each persona (e.g. `signals/buffett.py`) is **only a system prompt** with a 6-point checklist that returns bullish/bearish/neutral plus 0–100 confidence. Data comes from a "point-in-time FundamentalsSnapshot". The prompt orders: "Treat the most recent filing date shown as the present day… Do not invent numbers." Horizon is 252 days. Filing-date handling keeps future data out of features (`features/breakpoints.py`). Risk limits are listed under Q2 — [signals/buffett.py](https://github.com/virattt/ai-hedge-fund/blob/main/hedge_fund/signals/buffett.py)
- Data sources: Financial Datasets API (paid key, or x402 pay-per-call limited to the last 365 days of data), plus LLM keys (Anthropic, OpenAI, DeepSeek…).
- Weaknesses:
  - The LLM may still "remember" what happened to a well-known ticker (training-data leakage), so backtests of LLM personas are suspect.
  - The x402 route allows only 365 days of history.
  - The persona checklists are shallow: no owner earnings, no MoS math.
  - No published backtest results showing the value strategies work.
- Reuse: **the backtest and paper-trading harness, point-in-time snapshot design, and hard risk-limit module**. It is the best chassis for testing a deterministic value screen, ideally with deterministic rule-based scoring instead of LLM persona votes.

**7. LogeshR15/screener-mcp** (last commit 2026-11-25; on PyPI; has CI)
- What it does: an MCP server giving Claude live Screener.in, NSE and MCX data: financials, screening queries, annual-report and earnings-call RAG (the optional `[ai]` extra), announcements, insider and bulk deals, shareholders, technicals, a portfolio tracker and notes. `get_red_flags` runs "rule-based checks over the full history" — [README](https://github.com/LogeshR15/screener-mcp); [tools/analysis_tools.py](https://github.com/LogeshR15/screener-mcp/blob/main/src/screener_mcp/tools/analysis_tools.py)
- Strengths: real data in place of LLM recall for India; tests, including data-quality tests; parses HTML fixtures.
- Weaknesses: a data layer, not a framework; depends on scraping Screener.in (terms-of-use and breakage risk); no valuation or sizing.
- Reuse: as the **India data connector** feeding a deterministic scoring engine.

**8. Liku1376/indian-stocks-screener** (last commit 2026-10-16; standard-library Python with pytest)
- What it does: a CLI and Claude skill implementing a staged "Value Investing Process — Indian Equities":
  - Stage 1: Screener query (D/E <0.6, pledge <5%…).
  - Stage 2: 2-minute test.
  - Stage 3: quantitative debt and cash gates.
  - Stage 4: forensic signals (receivables outgrowing sales, CFO/PAT, abnormal tax).
  - Stage 5: matrices (moat judged from the numbers, e.g. median ROCE ≥20%).
  - Stage 6: five valuation models averaged (including Dhandho worst/best).
  - Verdicts are BUY/WATCH/REJECT (rules in Q1). The HTML report lists the manual stages still to do (circle of competence, management, fragility, pledge) — [docs/MULTIBAGGER.md](https://github.com/Liku1376/indian-stocks-screener/blob/main/docs/MULTIBAGGER.md)
- Strengths: **deterministic and testable**; hard gates; a manual-check list; it warns that the process is backward-looking.
- Weaknesses: India-only; scrapes Screener.in (needs a login); no backtest; averaging valuation models hides dispersion.
- Reuse: the forensic-signal rules and the gate → score → price verdict structure.

**9. kenter1643/skills** (last commit 2026-11-28; mixed personal collection)
- What it does: persona "perspective" skills (Buffett, Li Lu, Duan, Livermore, Chan theory, Xu Xiang, etc.) generated by a "主理人" (persona distiller) with "investor V2 evidence grades" (A/B), plus unrelated skills (Java, papers, social media, A-share limit-up prediction). The Li Lu skill cites Himalaya lectures and his book, and cautions that 13F filings ≠ the full portfolio — [README](https://github.com/kenter1643/skills); [li-lu-perspective](https://github.com/kenter1643/skills/tree/main/li-lu-perspective)
- Weaknesses: persona emulation; no data, scoring scripts or backtest; a mixed-quality repo.
- Reuse: the Li Lu distillation with evidence labels, as reference text.

**10. hhwyt/stock-easy** (last commit 2026-12-01; 11 files)
- What it does: Duan, Li Lu and Munger skills, a 4-framework `stock-evaluation`, and **"three-lens valuation"**. The script computes owner yield three ways: cash (TTM OCF − capex − SBC), earnings (TTM NI excluding one-offs), and normal-year (normal revenue × normal margin × cash conversion). Each gives yield, payback years, per-share value and implied perpetual growth, compared with opportunity cost (default 5%, about the US 10-year). "Only cheap if all three lenses clearly beat opportunity cost." Example: NVDA at 2026-11-20 — price/value 0.65–1.34 across lenses — [README](https://github.com/hhwyt/stock-easy); [scripts/three_lens.py](https://github.com/hhwyt/stock-easy/blob/main/skills/stock-valuation/scripts/three_lens.py)
- Data sources: **SEC XBRL companyfacts** (free) plus price from a local IB Gateway or a manual `--price` — [scripts/fetch_inputs.py](https://github.com/hhwyt/stock-easy/blob/main/skills/stock-valuation/scripts/fetch_inputs.py)
- Strengths: deterministic standard-library Python; primary-source data; makes LLM math unnecessary; reports implied growth (reverse DCF). The Duan skill says circle of competence "is the user's, not Claude's".
- Weaknesses: US-only data; no tests visible; no backtest; no sizing.
- Reuse: **the three-lens owner-yield calculation is a strong, simple, verifiable price-vs-value test**.

**11. zwbao/duan-yongping-skill** (last commit 2026-04-06)
- What it does: a Duan persona distilled from about 2,212 Xueqiu Q&As, 6 interviews and 600 blog posts (about 500k characters). Covers the not-to-do list, circle of competence and the "10-year look-back". Has an "honest boundaries" section — [README](https://github.com/zwbao/duan-yongping-skill)
- Weaknesses: role-play voice; no numbers, scoring or backtest.
- Reuse: the research files as a source corpus for Duan's rules.

**12. alchaincyf/munger-skill** (last commit 2026-12-08)
- What it does: a Munger "cognitive OS" with 8 moves, 6 mental models, 17 case cards, a 25-biases reference, and a **validation folder** (holdout questions, graded raw outputs from 2026-11-09). Marked unofficial; examples are AI-generated — [README](https://github.com/alchaincyf/munger-skill); [references/research/validation-20261109](https://github.com/alchaincyf/munger-skill/tree/main/references/research/validation-20261109)
- Strengths: an inversion and bias checklist; it attempts fidelity validation.
- Weaknesses: tests fidelity to Munger's voice, not investment results; no data.
- Reuse: `25-biases.md` as a pre-mortem and bias checklist step.

**13. anthropics/financial-services** (last commit 2026-11-30)
- What it does: Anthropic's reference agents and plugins for IB, equity research, PE and fund ops. Equity-research skills: catalyst-calendar, earnings-analysis/preview, idea-generation, initiating-coverage, model-update, sector-overview, **thesis-tracker**. Financial-analysis skills: 3-statement model, DCF, comps, LBO, audit-xls. Partner data connectors (LSEG, S&P Global). Explicitly "not investment advice… staged for human sign-off" — [README](https://github.com/anthropics/financial-services)
- Strengths: production-grade modelling workflows (Excel-native DCF/3-statement with audit checks); institutional data connectors; catalyst calendar.
- Weaknesses: not a value-investing philosophy; no MoS, sizing or sell logic; premium data needs licences.
- Reuse: DCF, 3-statement and audit-xls for model rigour; catalyst-calendar (useful for Greenblatt/Klarman-style catalysts); thesis-tracker.

**Backtest evidence across all 13:** **none of the repos provides a valid out-of-sample backtest of a value or asymmetric checklist.**
- virattt has a backtest engine but publishes no results here, and LLM persona signals risk training-data leakage.
- ai-berkshire's only backtest uses 3 hindsight-picked AI chip winners.
- ai-berkshire's +69%/+66% is self-reported live P&L over two years.
- All other repos are prompt-only or single-period calculators.

### Inferences
- **Best base for a disciplined, verifiable process:** use **mikezhang09-code/value-investment-skills** as the analysis core (provenance-validated inputs, deterministic valuation scripts with tests, explicit MoS, sizing and sell rules). Bolt on:
  - **hhwyt three-lens owner yield** as a quick, deterministic price-vs-value gate from SEC XBRL;
  - **ai-berkshire quality-screen hard filters plus thesis-health/red-line tracker** for monitoring and sell discipline;
  - **vishalmdi Pabrai upside:downside scoring and hard risk vetoes**, with questflow `invest.md`-style machine-readable invalidation fields, for sizing;
  - **virattt's point-in-time backtest, paper ledger and risk-limits module** as the testing chassis, with deterministic rules rather than LLM persona votes so tests are not contaminated;
  - **screener-mcp / Liku1376** as the India data and forensic layer;
  - **anthropics/financial-services** DCF/audit and catalyst-calendar skills for model rigour and catalysts.
- **Main failure modes across the repos:**
  - The LLM fetches or recalls numbers (vishalmdi, agi-now, questflow, persona repos).
  - Persona role-play is mistaken for analysis.
  - Vote-averaging across incompatible styles.
  - No position sizing, or vague sizing (questflow placeholders).
  - Sell rules exist only as prose.
  - No backtests, or contaminated ones.
  - Self-reported performance used as marketing (ai-berkshire, questflow's paid tier).

### Gaps
- Star and fork counts and adoption metrics could not be retrieved (`gh api` blocked). Popularity is unassessed.
- I did not execute any repo's code or tests. Quality claims (e.g. mikezhang's 11 validator checks, Liku's gates) are taken from docs and file inspection, not runs.
- I did not read every skill file in the large repos (ai-berkshire has 22 skills and 2,300+ reports; questflow about 70 skills). The review focused on the checklist, valuation, sizing and sell files.
- ai-berkshire's README includes a memorial note for Warren Buffett (2026-12-02 to 12-08). This is repo content and was not independently verified in this research.
