# Screening funnel -- fb_gc_v3 (development stages only)

- Code: `b787b43e4447` (dirty working tree: True, diff sha256 `eec855afe3fd`)
- Config: `configs/funnel/fb_funnel_gc_v3.yaml` sha256 `9e9a4d401fcb596c`; seed 2026120414
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'CL': '2026-10-16', 'GC': '2026-10-16'}
- Frozen manifest sha256: `b246229fa946e9c1` (20 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No Fibonacci config has been scored on GC before this run. GC 2023-2024 gated many other families and the researcher has read those results. The v3 grid was shaped only by RTY Fibonacci results. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No Fibonacci metrics have been computed on GC 2025+. Other families were scored on GC 2025+, and the RTY Fibonacci v2 holdout was read on 2026-12-04 (#50 passed, #18 failed) before this grid was set.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 1920 | 1920 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 1920 | 1920 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 1920 | 1408 | 512 | 0 |  | 488 | 73.33 | 73.33 |  |
| 3 performance & risk | hard_gate | 1408 | 71 | 1337 | 0 |  | 0 | 3.70 | 5.04 |  |
| 4 parameter stability | hard_gate | 71 | 70 | 1 | 0 |  | 0 | 3.65 | 98.59 |  |
| 5 time stability | hard_gate | 70 | 70 | 0 | 0 |  | 70 | 3.65 | 100.00 |  |
| 6 deduplication | dedup | 70 | 20 |  |  | 50 |  | 1.04 | 28.57 | best 2 per cluster |
| 7 execution stress | hard_gate | 20 | 20 | 0 | 0 |  | 0 | 1.04 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 20 |  |  |  |  |  |  |  | diagnostic only: unverified: 20 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 512 |
| s2:hard_reject:years_with_>=10_trades | 32 |
| s3:hard_reject:net_return | 665 |
| s3:hard_reject:sharpe | 1337 |
| s4:hard_reject:local_median_sharpe | 1 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | target/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | CL dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_27b3` | timeframe=15min, anchor=pivot7, level=0.55, trigger=close, trend=vwap, stop=origin, target=ext2.0 | 14/101/30 | 145 | 12.2% | 2.4% | 1.08 | -2.8% | 537 | 1.77 | 7.0% | 78.7 | 4/4 | 1.00 | 0.89 | 0.20 | 4 | 5.5% | 0.52 | 0.51 | 10.7% | 9.6% | 10.7% | 10.7%/8.5% | 6.3 (interpolated) | pass | 0.455 (unverified) | 0.50 |
| 2 | `cfg_35b2` | timeframe=15min, anchor=pivot7, level=0.55, trigger=close, trend=vwap, stop=origin, target=ext1.618 | 26/89/30 | 145 | 11.5% | 2.2% | 1.07 | -2.7% | 537 | 1.74 | 6.4% | 78.7 | 4/4 | 1.00 | 0.80 | 0.26 | 4 | 5.0% | 0.54 | 0.52 | 10.0% | 8.8% | 10.5% | 10.1%/8.1% | 6.0 (interpolated) | pass | 0.442 (unverified) | 0.50 |
| 3 | `cfg_ac38` | timeframe=15min, anchor=pivot7, level=0.55, trigger=close, trend=ema200, stop=origin, target=ext2.0 | 14/91/29 | 134 | 11.4% | 2.2% | 1.02 | -3.9% | 542 | 1.76 | 6.1% | 73.4 | 4/4 | 1.00 | 0.75 | 0.27 | 4 | 4.3% | 0.59 | 0.54 | 9.9% | 9.0% | 11.3% | 10.4%/8.5% | 6.4 (interpolated) | pass | 0.393 (unverified) | 0.30 |
| 4 | `cfg_c118` | timeframe=15min, anchor=pivot7, level=0.5, trigger=close, trend=vwap, stop=origin, target=ext2.0 | 9/81/18 | 108 | 12.2% | 2.4% | 1.11 | -2.5% | 451 | 2.01 | 5.8% | 58.4 | 3/3 | 1.00 | 0.56 | 0.54 | 4 | 6.5% | 0.44 | 0.54 | 11.3% | 10.4% | 12.6% | 11.0%/8.7% | 8.5 (interpolated) | pass | 0.477 (unverified) | -0.12 |
| 5 | `cfg_0c6e` | timeframe=15min, anchor=pivot7, level=0.55, trigger=close, trend=none, stop=origin, target=ext2.0 | 16/129/45 | 190 | 13.0% | 2.5% | 1.01 | -3.7% | 465 | 1.57 | 8.9% | 103.4 | 4/4 | 1.00 | 0.71 | 0.30 | 4 | 5.6% | 0.53 | 0.47 | 11.1% | 9.8% | 11.2% | 11.4%/8.9% | 5.5 (interpolated) | pass | 0.392 (unverified) | 0.07 |
| 6 | `cfg_ed30` | timeframe=15min, anchor=pivot7, level=0.55, trigger=close, trend=none, stop=origin, target=ext1.618 | 32/114/44 | 190 | 12.7% | 2.5% | 1.03 | -3.6% | 470 | 1.58 | 8.2% | 103.2 | 4/4 | 1.00 | 0.66 | 0.37 | 4 | 4.5% | 0.60 | 0.47 | 11.0% | 9.6% | 11.4% | 11.7%/8.7% | 5.4 (interpolated) | pass | 0.410 (unverified) | 0.09 |
| 7 | `cfg_bb4f` | timeframe=15min, anchor=pivot7, level=0.5, trigger=close, trend=vwap, stop=origin, target=ext1.618 | 19/71/18 | 108 | 11.1% | 2.2% | 1.05 | -2.5% | 451 | 1.92 | 5.3% | 58.5 | 3/3 | 1.00 | 0.57 | 0.47 | 4 | 5.5% | 0.47 | 0.58 | 10.1% | 9.4% | 11.8% | 10.2%/8.1% | 7.9 (interpolated) | pass | 0.419 (unverified) | -0.22 |
| 8 | `cfg_2c15` | timeframe=15min, anchor=pivot5, level=0.55, trigger=close, trend=none, stop=origin, target=ext1.618 | 41/130/53 | 224 | 14.6% | 2.8% | 1.14 | -3.7% | 480 | 1.60 | 8.7% | 121.7 | 3/3 | 1.00 | 0.59 | 0.55 | 3 | 7.4% | 0.49 | 0.39 | 13.0% | 11.2% | 15.0% | 13.3%/10.9% | 5.4 (interpolated) | pass | 0.508 (unverified) | 0.46 |
| 9 | `cfg_2289` | timeframe=15min, anchor=pivot7, level=0.55, trigger=close, trend=ema200, stop=origin, target=ext1.618 | 24/81/29 | 134 | 9.6% | 1.9% | 0.93 | -3.8% | 542 | 1.65 | 5.7% | 73.0 | 4/4 | 1.00 | 0.66 | 0.27 | 4 | 3.0% | 0.66 | 0.60 | 8.5% | 7.5% | 10.1% | 8.5%/6.6% | 5.6 (interpolated) | pass | 0.310 (unverified) | 0.40 |
| 10 | `cfg_fb06` | timeframe=15min, anchor=pivot5, level=0.55, trigger=close, trend=vwap, stop=leg0.25, target=ext2.0 | 19/93/59 | 171 | 11.6% | 2.3% | 1.02 | -2.5% | 344 | 1.64 | 6.2% | 92.4 | 3/3 | 1.00 | 0.70 | 0.32 | 3 | 6.2% | 0.47 | 0.52 | 10.3% | 8.7% | 12.1% | 10.3%/8.8% | 5.4 (interpolated) | pass | 0.391 (unverified) | 0.19 |
| 11 | `cfg_ef0c` | timeframe=15min, anchor=pivot5, level=0.55, trigger=close, trend=none, stop=origin, target=ext2.0 | 21/147/56 | 224 | 14.0% | 2.7% | 1.04 | -3.3% | 368 | 1.55 | 9.6% | 121.6 | 3/3 | 1.00 | 0.57 | 0.47 | 4 | 6.5% | 0.54 | 0.43 | 11.9% | 10.3% | 13.8% | 12.9%/10.1% | 5.2 (interpolated) | pass | 0.418 (unverified) | 0.42 |
| 12 | `cfg_17e6` | timeframe=15min, anchor=pivot5, level=0.55, trigger=close, trend=vwap, stop=atr2.0, target=ext2.0 | 19/97/55 | 171 | 10.5% | 2.1% | 0.93 | -2.5% | 251 | 1.56 | 6.4% | 92.6 | 3/3 | 1.00 | 0.68 | 0.25 | 4 | 5.8% | 0.45 | 0.57 | 9.3% | 7.9% | 8.7% | 10.1%/7.8% | 5.1 (interpolated) | pass | 0.313 (unverified) | 0.56 |
| 13 | `cfg_e187` | timeframe=15min, anchor=pivot5, level=0.55, trigger=close, trend=none, stop=leg0.25, target=ext1.618 | 36/106/82 | 224 | 11.0% | 2.1% | 0.94 | -2.0% | 556 | 1.48 | 7.1% | 121.9 | 3/3 | 1.00 | 0.58 | 0.37 | 4 | 6.4% | 0.42 | 0.54 | 9.1% | 7.3% | 11.3% | 9.7%/7.9% | 4.2 (interpolated) | pass | 0.327 (unverified) | -0.07 |
| 14 | `cfg_b249` | timeframe=15min, anchor=pivot5, level=0.55, trigger=close, trend=none, stop=leg0.25, target=ext2.0 | 20/119/85 | 224 | 11.4% | 2.2% | 0.92 | -2.3% | 454 | 1.48 | 7.8% | 121.7 | 3/3 | 1.00 | 0.64 | 0.28 | 4 | 6.3% | 0.45 | 0.53 | 9.6% | 7.6% | 11.3% | 10.4%/7.8% | 4.3 (interpolated) | pass | 0.305 (unverified) | -0.20 |
| 15 | `cfg_570d` | timeframe=15min, anchor=pivot5, level=0.55, trigger=close, trend=vwap, stop=origin, target=ext2.0 | 19/114/38 | 171 | 11.6% | 2.3% | 0.95 | -3.3% | 218 | 1.59 | 7.5% | 92.3 | 3/3 | 1.00 | 0.56 | 0.39 | 3 | 6.1% | 0.47 | 0.52 | 10.1% | 8.7% | 11.4% | 10.4%/8.4% | 5.6 (interpolated) | pass | 0.342 (unverified) | 0.63 |
| 16 | `cfg_f388` | timeframe=15min, anchor=pivot5, level=0.55, trigger=close, trend=ema200, stop=origin, target=ext2.0 | 14/96/31 | 141 | 9.9% | 1.9% | 0.89 | -2.2% | 479 | 1.63 | 5.9% | 76.5 | 3/3 | 1.00 | 0.55 | 0.34 | 4 | 4.4% | 0.55 | 0.61 | 8.9% | 7.7% | 13.5% | 9.2%/6.8% | 5.4 (interpolated) | pass | 0.288 (unverified) | 0.73 |
| 17 | `cfg_c92e` | timeframe=15min, anchor=pivot5, level=0.55, trigger=close, trend=vwap, stop=leg0.25, target=ext1.618 | 29/85/57 | 171 | 9.9% | 1.9% | 0.93 | -2.5% | 556 | 1.57 | 5.7% | 92.7 | 3/3 | 1.00 | 0.61 | 0.32 | 3 | 5.2% | 0.48 | 0.60 | 8.3% | 6.9% | 10.6% | 9.0%/7.0% | 4.7 (interpolated) | pass | 0.315 (unverified) | 0.22 |
| 18 | `cfg_9eeb` | timeframe=15min, anchor=pivot7, level=0.6, trigger=close, trend=vwap, stop=leg0.25, target=ext2.0 | 16/87/51 | 154 | 9.2% | 1.8% | 0.85 | -2.9% | 309 | 1.52 | 6.4% | 82.8 | 4/4 | 0.75 | 0.65 | 0.19 | 4 | 4.8% | 0.45 | 0.66 | 8.1% | 6.9% | 8.8% | 8.3%/6.4% | 5.0 (interpolated) | pass | 0.244 (unverified) | 0.15 |
| 19 | `cfg_4ffd` | timeframe=15min, anchor=pivot7, level=0.6, trigger=close, trend=vwap, stop=origin, target=ext2.0 | 17/100/37 | 154 | 9.4% | 1.8% | 0.82 | -3.3% | 345 | 1.50 | 7.4% | 83.0 | 4/4 | 0.75 | 0.58 | 0.24 | 3 | 4.8% | 0.47 | 0.65 | 8.3% | 7.0% | 9.1% | 8.5%/6.4% | 5.1 (interpolated) | pass | 0.232 (unverified) | 0.23 |
| 20 | `cfg_7791` | timeframe=15min, anchor=pivot5, level=0.55, trigger=close, trend=ema200, stop=origin, target=ext1.618 | 26/85/30 | 141 | 8.8% | 1.7% | 0.84 | -2.4% | 480 | 1.58 | 5.5% | 76.6 | 3/3 | 1.00 | 0.56 | 0.28 | 4 | 3.6% | 0.59 | 0.67 | 7.8% | 6.5% | 12.2% | 8.0%/6.2% | 4.9 (interpolated) | pass | 0.252 (unverified) | 0.85 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | -2.3% / -2.13 / 29 | 1.2% / 0.85 / 35 | 6.4% / 1.79 / 32 | 3.1% / 1.71 / 19 | 3.5% / 1.64 / 30 |
| 2 | -2.3% / -2.14 / 29 | 1.3% / 0.93 / 35 | 6.3% / 1.79 / 32 | 2.9% / 1.91 / 19 | 3.0% / 1.48 / 30 |
| 3 | -3.5% / -3.12 / 29 | 1.5% / 0.74 / 33 | 6.8% / 1.97 / 30 | 2.4% / 1.54 / 15 | 3.9% / 2.08 / 27 |
| 4 | -1.4% / -1.32 / 20 | 0.4% / 0.28 / 29 | 5.4% / 1.47 / 26 | 3.0% / 1.92 / 12 | 4.4% / 2.24 / 21 |
| 5 | -2.7% / -2.09 / 41 | 0.5% / 0.23 / 46 | 7.0% / 1.85 / 43 | 2.9% / 1.32 / 24 | 4.9% / 2.12 / 36 |
| 6 | -2.8% / -2.32 / 41 | 0.3% / 0.15 / 46 | 7.8% / 2.09 / 43 | 2.7% / 1.36 / 24 | 4.5% / 1.97 / 36 |
| 7 | -1.6% / -1.64 / 20 | 0.5% / 0.41 / 29 | 5.2% / 1.45 / 26 | 2.4% / 1.90 / 12 | 4.2% / 2.18 / 21 |
| 8 | -1.1% / -0.73 / 53 | -0.3% / -0.17 / 42 | 3.8% / 1.04 / 52 | 4.9% / 2.45 / 39 | 6.7% / 2.43 / 38 |
| 9 | -3.5% / -3.10 / 29 | 1.2% / 0.65 / 33 | 6.4% / 1.95 / 30 | 2.0% / 1.56 / 15 | 3.4% / 1.86 / 27 |
| 10 | -0.5% / -0.34 / 37 | -0.0% / -0.02 / 33 | 3.1% / 0.97 / 39 | 3.6% / 1.70 / 31 | 5.1% / 2.16 / 31 |
| 11 | -0.4% / -0.24 / 53 | 0.4% / 0.18 / 42 | 2.3% / 0.65 / 52 | 4.1% / 1.77 / 39 | 7.0% / 2.53 / 38 |
| 12 | 0.0% / 0.03 / 37 | -0.6% / -0.34 / 33 | 2.6% / 0.86 / 39 | 3.7% / 1.75 / 31 | 4.5% / 1.84 / 31 |
| 13 | -1.3% / -1.06 / 53 | 0.5% / 0.32 / 42 | 4.4% / 1.27 / 52 | 2.8% / 1.47 / 39 | 4.4% / 1.76 / 38 |
| 14 | -0.8% / -0.61 / 53 | 1.2% / 0.63 / 42 | 2.7% / 0.82 / 52 | 3.1% / 1.36 / 39 | 4.8% / 1.89 / 38 |
| 15 | -0.1% / -0.09 / 37 | -0.8% / -0.45 / 33 | 2.5% / 0.71 / 39 | 4.5% / 2.12 / 31 | 5.1% / 2.13 / 31 |
| 16 | -0.5% / -0.36 / 31 | 0.4% / 0.26 / 28 | 2.4% / 0.75 / 33 | 2.1% / 1.17 / 26 | 5.2% / 2.24 / 23 |
| 17 | -0.9% / -0.79 / 37 | -0.5% / -0.40 / 33 | 3.3% / 1.05 / 39 | 3.3% / 1.95 / 31 | 4.5% / 1.96 / 31 |
| 18 | -1.1% / -0.95 / 29 | 0.2% / 0.20 / 32 | 4.2% / 1.24 / 33 | 2.9% / 1.57 / 26 | 2.7% / 1.22 / 34 |
| 19 | -1.3% / -1.10 / 29 | -0.3% / -0.22 / 32 | 3.5% / 0.98 / 33 | 4.3% / 2.25 / 26 | 2.9% / 1.30 / 34 |
| 20 | -0.9% / -0.68 / 31 | 0.1% / 0.09 / 28 | 2.7% / 0.86 / 33 | 1.6% / 1.19 / 26 | 5.0% / 2.12 / 23 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_0c6e` | 6 | 0.88 | 0.87/0.92 | 0.70/0.79 |
| 1 | `cfg_e187` | 6 | 0.84 | 0.84/0.92 | 0.70/0.82 |
| 2 | `cfg_fb06` | 3 | 0.91 | 0.91/0.94 | 0.75/0.83 |
| 3 | `cfg_ef0c` | 5 | 0.84 | 0.77/0.83 | 0.51/0.59 |
| 4 | `cfg_27b3` | 13 | 0.82 | 0.85/0.91 | 0.50/0.69 |
| 5 | `cfg_c118` | 11 | 0.80 | 0.87/0.92 | 0.54/0.72 |
| 6 | `cfg_ac38` | 15 | 0.80 | 0.63/0.82 | 0.39/0.60 |
| 7 | `cfg_2c15` | 4 | 0.88 | 0.86/0.88 | 0.72/0.77 |
| 8 | `cfg_9eeb` | 4 | 0.90 | 0.92/0.95 | 0.77/0.86 |
| 9 | `cfg_f388` | 3 | 0.84 | 0.91/0.94 | 0.79/0.85 |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 6.360e-04 over 1920 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 234.0, participation ratio 12.3, 95%-variance components 92 (rank bound T = 1239); raw grid 1920; raw + known prior 40554
- Primary method: li_ji; serial dependence: lag1_effective_n (AR(1) effective n); kurtosis passed as excess
- Calibration verified: **False** -> labels are `unverified` until reviewed

Unresolved:
- Effective-trial count is estimated from the eigen-spectrum of the full-grid development return correlation matrix; the estimate is bounded by the number of days (rank) and the choice of estimator (Li-Ji vs participation ratio) moves DSR materially.
- The earlier ICT Silver Bullet search has no recorded trial count, so it is not included in any trial total.
- Threshold changes across funnel_v1..v3 are additional researcher degrees of freedom not captured by a config count.
- Trial-Sharpe dispersion includes configs with very few trades, whose noisy Sharpe inflates the variance (and so the benchmark).

A candidate can be a research survivor (passes stages 1-7) without passing DSR; the two are reported separately.
CL results are unchanged rules on the development period: supporting evidence, not an independent replication.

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
