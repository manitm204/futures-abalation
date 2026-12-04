# Fibonacci exits, extensions and pattern-based strategies (stops, targets, management, harmonics, Elliott, AB=CD)

Scope note: almost all sources here are practitioner, broker-education or TradingView material. Only two items are backtests with numbers (an independent ES/NQ/GC 15m harmonic backtest, and a HKUST student project, reported here from search snippets only because the PDF returned 403). Treat every rule below as a "common convention to toggle", not as a validated edge.

## 1. Stop-loss placements used with Fibonacci entries

### Takeaway
The conventions people actually use are: (a) just beyond the next deeper fib level (enter in the 0.618-0.65 zone, stop below 0.786), (b) beyond the swing origin (100% / point X), (c) a fixed ATR multiple from entry (1.5x ATR(14) is a published default), and (d) for harmonics, beyond D/PRZ, at X, at 1.13 XA, or 1x ATR beyond the PRZ. Buffer sizes are almost never stated precisely; the one coded source uses 1x ATR(14).

### Cited Findings
- Retracement playbook: enter in the 0.618-0.65 "golden pocket", stop slightly below the 0.786 level; 0.786 is described as the depth where trend-failure risk rises. — [TradingView: Mastering Fibonacci Retracements & Extensions](https://in.tradingview.com/chart/BTCUSDT.P/Y1kUDT6X-Mastering-Fibonacci-Retracements-Extensions-on-TradingView); [TradingView: Fibonacci Retracement, the hidden key to better entries](https://in.tradingview.com/chart/XAUUSD/xpG3n8EJ-Fibonacci-Retracement-The-Hidden-Key-to-Better-Entries)
- Coded ATR-stop example (FMZ, published Pine-like strategy): fib levels from the highest high and lowest low of the last 100 bars. Long when close is between the 38.2% and 78.6% levels; short when close is between 23.6% and 61.8%. Stop = signal-bar close -/+ 1.5 x ATR(14). Take profit fixed at 4% (input range 0.1-20%). At least 10 bars between trades. No trailing or breakeven. — [dev.to / FMZQuant: Multi-level Fibonacci retracement with ATR adaptive stop](https://dev.to/fmzquant/multi-level-fibonacci-retracement-strategy-with-atr-adaptive-stop-loss-4k6j)
- Harmonic stops, coded defaults in the "Harmonic Patterns - First PRZ Touch" script (it cites Carney's published values): Gartley stop at X; Bat stop at 1.13 XA (called Carney's "make-or-break" level); all others 1 x ATR(14) beyond the PRZ. Alternatives offered: any XA level, an ATR multiple beyond the PRZ, or a multiple of CD. Same-bar conflict is resolved as stop-first. — [TradingView script 0F1xuxVc](https://www.tradingview.com/script/0F1xuxVc/)
- Independent ES/NQ/GC harmonic backtest: stop "just beyond D", sent as a bracket with the target. — [Anup Shinde: Harmonic patterns backtested](https://anupshindedotcom.pages.dev/harmonic-patterns-backtested/)
- StockCharts ChartSchool: stop beyond the last significant pivot; for 4- and 5-point patterns, below D for bullish and above D for bearish. Example (AAPL bullish Crab, Feb 7 2014): entry above 73.71, stop below 70.50. — [StockCharts ChartSchool: Harmonic Patterns](https://chartschool.stockcharts.com/table-of-contents/trading-strategies-and-models/trading-strategies/harmonic-patterns)
- Sources conflict on harmonic stops. Some put the stop slightly beyond the PRZ, others just beyond X. One notes that a stop above X "will significantly raise the stop-loss size". A crab guide uses the most recent swing low instead. — search-result summaries of [IG](https://www.ig.com/uk/trading-strategies/top-7-harmonic-patterns-every-trader-should-know-210608), [AvaTrade](https://www.avatrade.com/education/technical-analysis-indicators-strategies/harmonic-patterns), [AskTraders Crab](https://www.asktraders.com/learn-to-trade/technical-analysis/crab-patterns/)
- Carney says the Bat "requires a smaller stop loss" than most patterns but gives no exact placement on the public page. — [HarmonicTrader: Bat](https://harmonictrader.com/harmonic-patterns/bat-pattern/)

### Inferences
- Toggle set to code: `stop ∈ {next_fib_beyond_entry (0.786 for 0.618 entry; 1.0 for 0.786 entry), swing_origin(1.0/X), 1.13XA, D/PRZ_edge, entry ± k·ATR14 (k∈{1,1.5,2}), trigger_bar_extreme, fixed_ticks}`, each with `buffer ∈ {0, 1-2 ticks, 0.1/0.25/0.5·ATR}`. The buffer grid is my proposal; no source gave tick buffers.
- "Beyond next fib" and "beyond swing origin" stops change size with swing size. ATR and fixed-tick stops do not. Testing both families separates the effect of the level from the effect of the stop width.

### Gaps
- No source gave explicit tick buffers for ES/NQ etc. Stops "below the trigger candle" and structure stops were mentioned only generically; I found no coded spec.

## 2. Take-profit schemes, partials, trailing, breakeven, time stops

### Takeaway
The standard ladder is: swing extreme (0%) or 1.272, then 1.618, then 2.0 or 2.618 as runner targets, with partial scale-outs at each. For harmonics, targets are 0.382 and 0.618 retracements of the AD leg (alternatives: C then B, or XA-based zones). Fixed R multiples, breakeven moves and trailing stops are recommended generically but rarely specified precisely; time exits appear in coded backtests (bar-window close).

### Cited Findings
- 1.272 is called the "conservative / high-probability" extension target and 1.618 the main target. The typical scale-out is a partial at 1.272, the core held to 1.618, and a runner trailed toward 2.618 if momentum holds. — [TradingView: Mastering Fibonacci Retracements & Extensions](https://in.tradingview.com/chart/BTCUSDT.P/Y1kUDT6X-Mastering-Fibonacci-Retracements-Extensions-on-TradingView); [Audacity Capital: Fibonacci extensions profit targets](https://audacity.capital/es/trading-guides/fibonacci-extensions/); [Investing.com Academy: Fibonacci extensions](https://www.investing.com/academy/analysis/fibonacci-extensions-in-stock-analysis)
- Harmonic targets T1 = 0.382 and T2 = 0.618 retracement of AD (or of CD). They count from the bar after D, and target lines expire after 50 bars max. — [TradingView script 0F1xuxVc](https://www.tradingview.com/script/0F1xuxVc/); the same 0.382/0.618 AD targets appear in [AskTraders Crab](https://www.asktraders.com/learn-to-trade/technical-analysis/crab-patterns/)
- StockCharts Gartley target zones measured from D on the XA leg: Zone 1 = D + 0.62 to 0.786 × XA; Zone 2 = D + 1.27 to 1.62 × XA. Extension ratios listed: 1, 1.27, 1.62, 2, 2.27, 2.62. AAPL Crab example: TZ1 77.7-79.7 and TZ2 85.3-89.4 from an entry at 73.71. — [StockCharts ChartSchool](https://chartschool.stockcharts.com/table-of-contents/trading-strategies-and-models/trading-strategies/harmonic-patterns)
- Other harmonic target variants: first target point C, then point B. — [IG / AvaTrade search summaries](https://www.avatrade.com/education/technical-analysis-indicators-strategies/harmonic-patterns)
- Independent backtest: single target at the 0.618 retracement of the XA leg, bracketed with the stop just beyond D. A time exit closes at market if neither is hit within a fixed window (window length not disclosed). — [Anup Shinde](https://anupshindedotcom.pages.dev/harmonic-patterns-backtested/)
- AB=CD: target C or A, or 0.382/0.618 of AD. — [TradingView: How to trade the AB=CD pattern](https://www.tradingview.com/chart/GBPUSD/huShnYpe-How-to-Trade-the-AB-CD-Pattern) (search summary)
- Coded fixed-% TP example (4%) with no trailing or breakeven. — [FMZQuant](https://dev.to/fmzquant/multi-level-fibonacci-retracement-strategy-with-atr-adaptive-stop-loss-4k6j)

### Inferences
- Toggle set to code:
  - `tp ∈ {swing_extreme(0%), ext_1.272, ext_1.618, ext_2.0, ext_2.618, R∈{1,1.5,2,3}, AD_0.382, AD_0.618, XA_0.618_from_D}`.
  - `partials ∈ {none, 50% at T1 rest at T2, thirds at 1.272/1.618/2.618}`.
  - `be_after ∈ {none, T1 hit, +1R}`.
  - `trail ∈ {none, prior fib level, k·ATR chandelier, EMA21/EMA34}`.
  - `time_stop ∈ {N bars (e.g. 20/50), session flat 16:10 ET}`.
- "Extension" convention must be fixed in code. On a retracement grid, -0.27 and -0.618 are the same prices as 1.272 and 1.618 of the swing measured from its origin. A 3-point "expansion" (A-B projected from C) gives different prices. Don't mix the two.

### Gaps
- I found no source with tested numbers comparing partial vs. all-in exits, breakeven rules or trailing variants for fib entries.

## 3. Extension/projection-based strategies (breakout to 1.272/1.618, exhaustion fades, ABC / AB=CD, 3-point expansion)

### Takeaway
AB=CD is the most codeable measured-move pattern. C retraces 0.618-0.786 of AB, D completes at a 1.272-1.618 projection of BC (or CD = AB), and the trade fades at D with a stop beyond D. "Trend continuation to 1.272/1.618" exists mostly as a target scheme, not a standalone entry signal. Fading at 1.618/2.618 exhaustion appears in practice as the Crab / Deep Crab (D at 1.618 XA) and as Bat/Crab BC projections of 2.618-3.618.

### Cited Findings
- AB=CD rules vary by educator: C retraces at least 0.618 and at most 0.786 of AB; D reaches at least the 1.272 and at most the 1.618 extension of BC; or CD = AB (1:1). Stop below D; target C or A. — [TradingView AB=CD guide](https://www.tradingview.com/chart/GBPUSD/huShnYpe-How-to-Trade-the-AB-CD-Pattern) and [Harmonic AB=CD guide](https://in.tradingview.com/chart/XAUUSD/CUa0UQ4c-Harmonic-AB-CD-Pattern-Guide-for-TradingView) (search summaries; sources disagree on exact bounds)
- Coded AB=CD (in a Carney-ratio script): C 0.382-0.886, BC projection 1.13-2.618, CD equal to AB. Price must reach D at least 30 bars after A (default range 30-300 bars). — [TradingView script 0F1xuxVc](https://www.tradingview.com/script/0F1xuxVc/)
- Carney's Bat requires an AB=CD that is "usually extended", ideally 1.27; an equivalent AB=CD is the minimum. — [HarmonicTrader: Bat](https://harmonictrader.com/harmonic-patterns/bat-pattern/)
- Exhaustion-fade levels: Crab / Deep Crab D = 1.618 XA, with BC projection 2.618-3.618 (Crab) or 2.0-3.618 (Deep Crab). — [TradingView script 0F1xuxVc](https://www.tradingview.com/script/0F1xuxVc/)

### Inferences
- Projection-breakout entries (buy a close above the 1.0 swing high, target 1.272/1.618) are better treated as an exit module for another entry signal. I found no source giving a standalone mechanical spec or results.

### Gaps
- I found no backtests of "fade at 1.618/2.618 extension" outside the harmonic Crab tests (which were negative on ES; see section 4).

## 4. Harmonic patterns: ratios, PRZ, stop/target rules, evidence

### Takeaway
The exact ratio tables are well documented (Carney). Coding them needs tolerances (±0.02 is a published default), a swing detector, and a PRZ-confluence rule. Published evidence is weak. An independent ES/NQ/GC 15m test (2020-24) found small samples (7-38 trades) and mixed results: only ES Butterfly looked interesting (PF 1.37), Crab lost, and GC Butterfly lost. A shuffle test shows harmonic shapes appear in randomized data at similar counts.

### Cited Findings
- Carney ratio table (as coded in the "First PRZ Touch" script):

| Pattern | B (of XA) | C (of AB) | BC projection | D | Other |
|---|---|---|---|---|---|
| Gartley | 0.618 | 0.382-0.886 | 1.13-1.618 | 0.786 XA | AB=CD 1.0-1.27 |
| Bat | 0.382-0.50 | 0.382-0.886 | 1.618-2.618 | 0.886 XA | |
| Alt Bat | ≤0.382 | 0.382-0.886 | 2.0-3.618 | 1.13 XA | |
| Butterfly | 0.786 | 0.382-0.886 | 1.618-2.24 | 1.27 XA | |
| Crab | 0.382-0.618 | 0.382-0.886 | 2.618-3.618 | 1.618 XA | |
| Deep Crab | 0.886 (never past X) | 0.382-0.886 | 2.0-3.618 | 1.618 XA | |

  All patterns require CD ≥ AB. Shark, Cypher and 5-0 are excluded from the script because they are "measured differently". — [TradingView script 0F1xuxVc](https://www.tradingview.com/script/0F1xuxVc/)
- Carney's own pages: Gartley B "must be at a 0.618 of the XA leg"; D at 0.786 XA, may slightly exceed but not pass X; BC 1.27 or 1.618. Bat B "must be less than a 0.618, preferably a 0.50 or 0.382"; BC minimum 1.618 (ideal 1.618 or 2.0); 1.27 BC invalid; 0.886 XA is the "defining element in the PRZ". — [HarmonicTrader: Gartley](https://harmonictrader.com/harmonic-patterns/gartley-pattern/); [HarmonicTrader: Bat](https://harmonictrader.com/harmonic-patterns/bat-pattern/)
- Coding details from the script:
  - Tolerance ±0.02 on single ratios below 1 and ±2% above 1. Ranges are used as printed, so the Gartley B window is 0.598-0.638.
  - The PRZ is the defining D level extended by the tolerance beyond it. It must overlap the BC projection range and the CD ≥ AB constraint; otherwise the setup is dropped.
  - Entry (D) is the first closed bar whose low (bull) or high (bear) reaches the PRZ while CD is still making new extremes and C is unbroken.
  - Gaps through the whole PRZ drop the setup. If a bar opens inside the PRZ, the fill is the open.
  - The stop counts on the D bar itself. — [TradingView script 0F1xuxVc](https://www.tradingview.com/script/0F1xuxVc/)
- Randomness check: BTCUSD 1h, 6,000 bars. Default settings found 48 patterns; ten shuffled series averaged 42.5 (range 32-54). Pattern count grows with tolerance: 0.015 → 40, 0.02 → 48, 0.025 → 58, 0.03 → 65. The author: harmonic shapes "appear in random data"; "I make no win-rate or backtest claims." — [TradingView script 0F1xuxVc](https://www.tradingview.com/script/0F1xuxVc/)
- Independent futures backtest. Setup: 15m bars, 2020-2024, one contract, $10k. Entry at the close of the D-confirming bar. Target 0.618 XA, stop just beyond D, time exit. Ratios used: Gartley B .618/D .786; Bat .5/.886; Butterfly .786/1.272; Crab .382/1.618. — [Anup Shinde](https://anupshindedotcom.pages.dev/harmonic-patterns-backtested/)

  | Test | Trades | Win rate | PF | Net | Max DD |
  |---|---|---|---|---|---|
  | Gartley ES | 16 | 62.5% | 1.40 | +$810.50 | 10.04% |
  | Bat ES | 17 | 64.7% | 1.05 | +$182.75 (avg win $343 vs avg loss $599) | 11.44% |
  | Butterfly ES | 29 | 58.6% | 1.37 | +$1,792.75 | 13.57% (~894 days underwater) |
  | Crab ES 15m | 7 | 42.9% | 0.43 | −$1,315 | n/a |
  | Crab ES 5m | 18 | 55.6% | 0.74 | −$1,032 | 24.71% |
  | Butterfly NQ | 38 | 60.5% | 1.14 | +$1,775 | 61.43% |
  | Butterfly GC | 34 | 64.71% | 0.64 | −$3,600 (payoff 0.35) | n/a |

  The author's conclusion: any edge is specific to the pattern, instrument, timeframe and window tested.
- HKUST independent study (student project, supervised by D. Rossiter) on US stocks, FX and crypto: pattern "occurrence ... is not high in general, which results in low profitability". It found the bullish Crab has high reversal accuracy in uptrending markets. — [HKUST: Trading harmonic patterns (PDF; content via search snippet, the fetch returned 403)](https://cse.hkust.edu.hk/~rossiter/independent_studies_projects/trading_harmonic_patterns/trading_harmonic_patterns.pdf)
- Vendor claims that Shark, Cypher and Butterfly are "highly profitable" and Crab "does not work" are promotional and unverified. — [Liberated Stock Trader](https://www.liberatedstocktrader.com/best-harmonic-trading-patterns/)
- StockCharts recommends waiting for reversal price action and a trend change inside the zone rather than a bare touch. — [StockCharts](https://chartschool.stockcharts.com/table-of-contents/trading-strategies-and-models/trading-strategies/harmonic-patterns)

### Inferences
- Win rates of 55-65% paired with payoff ratios below 1 are a recurring signature: target 0.618 XA (or 0.382 AD) versus a stop beyond D/X. This mirrors the wick-entry and low-R:R behaviour seen in earlier projects.
- Trade counts are tiny on intraday futures (7-38 trades in 5 years at 15m), so any harmonic funnel will struggle with significance. Pooling patterns or adding AB=CD (which "roughly doubles" the count) is likely necessary.
- The shuffle result implies a must-have ablation: run the same detector on shuffled or random-ratio pivots as a null.

### Gaps
- Shark (0-X-A-B-C with 0.886-1.13 C) and Cypher (C 1.272-1.414 XA, D 0.786 XC) ratios were not retrieved from a primary source in this session. They need verification before coding. The values here are from memory and are NOT cited.
- Carney's exact "trade management zone" spec could not be verified from his public pages.

## 5. Elliott Wave Fibonacci relationships and mechanical implementations

### Takeaway
The Fibonacci relationships are guidelines, not rules, and sources disagree on specifics. The hard rules are: wave 2 never retraces past the start of wave 1; wave 3 is never the shortest; wave 4 does not overlap wave 1 (otherwise it is a diagonal). Mechanical versions exist only as ZigZag-based TradingView scripts with no published performance. I found no peer-reviewed profitability evidence.

### Cited Findings
- Wave 3 ≈ 1.618 × wave 1, sometimes 2.618; wave 3 never the shortest. Wave 4 ≈ 0.382 × wave 3. Wave 5 ≈ 1.0 × wave 1, or 0.382-0.618 × the travel from the wave 1 start to the wave 3 end. — [LuxAlgo: Fib wave relationships](https://www.luxalgo.com/library/concept/fib-wave-relationships.md)
- MetaTrader 5 help: wave 3 = 1.618 or 2.618 of wave 1. Wave 4 "usually rolls back by no more than 38%" of wave 3 (a cap, not a target). Wave 4 does not overlap wave 1 territory. — [MetaTrader 5 Help: Elliott Wave Theory](https://metatrader5.com/en/terminal/help/objects/elliott/elliott_theory)
- When wave 3 extends, waves 1 and 5 tend toward equality or a 0.618 relationship. — [Wikipedia: Elliott wave principle](https://en.wikipedia.org/wiki/Elliott_wave_principle)
- Mechanical implementation: ZigZag pivots find candidate waves, validation rules apply (e.g. wave 3 > wave 1), entry comes on new impulse patterns, and exit is Supertrend-based. No performance figures were published. — [TradingView: Elliott Wave with Supertrend Exit (presentTrading)](https://in.tradingview.com/script/hlOgflm1-Elliott-Wave-with-Supertrend-Exit-Strategy-presentTrading)
- Academic: the 2025 SciTePress "ElliottAgents" multi-agent wave-recognition paper exists; its results were not retrieved. — [SciTePress 2025](https://scitepress.org/Papers/2025/131912/131912.pdf)

### Inferences
- The most codeable EW entry is a "wave-2 pullback" long. It needs an impulse leg (wave 1), a retracement into 0.5-0.618 that does not breach the wave-1 origin, and a stop at the wave-1 origin. Its target is 1.618 × wave 1 projected from the wave-2 low. Mechanically this is the same as a standard fib-retracement entry with a 1.0 stop and a 1.618 expansion target, so the toggles overlap with sections 1-3.
- Wave-4 entries (0.382 of wave 3, stop at the wave-1 high, target 0.618-1.0 × wave 1 from the wave-4 low) follow the same pattern.

### Gaps
- I found no reliable backtest of mechanical Elliott wave trading. The EWI (Elliott Wave International) primary material was not fetched.

## 6. Fibonacci time zones, bar-count exits, Fibonacci moving averages

### Takeaway
Sources were thin. Quantified Strategies has a "Fibonacci Moving Averages" backtest page, but it was bot-blocked, so its numbers are unavailable. I found no source specifying Fibonacci time zones or Fibonacci bar-count exits mechanically.

### Cited Findings
- Quantified Strategies publishes "Fibonacci Moving Averages Trading Strategy: Backtest and Evaluation". The search snippet says it reports average gain per trade rather than CAGR; the content was blocked. — [Quantified Strategies](https://www.quantifiedstrategies.com/?p=123115)

### Inferences
- Fib MAs (8/13/21/34/55/89/144 EMA) are just a constrained MA-length grid. Earlier MA crossover projects already swept similar lengths (e.g. EMA 13/144), so their main use here is as a trailing-stop toggle (trail behind EMA21 or EMA34).
- Fibonacci bar-count time stops (exit after 8/13/21/34 bars) are trivially codeable as a `time_stop_bars ∈ {8,13,21,34}` toggle. Testing them against non-Fibonacci counts (10/15/25/30) gives a built-in null.

### Gaps
- No source with exact rules or results for Fibonacci time zones or bar-count exits.

## 7. Reported reward:risk and win rates; evidence on Fibonacci levels themselves

### Takeaway
Reported numbers are mostly win-rate-heavy and payoff-light (harmonics: 55-65% WR, payoff 0.35-1.0). Several independent checks find Fibonacci retracement levels are no more likely to hold than arbitrary ratios. That argues for including random-ratio nulls in every ablation.

### Cited Findings
- Harmonic WR / PF figures, ES/NQ/GC 15m: see the table in section 4. — [Anup Shinde](https://anupshindedotcom.pages.dev/harmonic-patterns-backtested/)
- Backtests over thousands of stocks found the 38%, 50% and 62% retracements "no likelier to appear than any other" retracement value. — [Wikipedia: Fibonacci retracement](https://en.wikipedia.org/wiki/Fibonacci_retracement)
- Manual test of 102 stocks and indexes (2022 crash and recovery): Fibonacci retracement failed to predict the turning point 63% of the time, and 61.8% was no more reliable than other levels. — [Liberated Stock Trader: Fibonacci retracement](https://www.liberatedstocktrader.com/how-to-use-fibonacci-retracement/)
- HKUST student project on Vanguard ETFs: Fibonacci retracement trading "might lead to unprofitable results", significantly underperforming passive. — [HKUST: Fibonacci trading PDF](https://cse.hkust.edu.hk/~rossiter/independent_studies_projects/fibonacci_trading/fibonacci_trading.pdf) (search snippet)
- Design for a Fib-vs-random null (TradingView script):
  - Pivot length 10; pullback depth = retrace ÷ leg, restricted to the range 0-1.
  - A depth is a hit if it falls within ±0.02 of any of 0.236/0.382/0.5/0.618/0.786.
  - Baseline: 20+ seeded random ratio sets drawn uniform on 0.2-0.8.
  - Verdict "fib not special" if ≥10% of random sets match or beat Fibonacci; "fib ahead" if <5% do.
  - The page itself reports no results. — [TradingView: Fibonacci vs Random Ratios](https://pl.tradingview.com/script/MV9tTaED-Fibonacci-vs-Random-Ratios-Where-Pullbacks-Actually-Stop/)

### Inferences
- For every fib-level toggle (entry level, stop level, target extension), add a matched non-Fibonacci control: 0.55/0.70 instead of 0.618/0.786, and 1.2/1.5 instead of 1.272/1.618. A level "wins" only if it beats its neighbours. This matches the repo's existing luck-percentile approach.

### Gaps
- I found no credible practitioner-reported R:R or win-rate statistics for the generic "0.618 entry, stop below 0.786, TP 1.272/1.618" scheme, only qualitative claims.
