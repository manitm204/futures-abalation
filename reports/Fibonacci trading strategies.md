# Test the pullback, not the golden ratio

Fibonacci trading boils down to one claim: after an impulse leg, price pulls back to a predictable fraction of that leg (0.382, 0.5, 0.618, 0.786) and then resumes, so you can enter at that fraction, put the stop at the next deeper fraction or at the leg origin, and target an extension (1.272, 1.618) beyond the leg. Every placebo-controlled test in the notes rejects the "Fibonacci" part of that claim. Merrill (1977) found 38/50/62% retracements no more common than any other value. Batchelor and Ramyar bootstrapped the Dow from 1914 to 2002 and found no more Fibonacci clustering than chance would produce. Tsinaslanidis et al. (2022) found price behaves the same at Fibonacci zones as at non-Fibonacci zones, with no abnormal profit at any zone width. No rigorous intraday futures study exists. The few futures backtests published by practitioners have 7 to 38 trades and profit factors (PF) around 1.0 to 1.4. Fibonacci work is still worth testing on your data, because what practitioners actually trade is a bundle: swing anchoring, a trend gate, an entry trigger, and stop/target geometry. Any of those can carry an edge that the ratio gets credit for. The ablation at the end of this report is built to separate those pieces. It treats every Fibonacci constant as a hyperparameter with matched non-Fibonacci and random-ratio controls, plus an ATR-depth pullback baseline. It also hard-codes guards against the two biases that can inflate a Fibonacci backtest by 19 to 34 win-rate points: hindsight swing pivots and intrabar fills.

## Three formulas and a swing detector cover every Fibonacci tool

