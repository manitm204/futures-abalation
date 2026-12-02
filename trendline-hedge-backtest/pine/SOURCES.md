# Indicator sources (read 2026-12-01 from the public TradingView pages, all marked open-source)

| Indicator | Author | URL | Version read | Port |
|---|---|---|---|---|
| Simple Auto Trend Lines | ire0n | https://www.tradingview.com/script/UpsMdRXG-Simple-Auto-Trend-Lines/ | Pine v6, 669 lines, last update May 5 (2026) | `indicators.sat_alerts` |
| RSI with Trend Lines | OskarGallard | https://www.tradingview.com/script/wJE2pF7J/ | Pine v6, 235 lines, Mar 16 2025 | `indicators.rsi_trendline_signal` |
| Donchian Trendline - Support Resistance Slope [UhoKang] | zard96 | https://www.tradingview.com/script/WwN5DM35-Donchian-Trendline-Support-Resistance-Slope-UhoKang/ | Pine v5 strategy, 147 lines, Nov 17 2022 | `indicators.donchian_trendline` |
| Chandelier Exit [everget] | everget | https://www.tradingview.com/script/AqXxNS7j-Chandelier-Exit-everget/ | Pine v6, 57 lines, Jul 27 2025 | `indicators.chandelier` |

The video names the first three. For the Chandelier we used everget's script, the standard one,
whose defaults (ATR 22, x3, extremes of the close) match the video's stop formula.

## What each script means for the backtest

**Simple Auto Trend Lines.**
- Defaults: pivot strength 5, 3 candles to invalidate a line, max drawing distance 500 bars,
  1 line per pivot A and per pivot B, 2 resistance and 2 support lines, "Newest" preference.
- Lines are rebuilt only inside `if barstate.islast`, so on a historical chart there are no lines
  and the four `alertcondition`s never fire. They only work live, where each new bar is the last
  bar.
- We reproduce that live behaviour bar by bar (stateless rebuild at each bar close, then the alert
  check, which the script gates on `barstate.isconfirmed`).
- The entry alert used is "Resistance/Support Trendline Crossed & Closed Above/Below".

**RSI with Trend Lines.**
- RSI(14) with pivots of period 10 on the last 10 pivots.
- No `alertcondition`, `plotshape` or other signal output. The description only says "Buy when
  the RSI breaks an upward downtrend line; Sell when it breaks a downward uptrend line".
- Our signal is an approximation, named `rsi_tl_approx` in the config.
- The POC table in the script is unrelated to the signal and is not ported.

**Donchian Trendline.**
- A strategy: 60-bar channel; a line starts at the high after a breakout bar, then falls each bar
  by 0.03 × the ATR(14) band height.
- Entry: `ta.crossover(close, line)`. Long exit: crossunder of the close with the lower line or
  `donchian_mid[1]`.
- The original runs `process_orders_on_close=true` (fills at the signal close) with 3 ticks of
  slippage and 0.075 % commission. We fill at the next bar's open with the repo's costs instead.
- The script's start-date filter (2019) and its short side are not used: the brief is long only.

**Chandelier Exit.** Direction flips on the close crossing the previous bar's opposite stop. The
stops ratchet while the previous close stays beyond them.
