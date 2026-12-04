# Intraday / Session-Anchored Fibonacci Setups for Futures Day Traders (ES, NQ, YM, RTY, GC, CL, 6E)

Scope note: almost all sources found are practitioner content (TradingView ideas/scripts, LuxAlgo concept pages, broker/prop blogs, ICT study notes). None publish audited, cost-inclusive backtests. All times US Eastern (ET). "Codeable" = can be written as deterministic rules on 1-minute bars; "discretionary" = needs judgement that has to be turned into a proxy rule.

## 1. Which anchors do intraday futures traders use?

### Takeaway
The anchors that show up in practitioner material are: (a) overnight/pre-market (Globex) high-low with a retracement drawn in the direction of the overnight move, (b) opening range of the first 15/30/60 min with retracements inside and 1.272/1.618 extensions outside, (c) prior-day H/L/C via Fibonacci pivots, (d) ICT anchors (Asian range, CBDR 14:00-20:00, midnight open, the "manipulation leg" after a liquidity sweep), (e) the last impulse swing on a session (GC London/NY). Prior-RTH range and IB are used mostly through pivots and IB extensions rather than as fib anchors. No source shows one anchor beating another.

### Cited Findings
- **Overnight/pre-market anchor (ES):** a TradingView ES idea says the overnight session sets a pre-market high and low that act as support/resistance. Draw the Fibonacci tool in the direction of the overnight move. The 0.618 retracement is the key level to "BUY THE DIP or SELL THE RIP", with the stop at the last major pivot and profits scaled out. It gives no exact window times and no timeframe, and its "10X" profitability claim is unverified — [TradingView ES1! idea](https://www.tradingview.com/chart/ES1!/IZ9gKAA5-Pre-Market-Levels-are-CRITICAL-in-Day-Trading-10X-Gains-For-Me)
- **Opening-range anchor:** the "ORB + Fib Breakout Signals (Strategy)" script builds the OR from the first 15, 30 or 60 min of a configurable session. It draws 0.236/0.382/0.5/0.618/0.786 retracements inside the OR and 1.272/1.618 extensions outside — [TradingView script KX7AgFeB](https://in.tradingview.com/script/KX7AgFeB-ORB-Fib-Breakout-Signals-Strategy/)
- **Prior-day H/L/C anchor (Fibonacci pivots):** PP = (H+L+C)/3, with R1/S1 = PP ± 0.382·(H−L), R2/S2 = ± 0.618, R3/S3 = ± 1.0. Intraday charts use the prior day. Futures "may use either the electronic session or regular hours", and the source advises using the boundary the market watches and not mixing templates — [LuxAlgo Fibonacci Pivots](https://www.luxalgo.com/library/concept/fibonacci-pivots/)
- A NexusFi pivot article (seen only as a search snippet; the page returned 403) recommends RTH data (09:30-16:00 ET) for ES day-trading pivots. It also says Camarilla may fit balanced ES sessions better than Fibonacci pivots — [NexusFi pivot points](https://nexusfi.com/a/indicators/pivot-points)
- **ICT range anchors** for standard-deviation projections: a "completed range from a repeatable window": CBDR (about 14:00-20:00 NY time), the Asian range, or an opening range. Index traders "often ladder an opening range instead" of CBDR/Asian. Clock anchors such as the midnight open and the session opens bound these ranges — [LuxAlgo Standard-deviation Projections](https://www.luxalgo.com/library/concept/standard-deviation-projections/)
- **Swing-based anchor (classic):** the StoneX e-mini article draws from swing high to swing low. If the low isn't confirmed, keep moving it with each lower close until price retraces at least 38% — [StoneX Fibonacci tips for E-mini, part 2](https://futures.stonex.com/blog/fibonacci-tips-for-e-mini-futures-trading-part-two)
- **Initial balance:** IB tools project +1x and +2x IB extensions plus midpoints, and suggest fading rejections at them in balanced markets. This is a non-Fibonacci multiple — [TradingView auction-market-theory scripts (IB Wave Map)](https://it.tradingview.com/scripts/auctionmarkettheory)

### Inferences
- The most codeable anchors are fixed clock windows: Globex 18:00 to 09:29, OR 09:30 to 09:30+N, Asian 19:00/20:00 to 00:00, London 02:00 to 05:00, CBDR 14:00 to 20:00, and prior-RTH 09:30 to 16:00. A swing anchor needs a pivot definition (for example an N-bar fractal or a ZigZag with an ATR threshold).
- The "direction of the overnight move" for the Globex anchor can be coded as the sign of (Globex close at 09:29 − Globex open at 18:00), or by whichever of the high/low printed last.

### Gaps
- No source with exact rules or stats for "first impulse after 09:30" or "London session range" fib anchors on index futures was found.
- No comparison of RTH vs ETH pivots for fib pivots on ES/NQ (only an opinion) was found.

## 2. Fibonacci pivot points: bounce vs breakout on futures

### Takeaway
Fib pivots are traded both ways. R1/S1 are fade/reaction zones on rotational days, and R2/R3 and S2/S3 are targets on trend days. Above or below PP sets the bias. Breakout trades enter on a confirmed break and target the next pivot. There is no published evidence that Fibonacci pivots beat floor or Camarilla pivots.

### Cited Findings
- R1/S1 are "first zones to watch for stalls". R2/R3 and S2/S3 are objectives on trend days. On rotational days price tends to stay between R1 and S1. Above the PP is a bullish lean. "No pivot family has been shown to be consistently more accurate." Fib and floor pivots often sit close together — [LuxAlgo Fibonacci Pivots](https://www.luxalgo.com/library/concept/fibonacci-pivots/)
- Breakout usage: on a confirmed break, enter in the breakout direction with the take-profit at the next pivot level — [TradingView "How Do Traders Use the Pivot Points Indicator?"](https://de.tradingview.com/chart/EURUSD/zooVdXWk-How-Do-Traders-Use-the-Pivot-Points-Indicator); IG describes price above the pivot after a breakout as a bullish bias for longs — [IG community pivot strategies](https://community.ig.com/blogs/entry/2016-pivot-point-strategies-for-forex-traders/)
- NinjaTrader ships a built-in Fibonacci Pivots indicator (platform standard) — [NinjaTrader docs: Fibonacci Pivots](https://docs.ninjatrader.com/ninjascript/fibonacci_pivots.md)
- A "Fibonacci zone pivot" variant uses prior-day H/L/C, targets R2 and exits at end of day (Suri Duddella example, seen via search snippet) — ["One Good Trade" by Suri Duddella](https://surinotes.substack.com/p/one-good-trade-by-suri-duddella-may-1a5)
- A search snippet of an appendix in Duddella's book *Pivots, Patterns and Intraday Swing Trades* reported that a Fibonacci-based approach gave disappointing results for intraday stock index futures on lower timeframes. The full text could not be fetched (403), so this is unverified — [O'Reilly appendix G](https://www.oreilly.com/library/view/pivots-patterns-and/9781118775844/OEBPS/9781118775844_epub_bm_07.htm)
- TradingView education cautions that fib pivots become less reliable when price reacts to fundamental drivers (news) — [TradingView pivot education](https://www.tradingview.com/education/pivot)

### Inferences
- Testable variants: (1) fade the first touch of R1/S1 between 09:30 and 11:30 with the stop beyond R2/S2 and the target at PP; (2) breakout on a close beyond R1/S1 targeting R2/S2; (3) a day-type filter such as opening-range width or a gap. Variant (1) is close to the user's existing mean-reversion and noise-band work, so expect correlation.

### Gaps
- No numbers on how often ES/NQ touch R1/S1 versus R2/S2 by day type were found.

## 3. Opening-range Fibonacci extensions ("fib ORB")

### Takeaway
"Fib ORB" in practice means OR breakout entries with targets at 1.272/1.618 (sometimes 0.618/1.0/2.618) multiples of the OR height. A 0.5 retracement inside the OR is an optional stop, and the "golden pocket" 0.618-0.65 is a retest entry. This is entirely codeable, but no published performance data was found.

### Cited Findings
- ORB + Fib Breakout Signals rules:
  - Entry: long on a break above the OR high, short on a break below the OR low, triggered by close or wick, one signal per direction per day by default.
  - Stop: ATR (default), Fib 0.5 of the OR, the opposite side of the OR, or fixed ticks.
  - Target: 2R by default, with the 1.272/1.618 extensions as reference targets. Optional breakeven at 1R and half-off at 1R.
  - Filters and guards: optional higher-timeframe EMA filter, max entries per day, daily loss limit, flat at session close.

  — [TradingView script KX7AgFeB](https://in.tradingview.com/script/KX7AgFeB-ORB-Fib-Breakout-Signals-Strategy/)
- LuxAlgo's ORB + Fib indicator uses 1.272 and 1.618 extensions as profit targets, computed as OR high/low ± fraction × OR height — [LuxAlgo ORB + Fib Breakout Signals 1.0](https://www.luxalgo.com/library/indicator/AmOEEJpM-orb-fib-breakout-signals-1-0)
- An opening-range reversal tool defaults to 1.272/1.618/2.618 of the range height as reversal zones (fade), with targets at the range midpoint — [LuxAlgo Opening Range Reversal Zones](https://www.luxalgo.com/library/indicator/KuQy0BE7-opening-range-reversal-zones/)
- Another script's target ladder is T1 = 0.618 × ORB, T2 = 1.0 ×, T3 = 1.618 ×, T4 = 2.618 × beyond the broken edge — [TradingView ORB High/Low Fibonacci Targets](https://de.tradingview.com/script/KzKEcLZ5-ORB-High-Low-Fibonacci-Targets/)
- An ORB variant adds a "golden pocket" (0.618-0.65) retest entry and an HTF trend filter — [TradingView ORB Pro w/ ORB Fib + Golden Pocket](https://in.tradingview.com/script/Koe9S00u-ORB-Pro-w-Filters-Debug-ORB-Fib-Golden-Pocket-HTF-Trend)
- Other OR + fib scripts: [Opening Range with Fibs](https://in.tradingview.com/script/TtETCjDY-Opening-Range-with-Fibs), [ORB with Fib Retracement](https://in.tradingview.com/script/32ptXi5r-Opening-Range-Breakout-ORB-with-Fib-Retracement)

### Inferences
- Two families to test: (A) breakout with fixed fib-multiple targets (0.618/1.0/1.272/1.618 × OR) versus R-multiple targets; (B) fade at 1.272/1.618 × OR back to the OR mid. Parameter grid: OR length {5, 15, 30, 60}, trigger {close, wick}, stop {OR 0.5, opposite edge, ATR}, flat by 16:00 (or Topstep 16:10).
- Per the user's wick-entry bias memory, the wick trigger needs 1-minute settling to avoid the both-edges same-bar bias.

### Gaps
- No published win rate or PF for fib-ORB on ES/NQ/GC/CL was found.

## 4. Fibonacci combined with VWAP, VWAP bands, anchored VWAP, volume/market profile

### Takeaway
Confluence is the norm in practitioner content: fib levels count more when they line up with VWAP, the IB edges, prior H/L or profile levels. Some scripts set the VWAP band multipliers to Fibonacci numbers (0.236 to 1.618 × volume-weighted σ). All of this is indicator marketing with no performance evidence.

### Cited Findings
- Fib pivot levels "gain weight when they overlap other references, such as prior highs or lows, retracements, or VWAP" — [LuxAlgo Fibonacci Pivots](https://www.luxalgo.com/library/concept/fibonacci-pivots/)
- VWAP Fibonacci bands use six band pairs at 0.236 to 1.618 × volume-weighted standard deviation around VWAP. The σ is computed from volume-weighted squared prices — [TradingView scripts listing (VWAP Fibonacci Bands, Zeiierman)](https://in.tradingview.com/scripts/midas); [TradingView listing](https://de.tradingview.com/scripts/candlestickanalisys/)
- Other combinations: a script bundling session VWAP, IB high/low, OR and configurable fibs — [VWAP Super Script](https://in.tradingview.com/script/xYLwoRmC-VWAP-Super-Script/); IB + volume profile + VWAP as one system — [VWAP Wave System Toolkit](https://fr.tradingview.com/script/gneLwExW-VWAP-Wave-System-Toolkit); Fib-VWAP — [QuantFlow Precision Fibonacci VWAP](https://www.tradingview.com/script/AEpDWy4M-QuantFlow-Precision-Fibonacci-VWAP/)
- A script author argues that fixed band multipliers "carry no structural meaning" (opinion) — [MIDAS Fibonacci Cloud](https://id.tradingview.com/script/PuUowdwt-MIDAS-Fibonacci-Cloud-JOAT/)

### Inferences
- Codeable confluence filter: take a fib-retracement entry only if the level is within k ticks (or 0.1 × ATR) of session VWAP, a VWAP ±1σ band, the prior-day H/L or the IB edge. The user's "Linreg & Trendlines" work already uses Globex VWAP, so that infrastructure can be reused.

### Gaps
- No source quantifies whether fib + VWAP confluence improves hit rate. No market-profile textbook source (for example Dalton) linking fib to value area was reached.

## 5. Timeframes and time-of-day windows; news avoidance

### Takeaway
Execution charts in the sources are 1m-15m, with tick, volume or range charts accepted. Setups cluster in the 09:30-11:00/11:30 ET window (OR, NY AM killzone, Silver Bullet 10:00-11:00) and in London 02:00-05:00 for FX/metals. Explicit news-avoidance rules are rare. CL's EIA window (Wed 10:30 ET) is treated as a separate regime.

### Cited Findings
- StoneX: volume, price, time, range and tick charts are all acceptable, and its examples use volume and hourly charts. Its other rules:
  - Stop at least 2 ticks beyond the swing.
  - Target the prior swing low/high.
  - Skip trades where risk is large relative to the target (example: rejected 5.75 pts risk for 3.25 pts reward).

  — [StoneX e-mini fib tips part 2](https://futures.stonex.com/blog/fibonacci-tips-for-e-mini-futures-trading-part-two)
- ICT killzones (NY time): Asian 20:00-22:00, London 02:00-05:00, NY AM 07:00-10:00 (some say 07:00-09:00), London close 10:00-12:00, NY PM 13:30-16:00. Silver Bullet hours: 03:00-04:00, 10:00-11:00 and 14:00-15:00 — [El Trader Financiado ICT Killzones](https://www.eltraderfinanciado.com/en/blog/ict-killzones); [innercircletrader.net killzone/silver bullet overlap](https://innercircletrader.net/tutorials/killzone-silver-bullet-overlap/); [LuxAlgo Killzones](https://www.luxalgo.com/library/concept/killzones/). Note the brief's "NY AM 08:30-11:00" is another common variant; the sources disagree on exact bounds.
- OTE retracements ideally arrive inside a killzone (London or NY open) — [FXNX ICT OTE](https://fxnx.com/en/blog/ict-optimal-trade-entry-mastering-time-price-matrix); [ChartingLens OTE](https://chartinglens.com/blog/ict-optimal-trade-entry-ote)
- CL: the EIA window is Wednesday 10:30 ET, called "the most important 60-minute window in the CL week". Event sessions need their own protocol, balance sessions favor rotation fades and trend sessions favor pullback entries (search snippet; page not fetched) — [NexusFi CL strategies](https://nexusfi.com/a/strategies/crude-oil-cl-trading-strategies)
- Fib pivots are less reliable when price reacts to fundamental drivers — [TradingView pivot education](https://www.tradingview.com/education/pivot)

### Inferences
- Default test windows: entries 09:30-11:30 (index), 08:20/09:30-11:00 (GC, CL with the 10:30 Wed EIA block as a toggle), 02:00-05:00 and 08:00-11:00 (6E, GC). Test a news-blackout toggle (±5-15 min around 08:30 data, 10:00 data, 10:30 Wed EIA for CL, 14:00 FOMC).

### Gaps
- No source gives stats on fib setup performance by time of day or with and without news filters.

## 6. GC, CL and 6E-specific fib practices

### Takeaway
GC practitioners treat London (roughly 02:00-05:00 ET, or 03:00-08:00) as setting direction. They day-trade COMEX hours (08:20-13:30) and use 0.5/0.618 retracements of the last session impulse, with 1.27/1.618 extensions as targets. CL uses daily fib zones plus EIA/09:00 timing. 6E/FX uses daily fib pivots and Asian-range/CBDR standard-deviation ladders. Everything here is anecdotal.

### Cited Findings
- GC: London establishes direction, and a choppy London often means a range-bound COMEX session. Focus day-trading on COMEX hours and use Asia for swing management (search snippet) — [NexusFi GC strategies](https://nexusfi.com/a/strategies/gold-futures-gc-trading-strategies)
- GC: the London-NY overlap (08:00-11:00 ET) has the most significant intraday shifts, and the first NY hour sets the initial balance — [HW Online gold FAQ](https://hw.online/faq/day-trading-gold-futures-macro-drivers-and-institutional-strategies/)
- GC US-session idea: a bearish retest from the 0.618 of the last impulse — [TradingView GC1! US session setup](https://www.tradingview.com/chart/GC1!/GY4fNVTh-Gold-Futures-GC1-US-Session-Setup-Bearish-Retest-from-618); [When I use fibs GOLD](https://il.tradingview.com/chart/GC1%21/NAidhiND-When-I-use-fibs-GOLD); another uses session highlights as anchors — [XAUUSD session highlights idea](https://tw.tradingview.com/chart/XAUUSD/X6W2XVnb-XAUUSD-Short)
- Gold swing guide: mark 38.2/50/61.8 retracements and use 127/161.8 extensions as targets, combined with structure — [TradingView gold fib swing](https://il.tradingview.com/chart/GOLD/3pQMeWkL-1-of-the-best-Gold-Swing-Trading-Strategy-with-Fibonacci-Levels)
- CL: daily 62% fib cited as support — [FXLeaders 62% fib WTI](https://fxleaders.com/news/2019/09/24/62-fibonacci-level-stands-tall-for-wti); 09:00 ET traditional pit open tied to a trade's timing — [TradingView CL fib long](https://www.tradingview.com/chart/CLU2018/MLJuuZNP-Late-Week-Buy-From-Macro-Fibonacci-Support-In-WTI-Crude-Futures); one trader says reactions to inventory data resolve within the first 15/30-min bar (single opinion, same idea set)
- 6E/FX: the ICT Asian range and CBDR (about 14:00-20:00 NY) are the FX-style anchors for SD ladders, with a narrow CBDR preferred — [LuxAlgo SD projections](https://www.luxalgo.com/library/concept/standard-deviation-projections/)
- FX pivot range trading (EUR/GBP example) — [StoneX pivot points](https://www.stonex.com/en-gb/news-and-analysis/pivot-points/)

### Inferences
- GC test: anchor on the London range (02:00-05:00) or on London's impulse. Enter in NY (08:20-11:00) on a 0.5-0.618 pullback in London's direction, targeting 1.272/1.618. This fits the user's memory that the 09:30 GC onh/confirm cluster survived.
- 6E test: Asian range (19:00-00:00) or CBDR anchored ladder ±1/±2/±2.5 as fade or target levels during 02:00-05:00 and 08:00-11:00.

### Gaps
- I could not reach Babypips' fib or pivot pages directly (no result), so Babypips-specific rules are not cited.
- No CL-specific intraday fib session rule with clear anchors was found.

## 7. Prop-firm / futures educator content and published stats

### Takeaway
Educator content (NinjaTrader, StoneX, Optimus, Tradeify, prop-firm blogs) is generic: 38.2/50/61.8 retracement of a swing, a stop beyond the swing, a target at the prior extreme or an extension. Topstep has no dedicated intraday-fib article; the closest is a Gann/fib arcs piece. The only "stats" found are unverified author claims, and the one academic test (on ETFs) was negative.

### Cited Findings
- NinjaTrader: draw from swing low to swing high, and expect pullbacks to 38.2% or 61.8% — [NinjaTrader Fib retracement in futures](https://ninjatrader.com/futures/blogs/fibonacci-trading-mastering-fib-retracement-in-futures-trading/); [NinjaTrader fib tools](https://ninjatrader.com/futures/blogs/fibonacci-tools-you-should-use-when-trading-futures/); [NinjaTrader fib + symmetry](https://ninjatrader.com/futures/blogs/determining-setups-and-key-levels-using-fibonacci-retracement-and-symmetry/)
- Optimus Futures guide (retracements and extensions for entries and exits) — [Optimus Futures](https://optimusfutures.com/blog/?p=9465); Tradeify — [Tradeify fib levels](https://tradeify.co/post/fibonacci-retracement-levels-for-futures-traders); Damn Prop Firms (ES 61.8% pullback entries) — [damnpropfirms](https://damnpropfirms.com/trading-guides/fibonacci-strategies-futures-traders/)
- Topstep: no intraday fib article found; the blog lists a Fibonacci Arcs/Gann piece — [Topstep blog listing](https://www.topstep.com/blog?518f7992_page=20). The site "tradingaudit.pages.dev/strategies/fibonacci/topstep" is not Topstep content.
- Claimed stat: a prop blog says the 61.8% level holds on roughly 60-65% of clean NQ pullbacks since 2023. This is the author's observation, not a backtest, and the page now returns 410 Gone (seen only in a search snippet) — [proptradingvibes](https://proptradingvibes.com/blog/fibonacci-trading-futures)
- Academic: an HKUST student study on Vanguard ETFs found fib-retracement trading "might lead to unprofitable results, significantly underperforming the passive" strategy — [HKUST fibonacci trading PDF](https://cse.hkust.edu.hk/~rossiter/independent_studies_projects/fibonacci_trading/fibonacci_trading.pdf)
- A r/FuturesTrading manual NQ backtest (not fib) with PF 6.39 / 77% WR drew criticism over a small sample and hindsight bias. NexusFi warns about short backtests and missing NQ stop slippage — [r/FuturesTrading mirror](https://redlib.hbubli.cc/r/FuturesTrading/comments/1b2gi87/nq_strategy_backtest); [NexusFi thread](https://nexusfi.com/showthread.php?p=864563)
- A futures fib strategy script: Two-Bar Fib Retrace enters at a 50-61.8% retrace into the second bar's range — [TradingView Two-Bar Fib Retrace Strategy (Futures)](https://www.tradingview.com/script/NP615SiK/)

### Gaps
- No Apex or Tradovate educator fib content was found. No credible published win rates or PF for intraday fib setups on these futures were found.

## 8. ICT-style intraday fib on NQ/ES: OTE, killzones, SD projections

### Takeaway
The ICT model runs in this sequence:
1. Liquidity sweep of a session high or low (Asian, London, prior day, ONH/ONL).
2. Market structure shift with displacement, often leaving an FVG.
3. Draw the fib on the displacement leg and enter at OTE 0.62-0.79 (0.705 is the sweet spot), preferably overlapping an FVG or order block, inside a killzone.
4. Stop beyond the leg origin.
5. Targets are opposing liquidity and/or negative extensions, i.e. SD projections of the manipulation leg: −1, −2 to −2.5 main, −4 runner.

Most of it is codeable with proxy definitions (sweep = trade beyond the reference H/L, then a close back inside; MSS = close beyond the last N-bar swing). "PD-array overlap" and higher-timeframe bias are discretionary.

### Cited Findings
- OTE leg anchoring: longs from swing low L0 to swing high H1, shorts from swing high to swing low. The leg should be an impulse that breaks structure, following displacement.
- OTE band: 0.62-0.79, with 0.705 the preferred entry. Classical tools show 0.618/0.786.
- Sequence: liquidity taken, then structure shift, then retrace into the band, ideally overlapping an FVG or order block.
- Stop beyond the anchoring swing; a move beyond the leg origin invalidates the setup. "Ratios have no mechanical force."

  — [LuxAlgo OTE](https://www.luxalgo.com/library/concept/optimal-trade-entry/)
- OTE 62-79% with a 70.5% midpoint; ICT 62/79 vs Fib 61.8/78.6 "negligible" difference — [TakeProfit OTE guide](https://takeprofitapp.com/en/learn/ict-optimal-trade-entry-ote); [FXNX ICT fib settings](https://fxnx.com/en/blog/ict-fibonacci-settings-ote-levels-pro-traders-use). Win-rate claims of 60-80%+ on such sites are unsourced marketing.
- SD projections:
  - Measure the manipulation leg high to low. The leg height = 1 "SD"; nothing statistical is computed.
  - Expansion-side levels: −1, −1.5, −2, −2.5, −4. The −2 to −2.5 zone is "commonly watched", a convention and not a stat.
  - A narrow anchor works best. An outer rung reached inside a killzone is of higher interest.

  — [LuxAlgo SD projections](https://www.luxalgo.com/library/concept/standard-deviation-projections/)
- Main targets −2 to −2.5 SD, −4 for runners. NQ example: wait for buy-side liquidity to be taken, mark the manipulation move, project targets. These are study notes with no stats — [Coconote ICT notes](https://coconote.app/notes/8673a937-86b4-4b49-a7a2-6f16ac38d973); [VideoHighlight: Targets with SD projections](https://videohighlight.com/v/wwMjc9RfpCg); [TradingView NQ1! SD projection off manipulation leg](https://il.tradingview.com/chart/NQ1%21/oCO0ZX2q-Standard-deviation-projection-based-off-manipulation-leg); a script auto-drawing 15m/5m/1m manipulation-leg SDs — [TradingView STDV script](https://www.tradingview.com/script/XV44UIsD/)
- Killzones and Silver Bullet times: see section 5 — [El Trader Financiado](https://www.eltraderfinanciado.com/en/blog/ict-killzones); [innercircletrader.net](https://innercircletrader.net/tutorials/killzone-silver-bullet-overlap/)

### Inferences
- Codeable ICT-fib spec for 1m data:
  1. Reference levels: Asian H/L (20:00-00:00), London H/L (02:00-05:00), ONH/ONL (18:00-09:29), prior RTH H/L.
  2. In the window 09:30-11:00 (or the 10:00-11:00 Silver Bullet), detect a sweep: high > ref, then a close < ref within M bars.
  3. MSS: close below the lowest low of the last N 1m/5m bars after the sweep.
  4. Fib from the sweep extreme to the MSS low. Limit entry at 0.705 (or a 0.62-0.79 touch), stop above the sweep extreme (+ticks).
  5. Targets: −1 / −2 / −2.5 of the manipulation leg (sweep-extreme to the pre-sweep swing), or the opposite liquidity. Flat by a fixed time.
- The user's memory notes that 210 NQ "NY-open sweep" picks failed to transfer. The sweep component is already partly tested, so the fib-entry/SD-target layer is the incremental piece.

### Gaps
- There are no statistics on OTE fill rates or SD-target hit rates on NQ/ES. The exact "manipulation leg" definition varies by source (discretionary).
