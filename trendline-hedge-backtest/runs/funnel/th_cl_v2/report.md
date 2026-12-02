# Screening funnel -- th_cl_v2 (development stages only)

- Code: `da230f9080e6` (dirty working tree: True, diff sha256 `ecdc5b7b50df`)
- Config: `configs/funnel/th_funnel_cl_v2.yaml` sha256 `ce13cccfcb6b04bd`; seed 2026120203
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'CL': '2026-10-16', 'GC': '2026-10-16'}
- Frozen manifest sha256: `6f4f4a157e96f3cd` (0 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No Trendline Hedge has been scored on CL futures. CL 2023-2024 gated other families (Donchian v2, MA crossover v2, mean reversion, squeeze and more), and the researcher has read those results; the NQ Trendline Hedge results (incl. NQ 2025+) shaped this grid. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No Trendline Hedge metrics have been computed on CL futures 2025+. The NQ Trendline Hedge holdout was read on 2026-12-02, and other families were scored on CL 2025+, so the researcher has seen how that period treated intraday trend following.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 960 | 960 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 960 | 960 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 960 | 960 | 0 | 0 |  | 960 | 100.00 | 100.00 |  |
| 3 performance & risk | hard_gate | 960 | 0 | 960 | 0 |  | 0 | 0.00 | 0.00 |  |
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
| s3:hard_reject:max_drawdown | 940 |
| s3:hard_reject:net_return | 960 |
| s3:hard_reject:sharpe | 960 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | signal/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | GC dev SR |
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
- Trial-Sharpe variance (per period): 7.222e-04 over 960 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 73.0, participation ratio 2.3, 95%-variance components 19 (rank bound T = 1258); raw grid 960; raw + known prior 94346
- Primary method: li_ji; serial dependence: lag1_effective_n (AR(1) effective n); kurtosis passed as excess
- Calibration verified: **False** -> labels are `unverified` until reviewed

Unresolved:
- Effective-trial count is estimated from the eigen-spectrum of the full-grid development return correlation matrix; the estimate is bounded by the number of days (rank) and the choice of estimator (Li-Ji vs participation ratio) moves DSR materially.
- The earlier ICT Silver Bullet search has no recorded trial count, so it is not included in any trial total.
- Threshold changes across funnel_v1..v3 are additional researcher degrees of freedom not captured by a config count.
- Trial-Sharpe dispersion includes configs with very few trades, whose noisy Sharpe inflates the variance (and so the benchmark).

A candidate can be a research survivor (passes stages 1-7) without passing DSR; the two are reported separately.
GC results are unchanged rules on the development period: supporting evidence, not an independent replication.

## Integrity audit

- Indicators run on ALL-HOURS bars of the entry size (CME Globex, anchored at 18:00 NY, as TradingView draws them); the 15m trend EMAs and the 1h RSI run on all-hours bars of that size built from the entry bars, and a higher-timeframe value is used only once its bar has closed (nominal close <= the entry bar's close). A bar is a day-session bar only if every minute in it is.
- Two-Way: a Simple Auto Trend Lines 'Crossed & Closed' alert, replayed as live (the script rebuilds its lines on the last bar only, so each bar's line set is rebuilt from the pivots confirmed by that bar); bars with both a long and a short alert are skipped. Filters: the last closed 1h RSI-trendline signal agrees (rsi_filter = tl; an approximation of OskarGallard's script, see pine/SOURCES.md) and the Chandelier Exit direction agrees. Fill window [open, open + tw_cutoff) minutes.
- Donchian: the close crosses zard96's falling upper trendline, the last closed 15m EMA(38) > EMA(62) (dn_trend = on) and the close is above EMA(200) of the entry bars. Fill window from the open until 30 minutes before the session close. Long only.
- Decision at bar k's close while flat, fill at bar k+1's open (a day-session bar of the same session) with market slippage; Donchian wins a same-bar tie. Flat only at a bar close: an exit signal at bar j fills at j+1's open and the next decision can be j+1; after a stop at bar s the next decision can be s.
- Exits: Two-Way when the Chandelier flips against the trade, Donchian when the close crosses under the midpoint or the rising lower line (orig) / the midpoint (mid), both at the next open; optional stop = fill-bar open -/+ k x ATR(14) at the decision bar, live intrabar, fills at the worse of open and stop; everything is closed at the session's last day-session bar close.
- Long and short: P&L = side x (exit fill - entry fill) x quantity - commissions; sizing is the mean-reversion funnel's (as many whole contracts as equity covers at full contract value, unlevered, compounding).
- Every config's trades are re-derived by an independent bar-by-bar reference loop (src/experiments/th_integrity.py) and must match exactly; the indicator ports are covered by hand-worked unit tests and the look-ahead truncation test.
- Sharpe: daily session-close mark-to-market returns over every trading day (flat days = 0), sqrt(252) annualization, rf = 0, idle cash earns 0.
- Look-ahead truncation test: 40 sampled configs x 3 cut points, failures: 0

## Futures data and execution

- Data: Databento GLBX.MDP3 ohlcv-1m continuous front month by volume (<ROOT>.v.0), built by scripts/build_futures_data.py.
- Rolls: difference back-adjusted at each instrument change (Databento rolls at 00:00 UTC; the 1-minute step there is taken as the roll spread). Point moves are preserved; pre-roll price levels are not real traded prices.
- Session: trades only in each root's day session (src/data/futures.py SESSIONS: NYSE 09:30-16:00 NY for equity indexes, 09:00-14:30 NY for crude, 08:20-13:30 NY for gold, 08:20-15:00 NY for FX and Treasuries; sessions under 5% of normal volume are skipped), on NYSE trading days. Unlike the other families, the indicators also see the overnight Globex bars (the video's TradingView chart shows the full session).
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
- All lengths count bars of the config's timeframe over ALL-HOURS bars across sessions; the video's settings (pivot strength 5, Donchian 60, Chandelier 22, EMA 38/62 on 15m, RSI on 1h) were chosen for NQ 5m and are reused unchanged on every market and on 15m bars.
- The Two-Way and Donchian clock windows of the video (NQ 09:30-11:30 and 09:30-15:30) are restated as minutes from each market's day-session open and to its close.
- Sizing ignores the stop distance (full equity per trade, as in the other families), so the stops change the exit, not the position size.
