# Screening funnel -- ma_rty_v1 (development stages only)

- Code: `da230f9080e6` (dirty working tree: True, diff sha256 `624c70d0f7e5`)
- Config: `configs/funnel/ma_funnel_rty_v1.yaml` sha256 `693817390e3ea3d3`; seed 2026120112
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'ES': '2026-10-16', 'RTY': '2026-10-16'}
- Frozen manifest sha256: `1c3e980b8a4a21a2` (102 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No MA crossover has been scored on RTY futures. RTY 2023-2024 gated other families (Donchian v2, noise band, month-end and more), and the researcher has read those results; the ES/NQ MA v1 results (2023-2024 and their 2025+ holdout) and the GC/CL/6E MA v2 results were seen before this run. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No MA crossover metrics have been computed on RTY futures 2025+. The ES/NQ MA holdout (2026-11-30) and the GC MA v2 holdout (2026-12-01) were read, and other families were scored on RTY 2025+, so the researcher has seen how that period treated trend following.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 5184 | 5184 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 5184 | 5184 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 5184 | 5156 | 28 | 0 |  | 5021 | 99.46 | 99.46 |  |
| 3 performance & risk | hard_gate | 5156 | 185 | 4971 | 0 |  | 0 | 3.57 | 3.59 |  |
| 4 parameter stability | hard_gate | 185 | 182 | 3 | 0 |  | 0 | 3.51 | 98.38 |  |
| 5 time stability | hard_gate | 182 | 182 | 0 | 0 |  | 182 | 3.51 | 100.00 |  |
| 6 deduplication | dedup | 182 | 102 |  |  | 80 |  | 1.97 | 56.04 | best 2 per cluster |
| 7 execution stress | hard_gate | 102 | 102 | 0 | 0 |  | 0 | 1.97 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 102 |  |  |  |  |  |  |  | diagnostic only: unverified: 102 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 28 |
| s3:hard_reject:max_drawdown | 2075 |
| s3:hard_reject:net_return | 2947 |
| s3:hard_reject:sharpe | 4969 |
| s4:hard_reject:local_median_sharpe | 3 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | cross/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_9af9` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 472/0/730 | 1202 | 165.4% | 21.6% | 1.07 | -17.4% | 280 | 1.34 | 72.5% | 530.9 | 7/7 | 1.00 | 0.80 | 0.28 | 5 | 60.3% | 0.43 | 0.59 | 138.0% | 112.0% | 109.2% | 149.5%/86.9% | 5.8 (interpolated) | pass | 0.115 (unverified) | 0.58 |
| 2 | `cfg_eb29` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=off | 648/0/829 | 1477 | 151.1% | 20.2% | 0.97 | -18.9% | 493 | 1.28 | 82.4% | 649.9 | 6/6 | 1.00 | 0.78 | 0.19 | 4 | 39.7% | 0.52 | 0.61 | 122.4% | 96.2% | 139.3% | 129.9%/84.1% | 4.8 (interpolated) | pass | 0.078 (unverified) | 0.62 |
| 3 | `cfg_22fd` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 338/0/688 | 1026 | 117.1% | 16.8% | 0.96 | -17.8% | 219 | 1.32 | 67.9% | 457.0 | 7/7 | 1.00 | 0.85 | 0.11 | 5 | 62.4% | 0.47 | 0.52 | 98.7% | 80.8% | 119.0% | 97.7%/66.3% | 5.6 (interpolated) | pass | 0.076 (unverified) | 0.50 |
| 4 | `cfg_bd98` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 134/0/371 | 505 | 75.3% | 11.9% | 0.94 | -9.4% | 186 | 1.41 | 34.2% | 228.8 | 7/7 | 1.00 | 0.82 | 0.12 | 5 | 40.1% | 0.45 | 0.63 | 70.1% | 62.0% | 80.5% | 68.3%/49.8% | 7.6 (interpolated) | pass | 0.068 (unverified) | 1.22 |
| 5 | `cfg_b57c` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 836/0/700 | 1536 | 201.5% | 24.7% | 1.15 | -19.0% | 217 | 1.33 | 78.9% | 687.1 | 7/7 | 1.00 | 0.77 | 0.38 | 5 | 64.6% | 0.45 | 0.52 | 164.1% | 130.4% | 151.2% | 160.8%/99.2% | 5.4 (interpolated) | pass | 0.156 (unverified) | 0.54 |
| 6 | `cfg_39ae` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 187/0/589 | 776 | 159.9% | 21.1% | 1.10 | -13.8% | 178 | 1.47 | 57.2% | 348.7 | 7/7 | 1.00 | 0.51 | 0.60 | 5 | 99.5% | 0.38 | 0.57 | 139.6% | 128.1% | 77.7% | 138.2%/101.8% | 8.2 (interpolated) | pass | 0.126 (unverified) | 0.87 |
| 7 | `cfg_d5dd` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 168/0/343 | 511 | 76.6% | 12.1% | 0.92 | -10.5% | 258 | 1.45 | 37.3% | 229.4 | 7/7 | 1.00 | 0.84 | 0.08 | 4 | 29.6% | 0.50 | 0.69 | 69.0% | 63.4% | 91.4% | 69.6%/48.2% | 7.6 (interpolated) | pass | 0.062 (unverified) | 0.56 |
| 8 | `cfg_aca0` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 606/0/718 | 1324 | 184.0% | 23.2% | 1.11 | -23.3% | 195 | 1.32 | 75.1% | 589.4 | 7/7 | 1.00 | 0.87 | 0.25 | 5 | 118.4% | 0.36 | 0.56 | 154.8% | 129.7% | 180.4% | 161.1%/110.1% | 5.7 (interpolated) | pass | 0.137 (unverified) | 0.78 |
| 9 | `cfg_e512` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=off | 428/0/789 | 1217 | 97.0% | 14.5% | 0.81 | -16.8% | 372 | 1.23 | 75.5% | 543.3 | 6/6 | 1.00 | 0.77 | 0.04 | 5 | 52.3% | 0.46 | 0.61 | 78.1% | 61.4% | 146.3% | 87.4%/59.8% | 4.3 (interpolated) | pass | 0.039 (unverified) | 0.67 |
| 10 | `cfg_7c76` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 243/0/358 | 601 | 69.3% | 11.1% | 0.85 | -11.2% | 207 | 1.36 | 39.6% | 269.2 | 7/7 | 1.00 | 0.78 | 0.06 | 5 | 26.0% | 0.53 | 0.77 | 62.3% | 52.7% | 105.3% | 62.3%/41.5% | 6.2 (interpolated) | pass | 0.044 (unverified) | 0.86 |
| 11 | `cfg_6687` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 166/0/428 | 594 | 69.8% | 11.2% | 0.83 | -15.3% | 454 | 1.31 | 38.2% | 268.2 | 6/6 | 1.00 | 0.75 | 0.08 | 5 | 26.9% | 0.53 | 0.72 | 61.8% | 55.8% | 97.1% | 66.3%/46.6% | 6.4 (interpolated) | pass | 0.042 (unverified) | 0.95 |
| 12 | `cfg_42a5` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 206/0/402 | 608 | 72.5% | 11.5% | 0.84 | -12.1% | 301 | 1.35 | 41.4% | 273.5 | 6/6 | 1.00 | 0.74 | 0.10 | 4 | 12.7% | 0.76 | 0.80 | 65.1% | 56.6% | 103.1% | 62.3%/46.3% | 6.4 (interpolated) | pass | 0.043 (unverified) | 0.63 |
| 13 | `cfg_f7b6` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=off | 632/0/401 | 1033 | 136.4% | 18.8% | 0.89 | -18.7% | 277 | 1.25 | 92.1% | 455.2 | 6/6 | 1.00 | 0.88 | 0.01 | 4 | 40.8% | 0.54 | 0.72 | 118.0% | 94.0% | 138.9% | 116.9%/63.5% | 5.8 (interpolated) | pass | 0.054 (unverified) | 0.81 |
| 14 | `cfg_0b86` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 871/0/684 | 1555 | 154.2% | 20.5% | 1.03 | -19.6% | 232 | 1.26 | 77.5% | 695.0 | 6/6 | 1.00 | 0.79 | 0.24 | 5 | 69.9% | 0.39 | 0.63 | 122.2% | 94.2% | 163.7% | 143.7%/91.3% | 4.6 (interpolated) | pass | 0.100 (unverified) | 0.70 |
| 15 | `cfg_8f56` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=off | 102/0/179 | 281 | 75.4% | 11.9% | 0.92 | -14.0% | 285 | 1.47 | 39.2% | 126.4 | 5/5 | 1.00 | 0.81 | 0.11 | 4 | 24.5% | 0.61 | 0.82 | 70.4% | 67.3% | 86.7% | 68.1%/47.1% | 12.8 (interpolated) | pass | 0.062 (unverified) | 0.75 |
| 16 | `cfg_618a` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 283/0/745 | 1028 | 81.8% | 12.7% | 0.79 | -21.0% | 162 | 1.22 | 61.6% | 466.1 | 7/7 | 1.00 | 0.61 | 0.17 | 5 | 40.4% | 0.42 | 0.61 | 65.3% | 50.6% | 93.9% | 68.6%/48.7% | 4.4 (interpolated) | pass | 0.036 (unverified) | 0.96 |
| 17 | `cfg_b999` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 135/0/193 | 328 | 81.1% | 12.6% | 0.89 | -14.1% | 169 | 1.45 | 45.1% | 147.5 | 6/6 | 1.00 | 0.74 | 0.15 | 4 | 25.5% | 0.63 | 0.76 | 76.0% | 70.2% | 86.9% | 69.7%/51.8% | 11.9 (interpolated) | pass | 0.055 (unverified) | 1.24 |
| 18 | `cfg_b12a` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 391/0/696 | 1087 | 122.9% | 17.4% | 1.01 | -19.4% | 318 | 1.32 | 68.4% | 487.3 | 7/7 | 1.00 | 0.72 | 0.29 | 5 | 67.9% | 0.45 | 0.46 | 103.6% | 84.9% | 68.3% | 106.9%/76.5% | 5.4 (interpolated) | pass | 0.094 (unverified) | 0.71 |
| 19 | `cfg_98bb` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=377, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 110/0/148 | 258 | 82.1% | 12.7% | 0.91 | -11.2% | 150 | 1.55 | 45.9% | 116.6 | 6/6 | 1.00 | 0.83 | 0.07 | 4 | 31.6% | 0.51 | 0.71 | 75.6% | 72.2% | 66.3% | 69.6%/49.5% | 14.6 (interpolated) | pass | 0.062 (unverified) | 1.08 |
| 20 | `cfg_cfe1` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=off | 191/0/372 | 563 | 119.0% | 17.0% | 0.88 | -15.5% | 266 | 1.33 | 70.2% | 252.2 | 5/5 | 1.00 | 0.85 | 0.03 | 4 | 42.6% | 0.50 | 0.77 | 107.5% | 95.5% | 126.7% | 104.4%/76.2% | 9.2 (interpolated) | pass | 0.052 (unverified) | 0.55 |
| 21 | `cfg_40f3` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=off | 278/0/235 | 513 | 75.6% | 11.9% | 0.84 | -10.1% | 205 | 1.30 | 47.5% | 231.4 | 6/6 | 1.00 | 0.76 | 0.08 | 5 | 32.5% | 0.48 | 0.70 | 67.9% | 59.8% | 78.7% | 71.9%/48.0% | 7.6 (interpolated) | pass | 0.043 (unverified) | 0.98 |
| 22 | `cfg_1020` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 321/0/417 | 738 | 66.3% | 10.7% | 0.77 | -9.6% | 339 | 1.29 | 44.6% | 330.3 | 6/6 | 1.00 | 0.71 | 0.06 | 4 | 11.9% | 0.75 | 0.85 | 53.5% | 44.0% | 112.4% | 58.1%/37.5% | 5.0 (interpolated) | pass | 0.030 (unverified) | 0.71 |
| 23 | `cfg_2c45` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=20 | 601/0/0 | 601 | 92.2% | 14.0% | 0.91 | -11.8% | 244 | 1.33 | 52.7% | 267.9 | 7/7 | 1.00 | 0.82 | 0.10 | 4 | 31.7% | 0.54 | 0.68 | 81.4% | 74.0% | 108.5% | 80.4%/59.5% | 7.4 (interpolated) | pass | 0.062 (unverified) | 1.03 |
| 24 | `cfg_318c` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=off | 421/0/420 | 841 | 148.0% | 19.9% | 0.94 | -20.6% | 286 | 1.30 | 87.3% | 377.2 | 6/6 | 1.00 | 0.79 | 0.15 | 4 | 59.4% | 0.45 | 0.67 | 129.5% | 117.6% | 144.6% | 123.9%/83.8% | 7.5 (interpolated) | pass | 0.070 (unverified) | 0.92 |
| 25 | `cfg_c1b3` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 179/0/137 | 316 | 84.9% | 13.1% | 0.92 | -15.4% | 162 | 1.50 | 47.7% | 144.5 | 7/7 | 1.00 | 0.71 | 0.20 | 4 | 34.4% | 0.52 | 0.63 | 78.0% | 73.5% | 79.6% | 73.8%/53.3% | 12.5 (interpolated) | pass | 0.064 (unverified) | 1.07 |
| 26 | `cfg_a5f6` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 352/0/159 | 511 | 85.4% | 13.1% | 0.90 | -9.5% | 174 | 1.35 | 48.6% | 229.8 | 8/8 | 1.00 | 0.80 | 0.10 | 5 | 34.8% | 0.48 | 0.68 | 76.7% | 69.3% | 89.6% | 77.8%/49.0% | 8.3 (interpolated) | pass | 0.057 (unverified) | 0.80 |
| 27 | `cfg_3276` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=89, direction=both, hold=overnight, stop=3.0, adx_filter=off | 1179/0/82 | 1261 | 131.0% | 18.2% | 0.83 | -23.8% | 255 | 1.22 | 102.5% | 551.6 | 6/6 | 1.00 | 0.76 | 0.08 | 4 | 43.0% | 0.48 | 0.71 | 108.2% | 82.7% | 162.8% | 108.4%/64.9% | 5.1 (interpolated) | pass | 0.043 (unverified) | 0.77 |
| 28 | `cfg_7e94` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=off | 517/0/778 | 1295 | 89.8% | 13.7% | 0.80 | -28.9% | 404 | 1.23 | 75.6% | 578.1 | 6/6 | 1.00 | 0.83 | -0.03 | 3 | 36.9% | 0.59 | 0.56 | 71.7% | 53.3% | 53.5% | 81.0%/52.7% | 3.9 (interpolated) | pass | 0.037 (unverified) | 0.63 |
| 29 | `cfg_f2d6` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=off | 274/0/435 | 709 | 148.2% | 20.0% | 0.98 | -15.0% | 287 | 1.31 | 77.6% | 316.2 | 6/6 | 1.00 | 0.65 | 0.33 | 4 | 56.5% | 0.44 | 0.63 | 136.0% | 123.2% | 76.0% | 133.7%/85.8% | 8.8 (interpolated) | pass | 0.080 (unverified) | 0.87 |
| 30 | `cfg_316d` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=off | 113/0/230 | 343 | 90.4% | 13.8% | 0.98 | -19.4% | 478 | 1.42 | 41.4% | 154.0 | 4/4 | 1.00 | 0.84 | 0.15 | 3 | 14.9% | 0.77 | 0.77 | 83.7% | 79.6% | 67.6% | 79.6%/53.9% | 12.1 (interpolated) | pass | 0.083 (unverified) | 0.80 |
| 31 | `cfg_204b` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=off | 251/0/406 | 657 | 99.8% | 14.9% | 0.76 | -19.0% | 171 | 1.25 | 79.7% | 294.4 | 6/6 | 1.00 | 0.68 | 0.08 | 4 | 39.4% | 0.50 | 0.90 | 90.0% | 80.5% | 140.2% | 95.7%/62.9% | 7.4 (interpolated) | pass | 0.030 (unverified) | 1.08 |
| 32 | `cfg_964b` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=off | 437/0/209 | 646 | 93.5% | 14.1% | 0.94 | -11.7% | 183 | 1.31 | 51.4% | 291.6 | 6/6 | 1.00 | 0.74 | 0.19 | 5 | 41.0% | 0.47 | 0.64 | 81.1% | 73.3% | 86.4% | 84.5%/61.9% | 7.1 (interpolated) | pass | 0.069 (unverified) | 0.87 |
| 33 | `cfg_c184` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 270/0/496 | 766 | 95.0% | 14.3% | 1.14 | -9.6% | 295 | 1.35 | 33.1% | 351.3 | 7/7 | 1.00 | 0.57 | 0.57 | 5 | 43.2% | 0.54 | 0.48 | 81.5% | 71.4% | 90.6% | 82.7%/67.0% | 6.0 (interpolated) | pass | 0.151 (unverified) | 0.88 |
| 34 | `cfg_c178` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 197/0/374 | 571 | 129.9% | 18.1% | 0.94 | -13.2% | 292 | 1.34 | 66.2% | 258.4 | 7/7 | 0.86 | 0.65 | 0.29 | 4 | 49.7% | 0.47 | 0.67 | 119.1% | 106.3% | 61.2% | 114.1%/84.2% | 9.8 (interpolated) | pass | 0.066 (unverified) | 0.75 |
| 35 | `cfg_572f` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=off | 973/0/322 | 1295 | 134.0% | 18.6% | 0.87 | -18.7% | 292 | 1.20 | 94.8% | 569.5 | 7/7 | 1.00 | 0.72 | 0.15 | 4 | 37.7% | 0.56 | 0.68 | 105.8% | 84.7% | 148.0% | 120.3%/76.2% | 4.9 (interpolated) | pass | 0.050 (unverified) | 0.48 |
| 36 | `cfg_b9f8` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=20 | 1026/0/0 | 1026 | 144.1% | 19.6% | 0.90 | -19.2% | 248 | 1.23 | 97.3% | 455.1 | 7/7 | 1.00 | 0.71 | 0.19 | 4 | 36.8% | 0.55 | 0.66 | 122.2% | 106.3% | 127.7% | 120.7%/77.6% | 6.2 (interpolated) | pass | 0.057 (unverified) | 0.77 |
| 37 | `cfg_3d5f` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=20 | 1202/0/0 | 1202 | 138.5% | 19.0% | 0.88 | -21.9% | 241 | 1.21 | 96.7% | 530.3 | 7/7 | 1.00 | 0.79 | 0.09 | 4 | 48.6% | 0.47 | 0.68 | 117.2% | 97.0% | 153.8% | 119.4%/75.9% | 5.3 (interpolated) | pass | 0.053 (unverified) | 0.78 |
| 38 | `cfg_1029` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 521/0/137 | 658 | 73.6% | 11.7% | 0.81 | -11.5% | 276 | 1.29 | 47.4% | 294.1 | 8/8 | 1.00 | 0.73 | 0.08 | 3 | 26.7% | 0.54 | 0.75 | 64.3% | 56.3% | 72.6% | 67.2%/43.3% | 6.1 (interpolated) | pass | 0.038 (unverified) | 1.00 |
| 39 | `cfg_e91b` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=55, direction=long, hold=overnight, stop=3.0, adx_filter=off | 596/0/50 | 646 | 90.7% | 13.8% | 0.88 | -14.2% | 190 | 1.27 | 55.6% | 290.9 | 7/7 | 1.00 | 0.81 | 0.07 | 4 | 27.2% | 0.63 | 0.69 | 78.6% | 69.4% | 87.5% | 79.0%/56.9% | 6.9 (interpolated) | pass | 0.055 (unverified) | 0.87 |
| 40 | `cfg_f4b0` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 159/0/546 | 705 | 102.8% | 15.2% | 0.94 | -12.1% | 225 | 1.39 | 57.1% | 317.3 | 6/6 | 0.83 | 0.79 | 0.15 | 5 | 63.9% | 0.32 | 0.62 | 89.9% | 77.6% | 56.7% | 92.8%/62.2% | 7.0 (interpolated) | pass | 0.071 (unverified) | 0.26 |
| 41 | `cfg_14b8` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=55, direction=both, hold=overnight, stop=3.0, adx_filter=off | 1195/0/97 | 1292 | 165.2% | 21.6% | 0.95 | -21.6% | 148 | 1.20 | 102.6% | 579.9 | 7/7 | 1.00 | 0.79 | 0.16 | 4 | 58.9% | 0.48 | 0.64 | 134.7% | 114.4% | 128.4% | 138.1%/95.6% | 5.5 (interpolated) | pass | 0.074 (unverified) | 0.78 |
| 42 | `cfg_a470` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=off | 145/0/317 | 462 | 56.2% | 9.3% | 0.75 | -15.5% | 380 | 1.37 | 41.0% | 208.6 | 5/5 | 1.00 | 0.64 | 0.11 | 4 | 24.2% | 0.52 | 0.84 | 49.3% | 43.7% | 56.8% | 49.4%/34.6% | 6.8 (interpolated) | pass | 0.029 (unverified) | 0.77 |
| 43 | `cfg_7895` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=20 | 540/0/0 | 540 | 70.3% | 11.2% | 0.76 | -13.1% | 225 | 1.25 | 51.4% | 241.1 | 7/7 | 1.00 | 0.59 | 0.17 | 3 | 20.4% | 0.65 | 0.78 | 60.4% | 55.1% | 62.8% | 62.9%/42.8% | 6.8 (interpolated) | pass | 0.030 (unverified) | 0.90 |
| 44 | `cfg_b050` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=both, hold=overnight, stop=3.0, adx_filter=off | 895/0/131 | 1026 | 120.6% | 17.2% | 0.79 | -19.3% | 188 | 1.17 | 100.5% | 461.0 | 7/7 | 1.00 | 0.56 | 0.23 | 4 | 27.1% | 0.66 | 0.79 | 100.8% | 86.3% | 110.6% | 104.9%/66.9% | 5.6 (interpolated) | pass | 0.036 (unverified) | 0.85 |
| 45 | `cfg_fe75` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 152/0/386 | 538 | 74.4% | 11.8% | 0.93 | -9.8% | 127 | 1.37 | 32.6% | 244.7 | 6/6 | 1.00 | 0.69 | 0.25 | 5 | 41.3% | 0.37 | 0.63 | 67.6% | 58.9% | 86.3% | 67.5%/49.2% | 7.1 (interpolated) | pass | 0.066 (unverified) | 0.74 |
| 46 | `cfg_8efc` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 283/0/546 | 829 | 95.9% | 14.4% | 0.80 | -16.4% | 336 | 1.32 | 64.8% | 372.3 | 6/6 | 1.00 | 0.71 | 0.09 | 5 | 52.7% | 0.45 | 0.81 | 86.7% | 72.8% | 70.6% | 90.1%/52.8% | 5.9 (interpolated) | pass | 0.035 (unverified) | 0.36 |
| 47 | `cfg_1774` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 208/0/212 | 420 | 83.1% | 12.9% | 0.89 | -10.3% | 209 | 1.39 | 47.6% | 189.1 | 6/6 | 1.00 | 0.82 | 0.07 | 4 | 24.9% | 0.64 | 0.76 | 75.7% | 69.5% | 97.2% | 70.4%/51.1% | 9.6 (interpolated) | pass | 0.056 (unverified) | 1.05 |
| 48 | `cfg_05df` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=30 | 329/0/0 | 329 | 75.1% | 11.9% | 0.85 | -10.8% | 285 | 1.37 | 44.9% | 148.0 | 6/6 | 1.00 | 0.80 | 0.06 | 4 | 18.5% | 0.67 | 0.69 | 70.9% | 65.4% | 70.5% | 64.2%/42.4% | 10.8 (interpolated) | pass | 0.047 (unverified) | 0.97 |
| 49 | `cfg_dcc3` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=off | 137/0/217 | 354 | 78.7% | 12.3% | 0.90 | -17.6% | 440 | 1.40 | 42.6% | 158.1 | 6/6 | 1.00 | 0.77 | 0.13 | 3 | 16.6% | 0.70 | 0.80 | 70.4% | 67.4% | 42.4% | 69.7%/49.8% | 10.5 (interpolated) | pass | 0.055 (unverified) | 1.08 |
| 50 | `cfg_7461` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 200/0/129 | 329 | 78.0% | 12.2% | 0.95 | -12.7% | 210 | 1.45 | 38.7% | 148.2 | 7/7 | 1.00 | 0.80 | 0.14 | 4 | 30.5% | 0.52 | 0.66 | 71.2% | 66.0% | 55.4% | 66.4%/48.2% | 11.3 (interpolated) | pass | 0.071 (unverified) | 0.71 |
| 51 | `cfg_4a8d` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 224/0/633 | 857 | 99.1% | 14.8% | 0.88 | -17.2% | 297 | 1.33 | 62.3% | 382.4 | 7/7 | 1.00 | 0.78 | 0.10 | 5 | 55.6% | 0.44 | 0.59 | 83.2% | 69.6% | 38.6% | 83.0%/58.4% | 5.7 (interpolated) | pass | 0.054 (unverified) | 0.63 |
| 52 | `cfg_55ae` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=both, hold=overnight, stop=3.0, adx_filter=20 | 365/0/282 | 647 | 120.8% | 17.2% | 0.85 | -20.9% | 171 | 1.28 | 85.6% | 293.7 | 7/7 | 1.00 | 0.64 | 0.21 | 5 | 51.0% | 0.47 | 0.80 | 111.8% | 101.9% | 72.5% | 107.8%/68.4% | 8.4 (interpolated) | pass | 0.046 (unverified) | 0.99 |
| 53 | `cfg_0e5c` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 96/0/173 | 269 | 62.3% | 10.2% | 0.79 | -15.6% | 255 | 1.43 | 40.5% | 122.0 | 6/6 | 1.00 | 0.61 | 0.17 | 3 | 25.3% | 0.67 | 0.84 | 59.4% | 54.0% | 82.0% | 58.3%/37.0% | 11.7 (interpolated) | pass | 0.034 (unverified) | 0.97 |
| 54 | `cfg_0991` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=377, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 74/0/122 | 196 | 59.2% | 9.8% | 0.81 | -11.1% | 244 | 1.54 | 33.1% | 89.4 | 5/5 | 1.00 | 0.69 | 0.12 | 4 | 12.4% | 0.72 | 0.90 | 55.3% | 53.5% | 61.8% | 51.4%/37.3% | 14.8 (interpolated) | pass | 0.038 (unverified) | 0.69 |
| 55 | `cfg_599b` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=377, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 162/0/110 | 272 | 66.9% | 10.8% | 0.86 | -13.6% | 477 | 1.50 | 39.0% | 123.8 | 6/6 | 1.00 | 0.69 | 0.17 | 4 | 20.8% | 0.65 | 0.83 | 62.6% | 59.8% | 63.9% | 58.4%/40.4% | 12.1 (interpolated) | pass | 0.048 (unverified) | 0.64 |
| 56 | `cfg_3a23` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=off | 1172/0/787 | 1959 | 140.1% | 19.2% | 0.91 | -19.8% | 295 | 1.22 | 89.3% | 871.7 | 6/6 | 1.00 | 0.70 | 0.21 | 4 | 32.7% | 0.56 | 0.63 | 98.5% | 74.7% | 156.7% | 121.2%/87.9% | 3.6 (interpolated) | pass | 0.060 (unverified) | 0.54 |
| 57 | `cfg_d77f` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=377, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 80/0/119 | 199 | 65.7% | 10.6% | 0.84 | -14.2% | 296 | 1.58 | 39.0% | 90.9 | 5/5 | 0.80 | 0.71 | 0.14 | 4 | 20.5% | 0.61 | 0.81 | 63.3% | 61.3% | 57.1% | 59.5%/41.0% | 16.6 (interpolated) | pass | 0.045 (unverified) | 0.92 |
| 58 | `cfg_7571` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=30 | 364/0/0 | 364 | 71.0% | 11.3% | 0.82 | -11.8% | 285 | 1.35 | 43.9% | 162.7 | 6/6 | 1.00 | 0.70 | 0.12 | 4 | 22.0% | 0.60 | 0.72 | 64.8% | 59.3% | 66.5% | 60.5%/40.8% | 9.6 (interpolated) | pass | 0.042 (unverified) | 1.07 |
| 59 | `cfg_394d` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=off | 193/0/286 | 479 | 70.5% | 11.3% | 0.85 | -21.0% | 477 | 1.43 | 40.9% | 216.4 | 5/5 | 1.00 | 0.74 | 0.11 | 5 | 26.0% | 0.62 | 0.74 | 64.9% | 57.5% | 64.6% | 62.4%/43.0% | 7.7 (interpolated) | pass | 0.047 (unverified) | 0.70 |
| 60 | `cfg_da54` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 81/0/269 | 350 | 74.5% | 11.8% | 0.96 | -10.9% | 244 | 1.56 | 31.5% | 158.4 | 6/6 | 1.00 | 0.86 | 0.10 | 4 | 25.5% | 0.58 | 0.82 | 69.7% | 65.2% | 60.9% | 68.1%/50.2% | 10.5 (interpolated) | pass | 0.071 (unverified) | 0.87 |
| 61 | `cfg_4dcc` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 92/0/313 | 405 | 64.2% | 10.4% | 0.87 | -7.8% | 185 | 1.44 | 30.0% | 183.4 | 6/6 | 1.00 | 0.90 | -0.03 | 4 | 34.3% | 0.44 | 0.72 | 58.9% | 53.8% | 37.1% | 57.9%/40.1% | 8.4 (interpolated) | pass | 0.049 (unverified) | 1.05 |
| 62 | `cfg_5341` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 218/0/404 | 622 | 64.9% | 10.5% | 0.82 | -13.4% | 149 | 1.30 | 37.9% | 281.6 | 7/7 | 1.00 | 0.71 | 0.11 | 4 | 33.9% | 0.42 | 0.70 | 55.6% | 48.8% | 67.9% | 60.3%/41.2% | 5.7 (interpolated) | pass | 0.041 (unverified) | 1.19 |
| 63 | `cfg_47eb` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=377, direction=both, hold=overnight, stop=3.0, adx_filter=off | 341/0/300 | 641 | 122.9% | 17.4% | 0.84 | -16.0% | 251 | 1.27 | 83.7% | 287.7 | 6/6 | 1.00 | 0.64 | 0.20 | 5 | 49.7% | 0.51 | 0.87 | 108.9% | 95.3% | 66.2% | 112.2%/78.3% | 8.3 (interpolated) | pass | 0.045 (unverified) | 0.69 |
| 64 | `cfg_cd55` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 117/0/144 | 261 | 72.4% | 11.5% | 0.90 | -13.0% | 176 | 1.47 | 39.1% | 118.3 | 6/6 | 1.00 | 0.75 | 0.15 | 4 | 24.8% | 0.61 | 0.83 | 67.6% | 64.0% | 50.6% | 62.7%/45.2% | 13.5 (interpolated) | pass | 0.057 (unverified) | 0.85 |
| 65 | `cfg_c57f` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=off | 363/0/596 | 959 | 99.3% | 14.8% | 0.79 | -18.3% | 337 | 1.29 | 71.4% | 429.2 | 5/5 | 1.00 | 0.73 | 0.06 | 5 | 40.5% | 0.47 | 0.82 | 82.5% | 64.5% | 91.4% | 87.8%/58.8% | 5.3 (interpolated) | pass | 0.033 (unverified) | 0.44 |
| 66 | `cfg_82cc` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=long, hold=overnight, stop=3.0, adx_filter=off | 250/0/214 | 464 | 79.5% | 12.4% | 0.84 | -13.6% | 288 | 1.29 | 48.3% | 211.7 | 6/6 | 1.00 | 0.77 | 0.07 | 4 | 31.1% | 0.54 | 0.71 | 72.9% | 66.3% | 85.9% | 69.8%/44.0% | 8.7 (interpolated) | pass | 0.045 (unverified) | 0.98 |
| 67 | `cfg_92ec` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=off | 1295/0/0 | 1295 | 130.0% | 18.1% | 0.83 | -21.8% | 225 | 1.17 | 101.0% | 568.7 | 6/6 | 1.00 | 0.65 | 0.18 | 4 | 27.3% | 0.71 | 0.78 | 107.0% | 87.7% | 120.0% | 117.3%/65.0% | 5.0 (interpolated) | pass | 0.043 (unverified) | 0.51 |
| 68 | `cfg_f29b` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=30 | 231/0/310 | 541 | 123.0% | 17.4% | 0.90 | -17.5% | 241 | 1.30 | 70.9% | 245.3 | 6/6 | 1.00 | 0.62 | 0.28 | 4 | 36.9% | 0.57 | 0.81 | 113.7% | 105.5% | 90.3% | 108.1%/73.3% | 9.9 (interpolated) | pass | 0.055 (unverified) | 0.55 |
| 69 | `cfg_bf53` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=off | 218/0/258 | 476 | 75.8% | 12.0% | 0.82 | -19.1% | 261 | 1.32 | 44.4% | 216.6 | 6/6 | 1.00 | 0.53 | 0.29 | 5 | 40.8% | 0.45 | 0.68 | 70.6% | 63.3% | 72.1% | 67.4%/47.5% | 8.1 (interpolated) | pass | 0.044 (unverified) | 0.59 |
| 70 | `cfg_1595` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 158/0/489 | 647 | 88.7% | 13.6% | 0.78 | -13.4% | 246 | 1.32 | 59.5% | 293.3 | 6/6 | 0.83 | 0.67 | 0.11 | 5 | 37.0% | 0.53 | 0.95 | 79.9% | 69.2% | 1.4% | 84.2%/47.7% | 6.9 (interpolated) | pass | 0.031 (unverified) | 0.79 |
| 71 | `cfg_a77f` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=34, direction=both, hold=overnight, stop=1.5, adx_filter=off | 231/0/456 | 687 | 142.2% | 19.4% | 0.95 | -18.6% | 198 | 1.28 | 74.3% | 307.8 | 4/4 | 1.00 | 0.74 | 0.21 | 5 | 41.1% | 0.58 | 0.73 | 130.3% | 114.9% | 89.9% | 117.3%/77.1% | 8.5 (interpolated) | pass | 0.073 (unverified) | 0.84 |
| 72 | `cfg_894d` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 441/0/824 | 1265 | 104.5% | 15.4% | 0.85 | -17.9% | 266 | 1.20 | 68.5% | 573.2 | 7/7 | 1.00 | 0.73 | 0.12 | 5 | 77.4% | 0.26 | 0.71 | 84.2% | 65.2% | 76.0% | 91.0%/59.2% | 4.3 (interpolated) | pass | 0.047 (unverified) | 1.05 |
| 73 | `cfg_f4db` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=377, direction=both, hold=overnight, stop=3.0, adx_filter=20 | 290/0/299 | 589 | 103.6% | 15.3% | 0.78 | -17.3% | 251 | 1.27 | 78.0% | 266.2 | 7/7 | 1.00 | 0.59 | 0.19 | 4 | 39.5% | 0.52 | 0.91 | 90.7% | 83.3% | 64.4% | 97.4%/58.6% | 8.3 (interpolated) | pass | 0.033 (unverified) | 0.65 |
| 74 | `cfg_3ebb` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=377, direction=long, hold=overnight, stop=none, adx_filter=30 | 242/0/0 | 242 | 64.5% | 10.5% | 0.76 | -11.0% | 282 | 1.41 | 47.7% | 109.6 | 5/5 | 1.00 | 0.71 | 0.05 | 4 | 21.0% | 0.61 | 0.81 | 62.8% | 61.0% | 62.4% | 58.4%/44.3% | 13.7 (interpolated) | pass | 0.031 (unverified) | 0.76 |
| 75 | `cfg_35ec` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 448/0/572 | 1020 | 118.5% | 16.9% | 0.87 | -16.7% | 257 | 1.32 | 71.5% | 460.0 | 6/6 | 1.00 | 0.77 | 0.10 | 5 | 44.9% | 0.46 | 0.75 | 98.9% | 83.2% | 95.5% | 104.1%/72.3% | 5.6 (interpolated) | pass | 0.049 (unverified) | 0.46 |
| 76 | `cfg_b6e9` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=off | 166/0/248 | 414 | 68.9% | 11.1% | 0.80 | -11.8% | 152 | 1.31 | 43.0% | 187.9 | 5/5 | 1.00 | 0.75 | 0.05 | 5 | 38.6% | 0.43 | 0.75 | 64.0% | 57.4% | 96.1% | 63.9%/39.4% | 8.3 (interpolated) | pass | 0.037 (unverified) | 0.77 |
| 77 | `cfg_c27d` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 151/0/263 | 414 | 56.0% | 9.3% | 0.77 | -16.5% | 477 | 1.41 | 36.6% | 187.2 | 6/6 | 1.00 | 0.73 | 0.04 | 4 | 25.1% | 0.52 | 0.83 | 51.0% | 45.6% | 49.2% | 50.5%/36.1% | 7.4 (interpolated) | pass | 0.031 (unverified) | 0.68 |
| 78 | `cfg_610c` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 642/0/566 | 1208 | 116.5% | 16.7% | 0.84 | -18.8% | 228 | 1.29 | 74.9% | 541.1 | 5/5 | 1.00 | 0.70 | 0.14 | 5 | 38.6% | 0.52 | 0.76 | 100.2% | 81.1% | 99.6% | 107.6%/71.7% | 4.9 (interpolated) | pass | 0.044 (unverified) | 0.37 |
| 79 | `cfg_ca76` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=off | 225/0/640 | 865 | 125.0% | 17.6% | 0.97 | -13.9% | 209 | 1.39 | 61.0% | 385.7 | 6/6 | 1.00 | 0.40 | 0.56 | 4 | 67.9% | 0.46 | 0.63 | 114.3% | 100.7% | 41.8% | 116.6%/79.0% | 6.7 (interpolated) | pass | 0.074 (unverified) | 0.91 |
| 80 | `cfg_ce1c` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=30 | 324/0/303 | 627 | 112.1% | 16.2% | 0.84 | -16.7% | 248 | 1.26 | 72.5% | 284.4 | 7/7 | 1.00 | 0.64 | 0.20 | 4 | 31.0% | 0.58 | 0.81 | 101.9% | 92.9% | 61.2% | 97.6%/58.2% | 8.2 (interpolated) | pass | 0.042 (unverified) | 0.54 |
| 81 | `cfg_3851` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=144, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 83/0/57 | 140 | 55.5% | 9.2% | 0.75 | -12.9% | 399 | 1.56 | 36.0% | 63.2 | 7/7 | 1.00 | 0.66 | 0.10 | 4 | 13.7% | 0.72 | 0.86 | 53.9% | 52.2% | 45.6% | 50.9%/34.7% | 19.2 (interpolated) | pass | 0.029 (unverified) | 0.45 |
| 82 | `cfg_3193` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=144, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 70/0/58 | 128 | 61.2% | 10.0% | 0.81 | -11.5% | 297 | 1.64 | 37.1% | 58.3 | 7/7 | 1.00 | 0.67 | 0.14 | 3 | 10.3% | 0.76 | 1.07 | 59.3% | 57.8% | 67.8% | 55.7%/35.2% | 23.2 (interpolated) | pass | 0.039 (unverified) | 0.52 |
| 83 | `cfg_94d2` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 234/0/275 | 509 | 61.0% | 10.0% | 0.78 | -16.0% | 267 | 1.39 | 39.5% | 231.0 | 6/6 | 1.00 | 0.71 | 0.07 | 4 | 19.1% | 0.64 | 0.86 | 53.3% | 46.3% | 49.6% | 51.8%/39.0% | 6.5 (interpolated) | pass | 0.032 (unverified) | 0.63 |
| 84 | `cfg_f0aa` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 111/0/353 | 464 | 65.2% | 10.6% | 0.86 | -8.5% | 173 | 1.39 | 33.7% | 210.7 | 5/5 | 1.00 | 0.84 | 0.02 | 5 | 41.8% | 0.33 | 0.77 | 59.0% | 53.3% | 49.7% | 58.5%/41.0% | 7.4 (interpolated) | pass | 0.049 (unverified) | 1.13 |
| 85 | `cfg_4c5d` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 178/0/168 | 346 | 63.5% | 10.3% | 0.82 | -12.9% | 270 | 1.35 | 36.6% | 156.4 | 7/7 | 1.00 | 0.67 | 0.15 | 3 | 24.5% | 0.52 | 0.67 | 57.0% | 54.8% | 50.9% | 55.2%/36.5% | 9.4 (interpolated) | pass | 0.039 (unverified) | 0.88 |
| 86 | `cfg_ac67` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 237/0/403 | 640 | 94.2% | 14.2% | 0.77 | -18.1% | 230 | 1.22 | 66.3% | 290.3 | 7/7 | 0.86 | 0.54 | 0.23 | 4 | 46.1% | 0.43 | 0.90 | 85.0% | 73.5% | 77.5% | 81.7%/48.7% | 7.1 (interpolated) | pass | 0.030 (unverified) | 0.70 |
| 87 | `cfg_45ff` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 313/0/119 | 432 | 59.3% | 9.8% | 0.80 | -11.7% | 240 | 1.32 | 37.0% | 197.4 | 6/6 | 1.00 | 0.68 | 0.12 | 4 | 21.2% | 0.60 | 0.84 | 52.2% | 47.6% | 46.2% | 50.7%/32.9% | 7.4 (interpolated) | pass | 0.038 (unverified) | 0.90 |
| 88 | `cfg_0bec` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 120/0/202 | 322 | 53.4% | 8.9% | 0.75 | -9.9% | 252 | 1.32 | 35.3% | 146.2 | 6/6 | 1.00 | 0.64 | 0.11 | 5 | 21.6% | 0.54 | 0.88 | 48.0% | 44.3% | 49.9% | 47.7%/32.0% | 8.8 (interpolated) | pass | 0.026 (unverified) | 0.81 |
| 89 | `cfg_9047` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 255/0/527 | 782 | 62.2% | 10.2% | 0.87 | -13.4% | 326 | 1.25 | 30.5% | 356.2 | 5/5 | 1.00 | 0.47 | 0.40 | 4 | 24.4% | 0.59 | 0.62 | 52.1% | 41.9% | 55.4% | 58.4%/40.0% | 4.8 (interpolated) | pass | 0.054 (unverified) | 0.88 |
| 90 | `cfg_1e4c` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 93/0/288 | 381 | 63.0% | 10.3% | 0.88 | -8.6% | 141 | 1.52 | 30.5% | 172.0 | 7/7 | 1.00 | 0.40 | 0.48 | 5 | 32.6% | 0.45 | 0.69 | 57.4% | 51.5% | 48.2% | 55.6%/37.3% | 8.7 (interpolated) | pass | 0.048 (unverified) | 1.08 |
| 91 | `cfg_bc09` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 90/0/299 | 389 | 78.2% | 12.3% | 0.97 | -11.7% | 244 | 1.54 | 33.7% | 176.2 | 5/5 | 1.00 | 0.86 | 0.11 | 4 | 24.3% | 0.59 | 0.78 | 74.1% | 65.9% | 74.6% | 69.1%/44.2% | 9.8 (interpolated) | pass | 0.075 (unverified) | 0.71 |
| 92 | `cfg_564f` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=off | 185/0/593 | 778 | 98.9% | 14.8% | 0.90 | -13.8% | 254 | 1.35 | 61.5% | 349.5 | 5/5 | 0.80 | 0.71 | 0.19 | 4 | 54.6% | 0.39 | 0.63 | 84.5% | 71.4% | 52.6% | 83.3%/54.9% | 6.2 (interpolated) | pass | 0.060 (unverified) | 0.04 |
| 93 | `cfg_2eda` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 174/0/228 | 402 | 60.2% | 9.9% | 0.82 | -15.4% | 278 | 1.33 | 32.7% | 183.8 | 6/6 | 1.00 | 0.46 | 0.36 | 5 | 34.2% | 0.41 | 0.66 | 56.5% | 51.3% | 53.6% | 55.2%/39.5% | 8.1 (interpolated) | pass | 0.040 (unverified) | 0.80 |
| 94 | `cfg_d04f` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 192/0/444 | 636 | 63.1% | 10.3% | 0.77 | -16.7% | 168 | 1.29 | 37.2% | 287.0 | 5/5 | 1.00 | 0.61 | 0.16 | 5 | 35.5% | 0.42 | 0.70 | 53.0% | 46.9% | 96.0% | 57.8%/35.6% | 5.5 (interpolated) | pass | 0.035 (unverified) | 0.95 |
| 95 | `cfg_55a8` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 533/0/401 | 934 | 59.3% | 9.8% | 0.77 | -11.9% | 191 | 1.22 | 40.8% | 423.0 | 6/6 | 1.00 | 0.61 | 0.16 | 4 | 28.1% | 0.55 | 0.76 | 48.1% | 38.2% | 64.2% | 53.0%/34.4% | 4.1 (interpolated) | pass | 0.031 (unverified) | 0.55 |
| 96 | `cfg_ad2a` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 280/0/564 | 844 | 70.6% | 11.3% | 0.97 | -18.2% | 468 | 1.29 | 28.3% | 383.6 | 7/7 | 0.86 | 0.37 | 0.60 | 4 | 27.1% | 0.56 | 0.47 | 57.4% | 47.1% | 37.1% | 61.3%/47.5% | 4.8 (interpolated) | pass | 0.083 (unverified) | 0.78 |
| 97 | `cfg_36e8` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 335/0/423 | 758 | 63.0% | 10.3% | 0.78 | -13.1% | 161 | 1.25 | 40.0% | 341.9 | 7/7 | 1.00 | 0.75 | 0.04 | 4 | 29.3% | 0.56 | 0.72 | 52.1% | 42.8% | 79.9% | 57.8%/38.6% | 4.9 (interpolated) | pass | 0.033 (unverified) | 0.88 |
| 98 | `cfg_33f2` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 392/0/489 | 881 | 65.8% | 10.6% | 0.83 | -10.9% | 149 | 1.23 | 37.7% | 400.9 | 7/7 | 1.00 | 0.65 | 0.18 | 4 | 32.1% | 0.52 | 0.66 | 53.0% | 42.0% | 56.1% | 56.3%/38.4% | 4.5 (interpolated) | pass | 0.040 (unverified) | 0.66 |
| 99 | `cfg_0a1c` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 245/0/480 | 725 | 59.3% | 9.8% | 0.81 | -10.0% | 333 | 1.25 | 32.0% | 330.0 | 7/7 | 1.00 | 0.38 | 0.43 | 5 | 34.6% | 0.34 | 0.69 | 51.7% | 42.4% | 49.7% | 53.3%/38.3% | 5.0 (interpolated) | pass | 0.036 (unverified) | 0.67 |
| 100 | `cfg_0d79` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=20 | 203/456/862 | 1521 | 47.3% | 8.1% | 0.80 | -19.4% | 668 | 1.14 | 34.3% | 691.0 | 7/7 | 0.71 | 0.41 | 0.39 | 4 | 19.0% | 0.60 | 0.38 | 28.7% | 12.6% | 3.6% | 43.5%/28.9% | 2.5 (interpolated) | pass | 0.037 (unverified) | 0.72 |
| 101 | `cfg_158f` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 112/0/320 | 432 | 58.7% | 9.7% | 0.82 | -8.4% | 246 | 1.46 | 32.8% | 194.0 | 6/6 | 1.00 | 0.37 | 0.45 | 4 | 26.6% | 0.50 | 0.70 | 54.3% | 48.8% | 38.8% | 50.2%/36.5% | 7.4 (interpolated) | pass | 0.037 (unverified) | 0.96 |
| 102 | `cfg_ad8e` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=off | 232/0/331 | 563 | 99.0% | 14.8% | 0.77 | -14.9% | 218 | 1.29 | 78.3% | 253.0 | 6/6 | 0.83 | 0.66 | 0.11 | 5 | 37.4% | 0.56 | 0.90 | 89.3% | 81.4% | 96.0% | 91.9%/61.4% | 8.3 (interpolated) | pass | 0.030 (unverified) | 0.70 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 8.5% / 0.68 / 280 | 0.8% / 0.13 / 253 | 65.5% / 1.74 / 215 | 12.5% / 0.81 / 232 | 30.4% / 1.41 / 222 |
| 2 | 1.2% / 0.16 / 342 | -1.8% / -0.07 / 312 | 79.7% / 1.94 / 250 | 8.1% / 0.53 / 317 | 30.0% / 1.30 / 256 |
| 3 | 6.3% / 0.54 / 232 | 3.4% / 0.33 / 221 | 33.2% / 1.29 / 180 | 10.9% / 0.73 / 196 | 33.7% / 1.53 / 197 |
| 4 | 2.1% / 0.33 / 108 | 6.2% / 0.79 / 105 | 25.5% / 1.36 / 92 | 25.1% / 1.89 / 92 | 2.9% / 0.27 / 108 |
| 5 | 8.3% / 0.64 / 331 | 1.5% / 0.18 / 317 | 83.2% / 1.99 / 267 | 10.2% / 0.63 / 336 | 35.8% / 1.55 / 285 |
| 6 | 11.5% / 0.93 / 174 | 2.8% / 0.31 / 163 | 42.1% / 1.34 / 132 | 22.5% / 1.39 / 149 | 30.2% / 1.39 / 158 |
| 7 | -2.6% / -0.31 / 117 | 8.3% / 0.89 / 108 | 36.3% / 1.71 / 91 | 10.0% / 0.91 / 96 | 11.6% / 0.77 / 99 |
| 8 | 16.5% / 1.13 / 289 | 6.8% / 0.59 / 289 | 47.9% / 1.38 / 236 | 18.7% / 1.11 / 254 | 30.1% / 1.33 / 256 |
| 9 | 2.0% / 0.22 / 272 | 1.6% / 0.19 / 258 | 42.4% / 1.48 / 206 | 3.1% / 0.26 / 255 | 29.4% / 1.28 / 226 |
| 10 | 1.5% / 0.22 / 142 | 4.8% / 0.54 / 125 | 34.4% / 1.60 / 108 | 9.9% / 0.92 / 114 | 7.8% / 0.55 / 112 |
| 11 | 6.2% / 0.81 / 129 | 3.2% / 0.42 / 124 | 33.8% / 1.52 / 107 | 14.6% / 1.12 / 118 | 1.0% / 0.14 / 116 |
| 12 | -3.3% / -0.39 / 136 | 7.3% / 0.76 / 129 | 53.1% / 2.13 / 103 | 2.5% / 0.27 / 127 | 5.9% / 0.44 / 113 |
| 13 | 13.0% / 0.86 / 236 | -4.4% / -0.26 / 228 | 67.9% / 1.68 / 178 | 14.4% / 0.80 / 212 | 13.9% / 0.70 / 179 |
| 14 | 16.7% / 1.14 / 348 | 3.6% / 0.34 / 324 | 49.6% / 1.49 / 272 | 14.4% / 0.86 / 309 | 22.9% / 1.06 / 302 |
| 15 | 7.4% / 0.92 / 62 | 5.6% / 0.67 / 59 | 40.8% / 1.84 / 51 | 24.2% / 1.86 / 55 | -11.6% / -0.83 / 54 |
| 16 | 8.1% / 0.77 / 215 | 4.7% / 0.48 / 215 | 3.4% / 0.26 / 187 | 29.5% / 1.67 / 194 | 20.0% / 1.01 / 217 |
| 17 | 2.9% / 0.39 / 68 | 11.8% / 1.16 / 72 | 44.3% / 1.75 / 58 | 18.7% / 1.42 / 65 | -8.1% / -0.47 / 65 |
| 18 | 18.1% / 1.25 / 251 | 5.9% / 0.55 / 227 | 2.7% / 0.23 / 186 | 30.6% / 1.77 / 205 | 32.8% / 1.48 / 218 |
| 19 | 1.0% / 0.17 / 53 | 8.1% / 0.89 / 50 | 38.3% / 1.61 / 55 | 26.3% / 1.87 / 47 | -4.6% / -0.22 / 53 |
| 20 | 10.5% / 0.84 / 124 | -0.5% / 0.01 / 118 | 53.6% / 1.52 / 103 | 21.8% / 1.23 / 110 | 6.4% / 0.41 / 108 |
| 21 | 1.5% / 0.22 / 113 | 10.7% / 1.00 / 104 | 32.5% / 1.45 / 97 | 17.2% / 1.22 / 99 | 0.6% / 0.12 / 100 |
| 22 | -1.8% / -0.17 / 171 | 4.0% / 0.44 / 156 | 48.7% / 1.92 / 125 | 3.5% / 0.34 / 158 | 5.8% / 0.43 / 128 |
| 23 | 0.1% / 0.05 / 142 | 8.8% / 0.82 / 125 | 46.0% / 1.77 / 108 | 24.6% / 1.69 / 114 | -3.0% / -0.08 / 112 |
| 24 | 24.7% / 1.56 / 172 | -3.8% / -0.22 / 188 | 55.6% / 1.49 / 146 | 15.5% / 0.88 / 174 | 15.1% / 0.74 / 161 |
| 25 | 5.7% / 0.71 / 64 | 11.3% / 1.14 / 60 | 37.6% / 1.59 / 61 | 20.1% / 1.43 / 62 | -4.8% / -0.23 / 69 |
| 26 | 0.5% / 0.10 / 117 | 8.3% / 0.79 / 108 | 37.5% / 1.59 / 91 | 21.9% / 1.51 / 96 | 1.7% / 0.18 / 99 |
| 27 | 13.5% / 0.88 / 284 | -9.7% / -0.62 / 274 | 61.5% / 1.49 / 224 | 3.5% / 0.27 / 274 | 34.8% / 1.41 / 205 |
| 28 | 21.1% / 1.39 / 298 | -2.9% / -0.17 / 274 | -10.5% / -0.36 / 236 | 30.0% / 1.62 / 249 | 38.6% / 1.64 / 238 |
| 29 | 16.7% / 1.14 / 156 | -4.5% / -0.29 / 152 | 58.6% / 1.62 / 132 | 29.3% / 1.56 / 135 | 8.6% / 0.48 / 134 |
| 30 | -3.8% / -0.44 / 79 | 10.5% / 1.07 / 67 | 65.8% / 2.47 / 64 | 21.2% / 1.57 / 66 | -10.8% / -0.71 / 67 |
| 31 | 14.1% / 1.02 / 136 | 1.6% / 0.19 / 144 | 43.3% / 1.27 / 117 | 21.6% / 1.20 / 129 | -1.1% / 0.06 / 131 |
| 32 | 5.0% / 0.57 / 142 | 11.4% / 1.05 / 127 | 37.3% / 1.54 / 121 | 20.2% / 1.38 / 133 | 0.3% / 0.10 / 123 |
| 33 | 0.0% / 0.04 / 150 | 11.6% / 1.28 / 154 | 26.7% / 1.58 / 150 | 36.1% / 2.61 / 148 | 1.3% / 0.16 / 164 |
| 34 | 21.0% / 1.44 / 120 | -5.7% / -0.43 / 119 | 53.6% / 1.55 / 109 | 25.5% / 1.47 / 103 | 4.6% / 0.32 / 120 |
| 35 | 16.9% / 1.08 / 298 | -8.4% / -0.57 / 274 | 70.0% / 1.69 / 236 | 16.0% / 0.88 / 249 | 10.7% / 0.56 / 238 |
| 36 | 9.5% / 0.67 / 232 | -7.6% / -0.47 / 221 | 78.4% / 1.82 / 180 | 19.7% / 1.05 / 196 | 13.1% / 0.64 / 197 |
| 37 | 10.6% / 0.72 / 280 | -2.7% / -0.12 / 253 | 60.4% / 1.53 / 215 | 22.4% / 1.18 / 232 | 13.0% / 0.63 / 222 |
| 38 | -1.8% / -0.17 / 147 | 9.1% / 0.88 / 146 | 37.0% / 1.57 / 115 | 24.7% / 1.66 / 123 | -5.1% / -0.23 / 127 |
| 39 | 3.8% / 0.45 / 142 | 10.3% / 0.91 / 127 | 49.9% / 1.87 / 121 | 18.0% / 1.22 / 133 | -5.8% / -0.24 / 123 |
| 40 | 5.9% / 0.57 / 148 | 1.1% / 0.15 / 151 | 29.7% / 1.32 / 130 | 23.7% / 1.42 / 135 | 18.0% / 0.94 / 141 |
| 41 | 22.6% / 1.38 / 284 | -2.7% / -0.11 / 254 | 66.8% / 1.58 / 242 | 21.9% / 1.12 / 267 | 9.4% / 0.49 / 245 |
| 42 | -1.9% / -0.20 / 98 | 15.3% / 1.57 / 97 | 25.8% / 1.38 / 81 | 6.5% / 0.58 / 97 | 3.0% / 0.27 / 89 |
| 43 | -0.1% / 0.03 / 128 | 10.6% / 0.98 / 114 | 41.5% / 1.65 / 91 | 18.2% / 1.26 / 99 | -7.7% / -0.36 / 108 |
| 44 | 13.2% / 0.89 / 226 | -4.2% / -0.23 / 208 | 73.6% / 1.68 / 194 | 11.8% / 0.67 / 199 | 4.8% / 0.31 / 199 |
| 45 | 2.8% / 0.40 / 110 | 13.2% / 1.47 / 108 | 23.4% / 1.21 / 109 | 18.6% / 1.70 / 98 | 2.4% / 0.23 / 113 |
| 46 | 5.0% / 0.46 / 183 | 7.9% / 0.69 / 165 | 31.8% / 1.09 / 146 | 2.3% / 0.22 / 172 | 28.3% / 1.31 / 163 |
| 47 | 4.8% / 0.59 / 86 | 8.9% / 0.87 / 94 | 46.6% / 1.86 / 73 | 13.0% / 1.00 / 87 | -3.2% / -0.12 / 80 |
| 48 | 4.7% / 0.64 / 72 | 0.7% / 0.12 / 71 | 47.8% / 1.97 / 58 | 13.9% / 1.08 / 61 | -1.4% / -0.00 / 67 |
| 49 | -2.8% / -0.32 / 78 | 6.3% / 0.66 / 76 | 53.2% / 2.19 / 66 | 26.3% / 1.85 / 67 | -10.7% / -0.67 / 67 |
| 50 | 4.1% / 0.57 / 72 | 8.0% / 0.90 / 71 | 36.4% / 1.75 / 58 | 22.6% / 1.71 / 61 | -5.3% / -0.30 / 67 |
| 51 | 6.7% / 0.57 / 190 | 0.5% / 0.10 / 188 | 25.5% / 1.08 / 146 | 15.6% / 0.99 / 172 | 27.9% / 1.35 / 161 |
| 52 | 18.0% / 1.22 / 131 | 3.1% / 0.30 / 123 | 46.2% / 1.34 / 124 | 18.8% / 1.01 / 128 | 4.5% / 0.31 / 141 |
| 53 | -1.7% / -0.20 / 54 | 12.4% / 1.36 / 55 | 28.5% / 1.35 / 50 | 29.5% / 2.13 / 53 | -11.7% / -0.80 / 57 |
| 54 | 0.3% / 0.08 / 35 | 2.1% / 0.33 / 39 | 41.6% / 1.94 / 42 | 21.1% / 1.70 / 37 | -9.3% / -0.65 / 43 |
| 55 | 4.9% / 0.68 / 52 | 9.3% / 1.07 / 58 | 38.1% / 1.86 / 50 | 9.5% / 0.82 / 59 | -3.7% / -0.18 / 53 |
| 56 | 5.0% / 0.40 / 420 | -8.1% / -0.55 / 418 | 80.8% / 1.95 / 332 | 2.5% / 0.23 / 451 | 34.1% / 1.39 / 338 |
| 57 | 1.9% / 0.31 / 38 | 5.4% / 0.68 / 38 | 37.5% / 1.72 / 39 | 21.7% / 1.75 / 39 | -7.8% / -0.49 / 45 |
| 58 | 3.9% / 0.53 / 81 | 1.6% / 0.22 / 83 | 40.1% / 1.70 / 63 | 21.1% / 1.60 / 64 | -4.5% / -0.20 / 73 |
| 59 | 5.8% / 0.73 / 105 | 15.9% / 1.53 / 101 | 35.3% / 1.62 / 86 | 2.6% / 0.27 / 98 | 0.1% / 0.08 / 89 |
| 60 | 5.3% / 0.73 / 76 | 5.1% / 0.65 / 71 | 39.0% / 1.91 / 65 | 20.1% / 1.64 / 66 | -5.5% / -0.35 / 72 |
| 61 | -2.5% / -0.36 / 88 | 11.7% / 1.42 / 77 | 16.1% / 0.98 / 76 | 22.3% / 1.78 / 76 | 6.2% / 0.47 / 88 |
| 62 | 3.7% / 0.51 / 137 | 13.3% / 1.40 / 123 | 23.1% / 1.19 / 121 | 15.9% / 1.40 / 113 | -1.7% / -0.03 / 128 |
| 63 | 28.7% / 1.74 / 132 | 0.4% / 0.10 / 143 | 48.9% / 1.35 / 114 | 13.1% / 0.75 / 126 | 2.4% / 0.22 / 126 |
| 64 | 7.2% / 0.97 / 54 | 7.6% / 0.88 / 54 | 38.2% / 1.78 / 47 | 21.3% / 1.69 / 51 | -10.9% / -0.74 / 55 |
| 65 | 6.6% / 0.57 / 210 | 4.3% / 0.40 / 203 | 41.9% / 1.28 / 172 | 0.3% / 0.10 / 196 | 26.0% / 1.20 / 178 |
| 66 | 2.3% / 0.30 / 98 | 13.2% / 1.24 / 89 | 37.0% / 1.54 / 86 | 22.1% / 1.47 / 95 | -7.3% / -0.34 / 96 |
| 67 | 17.7% / 1.12 / 298 | -3.5% / -0.17 / 274 | 80.7% / 1.83 / 236 | 6.0% / 0.39 / 249 | 5.7% / 0.35 / 238 |
| 68 | 13.8% / 1.05 / 110 | -1.1% / -0.03 / 114 | 62.9% / 1.72 / 99 | 20.3% / 1.17 / 102 | 1.2% / 0.16 / 116 |
| 69 | 2.4% / 0.32 / 97 | 8.5% / 0.90 / 91 | 22.5% / 0.99 / 97 | 24.9% / 1.73 / 93 | 3.5% / 0.29 / 98 |
| 70 | 15.1% / 1.17 / 131 | 8.8% / 0.81 / 123 | 37.7% / 1.25 / 124 | 8.6% / 0.61 / 128 | 0.8% / 0.14 / 141 |
| 71 | 11.3% / 0.83 / 158 | 3.9% / 0.37 / 134 | 71.6% / 1.81 / 128 | 17.0% / 1.00 / 133 | 4.3% / 0.31 / 134 |
| 72 | 13.7% / 1.03 / 273 | 11.1% / 0.92 / 251 | 21.2% / 0.82 / 248 | 15.8% / 1.02 / 235 | 15.3% / 0.79 / 258 |
| 73 | 20.2% / 1.33 / 118 | -2.4% / -0.13 / 122 | 46.0% / 1.34 / 111 | 17.7% / 0.98 / 118 | 1.1% / 0.16 / 120 |
| 74 | 6.1% / 0.80 / 44 | 2.3% / 0.28 / 53 | 36.0% / 1.57 / 46 | 19.6% / 1.51 / 48 | -6.8% / -0.34 / 51 |
| 75 | 0.4% / 0.10 / 227 | 7.3% / 0.62 / 198 | 50.8% / 1.49 / 175 | 7.6% / 0.50 / 198 | 25.0% / 1.12 / 222 |
| 76 | 0.1% / 0.05 / 89 | 14.2% / 1.37 / 80 | 17.7% / 0.89 / 80 | 21.8% / 1.53 / 82 | 3.1% / 0.27 / 83 |
| 77 | 4.7% / 0.63 / 93 | 12.2% / 1.28 / 80 | 24.7% / 1.35 / 72 | 7.0% / 0.65 / 86 | -0.5% / 0.04 / 83 |
| 78 | 2.9% / 0.27 / 276 | 3.9% / 0.36 / 236 | 56.2% / 1.55 / 204 | 7.1% / 0.48 / 231 | 21.2% / 0.97 / 261 |
| 79 | 9.0% / 0.76 / 198 | -1.1% / -0.05 / 186 | 26.3% / 0.97 / 146 | 23.3% / 1.42 / 169 | 34.0% / 1.53 / 166 |
| 80 | 11.7% / 0.89 / 128 | -5.8% / -0.44 / 132 | 61.9% / 1.68 / 112 | 20.2% / 1.13 / 125 | 3.6% / 0.27 / 130 |
| 81 | 0.6% / 0.11 / 25 | 7.3% / 0.83 / 30 | 36.8% / 1.67 / 29 | 11.3% / 1.03 / 29 | -5.4% / -0.36 / 27 |
| 82 | 1.9% / 0.32 / 23 | -1.1% / -0.11 / 27 | 46.2% / 1.96 / 24 | 15.9% / 1.29 / 29 | -5.6% / -0.40 / 25 |
| 83 | 0.3% / 0.08 / 115 | 10.2% / 1.07 / 98 | 35.2% / 1.75 / 86 | 8.8% / 0.75 / 98 | -1.0% / 0.02 / 112 |
| 84 | 3.9% / 0.55 / 98 | 10.0% / 1.19 / 89 | 13.9% / 0.87 / 86 | 16.5% / 1.29 / 95 | 9.0% / 0.63 / 96 |
| 85 | -1.3% / -0.14 / 75 | 6.6% / 0.79 / 74 | 31.4% / 1.54 / 62 | 22.3% / 1.74 / 60 | -3.3% / -0.15 / 75 |
| 86 | 20.6% / 1.41 / 126 | 2.8% / 0.29 / 136 | 33.0% / 1.08 / 126 | 21.5% / 1.28 / 119 | -3.0% / -0.06 / 133 |
| 87 | 0.8% / 0.15 / 92 | 13.0% / 1.46 / 88 | 31.5% / 1.63 / 67 | 12.8% / 1.06 / 98 | -5.6% / -0.32 / 87 |
| 88 | 0.1% / 0.05 / 68 | 10.5% / 1.20 / 64 | 26.2% / 1.38 / 59 | 9.0% / 0.79 / 65 | 0.9% / 0.13 / 66 |
| 89 | -1.2% / -0.14 / 155 | 9.3% / 1.10 / 161 | 12.7% / 0.84 / 156 | 30.4% / 2.35 / 144 | 2.2% / 0.22 / 166 |
| 90 | 1.7% / 0.27 / 85 | 5.8% / 0.76 / 80 | 15.1% / 0.95 / 67 | 22.9% / 1.87 / 71 | 7.1% / 0.54 / 78 |
| 91 | 5.9% / 0.79 / 82 | 1.3% / 0.21 / 84 | 43.3% / 2.02 / 68 | 24.5% / 1.86 / 79 | -7.0% / -0.45 / 76 |
| 92 | 7.5% / 0.67 / 164 | -4.6% / -0.38 / 168 | 31.8% / 1.35 / 136 | 28.7% / 1.62 / 159 | 14.4% / 0.78 / 151 |
| 93 | 0.3% / 0.07 / 75 | 2.3% / 0.32 / 83 | 23.5% / 1.21 / 79 | 19.3% / 1.66 / 78 | 6.0% / 0.51 / 87 |
| 94 | 4.2% / 0.54 / 130 | 9.9% / 1.10 / 134 | 12.3% / 0.65 / 125 | 20.4% / 1.74 / 120 | 5.4% / 0.41 / 127 |
| 95 | 3.2% / 0.43 / 194 | 12.8% / 1.33 / 197 | 14.6% / 0.82 / 182 | 24.3% / 1.97 / 163 | -3.9% / -0.17 / 198 |
| 96 | -0.2% / 0.01 / 167 | 4.8% / 0.61 / 166 | 11.3% / 0.74 / 171 | 34.3% / 2.73 / 164 | 9.2% / 0.71 / 176 |
| 97 | 5.3% / 0.67 / 163 | 15.0% / 1.47 / 149 | 10.9% / 0.63 / 158 | 26.1% / 2.03 / 138 | -3.8% / -0.16 / 150 |
| 98 | 3.4% / 0.49 / 176 | 14.5% / 1.53 / 181 | 13.6% / 0.78 / 166 | 25.5% / 1.91 / 171 | -1.8% / -0.03 / 187 |
| 99 | 2.6% / 0.40 / 142 | 8.2% / 0.94 / 143 | 18.4% / 1.02 / 144 | 14.0% / 1.29 / 141 | 6.4% / 0.49 / 155 |
| 100 | 12.1% / 1.30 / 345 | 5.8% / 0.79 / 312 | -13.7% / -1.12 / 247 | 16.3% / 1.72 / 298 | 23.8% / 1.79 / 319 |
| 101 | -0.9% / -0.09 / 99 | 3.7% / 0.49 / 93 | 12.8% / 0.81 / 73 | 25.3% / 2.00 / 84 | 9.3% / 0.68 / 83 |
| 102 | 20.4% / 1.31 / 124 | 2.7% / 0.27 / 108 | 44.8% / 1.31 / 101 | 7.9% / 0.52 / 113 | 3.0% / 0.25 / 117 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_b57c` | 5 | 0.88 | 0.90/0.93 | 0.81/0.85 |
| 1 | `cfg_05df` | 3 | 0.95 | 0.98/0.98 | 0.97/0.97 |
| 2 | `cfg_2c45` | 18 | 0.81 | 0.91/0.95 | 0.78/0.91 |
| 3 | `cfg_0991` | 3 | 0.83 | 0.85/0.89 | 0.69/0.77 |
| 4 | `cfg_0a1c` | 1 | n/a | n/a/n/a | n/a/n/a |
| 5 | `cfg_aca0` | 4 | 0.85 | 0.88/0.94 | 0.76/0.86 |
| 6 | `cfg_0bec` | 1 | n/a | n/a/n/a | n/a/n/a |
| 7 | `cfg_0d79` | 1 | n/a | n/a/n/a | n/a/n/a |
| 8 | `cfg_0e5c` | 1 | n/a | n/a/n/a | n/a/n/a |
| 9 | `cfg_42a5` | 2 | 0.93 | 0.93/0.93 | 0.83/0.83 |
| 10 | `cfg_1029` | 9 | 0.84 | 0.89/0.92 | 0.80/0.88 |
| 11 | `cfg_47eb` | 3 | 0.85 | 0.91/0.94 | 0.77/0.85 |
| 12 | `cfg_55ae` | 7 | 0.80 | 0.82/0.85 | 0.69/0.79 |
| 13 | `cfg_14b8` | 4 | 0.85 | 0.90/0.94 | 0.92/0.99 |
| 14 | `cfg_1e4c` | 2 | 0.98 | 0.97/0.97 | 0.89/0.89 |
| 15 | `cfg_b999` | 6 | 0.83 | 0.80/0.86 | 0.60/0.71 |
| 16 | `cfg_98bb` | 9 | 0.83 | 0.85/0.92 | 0.69/0.83 |
| 17 | `cfg_316d` | 5 | 0.86 | 0.85/0.85 | 0.74/0.75 |
| 18 | `cfg_f7b6` | 11 | 0.81 | 0.85/0.92 | 0.82/0.90 |
| 19 | `cfg_c178` | 3 | 0.85 | 0.91/0.92 | 0.84/0.85 |
| 20 | `cfg_318c` | 3 | 0.90 | 0.91/0.92 | 0.76/0.82 |
| 21 | `cfg_7461` | 4 | 0.83 | 0.92/0.95 | 0.85/0.92 |
| 22 | `cfg_22fd` | 2 | 0.88 | 0.92/0.92 | 0.85/0.85 |
| 23 | `cfg_964b` | 6 | 0.88 | 0.89/0.92 | 0.85/0.90 |
| 24 | `cfg_b9f8` | 5 | 0.89 | 0.94/0.97 | 0.91/0.96 |
| 25 | `cfg_2eda` | 1 | n/a | n/a/n/a | n/a/n/a |
| 26 | `cfg_3851` | 3 | 0.82 | 0.90/0.91 | 0.76/0.78 |
| 27 | `cfg_c184` | 2 | 0.81 | 0.88/0.88 | 0.74/0.74 |
| 28 | `cfg_35ec` | 2 | 0.91 | 0.96/0.96 | 0.93/0.93 |
| 29 | `cfg_9047` | 3 | 0.82 | 0.79/0.81 | 0.64/0.67 |
| 30 | `cfg_5341` | 2 | 0.87 | 0.92/0.92 | 0.86/0.86 |
| 31 | `cfg_a470` | 2 | 0.91 | 0.82/0.82 | 0.70/0.70 |
| 32 | `cfg_39ae` | 2 | 0.97 | 0.96/0.96 | 0.90/0.90 |
| 33 | `cfg_599b` | 2 | 0.87 | 0.88/0.88 | 0.80/0.80 |
| 34 | `cfg_40f3` | 2 | 0.88 | 0.87/0.87 | 0.80/0.80 |
| 35 | `cfg_45ff` | 1 | n/a | n/a/n/a | n/a/n/a |
| 36 | `cfg_d5dd` | 3 | 0.83 | 0.90/0.92 | 0.77/0.80 |
| 37 | `cfg_4a8d` | 1 | n/a | n/a/n/a | n/a/n/a |
| 38 | `cfg_4c5d` | 1 | n/a | n/a/n/a | n/a/n/a |
| 39 | `cfg_4dcc` | 2 | 0.94 | 0.93/0.93 | 0.84/0.84 |
| 40 | `cfg_55a8` | 1 | n/a | n/a/n/a | n/a/n/a |
| 41 | `cfg_f4b0` | 2 | 0.97 | 0.97/0.97 | 0.88/0.88 |
| 42 | `cfg_572f` | 2 | 0.94 | 0.97/0.97 | 0.94/0.94 |
| 43 | `cfg_618a` | 1 | n/a | n/a/n/a | n/a/n/a |
| 44 | `cfg_bd98` | 2 | 0.88 | 0.91/0.91 | 0.84/0.84 |
| 45 | `cfg_9af9` | 4 | 0.87 | 0.90/0.90 | 0.80/0.81 |
| 46 | `cfg_b12a` | 2 | 0.94 | 0.92/0.92 | 0.86/0.86 |
| 47 | `cfg_82cc` | 4 | 0.89 | 0.82/0.83 | 0.78/0.79 |
| 48 | `cfg_894d` | 1 | n/a | n/a/n/a | n/a/n/a |
| 49 | `cfg_8efc` | 2 | 0.92 | 0.95/0.95 | 0.86/0.86 |
| 50 | `cfg_8f56` | 1 | n/a | n/a/n/a | n/a/n/a |
| 51 | `cfg_c27d` | 3 | 0.83 | 0.86/0.89 | 0.73/0.79 |
| 52 | `cfg_f2d6` | 2 | 0.89 | 0.89/0.89 | 0.84/0.84 |
| 53 | `cfg_ad8e` | 1 | n/a | n/a/n/a | n/a/n/a |
| 54 | `cfg_da54` | 2 | 0.97 | 0.96/0.96 | 0.86/0.86 |
| 55 | `cfg_f29b` | 2 | 0.92 | 0.96/0.96 | 0.92/0.92 |
| 56 | `cfg_cfe1` | 1 | n/a | n/a/n/a | n/a/n/a |
| 57 | `cfg_fe75` | 2 | 0.89 | 0.88/0.88 | 0.82/0.82 |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 1.057e-03 over 5184 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 539.0, participation ratio 8.0, 95%-variance components 185 (rank bound T = 1259); raw grid 5184; raw + known prior 439260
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
