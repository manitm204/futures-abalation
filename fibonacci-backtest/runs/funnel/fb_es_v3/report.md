# Screening funnel -- fb_es_v3 (development stages only)

- Code: `b787b43e4447` (dirty working tree: True, diff sha256 `eec855afe3fd`)
- Config: `configs/funnel/fb_funnel_es_v3.yaml` sha256 `41efa909013a6d93`; seed 2026120411
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'ES': '2026-10-16', 'NQ': '2026-10-16'}
- Frozen manifest sha256: `483870751f92c80c` (0 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No Fibonacci config has been scored on ES before this run. ES 2023-2024 gated many other families and the researcher has read those results. The v3 grid was shaped only by RTY Fibonacci results. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No Fibonacci metrics have been computed on ES 2025+. Other families were scored on ES 2025+, and the RTY Fibonacci v2 holdout was read on 2026-12-04 (#50 passed, #18 failed) before this grid was set.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 1920 | 1920 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 1920 | 1920 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 1920 | 1728 | 192 | 0 |  | 1053 | 90.00 | 90.00 |  |
| 3 performance & risk | hard_gate | 1728 | 0 | 1728 | 0 |  | 0 | 0.00 | 0.00 |  |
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
| s2:hard_reject:completed_trades | 192 |
| s3:hard_reject:net_return | 1492 |
| s3:hard_reject:sharpe | 1728 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | target/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | NQ dev SR |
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
- Trial-Sharpe variance (per period): 7.612e-04 over 1920 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 231.0, participation ratio 13.5, 95%-variance components 88 (rank bound T = 1259); raw grid 1920; raw + known prior 40554
- Primary method: li_ji; serial dependence: lag1_effective_n (AR(1) effective n); kurtosis passed as excess
- Calibration verified: **False** -> labels are `unverified` until reviewed

Unresolved:
- Effective-trial count is estimated from the eigen-spectrum of the full-grid development return correlation matrix; the estimate is bounded by the number of days (rank) and the choice of estimator (Li-Ji vs participation ratio) moves DSR materially.
- The earlier ICT Silver Bullet search has no recorded trial count, so it is not included in any trial total.
- Threshold changes across funnel_v1..v3 are additional researcher degrees of freedom not captured by a config count.
- Trial-Sharpe dispersion includes configs with very few trades, whose noisy Sharpe inflates the variance (and so the benchmark).

A candidate can be a research survivor (passes stages 1-7) without passing DSR; the two are reported separately.
NQ results are unchanged rules on the development period: supporting evidence, not an independent replication.

## Integrity audit

- Legs, ATR(14), the EMA(200) and the session VWAP run on ALL-HOURS bars of the entry size (CME Globex, anchored at 18:00 NY). A bar is a day-session bar only if every minute in it is; trading happens in the day session only.
- Legs: pivotN = the last confirmed N-bar pivot low -> the highest high since it, built when an N-bar pivot high confirms (N bars after the pivot bar; down-legs mirror it), kept only if the origin was not undercut and the leg is >= 2 x ATR(14); overnight = the session's Globex bars before its first day-session bar; prior_rth = the previous session's day-session bars (up-leg if the high printed after the low). A newer leg replaces the old one; session legs expire at the session close.
- Level P = extreme - level x leg. First touch only: the price must not have reached P between the leg's extreme and the moment the order goes live. The order is cancelled once a bar trades beyond the extreme (that bar itself still counts, the worse case).
- Limit trigger: filled in bar j when the bar trades 1 tick through P, at the better of P and the bar's open; the trend filter is judged at bar j-1's close. Close trigger: bar k touches P and closes back on the leg's side, trend judged at k, fill at bar k+1's open. Entries only from the session open until 30 minutes before the close; one trade per leg, one position at a time.
- Stop (origin / P - 0.25 leg / entry - 1.5 ATR(14)) live from the fill bar, fills at the worse of open and stop with stop slippage. Target (swing / 1.272 / 1.618 extension / 2R) is a limit that needs a 1-tick trade-through, never on a limit order's own fill bar; a bar that hits both is a stop. Everything is closed at the session's last day-session bar close.
- Long and short (the leg's direction): P&L = side x (exit fill - entry fill) x quantity - commissions; 1 tick of slippage on every fill including the limit entry and target; sizing is the mean-reversion funnel's (as many whole contracts as equity covers at full contract value, unlevered, compounding).
- Every config's trades are re-derived by an independent bar-by-bar reference loop (src/experiments/fb_integrity.py) and must match exactly; the leg tables are checked against literal loops by unit tests and the look-ahead truncation test.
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