Take a leg from A (start) to B (end) with signed range R = B − A. A **retracement** puts levels inside the leg at L(r) = B − r·R. On an up-leg that is High − r·(High − Low), where 0% is the latest extreme and 100% is a full return to the start ([Wikipedia](https://en.wikipedia.org/wiki/Fibonacci_retracement)). StockCharts calls these levels "alert zones" that need confirmation, not hard reversal points ([StockCharts](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-annotation-tools/fibonacci-retracements)).

**Extensions** put levels beyond the leg, but the naming is a mess. One TradingView guide calls the 2-point (AB) tool the "extension" and the 3-point (ABC) tool the "expansion". Alchemy Markets reverses the two, and many traders use extension, expansion and projection interchangeably ([TradingView](https://www.tradingview.com/chart/TSLA/6gSuaNsE-How-to-use-different-types-of-Fibonacci-in-TradingView/); [Alchemy Markets](https://alchemymarkets.com/education/indicators/fibonacci-extensions/)). The only distinction that holds is the arithmetic:

| Tool | Formula |
|---|---|
| 2-point extension (beyond B, in the trend direction) | L = B + k·R, often written as negative ratios on the retracement tool (ICT's −0.27, −0.62, −1, −2) |
| 3-point projection (the AB length projected from C) | L = C + k·(B − A) |

The two give different prices and must never be mixed in code. On a retracement grid, −0.27 and −0.618 are the same prices as 1.272 and 1.618 of the swing measured from its origin.

**Fibonacci pivots** are a separate, session-based tool. PP = (H + L + C)/3 of the prior period, R1/S1 = PP ± 0.382·(H − L), R2/S2 = PP ± 0.618·(H − L), R3/S3 = PP ± 1.0·(H − L). For example, H = 110, L = 100 and C = 105 give PP 105, R1 108.82 and S1 101.18 ([LuxAlgo](https://www.luxalgo.com/library/concept/fibonacci-pivots.md)). Fans, arcs and time zones also exist, but they depend on the chart's aspect ratio and on bar indexing ([LuxAlgo](https://www.luxalgo.com/library/concept/fib-geometry-tools/); [MT5 help](https://www.metatrader5.com/en/terminal/help/objects/fibo/fibo_timezones.md)). They are poorly defined across Globex gaps and holidays and are not worth testing.

The ratios come from the sequence. 0.618 is 13/21, 0.382 is 13/34 and 0.236 is 13/55. **0.5 is not Fibonacci at all**: it comes from Dow Theory's half-retracement ([StockCharts](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-annotation-tools/fibonacci-retracements)). The "derived" ratios are powers and roots of φ: 0.786 ≈ √0.618, 0.886 ≈ 0.618^¼, 1.272 ≈ √1.618, 2.618 = φ². Two popular ratios have no Fibonacci derivation. 0.65 (the edge of the golden pocket) is a rounded band edge from crypto folklore. 0.705 (ICT's OTE "sweet spot") is roughly the midpoint of 0.62 and 0.79, and those two are themselves rounded 0.618 and 0.786 ([LuxAlgo OTE](https://www.luxalgo.com/library/concept/optimal-trade-entry/)).

Proponents offer three rationales:

| Rationale | Claim |
|---|---|
| Golden-ratio harmony | Nature follows φ, so markets do too (the Elliott/Prechter lineage) |
| Self-fulfilling crowd behaviour | Enough traders and algorithms watch the same lines that they react there |
| Proportional pullbacks | A pullback's depth scales with the impulse that preceded it |

Malkiel attributes apparent retracements to volatility alone ([Wikipedia](https://en.wikipedia.org/wiki/Fibonacci_retracement)). Of the three, only the self-fulfilling story makes a testable prediction that differs from noise. If it is true, any edge should concentrate on the swings everyone draws: prior-day legs, overnight ranges, the opening range, and obvious higher-timeframe impulses. It should not appear on idiosyncratic zigzag parameters. The ablation can test that directly.

The ratio is the easy part. The hard part, and the one that decides results, is choosing **which swing to anchor**. Swing detectors split into two families. The first needs future bars to confirm a swing:

- **N-bar pivots** (left/right bar counts).
- **Williams fractals**, which are 2-left/2-right pivots.
- **ZigZag** with a %, ATR-multiple or point reversal threshold.

The second family is causal by construction: prior-day, week or session highs and lows, and Donchian lookback extremes. Their limitation is that the "swing" can still be in the middle of a move.

TradingView's own ZigZag documentation says the indicator "removes or redraws the latest line if subsequent price action invalidates its pivot points" ([TradingView Help](https://www.tradingview.com/support/solutions/43000591664-zig-zag/)). The popular Python `smartmoneyconcepts` library marks a swing high when it is the highest of `swing_length` bars before **and after**. In a vectorised backtest that is look-ahead unless you shift the signal by `swing_length` ([smart-money-concepts](https://raw.githubusercontent.com/joshyattridge/smart-money-concepts/master/README.md)).

Practitioners mostly anchor on wicks, on the most recent clear impulse, ideally one that broke structure. Auto-fib scripts default to the latest confirmed zigzag leg, with settings such as deviation 2 and depth 10, or deviation 3×ATR and depth 11 ([Cap's Dual Auto Fib](https://in.tradingview.com/script/4aTOhLkL-Cap-s-Dual-Auto-Fib-Retracement); [DGT](https://ar.tradingview.com/scripts/pitchfan)). No study compares anchor-selection rules against each other.

## Practitioners vary seven knobs, and almost nobody varies the ratio against a control

Across retail, prop-firm, ICT and TradingView material, the generic Fibonacci pullback trade has seven components. Each one is a toggle for the ablation.

**Trend gate.** The common gates are:

- Price above or below a 200 EMA/SMA, used as a long-only or short-only switch ([TradingView AutoFib](https://pl.tradingview.com/script/jQ1AzxPt-AutoFib-Breakout-Strategy-for-Uptrend-Assets/)).
- A 50-over-200 MA stack. Carolyn Boroden's "Royal Setup" reportedly requires price above both the 50 and 200 SMA ([TradingMarkets](https://tradingmarkets.com/?p=661586)).
- An ADX floor of about 15 to 25. One script dropped its filters to ADX > 15 and RSI > 45 just to raise trade count ([TradingView](https://www.tradingview.com/script/VTjnZRAe/)).
- Market structure, meaning the leg itself must be an impulse that broke a prior swing. This is ICT's and DiNapoli's implicit gate ([LuxAlgo OTE](https://www.luxalgo.com/library/concept/optimal-trade-entry/)).
- Intraday, the VWAP side: longs above VWAP, shorts below. The Two-Bar Fib Retrace futures script for ES/NQ/CL/GC offers this as a toggle ([TradingView Two-Bar Fib](https://de.tradingview.com/script/NP615SiK-Two-Bar-Fib-Retrace-Strategy-Futures/)).

Supertrend and Ichimoku appear only as script options with no documented rules. The one peer-reviewed study that varied the filter was Gurrib et al. (2022), which tested a 50-day regression slope with and without an MA-crossover filter. Adding the MA filter **mostly lowered returns** ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8752186)).

**Confluence.** This is where the schools put most of their effort:

- **Boroden** says a zone matters only when **three or more** Fibonacci relationships converge in a tight range ([TradingMarkets](https://tradingmarkets.com/?p=661586)).
- **DiNapoli** treats overlapping 0.382/0.618 levels from different reactions as the prime "confluence area" ([LuxAlgo DiNapoli](https://www.luxalgo.com/library/concept/dinapoli-levels/)).
- **ICT** wants a fair value gap or order block inside the 0.62–0.79 band ([TradingFinder](https://tradingfinder.com/education/forex/ict-optimal-trade-entry-pattern)).
- **ES/NQ traders** look for anchored or session VWAP, the prior-day high/low, the value-area low, or a round number at the level ([TradingView ES/NQ examples](https://es.tradingview.com/chart/NQ1!/36rUuNyS-ES-NQ-Fib-Retracement-Examples)).

One cautionary example: a NexusFi poster built confluence zones from 540 Fibonacci levels over a 300-day lookback, then admitted that one optimized chart had been fitted after the fact ([NexusFi](https://nexusfi.com/showthread.php?p=33639)). No source specifies a tolerance for "coincides", so any confluence rule adds a free parameter and must be counted in multiple-testing corrections.

**Entry trigger.** There are two families. The first is a **resting limit** at the level, such as ICT at 0.705 or DiNapoli at F38. The second is a **confirmation** entry:

- a rejection or engulfing candle,
- a stochastic cross back above 20,
- a lower-timeframe break of structure inside the zone.

LuxAlgo warns that these have different failure modes and must be chosen in advance ([LuxAlgo OTE](https://www.luxalgo.com/library/concept/optimal-trade-entry/)). The Two-Bar futures script enters "in real time when the current bar's wick touches inside the retrace zone" ([TradingView Two-Bar Fib](https://de.tradingview.com/script/NP615SiK-Two-Bar-Fib-Retrace-Strategy-Futures/)). That is exactly the wick-touch fill your NR and BB-KC work showed to be inflated on bar data.

**Entry levels.** The sources cite:

- 0.382, 0.5, 0.618 and 0.786,
- the golden pocket, 0.618–0.65,
- ICT's OTE band, 0.62–0.79,
- DiNapoli's levels, which are **only 0.382 and 0.618**.

**Stops.** Four conventions dominate:

- Just beyond the next deeper level (enter at 0.618–0.65, stop under 0.786) ([TradingView](https://in.tradingview.com/chart/BTCUSDT.P/Y1kUDT6X-Mastering-Fibonacci-Retracements-Extensions-on-TradingView)).
- Beyond the leg origin (1.0). This is ICT's invalidation point.
- DiNapoli's tighter stop beyond the reaction's 0.618.
- An ATR multiple. One published default is 1.5×ATR(14) ([FMZQuant](https://dev.to/fmzquant/multi-level-fibonacci-retracement-strategy-with-atr-adaptive-stop-loss-4k6j)).

StoneX's e-mini guide adds two rules: put the stop at least 2 ticks beyond the swing, and skip trades where the risk exceeds the reward. Its example rejects a trade risking 5.75 points for 3.25 points of reward ([StoneX](https://futures.stonex.com/blog/fibonacci-tips-for-e-mini-futures-trading-part-two)).

**Targets and management.** The standard ladder starts at the prior swing extreme (0%), then 1.272 (the "conservative" target), then 1.618 (the main target), then 2.0 or 2.618 for a runner. The usual pattern takes a partial at 1.272, holds the core to 1.618 and trails the runner ([TradingView](https://in.tradingview.com/chart/BTCUSDT.P/Y1kUDT6X-Mastering-Fibonacci-Retracements-Extensions-on-TradingView); [Audacity Capital](https://audacity.capital/es/trading-guides/fibonacci-extensions/)). Breakeven moves, trailing stops and time stops are recommended in general terms but almost never specified. No source compares partial exits with all-in exits.

**Invalidation.** The only rule every source states is that **price beyond the leg origin kills the setup**. Minimum swing size and order-expiry rules are never quantified. Without them, auto-fibs fire on micro-swings.

The striking gap across all seven knobs is that practitioners vary everything except what matters most for an evidence claim. They never run the same pipeline at 0.55 or 0.70 instead of 0.618 to see whether the ratio contributes anything.

## Named schools package the same knobs in distinctive ways

The named methods differ mainly in how they anchor, where they enter and where they exit. That makes them natural presets.

**DiNapoli** uses only F38 and F61 of each reaction and trades in the direction of the displaced-MA trend context. Its objectives are measured from the reaction's end C:

| Objective | Formula |
|---|---|
| COP | C + 0.618·(B − A) |
| OP | C + 1.0·(B − A) |
| XOP | C + 1.618·(B − A) |

The "Single Penetration" setup buys the first pullback into the 0.382 of a fresh thrust, with the stop beyond the 0.618 ([LuxAlgo DiNapoli](https://www.luxalgo.com/library/concept/dinapoli-levels/)). The Double Repo is a reversal pattern after a thrust: a close above the 3×3 DMA, then below it, then above it again ([StockSharp](https://stocksharp.com/posts/m/73017/)). DiNapoli himself warned that DMA signals are error-prone unless paired with Fibonacci levels. The notes flag the remaining DMA settings (3×3, 7×5, 25×5) and the exact Bread & Butter rules as unverified, so check them against the book before coding.

**ICT OTE** is the most fully specified intraday variant. The sequence is:

1. A liquidity sweep of a session high or low (Asian, London, prior day, or overnight high/low).
2. A displacement that breaks structure.
3. A fib drawn on that leg, with entry in the 0.62–0.79 band: a limit at 0.705, or a lower-timeframe break of structure inside the band.
4. A stop beyond the leg origin.
5. Targets at the −0.27/−0.62 extensions or at the "standard deviation projections" of the manipulation leg: −1, −2 to −2.5, and −4 for runners ([LuxAlgo OTE](https://www.luxalgo.com/library/concept/optimal-trade-entry/); [LuxAlgo SD projections](https://www.luxalgo.com/library/concept/standard-deviation-projections/)).

LuxAlgo stresses that these "SDs" are just multiples of the leg, with nothing statistical computed, and that "ratios have no mechanical force". Killzone bounds differ by source. NY AM is quoted as 07:00–10:00 or 08:30–11:00, and the Silver Bullet windows are 03:00–04:00, 10:00–11:00 and 14:00–15:00 ET ([innercircletrader.net](https://innercircletrader.net/tutorials/killzone-silver-bullet-overlap/)).

**The golden pocket** is the same 0.618–0.65 zone without ICT's sweep and structure-shift prerequisites ([LuxAlgo OTE](https://www.luxalgo.com/library/concept/optimal-trade-entry/)). Comparing the two isolates the value of the sweep context.

**Fib ORB** comes in two families:

- **Breakout.** Enter on a close or wick through the 15, 30 or 60-minute opening range. Exit at 2R, or at 1.272/1.618 × OR height. Optional stop at the OR's 0.5, breakeven at 1R, and flat at the session close ([TradingView ORB + Fib](https://in.tradingview.com/script/KX7AgFeB-ORB-Fib-Breakout-Signals-Strategy/)). One script's ladder runs from 0.618× to 2.618× the OR height beyond the broken edge ([TradingView](https://de.tradingview.com/script/KzKEcLZ5-ORB-High-Low-Fibonacci-Targets/)).
- **Fade.** Fade at 1.272/1.618/2.618 × OR height back to the range midpoint ([LuxAlgo OR Reversal Zones](https://www.luxalgo.com/library/indicator/KuQy0BE7-opening-range-reversal-zones/)).

Some versions add a golden-pocket retest entry ([TradingView ORB Pro](https://in.tradingview.com/script/Koe9S00u-ORB-Pro-w-Filters-Debug-ORB-Fib-Golden-Pocket-HTF-Trend)).

**Fibonacci pivots** are traded both ways. R1/S1 are fade zones on rotational days, R2/R3 and S2/S3 are trend-day targets, and price above PP gives a bullish lean ([LuxAlgo](https://www.luxalgo.com/library/concept/fibonacci-pivots/)). For futures, the source says the session can be "either the electronic session or regular hours"; choose one and don't mix templates. Pivots are the cleanest Fibonacci variant to test because they involve no anchor choice and no repainting.

**Harmonics** (Carney) are the most rule-dense family:

| Pattern | B (of XA) | BC projection | D |
|---|---|---|---|
| Gartley | 0.618 | 1.13–1.618 | 0.786 XA |
| Bat | 0.382–0.5 | 1.618–2.618 | 0.886 XA |
| Butterfly | 0.786 | 1.618–2.24 | 1.27 XA |
| Crab | 0.382–0.618 | 2.618–3.618 | 1.618 XA |

A coded version needs a tolerance (±0.02 is the published default), a PRZ that overlaps both the BC projection and CD ≥ AB, a fill on the first bar to touch the PRZ, and a resolution of same-bar ambiguity as stop-first ([TradingView 0F1xuxVc](https://www.tradingview.com/script/0F1xuxVc/)). Targets are 0.382/0.618 of AD, or 0.618 of XA measured from D. **AB=CD** is the simplest measured-move member of the family. C retraces 0.618–0.786 of AB, and D completes at a 1.272–1.618 projection of BC or at CD = AB ([TradingView](https://www.tradingview.com/chart/GBPUSD/huShnYpe-How-to-Trade-the-AB-CD-Pattern)).

**Elliott wave** contributes three hard rules and several soft guidelines ([MT5 help](https://metatrader5.com/en/terminal/help/objects/elliott/elliott_theory); [LuxAlgo](https://www.luxalgo.com/library/concept/fib-wave-relationships.md)):

| Type | Content |
|---|---|
| Hard rules | Wave 2 never passes the wave-1 origin; wave 3 is never the shortest; wave 4 does not overlap wave 1 |
| Guidelines | Wave 3 ≈ 1.618 or 2.618 × wave 1; wave 4 ≈ 0.382 × wave 3 |

Its codeable "wave-2 pullback" is a standard 0.5–0.618 retracement entry with a 1.0 stop and a 1.618 projection target, so it collapses into the generic engine.

**Boroden's** cluster/symmetry setups and **Connie Brown's** confluence method are partly in paid material. **Robert Fischer** concedes that his PHI-ellipse "apparently cannot be programmed for fully automated trading signals" ([O'Reilly](https://www.oreilly.com/library/view/trading-with-charts/9781118061237/Text/c05-sec1-0004.htm)).

For intraday futures, the practitioner anchors are:

- the overnight Globex high/low, with the fib drawn in the overnight direction and 0.618 used as the "buy the dip / sell the rip" level ([TradingView ES idea](https://www.tradingview.com/chart/ES1!/IZ9gKAA5-Pre-Market-Levels-are-CRITICAL-in-Day-Trading-10X-Gains-For-Me));
- the opening range;
- prior-day H/L/C through pivots;
- ICT's Asian range, CBDR (about 14:00–20:00 ET) and midnight open ([LuxAlgo SD projections](https://www.luxalgo.com/library/concept/standard-deviation-projections/));
- for GC, the London session's impulse. GC practitioners treat London as direction-setting and day-trade COMEX hours ([NexusFi GC](https://nexusfi.com/a/strategies/gold-futures-gc-trading-strategies)).

CL's Wednesday 10:30 ET EIA release is treated as its own regime ([NexusFi CL](https://nexusfi.com/a/strategies/crude-oil-cl-trading-strategies)). For 6E, the CBDR and Asian-range SD ladders are the FX-style anchors.

## Every placebo-controlled test finds Fibonacci ratios ordinary

The evidence splits cleanly by method. **The studies that compare against a null are negative.** **The studies that report a positive result have no null.**

**Tsinaslanidis, Guijarro and Voukelatos (2022)** automated Fibonacci zone identification on three equity markets. Wider zones raise bounce probability, but behaviour at Fibonacci zones is not statistically different from behaviour at non-Fibonacci zones, and trading them "fails to produce abnormal profits, irrespective of the zones' width" ([ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0957417421012495)). **Batchelor and Ramyar** tested whether successive DJIA trend lengths and durations clustered at Fibonacci ratios between 1914 and 2002. A few ratios came out significant, but no more than chance allows given the number of tests, and a block bootstrap also rejected the proposition ([City Research Online](https://openaccess.city.ac.uk/id/eprint/16276/)). Merrill and Kempen (2016, "Fibonaccis Are Human (Made)") reached the same conclusion ([Wikipedia](https://en.wikipedia.org/wiki/Fibonacci_retracement)). Merrill and Kempen are known only through Wikipedia, and both modern papers through abstracts or repository records; their full texts returned 403.

The positive results are weak. **Gurrib et al. (2022)**, a peer-reviewed study of energy stocks, found mixed returns (COP +177%, XOM −4%, CVX −7%) and a best Sharpe of only 0.139. It ran no significance tests and no placebo levels ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8752186)). Shanaev and Gibson (2022) report significant Fama-French alpha from buying S&P 500 stocks near Fibonacci support ([SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4212430)). That result is cross-sectional equities, was seen only via abstract, and does not transfer to timing a single futures contract. The emerging-market finding that 27–36% of support/resistance levels "were Fibonacci" ([IDEAS/RePEc](https://ideas.repec.org/a/arp/ijefrr/2018p159-164.html)) means little without a baseline. With five levels and a ±0.02 tolerance on [0, 1], about 20% of any retracements land "on a fib" by construction. With eight levels and band zones, coverage rises to roughly two-thirds.

Practitioner backtests are small. The only independent futures test found, Anup Shinde's harmonic backtest on 15-minute ES/NQ/GC bars from 2020–24, is summarized below ([Shinde](https://anupshindedotcom.pages.dev/harmonic-patterns-backtested/)). Shinde is tied to a strategy product.

| Pattern / market | Trades | Win % | PF |
|---|---|---|---|
| Gartley ES | 16 | 62.5% | 1.40 |
| Bat ES | 17 | 64.7% | 1.05 |
| Butterfly ES | 29 | 58.6% | 1.37 |
| Crab ES 15m | 7 | 42.9% | 0.43 |
| Butterfly NQ | 38 | 60.5% | 1.14 (61% max DD) |
| Butterfly GC | 34 | 64.7% | **0.64** |

The author calls Gartley closer to noise and concludes that any edge is specific to the pattern, instrument, timeframe and window. Changing the timeframe from 15m to 5m, or the instrument, flips signs. **GC Butterfly shows the recurring Fibonacci signature: a high win rate with a payoff ratio of 0.35.** A 0.618-of-XA target against a stop beyond D wins often and loses big.

A randomness check makes the harmonic case worse. On BTC 1h data, the default detector found 48 patterns, while shuffled series averaged **42.5** (range 32–54). Counts rise mechanically with tolerance, from 40 at ±0.015 to 65 at ±0.03 ([TradingView 0F1xuxVc](https://www.tradingview.com/script/0F1xuxVc/)).

The remaining data points add little:

| Source | Result |
|---|---|
| TradingView community fib strategy | PF 1.08 on 82 trades ([TradingView](https://fr.tradingview.com/script/kA9HGLOS)) |
| Prop blog on NQ | Claims 61.8% holds on "60–65% of clean NQ pullbacks"; author observation, page now 410 ([proptradingvibes](https://proptradingvibes.com/blog/fibonacci-trading-futures)) |
| Duddella's intraday-futures appendix | Reportedly "disappointing" for Fibonacci approaches on lower timeframes; seen as a snippet only ([O'Reilly](https://www.oreilly.com/library/view/pivots-patterns-and/9781118775844/OEBPS/9781118775844_epub_bm_07.htm)) |
| QuantInsti, pivots on CME futures | "The difference between methods of calculating pivot points is minimal" ([QuantInsti](https://blog.quantinsti.com/pivot-point-strategy/)); expect Fibonacci pivots to behave like classic floor pivots |
| A study grading level types against random lines | The gap between the top-graded levels and random lines "was usually small", and random lines sometimes "did just as well" ([TradingView R0EPAkbj](https://www.tradingview.com/script/R0EPAkbj/)) |

Two forms of uncertainty remain. **No one has published a placebo-controlled intraday test on index, metal, energy or FX futures**, so your ablation would be close to novel. And the null results test the ratio in isolation. They do not rule out that a well-anchored pullback in a trend, with good exit geometry, makes money for reasons unrelated to φ.

The sources agree on what drives results: swing length, follow-through multiple, timeframe and instrument move the numbers, and the specific ratio matters least ([TradingView R0EPAkbj](https://www.tradingview.com/script/R0EPAkbj/); [Medium/TradingView](https://medium.com/tradingview/education-post-96281f6cf797)). Your own history points the same way. MA crossover EMA 13/144, a Fibonacci-length pair, failed holdout on YM, RTY, GC, CL and 6E. Entry mechanics, such as the wick-entry bias, have repeatedly mattered more than the indicator.

## Hindsight pivots and intrabar fills inflate win rates by 19 to 34 points

The biggest measured pitfall is repainting. A pre-registered study used McNemar's paired test across BTC, EURUSD and ES1! on 30-minute bars ([TradingView NkmqfEAK](https://th.tradingview.com/script/NkmqfEAK-Repainting-Statistics-Displayed-vs-Tradeable-Win-Rate/)):

| Entry assumption | Win rate |
|---|---|
| Signal taken at the pivot bar (as drawn on the chart) | about 68% |
| Same signal taken at the confirmation bar (tradeable) | about 50% |
| Drawn version on **random bars** | **75.8%** |
| Tradeable version on random bars | 50.0% |

That is a premium of **18.9 points**. Filling at the exact swing price pushed the premium to **+34.2 points**. The hindsight premium also grows with pivot depth, from +13.1 points at 2 bars to +34.5 points at 10 bars.

Every Fibonacci engine sits on a swing detector. The same bug therefore enters through every one of these doors:

| Leak | How it happens |
|---|---|
| Pivot drawn too early | An N-bar pivot is used at the pivot bar instead of R bars later |
| Mutable zigzag leg | The fib is drawn off a zigzag's last leg, which is still redrawn |
| Centered pandas windows | Symmetric rolling windows such as smc's `swing_length` look forward |
| Forming higher-timeframe bar | A higher-timeframe swing is pulled in before its bar closes |
| Unfinished session anchor | A session anchor is used before its window ends: overnight high/low before 09:29:59, the OR before minute N closes, prior-day pivots before the session settles |

The second pitfall is execution geometry on 1-minute bars:

- **Same-bar ambiguity.** A limit at 0.618 and a stop under 0.786 can both trade within one bar, and OHLC cannot say which came first. The harmonic script resolves this stop-first.
- **Swing-extension bars.** A bar can both extend the swing (which moves the grid) and touch the old grid's level.
- **Touch vs fill.** A level that is touched is not necessarily filled. A resting limit in a queue may need the price to trade through it.
- **Gaps.** A gap through a level produces a fill at the open, not at the level.

Your NR and BB-KC wick-entry work showed that 1-minute settling killed ES #5 and RTY #11 and halved NQ #29. Fibonacci limit entries are the same mechanism. Costs matter at the R-multiples these strategies use. The Two-Bar futures script models $2.50 per contract ([TradingView](https://de.tradingview.com/script/NP615SiK-Two-Bar-Fib-Retrace-Strategy-Futures/)), and NexusFi warns about NQ stop slippage that short backtests miss ([NexusFi](https://nexusfi.com/showthread.php?p=864563)).

The third pitfall is statistical. Each Fibonacci knob multiplies the configurations: level set, tolerance, confluence distance, extension target and pattern tolerance. Batchelor and Ramyar's core point is that "significant" Fibonacci ratios appear at exactly the chance rate once you count the tests.

## An ablation design for seven futures on 1-minute bars

The design has four stages. Stage 0 asks the cheapest decisive question first. The later stages build a single modular pullback engine that every preset configures, so that presets and controls share identical code paths. All times are ET. The session follows your Topstep convention (18:00 to 16:10, flat by 16:10), and 2025–2026 stays a sealed holdout as in prior funnels.

### Stage 0: a level-reaction census before any P&L

For every causally confirmed leg on each market (using each swing detector below), record:

- the deepest retracement depth reached before the leg is exceeded or invalidated, as a fraction of the leg;
- the "reaction rate" at each candidate ratio: the share of first touches that reverse by ≥ 1R of a fixed ATR unit before the price goes 0.25 leg further.

Then compare the depth histogram and reaction rates at {0.382, 0.5, 0.618, 0.786} against 0.05-spaced neighbours and ≥ 20 seeded random ratio sets. Each set is the same size as the Fibonacci set, drawn uniform on [0.2, 0.8] and spaced at least two tolerances apart. Use the verdict rule from the published Fibonacci-vs-random script: "not special" if ≥ 10% of random sets match or beat Fibonacci, "ahead" if < 5% do ([TradingView MV9tTaED](https://pl.tradingview.com/script/MV9tTaED-Fibonacci-vs-Random-Ratios-Where-Pullbacks-Actually-Stop/)).

This replicates Merrill and Batchelor-Ramyar on intraday futures in a few minutes of compute. If no ratio stands out on any market, say so up front. The later stages then become a test of pullback mechanics, not of Fibonacci.

### Stage 1: the core pullback engine and its dimensions

| Dimension | Candidate values | Notes |
|---|---|---|
| Bar timeframe for swings | 1m, 5m, 15m, 60m (resampled from 1m, closed bars only) | Execution and fills always on 1m |
| Swing detector | N-bar pivot L=R ∈ {3, 5, 10, 20}; Williams fractal (2/2); ZigZag reversal ∈ {2, 3, 5}×ATR(14); Donchian(N) extremes frozen on a break | Level registered only at the confirmation bar |
| Session anchors | Prior RTH day (09:30–16:00); Globex overnight 18:00–09:29; OR {5, 15, 30, 60} min; London 02:00–05:00; Asian 20:00–00:00; CBDR 14:00–20:00 | Direction = which extreme printed last, or the sign of close − open |
| Leg filters | Min leg ≥ {2, 3, 5, 10}×ATR(14); leg must break the prior swing (BOS by close vs wick); max leg age {N bars, same session} | Without a min-size rule, micro-swings dominate |
| Wick vs body anchors | Wick extremes (default) vs candle closes | |
| Trend gate | None; close vs EMA200; EMA50 > EMA200; 60m close vs EMA50; ADX(14) > {15, 20, 25}; session VWAP side; leg direction only | Gurrib found the MA filter hurt |
| Entry level | 0.382, 0.5, 0.618, 0.65, 0.705, 0.786, 0.886; bands GP 0.618–0.65, OTE 0.62–0.79, DiNapoli 0.382–0.618 | Always paired with placebos (below) |
| Scale-in | Single entry; thirds at 0.5/0.618/0.786 with a shared stop | |
| Entry trigger | Limit at level (fill requires 1-tick trade-through); touch-fill (reported only as an upper bound); close back beyond level; engulfing (body engulfs prior body); pin bar (wick ≥ 2× body, close in outer third); stochastic(14,3) cross from < 20; 1m BOS (close beyond last fractal) inside zone | |
| Order expiry | Cancel if unfilled within {3, 10, 20, 60} bars; cancel on a close beyond 0.786 or 1.0; re-anchor vs cancel on a new extreme | Re-anchoring must be causal |
| Confluence | None; ≥ {2, 3} fib levels from the last K legs within 0.1×ATR; level within {0.05, 0.1, 0.25}×ATR of session VWAP, AVWAP from the leg origin, PDH/PDL/PDC, ONH/ONL, IB edge, round number (ES/NQ 25/50/100 pts, GC 10, CL 1.00); 3-bar FVG inside band | Each tolerance counts toward the multiple-testing total |
| Stop | Beyond next deeper fib (0.786 for a 0.618 entry; 1.0 for 0.786); beyond leg origin; beyond 0.618 (DiNapoli); entry ∓ {1, 1.5, 2}×ATR(14); trigger-bar extreme; buffer {0, 2 ticks, 0.1×ATR} | Separates level effects from stop width |
| Target | Swing extreme (0%); 1.272; 1.618; 2.0; 2.618 (2-point); DiNapoli COP/OP/XOP (3-point from C); ICT −0.27/−0.62/−1/−2; fixed R ∈ {1, 1.5, 2, 3} | Fix the extension convention in code |
| Management | All-in; 50% at T1 rest at T2; thirds at 1.272/1.618/2.618; breakeven after T1 or +1R; trail by prior fib level, {2, 3}×ATR chandelier, EMA21/34 | |
| Time exits | {8, 13, 21, 34} bars vs {10, 15, 25, 30} bars; flat 16:10 | Fibonacci bar counts get a built-in null |
| Time-of-day window | 09:30–11:30 (index); 08:20–11:00 (GC/CL); 02:00–05:00 and 08:00–11:00 (6E/GC); ICT NY AM 08:30–11:00; Silver Bullet 10:00–11:00; full session | |
| News blackout | None; ±{5, 15} min around 08:30, 10:00, CL Wed 10:30 EIA, 14:00 FOMC | |

A full factorial is far too large. Run it in two passes. First, sweep the level-independent dimensions (detector, leg filter, trend gate, trigger, stop family, target family, window) with the entry level fixed to a pooled Fibonacci band. Then, for the top-k engine configurations by validation, swap in every Fibonacci level, every placebo level and every random set, using otherwise identical code. That second pass is the actual test of Fibonacci.

### Named presets

| Preset | Anchor and gate | Entry | Stop | Target and management |
|---|---|---|---|---|
| Classic pullback | ZigZag 3×ATR leg ≥ 3×ATR, close > EMA200 (longs) | Limit 0.618 | Beyond 0.786 | 1.272 partial, 1.618 rest; flat 16:10 |
| DiNapoli Single Penetration | Fresh thrust leg, trend by 25×5 DMA (verify), F38/F61 only | Limit 0.382 | Beyond 0.618 | COP partial, OP/XOP runner |
| DiNapoli confluence | Overlapping F38/F61 from ≥ 2 reactions within 0.1×ATR | Limit at cluster | Beyond cluster + buffer | COP/OP |
| Golden pocket | Latest confirmed leg, no sweep requirement | Limit 0.618–0.65 | Beyond 0.786 | Swing extreme, then 1.272 |
| ICT OTE | Sweep of Asian/London/ONH/ONL or PDH/PDL (trade beyond, close back within M bars), then 1m/5m MSS by close; NY AM window | Limit 0.705, or 1m BOS in 0.62–0.79 | Beyond sweep extreme + 2 ticks | −0.27 partial, −1 / −2 to −2.5 of manipulation leg, −4 runner |
| ICT OTE + FVG | Same, requiring a 3-bar FVG overlapping the band | Limit at the FVG edge inside the band | Same | Same |
| Overnight fib | Globex 18:00–09:29 leg, direction = last-printed extreme | 0.618 limit 09:30–11:30 | Beyond overnight origin | ONH/ONL, then 1.272 |
| GC London impulse | London 02:00–05:00 impulse leg | 0.5–0.618 in 08:20–11:00 | Beyond 0.786 | 1.272 / 1.618 |
| Fib ORB breakout | OR {15, 30} min | Close beyond OR edge | OR 0.5 or opposite edge | 1.272 / 1.618 × OR height vs 2R; BE at 1R |
| Fib ORB fade | OR {15, 30} min | Fade first touch of 1.272 / 1.618 × OR | Beyond the next multiple | OR midpoint |
| Fibonacci pivots fade | Prior RTH H/L/C (and an ETH variant, never mixed) | Fade first touch of R1/S1, 09:30–11:30 | Beyond R2/S2 | PP |
| Fibonacci pivots breakout | Same | Close beyond R1/S1 | Back inside PP | R2/S2, then R3/S3 |
| Two-bar impulse | Two strong same-direction 5m bars (body ≥ 50% of range, bar-2 volume > bar-1), VWAP side | 0.5–0.618 of bar 2 | 1 tick beyond bar-2 wick | 1R–2R |
| Elliott wave-2 | Impulse leg (wave 1), pullback not breaching origin | 0.5–0.618 | Wave-1 origin | 1.618 × wave 1 from wave-2 low |
| Harmonics (pooled) | N-bar pivots, Carney ratios ±0.02, PRZ overlap rule | First touch of PRZ, closed bar | 1×ATR beyond PRZ (Bat 1.13 XA, Gartley X) | 0.382 / 0.618 of AD; 50-bar expiry |
| AB=CD | C 0.618–0.786 of AB; D at 1.272–1.618 BC or CD = AB | At D | Beyond D | C, then A |

Pool harmonics across patterns, and add AB=CD. Even on 1m data, single-pattern counts will be too small for the funnel.

### Required controls

Every Fibonacci constant gets a matched null run through the identical pipeline, and a configuration survives only if it beats its nulls, not just zero:

| Fibonacci constant | Matched null |
|---|---|
| Entry levels {0.382, 0.5, 0.618, 0.705, 0.786} | Placebo {0.45, 0.55, 0.66, 0.70, 0.73} plus ≥ 20 seeded random sets on [0.2, 0.8], reported as a percentile rank |
| Extensions {1.272, 1.618} | {1.2, 1.5} |
| Bar counts {8, 13, 21, 34} | {10, 15, 25, 30} |
| Fibonacci MA lengths | {10, 20, 50} |
| Pivot multipliers {0.382, 0.618, 1.0} | Floor and Camarilla pivots, plus {0.33, 0.5, 0.75} |

Four structural baselines carry the most weight:

- **ATR-depth pullback.** Same leg, same trigger, same stop and target rule, but the entry is placed at a pullback of k×ATR from the extreme, with k chosen to match the entry-depth distribution of the Fibonacci version. This tests whether expressing depth as a fraction of the leg adds anything over generic depth.
- **Trigger-only.** Enter on the same confirmation trigger anywhere in the pullback, with no level.
- **Random-entry-in-state.** Enter at random bars while the same leg and pullback state holds. This isolates "buy the pullback in a trend" drift.
- **Shuffled data for harmonics.** Rerun the detector on shuffled or random-pivot series.

Stops and targets must be defined relative to each placebo's own level, or relative to the leg, so that level choice is not confounded with reward-to-risk. Report profit factor alongside Sharpe for every row. Apply your luck percentile (≥ 95%) or a deflated Sharpe across the whole grid before touching holdout. For pivot fades, check correlation with your mean-reversion and noise-band book. For ICT OTE, check overlap with the failed NY-open sweep picks, since the sweep layer is already tested and only the fib entry and SD targets are new.

### Lookahead and fill guards to hard-code

| Area | Guard |
|---|---|
| Swing timing | Every swing becomes visible only at its confirmation bar (pivot bar + R, the zigzag reversal bar, a closed higher-timeframe bar). Anchors are frozen when confirmed. A leg may extend only through a causal rule: a new extreme before entry rebuilds the grid at that bar and cancels or replaces the order. |
| Session anchors | Session anchors are usable only after their window closes. Pivots use the settled prior session under one fixed RTH or ETH definition. |
| Limit fills | A limit fills only when the 1m low trades at least 1 tick through the level (longs). A gap through the level fills at the open. Touch-fill results appear only as a labelled upper bound. |
| Same-bar ambiguity | If the entry and the stop, or the stop and the target, fall on the same 1m bar, count the worse outcome, or settle it from finer data. Apply the same rule to the bar that both extends the swing and touches the old grid. |
| Price data | Use back-adjusted continuous contracts for ratios: additive adjustment preserves differences, so retracement levels are unaffected. Use unadjusted prices for round-number and pivot confluence. |
| Costs | Charge commission plus at least 1 tick of slippage per side, and extra stop slippage on NQ and CL. |
| Self-audit | Log the bar on which each anchor became known. Assert that it is at or before the signal bar. Rerun a sample of configurations on shuffled bars, where a correct pipeline should show about 50% win rate and PF ≈ 1 net of nothing. |

## Conclusion

The literature does not say Fibonacci strategies cannot make money. It says the number 0.618 has never been shown to earn its keep. That turns the ablation from "find the best Fibonacci strategy" into a decomposition: what share of any surviving result comes from the anchor (consensus session legs vs zigzag), the gate, the trigger, and the exit geometry, and what share is left for the ratio once matched placebos and the ATR-depth baseline take theirs. A plausible outcome, given the prior evidence and your own funnel history, is that a few "Fibonacci" presets survive validation, their placebo-ratio twins survive equally well, and the real finding is a pullback or opening-range mechanic you can then trade with any round number. That is still a useful result.

The one hypothesis worth hoping for is the self-fulfilling one. If Fibonacci reactions exist at all on ES, NQ or GC, they should appear only on consensus anchors (the overnight leg at 09:30, prior-day pivots, the opening range) and vanish on arbitrary zigzag settings. A pattern of "Fibonacci beats placebo on consensus anchors but not on idiosyncratic swings" would be the first evidence of a crowd-reflexive level effect on intraday futures. That pattern, not a single winning preset, is what to look for in the results.
