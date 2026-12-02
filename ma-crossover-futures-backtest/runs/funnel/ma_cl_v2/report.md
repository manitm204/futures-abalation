# Screening funnel -- ma_cl_v2 (development stages only)

- Code: `da230f9080e6` (dirty working tree: True, diff sha256 `8e9222858fa6`)
- Config: `configs/funnel/ma_funnel_cl_v2.yaml` sha256 `3a361e882dfb4ed7`; seed 2026120102
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'CL': '2026-10-16', 'GC': '2026-10-16'}
- Frozen manifest sha256: `16631387620c3ebf` (6 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No MA crossover has been scored on CL futures. CL 2023-2024 gated other families (Donchian v2, mean reversion, squeeze and more), and the researcher has read those results; the ES/NQ MA v1 results (which covered 2023-2024 and the 2025+ holdout) shaped this grid. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No MA crossover metrics have been computed on CL futures 2025+. The ES/NQ MA holdout was read on 2026-11-30, and other families were scored on CL 2025+, so the researcher has seen how that period treated trend following.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 2916 | 2916 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 2916 | 2916 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 2916 | 2415 | 501 | 0 |  | 2310 | 82.82 | 82.82 |  |
| 3 performance & risk | hard_gate | 2415 | 8 | 2407 | 0 |  | 0 | 0.27 | 0.33 |  |
| 4 parameter stability | hard_gate | 8 | 7 | 1 | 0 |  | 0 | 0.24 | 87.50 |  |
| 5 time stability | hard_gate | 7 | 7 | 0 | 0 |  | 7 | 0.24 | 100.00 |  |
| 6 deduplication | dedup | 7 | 6 |  |  | 1 |  | 0.21 | 85.71 | best 2 per cluster |
| 7 execution stress | hard_gate | 6 | 6 | 0 | 0 |  | 0 | 0.21 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 6 |  |  |  |  |  |  |  | diagnostic only: unverified: 6 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 501 |
| s2:hard_reject:years_with_>=10_trades | 301 |
| s3:hard_reject:max_drawdown | 2087 |
| s3:hard_reject:net_return | 1549 |
| s3:hard_reject:sharpe | 2374 |
| s4:hard_reject:local_median_sharpe | 1 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | cross/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | GC dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_8449` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=144, direction=long, hold=overnight, stop=3.0, filter=sep0.5 | 50/0/66 | 116 | 156.6% | 20.8% | 0.83 | -28.0% | 396 | 1.62 | 47.7% | 21.6 | 5/5 | 1.00 | 0.40 | 0.43 | 4 | 49.3% | 0.44 | 1.40 | 150.7% | 145.3% | 112.8% | 145.4%/39.9% | 20.8 (interpolated) | pass | 0.112 (unverified) | 0.07 |
| 2 | `cfg_a999` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=610, direction=long, hold=session, stop=1.5, filter=sep0.5 | 8/86/68 | 162 | 29.9% | 5.4% | 0.82 | -8.6% | 342 | 1.44 | 7.3% | 28.8 | 3/3 | 0.67 | 0.47 | 0.35 | 4 | 16.6% | 0.38 | 0.68 | 25.7% | 22.1% | 13.9% | 23.0%/15.0% | 5.2 (interpolated) | pass | 0.095 (unverified) | -0.28 |
| 3 | `cfg_4f06` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=610, direction=long, hold=session, stop=1.5, filter=sep0.5 | 1/69/54 | 124 | 24.2% | 4.4% | 0.75 | -7.0% | 365 | 1.49 | 5.4% | 21.9 | 3/3 | 0.67 | 0.17 | 0.58 | 4 | 10.9% | 0.55 | 0.82 | 21.5% | 18.1% | 12.7% | 19.2%/12.5% | 5.3 (interpolated) | pass | 0.082 (unverified) | 0.26 |
| 4 | `cfg_c65f` | timeframe=1h, ma_type=SMA, fast_length=21, slow_length=34, direction=long, hold=overnight, stop=1.5, filter=off | 48/0/71 | 119 | 146.9% | 19.9% | 0.84 | -28.4% | 396 | 1.60 | 37.7% | 19.2 | 3/3 | 1.00 | 0.60 | 0.24 | 4 | 20.3% | 0.63 | 1.17 | 140.5% | 136.1% | 183.7% | 137.3%/53.9% | 19.0 (interpolated) | pass | 0.107 (unverified) | -0.07 |
| 5 | `cfg_34ea` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=610, direction=long, hold=session, stop=1.5, filter=off | 21/99/69 | 189 | 30.7% | 5.5% | 0.81 | -11.1% | 356 | 1.40 | 8.0% | 34.4 | 3/3 | 0.67 | 0.47 | 0.34 | 5 | 20.1% | 0.32 | 0.68 | 25.2% | 21.5% | 14.0% | 22.9%/12.8% | 4.7 (interpolated) | pass | 0.090 (unverified) | -0.27 |
| 6 | `cfg_d093` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=610, direction=both, hold=session, stop=1.5, filter=off | 44/181/135 | 360 | 42.6% | 7.4% | 0.76 | -10.7% | 374 | 1.26 | 14.7% | 65.8 | 3/3 | 0.67 | 0.45 | 0.31 | 5 | 28.7% | 0.33 | 0.70 | 33.8% | 25.3% | 11.7% | 35.5%/20.0% | 3.6 (interpolated) | pass | 0.072 (unverified) | -0.10 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 2.5% / 0.24 / 21 | -6.2% / -0.25 / 25 | 71.8% / 1.53 / 21 | 36.8% / 1.71 / 24 | 13.6% / 0.56 / 25 |
| 2 | 0.6% / 0.15 / 39 | 11.3% / 1.50 / 39 | -0.2% / 0.01 / 21 | 7.6% / 1.33 / 27 | 8.0% / 1.05 / 36 |
| 3 | 0.3% / 0.10 / 27 | 5.6% / 0.80 / 36 | -5.1% / -0.89 / 16 | 10.3% / 1.99 / 19 | 12.0% / 1.54 / 26 |
| 4 | 1.3% / 0.16 / 23 | -13.3% / -0.80 / 29 | 105.3% / 1.87 / 22 | 34.9% / 1.78 / 22 | 1.5% / 0.18 / 23 |
| 5 | 0.7% / 0.17 / 46 | 9.4% / 1.18 / 47 | 2.6% / 0.38 / 22 | 8.8% / 1.48 / 30 | 6.3% / 0.79 / 44 |
| 6 | 1.7% / 0.27 / 83 | 11.4% / 1.06 / 87 | 2.1% / 0.31 / 49 | 11.3% / 1.28 / 52 | 10.8% / 0.79 / 89 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_a999` | 2 | 0.96 | 0.95/0.95 | 0.90/0.90 |
| 1 | `cfg_8449` | 3 | 0.83 | 0.68/0.77 | 0.58/0.71 |
| 2 | `cfg_4f06` | 1 | n/a | n/a/n/a | n/a/n/a |
| 3 | `cfg_d093` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 8.453e-04 over 2916 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 358.0, participation ratio 11.2, 95%-variance components 144 (rank bound T = 1258); raw grid 2916; raw + known prior 428244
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

- MAs (EMA alpha 2/(n+1) seeded with the first close, or SMA) of closes run over the RTH bar series across sessions; regime_k = sign(fast_k - slow_k); a run is a stretch of bars with one regime and is armed only if it began with a real cross (the bar before had both MAs defined).
- Entry decision at bar k's close while flat: first bar of an armed run whose side the direction allows, ADX(14)[k] >= threshold if on; session mode also skips bars within 30 minutes of the session's last close except the last bar itself (which fills at the next session open). Fills at the NEXT bar's open with market slippage.
- Exits: cross back (first bar j >= entry with a different regime) exits at bar j+1's open; optional stop = entry open -/+ k x ATR(14)[e-1], live intrabar, fills at the worse of open and stop; session mode closes at the session's last bar close and re-enters next session if the run is still armed. A stop-out disarms the run. With direction = both, a cross back reverses at the same open.
- Overnight mode holds across sessions and is marked to market at each session close; stops can only trigger on RTH bars, so an overnight gap through the stop fills at the next open.
- Long and short: P&L = side x (exit fill - entry fill) x quantity - commissions; sizing is the mean-reversion funnel's (as many whole contracts as equity covers at full contract value, unlevered, compounding).
- Development backtests run on data physically truncated at the development end; the final trade is closed at the last development bar and flagged forced (not counted as completed).
- Sharpe: daily session-close mark-to-market returns over every trading day (flat days = 0), sqrt(252) annualization, rf = 0, idle cash earns 0.
- Look-ahead truncation test: 40 sampled configs x 3 cut points, failures: 0

## Futures data and execution

- Data: Databento GLBX.MDP3 ohlcv-1m continuous front month by volume (<ROOT>.v.0), built by scripts/build_futures_data.py.
- Rolls: difference back-adjusted at each instrument change (Databento rolls at 00:00 UTC; the 1-minute step there is taken as the roll spread). Point moves are preserved; pre-roll price levels are not real traded prices.
- Session: each root's day session only (src/data/futures.py SESSIONS: NYSE 09:30-16:00 NY for equity indexes, 09:00-14:30 NY for crude, 08:20-13:30 NY for gold, 08:20-15:00 NY for FX; sessions under 5% of normal volume are skipped), on NYSE trading days; overnight Globex bars are not traded or used in indicators.
- Sizing: whole contracts, as many as equity covers at full contract value (unadjusted price x multiplier) -- unlevered, compounding. Quantities in the trade log are contracts x multiplier.
- Costs: slippage in ticks per side (stops too) plus commission per contract per side, from the execution YAML; cost stress scales both.
- Rolls happen outside the day session (Databento rolls at 00:00 UTC). Session-mode trades never straddle a roll; overnight-mode trades can, and earn the back-adjusted (continuous) move with no extra roll cost charged. MAs that reach back across a roll use back-adjusted prices.

## Unresolved assumptions

- Drawdown limit -30% is reused from the SPY funnels; it was not separately approved for unlevered futures sizing.
- Drawdown is measured on daily session-close mark-to-market; intraday drawdown is deeper.
- rf = 0 and idle cash earns 0. Unlevered futures sit mostly in cash (T-bill interest in reality), so returns vs. a real account are understated in high-rate years while Sharpe vs. cash is unaffected by that choice.
- Variable cost stress scales per-contract commission and slippage ticks together.
- Trades are attributed to the year/window of their entry session; a position open at the development end is force-closed and excluded from completed-trade counts.
- Whole-contract granularity: at ~$1M equity the position is a handful of ES contracts, so position size steps with price; results are sensitive to starting equity at small sizes.
- All lengths (MAs, ATR(14), ADX(14)) count bars of the config's timeframe and run across sessions over RTH bars only; the overnight gap enters the first bars of each session.
- Overnight Globex bars are not in the data: an overnight-mode position's overnight move is taken at the next RTH open, and no stop can trigger overnight (a real account would be stopped earlier, at a better or worse price).
- Sizing ignores the stop distance (full equity per trade, as in the other families), so the stops change the exit, not the position size.
