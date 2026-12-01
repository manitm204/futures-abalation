# Screening funnel -- dn_ym_v2_15m (development stages only)

- Code: `71f067eb704f` (dirty working tree: True, diff sha256 `ce278d4e8561`)
- Config: `configs/funnel/dn_funnel_ym_v2_15m.yaml` sha256 `d1f610efe7fcf08e`; seed 2026112911
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'ES': '2026-10-16', 'YM': '2026-10-16'}
- Frozen manifest sha256: `3d17c3f3accda07e` (2 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No Donchian strategy has been scored on YM futures. YM 2023-2024 gated other families (and the ES/NQ Donchian v1 results, which covered 2023-2024, shaped this grid), and the researcher has read those results; the grid itself comes from SPY/QQQ results that covered 2023-2024 too. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No Donchian metrics have been computed on YM futures 2025+; the NQ v1 Donchian holdout was read on 2026-11-29. Other families were scored there, and the SPY/QQQ Donchian ablation read the ETF 2025-2026 holdout, so the researcher has seen how that period treated intraday breakouts.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 4608 | 4608 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 4608 | 4608 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 4608 | 4482 | 126 | 0 |  | 3910 | 97.27 | 97.27 |  |
| 3 performance & risk | hard_gate | 4482 | 6 | 4476 | 0 |  | 0 | 0.13 | 0.13 |  |
| 4 parameter stability | hard_gate | 6 | 6 | 0 | 0 |  | 0 | 0.13 | 100.00 |  |
| 5 time stability | hard_gate | 6 | 6 | 0 | 0 |  | 0 | 0.13 | 100.00 |  |
| 6 deduplication | dedup | 6 | 2 |  |  | 4 |  | 0.04 | 33.33 | best 2 per cluster |
| 7 execution stress | hard_gate | 2 | 2 | 0 | 0 |  | 0 | 0.04 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 2 |  |  |  |  |  |  |  | diagnostic only: unverified: 2 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 126 |
| s3:hard_reject:max_drawdown | 490 |
| s3:hard_reject:net_return | 3566 |
| s3:hard_reject:sharpe | 4476 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | target/eod/stop/trail exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_1081` | timeframe=15min, channel_lookback=80, exit_ratio=0.5, buffer_atr=0.0, stop=1.5, target_r=2.0, direction=long, trend_filter=none, day_bias=none, entry_window=skip_30, vol_filter=1.5, max_trades_day=0 | 15/47/42/0 | 104 | 8.2% | 1.6% | 0.82 | -2.4% | 468 | 1.67 | 4.1% | 45.2 | 5/5 | 1.00 | 0.65 | 0.17 | 3 | 3.6% | 0.56 | 0.79 | 7.7% | 7.1% | 5.7% | 7.5%/4.8% | 8.5 (interpolated) | pass | 0.302 (unverified) | 0.31 |
| 2 | `cfg_54c9` | timeframe=15min, channel_lookback=80, exit_ratio=1.0, buffer_atr=0.0, stop=1.5, target_r=2.0, direction=long, trend_filter=none, day_bias=none, entry_window=skip_30, vol_filter=1.5, max_trades_day=0 | 15/47/42/0 | 104 | 8.2% | 1.6% | 0.82 | -2.4% | 468 | 1.67 | 4.1% | 45.2 | 6/6 | 1.00 | 0.66 | 0.16 | 3 | 3.6% | 0.56 | 0.79 | 7.7% | 7.1% | 5.7% | 7.5%/5.4% | 8.5 (interpolated) | pass | 0.302 (unverified) | 0.31 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | -0.0% / -0.01 / 22 | -0.8% / -0.64 / 29 | 3.6% / 1.22 / 16 | 0.8% / 0.80 / 17 | 4.5% / 1.82 / 20 |
| 2 | -0.0% / -0.01 / 22 | -0.8% / -0.64 / 29 | 3.6% / 1.22 / 16 | 0.8% / 0.80 / 17 | 4.5% / 1.82 / 20 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_1081` | 6 | 1.00 | 1.00/1.00 | 1.00/1.00 |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 4.944e-04 over 4608 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 264.0, participation ratio 6.6, 95%-variance components 62 (rank bound T = 1259); raw grid 4608; raw + known prior 1016160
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

- Channel at bar k uses bars k-N .. k-1 only: upper = max high, lower = min low over the previous N bars of the config's timeframe. Indicators (channel, ATR(14), EMA(200), the 20-bar volume mean) run over the RTH bar series across sessions, so long channels reach back into earlier sessions.
- Breakout: close_k > upper + buffer_atr x ATR(14)[k] (long) / close_k < lower - buffer_atr x ATR(14)[k] (short), and the bar before was not already beyond its own threshold (first close beyond the channel). It fills at the NEXT bar's open with market slippage, in the same session.
- Filters known at bar k's close: direction; ema200 (close above for a long / below for a short); with_day (close above / below the session's first open); after_1000 (bar k closes at or after 10:00 ET); vol 1.5 (volume_k >= 1.5 x the mean of the previous 20 bars); max_trades_day 1 (one entry per session); no decision on the session's last bar or under 30 minutes before its last close; no decision while a position is open.
- Stop = entry open -/+ k x ATR(14)[e-1] (the ATR known before the fill) or the channel midpoint at bar k; R = entry open (before slippage) to stop; target = entry +/- target_r x R. Trailing exit (exit_ratio): the protective level at bar j is the tighter of the stop and the M-bar lowest low (long) / highest high (short) of bars j-M .. j-1, M = floor(N x ratio).
- Protective level and target are live intrabar from the entry bar (filled at its open); a bar touching both counts as the protective exit (conservative). Protective exits fill at the worse of open and level, targets at the better of open and target, each with slippage.
- Every position still open on the session's last bar is closed at that bar's CLOSE (market-on-close with the same slippage); nothing is held overnight.
- Long and short: P&L = side x (exit fill - entry fill) x quantity - commissions; sizing is the mean-reversion funnel's (as many whole contracts as equity covers at full contract value, unlevered, compounding).
- Development backtests run on data physically truncated at the development end; the final session's trade is closed at the last development bar and flagged forced (not counted as completed).
- Sharpe: daily session-close mark-to-market returns over every trading day (flat days = 0), sqrt(252) annualization, rf = 0, idle cash earns 0.
- Look-ahead truncation test: 40 sampled configs x 3 cut points, failures: 0

