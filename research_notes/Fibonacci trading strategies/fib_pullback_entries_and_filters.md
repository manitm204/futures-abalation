# Fibonacci Retracement Pullback Entries and the Filters Layered on Them

Scope: the "buy the pullback to a Fib level in an uptrend / sell the rally in a downtrend" family. Each element is written so it can become an ablation toggle. **[MECH]** = can be coded directly; **[DISC]** = discretionary in the source, needs an operational definition; **[UNVERIFIED]** = from general knowledge, no source fetched in this session.

Overall caveat: almost every source found is a practitioner blog, a vendor article, or an unverified community TradingView script. I found **no credible independent futures backtest showing a profitable Fib-pullback system**. The independent evidence I found leans negative (see Q1 Cited Findings and Q5 Gaps).

---

## Q1. Trend filters (MA, ADX, HTF trend, structure, Supertrend, Ichimoku): which are most common?

### Takeaway
The most common trend gates are (a) price above/below a 200 EMA/SMA, (b) a 50/200 MA stack, (c) market structure ("impulse that broke structure"; ICT and DiNapoli "thrust"), and (d) an ADX floor (about 15 to 25). The VWAP side (longs above, shorts below) is the usual intraday ES/NQ gate. In the sources found, Supertrend and Ichimoku show up only as fringe options in scripts, with no documented rule set.

