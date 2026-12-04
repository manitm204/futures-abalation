# Fibonacci Trading Tools: Theory, Ratios, Swing Detection and Evidence

Scope note: everything below is market-agnostic price geometry; nothing is specific to equities or FX except where flagged. Practitioner sources (TradingView scripts, LuxAlgo, ICT-education sites) are descriptive, not evidence. Several primary academic PDFs (ScienceDirect, SSRN, ResearchGate, core.ac.uk) returned HTTP 403 to fetch, so their findings come from abstracts/secondary summaries and are flagged as such.

## 1. What are retracement vs extension vs expansion vs projection (and fans, arcs, time zones, Fib pivots), and how is each computed?

### Takeaway
A retracement is a 2-point tool (swing A to swing B, levels inside the leg, measured back from B); extensions/expansions/projections place levels beyond the leg, but platform and author naming is inconsistent: the only stable distinction is 2-point (AB, levels beyond B, i.e. ratios > 1 or negative ratios on the retracement tool) vs 3-point (ABC, AB length projected from C). Fib pivot points are a separate session-based tool: classic floor pivot P plus/minus Fib multiples of the prior period's range.

### Cited Findings
- Retracement construction: take two extreme points, divide the vertical distance by Fibonacci ratios; 0% is the start of the retracement (the latest extreme) and 100% is a full return to the pre-move price; horizontal lines at the levels are treated as support/resistance. — [Wikipedia: Fibonacci retracement](https://en.wikipedia.org/wiki/Fibonacci_retracement)
- Retracements are based on "the prior move": a correction retraces part of a prior advance, a bounce retraces part of a prior decline; StockCharts treats levels as "alert zones", not hard reversal points, and wants confirmation (candles, momentum, volume). — [StockCharts ChartSchool: Fibonacci Retracements](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-annotation-tools/fibonacci-retracements)
- Terminology conflict: one TradingView guide says "expansion" is 3-point (ABC) and "extension" is 2-point (AB); Alchemy Markets reverses this and notes many people use extension/expansion/projection interchangeably; another source calls "projection" the only 3-point tool, which some software labels "expansion". — [TradingView idea (SaeedSajedi)](https://www.tradingview.com/chart/TSLA/6gSuaNsE-How-to-use-different-types-of-Fibonacci-in-TradingView/); [Alchemy Markets](https://alchemymarkets.com/education/indicators/fibonacci-extensions/); [narkive thread](https://investing.business.narkive.com/FeSTv7wU/what-s-the-difference-between-fib-extensions-vs-fib-projections)
- Robert Miner (High Probability Trading Strategy) uses an "alternate price projection" (APP, 3-point: AB length projected from C) and "external retracement" (ratios >1 of the last swing measured from its end); his own definitions were not directly fetchable. — [BabyPips forum on Miner's system](https://forums.babypips.com/t/understanding-robert-miner-system/70331)
- Consistent key extension levels across sources: 127%, 161.8%, 261.8%. — [Alchemy Markets](https://alchemymarkets.com/education/indicators/fibonacci-extensions/)
- ICT "standard deviation projections": the anchor range (A-to-B) is repeated in multiples beyond B; LuxAlgo stresses this is a measured-range extension, not a statistical standard deviation, and projections are not guaranteed to be hit. Levels: -0.27, -0.62, -1.0, -2.0, -2.5, -4.0 (some lists omit -0.27/-0.62). -1.0 is the "default target"; -0.27 a short-term internal target; -0.62 a measured-move continuation level. — [LuxAlgo: Standard-deviation projections](https://www.luxalgo.com/library/concept/standard-deviation-projections.md); [innercircletrader.net ICT Fibonacci levels](https://innercircletrader.net/tutorials/ict-fibonacci-levels/); [backtrex ICT SD projections](https://backtrex.com/en/blog/ict-standard-deviation-projection-price-targets); [backtrex ICT Fib settings](https://backtrex.com/en/blog/ict-fibonacci-settings-levels-complete-guide)
- Fibonacci pivot points: PP = (H + L + C)/3 of the prior period (not Fib-derived); R1/S1 = PP ± 0.382·(H−L), R2/S2 = PP ± 0.618·(H−L), R3/S3 = PP ± 1.000·(H−L). Worked example H=110, L=100, C=105 → PP 105, R1 108.82, S1 101.18, S2 98.82. Some implementations add 0.236 or 1.382 tiers. — [LuxAlgo: Fibonacci Pivots](https://www.luxalgo.com/library/concept/fibonacci-pivots.md); [TradingView script Fibonacci Pivot (Syed)](https://www.tradingview.com/script/KKIv6B1c-Fibonacci-Pivot-Syed); [WealthCharts formula](https://wealthcharts.crunch.help/en/indicator-formulas/pivot-points-fibonacci); [Babypips other pivot methods](https://www.babypips.com/learn/forex/other-pivot-point-calculation-methods)
- Fib arcs (MT5 definition): trendline trough→peak; three arcs centred on the second extreme crossing the trendline at 38.2%, 50%, 61.8%; usually combined with fans, S/R read at intersections. — [MetaTrader 5 help: Fibonacci Arcs](https://www.metatrader5.com/en/terminal/help/objects/fibo/fibo_arcs.md)
- Fib fans: rays from the start extreme through the Fibonacci-percentage retracement prices at the second extreme's bar. Fib time zones: vertical lines at Fibonacci bar counts 1, 2, 3, 5, 8, 13, 21, 34... from a significant high/low. — [Britannica Money](https://britannica.com/money/fibonacci-trading-strategies); [MT5 help: Fibonacci Time Zones](https://www.metatrader5.com/en/terminal/help/objects/fibo/fibo_timezones.md)
- LuxAlgo caveat: fan rays/arcs sit at a different price on every bar, and arcs/circles depend on the chart's aspect ratio (price-per-bar scaling). — [LuxAlgo: Fib geometry tools](https://www.luxalgo.com/library/concept/fib-geometry-tools/)

### Inferences
- Coding formulas (standard arithmetic, consistent with sources above). Let leg from A (start) to B (end), R = B − A (signed).
  - Retracement level r: L(r) = B − r·R. (Up-leg A=low, B=high: L = H − r·(H−L).) r in {0.236, 0.382, 0.5, 0.618, 0.65, 0.705, 0.786, 0.886}.
  - 2-point extension / "external retracement" (r > 1 on the same tool): L(r) = B − r·R puts 1.272/1.618 beyond A (a deeper-than-100% retracement, i.e. a target in the *reversal* direction). Negative r (ICT -0.27, -0.62, -1, -2) gives L = B + |r|·R, i.e. targets *beyond B in the trend direction*. Coders must pick the sign convention explicitly; TradingView's Fib retracement tool with "reverse" toggled flips 0 and 1.
  - 3-point projection/expansion (ABC): L(k) = C + k·(B − A), k in {0.618, 1.0, 1.272, 1.618, 2.618}.
  - Fib pivots: as above, daily (or weekly) H/L/C. For futures, "prior period" must be defined (RTH vs full Globex session); this materially changes H/L/C.
- Fans, arcs, and time zones are aspect-ratio / bar-index dependent; on futures with session gaps and irregular bar counts (e.g., 23h Globex, holidays), time zones and arcs are poorly defined unless built in bar-index space. They are low-priority for a backtest.

### Gaps
- Miner's exact definitions of "expansion" vs "projection" (primary book not fetched).
- No authoritative standard for which pivot-period H/L/C (RTH vs ETH) futures traders use for Fib pivots.

## 2. Which ratios are used, by which school, and why?

### Takeaway
Core: 0.382, 0.5, 0.618 (and 0.236, 0.786). Derived/school-specific: golden pocket 0.618–0.65 (crypto/general), ICT OTE 0.62–0.79 with 0.705 midline, harmonics 0.786/0.886/1.13/1.27/1.618/2.24/2.618/3.618, ICT targets -0.27/-0.62/-1/-2/-2.5/-4. 0.5 is not a Fibonacci ratio (Dow Theory half-retracement).

### Cited Findings
- Derivation: 0.618 = F(n)/F(n+1) (13/21); 0.382 = F(n)/F(n+2) (13/34); 0.236 = F(n)/F(n+3) (13/55); 1.618 = F(n)/F(n−1); 1 − 0.618 = 0.382. 50% is not from the sequence; attributed to Dow Theory's assertion that averages often retrace half their prior move. — [StockCharts ChartSchool](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-annotation-tools/fibonacci-retracements)
- StockCharts: the 38.2–61.8% zone is broad; 23.6% retracements occur but need quicker action; failed bounces at one level before another holds are common (PFE failed at 50%, held at 62%). — [StockCharts ChartSchool](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-annotation-tools/fibonacci-retracements)
- Golden pocket = 0.618–0.65, a general-purpose pullback zone; ICT OTE = 0.62–0.79, with 0.705 as a commonly added midline; OTE conventionally requires a prior liquidity sweep and structure shift, the golden pocket does not. ICT's 0.62/0.79 are rounded versions of classical 0.618/0.786. — [LuxAlgo: Optimal Trade Entry](https://www.luxalgo.com/library/concept/optimal-trade-entry/); [Pocket Option OTE](https://pocketoption.com/blog/en/knowledge-base/trading/optimal-trade-entry-ote-how-smart-money-traders-time-their-entry-on-the-pullback/); [innercircletrader.net OTE](https://innercircletrader.net/tutorials/ict-optimal-trade-entry-ote-pattern/)
- Harmonic ratios (Carney, The Harmonic Trader): Gartley D at 0.786 XA (B 0.618 XA, CD 1.13–1.618 of AB); Bat B 0.382–0.5 XA, D 0.886 XA, CD 1.618–2.618 AB; Butterfly B 0.786 XA, D 1.27 XA, CD 1.618–2.24 AB; Crab B 0.382–0.618 XA, D 1.618 XA, CD 2.618–3.618 AB; BC 0.382–0.886 AB in all. Bat attributed to Carney (2001); Fib levels on Gartley added by Carney. — [QuantInsti: Fibonacci numbers & harmonic patterns](https://blog.quantinsti.com/fibonacci-numbers-harmonic-patterns/); [TradingView harmonic script (LunqFX)](https://www.tradingview.com/script/6IDKt96R/)
- Conflict on Gartley origin: StockCharts says 1932; TradingView says the 1935 book did not discuss specific Fibonacci retracements. — [StockCharts: Harmonic patterns](https://chartschool.stockcharts.com/table-of-contents/trading-strategies-and-models/trading-strategies/harmonic-patterns); [TradingView blog: harmonic patterns](https://www.tradingview.com/blog/en/harmonic-patterns-134)
- Arthur Merrill (Filtered Waves, 1977) concluded no reliably standard retracement exists. — [Wikipedia](https://en.wikipedia.org/wiki/Fibonacci_retracement)

### Inferences
- Arithmetic (verifiable, not sourced): 0.786 ≈ √0.618, 0.886 ≈ √0.786 (≈ 0.618^(1/4)), 1.272 ≈ √1.618, 1.414 = √2, 2.618 = 1.618², 0.236 = 0.618³ ≈ 0.382·0.618. So "derived" ratios are powers/roots of φ; 0.65 and 0.705 have no Fibonacci derivation (0.705 ≈ midpoint of 0.62 and 0.79; 0.65 is a rounded band edge). For an ablation, treat ratio sets as hyperparameters and include non-Fib control ratios (e.g., 0.33, 0.45, 0.55, 0.70) to test whether Fib-ness matters.
- The ratio set is dense: {0.236, 0.382, 0.5, 0.618, 0.65, 0.705, 0.786, 0.886} covers ~65% of the 0–1 range when each level gets a modest tolerance band; "price reacted at a Fib level" is near-guaranteed by construction. Random-level controls are mandatory.

### Gaps
- Primary source for "golden pocket" origin (appears to be crypto-trading folklore; no originator found).
- No primary ICT documentation (ICT content is video-based); level lists come from third-party education sites.

## 3. What is the claimed rationale?

### Takeaway
Three claims: (a) natural/golden-ratio harmony (Elliott/Prechter lineage), (b) crowd psychology/self-fulfilling prophecy (enough traders and algos watch the same lines), (c) pullback depth proportional to the impulse. None is backed by evidence that Fib levels outperform arbitrary levels; Malkiel attributes apparent retracements to volatility alone.

### Cited Findings
- Retracement concept is embedded in Tirone levels, Gartley patterns, and the Elliott Wave Principle; StockCharts cites Prechter's Elliott Wave Principle on the Golden Ratio. — [Wikipedia](https://en.wikipedia.org/wiki/Fibonacci_retracement); [StockCharts](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-annotation-tools/fibonacci-retracements)
- Burton Malkiel (A Random Walk Down Wall Street) attributes the appearance of retracements to price volatility. — [Wikipedia](https://en.wikipedia.org/wiki/Fibonacci_retracement)
- Kempen (2016), "Fibonaccis Are Human (Made)", IFTA Journal, cited for the claim that the significance of the levels could not be confirmed by examining data — title suggests the self-fulfilling/human-made rationale. — [Wikipedia](https://en.wikipedia.org/wiki/Fibonacci_retracement) (paper itself not retrieved)
- A review paper on "Fibonacci Sequence and Stock Trading Psychology" exists framing the rationale as psychological. — [ResearchGate](https://www.researchgate.net/publication/403438773_Fibonacci_Sequence_and_Stock_Trading_Psychology_A_Retrospective_Review) (not read in full)

### Inferences
- If the edge is self-fulfilling, it should concentrate on the swings most traders would draw (obvious, recent, higher-timeframe, prior-day H/L legs) and in liquid, retail-heavy, chart-watched markets (NQ/ES/GC). This suggests testing "consensus" anchors (prior day/week legs, session legs) rather than idiosyncratic zigzag parameters.

### Gaps
- No quantitative evidence found on how many futures participants actually draw Fibs or from which anchors.

## 4. How are swing highs/lows defined objectively (algorithms, parameters, repainting)?

### Takeaway
All swing methods either (a) need future bars to confirm (N-bar pivots, fractals, zigzag) — no repainting if you only use the swing from its confirmation bar onward, but large lag — or (b) are causal by definition (prior day/week/session H/L, Donchian lookback H/L) but the "swing" may be mid-move. The single biggest backtest bug is using a pivot's level at the pivot bar instead of at its confirmation bar, and drawing Fibs off a zigzag's last (still-mutable) leg.

### Cited Findings
- N-bar pivot (TradingView ZigZag): pivot high = bar's high higher than the highest high over left bars and at least as high as the highest over right bars (asymmetric tie rule); "Pivot legs" input = total confirmation bars, split floor(n/2) left/right. Reversal: an opposite-direction pivot becomes a new zigzag point only if the move from the last point ≥ the deviation %; a more extreme same-direction pivot replaces the last point; otherwise ignored. — [TradingView Help: Zig Zag](https://www.tradingview.com/support/solutions/43000591664-zig-zag/)
- TradingView ZigZag repaint/lag: lag depends on Pivot legs; the indicator "removes or redraws the latest line if subsequent price action invalidates its pivot points"; optional projected pivots on realtime bars change every bar. — [TradingView Help: Zig Zag](https://www.tradingview.com/support/solutions/43000591664-zig-zag/)
- Community Auto-Fib scripts all anchor on zigzag pivots with two knobs: deviation (min move to register a new pivot; higher = fewer pivots) and depth (min bars between pivots). "Cap's Dual Auto Fib" defaults: deviation 2, depth 10. DGT's Auto PitchFan/Fib/ZigZag uses deviation as an ATR multiple (default 3) with depth 11. ZigZag++ confirms pivots when "Deviation" ticks are crossed and the last cross is more than "Backstep" candles ago (MT4 ZigZag: Depth/Deviation/Backstep). — [Fib Retracement (AUTO)](https://www.tradingview.com/script/HdVXYTjV-Fib-Retracement-AUTO); [Cap's Dual Auto Fib](https://in.tradingview.com/script/4aTOhLkL-Cap-s-Dual-Auto-Fib-Retracement); [DGT Auto PitchFan/Fib/ZigZag](https://ar.tradingview.com/scripts/pitchfan); [ZigZag++ Fibonacci](https://www.tradingview.com/script/SDSUbcya-ZigZag-Fibonacci)
- Williams fractal: 5-bar pattern, centre bar high (low) strictly above (below) the two bars on each side; ties handled differently across implementations. Fixed once the two right-hand bars close (no repaint if coded properly), but always lagging by 2 bars; provisional before that. — [TradingView Help: Williams Fractal](https://in.tradingview.com/support/solutions/43000591663-williams-fractal/); [LuxAlgo: Williams Fractal](https://www.luxalgo.com/library/concept/williams-fractal/); [MT5 help: Fractals](https://www.metatrader5.com/en/terminal/help/indicators/bw_indicators/fractals)
- Python `smartmoneyconcepts` (joshyattridge): `swing_highs_lows(ohlc, swing_length=50)` marks a swing high when the high is the highest of `swing_length` candles before AND after — i.e., uses future bars (look-ahead in a vectorised backtest unless shifted by swing_length). `bos_choch(ohlc, swing_highs_lows, close_break=True)` — structure break on close (True) or wick (False), returns BOS/CHOCH/Level/BrokenIndex. `retracements(...)` returns Direction, CurrentRetracement%, DeepestRetracement%. `previous_high_low(ohlc, time_frame="1D")` returns PreviousHigh/Low and BrokenHigh/BrokenLow flags for 15m/1H/4H/1D/1W/1M. — [smart-money-concepts README](https://raw.githubusercontent.com/joshyattridge/smart-money-concepts/master/README.md)
- Tsinaslanidis et al. built an algorithmic Fib S/R identification with zones specifically to remove the subjectivity of hand-drawn levels. — [ScienceDirect abstract](https://www.sciencedirect.com/science/article/abs/pii/S0957417421012495) (summary via search; full text 403)

### Inferences
- Catalogue for coding (parameters + look-ahead status):
  1. N-bar pivot (left L, right R; Pine `ta.pivothigh(L,R)` returns the value R bars late): known only at bar t+R. Safe if level is registered at t+R. Typical L=R in 2..20.
  2. Williams fractal = N-bar pivot with L=R=2.
  3. ZigZag % (deviation d% e.g. 0.1–1% intraday futures, 2–5% daily) or ATR-multiple (k·ATR(n), k 2–3) or fixed ticks/points (e.g., NQ 50 pts): the last leg's end point is mutable until an opposite reversal of size d confirms it. Causal implementation: a swing high is confirmed at the first bar where price has fallen d below the running max since the last confirmed low; anchor = that running max, available only from the confirmation bar. ATR/point thresholds suit futures better than % because instrument price levels differ widely (NQ ~20k vs 6E ~1.1).
  4. Donchian/lookback H/L (highest high & lowest low over N bars, order of their occurrence defines direction): fully causal, but the anchor end moves every new extreme (that's not repaint, but the Fib grid shifts each bar; freeze it on some event).
  5. Prior-day/week/session H/L (RTH, Globex, Asia/London/NY sessions): fully causal after the period closes; direction ambiguous — use which extreme printed later in the period. Most "consensus"-like anchors for futures.
  6. Market-structure break (BOS/CHoCH): anchor the impulse leg from the swing low that preceded a close (or wick) beyond the prior swing high, to the high made after the break; confirmed only when price closes back and/or a swing high pivot confirms — inherits the pivot lag plus a "break" condition. Close vs wick break is a parameter (smc `close_break`).
- Repainting pitfalls summary: (i) pivots shown at the pivot bar but usable only R bars later; (ii) zigzag last leg redrawn; (iii) "highest of N before AND after" in pandas uses future data; (iv) higher-timeframe swings via `request.security` without `lookahead_off`/offset leak the forming HTF bar; (v) intrabar ordering: on a bar that both makes a new swing extreme and touches a Fib level of the old leg, OHLC can't tell which came first — resolve with 1-minute data (cf. the project's earlier wick-entry both-edges bias finding).

### Gaps
- Pine v5 reference page for `ta.pivothigh` did not render via fetch; the "returns R bars late" behaviour is stated from general Pine knowledge, consistent with the TradingView ZigZag help page's confirmation description.
- No source found giving canonical zigzag thresholds specific to ES/NQ/YM/RTY/GC/CL/6E.

## 5. How do practitioners pick which swing to anchor, and wick vs close?

### Takeaway
Discretionary consensus: the most recent clear impulse leg, ideally one that broke structure (ICT: after a liquidity sweep + market structure shift), often on a higher timeframe; wicks (extreme highs/lows) are the default anchors; closes are used mainly for confirming breaks. Auto tools default to the latest confirmed zigzag leg.

### Cited Findings
- ICT OTE: drawn on the impulse leg after a liquidity sweep and structure shift; golden-pocket traders use any pullback leg. — [LuxAlgo OTE](https://www.luxalgo.com/library/concept/optimal-trade-entry/)
- Auto-Fib scripts anchor on the most recent zigzag pivot pair and offer a "reverse" switch to measure high→low or low→high; some (Cap's Dual) draw both directions simultaneously. — [Fib Retracement (AUTO)](https://www.tradingview.com/script/HdVXYTjV-Fib-Retracement-AUTO); [Cap's Dual Auto Fib](https://in.tradingview.com/script/4aTOhLkL-Cap-s-Dual-Auto-Fib-Retracement)
- ICT -2.0 projection often said to align with prior session highs/lows (multi-anchor confluence). — [innercircletrader.net](https://innercircletrader.net/tutorials/ict-fibonacci-levels/)
- The smc library distinguishes structure breaks by close (default) vs wick. — [smart-money-concepts README](https://raw.githubusercontent.com/joshyattridge/smart-money-concepts/master/README.md)
- StockCharts gives no swing-selection rule beyond "the prior move". — [StockCharts](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-annotation-tools/fibonacci-retracements)

### Inferences
- Anchor selection rules to ablate: latest confirmed zigzag leg; largest leg in last N bars; leg that produced a BOS; HTF leg (e.g., daily/4h) applied to intraday entries; prior RTH day leg; overnight (Globex) leg applied at 09:30. Wick vs body anchors and close vs wick "break" should each be a flag. Leg invalidation rule needed: retracement beyond 1.0 (or beyond 0.886/0.786 for OTE) kills the grid.

### Gaps
- No empirical study compares anchor-selection rules against each other.

## 6. What "hit"/tolerance/zone definitions are used?

### Takeaway
Practitioners use: exact touch (wick through or to the level), zone between two levels (golden pocket 0.618–0.65, OTE 0.62–0.79, 0.382–0.618), and ± buffer; academic work uses zones of varying width around each level and finds wider zones simply increase bounce probability without Fib-specific edge.

### Cited Findings
- Tsinaslanidis et al. construct zones around Fib levels; wider zones show higher probability of price bounces, but bounce behaviour on Fib zones is not statistically different from non-Fib zones. — [ScienceDirect abstract](https://www.sciencedirect.com/science/article/abs/pii/S0957417421012495) (via search summary)
- Band zones: golden pocket 0.618–0.65; OTE band 0.62–0.79 (entry anywhere in band, or limit at 0.705). — [LuxAlgo OTE](https://www.luxalgo.com/library/concept/optimal-trade-entry/)
- StockCharts treats levels as alert zones requiring confirmation, not exact prices. — [StockCharts](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-annotation-tools/fibonacci-retracements)

### Inferences
- Coding options: (a) limit order at level (fill if low ≤ level, conservatively require trade-through by 1 tick for futures); (b) touch + confirm (close back above level / rejection candle / 1-min structure shift); (c) zone ±k·ATR (k 0.05–0.25) or ±n ticks; (d) band between two ratios. Tolerance must be scaled by leg size or ATR so it's comparable across ES/NQ/GC/CL/6E tick sizes. Always compare with identical tolerance on random/non-Fib ratios.

### Gaps
- No source gave standard tick tolerances practitioners use on futures.

## 7. Academic / empirical evidence: do Fib levels beat random levels?

### Takeaway
The most rigorous test (Tsinaslanidis, Guijarro & Voukelatos 2022, three equity markets) finds Fib zones behave no differently from non-Fib zones and generate no abnormal profits; Merrill (1977) found 38/50/62% retracements no more frequent than any other value; Kempen (2016) could not confirm significance. One SSRN paper (Shanaev & Gibson 2022) reports significant Fama-French alpha from an S&P 500 Fib support/resistance stock strategy (cross-sectional equities, not futures). No futures-specific rigorous study was found.

### Cited Findings
- Tsinaslanidis, Guijarro, Voukelatos, "Automatic identification and evaluation of Fibonacci retracements: Empirical evidence from three equity markets", Expert Systems with Applications 187, 115893 (2022): algorithmic Fib S/R zones; positive relation between zone width and bounce probability; price behaviour on Fib vs non-Fib zones not statistically different; trading the zones "fails to produce abnormal profits, irrespective of the zones' width". — [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0957417421012495); [ResearchGate listing](https://www.researchgate.net/publication/354702159_Automatic_identification_and_evaluation_of_Fibonacci_retracements_Empirical_evidence_from_three_equity_markets) (both 403 on fetch; findings from search abstract summaries)
- Shanaev & Gibson, "Can Returns Breed Like Rabbits? Econometric Tests for Fibonacci Retracements" (SSRN 4212430, 2022): buying S&P 500 stocks near Fib support / selling near resistance yields positive, statistically significant alpha in Fama-French multi-factor models, not explained by calendar anomalies or return reversals. — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4212430) (403 on fetch; claim from search abstract summary, unverified)
- Merrill (1977, Filtered Waves): backtests across thousands of stocks found 38%, 50%, 62% retracements no likelier than any other retracement value; "no reliably standard retracement exists". Kempen (2016, IFTA Journal, "Fibonaccis Are Human (Made)"): significance could not be confirmed. — [Wikipedia](https://en.wikipedia.org/wiki/Fibonacci_retracement) (secondary)
- Schaeffer's (2020, practitioner): S&P 500 ≥20% declines since 1950 — forward returns after reaching Fib retracement levels were not clearly different from typical recovery returns. — [Schaeffer's Research](https://schaeffersresearch.com/content/analysis/2020/05/13/fibonacci-levels-and-a-silver-lining-for-stocks)
- Smaller emerging-market studies (Pakistan, India NSE): only a minority of S/R levels matched Fib levels (e.g., 24 of 66 resistance levels, 36%, in one PSX study); no random benchmark. — [ResearchGate: PSX study (Asad)](https://www.researchgate.net/publication/331547753_Do_Predictive_Power_of_Fibonacci_Retracements_Help_the_Investor_to_Predict_Future_A_Study_of_Pakistan_Stock_Exchange_Muzaffar_Asad); [Academia.edu NSE study](https://www.academia.edu/116396432/STUDY_OF_NATIONAL_STOCK_EXCHANGE_WITH_FIBONACCI_RETRACEMENT)
- 2006 Annals of Economics and Finance "A computational exploration of the efficacy of Fibonacci sequences in technical analysis and trading": exploratory; reports some predictive utility when Fib sequences are used as filters in automated systems (not a rigorous random-level test). — [AEF PDF](http://aeconf.com/articles/may2006/aef070109.pdf) (fetch failed; via search summary); [ResearchGate](https://www.researchgate.net/publication/27827147_A_computational_exploration_of_the_efficacy_of_Fibonacci_Sequences_in_Technical_analysis_and_trading)
- HKUST student project: Fib-retracement trading underperformed passive. — [HKUST PDF](https://cse.hkust.edu.hk/~rossiter/independent_studies_projects/fibonacci_trading/fibonacci_trading.pdf) (via search summary)
- Related (not read; authors not verified here): an empirical study identifying and evaluating generic horizontal S/R levels on US stocks exists and is a useful non-Fib benchmark methodology. — [ResearchGate: Identifying and evaluating horizontal S/R levels](https://www.researchgate.net/publication/233852842_Identifying_and_evaluating_horizontal_support_and_resistance_levels_An_empirical_study_on_US_stock_markets)

### Inferences
- Prior is strongly against a Fib-specific edge; any futures backtest must include (1) random-ratio controls with identical tolerance, (2) the same entry logic at non-Fib ratios, (3) holdout. If something works, it's likely the pullback-in-trend / structure logic, not the ratio — consistent with this project's past results where entry mechanics (e.g., wick-entry bias) dominated.
- Shanaev & Gibson's result is cross-sectional equities with factor-model alpha; not directly transferable to single-instrument futures timing.

### Gaps
- No peer-reviewed study on Fib retracements in index/commodity/FX futures intraday was found.
- Full texts of Tsinaslanidis et al., Shanaev & Gibson, and Kempen could not be retrieved (403/blocked) — sample periods, swing algorithm parameters and zone widths are unknown from these notes.
