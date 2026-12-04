# Fibonacci Trading Strategies: Published Backtests, Quantitative Tests and Ablation Dimensions

Scope note: roughly 20 searches and fetches. Several key primary sources could not be fetched (QuantifiedStrategies returned a bot wall; the HKUST Fibonacci PDF, the liberatedstocktrader page and the Macalester thesis on core.ac.uk returned 403; the Batchelor & Ramyar PDF mirror refused the connection). Where a finding comes only from a search snippet or a secondary summary, the note says so.

## 1. Academic studies of Fibonacci retracement/extension levels: results, samples, methods

### Takeaway
There are very few rigorous studies, and the ones that test against a null (Merrill 1977; Batchelor & Ramyar 2006, a block bootstrap on the Dow from 1914 to 2002) find that Fibonacci ratios turn up no more often than chance. The studies that report a positive result are small, single-sample, have no null model and are published in low-tier venues.

### Cited Findings
- **Merrill (1977), *Filtered Waves*.** Backtests across "thousands of stocks" found that the 38%, 50% and 62% retracements were "no likelier to appear than any other of the possible retracement values." Merrill concluded there is "no reliably standard retracement". This is cited via Wikipedia; the book itself was not seen. — [Wikipedia: Fibonacci retracement](https://en.wikipedia.org/wiki/Fibonacci_retracement)
- **Kempen (2016), "Fibonaccis Are Human (Made)", IFTA Journal pp. 4–9.** Wikipedia cites it for the claim that the significance of the levels "could not be confirmed by examining the data". The PDF was not retrieved, so its sample and method are unknown. — [Wikipedia](https://en.wikipedia.org/wiki/Fibonacci_retracement)
- **Batchelor & Ramyar (2006), "Magic numbers in the Dow", Cass Business School working paper.** It tests whether the ratios of length and duration of successive DJIA trends cluster at Fibonacci ratios. A few ratios come out significant, but no more than chance would produce given the number of tests run. Ramyar's PhD thesis uses turning-point identification plus a block bootstrap and also rejects the Fibonacci-ratio proposition. The Economist's Buttonwood column summarised the 1914–2002 sample as showing "no indication" that trends followed Fibonacci patterns. These findings come from search snippets of the repository record; the PDF could not be fetched. — [City Research Online record](https://openaccess.city.ac.uk/id/eprint/16276/); [Ramyar thesis PDF](https://openaccess.city.ac.uk/id/eprint/18945/1/441530.pdf)
- **Gurrib, Nourani & Bhaskaran (2022), *Financial Innovation* 8:8 (peer-reviewed).**
  - Data: the top 10 S&P 1500 energy stocks plus 4 energy cryptocurrencies, daily bars, Nov 2017 to Jan 2020 (543 observations per stock).
  - Swings are taken within trends; trend comes from the slope of a 50-day linear regression.
  - Rules: long in an uptrend when price crosses above the 23.6% level, exit when it crosses below 61.8%; the mirror rule applies for shorts. A variant adds a 50-day MA crossover filter.
  - Returns were mixed: KMI −5%, XOM −4%, CVX −7%, COP +177%, EOG +44%. The table shows OXY at −770%, which is probably a typo.
  - The best Sharpe was only 0.139 (COP). The MA filter mostly lowered returns.
  - No hit rates, significance tests or placebo levels. The crypto results rest on very few trades (TSL +1595%).
  - Violations of uptrend support peaked at the 61.8% level. — [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC8752186)
- **Shaker, Asad & Zulfiqar (2018), IJEFRR (Pakistan Stock Exchange).** Of 63 support levels, 17 (27%) followed Fibonacci retracements; of 66 resistance levels, 24 (36%) did. The study is descriptive with no random-level baseline, and the venue is low-tier. Seen via search snippet only. — [IDEAS/RePEc](https://ideas.repec.org/a/arp/ijefrr/2018p159-164.html)
- **HKUST independent study (2020, Rossiter-supervised student project), Vanguard ETFs.** It concluded that Fibonacci retracement trading "might lead to unprofitable results, significantly underperforming the passive trading strategy." The PDF returned 403, so this comes from the abstract snippet only. — [HKUST PDF](https://cse.hkust.edu.hk/~rossiter/independent_studies_projects/fibonacci_trading/fibonacci_trading.pdf)
- **Macalester honors thesis (2011).** It states that "there has yet to be any academic inquiry of Fibonacci retracements". Seen via search snippet; the PDF returned 403. — [core.ac.uk](https://core.ac.uk/download/46721086.pdf)
- **Liberated Stock Trader** (retail site with commercial interest). Across 102 stocks and indexes, Fibonacci retracement "failed to predict a stock price turning point 63% of the time". The method was not visible (403). — [liberatedstocktrader.com](https://www.liberatedstocktrader.com/how-to-use-fibonacci-retracement/)

### Inferences
- The best-designed tests are the ones that compare against a null distribution of ratios (Merrill, Batchelor & Ramyar). They are negative. Positive papers lack any placebo control.
- A "27–36% of S/R levels were at a fib" statistic means nothing unless you know what share of levels would land near a fib by chance. With 5 levels and a ±2% tolerance on [0,1], roughly 20% coverage happens by construction.
- No study found tests Fibonacci levels on intraday futures (ES/NQ/GC/CL) with a placebo. The planned ablation would be close to novel.

### Gaps
- Full numerical results of Batchelor & Ramyar and of Kempen 2016 (PDFs not retrieved).
- Any peer-reviewed intraday futures study of retracement levels: none found.

## 2. Quant-blog, practitioner and TradingView backtests (concrete metrics and rules)

### Takeaway
Published practitioner backtests are small (7 to 82 trades), single-window and usually self-reported. Profit factors cluster around 1.0 to 1.4 with no out-of-sample test. No quant-blog source (QuantifiedStrategies, Quantpedia, Robot Wealth, Build Alpha) with a rigorous fib-retracement backtest was retrievable.

### Cited Findings
- **Harmonic patterns on futures (Anup Shinde, May 2026; the author is tied to a strategy product, Fractiz).**
  - Data: ES/NQ/GC, 2020–2024, 15-minute bars, 1 contract, $10k starting capital.
  - Rules: entry at the close of the bar that confirms D; target at the 0.618 retracement of XA; stop just beyond D; a time exit applies.
  - Results:

    | Pattern | Market | Trades | Win % | PF | Net / other | Max DD |
    |---|---|---|---|---|---|---|
    | Gartley | ES | 16 | 62.5% | 1.40 | +$810, Sharpe 0.23 | 10% |
    | Bat | ES | 17 | 64.7% | 1.05 | +$183 | – |
    | Butterfly | ES | 29 | 58.6% | 1.37 | +$1,793 | 13.6% |
    | Crab | ES 15m | 7 | – | 0.43 | – | – |
    | Crab | ES 5m | 18 | – | 0.74 | – | – |
    | Butterfly | NQ | 38 | – | 1.14 | – | 61% |
    | Butterfly | GC | 34 | 64.7% | 0.64 | payoff ratio 0.35 | – |

  - The author calls the Gartley result closer to noise. No out-of-sample test, and the tolerances and pivot parameters are undisclosed. — [anupshindedotcom.pages.dev](https://anupshindedotcom.pages.dev/harmonic-patterns-backtested/)
  - Note the GC Butterfly: a high win rate with PF below 1. A 0.618-of-XA target against a stop beyond D gives a poor payoff ratio.
- **HKUST harmonic-patterns study** (student project; bullish Gartley, Butterfly, Bat and Crab on US stocks, FX and crypto). The patterns occur infrequently and profitability is low overall; only the bullish Bat "showed some promise". Seen via snippet. — [HKUST PDF](https://cse.hkust.edu.hk/~rossiter/independent_studies_projects/trading_harmonic_patterns/trading_harmonic_patterns.pdf)
- **QuantifiedStrategies on the Gartley** says a meaningful backtest is hard because the pattern needs many subjective rules that are hard to codify. Seen via snippet; the page was behind a bot wall. — [QuantifiedStrategies Gartley](https://www.quantifiedstrategies.com/gartley-pattern-trading-strategy/)
- **QuantifiedStrategies "Fibonacci Moving Averages Trading Strategy: Backtest and Evaluation"** exists, but the page returned a bot check, so no metrics were obtained. — [QS page](https://www.quantifiedstrategies.com/?p=123115)
- **TradingView community fib-retracement strategy**: self-reported 1-year backtest, PF 1.08, 59.8% win rate, 82 trades. The market is unclear. Seen via snippet. — [TradingView script kA9HGLOS](https://fr.tradingview.com/script/kA9HGLOS)
- **Harmonic pattern win-rate tables by Alexander_Nikitin (TradingView/Medium).** Self-published, per pair and timeframe, with no significance tests. The author notes the results depend heavily on the swing-detection method. — [Medium/TradingView](https://medium.com/tradingview/education-post-96281f6cf797)
- **FMZQuant (dev.to)** strategy write-ups: multi-level fib retracement with ATR stops, trend-following plus fib. Rules are described but no performance statistics were visible. — [dev.to FMZ ATR fib](https://dev.to/fmzquant/multi-level-fibonacci-retracement-strategy-with-atr-adaptive-stop-loss-4k6j)

### Inferences
- Every practitioner result found has a trade count too small to separate PF 1.4 from 1.0. Under the user's funnel, none would count as evidence.
- Harmonic patterns produce very few signals per year on 15-minute futures (7 to 38 trades over 5 years). On 1-minute data they would produce more signals, but with worse noise and repainting exposure.

### Gaps
- Robot Wealth, Build Alpha, Quantpedia and StrategyQuant: no Fibonacci-specific backtest was found in searches. Quantpedia does not appear to list a Fibonacci anomaly.
- r/algotrading threads were not retrieved.

## 3. Harmonics, Elliott wave, Fibonacci pivots, Fibonacci MAs, ICT OTE

### Takeaway
Harmonics are covered in section 2: tiny samples, PF around 1, one exception per market. Elliott wave has no credible positive out-of-sample evidence. For Fibonacci pivots, CME futures testing found the pivot formula choice barely matters. No published statistics were found for ICT OTE (0.62/0.705/0.79). No retrievable numbers were found for Fibonacci EMAs (8/21/55).

### Cited Findings
- **Elliott wave.**
  - A 2023 Nazarbayev University capstone on FX daily data found no statistically significant predictive power. — [NU repository](https://nur.nu.edu.kz/handle/123456789/7226)
  - A Malaysian GBP/USD paper (International Business Research 2017) reports that the 38.2% level gave the best forecasts. Its 99.43% "accuracy" is in-sample classification, not out-of-sample forecasting. — [EconPapers](https://econpapers.repec.org/RePEc:ibn:ibrjnl:v:10:y:2017:i:6:p:1-18)
  - Both were seen via snippet.
- **Fibonacci and other pivot points.** A QuantInsti project tested pivot strategies on CME futures (E-mini S&P, Treasuries, EURUSD, gold). It found "the difference between methods of calculating pivot points is minimal, given that levels are relatively similar". Classic pivots were the main test. — [QuantInsti blog](https://blog.quantinsti.com/pivot-point-strategy/)
- **Pivot Master LITE (TradingView, crypto, proof-of-concept).** Self-reported 45.96% win rate on 235 trades, and 60% on 90 trades. — [TradingView](https://in.tradingview.com/script/RKd6izP4-Pivot-Master-LITE)
- **ICT OTE.** Searches returned only educational pages (Backtrex, LuxAlgo, chartinglens). LuxAlgo states the ratios "have no mechanical force". There are no published hit-rate statistics with a method. — [LuxAlgo OTE](https://www.luxalgo.com/library/concept/optimal-trade-entry.md); [Backtrex OTE](https://backtrex.com/en/blog/ict-ote-fibonacci-0705-level-setup-guide)
- **Fibonacci MAs.** QuantifiedStrategies has a dedicated test page, but the numbers were not retrievable (bot wall). — [QS](https://www.quantifiedstrategies.com/?p=123115)

### Inferences
- Fibonacci EMA lengths (8/21/55/89/144) are just points in an MA-length grid. The user's own MA-crossover work already covers the 13/144 EMA pair: it failed holdout on YM/RTY and on GC/CL/6E. Fib-number lengths should be judged as ordinary MA lengths against non-fib neighbours (e.g. 10/20/50), not as a separate family.
- Fib pivots are a deterministic function of the prior day's H/L/C, so they have no anchor-choice or repainting problem. They are the cleanest Fibonacci variant to test, but they are expected to behave like classic pivots.

### Gaps
- Quantified Fibonacci-EMA results; ICT OTE hit rates; Elliott-wave out-of-sample trading results on futures.

## 4. Parameters varied, and which mattered

### Takeaway
The dimensions that actually move results are swing detection (pivot length or ZigZag %), the definition of a reaction or follow-through (target multiple of R), the timeframe and instrument, and the stop/target geometry. The specific Fibonacci ratio matters least, consistent with the null results.

### Cited Findings
- The level-evidence script says "change the follow-through multiple or swing length and the numbers will move". — [TradingView R0EPAkbj](https://www.tradingview.com/script/R0EPAkbj/)
- Harmonic win rates depend heavily on the swing-detection method. — [Medium/TradingView](https://medium.com/tradingview/education-post-96281f6cf797)
- In the Shinde harmonic tests, the timeframe change (15m to 5m) and instrument (ES vs NQ vs GC) flipped the sign of results. GC Butterfly had a 64.7% win rate but PF 0.64 because of its payoff ratio. — [Shinde](https://anupshindedotcom.pages.dev/harmonic-patterns-backtested/)
- Gurrib et al. varied the trend filter (50-day linear-regression slope, with or without a 50-day MA crossover filter). Adding the MA filter mostly lowered returns. — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8752186)
- The "Fib vs Random Ratios" script varies the pivot length, the tolerance (default 0.02, capped at 0.05 because adjacent levels are only 0.118 apart) and the enabled level set (0.236/0.382/0.5/0.618/0.786). The author says symbol, timeframe and history depth change every number. — [TradingView MV9tTaED](https://pl.tradingview.com/script/MV9tTaED-Fibonacci-vs-Random-Ratios-Where-Pullbacks-Actually-Stop/)
- In the repainting study, the hindsight premium grew with pivot depth: +13.1 percentage points (pp) at 2 bars and +34.5 pp at 10 bars. — [TradingView NkmqfEAK](https://th.tradingview.com/script/NkmqfEAK-Repainting-Statistics-Displayed-vs-Tradeable-Win-Rate/)

### Inferences (suggested ablation grid for 1-minute futures)
- **Swing detection**
  - Pivot length L ∈ {5, 10, 20, 50} bars on 1m/5m/15m resamples, or ZigZag thresholds in ATR multiples {2, 3, 5}.
  - Always use the confirmation-bar timestamp.
- **Leg filters:** minimum leg size in ATR {3, 5, 10}; leg age.
- **Entry level**
  - Fib set {0.382, 0.5, 0.618, 0.705, 0.786}.
  - Placebo set {0.45, 0.55, 0.66, 0.70, 0.73} plus random uniform levels in [0.3, 0.8].
  - Entry type: limit touch, versus touch plus a rejection close.
- **Trend filter:** none; leg direction only; higher-timeframe EMA slope; VWAP side.
- **Stop:** beyond 0.786, beyond 1.0 (swing origin), or an ATR multiple.
- **Target:** prior swing extreme (0.0); extension 1.272 or 1.618; fixed R {1, 2}.
- **Time-of-day / session:** RTH versus Globex, consistent with the user's other funnels.
- Expectation from the literature: swing length, R-multiple geometry and instrument will dominate, and the fib-versus-placebo contrast will be near zero.

### Gaps
- No source reports a formal sensitivity or ANOVA-style decomposition of which parameter matters most.

## 5. Methodological pitfalls and recommended controls

### Takeaway
The biggest documented pitfall is repainting or hindsight swing pivots. Measured, this inflates win rate by about 19–26 pp, even producing a 75.8% "win rate" on random data. The standard control is to score Fibonacci levels against random or placebo ratios run through the identical pipeline, and to correct for the number of tests (Batchelor & Ramyar).

### Cited Findings
- **Repainting.**
  - Pivot signals drawn at the pivot bar won about 68%, versus about 50% when entered at the confirmation bar (BTC, EURUSD, ES1!, 30-minute): an 18.9 pp premium.
  - On random bars the drawn version won 75.84% against 49.96% for the tradeable one.
  - Filling at the exact swing price nearly doubled the premium, to +34.2 pp. Ambiguous bars were counted as losses.
  - The study used McNemar's paired test, 18 runs and a pre-registered decision rule. — [TradingView NkmqfEAK](https://th.tradingview.com/script/NkmqfEAK-Repainting-Statistics-Displayed-vs-Tradeable-Win-Rate/)
- **Placebo control.** Random ratio sets (at least 20 seeded sets, each the same size as the fib set, uniform on [0.2, 0.8], spaced at least 2 tolerances apart) are scored on the same pullbacks. Verdicts:
  - "Fib not special" if at least 10% of random sets match or beat the fib rate.
  - "Fib ahead" if fewer than 5% do. — [TradingView MV9tTaED](https://pl.tradingview.com/script/MV9tTaED-Fibonacci-vs-Random-Ratios-Where-Pullbacks-Actually-Stop/)
- **Random control lines across level types.** Random lines go through the same first-touch, 3-bar rejection and 1R follow-through test as Fibonacci (38.2/50/61.8/78.6/88.6, 127.2/161.8), floor pivots, Gann Square of 9 and round numbers. On index and large-cap charts, the gap between the top-graded levels and random lines "was usually small", and on several charts random lines "did just as well". — [TradingView R0EPAkbj](https://www.tradingview.com/script/R0EPAkbj/)
- **Multiple testing.** Batchelor & Ramyar found significant Fibonacci ratios at no more than the chance rate given the number of tests, and used a block bootstrap. — [City Research Online](https://openaccess.city.ac.uk/id/eprint/16276/)
- **Intrabar or execution ambiguity.** Backtests can differ from live trading because of "intrabar price movement", slippage and commissions. — [TradingView ICT Silver Bullet Backtest](https://www.tradingview.com/script/SuBXi3p8-ICT-Silver-Bullet-Backtest/)
- **Win rate is not profitability.** A high win rate with a poor payoff ratio still loses: GC Butterfly had a 64.7% win rate and PF 0.64. — [Shinde](https://anupshindedotcom.pages.dev/harmonic-patterns-backtested/)

### Inferences (controls to build into the ablation)
1. **Swing timing.** Swings must be known only at the confirmation bar. The anchor high and low are fixed once confirmed. Never re-anchor to a later extreme with hindsight unless the rule is causal: for example, "the leg extends while the price makes a new extreme and resets the retracement".
2. **Limit fills at a fib level on 1m bars.**
   - Count a fill only if price trades through the level by at least 1 tick, or accept a touch-fill and report both versions.
   - Resolve same-bar stop/target ambiguity as a loss, or settle it from 1-second data. The user's own "wick-entry both-edges bias" memory showed 1-minute settling kills inflated picks.
3. **Placebo grid.** Run identical rules at placebo ratios (0.45, 0.55, 0.66, 0.70, 0.73) and at N≥20 random ratio sets. Report the percentile rank of each fib level's Sharpe/PF within the placebo distribution. This is the key test: a fib config passes only if it beats placebos, not just zero.
4. **Random-entry baseline.** Enter at random bars within the same leg and pullback state, with the same stop/target geometry. This separates the edge from the "buy-the-pullback-in-a-trend" drift effect.
5. **Multiple testing.** Correct across the grid (luck percentile or deflated Sharpe, as in the user's funnel). Hold out 2025–2026.
6. **Geometry is shared.** Stop and target are tied to the fib geometry, so placebo levels must use the same stop/target rules relative to their own level, or relative to the swing. Otherwise level choice is confounded with R:R.

### Gaps
- No published intraday futures study measured fib-versus-placebo reaction rates. The TradingView tools publish no aggregate numbers.
- No source quantifies how much anchor-in-hindsight selection, as opposed to pivot repainting, inflates results.