## Futures data and execution

- Data: Databento GLBX.MDP3 ohlcv-1m continuous front month by volume (<ROOT>.v.0), built by scripts/build_futures_data.py.
- Rolls: difference back-adjusted at each instrument change (Databento rolls at 00:00 UTC; the 1-minute step there is taken as the roll spread). Point moves are preserved; pre-roll price levels are not real traded prices.
- Session: each root's day session only (src/data/futures.py SESSIONS: NYSE 09:30-16:00 NY for equity indexes, 09:00-14:30 NY for crude, 08:20-13:30 NY for gold, 08:20-15:00 NY for FX; sessions under 5% of normal volume are skipped), on NYSE trading days; overnight Globex bars are not traded or used in indicators.
- Sizing: whole contracts, as many as equity covers at full contract value (unadjusted price x multiplier) -- unlevered, compounding. Quantities in the trade log are contracts x multiplier.
- Costs: slippage in ticks per side (stops too) plus commission per contract per side, from the execution YAML; cost stress scales both.
- Rolls happen outside the day session (Databento rolls at 00:00 UTC) and every position is flat by the session close, so no trade straddles a roll. A channel that reaches back across a roll uses back-adjusted prices, so its levels are consistent with the current contract.

## Unresolved assumptions

- Drawdown limit -30% is reused from the SPY funnels; it was not separately approved for unlevered futures sizing.
- Drawdown is measured on daily session-close mark-to-market; intraday drawdown is deeper.
- rf = 0 and idle cash earns 0. Unlevered futures sit mostly in cash (T-bill interest in reality), so returns vs. a real account are understated in high-rate years while Sharpe vs. cash is unaffected by that choice.
- Variable cost stress scales per-contract commission and slippage ticks together.
- Trades are attributed to the year/window of their entry session; a position open at the development end is force-closed and excluded from completed-trade counts.
- Whole-contract granularity: at ~$1M equity the position is a handful of ES contracts, so position size steps with price; results are sensitive to starting equity at small sizes.
- All lengths (channel, trailing exit, ATR(14), EMA(200), 20-bar volume mean) count bars of the config's timeframe and run across sessions over RTH bars only; the overnight gap enters the first bars of each session.
- Bar data cannot order events inside a bar: a protective level and a target in the same bar count as the protective exit (conservative).
- Targets fill as if they were market orders at the target (with slippage), not as resting limits that may or may not be filled at the touch.
- Sizing ignores the stop distance (full equity per trade, as in the other families), so the stops change the exit, not the position size.
- Volume is the continuous front-month 1-minute volume summed into the bar; around rolls the front month's volume is lower, which can change the volume filter there.
