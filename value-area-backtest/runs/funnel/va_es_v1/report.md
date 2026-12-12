# Screening funnel -- va_es_v1 (development stages only)

- Code: `623fe98e69ec` (dirty working tree: True, diff sha256 `91b4c7db1c1a`)
- Config: `configs/funnel/va_funnel_es_v1.yaml` sha256 `fb1491d3d3563edd`; seed 2026121101
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'NQ': '2026-10-16', 'ES': '2026-10-16'}
- Frozen manifest sha256: `7ffb93ea225b0e38` (10 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No config of this value-area engine has been scored on ES futures. ES 2023-2024 gated many other families (mean reversion, Bollinger fades and breakouts, the BB-inside-KC squeeze, noise band, Donchian, MA crossover, Fibonacci and more) and the researcher has read those results. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No metrics of this value-area engine have been computed on ES 2025+. Other families were scored there, so the researcher has seen how that period treated intraday trading.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 5184 | 5184 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 5184 | 5184 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 5184 | 2820 | 2364 | 0 |  | 0 | 54.40 | 54.40 |  |
| 3 performance & risk | hard_gate | 2820 | 11 | 2809 | 0 |  | 0 | 0.21 | 0.39 |  |
| 4 parameter stability | hard_gate | 11 | 11 | 0 | 0 |  | 0 | 0.21 | 100.00 |  |
| 5 time stability | hard_gate | 11 | 11 | 0 | 0 |  | 11 | 0.21 | 100.00 |  |
| 6 deduplication | dedup | 11 | 10 |  |  | 1 |  | 0.19 | 90.91 | best 2 per cluster |
| 7 execution stress | hard_gate | 10 | 10 | 0 | 0 |  | 0 | 0.19 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 10 |  |  |  |  |  |  |  | diagnostic only: unverified: 10 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 2364 |
| s2:hard_reject:years_with_>=10_trades | 1074 |
| s3:hard_reject:net_return | 1743 |
| s3:hard_reject:sharpe | 2809 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | target/invalidate/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | NQ dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_3a96` | timeframe=1min, profile=vol, va=0.6, accept=5m, window=120, open_loc=in_range, prior_close=any, target=poc, stop=ext, invalidate=off | 128/0/3/53 | 184 | 9.5% | 1.8% | 0.94 | -1.8% | 391 | 1.61 | 1.7% | 83.6 | 4/4 | 1.00 | 0.59 | 0.36 | 4 | 4.6% | 0.51 | 0.62 | 8.0% | 6.4% | 10.5% | 8.4%/6.1% | 4.1 (interpolated) | pass | 0.156 (unverified) | -0.20 |
| 2 | `cfg_f3d1` | timeframe=1min, profile=tpo, va=0.6, accept=30m, window=270, open_loc=any, prior_close=inside, target=far, stop=ext, invalidate=off | 82/0/17/24 | 123 | 7.4% | 1.4% | 0.83 | -2.3% | 543 | 1.63 | 2.2% | 56.7 | 4/4 | 0.75 | 0.57 | 0.26 | 4 | 2.1% | 0.72 | 0.78 | 6.4% | 5.3% | 7.0% | 6.8%/5.0% | 4.5 (interpolated) | pass | 0.119 (unverified) | -0.29 |
| 3 | `cfg_c50b` | timeframe=1min, profile=vol, va=0.6, accept=5m, window=270, open_loc=in_range, prior_close=any, target=poc, stop=ext, invalidate=off | 138/0/6/56 | 200 | 8.1% | 1.6% | 0.76 | -3.4% | 391 | 1.45 | 2.0% | 90.9 | 4/4 | 0.75 | 0.54 | 0.22 | 3 | 3.3% | 0.59 | 0.73 | 6.3% | 4.6% | 9.3% | 7.4%/5.9% | 3.4 (interpolated) | pass | 0.086 (unverified) | 0.09 |
| 4 | `cfg_b8f6` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=270, open_loc=any, prior_close=inside, target=far, stop=ext, invalidate=off | 104/0/28/27 | 159 | 8.7% | 1.7% | 0.76 | -2.1% | 417 | 1.49 | 3.7% | 72.8 | 4/4 | 1.00 | 0.46 | 0.30 | 4 | 1.3% | 0.84 | 0.84 | 7.3% | 5.8% | 7.5% | 7.8%/5.5% | 4.1 (interpolated) | pass | 0.093 (unverified) | 0.08 |
| 5 | `cfg_9603` | timeframe=1min, profile=tpo, va=0.7, accept=30m, window=120, open_loc=any, prior_close=inside, target=eod, stop=va0.25, invalidate=on | 0/5/18/78 | 101 | 9.1% | 1.8% | 0.76 | -1.2% | 372 | 1.97 | 1.8% | 46.2 | 4/4 | 1.00 | 0.38 | 0.38 | 3 | 2.5% | 0.72 | 1.12 | 8.3% | 7.5% | 8.1% | 8.9%/5.9% | 6.5 (interpolated) | pass | 0.036 (unverified) | 0.73 |
| 6 | `cfg_328a` | timeframe=1min, profile=range, va=0.6, accept=2x30m, window=270, open_loc=any, prior_close=any, target=eod, stop=va0.25, invalidate=off | 0/0/46/181 | 227 | 16.9% | 3.2% | 0.87 | -3.0% | 292 | 1.67 | 4.0% | 104.0 | 3/3 | 0.67 | 0.32 | 0.55 | 4 | 11.2% | 0.34 | 0.80 | 14.7% | 12.9% | 9.0% | 15.4%/11.4% | 5.3 (interpolated) | pass | 0.078 (unverified) | 0.80 |
| 7 | `cfg_dbba` | timeframe=1min, profile=tpo, va=0.7, accept=30m, window=120, open_loc=any, prior_close=any, target=eod, stop=va0.25, invalidate=on | 0/11/40/176 | 227 | 16.7% | 3.1% | 0.84 | -3.0% | 391 | 1.69 | 3.9% | 103.3 | 4/4 | 1.00 | 0.29 | 0.55 | 3 | 7.5% | 0.55 | 0.83 | 14.1% | 11.7% | 13.4% | 14.8%/10.4% | 5.1 (interpolated) | pass | 0.065 (unverified) | 0.86 |
| 8 | `cfg_006e` | timeframe=1min, profile=range, va=0.6, accept=2x30m, window=270, open_loc=any, prior_close=any, target=eod, stop=va0.25, invalidate=on | 0/4/44/179 | 227 | 15.3% | 2.9% | 0.80 | -3.0% | 292 | 1.61 | 3.9% | 103.8 | 3/3 | 0.67 | 0.33 | 0.47 | 4 | 9.6% | 0.37 | 0.88 | 13.4% | 11.3% | 8.0% | 13.8%/9.5% | 5.0 (interpolated) | pass | 0.056 (unverified) | 0.78 |
| 9 | `cfg_3aa3` | timeframe=1min, profile=tpo, va=0.7, accept=30m, window=120, open_loc=any, prior_close=any, target=eod, stop=va0.25, invalidate=off | 0/0/43/184 | 227 | 17.4% | 3.3% | 0.86 | -3.1% | 386 | 1.71 | 4.0% | 103.3 | 4/4 | 1.00 | 0.28 | 0.58 | 3 | 7.2% | 0.59 | 0.79 | 14.7% | 12.8% | 13.0% | 15.6%/11.3% | 5.2 (interpolated) | pass | 0.075 (unverified) | 0.81 |
| 10 | `cfg_b6c5` | timeframe=1min, profile=vol, va=0.7, accept=2x30m, window=120, open_loc=any, prior_close=any, target=far, stop=va0.25, invalidate=on | 56/4/2/78 | 140 | 6.0% | 1.2% | 0.76 | -3.0% | 387 | 1.51 | 1.3% | 64.3 | 3/3 | 0.67 | 0.17 | 0.59 | 3 | 2.0% | 0.65 | 0.91 | 4.6% | 3.4% | 5.6% | 5.2%/3.3% | 3.6 (interpolated) | pass | 0.060 (unverified) | 0.15 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 0.8% / 0.49 / 38 | -1.2% / -1.45 / 27 | 4.4% / 1.45 / 41 | 0.6% / 0.37 / 45 | 4.7% / 2.33 / 33 |
| 2 | 0.8% / 0.57 / 25 | 1.0% / 1.23 / 22 | 5.3% / 1.99 / 25 | -0.3% / -0.44 / 25 | 0.5% / 0.24 / 26 |
| 3 | -0.6% / -0.23 / 42 | -1.3% / -1.59 / 29 | 4.7% / 1.57 / 43 | 0.5% / 0.34 / 50 | 4.6% / 2.18 / 36 |
| 4 | 0.5% / 0.32 / 31 | 0.2% / 0.16 / 29 | 7.3% / 2.27 / 27 | -0.9% / -0.62 / 40 | 1.5% / 0.55 / 32 |
| 5 | -0.4% / -0.32 / 21 | 0.4% / 0.41 / 18 | 3.5% / 1.15 / 19 | -0.9% / -1.06 / 21 | 6.4% / 1.62 / 22 |
| 6 | 3.4% / 0.80 / 38 | -0.4% / -0.34 / 43 | 3.6% / 0.72 / 51 | 4.3% / 1.48 / 49 | 5.1% / 1.37 / 46 |
| 7 | 0.3% / 0.13 / 39 | -0.8% / -0.60 / 46 | 9.0% / 1.45 / 55 | -0.9% / -0.80 / 43 | 8.6% / 1.78 / 44 |
| 8 | 3.4% / 0.80 / 38 | -0.4% / -0.34 / 43 | 3.6% / 0.72 / 51 | 2.9% / 1.05 / 49 | 5.2% / 1.38 / 46 |
| 9 | 0.2% / 0.07 / 39 | -0.8% / -0.60 / 46 | 8.8% / 1.41 / 55 | -0.8% / -0.70 / 43 | 9.5% / 1.94 / 44 |
| 10 | 1.6% / 1.21 / 22 | -2.3% / -3.44 / 31 | 3.9% / 1.81 / 29 | -0.1% / -0.10 / 28 | 2.8% / 1.33 / 30 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_328a` | 3 | 0.91 | 0.95/0.97 | 0.77/0.88 |
| 1 | `cfg_3a96` | 2 | 0.94 | 0.93/0.93 | 0.82/0.82 |
| 2 | `cfg_dbba` | 2 | 0.99 | 0.99/0.99 | 0.98/0.98 |
| 3 | `cfg_9603` | 1 | n/a | n/a/n/a | n/a/n/a |
| 4 | `cfg_b6c5` | 1 | n/a | n/a/n/a | n/a/n/a |
| 5 | `cfg_b8f6` | 1 | n/a | n/a/n/a | n/a/n/a |
| 6 | `cfg_f3d1` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 8.050e-04 over 5184 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 436.0, participation ratio 23.6, 95%-variance components 143 (rank bound T = 1259); raw grid 5184; raw + known prior 166068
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

- Entry bars are 1-minute ALL-HOURS bars anchored at 18:00 NY (a bar is a day-session bar only if its minute is); the profiles, acceptance, stops and targets use the day-session bars only, and trading happens in the day session only.
- Profiles are built from the PREVIOUS session's day-session 1-minute bars with one-tick bins: vol spreads each bar's volume evenly over the ticks from its low to its high; tpo marks every tick of each 30-minute bracket's range once; the range control is a band centred on that session's (high + low) / 2 whose width is the median (vol value-area width / range) over the last 60 sessions x the range. POC = the heaviest bin (ties: nearest the range middle, then lower); the value area grows from the POC one bin at a time toward the heavier neighbour (both on a tie) until the share is reached.
- No session trades until the range control's 60-session width calibration exists (all profile types share the warm-up); the first session after a contract roll (price_adjustment changed) is skipped.
- Setup: the session's first day-session open is outside the previous value area (below VAL -> long, above VAH -> short), with the open-location and prior-close filters. Acceptance = the FIRST bracket (1 / 5 / 30 minutes from the open) whose close is inside [VAL, VAH], or the first of two consecutive 30-minute bracket closes inside. The decision bar is that bracket's last 1-minute bar; it must close within the window; fill at the next bar's open. At most one trade per session.
- Exits: stop (one tick beyond the session extreme so far, or entry -/+ 0.25 / 0.5 x the value-area width) live inside every bar, fills at the worse of open and stop with stop slippage; target (POC or the far edge) as a resting limit needing a 1-tick trade-through, fills at the better of open and target, a bar touching both is a stop; optional invalidation = a 30-minute bracket close back outside the value area on the entry side, filled at the next open; everything is closed at the session's last day-session bar close.
- Long and short: P&L = side x (exit fill - entry fill) x quantity - commissions; 1 tick of slippage on every fill; sizing is the mean-reversion funnel's (as many whole contracts as equity covers at full contract value, unlevered, compounding).
- Every config's trades are re-derived by an independent bar-by-bar reference loop (src/experiments/va_integrity.py) and must match exactly; the profiles and value areas are checked against literal loops by unit tests and by the look-ahead truncation test.
- Sharpe: daily session-close mark-to-market returns over every trading day (flat days = 0), sqrt(252) annualization, rf = 0, idle cash earns 0.
- Look-ahead truncation test: 40 sampled configs x 3 cut points, failures: 0

## Futures data and execution

- Data: Databento GLBX.MDP3 ohlcv-1m continuous front month by volume (<ROOT>.v.0), built by scripts/build_futures_data.py.
- Rolls: difference back-adjusted at each instrument change (Databento rolls at 00:00 UTC; the 1-minute step there is taken as the roll spread). Point moves are preserved; pre-roll price levels are not real traded prices.
- Session: trades only in each root's day session (src/data/futures.py SESSIONS: NYSE 09:30-16:00 NY for equity indexes, 09:00-14:30 NY for crude, 08:20-13:30 NY for gold, 08:20-15:00 NY for FX and Treasuries; sessions under 5% of normal volume are skipped), on NYSE trading days. The value-area profiles see the day-session bars only.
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
- Profiles use one-tick bins on back-adjusted prices; a 1-minute bar's volume is spread evenly over its range (a bar-level approximation of a trade-by-trade volume profile). The range control's width calibration spans 60 sessions.
- Sizing ignores the stop distance (full equity per trade, as in the other families), so the stops change the exit, not the position size.
