# Screening funnel -- fb_rty_v1 (development stages only)

- Code: `b787b43e4447` (dirty working tree: True, diff sha256 `eec855afe3fd`)
- Config: `configs/funnel/fb_funnel_rty_v1.yaml` sha256 `edb3109521dd26e0`; seed 2026120302
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'ES': '2026-10-16', 'RTY': '2026-10-16'}
- Frozen manifest sha256: `7f6eda211f557b0d` (17 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No Fibonacci config has been scored on RTY futures. RTY 2023-2024 gated other families (MA crossover v1, Donchian v2, Linreg & Trendlines v1, mean reversion, squeeze, month end and more), and the researcher has read those results. Run alongside NQ with the same grid; no NQ Fibonacci result shaped it. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No Fibonacci metrics have been computed on RTY futures 2025+. Other families were scored on RTY 2025+ (the month-end #7 live pick among them), so the researcher has seen how that period treated RTY.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 5184 | 5184 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 5184 | 5184 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 5184 | 3806 | 1378 | 0 |  | 2409 | 73.42 | 73.42 |  |
| 3 performance & risk | hard_gate | 3806 | 21 | 3785 | 0 |  | 0 | 0.41 | 0.55 |  |
| 4 parameter stability | hard_gate | 21 | 18 | 3 | 0 |  | 0 | 0.35 | 85.71 |  |
| 5 time stability | hard_gate | 18 | 18 | 0 | 0 |  | 16 | 0.35 | 100.00 |  |
| 6 deduplication | dedup | 18 | 17 |  |  | 1 |  | 0.33 | 94.44 | best 2 per cluster |
| 7 execution stress | hard_gate | 17 | 17 | 0 | 0 |  | 0 | 0.33 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 17 |  |  |  |  |  |  |  | diagnostic only: unverified: 17 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 1378 |
| s2:hard_reject:years_with_>=10_trades | 1068 |
| s3:hard_reject:max_drawdown | 161 |
| s3:hard_reject:net_return | 2830 |
| s3:hard_reject:sharpe | 3785 |
| s4:hard_reject:local_median_sharpe | 3 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | target/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_465e` | timeframe=15min, anchor=pivot10, level=0.618, trigger=close, trend=vwap, stop=atr1.5, target=ext1.618 | 50/23/82 | 155 | 23.1% | 4.3% | 1.07 | -2.3% | 312 | 1.72 | 2.9% | 70.2 | 2/2 | 1.00 | 0.67 | 0.40 | 4 | 13.5% | 0.42 | 0.55 | 21.5% | 20.0% | 6.7% | 21.3%/17.9% | 8.9 (interpolated) | pass | 0.127 (unverified) | -0.04 |
| 2 | `cfg_6558` | timeframe=15min, anchor=pivot10, level=0.618, trigger=close, trend=vwap, stop=leg0.25, target=ext1.618 | 55/30/70 | 155 | 22.0% | 4.1% | 0.94 | -5.2% | 661 | 1.60 | 3.7% | 70.6 | 2/2 | 1.00 | 0.54 | 0.41 | 4 | 11.2% | 0.49 | 0.55 | 20.8% | 19.3% | 12.9% | 20.3%/16.1% | 8.5 (interpolated) | pass | 0.091 (unverified) | -0.29 |
| 3 | `cfg_81f5` | timeframe=15min, anchor=pivot10, level=0.618, trigger=close, trend=none, stop=atr1.5, target=ext1.618 | 53/50/125 | 228 | 25.0% | 4.6% | 0.90 | -9.0% | 775 | 1.47 | 4.3% | 103.8 | 2/2 | 1.00 | 0.52 | 0.38 | 3 | 8.4% | 0.66 | 0.62 | 22.8% | 20.6% | 0.2% | 23.2%/17.6% | 6.7 (interpolated) | pass | 0.072 (unverified) | 0.04 |
| 4 | `cfg_ba94` | timeframe=15min, anchor=pivot10, level=0.618, trigger=close, trend=vwap, stop=atr1.5, target=ext1.272 | 64/15/71 | 150 | 13.3% | 2.5% | 0.85 | -2.7% | 455 | 1.49 | 2.1% | 68.2 | 2/2 | 1.00 | 0.59 | 0.27 | 5 | 5.3% | 0.61 | 0.64 | 11.9% | 10.4% | 7.0% | 11.8%/9.3% | 6.0 (interpolated) | pass | 0.062 (unverified) | -0.12 |
| 5 | `cfg_6d79` | timeframe=15min, anchor=pivot5, level=0.618, trigger=close, trend=ema200, stop=leg0.25, target=ext1.618 | 52/86/91 | 229 | 16.8% | 3.2% | 0.79 | -6.9% | 438 | 1.34 | 4.9% | 103.5 | 2/2 | 1.00 | 0.53 | 0.26 | 3 | 6.7% | 0.59 | 0.71 | 14.7% | 12.2% | 11.3% | 15.6%/11.8% | 5.0 (interpolated) | pass | 0.052 (unverified) | -1.29 |
| 6 | `cfg_c35a` | timeframe=15min, anchor=pivot10, level=0.618, trigger=close, trend=none, stop=leg0.25, target=ext1.618 | 56/63/108 | 227 | 22.6% | 4.2% | 0.76 | -13.1% | 781 | 1.38 | 5.4% | 102.9 | 2/2 | 1.00 | 0.39 | 0.37 | 3 | 5.3% | 0.77 | 0.67 | 20.4% | 18.0% | 14.4% | 19.8%/14.4% | 6.3 (interpolated) | pass | 0.046 (unverified) | -0.11 |
| 7 | `cfg_ce51` | timeframe=15min, anchor=pivot5, level=0.618, trigger=close, trend=ema200, stop=origin, target=ext1.618 | 58/99/70 | 227 | 17.3% | 3.2% | 0.77 | -7.1% | 412 | 1.32 | 5.8% | 102.3 | 2/2 | 1.00 | 0.37 | 0.39 | 3 | 8.6% | 0.49 | 0.69 | 15.1% | 12.8% | 11.4% | 15.8%/11.3% | 5.2 (interpolated) | pass | 0.049 (unverified) | -1.24 |
| 8 | `cfg_7133` | timeframe=5min, anchor=pivot10, level=0.382, trigger=close, trend=ema200, stop=origin, target=swing | 111/108/20 | 239 | 21.9% | 4.0% | 0.97 | -4.9% | 304 | 1.60 | 5.1% | 108.4 | 1/1 | 1.00 | 0.40 | 0.57 | 4 | 13.6% | 0.38 | 0.52 | 19.6% | 17.4% | 22.6% | 19.8%/14.9% | 5.9 (interpolated) | pass | 0.097 (unverified) | -0.81 |
| 9 | `cfg_9efc` | timeframe=5min, anchor=pivot10, level=0.382, trigger=close, trend=none, stop=origin, target=swing | 122/124/26 | 272 | 21.3% | 3.9% | 0.93 | -5.2% | 340 | 1.52 | 5.8% | 122.8 | 1/1 | 1.00 | 0.27 | 0.66 | 4 | 11.9% | 0.44 | 0.53 | 18.4% | 15.8% | 20.5% | 19.1%/14.2% | 5.2 (interpolated) | pass | 0.081 (unverified) | -0.96 |
| 10 | `cfg_0a27` | timeframe=15min, anchor=pivot5, level=0.618, trigger=close, trend=vwap, stop=origin, target=swing | 108/30/54 | 192 | 12.5% | 2.4% | 0.77 | -4.4% | 335 | 1.38 | 2.6% | 87.2 | 2/2 | 0.50 | 0.29 | 0.48 | 3 | 4.1% | 0.64 | 0.70 | 10.9% | 9.1% | 6.8% | 11.0%/7.7% | 4.6 (interpolated) | pass | 0.050 (unverified) | -1.46 |
| 11 | `cfg_00d3` | timeframe=5min, anchor=pivot10, level=0.45, trigger=close, trend=vwap, stop=leg0.25, target=swing | 114/89/115 | 318 | 15.0% | 2.8% | 0.80 | -6.0% | 539 | 1.31 | 5.2% | 142.6 | 2/2 | 1.00 | 0.52 | 0.29 | 3 | 6.8% | 0.49 | 0.58 | 12.0% | 8.1% | 15.6% | 13.5%/8.9% | 3.6 (interpolated) | pass | 0.065 (unverified) | -0.61 |
| 12 | `cfg_f876` | timeframe=5min, anchor=pivot10, level=0.5, trigger=close, trend=vwap, stop=leg0.25, target=swing | 120/102/117 | 339 | 15.5% | 2.9% | 0.87 | -6.7% | 383 | 1.31 | 5.3% | 152.4 | 2/2 | 1.00 | 0.42 | 0.44 | 4 | 9.5% | 0.39 | 0.47 | 12.0% | 8.8% | 12.9% | 12.8%/10.6% | 3.5 (interpolated) | pass | 0.086 (unverified) | -0.55 |
| 13 | `cfg_e0fb` | timeframe=15min, anchor=pivot10, level=0.618, trigger=close, trend=vwap, stop=leg0.25, target=ext1.272 | 73/17/60 | 150 | 13.8% | 2.6% | 0.77 | -7.2% | 957 | 1.46 | 2.7% | 68.3 | 2/2 | 1.00 | 0.47 | 0.30 | 4 | 4.3% | 0.69 | 0.61 | 12.5% | 10.8% | 7.6% | 11.8%/8.5% | 6.1 (interpolated) | pass | 0.056 (unverified) | -0.21 |
| 14 | `cfg_4391` | timeframe=15min, anchor=pivot10, level=0.73, trigger=limit, trend=vwap, stop=atr1.5, target=ext1.272 | 50/26/124 | 200 | 15.5% | 2.9% | 0.77 | -6.7% | 425 | 1.35 | 3.5% | 90.0 | 2/2 | 1.00 | 0.52 | 0.25 | 4 | 6.3% | 0.56 | 0.65 | 13.5% | 11.2% | 3.7% | 13.9%/9.8% | 5.2 (interpolated) | pass | 0.047 (unverified) | 0.78 |
| 15 | `cfg_c87e` | timeframe=15min, anchor=pivot10, level=0.786, trigger=close, trend=vwap, stop=atr1.5, target=r2 | 71/23/119 | 213 | 17.5% | 3.3% | 0.80 | -4.4% | 468 | 1.37 | 3.4% | 96.6 | 1/1 | 1.00 | 0.51 | 0.28 | 4 | 3.1% | 0.80 | 0.70 | 15.5% | 12.9% | 2.3% | 15.8%/10.7% | 5.4 (interpolated) | pass | 0.046 (unverified) | -0.04 |
| 16 | `cfg_9461` | timeframe=5min, anchor=pivot10, level=0.5, trigger=close, trend=ema200, stop=leg0.25, target=swing | 112/100/111 | 323 | 15.2% | 2.9% | 0.84 | -4.8% | 320 | 1.31 | 5.3% | 145.1 | 2/2 | 0.50 | 0.23 | 0.61 | 4 | 9.8% | 0.35 | 0.51 | 11.9% | 8.6% | 13.0% | 12.7%/9.8% | 3.5 (interpolated) | pass | 0.076 (unverified) | 0.09 |
| 17 | `cfg_acca` | timeframe=5min, anchor=pivot5, level=0.382, trigger=close, trend=none, stop=leg0.25, target=r2 | 118/155/255 | 528 | 27.4% | 5.0% | 0.76 | -8.0% | 497 | 1.24 | 10.7% | 239.5 | 1/1 | 0.00 | -0.18 | 0.94 | 3 | 4.9% | 0.83 | 0.70 | 21.5% | 16.0% | 19.1% | 25.2%/19.2% | 3.7 (interpolated) | pass | 0.032 (unverified) | -0.38 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 6.3% / 1.84 / 41 | -0.1% / -0.08 / 23 | 4.5% / 0.73 / 27 | 2.3% / 0.83 / 27 | 8.5% / 1.93 / 37 |
| 2 | 3.0% / 0.79 / 41 | -0.3% / -0.23 / 23 | 3.5% / 0.54 / 27 | 4.6% / 1.42 / 27 | 9.7% / 2.17 / 37 |
| 3 | 6.3% / 1.67 / 54 | -2.6% / -1.72 / 33 | -2.7% / -0.34 / 45 | 7.5% / 1.57 / 43 | 15.3% / 2.32 / 53 |
| 4 | 2.7% / 1.06 / 41 | 0.1% / 0.14 / 20 | 0.6% / 0.18 / 27 | 1.6% / 0.71 / 27 | 7.7% / 2.00 / 35 |
| 5 | 7.4% / 1.92 / 54 | -2.3% / -1.16 / 42 | -1.2% / -0.27 / 43 | 9.5% / 1.82 / 48 | 2.9% / 0.63 / 42 |
| 6 | 6.1% / 1.39 / 53 | -2.4% / -1.55 / 33 | -5.6% / -0.63 / 45 | 7.7% / 1.54 / 43 | 16.4% / 2.50 / 53 |
| 7 | 8.1% / 1.97 / 54 | -1.9% / -0.88 / 40 | -0.7% / -0.14 / 43 | 8.0% / 1.51 / 48 | 3.2% / 0.65 / 42 |
| 8 | 2.6% / 1.54 / 42 | -0.9% / -0.40 / 49 | 4.9% / 0.65 / 53 | 6.5% / 2.28 / 50 | 7.3% / 2.18 / 45 |
| 9 | 2.2% / 1.25 / 47 | -1.0% / -0.45 / 57 | 6.0% / 0.79 / 60 | 4.3% / 1.36 / 58 | 8.4% / 2.46 / 50 |
| 10 | 1.7% / 0.77 / 47 | -1.9% / -1.36 / 37 | 8.0% / 1.64 / 41 | -0.4% / -0.12 / 34 | 4.7% / 1.46 / 33 |
| 11 | -0.5% / -0.20 / 64 | -4.0% / -2.24 / 66 | 7.7% / 1.38 / 80 | 6.3% / 1.86 / 61 | 5.2% / 1.38 / 47 |
| 12 | 3.5% / 1.34 / 79 | -4.4% / -2.24 / 73 | 4.7% / 1.01 / 70 | 5.8% / 1.78 / 58 | 5.5% / 1.38 / 59 |
| 13 | -0.2% / -0.04 / 41 | 0.6% / 0.51 / 20 | 0.8% / 0.18 / 27 | 3.1% / 1.25 / 27 | 9.0% / 2.31 / 35 |
| 14 | 8.7% / 2.11 / 56 | 1.2% / 0.66 / 31 | 6.8% / 1.27 / 38 | -2.3% / -0.81 / 33 | 0.5% / 0.15 / 42 |
| 15 | 1.7% / 0.58 / 56 | -0.9% / -0.51 / 34 | 13.9% / 1.99 / 39 | 0.1% / 0.05 / 38 | 2.3% / 0.51 / 46 |
| 16 | 3.8% / 1.54 / 70 | -4.1% / -2.00 / 75 | 5.1% / 1.06 / 67 | 4.9% / 1.48 / 55 | 4.9% / 1.27 / 56 |
| 17 | 11.3% / 2.45 / 93 | -4.7% / -1.56 / 121 | 21.5% / 1.72 / 117 | -2.1% / -0.44 / 106 | 1.1% / 0.21 / 91 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_00d3` | 1 | n/a | n/a/n/a | n/a/n/a |
| 1 | `cfg_0a27` | 1 | n/a | n/a/n/a | n/a/n/a |
| 2 | `cfg_4391` | 1 | n/a | n/a/n/a | n/a/n/a |
| 3 | `cfg_465e` | 2 | 0.85 | 0.91/0.91 | 0.70/0.70 |
| 4 | `cfg_6558` | 2 | 0.83 | 0.90/0.90 | 0.70/0.70 |
| 5 | `cfg_6d79` | 2 | 0.96 | 0.94/0.94 | 0.81/0.81 |
| 6 | `cfg_7133` | 3 | 0.86 | 0.74/0.86 | 0.88/0.89 |
| 7 | `cfg_81f5` | 2 | 0.88 | 0.92/0.92 | 0.70/0.70 |
| 8 | `cfg_f876` | 2 | 0.92 | 0.86/0.86 | 0.75/0.75 |
| 9 | `cfg_acca` | 1 | n/a | n/a/n/a | n/a/n/a |
| 10 | `cfg_c87e` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 8.859e-04 over 5172 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 616.0, participation ratio 41.4, 95%-variance components 241 (rank bound T = 1259); raw grid 5184; raw + known prior 25050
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
