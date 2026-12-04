# Indicator sources (read 2026-12-02 from the public TradingView pages, all marked open-source)

| Indicator | Author | URL | Version read | Port |
|---|---|---|---|---|
| [_ParkF]Linreg & Trendlines | ParkF | https://www.tradingview.com/script/Qc2KFagE/ | Pine v5, 358 lines, updated Mar 29 2022 | `indicators.linreg_channel`, `parkf_falling_lines`, `trendline_breaks` |
| Donchian Trendline - Support Resistance Slope [UhoKang] | zard96 | https://www.tradingview.com/script/WwN5DM35-Donchian-Trendline-Support-Resistance-Slope-UhoKang/ | Pine v5 strategy, Nov 17 2022 | `trendline_hedge.indicators.donchian_trendline` (+ `indicators.donchian_state`) |
| Chandelier Exit [everget] | everget | https://www.tradingview.com/script/AqXxNS7j-Chandelier-Exit-everget/ | Pine v6, Jul 27 2025 | `trendline_hedge.indicators.chandelier` |
| VWAP (built-in) | TradingView | `ta.vwap` | hlc3, anchor "Session" | `indicators.session_vwap` |

The user named the indicator "Binreg & Trendlines by ParkF"; TradingView has no such script, and ParkF's
"Linreg & Trendlines" matches the description (a 100-bar regression channel plus swing trendlines).

## [_ParkF]Linreg & Trendlines

The script is drawing-only: no `alertcondition`, `plotshape` or strategy calls, so "buy on a break" is
our reading. What the code does:

**Regression channel** (credited to zdmre):
- Inputs: length 100, source close. Three channels are drawn at ±3, ±2 and ±1 standard deviations
  (`useUpperDevInput = true`, so the high/low-extreme deviation is never used).
- `calcSlope` runs only when `barstate.islast`: least squares of `source[i]` on `per = i + 1`
  (i = 0 is the current bar). `intercept` is the fitted value at the current bar (the channel's right end).
- `calcDev`: `stdDev = sqrt(sum((source - fitted)^2) / (length - 1))`.
- Because it is computed on the last bar only, a historical chart shows just the latest channel. Live,
  each new bar is the last bar, so we refit it at every bar close from the last `length` closes.
- **Our signal:** the close crosses above the upper band (k = 2 baseline, user's choice; 1 and 3 in the
  grid): `close[t] > mid[t] + k·sd[t]` and `close[t-1] <= mid[t-1] + k·sd[t-1]`, each bar against its own
  live channel.

**Trendlines** (primary: lookback 25, extension "50"; secondary: lookback 10, extension "25"):
- `o = open[1]`; pivot highs of `close > open[1] ? high : low` with `ta.pivothigh(src, len, len / 2)`.
  `len / 2` is taken as integer division (12 and 5): the result feeds `time[len / 2]`, which only
  compiles with an integer.
- `Ay = fixnan(pivot)`; when `ta.change(Ay) != 0`: `Ax = time[len/2]` (the pivot bar), `By = Ay[1]`,
  `Bx = Ax[1]`, `slope = (ln Ay − ln By) / (Ax − Bx)` (Use Log Chart defaults to true).
- A line is drawn only when the slope is negative for pivot highs (falling resistance) and positive for
  pivot lows (rising support). We use the falling lines from highs only (long only).
- The line runs from (Bx, By) to `Axbis = Ax + mult × (time − time[1]) × 25` (mult 2 primary, 1
  secondary), `extend.none`. A new pivot equal to the previous one changes nothing.
- **Our signal:** the close crosses above any drawn line that was already on the chart at the previous
  bar's close and whose segment still covers the bar.
- Line values are interpolated in log price over wall-clock time (the script works in `xloc.bar_time`).
  TradingView draws the line across bar slots, so across the daily maintenance break or a weekend the
  drawn line and ours can differ.
- Warm-up difference: before the first pivot Pine's `var Ax = 1`, so its first line starts at time 1;
  we draw no line until two real pivots exist.

## Filters and exit (from the user's brief, 2026-12-02)

- **Session VWAP:** `ta.vwap(hlc3)` reset at each CME session (18:00 NY), TradingView's default
  "Session" anchor on a futures chart (the user's choice over the 09:30 day session).
- **15m Donchian trendline signal bullish:** zard96's strategy on all-hours 15m bars (length 60,
  defaults). The last event of the last closed 15m bar was a long entry (close crosses the falling
  upper line), not a long exit (crossunder of the rising lower line or `donchian_mid[1]`).
- **Exit:** the close falls below the Chandelier long stop of the previous bar (highest close of 22 bars
  − 3 × ATR(22)), filled at the next bar's open (the user's choice over an intrabar stop). This is
  the condition that flips everget's direction to short.
