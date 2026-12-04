# Screening funnel -- lt_rty_v1 (development stages only)

- Code: `b787b43e4447` (dirty working tree: True, diff sha256 `7077d5e06d4f`)
- Config: `configs/funnel/lt_funnel_rty_v1.yaml` sha256 `ec1d193633479922`; seed 2026120216
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'RTY': '2026-10-16', 'ES': '2026-10-16'}
- Frozen manifest sha256: `ee1d4a0568541290` (0 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No Linreg & Trendlines config has been scored on RTY futures. RTY 2023-2024 gated other families (MA crossover v1, Donchian v2, mean reversion, squeeze, month end and more), and the researcher has read those results; the GC/NQ/ES/6E/CL/YM Linreg & Trendlines results (incl. the ES, NQ and YM 2025+ holdout) were read before this run. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No Linreg & Trendlines metrics have been computed on RTY futures 2025+. The ES, NQ and YM Linreg & Trendlines holdouts were read on 2026-12-03, and other families were scored on RTY 2025+, so the researcher has seen how that period treated intraday trend following.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 2808 | 2808 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 2808 | 2808 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 2808 | 2787 | 21 | 0 |  | 2802 | 99.25 | 99.25 |  |
| 3 performance & risk | hard_gate | 2787 | 0 | 2787 | 0 |  | 0 | 0.00 | 0.00 |  |
| 4 parameter stability | hard_gate | 0 | 0 | 0 | 0 |  | 0 | 0.00 |  |  |
| 5 time stability | hard_gate | 0 | 0 | 0 | 0 |  | 0 | 0.00 |  |  |
| 6 deduplication | dedup | 0 | 0 |  |  | 0 |  | 0.00 |  | best 2 per cluster |
| 7 execution stress | hard_gate | 0 | 0 | 0 | 0 |  | 0 | 0.00 |  |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 0 |  |  |  |  |  |  |  | diagnostic only:  |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 21 |
| s3:hard_reject:max_drawdown | 606 |
| s3:hard_reject:net_return | 2553 |
| s3:hard_reject:sharpe | 2787 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | signal/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 4.496e-04 over 2808 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 239.0, participation ratio 5.2, 95%-variance components 72 (rank bound T = 1259); raw grid 2808; raw + known prior 117684
- Primary method: li_ji; serial dependence: lag1_effective_n (AR(1) effective n); kurtosis passed as excess
- Calibration verified: **False** -> labels are `unverified` until reviewed

Unresolved:
- Effective-trial count is estimated from the eigen-spectrum of the full-grid development return correlation matrix; the estimate is bounded by the number of days (rank) and the choice of estimator (Li-Ji vs participation ratio) moves DSR materially.
- The earlier ICT Silver Bullet search has no recorded trial count, so it is not included in any trial total.
- Threshold changes across funnel_v1..v3 are additional researcher degrees of freedom not captured by a config count.
- Trial-Sharpe dispersion includes configs with very few trades, whose noisy Sharpe inflates the variance (and so the benchmark).

A candidate can be a research survivor (passes stages 1-7) without passing DSR; the two are reported separately.
ES results are unchanged rules on the development period: supporting evidence, not an independent replication.

## Integrity audit

- Indicators run on ALL-HOURS bars of the entry size (CME Globex, anchored at 18:00 NY, as TradingView draws them); the 15m Donchian-trendline filter runs on all-hours 15m bars built from the entry bars, and its value is used only once its bar has closed (nominal close <= the entry bar's close). A bar is a day-session bar only if every minute in it is.
- Linreg entry: the close crosses above the upper band (lr_band standard deviations) of ParkF's lr_length-bar regression channel, rebuilt at every bar close from the last lr_length closes (the script draws it on the last bar only, so this is its live behaviour).
- Trendline entry: the close crosses above a falling line through two consecutive pivot highs of ParkF's primary (25-bar) or secondary (10-bar) trendlines (pivot source: high if close > open[1], else low), drawn when the second pivot is confirmed and live until its segment ends (50 / 25 bars of the confirmation bar's spacing after the pivot), log-price interpolation in time.
- Filters: the decision bar closes above the session VWAP (hlc3, from 18:00 NY) and the last closed 15m bar's Donchian-trendline signal (zard96, length 60) is a long entry not yet followed by its exit. Fill window from the session open until 30 minutes before the close. Long only.
- Decision at bar k's close while flat, fill at bar k+1's open (a day-session bar of the same session) with market slippage. Flat only at a bar close: an exit signal at bar j fills at j+1's open and the next decision can be j+1; after a stop at bar s the next decision can be s.
- Exit: the close falls below the Chandelier long stop of the previous bar (highest close of 22 bars - ce_mult x ATR(22), everget), at the next open; optional stop = fill-bar open - k x ATR(14) at the decision bar, live intrabar, fills at the worse of open and stop; everything is closed at the session's last day-session bar close.
- Long only: P&L = (exit fill - entry fill) x quantity - commissions; sizing is the mean-reversion funnel's (as many whole contracts as equity covers at full contract value, unlevered, compounding).
- Every config's trades are re-derived by an independent bar-by-bar reference loop (src/experiments/lt_integrity.py) and must match exactly; the indicator ports are checked against literal Pine-loop translations by unit tests and the look-ahead truncation test.
- Sharpe: daily session-close mark-to-market returns over every trading day (flat days = 0), sqrt(252) annualization, rf = 0, idle cash earns 0.
- Look-ahead truncation test: 40 sampled configs x 3 cut points, failures: 0

## Futures data and execution

- Data: Databento GLBX.MDP3 ohlcv-1m continuous front month by volume (<ROOT>.v.0), built by scripts/build_futures_data.py.
- Rolls: difference back-adjusted at each instrument change (Databento rolls at 00:00 UTC; the 1-minute step there is taken as the roll spread). Point moves are preserved; pre-roll price levels are not real traded prices.
- Session: trades only in each root's day session (src/data/futures.py SESSIONS: NYSE 09:30-16:00 NY for equity indexes, 09:00-14:30 NY for crude, 08:20-13:30 NY for gold, 08:20-15:00 NY for FX and Treasuries; sessions under 5% of normal volume are skipped), on NYSE trading days. Unlike the other families, the indicators also see the overnight Globex bars (the strategy is read off a full-session TradingView chart).
- Sizing: whole contracts, as many as equity covers at full contract value (unadjusted price x multiplier) -- unlevered, compounding. Quantities in the trade log are contracts x multiplier.
- Costs: slippage in ticks per side (stops too) plus commission per contract per side, from the execution YAML; cost stress scales both.
- Rolls happen outside the day session (Databento rolls at 00:00 UTC), so no trade straddles a roll. Indicators that reach back across a roll use back-adjusted prices.

## Unresolved assumptions

- Drawdown limit -30% is reused from the SPY funnels; it was not separately approved for unlevered futures sizing.
- Drawdown is measured on daily session-close mark-to-market; intraday drawdown is deeper.
- rf = 0 and idle cash earns 0. Unlevered futures sit mostly in cash (T-bill interest in reality), so returns vs. a real account are understated in high-rate years while Sharpe vs. cash is unaffected by that choice.
- Variable cost stress scales per-contract commission and slippage ticks together.
- Trades are attributed to the year/window of their entry session; a position open at the development end is force-closed and excluded from completed-trade counts.
- Whole-contract granularity: at ~$1M equity the position is a handful of ES contracts, so position size steps with price; results are sensitive to starting equity at small sizes.
- All lengths count bars of the config's timeframe over ALL-HOURS bars across sessions; the script's and the brief's fixed settings (trendline pivots 25 / 10, Donchian 60 on 15m, Chandelier 22) are reused unchanged on every market and on 15m bars.
- ParkF's trendlines live in time (xloc.bar_time): a line's value is interpolated in log price over wall-clock time, while TradingView draws it across bar slots, so across the daily break or a weekend the drawn line and this one can differ.
- The regression channel and the trendlines are rebuilt as live (the script draws the channel on the last bar only); a break is judged against the channel / line as it stood at each bar's close.
- Sizing ignores the stop distance (full equity per trade, as in the other families), so the stops change the exit, not the position size.
