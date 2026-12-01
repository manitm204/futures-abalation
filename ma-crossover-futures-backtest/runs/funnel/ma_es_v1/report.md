# Screening funnel -- ma_es_v1 (development stages only)

- Code: `075819f750cc` (dirty working tree: True, diff sha256 `920bb881a8a2`)
- Config: `configs/funnel/ma_funnel_es_v1.yaml` sha256 `31e1f689d391d916`; seed 2026113001
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'NQ': '2026-10-16', 'ES': '2026-10-16'}
- Frozen manifest sha256: `feb0250044bcac9d` (313 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No MA crossover has been scored on ES futures. ES 2023-2024 gated many other families (mean reversion, noise band, squeeze, NR-N, Donchian and more), and the researcher has read those results; the SPY/QQQ MA crossover funnels also covered 2023-2024 on the ETFs. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No MA crossover metrics have been computed on ES futures 2025+. Other families were scored there (Donchian NQ 15m picks included), so the researcher has seen how that period treated intraday trend following.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 5184 | 5184 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 5184 | 5184 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 5184 | 5121 | 63 | 0 |  | 5032 | 98.78 | 98.78 |  |
| 3 performance & risk | hard_gate | 5121 | 761 | 4360 | 0 |  | 0 | 14.68 | 14.86 |  |
| 4 parameter stability | hard_gate | 761 | 759 | 2 | 0 |  | 0 | 14.64 | 99.74 |  |
| 5 time stability | hard_gate | 759 | 757 | 2 | 0 |  | 757 | 14.60 | 99.74 |  |
| 6 deduplication | dedup | 757 | 313 |  |  | 444 |  | 6.04 | 41.35 | best 2 per cluster |
| 7 execution stress | hard_gate | 313 | 313 | 0 | 0 |  | 7 | 6.04 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 313 |  |  |  |  |  |  |  | diagnostic only: unverified: 313 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 63 |
| s3:hard_reject:max_drawdown | 508 |
| s3:hard_reject:net_return | 1179 |
| s3:hard_reject:sharpe | 4360 |
| s4:hard_reject:local_median_sharpe | 2 |
| s5:hard_reject:profitable_years | 2 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | cross/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | NQ dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_8b70` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 153/0/336 | 489 | 73.2% | 11.6% | 1.22 | -7.5% | 215 | 1.58 | 38.5% | 228.1 | 7/7 | 1.00 | 0.95 | 0.27 | 5 | 38.3% | 0.36 | 0.53 | 68.4% | 60.1% | 77.0% | 65.9%/52.2% | 7.8 (interpolated) | pass | 0.517 (unverified) | 1.10 |
| 2 | `cfg_9d82` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 104/0/302 | 406 | 55.4% | 9.2% | 1.05 | -6.8% | 237 | 1.53 | 34.5% | 190.9 | 6/6 | 1.00 | 1.06 | -0.00 | 5 | 26.1% | 0.51 | 0.66 | 50.9% | 44.9% | 56.5% | 50.2%/38.3% | 7.5 (interpolated) | pass | 0.365 (unverified) | 1.19 |
| 3 | `cfg_a813` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=30 | 397/0/0 | 397 | 81.4% | 12.7% | 1.18 | -6.9% | 119 | 1.54 | 50.1% | 186.0 | 6/6 | 1.00 | 1.00 | 0.18 | 5 | 39.2% | 0.44 | 0.49 | 76.7% | 72.4% | 81.6% | 72.5%/56.1% | 10.2 (interpolated) | pass | 0.483 (unverified) | 1.29 |
| 4 | `cfg_8c64` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=off | 152/0/196 | 348 | 71.7% | 11.4% | 1.08 | -8.3% | 119 | 1.52 | 49.1% | 161.7 | 6/6 | 1.00 | 0.90 | 0.18 | 5 | 45.4% | 0.30 | 0.46 | 65.9% | 59.6% | 61.8% | 63.2%/48.4% | 10.2 (interpolated) | pass | 0.394 (unverified) | 0.67 |
| 5 | `cfg_c797` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 186/0/185 | 371 | 88.1% | 13.5% | 1.28 | -6.9% | 119 | 1.61 | 49.5% | 171.7 | 8/8 | 1.00 | 1.06 | 0.22 | 5 | 57.1% | 0.33 | 0.44 | 80.1% | 73.9% | 79.5% | 77.8%/59.1% | 10.8 (interpolated) | pass | 0.568 (unverified) | 1.07 |
| 6 | `cfg_3f4d` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=34, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 296/0/85 | 381 | 84.7% | 13.1% | 1.22 | -7.6% | 200 | 1.50 | 49.5% | 177.1 | 7/7 | 1.00 | 0.99 | 0.23 | 5 | 37.6% | 0.46 | 0.49 | 73.2% | 70.6% | 66.9% | 73.5%/58.1% | 10.4 (interpolated) | pass | 0.518 (unverified) | 0.98 |
| 7 | `cfg_5e50` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=30 | 441/0/0 | 441 | 77.6% | 12.2% | 1.15 | -6.5% | 134 | 1.52 | 49.2% | 206.7 | 5/5 | 1.00 | 0.90 | 0.25 | 5 | 41.0% | 0.39 | 0.50 | 70.4% | 62.2% | 73.9% | 67.5%/49.0% | 8.7 (interpolated) | pass | 0.451 (unverified) | 1.22 |
| 8 | `cfg_89d5` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 184/0/383 | 567 | 62.7% | 10.2% | 0.95 | -17.2% | 151 | 1.41 | 43.7% | 263.2 | 6/6 | 1.00 | 0.96 | -0.01 | 5 | 43.0% | 0.28 | 0.59 | 56.0% | 46.7% | 60.4% | 55.9%/39.9% | 6.3 (interpolated) | pass | 0.291 (unverified) | 1.37 |
| 9 | `cfg_e5b0` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 110/0/261 | 371 | 57.4% | 9.5% | 1.08 | -6.1% | 257 | 1.60 | 34.3% | 171.9 | 7/7 | 1.00 | 0.97 | 0.11 | 5 | 31.4% | 0.39 | 0.54 | 51.3% | 47.3% | 43.7% | 52.6%/42.9% | 8.2 (interpolated) | pass | 0.390 (unverified) | 1.06 |
| 10 | `cfg_cd7e` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 309/0/180 | 489 | 78.3% | 12.3% | 1.13 | -10.5% | 117 | 1.44 | 52.2% | 227.5 | 8/8 | 1.00 | 1.11 | 0.02 | 5 | 50.3% | 0.33 | 0.51 | 71.9% | 66.1% | 73.2% | 67.3%/52.6% | 8.1 (interpolated) | pass | 0.436 (unverified) | 0.95 |
| 11 | `cfg_3298` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 211/0/195 | 406 | 83.6% | 12.9% | 1.22 | -7.3% | 117 | 1.54 | 49.8% | 190.4 | 7/7 | 1.00 | 0.98 | 0.24 | 5 | 49.3% | 0.38 | 0.49 | 74.4% | 67.9% | 63.5% | 68.8%/56.9% | 10.0 (interpolated) | pass | 0.517 (unverified) | 1.08 |
| 12 | `cfg_9f2f` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=377, direction=long, hold=overnight, stop=none, adx_filter=20 | 345/0/0 | 345 | 75.0% | 11.8% | 1.06 | -6.6% | 169 | 1.57 | 60.1% | 160.3 | 6/6 | 1.00 | 1.03 | 0.03 | 4 | 34.2% | 0.47 | 0.59 | 71.2% | 65.8% | 74.7% | 70.3%/53.2% | 10.4 (interpolated) | pass | 0.376 (unverified) | 1.08 |
| 13 | `cfg_c96e` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 255/0/179 | 434 | 81.2% | 12.6% | 1.15 | -10.4% | 117 | 1.50 | 51.9% | 201.9 | 8/8 | 1.00 | 0.99 | 0.16 | 5 | 45.7% | 0.35 | 0.53 | 70.4% | 64.8% | 74.9% | 69.6%/53.0% | 8.8 (interpolated) | pass | 0.451 (unverified) | 0.89 |
| 14 | `cfg_4278` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 421/0/165 | 586 | 80.3% | 12.5% | 1.13 | -10.3% | 118 | 1.41 | 53.0% | 273.8 | 8/8 | 1.00 | 1.01 | 0.13 | 5 | 51.4% | 0.34 | 0.48 | 71.3% | 62.6% | 72.0% | 70.6%/57.7% | 7.0 (interpolated) | pass | 0.441 (unverified) | 0.97 |
| 15 | `cfg_c645` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=long, hold=overnight, stop=none, adx_filter=20 | 287/0/0 | 287 | 72.8% | 11.6% | 1.04 | -6.8% | 95 | 1.58 | 60.2% | 133.9 | 6/6 | 1.00 | 1.02 | 0.02 | 4 | 32.6% | 0.48 | 0.59 | 70.0% | 66.4% | 71.6% | 64.6%/49.0% | 12.6 (interpolated) | pass | 0.362 (unverified) | 1.06 |
| 16 | `cfg_2c13` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=long, hold=overnight, stop=3.0, adx_filter=off | 205/0/114 | 319 | 77.8% | 12.2% | 1.11 | -7.3% | 117 | 1.67 | 56.5% | 148.9 | 6/6 | 1.00 | 1.07 | 0.04 | 5 | 26.7% | 0.56 | 0.58 | 74.6% | 71.7% | 78.7% | 71.5%/57.4% | 11.6 (interpolated) | pass | 0.417 (unverified) | 0.73 |
| 17 | `cfg_74cf` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 138/0/296 | 434 | 58.0% | 9.6% | 1.08 | -6.2% | 274 | 1.51 | 37.8% | 201.3 | 7/7 | 1.00 | 0.82 | 0.26 | 5 | 19.3% | 0.59 | 0.68 | 53.0% | 49.2% | 63.1% | 50.2%/35.2% | 7.4 (interpolated) | pass | 0.391 (unverified) | 1.18 |
| 18 | `cfg_a762` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=20 | 84/305/483 | 872 | 41.2% | 7.2% | 1.17 | -8.5% | 560 | 1.32 | 23.4% | 405.6 | 7/7 | 1.00 | 0.77 | 0.40 | 4 | 18.5% | 0.55 | 0.35 | 30.7% | 22.1% | 28.0% | 34.8%/26.3% | 3.4 (interpolated) | pass | 0.470 (unverified) | 0.86 |
| 19 | `cfg_b973` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=off | 320/0/0 | 320 | 54.2% | 9.1% | 0.85 | -7.2% | 194 | 1.48 | 64.0% | 147.6 | 5/5 | 1.00 | 0.88 | -0.03 | 3 | 21.5% | 0.56 | 0.78 | 48.9% | 45.3% | 63.5% | 48.7%/32.9% | 9.2 (interpolated) | pass | 0.215 (unverified) | 0.85 |
| 20 | `cfg_c1d4` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=144, direction=long, hold=overnight, stop=3.0, adx_filter=off | 302/0/40 | 342 | 76.1% | 12.0% | 1.06 | -7.3% | 96 | 1.62 | 61.4% | 159.4 | 7/7 | 1.00 | 0.98 | 0.08 | 5 | 38.4% | 0.41 | 0.55 | 69.7% | 63.1% | 64.4% | 65.8%/52.2% | 10.4 (interpolated) | pass | 0.375 (unverified) | 1.05 |
| 21 | `cfg_ac8c` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 139/0/179 | 318 | 70.1% | 11.2% | 1.11 | -6.9% | 120 | 1.57 | 46.2% | 147.8 | 7/7 | 1.00 | 0.87 | 0.24 | 5 | 46.2% | 0.33 | 0.44 | 67.0% | 59.6% | 77.9% | 62.1%/50.2% | 11.0 (interpolated) | pass | 0.418 (unverified) | 1.11 |
| 22 | `cfg_147d` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 214/0/372 | 586 | 75.7% | 11.9% | 1.19 | -8.7% | 164 | 1.50 | 42.2% | 271.5 | 7/7 | 1.00 | 0.88 | 0.31 | 5 | 44.3% | 0.39 | 0.50 | 67.5% | 61.5% | 80.2% | 68.0%/50.6% | 6.8 (interpolated) | pass | 0.494 (unverified) | 1.07 |
| 23 | `cfg_8e10` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 146/0/163 | 309 | 82.8% | 12.8% | 1.24 | -5.9% | 96 | 1.70 | 51.8% | 146.4 | 6/6 | 1.00 | 0.99 | 0.25 | 5 | 42.8% | 0.39 | 0.49 | 79.4% | 76.6% | 79.4% | 74.7%/58.5% | 13.0 (interpolated) | pass | 0.535 (unverified) | 0.87 |
| 24 | `cfg_0517` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 128/0/182 | 310 | 57.8% | 9.6% | 1.07 | -7.0% | 257 | 1.54 | 36.4% | 144.5 | 7/7 | 1.00 | 0.83 | 0.24 | 5 | 31.4% | 0.39 | 0.49 | 54.0% | 51.6% | 39.7% | 52.3%/37.7% | 9.8 (interpolated) | pass | 0.382 (unverified) | 0.93 |
| 25 | `cfg_8ae7` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=20 | 575/0/0 | 575 | 75.4% | 11.9% | 1.03 | -10.8% | 168 | 1.40 | 58.7% | 269.4 | 7/7 | 1.00 | 1.01 | 0.03 | 5 | 45.2% | 0.38 | 0.53 | 66.0% | 55.8% | 72.9% | 66.9%/48.9% | 6.7 (interpolated) | pass | 0.352 (unverified) | 1.06 |
| 26 | `cfg_eb29` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=30 | 394/0/0 | 394 | 69.9% | 11.2% | 1.07 | -7.0% | 168 | 1.49 | 52.1% | 183.5 | 6/6 | 1.00 | 0.92 | 0.15 | 5 | 44.3% | 0.35 | 0.57 | 63.8% | 54.9% | 61.9% | 56.5%/44.5% | 8.7 (interpolated) | pass | 0.385 (unverified) | 1.27 |
| 27 | `cfg_9480` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 83/426/816 | 1325 | 69.2% | 11.1% | 1.29 | -10.4% | 285 | 1.30 | 34.1% | 618.5 | 5/5 | 1.00 | 0.70 | 0.58 | 4 | 25.5% | 0.63 | 0.26 | 48.0% | 34.8% | 45.2% | 62.9%/46.9% | 3.3 (interpolated) | pass | 0.579 (unverified) | 1.12 |
| 28 | `cfg_fd89` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=30 | 455/0/0 | 455 | 62.8% | 10.2% | 1.00 | -6.8% | 125 | 1.44 | 51.3% | 210.4 | 6/6 | 1.00 | 0.90 | 0.09 | 5 | 39.4% | 0.35 | 0.58 | 54.7% | 50.5% | 60.6% | 51.1%/41.5% | 7.3 (interpolated) | pass | 0.319 (unverified) | 1.27 |
| 29 | `cfg_8f3f` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=34, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 389/0/69 | 458 | 71.9% | 11.4% | 1.09 | -8.3% | 237 | 1.41 | 49.0% | 212.8 | 7/7 | 1.00 | 0.94 | 0.15 | 4 | 29.2% | 0.50 | 0.50 | 65.4% | 62.4% | 56.0% | 66.8%/51.1% | 8.2 (interpolated) | pass | 0.402 (unverified) | 0.95 |
| 30 | `cfg_38da` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=off | 199/0/199 | 398 | 72.1% | 11.5% | 1.03 | -15.5% | 102 | 1.47 | 51.7% | 185.5 | 6/6 | 1.00 | 0.95 | 0.08 | 5 | 43.9% | 0.36 | 0.49 | 62.6% | 57.9% | 48.8% | 61.2%/46.3% | 8.8 (interpolated) | pass | 0.352 (unverified) | 0.98 |
| 31 | `cfg_d60d` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=off | 268/0/215 | 483 | 68.1% | 11.0% | 0.98 | -18.4% | 177 | 1.42 | 53.2% | 222.8 | 6/6 | 1.00 | 0.93 | 0.05 | 5 | 39.8% | 0.37 | 0.52 | 60.2% | 52.5% | 78.9% | 58.6%/42.1% | 7.2 (interpolated) | pass | 0.313 (unverified) | 1.31 |
| 32 | `cfg_5505` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=off | 228/0/34 | 262 | 65.0% | 10.5% | 0.98 | -7.2% | 128 | 1.64 | 63.1% | 122.7 | 7/7 | 1.00 | 0.91 | 0.07 | 4 | 29.1% | 0.49 | 0.64 | 61.2% | 55.3% | 68.0% | 56.8%/41.1% | 12.7 (interpolated) | pass | 0.312 (unverified) | 0.74 |
| 33 | `cfg_d3d6` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 282/0/717 | 999 | 87.0% | 13.4% | 0.96 | -12.6% | 277 | 1.33 | 62.7% | 461.4 | 7/7 | 1.00 | 0.87 | 0.10 | 4 | 42.7% | 0.51 | 0.52 | 74.2% | 60.5% | 74.1% | 83.1%/57.7% | 5.0 (interpolated) | pass | 0.289 (unverified) | 1.18 |
| 34 | `cfg_ebdd` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=20 | 111/331/569 | 1011 | 42.9% | 7.4% | 1.11 | -11.7% | 642 | 1.27 | 25.9% | 468.8 | 6/6 | 1.00 | 0.86 | 0.26 | 3 | 16.5% | 0.62 | 0.33 | 30.7% | 21.9% | 25.6% | 37.5%/28.6% | 3.0 (interpolated) | pass | 0.418 (unverified) | 0.74 |
| 35 | `cfg_0a81` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 116/0/116 | 232 | 59.3% | 9.8% | 0.99 | -8.2% | 297 | 1.70 | 48.5% | 109.2 | 7/7 | 1.00 | 0.89 | 0.10 | 4 | 19.0% | 0.60 | 0.66 | 57.2% | 53.8% | 57.6% | 55.0%/43.2% | 13.3 (interpolated) | pass | 0.313 (unverified) | 0.65 |
| 36 | `cfg_fa90` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=off | 352/0/783 | 1135 | 87.3% | 13.4% | 0.90 | -22.7% | 469 | 1.29 | 70.6% | 523.1 | 6/6 | 1.00 | 0.86 | 0.04 | 4 | 31.6% | 0.64 | 0.54 | 76.6% | 49.4% | 79.9% | 75.6%/49.3% | 4.2 (interpolated) | pass | 0.253 (unverified) | 1.31 |
| 37 | `cfg_6b89` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=20 | 404/0/0 | 404 | 64.8% | 10.5% | 0.94 | -7.1% | 168 | 1.39 | 58.3% | 190.0 | 7/7 | 1.00 | 0.92 | 0.02 | 5 | 32.9% | 0.42 | 0.59 | 58.8% | 52.1% | 57.0% | 55.3%/43.4% | 8.0 (interpolated) | pass | 0.275 (unverified) | 1.15 |
| 38 | `cfg_f96b` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 93/0/147 | 240 | 55.1% | 9.2% | 0.97 | -12.2% | 229 | 1.54 | 45.3% | 114.9 | 6/6 | 1.00 | 0.95 | 0.01 | 4 | 25.6% | 0.53 | 0.66 | 50.5% | 48.4% | 47.9% | 46.8%/35.2% | 12.1 (interpolated) | pass | 0.297 (unverified) | 1.26 |
| 39 | `cfg_cadc` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 214/0/173 | 387 | 68.7% | 11.0% | 1.05 | -6.8% | 96 | 1.51 | 51.8% | 181.5 | 6/6 | 1.00 | 0.97 | 0.08 | 5 | 34.6% | 0.48 | 0.58 | 60.7% | 54.5% | 66.3% | 55.6%/45.0% | 8.9 (interpolated) | pass | 0.369 (unverified) | 1.05 |
| 40 | `cfg_35e6` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 131/0/321 | 452 | 70.4% | 11.3% | 1.13 | -11.6% | 105 | 1.56 | 39.5% | 209.5 | 5/5 | 1.00 | 0.95 | 0.18 | 5 | 41.7% | 0.37 | 0.53 | 65.5% | 59.9% | 57.3% | 62.0%/47.9% | 8.0 (interpolated) | pass | 0.436 (unverified) | 1.31 |
| 41 | `cfg_8d19` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=30 | 36/240/397 | 673 | 40.8% | 7.1% | 1.21 | -7.0% | 606 | 1.39 | 19.1% | 312.1 | 5/5 | 1.00 | 0.90 | 0.32 | 3 | 14.2% | 0.65 | 0.34 | 32.6% | 26.3% | 25.5% | 36.9%/27.6% | 4.1 (interpolated) | pass | 0.512 (unverified) | 1.18 |
| 42 | `cfg_6c56` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=20 | 712/0/0 | 712 | 65.5% | 10.6% | 0.94 | -12.7% | 168 | 1.35 | 58.5% | 329.9 | 7/7 | 1.00 | 0.96 | -0.02 | 5 | 37.6% | 0.39 | 0.57 | 57.3% | 48.2% | 83.4% | 60.2%/45.3% | 5.2 (interpolated) | pass | 0.276 (unverified) | 1.07 |
| 43 | `cfg_2bcf` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=20 | 480/0/0 | 480 | 63.7% | 10.4% | 0.92 | -10.1% | 182 | 1.35 | 58.9% | 224.2 | 7/7 | 1.00 | 0.97 | -0.05 | 4 | 37.1% | 0.42 | 0.61 | 59.5% | 47.9% | 67.0% | 55.1%/41.9% | 7.1 (interpolated) | pass | 0.264 (unverified) | 1.15 |
| 44 | `cfg_01f3` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 276/0/79 | 355 | 56.7% | 9.4% | 0.93 | -7.2% | 243 | 1.39 | 51.7% | 164.3 | 8/8 | 1.00 | 0.86 | 0.07 | 5 | 33.6% | 0.40 | 0.62 | 52.5% | 48.4% | 54.0% | 53.7%/38.5% | 8.7 (interpolated) | pass | 0.269 (unverified) | 1.12 |
| 45 | `cfg_24e0` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=144, direction=long, hold=overnight, stop=none, adx_filter=20 | 232/0/0 | 232 | 63.2% | 10.3% | 0.97 | -7.6% | 92 | 1.58 | 59.2% | 108.9 | 7/7 | 1.00 | 0.95 | 0.01 | 4 | 27.9% | 0.50 | 0.63 | 60.5% | 56.9% | 56.3% | 54.9%/41.7% | 13.6 (interpolated) | pass | 0.298 (unverified) | 0.92 |
| 46 | `cfg_1995` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=89, direction=long, hold=overnight, stop=3.0, adx_filter=off | 331/0/56 | 387 | 71.6% | 11.4% | 1.00 | -7.5% | 134 | 1.45 | 59.7% | 181.6 | 7/7 | 1.00 | 0.96 | 0.04 | 4 | 34.5% | 0.45 | 0.58 | 66.5% | 60.5% | 70.3% | 61.7%/46.1% | 9.4 (interpolated) | pass | 0.325 (unverified) | 1.12 |
| 47 | `cfg_6ab8` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 169/0/186 | 355 | 47.3% | 8.1% | 0.89 | -11.2% | 306 | 1.43 | 42.1% | 162.0 | 7/7 | 1.00 | 0.90 | -0.01 | 4 | 24.4% | 0.44 | 0.66 | 43.3% | 39.3% | 41.9% | 42.2%/32.1% | 7.5 (interpolated) | pass | 0.237 (unverified) | 1.35 |
| 48 | `cfg_b445` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=377, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 141/0/24 | 165 | 65.7% | 10.6% | 1.03 | -7.2% | 222 | 1.85 | 62.8% | 78.6 | 7/7 | 1.00 | 0.95 | 0.08 | 4 | 29.2% | 0.50 | 0.71 | 59.9% | 57.7% | 55.6% | 55.0%/38.1% | 18.7 (interpolated) | pass | 0.352 (unverified) | 0.79 |
| 49 | `cfg_c75d` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=144, direction=long, hold=overnight, stop=none, adx_filter=30 | 588/0/0 | 588 | 61.8% | 10.1% | 1.04 | -6.6% | 184 | 1.40 | 45.0% | 272.7 | 5/5 | 1.00 | 0.94 | 0.10 | 5 | 39.8% | 0.33 | 0.55 | 57.2% | 47.0% | 61.8% | 56.5%/43.3% | 6.1 (interpolated) | pass | 0.359 (unverified) | 1.27 |
| 50 | `cfg_3b42` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=144, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 184/0/48 | 232 | 63.2% | 10.3% | 0.98 | -7.2% | 87 | 1.62 | 56.3% | 108.3 | 8/8 | 1.00 | 0.95 | 0.02 | 5 | 26.6% | 0.51 | 0.63 | 60.1% | 57.5% | 55.8% | 54.0%/43.1% | 13.6 (interpolated) | pass | 0.305 (unverified) | 0.79 |
| 51 | `cfg_30df` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=377, direction=both, hold=overnight, stop=none, adx_filter=20 | 696/0/0 | 696 | 112.5% | 16.3% | 0.96 | -12.8% | 188 | 1.36 | 97.5% | 319.9 | 6/6 | 1.00 | 0.93 | 0.03 | 5 | 51.5% | 0.41 | 0.66 | 102.1% | 88.9% | 108.6% | 100.0%/73.9% | 7.3 (interpolated) | pass | 0.294 (unverified) | 0.97 |
| 52 | `cfg_e12f` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=377, direction=long, hold=overnight, stop=none, adx_filter=20 | 198/0/0 | 198 | 57.1% | 9.5% | 0.95 | -6.8% | 194 | 1.72 | 63.4% | 91.5 | 5/5 | 1.00 | 0.84 | 0.11 | 3 | 24.8% | 0.52 | 0.76 | 54.2% | 52.1% | 48.2% | 51.4%/33.7% | 14.5 (interpolated) | pass | 0.290 (unverified) | 0.91 |
| 53 | `cfg_bbdb` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=off | 59/0/201 | 260 | 37.1% | 6.5% | 0.79 | -6.0% | 238 | 1.59 | 34.4% | 120.2 | 4/4 | 1.00 | 0.83 | -0.04 | 4 | 17.2% | 0.49 | 0.95 | 32.4% | 29.8% | 34.5% | 31.5%/23.0% | 7.8 (interpolated) | pass | 0.178 (unverified) | 0.81 |
| 54 | `cfg_ab57` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=both, hold=overnight, stop=none, adx_filter=20 | 578/0/0 | 578 | 113.3% | 16.4% | 0.95 | -13.0% | 189 | 1.37 | 97.7% | 267.5 | 6/6 | 1.00 | 0.96 | -0.01 | 5 | 46.6% | 0.47 | 0.69 | 101.7% | 89.4% | 111.9% | 96.8%/71.2% | 8.8 (interpolated) | pass | 0.286 (unverified) | 0.95 |
| 55 | `cfg_b8af` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=377, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 79/0/29 | 108 | 51.3% | 8.6% | 0.98 | -7.7% | 163 | 1.97 | 51.6% | 50.9 | 6/6 | 1.00 | 0.89 | 0.09 | 4 | 22.2% | 0.54 | 0.80 | 50.4% | 48.8% | 51.7% | 46.6%/34.8% | n/a (profitable_beyond_25.0x) | pass | 0.310 (unverified) | 0.73 |
| 56 | `cfg_1adb` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=144, direction=long, hold=overnight, stop=none, adx_filter=20 | 278/0/0 | 278 | 65.9% | 10.7% | 0.99 | -7.5% | 107 | 1.61 | 59.0% | 128.9 | 7/7 | 1.00 | 0.97 | 0.02 | 5 | 33.3% | 0.42 | 0.60 | 62.1% | 55.3% | 56.0% | 59.7%/45.3% | 11.9 (interpolated) | pass | 0.314 (unverified) | 1.05 |
| 57 | `cfg_68df` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=off | 518/0/449 | 967 | 80.0% | 12.5% | 0.81 | -21.8% | 287 | 1.25 | 87.9% | 444.5 | 6/6 | 1.00 | 0.87 | -0.05 | 4 | 31.4% | 0.61 | 0.53 | 68.9% | 49.6% | 118.9% | 74.0%/54.5% | 4.5 (interpolated) | pass | 0.193 (unverified) | 1.11 |
| 58 | `cfg_e136` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=off | 149/0/192 | 341 | 59.5% | 9.8% | 0.95 | -8.5% | 152 | 1.47 | 46.9% | 157.7 | 6/6 | 1.00 | 0.82 | 0.13 | 5 | 36.4% | 0.33 | 0.47 | 55.4% | 49.8% | 70.1% | 54.4%/41.1% | 9.3 (interpolated) | pass | 0.289 (unverified) | 1.10 |
| 59 | `cfg_3189` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=377, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 94/0/31 | 125 | 48.0% | 8.2% | 0.93 | -8.1% | 160 | 1.86 | 51.8% | 58.9 | 5/5 | 1.00 | 0.96 | -0.03 | 3 | 20.6% | 0.54 | 0.86 | 46.8% | 45.6% | 48.0% | 46.1%/33.2% | 20.8 (interpolated) | pass | 0.275 (unverified) | 0.65 |
| 60 | `cfg_5d6d` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 102/0/257 | 359 | 40.1% | 7.0% | 0.86 | -7.4% | 543 | 1.49 | 29.6% | 165.8 | 6/6 | 1.00 | 0.82 | 0.04 | 4 | 20.8% | 0.40 | 0.76 | 34.5% | 29.7% | 31.1% | 35.8%/22.5% | 6.6 (interpolated) | pass | 0.210 (unverified) | 1.24 |
| 61 | `cfg_fb8e` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 96/0/131 | 227 | 59.4% | 9.8% | 0.96 | -8.1% | 194 | 1.63 | 49.8% | 106.9 | 6/6 | 1.00 | 0.89 | 0.07 | 3 | 19.6% | 0.64 | 0.68 | 54.0% | 50.9% | 51.2% | 50.4%/37.8% | 12.8 (interpolated) | pass | 0.293 (unverified) | 0.49 |
| 62 | `cfg_ce1a` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 77/0/119 | 196 | 50.1% | 8.5% | 0.90 | -9.1% | 232 | 1.65 | 44.1% | 91.9 | 7/7 | 1.00 | 0.94 | -0.04 | 4 | 14.0% | 0.68 | 0.77 | 45.4% | 43.0% | 50.4% | 45.3%/33.8% | 13.3 (interpolated) | pass | 0.244 (unverified) | 0.58 |
| 63 | `cfg_ae7e` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 83/0/206 | 289 | 44.8% | 7.7% | 0.97 | -5.8% | 216 | 1.68 | 27.4% | 133.7 | 6/6 | 1.00 | 0.82 | 0.15 | 4 | 24.6% | 0.37 | 0.65 | 40.8% | 37.3% | 38.3% | 39.9%/31.3% | 8.7 (interpolated) | pass | 0.298 (unverified) | 1.15 |
| 64 | `cfg_8af5` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=377, direction=both, hold=overnight, stop=none, adx_filter=off | 1004/0/0 | 1004 | 111.8% | 16.2% | 0.95 | -12.4% | 223 | 1.33 | 99.5% | 461.6 | 5/5 | 1.00 | 0.88 | 0.07 | 5 | 46.6% | 0.44 | 0.69 | 94.5% | 76.2% | 115.2% | 98.9%/72.2% | 5.4 (interpolated) | pass | 0.286 (unverified) | 0.76 |
| 65 | `cfg_acaf` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 315/0/105 | 420 | 61.2% | 10.0% | 0.94 | -7.4% | 229 | 1.51 | 56.5% | 195.9 | 5/5 | 1.00 | 0.91 | 0.02 | 5 | 23.3% | 0.52 | 0.65 | 53.7% | 49.6% | 65.4% | 54.8%/43.5% | 7.6 (interpolated) | pass | 0.274 (unverified) | 1.04 |
| 66 | `cfg_2116` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 149/0/129 | 278 | 54.8% | 9.1% | 0.89 | -7.2% | 170 | 1.54 | 52.2% | 129.1 | 6/6 | 1.00 | 0.97 | -0.09 | 3 | 16.0% | 0.64 | 0.72 | 50.4% | 48.8% | 62.4% | 51.2%/41.3% | 10.7 (interpolated) | pass | 0.238 (unverified) | 0.62 |
| 67 | `cfg_d3a0` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=off | 32/233/417 | 682 | 30.1% | 5.4% | 0.96 | -6.1% | 527 | 1.30 | 18.3% | 313.3 | 5/5 | 1.00 | 0.81 | 0.15 | 4 | 13.7% | 0.54 | 0.46 | 24.4% | 16.1% | 20.2% | 26.7%/17.9% | 3.4 (interpolated) | pass | 0.278 (unverified) | 1.57 |
| 68 | `cfg_7943` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=20 | 67/280/502 | 849 | 36.8% | 6.5% | 1.05 | -10.3% | 647 | 1.28 | 21.8% | 393.0 | 6/6 | 1.00 | 0.97 | 0.08 | 3 | 15.0% | 0.59 | 0.37 | 28.9% | 20.7% | 21.8% | 34.4%/27.2% | 3.3 (interpolated) | pass | 0.356 (unverified) | 0.78 |
| 69 | `cfg_69c6` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=both, hold=overnight, stop=3.0, adx_filter=20 | 323/0/256 | 579 | 113.0% | 16.3% | 0.99 | -10.4% | 186 | 1.44 | 87.1% | 267.5 | 7/7 | 1.00 | 0.89 | 0.09 | 5 | 64.4% | 0.43 | 0.64 | 99.1% | 90.8% | 88.8% | 96.3%/72.5% | 8.5 (interpolated) | pass | 0.310 (unverified) | 0.76 |
| 70 | `cfg_0186` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=34, direction=long, hold=overnight, stop=3.0, adx_filter=off | 566/0/67 | 633 | 85.2% | 13.1% | 1.01 | -16.7% | 189 | 1.35 | 59.3% | 295.4 | 6/6 | 1.00 | 0.95 | 0.07 | 5 | 40.3% | 0.44 | 0.47 | 77.9% | 67.5% | 66.1% | 77.7%/61.9% | 6.8 (interpolated) | pass | 0.344 (unverified) | 0.83 |
| 71 | `cfg_8a3f` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 115/0/292 | 407 | 50.4% | 8.5% | 0.96 | -9.9% | 202 | 1.46 | 36.6% | 188.7 | 6/6 | 1.00 | 0.97 | -0.01 | 5 | 31.6% | 0.32 | 0.61 | 45.9% | 41.6% | 39.6% | 46.1%/34.7% | 7.0 (interpolated) | pass | 0.294 (unverified) | 1.07 |
| 72 | `cfg_4259` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=20 | 147/314/531 | 992 | 36.0% | 6.3% | 0.99 | -7.2% | 479 | 1.25 | 25.0% | 461.1 | 7/7 | 1.00 | 0.80 | 0.18 | 3 | 14.0% | 0.61 | 0.45 | 25.7% | 14.7% | 7.6% | 33.6%/23.8% | 2.9 (interpolated) | pass | 0.302 (unverified) | 1.09 |
| 73 | `cfg_eead` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=off | 284/0/413 | 697 | 91.8% | 13.9% | 0.87 | -9.9% | 229 | 1.32 | 79.9% | 325.8 | 6/6 | 1.00 | 0.79 | 0.08 | 5 | 53.1% | 0.42 | 0.63 | 80.1% | 65.2% | 86.8% | 77.3%/54.3% | 6.3 (interpolated) | pass | 0.225 (unverified) | 0.70 |
| 74 | `cfg_85ab` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 192/0/549 | 741 | 58.9% | 9.7% | 0.87 | -12.2% | 514 | 1.34 | 49.7% | 339.1 | 6/6 | 1.00 | 0.74 | 0.12 | 3 | 13.2% | 0.78 | 0.67 | 50.8% | 42.4% | 56.3% | 52.7%/36.2% | 4.8 (interpolated) | pass | 0.221 (unverified) | 1.34 |
| 75 | `cfg_a4a0` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 217/0/258 | 475 | 104.6% | 15.4% | 0.95 | -14.7% | 304 | 1.53 | 76.6% | 220.7 | 7/7 | 1.00 | 0.81 | 0.14 | 4 | 36.8% | 0.49 | 0.66 | 92.4% | 89.7% | 97.4% | 92.1%/64.6% | 9.9 (interpolated) | pass | 0.283 (unverified) | 0.92 |
| 76 | `cfg_8327` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=34, direction=both, hold=overnight, stop=3.0, adx_filter=off | 863/0/167 | 1030 | 115.9% | 16.7% | 0.96 | -22.4% | 293 | 1.23 | 100.8% | 485.5 | 6/6 | 1.00 | 0.82 | 0.14 | 4 | 72.0% | 0.38 | 0.50 | 96.8% | 79.6% | 75.4% | 106.5%/72.5% | 5.4 (interpolated) | pass | 0.305 (unverified) | 0.98 |
| 77 | `cfg_8b16` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 400/0/798 | 1198 | 110.0% | 16.0% | 1.05 | -15.8% | 277 | 1.31 | 68.5% | 561.8 | 7/7 | 1.00 | 0.74 | 0.31 | 4 | 74.8% | 0.32 | 0.48 | 88.4% | 70.6% | 101.7% | 93.7%/68.9% | 4.6 (interpolated) | pass | 0.360 (unverified) | 0.99 |
| 78 | `cfg_a05f` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=377, direction=both, hold=overnight, stop=3.0, adx_filter=off | 570/0/213 | 783 | 105.5% | 15.5% | 0.95 | -11.9% | 287 | 1.38 | 93.6% | 357.6 | 6/6 | 1.00 | 0.89 | 0.06 | 4 | 59.7% | 0.43 | 0.66 | 95.9% | 87.1% | 112.8% | 95.0%/67.2% | 6.4 (interpolated) | pass | 0.284 (unverified) | 0.90 |
| 79 | `cfg_5017` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=off | 371/0/426 | 797 | 91.8% | 13.9% | 0.88 | -19.0% | 164 | 1.29 | 84.8% | 372.7 | 6/6 | 1.00 | 0.84 | 0.04 | 5 | 47.2% | 0.49 | 0.55 | 84.5% | 70.4% | 99.6% | 86.4%/57.2% | 5.9 (interpolated) | pass | 0.237 (unverified) | 0.94 |
| 80 | `cfg_c00b` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 338/0/383 | 721 | 50.3% | 8.5% | 0.88 | -9.3% | 164 | 1.32 | 43.5% | 335.6 | 7/7 | 1.00 | 0.86 | 0.02 | 5 | 28.1% | 0.42 | 0.69 | 39.4% | 31.1% | 54.3% | 46.4%/32.1% | 4.2 (interpolated) | pass | 0.234 (unverified) | 0.93 |
| 81 | `cfg_8367` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 308/0/257 | 565 | 106.9% | 15.7% | 0.98 | -13.2% | 277 | 1.51 | 79.1% | 260.2 | 7/7 | 1.00 | 0.80 | 0.17 | 4 | 57.2% | 0.46 | 0.62 | 101.3% | 92.7% | 124.8% | 97.4%/75.8% | 8.8 (interpolated) | pass | 0.306 (unverified) | 1.09 |
| 82 | `cfg_3737` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=20 | 76/388/742 | 1206 | 50.8% | 8.6% | 1.07 | -7.5% | 296 | 1.24 | 31.3% | 562.2 | 6/6 | 1.00 | 0.83 | 0.25 | 4 | 21.6% | 0.58 | 0.33 | 35.2% | 23.7% | 33.9% | 45.0%/32.7% | 2.9 (interpolated) | pass | 0.381 (unverified) | 1.03 |
| 83 | `cfg_5799` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=34, direction=both, hold=overnight, stop=3.0, adx_filter=off | 1126/0/140 | 1266 | 131.1% | 18.3% | 1.06 | -21.2% | 295 | 1.23 | 102.3% | 594.8 | 6/6 | 1.00 | 0.91 | 0.15 | 4 | 60.2% | 0.40 | 0.47 | 99.8% | 78.1% | 105.6% | 113.7%/79.2% | 5.0 (interpolated) | pass | 0.373 (unverified) | 0.83 |
| 84 | `cfg_6892` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 103/0/168 | 271 | 52.3% | 8.8% | 0.94 | -7.2% | 257 | 1.52 | 40.4% | 126.8 | 7/7 | 1.00 | 0.80 | 0.14 | 5 | 29.7% | 0.41 | 0.56 | 49.6% | 44.3% | 39.2% | 45.2%/33.0% | 10.0 (interpolated) | pass | 0.279 (unverified) | 0.73 |
| 85 | `cfg_5556` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 86/0/233 | 319 | 46.3% | 7.9% | 0.98 | -6.8% | 283 | 1.61 | 29.0% | 147.6 | 5/5 | 1.00 | 0.85 | 0.14 | 4 | 25.5% | 0.41 | 0.71 | 43.4% | 39.3% | 42.8% | 41.9%/30.0% | 8.4 (interpolated) | pass | 0.303 (unverified) | 1.56 |
| 86 | `cfg_f6fd` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 82/0/128 | 210 | 40.0% | 7.0% | 0.80 | -10.9% | 235 | 1.50 | 40.0% | 99.2 | 7/7 | 1.00 | 0.92 | -0.12 | 4 | 16.1% | 0.59 | 0.79 | 37.8% | 36.2% | 25.9% | 37.0%/26.1% | 10.9 (interpolated) | pass | 0.181 (unverified) | 1.20 |
| 87 | `cfg_7c04` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 67/0/198 | 265 | 50.7% | 8.6% | 1.01 | -5.2% | 179 | 1.72 | 33.9% | 124.8 | 6/6 | 1.00 | 0.87 | 0.14 | 5 | 22.2% | 0.51 | 0.73 | 48.6% | 44.9% | 25.6% | 47.8%/32.5% | 10.4 (interpolated) | pass | 0.330 (unverified) | 0.56 |
| 88 | `cfg_b99e` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=both, hold=overnight, stop=3.0, adx_filter=20 | 635/0/364 | 999 | 101.5% | 15.1% | 0.94 | -15.4% | 253 | 1.24 | 88.2% | 465.6 | 8/8 | 1.00 | 0.89 | 0.05 | 4 | 61.4% | 0.40 | 0.56 | 80.4% | 66.8% | 82.7% | 87.6%/62.1% | 5.1 (interpolated) | pass | 0.276 (unverified) | 0.86 |
| 89 | `cfg_053a` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 154/0/166 | 320 | 58.3% | 9.6% | 1.04 | -9.1% | 216 | 1.51 | 41.3% | 149.1 | 7/7 | 1.00 | 0.88 | 0.16 | 5 | 33.9% | 0.40 | 0.61 | 54.1% | 51.4% | 58.0% | 54.3%/41.7% | 9.7 (interpolated) | pass | 0.356 (unverified) | 1.23 |
| 90 | `cfg_9ff2` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 66/0/128 | 194 | 45.2% | 7.8% | 0.87 | -7.3% | 233 | 1.55 | 40.4% | 91.3 | 5/5 | 1.00 | 0.79 | 0.09 | 3 | 18.8% | 0.56 | 0.81 | 43.0% | 41.4% | 35.4% | 40.4%/28.5% | 12.6 (interpolated) | pass | 0.231 (unverified) | 0.62 |
| 91 | `cfg_f2d8` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=34, direction=long, hold=overnight, stop=none, adx_filter=20 | 458/0/0 | 458 | 55.6% | 9.3% | 0.88 | -8.9% | 237 | 1.31 | 49.7% | 212.5 | 6/6 | 1.00 | 0.89 | -0.01 | 4 | 21.7% | 0.54 | 0.61 | 51.5% | 48.1% | 52.8% | 52.8%/40.0% | 7.3 (interpolated) | pass | 0.236 (unverified) | 0.89 |
| 92 | `cfg_4084` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 200/0/331 | 531 | 53.5% | 9.0% | 0.94 | -8.0% | 217 | 1.44 | 40.4% | 245.9 | 7/7 | 1.00 | 0.88 | 0.07 | 4 | 25.9% | 0.42 | 0.68 | 46.2% | 38.4% | 41.1% | 45.0%/35.3% | 5.7 (interpolated) | pass | 0.275 (unverified) | 0.99 |
| 93 | `cfg_b652` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 123/0/177 | 300 | 53.7% | 9.0% | 0.94 | -8.2% | 195 | 1.46 | 45.2% | 139.1 | 6/6 | 1.00 | 0.78 | 0.16 | 5 | 26.3% | 0.48 | 0.55 | 48.9% | 45.5% | 20.6% | 47.2%/33.8% | 9.5 (interpolated) | pass | 0.276 (unverified) | 1.13 |
| 94 | `cfg_f3c6` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 607/0/105 | 712 | 63.8% | 10.4% | 0.93 | -13.5% | 168 | 1.35 | 56.6% | 329.7 | 8/8 | 1.00 | 0.90 | 0.04 | 5 | 35.7% | 0.41 | 0.59 | 55.0% | 45.5% | 65.8% | 58.2%/43.3% | 5.1 (interpolated) | pass | 0.274 (unverified) | 0.95 |
| 95 | `cfg_c663` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 127/0/162 | 289 | 56.5% | 9.4% | 1.03 | -8.6% | 215 | 1.55 | 40.2% | 134.8 | 7/7 | 1.00 | 0.91 | 0.13 | 5 | 35.1% | 0.36 | 0.57 | 54.0% | 49.8% | 54.1% | 50.8%/40.3% | 10.4 (interpolated) | pass | 0.351 (unverified) | 1.37 |
| 96 | `cfg_63dc` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=off | 248/0/657 | 905 | 79.5% | 12.4% | 0.89 | -17.5% | 391 | 1.32 | 65.3% | 421.9 | 5/5 | 0.80 | 0.81 | 0.08 | 4 | 27.8% | 0.65 | 0.53 | 71.6% | 53.9% | 95.6% | 73.0%/52.5% | 4.9 (interpolated) | pass | 0.244 (unverified) | 1.33 |
| 97 | `cfg_2dfe` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=30 | 64/280/442 | 786 | 40.5% | 7.0% | 1.19 | -9.0% | 604 | 1.34 | 22.0% | 364.1 | 5/5 | 1.00 | 0.70 | 0.49 | 3 | 13.7% | 0.66 | 0.34 | 32.1% | 23.4% | 20.5% | 37.4%/28.4% | 3.6 (interpolated) | pass | 0.488 (unverified) | 0.93 |
| 98 | `cfg_9156` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=20 | 32/214/371 | 617 | 29.2% | 5.3% | 1.02 | -6.4% | 531 | 1.33 | 16.9% | 282.8 | 6/6 | 1.00 | 0.85 | 0.17 | 4 | 13.0% | 0.55 | 0.48 | 23.0% | 16.1% | 22.8% | 26.3%/19.4% | 3.5 (interpolated) | pass | 0.326 (unverified) | 1.31 |
| 99 | `cfg_9287` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=377, direction=long, hold=overnight, stop=3.0, adx_filter=off | 155/0/140 | 295 | 50.6% | 8.5% | 0.87 | -8.4% | 155 | 1.45 | 50.1% | 136.2 | 6/6 | 1.00 | 0.83 | 0.04 | 4 | 26.5% | 0.44 | 0.76 | 47.6% | 44.6% | 47.2% | 46.2%/35.6% | 9.4 (interpolated) | pass | 0.228 (unverified) | 0.74 |
| 100 | `cfg_6d3a` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=both, hold=overnight, stop=none, adx_filter=off | 638/0/0 | 638 | 119.6% | 17.1% | 1.01 | -11.9% | 188 | 1.39 | 99.1% | 294.1 | 5/5 | 1.00 | 0.95 | 0.05 | 5 | 49.7% | 0.45 | 0.65 | 109.5% | 101.9% | 123.2% | 109.5%/76.0% | 8.5 (interpolated) | pass | 0.328 (unverified) | 0.94 |
| 101 | `cfg_ca2b` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 109/0/148 | 257 | 56.1% | 9.3% | 1.00 | -5.7% | 257 | 1.62 | 44.4% | 121.4 | 7/7 | 1.00 | 0.83 | 0.18 | 4 | 27.7% | 0.42 | 0.63 | 53.8% | 52.1% | 52.9% | 51.8%/42.3% | 11.6 (interpolated) | pass | 0.326 (unverified) | 0.85 |
| 102 | `cfg_bb98` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 119/0/108 | 227 | 53.7% | 9.0% | 0.93 | -6.9% | 215 | 1.66 | 45.3% | 106.0 | 6/6 | 1.00 | 0.92 | 0.01 | 4 | 21.9% | 0.52 | 0.69 | 50.8% | 48.6% | 55.8% | 48.7%/35.3% | 12.8 (interpolated) | pass | 0.267 (unverified) | 0.95 |
| 103 | `cfg_da4f` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=144, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 500/0/196 | 696 | 50.0% | 8.5% | 0.80 | -13.6% | 130 | 1.24 | 51.2% | 326.6 | 8/8 | 1.00 | 0.70 | 0.10 | 5 | 31.3% | 0.36 | 0.65 | 40.8% | 31.7% | 49.6% | 44.8%/28.7% | 4.5 (interpolated) | pass | 0.183 (unverified) | 0.57 |
| 104 | `cfg_db76` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=20 | 809/0/0 | 809 | 95.4% | 14.3% | 0.85 | -13.8% | 294 | 1.26 | 96.9% | 376.7 | 7/7 | 1.00 | 0.77 | 0.08 | 4 | 42.9% | 0.44 | 0.59 | 80.5% | 69.2% | 85.2% | 81.9%/62.0% | 5.8 (interpolated) | pass | 0.212 (unverified) | 1.23 |
| 105 | `cfg_6552` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=off | 278/0/341 | 619 | 122.0% | 17.3% | 1.08 | -9.5% | 152 | 1.44 | 82.5% | 297.8 | 6/6 | 1.00 | 0.86 | 0.22 | 5 | 78.3% | 0.36 | 0.58 | 110.7% | 99.8% | 102.5% | 105.8%/77.5% | 8.8 (interpolated) | pass | 0.394 (unverified) | 0.93 |
| 106 | `cfg_d626` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=20 | 141/0/0 | 141 | 67.4% | 10.9% | 1.03 | -9.9% | 121 | 1.78 | 62.1% | 65.6 | 7/7 | 1.00 | 0.92 | 0.11 | 4 | 24.8% | 0.61 | 0.63 | 64.8% | 61.6% | 60.1% | 57.9%/46.3% | 22.3 (interpolated) | pass | 0.348 (unverified) | 0.67 |
| 107 | `cfg_a6fd` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=off | 908/0/0 | 908 | 105.9% | 15.5% | 0.90 | -14.8% | 301 | 1.28 | 99.6% | 420.7 | 6/6 | 1.00 | 0.73 | 0.17 | 4 | 62.2% | 0.41 | 0.52 | 85.2% | 74.7% | 92.1% | 90.7%/69.0% | 5.5 (interpolated) | pass | 0.245 (unverified) | 1.27 |
| 108 | `cfg_5971` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=34, direction=both, hold=overnight, stop=1.5, adx_filter=off | 727/0/540 | 1267 | 109.8% | 16.0% | 0.98 | -17.9% | 295 | 1.23 | 89.8% | 592.0 | 5/5 | 1.00 | 0.81 | 0.17 | 4 | 67.8% | 0.38 | 0.50 | 94.9% | 67.7% | 82.7% | 97.5%/69.9% | 4.7 (interpolated) | pass | 0.313 (unverified) | 0.73 |
| 109 | `cfg_c242` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 86/0/246 | 332 | 44.1% | 7.6% | 0.87 | -10.2% | 233 | 1.51 | 35.8% | 154.1 | 6/6 | 1.00 | 0.81 | 0.06 | 4 | 18.5% | 0.53 | 0.66 | 40.2% | 36.8% | 27.7% | 39.6%/30.5% | 7.7 (interpolated) | pass | 0.224 (unverified) | 1.12 |
| 110 | `cfg_1625` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 130/0/324 | 454 | 53.4% | 8.9% | 0.91 | -9.1% | 345 | 1.51 | 39.5% | 210.2 | 6/6 | 1.00 | 0.86 | 0.05 | 4 | 26.6% | 0.39 | 0.57 | 43.8% | 38.6% | 36.6% | 46.9%/35.2% | 6.5 (interpolated) | pass | 0.256 (unverified) | 1.27 |
| 111 | `cfg_4981` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=30 | 289/0/0 | 289 | 59.4% | 9.8% | 0.91 | -8.1% | 237 | 1.43 | 51.7% | 135.0 | 6/6 | 1.00 | 0.85 | 0.05 | 5 | 29.3% | 0.43 | 0.59 | 53.3% | 49.1% | 52.7% | 52.8%/38.7% | 10.6 (interpolated) | pass | 0.252 (unverified) | 1.31 |
| 112 | `cfg_cdd3` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=long, hold=overnight, stop=3.0, adx_filter=off | 256/0/196 | 452 | 71.3% | 11.4% | 0.98 | -15.9% | 117 | 1.41 | 52.2% | 209.2 | 6/6 | 1.00 | 0.95 | 0.03 | 5 | 40.2% | 0.41 | 0.54 | 62.9% | 54.1% | 60.8% | 61.6%/46.8% | 7.8 (interpolated) | pass | 0.313 (unverified) | 1.17 |
| 113 | `cfg_f1a2` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=off | 163/0/0 | 163 | 59.9% | 9.9% | 0.92 | -10.4% | 180 | 1.63 | 63.5% | 76.2 | 6/6 | 1.00 | 0.87 | 0.05 | 4 | 18.6% | 0.67 | 0.70 | 58.9% | 58.2% | 58.0% | 50.6%/36.6% | 18.1 (interpolated) | pass | 0.265 (unverified) | 0.74 |
| 114 | `cfg_0a0a` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 194/0/411 | 605 | 54.8% | 9.1% | 0.95 | -7.7% | 306 | 1.38 | 39.2% | 282.2 | 5/5 | 1.00 | 0.76 | 0.19 | 5 | 33.1% | 0.32 | 0.56 | 47.6% | 38.5% | 40.7% | 48.9%/37.0% | 5.3 (interpolated) | pass | 0.280 (unverified) | 0.92 |
| 115 | `cfg_7f33` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 286/0/329 | 615 | 50.2% | 8.5% | 0.89 | -9.8% | 235 | 1.37 | 41.7% | 287.5 | 7/7 | 1.00 | 0.78 | 0.11 | 5 | 25.9% | 0.40 | 0.73 | 41.1% | 34.9% | 38.9% | 43.3%/29.6% | 4.9 (interpolated) | pass | 0.234 (unverified) | 1.08 |
| 116 | `cfg_23b4` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=34, direction=long, hold=overnight, stop=none, adx_filter=off | 633/0/0 | 633 | 78.6% | 12.3% | 0.95 | -15.6% | 186 | 1.31 | 59.8% | 295.0 | 5/5 | 1.00 | 0.88 | 0.07 | 5 | 38.1% | 0.44 | 0.53 | 67.3% | 58.5% | 60.8% | 68.2%/54.0% | 6.3 (interpolated) | pass | 0.295 (unverified) | 0.97 |
| 117 | `cfg_c13c` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 439/0/242 | 681 | 78.7% | 12.3% | 0.80 | -12.0% | 277 | 1.36 | 80.6% | 317.7 | 6/6 | 1.00 | 0.71 | 0.10 | 4 | 27.4% | 0.52 | 0.76 | 71.5% | 59.7% | 104.5% | 72.9%/45.3% | 6.2 (interpolated) | pass | 0.184 (unverified) | 1.24 |
| 118 | `cfg_6811` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=off | 412/0/273 | 685 | 111.7% | 16.2% | 0.95 | -12.1% | 277 | 1.42 | 88.2% | 317.5 | 6/6 | 1.00 | 0.84 | 0.12 | 4 | 49.9% | 0.41 | 0.66 | 92.9% | 83.0% | 109.5% | 94.2%/61.8% | 7.2 (interpolated) | pass | 0.288 (unverified) | 1.07 |
| 119 | `cfg_d20d` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=off | 148/0/243 | 391 | 43.4% | 7.5% | 0.77 | -7.7% | 192 | 1.45 | 43.1% | 181.8 | 5/5 | 1.00 | 0.82 | -0.04 | 4 | 13.1% | 0.63 | 0.91 | 38.7% | 35.5% | 57.2% | 39.5%/28.7% | 6.3 (interpolated) | pass | 0.165 (unverified) | 0.72 |
| 120 | `cfg_397d` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=20 | 96/350/695 | 1141 | 36.8% | 6.5% | 0.87 | -13.0% | 859 | 1.20 | 28.9% | 532.5 | 7/7 | 1.00 | 0.73 | 0.14 | 4 | 16.8% | 0.54 | 0.44 | 23.1% | 12.5% | 12.6% | 31.7%/23.6% | 2.6 (interpolated) | pass | 0.217 (unverified) | 1.15 |
| 121 | `cfg_63ee` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 198/0/240 | 438 | 43.8% | 7.5% | 0.86 | -10.1% | 514 | 1.33 | 36.2% | 202.0 | 6/6 | 1.00 | 0.81 | 0.04 | 4 | 24.5% | 0.36 | 0.64 | 38.8% | 35.6% | 18.8% | 41.6%/32.2% | 5.8 (interpolated) | pass | 0.216 (unverified) | 0.87 |
| 122 | `cfg_ec12` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=144, direction=both, hold=overnight, stop=3.0, adx_filter=off | 597/0/87 | 684 | 101.6% | 15.1% | 0.89 | -11.0% | 266 | 1.35 | 99.0% | 315.5 | 7/7 | 1.00 | 0.82 | 0.07 | 5 | 55.0% | 0.46 | 0.69 | 92.2% | 76.8% | 89.7% | 92.3%/62.0% | 7.1 (interpolated) | pass | 0.241 (unverified) | 0.99 |
| 123 | `cfg_8b33` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=377, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 129/0/136 | 265 | 44.3% | 7.6% | 0.81 | -8.3% | 143 | 1.42 | 47.0% | 123.7 | 7/7 | 1.00 | 0.82 | -0.01 | 4 | 24.9% | 0.40 | 0.86 | 41.8% | 39.4% | 35.9% | 39.5%/28.8% | 9.1 (interpolated) | pass | 0.188 (unverified) | 0.56 |
| 124 | `cfg_88f2` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=34, direction=both, hold=overnight, stop=1.5, adx_filter=off | 510/0/521 | 1031 | 122.1% | 17.3% | 1.04 | -18.6% | 304 | 1.28 | 84.9% | 485.9 | 5/5 | 1.00 | 0.88 | 0.16 | 5 | 72.1% | 0.41 | 0.47 | 99.6% | 79.6% | 52.1% | 100.4%/74.3% | 5.4 (interpolated) | pass | 0.365 (unverified) | 1.04 |
| 125 | `cfg_48c9` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=144, direction=both, hold=overnight, stop=none, adx_filter=off | 556/0/0 | 556 | 80.6% | 12.6% | 0.76 | -11.4% | 291 | 1.28 | 100.2% | 258.7 | 6/6 | 1.00 | 0.81 | -0.05 | 4 | 37.3% | 0.46 | 0.85 | 76.3% | 66.7% | 73.2% | 75.6%/53.0% | 7.4 (interpolated) | pass | 0.160 (unverified) | 0.85 |
| 126 | `cfg_f543` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 116/0/248 | 364 | 41.4% | 7.2% | 0.88 | -7.7% | 267 | 1.51 | 29.9% | 168.6 | 6/6 | 1.00 | 0.77 | 0.11 | 4 | 21.6% | 0.40 | 0.77 | 37.6% | 34.6% | 42.8% | 37.4%/25.7% | 6.8 (interpolated) | pass | 0.222 (unverified) | 1.31 |
| 127 | `cfg_ac97` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 162/0/334 | 496 | 44.6% | 7.7% | 0.82 | -8.8% | 192 | 1.35 | 40.0% | 232.1 | 6/6 | 1.00 | 0.90 | -0.08 | 3 | 11.6% | 0.69 | 0.83 | 41.4% | 36.4% | 68.4% | 41.8%/29.8% | 5.2 (interpolated) | pass | 0.193 (unverified) | 1.25 |
| 128 | `cfg_d935` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=377, direction=both, hold=overnight, stop=3.0, adx_filter=off | 268/0/253 | 521 | 89.1% | 13.6% | 0.86 | -10.4% | 299 | 1.39 | 85.0% | 239.8 | 5/5 | 1.00 | 0.79 | 0.07 | 4 | 35.1% | 0.51 | 0.79 | 77.5% | 71.5% | 99.6% | 79.2%/52.9% | 8.0 (interpolated) | pass | 0.219 (unverified) | 0.81 |
| 129 | `cfg_a521` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 230/0/345 | 575 | 50.6% | 8.5% | 0.86 | -13.1% | 255 | 1.38 | 44.7% | 266.8 | 7/7 | 1.00 | 0.78 | 0.08 | 5 | 24.8% | 0.48 | 0.66 | 42.8% | 35.7% | 31.0% | 46.1%/32.6% | 5.3 (interpolated) | pass | 0.219 (unverified) | 0.80 |
| 130 | `cfg_9074` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 81/0/237 | 318 | 39.5% | 6.9% | 0.87 | -9.1% | 229 | 1.48 | 31.7% | 148.1 | 6/6 | 1.00 | 0.80 | 0.07 | 4 | 21.1% | 0.44 | 0.63 | 35.3% | 30.8% | 43.3% | 35.1%/26.4% | 7.2 (interpolated) | pass | 0.220 (unverified) | 0.96 |
| 131 | `cfg_ce16` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 106/0/136 | 242 | 46.3% | 7.9% | 0.83 | -10.2% | 192 | 1.50 | 45.2% | 113.0 | 6/6 | 1.00 | 0.81 | 0.02 | 4 | 11.7% | 0.74 | 0.85 | 42.0% | 38.8% | 48.6% | 41.4%/31.0% | 10.5 (interpolated) | pass | 0.199 (unverified) | 0.25 |
| 132 | `cfg_b3d3` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=both, hold=overnight, stop=none, adx_filter=20 | 998/0/0 | 998 | 108.6% | 15.9% | 0.95 | -15.5% | 253 | 1.24 | 97.0% | 466.8 | 7/7 | 1.00 | 0.85 | 0.10 | 4 | 63.6% | 0.41 | 0.52 | 87.6% | 72.8% | 96.9% | 91.0%/69.9% | 5.4 (interpolated) | pass | 0.290 (unverified) | 1.10 |
| 133 | `cfg_26b4` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=144, direction=long, hold=overnight, stop=3.0, adx_filter=off | 782/0/110 | 892 | 66.7% | 10.8% | 0.89 | -18.4% | 203 | 1.30 | 58.9% | 412.8 | 7/7 | 1.00 | 0.76 | 0.12 | 5 | 42.4% | 0.34 | 0.52 | 53.0% | 42.5% | 60.6% | 57.5%/42.0% | 4.5 (interpolated) | pass | 0.245 (unverified) | 1.07 |
| 134 | `cfg_b049` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=377, direction=long, hold=overnight, stop=none, adx_filter=20 | 327/0/0 | 327 | 48.8% | 8.3% | 0.76 | -8.5% | 119 | 1.36 | 57.4% | 152.6 | 6/6 | 1.00 | 0.81 | -0.05 | 4 | 28.0% | 0.38 | 0.78 | 44.8% | 40.6% | 46.0% | 43.8%/29.4% | 8.1 (interpolated) | pass | 0.164 (unverified) | 0.88 |
| 135 | `cfg_be40` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=both, hold=overnight, stop=3.0, adx_filter=20 | 435/0/396 | 831 | 99.4% | 14.8% | 0.96 | -11.2% | 266 | 1.29 | 85.1% | 385.3 | 7/7 | 1.00 | 0.81 | 0.15 | 4 | 55.8% | 0.44 | 0.48 | 86.2% | 79.1% | 63.7% | 83.7%/64.9% | 5.8 (interpolated) | pass | 0.291 (unverified) | 1.01 |
| 136 | `cfg_64bd` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 202/0/629 | 831 | 60.4% | 9.9% | 0.76 | -12.0% | 287 | 1.29 | 57.8% | 386.7 | 6/6 | 1.00 | 0.86 | -0.10 | 4 | 22.7% | 0.62 | 0.68 | 44.1% | 31.3% | 66.7% | 51.4%/36.0% | 4.1 (interpolated) | pass | 0.153 (unverified) | 1.36 |
| 137 | `cfg_dd5d` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=off | 200/0/439 | 639 | 84.8% | 13.1% | 0.91 | -9.5% | 315 | 1.50 | 65.4% | 294.0 | 5/5 | 1.00 | 0.83 | 0.08 | 4 | 24.5% | 0.56 | 0.71 | 77.3% | 63.9% | 100.2% | 75.4%/54.1% | 6.6 (interpolated) | pass | 0.248 (unverified) | 1.00 |
| 138 | `cfg_3d02` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=off | 83/0/212 | 295 | 63.2% | 10.3% | 1.12 | -5.6% | 178 | 1.80 | 38.3% | 136.8 | 5/5 | 1.00 | 0.87 | 0.25 | 5 | 31.1% | 0.46 | 0.64 | 57.8% | 53.3% | 30.9% | 56.3%/45.6% | 10.6 (interpolated) | pass | 0.427 (unverified) | 0.60 |
| 139 | `cfg_1e43` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 88/0/199 | 287 | 44.6% | 7.7% | 0.83 | -8.0% | 192 | 1.59 | 38.6% | 134.0 | 6/6 | 1.00 | 0.80 | 0.03 | 4 | 18.4% | 0.50 | 0.80 | 39.1% | 37.4% | 40.0% | 38.1%/27.9% | 8.3 (interpolated) | pass | 0.198 (unverified) | 0.78 |
| 140 | `cfg_9316` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=20 | 267/335/524 | 1126 | 27.8% | 5.0% | 0.81 | -8.8% | 499 | 1.19 | 26.4% | 516.8 | 7/7 | 1.00 | 0.75 | 0.06 | 3 | 3.7% | 0.87 | 0.54 | 16.5% | 7.1% | 10.3% | 25.6%/17.7% | 2.4 (interpolated) | pass | 0.182 (unverified) | 0.90 |
| 141 | `cfg_be6f` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 51/0/172 | 223 | 37.7% | 6.6% | 0.91 | -4.9% | 242 | 1.66 | 29.4% | 104.0 | 5/5 | 1.00 | 0.85 | 0.05 | 4 | 19.9% | 0.43 | 0.86 | 36.6% | 32.9% | 41.7% | 34.5%/25.4% | 9.9 (interpolated) | pass | 0.249 (unverified) | 0.85 |
| 142 | `cfg_a2f1` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=off | 1077/0/416 | 1493 | 97.6% | 14.6% | 0.89 | -24.7% | 300 | 1.22 | 94.8% | 690.6 | 5/5 | 1.00 | 0.73 | 0.16 | 4 | 47.6% | 0.51 | 0.52 | 76.9% | 52.6% | 96.8% | 88.9%/63.1% | 3.7 (interpolated) | pass | 0.249 (unverified) | 1.09 |
| 143 | `cfg_de5c` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 76/0/136 | 212 | 44.8% | 7.7% | 0.82 | -6.6% | 236 | 1.54 | 42.0% | 99.9 | 6/6 | 1.00 | 0.82 | -0.01 | 4 | 15.1% | 0.61 | 0.80 | 40.5% | 39.1% | 52.7% | 38.2%/29.6% | 11.4 (interpolated) | pass | 0.191 (unverified) | 0.69 |
| 144 | `cfg_a860` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=377, direction=long, hold=overnight, stop=none, adx_filter=20 | 265/0/0 | 265 | 52.5% | 8.8% | 0.81 | -7.9% | 95 | 1.40 | 57.5% | 122.9 | 6/6 | 1.00 | 0.79 | 0.01 | 4 | 28.7% | 0.41 | 0.75 | 47.5% | 45.6% | 49.0% | 44.6%/33.4% | 10.2 (interpolated) | pass | 0.189 (unverified) | 0.80 |
| 145 | `cfg_305e` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=34, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 291/0/122 | 413 | 49.6% | 8.4% | 0.84 | -10.3% | 495 | 1.31 | 43.9% | 192.4 | 7/7 | 1.00 | 0.73 | 0.11 | 4 | 24.0% | 0.50 | 0.65 | 42.7% | 38.3% | 36.7% | 44.0%/32.0% | 6.7 (interpolated) | pass | 0.207 (unverified) | 0.87 |
| 146 | `cfg_459a` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=377, direction=both, hold=overnight, stop=3.0, adx_filter=20 | 227/0/256 | 483 | 77.7% | 12.2% | 0.79 | -9.9% | 298 | 1.36 | 81.4% | 223.5 | 6/6 | 1.00 | 0.73 | 0.06 | 5 | 32.4% | 0.49 | 0.82 | 69.0% | 63.8% | 92.6% | 68.5%/48.2% | 8.0 (interpolated) | pass | 0.175 (unverified) | 0.84 |
| 147 | `cfg_e007` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=off | 166/0/38 | 204 | 52.9% | 8.9% | 0.87 | -9.5% | 177 | 1.62 | 60.8% | 93.2 | 7/7 | 1.00 | 0.88 | -0.01 | 3 | 14.8% | 0.67 | 0.72 | 50.1% | 47.2% | 49.1% | 47.8%/33.4% | 13.3 (interpolated) | pass | 0.230 (unverified) | 0.63 |
| 148 | `cfg_5716` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 142/0/255 | 397 | 79.8% | 12.5% | 0.83 | -11.7% | 304 | 1.48 | 69.8% | 187.3 | 7/7 | 1.00 | 0.78 | 0.05 | 4 | 32.8% | 0.47 | 0.80 | 73.1% | 64.0% | 63.2% | 70.3%/45.3% | 9.6 (interpolated) | pass | 0.198 (unverified) | 0.66 |
| 149 | `cfg_620a` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=377, direction=long, hold=overnight, stop=none, adx_filter=30 | 321/0/0 | 321 | 50.5% | 8.5% | 0.84 | -7.2% | 209 | 1.47 | 55.5% | 149.6 | 5/5 | 1.00 | 1.02 | -0.19 | 4 | 25.6% | 0.44 | 0.71 | 47.5% | 43.5% | 53.9% | 44.5%/34.6% | 8.6 (interpolated) | pass | 0.204 (unverified) | 1.05 |
| 150 | `cfg_b049` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 247/0/372 | 619 | 51.8% | 8.7% | 0.84 | -17.8% | 160 | 1.36 | 46.2% | 285.9 | 6/6 | 1.00 | 0.74 | 0.09 | 5 | 33.0% | 0.36 | 0.62 | 46.3% | 39.8% | 54.5% | 45.4%/33.5% | 5.0 (interpolated) | pass | 0.211 (unverified) | 1.03 |
| 151 | `cfg_89f0` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=both, hold=overnight, stop=3.0, adx_filter=off | 781/0/354 | 1135 | 87.6% | 13.4% | 0.81 | -27.1% | 469 | 1.20 | 94.0% | 528.3 | 7/7 | 1.00 | 0.82 | -0.00 | 4 | 46.9% | 0.46 | 0.62 | 66.1% | 48.9% | 83.5% | 73.3%/48.7% | 4.3 (interpolated) | pass | 0.205 (unverified) | 0.77 |
| 152 | `cfg_9fb1` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=off | 295/0/488 | 783 | 79.3% | 12.4% | 0.83 | -14.6% | 289 | 1.38 | 71.3% | 363.2 | 5/5 | 1.00 | 0.76 | 0.07 | 4 | 32.6% | 0.46 | 0.74 | 66.2% | 53.0% | 94.1% | 72.0%/48.6% | 5.4 (interpolated) | pass | 0.198 (unverified) | 0.72 |
| 153 | `cfg_75e2` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=377, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 89/0/111 | 200 | 52.7% | 8.8% | 0.92 | -6.5% | 118 | 1.66 | 44.6% | 93.7 | 5/5 | 1.00 | 0.85 | 0.07 | 3 | 22.3% | 0.51 | 0.71 | 50.7% | 47.5% | 52.9% | 47.5%/34.1% | 13.7 (interpolated) | pass | 0.258 (unverified) | 1.07 |
| 154 | `cfg_5e31` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=55, direction=both, hold=session, stop=1.5, adx_filter=off | 192/625/600 | 1417 | 43.7% | 7.5% | 0.81 | -16.1% | 643 | 1.14 | 50.3% | 659.1 | 6/6 | 1.00 | 0.69 | 0.11 | 4 | 13.5% | 0.69 | 0.38 | 26.7% | 11.6% | 11.8% | 43.9%/30.2% | 2.6 (interpolated) | pass | 0.192 (unverified) | 1.13 |
| 155 | `cfg_a170` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=20 | 186/333/493 | 1012 | 33.6% | 6.0% | 0.98 | -7.8% | 775 | 1.24 | 25.8% | 465.9 | 7/7 | 1.00 | 0.69 | 0.29 | 3 | 10.8% | 0.68 | 0.42 | 21.4% | 12.6% | 18.5% | 29.3%/22.2% | 2.7 (interpolated) | pass | 0.302 (unverified) | 1.21 |
| 156 | `cfg_75d6` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 119/374/777 | 1270 | 38.5% | 6.7% | 0.89 | -10.8% | 589 | 1.18 | 30.9% | 591.3 | 6/6 | 1.00 | 0.63 | 0.26 | 4 | 18.9% | 0.51 | 0.43 | 24.4% | 12.7% | 18.6% | 34.5%/25.5% | 2.6 (interpolated) | pass | 0.233 (unverified) | 1.37 |
| 157 | `cfg_c4e9` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=both, hold=overnight, stop=3.0, adx_filter=off | 828/0/138 | 966 | 96.2% | 14.4% | 0.85 | -22.6% | 291 | 1.24 | 100.9% | 446.5 | 7/7 | 1.00 | 0.78 | 0.07 | 4 | 49.2% | 0.49 | 0.54 | 77.3% | 61.0% | 73.5% | 84.1%/57.5% | 5.1 (interpolated) | pass | 0.221 (unverified) | 1.19 |
| 158 | `cfg_3184` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 276/0/420 | 696 | 45.3% | 7.8% | 0.83 | -11.0% | 122 | 1.29 | 39.7% | 325.7 | 7/7 | 1.00 | 0.80 | 0.03 | 5 | 26.3% | 0.40 | 0.63 | 34.7% | 27.7% | 26.5% | 41.0%/28.5% | 4.3 (interpolated) | pass | 0.197 (unverified) | 0.74 |
| 159 | `cfg_d7dd` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=34, direction=both, hold=overnight, stop=none, adx_filter=off | 1266/0/0 | 1266 | 114.8% | 16.5% | 0.97 | -21.1% | 295 | 1.20 | 103.4% | 596.7 | 5/5 | 1.00 | 0.74 | 0.23 | 4 | 52.9% | 0.42 | 0.54 | 91.1% | 71.1% | 89.4% | 96.5%/74.6% | 4.6 (interpolated) | pass | 0.301 (unverified) | 0.91 |
| 160 | `cfg_c886` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 109/0/295 | 404 | 42.5% | 7.4% | 0.82 | -8.7% | 345 | 1.46 | 36.5% | 187.1 | 7/7 | 1.00 | 0.87 | -0.05 | 4 | 18.9% | 0.46 | 0.68 | 37.9% | 31.5% | 29.2% | 39.4%/28.6% | 6.1 (interpolated) | pass | 0.189 (unverified) | 1.01 |
| 161 | `cfg_996c` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=off | 104/0/215 | 319 | 55.8% | 9.3% | 0.96 | -7.8% | 192 | 1.68 | 40.9% | 147.3 | 5/5 | 1.00 | 0.83 | 0.13 | 4 | 18.1% | 0.58 | 0.71 | 51.4% | 47.8% | 62.6% | 49.9%/36.7% | 9.2 (interpolated) | pass | 0.289 (unverified) | 0.91 |
| 162 | `cfg_fcae` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=34, direction=both, hold=session, stop=3.0, adx_filter=off | 960/1106/258 | 2324 | 69.8% | 11.2% | 0.91 | -17.5% | 759 | 1.12 | 92.7% | 1090.2 | 6/6 | 1.00 | 0.67 | 0.25 | 4 | 31.0% | 0.56 | 0.33 | 34.5% | 11.5% | 33.9% | 63.9%/49.2% | 2.3 (interpolated) | pass | 0.259 (unverified) | 1.24 |
| 163 | `cfg_1260` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 796/674/1198 | 2668 | 49.8% | 8.4% | 0.86 | -17.1% | 812 | 1.13 | 54.9% | 1235.1 | 6/6 | 0.83 | 0.61 | 0.26 | 3 | 1.8% | 0.96 | 0.41 | 19.2% | -6.0% | 32.9% | 48.5%/35.7% | 1.9 (interpolated) | pass | 0.224 (unverified) | 1.37 |
| 164 | `cfg_8724` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 261/0/184 | 445 | 62.6% | 10.2% | 1.06 | -8.6% | 255 | 1.45 | 41.3% | 206.4 | 6/6 | 1.00 | 0.68 | 0.38 | 5 | 31.3% | 0.42 | 0.52 | 55.9% | 51.5% | 30.7% | 54.6%/44.1% | 7.4 (interpolated) | pass | 0.373 (unverified) | 0.95 |
| 165 | `cfg_f9c0` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 103/0/38 | 141 | 58.2% | 9.6% | 0.97 | -9.6% | 229 | 1.84 | 55.2% | 66.5 | 8/8 | 1.00 | 0.87 | 0.10 | 4 | 20.6% | 0.61 | 0.66 | 55.8% | 54.7% | 50.5% | 51.6%/40.5% | 20.1 (interpolated) | pass | 0.299 (unverified) | 0.63 |
| 166 | `cfg_8463` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 214/0/414 | 628 | 50.1% | 8.5% | 0.94 | -7.4% | 181 | 1.34 | 36.9% | 291.9 | 7/7 | 1.00 | 0.76 | 0.17 | 5 | 28.8% | 0.37 | 0.59 | 41.7% | 34.3% | 47.2% | 44.4%/31.8% | 4.9 (interpolated) | pass | 0.269 (unverified) | 0.62 |
| 167 | `cfg_3857` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 234/0/463 | 697 | 68.1% | 11.0% | 0.76 | -10.6% | 287 | 1.38 | 66.7% | 319.5 | 6/6 | 1.00 | 0.76 | 0.01 | 4 | 27.8% | 0.47 | 0.79 | 59.9% | 52.3% | 79.1% | 60.9%/38.4% | 5.4 (interpolated) | pass | 0.158 (unverified) | 0.77 |
| 168 | `cfg_10db` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 238/0/220 | 458 | 52.6% | 8.8% | 0.94 | -9.9% | 514 | 1.37 | 41.5% | 211.1 | 6/6 | 1.00 | 0.91 | 0.02 | 4 | 19.1% | 0.53 | 0.60 | 46.9% | 41.6% | 35.5% | 45.1%/32.3% | 6.5 (interpolated) | pass | 0.273 (unverified) | 0.96 |
| 169 | `cfg_9679` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=both, hold=overnight, stop=3.0, adx_filter=20 | 860/0/338 | 1198 | 105.1% | 15.5% | 0.96 | -14.3% | 232 | 1.23 | 90.0% | 561.8 | 8/8 | 1.00 | 0.81 | 0.15 | 4 | 69.3% | 0.34 | 0.54 | 77.3% | 61.9% | 85.9% | 88.7%/69.8% | 4.5 (interpolated) | pass | 0.292 (unverified) | 0.96 |
| 170 | `cfg_a073` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=off | 252/0/250 | 502 | 47.9% | 8.1% | 0.82 | -8.8% | 147 | 1.42 | 49.3% | 233.9 | 5/5 | 1.00 | 0.78 | 0.04 | 4 | 14.2% | 0.64 | 0.75 | 43.4% | 36.4% | 52.6% | 43.3%/32.2% | 5.6 (interpolated) | pass | 0.191 (unverified) | 0.53 |
| 171 | `cfg_4104` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 69/0/195 | 264 | 36.0% | 6.3% | 0.81 | -8.4% | 229 | 1.54 | 30.5% | 123.5 | 5/5 | 1.00 | 0.85 | -0.04 | 3 | 17.5% | 0.53 | 0.75 | 33.7% | 30.2% | 20.2% | 31.0%/24.4% | 8.0 (interpolated) | pass | 0.183 (unverified) | 1.28 |
| 172 | `cfg_8764` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 291/0/481 | 772 | 43.6% | 7.5% | 0.76 | -13.9% | 323 | 1.24 | 42.7% | 359.6 | 6/6 | 1.00 | 0.91 | -0.14 | 5 | 27.5% | 0.33 | 0.66 | 33.5% | 25.5% | 34.3% | 41.8%/26.7% | 3.9 (interpolated) | pass | 0.164 (unverified) | 0.75 |
| 173 | `cfg_3858` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 254/0/197 | 451 | 52.5% | 8.8% | 0.84 | -11.4% | 143 | 1.33 | 51.5% | 210.8 | 6/6 | 1.00 | 0.76 | 0.08 | 5 | 33.0% | 0.37 | 0.71 | 47.1% | 44.2% | 54.1% | 49.6%/32.7% | 6.4 (interpolated) | pass | 0.206 (unverified) | 0.98 |
| 174 | `cfg_19ff` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=off | 85/298/549 | 932 | 37.8% | 6.6% | 1.07 | -10.5% | 624 | 1.27 | 23.2% | 432.5 | 5/5 | 1.00 | 0.89 | 0.18 | 3 | 14.1% | 0.63 | 0.36 | 26.9% | 18.1% | 23.8% | 34.6%/25.8% | 3.1 (interpolated) | pass | 0.379 (unverified) | 0.92 |
| 175 | `cfg_0a58` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 240/0/399 | 639 | 77.1% | 12.1% | 0.94 | -15.5% | 336 | 1.33 | 62.8% | 295.3 | 7/7 | 1.00 | 0.52 | 0.42 | 4 | 34.4% | 0.55 | 0.48 | 69.7% | 61.7% | 53.3% | 66.8%/52.1% | 6.2 (interpolated) | pass | 0.274 (unverified) | 0.91 |
| 176 | `cfg_c2ef` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 117/0/165 | 282 | 55.1% | 9.2% | 1.01 | -7.3% | 257 | 1.55 | 40.5% | 131.7 | 7/7 | 1.00 | 0.76 | 0.25 | 4 | 26.4% | 0.43 | 0.54 | 52.4% | 49.7% | 29.4% | 49.4%/36.4% | 10.2 (interpolated) | pass | 0.332 (unverified) | 0.92 |
| 177 | `cfg_c976` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=off | 154/353/625 | 1132 | 42.0% | 7.3% | 1.10 | -12.2% | 849 | 1.25 | 27.8% | 521.4 | 5/5 | 1.00 | 0.84 | 0.26 | 3 | 14.9% | 0.64 | 0.33 | 27.8% | 18.8% | 25.2% | 36.6%/28.5% | 2.8 (interpolated) | pass | 0.406 (unverified) | 0.88 |
| 178 | `cfg_babd` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=off | 98/0/166 | 264 | 40.7% | 7.1% | 0.75 | -8.3% | 283 | 1.40 | 41.7% | 124.0 | 5/5 | 1.00 | 0.80 | -0.05 | 4 | 18.7% | 0.51 | 0.65 | 37.0% | 31.9% | 26.0% | 34.0%/24.1% | 8.3 (interpolated) | pass | 0.156 (unverified) | 1.24 |
| 179 | `cfg_2c03` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=off | 295/0/288 | 583 | 89.2% | 13.6% | 0.87 | -9.9% | 304 | 1.39 | 82.7% | 271.9 | 6/6 | 1.00 | 0.73 | 0.15 | 4 | 39.0% | 0.45 | 0.72 | 83.6% | 70.1% | 47.6% | 80.8%/55.3% | 7.7 (interpolated) | pass | 0.228 (unverified) | 0.68 |
| 180 | `cfg_4302` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 158/0/390 | 548 | 46.9% | 8.0% | 0.86 | -9.3% | 200 | 1.37 | 37.0% | 253.4 | 6/6 | 1.00 | 0.75 | 0.11 | 5 | 31.1% | 0.34 | 0.60 | 40.4% | 32.5% | 31.1% | 41.2%/30.1% | 5.2 (interpolated) | pass | 0.220 (unverified) | 1.16 |
| 181 | `cfg_45bc` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 197/0/548 | 745 | 80.2% | 12.5% | 0.87 | -8.9% | 244 | 1.38 | 56.9% | 344.3 | 7/7 | 1.00 | 0.70 | 0.17 | 4 | 32.7% | 0.47 | 0.61 | 69.2% | 59.7% | 38.1% | 70.1%/51.2% | 5.7 (interpolated) | pass | 0.222 (unverified) | 0.96 |
| 182 | `cfg_dc81` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 68/0/117 | 185 | 40.3% | 7.0% | 0.78 | -9.5% | 191 | 1.55 | 44.4% | 86.9 | 6/6 | 1.00 | 0.83 | -0.06 | 4 | 17.0% | 0.55 | 0.89 | 38.5% | 35.8% | 43.8% | 37.4%/27.0% | 12.5 (interpolated) | pass | 0.168 (unverified) | 0.60 |
| 183 | `cfg_9fbb` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=55, direction=long, hold=overnight, stop=none, adx_filter=30 | 205/0/0 | 205 | 38.6% | 6.7% | 0.87 | -5.6% | 297 | 1.53 | 31.1% | 94.7 | 5/5 | 1.00 | 0.87 | 0.01 | 4 | 19.3% | 0.43 | 0.75 | 37.0% | 33.9% | 33.3% | 33.4%/27.0% | 10.2 (interpolated) | pass | 0.224 (unverified) | 0.55 |
| 184 | `cfg_d0b1` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=20 | 1160/0/0 | 1160 | 83.0% | 12.9% | 0.78 | -22.5% | 405 | 1.21 | 97.0% | 546.3 | 7/7 | 1.00 | 0.77 | 0.02 | 4 | 45.0% | 0.46 | 0.62 | 61.2% | 48.1% | 83.3% | 68.8%/49.6% | 3.8 (interpolated) | pass | 0.175 (unverified) | 0.96 |
| 185 | `cfg_f269` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 126/0/282 | 408 | 33.8% | 6.0% | 0.76 | -11.1% | 524 | 1.39 | 29.8% | 188.8 | 6/6 | 1.00 | 0.71 | 0.04 | 4 | 20.1% | 0.37 | 0.77 | 27.8% | 22.1% | 40.4% | 30.1%/18.4% | 5.3 (interpolated) | pass | 0.152 (unverified) | 1.17 |
| 186 | `cfg_42f8` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=20 | 272/0/367 | 639 | 84.5% | 13.0% | 0.84 | -11.0% | 346 | 1.29 | 78.6% | 298.0 | 7/7 | 1.00 | 0.69 | 0.15 | 5 | 42.0% | 0.42 | 0.75 | 74.4% | 61.1% | 75.6% | 75.9%/46.7% | 6.8 (interpolated) | pass | 0.202 (unverified) | 1.02 |
| 187 | `cfg_53e4` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 117/0/157 | 274 | 40.8% | 7.1% | 0.81 | -8.2% | 181 | 1.44 | 39.1% | 128.3 | 6/6 | 1.00 | 0.73 | 0.07 | 5 | 21.5% | 0.47 | 0.62 | 38.6% | 35.4% | 46.6% | 36.8%/29.9% | 8.8 (interpolated) | pass | 0.185 (unverified) | 1.28 |
| 188 | `cfg_636b` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=55, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 119/0/63 | 182 | 39.3% | 6.9% | 0.89 | -6.5% | 297 | 1.59 | 29.4% | 84.0 | 7/7 | 1.00 | 0.82 | 0.08 | 4 | 15.2% | 0.53 | 0.71 | 35.7% | 34.5% | 37.7% | 35.4%/27.4% | 11.8 (interpolated) | pass | 0.239 (unverified) | 0.71 |
| 189 | `cfg_f6ce` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=55, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 361/0/192 | 553 | 36.8% | 6.5% | 0.89 | -10.0% | 601 | 1.29 | 28.5% | 256.5 | 7/7 | 1.00 | 0.60 | 0.29 | 5 | 22.6% | 0.39 | 0.54 | 32.2% | 24.7% | 30.4% | 33.7%/25.1% | 4.4 (interpolated) | pass | 0.244 (unverified) | 1.23 |
| 190 | `cfg_bfdf` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=long, hold=overnight, stop=none, adx_filter=30 | 188/0/0 | 188 | 36.7% | 6.5% | 0.80 | -7.4% | 243 | 1.51 | 36.5% | 86.4 | 6/6 | 1.00 | 0.73 | 0.07 | 5 | 13.2% | 0.57 | 0.79 | 34.9% | 32.7% | 35.0% | 33.8%/24.3% | 10.7 (interpolated) | pass | 0.181 (unverified) | 0.76 |
| 191 | `cfg_fcbc` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 160/0/419 | 579 | 67.9% | 10.9% | 0.79 | -8.5% | 234 | 1.45 | 60.8% | 266.7 | 6/6 | 1.00 | 0.70 | 0.09 | 4 | 21.0% | 0.54 | 0.81 | 53.9% | 47.8% | 71.4% | 59.0%/36.1% | 6.0 (interpolated) | pass | 0.169 (unverified) | 0.97 |
| 192 | `cfg_644c` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=377, direction=long, hold=overnight, stop=none, adx_filter=30 | 374/0/0 | 374 | 48.0% | 8.2% | 0.80 | -7.9% | 121 | 1.42 | 55.0% | 174.8 | 5/5 | 1.00 | 0.84 | -0.03 | 4 | 23.3% | 0.48 | 0.75 | 43.8% | 39.7% | 48.2% | 44.0%/33.8% | 7.4 (interpolated) | pass | 0.184 (unverified) | 1.16 |
| 193 | `cfg_34d1` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=20 | 971/0/0 | 971 | 82.1% | 12.7% | 0.77 | -15.5% | 238 | 1.21 | 97.3% | 453.0 | 7/7 | 1.00 | 0.78 | -0.02 | 4 | 56.8% | 0.31 | 0.65 | 65.5% | 53.4% | 95.9% | 72.1%/52.4% | 4.6 (interpolated) | pass | 0.164 (unverified) | 1.15 |
| 194 | `cfg_194a` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 58/0/116 | 174 | 36.6% | 6.4% | 0.79 | -6.5% | 235 | 1.54 | 37.0% | 81.2 | 6/6 | 1.00 | 0.68 | 0.11 | 3 | 12.2% | 0.62 | 0.93 | 35.2% | 34.3% | 26.7% | 35.8%/27.1% | 12.2 (interpolated) | pass | 0.177 (unverified) | 0.60 |
| 195 | `cfg_dd61` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=34, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 316/0/122 | 438 | 52.7% | 8.8% | 0.87 | -9.0% | 453 | 1.30 | 44.6% | 202.7 | 7/7 | 1.00 | 0.84 | 0.03 | 4 | 23.0% | 0.48 | 0.64 | 48.5% | 43.6% | 40.5% | 47.7%/34.0% | 6.8 (interpolated) | pass | 0.229 (unverified) | 0.80 |
| 196 | `cfg_33f5` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=20 | 47/251/434 | 732 | 21.8% | 4.0% | 0.77 | -8.8% | 982 | 1.22 | 19.9% | 334.8 | 7/7 | 1.00 | 0.77 | -0.00 | 3 | 4.6% | 0.79 | 0.57 | 15.2% | 8.6% | 15.7% | 19.3%/12.7% | 2.7 (interpolated) | pass | 0.150 (unverified) | 1.00 |
| 197 | `cfg_47fb` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=off | 406/0/369 | 775 | 99.7% | 14.8% | 0.92 | -11.1% | 287 | 1.32 | 84.3% | 366.7 | 6/6 | 1.00 | 0.81 | 0.10 | 4 | 69.0% | 0.31 | 0.67 | 83.3% | 71.0% | 91.9% | 86.9%/64.8% | 6.1 (interpolated) | pass | 0.257 (unverified) | 1.07 |
| 198 | `cfg_2e2b` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 57/0/107 | 164 | 38.3% | 6.7% | 0.78 | -10.6% | 223 | 1.60 | 40.0% | 77.4 | 7/7 | 1.00 | 0.78 | -0.00 | 4 | 15.8% | 0.55 | 0.94 | 37.0% | 34.0% | 42.7% | 33.3%/23.4% | 12.6 (interpolated) | pass | 0.169 (unverified) | 0.90 |
| 199 | `cfg_d9dd` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=30 | 46/316/564 | 926 | 38.6% | 6.8% | 0.98 | -5.4% | 264 | 1.26 | 25.0% | 429.4 | 5/5 | 1.00 | 0.66 | 0.32 | 5 | 10.6% | 0.72 | 0.39 | 30.2% | 20.4% | 39.8% | 33.8%/26.7% | 3.0 (interpolated) | pass | 0.298 (unverified) | 1.53 |
| 200 | `cfg_ba06` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 382/0/358 | 740 | 49.1% | 8.3% | 0.78 | -21.9% | 316 | 1.31 | 47.9% | 340.5 | 6/6 | 1.00 | 0.80 | -0.02 | 5 | 32.3% | 0.31 | 0.68 | 40.7% | 34.0% | 54.1% | 45.5%/31.0% | 4.5 (interpolated) | pass | 0.177 (unverified) | 0.87 |
| 201 | `cfg_64a0` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 183/0/394 | 577 | 41.5% | 7.2% | 0.85 | -6.6% | 232 | 1.33 | 30.1% | 267.7 | 6/6 | 1.00 | 0.68 | 0.17 | 5 | 26.0% | 0.32 | 0.67 | 34.8% | 29.7% | 34.6% | 39.8%/28.3% | 4.7 (interpolated) | pass | 0.207 (unverified) | 0.53 |
| 202 | `cfg_f76b` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=34, direction=both, hold=session, stop=1.5, adx_filter=off | 307/740/716 | 1763 | 51.3% | 8.6% | 0.85 | -8.7% | 362 | 1.13 | 59.2% | 818.6 | 5/5 | 1.00 | 0.81 | 0.05 | 5 | 32.2% | 0.37 | 0.41 | 32.2% | 11.9% | 1.6% | 50.1%/37.1% | 2.5 (interpolated) | pass | 0.218 (unverified) | 0.83 |
| 203 | `cfg_a795` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=off | 453/0/71 | 524 | 80.7% | 12.6% | 0.78 | -13.2% | 361 | 1.37 | 98.3% | 239.4 | 7/7 | 1.00 | 0.76 | 0.02 | 4 | 43.2% | 0.46 | 0.74 | 72.5% | 67.3% | 86.4% | 76.5%/54.7% | 7.9 (interpolated) | pass | 0.171 (unverified) | 0.52 |
| 204 | `cfg_d899` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=off | 55/0/185 | 240 | 37.6% | 6.6% | 0.85 | -5.6% | 244 | 1.59 | 31.2% | 112.0 | 4/4 | 1.00 | 0.87 | -0.02 | 4 | 19.9% | 0.43 | 0.87 | 35.5% | 32.1% | 42.4% | 35.1%/27.6% | 9.3 (interpolated) | pass | 0.215 (unverified) | 0.91 |
| 205 | `cfg_78e1` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 70/0/157 | 227 | 36.5% | 6.4% | 0.79 | -8.6% | 274 | 1.67 | 32.9% | 105.0 | 5/5 | 1.00 | 0.73 | 0.06 | 3 | 11.9% | 0.60 | 0.85 | 32.9% | 29.6% | 31.0% | 32.6%/24.0% | 9.3 (interpolated) | pass | 0.170 (unverified) | 1.28 |
| 206 | `cfg_08b9` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 149/0/89 | 238 | 43.9% | 7.6% | 0.79 | -10.5% | 304 | 1.59 | 46.5% | 112.4 | 6/6 | 1.00 | 0.75 | 0.04 | 4 | 17.1% | 0.54 | 0.85 | 41.3% | 37.2% | 35.0% | 39.9%/29.0% | 9.8 (interpolated) | pass | 0.177 (unverified) | 0.61 |
| 207 | `cfg_08df` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 167/0/494 | 661 | 53.7% | 9.0% | 0.82 | -12.8% | 341 | 1.34 | 49.0% | 305.0 | 5/5 | 1.00 | 0.76 | 0.06 | 4 | 13.2% | 0.75 | 0.65 | 46.8% | 37.5% | 59.3% | 52.8%/34.6% | 5.1 (interpolated) | pass | 0.193 (unverified) | 1.68 |
| 208 | `cfg_ef99` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=off | 138/340/562 | 1040 | 37.1% | 6.5% | 0.95 | -8.8% | 479 | 1.23 | 26.6% | 483.8 | 6/6 | 1.00 | 0.58 | 0.38 | 4 | 20.1% | 0.46 | 0.39 | 25.9% | 14.4% | 21.2% | 31.9%/23.6% | 2.8 (interpolated) | pass | 0.282 (unverified) | 1.06 |
| 209 | `cfg_458c` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 262/0/204 | 466 | 80.3% | 12.5% | 0.80 | -12.7% | 342 | 1.47 | 78.6% | 215.3 | 7/7 | 1.00 | 0.73 | 0.07 | 3 | 29.9% | 0.50 | 0.72 | 74.1% | 65.2% | 62.6% | 68.9%/48.4% | 8.3 (interpolated) | pass | 0.180 (unverified) | 0.67 |
| 210 | `cfg_7002` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=20 | 367/0/377 | 744 | 84.2% | 13.0% | 0.82 | -11.8% | 244 | 1.28 | 83.1% | 346.1 | 8/8 | 1.00 | 0.71 | 0.11 | 5 | 45.3% | 0.46 | 0.58 | 69.1% | 62.3% | 72.7% | 71.5%/52.8% | 5.8 (interpolated) | pass | 0.190 (unverified) | 0.93 |
| 211 | `cfg_92fb` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=34, direction=both, hold=overnight, stop=none, adx_filter=off | 1030/0/0 | 1030 | 90.6% | 13.8% | 0.82 | -21.2% | 293 | 1.18 | 102.7% | 482.1 | 5/5 | 1.00 | 0.65 | 0.17 | 4 | 47.8% | 0.39 | 0.59 | 77.5% | 60.2% | 58.7% | 82.2%/58.6% | 5.0 (interpolated) | pass | 0.208 (unverified) | 0.90 |
| 212 | `cfg_4c77` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 55/296/269 | 620 | 37.4% | 6.6% | 1.05 | -5.3% | 320 | 1.31 | 23.8% | 286.9 | 6/6 | 1.00 | 0.36 | 0.70 | 4 | 13.5% | 0.64 | 0.43 | 29.0% | 24.2% | 11.7% | 32.4%/25.6% | 3.9 (interpolated) | pass | 0.359 (unverified) | 0.70 |
| 213 | `cfg_a807` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=34, direction=both, hold=overnight, stop=1.5, adx_filter=off | 224/0/427 | 651 | 81.4% | 12.7% | 0.84 | -13.9% | 188 | 1.29 | 73.1% | 305.4 | 4/4 | 1.00 | 0.64 | 0.21 | 5 | 46.7% | 0.43 | 0.60 | 74.7% | 63.2% | 58.9% | 74.7%/50.3% | 6.5 (interpolated) | pass | 0.211 (unverified) | 1.01 |
| 214 | `cfg_d4ec` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 186/0/227 | 413 | 40.1% | 7.0% | 0.80 | -10.0% | 517 | 1.33 | 35.1% | 192.4 | 6/6 | 1.00 | 0.71 | 0.10 | 4 | 16.4% | 0.57 | 0.65 | 36.3% | 31.8% | 42.1% | 36.3%/26.8% | 6.0 (interpolated) | pass | 0.179 (unverified) | 0.79 |
| 215 | `cfg_719f` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 136/0/183 | 319 | 44.7% | 7.7% | 0.85 | -8.0% | 246 | 1.41 | 39.2% | 148.0 | 6/6 | 1.00 | 0.93 | -0.08 | 5 | 23.8% | 0.43 | 0.76 | 37.5% | 35.0% | 36.1% | 38.7%/24.3% | 7.6 (interpolated) | pass | 0.207 (unverified) | 1.21 |
| 216 | `cfg_f845` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=off | 261/0/648 | 909 | 82.6% | 12.8% | 0.84 | -17.5% | 310 | 1.35 | 66.0% | 421.4 | 6/6 | 0.83 | 0.67 | 0.16 | 4 | 43.8% | 0.47 | 0.58 | 69.1% | 56.8% | 55.2% | 72.5%/55.4% | 5.1 (interpolated) | pass | 0.201 (unverified) | 1.27 |
| 217 | `cfg_f097` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=off | 299/0/383 | 682 | 79.5% | 12.4% | 0.79 | -12.1% | 270 | 1.27 | 80.4% | 316.3 | 6/6 | 1.00 | 0.68 | 0.11 | 5 | 38.4% | 0.42 | 0.77 | 67.3% | 58.0% | 75.7% | 70.6%/52.5% | 5.7 (interpolated) | pass | 0.172 (unverified) | 0.97 |
| 218 | `cfg_3d76` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=off | 326/0/493 | 819 | 74.6% | 11.8% | 0.80 | -14.5% | 342 | 1.24 | 75.9% | 380.6 | 6/6 | 1.00 | 0.57 | 0.23 | 4 | 36.6% | 0.51 | 0.53 | 65.9% | 51.3% | 53.6% | 70.1%/47.7% | 5.3 (interpolated) | pass | 0.183 (unverified) | 1.16 |
| 219 | `cfg_fd3c` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 193/0/101 | 294 | 45.8% | 7.8% | 0.77 | -10.7% | 255 | 1.49 | 54.9% | 137.3 | 5/5 | 1.00 | 0.79 | -0.02 | 4 | 15.8% | 0.61 | 0.84 | 43.1% | 39.7% | 31.2% | 39.9%/27.5% | 8.9 (interpolated) | pass | 0.167 (unverified) | 0.56 |
| 220 | `cfg_dd8c` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=20 | 85/288/493 | 866 | 29.2% | 5.3% | 0.90 | -7.7% | 525 | 1.23 | 22.6% | 400.6 | 7/7 | 1.00 | 0.67 | 0.24 | 3 | 10.5% | 0.64 | 0.50 | 21.0% | 10.9% | 10.6% | 25.7%/17.7% | 2.7 (interpolated) | pass | 0.234 (unverified) | 0.70 |
| 221 | `cfg_c6e6` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=55, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 140/0/57 | 197 | 37.8% | 6.6% | 0.89 | -6.3% | 297 | 1.55 | 29.0% | 90.6 | 7/7 | 0.86 | 0.87 | 0.02 | 4 | 14.3% | 0.54 | 0.77 | 35.0% | 32.8% | 36.0% | 30.7%/21.6% | 10.1 (interpolated) | pass | 0.232 (unverified) | 0.64 |
| 222 | `cfg_0169` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=144, direction=both, hold=overnight, stop=none, adx_filter=20 | 1470/0/0 | 1470 | 79.0% | 12.4% | 0.78 | -14.2% | 258 | 1.18 | 95.7% | 678.9 | 7/7 | 1.00 | 0.66 | 0.12 | 4 | 39.6% | 0.50 | 0.64 | 56.7% | 38.6% | 83.7% | 67.7%/39.6% | 3.4 (interpolated) | pass | 0.173 (unverified) | 1.16 |
| 223 | `cfg_ad73` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 109/329/299 | 737 | 38.0% | 6.7% | 1.01 | -7.2% | 530 | 1.27 | 26.6% | 339.9 | 6/6 | 1.00 | 0.68 | 0.33 | 3 | 12.6% | 0.67 | 0.42 | 30.1% | 22.9% | 15.8% | 34.3%/24.0% | 3.7 (interpolated) | pass | 0.320 (unverified) | 0.71 |
| 224 | `cfg_6d15` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=34, direction=both, hold=session, stop=1.5, adx_filter=off | 159/646/652 | 1457 | 54.9% | 9.1% | 0.94 | -12.2% | 435 | 1.16 | 51.7% | 681.5 | 5/5 | 1.00 | 0.61 | 0.34 | 5 | 29.2% | 0.47 | 0.32 | 33.3% | 17.4% | 3.0% | 52.2%/37.4% | 2.8 (interpolated) | pass | 0.284 (unverified) | 1.16 |
| 225 | `cfg_c0bb` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 140/0/348 | 488 | 46.1% | 7.9% | 0.90 | -8.3% | 125 | 1.40 | 34.0% | 229.8 | 7/7 | 1.00 | 0.81 | 0.09 | 5 | 28.5% | 0.35 | 0.58 | 40.3% | 33.3% | 34.0% | 40.0%/30.2% | 5.7 (interpolated) | pass | 0.243 (unverified) | 1.06 |
| 226 | `cfg_9d16` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 56/0/124 | 180 | 40.6% | 7.1% | 0.83 | -8.1% | 191 | 1.55 | 41.2% | 85.3 | 6/6 | 1.00 | 0.57 | 0.25 | 4 | 21.3% | 0.49 | 0.88 | 39.1% | 35.5% | 25.6% | 35.1%/24.2% | 12.3 (interpolated) | pass | 0.204 (unverified) | 0.32 |
| 227 | `cfg_2787` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=both, hold=overnight, stop=3.0, adx_filter=off | 515/0/390 | 905 | 84.5% | 13.0% | 0.81 | -23.3% | 287 | 1.23 | 88.7% | 421.0 | 6/6 | 1.00 | 0.85 | -0.04 | 4 | 44.5% | 0.47 | 0.54 | 71.1% | 56.1% | 65.7% | 73.0%/49.4% | 5.1 (interpolated) | pass | 0.198 (unverified) | 0.98 |
| 228 | `cfg_ac42` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 51/0/166 | 217 | 34.2% | 6.1% | 0.83 | -6.4% | 253 | 1.65 | 27.9% | 101.3 | 5/5 | 1.00 | 0.76 | 0.07 | 3 | 8.3% | 0.74 | 0.85 | 32.4% | 30.8% | 14.4% | 31.3%/24.0% | 9.4 (interpolated) | pass | 0.193 (unverified) | 1.02 |
| 229 | `cfg_e839` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=off | 360/0/851 | 1211 | 67.8% | 10.9% | 0.82 | -15.1% | 477 | 1.23 | 64.6% | 557.3 | 5/5 | 1.00 | 0.77 | 0.05 | 4 | 28.3% | 0.58 | 0.66 | 48.2% | 35.1% | 57.8% | 54.8%/36.6% | 3.4 (interpolated) | pass | 0.193 (unverified) | 0.83 |
| 230 | `cfg_5f97` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=34, direction=both, hold=session, stop=1.5, adx_filter=off | 511/822/740 | 2073 | 52.2% | 8.8% | 0.83 | -13.0% | 699 | 1.12 | 65.6% | 967.5 | 5/5 | 1.00 | 0.71 | 0.12 | 4 | 25.7% | 0.51 | 0.40 | 25.4% | 4.7% | 14.8% | 49.6%/35.1% | 2.1 (interpolated) | pass | 0.199 (unverified) | 0.86 |
| 231 | `cfg_b9ef` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=144, direction=long, hold=session, stop=3.0, adx_filter=20 | 413/483/253 | 1149 | 35.8% | 6.3% | 0.89 | -8.7% | 592 | 1.19 | 39.0% | 529.4 | 8/8 | 1.00 | 0.61 | 0.28 | 4 | 10.8% | 0.70 | 0.42 | 21.8% | 13.4% | 19.7% | 32.0%/22.3% | 2.6 (interpolated) | pass | 0.238 (unverified) | 1.11 |
| 232 | `cfg_9418` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=30 | 274/0/0 | 274 | 48.2% | 8.2% | 0.77 | -7.4% | 226 | 1.36 | 52.5% | 127.6 | 5/5 | 1.00 | 0.81 | -0.04 | 4 | 23.1% | 0.46 | 0.64 | 46.2% | 43.1% | 48.5% | 44.0%/31.1% | 9.8 (interpolated) | pass | 0.165 (unverified) | 1.09 |
| 233 | `cfg_7ee8` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=both, hold=session, stop=3.0, adx_filter=20 | 274/724/526 | 1524 | 54.6% | 9.1% | 0.92 | -10.4% | 350 | 1.15 | 58.3% | 709.8 | 7/7 | 1.00 | 0.59 | 0.33 | 3 | 31.1% | 0.43 | 0.33 | 34.1% | 18.1% | 26.0% | 52.1%/39.4% | 2.7 (interpolated) | pass | 0.262 (unverified) | 0.97 |
| 234 | `cfg_64b0` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=20 | 84/301/273 | 658 | 36.2% | 6.4% | 1.00 | -6.6% | 502 | 1.28 | 24.2% | 305.3 | 7/7 | 1.00 | 0.84 | 0.16 | 3 | 15.2% | 0.58 | 0.40 | 28.9% | 23.3% | 14.8% | 32.7%/24.7% | 3.8 (interpolated) | pass | 0.316 (unverified) | 0.70 |
| 235 | `cfg_54a0` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=off | 455/0/254 | 709 | 78.8% | 12.3% | 0.88 | -11.1% | 220 | 1.34 | 87.2% | 330.4 | 5/5 | 1.00 | 0.74 | 0.15 | 5 | 43.6% | 0.45 | 0.59 | 67.2% | 54.6% | 43.2% | 70.9%/52.4% | 5.6 (interpolated) | pass | 0.240 (unverified) | 0.75 |
| 236 | `cfg_7a93` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 324/0/508 | 832 | 49.9% | 8.4% | 0.89 | -8.7% | 279 | 1.26 | 37.5% | 389.2 | 7/7 | 1.00 | 0.67 | 0.22 | 5 | 30.6% | 0.33 | 0.59 | 42.8% | 33.2% | 33.7% | 45.5%/35.6% | 3.9 (interpolated) | pass | 0.236 (unverified) | 0.54 |
| 237 | `cfg_e253` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=20 | 199/503/965 | 1667 | 50.7% | 8.6% | 0.93 | -15.9% | 852 | 1.18 | 40.4% | 775.8 | 7/7 | 1.00 | 0.60 | 0.33 | 3 | 20.3% | 0.60 | 0.33 | 33.2% | 15.6% | 26.1% | 45.8%/33.5% | 2.5 (interpolated) | pass | 0.269 (unverified) | 1.07 |
| 238 | `cfg_23b5` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 286/0/506 | 792 | 46.2% | 7.9% | 0.88 | -10.6% | 201 | 1.26 | 33.9% | 371.3 | 5/5 | 1.00 | 0.58 | 0.30 | 4 | 21.6% | 0.49 | 0.63 | 35.6% | 29.4% | 38.0% | 39.7%/29.1% | 3.9 (interpolated) | pass | 0.229 (unverified) | 0.46 |
| 239 | `cfg_4603` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=34, direction=both, hold=overnight, stop=1.5, adx_filter=off | 343/0/476 | 819 | 89.0% | 13.6% | 0.87 | -19.6% | 343 | 1.27 | 79.9% | 384.6 | 5/5 | 1.00 | 0.84 | 0.03 | 5 | 43.2% | 0.51 | 0.52 | 72.1% | 61.4% | 34.6% | 74.4%/59.9% | 5.4 (interpolated) | pass | 0.232 (unverified) | 1.07 |
| 240 | `cfg_7339` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=20 | 1235/0/0 | 1235 | 90.7% | 13.8% | 0.84 | -16.5% | 210 | 1.23 | 97.3% | 569.4 | 7/7 | 1.00 | 0.68 | 0.16 | 4 | 50.8% | 0.44 | 0.55 | 70.3% | 51.9% | 71.7% | 77.5%/55.0% | 4.1 (interpolated) | pass | 0.207 (unverified) | 1.18 |
| 241 | `cfg_60d2` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 201/0/438 | 639 | 37.5% | 6.6% | 0.78 | -9.5% | 284 | 1.27 | 31.2% | 297.5 | 7/7 | 1.00 | 0.68 | 0.10 | 5 | 23.7% | 0.34 | 0.75 | 32.2% | 24.9% | 18.5% | 34.2%/24.6% | 4.4 (interpolated) | pass | 0.164 (unverified) | 0.34 |
| 242 | `cfg_4c8a` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=20 | 18/171/312 | 501 | 20.8% | 3.8% | 0.87 | -6.2% | 744 | 1.30 | 13.8% | 230.6 | 6/6 | 1.00 | 0.68 | 0.19 | 4 | 9.9% | 0.52 | 0.52 | 15.6% | 11.4% | 11.1% | 17.7%/13.3% | 3.3 (interpolated) | pass | 0.210 (unverified) | 0.75 |
| 243 | `cfg_bbb8` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=off | 622/0/367 | 989 | 79.5% | 12.4% | 0.81 | -14.5% | 287 | 1.26 | 90.0% | 457.9 | 6/6 | 1.00 | 0.81 | 0.01 | 4 | 39.3% | 0.51 | 0.61 | 67.9% | 54.3% | 72.8% | 72.5%/45.6% | 4.7 (interpolated) | pass | 0.191 (unverified) | 1.21 |
| 244 | `cfg_6c68` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=377, direction=long, hold=session, stop=1.5, adx_filter=off | 125/201/329 | 655 | 21.4% | 3.9% | 0.84 | -6.7% | 707 | 1.26 | 16.4% | 301.4 | 5/5 | 1.00 | 0.54 | 0.30 | 3 | 8.6% | 0.60 | 0.56 | 15.1% | 9.9% | 13.6% | 18.1%/11.9% | 2.8 (interpolated) | pass | 0.187 (unverified) | 0.60 |
| 245 | `cfg_d694` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=long, hold=session, stop=3.0, adx_filter=20 | 114/406/283 | 803 | 29.6% | 5.3% | 0.84 | -6.3% | 344 | 1.20 | 32.0% | 371.9 | 7/7 | 1.00 | 0.51 | 0.32 | 5 | 13.8% | 0.54 | 0.49 | 19.2% | 12.3% | 10.2% | 26.7%/18.8% | 2.8 (interpolated) | pass | 0.197 (unverified) | 0.85 |
| 246 | `cfg_648d` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=20 | 906/0/254 | 1160 | 81.0% | 12.6% | 0.78 | -20.4% | 405 | 1.21 | 92.2% | 544.4 | 8/8 | 1.00 | 0.73 | 0.06 | 4 | 40.0% | 0.51 | 0.61 | 58.4% | 47.7% | 61.2% | 69.9%/49.3% | 3.8 (interpolated) | pass | 0.175 (unverified) | 0.83 |
| 247 | `cfg_5c3d` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=55, direction=both, hold=overnight, stop=3.0, adx_filter=off | 618/0/178 | 796 | 80.5% | 12.5% | 0.75 | -19.4% | 294 | 1.21 | 99.1% | 371.0 | 7/7 | 1.00 | 0.68 | 0.07 | 4 | 47.7% | 0.41 | 0.67 | 70.0% | 56.6% | 72.7% | 72.7%/42.8% | 5.3 (interpolated) | pass | 0.159 (unverified) | 0.96 |
| 248 | `cfg_3101` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=off | 120/0/269 | 389 | 70.1% | 11.2% | 0.78 | -12.7% | 387 | 1.40 | 64.5% | 180.7 | 5/5 | 1.00 | 0.68 | 0.10 | 4 | 26.2% | 0.57 | 0.87 | 66.4% | 58.3% | 48.3% | 61.4%/44.4% | 9.0 (interpolated) | pass | 0.168 (unverified) | 0.46 |
| 249 | `cfg_be0d` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=off | 251/357/658 | 1266 | 32.7% | 5.8% | 0.89 | -12.8% | 899 | 1.20 | 29.4% | 581.5 | 5/5 | 1.00 | 0.57 | 0.32 | 3 | 7.3% | 0.78 | 0.38 | 20.7% | 7.1% | 22.0% | 29.5%/20.9% | 2.4 (interpolated) | pass | 0.234 (unverified) | 0.78 |
| 250 | `cfg_09da` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=89, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 194/0/88 | 282 | 49.9% | 8.4% | 0.81 | -8.0% | 225 | 1.38 | 51.0% | 131.3 | 8/8 | 1.00 | 0.77 | 0.04 | 4 | 24.0% | 0.46 | 0.59 | 47.6% | 44.0% | 46.2% | 45.4%/34.1% | 9.5 (interpolated) | pass | 0.187 (unverified) | 0.83 |
| 251 | `cfg_a488` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=55, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 367/0/167 | 534 | 33.1% | 5.9% | 0.76 | -8.3% | 334 | 1.26 | 31.7% | 248.4 | 7/7 | 1.00 | 0.57 | 0.18 | 4 | 14.8% | 0.50 | 0.66 | 23.7% | 18.1% | 22.3% | 28.6%/19.1% | 4.3 (interpolated) | pass | 0.158 (unverified) | 1.10 |
| 252 | `cfg_59f7` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 278/0/504 | 782 | 48.0% | 8.2% | 0.88 | -9.8% | 196 | 1.27 | 36.0% | 366.0 | 7/7 | 1.00 | 0.69 | 0.19 | 4 | 24.6% | 0.44 | 0.61 | 40.4% | 31.4% | 25.7% | 42.5%/31.7% | 4.0 (interpolated) | pass | 0.231 (unverified) | 0.55 |
| 253 | `cfg_aa4d` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=20 | 40/263/247 | 550 | 33.0% | 5.9% | 0.98 | -6.4% | 487 | 1.31 | 21.4% | 253.3 | 7/7 | 1.00 | 0.60 | 0.38 | 4 | 12.0% | 0.64 | 0.44 | 26.7% | 20.9% | 17.2% | 28.3%/20.3% | 4.2 (interpolated) | pass | 0.294 (unverified) | 0.69 |
| 254 | `cfg_38e4` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 552/0/683 | 1235 | 69.1% | 11.1% | 0.78 | -15.3% | 494 | 1.25 | 72.2% | 565.4 | 7/7 | 1.00 | 0.70 | 0.08 | 4 | 33.3% | 0.52 | 0.62 | 56.1% | 36.8% | 23.3% | 57.8%/45.8% | 3.7 (interpolated) | pass | 0.168 (unverified) | 1.16 |
| 255 | `cfg_a0eb` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=off | 317/0/404 | 721 | 93.4% | 14.1% | 0.91 | -11.3% | 290 | 1.31 | 79.5% | 338.0 | 6/6 | 1.00 | 0.60 | 0.30 | 4 | 45.4% | 0.35 | 0.65 | 79.6% | 71.8% | 57.2% | 87.0%/65.9% | 6.4 (interpolated) | pass | 0.250 (unverified) | 0.56 |
| 256 | `cfg_3185` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=34, direction=both, hold=overnight, stop=1.5, adx_filter=off | 492/0/657 | 1149 | 72.5% | 11.5% | 0.77 | -16.0% | 419 | 1.18 | 78.0% | 532.9 | 5/5 | 1.00 | 0.64 | 0.13 | 5 | 28.6% | 0.61 | 0.68 | 61.7% | 41.3% | 43.8% | 67.1%/52.4% | 4.0 (interpolated) | pass | 0.166 (unverified) | 0.98 |
| 257 | `cfg_e702` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=34, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 434/0/210 | 644 | 33.6% | 6.0% | 0.89 | -7.3% | 214 | 1.27 | 23.6% | 297.0 | 5/5 | 1.00 | 0.66 | 0.22 | 5 | 23.6% | 0.28 | 0.55 | 27.5% | 20.9% | 27.0% | 30.7%/22.8% | 3.8 (interpolated) | pass | 0.237 (unverified) | 1.06 |
| 258 | `cfg_a9b8` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=20 | 1425/0/0 | 1425 | 77.9% | 12.2% | 0.75 | -18.0% | 218 | 1.21 | 97.0% | 657.4 | 6/6 | 1.00 | 0.61 | 0.14 | 4 | 37.7% | 0.52 | 0.58 | 50.2% | 32.0% | 76.3% | 62.5%/39.8% | 3.3 (interpolated) | pass | 0.157 (unverified) | 1.12 |
| 259 | `cfg_eb18` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=89, direction=long, hold=overnight, stop=none, adx_filter=30 | 430/0/0 | 430 | 45.0% | 7.7% | 0.79 | -7.6% | 125 | 1.27 | 40.1% | 201.1 | 6/6 | 1.00 | 0.60 | 0.19 | 5 | 31.4% | 0.27 | 0.65 | 40.6% | 32.8% | 43.3% | 37.2%/27.1% | 6.0 (interpolated) | pass | 0.175 (unverified) | 0.90 |
| 260 | `cfg_4059` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=20 | 80/312/530 | 922 | 26.6% | 4.8% | 0.83 | -5.8% | 311 | 1.20 | 23.5% | 428.1 | 7/7 | 1.00 | 0.69 | 0.14 | 5 | 12.4% | 0.53 | 0.54 | 17.5% | 8.7% | 9.8% | 25.4%/17.8% | 2.6 (interpolated) | pass | 0.189 (unverified) | 0.82 |
| 261 | `cfg_eadd` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=55, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 316/0/183 | 499 | 36.2% | 6.4% | 0.80 | -5.8% | 203 | 1.28 | 32.2% | 232.0 | 7/7 | 1.00 | 0.68 | 0.12 | 5 | 21.7% | 0.37 | 0.69 | 32.5% | 26.4% | 25.7% | 34.1%/23.7% | 4.8 (interpolated) | pass | 0.179 (unverified) | 0.94 |
| 262 | `cfg_c0eb` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=20 | 52/269/467 | 788 | 26.1% | 4.7% | 0.86 | -6.7% | 539 | 1.23 | 20.8% | 364.0 | 6/6 | 1.00 | 0.72 | 0.14 | 4 | 12.3% | 0.53 | 0.53 | 18.6% | 11.6% | 4.8% | 22.7%/16.5% | 2.8 (interpolated) | pass | 0.204 (unverified) | 0.69 |
| 263 | `cfg_ea5b` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=34, direction=long, hold=session, stop=3.0, adx_filter=off | 437/647/168 | 1252 | 42.3% | 7.3% | 0.82 | -7.4% | 309 | 1.16 | 52.9% | 579.0 | 6/6 | 1.00 | 0.60 | 0.21 | 4 | 26.2% | 0.38 | 0.48 | 28.1% | 15.1% | 22.4% | 38.5%/25.3% | 2.7 (interpolated) | pass | 0.189 (unverified) | 1.12 |
| 264 | `cfg_b9d3` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=off | 377/383/620 | 1380 | 36.9% | 6.5% | 0.90 | -8.4% | 338 | 1.19 | 30.7% | 640.2 | 6/6 | 1.00 | 0.69 | 0.21 | 5 | 13.5% | 0.63 | 0.45 | 20.1% | 8.8% | 26.0% | 32.6%/26.2% | 2.4 (interpolated) | pass | 0.240 (unverified) | 1.07 |
| 265 | `cfg_d292` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=long, hold=session, stop=1.5, adx_filter=20 | 29/162/253 | 444 | 20.1% | 3.7% | 0.91 | -9.2% | 874 | 1.35 | 11.8% | 203.0 | 6/6 | 1.00 | 0.76 | 0.15 | 3 | 6.6% | 0.67 | 0.55 | 16.0% | 12.9% | 13.8% | 17.3%/12.5% | 3.6 (interpolated) | pass | 0.235 (unverified) | 0.47 |
| 266 | `cfg_c75a` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 415/611/1211 | 2237 | 42.1% | 7.3% | 0.77 | -16.5% | 944 | 1.12 | 49.1% | 1034.9 | 6/6 | 1.00 | 0.65 | 0.13 | 3 | 13.1% | 0.69 | 0.46 | 20.5% | -1.6% | 35.9% | 43.5%/31.8% | 2.0 (interpolated) | pass | 0.168 (unverified) | 1.38 |
| 267 | `cfg_1b62` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=34, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 459/0/475 | 934 | 64.2% | 10.4% | 0.78 | -17.1% | 324 | 1.20 | 71.0% | 432.4 | 6/6 | 1.00 | 0.67 | 0.10 | 4 | 35.6% | 0.45 | 0.68 | 50.7% | 41.2% | 30.2% | 61.8%/42.3% | 4.1 (interpolated) | pass | 0.168 (unverified) | 0.82 |
| 268 | `cfg_56a6` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=off | 754/0/727 | 1481 | 86.0% | 13.2% | 0.83 | -25.9% | 415 | 1.26 | 82.5% | 682.6 | 6/6 | 1.00 | 0.68 | 0.16 | 4 | 32.5% | 0.62 | 0.52 | 53.7% | 37.4% | 46.7% | 70.5%/48.5% | 3.3 (interpolated) | pass | 0.206 (unverified) | 0.89 |
| 269 | `cfg_97ab` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=89, direction=both, hold=overnight, stop=3.0, adx_filter=off | 1131/0/414 | 1545 | 87.8% | 13.4% | 0.82 | -17.1% | 301 | 1.15 | 96.1% | 728.9 | 7/7 | 1.00 | 0.81 | 0.01 | 4 | 28.4% | 0.53 | 0.66 | 64.5% | 45.2% | 67.3% | 74.6%/56.7% | 3.5 (interpolated) | pass | 0.197 (unverified) | 0.52 |
| 270 | `cfg_a7b2` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=off | 259/0/315 | 574 | 52.1% | 8.8% | 0.82 | -11.0% | 235 | 1.29 | 44.9% | 265.6 | 5/5 | 1.00 | 0.81 | 0.02 | 4 | 34.2% | 0.34 | 0.55 | 46.5% | 38.1% | 19.1% | 47.1%/33.0% | 5.3 (interpolated) | pass | 0.202 (unverified) | 1.02 |
| 271 | `cfg_21c1` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=377, direction=long, hold=session, stop=1.5, adx_filter=20 | 47/193/289 | 529 | 19.2% | 3.6% | 0.83 | -9.9% | 937 | 1.28 | 14.3% | 242.8 | 6/6 | 1.00 | 0.54 | 0.29 | 3 | 4.2% | 0.78 | 0.62 | 15.0% | 10.4% | 14.4% | 16.4%/12.6% | 3.0 (interpolated) | pass | 0.182 (unverified) | 0.18 |
| 272 | `cfg_d3e3` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=89, direction=both, hold=overnight, stop=none, adx_filter=20 | 1296/0/0 | 1296 | 76.8% | 12.1% | 0.76 | -15.6% | 368 | 1.14 | 94.9% | 613.4 | 7/7 | 1.00 | 0.81 | -0.05 | 3 | 21.8% | 0.59 | 0.76 | 62.5% | 44.7% | 65.2% | 71.1%/44.9% | 3.7 (interpolated) | pass | 0.161 (unverified) | 0.35 |
| 273 | `cfg_81c7` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=55, direction=long, hold=session, stop=1.5, adx_filter=off | 90/356/307 | 753 | 30.3% | 5.4% | 0.86 | -10.1% | 457 | 1.22 | 28.1% | 348.2 | 6/6 | 1.00 | 0.57 | 0.29 | 4 | 13.2% | 0.56 | 0.43 | 20.2% | 14.1% | 7.0% | 25.5%/18.2% | 3.0 (interpolated) | pass | 0.218 (unverified) | 1.03 |
| 274 | `cfg_5f42` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=144, direction=long, hold=session, stop=3.0, adx_filter=off | 135/430/131 | 696 | 26.0% | 4.7% | 0.75 | -6.5% | 249 | 1.19 | 34.0% | 321.6 | 7/7 | 1.00 | 0.50 | 0.25 | 4 | 13.0% | 0.50 | 0.54 | 18.1% | 11.8% | 6.2% | 20.2%/11.5% | 2.9 (interpolated) | pass | 0.150 (unverified) | 0.69 |
| 275 | `cfg_bb43` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=long, hold=session, stop=3.0, adx_filter=20 | 276/465/278 | 1019 | 36.6% | 6.4% | 0.90 | -6.2% | 343 | 1.19 | 37.1% | 472.3 | 8/8 | 1.00 | 0.60 | 0.30 | 4 | 15.8% | 0.57 | 0.44 | 25.9% | 15.1% | 17.8% | 33.9%/23.7% | 2.8 (interpolated) | pass | 0.242 (unverified) | 0.99 |
| 276 | `cfg_0703` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 197/0/392 | 589 | 40.6% | 7.1% | 0.81 | -8.7% | 158 | 1.30 | 36.9% | 273.0 | 7/7 | 1.00 | 0.68 | 0.13 | 5 | 22.6% | 0.41 | 0.66 | 30.9% | 26.6% | 28.1% | 33.9%/23.8% | 4.3 (interpolated) | pass | 0.185 (unverified) | 0.75 |
| 277 | `cfg_f05b` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=20 | 323/358/498 | 1179 | 31.6% | 5.7% | 0.88 | -10.2% | 873 | 1.21 | 28.0% | 538.6 | 7/7 | 1.00 | 0.54 | 0.34 | 3 | 5.4% | 0.83 | 0.47 | 18.5% | 8.8% | 15.8% | 26.3%/19.8% | 2.4 (interpolated) | pass | 0.225 (unverified) | 0.98 |
| 278 | `cfg_faf1` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=20 | 56/240/208 | 504 | 26.5% | 4.8% | 0.89 | -6.6% | 499 | 1.26 | 19.6% | 232.4 | 6/6 | 1.00 | 0.55 | 0.33 | 4 | 10.7% | 0.60 | 0.42 | 20.2% | 15.4% | 13.3% | 22.6%/16.3% | 3.7 (interpolated) | pass | 0.231 (unverified) | 0.69 |
| 279 | `cfg_502c` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=144, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 257/0/231 | 488 | 50.1% | 8.5% | 0.83 | -12.0% | 244 | 1.29 | 47.2% | 226.7 | 8/8 | 1.00 | 0.75 | 0.08 | 5 | 32.5% | 0.32 | 0.57 | 44.5% | 36.4% | 38.0% | 45.7%/31.1% | 6.1 (interpolated) | pass | 0.201 (unverified) | 0.78 |
| 280 | `cfg_3dbb` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=144, direction=long, hold=overnight, stop=3.0, adx_filter=off | 310/0/238 | 548 | 53.7% | 9.0% | 0.82 | -13.9% | 232 | 1.29 | 50.7% | 254.5 | 7/7 | 1.00 | 0.67 | 0.16 | 5 | 33.5% | 0.33 | 0.53 | 48.0% | 46.0% | 43.8% | 51.0%/34.1% | 5.9 (interpolated) | pass | 0.200 (unverified) | 0.80 |
| 281 | `cfg_5f18` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=20 | 876/0/0 | 876 | 85.8% | 13.2% | 0.78 | -15.4% | 188 | 1.23 | 97.6% | 403.8 | 7/7 | 1.00 | 0.66 | 0.13 | 5 | 39.1% | 0.43 | 0.63 | 69.0% | 52.5% | 75.3% | 72.7%/45.3% | 5.2 (interpolated) | pass | 0.171 (unverified) | 0.98 |
| 282 | `cfg_3452` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=34, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 274/0/200 | 474 | 37.3% | 6.5% | 0.79 | -5.7% | 186 | 1.28 | 31.4% | 219.3 | 5/5 | 1.00 | 0.64 | 0.16 | 5 | 24.6% | 0.31 | 0.70 | 32.9% | 27.7% | 23.1% | 34.3%/24.4% | 5.0 (interpolated) | pass | 0.174 (unverified) | 0.94 |
| 283 | `cfg_f2ea` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=off | 536/0/1009 | 1545 | 69.4% | 11.1% | 0.77 | -15.9% | 493 | 1.17 | 71.9% | 724.3 | 6/6 | 1.00 | 0.75 | 0.02 | 3 | 37.9% | 0.45 | 0.76 | 44.8% | 28.7% | 50.4% | 59.2%/38.7% | 3.0 (interpolated) | pass | 0.166 (unverified) | 0.57 |
| 284 | `cfg_7b8f` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=20 | 380/340/524 | 1244 | 29.5% | 5.3% | 0.83 | -8.5% | 963 | 1.19 | 27.6% | 571.0 | 6/6 | 1.00 | 0.53 | 0.29 | 3 | 3.2% | 0.89 | 0.51 | 16.9% | 6.4% | 13.0% | 26.5%/19.5% | 2.3 (interpolated) | pass | 0.188 (unverified) | 1.04 |
| 285 | `cfg_bd81` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=89, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 304/0/273 | 577 | 44.3% | 7.6% | 0.77 | -9.2% | 192 | 1.23 | 42.3% | 272.8 | 7/7 | 1.00 | 0.61 | 0.16 | 4 | 26.5% | 0.36 | 0.68 | 34.5% | 28.2% | 34.6% | 37.3%/25.3% | 4.7 (interpolated) | pass | 0.165 (unverified) | 0.51 |
| 286 | `cfg_c281` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 145/0/438 | 583 | 52.6% | 8.8% | 0.80 | -12.7% | 447 | 1.36 | 47.3% | 271.5 | 6/6 | 1.00 | 0.58 | 0.22 | 4 | 18.0% | 0.66 | 0.69 | 45.4% | 39.3% | 32.9% | 45.6%/29.2% | 5.3 (interpolated) | pass | 0.180 (unverified) | 1.17 |
| 287 | `cfg_a964` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=20 | 112/266/216 | 594 | 26.9% | 4.9% | 0.85 | -7.6% | 430 | 1.23 | 21.9% | 271.8 | 6/6 | 1.00 | 0.60 | 0.24 | 5 | 8.3% | 0.69 | 0.42 | 19.3% | 14.5% | 16.0% | 23.9%/13.9% | 3.5 (interpolated) | pass | 0.205 (unverified) | 0.82 |
| 288 | `cfg_79c9` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 202/0/595 | 797 | 48.5% | 8.2% | 0.77 | -14.0% | 522 | 1.27 | 44.7% | 363.5 | 5/5 | 1.00 | 0.54 | 0.23 | 4 | 9.1% | 0.81 | 0.79 | 36.3% | 30.2% | 62.3% | 44.6%/30.2% | 4.0 (interpolated) | pass | 0.161 (unverified) | 1.21 |
| 289 | `cfg_0026` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=144, direction=both, hold=overnight, stop=3.0, adx_filter=30 | 908/0/286 | 1194 | 62.3% | 10.2% | 0.76 | -13.1% | 283 | 1.20 | 70.8% | 555.3 | 6/6 | 1.00 | 0.68 | 0.08 | 4 | 29.9% | 0.52 | 0.72 | 48.2% | 30.4% | 53.2% | 55.9%/29.8% | 3.5 (interpolated) | pass | 0.157 (unverified) | 1.14 |
| 290 | `cfg_7985` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=long, hold=session, stop=3.0, adx_filter=off | 137/406/310 | 853 | 31.3% | 5.6% | 0.81 | -4.6% | 206 | 1.19 | 32.4% | 399.4 | 6/6 | 1.00 | 0.47 | 0.34 | 5 | 17.3% | 0.41 | 0.48 | 22.6% | 11.5% | 10.2% | 28.4%/18.2% | 2.9 (interpolated) | pass | 0.183 (unverified) | 1.04 |
| 291 | `cfg_df5b` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=off | 45/211/402 | 658 | 21.9% | 4.0% | 0.80 | -10.2% | 937 | 1.24 | 16.8% | 303.6 | 6/6 | 1.00 | 0.62 | 0.19 | 3 | 5.9% | 0.73 | 0.59 | 15.7% | 9.0% | 11.9% | 17.9%/12.8% | 2.8 (interpolated) | pass | 0.167 (unverified) | 0.86 |
| 292 | `cfg_da63` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=89, direction=both, hold=session, stop=1.5, adx_filter=off | 125/499/487 | 1111 | 35.8% | 6.3% | 0.85 | -8.1% | 730 | 1.16 | 40.1% | 515.6 | 6/6 | 1.00 | 0.42 | 0.43 | 3 | 10.7% | 0.70 | 0.38 | 22.5% | 14.3% | 13.1% | 32.9%/23.3% | 2.7 (interpolated) | pass | 0.209 (unverified) | 0.85 |
| 293 | `cfg_51a8` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=off | 1075/0/956 | 2031 | 74.4% | 11.8% | 0.76 | -21.9% | 588 | 1.17 | 84.7% | 945.2 | 6/6 | 0.83 | 0.55 | 0.21 | 3 | 22.0% | 0.70 | 0.70 | 45.5% | 23.6% | 57.5% | 66.6%/43.0% | 2.7 (interpolated) | pass | 0.160 (unverified) | 0.75 |
| 294 | `cfg_b12d` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 73/0/109 | 182 | 28.5% | 5.2% | 0.78 | -6.2% | 309 | 1.55 | 22.0% | 84.6 | 6/6 | 1.00 | 0.59 | 0.19 | 4 | 17.0% | 0.38 | 0.91 | 26.8% | 23.4% | 30.0% | 24.6%/16.3% | 8.8 (interpolated) | pass | 0.161 (unverified) | 0.69 |
| 295 | `cfg_b7bd` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=30 | 47/291/518 | 856 | 27.6% | 5.0% | 0.81 | -11.2% | 1015 | 1.22 | 23.5% | 393.8 | 6/6 | 1.00 | 0.54 | 0.27 | 4 | 1.8% | 0.94 | 0.46 | 17.2% | 10.5% | 31.3% | 24.0%/15.6% | 2.7 (interpolated) | pass | 0.177 (unverified) | 1.26 |
| 296 | `cfg_67c1` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=20 | 110/251/408 | 769 | 23.1% | 4.3% | 0.80 | -6.9% | 633 | 1.23 | 20.0% | 353.5 | 7/7 | 1.00 | 0.53 | 0.27 | 3 | 5.5% | 0.76 | 0.57 | 15.4% | 8.5% | 7.7% | 20.0%/13.9% | 2.6 (interpolated) | pass | 0.172 (unverified) | 0.86 |
| 297 | `cfg_88bc` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 329/0/846 | 1175 | 67.4% | 10.9% | 0.84 | -12.6% | 407 | 1.20 | 53.8% | 551.4 | 6/6 | 0.83 | 0.53 | 0.30 | 4 | 39.1% | 0.39 | 0.68 | 52.2% | 37.4% | 32.1% | 61.0%/39.8% | 3.7 (interpolated) | pass | 0.198 (unverified) | 0.63 |
| 298 | `cfg_6e4f` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=34, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 340/0/451 | 791 | 71.6% | 11.4% | 0.84 | -12.4% | 307 | 1.25 | 67.0% | 368.8 | 6/6 | 1.00 | 0.77 | 0.08 | 4 | 37.5% | 0.48 | 0.64 | 58.9% | 47.8% | 41.2% | 61.9%/43.6% | 5.2 (interpolated) | pass | 0.207 (unverified) | 1.02 |
| 299 | `cfg_3306` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=20 | 381/450/805 | 1636 | 37.5% | 6.6% | 0.78 | -15.6% | 751 | 1.15 | 38.2% | 750.0 | 7/7 | 1.00 | 0.71 | 0.07 | 3 | 11.7% | 0.69 | 0.44 | 19.1% | 2.2% | -6.1% | 33.0%/23.8% | 2.1 (interpolated) | pass | 0.164 (unverified) | 1.28 |
| 300 | `cfg_5d3b` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=20 | 40/196/327 | 563 | 20.2% | 3.8% | 0.82 | -6.3% | 596 | 1.27 | 15.9% | 259.4 | 7/7 | 1.00 | 0.58 | 0.25 | 5 | 6.5% | 0.68 | 0.58 | 13.5% | 9.4% | 5.7% | 18.2%/12.7% | 2.8 (interpolated) | pass | 0.183 (unverified) | 0.95 |
| 301 | `cfg_e671` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 316/0/539 | 855 | 36.2% | 6.4% | 0.78 | -7.2% | 253 | 1.22 | 30.5% | 395.3 | 7/7 | 1.00 | 0.62 | 0.16 | 5 | 25.0% | 0.29 | 0.69 | 27.9% | 16.5% | 8.4% | 33.7%/25.9% | 3.2 (interpolated) | pass | 0.161 (unverified) | 0.28 |
| 302 | `cfg_67b1` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=off | 186/348/627 | 1161 | 33.6% | 6.0% | 0.87 | -9.1% | 481 | 1.20 | 27.6% | 536.6 | 6/6 | 1.00 | 0.70 | 0.17 | 4 | 19.1% | 0.39 | 0.47 | 20.4% | 10.1% | 9.9% | 30.8%/21.6% | 2.5 (interpolated) | pass | 0.216 (unverified) | 1.22 |
| 303 | `cfg_a1e3` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=20 | 81/291/543 | 915 | 28.4% | 5.1% | 0.85 | -6.5% | 393 | 1.21 | 22.3% | 425.2 | 7/7 | 0.86 | 0.60 | 0.26 | 5 | 15.4% | 0.46 | 0.57 | 17.8% | 8.9% | -1.2% | 24.1%/18.1% | 2.6 (interpolated) | pass | 0.200 (unverified) | 0.63 |
| 304 | `cfg_a025` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=both, hold=session, stop=3.0, adx_filter=20 | 633/807/497 | 1937 | 52.8% | 8.9% | 0.83 | -16.4% | 799 | 1.12 | 65.4% | 904.1 | 8/8 | 1.00 | 0.51 | 0.31 | 3 | 22.2% | 0.58 | 0.35 | 32.7% | 10.6% | 35.9% | 56.2%/36.5% | 2.4 (interpolated) | pass | 0.200 (unverified) | 1.23 |
| 305 | `cfg_c325` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 259/549/1096 | 1904 | 37.3% | 6.5% | 0.75 | -11.7% | 519 | 1.12 | 44.2% | 881.4 | 6/6 | 1.00 | 0.43 | 0.32 | 3 | 11.2% | 0.70 | 0.44 | 15.4% | -0.1% | 15.2% | 37.5%/26.6% | 2.0 (interpolated) | pass | 0.152 (unverified) | 0.97 |
| 306 | `cfg_cbd5` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 559/508/891 | 1958 | 41.9% | 7.2% | 0.79 | -16.9% | 510 | 1.15 | 43.0% | 904.0 | 6/6 | 1.00 | 0.63 | 0.17 | 4 | 12.3% | 0.71 | 0.40 | 20.4% | 1.7% | -6.6% | 37.4%/27.4% | 2.1 (interpolated) | pass | 0.183 (unverified) | 1.31 |
| 307 | `cfg_b99e` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=off | 103/308/571 | 982 | 27.4% | 5.0% | 0.80 | -8.0% | 455 | 1.19 | 24.6% | 454.8 | 6/6 | 1.00 | 0.51 | 0.29 | 5 | 14.9% | 0.46 | 0.51 | 16.0% | 8.7% | 11.9% | 24.5%/16.3% | 2.5 (interpolated) | pass | 0.170 (unverified) | 0.58 |
| 308 | `cfg_8b01` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=both, hold=session, stop=3.0, adx_filter=off | 329/725/567 | 1621 | 51.4% | 8.7% | 0.82 | -15.9% | 739 | 1.13 | 59.4% | 758.7 | 6/6 | 1.00 | 0.60 | 0.22 | 3 | 23.4% | 0.54 | 0.34 | 30.1% | 16.4% | 33.3% | 50.3%/34.5% | 2.6 (interpolated) | pass | 0.207 (unverified) | 0.92 |
| 309 | `cfg_6689` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=off | 61/310/540 | 911 | 28.4% | 5.1% | 0.85 | -6.5% | 481 | 1.21 | 23.4% | 419.3 | 5/5 | 1.00 | 0.71 | 0.14 | 5 | 18.6% | 0.35 | 0.52 | 19.0% | 11.0% | 6.4% | 25.4%/17.7% | 2.6 (interpolated) | pass | 0.202 (unverified) | 0.77 |
| 310 | `cfg_c9d8` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=long, hold=session, stop=1.5, adx_filter=30 | 16/134/200 | 350 | 14.2% | 2.7% | 0.76 | -5.8% | 539 | 1.32 | 10.2% | 159.3 | 5/5 | 1.00 | 0.59 | 0.17 | 4 | 4.5% | 0.68 | 0.78 | 11.1% | 8.0% | 12.1% | 13.4%/10.2% | 3.4 (interpolated) | pass | 0.134 (unverified) | 0.99 |
| 311 | `cfg_9956` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=34, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 236/0/409 | 645 | 58.6% | 9.7% | 0.75 | -17.0% | 372 | 1.25 | 65.0% | 301.5 | 6/6 | 1.00 | 0.74 | 0.01 | 4 | 22.2% | 0.62 | 0.65 | 49.0% | 40.9% | 25.0% | 54.1%/36.1% | 5.2 (interpolated) | pass | 0.155 (unverified) | 1.16 |
| 312 | `cfg_2d44` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 116/0/112 | 228 | 28.8% | 5.2% | 0.76 | -5.6% | 291 | 1.47 | 25.4% | 105.7 | 5/5 | 1.00 | 0.56 | 0.21 | 4 | 14.3% | 0.48 | 0.94 | 26.7% | 22.4% | 26.3% | 24.8%/16.1% | 7.5 (interpolated) | pass | 0.151 (unverified) | 0.37 |
| 313 | `cfg_c679` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=20 | 77/274/494 | 845 | 24.9% | 4.6% | 0.80 | -5.4% | 481 | 1.21 | 20.7% | 390.2 | 6/6 | 0.83 | 0.40 | 0.40 | 5 | 9.0% | 0.64 | 0.58 | 14.7% | 8.5% | -2.8% | 21.3%/14.7% | 2.5 (interpolated) | pass | 0.168 (unverified) | 1.20 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 3.1% / 0.55 / 97 | 1.5% / 0.26 / 102 | 25.3% / 1.71 / 98 | 20.0% / 2.81 / 96 | 10.1% / 0.90 / 96 |
| 2 | 4.3% / 0.74 / 80 | 3.2% / 0.51 / 88 | 12.7% / 1.00 / 82 | 23.2% / 3.12 / 78 | 4.1% / 0.45 / 78 |
| 3 | 6.1% / 0.83 / 77 | 11.6% / 1.50 / 76 | 30.3% / 1.84 / 84 | 14.0% / 1.88 / 84 | 3.1% / 0.30 / 76 |
| 4 | 5.8% / 0.88 / 64 | 12.6% / 1.57 / 81 | 18.1% / 1.17 / 68 | 14.8% / 1.97 / 60 | 6.3% / 0.54 / 75 |
| 5 | 4.8% / 0.69 / 77 | 13.6% / 1.72 / 78 | 22.2% / 1.42 / 69 | 19.8% / 2.56 / 74 | 8.0% / 0.69 / 73 |
| 6 | 5.8% / 0.74 / 69 | 6.7% / 0.89 / 80 | 34.3% / 2.16 / 84 | 19.4% / 2.34 / 76 | 2.0% / 0.22 / 72 |
| 7 | 6.2% / 0.84 / 90 | 9.6% / 1.28 / 87 | 25.9% / 1.61 / 95 | 15.5% / 2.05 / 87 | 4.9% / 0.43 / 82 |
| 8 | 9.6% / 1.38 / 114 | 6.0% / 0.90 / 118 | 11.3% / 0.69 / 115 | 13.8% / 1.87 / 113 | 10.6% / 0.90 / 107 |
| 9 | 7.4% / 1.28 / 77 | 4.0% / 0.70 / 78 | 19.8% / 1.43 / 69 | 12.4% / 1.91 / 74 | 4.7% / 0.50 / 73 |
| 10 | 5.6% / 0.81 / 97 | 8.4% / 1.03 / 102 | 22.2% / 1.37 / 98 | 18.6% / 2.31 / 96 | 7.5% / 0.63 / 96 |
| 11 | 6.5% / 0.92 / 80 | 9.6% / 1.21 / 88 | 18.1% / 1.19 / 82 | 23.0% / 2.72 / 78 | 8.3% / 0.72 / 78 |
| 12 | -0.0% / 0.03 / 79 | 15.0% / 1.76 / 76 | 30.3% / 1.75 / 54 | 16.3% / 2.00 / 66 | 0.4% / 0.10 / 70 |
| 13 | 4.5% / 0.65 / 93 | 11.6% / 1.44 / 91 | 24.3% / 1.47 / 84 | 18.2% / 2.33 / 83 | 5.7% / 0.48 / 83 |
| 14 | 8.3% / 1.16 / 111 | 8.0% / 0.99 / 124 | 22.9% / 1.39 / 125 | 19.1% / 2.30 / 112 | 5.3% / 0.46 / 114 |
| 15 | 1.0% / 0.16 / 65 | 14.7% / 1.71 / 57 | 30.2% / 1.78 / 47 | 14.5% / 1.77 / 57 | -0.1% / 0.06 / 61 |
| 16 | 0.4% / 0.09 / 72 | 8.2% / 1.04 / 68 | 40.3% / 2.21 / 54 | 14.4% / 1.80 / 60 | 1.9% / 0.21 / 65 |
| 17 | 3.7% / 0.64 / 93 | 1.7% / 0.31 / 91 | 32.5% / 2.20 / 84 | 13.0% / 1.97 / 83 | 0.1% / 0.06 / 83 |
| 18 | -2.0% / -0.40 / 149 | 4.1% / 1.04 / 183 | 2.3% / 0.33 / 184 | 13.6% / 2.97 / 184 | 19.1% / 2.28 / 172 |
| 19 | -3.2% / -0.38 / 79 | 16.0% / 1.87 / 56 | 26.9% / 1.59 / 59 | 9.3% / 1.12 / 67 | -1.0% / -0.02 / 59 |
| 20 | 1.3% / 0.19 / 82 | 12.6% / 1.44 / 69 | 27.2% / 1.61 / 59 | 15.5% / 1.84 / 64 | 5.1% / 0.43 / 68 |
| 21 | 3.3% / 0.51 / 65 | 15.8% / 1.98 / 69 | 18.1% / 1.24 / 57 | 16.4% / 2.20 / 62 | 3.6% / 0.35 / 65 |
| 22 | 10.1% / 1.44 / 111 | 4.4% / 0.63 / 124 | 17.2% / 1.19 / 125 | 21.7% / 2.83 / 112 | 7.2% / 0.65 / 114 |
| 23 | 6.8% / 1.05 / 56 | 9.0% / 1.17 / 62 | 28.0% / 1.81 / 59 | 16.8% / 2.11 / 53 | 5.0% / 0.45 / 79 |
| 24 | 9.5% / 1.56 / 55 | 2.5% / 0.44 / 67 | 20.1% / 1.52 / 67 | 15.9% / 2.22 / 64 | 1.0% / 0.15 / 57 |
| 25 | 7.3% / 0.96 / 106 | 10.4% / 1.26 / 123 | 17.1% / 1.03 / 127 | 20.8% / 2.34 / 102 | 4.7% / 0.40 / 117 |
| 26 | 5.9% / 0.82 / 76 | 10.6% / 1.39 / 76 | 17.8% / 1.19 / 95 | 17.7% / 2.27 / 73 | 4.6% / 0.41 / 74 |
| 27 | 7.1% / 0.88 / 252 | -1.7% / -0.31 / 279 | 6.0% / 0.55 / 252 | 12.5% / 2.21 / 266 | 34.9% / 3.16 / 276 |
| 28 | 5.8% / 0.83 / 88 | 7.0% / 0.93 / 89 | 17.0% / 1.14 / 107 | 16.8% / 2.25 / 86 | 5.2% / 0.47 / 85 |
| 29 | 5.5% / 0.73 / 87 | 2.4% / 0.34 / 98 | 33.0% / 2.10 / 96 | 19.7% / 2.42 / 90 | -0.0% / 0.06 / 87 |
| 30 | 6.7% / 0.94 / 77 | 8.5% / 1.09 / 84 | 15.1% / 0.91 / 84 | 19.6% / 2.36 / 73 | 8.1% / 0.67 / 80 |
| 31 | 0.5% / 0.10 / 94 | 5.5% / 0.71 / 102 | 17.8% / 1.03 / 102 | 20.2% / 2.47 / 95 | 12.0% / 0.99 / 90 |
| 32 | -2.0% / -0.23 / 68 | 16.0% / 1.87 / 47 | 27.8% / 1.65 / 47 | 10.7% / 1.30 / 53 | 2.6% / 0.27 / 47 |
| 33 | 1.9% / 0.23 / 199 | -6.0% / -0.75 / 203 | 29.8% / 1.29 / 200 | 14.8% / 1.53 / 202 | 31.0% / 1.82 / 195 |
| 34 | -5.4% / -0.99 / 212 | -0.4% / -0.07 / 207 | 8.3% / 1.05 / 166 | 14.1% / 2.67 / 217 | 22.7% / 2.38 / 209 |
| 35 | 3.7% / 0.55 / 48 | 1.7% / 0.28 / 45 | 33.9% / 2.05 / 39 | 14.8% / 2.05 / 50 | -1.8% / -0.10 / 50 |
| 36 | 15.0% / 1.26 / 228 | -5.9% / -0.71 / 236 | 12.6% / 0.60 / 230 | 7.9% / 0.89 / 227 | 42.3% / 2.32 / 214 |
| 37 | 3.6% / 0.50 / 82 | 10.4% / 1.25 / 84 | 24.0% / 1.42 / 79 | 16.1% / 1.95 / 72 | 0.0% / 0.07 / 87 |
| 38 | 7.4% / 1.18 / 38 | 16.1% / 2.00 / 49 | 23.4% / 1.50 / 49 | 9.5% / 1.42 / 45 | -8.0% / -0.78 / 59 |
| 39 | 3.5% / 0.54 / 81 | 6.6% / 0.84 / 76 | 18.7% / 1.24 / 74 | 25.3% / 3.01 / 65 | 2.9% / 0.29 / 91 |
| 40 | 7.4% / 1.17 / 88 | 7.3% / 1.07 / 100 | 11.6% / 0.80 / 90 | 20.3% / 2.85 / 86 | 10.2% / 0.90 / 88 |
| 41 | -3.4% / -0.83 / 127 | -1.2% / -0.30 / 127 | 10.1% / 1.34 / 126 | 8.7% / 1.93 / 141 | 23.2% / 2.70 / 152 |
| 42 | 5.1% / 0.68 / 136 | 6.5% / 0.80 / 154 | 13.3% / 0.82 / 158 | 20.3% / 2.41 / 124 | 8.4% / 0.67 / 140 |
| 43 | 7.1% / 0.94 / 92 | 10.6% / 1.29 / 103 | 16.4% / 1.00 / 103 | 19.4% / 2.27 / 80 | -0.7% / 0.02 / 102 |
| 44 | 6.0% / 0.81 / 66 | 3.6% / 0.49 / 76 | 19.2% / 1.32 / 79 | 17.3% / 2.24 / 69 | 2.1% / 0.23 / 65 |
| 45 | 3.3% / 0.47 / 48 | 11.6% / 1.39 / 45 | 27.5% / 1.67 / 39 | 11.2% / 1.41 / 50 | -0.2% / 0.05 / 50 |
| 46 | 3.5% / 0.46 / 81 | 12.1% / 1.38 / 76 | 27.6% / 1.57 / 74 | 17.7% / 2.16 / 65 | -1.6% / -0.05 / 91 |
| 47 | 1.2% / 0.22 / 66 | -3.9% / -0.59 / 76 | 17.5% / 1.28 / 79 | 18.4% / 2.61 / 69 | 8.9% / 0.82 / 65 |
| 48 | -2.1% / -0.28 / 35 | 18.9% / 2.43 / 25 | 28.2% / 1.70 / 28 | 10.2% / 1.20 / 45 | 0.7% / 0.12 / 32 |
| 49 | 8.0% / 1.10 / 110 | 5.7% / 0.79 / 111 | 14.3% / 1.07 / 150 | 15.7% / 2.23 / 109 | 7.2% / 0.64 / 108 |
| 50 | 3.3% / 0.47 / 48 | 8.7% / 1.10 / 45 | 28.9% / 1.72 / 39 | 12.0% / 1.60 / 50 | 0.6% / 0.11 / 50 |
| 51 | 10.4% / 0.74 / 159 | 3.3% / 0.36 / 155 | 40.3% / 1.45 / 110 | 8.5% / 0.80 / 135 | 22.4% / 1.16 / 137 |
| 52 | -2.0% / -0.27 / 40 | 17.3% / 2.20 / 36 | 25.9% / 1.64 / 34 | 10.0% / 1.19 / 49 | -1.3% / -0.06 / 39 |
| 53 | -2.1% / -0.32 / 55 | 9.3% / 1.51 / 56 | 16.9% / 1.44 / 46 | 5.9% / 0.96 / 52 | 3.4% / 0.37 / 51 |
| 54 | 10.8% / 0.76 / 133 | 4.6% / 0.47 / 118 | 45.5% / 1.54 / 94 | 4.2% / 0.44 / 115 | 21.4% / 1.12 / 118 |
| 55 | -1.4% / -0.22 / 20 | 16.9% / 2.44 / 16 | 23.8% / 1.72 / 19 | 4.9% / 0.70 / 33 | 1.0% / 0.15 / 20 |
| 56 | 2.6% / 0.37 / 64 | 10.3% / 1.23 / 56 | 24.4% / 1.50 / 48 | 12.6% / 1.59 / 57 | 4.6% / 0.41 / 53 |
| 57 | 8.9% / 0.69 / 188 | -5.9% / -0.57 / 205 | 14.3% / 0.66 / 203 | 12.1% / 1.19 / 191 | 37.0% / 2.05 / 180 |
| 58 | 2.0% / 0.33 / 72 | 12.5% / 1.58 / 74 | 16.9% / 1.15 / 60 | 14.0% / 1.91 / 68 | 4.2% / 0.38 / 67 |
| 59 | -1.6% / -0.26 / 23 | 16.4% / 2.35 / 23 | 22.7% / 1.64 / 21 | 5.8% / 0.81 / 35 | -0.4% / 0.01 / 23 |
| 60 | -3.7% / -0.76 / 71 | 2.9% / 0.55 / 69 | 16.0% / 1.25 / 80 | 10.9% / 1.88 / 70 | 9.9% / 0.99 / 69 |
| 61 | -1.2% / -0.13 / 49 | 16.1% / 2.11 / 44 | 33.3% / 1.95 / 42 | 8.2% / 1.19 / 41 | -3.6% / -0.25 / 51 |
| 62 | 3.6% / 0.56 / 39 | 4.4% / 0.72 / 38 | 31.7% / 1.91 / 36 | 9.6% / 1.51 / 38 | -3.8% / -0.32 / 45 |
| 63 | -0.0% / 0.01 / 54 | 2.7% / 0.54 / 59 | 16.2% / 1.39 / 58 | 10.6% / 1.97 / 60 | 9.7% / 0.93 / 58 |
| 64 | 10.5% / 0.74 / 232 | 0.5% / 0.10 / 210 | 44.4% / 1.54 / 180 | 5.8% / 0.57 / 194 | 24.7% / 1.26 / 188 |
| 65 | 1.6% / 0.24 / 93 | 2.7% / 0.40 / 84 | 30.7% / 1.80 / 79 | 14.8% / 1.79 / 78 | 3.0% / 0.29 / 86 |
| 66 | -0.8% / -0.07 / 60 | 5.3% / 0.74 / 55 | 33.4% / 1.98 / 51 | 13.3% / 1.72 / 55 | -2.0% / -0.10 / 57 |
| 67 | -1.8% / -0.39 / 123 | 0.8% / 0.23 / 146 | 5.2% / 0.68 / 133 | 9.3% / 2.49 / 145 | 14.3% / 1.90 / 135 |
| 68 | -4.4% / -0.90 / 176 | -1.4% / -0.33 / 160 | 6.0% / 0.84 / 141 | 15.2% / 2.79 / 188 | 18.9% / 2.12 / 184 |
| 69 | 12.3% / 0.87 / 133 | 0.8% / 0.13 / 118 | 37.7% / 1.39 / 94 | 5.5% / 0.56 / 115 | 29.6% / 1.49 / 119 |
| 70 | 11.6% / 1.36 / 125 | 4.1% / 0.50 / 133 | 32.0% / 1.46 / 126 | 18.8% / 2.11 / 125 | 1.7% / 0.19 / 124 |
| 71 | 10.3% / 1.62 / 86 | 3.2% / 0.54 / 88 | 14.3% / 1.10 / 75 | 10.9% / 1.67 / 81 | 4.2% / 0.44 / 77 |
| 72 | -0.5% / -0.08 / 161 | 4.1% / 1.00 / 207 | -2.1% / -0.21 / 210 | 12.4% / 2.65 / 224 | 19.3% / 2.05 / 190 |
| 73 | 13.9% / 1.04 / 128 | 3.5% / 0.39 / 163 | 21.7% / 0.87 / 135 | 6.7% / 0.72 / 121 | 25.2% / 1.41 / 150 |
| 74 | -2.4% / -0.19 / 148 | -3.1% / -0.38 / 147 | 13.3% / 0.89 / 160 | 5.7% / 0.73 / 145 | 40.4% / 2.49 / 141 |
| 75 | 11.6% / 0.95 / 100 | -8.0% / -0.98 / 93 | 49.6% / 1.62 / 81 | 3.8% / 0.44 / 101 | 28.3% / 1.49 / 100 |
| 76 | 27.8% / 1.85 / 198 | -6.1% / -0.51 / 208 | 32.5% / 1.17 / 212 | 8.1% / 0.75 / 205 | 25.5% / 1.29 / 207 |
| 77 | 19.1% / 1.45 / 231 | -4.4% / -0.48 / 246 | 29.0% / 1.18 / 253 | 19.0% / 1.81 / 237 | 20.1% / 1.20 / 231 |
| 78 | 11.7% / 0.84 / 174 | -4.1% / -0.34 / 182 | 36.3% / 1.37 / 132 | 9.4% / 0.89 / 142 | 28.7% / 1.47 / 153 |
| 79 | 16.0% / 1.15 / 154 | 0.5% / 0.10 / 169 | 13.4% / 0.62 / 167 | 11.4% / 1.15 / 147 | 30.3% / 1.66 / 160 |
| 80 | 5.8% / 0.88 / 137 | 1.0% / 0.18 / 148 | 15.0% / 1.07 / 161 | 17.4% / 2.26 / 144 | 4.2% / 0.42 / 131 |
| 81 | 10.8% / 0.87 / 133 | -7.5% / -0.80 / 113 | 42.7% / 1.51 / 97 | 7.6% / 0.80 / 115 | 31.6% / 1.63 / 107 |
| 82 | 5.5% / 0.72 / 232 | -1.8% / -0.33 / 244 | 5.0% / 0.50 / 237 | 11.7% / 2.07 / 247 | 24.1% / 2.44 / 246 |
| 83 | 37.2% / 2.36 / 250 | -14.3% / -1.28 / 266 | 44.3% / 1.53 / 252 | 9.5% / 0.88 / 251 | 24.5% / 1.26 / 247 |
| 84 | 4.2% / 0.70 / 46 | 0.9% / 0.17 / 62 | 17.6% / 1.24 / 54 | 17.4% / 2.41 / 51 | 5.0% / 0.49 / 58 |
| 85 | -3.0% / -0.56 / 65 | 7.0% / 1.22 / 60 | 11.9% / 1.00 / 69 | 16.5% / 2.88 / 61 | 8.1% / 0.84 / 64 |
| 86 | 9.3% / 1.43 / 32 | 5.1% / 0.81 / 42 | 20.7% / 1.42 / 40 | 9.0% / 1.50 / 44 | -7.3% / -0.76 / 52 |
| 87 | 2.5% / 0.50 / 50 | 8.8% / 1.40 / 60 | 23.3% / 1.69 / 50 | 6.1% / 1.04 / 51 | 3.2% / 0.38 / 54 |
| 88 | 19.4% / 1.42 / 199 | -1.5% / -0.10 / 203 | 28.5% / 1.10 / 200 | 6.8% / 0.69 / 202 | 24.8% / 1.35 / 195 |
| 89 | 2.3% / 0.41 / 63 | 6.5% / 0.94 / 64 | 17.3% / 1.28 / 69 | 18.2% / 2.64 / 63 | 4.8% / 0.47 / 61 |
| 90 | -1.8% / -0.22 / 37 | 15.5% / 2.04 / 36 | 22.2% / 1.68 / 35 | 6.9% / 1.09 / 40 | -2.0% / -0.14 / 46 |
| 91 | 5.3% / 0.70 / 87 | 2.2% / 0.32 / 98 | 27.9% / 1.78 / 96 | 16.4% / 1.99 / 90 | -2.8% / -0.15 / 87 |
| 92 | -0.5% / -0.05 / 108 | 3.2% / 0.52 / 115 | 21.9% / 1.49 / 104 | 12.6% / 1.86 / 101 | 8.9% / 0.77 / 103 |
| 93 | 5.8% / 0.87 / 58 | 11.1% / 1.38 / 64 | 21.7% / 1.49 / 60 | 6.9% / 1.05 / 56 | 0.6% / 0.11 / 62 |
| 94 | 6.2% / 0.83 / 136 | 5.6% / 0.70 / 154 | 13.3% / 0.82 / 158 | 20.7% / 2.48 / 124 | 6.7% / 0.58 / 140 |
| 95 | 3.7% / 0.64 / 54 | 6.8% / 1.01 / 59 | 14.7% / 1.14 / 58 | 15.8% / 2.34 / 60 | 6.4% / 0.60 / 58 |
| 96 | 11.4% / 1.02 / 176 | -3.0% / -0.33 / 201 | 3.2% / 0.25 / 179 | 14.7% / 1.57 / 173 | 40.4% / 2.26 / 176 |
| 97 | -5.2% / -1.31 / 141 | -0.3% / -0.05 / 166 | 11.4% / 1.48 / 140 | 7.9% / 1.82 / 170 | 23.6% / 2.73 / 169 |
| 98 | -2.0% / -0.44 / 112 | 0.3% / 0.09 / 128 | 5.7% / 0.86 / 124 | 8.7% / 2.44 / 134 | 14.3% / 2.02 / 119 |
| 99 | 5.8% / 0.83 / 54 | 11.4% / 1.42 / 68 | 19.1% / 1.30 / 56 | 10.5% / 1.47 / 56 | -2.9% / -0.19 / 61 |
| 100 | 12.2% / 0.84 / 144 | 1.8% / 0.21 / 137 | 46.7% / 1.63 / 107 | 6.1% / 0.60 / 120 | 23.6% / 1.22 / 130 |
| 101 | 6.5% / 0.98 / 46 | -0.4% / -0.03 / 52 | 22.3% / 1.59 / 48 | 17.6% / 2.45 / 48 | 2.4% / 0.27 / 63 |
| 102 | -1.0% / -0.13 / 47 | 7.0% / 0.99 / 43 | 26.2% / 1.67 / 42 | 14.9% / 2.08 / 45 | 0.2% / 0.07 / 50 |
| 103 | 5.1% / 0.79 / 119 | 11.1% / 1.34 / 146 | 9.4% / 0.66 / 152 | 14.3% / 1.72 / 143 | 2.8% / 0.27 / 136 |
| 104 | 16.2% / 1.10 / 168 | -2.5% / -0.19 / 167 | 36.8% / 1.27 / 156 | 7.2% / 0.70 / 145 | 17.7% / 0.97 / 173 |
| 105 | 19.3% / 1.45 / 112 | 0.2% / 0.07 / 125 | 35.7% / 1.38 / 117 | 10.0% / 0.98 / 106 | 24.5% / 1.31 / 159 |
| 106 | 4.6% / 0.65 / 31 | 16.0% / 1.96 / 29 | 34.2% / 1.97 / 23 | 8.5% / 1.05 / 33 | -5.2% / -0.39 / 25 |
| 107 | 14.1% / 0.96 / 202 | -6.7% / -0.60 / 193 | 39.0% / 1.31 / 177 | 9.6% / 0.92 / 149 | 26.9% / 1.36 / 187 |
| 108 | 23.9% / 1.65 / 250 | -10.7% / -1.03 / 266 | 34.9% / 1.30 / 252 | 12.3% / 1.16 / 251 | 25.0% / 1.37 / 248 |
| 109 | 5.9% / 1.00 / 64 | 2.5% / 0.41 / 74 | 21.6% / 1.48 / 66 | 15.1% / 2.26 / 56 | -5.1% / -0.54 / 72 |
| 110 | 3.1% / 0.50 / 101 | -3.8% / -0.63 / 96 | 21.2% / 1.37 / 89 | 11.6% / 1.74 / 74 | 14.4% / 1.16 / 94 |
| 111 | 0.4% / 0.09 / 54 | 8.4% / 1.11 / 59 | 23.2% / 1.41 / 58 | 15.8% / 2.05 / 60 | 2.6% / 0.26 / 58 |
| 112 | 5.7% / 0.78 / 88 | 10.3% / 1.26 / 100 | 12.7% / 0.74 / 90 | 22.2% / 2.62 / 86 | 6.7% / 0.57 / 88 |
| 113 | 1.3% / 0.20 / 42 | 13.0% / 1.61 / 31 | 34.9% / 1.99 / 25 | 8.1% / 0.99 / 37 | -4.2% / -0.28 / 28 |
| 114 | 5.5% / 0.85 / 113 | 2.5% / 0.36 / 135 | 16.3% / 1.16 / 116 | 12.8% / 1.83 / 129 | 9.1% / 0.81 / 112 |
| 115 | 4.1% / 0.64 / 127 | 0.9% / 0.16 / 127 | 19.4% / 1.32 / 121 | 15.6% / 2.18 / 118 | 3.7% / 0.37 / 122 |
| 116 | 12.3% / 1.43 / 125 | 4.7% / 0.57 / 133 | 29.3% / 1.36 / 126 | 16.7% / 1.87 / 125 | 0.6% / 0.12 / 124 |
| 117 | 8.4% / 0.71 / 144 | -6.3% / -0.67 / 132 | 40.3% / 1.46 / 127 | 4.3% / 0.46 / 141 | 20.2% / 1.17 / 137 |
| 118 | 17.2% / 1.14 / 164 | -6.0% / -0.57 / 138 | 41.2% / 1.43 / 118 | 8.0% / 0.79 / 128 | 26.0% / 1.31 / 137 |
| 119 | -0.7% / -0.07 / 87 | 2.9% / 0.48 / 91 | 26.8% / 1.65 / 66 | 8.0% / 1.15 / 71 | 2.5% / 0.27 / 76 |
| 120 | 3.2% / 0.50 / 234 | -1.9% / -0.36 / 224 | 2.1% / 0.26 / 213 | 13.0% / 2.52 / 219 | 17.1% / 1.69 / 251 |
| 121 | -1.2% / -0.13 / 89 | 3.1% / 0.52 / 89 | 15.5% / 1.22 / 90 | 12.2% / 1.80 / 86 | 8.9% / 0.86 / 84 |
| 122 | 14.0% / 0.94 / 164 | 1.4% / 0.18 / 138 | 29.8% / 1.12 / 118 | 3.2% / 0.36 / 128 | 30.0% / 1.46 / 136 |
| 123 | 3.8% / 0.62 / 50 | 11.3% / 1.42 / 60 | 15.5% / 1.12 / 50 | 11.4% / 1.60 / 51 | -3.0% / -0.21 / 54 |
| 124 | 26.8% / 1.87 / 198 | 0.1% / 0.06 / 208 | 29.3% / 1.11 / 212 | 4.8% / 0.51 / 205 | 29.0% / 1.53 / 208 |
| 125 | 15.6% / 1.04 / 120 | 1.2% / 0.17 / 111 | 31.5% / 1.17 / 101 | -0.5% / 0.01 / 110 | 17.9% / 0.93 / 114 |
| 126 | -1.0% / -0.18 / 69 | 2.0% / 0.39 / 73 | 16.3% / 1.27 / 79 | 9.6% / 1.72 / 75 | 10.0% / 0.98 / 68 |
| 127 | 5.5% / 0.85 / 107 | -1.2% / -0.16 / 108 | 29.6% / 1.85 / 94 | 11.1% / 1.57 / 95 | -3.7% / -0.31 / 92 |
| 128 | 9.7% / 0.77 / 110 | 2.8% / 0.32 / 113 | 40.0% / 1.45 / 91 | -0.4% / 0.01 / 104 | 20.3% / 1.13 / 103 |
| 129 | 3.8% / 0.56 / 106 | 1.7% / 0.27 / 123 | 10.0% / 0.72 / 127 | 20.7% / 2.67 / 102 | 7.4% / 0.66 / 117 |
| 130 | 1.2% / 0.26 / 65 | 13.0% / 1.97 / 69 | 15.2% / 1.21 / 57 | 8.8% / 1.58 / 62 | -2.6% / -0.26 / 65 |
| 131 | 4.8% / 0.71 / 44 | 5.8% / 0.86 / 52 | 30.9% / 1.84 / 39 | 7.1% / 1.08 / 50 | -5.9% / -0.54 / 57 |
| 132 | 19.0% / 1.35 / 199 | -2.8% / -0.22 / 203 | 32.8% / 1.21 / 200 | 6.5% / 0.63 / 202 | 27.5% / 1.42 / 194 |
| 133 | 7.9% / 0.99 / 172 | 6.1% / 0.73 / 186 | 15.0% / 0.82 / 194 | 17.0% / 2.00 / 180 | 8.2% / 0.63 / 160 |
| 134 | 3.2% / 0.44 / 62 | 11.3% / 1.33 / 72 | 16.2% / 1.04 / 62 | 13.7% / 1.72 / 62 | -1.9% / -0.07 / 69 |
| 135 | 21.7% / 1.54 / 164 | -2.4% / -0.20 / 178 | 13.8% / 0.66 / 167 | 15.2% / 1.46 / 161 | 28.0% / 1.56 / 161 |
| 136 | 3.7% / 0.39 / 164 | -4.3% / -0.54 / 178 | 5.7% / 0.37 / 167 | 17.0% / 1.71 / 161 | 30.8% / 1.86 / 161 |
| 137 | 5.7% / 0.56 / 144 | -7.0% / -0.87 / 137 | 48.4% / 1.75 / 107 | 7.2% / 0.78 / 120 | 18.2% / 1.20 / 131 |
| 138 | 7.3% / 1.17 / 54 | 10.4% / 1.63 / 68 | 24.5% / 1.62 / 56 | 6.1% / 1.07 / 56 | 4.3% / 0.46 / 61 |
| 139 | 3.2% / 0.49 / 65 | -1.7% / -0.28 / 57 | 22.1% / 1.52 / 47 | 13.4% / 1.87 / 57 | 3.0% / 0.31 / 61 |
| 140 | -0.7% / -0.12 / 189 | 5.0% / 1.17 / 228 | -6.1% / -0.77 / 241 | 5.9% / 1.39 / 256 | 23.2% / 2.50 / 212 |
| 141 | -2.1% / -0.40 / 41 | 10.4% / 1.66 / 47 | 14.9% / 1.44 / 41 | 7.5% / 1.54 / 44 | 3.3% / 0.39 / 50 |
| 142 | 21.3% / 1.48 / 302 | -10.6% / -1.07 / 318 | 20.7% / 0.83 / 310 | 12.8% / 1.22 / 269 | 33.8% / 1.82 / 294 |
| 143 | 1.8% / 0.28 / 40 | 4.5% / 0.70 / 48 | 25.8% / 1.62 / 35 | 8.9% / 1.38 / 42 | -0.5% / 0.00 / 47 |
| 144 | 3.8% / 0.53 / 50 | 12.4% / 1.47 / 60 | 18.4% / 1.17 / 50 | 11.5% / 1.42 / 51 | -1.0% / -0.00 / 54 |
| 145 | -3.0% / -0.35 / 83 | 7.6% / 1.05 / 81 | 14.6% / 1.05 / 87 | 20.7% / 2.55 / 80 | 3.7% / 0.35 / 82 |
| 146 | 6.5% / 0.56 / 104 | 5.4% / 0.58 / 95 | 34.2% / 1.28 / 85 | 0.7% / 0.12 / 102 | 17.1% / 1.00 / 97 |
| 147 | -2.2% / -0.25 / 52 | 8.9% / 1.17 / 38 | 33.1% / 1.98 / 34 | 10.3% / 1.28 / 41 | -2.2% / -0.14 / 39 |
| 148 | 9.9% / 0.85 / 82 | -3.5% / -0.39 / 77 | 35.4% / 1.33 / 73 | 1.5% / 0.20 / 76 | 23.4% / 1.28 / 89 |
| 149 | 0.9% / 0.16 / 65 | 11.0% / 1.42 / 68 | 19.9% / 1.29 / 54 | 13.1% / 1.76 / 69 | -0.9% / -0.01 / 65 |
| 150 | 7.2% / 0.95 / 126 | 0.9% / 0.17 / 139 | 10.2% / 0.67 / 124 | 11.6% / 1.63 / 116 | 14.2% / 1.13 / 114 |
| 151 | 26.5% / 1.80 / 228 | -3.0% / -0.24 / 236 | 12.6% / 0.56 / 230 | 6.4% / 0.62 / 227 | 27.7% / 1.48 / 214 |
| 152 | 9.4% / 0.74 / 174 | -5.2% / -0.55 / 182 | 35.2% / 1.36 / 132 | 3.9% / 0.43 / 142 | 23.1% / 1.40 / 153 |
| 153 | -0.0% / 0.02 / 38 | 9.2% / 1.28 / 36 | 24.9% / 1.59 / 38 | 12.5% / 1.80 / 45 | -0.4% / 0.02 / 43 |
| 154 | 14.4% / 1.49 / 284 | 0.4% / 0.10 / 285 | -8.8% / -0.62 / 272 | 8.3% / 1.42 / 277 | 26.6% / 2.21 / 299 |
| 155 | -1.9% / -0.36 / 176 | 2.6% / 0.68 / 210 | -0.3% / 0.00 / 223 | 10.4% / 2.40 / 219 | 20.6% / 2.41 / 184 |
| 156 | 3.2% / 0.46 / 280 | -2.7% / -0.52 / 259 | 4.4% / 0.49 / 238 | 13.4% / 2.51 / 226 | 16.5% / 1.69 / 267 |
| 157 | 17.7% / 1.20 / 188 | -8.3% / -0.74 / 205 | 25.6% / 0.93 / 203 | 10.1% / 0.97 / 191 | 31.5% / 1.65 / 179 |
| 158 | 6.9% / 1.15 / 119 | 8.1% / 1.11 / 146 | 4.8% / 0.42 / 152 | 15.1% / 2.05 / 143 | 4.2% / 0.41 / 136 |
| 159 | 37.5% / 2.38 / 250 | -14.4% / -1.26 / 266 | 40.5% / 1.44 / 252 | 7.6% / 0.70 / 251 | 20.7% / 1.07 / 247 |
| 160 | 2.8% / 0.48 / 82 | -4.1% / -0.70 / 84 | 19.8% / 1.38 / 79 | 11.8% / 1.82 / 72 | 7.9% / 0.75 / 87 |
| 161 | 2.5% / 0.40 / 72 | -1.8% / -0.29 / 68 | 31.9% / 1.95 / 54 | 13.6% / 1.83 / 60 | 3.3% / 0.34 / 65 |
| 162 | 31.6% / 2.41 / 463 | -11.0% / -1.37 / 479 | 2.5% / 0.23 / 457 | 9.2% / 1.11 / 462 | 29.6% / 1.79 / 463 |
| 163 | 15.4% / 1.55 / 507 | -2.4% / -0.35 / 540 | -11.9% / -0.93 / 532 | 2.6% / 0.42 / 584 | 47.1% / 3.25 / 505 |
| 164 | 5.5% / 0.81 / 81 | 4.7% / 0.74 / 91 | 23.8% / 1.61 / 97 | 11.4% / 1.59 / 95 | 6.7% / 0.62 / 81 |
| 165 | 4.1% / 0.59 / 31 | 8.9% / 1.22 / 29 | 31.2% / 1.88 / 23 | 10.6% / 1.36 / 33 | -3.8% / -0.31 / 25 |
| 166 | 9.8% / 1.51 / 104 | 3.3% / 0.48 / 138 | 16.5% / 1.26 / 129 | 10.9% / 1.72 / 134 | 2.4% / 0.27 / 123 |
| 167 | 2.3% / 0.25 / 159 | -0.9% / -0.06 / 155 | 31.6% / 1.26 / 110 | 3.7% / 0.42 / 135 | 21.5% / 1.34 / 138 |
| 168 | 2.3% / 0.37 / 87 | -2.3% / -0.30 / 98 | 28.1% / 1.91 / 96 | 18.1% / 2.42 / 90 | 0.9% / 0.14 / 87 |
| 169 | 26.8% / 1.84 / 231 | -3.8% / -0.33 / 246 | 26.4% / 1.06 / 253 | 9.8% / 0.96 / 237 | 21.2% / 1.16 / 231 |
| 170 | -0.5% / -0.03 / 116 | 4.3% / 0.62 / 105 | 29.5% / 1.79 / 90 | 9.5% / 1.29 / 97 | 0.4% / 0.09 / 94 |
| 171 | -0.2% / -0.02 / 50 | 4.5% / 0.75 / 53 | 15.4% / 1.25 / 53 | 15.7% / 2.38 / 52 | -2.3% / -0.22 / 56 |
| 172 | 9.3% / 1.30 / 138 | 5.6% / 0.76 / 161 | 12.6% / 0.86 / 155 | 6.4% / 1.02 / 165 | 3.8% / 0.37 / 153 |
| 173 | 9.4% / 1.20 / 87 | 7.8% / 0.98 / 93 | 11.0% / 0.74 / 93 | 14.7% / 1.91 / 78 | 1.6% / 0.19 / 100 |
| 174 | -3.4% / -0.69 / 202 | -4.7% / -1.15 / 182 | 8.2% / 1.15 / 154 | 14.5% / 2.70 / 194 | 20.8% / 2.26 / 200 |
| 175 | 21.5% / 1.90 / 118 | -4.8% / -0.57 / 132 | 9.8% / 0.58 / 137 | 5.9% / 0.68 / 134 | 31.7% / 1.88 / 118 |
| 176 | 6.2% / 1.02 / 52 | -1.8% / -0.25 / 62 | 22.7% / 1.58 / 59 | 17.4% / 2.53 / 50 | 3.4% / 0.37 / 59 |
| 177 | -2.9% / -0.49 / 240 | -3.9% / -0.76 / 237 | 6.5% / 0.87 / 191 | 15.7% / 2.94 / 231 | 23.6% / 2.48 / 233 |
| 178 | 3.8% / 0.59 / 54 | 7.7% / 1.02 / 51 | 18.6% / 1.25 / 52 | 10.8% / 1.55 / 50 | -4.1% / -0.34 / 57 |
| 179 | 16.5% / 1.28 / 106 | -4.3% / -0.44 / 131 | 36.1% / 1.34 / 99 | 4.2% / 0.49 / 114 | 19.6% / 1.09 / 133 |
| 180 | 1.5% / 0.28 / 102 | 11.1% / 1.44 / 118 | 7.1% / 0.57 / 112 | 8.6% / 1.43 / 110 | 12.0% / 1.02 / 106 |
| 181 | 7.3% / 0.73 / 156 | -2.7% / -0.31 / 155 | 35.8% / 1.36 / 136 | 6.9% / 0.81 / 149 | 18.8% / 1.21 / 149 |
| 182 | 0.3% / 0.07 / 38 | 11.3% / 1.47 / 33 | 19.9% / 1.37 / 36 | 11.5% / 1.54 / 37 | -5.9% / -0.62 / 41 |
| 183 | 2.8% / 0.58 / 34 | -0.8% / -0.12 / 53 | 16.2% / 1.46 / 37 | 9.8% / 1.69 / 43 | 6.6% / 0.66 / 38 |
| 184 | 21.7% / 1.44 / 216 | -1.5% / -0.10 / 242 | 5.9% / 0.34 / 257 | 14.2% / 1.34 / 208 | 26.2% / 1.38 / 237 |
| 185 | -0.2% / -0.02 / 77 | 0.1% / 0.04 / 80 | 9.5% / 0.83 / 94 | 11.4% / 1.88 / 80 | 9.9% / 0.97 / 77 |
| 186 | 13.0% / 0.96 / 129 | 5.0% / 0.54 / 138 | 29.9% / 1.14 / 113 | 2.6% / 0.31 / 128 | 16.6% / 1.02 / 131 |
| 187 | 1.3% / 0.25 / 51 | 8.2% / 1.17 / 56 | 9.6% / 0.76 / 53 | 15.9% / 2.36 / 56 | 1.2% / 0.17 / 58 |
| 188 | 2.5% / 0.54 / 29 | -3.0% / -0.54 / 48 | 20.9% / 1.78 / 33 | 11.8% / 2.10 / 36 | 3.7% / 0.41 / 36 |
| 189 | 5.4% / 0.88 / 105 | 2.8% / 0.51 / 112 | 0.5% / 0.10 / 124 | 12.6% / 2.26 / 109 | 11.6% / 1.22 / 103 |
| 190 | 0.5% / 0.12 / 32 | 0.1% / 0.05 / 48 | 20.7% / 1.65 / 34 | 8.9% / 1.52 / 38 | 3.2% / 0.37 / 36 |
| 191 | 0.7% / 0.12 / 133 | -5.3% / -0.64 / 118 | 38.7% / 1.46 / 94 | 8.8% / 0.93 / 115 | 16.6% / 1.15 / 119 |
| 192 | 1.9% / 0.30 / 75 | 13.0% / 1.65 / 76 | 20.0% / 1.28 / 64 | 10.6% / 1.43 / 81 | -3.2% / -0.20 / 78 |
| 193 | 20.7% / 1.38 / 190 | -2.1% / -0.16 / 204 | 18.0% / 0.73 / 210 | 12.4% / 1.19 / 163 | 16.1% / 0.90 / 204 |
| 194 | -2.1% / -0.31 / 32 | 7.0% / 1.10 / 33 | 21.7% / 1.74 / 31 | 8.4% / 1.54 / 37 | -1.2% / -0.07 / 41 |
| 195 | -0.7% / -0.04 / 89 | 5.2% / 0.77 / 89 | 24.2% / 1.58 / 90 | 13.7% / 1.75 / 86 | 3.5% / 0.34 / 84 |
| 196 | -5.9% / -1.43 / 132 | -0.9% / -0.28 / 145 | 2.9% / 0.45 / 147 | 8.9% / 2.21 / 162 | 16.5% / 2.22 / 146 |
| 197 | 21.2% / 1.44 / 162 | -0.9% / -0.04 / 153 | 17.9% / 0.77 / 147 | 19.4% / 1.79 / 130 | 18.2% / 1.02 / 183 |
| 198 | 3.4% / 0.56 / 33 | 4.8% / 0.73 / 29 | 19.4% / 1.37 / 29 | 14.3% / 2.01 / 35 | -6.6% / -0.76 / 38 |
| 199 | 3.7% / 0.56 / 174 | 0.4% / 0.12 / 181 | 0.2% / 0.06 / 193 | 6.0% / 1.34 / 185 | 25.3% / 2.66 / 193 |
| 200 | 12.0% / 1.47 / 147 | 1.3% / 0.21 / 160 | 5.7% / 0.40 / 147 | 12.6% / 1.78 / 147 | 10.4% / 0.89 / 139 |
| 201 | 2.7% / 0.47 / 104 | 7.0% / 1.08 / 117 | 12.3% / 1.00 / 120 | 6.2% / 1.16 / 118 | 8.0% / 0.77 / 118 |
| 202 | 16.8% / 1.58 / 335 | 0.7% / 0.14 / 351 | 1.4% / 0.17 / 360 | 10.9% / 1.57 / 362 | 14.4% / 1.16 / 355 |
| 203 | 5.6% / 0.45 / 136 | 4.9% / 0.48 / 94 | 33.8% / 1.25 / 94 | -3.4% / -0.26 / 106 | 26.2% / 1.41 / 94 |
| 204 | -2.6% / -0.49 / 44 | 12.1% / 1.90 / 49 | 14.8% / 1.28 / 46 | 6.3% / 1.28 / 46 | 3.3% / 0.39 / 55 |
| 205 | -0.6% / -0.12 / 47 | 0.4% / 0.11 / 43 | 22.0% / 1.55 / 42 | 15.1% / 2.39 / 45 | -2.5% / -0.23 / 50 |
| 206 | 5.2% / 0.73 / 43 | -1.3% / -0.17 / 49 | 22.8% / 1.45 / 48 | 12.4% / 1.75 / 53 | 0.4% / 0.09 / 45 |
| 207 | 0.6% / 0.11 / 130 | 0.8% / 0.15 / 132 | -0.2% / 0.06 / 140 | 11.7% / 1.42 / 127 | 35.8% / 2.23 / 132 |
| 208 | -0.9% / -0.13 / 190 | 5.7% / 1.32 / 221 | 1.7% / 0.22 / 219 | 12.8% / 2.65 / 213 | 14.1% / 1.65 / 197 |
| 209 | 6.3% / 0.54 / 114 | -2.0% / -0.16 / 87 | 38.8% / 1.37 / 77 | -1.3% / -0.08 / 101 | 26.2% / 1.43 / 87 |
| 210 | 5.7% / 0.48 / 156 | 2.7% / 0.32 / 155 | 23.2% / 0.91 / 136 | 8.7% / 0.88 / 149 | 26.7% / 1.45 / 148 |
| 211 | 28.6% / 1.90 / 198 | -6.4% / -0.54 / 208 | 29.0% / 1.08 / 212 | 2.5% / 0.27 / 205 | 19.7% / 1.02 / 207 |
| 212 | 1.6% / 0.33 / 161 | -0.4% / -0.09 / 106 | 8.1% / 1.03 / 90 | 3.8% / 0.83 / 142 | 21.0% / 2.40 / 121 |
| 213 | 14.7% / 1.11 / 120 | 0.4% / 0.09 / 135 | 15.1% / 0.70 / 127 | 10.7% / 1.11 / 129 | 23.6% / 1.37 / 140 |
| 214 | -4.9% / -0.74 / 83 | 3.6% / 0.59 / 81 | 14.0% / 1.09 / 87 | 20.4% / 2.78 / 80 | 3.6% / 0.40 / 82 |
| 215 | 1.1% / 0.21 / 65 | 3.0% / 0.47 / 60 | 10.4% / 0.82 / 69 | 16.9% / 2.47 / 61 | 7.6% / 0.70 / 64 |
| 216 | 16.3% / 1.21 / 202 | -11.8% / -1.53 / 193 | 28.6% / 1.11 / 177 | 9.1% / 1.02 / 149 | 27.0% / 1.50 / 188 |
| 217 | 11.1% / 0.82 / 144 | 1.9% / 0.23 / 149 | 29.7% / 1.11 / 119 | 2.7% / 0.31 / 137 | 19.0% / 1.12 / 133 |
| 218 | 26.5% / 1.88 / 152 | -2.3% / -0.20 / 177 | 5.2% / 0.33 / 171 | 5.1% / 0.55 / 173 | 27.8% / 1.61 / 146 |
| 219 | 4.8% / 0.64 / 54 | 2.3% / 0.35 / 58 | 25.9% / 1.55 / 63 | 8.8% / 1.17 / 66 | -0.7% / 0.00 / 53 |
| 220 | -0.7% / -0.12 / 141 | 2.9% / 0.78 / 188 | -3.1% / -0.40 / 169 | 11.6% / 2.60 / 197 | 16.9% / 1.99 / 171 |
| 221 | 2.7% / 0.60 / 32 | -2.9% / -0.52 / 51 | 20.6% / 1.84 / 35 | 10.3% / 1.85 / 42 | 3.9% / 0.44 / 37 |
| 222 | 22.0% / 1.50 / 283 | -9.5% / -0.89 / 296 | 20.3% / 0.86 / 325 | 5.2% / 0.53 / 301 | 28.2% / 1.46 / 265 |
| 223 | -2.9% / -0.48 / 182 | -2.1% / -0.49 / 124 | 9.6% / 1.17 / 119 | 8.1% / 1.60 / 162 | 22.6% / 2.37 / 150 |
| 224 | 16.1% / 1.57 / 288 | 3.9% / 0.63 / 309 | 0.8% / 0.12 / 258 | 6.3% / 0.99 / 302 | 19.9% / 1.70 / 300 |
| 225 | 2.5% / 0.49 / 84 | 6.5% / 0.92 / 106 | 7.5% / 0.64 / 105 | 13.7% / 2.15 / 98 | 9.5% / 0.87 / 95 |
| 226 | 0.5% / 0.11 / 30 | 8.0% / 1.15 / 40 | 15.7% / 1.19 / 34 | 15.9% / 2.22 / 34 | -3.4% / -0.34 / 42 |
| 227 | 22.9% / 1.57 / 176 | -3.3% / -0.28 / 201 | 5.1% / 0.32 / 179 | 15.7% / 1.44 / 173 | 27.7% / 1.55 / 176 |
| 228 | -1.3% / -0.27 / 41 | 7.5% / 1.35 / 44 | 24.0% / 1.78 / 44 | 6.6% / 1.49 / 45 | -4.3% / -0.57 / 43 |
| 229 | 9.1% / 0.88 / 226 | -6.5% / -0.69 / 270 | 17.0% / 0.87 / 232 | 7.5% / 0.82 / 259 | 30.8% / 1.79 / 224 |
| 230 | 17.4% / 1.60 / 412 | -8.0% / -1.17 / 424 | 4.4% / 0.36 / 411 | 11.5% / 1.58 / 418 | 21.0% / 1.56 / 408 |
| 231 | 3.7% / 0.61 / 209 | 3.5% / 0.71 / 244 | -6.3% / -0.68 / 245 | 10.2% / 1.99 / 249 | 22.5% / 2.26 / 202 |
| 232 | 0.6% / 0.11 / 51 | 8.5% / 1.09 / 56 | 20.4% / 1.25 / 53 | 13.3% / 1.77 / 56 | -0.5% / 0.03 / 58 |
| 233 | 21.0% / 1.94 / 313 | -4.1% / -0.61 / 318 | -1.9% / -0.08 / 285 | 15.2% / 2.12 / 313 | 17.9% / 1.51 / 295 |
| 234 | -0.6% / -0.08 / 154 | -2.0% / -0.49 / 115 | 10.3% / 1.31 / 102 | 7.3% / 1.42 / 151 | 18.2% / 2.10 / 136 |
| 235 | 20.5% / 1.40 / 144 | 1.2% / 0.18 / 143 | 10.2% / 0.62 / 125 | 6.8% / 0.73 / 140 | 24.5% / 1.35 / 157 |
| 236 | 4.0% / 0.62 / 164 | 7.9% / 1.06 / 170 | 14.8% / 1.11 / 170 | 12.5% / 2.02 / 155 | 3.4% / 0.33 / 173 |
| 237 | 8.1% / 0.88 / 310 | -0.8% / -0.11 / 330 | -1.6% / -0.07 / 351 | 14.1% / 2.25 / 341 | 25.3% / 2.17 / 335 |
| 238 | 3.9% / 0.63 / 142 | 8.4% / 1.19 / 168 | 20.3% / 1.53 / 152 | 9.9% / 1.59 / 166 | -1.8% / -0.10 / 164 |
| 239 | 22.7% / 1.58 / 162 | 1.6% / 0.21 / 177 | 5.9% / 0.35 / 149 | 8.4% / 0.84 / 165 | 32.0% / 1.76 / 166 |
| 240 | 11.1% / 0.80 / 249 | -1.3% / -0.07 / 255 | 33.0% / 1.19 / 244 | 3.4% / 0.36 / 243 | 26.4% / 1.39 / 244 |
| 241 | 6.8% / 1.11 / 115 | 8.3% / 1.26 / 128 | 11.2% / 0.93 / 124 | 4.2% / 0.76 / 132 | 2.7% / 0.30 / 140 |
| 242 | -0.7% / -0.18 / 92 | 0.2% / 0.08 / 104 | 1.4% / 0.29 / 98 | 9.0% / 2.60 / 99 | 9.8% / 1.54 / 108 |
| 243 | 13.1% / 0.94 / 212 | -4.1% / -0.38 / 213 | 9.0% / 0.48 / 191 | 17.8% / 1.68 / 160 | 28.9% / 1.54 / 213 |
| 244 | -5.6% / -2.04 / 119 | -0.1% / -0.02 / 146 | 5.5% / 0.95 / 117 | 9.2% / 2.74 / 129 | 11.8% / 1.63 / 144 |
| 245 | 1.3% / 0.25 / 158 | 2.4% / 0.53 / 180 | 1.0% / 0.16 / 151 | 8.6% / 1.87 / 169 | 14.0% / 1.61 / 145 |
| 246 | 23.9% / 1.57 / 216 | -3.2% / -0.28 / 242 | 4.4% / 0.30 / 257 | 11.7% / 1.16 / 208 | 29.3% / 1.52 / 237 |
| 247 | 19.5% / 1.29 / 154 | -6.1% / -0.56 / 169 | 22.9% / 0.86 / 167 | 7.2% / 0.70 / 147 | 22.1% / 1.21 / 159 |
| 248 | 6.3% / 0.57 / 74 | 8.3% / 0.95 / 73 | 34.8% / 1.34 / 69 | -3.7% / -0.43 / 80 | 13.9% / 0.89 / 93 |
| 249 | -7.1% / -1.67 / 238 | -4.6% / -0.88 / 275 | 4.6% / 0.59 / 219 | 15.8% / 3.03 / 244 | 23.7% / 2.46 / 290 |
| 250 | 5.2% / 0.72 / 52 | 3.4% / 0.48 / 62 | 20.9% / 1.28 / 59 | 14.2% / 1.92 / 50 | -0.1% / 0.06 / 59 |
| 251 | 1.6% / 0.27 / 107 | 4.3% / 0.68 / 106 | -1.3% / -0.09 / 118 | 15.9% / 2.61 / 107 | 9.8% / 0.93 / 96 |
| 252 | 5.6% / 0.82 / 148 | 6.2% / 0.86 / 162 | 18.7% / 1.40 / 153 | 12.8% / 1.94 / 156 | -1.5% / -0.08 / 163 |
| 253 | 2.7% / 0.50 / 135 | -1.2% / -0.30 / 97 | 7.7% / 1.02 / 79 | 2.6% / 0.56 / 130 | 18.7% / 2.38 / 109 |
| 254 | 3.1% / 0.31 / 249 | -5.0% / -0.54 / 255 | 25.6% / 1.11 / 244 | 8.3% / 0.91 / 243 | 26.9% / 1.53 / 244 |
| 255 | 33.0% / 2.03 / 134 | -6.1% / -0.63 / 159 | 25.9% / 1.05 / 147 | 3.7% / 0.45 / 131 | 18.6% / 1.10 / 150 |
| 256 | 3.4% / 0.33 / 233 | 6.4% / 0.67 / 217 | 16.3% / 0.74 / 234 | 0.5% / 0.10 / 231 | 34.2% / 1.77 / 234 |
| 257 | 7.2% / 1.21 / 123 | 2.5% / 0.51 / 126 | 5.4% / 0.64 / 139 | 8.1% / 1.59 / 133 | 6.7% / 0.83 / 123 |
| 258 | 10.6% / 0.77 / 309 | -3.6% / -0.30 / 296 | 24.5% / 0.93 / 277 | 3.8% / 0.40 / 267 | 29.2% / 1.52 / 276 |
| 259 | 11.4% / 1.40 / 80 | 5.1% / 0.75 / 86 | 10.3% / 0.77 / 90 | 8.9% / 1.25 / 90 | 3.0% / 0.30 / 84 |
| 260 | 2.9% / 0.57 / 150 | 3.2% / 0.78 / 200 | 0.3% / 0.08 / 190 | 5.5% / 1.35 / 204 | 12.6% / 1.60 / 178 |
| 261 | 2.8% / 0.46 / 97 | 2.8% / 0.47 / 101 | 6.8% / 0.69 / 109 | 11.9% / 2.04 / 98 | 7.9% / 0.76 / 94 |
| 262 | -0.6% / -0.12 / 135 | 0.3% / 0.10 / 171 | 3.3% / 0.48 / 155 | 9.1% / 2.14 / 179 | 12.3% / 1.66 / 148 |
| 263 | 4.4% / 0.61 / 238 | -0.9% / -0.13 / 269 | 10.3% / 0.81 / 254 | 10.6% / 1.72 / 264 | 12.7% / 1.14 / 227 |
| 264 | 1.3% / 0.24 / 251 | 6.5% / 1.39 / 289 | 0.8% / 0.13 / 278 | 4.4% / 0.95 / 312 | 20.6% / 2.05 / 250 |
| 265 | -5.6% / -1.95 / 85 | -1.1% / -0.45 / 82 | 4.0% / 0.85 / 74 | 9.8% / 2.85 / 106 | 12.6% / 2.04 / 97 |
| 266 | 11.2% / 1.21 / 416 | -3.1% / -0.49 / 452 | -5.5% / -0.37 / 439 | 11.1% / 1.67 / 479 | 25.6% / 2.03 / 451 |
| 267 | 16.4% / 1.41 / 178 | -12.2% / -1.40 / 194 | 21.0% / 1.03 / 198 | 9.6% / 1.02 / 188 | 21.1% / 1.26 / 176 |
| 268 | 16.5% / 1.21 / 294 | -6.0% / -0.63 / 321 | 11.2% / 0.53 / 293 | 8.9% / 0.91 / 295 | 40.3% / 2.13 / 278 |
| 269 | 46.2% / 2.89 / 276 | -10.6% / -0.92 / 322 | 23.6% / 0.93 / 310 | 1.2% / 0.16 / 331 | 14.9% / 0.83 / 306 |
| 270 | -2.8% / -0.32 / 116 | 14.0% / 1.74 / 109 | 7.9% / 0.55 / 117 | 12.3% / 1.64 / 115 | 13.3% / 1.06 / 117 |
| 271 | -7.1% / -2.31 / 105 | -1.1% / -0.35 / 107 | 3.8% / 0.77 / 88 | 9.3% / 2.68 / 120 | 14.4% / 2.19 / 109 |
| 272 | 45.2% / 2.93 / 224 | -6.3% / -0.50 / 273 | 22.1% / 0.92 / 265 | -2.0% / -0.14 / 281 | 8.6% / 0.53 / 253 |
| 273 | 5.2% / 0.91 / 144 | 4.8% / 1.15 / 159 | -7.0% / -0.80 / 141 | 10.4% / 2.32 / 160 | 15.1% / 1.83 / 149 |
| 274 | -0.7% / -0.12 / 143 | 1.2% / 0.28 / 132 | 3.8% / 0.50 / 139 | 8.3% / 1.82 / 150 | 11.5% / 1.33 / 132 |
| 275 | 4.9% / 0.79 / 186 | 4.7% / 0.96 / 221 | -3.5% / -0.35 / 210 | 9.3% / 1.90 / 209 | 17.9% / 1.78 / 193 |
| 276 | 8.5% / 1.36 / 103 | 4.4% / 0.65 / 128 | 0.9% / 0.13 / 124 | 14.7% / 2.10 / 119 | 7.3% / 0.68 / 115 |
| 277 | -3.4% / -0.63 / 210 | 3.0% / 0.72 / 245 | -3.2% / -0.35 / 264 | 9.4% / 2.16 / 239 | 24.9% / 2.60 / 221 |
| 278 | 5.1% / 1.03 / 109 | 0.4% / 0.12 / 81 | -1.0% / -0.15 / 70 | 6.0% / 1.22 / 130 | 14.3% / 1.80 / 114 |
| 279 | 4.0% / 0.61 / 84 | 10.3% / 1.26 / 106 | 4.8% / 0.40 / 105 | 13.3% / 1.83 / 98 | 10.1% / 0.80 / 95 |
| 280 | 0.8% / 0.14 / 102 | 9.8% / 1.15 / 118 | 6.6% / 0.48 / 112 | 15.1% / 1.98 / 110 | 13.1% / 0.96 / 106 |
| 281 | 8.6% / 0.64 / 188 | 0.0% / 0.05 / 180 | 33.6% / 1.14 / 166 | 6.2% / 0.63 / 171 | 20.6% / 1.12 / 171 |
| 282 | 7.8% / 1.21 / 91 | 2.3% / 0.40 / 100 | 4.5% / 0.44 / 96 | 10.2% / 1.72 / 96 | 8.1% / 0.79 / 91 |
| 283 | 26.9% / 2.04 / 276 | -2.5% / -0.21 / 322 | 14.2% / 0.67 / 310 | -2.4% / -0.23 / 331 | 22.9% / 1.37 / 306 |
| 284 | -0.8% / -0.12 / 213 | 3.3% / 0.78 / 252 | -5.6% / -0.67 / 268 | 6.6% / 1.56 / 273 | 25.5% / 2.56 / 238 |
| 285 | 3.5% / 0.52 / 104 | 10.5% / 1.36 / 117 | 14.1% / 0.99 / 120 | 11.6% / 1.64 / 118 | -1.0% / -0.02 / 118 |
| 286 | 2.7% / 0.32 / 108 | -3.4% / -0.43 / 120 | 12.2% / 0.85 / 114 | 6.1% / 0.77 / 121 | 29.3% / 1.82 / 120 |
| 287 | 3.4% / 0.67 / 125 | 2.0% / 0.55 / 90 | 0.3% / 0.08 / 93 | 2.4% / 0.48 / 160 | 17.1% / 2.01 / 126 |
| 288 | 1.9% / 0.25 / 154 | -5.1% / -0.66 / 166 | 12.4% / 0.86 / 167 | 0.3% / 0.08 / 160 | 36.1% / 2.25 / 150 |
| 289 | 15.4% / 1.23 / 226 | -7.9% / -0.83 / 221 | 14.9% / 0.77 / 295 | 6.4% / 0.75 / 223 | 25.0% / 1.51 / 229 |
| 290 | 1.8% / 0.32 / 166 | 4.5% / 0.90 / 193 | 1.2% / 0.17 / 157 | 11.9% / 2.30 / 181 | 9.0% / 1.05 / 156 |
| 291 | -3.8% / -0.94 / 137 | -1.9% / -0.62 / 134 | 3.2% / 0.51 / 127 | 8.7% / 2.41 / 122 | 15.1% / 2.06 / 138 |
| 292 | 6.5% / 1.04 / 215 | -1.0% / -0.15 / 207 | -3.5% / -0.36 / 194 | 8.8% / 1.58 / 208 | 22.7% / 2.02 / 287 |
| 293 | 28.2% / 1.94 / 378 | -6.0% / -0.57 / 417 | 5.4% / 0.33 / 418 | -3.9% / -0.34 / 456 | 43.0% / 2.16 / 362 |
| 294 | 3.9% / 0.90 / 29 | -2.4% / -0.52 / 48 | 9.4% / 0.99 / 33 | 9.9% / 1.94 / 36 | 5.5% / 0.65 / 36 |
| 295 | -3.7% / -0.79 / 170 | 0.1% / 0.04 / 173 | 0.4% / 0.09 / 163 | 5.2% / 1.32 / 173 | 25.4% / 2.74 / 177 |
| 296 | -0.8% / -0.14 / 145 | 1.3% / 0.39 / 162 | -3.4% / -0.50 / 147 | 8.7% / 2.30 / 164 | 16.7% / 2.14 / 151 |
| 297 | 22.2% / 1.86 / 220 | 5.3% / 0.66 / 230 | 20.4% / 1.01 / 236 | -2.7% / -0.30 / 246 | 11.0% / 0.77 / 243 |
| 298 | 15.8% / 1.36 / 145 | -6.3% / -0.72 / 162 | 22.5% / 1.08 / 173 | 3.4% / 0.40 / 160 | 24.9% / 1.46 / 151 |
| 299 | -0.8% / -0.06 / 317 | 2.9% / 0.54 / 330 | -1.2% / -0.04 / 318 | 10.6% / 1.87 / 336 | 23.1% / 2.13 / 335 |
| 300 | 0.1% / 0.05 / 106 | 0.3% / 0.13 / 113 | 0.1% / 0.05 / 107 | 5.9% / 1.87 / 124 | 12.8% / 1.98 / 113 |
| 301 | 0.1% / 0.05 / 161 | 8.0% / 1.21 / 179 | 9.1% / 0.79 / 172 | 9.0% / 1.65 / 174 | 6.0% / 0.63 / 169 |
| 302 | -0.4% / -0.04 / 206 | 4.3% / 1.04 / 242 | 3.7% / 0.42 / 233 | 12.2% / 2.42 / 258 | 10.6% / 1.23 / 222 |
| 303 | 5.3% / 0.93 / 164 | 2.8% / 0.73 / 182 | 3.5% / 0.47 / 180 | 3.0% / 0.86 / 198 | 11.3% / 1.40 / 191 |
| 304 | 27.1% / 2.26 / 378 | -2.2% / -0.29 / 392 | -11.3% / -0.73 / 398 | 10.8% / 1.51 / 385 | 25.0% / 1.79 / 384 |
| 305 | 13.1% / 1.39 / 352 | -1.0% / -0.14 / 403 | -6.5% / -0.53 / 371 | 6.3% / 1.14 / 402 | 23.5% / 2.02 / 376 |
| 306 | 3.0% / 0.40 / 387 | 2.8% / 0.47 / 414 | -3.0% / -0.15 / 376 | 9.4% / 1.60 / 396 | 26.3% / 2.30 / 385 |
| 307 | 1.9% / 0.35 / 174 | 3.1% / 0.80 / 215 | 0.3% / 0.08 / 190 | 9.0% / 2.05 / 217 | 10.9% / 1.37 / 186 |
| 308 | 17.5% / 1.58 / 327 | -2.3% / -0.32 / 348 | -5.5% / -0.28 / 297 | 13.8% / 1.87 / 329 | 22.7% / 1.83 / 320 |
| 309 | 2.5% / 0.47 / 170 | 1.2% / 0.32 / 197 | 5.3% / 0.66 / 177 | 8.6% / 1.99 / 203 | 8.3% / 1.13 / 164 |
| 310 | -4.7% / -2.50 / 58 | 0.4% / 0.18 / 67 | 5.2% / 1.05 / 71 | 3.9% / 1.47 / 80 | 9.2% / 1.83 / 74 |
| 311 | 17.3% / 1.48 / 125 | -7.2% / -0.87 / 136 | 6.2% / 0.41 / 128 | 5.6% / 0.64 / 128 | 29.8% / 1.75 / 128 |
| 312 | 3.2% / 0.74 / 38 | -3.8% / -0.74 / 59 | 9.3% / 0.93 / 46 | 12.6% / 2.22 / 44 | 5.4% / 0.69 / 41 |
| 313 | 1.6% / 0.32 / 146 | 1.8% / 0.50 / 171 | 3.0% / 0.45 / 174 | 2.3% / 0.68 / 181 | 14.6% / 1.80 / 173 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_0026` | 1 | n/a | n/a/n/a | n/a/n/a |
| 1 | `cfg_0a81` | 17 | 0.81 | 0.83/0.89 | 0.73/0.77 |
| 2 | `cfg_8ae7` | 11 | 0.85 | 0.88/0.93 | 0.82/0.91 |
| 3 | `cfg_b8af` | 6 | 0.89 | 0.88/0.93 | 0.81/0.89 |
| 4 | `cfg_9679` | 5 | 0.83 | 0.90/0.95 | 0.93/0.94 |
| 5 | `cfg_0186` | 12 | 0.82 | 0.79/0.96 | 0.74/0.92 |
| 6 | `cfg_3f4d` | 17 | 0.80 | 0.83/0.91 | 0.77/0.89 |
| 7 | `cfg_01f3` | 10 | 0.85 | 0.88/0.95 | 0.78/0.92 |
| 8 | `cfg_c797` | 14 | 0.81 | 0.83/0.86 | 0.82/0.86 |
| 9 | `cfg_89d5` | 22 | 0.82 | 0.79/0.85 | 0.67/0.70 |
| 10 | `cfg_eb29` | 10 | 0.81 | 0.83/0.91 | 0.71/0.82 |
| 11 | `cfg_6b89` | 14 | 0.83 | 0.89/0.92 | 0.86/0.90 |
| 12 | `cfg_da4f` | 9 | 0.85 | 0.79/0.87 | 0.81/0.89 |
| 13 | `cfg_db76` | 7 | 0.83 | 0.91/0.93 | 0.94/0.96 |
| 14 | `cfg_0517` | 6 | 0.82 | 0.82/0.83 | 0.73/0.75 |
| 15 | `cfg_e007` | 8 | 0.83 | 0.89/0.94 | 0.79/0.88 |
| 16 | `cfg_053a` | 5 | 0.92 | 0.92/0.93 | 0.91/0.93 |
| 17 | `cfg_c645` | 38 | 0.80 | 0.90/0.93 | 0.80/0.90 |
| 18 | `cfg_be6f` | 3 | 0.83 | 0.79/0.87 | 0.57/0.74 |
| 19 | `cfg_3184` | 2 | 0.87 | 0.90/0.90 | 0.83/0.83 |
| 20 | `cfg_08b9` | 4 | 0.86 | 0.93/0.94 | 0.84/0.84 |
| 21 | `cfg_63dc` | 2 | 0.84 | 0.64/0.64 | 0.64/0.64 |
| 22 | `cfg_b049` | 4 | 0.89 | 0.89/0.92 | 0.80/0.84 |
| 23 | `cfg_c2ef` | 3 | 0.88 | 0.82/0.83 | 0.74/0.76 |
| 24 | `cfg_8367` | 6 | 0.84 | 0.91/0.93 | 0.82/0.85 |
| 25 | `cfg_0a0a` | 1 | n/a | n/a/n/a | n/a/n/a |
| 26 | `cfg_6c56` | 11 | 0.83 | 0.90/0.92 | 0.79/0.96 |
| 27 | `cfg_0a58` | 2 | 0.88 | 0.77/0.77 | 0.76/0.76 |
| 28 | `cfg_4278` | 18 | 0.81 | 0.81/0.88 | 0.78/0.86 |
| 29 | `cfg_b445` | 25 | 0.80 | 0.87/0.96 | 0.75/0.95 |
| 30 | `cfg_d626` | 10 | 0.88 | 0.92/0.93 | 0.90/0.91 |
| 31 | `cfg_b973` | 16 | 0.82 | 0.90/0.96 | 0.77/0.90 |
| 32 | `cfg_8724` | 3 | 0.89 | 0.87/0.88 | 0.79/0.79 |
| 33 | `cfg_30df` | 15 | 0.81 | 0.87/0.96 | 0.80/0.98 |
| 34 | `cfg_8e10` | 6 | 0.83 | 0.88/0.89 | 0.79/0.81 |
| 35 | `cfg_1260` | 2 | 0.83 | 0.89/0.89 | 0.83/0.83 |
| 36 | `cfg_f6ce` | 3 | 0.89 | 0.90/0.94 | 0.77/0.85 |
| 37 | `cfg_147d` | 4 | 0.88 | 0.87/0.91 | 0.79/0.84 |
| 38 | `cfg_9fbb` | 8 | 0.90 | 0.87/0.90 | 0.82/0.87 |
| 39 | `cfg_1625` | 2 | 0.91 | 0.93/0.93 | 0.87/0.87 |
| 40 | `cfg_b12d` | 3 | 0.93 | 0.87/0.89 | 0.81/0.87 |
| 41 | `cfg_9ff2` | 2 | 0.94 | 0.94/0.94 | 0.84/0.84 |
| 42 | `cfg_636b` | 12 | 0.84 | 0.82/0.90 | 0.72/0.86 |
| 43 | `cfg_7943` | 2 | 0.93 | 0.92/0.92 | 0.81/0.81 |
| 44 | `cfg_5971` | 2 | 0.84 | 0.78/0.78 | 0.73/0.73 |
| 45 | `cfg_b049` | 12 | 0.86 | 0.94/0.97 | 0.91/0.95 |
| 46 | `cfg_24e0` | 13 | 0.84 | 0.91/0.93 | 0.79/0.90 |
| 47 | `cfg_1e43` | 2 | 0.91 | 0.96/0.96 | 0.92/0.92 |
| 48 | `cfg_a4a0` | 8 | 0.80 | 0.87/0.92 | 0.76/0.79 |
| 49 | `cfg_ab57` | 15 | 0.81 | 0.89/0.91 | 0.87/0.95 |
| 50 | `cfg_6811` | 6 | 0.90 | 0.94/0.95 | 0.88/0.89 |
| 51 | `cfg_a813` | 7 | 0.87 | 0.91/0.95 | 0.86/0.91 |
| 52 | `cfg_faf1` | 3 | 0.90 | 0.91/0.93 | 0.82/0.85 |
| 53 | `cfg_acaf` | 3 | 0.90 | 0.92/0.94 | 0.88/0.91 |
| 54 | `cfg_5799` | 6 | 0.89 | 0.85/0.91 | 0.86/0.96 |
| 55 | `cfg_d292` | 3 | 0.92 | 0.90/0.92 | 0.75/0.79 |
| 56 | `cfg_69c6` | 8 | 0.91 | 0.93/0.96 | 0.82/0.92 |
| 57 | `cfg_23b5` | 3 | 0.83 | 0.79/0.85 | 0.61/0.70 |
| 58 | `cfg_8327` | 3 | 0.92 | 0.90/0.95 | 0.84/0.91 |
| 59 | `cfg_2787` | 2 | 0.88 | 0.90/0.90 | 0.82/0.82 |
| 60 | `cfg_d20d` | 5 | 0.83 | 0.90/0.91 | 0.76/0.79 |
| 61 | `cfg_9287` | 6 | 0.88 | 0.89/0.92 | 0.82/0.86 |
| 62 | `cfg_5716` | 6 | 0.81 | 0.87/0.88 | 0.72/0.76 |
| 63 | `cfg_9f2f` | 19 | 0.81 | 0.90/0.96 | 0.82/0.94 |
| 64 | `cfg_d0b1` | 3 | 0.89 | 0.79/0.88 | 0.76/0.86 |
| 65 | `cfg_8d19` | 3 | 0.88 | 0.80/0.84 | 0.73/0.76 |
| 66 | `cfg_dc81` | 2 | 0.95 | 0.95/0.95 | 0.84/0.84 |
| 67 | `cfg_8f3f` | 8 | 0.83 | 0.84/0.92 | 0.76/0.87 |
| 68 | `cfg_305e` | 3 | 0.88 | 0.88/0.89 | 0.85/0.86 |
| 69 | `cfg_3101` | 1 | n/a | n/a/n/a | n/a/n/a |
| 70 | `cfg_3185` | 1 | n/a | n/a/n/a | n/a/n/a |
| 71 | `cfg_3298` | 2 | 0.91 | 0.89/0.89 | 0.77/0.77 |
| 72 | `cfg_3306` | 2 | 0.92 | 0.92/0.92 | 0.79/0.79 |
| 73 | `cfg_33f5` | 1 | n/a | n/a/n/a | n/a/n/a |
| 74 | `cfg_eadd` | 2 | 0.97 | 0.94/0.94 | 0.96/0.96 |
| 75 | `cfg_34d1` | 1 | n/a | n/a/n/a | n/a/n/a |
| 76 | `cfg_9d82` | 2 | 0.83 | 0.87/0.87 | 0.84/0.84 |
| 77 | `cfg_9480` | 2 | 0.92 | 0.94/0.94 | 0.81/0.81 |
| 78 | `cfg_9fb1` | 3 | 0.84 | 0.91/0.93 | 0.82/0.85 |
| 79 | `cfg_ca2b` | 6 | 0.82 | 0.77/0.84 | 0.65/0.78 |
| 80 | `cfg_38da` | 6 | 0.81 | 0.82/0.84 | 0.73/0.77 |
| 81 | `cfg_38e4` | 1 | n/a | n/a/n/a | n/a/n/a |
| 82 | `cfg_397d` | 2 | 0.93 | 0.91/0.91 | 0.82/0.82 |
| 83 | `cfg_b99e` | 3 | 0.88 | 0.90/0.93 | 0.90/0.91 |
| 84 | `cfg_7c04` | 4 | 0.86 | 0.84/0.86 | 0.71/0.73 |
| 85 | `cfg_502c` | 3 | 0.88 | 0.92/0.93 | 0.84/0.88 |
| 86 | `cfg_4059` | 1 | n/a | n/a/n/a | n/a/n/a |
| 87 | `cfg_4084` | 3 | 0.87 | 0.92/0.93 | 0.85/0.87 |
| 88 | `cfg_c242` | 2 | 0.85 | 0.86/0.86 | 0.74/0.74 |
| 89 | `cfg_6552` | 4 | 0.83 | 0.90/0.92 | 0.77/0.83 |
| 90 | `cfg_4259` | 2 | 0.86 | 0.88/0.88 | 0.82/0.82 |
| 91 | `cfg_42f8` | 2 | 0.98 | 0.98/0.98 | 0.95/0.95 |
| 92 | `cfg_4302` | 2 | 0.88 | 0.89/0.89 | 0.80/0.80 |
| 93 | `cfg_a795` | 8 | 0.86 | 0.93/0.96 | 0.79/0.96 |
| 94 | `cfg_d935` | 3 | 0.87 | 0.84/0.91 | 0.75/0.85 |
| 95 | `cfg_45bc` | 3 | 0.84 | 0.88/0.92 | 0.67/0.77 |
| 96 | `cfg_4c77` | 3 | 0.91 | 0.88/0.89 | 0.76/0.80 |
| 97 | `cfg_a2f1` | 7 | 0.87 | 0.88/0.93 | 0.80/0.92 |
| 98 | `cfg_4981` | 2 | 0.96 | 0.97/0.97 | 0.95/0.95 |
| 99 | `cfg_eead` | 4 | 0.83 | 0.82/0.85 | 0.71/0.78 |
| 100 | `cfg_4c8a` | 2 | 0.82 | 0.75/0.75 | 0.61/0.61 |
| 101 | `cfg_b9ef` | 4 | 0.87 | 0.90/0.96 | 0.83/0.93 |
| 102 | `cfg_bb98` | 4 | 0.84 | 0.85/0.97 | 0.78/0.93 |
| 103 | `cfg_5017` | 1 | n/a | n/a/n/a | n/a/n/a |
| 104 | `cfg_f2ea` | 2 | 0.83 | 0.77/0.77 | 0.73/0.73 |
| 105 | `cfg_9074` | 2 | 0.83 | 0.78/0.78 | 0.63/0.63 |
| 106 | `cfg_54a0` | 1 | n/a | n/a/n/a | n/a/n/a |
| 107 | `cfg_5d6d` | 3 | 0.83 | 0.85/0.87 | 0.73/0.78 |
| 108 | `cfg_56a6` | 1 | n/a | n/a/n/a | n/a/n/a |
| 109 | `cfg_c4e9` | 4 | 0.84 | 0.82/0.86 | 0.98/0.99 |
| 110 | `cfg_5d3b` | 1 | n/a | n/a/n/a | n/a/n/a |
| 111 | `cfg_5e31` | 1 | n/a | n/a/n/a | n/a/n/a |
| 112 | `cfg_5f18` | 1 | n/a | n/a/n/a | n/a/n/a |
| 113 | `cfg_5f42` | 1 | n/a | n/a/n/a | n/a/n/a |
| 114 | `cfg_f76b` | 2 | 0.83 | 0.90/0.90 | 0.85/0.85 |
| 115 | `cfg_60d2` | 1 | n/a | n/a/n/a | n/a/n/a |
| 116 | `cfg_620a` | 2 | 0.97 | 0.99/0.99 | 0.99/0.99 |
| 117 | `cfg_63ee` | 3 | 0.85 | 0.83/0.87 | 0.77/0.82 |
| 118 | `cfg_64a0` | 2 | 0.83 | 0.87/0.87 | 0.70/0.70 |
| 119 | `cfg_64b0` | 3 | 0.92 | 0.91/0.93 | 0.84/0.85 |
| 120 | `cfg_64bd` | 1 | n/a | n/a/n/a | n/a/n/a |
| 121 | `cfg_c0eb` | 2 | 0.93 | 0.88/0.88 | 0.75/0.75 |
| 122 | `cfg_67b1` | 2 | 0.82 | 0.84/0.84 | 0.77/0.77 |
| 123 | `cfg_67c1` | 1 | n/a | n/a/n/a | n/a/n/a |
| 124 | `cfg_68df` | 1 | n/a | n/a/n/a | n/a/n/a |
| 125 | `cfg_6c68` | 1 | n/a | n/a/n/a | n/a/n/a |
| 126 | `cfg_6d15` | 1 | n/a | n/a/n/a | n/a/n/a |
| 127 | `cfg_7339` | 3 | 0.93 | 0.97/0.98 | 0.93/0.96 |
| 128 | `cfg_88f2` | 2 | 0.87 | 0.78/0.78 | 0.74/0.74 |
| 129 | `cfg_74cf` | 2 | 0.91 | 0.90/0.90 | 0.84/0.84 |
| 130 | `cfg_78e1` | 1 | n/a | n/a/n/a | n/a/n/a |
| 131 | `cfg_d694` | 2 | 0.87 | 0.89/0.89 | 0.83/0.83 |
| 132 | `cfg_85ab` | 2 | 0.89 | 0.84/0.84 | 0.76/0.76 |
| 133 | `cfg_8463` | 2 | 0.86 | 0.80/0.80 | 0.69/0.69 |
| 134 | `cfg_9316` | 2 | 0.94 | 0.95/0.95 | 0.93/0.93 |
| 135 | `cfg_7ee8` | 2 | 0.86 | 0.81/0.81 | 0.86/0.86 |
| 136 | `cfg_81c7` | 1 | n/a | n/a/n/a | n/a/n/a |
| 137 | `cfg_97ab` | 4 | 0.85 | 0.89/0.90 | 0.90/0.91 |
| 138 | `cfg_8764` | 1 | n/a | n/a/n/a | n/a/n/a |
| 139 | `cfg_88bc` | 1 | n/a | n/a/n/a | n/a/n/a |
| 140 | `cfg_e5b0` | 2 | 0.93 | 0.95/0.95 | 0.86/0.86 |
| 141 | `cfg_8b16` | 1 | n/a | n/a/n/a | n/a/n/a |
| 142 | `cfg_8b70` | 1 | n/a | n/a/n/a | n/a/n/a |
| 143 | `cfg_8c64` | 3 | 0.85 | 0.85/0.85 | 0.82/0.83 |
| 144 | `cfg_d3a0` | 2 | 0.89 | 0.91/0.91 | 0.78/0.78 |
| 145 | `cfg_9956` | 1 | n/a | n/a/n/a | n/a/n/a |
| 146 | `cfg_9d16` | 1 | n/a | n/a/n/a | n/a/n/a |
| 147 | `cfg_a025` | 1 | n/a | n/a/n/a | n/a/n/a |
| 148 | `cfg_a170` | 2 | 0.86 | 0.92/0.92 | 0.89/0.89 |
| 149 | `cfg_a1e3` | 2 | 0.89 | 0.87/0.87 | 0.74/0.74 |
| 150 | `cfg_a521` | 1 | n/a | n/a/n/a | n/a/n/a |
| 151 | `cfg_a762` | 2 | 0.90 | 0.88/0.88 | 0.76/0.76 |
| 152 | `cfg_a7b2` | 1 | n/a | n/a/n/a | n/a/n/a |
| 153 | `cfg_a807` | 1 | n/a | n/a/n/a | n/a/n/a |
| 154 | `cfg_ac42` | 1 | n/a | n/a/n/a | n/a/n/a |
| 155 | `cfg_ac8c` | 2 | 0.97 | 0.97/0.97 | 0.95/0.95 |
| 156 | `cfg_ae7e` | 4 | 0.82 | 0.81/0.82 | 0.62/0.62 |
| 157 | `cfg_d9dd` | 2 | 0.85 | 0.76/0.76 | 0.74/0.74 |
| 158 | `cfg_b9d3` | 1 | n/a | n/a/n/a | n/a/n/a |
| 159 | `cfg_babd` | 1 | n/a | n/a/n/a | n/a/n/a |
| 160 | `cfg_bbb8` | 1 | n/a | n/a/n/a | n/a/n/a |
| 161 | `cfg_bbdb` | 1 | n/a | n/a/n/a | n/a/n/a |
| 162 | `cfg_be0d` | 1 | n/a | n/a/n/a | n/a/n/a |
| 163 | `cfg_be40` | 1 | n/a | n/a/n/a | n/a/n/a |
| 164 | `cfg_c281` | 1 | n/a | n/a/n/a | n/a/n/a |
| 165 | `cfg_c325` | 1 | n/a | n/a/n/a | n/a/n/a |
| 166 | `cfg_ebdd` | 2 | 0.95 | 0.93/0.93 | 0.83/0.83 |
| 167 | `cfg_c9d8` | 1 | n/a | n/a/n/a | n/a/n/a |
| 168 | `cfg_ce16` | 3 | 0.88 | 0.90/0.92 | 0.73/0.78 |
| 169 | `cfg_fb8e` | 2 | 0.92 | 0.95/0.95 | 0.83/0.83 |
| 170 | `cfg_d3d6` | 1 | n/a | n/a/n/a | n/a/n/a |
| 171 | `cfg_da63` | 1 | n/a | n/a/n/a | n/a/n/a |
| 172 | `cfg_dd5d` | 2 | 0.97 | 0.96/0.96 | 0.90/0.90 |
| 173 | `cfg_e253` | 1 | n/a | n/a/n/a | n/a/n/a |
| 174 | `cfg_e671` | 1 | n/a | n/a/n/a | n/a/n/a |
| 175 | `cfg_e702` | 1 | n/a | n/a/n/a | n/a/n/a |
| 176 | `cfg_e839` | 1 | n/a | n/a/n/a | n/a/n/a |
| 177 | `cfg_ea5b` | 1 | n/a | n/a/n/a | n/a/n/a |
| 178 | `cfg_eb18` | 1 | n/a | n/a/n/a | n/a/n/a |
| 179 | `cfg_f269` | 1 | n/a | n/a/n/a | n/a/n/a |
| 180 | `cfg_f96b` | 2 | 0.90 | 0.92/0.92 | 0.80/0.80 |
| 181 | `cfg_f845` | 1 | n/a | n/a/n/a | n/a/n/a |
| 182 | `cfg_fa90` | 1 | n/a | n/a/n/a | n/a/n/a |
| 183 | `cfg_fcae` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 6.121e-04 over 5184 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 507.0, participation ratio 8.2, 95%-variance components 167 (rank bound T = 1259); raw grid 5184; raw + known prior 420144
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
