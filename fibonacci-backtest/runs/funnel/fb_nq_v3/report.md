# Screening funnel -- fb_nq_v3 (development stages only)

- Code: `b787b43e4447` (dirty working tree: True, diff sha256 `eec855afe3fd`)
- Config: `configs/funnel/fb_funnel_nq_v3.yaml` sha256 `d6166acccf691e69`; seed 2026120412
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'NQ': '2026-10-16', 'ES': '2026-10-16'}
- Frozen manifest sha256: `8716b53b9a5ba6b7` (53 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- NQ v1 (5,184 configs, 5m+15m incl. this 15m close-trigger slice) was scored on NQ 2018-2024 for this family (4/34 weak validation passers). NQ 2023-2024 gated many other families and the researcher has read those results. The v3 grid was shaped only by RTY Fibonacci results. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No Fibonacci metrics have been computed on NQ 2025+. Other families were scored on NQ 2025+, and the RTY Fibonacci v2 holdout was read on 2026-12-04 (#50 passed, #18 failed) before this grid was set.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 1920 | 1920 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 1920 | 1920 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 1920 | 1896 | 24 | 0 |  | 1304 | 98.75 | 98.75 |  |
| 3 performance & risk | hard_gate | 1896 | 90 | 1806 | 0 |  | 0 | 4.69 | 4.75 |  |
| 4 parameter stability | hard_gate | 90 | 89 | 1 | 0 |  | 0 | 4.64 | 98.89 |  |
| 5 time stability | hard_gate | 89 | 89 | 0 | 0 |  | 78 | 4.64 | 100.00 |  |
| 6 deduplication | dedup | 89 | 53 |  |  | 36 |  | 2.76 | 59.55 | best 2 per cluster |
| 7 execution stress | hard_gate | 53 | 53 | 0 | 0 |  | 2 | 2.76 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 53 |  |  |  |  |  |  |  | diagnostic only: unverified: 53 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 24 |
| s3:hard_reject:net_return | 793 |
| s3:hard_reject:sharpe | 1806 |
| s4:hard_reject:local_median_sharpe | 1 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | target/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_ffc2` | timeframe=15min, anchor=pivot16, level=0.55, trigger=close, trend=vwap, stop=atr2.0, target=ext2.0 | 17/42/52 | 111 | 18.7% | 3.5% | 1.02 | -2.4% | 212 | 1.76 | 4.0% | 55.1 | 3/3 | 1.00 | 0.56 | 0.46 | 5 | 12.7% | 0.32 | 0.53 | 18.2% | 17.8% | 20.3% | 16.5%/12.6% | 23.1 (interpolated) | pass | 0.356 (unverified) | -0.10 |
| 2 | `cfg_00e1` | timeframe=15min, anchor=pivot16, level=0.55, trigger=close, trend=vwap, stop=atr2.0, target=ext1.618 | 26/35/49 | 110 | 17.8% | 3.3% | 1.03 | -2.2% | 296 | 1.75 | 3.5% | 54.9 | 3/3 | 1.00 | 0.54 | 0.50 | 4 | 12.1% | 0.31 | 0.55 | 17.4% | 17.0% | 17.6% | 15.2%/13.2% | 21.5 (interpolated) | pass | 0.367 (unverified) | -0.21 |
| 3 | `cfg_9610` | timeframe=15min, anchor=pivot13, level=0.6, trigger=close, trend=ema200, stop=atr1.5, target=ext2.0 | 17/40/73 | 130 | 24.3% | 4.5% | 1.24 | -2.8% | 203 | 1.95 | 3.9% | 66.0 | 4/4 | 1.00 | 0.88 | 0.35 | 5 | 12.4% | 0.49 | 0.42 | 23.7% | 22.8% | 7.9% | 21.4%/17.4% | 23.7 (interpolated) | pass | 0.574 (unverified) | 0.03 |
| 4 | `cfg_477e` | timeframe=15min, anchor=pivot16, level=0.55, trigger=close, trend=vwap, stop=leg0.25, target=ext2.0 | 18/50/43 | 111 | 18.4% | 3.4% | 0.95 | -2.7% | 203 | 1.67 | 4.6% | 55.2 | 3/3 | 1.00 | 0.63 | 0.32 | 4 | 11.8% | 0.35 | 0.54 | 17.9% | 17.6% | 18.0% | 16.3%/12.9% | 23.2 (interpolated) | pass | 0.296 (unverified) | -0.21 |
| 5 | `cfg_ea92` | timeframe=15min, anchor=pivot16, level=0.55, trigger=close, trend=vwap, stop=atr1.5, target=ext1.618 | 26/28/56 | 110 | 16.6% | 3.1% | 1.05 | -2.8% | 164 | 1.80 | 2.9% | 54.4 | 3/3 | 1.00 | 0.60 | 0.46 | 5 | 10.8% | 0.34 | 0.59 | 16.2% | 15.8% | 14.0% | 14.6%/12.2% | 20.9 (interpolated) | pass | 0.381 (unverified) | -0.51 |
| 6 | `cfg_40b8` | timeframe=15min, anchor=pivot7, level=0.55, trigger=close, trend=vwap, stop=leg0.25, target=ext2.0 | 18/93/94 | 205 | 28.5% | 5.1% | 1.08 | -3.0% | 231 | 1.72 | 5.4% | 103.2 | 4/4 | 1.00 | 0.72 | 0.37 | 5 | 16.2% | 0.40 | 0.57 | 27.6% | 26.2% | 23.4% | 26.4%/21.2% | 17.9 (interpolated) | pass | 0.394 (unverified) | -0.08 |
| 7 | `cfg_0177` | timeframe=15min, anchor=pivot16, level=0.6, trigger=close, trend=ema200, stop=atr1.5, target=ext2.0 | 14/33/65 | 112 | 17.5% | 3.3% | 1.02 | -2.8% | 198 | 1.80 | 3.3% | 55.8 | 3/3 | 1.00 | 0.87 | 0.15 | 5 | 10.7% | 0.39 | 0.53 | 16.8% | 16.5% | 11.7% | 15.5%/12.4% | 22.6 (interpolated) | pass | 0.346 (unverified) | -0.09 |
| 8 | `cfg_39bf` | timeframe=15min, anchor=pivot16, level=0.6, trigger=close, trend=vwap, stop=leg0.25, target=ext2.0 | 17/48/49 | 114 | 17.3% | 3.2% | 0.90 | -2.8% | 296 | 1.61 | 4.6% | 56.6 | 3/3 | 1.00 | 0.95 | -0.04 | 4 | 8.8% | 0.46 | 0.58 | 17.1% | 16.7% | 18.3% | 15.2%/12.3% | 22.6 (interpolated) | pass | 0.257 (unverified) | -0.26 |
| 9 | `cfg_61de` | timeframe=15min, anchor=pivot13, level=0.6, trigger=close, trend=vwap, stop=leg0.25, target=ext2.0 | 19/54/62 | 135 | 20.4% | 3.8% | 0.99 | -3.6% | 216 | 1.63 | 5.2% | 67.7 | 4/4 | 1.00 | 0.75 | 0.24 | 5 | 12.0% | 0.38 | 0.53 | 19.9% | 17.2% | 12.5% | 17.0%/13.4% | 19.0 (interpolated) | pass | 0.326 (unverified) | -0.46 |
| 10 | `cfg_b3f7` | timeframe=15min, anchor=pivot10, level=0.55, trigger=close, trend=vwap, stop=leg0.25, target=ext2.0 | 17/64/67 | 148 | 15.6% | 3.0% | 0.83 | -4.7% | 416 | 1.46 | 5.4% | 74.1 | 4/4 | 1.00 | 0.75 | 0.08 | 5 | 10.0% | 0.33 | 0.59 | 15.3% | 14.7% | 9.5% | 14.4%/11.6% | 15.8 (interpolated) | pass | 0.213 (unverified) | 0.11 |
| 11 | `cfg_d0ac` | timeframe=15min, anchor=pivot13, level=0.6, trigger=close, trend=ema200, stop=leg0.25, target=ext2.0 | 17/58/55 | 130 | 20.5% | 3.8% | 0.97 | -3.4% | 295 | 1.64 | 5.1% | 65.8 | 4/4 | 1.00 | 0.73 | 0.25 | 5 | 8.7% | 0.58 | 0.48 | 20.1% | 19.0% | 11.8% | 18.4%/14.7% | 21.1 (interpolated) | pass | 0.321 (unverified) | -0.16 |
| 12 | `cfg_95ba` | timeframe=15min, anchor=pivot7, level=0.55, trigger=close, trend=vwap, stop=leg0.25, target=ext1.618 | 35/79/91 | 205 | 29.9% | 5.4% | 1.14 | -2.3% | 180 | 1.79 | 4.8% | 103.1 | 4/4 | 1.00 | 0.70 | 0.43 | 5 | 18.5% | 0.35 | 0.54 | 29.1% | 28.4% | 24.6% | 27.7%/21.6% | 18.6 (interpolated) | pass | 0.457 (unverified) | 0.00 |
| 13 | `cfg_c97b` | timeframe=15min, anchor=pivot10, level=0.55, trigger=close, trend=vwap, stop=leg0.25, target=ext1.618 | 31/52/65 | 148 | 16.6% | 3.1% | 0.88 | -4.1% | 417 | 1.50 | 4.8% | 74.4 | 4/4 | 1.00 | 0.73 | 0.15 | 5 | 11.3% | 0.32 | 0.58 | 15.8% | 15.3% | 10.3% | 15.1%/12.2% | 15.8 (interpolated) | pass | 0.244 (unverified) | 0.19 |
| 14 | `cfg_7177` | timeframe=15min, anchor=pivot16, level=0.6, trigger=close, trend=vwap, stop=leg0.25, target=ext1.618 | 26/39/48 | 113 | 15.3% | 2.9% | 0.86 | -2.9% | 227 | 1.56 | 4.1% | 56.2 | 3/3 | 1.00 | 0.88 | -0.02 | 4 | 7.1% | 0.50 | 0.61 | 15.0% | 14.8% | 15.7% | 14.2%/11.1% | 20.8 (interpolated) | pass | 0.228 (unverified) | -0.41 |
| 15 | `cfg_648d` | timeframe=15min, anchor=pivot10, level=0.6, trigger=close, trend=vwap, stop=leg0.25, target=ext1.272 | 59/34/67 | 160 | 17.5% | 3.3% | 1.02 | -3.9% | 385 | 1.60 | 3.6% | 80.1 | 4/4 | 1.00 | 0.79 | 0.22 | 5 | 8.0% | 0.54 | 0.49 | 17.0% | 16.2% | 8.5% | 15.9%/13.4% | 15.6 (interpolated) | pass | 0.352 (unverified) | -0.07 |
| 16 | `cfg_e453` | timeframe=15min, anchor=pivot13, level=0.6, trigger=close, trend=vwap, stop=atr1.5, target=ext2.0 | 18/36/81 | 135 | 16.4% | 3.1% | 0.90 | -2.8% | 214 | 1.58 | 3.9% | 68.0 | 4/4 | 1.00 | 0.81 | 0.10 | 5 | 11.6% | 0.28 | 0.64 | 16.0% | 15.4% | 7.1% | 15.0%/11.4% | 16.0 (interpolated) | pass | 0.248 (unverified) | -0.28 |
| 17 | `cfg_7b7c` | timeframe=15min, anchor=pivot10, level=0.55, trigger=close, trend=vwap, stop=leg0.25, target=ext1.272 | 48/38/61 | 147 | 15.8% | 3.0% | 0.91 | -4.2% | 349 | 1.56 | 3.7% | 73.9 | 4/4 | 1.00 | 0.81 | 0.10 | 5 | 8.4% | 0.47 | 0.57 | 15.3% | 14.7% | 7.7% | 14.4%/11.4% | 14.7 (interpolated) | pass | 0.263 (unverified) | 0.08 |
| 18 | `cfg_05e1` | timeframe=15min, anchor=pivot16, level=0.6, trigger=close, trend=vwap, stop=atr1.5, target=ext2.0 | 15/30/69 | 114 | 14.2% | 2.7% | 0.87 | -2.7% | 214 | 1.63 | 3.3% | 56.2 | 3/3 | 1.00 | 0.90 | -0.03 | 5 | 8.1% | 0.41 | 0.69 | 13.8% | 13.4% | 21.5% | 13.2%/10.2% | 18.4 (interpolated) | pass | 0.220 (unverified) | -0.24 |
| 19 | `cfg_c69c` | timeframe=15min, anchor=pivot10, level=0.6, trigger=close, trend=vwap, stop=leg0.25, target=swing | 82/17/53 | 152 | 12.8% | 2.4% | 1.05 | -2.9% | 371 | 1.60 | 2.5% | 76.2 | 4/4 | 1.00 | 0.78 | 0.26 | 5 | 5.5% | 0.57 | 0.41 | 12.4% | 11.8% | 3.6% | 11.6%/9.5% | 12.7 (interpolated) | pass | 0.389 (unverified) | -0.36 |
| 20 | `cfg_8e12` | timeframe=15min, anchor=pivot13, level=0.6, trigger=close, trend=vwap, stop=leg0.25, target=ext1.618 | 31/43/60 | 134 | 16.6% | 3.1% | 0.89 | -3.2% | 191 | 1.52 | 4.6% | 67.5 | 4/4 | 1.00 | 0.71 | 0.18 | 5 | 9.3% | 0.41 | 0.53 | 15.5% | 15.1% | 11.0% | 15.0%/13.1% | 17.6 (interpolated) | pass | 0.256 (unverified) | -0.59 |
| 21 | `cfg_a54f` | timeframe=15min, anchor=pivot10, level=0.6, trigger=close, trend=vwap, stop=origin, target=ext2.0 | 27/75/60 | 162 | 18.8% | 3.5% | 0.88 | -4.3% | 347 | 1.46 | 6.3% | 80.7 | 4/4 | 1.00 | 0.68 | 0.20 | 5 | 12.9% | 0.31 | 0.48 | 18.2% | 17.7% | 10.3% | 16.4%/12.7% | 16.2 (interpolated) | pass | 0.256 (unverified) | -0.18 |
| 22 | `cfg_c25f` | timeframe=15min, anchor=pivot7, level=0.55, trigger=close, trend=vwap, stop=leg0.25, target=swing | 81/39/71 | 191 | 20.4% | 3.8% | 1.21 | -2.0% | 210 | 1.76 | 2.8% | 94.9 | 4/4 | 1.00 | 0.59 | 0.61 | 5 | 9.8% | 0.49 | 0.46 | 19.4% | 18.2% | 15.6% | 18.5%/14.5% | 14.8 (interpolated) | pass | 0.541 (unverified) | -0.29 |
| 23 | `cfg_95c5` | timeframe=15min, anchor=pivot16, level=0.6, trigger=close, trend=ema200, stop=atr2.0, target=ext2.0 | 14/43/55 | 112 | 15.2% | 2.9% | 0.85 | -3.4% | 280 | 1.60 | 3.9% | 55.7 | 3/3 | 1.00 | 0.68 | 0.17 | 5 | 9.4% | 0.38 | 0.61 | 14.8% | 14.1% | 13.1% | 14.1%/10.8% | 19.3 (interpolated) | pass | 0.217 (unverified) | -0.24 |
| 24 | `cfg_1a96` | timeframe=15min, anchor=pivot10, level=0.6, trigger=close, trend=vwap, stop=leg0.25, target=ext1.618 | 42/46/74 | 162 | 16.8% | 3.2% | 0.89 | -3.2% | 306 | 1.47 | 4.8% | 80.6 | 4/4 | 1.00 | 0.82 | 0.07 | 5 | 12.5% | 0.26 | 0.54 | 16.2% | 15.8% | 10.3% | 15.6%/11.6% | 14.6 (interpolated) | pass | 0.256 (unverified) | -0.20 |
| 25 | `cfg_64b0` | timeframe=15min, anchor=pivot10, level=0.6, trigger=close, trend=vwap, stop=origin, target=ext1.618 | 46/59/57 | 162 | 20.1% | 3.7% | 0.95 | -3.3% | 285 | 1.52 | 5.6% | 80.7 | 4/4 | 1.00 | 0.67 | 0.28 | 5 | 12.5% | 0.38 | 0.47 | 18.8% | 18.2% | 11.2% | 17.8%/13.9% | 16.9 (interpolated) | pass | 0.307 (unverified) | -0.10 |
| 26 | `cfg_2c21` | timeframe=15min, anchor=pivot10, level=0.6, trigger=close, trend=vwap, stop=atr2.0, target=ext1.618 | 45/40/77 | 162 | 15.6% | 2.9% | 0.82 | -2.9% | 195 | 1.42 | 4.6% | 80.9 | 4/4 | 1.00 | 0.60 | 0.22 | 5 | 11.1% | 0.28 | 0.61 | 15.0% | 13.9% | 6.3% | 13.3%/9.5% | 13.3 (interpolated) | pass | 0.201 (unverified) | -0.11 |
| 27 | `cfg_8677` | timeframe=15min, anchor=pivot13, level=0.6, trigger=close, trend=vwap, stop=leg0.25, target=swing | 69/13/45 | 127 | 11.9% | 2.3% | 0.93 | -2.8% | 522 | 1.57 | 2.6% | 64.3 | 4/4 | 1.00 | 0.65 | 0.28 | 4 | 5.8% | 0.51 | 0.48 | 11.4% | 11.0% | 3.6% | 10.6%/8.6% | 13.7 (interpolated) | pass | 0.292 (unverified) | -1.00 |
| 28 | `cfg_3a59` | timeframe=15min, anchor=pivot10, level=0.6, trigger=close, trend=vwap, stop=leg0.25, target=ext2.0 | 25/60/77 | 162 | 16.6% | 3.1% | 0.86 | -4.2% | 369 | 1.45 | 5.5% | 80.3 | 4/4 | 1.00 | 0.76 | 0.11 | 5 | 12.1% | 0.24 | 0.55 | 15.8% | 14.6% | 10.4% | 14.9%/11.5% | 14.3 (interpolated) | pass | 0.236 (unverified) | -0.25 |
| 29 | `cfg_c1bf` | timeframe=15min, anchor=pivot10, level=0.6, trigger=close, trend=vwap, stop=atr1.5, target=ext1.618 | 41/35/86 | 162 | 15.2% | 2.9% | 0.91 | -3.1% | 201 | 1.49 | 3.9% | 80.5 | 4/4 | 1.00 | 0.65 | 0.27 | 5 | 10.1% | 0.33 | 0.59 | 13.7% | 13.0% | 10.6% | 13.3%/10.1% | 12.3 (interpolated) | pass | 0.265 (unverified) | 0.01 |
| 30 | `cfg_9e2e` | timeframe=15min, anchor=pivot10, level=0.6, trigger=close, trend=ema200, stop=atr1.5, target=ext2.0 | 17/52/83 | 152 | 16.7% | 3.1% | 0.99 | -2.8% | 253 | 1.60 | 4.2% | 76.1 | 4/4 | 1.00 | 0.80 | 0.19 | 5 | 5.5% | 0.67 | 0.52 | 16.1% | 15.6% | 8.0% | 15.5%/12.3% | 15.2 (interpolated) | pass | 0.325 (unverified) | -0.59 |
| 31 | `cfg_88cf` | timeframe=15min, anchor=pivot13, level=0.6, trigger=close, trend=vwap, stop=atr1.5, target=ext1.618 | 31/26/77 | 134 | 15.2% | 2.9% | 0.91 | -3.0% | 191 | 1.56 | 3.4% | 67.7 | 4/4 | 1.00 | 0.83 | 0.08 | 5 | 10.1% | 0.32 | 0.61 | 13.4% | 13.0% | 5.3% | 12.6%/10.1% | 15.1 (interpolated) | pass | 0.256 (unverified) | -0.44 |
| 32 | `cfg_2142` | timeframe=15min, anchor=pivot13, level=0.618, trigger=close, trend=ema200, stop=atr1.5, target=ext2.0 | 14/42/82 | 138 | 13.8% | 2.6% | 0.78 | -2.8% | 300 | 1.48 | 3.9% | 69.8 | 4/4 | 1.00 | 0.82 | -0.04 | 5 | 6.1% | 0.56 | 0.63 | 13.4% | 12.7% | 2.7% | 12.8%/8.9% | 13.9 (interpolated) | pass | 0.170 (unverified) | 0.32 |
| 33 | `cfg_2f35` | timeframe=15min, anchor=pivot10, level=0.6, trigger=close, trend=ema200, stop=atr1.5, target=ext1.618 | 30/42/80 | 152 | 16.0% | 3.0% | 0.99 | -3.5% | 472 | 1.60 | 3.7% | 76.3 | 4/4 | 1.00 | 0.76 | 0.24 | 4 | 4.4% | 0.72 | 0.52 | 14.9% | 14.3% | 5.7% | 13.8%/10.9% | 14.3 (interpolated) | pass | 0.332 (unverified) | -0.57 |
| 34 | `cfg_b20f` | timeframe=15min, anchor=pivot10, level=0.6, trigger=close, trend=vwap, stop=origin, target=ext1.272 | 63/45/52 | 160 | 16.6% | 3.1% | 0.91 | -3.8% | 319 | 1.51 | 4.2% | 80.1 | 4/4 | 1.00 | 0.68 | 0.23 | 4 | 6.6% | 0.60 | 0.50 | 16.2% | 15.8% | 7.7% | 15.7%/11.9% | 16.0 (interpolated) | pass | 0.272 (unverified) | -0.04 |
| 35 | `cfg_461c` | timeframe=15min, anchor=pivot16, level=0.6, trigger=close, trend=vwap, stop=leg0.25, target=ext1.272 | 40/26/44 | 110 | 12.2% | 2.3% | 0.81 | -2.7% | 359 | 1.53 | 3.2% | 55.0 | 3/3 | 1.00 | 0.69 | 0.12 | 4 | 7.5% | 0.36 | 0.67 | 11.8% | 11.4% | 10.9% | 10.8%/8.8% | 15.4 (interpolated) | pass | 0.199 (unverified) | -0.49 |
| 36 | `cfg_a4e9` | timeframe=15min, anchor=pivot10, level=0.55, trigger=close, trend=vwap, stop=leg0.25, target=swing | 75/17/49 | 141 | 11.3% | 2.2% | 0.85 | -4.1% | 541 | 1.50 | 2.4% | 71.4 | 4/4 | 1.00 | 0.82 | 0.03 | 4 | 4.8% | 0.58 | 0.51 | 10.8% | 10.3% | 4.2% | 10.1%/7.9% | 11.6 (interpolated) | pass | 0.236 (unverified) | 0.01 |
| 37 | `cfg_bed6` | timeframe=15min, anchor=pivot10, level=0.6, trigger=close, trend=vwap, stop=atr1.5, target=ext2.0 | 25/47/90 | 162 | 15.6% | 2.9% | 0.90 | -4.0% | 306 | 1.48 | 4.6% | 80.5 | 4/4 | 1.00 | 0.67 | 0.22 | 5 | 11.0% | 0.29 | 0.61 | 15.0% | 14.0% | 11.2% | 13.7%/11.1% | 12.9 (interpolated) | pass | 0.249 (unverified) | -0.02 |
| 38 | `cfg_9c95` | timeframe=15min, anchor=pivot10, level=0.6, trigger=close, trend=vwap, stop=atr2.0, target=ext2.0 | 26/55/81 | 162 | 14.6% | 2.8% | 0.77 | -3.9% | 306 | 1.38 | 5.3% | 80.2 | 4/4 | 1.00 | 0.57 | 0.20 | 5 | 10.7% | 0.26 | 0.62 | 13.2% | 12.7% | 6.4% | 12.5%/9.0% | 12.8 (interpolated) | pass | 0.171 (unverified) | -0.13 |
| 39 | `cfg_9bfb` | timeframe=15min, anchor=pivot7, level=0.5, trigger=close, trend=vwap, stop=leg0.25, target=ext2.0 | 19/81/83 | 183 | 19.6% | 3.6% | 0.75 | -3.5% | 234 | 1.49 | 4.7% | 91.5 | 3/3 | 1.00 | 0.50 | 0.25 | 4 | 12.0% | 0.39 | 0.81 | 18.7% | 17.8% | 13.5% | 17.4%/11.1% | 14.6 (interpolated) | pass | 0.120 (unverified) | -0.06 |
| 40 | `cfg_dd60` | timeframe=15min, anchor=pivot10, level=0.64, trigger=close, trend=ema200, stop=atr1.5, target=ext2.0 | 18/57/90 | 165 | 13.1% | 2.5% | 0.77 | -5.8% | 836 | 1.42 | 4.2% | 82.6 | 4/4 | 1.00 | 0.57 | 0.20 | 4 | 0.6% | 0.96 | 0.65 | 12.7% | 11.7% | 2.2% | 11.5%/8.5% | 12.2 (interpolated) | pass | 0.166 (unverified) | -0.42 |
| 41 | `cfg_240e` | timeframe=15min, anchor=pivot13, level=0.6, trigger=close, trend=ema200, stop=atr1.5, target=ext1.272 | 34/25/69 | 128 | 15.0% | 2.8% | 0.91 | -2.8% | 210 | 1.63 | 2.9% | 64.9 | 4/4 | 1.00 | 0.67 | 0.25 | 5 | 6.4% | 0.58 | 0.62 | 14.6% | 14.1% | -1.3% | 14.1%/11.1% | 16.2 (interpolated) | pass | 0.255 (unverified) | -0.37 |
| 42 | `cfg_ba6d` | timeframe=15min, anchor=pivot10, level=0.6, trigger=close, trend=vwap, stop=origin, target=swing | 86/26/40 | 152 | 12.1% | 2.3% | 0.91 | -3.1% | 391 | 1.51 | 3.0% | 76.3 | 4/4 | 1.00 | 0.60 | 0.30 | 5 | 5.2% | 0.57 | 0.43 | 11.4% | 10.9% | 2.1% | 11.1%/8.7% | 12.3 (interpolated) | pass | 0.284 (unverified) | -0.32 |
| 43 | `cfg_4370` | timeframe=15min, anchor=pivot10, level=0.64, trigger=close, trend=ema200, stop=atr1.5, target=ext1.618 | 31/47/87 | 165 | 12.2% | 2.3% | 0.75 | -5.6% | 836 | 1.40 | 3.7% | 82.6 | 4/4 | 1.00 | 0.48 | 0.27 | 4 | -0.6% | 1.05 | 0.62 | 11.6% | 11.1% | 2.2% | 11.2%/8.8% | 11.3 (interpolated) | pass | 0.160 (unverified) | -0.46 |
| 44 | `cfg_f755` | timeframe=15min, anchor=pivot13, level=0.6, trigger=close, trend=vwap, stop=atr1.5, target=ext1.272 | 43/18/71 | 132 | 11.5% | 2.2% | 0.77 | -2.1% | 216 | 1.48 | 2.6% | 66.5 | 4/4 | 1.00 | 0.64 | 0.13 | 4 | 5.2% | 0.53 | 0.76 | 11.0% | 10.2% | -0.8% | 10.6%/6.9% | 11.9 (interpolated) | pass | 0.151 (unverified) | -0.54 |
| 45 | `cfg_02c7` | timeframe=15min, anchor=pivot7, level=0.6, trigger=close, trend=vwap, stop=leg0.25, target=ext1.618 | 47/60/98 | 205 | 14.2% | 2.7% | 0.76 | -3.0% | 384 | 1.36 | 4.8% | 101.8 | 4/4 | 0.75 | 0.70 | 0.06 | 5 | 10.0% | 0.30 | 0.70 | 13.3% | 12.7% | 9.2% | 12.8%/10.4% | 10.5 (interpolated) | pass | 0.176 (unverified) | -0.49 |
| 46 | `cfg_69ea` | timeframe=15min, anchor=pivot13, level=0.55, trigger=close, trend=ema200, stop=atr1.5, target=ext2.0 | 14/42/69 | 125 | 12.6% | 2.4% | 0.78 | -3.0% | 293 | 1.53 | 3.7% | 63.2 | 4/4 | 1.00 | 0.66 | 0.12 | 5 | 7.8% | 0.38 | 0.71 | 12.1% | 11.7% | 4.3% | 11.8%/8.5% | 14.6 (interpolated) | pass | 0.166 (unverified) | -0.25 |
| 47 | `cfg_c8a8` | timeframe=15min, anchor=pivot16, level=0.55, trigger=close, trend=vwap, stop=atr1.5, target=swing | 50/11/44 | 105 | 9.1% | 1.8% | 0.83 | -1.7% | 342 | 1.56 | 1.7% | 52.8 | 3/3 | 1.00 | 0.52 | 0.32 | 4 | 4.1% | 0.53 | 0.69 | 8.7% | 8.4% | 6.0% | 8.5%/6.2% | 13.1 (interpolated) | pass | 0.214 (unverified) | -0.77 |
| 48 | `cfg_0119` | timeframe=15min, anchor=pivot16, level=0.55, trigger=close, trend=vwap, stop=atr2.0, target=swing | 53/14/38 | 105 | 9.4% | 1.8% | 0.77 | -2.0% | 342 | 1.51 | 2.1% | 53.0 | 3/3 | 1.00 | 0.48 | 0.29 | 4 | 4.0% | 0.54 | 0.68 | 9.0% | 8.6% | 10.4% | 8.6%/7.0% | 13.4 (interpolated) | pass | 0.187 (unverified) | -0.62 |
| 49 | `cfg_9c78` | timeframe=15min, anchor=pivot10, level=0.5, trigger=close, trend=vwap, stop=atr1.5, target=swing | 57/12/49 | 118 | 8.3% | 1.6% | 0.78 | -2.5% | 239 | 1.49 | 1.5% | 60.0 | 3/3 | 1.00 | 0.55 | 0.23 | 5 | 5.4% | 0.34 | 0.72 | 7.8% | 7.4% | 3.5% | 7.3%/5.6% | 9.4 (interpolated) | pass | 0.176 (unverified) | -0.38 |
| 50 | `cfg_23d8` | timeframe=15min, anchor=pivot7, level=0.6, trigger=close, trend=ema200, stop=atr1.5, target=ext2.0 | 21/72/110 | 203 | 16.1% | 3.0% | 0.82 | -5.4% | 549 | 1.42 | 5.1% | 100.4 | 4/4 | 0.75 | 0.69 | 0.12 | 4 | 2.5% | 0.84 | 0.67 | 15.4% | 14.6% | 6.7% | 15.3%/11.1% | 11.0 (interpolated) | pass | 0.194 (unverified) | -0.76 |
| 51 | `cfg_c4f4` | timeframe=15min, anchor=pivot13, level=0.6, trigger=close, trend=ema200, stop=atr1.5, target=swing | 54/11/62 | 127 | 11.0% | 2.1% | 0.81 | -2.4% | 309 | 1.53 | 2.0% | 64.5 | 4/4 | 1.00 | 0.56 | 0.26 | 4 | 5.0% | 0.54 | 0.71 | 10.7% | 10.4% | 0.6% | 10.2%/7.6% | 12.3 (interpolated) | pass | 0.192 (unverified) | -0.59 |
| 52 | `cfg_e6e5` | timeframe=15min, anchor=pivot13, level=0.6, trigger=close, trend=vwap, stop=origin, target=swing | 71/23/33 | 127 | 10.5% | 2.0% | 0.77 | -3.8% | 533 | 1.45 | 3.0% | 64.4 | 4/4 | 1.00 | 0.64 | 0.13 | 3 | 3.5% | 0.63 | 0.54 | 10.1% | 9.3% | 1.2% | 9.5%/6.9% | 11.7 (interpolated) | pass | 0.189 (unverified) | -0.90 |
| 53 | `cfg_be4d` | timeframe=15min, anchor=pivot7, level=0.6, trigger=close, trend=ema200, stop=atr1.5, target=ext1.618 | 36/61/106 | 203 | 13.6% | 2.6% | 0.75 | -6.2% | 555 | 1.37 | 4.6% | 100.6 | 4/4 | 0.75 | 0.65 | 0.10 | 4 | 1.1% | 0.92 | 0.67 | 12.9% | 12.1% | 4.5% | 12.6%/9.4% | 10.1 (interpolated) | pass | 0.156 (unverified) | -0.86 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 3.4% / 0.93 / 26 | 0.3% / 0.18 / 18 | 4.2% / 1.16 / 26 | 4.3% / 1.60 / 20 | 5.3% / 1.14 / 21 |
| 2 | 2.2% / 0.70 / 26 | -0.1% / -0.06 / 18 | 4.8% / 1.38 / 26 | 5.1% / 1.82 / 19 | 4.8% / 1.06 / 21 |
| 3 | 4.1% / 1.06 / 24 | 1.7% / 0.76 / 29 | 3.8% / 0.91 / 28 | 2.2% / 0.85 / 24 | 10.6% / 2.35 / 25 |
| 4 | 4.2% / 1.12 / 26 | -0.1% / -0.03 / 18 | 3.8% / 1.00 / 26 | 3.5% / 1.19 / 20 | 5.8% / 1.14 / 21 |
| 5 | 3.4% / 1.18 / 26 | 0.5% / 0.36 / 18 | 4.7% / 1.43 / 26 | 5.2% / 1.93 / 19 | 1.9% / 0.48 / 21 |
| 6 | 5.7% / 1.28 / 33 | 2.3% / 0.97 / 50 | 10.6% / 1.35 / 36 | 0.8% / 0.30 / 41 | 6.6% / 1.42 / 45 |
| 7 | 2.1% / 0.79 / 19 | 0.7% / 0.35 / 23 | 5.1% / 1.20 / 28 | 2.3% / 0.96 / 23 | 6.2% / 1.51 / 19 |
| 8 | 3.0% / 0.83 / 27 | -0.5% / -0.22 / 19 | 7.7% / 2.04 / 19 | 3.4% / 1.20 / 25 | 2.6% / 0.54 / 24 |
| 9 | 2.4% / 0.53 / 31 | 1.4% / 0.61 / 27 | 7.5% / 1.92 / 22 | 1.8% / 0.61 / 28 | 5.9% / 1.22 / 27 |
| 10 | 5.1% / 1.11 / 32 | 0.9% / 0.46 / 31 | 2.0% / 0.54 / 33 | 2.9% / 1.07 / 24 | 3.9% / 0.93 / 28 |
| 11 | 1.7% / 0.44 / 24 | 1.3% / 0.53 / 29 | 5.1% / 1.05 / 28 | 0.3% / 0.11 / 24 | 10.9% / 2.25 / 25 |
| 12 | 5.7% / 1.40 / 33 | 2.1% / 0.94 / 50 | 9.6% / 1.24 / 36 | 1.5% / 0.50 / 41 | 8.2% / 1.67 / 45 |
| 13 | 4.5% / 1.00 / 32 | 0.9% / 0.49 / 31 | 1.7% / 0.48 / 33 | 3.9% / 1.34 / 24 | 4.7% / 1.07 / 28 |
| 14 | 1.8% / 0.57 / 27 | -0.4% / -0.19 / 19 | 7.6% / 2.32 / 19 | 3.5% / 1.17 / 24 | 2.1% / 0.44 / 24 |
| 15 | 1.2% / 0.35 / 31 | 1.4% / 0.73 / 33 | 3.2% / 0.78 / 29 | 2.1% / 0.80 / 35 | 8.8% / 2.31 / 32 |
| 16 | 3.5% / 0.80 / 31 | 2.1% / 0.96 / 27 | 4.3% / 1.40 / 22 | 3.6% / 1.25 / 28 | 2.0% / 0.49 / 27 |
| 17 | 1.4% / 0.40 / 32 | 0.6% / 0.36 / 31 | 3.7% / 0.88 / 33 | 2.4% / 0.95 / 24 | 6.8% / 1.91 / 27 |
| 18 | 2.7% / 0.80 / 27 | 0.6% / 0.32 / 19 | 5.7% / 1.79 / 19 | 3.4% / 1.29 / 25 | 1.2% / 0.31 / 24 |
| 19 | 2.2% / 0.79 / 31 | 0.6% / 0.43 / 32 | 1.4% / 0.51 / 26 | 1.2% / 0.62 / 34 | 6.9% / 2.80 / 29 |
| 20 | 1.5% / 0.38 / 31 | 1.0% / 0.49 / 27 | 6.6% / 2.02 / 22 | 1.8% / 0.59 / 27 | 4.8% / 1.03 / 27 |
| 21 | 1.7% / 0.39 / 32 | 2.5% / 1.07 / 33 | 5.2% / 1.33 / 29 | 2.9% / 0.94 / 35 | 5.2% / 0.99 / 33 |
| 22 | 1.1% / 0.48 / 31 | 1.6% / 0.94 / 47 | 9.6% / 1.89 / 32 | 0.2% / 0.10 / 39 | 6.6% / 1.95 / 42 |
| 23 | 1.2% / 0.43 / 19 | 0.3% / 0.14 / 23 | 5.4% / 1.16 / 28 | 2.3% / 0.89 / 23 | 5.3% / 1.29 / 19 |
| 24 | 3.9% / 0.98 / 32 | 2.1% / 1.03 / 33 | 2.7% / 0.86 / 29 | 3.2% / 1.12 / 35 | 3.8% / 0.78 / 33 |
| 25 | 2.0% / 0.47 / 32 | 2.2% / 1.00 / 33 | 4.3% / 1.20 / 29 | 3.5% / 1.12 / 35 | 6.8% / 1.20 / 33 |
| 26 | 2.0% / 0.49 / 32 | 2.6% / 1.24 / 33 | 2.8% / 0.90 / 29 | 4.0% / 1.28 / 35 | 3.3% / 0.67 / 33 |
| 27 | -0.5% / -0.15 / 31 | 0.1% / 0.09 / 25 | 6.0% / 2.29 / 21 | 0.2% / 0.11 / 26 | 5.8% / 1.94 / 24 |
| 28 | 4.0% / 0.92 / 32 | 2.5% / 1.09 / 33 | 3.2% / 0.97 / 29 | 2.5% / 0.89 / 35 | 3.5% / 0.73 / 33 |
| 29 | 0.8% / 0.25 / 32 | 3.5% / 1.74 / 33 | 2.9% / 0.99 / 29 | 4.7% / 1.55 / 35 | 2.6% / 0.62 / 33 |
| 30 | 1.0% / 0.32 / 32 | 2.3% / 1.14 / 34 | 0.6% / 0.16 / 33 | 1.6% / 0.64 / 29 | 10.6% / 2.65 / 24 |
| 31 | 2.2% / 0.63 / 31 | 1.7% / 0.88 / 27 | 4.6% / 1.55 / 22 | 3.8% / 1.31 / 27 | 2.1% / 0.52 / 27 |
| 32 | 0.5% / 0.18 / 28 | 0.4% / 0.19 / 25 | 4.7% / 1.07 / 28 | 0.5% / 0.19 / 27 | 7.3% / 1.73 / 30 |
| 33 | 0.8% / 0.29 / 32 | 2.3% / 1.21 / 34 | -1.4% / -0.40 / 33 | 2.7% / 1.02 / 29 | 11.1% / 2.71 / 24 |
| 34 | -0.8% / -0.19 / 31 | 1.2% / 0.64 / 33 | 4.0% / 0.97 / 29 | 2.0% / 0.73 / 35 | 9.4% / 2.29 / 32 |
| 35 | 1.0% / 0.37 / 27 | -0.6% / -0.41 / 18 | 4.4% / 1.87 / 19 | 3.2% / 1.13 / 23 | 3.8% / 0.88 / 23 |
| 36 | -0.9% / -0.29 / 31 | 0.8% / 0.50 / 30 | 3.0% / 0.94 / 30 | 1.9% / 0.93 / 24 | 6.2% / 2.47 / 26 |
| 37 | 1.5% / 0.42 / 32 | 4.0% / 1.81 / 33 | 3.0% / 0.95 / 29 | 4.1% / 1.38 / 35 | 2.2% / 0.53 / 33 |
| 38 | 2.4% / 0.57 / 32 | 3.1% / 1.34 / 33 | 2.8% / 0.84 / 29 | 3.5% / 1.12 / 35 | 2.0% / 0.47 / 33 |
| 39 | 2.6% / 0.58 / 32 | 3.1% / 1.60 / 40 | 6.1% / 0.77 / 36 | -0.2% / -0.07 / 34 | 6.8% / 1.40 / 41 |
| 40 | 0.9% / 0.26 / 37 | 0.4% / 0.27 / 28 | -2.2% / -0.62 / 34 | 1.6% / 0.57 / 38 | 12.4% / 2.81 / 28 |
| 41 | 0.6% / 0.26 / 24 | 0.3% / 0.18 / 29 | 3.4% / 0.74 / 28 | 2.0% / 0.82 / 22 | 8.1% / 2.24 / 25 |
| 42 | 0.7% / 0.25 / 31 | 0.6% / 0.41 / 32 | 2.7% / 0.89 / 26 | 1.1% / 0.50 / 34 | 6.6% / 2.50 / 29 |
| 43 | 0.6% / 0.20 / 37 | 0.7% / 0.46 / 28 | -3.3% / -1.01 / 34 | 1.4% / 0.58 / 38 | 12.8% / 2.86 / 28 |
| 44 | -0.3% / -0.08 / 31 | 1.2% / 0.80 / 27 | 6.0% / 1.48 / 22 | 2.6% / 1.02 / 26 | 1.5% / 0.53 / 26 |
| 45 | 2.8% / 0.72 / 35 | 2.2% / 0.93 / 47 | 2.9% / 0.77 / 36 | 1.6% / 0.57 / 44 | 3.8% / 0.89 / 43 |
| 46 | 0.7% / 0.26 / 23 | 0.3% / 0.18 / 29 | 4.2% / 0.96 / 31 | 2.5% / 1.03 / 22 | 4.4% / 1.22 / 20 |
| 47 | 1.4% / 0.66 / 26 | -0.6% / -0.60 / 15 | 4.8% / 1.74 / 26 | 3.2% / 1.81 / 18 | 0.1% / 0.06 / 20 |
| 48 | 0.4% / 0.17 / 26 | -1.1% / -1.02 / 15 | 5.1% / 1.72 / 26 | 3.1% / 1.69 / 18 | 1.6% / 0.53 / 20 |
| 49 | 0.2% / 0.11 / 32 | 2.0% / 1.51 / 23 | 2.7% / 0.92 / 25 | 1.7% / 1.09 / 17 | 1.4% / 0.74 / 21 |
| 50 | 1.3% / 0.36 / 31 | 2.7% / 1.12 / 48 | -2.5% / -0.59 / 42 | 1.0% / 0.39 / 42 | 13.2% / 2.54 / 40 |
| 51 | 1.7% / 0.71 / 24 | -0.8% / -0.66 / 30 | 2.7% / 0.71 / 27 | 1.4% / 0.80 / 21 | 5.7% / 1.81 / 25 |
| 52 | -2.0% / -0.58 / 31 | 0.3% / 0.22 / 25 | 6.8% / 2.55 / 21 | -0.4% / -0.15 / 26 | 5.8% / 1.88 / 24 |
| 53 | 1.5% / 0.45 / 31 | 2.7% / 1.11 / 48 | -4.0% / -1.10 / 42 | 1.0% / 0.45 / 42 | 12.3% / 2.42 / 40 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_00e1` | 4 | 0.89 | 0.89/0.92 | 0.66/0.80 |
| 1 | `cfg_c8a8` | 2 | 0.93 | 0.91/0.91 | 0.77/0.77 |
| 2 | `cfg_0177` | 8 | 0.81 | 0.86/0.92 | 0.57/0.70 |
| 3 | `cfg_02c7` | 1 | n/a | n/a/n/a | n/a/n/a |
| 4 | `cfg_39bf` | 6 | 0.83 | 0.81/0.86 | 0.55/0.68 |
| 5 | `cfg_40b8` | 8 | 0.85 | 0.86/0.92 | 0.57/0.70 |
| 6 | `cfg_9610` | 6 | 0.85 | 0.87/0.95 | 0.66/0.77 |
| 7 | `cfg_c1bf` | 3 | 0.84 | 0.85/0.90 | 0.74/0.79 |
| 8 | `cfg_1a96` | 2 | 0.94 | 0.95/0.95 | 0.86/0.86 |
| 9 | `cfg_9e2e` | 6 | 0.85 | 0.90/0.93 | 0.70/0.80 |
| 10 | `cfg_2142` | 1 | n/a | n/a/n/a | n/a/n/a |
| 11 | `cfg_23d8` | 2 | 0.98 | 0.96/0.96 | 0.88/0.88 |
| 12 | `cfg_240e` | 2 | 0.86 | 0.87/0.87 | 0.65/0.65 |
| 13 | `cfg_e453` | 3 | 0.85 | 0.87/0.91 | 0.71/0.77 |
| 14 | `cfg_2c21` | 2 | 0.95 | 0.95/0.95 | 0.85/0.85 |
| 15 | `cfg_ffc2` | 6 | 0.84 | 0.84/0.91 | 0.65/0.74 |
| 16 | `cfg_dd60` | 2 | 0.98 | 0.97/0.97 | 0.89/0.89 |
| 17 | `cfg_7177` | 2 | 0.94 | 0.95/0.95 | 0.76/0.76 |
| 18 | `cfg_61de` | 4 | 0.81 | 0.85/0.94 | 0.66/0.87 |
| 19 | `cfg_648d` | 2 | 0.89 | 0.93/0.93 | 0.83/0.83 |
| 20 | `cfg_a54f` | 2 | 0.93 | 0.95/0.95 | 0.87/0.87 |
| 21 | `cfg_69ea` | 1 | n/a | n/a/n/a | n/a/n/a |
| 22 | `cfg_7b7c` | 2 | 0.84 | 0.82/0.82 | 0.60/0.60 |
| 23 | `cfg_8677` | 2 | 0.95 | 0.95/0.95 | 0.82/0.82 |
| 24 | `cfg_b3f7` | 4 | 0.88 | 0.87/0.90 | 0.76/0.87 |
| 25 | `cfg_9bfb` | 1 | n/a | n/a/n/a | n/a/n/a |
| 26 | `cfg_9c78` | 1 | n/a | n/a/n/a | n/a/n/a |
| 27 | `cfg_c69c` | 2 | 0.89 | 0.93/0.93 | 0.79/0.79 |
| 28 | `cfg_c25f` | 1 | n/a | n/a/n/a | n/a/n/a |
| 29 | `cfg_f755` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 6.707e-04 over 1920 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 254.0, participation ratio 12.4, 95%-variance components 102 (rank bound T = 1259); raw grid 1920; raw + known prior 40554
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
