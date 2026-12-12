# Screening funnel -- va_rty_v1 (development stages only)

- Code: `623fe98e69ec` (dirty working tree: True, diff sha256 `91b4c7db1c1a`)
- Config: `configs/funnel/va_funnel_rty_v1.yaml` sha256 `b3c1f16754ce9d7f`; seed 2026121103
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'RTY': '2026-10-16', 'ES': '2026-10-16'}
- Frozen manifest sha256: `429a0ff4d44f0245` (19 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No config of this value-area engine has been scored on RTY futures. RTY 2023-2024 gated many other families (mean reversion, Bollinger fades and breakouts, the BB-inside-KC squeeze, noise band, Donchian, MA crossover, Fibonacci and more) and the researcher has read those results. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No metrics of this value-area engine have been computed on RTY 2025+. Other families were scored there, so the researcher has seen how that period treated intraday trading.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 5184 | 5184 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 5184 | 5184 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 5184 | 3468 | 1716 | 0 |  | 0 | 66.90 | 66.90 |  |
| 3 performance & risk | hard_gate | 3468 | 26 | 3442 | 0 |  | 0 | 0.50 | 0.75 |  |
| 4 parameter stability | hard_gate | 26 | 26 | 0 | 0 |  | 0 | 0.50 | 100.00 |  |
| 5 time stability | hard_gate | 26 | 26 | 0 | 0 |  | 26 | 0.50 | 100.00 |  |
| 6 deduplication | dedup | 26 | 19 |  |  | 7 |  | 0.37 | 73.08 | best 2 per cluster |
| 7 execution stress | hard_gate | 19 | 19 | 0 | 0 |  | 0 | 0.37 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 19 |  |  |  |  |  |  |  | diagnostic only: unverified: 19 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 1716 |
| s2:hard_reject:years_with_>=10_trades | 672 |
| s3:hard_reject:net_return | 2223 |
| s3:hard_reject:sharpe | 3442 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | target/invalidate/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_39e5` | timeframe=1min, profile=range, va=0.6, accept=1m, window=120, open_loc=in_range, prior_close=any, target=eod, stop=ext, invalidate=off | 0/0/145/167 | 312 | 45.0% | 7.7% | 1.10 | -9.0% | 317 | 1.46 | 12.6% | 141.6 | 3/3 | 1.00 | 0.97 | 0.13 | 5 | 25.1% | 0.40 | 0.46 | 41.2% | 38.3% | 41.1% | 39.4%/31.5% | 8.1 (interpolated) | pass | 0.344 (unverified) | -0.35 |
| 2 | `cfg_67b3` | timeframe=1min, profile=range, va=0.7, accept=5m, window=270, open_loc=in_range, prior_close=any, target=far, stop=ext, invalidate=off | 104/0/48/96 | 248 | 24.0% | 4.4% | 0.95 | -4.4% | 247 | 1.40 | 5.8% | 112.2 | 4/4 | 1.00 | 0.62 | 0.33 | 4 | 13.8% | 0.38 | 0.51 | 21.9% | 19.7% | 23.3% | 22.0%/16.3% | 6.2 (interpolated) | pass | 0.228 (unverified) | -0.22 |
| 3 | `cfg_646f` | timeframe=1min, profile=range, va=0.6, accept=1m, window=270, open_loc=in_range, prior_close=any, target=eod, stop=ext, invalidate=off | 0/0/160/170 | 330 | 39.3% | 6.9% | 0.97 | -11.0% | 325 | 1.37 | 13.3% | 150.3 | 3/3 | 1.00 | 0.77 | 0.20 | 5 | 22.2% | 0.40 | 0.52 | 36.2% | 31.4% | 36.0% | 34.8%/27.4% | 7.0 (interpolated) | pass | 0.234 (unverified) | -0.29 |
| 4 | `cfg_8bd2` | timeframe=1min, profile=range, va=0.7, accept=5m, window=270, open_loc=any, prior_close=inside, target=eod, stop=ext, invalidate=off | 0/0/106/66 | 172 | 25.6% | 4.7% | 0.91 | -5.6% | 360 | 1.52 | 8.3% | 78.2 | 4/4 | 1.00 | 0.74 | 0.18 | 5 | 9.2% | 0.63 | 0.74 | 23.4% | 21.7% | 22.5% | 23.1%/17.8% | 8.8 (interpolated) | pass | 0.185 (unverified) | 0.46 |
| 5 | `cfg_1d84` | timeframe=1min, profile=range, va=0.6, accept=1m, window=120, open_loc=any, prior_close=inside, target=eod, stop=ext, invalidate=off | 0/0/82/66 | 148 | 25.7% | 4.7% | 0.93 | -4.8% | 438 | 1.68 | 6.8% | 66.1 | 3/3 | 1.00 | 0.80 | 0.13 | 4 | 6.1% | 0.72 | 0.75 | 24.1% | 22.4% | 23.0% | 22.4%/16.7% | 10.1 (interpolated) | pass | 0.187 (unverified) | 0.36 |
| 6 | `cfg_5589` | timeframe=1min, profile=range, va=0.6, accept=2x30m, window=120, open_loc=in_range, prior_close=any, target=far, stop=ext, invalidate=off | 77/0/25/18 | 120 | 14.4% | 2.7% | 1.04 | -2.7% | 222 | 1.87 | 2.8% | 54.2 | 3/3 | 1.00 | 0.61 | 0.44 | 5 | 7.8% | 0.44 | 0.61 | 12.9% | 11.7% | 12.7% | 12.4%/9.8% | 7.6 (interpolated) | pass | 0.289 (unverified) | 0.24 |
| 7 | `cfg_10fa` | timeframe=1min, profile=range, va=0.7, accept=5m, window=270, open_loc=in_range, prior_close=any, target=eod, stop=ext, invalidate=off | 0/0/135/113 | 248 | 29.4% | 5.3% | 0.90 | -5.5% | 249 | 1.40 | 11.2% | 112.6 | 4/4 | 1.00 | 0.76 | 0.14 | 4 | 17.2% | 0.35 | 0.59 | 25.2% | 22.7% | 29.2% | 25.3%/18.1% | 7.0 (interpolated) | pass | 0.189 (unverified) | -0.21 |
| 8 | `cfg_7f44` | timeframe=1min, profile=range, va=0.7, accept=5m, window=120, open_loc=in_range, prior_close=any, target=far, stop=ext, invalidate=off | 102/0/37/96 | 235 | 21.2% | 3.9% | 0.87 | -4.2% | 245 | 1.37 | 5.3% | 106.4 | 4/4 | 1.00 | 0.69 | 0.18 | 4 | 12.9% | 0.36 | 0.57 | 19.1% | 16.9% | 18.8% | 19.4%/14.8% | 5.9 (interpolated) | pass | 0.177 (unverified) | -0.25 |
| 9 | `cfg_5f46` | timeframe=1min, profile=range, va=0.7, accept=1m, window=270, open_loc=any, prior_close=inside, target=eod, stop=ext, invalidate=off | 0/0/99/80 | 179 | 24.7% | 4.5% | 0.85 | -4.3% | 186 | 1.51 | 8.1% | 80.4 | 3/3 | 1.00 | 0.80 | 0.05 | 5 | 11.2% | 0.52 | 0.75 | 23.2% | 21.3% | 23.3% | 22.4%/16.0% | 8.6 (interpolated) | pass | 0.158 (unverified) | 0.39 |
| 10 | `cfg_70f7` | timeframe=1min, profile=range, va=0.6, accept=1m, window=120, open_loc=any, prior_close=any, target=eod, stop=ext, invalidate=off | 0/0/234/207 | 441 | 41.9% | 7.2% | 0.86 | -16.9% | 361 | 1.27 | 19.8% | 200.8 | 3/3 | 1.00 | 0.80 | 0.07 | 4 | 20.2% | 0.48 | 0.50 | 37.5% | 31.2% | 37.9% | 36.2%/25.5% | 5.8 (interpolated) | pass | 0.177 (unverified) | -0.33 |
| 11 | `cfg_285b` | timeframe=1min, profile=range, va=0.7, accept=5m, window=120, open_loc=in_range, prior_close=any, target=eod, stop=ext, invalidate=off | 0/0/122/113 | 235 | 26.8% | 4.9% | 0.84 | -7.0% | 256 | 1.38 | 10.6% | 106.6 | 4/4 | 1.00 | 0.80 | 0.05 | 4 | 14.7% | 0.39 | 0.65 | 23.3% | 21.1% | 24.7% | 24.8%/18.1% | 7.0 (interpolated) | pass | 0.154 (unverified) | -0.28 |
| 12 | `cfg_c13c` | timeframe=1min, profile=range, va=0.6, accept=1m, window=270, open_loc=any, prior_close=any, target=eod, stop=ext, invalidate=off | 0/0/276/211 | 487 | 43.8% | 7.5% | 0.86 | -14.1% | 347 | 1.25 | 21.7% | 222.1 | 3/3 | 1.00 | 0.76 | 0.10 | 4 | 21.1% | 0.47 | 0.48 | 36.6% | 31.5% | 36.2% | 38.3%/30.1% | 5.4 (interpolated) | pass | 0.174 (unverified) | -0.35 |
| 13 | `cfg_1d2e` | timeframe=1min, profile=range, va=0.6, accept=1m, window=270, open_loc=any, prior_close=inside, target=eod, stop=ext, invalidate=off | 0/0/94/69 | 163 | 22.9% | 4.2% | 0.80 | -5.1% | 438 | 1.49 | 7.4% | 73.2 | 3/3 | 1.00 | 0.85 | -0.05 | 4 | 4.3% | 0.79 | 0.84 | 21.5% | 19.8% | 20.5% | 21.7%/15.6% | 8.8 (interpolated) | pass | 0.117 (unverified) | 0.44 |
| 14 | `cfg_4f06` | timeframe=1min, profile=range, va=0.7, accept=1m, window=270, open_loc=any, prior_close=any, target=eod, stop=ext, invalidate=off | 0/0/241/192 | 433 | 34.9% | 6.2% | 0.76 | -13.8% | 201 | 1.25 | 19.4% | 196.2 | 3/3 | 1.00 | 0.75 | 0.01 | 5 | 16.9% | 0.50 | 0.55 | 30.7% | 25.8% | 29.7% | 32.5%/21.7% | 5.2 (interpolated) | pass | 0.126 (unverified) | -0.39 |
| 15 | `cfg_1efa` | timeframe=1min, profile=range, va=0.6, accept=1m, window=120, open_loc=any, prior_close=inside, target=poc, stop=va0.5, invalidate=off | 94/0/0/52 | 146 | 6.6% | 1.3% | 0.78 | -1.7% | 481 | 1.45 | 0.5% | 65.6 | 3/3 | 0.67 | 0.26 | 0.52 | 3 | 0.7% | 0.88 | 0.68 | 5.3% | 4.0% | 6.0% | 5.8%/4.4% | 3.6 (interpolated) | pass | 0.120 (unverified) | -0.80 |
| 16 | `cfg_c58d` | timeframe=1min, profile=vol, va=0.6, accept=2x30m, window=270, open_loc=in_range, prior_close=any, target=far, stop=ext, invalidate=off | 81/0/29/19 | 129 | 10.7% | 2.1% | 0.77 | -2.4% | 465 | 1.58 | 2.7% | 58.1 | 3/3 | 1.00 | 0.23 | 0.53 | 5 | 4.6% | 0.56 | 0.79 | 9.5% | 8.4% | 11.2% | 9.7%/7.3% | 5.7 (interpolated) | pass | 0.102 (unverified) | 0.16 |
| 17 | `cfg_95c1` | timeframe=1min, profile=range, va=0.7, accept=5m, window=270, open_loc=any, prior_close=any, target=eod, stop=ext, invalidate=off | 0/0/254/158 | 412 | 32.8% | 5.8% | 0.75 | -11.5% | 336 | 1.24 | 19.8% | 187.5 | 4/4 | 0.75 | 0.64 | 0.11 | 4 | 19.9% | 0.39 | 0.57 | 28.5% | 24.8% | 32.0% | 26.4%/20.6% | 5.3 (interpolated) | pass | 0.122 (unverified) | -0.29 |
| 18 | `cfg_c576` | timeframe=1min, profile=tpo, va=0.6, accept=2x30m, window=270, open_loc=in_range, prior_close=any, target=far, stop=ext, invalidate=off | 83/0/23/17 | 123 | 9.8% | 1.9% | 0.85 | -2.5% | 349 | 1.66 | 2.6% | 55.3 | 3/3 | 1.00 | 0.43 | 0.43 | 5 | 4.2% | 0.56 | 0.61 | 8.5% | 7.4% | 10.2% | 8.7%/5.9% | 5.4 (interpolated) | pass | 0.157 (unverified) | 0.23 |
| 19 | `cfg_c703` | timeframe=1min, profile=range, va=0.6, accept=2x30m, window=120, open_loc=any, prior_close=any, target=far, stop=ext, invalidate=off | 103/0/37/23 | 163 | 12.0% | 2.3% | 0.79 | -4.1% | 264 | 1.46 | 4.1% | 73.3 | 3/3 | 1.00 | 0.27 | 0.52 | 4 | 3.3% | 0.72 | 0.71 | 10.5% | 9.2% | 11.7% | 10.7%/7.4% | 5.2 (interpolated) | pass | 0.140 (unverified) | 0.23 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 3.1% / 0.58 / 52 | 8.3% / 1.55 / 76 | 16.0% / 1.63 / 60 | 7.3% / 1.09 / 62 | 4.4% / 0.62 / 62 |
| 2 | -1.5% / -0.44 / 42 | 4.6% / 1.50 / 50 | 9.0% / 1.26 / 58 | 6.5% / 1.57 / 49 | 3.7% / 0.78 / 49 |
| 3 | 2.9% / 0.54 / 53 | 8.8% / 1.63 / 77 | 14.0% / 1.40 / 69 | 6.6% / 0.97 / 65 | 2.4% / 0.35 / 66 |
| 4 | 1.7% / 0.58 / 26 | 4.9% / 1.10 / 39 | 15.0% / 1.99 / 40 | 0.9% / 0.21 / 40 | 1.5% / 0.30 / 27 |
| 5 | -0.4% / -0.16 / 24 | 1.2% / 0.37 / 38 | 18.4% / 2.10 / 31 | 1.0% / 0.27 / 33 | 4.2% / 0.86 / 22 |
| 6 | 1.4% / 0.87 / 17 | 3.4% / 2.27 / 30 | 6.1% / 1.40 / 23 | 1.2% / 0.63 / 26 | 1.7% / 0.63 / 24 |
| 7 | -2.0% / -0.50 / 42 | 10.4% / 2.14 / 50 | 5.7% / 0.77 / 58 | 7.1% / 1.16 / 49 | 5.7% / 0.85 / 49 |
| 8 | -1.4% / -0.41 / 41 | 4.6% / 1.50 / 50 | 7.4% / 1.09 / 52 | 6.7% / 1.63 / 47 | 2.6% / 0.57 / 45 |
| 9 | 2.0% / 0.67 / 29 | 3.0% / 0.75 / 41 | 12.2% / 1.44 / 40 | 2.2% / 0.49 / 40 | 3.5% / 0.67 / 29 |
| 10 | 5.0% / 0.81 / 69 | 7.5% / 1.22 / 101 | 18.0% / 1.50 / 89 | 9.6% / 1.24 / 89 | -2.8% / -0.23 / 93 |
| 11 | -1.9% / -0.46 / 41 | 10.6% / 2.15 / 50 | 4.6% / 0.65 / 52 | 7.2% / 1.18 / 47 | 4.2% / 0.66 / 45 |
| 12 | 3.3% / 0.55 / 74 | 6.6% / 1.07 / 106 | 18.7% / 1.49 / 105 | 13.2% / 1.53 / 100 | -2.8% / -0.22 / 102 |
| 13 | -0.3% / -0.09 / 25 | 1.3% / 0.39 / 38 | 17.9% / 2.00 / 37 | 2.1% / 0.43 / 38 | 1.1% / 0.24 / 25 |
| 14 | 0.5% / 0.12 / 69 | 6.4% / 1.11 / 87 | 5.9% / 0.57 / 97 | 15.4% / 1.79 / 91 | 3.2% / 0.37 / 89 |
| 15 | -1.5% / -1.53 / 24 | 0.9% / 0.83 / 37 | 5.8% / 2.29 / 30 | 2.2% / 1.40 / 33 | -0.8% / -0.47 / 22 |
| 16 | 1.4% / 0.77 / 22 | 0.2% / 0.10 / 35 | 5.9% / 1.26 / 24 | 1.5% / 0.79 / 30 | 1.4% / 0.69 / 18 |
| 17 | -1.4% / -0.27 / 64 | 7.8% / 1.35 / 81 | 11.3% / 1.09 / 94 | 10.7% / 1.31 / 88 | 1.4% / 0.19 / 85 |
| 18 | 0.7% / 0.41 / 26 | 0.8% / 0.54 / 27 | 5.3% / 1.39 / 27 | 0.4% / 0.28 / 24 | 2.3% / 1.33 / 19 |
| 19 | 0.7% / 0.38 / 25 | 2.1% / 1.25 / 36 | 8.4% / 1.82 / 35 | -2.3% / -0.78 / 39 | 2.8% / 0.96 / 28 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_10fa` | 3 | 0.89 | 0.88/0.93 | 0.88/0.92 |
| 1 | `cfg_1d84` | 4 | 0.87 | 0.89/0.94 | 0.62/0.92 |
| 2 | `cfg_1efa` | 1 | n/a | n/a/n/a | n/a/n/a |
| 3 | `cfg_70f7` | 3 | 0.86 | 0.96/0.96 | 0.91/0.91 |
| 4 | `cfg_8bd2` | 3 | 0.87 | 0.87/0.91 | 0.91/0.92 |
| 5 | `cfg_39e5` | 4 | 0.91 | 0.95/0.96 | 0.86/0.89 |
| 6 | `cfg_4f06` | 2 | 0.94 | 0.92/0.92 | 0.90/0.90 |
| 7 | `cfg_5589` | 2 | 0.91 | 0.88/0.88 | 0.69/0.69 |
| 8 | `cfg_67b3` | 2 | 0.99 | 0.97/0.97 | 0.91/0.91 |
| 9 | `cfg_c576` | 1 | n/a | n/a/n/a | n/a/n/a |
| 10 | `cfg_c58d` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 6.758e-04 over 5184 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 492.0, participation ratio 24.8, 95%-variance components 176 (rank bound T = 1259); raw grid 5184; raw + known prior 166068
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