### Cited Findings
- 200 EMA gate: "if the price is above the 200 EMA, we consider it an uptrend and allow long trades" (community script; its entries are 1.618-extension breakouts, not pullbacks). [MECH] — [TradingView AutoFib Breakout Strategy](https://pl.tradingview.com/script/jQ1AzxPt-AutoFib-Breakout-Strategy-for-Uptrend-Assets/)
- An EMA + ADX + Fib script requires entries in the EMA trend direction and treats ADX above a threshold as a strong trend. Another script ("EMA Fibonacci Scaling Pullback") loosened its filters to RSI > 45 and ADX > 15 to raise trade count, and uses ATR stops with partial exits. [MECH] — [TradingView EMA Fibonacci Scaling Pullback](https://www.tradingview.com/script/VTjnZRAe/); [TradingView Fibonacci EMA RSI Engine](https://www.tradingview.com/script/kAxdwaH5-Fibonacci-EMA-RSI-Engine-StrixEDGE/)
- EMA 50 vs EMA 200 stack is used to allow longs only in an uptrend. I found no standard EMA rule across sources. — [TradingView script EbAcK7HY](https://www.tradingview.com/script/EbAcK7HY/)
- Carolyn Boroden "Royal Setup" (attributed by a commentator, not confirmed from her own material): a Fib setup on the buy side with price above both the 50 and 200 SMA. [MECH] — [TradingMarkets / Boroden coverage](https://tradingmarkets.com/?p=661586)
- ICT OTE trend gate is market structure: the leg must be "an impulse leg: a displacement that breaks structure in the intended direction". No numeric displacement threshold or swing lookback is given. [DISC, needs a definition] — [LuxAlgo: Optimal Trade Entry](https://www.luxalgo.com/library/concept/optimal-trade-entry/)
- DiNapoli takes retracement entries only in the direction of the displaced-moving-average trend context. MACD and stochastic filters are also mentioned. — [LuxAlgo: DiNapoli Levels](https://www.luxalgo.com/library/concept/dinapoli-levels/)
- DiNapoli/CQG general rule: "buy dips in an advancing market and sell rallies in a declining market". — [CQG DiNapoli Studies](https://help.cqg.com/cqgic/25/Documents/dinapolistudies.htm)
- Intraday futures gate: the Two-Bar Fib Retrace Strategy [Futures] (ES/NQ/CL/GC) has a toggleable VWAP filter (longs above, shorts below). [MECH] — [TradingView Two-Bar Fib Retrace Strategy](https://de.tradingview.com/script/NP615SiK-Two-Bar-Fib-Retrace-Strategy-Futures/)
- Independent evidence on base-rate edge: a HKUST student project testing Fib retracement strategies on Vanguard ETFs found them "might lead to unprofitable results, significantly underperforming the passive trading strategy". A manual study (Liberated Stock Trader) found Fib retracements failed to predict turning points 63% of the time on Nasdaq 100/S&P 500 stocks. — [HKUST Fibonacci trading project (PDF)](https://cse.hkust.edu.hk/~rossiter/independent_studies_projects/fibonacci_trading/fibonacci_trading.pdf); [Liberated Stock Trader](https://www.liberatedstocktrader.com/how-to-use-fibonacci-retracement/)

### Inferences
- Toggle set: `trend ∈ {none, close>EMA200, EMA50>EMA200, EMA slope>0 over N, ADX(14)>{15,20,25}, HTF (e.g. 60m) close>EMA, structure (leg broke prior swing high), VWAP side}`.
- "Impulse/thrust" is the implicit trend filter in ICT and DiNapoli. It is the anchoring rule for the Fib itself, so it should be coded as a swing-detection plus a minimum-size rule (Q5), not as a separate filter.
- Frequency ranking from what I saw (qualitative, not counted): 200 EMA and 50/200 stack > structure/impulse > ADX > VWAP side (intraday) > Supertrend/Ichimoku.

### Gaps
- No source gave a Supertrend or Ichimoku + Fib pullback rule set. Treat these as plausible toggles with no documented convention.
- No quantitative survey of which filter is most common exists. The ranking above is impressionistic.

---

## Q2. Confluence filters (VWAP, AVWAP, prior-day levels, pivots, round numbers, volume profile, MA on the fib, OB/FVG, multi-fib clusters)

### Takeaway
The best-documented confluences are: (1) **multi-Fib clusters** (Boroden needs ≥3 Fib levels in a tight zone; DiNapoli's overlapping F38/F61 levels form a "confluence area"); (2) **ICT FVG/order block inside the 0.62 to 0.79 band**; (3) **anchored or session VWAP** coinciding with the level; (4) **prior-day/week high-low, session high-low, and value-area/volume nodes** for ES/NQ.

### Cited Findings
- Boroden: a price zone matters when **3 or more** Fib-derived levels converge in a tight range. One or two ratios "have little validity." Her three setups are price cluster (≥3 Fib relationships), symmetry (equal-leg projection in the trend direction), and two-step (≥3 Fib relationships within an ABC). She also uses Fibonacci time cycles for price/time convergence. — [TradingMarkets: Boroden on Fibonacci price clusters](https://tradingmarkets.com/?p=661586); [Simpler Trading Boroden course](https://www.simplertrading.com/?p=948977); [MQL5 review of Boroden's book](https://mql5.com/en/blogs/post/522443)
- DiNapoli: overlapping F38/F61 levels from **different reactions** form a "confluence area," the prime entry zone. CQG treats different-colored nodes "in close proximity" as a signal. — [LuxAlgo: DiNapoli Levels](https://www.luxalgo.com/library/concept/dinapoli-levels/); [CQG DiNapoli Studies](https://help.cqg.com/cqgic/25/Documents/dinapolistudies.htm)
- ICT OTE confluences: a PD array (order block or fair value gap) overlapping the 0.62 to 0.79 band ("many models require this overlap"), a session level inside the band, a prior liquidity sweep plus structure shift before the retracement, and location in the discount half of the leg. — [LuxAlgo: Optimal Trade Entry](https://www.luxalgo.com/library/concept/optimal-trade-entry/)
- "The Fair Value Gap must lie within OTE retracement levels (0.62 to 0.79)". — [TradingFinder: ICT OTE](https://tradingfinder.com/education/forex/ict-optimal-trade-entry-pattern)
- Fib + anchored VWAP: a pullback to anchored VWAP that coincides with a Fib level is described as stronger confirmation (practitioner claim). — [TradingView ideas: VWAP strategy](https://www.tradingview.com/ideas/vwapstrategy)
- ES/NQ: examples show a Fib level coinciding with a prior swing low or the day's **Value Area Low**. Other examples show a 50% retrace on ES coinciding with the round number 5400 and other support, and a 61.8% on NQ. — [TradingView: ES NQ Fib Retracement Examples](https://es.tradingview.com/chart/NQ1!/36rUuNyS-ES-NQ-Fib-Retracement-Examples)
- Futures script: signals near PDH/PDL, PWH/PWL, or session highs/lows "carry more weight" (shown visually, not enforced as a hard filter). — [TradingView Two-Bar Fib Retrace Strategy](https://de.tradingview.com/script/NP615SiK-Two-Bar-Fib-Retrace-Strategy-Futures/)
- A Fib confluence-zone tool (NexusFi) extracts zones from 540 Fib levels over a 300-day lookback. The poster admits one optimized chart was fitted after the fact, which is an overfitting warning. — [NexusFi thread](https://nexusfi.com/showthread.php?p=33639)

### Inferences
- Codable confluence toggles: `cluster_count(levels from last K swings within X·ATR) ≥ {2,3}`; `|fib_level − VWAP| ≤ X·ATR` (session VWAP / AVWAP anchored at the swing origin); `|fib_level − {PDH, PDL, PDC, ONH, ONL}| ≤ X·ATR`; `|fib_level − round_number(25/50/100 pts ES/NQ; 10 GC; 1.00 CL)| ≤ tol`; `EMA(20/50) within tol of fib_level`; `FVG (3-bar gap) inside band`.
- Tolerance (X·ATR) is a free parameter that sources never specify. It must be swept, which raises the multiple-testing count.

### Gaps
- No source gave a mechanical rule for pivot points or volume-profile POC + Fib. These appear only as generic "confluence."
- No source quantified whether any confluence improves results.

---

## Q3. Entry triggers at the level

### Takeaway
The two documented trigger families are (A) a **resting limit** at a specific level (ICT 0.705; DiNapoli's F38 limit) and (B) **confirmation** entries: rejection/reversal candle, lower-timeframe structure break inside the zone, stochastic cross back above 20 (below 80 for shorts), or RSI filter. Sources explicitly flag that the two have different failure modes and should be chosen in advance.

### Cited Findings
- ICT OTE: Option A is a resting limit at 0.705. Option B is a confirmation entry after a lower-timeframe structure shift inside the band. "Choose the method in advance, since each has different failure modes." [A = MECH; B = MECH if LTF BOS is defined as a close above the last LTF swing high] — [LuxAlgo: Optimal Trade Entry](https://www.luxalgo.com/library/concept/optimal-trade-entry/)
- Golden-zone tools are used as a location filter, then the trader waits for their own trigger, such as a break of minor structure or a rejection candle. — [TradingView script search summary: Precision Pullback](https://in.tradingview.com/script/GL00qIOc-Precision-Pullback/)
- Stochastic: traders look for Stoch <20 (longs) or >80 (shorts) when price is at a Fib zone. Another variant uses a reversal candle plus a bullish stochastic cross back above 20 as the trigger. — [Kotak Neo: Fibonacci pullback swing strategy](https://www.kotakneo.com/stockshaala/swing-trading-strategies/fibonacci-pullback-swing-strategy/); [TradingView: Fibonacci Retracement Strategies](https://my.tradingview.com/chart/GBPUSD/WJGMxCfP-Fibonacci-Retracement-Strategies)
- Candlestick reaction at the Fib (bullish/bearish pattern) as the precise trigger. [DISC unless defined, e.g. engulfing = body engulfs prior body; pin bar = wick ≥ 2× body and close in the top third] — [Kotak Neo](https://www.kotakneo.com/stockshaala/swing-trading-strategies/fibonacci-pullback-swing-strategy/)
- RSI filter used as a regime gate, not oversold: RSI > 45 together with ADX > 15. — [TradingView EMA Fibonacci Scaling Pullback](https://www.tradingview.com/script/VTjnZRAe/)
- Touch entry: the Two-Bar Fib futures strategy enters "in real time when the current bar's wick touches inside the retrace zone, without waiting for a close". — [TradingView Two-Bar Fib Retrace Strategy](https://de.tradingview.com/script/NP615SiK-Two-Bar-Fib-Retrace-Strategy-Futures/)
- Volume condition in the impulse: in the same script, Bar 2 volume must exceed Bar 1 volume, and both bars need a body ≥ 50% of range. An NQ/ES pullback indicator for New York hours requires a rejection wick and non-spiking volume. — [TradingView Two-Bar Fib](https://de.tradingview.com/script/NP615SiK-Two-Bar-Fib-Retrace-Strategy-Futures/); [TradingView Precision Pullback](https://in.tradingview.com/script/GL00qIOc-Precision-Pullback/)
- DiNapoli Double Repo (secondary description): a close above the 3x3 DMA, a close below it, then another close above it (or the mirror). It is a reversal pattern after a thrust. DiNapoli warned DMA signals (even the Double Repo) are error-prone and should be paired with Fib signals. — [TradingView: Double RePo education](https://pl.tradingview.com/chart/EURUSD/S1gEffZF-Education-on-Double-RePo-on-15min-chart-in-EUR-USD-past-week); [StockSharp: Displaced MA and Double Repenetration](https://stocksharp.com/posts/m/73017/)

### Inferences
- Trigger toggle: `{limit@level, touch (wick), close-back-above level (rejection), engulfing, pin bar, stoch(14,3) cross up from <20, RSI(14)<30 then cross up, LTF BOS (e.g. 1m/5m close > last fractal high), MACD hist turns up}`.
- **Repo-specific warning:** a wick-touch or limit-fill entry on bar data has the same both-edges / intrabar ordering bias the project has already seen with NR/BB-KC wick entries. Fills on a touch need 1-minute settling (or the conservative "stop first if both hit" rule).

### Gaps
- No source specified exact pin-bar/engulfing geometry, or RSI/MACD divergence rules tied to Fib entries.
- I found no MACD-cross + Fib rule set beyond generic mentions.

---

## Q4. Which levels are entry zones; scaling in

### Takeaway
The levels cited are 0.382, 0.5, 0.618, golden pocket 0.618 to 0.65, ICT OTE 0.62 to 0.79 (0.705 sweet spot), and 0.786. DiNapoli uses **only 0.382 and 0.618**. Scaling out (DiNapoli COP/OP/XOP) is better documented than scaling in.

### Cited Findings
- ICT OTE band: 0.62 to 0.79, preferred entry 0.705 (classical equivalents 0.618 / 0.786). Bull level(p) = H₁ − p·(H₁ − L₀). — [LuxAlgo: Optimal Trade Entry](https://www.luxalgo.com/library/concept/optimal-trade-entry/)
- ICT targets are commonly the −0.27 and −0.62 extensions (some lists include −1 and −1.5); these vary by source. — [ChartingLens: ICT OTE](https://chartinglens.com/blog/ict-optimal-trade-entry-ote); [TradingFinder](https://tradingfinder.com/education/forex/ict-optimal-trade-entry-pattern)
- DiNapoli: only F38 and F61, per reaction. Objectives are measured from C (end of the reaction): COP = C + 0.618·(B − A), OP = C + 1.0·(B − A), XOP = C + 1.618·(B − A). Scale out at COP and run toward XOP. — [LuxAlgo: DiNapoli Levels](https://www.luxalgo.com/library/concept/dinapoli-levels/)
- DiNapoli "Single Penetration": the first pullback into the 38.2% of a fresh thrust, with the trend, stop beyond the 61.8% of the same reaction. — [LuxAlgo: DiNapoli Levels](https://www.luxalgo.com/library/concept/dinapoli-levels/)
- "Bread & Butter" (one TradingView practitioner): strong weekly thrust, then a retrace to about 0.382 within 3 candles, with 0.618 as the target (for a counter-trend continuation in that example). The book has a chapter titled "Bread and Butter" Signal. — [TradingView idea](https://tr.tradingview.com/chart/AAPL/C2h8bXzw-AAPL-possible-multi-week-short); [Book TOC (obalkyknih.cz)](https://obalkyknih.cz/file/toc/116678/pdf)
- Common retail zones: 38.2 / 50 / 61.8, watched for a reaction. — [Kotak Neo](https://www.kotakneo.com/stockshaala/swing-trading-strategies/fibonacci-pullback-swing-strategy/)
- ES/NQ guide: 61.8% is the common entry. 50% works when it coincides with prior structure. — [TradingView: ES NQ Fib Retracement Examples](https://es.tradingview.com/chart/NQ1!/36rUuNyS-ES-NQ-Fib-Retracement-Examples)
- Futures micro-structure variant: 50 to 61.8% retrace of the second bar of a two-bar impulse (5m, ES/NQ/CL/GC, NY open 8 to 11 ET, London 2 to 5 ET). — [TradingView Two-Bar Fib](https://de.tradingview.com/script/NP615SiK-Two-Bar-Fib-Retrace-Strategy-Futures/)
- Scaling in across Fib levels: one script (title only) is described as "EMA Fibonacci Scaling Pullback" with partial profit-taking. Its exact scaling scheme was not retrieved. — [TradingView VTjnZRAe](https://www.tradingview.com/script/VTjnZRAe/)

### Inferences
- Level toggle: `{0.382, 0.5, 0.618, 0.65 (GP lower), 0.705, 0.786}`, with zone variants `{GP 0.618 to 0.65, OTE 0.62 to 0.79, 0.382 to 0.618 DiNapoli}`. Scale-in variant: 1/3 at 0.5, 1/3 at 0.618, 1/3 at 0.786, with a single stop beyond 1.0.
- Target toggle: `{prior swing high (0 level), −0.27, −0.618, DiNapoli COP/OP/XOP, fixed R}`.

### Gaps
- No primary source for the "golden pocket 0.618 to 0.65" convention (crypto-native lore). No reliable data on whether scaling in beats a single entry.

---

## Q5. Invalidation rules (beyond 0.786/1.0, time limit, minimum swing size)

### Takeaway
The only universally stated invalidation is **price exceeding the leg origin (1.0)**, and the stop sits there. DiNapoli's Single Penetration uses a tighter **beyond-0.618** stop. Minimum swing size and time limits are not standardized; they appear only as ATR-based stops/filters in scripts and as DiNapoli's "fresh thrust" and Bread & Butter's "within 3 candles."

### Cited Findings
- ICT OTE: "a move beyond the leg's origin invalidates the setup". The stop goes beyond L₀ (longs) or H₀ (shorts). Evaluate only after the leg completes. — [LuxAlgo: Optimal Trade Entry](https://www.luxalgo.com/library/concept/optimal-trade-entry/)
- DiNapoli Single Penetration stop: beyond the 61.8% of the same reaction. — [LuxAlgo: DiNapoli Levels](https://www.luxalgo.com/library/concept/dinapoli-levels/)
- ATR stop in scripts: SL = entry − 1.5·ATR (long). — [TradingView EMA Fibonacci Scaling Pullback](https://www.tradingview.com/script/VTjnZRAe/)
- Futures script stop: 1 tick/point beyond the wick of impulse Bar 2 (adjustable). Commission/slippage are modeled at $2.50 per contract. — [TradingView Two-Bar Fib](https://de.tradingview.com/script/NP615SiK-Two-Bar-Fib-Retrace-Strategy-Futures/)
- Time constraint: Bread & Butter pullback to 0.382 "within 3 candles" (one practitioner description). — [TradingView idea](https://tr.tradingview.com/chart/AAPL/C2h8bXzw-AAPL-possible-multi-week-short)
- Boroden on two-step targets: targets are "not always met", so use a trailing stop. Important trend changes are usually preceded by a break in symmetry (i.e. a correction larger than prior corrections). — [MQL5 review of Boroden](https://mql5.com/en/blogs/post/522443)

### Inferences
- Invalidation toggles: `cancel pending if price closes beyond {0.786, 1.0}`; `cancel if not filled within N bars of leg completion (N ∈ {3, 10, 20})`; `cancel if a new high is made after the anchor (re-anchor vs. cancel)`; `min swing size ≥ {1, 2, 3}·ATR(14)`; `max swing age`; Boroden-style "symmetry break": cancel if the pullback is larger than the largest prior pullback in the trend (in price or bars).
- Minimum swing size is required for any coded version. Otherwise auto-fibs fire on noise, and the setup count is dominated by micro-swings.

### Gaps
- No source gave numeric minimum-swing rules (ATR or points). These must be chosen and swept.
- No source gave a standard time-stop for a Fib pullback.

---

## Q6. Named strategies: ICT OTE, golden pocket, Fib + 200 EMA, Fib + VWAP intraday, Fib + RSI/stoch, DiNapoli, Boroden, Brown, Fischer

### Takeaway
ICT OTE and DiNapoli's levels are the most codable named methods. Boroden's cluster/symmetry can be coded, but her time-cycle work and confirmation rules are in paid/book material. Connie Brown's confluence method and Robert Fischer's PHI-ellipse are largely discretionary/graphical (Fischer concedes his cannot be fully automated).

### Cited Findings
- **ICT OTE:** impulse with displacement and structure break → Fib low→high → enter 0.62 to 0.79 (limit at 0.705 or LTF BOS) → stop beyond the origin → targets at the swing, then extensions. Confluence: sweep before the leg, FVG/OB in the band, discount half. Killzone timing is not specified in this source. — [LuxAlgo OTE](https://www.luxalgo.com/library/concept/optimal-trade-entry/); [TradingFinder ICT entry models](https://tradingfinder.com/education/forex/ict-build-entry-model)
- **DiNapoli:** F38/F61 only; confluence of levels from multiple reactions; COP/OP/XOP objectives; DMA trend context; Single/Double Penetration; Double Repo (3x3 DMA close above / below / above). Bread & Butter is a named chapter, but its exact rules were not obtained. For intraday S&P, CQG cites 60/30/5-minute nodes. — [LuxAlgo DiNapoli Levels](https://www.luxalgo.com/library/concept/dinapoli-levels/); [CQG DiNapoli Studies](https://help.cqg.com/cqgic/25/Documents/dinapolistudies.htm); [StockSharp DMA/DR](https://stocksharp.com/posts/m/73017/); [LuxAlgo DiNapoli DMA indicator](https://www.luxalgo.com/library/indicator/4QpE2NFy-dinapoli-displaced-moving-averages)
- DMA displacement trades later entries for fewer whipsaws, and published results are mixed. — [LuxAlgo: Displaced MA](https://www.luxalgo.com/library/concept/displaced-ma/)
- **Boroden:** price cluster (≥3 Fib levels), symmetry, two-step setups; Fib time cycles; "Royal Setup" = setup + price above the 50 and 200 SMA (commentator attribution). — [TradingMarkets](https://tradingmarkets.com/?p=661586); [Simpler Trading](https://www.simplertrading.com/?p=948977); [52traders podcast notes](https://metatradermentors.libsyn.com/12-fibonacci-queen-carolyn-boroden-on-the-secrets-of-fibonacci-time-analysis)
- **Connie Brown** (*Fibonacci Analysis*, Bloomberg Press): expansion/contraction cycles, price projections, and "confluence in time". A forum reader called it somewhat over-complicated. — [Schweitzer listing](https://www.schweitzer-online.de/en/buch/Brown/Fibonacci-Analysis/9781576602614/A2078846/); [NexusFi](https://nexusfi.com/showthread.php?p=33639)
- **Robert Fischer PHI-ellipse:** a Fibonacci-based graphical tool, author-tested 1996 to 2010 daily on five assets. The author says it "apparently cannot be programmed for fully automated trading signals", and he changed the method from 3-point to 4-point waves. — [O'Reilly: Trading with Charts (Fischer)](https://www.oreilly.com/library/view/trading-with-charts/9781118061237/Text/c05-sec1-0004.htm); [O'Reilly c05-sec1-0003](https://www.oreilly.com/library/view/trading-with-charts/9781118061237/Text/c05-sec1-0003.htm)
- **Fib + 200 EMA:** a common script gate (above 200 EMA → longs only). — [TradingView AutoFib](https://pl.tradingview.com/script/jQ1AzxPt-AutoFib-Breakout-Strategy-for-Uptrend-Assets/)
- **Fib + VWAP intraday (ES/NQ/CL/GC):** the two-bar impulse plus 50 to 61.8 retrace plus VWAP side, on 5m during the NY open. — [TradingView Two-Bar Fib](https://de.tradingview.com/script/NP615SiK-Two-Bar-Fib-Retrace-Strategy-Futures/)
- **Fib + stochastic / RSI:** stoch <20 or >80 at the level, cross-back trigger, candle confirmation, stop beyond the retracement extreme, target the prior swing. — [Kotak Neo](https://www.kotakneo.com/stockshaala/swing-trading-strategies/fibonacci-pullback-swing-strategy/)
- Vendor futures guides (NinjaTrader, Optimus, TradeStation, StoneX) describe usage only, with no performance data. — [NinjaTrader blog](https://ninjatrader.com/futures/blogs/fibonacci-trading-mastering-fib-retracement-in-futures-trading/); [Optimus Futures](https://www.optimusfutures.com/blog/fibonacci-tools-technical-analysis-futures-markets/); [StoneX](https://futures.stonex.com/blog/using-automated-fibonacci-trading-to-profit-from-trends); [TradeStation](https://www.tradestation.com/insights/2026/04/28/fibonacci-retracements-2/)

### Inferences
- A suggested ablation skeleton (one base and toggles): swing detection (fractal N, min swing ≥ k·ATR) → leg direction = trend gate → zone (level set) → trigger → stop (beyond 1.0 / beyond 0.786 / beyond 0.618 / ATR) → target (0 level / extensions / R multiple) → expiry (N bars) → confluence gates. DiNapoli Single Penetration (0.382 entry, 0.618 stop, COP target) and ICT OTE (0.705 limit, 1.0 stop, −0.27 target) are two natural named presets.
- Given the project's history (many funnels with 0 survivors), the prior should be that a raw Fib pullback has little edge. Its value may come only from the trend/structure component, which earlier project work on MA crossover / Donchian already covers. A useful control is "same pullback depth measured in ATR, no Fib ratios" to test whether the ratios add anything over generic pullback depth.

### Gaps
- **DiNapoli specifics not verified from sources this session [UNVERIFIED, from general knowledge]:** DMA set 3x3, 7x5, 25x5; "MACD predictor" settings 8.3897/17.5185/9.0503; Bread & Butter = trend defined by price above 25x5 DMA, enter at F38/F61 of a reaction; Railroad Tracks and Double Repo details. Check against *Trading with DiNapoli Levels* before coding.
- ICT killzone timing (e.g. NY AM 8:30 to 11:00 ET, London 2 to 5 ET) for OTE was not confirmed in a fetched source. The two-bar futures script uses similar windows (NY 8 to 11 ET, London 2 to 5 ET).
- Boroden's exact entry trigger and stop rules, and Connie Brown's mechanical confluence construction, are in books/paid courses I could not access.
- I found no peer-reviewed or independently verified futures backtest of any variant. The only quantitative evidence found (HKUST ETFs, Liberated Stock Trader manual test) was negative or weak, and a TradingView crypto script self-reported +5.09% over 82 trades (unverified, [TradingView](https://it.tradingview.com/script/Ykn80mG0-Fibonacci-Level-2-Level-3-Strategy)).
