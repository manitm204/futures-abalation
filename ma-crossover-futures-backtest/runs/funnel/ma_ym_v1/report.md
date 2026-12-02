# Screening funnel -- ma_ym_v1 (development stages only)

- Code: `da230f9080e6` (dirty working tree: True, diff sha256 `267f693145cc`)
- Config: `configs/funnel/ma_funnel_ym_v1.yaml` sha256 `3b445702d79667c4`; seed 2026120111
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'ES': '2026-10-16', 'YM': '2026-10-16'}
- Frozen manifest sha256: `b298d853a57771d5` (134 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No MA crossover has been scored on YM futures. YM 2023-2024 gated other families (Donchian v2, noise band, month-end and more), and the researcher has read those results; the ES/NQ MA v1 results (2023-2024 and their 2025+ holdout) and the GC/CL/6E MA v2 results were seen before this run. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No MA crossover metrics have been computed on YM futures 2025+. The ES/NQ MA holdout (2026-11-30) and the GC MA v2 holdout (2026-12-01) were read, and other families were scored on YM 2025+, so the researcher has seen how that period treated trend following.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 5184 | 5184 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 5184 | 5184 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 5184 | 5133 | 51 | 0 |  | 5022 | 99.02 | 99.02 |  |
| 3 performance & risk | hard_gate | 5133 | 407 | 4726 | 0 |  | 0 | 7.85 | 7.93 |  |
| 4 parameter stability | hard_gate | 407 | 403 | 4 | 0 |  | 0 | 7.77 | 99.02 |  |
| 5 time stability | hard_gate | 403 | 403 | 0 | 0 |  | 403 | 7.77 | 100.00 |  |
| 6 deduplication | dedup | 403 | 134 |  |  | 269 |  | 2.58 | 33.25 | best 2 per cluster |
| 7 execution stress | hard_gate | 134 | 134 | 0 | 0 |  | 1 | 2.58 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 134 |  |  |  |  |  |  |  | diagnostic only: unverified: 134 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 51 |
| s3:hard_reject:max_drawdown | 771 |
| s3:hard_reject:net_return | 2337 |
| s3:hard_reject:sharpe | 4726 |
| s4:hard_reject:local_median_sharpe | 4 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | cross/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_0297` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=off | 319/0/183 | 502 | 66.1% | 10.7% | 1.01 | -6.9% | 175 | 1.39 | 50.9% | 227.5 | 7/7 | 1.00 | 0.92 | 0.09 | 4 | 23.1% | 0.59 | 0.66 | 62.5% | 57.8% | 64.1% | 57.3%/41.0% | 11.3 (interpolated) | pass | 0.241 (unverified) | 0.96 |
| 2 | `cfg_fe21` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=20 | 568/0/0 | 568 | 67.5% | 10.9% | 0.98 | -8.9% | 199 | 1.42 | 55.6% | 249.2 | 7/7 | 1.00 | 0.87 | 0.11 | 4 | 37.0% | 0.36 | 0.68 | 65.6% | 60.4% | 71.1% | 58.1%/44.2% | 10.3 (interpolated) | pass | 0.220 (unverified) | 1.03 |
| 3 | `cfg_660b` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 254/0/184 | 438 | 68.1% | 11.0% | 1.07 | -6.8% | 191 | 1.46 | 46.9% | 197.2 | 8/8 | 1.00 | 0.90 | 0.18 | 5 | 27.4% | 0.51 | 0.62 | 62.2% | 59.2% | 60.9% | 59.5%/43.8% | 12.9 (interpolated) | pass | 0.291 (unverified) | 1.15 |
| 4 | `cfg_3c7d` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 120/0/193 | 313 | 64.3% | 10.5% | 1.17 | -8.2% | 257 | 1.55 | 35.2% | 140.1 | 7/7 | 1.00 | 0.93 | 0.25 | 5 | 29.3% | 0.49 | 0.62 | 61.9% | 59.6% | 58.1% | 54.0%/42.4% | 17.1 (interpolated) | pass | 0.373 (unverified) | 1.07 |
| 5 | `cfg_0a1b` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 132/0/193 | 325 | 70.9% | 11.3% | 1.23 | -6.7% | 217 | 1.60 | 38.8% | 145.7 | 6/6 | 1.00 | 0.92 | 0.31 | 4 | 20.1% | 0.65 | 0.61 | 68.5% | 66.8% | 49.8% | 63.2%/48.6% | 17.9 (interpolated) | pass | 0.420 (unverified) | 0.81 |
| 6 | `cfg_bd73` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 196/0/204 | 400 | 52.9% | 8.9% | 0.98 | -9.2% | 304 | 1.43 | 37.3% | 177.3 | 7/7 | 1.00 | 0.97 | 0.01 | 5 | 16.3% | 0.64 | 0.72 | 50.7% | 46.5% | 44.9% | 46.7%/35.6% | 11.7 (interpolated) | pass | 0.228 (unverified) | 0.73 |
| 7 | `cfg_ddea` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=20 | 438/0/0 | 438 | 68.9% | 11.1% | 1.01 | -7.8% | 194 | 1.42 | 53.9% | 195.3 | 7/7 | 1.00 | 0.90 | 0.11 | 5 | 29.0% | 0.49 | 0.64 | 63.3% | 60.7% | 63.2% | 60.8%/45.3% | 13.0 (interpolated) | pass | 0.242 (unverified) | 1.02 |
| 8 | `cfg_7191` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 109/0/181 | 290 | 57.9% | 9.6% | 1.08 | -6.3% | 196 | 1.58 | 33.5% | 129.5 | 7/7 | 1.00 | 0.77 | 0.31 | 5 | 14.5% | 0.69 | 0.72 | 55.5% | 53.5% | 37.2% | 53.0%/42.0% | 17.4 (interpolated) | pass | 0.292 (unverified) | 0.75 |
| 9 | `cfg_097f` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 397/0/572 | 969 | 57.7% | 9.5% | 0.92 | -15.3% | 194 | 1.27 | 45.9% | 430.8 | 6/6 | 1.00 | 0.69 | 0.23 | 4 | 36.2% | 0.37 | 0.50 | 51.3% | 44.4% | 80.0% | 50.4%/35.3% | 5.8 (interpolated) | pass | 0.190 (unverified) | 0.48 |
| 10 | `cfg_717b` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=55, direction=long, hold=overnight, stop=3.0, adx_filter=off | 640/0/65 | 705 | 79.5% | 12.4% | 0.99 | -11.3% | 175 | 1.36 | 56.5% | 314.3 | 6/6 | 1.00 | 0.91 | 0.08 | 5 | 34.8% | 0.49 | 0.53 | 73.1% | 66.7% | 52.7% | 71.1%/51.5% | 9.2 (interpolated) | pass | 0.240 (unverified) | 0.74 |
| 11 | `cfg_5eca` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=55, direction=long, hold=overnight, stop=none, adx_filter=20 | 457/0/0 | 457 | 58.5% | 9.7% | 0.96 | -9.4% | 232 | 1.39 | 48.1% | 202.0 | 6/6 | 1.00 | 0.83 | 0.13 | 5 | 24.3% | 0.50 | 0.62 | 53.7% | 49.2% | 48.7% | 50.9%/38.1% | 11.2 (interpolated) | pass | 0.209 (unverified) | 0.91 |
| 12 | `cfg_9fb8` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=55, direction=both, hold=overnight, stop=3.0, adx_filter=off | 1261/0/149 | 1410 | 127.3% | 17.9% | 1.01 | -14.6% | 314 | 1.25 | 102.0% | 628.8 | 6/6 | 1.00 | 0.76 | 0.25 | 3 | 47.3% | 0.51 | 0.48 | 108.5% | 93.2% | 78.0% | 112.8%/81.9% | 6.7 (interpolated) | pass | 0.246 (unverified) | 0.64 |
| 13 | `cfg_bc50` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=144, direction=long, hold=overnight, stop=none, adx_filter=20 | 713/0/0 | 713 | 64.7% | 10.5% | 0.94 | -12.0% | 208 | 1.31 | 53.6% | 315.6 | 7/7 | 1.00 | 0.94 | -0.01 | 5 | 38.5% | 0.34 | 0.68 | 59.0% | 54.4% | 74.5% | 59.3%/43.6% | 8.0 (interpolated) | pass | 0.199 (unverified) | 1.01 |
| 14 | `cfg_a3cb` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 256/0/499 | 755 | 61.2% | 10.0% | 1.02 | -9.3% | 235 | 1.34 | 40.8% | 336.0 | 6/6 | 1.00 | 0.78 | 0.24 | 4 | 26.0% | 0.55 | 0.61 | 53.9% | 48.3% | 61.3% | 54.2%/39.2% | 7.4 (interpolated) | pass | 0.247 (unverified) | 0.76 |
| 15 | `cfg_43ba` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=55, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 388/0/69 | 457 | 56.1% | 9.3% | 0.94 | -10.5% | 297 | 1.39 | 46.3% | 201.5 | 7/7 | 1.00 | 0.96 | -0.02 | 5 | 23.2% | 0.50 | 0.65 | 50.8% | 49.0% | 42.4% | 48.9%/35.2% | 11.0 (interpolated) | pass | 0.197 (unverified) | 1.05 |
| 16 | `cfg_a880` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=20 | 704/0/0 | 704 | 62.3% | 10.2% | 0.94 | -8.3% | 199 | 1.37 | 55.5% | 311.7 | 7/7 | 1.00 | 0.82 | 0.12 | 4 | 32.6% | 0.38 | 0.69 | 57.6% | 51.5% | 71.4% | 55.6%/42.2% | 7.9 (interpolated) | pass | 0.196 (unverified) | 0.94 |
| 17 | `cfg_a358` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=30 | 364/0/0 | 364 | 53.2% | 8.9% | 0.87 | -8.6% | 214 | 1.38 | 48.3% | 161.7 | 6/6 | 1.00 | 0.76 | 0.12 | 4 | 17.7% | 0.60 | 0.80 | 49.6% | 48.1% | 52.8% | 48.5%/33.0% | 13.0 (interpolated) | pass | 0.158 (unverified) | 1.13 |
| 18 | `cfg_fe17` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=off | 319/0/258 | 577 | 66.1% | 10.7% | 0.97 | -12.3% | 314 | 1.37 | 47.5% | 255.2 | 6/6 | 1.00 | 0.89 | 0.08 | 4 | 23.8% | 0.58 | 0.62 | 63.1% | 58.8% | 60.4% | 60.2%/45.0% | 10.1 (interpolated) | pass | 0.223 (unverified) | 0.71 |
| 19 | `cfg_d222` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 250/0/369 | 619 | 63.2% | 10.3% | 1.03 | -9.8% | 156 | 1.43 | 41.8% | 278.4 | 6/6 | 1.00 | 0.85 | 0.18 | 5 | 23.8% | 0.55 | 0.69 | 54.4% | 51.4% | 49.2% | 55.5%/38.8% | 9.0 (interpolated) | pass | 0.255 (unverified) | 0.84 |
| 20 | `cfg_4789` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=55, direction=both, hold=overnight, stop=3.0, adx_filter=off | 978/0/176 | 1154 | 124.1% | 17.5% | 1.00 | -16.2% | 353 | 1.25 | 100.4% | 513.9 | 7/7 | 1.00 | 0.69 | 0.31 | 3 | 43.2% | 0.55 | 0.50 | 109.6% | 96.9% | 54.0% | 108.8%/78.3% | 7.9 (interpolated) | pass | 0.232 (unverified) | 0.69 |
| 21 | `cfg_dd9b` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=off | 156/0/257 | 413 | 59.4% | 9.8% | 0.93 | -8.6% | 252 | 1.39 | 42.4% | 185.1 | 6/6 | 1.00 | 0.86 | 0.06 | 5 | 24.8% | 0.54 | 0.68 | 53.0% | 50.7% | 51.4% | 50.9%/40.8% | 12.1 (interpolated) | pass | 0.193 (unverified) | 0.83 |
| 22 | `cfg_befa` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=20 | 513/0/0 | 513 | 72.6% | 11.5% | 1.04 | -9.1% | 185 | 1.44 | 53.7% | 228.3 | 7/7 | 1.00 | 0.87 | 0.17 | 5 | 31.1% | 0.47 | 0.62 | 68.2% | 64.1% | 66.8% | 66.2%/47.3% | 12.0 (interpolated) | pass | 0.268 (unverified) | 0.90 |
| 23 | `cfg_aaee` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=off | 278/0/287 | 565 | 58.0% | 9.6% | 0.94 | -7.9% | 243 | 1.49 | 45.3% | 254.4 | 5/5 | 1.00 | 0.87 | 0.07 | 5 | 16.6% | 0.65 | 0.76 | 52.6% | 50.2% | 51.1% | 52.0%/37.7% | 9.8 (interpolated) | pass | 0.196 (unverified) | 0.65 |
| 24 | `cfg_8d76` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=144, direction=long, hold=overnight, stop=3.0, adx_filter=off | 766/0/146 | 912 | 68.2% | 11.0% | 0.90 | -19.1% | 218 | 1.30 | 55.9% | 405.1 | 7/7 | 1.00 | 0.86 | 0.04 | 5 | 35.3% | 0.41 | 0.65 | 57.9% | 53.1% | 65.7% | 57.0%/40.5% | 6.7 (interpolated) | pass | 0.181 (unverified) | 0.89 |
| 25 | `cfg_de77` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 415/0/173 | 588 | 52.1% | 8.8% | 0.82 | -8.2% | 256 | 1.35 | 54.5% | 258.1 | 5/5 | 1.00 | 0.82 | -0.00 | 4 | 26.5% | 0.40 | 0.68 | 48.7% | 44.5% | 43.4% | 45.1%/31.3% | 8.3 (interpolated) | pass | 0.129 (unverified) | 0.83 |
| 26 | `cfg_2a8b` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=off | 398/0/269 | 667 | 66.7% | 10.8% | 1.02 | -8.0% | 241 | 1.49 | 48.2% | 304.6 | 4/4 | 1.00 | 0.90 | 0.12 | 5 | 20.4% | 0.65 | 0.73 | 61.6% | 56.8% | 53.8% | 57.5%/41.3% | 8.9 (interpolated) | pass | 0.252 (unverified) | 0.75 |
| 27 | `cfg_c4e7` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 190/0/408 | 598 | 45.5% | 7.8% | 0.86 | -10.5% | 244 | 1.33 | 37.8% | 264.9 | 7/7 | 1.00 | 0.71 | 0.15 | 3 | 17.2% | 0.56 | 0.84 | 39.8% | 36.3% | 50.0% | 40.6%/27.2% | 7.2 (interpolated) | pass | 0.148 (unverified) | 1.19 |
| 28 | `cfg_33c2` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=89, direction=long, hold=overnight, stop=3.0, adx_filter=off | 309/0/72 | 381 | 62.5% | 10.2% | 0.91 | -9.5% | 228 | 1.42 | 57.0% | 168.5 | 7/7 | 1.00 | 0.82 | 0.09 | 5 | 20.3% | 0.61 | 0.66 | 59.3% | 55.9% | 51.6% | 56.8%/44.4% | 14.5 (interpolated) | pass | 0.180 (unverified) | 1.00 |
| 29 | `cfg_71a1` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 81/0/147 | 228 | 51.9% | 8.7% | 0.90 | -8.3% | 202 | 1.61 | 41.6% | 103.7 | 7/7 | 1.00 | 0.80 | 0.10 | 4 | 16.3% | 0.63 | 0.75 | 50.8% | 49.8% | 47.9% | 47.2%/32.0% | 19.9 (interpolated) | pass | 0.169 (unverified) | 0.73 |
| 30 | `cfg_5f1a` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=off | 548/0/142 | 690 | 63.7% | 10.4% | 0.93 | -11.1% | 256 | 1.37 | 55.5% | 301.5 | 7/7 | 1.00 | 0.87 | 0.06 | 4 | 26.1% | 0.49 | 0.71 | 55.9% | 51.7% | 50.8% | 54.1%/41.3% | 8.0 (interpolated) | pass | 0.188 (unverified) | 0.76 |
| 31 | `cfg_3448` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=off | 460/0/245 | 705 | 63.3% | 10.3% | 0.91 | -13.4% | 267 | 1.33 | 49.9% | 311.8 | 5/5 | 1.00 | 0.97 | -0.06 | 4 | 24.6% | 0.55 | 0.60 | 56.5% | 52.0% | 42.7% | 55.9%/41.5% | 8.0 (interpolated) | pass | 0.187 (unverified) | 0.88 |
| 32 | `cfg_5509` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 162/0/47 | 209 | 61.0% | 10.0% | 0.95 | -9.1% | 143 | 1.67 | 58.0% | 94.5 | 8/8 | 1.00 | 0.82 | 0.13 | 5 | 24.5% | 0.54 | 0.76 | 56.4% | 55.0% | 60.6% | 51.0%/40.6% | 23.8 (interpolated) | pass | 0.202 (unverified) | 0.88 |
| 33 | `cfg_68d2` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 423/519/945 | 1887 | 53.8% | 9.0% | 1.07 | -8.7% | 459 | 1.19 | 42.3% | 840.1 | 6/6 | 1.00 | 0.65 | 0.43 | 5 | 33.1% | 0.39 | 0.38 | 40.0% | 27.3% | 23.9% | 49.6%/37.0% | 3.3 (interpolated) | pass | 0.290 (unverified) | 0.26 |
| 34 | `cfg_95a3` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 451/0/461 | 912 | 56.9% | 9.4% | 0.83 | -18.7% | 218 | 1.28 | 47.6% | 403.5 | 6/6 | 1.00 | 0.80 | 0.03 | 5 | 24.5% | 0.53 | 0.72 | 49.7% | 41.3% | 58.7% | 52.1%/37.2% | 5.9 (interpolated) | pass | 0.143 (unverified) | 0.69 |
| 35 | `cfg_ca43` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 120/0/123 | 243 | 68.1% | 10.9% | 1.04 | -8.0% | 181 | 1.87 | 49.2% | 110.4 | 6/6 | 1.00 | 0.93 | 0.11 | 5 | 36.0% | 0.41 | 0.65 | 66.8% | 63.3% | 47.6% | 60.3%/49.2% | 22.8 (interpolated) | pass | 0.269 (unverified) | 0.60 |
| 36 | `cfg_d7a0` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 98/0/166 | 264 | 40.0% | 7.0% | 0.76 | -8.0% | 244 | 1.41 | 37.7% | 118.4 | 7/7 | 1.00 | 0.71 | 0.05 | 4 | 14.4% | 0.60 | 0.72 | 35.9% | 35.0% | 51.0% | 34.0%/25.2% | 13.7 (interpolated) | pass | 0.102 (unverified) | 0.94 |
| 37 | `cfg_0c3c` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=377, direction=long, hold=overnight, stop=3.0, adx_filter=off | 390/0/102 | 492 | 59.1% | 9.7% | 0.87 | -9.9% | 193 | 1.41 | 57.2% | 219.3 | 6/6 | 1.00 | 0.80 | 0.07 | 4 | 21.6% | 0.59 | 0.77 | 56.3% | 50.2% | 51.4% | 53.0%/39.3% | 10.4 (interpolated) | pass | 0.157 (unverified) | 1.02 |
| 38 | `cfg_2a91` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 274/0/463 | 737 | 44.8% | 7.7% | 0.76 | -13.2% | 259 | 1.28 | 43.0% | 325.4 | 6/6 | 1.00 | 0.84 | -0.09 | 4 | 21.5% | 0.46 | 0.83 | 39.6% | 35.7% | 51.1% | 39.7%/25.4% | 6.0 (interpolated) | pass | 0.109 (unverified) | 0.98 |
| 39 | `cfg_caaf` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 166/0/336 | 502 | 64.8% | 10.5% | 1.08 | -12.4% | 288 | 1.50 | 39.1% | 225.6 | 6/6 | 1.00 | 0.79 | 0.29 | 4 | 17.9% | 0.68 | 0.68 | 62.2% | 58.6% | 47.1% | 58.3%/43.7% | 11.3 (interpolated) | pass | 0.297 (unverified) | 0.82 |
| 40 | `cfg_d147` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 196/0/44 | 240 | 59.2% | 9.8% | 0.93 | -8.2% | 160 | 1.68 | 53.4% | 109.8 | 7/7 | 1.00 | 0.87 | 0.06 | 5 | 22.2% | 0.58 | 0.73 | 57.4% | 56.3% | 63.4% | 50.2%/38.3% | 21.1 (interpolated) | pass | 0.194 (unverified) | 0.80 |
| 41 | `cfg_07d9` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=off | 588/0/209 | 797 | 56.1% | 9.3% | 0.88 | -12.6% | 253 | 1.30 | 52.9% | 353.2 | 5/5 | 1.00 | 0.84 | 0.03 | 4 | 22.5% | 0.52 | 0.67 | 51.9% | 44.8% | 42.1% | 50.9%/34.5% | 6.6 (interpolated) | pass | 0.160 (unverified) | 0.98 |
| 42 | `cfg_8d02` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=20 | 270/471/850 | 1591 | 42.0% | 7.3% | 0.93 | -8.1% | 204 | 1.17 | 37.6% | 699.9 | 7/7 | 1.00 | 0.37 | 0.56 | 5 | 24.8% | 0.41 | 0.44 | 29.4% | 20.2% | 24.1% | 38.3%/28.0% | 3.1 (interpolated) | pass | 0.185 (unverified) | 0.31 |
| 43 | `cfg_3ba5` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=off | 228/0/187 | 415 | 49.2% | 8.3% | 0.84 | -7.1% | 183 | 1.35 | 47.9% | 184.4 | 7/7 | 1.00 | 0.75 | 0.09 | 4 | 19.2% | 0.56 | 0.72 | 47.4% | 44.8% | 52.9% | 44.7%/32.6% | 10.8 (interpolated) | pass | 0.138 (unverified) | 1.09 |
| 44 | `cfg_0162` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 120/0/352 | 472 | 52.9% | 8.9% | 0.96 | -9.3% | 172 | 1.49 | 32.0% | 208.2 | 5/5 | 1.00 | 0.63 | 0.33 | 5 | 25.5% | 0.44 | 0.56 | 50.0% | 46.6% | 50.0% | 47.4%/37.0% | 10.2 (interpolated) | pass | 0.215 (unverified) | 0.50 |
| 45 | `cfg_bb12` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 129/0/114 | 243 | 48.0% | 8.2% | 0.85 | -8.5% | 237 | 1.65 | 47.6% | 108.8 | 7/7 | 1.00 | 0.83 | 0.02 | 4 | 22.0% | 0.47 | 0.83 | 46.4% | 44.8% | 50.0% | 43.3%/32.6% | 18.2 (interpolated) | pass | 0.144 (unverified) | 0.90 |
| 46 | `cfg_17a7` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 168/0/116 | 284 | 54.6% | 9.1% | 0.89 | -7.7% | 176 | 1.65 | 53.1% | 126.2 | 6/6 | 1.00 | 0.79 | 0.10 | 4 | 26.5% | 0.44 | 0.76 | 53.1% | 50.9% | 42.2% | 49.9%/38.0% | 16.6 (interpolated) | pass | 0.170 (unverified) | 1.00 |
| 47 | `cfg_7b5a` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=off | 220/0/262 | 482 | 57.8% | 9.6% | 0.87 | -11.1% | 314 | 1.34 | 44.7% | 215.2 | 6/6 | 1.00 | 0.82 | 0.05 | 3 | 16.4% | 0.72 | 0.80 | 54.2% | 50.9% | 56.6% | 52.7%/41.7% | 11.0 (interpolated) | pass | 0.164 (unverified) | 0.59 |
| 48 | `cfg_ffb3` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 176/0/440 | 616 | 58.6% | 9.7% | 1.01 | -9.1% | 518 | 1.41 | 38.1% | 274.5 | 5/5 | 1.00 | 0.79 | 0.22 | 4 | 22.2% | 0.53 | 0.57 | 52.1% | 49.0% | 51.3% | 53.3%/41.0% | 8.7 (interpolated) | pass | 0.238 (unverified) | 0.95 |
| 49 | `cfg_ff4b` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=off | 548/0/583 | 1131 | 100.9% | 15.0% | 0.96 | -12.9% | 299 | 1.36 | 79.0% | 516.7 | 5/5 | 1.00 | 0.80 | 0.16 | 3 | 16.7% | 0.74 | 0.79 | 87.4% | 79.3% | 82.5% | 85.9%/58.8% | 7.5 (interpolated) | pass | 0.205 (unverified) | 0.46 |
| 50 | `cfg_467e` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=off | 246/0/699 | 945 | 100.5% | 14.9% | 1.05 | -11.8% | 372 | 1.38 | 56.6% | 424.5 | 5/5 | 1.00 | 0.64 | 0.42 | 3 | 55.7% | 0.45 | 0.48 | 92.6% | 80.3% | 69.1% | 89.6%/65.7% | 8.3 (interpolated) | pass | 0.271 (unverified) | 0.46 |
| 51 | `cfg_647c` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 72/0/84 | 156 | 52.3% | 8.8% | 0.99 | -9.0% | 238 | 1.96 | 48.6% | 68.3 | 6/6 | 1.00 | 0.86 | 0.13 | 4 | 22.8% | 0.43 | 0.96 | 51.8% | 50.0% | 36.0% | 46.0%/34.7% | n/a (profitable_beyond_25.0x) | pass | 0.244 (unverified) | 0.77 |
| 52 | `cfg_4b7e` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 90/0/176 | 266 | 48.9% | 8.3% | 0.95 | -7.1% | 244 | 1.52 | 34.9% | 118.6 | 5/5 | 1.00 | 0.78 | 0.17 | 5 | 18.7% | 0.54 | 0.73 | 46.3% | 43.8% | 61.7% | 43.8%/31.6% | 16.0 (interpolated) | pass | 0.204 (unverified) | 0.98 |
| 53 | `cfg_a782` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=144, direction=long, hold=overnight, stop=none, adx_filter=30 | 584/0/0 | 584 | 51.2% | 8.6% | 0.90 | -12.8% | 328 | 1.32 | 43.2% | 260.9 | 5/5 | 1.00 | 0.77 | 0.13 | 4 | 17.0% | 0.60 | 0.77 | 46.3% | 40.9% | 54.2% | 43.6%/31.9% | 7.9 (interpolated) | pass | 0.168 (unverified) | 1.04 |
| 54 | `cfg_faf5` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=off | 637/0/518 | 1155 | 107.2% | 15.7% | 0.96 | -15.1% | 318 | 1.25 | 84.8% | 512.5 | 6/6 | 1.00 | 0.79 | 0.17 | 3 | 40.5% | 0.55 | 0.52 | 100.6% | 82.5% | 65.9% | 93.4%/66.8% | 7.4 (interpolated) | pass | 0.210 (unverified) | 0.61 |
| 55 | `cfg_0cdf` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 156/0/168 | 324 | 49.9% | 8.4% | 0.85 | -7.4% | 209 | 1.44 | 46.0% | 144.8 | 7/7 | 1.00 | 0.80 | 0.05 | 5 | 24.3% | 0.44 | 0.65 | 48.4% | 44.2% | 47.0% | 43.5%/33.2% | 14.2 (interpolated) | pass | 0.144 (unverified) | 0.96 |
| 56 | `cfg_84ba` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 59/0/103 | 162 | 47.2% | 8.0% | 0.86 | -8.5% | 182 | 1.79 | 43.9% | 73.1 | 7/7 | 1.00 | 0.66 | 0.20 | 4 | 28.0% | 0.36 | 0.79 | 46.2% | 45.4% | 42.7% | 40.0%/30.7% | 24.8 (interpolated) | pass | 0.150 (unverified) | 0.67 |
| 57 | `cfg_6685` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 170/0/223 | 393 | 46.3% | 7.9% | 0.90 | -8.9% | 260 | 1.38 | 37.8% | 174.6 | 6/6 | 1.00 | 0.74 | 0.17 | 4 | 14.0% | 0.63 | 0.76 | 43.1% | 39.6% | 37.0% | 42.3%/30.9% | 11.0 (interpolated) | pass | 0.171 (unverified) | 0.91 |
| 58 | `cfg_ce44` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 182/0/331 | 513 | 45.5% | 7.8% | 0.90 | -7.4% | 249 | 1.42 | 35.6% | 226.9 | 7/7 | 1.00 | 0.66 | 0.25 | 5 | 20.3% | 0.47 | 0.83 | 42.7% | 39.9% | 38.7% | 43.4%/30.9% | 9.0 (interpolated) | pass | 0.171 (unverified) | 0.94 |
| 59 | `cfg_8c3b` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=off | 911/0/499 | 1410 | 108.5% | 15.8% | 0.94 | -15.1% | 317 | 1.23 | 89.6% | 630.9 | 5/5 | 1.00 | 0.88 | 0.07 | 3 | 38.0% | 0.57 | 0.52 | 95.1% | 79.9% | 54.8% | 94.7%/64.2% | 6.0 (interpolated) | pass | 0.201 (unverified) | 0.70 |
| 60 | `cfg_ed84` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=144, direction=long, hold=overnight, stop=none, adx_filter=30 | 525/0/0 | 525 | 48.1% | 8.2% | 0.85 | -12.4% | 328 | 1.30 | 44.0% | 234.2 | 6/6 | 1.00 | 0.82 | 0.02 | 3 | 16.9% | 0.59 | 0.82 | 43.1% | 38.9% | 53.1% | 41.0%/28.4% | 8.4 (interpolated) | pass | 0.140 (unverified) | 0.98 |
| 61 | `cfg_0ee5` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=off | 52/0/78 | 130 | 37.4% | 6.6% | 0.77 | -11.7% | 222 | 1.74 | 45.6% | 57.8 | 5/5 | 1.00 | 0.84 | -0.07 | 3 | 13.6% | 0.55 | 1.20 | 36.1% | 35.0% | 40.3% | 34.1%/20.0% | n/a (profitable_beyond_25.0x) | pass | 0.128 (unverified) | 0.58 |
| 62 | `cfg_6347` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 69/0/113 | 182 | 49.0% | 8.3% | 0.86 | -8.7% | 153 | 1.74 | 47.5% | 80.7 | 6/6 | 1.00 | 0.70 | 0.16 | 5 | 29.2% | 0.36 | 0.78 | 46.7% | 46.0% | 36.8% | 44.6%/32.8% | 22.6 (interpolated) | pass | 0.154 (unverified) | 0.64 |
| 63 | `cfg_8a33` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 130/0/308 | 438 | 45.2% | 7.8% | 0.92 | -8.2% | 274 | 1.45 | 34.0% | 195.3 | 7/7 | 1.00 | 0.58 | 0.34 | 4 | 16.7% | 0.56 | 0.85 | 42.9% | 38.2% | 28.1% | 40.3%/28.9% | 10.0 (interpolated) | pass | 0.178 (unverified) | 1.08 |
| 64 | `cfg_960f` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 101/0/85 | 186 | 54.6% | 9.1% | 0.89 | -9.7% | 231 | 1.83 | 52.0% | 82.9 | 5/5 | 1.00 | 0.81 | 0.08 | 4 | 30.2% | 0.40 | 1.08 | 51.8% | 51.2% | 42.3% | 50.0%/34.7% | 24.5 (interpolated) | pass | 0.168 (unverified) | 0.73 |
| 65 | `cfg_f22e` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 417/0/562 | 979 | 109.3% | 15.9% | 1.02 | -14.8% | 186 | 1.43 | 73.0% | 445.5 | 6/6 | 1.00 | 0.71 | 0.31 | 4 | 30.9% | 0.59 | 0.73 | 97.2% | 89.3% | 65.9% | 94.6%/61.8% | 8.6 (interpolated) | pass | 0.248 (unverified) | 0.46 |
| 66 | `cfg_6465` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 489/0/433 | 922 | 74.2% | 11.7% | 0.88 | -11.6% | 327 | 1.24 | 69.0% | 407.3 | 6/6 | 0.83 | 0.64 | 0.24 | 3 | 22.9% | 0.62 | 0.64 | 67.8% | 59.5% | 30.4% | 63.4%/46.6% | 7.2 (interpolated) | pass | 0.156 (unverified) | 0.71 |
| 67 | `cfg_8f96` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=off | 1238/0/0 | 1238 | 86.9% | 13.3% | 0.80 | -14.5% | 304 | 1.22 | 100.3% | 554.6 | 6/6 | 1.00 | 0.66 | 0.14 | 3 | 25.1% | 0.61 | 0.66 | 75.7% | 67.0% | 84.4% | 75.7%/49.1% | 6.2 (interpolated) | pass | 0.120 (unverified) | 0.51 |
| 68 | `cfg_8a0c` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 172/0/110 | 282 | 50.8% | 8.6% | 0.88 | -7.9% | 239 | 1.64 | 49.3% | 126.1 | 6/6 | 1.00 | 0.84 | 0.03 | 4 | 22.7% | 0.48 | 0.83 | 48.2% | 46.3% | 64.1% | 44.0%/31.8% | 16.0 (interpolated) | pass | 0.160 (unverified) | 0.71 |
| 69 | `cfg_2c91` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=55, direction=both, hold=overnight, stop=3.0, adx_filter=off | 1467/0/127 | 1594 | 90.8% | 13.8% | 0.80 | -17.7% | 314 | 1.20 | 102.7% | 701.3 | 6/6 | 1.00 | 0.70 | 0.09 | 3 | 23.0% | 0.63 | 0.62 | 77.9% | 63.6% | 65.6% | 87.4%/57.6% | 5.1 (interpolated) | pass | 0.120 (unverified) | 0.79 |
| 70 | `cfg_cbde` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=20 | 723/0/325 | 1048 | 102.1% | 15.1% | 0.90 | -12.6% | 295 | 1.29 | 86.9% | 473.8 | 8/8 | 1.00 | 0.69 | 0.21 | 4 | 39.5% | 0.49 | 0.60 | 94.0% | 79.0% | 73.9% | 93.8%/73.7% | 7.9 (interpolated) | pass | 0.167 (unverified) | 0.61 |
| 71 | `cfg_fff7` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=34, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 498/0/68 | 566 | 48.3% | 8.2% | 0.83 | -14.2% | 320 | 1.28 | 47.1% | 252.3 | 7/7 | 1.00 | 0.72 | 0.11 | 4 | 18.2% | 0.56 | 0.67 | 42.2% | 38.4% | 34.7% | 42.9%/30.2% | 8.0 (interpolated) | pass | 0.133 (unverified) | 0.95 |
| 72 | `cfg_b220` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 248/0/644 | 892 | 68.5% | 11.0% | 0.80 | -12.7% | 506 | 1.32 | 59.7% | 400.5 | 7/7 | 1.00 | 0.64 | 0.16 | 3 | 16.9% | 0.62 | 0.80 | 62.5% | 55.6% | 71.0% | 61.4%/41.8% | 7.1 (interpolated) | pass | 0.110 (unverified) | 0.70 |
| 73 | `cfg_a974` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=off | 1100/0/280 | 1380 | 85.7% | 13.2% | 0.80 | -12.9% | 484 | 1.23 | 96.3% | 608.3 | 7/7 | 1.00 | 0.72 | 0.08 | 5 | 32.8% | 0.48 | 0.66 | 75.1% | 61.8% | 75.2% | 71.8%/48.3% | 5.6 (interpolated) | pass | 0.118 (unverified) | 0.60 |
| 74 | `cfg_e5bc` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=55, direction=both, hold=overnight, stop=none, adx_filter=off | 1594/0/0 | 1594 | 87.9% | 13.5% | 0.78 | -20.1% | 353 | 1.19 | 104.4% | 703.3 | 5/5 | 1.00 | 0.70 | 0.08 | 3 | 17.2% | 0.70 | 0.64 | 74.1% | 57.8% | 66.4% | 73.0%/51.6% | 4.9 (interpolated) | pass | 0.111 (unverified) | 0.73 |
| 75 | `cfg_34b8` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=20 | 891/0/0 | 891 | 89.6% | 13.7% | 0.81 | -13.3% | 311 | 1.24 | 97.1% | 402.7 | 7/7 | 1.00 | 0.64 | 0.17 | 3 | 22.8% | 0.66 | 0.72 | 84.2% | 70.6% | 83.7% | 79.5%/56.3% | 8.2 (interpolated) | pass | 0.121 (unverified) | 0.78 |
| 76 | `cfg_9f6f` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 76/0/248 | 324 | 40.0% | 7.0% | 0.83 | -5.9% | 253 | 1.49 | 32.6% | 144.3 | 6/6 | 1.00 | 0.79 | 0.04 | 4 | 25.9% | 0.36 | 0.68 | 38.1% | 35.9% | 43.5% | 37.3%/27.1% | 11.6 (interpolated) | pass | 0.134 (unverified) | 0.87 |
| 77 | `cfg_4397` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=20 | 1158/0/0 | 1158 | 80.2% | 12.5% | 0.76 | -12.5% | 292 | 1.23 | 96.4% | 512.1 | 7/7 | 1.00 | 0.66 | 0.10 | 5 | 34.2% | 0.45 | 0.68 | 69.8% | 63.0% | 94.6% | 71.3%/53.3% | 6.3 (interpolated) | pass | 0.102 (unverified) | 0.78 |
| 78 | `cfg_6752` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 244/0/228 | 472 | 39.0% | 6.8% | 0.77 | -9.4% | 297 | 1.29 | 39.3% | 207.6 | 6/6 | 1.00 | 0.68 | 0.09 | 4 | 14.9% | 0.56 | 0.78 | 34.5% | 30.8% | 31.5% | 35.0%/26.2% | 8.0 (interpolated) | pass | 0.102 (unverified) | 0.94 |
| 79 | `cfg_6ccc` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=off | 130/0/231 | 361 | 48.6% | 8.3% | 0.86 | -12.8% | 565 | 1.39 | 38.8% | 160.7 | 6/6 | 1.00 | 0.63 | 0.23 | 4 | 9.0% | 0.74 | 0.84 | 45.6% | 43.8% | 23.2% | 43.4%/30.3% | 12.2 (interpolated) | pass | 0.148 (unverified) | 0.55 |
| 80 | `cfg_2303` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=144, direction=both, hold=overnight, stop=none, adx_filter=20 | 1455/0/0 | 1455 | 81.6% | 12.7% | 0.78 | -16.7% | 304 | 1.18 | 95.3% | 644.1 | 7/7 | 0.86 | 0.76 | 0.02 | 4 | 34.4% | 0.43 | 0.68 | 66.1% | 57.9% | 89.2% | 70.1%/46.8% | 5.2 (interpolated) | pass | 0.118 (unverified) | 0.78 |
| 81 | `cfg_9714` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=off | 123/0/89 | 212 | 47.1% | 8.0% | 0.78 | -9.5% | 202 | 1.66 | 54.2% | 93.0 | 4/4 | 1.00 | 0.93 | -0.15 | 4 | 26.6% | 0.38 | 1.18 | 46.3% | 45.2% | 43.6% | 41.3%/26.1% | 20.2 (interpolated) | pass | 0.114 (unverified) | 0.89 |
| 82 | `cfg_09c6` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=both, hold=overnight, stop=none, adx_filter=20 | 1234/0/0 | 1234 | 93.3% | 14.1% | 0.85 | -16.0% | 383 | 1.21 | 96.3% | 544.9 | 7/7 | 1.00 | 0.68 | 0.17 | 3 | 38.3% | 0.50 | 0.61 | 83.5% | 74.8% | 99.4% | 82.8%/58.4% | 6.4 (interpolated) | pass | 0.147 (unverified) | 0.88 |
| 83 | `cfg_87cb` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=off | 645/0/359 | 1004 | 76.1% | 12.0% | 0.76 | -12.6% | 295 | 1.21 | 89.4% | 453.7 | 7/7 | 1.00 | 0.73 | 0.03 | 3 | 17.3% | 0.72 | 0.84 | 71.9% | 62.1% | 72.2% | 74.4%/48.7% | 7.0 (interpolated) | pass | 0.100 (unverified) | 0.65 |
| 84 | `cfg_5e88` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=34, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 238/0/426 | 664 | 73.5% | 11.7% | 0.88 | -12.4% | 389 | 1.27 | 65.8% | 299.1 | 6/6 | 0.83 | 0.61 | 0.27 | 3 | 25.5% | 0.60 | 0.69 | 66.3% | 61.0% | 35.1% | 60.3%/42.8% | 9.3 (interpolated) | pass | 0.160 (unverified) | 0.75 |
| 85 | `cfg_a5ee` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 87/0/47 | 134 | 43.5% | 7.5% | 0.81 | -9.5% | 182 | 1.71 | 45.4% | 60.8 | 7/7 | 1.00 | 0.69 | 0.11 | 4 | 19.2% | 0.54 | 0.92 | 41.9% | 41.2% | 42.1% | 40.2%/25.4% | n/a (profitable_beyond_25.0x) | pass | 0.124 (unverified) | 0.63 |
| 86 | `cfg_bbdf` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 89/0/267 | 356 | 50.8% | 8.6% | 0.91 | -6.0% | 162 | 1.55 | 35.8% | 159.9 | 5/5 | 1.00 | 0.79 | 0.12 | 4 | 25.5% | 0.46 | 0.54 | 49.3% | 46.4% | 46.3% | 45.6%/35.5% | 12.9 (interpolated) | pass | 0.179 (unverified) | 0.71 |
| 87 | `cfg_cc3b` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=off | 312/0/693 | 1005 | 88.7% | 13.6% | 0.93 | -9.3% | 306 | 1.34 | 66.9% | 451.8 | 6/6 | 1.00 | 0.70 | 0.23 | 4 | 15.6% | 0.71 | 0.68 | 78.8% | 72.0% | 92.0% | 74.9%/53.4% | 7.5 (interpolated) | pass | 0.181 (unverified) | 0.54 |
| 88 | `cfg_bae1` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 121/0/183 | 304 | 62.0% | 10.1% | 1.02 | -6.7% | 229 | 1.56 | 47.0% | 137.1 | 6/6 | 1.00 | 0.76 | 0.26 | 4 | 17.2% | 0.67 | 0.57 | 60.6% | 56.8% | 54.1% | 55.0%/41.3% | 17.8 (interpolated) | pass | 0.250 (unverified) | 1.24 |
| 89 | `cfg_bbff` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=off | 182/0/174 | 356 | 49.3% | 8.4% | 0.80 | -8.4% | 244 | 1.39 | 48.8% | 158.6 | 6/6 | 1.00 | 0.81 | -0.01 | 5 | 20.9% | 0.49 | 0.66 | 45.1% | 43.2% | 46.4% | 40.8%/31.8% | 12.0 (interpolated) | pass | 0.120 (unverified) | 0.96 |
| 90 | `cfg_6b22` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 792/0/454 | 1246 | 48.7% | 8.3% | 0.76 | -18.0% | 127 | 1.21 | 49.5% | 555.3 | 5/5 | 1.00 | 0.68 | 0.08 | 5 | 30.6% | 0.34 | 0.64 | 38.9% | 31.9% | 40.8% | 46.2%/30.5% | 4.3 (interpolated) | pass | 0.107 (unverified) | 0.47 |
| 91 | `cfg_551b` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=89, direction=long, hold=overnight, stop=3.0, adx_filter=off | 117/0/86 | 203 | 58.3% | 9.6% | 0.89 | -13.0% | 249 | 1.52 | 53.2% | 91.9 | 6/6 | 1.00 | 0.77 | 0.12 | 4 | 17.3% | 0.69 | 0.75 | 56.1% | 55.2% | 48.5% | 52.6%/37.6% | 24.0 (interpolated) | pass | 0.169 (unverified) | 0.94 |
| 92 | `cfg_0577` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=144, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 102/0/88 | 190 | 49.7% | 8.4% | 0.81 | -10.8% | 201 | 1.50 | 50.3% | 86.1 | 8/8 | 1.00 | 0.74 | 0.07 | 5 | 17.9% | 0.58 | 0.77 | 49.5% | 48.4% | 42.7% | 42.7%/31.8% | 22.9 (interpolated) | pass | 0.128 (unverified) | 0.84 |
| 93 | `cfg_e7a4` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=off | 128/0/209 | 337 | 41.0% | 7.1% | 0.78 | -11.0% | 306 | 1.36 | 41.0% | 149.7 | 4/4 | 1.00 | 0.82 | -0.04 | 5 | 14.8% | 0.57 | 0.80 | 38.7% | 37.1% | 59.4% | 38.4%/24.2% | 11.9 (interpolated) | pass | 0.111 (unverified) | 0.80 |
| 94 | `cfg_7a0b` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 794/576/947 | 2317 | 41.5% | 7.2% | 0.84 | -11.3% | 502 | 1.14 | 46.9% | 1022.8 | 6/6 | 1.00 | 0.67 | 0.17 | 4 | 18.5% | 0.55 | 0.44 | 29.0% | 12.8% | 30.9% | 38.3%/28.2% | 2.5 (interpolated) | pass | 0.140 (unverified) | 0.01 |
| 95 | `cfg_407a` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 100/0/151 | 251 | 57.7% | 9.6% | 1.00 | -7.4% | 229 | 1.63 | 42.9% | 114.0 | 7/7 | 1.00 | 0.71 | 0.30 | 4 | 18.8% | 0.62 | 0.62 | 54.5% | 52.1% | 45.0% | 52.1%/40.5% | 19.9 (interpolated) | pass | 0.238 (unverified) | 1.00 |
| 96 | `cfg_795a` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 197/0/218 | 415 | 52.7% | 8.8% | 0.89 | -7.8% | 193 | 1.35 | 45.2% | 182.2 | 7/7 | 1.00 | 0.77 | 0.12 | 4 | 9.1% | 0.80 | 0.84 | 48.0% | 44.1% | 30.8% | 46.5%/31.0% | 11.5 (interpolated) | pass | 0.166 (unverified) | 1.22 |
| 97 | `cfg_20f3` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=89, direction=both, hold=overnight, stop=3.0, adx_filter=off | 848/0/122 | 970 | 88.6% | 13.5% | 0.80 | -14.3% | 277 | 1.26 | 98.8% | 431.6 | 7/7 | 1.00 | 0.77 | 0.03 | 4 | 34.6% | 0.48 | 0.66 | 79.5% | 69.1% | 81.5% | 76.7%/51.4% | 7.4 (interpolated) | pass | 0.122 (unverified) | 0.79 |
| 98 | `cfg_b0b2` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=off | 608/417/690 | 1715 | 33.5% | 6.0% | 0.91 | -6.9% | 314 | 1.15 | 34.7% | 752.7 | 4/4 | 1.00 | 0.64 | 0.27 | 4 | 18.5% | 0.45 | 0.48 | 26.0% | 13.4% | 14.7% | 31.3%/23.4% | 2.8 (interpolated) | pass | 0.171 (unverified) | 0.54 |
| 99 | `cfg_6b17` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 178/0/257 | 435 | 41.5% | 7.2% | 0.82 | -12.2% | 328 | 1.31 | 35.1% | 192.1 | 6/6 | 1.00 | 0.68 | 0.14 | 3 | 12.5% | 0.61 | 0.69 | 39.4% | 33.9% | 34.9% | 35.9%/26.2% | 9.2 (interpolated) | pass | 0.130 (unverified) | 0.86 |
| 100 | `cfg_f252` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 66/0/53 | 119 | 41.1% | 7.1% | 0.77 | -11.2% | 201 | 1.68 | 46.0% | 53.6 | 7/7 | 1.00 | 0.65 | 0.12 | 3 | 15.8% | 0.61 | 0.98 | 40.6% | 40.0% | 42.0% | 35.8%/24.9% | n/a (profitable_beyond_25.0x) | pass | 0.108 (unverified) | 0.72 |
| 101 | `cfg_ab49` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=long, hold=overnight, stop=3.0, adx_filter=off | 220/0/252 | 472 | 50.7% | 8.6% | 0.78 | -11.3% | 249 | 1.31 | 45.5% | 210.5 | 6/6 | 1.00 | 0.53 | 0.25 | 5 | 15.8% | 0.62 | 0.63 | 47.6% | 44.9% | 37.6% | 47.0%/31.2% | 10.2 (interpolated) | pass | 0.120 (unverified) | 0.58 |
| 102 | `cfg_53e2` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 66/0/137 | 203 | 40.7% | 7.1% | 0.82 | -8.2% | 278 | 1.52 | 37.9% | 89.9 | 5/5 | 1.00 | 0.66 | 0.16 | 3 | 10.3% | 0.73 | 0.97 | 37.9% | 37.3% | 33.8% | 35.6%/25.6% | 18.5 (interpolated) | pass | 0.143 (unverified) | 0.87 |
| 103 | `cfg_cf8e` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=89, direction=both, hold=overnight, stop=3.0, adx_filter=off | 622/0/140 | 762 | 81.3% | 12.6% | 0.77 | -15.3% | 393 | 1.24 | 97.9% | 343.0 | 7/7 | 1.00 | 0.74 | 0.03 | 3 | 21.5% | 0.69 | 0.88 | 73.0% | 65.3% | 86.3% | 72.9%/46.7% | 9.2 (interpolated) | pass | 0.109 (unverified) | 0.79 |
| 104 | `cfg_1d00` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=off | 323/0/504 | 827 | 68.0% | 10.9% | 0.75 | -16.3% | 524 | 1.20 | 74.7% | 371.0 | 6/6 | 1.00 | 0.72 | 0.03 | 3 | 22.6% | 0.54 | 0.73 | 58.3% | 52.6% | 74.2% | 59.1%/40.6% | 7.4 (interpolated) | pass | 0.104 (unverified) | 0.80 |
| 105 | `cfg_0260` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=off | 258/0/539 | 797 | 47.6% | 8.1% | 0.82 | -14.8% | 272 | 1.26 | 39.3% | 359.9 | 5/5 | 1.00 | 0.64 | 0.18 | 4 | 27.9% | 0.42 | 0.62 | 40.8% | 34.0% | 33.6% | 40.1%/30.2% | 5.9 (interpolated) | pass | 0.136 (unverified) | 0.64 |
| 106 | `cfg_0e1d` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 541/0/504 | 1045 | 46.6% | 8.0% | 0.78 | -12.5% | 149 | 1.23 | 46.6% | 465.9 | 6/6 | 1.00 | 0.59 | 0.18 | 5 | 25.2% | 0.43 | 0.67 | 39.4% | 30.7% | 41.6% | 41.9%/28.1% | 4.9 (interpolated) | pass | 0.113 (unverified) | 0.72 |
| 107 | `cfg_7d00` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 368/0/438 | 806 | 68.6% | 11.0% | 0.84 | -15.6% | 374 | 1.25 | 65.8% | 358.4 | 7/7 | 0.86 | 0.69 | 0.15 | 3 | 27.5% | 0.54 | 0.65 | 60.1% | 51.6% | 36.5% | 61.2%/42.9% | 7.4 (interpolated) | pass | 0.138 (unverified) | 0.60 |
| 108 | `cfg_f188` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 224/0/418 | 642 | 63.2% | 10.3% | 0.82 | -13.9% | 511 | 1.25 | 61.6% | 287.4 | 7/7 | 1.00 | 0.71 | 0.11 | 3 | 24.2% | 0.50 | 0.68 | 58.4% | 54.1% | 47.0% | 57.2%/38.6% | 8.8 (interpolated) | pass | 0.128 (unverified) | 0.94 |
| 109 | `cfg_46fa` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=off | 50/0/212 | 262 | 35.0% | 6.2% | 0.79 | -7.2% | 216 | 1.54 | 32.6% | 116.5 | 4/4 | 1.00 | 0.80 | -0.01 | 4 | 15.9% | 0.52 | 0.94 | 32.5% | 31.3% | 45.0% | 32.0%/25.0% | 12.7 (interpolated) | pass | 0.118 (unverified) | 0.79 |
| 110 | `cfg_1e17` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=off | 155/0/558 | 713 | 75.1% | 11.9% | 0.82 | -8.3% | 288 | 1.36 | 58.6% | 322.1 | 5/5 | 1.00 | 0.67 | 0.15 | 5 | 15.0% | 0.75 | 0.74 | 68.5% | 63.4% | 68.3% | 67.8%/48.6% | 9.0 (interpolated) | pass | 0.125 (unverified) | 0.04 |
| 111 | `cfg_46cd` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 157/412/842 | 1411 | 31.0% | 5.6% | 0.80 | -9.7% | 508 | 1.15 | 32.9% | 624.9 | 6/6 | 1.00 | 0.48 | 0.32 | 3 | 10.6% | 0.66 | 0.66 | 21.3% | 13.2% | 30.4% | 29.4%/19.4% | 2.8 (interpolated) | pass | 0.113 (unverified) | 0.24 |
| 112 | `cfg_e4fa` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=34, direction=both, hold=overnight, stop=1.5, adx_filter=off | 353/0/502 | 855 | 83.5% | 12.9% | 0.86 | -13.8% | 452 | 1.22 | 79.3% | 386.8 | 5/5 | 1.00 | 0.74 | 0.12 | 4 | 22.0% | 0.75 | 0.72 | 70.3% | 67.6% | 71.6% | 72.8%/47.9% | 8.1 (interpolated) | pass | 0.149 (unverified) | 0.87 |
| 113 | `cfg_6d20` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 206/0/608 | 814 | 73.6% | 11.7% | 0.79 | -14.1% | 515 | 1.36 | 61.3% | 360.0 | 7/7 | 1.00 | 0.47 | 0.32 | 4 | 25.8% | 0.50 | 0.67 | 67.9% | 62.2% | 75.9% | 68.7%/49.7% | 7.9 (interpolated) | pass | 0.107 (unverified) | 0.63 |
| 114 | `cfg_fd67` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=off | 251/0/420 | 671 | 69.3% | 11.1% | 0.75 | -11.9% | 410 | 1.26 | 75.7% | 301.0 | 6/6 | 1.00 | 0.57 | 0.18 | 3 | 24.9% | 0.60 | 0.81 | 64.7% | 60.2% | 53.5% | 62.8%/44.0% | 8.8 (interpolated) | pass | 0.098 (unverified) | 0.87 |
| 115 | `cfg_a744` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 82/0/167 | 249 | 42.9% | 7.4% | 0.78 | -13.2% | 431 | 1.45 | 41.1% | 112.1 | 6/6 | 1.00 | 0.79 | -0.01 | 4 | 13.1% | 0.71 | 0.81 | 40.0% | 37.6% | 34.1% | 34.8%/25.6% | 14.9 (interpolated) | pass | 0.112 (unverified) | 0.97 |
| 116 | `cfg_6af9` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=off | 54/294/557 | 905 | 24.9% | 4.6% | 0.78 | -7.8% | 407 | 1.20 | 22.0% | 399.8 | 5/5 | 1.00 | 0.67 | 0.11 | 4 | 9.3% | 0.63 | 0.62 | 19.3% | 13.2% | -1.6% | 21.8%/13.1% | 3.4 (interpolated) | pass | 0.095 (unverified) | 0.85 |
| 117 | `cfg_3ddd` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 246/0/234 | 480 | 69.1% | 11.1% | 0.75 | -15.3% | 463 | 1.38 | 74.9% | 218.7 | 6/6 | 0.83 | 0.69 | 0.06 | 4 | 18.2% | 0.71 | 1.04 | 67.0% | 64.5% | 42.2% | 64.4%/39.5% | 12.8 (interpolated) | pass | 0.101 (unverified) | 0.62 |
| 118 | `cfg_dedf` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 131/0/373 | 504 | 37.9% | 6.6% | 0.81 | -6.9% | 314 | 1.32 | 30.1% | 223.2 | 7/7 | 1.00 | 0.48 | 0.34 | 4 | 13.1% | 0.64 | 0.80 | 33.3% | 30.2% | 22.8% | 33.9%/24.0% | 7.4 (interpolated) | pass | 0.122 (unverified) | 0.90 |
| 119 | `cfg_3a1f` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 340/0/502 | 842 | 45.6% | 7.8% | 0.79 | -10.5% | 158 | 1.27 | 41.4% | 372.8 | 6/6 | 1.00 | 0.57 | 0.22 | 5 | 24.5% | 0.42 | 0.70 | 39.6% | 34.5% | 35.3% | 39.6%/27.4% | 5.5 (interpolated) | pass | 0.119 (unverified) | 0.64 |
| 120 | `cfg_5412` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 70/0/106 | 176 | 39.7% | 6.9% | 0.80 | -7.8% | 283 | 1.65 | 39.1% | 79.6 | 7/7 | 1.00 | 0.75 | 0.05 | 4 | 16.0% | 0.57 | 0.85 | 38.8% | 37.7% | 31.3% | 35.5%/23.2% | 20.5 (interpolated) | pass | 0.134 (unverified) | 0.50 |
| 121 | `cfg_2b9c` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 209/0/386 | 595 | 82.6% | 12.8% | 0.97 | -11.8% | 389 | 1.35 | 60.9% | 268.4 | 7/7 | 1.00 | 0.44 | 0.53 | 3 | 27.8% | 0.59 | 0.63 | 74.2% | 66.8% | 33.7% | 68.4%/47.3% | 11.0 (interpolated) | pass | 0.216 (unverified) | 0.49 |
| 122 | `cfg_b5ae` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=off | 77/273/510 | 860 | 24.3% | 4.4% | 0.77 | -4.5% | 258 | 1.20 | 21.8% | 381.3 | 6/6 | 1.00 | 0.64 | 0.14 | 4 | 8.7% | 0.64 | 0.61 | 18.4% | 14.0% | 0.0% | 20.6%/11.9% | 3.6 (interpolated) | pass | 0.099 (unverified) | 0.55 |
| 123 | `cfg_2faa` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 153/488/1020 | 1661 | 41.3% | 7.2% | 0.82 | -10.7% | 309 | 1.16 | 39.7% | 732.6 | 6/6 | 1.00 | 0.67 | 0.15 | 5 | 19.2% | 0.54 | 0.45 | 29.1% | 18.3% | 5.5% | 37.5%/27.2% | 3.0 (interpolated) | pass | 0.135 (unverified) | 0.61 |
| 124 | `cfg_11c3` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=off | 339/0/894 | 1233 | 60.2% | 9.9% | 0.76 | -13.7% | 299 | 1.20 | 64.7% | 547.2 | 5/5 | 1.00 | 0.42 | 0.34 | 4 | 36.8% | 0.39 | 0.77 | 52.7% | 43.9% | 48.4% | 56.0%/38.2% | 5.0 (interpolated) | pass | 0.103 (unverified) | 0.82 |
| 125 | `cfg_823f` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 63/0/204 | 267 | 40.2% | 7.0% | 0.84 | -7.0% | 249 | 1.58 | 27.7% | 120.7 | 5/5 | 1.00 | 0.51 | 0.33 | 4 | 18.4% | 0.51 | 0.71 | 38.4% | 36.4% | 37.2% | 35.0%/24.6% | 13.5 (interpolated) | pass | 0.137 (unverified) | 0.81 |
| 126 | `cfg_2920` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=off | 375/0/680 | 1055 | 51.8% | 8.7% | 0.83 | -12.2% | 173 | 1.21 | 41.3% | 468.4 | 4/4 | 1.00 | 0.45 | 0.38 | 4 | 31.3% | 0.43 | 0.61 | 44.7% | 36.6% | 32.4% | 48.1%/35.5% | 5.2 (interpolated) | pass | 0.150 (unverified) | 0.56 |
| 127 | `cfg_6c38` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=34, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 344/0/548 | 892 | 62.0% | 10.1% | 0.78 | -15.9% | 363 | 1.19 | 64.3% | 399.9 | 6/6 | 0.83 | 0.62 | 0.17 | 4 | 28.7% | 0.46 | 0.77 | 57.4% | 48.4% | 48.0% | 58.4%/39.9% | 6.5 (interpolated) | pass | 0.112 (unverified) | 0.64 |
| 128 | `cfg_132e` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 74/416/871 | 1361 | 33.2% | 5.9% | 0.82 | -10.3% | 397 | 1.15 | 33.3% | 601.3 | 5/5 | 0.80 | 0.46 | 0.37 | 3 | 16.0% | 0.52 | 0.50 | 25.2% | 15.1% | 10.6% | 31.8%/22.2% | 3.3 (interpolated) | pass | 0.125 (unverified) | 0.14 |
| 129 | `cfg_e11e` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=off | 409/396/706 | 1511 | 29.3% | 5.3% | 0.81 | -6.5% | 313 | 1.15 | 32.0% | 669.0 | 5/5 | 1.00 | 0.51 | 0.30 | 4 | 12.2% | 0.58 | 0.50 | 19.4% | 11.1% | 4.3% | 25.6%/16.8% | 2.7 (interpolated) | pass | 0.121 (unverified) | 0.68 |
| 130 | `cfg_2a5e` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 171/0/243 | 414 | 71.1% | 11.3% | 0.76 | -17.4% | 447 | 1.43 | 72.7% | 189.4 | 7/7 | 0.86 | 0.70 | 0.06 | 4 | 20.5% | 0.66 | 1.00 | 69.6% | 66.3% | 10.2% | 68.5%/44.5% | 15.2 (interpolated) | pass | 0.106 (unverified) | 0.59 |
| 131 | `cfg_2ebc` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=off | 380/0/706 | 1086 | 41.8% | 7.2% | 0.77 | -12.1% | 256 | 1.18 | 37.8% | 487.3 | 6/6 | 1.00 | 0.36 | 0.41 | 4 | 21.7% | 0.52 | 0.72 | 32.8% | 26.4% | 24.4% | 38.7%/24.2% | 4.3 (interpolated) | pass | 0.109 (unverified) | 0.68 |
| 132 | `cfg_b04b` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=off | 253/0/470 | 723 | 70.1% | 11.2% | 0.77 | -18.7% | 455 | 1.26 | 69.7% | 321.6 | 6/6 | 1.00 | 0.49 | 0.28 | 3 | 15.0% | 0.72 | 0.72 | 65.2% | 60.0% | 41.7% | 62.0%/43.6% | 8.2 (interpolated) | pass | 0.106 (unverified) | 0.45 |
| 133 | `cfg_3b52` | timeframe=15min, ma_type=SMA, fast_length=21, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 107/0/178 | 285 | 36.6% | 6.4% | 0.77 | -8.7% | 196 | 1.38 | 31.3% | 126.8 | 6/6 | 1.00 | 0.65 | 0.12 | 4 | 13.8% | 0.58 | 0.92 | 34.5% | 32.5% | 24.2% | 33.8%/22.8% | 11.5 (interpolated) | pass | 0.108 (unverified) | 0.17 |
| 134 | `cfg_8c66` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=off | 30/227/442 | 699 | 21.5% | 4.0% | 0.79 | -6.3% | 412 | 1.22 | 17.8% | 311.1 | 5/5 | 1.00 | 0.41 | 0.39 | 3 | 10.6% | 0.51 | 0.61 | 16.8% | 13.2% | 7.0% | 19.7%/12.3% | 3.8 (interpolated) | pass | 0.104 (unverified) | 0.15 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 5.6% / 0.70 / 91 | 5.3% / 0.70 / 99 | 35.0% / 1.97 / 93 | 10.7% / 1.41 / 110 | -0.0% / 0.05 / 109 |
| 2 | -1.7% / -0.16 / 124 | 11.3% / 1.34 / 104 | 22.2% / 1.22 / 121 | 14.8% / 2.00 / 106 | 9.1% / 0.82 / 113 |
| 3 | 4.0% / 0.54 / 81 | 3.8% / 0.55 / 90 | 32.0% / 1.86 / 83 | 15.8% / 2.15 / 90 | 1.8% / 0.23 / 94 |
| 4 | 12.0% / 1.56 / 59 | 4.2% / 0.69 / 62 | 27.1% / 1.82 / 65 | 7.3% / 1.28 / 64 | 3.3% / 0.42 / 63 |
| 5 | 2.5% / 0.41 / 58 | 6.9% / 1.03 / 68 | 42.3% / 2.53 / 63 | 10.4% / 1.56 / 73 | -0.8% / -0.05 / 63 |
| 6 | 7.3% / 1.03 / 74 | 0.3% / 0.07 / 86 | 31.5% / 1.99 / 86 | 6.8% / 1.14 / 82 | 1.2% / 0.18 / 72 |
| 7 | 1.0% / 0.16 / 81 | 7.9% / 1.02 / 90 | 31.0% / 1.72 / 83 | 11.4% / 1.56 / 90 | 6.3% / 0.56 / 94 |
| 8 | 0.7% / 0.14 / 51 | 4.1% / 0.72 / 59 | 38.0% / 2.31 / 60 | 7.4% / 1.19 / 61 | 1.7% / 0.25 / 59 |
| 9 | 15.2% / 1.68 / 188 | 3.0% / 0.45 / 204 | 15.2% / 0.95 / 178 | 15.8% / 2.12 / 202 | -0.4% / 0.01 / 197 |
| 10 | 10.5% / 1.16 / 129 | 5.2% / 0.64 / 153 | 33.2% / 1.49 / 147 | 6.1% / 0.80 / 145 | 9.1% / 0.76 / 131 |
| 11 | 1.6% / 0.24 / 85 | 3.9% / 0.55 / 100 | 27.5% / 1.68 / 99 | 11.7% / 1.67 / 91 | 5.4% / 0.53 / 82 |
| 12 | 31.3% / 1.95 / 258 | -8.2% / -0.70 / 306 | 54.3% / 1.64 / 294 | -3.8% / -0.28 / 291 | 27.1% / 1.55 / 261 |
| 13 | 14.1% / 1.62 / 143 | 3.2% / 0.42 / 143 | 18.9% / 1.08 / 152 | 10.0% / 1.34 / 141 | 6.8% / 0.60 / 134 |
| 14 | 13.3% / 1.68 / 138 | 6.8% / 0.96 / 157 | 27.9% / 1.68 / 146 | 4.5% / 0.71 / 165 | -0.3% / 0.02 / 149 |
| 15 | 2.7% / 0.40 / 85 | 1.6% / 0.26 / 100 | 26.7% / 1.63 / 99 | 11.4% / 1.68 / 91 | 6.0% / 0.60 / 82 |
| 16 | -2.0% / -0.20 / 152 | 7.6% / 0.92 / 128 | 22.4% / 1.29 / 150 | 16.0% / 2.03 / 130 | 8.4% / 0.78 / 144 |
| 17 | -1.1% / -0.10 / 69 | 7.6% / 1.04 / 75 | 30.1% / 1.77 / 72 | 9.1% / 1.33 / 73 | 1.4% / 0.18 / 75 |
| 18 | 15.0% / 1.70 / 104 | -2.5% / -0.30 / 129 | 34.2% / 1.69 / 121 | 7.9% / 1.18 / 119 | 2.2% / 0.27 / 104 |
| 19 | 3.6% / 0.54 / 111 | 4.6% / 0.75 / 121 | 31.9% / 1.81 / 120 | 12.0% / 1.62 / 132 | 2.0% / 0.24 / 135 |
| 20 | 30.4% / 1.89 / 208 | -7.6% / -0.64 / 259 | 56.5% / 1.70 / 241 | -4.0% / -0.29 / 239 | 23.8% / 1.38 / 207 |
| 21 | 13.2% / 1.60 / 75 | 1.8% / 0.29 / 83 | 27.7% / 1.46 / 84 | 5.6% / 0.87 / 90 | 2.5% / 0.30 / 81 |
| 22 | 1.1% / 0.18 / 91 | 7.2% / 0.94 / 104 | 31.7% / 1.71 / 102 | 12.8% / 1.75 / 105 | 7.1% / 0.63 / 111 |
| 23 | 4.1% / 0.57 / 96 | 1.9% / 0.30 / 109 | 35.5% / 2.03 / 96 | 5.4% / 0.83 / 129 | 4.3% / 0.42 / 135 |
| 24 | 11.9% / 1.32 / 189 | 2.6% / 0.35 / 176 | 24.3% / 1.17 / 189 | 10.6% / 1.35 / 178 | 6.6% / 0.57 / 180 |
| 25 | -3.8% / -0.41 / 136 | 7.7% / 0.97 / 102 | 20.2% / 1.14 / 124 | 11.8% / 1.63 / 108 | 9.3% / 0.86 / 118 |
| 26 | 8.9% / 1.10 / 112 | 3.8% / 0.53 / 130 | 38.5% / 2.13 / 112 | 4.2% / 0.63 / 151 | 2.2% / 0.25 / 162 |
| 27 | 6.1% / 0.87 / 123 | -1.1% / -0.13 / 117 | 24.1% / 1.60 / 129 | 13.9% / 2.02 / 122 | -2.0% / -0.17 / 107 |
| 28 | 4.1% / 0.52 / 78 | 4.3% / 0.54 / 67 | 35.1% / 1.81 / 73 | 6.4% / 0.84 / 79 | 4.1% / 0.40 / 84 |
| 29 | -1.0% / -0.11 / 40 | 7.4% / 1.06 / 45 | 30.5% / 1.76 / 41 | 7.0% / 1.11 / 53 | 2.2% / 0.27 / 49 |
| 30 | -4.0% / -0.44 / 162 | 10.1% / 1.19 / 126 | 29.8% / 1.53 / 134 | 11.2% / 1.53 / 124 | 7.2% / 0.69 / 144 |
| 31 | 13.6% / 1.52 / 129 | -1.2% / -0.12 / 153 | 31.0% / 1.53 / 147 | 7.4% / 1.01 / 145 | 3.4% / 0.37 / 131 |
| 32 | 3.6% / 0.48 / 30 | 8.9% / 1.16 / 45 | 29.3% / 1.68 / 35 | 7.4% / 0.99 / 51 | 2.8% / 0.30 / 48 |
| 33 | 4.9% / 0.55 / 434 | 6.4% / 1.14 / 341 | 9.1% / 0.86 / 361 | 9.2% / 1.59 / 350 | 15.6% / 1.70 / 401 |
| 34 | 12.4% / 1.38 / 189 | 2.5% / 0.37 / 176 | 26.0% / 1.27 / 189 | 6.7% / 0.93 / 178 | 1.3% / 0.18 / 180 |
| 35 | 3.6% / 0.48 / 36 | 14.6% / 2.03 / 52 | 23.5% / 1.38 / 47 | 5.5% / 0.77 / 61 | 8.5% / 0.79 / 47 |
| 36 | 4.9% / 0.75 / 50 | 2.6% / 0.38 / 51 | 22.3% / 1.37 / 52 | 12.3% / 1.89 / 53 | -5.3% / -0.60 / 58 |
| 37 | 0.5% / 0.10 / 101 | 11.8% / 1.38 / 87 | 30.8% / 1.61 / 93 | 9.4% / 1.27 / 104 | -1.0% / -0.02 / 107 |
| 38 | 9.4% / 1.17 / 155 | -2.4% / -0.32 / 140 | 19.2% / 1.09 / 157 | 12.7% / 1.84 / 150 | 0.9% / 0.14 / 135 |
| 39 | 4.3% / 0.63 / 91 | 6.1% / 0.96 / 99 | 39.8% / 2.30 / 93 | 12.8% / 1.86 / 110 | -5.5% / -0.51 / 109 |
| 40 | 3.2% / 0.41 / 29 | 9.9% / 1.37 / 54 | 30.3% / 1.69 / 43 | 6.6% / 0.91 / 61 | 1.1% / 0.16 / 53 |
| 41 | 6.6% / 0.77 / 167 | -0.3% / -0.00 / 152 | 27.5% / 1.53 / 169 | 9.8% / 1.29 / 162 | 5.0% / 0.52 / 147 |
| 42 | 5.0% / 0.60 / 349 | 7.9% / 1.46 / 283 | 0.5% / 0.10 / 319 | 9.7% / 1.73 / 315 | 13.8% / 1.60 / 325 |
| 43 | 3.2% / 0.44 / 76 | 5.6% / 0.75 / 88 | 25.1% / 1.57 / 76 | 10.0% / 1.35 / 91 | -0.6% / -0.00 / 84 |
| 44 | 4.0% / 0.59 / 88 | 3.1% / 0.60 / 95 | 21.8% / 1.34 / 94 | 7.8% / 1.38 / 102 | 8.7% / 0.94 / 93 |
| 45 | -3.7% / -0.54 / 37 | 9.3% / 1.29 / 51 | 21.3% / 1.37 / 40 | 10.6% / 1.45 / 58 | 4.9% / 0.49 / 57 |
| 46 | -1.0% / -0.09 / 50 | 9.2% / 1.24 / 61 | 22.2% / 1.37 / 46 | 8.5% / 1.15 / 66 | 7.8% / 0.71 / 61 |
| 47 | 19.1% / 2.10 / 87 | -2.1% / -0.28 / 108 | 35.5% / 1.65 / 98 | 2.5% / 0.41 / 101 | -2.5% / -0.23 / 88 |
| 48 | 4.9% / 0.71 / 111 | -1.3% / -0.19 / 132 | 29.8% / 1.81 / 123 | 11.5% / 1.66 / 131 | 5.9% / 0.62 / 119 |
| 49 | 8.3% / 0.72 / 192 | -3.8% / -0.38 / 219 | 72.2% / 2.19 / 191 | -2.1% / -0.16 / 258 | 14.5% / 0.97 / 271 |
| 50 | 19.1% / 1.53 / 176 | -0.7% / -0.05 / 191 | 35.9% / 1.40 / 187 | -3.1% / -0.36 / 205 | 28.8% / 2.02 / 186 |
| 51 | -5.4% / -0.82 / 34 | 24.1% / 3.21 / 25 | 8.0% / 0.70 / 33 | 8.8% / 1.31 / 37 | 10.5% / 0.99 / 27 |
| 52 | 2.8% / 0.44 / 46 | 1.5% / 0.27 / 57 | 25.4% / 1.73 / 49 | 8.0% / 1.33 / 58 | 5.3% / 0.63 / 56 |
| 53 | 9.6% / 1.21 / 115 | -3.5% / -0.45 / 112 | 29.2% / 1.83 / 124 | 9.8% / 1.55 / 117 | 0.7% / 0.12 / 116 |
| 54 | 39.9% / 2.45 / 208 | -11.2% / -1.14 / 259 | 47.4% / 1.54 / 241 | -2.2% / -0.17 / 239 | 15.6% / 1.07 / 208 |
| 55 | 3.3% / 0.47 / 62 | 2.7% / 0.39 / 55 | 20.7% / 1.25 / 69 | 10.6% / 1.56 / 71 | 5.9% / 0.61 / 67 |
| 56 | -0.4% / -0.03 / 24 | 12.8% / 1.70 / 33 | 14.9% / 1.03 / 30 | 11.1% / 1.56 / 37 | 2.5% / 0.30 / 38 |
| 57 | 2.6% / 0.41 / 75 | -0.3% / -0.01 / 80 | 28.3% / 1.88 / 79 | 10.7% / 1.62 / 86 | 0.7% / 0.12 / 73 |
| 58 | 1.6% / 0.28 / 91 | 0.8% / 0.17 / 104 | 20.9% / 1.48 / 102 | 14.0% / 2.17 / 105 | 3.1% / 0.37 / 111 |
| 59 | 37.2% / 2.30 / 258 | -11.6% / -1.15 / 306 | 51.1% / 1.58 / 294 | -2.7% / -0.20 / 291 | 16.9% / 1.14 / 261 |
| 60 | 9.6% / 1.20 / 104 | -2.4% / -0.29 / 101 | 26.7% / 1.69 / 111 | 10.1% / 1.57 / 101 | -0.8% / -0.02 / 108 |
| 61 | -2.2% / -0.29 / 26 | 20.9% / 2.79 / 20 | 8.6% / 0.73 / 26 | 7.0% / 1.04 / 34 | -0.0% / 0.05 / 24 |
| 62 | 1.3% / 0.21 / 34 | 12.2% / 1.61 / 39 | 15.4% / 1.06 / 32 | 9.9% / 1.37 / 39 | 3.4% / 0.37 / 38 |
| 63 | 1.6% / 0.28 / 81 | 2.2% / 0.41 / 90 | 24.5% / 1.72 / 83 | 15.9% / 2.37 / 90 | -3.0% / -0.31 / 94 |
| 64 | -5.1% / -0.75 / 38 | 21.3% / 2.77 / 30 | 18.8% / 1.09 / 40 | 7.5% / 1.07 / 47 | 5.2% / 0.55 / 31 |
| 65 | 7.8% / 0.66 / 169 | -0.1% / 0.03 / 186 | 59.9% / 1.94 / 170 | 2.4% / 0.29 / 226 | 18.7% / 1.25 / 228 |
| 66 | 20.5% / 1.61 / 171 | -7.8% / -0.86 / 201 | 41.7% / 1.72 / 200 | -0.7% / -0.03 / 184 | 11.4% / 0.91 / 166 |
| 67 | 13.6% / 0.93 / 222 | -6.3% / -0.52 / 243 | 49.4% / 1.54 / 239 | -0.4% / 0.02 / 265 | 17.9% / 1.13 / 269 |
| 68 | -5.6% / -0.84 / 46 | 11.6% / 1.62 / 57 | 23.0% / 1.42 / 48 | 10.0% / 1.38 / 68 | 5.8% / 0.58 / 63 |
| 69 | 17.2% / 1.15 / 334 | -11.5% / -1.05 / 304 | 55.2% / 1.56 / 338 | -4.7% / -0.37 / 324 | 24.4% / 1.52 / 294 |
| 70 | 16.0% / 1.10 / 185 | -3.9% / -0.36 / 206 | 44.9% / 1.41 / 208 | 3.0% / 0.33 / 222 | 21.4% / 1.37 / 227 |
| 71 | 11.5% / 1.39 / 100 | -4.9% / -0.65 / 126 | 25.5% / 1.54 / 114 | 11.3% / 1.60 / 116 | 0.2% / 0.07 / 110 |
| 72 | -0.6% / -0.00 / 163 | -2.4% / -0.27 / 178 | 44.1% / 1.59 / 169 | 6.6% / 0.77 / 190 | 13.0% / 1.02 / 192 |
| 73 | 1.5% / 0.17 / 324 | 1.8% / 0.23 / 253 | 39.8% / 1.32 / 267 | 6.4% / 0.63 / 248 | 20.8% / 1.33 / 288 |
| 74 | 18.3% / 1.22 / 334 | -13.4% / -1.20 / 304 | 60.3% / 1.65 / 338 | -7.0% / -0.59 / 324 | 23.0% / 1.43 / 294 |
| 75 | 12.7% / 0.88 / 163 | -3.5% / -0.29 / 178 | 54.3% / 1.62 / 169 | -0.9% / -0.02 / 190 | 14.0% / 0.92 / 191 |
| 76 | 9.5% / 1.34 / 62 | 5.1% / 0.78 / 55 | 12.6% / 0.97 / 69 | 11.3% / 2.03 / 71 | -2.9% / -0.31 / 67 |
| 77 | 3.7% / 0.31 / 258 | 1.7% / 0.21 / 207 | 34.3% / 1.16 / 243 | 5.3% / 0.53 / 219 | 20.9% / 1.35 / 231 |
| 78 | 5.4% / 0.77 / 89 | -1.7% / -0.22 / 99 | 20.9% / 1.40 / 101 | 10.6% / 1.62 / 97 | 0.2% / 0.07 / 86 |
| 79 | -1.1% / -0.12 / 64 | 0.5% / 0.11 / 74 | 36.4% / 2.10 / 76 | 6.0% / 0.89 / 75 | 3.4% / 0.39 / 72 |
| 80 | 35.2% / 2.19 / 296 | -12.2% / -1.11 / 286 | 28.9% / 1.05 / 306 | 0.2% / 0.07 / 290 | 18.5% / 1.16 / 277 |
| 81 | -4.3% / -0.55 / 45 | 16.4% / 2.30 / 35 | 16.2% / 0.96 / 44 | 6.8% / 0.94 / 52 | 6.4% / 0.64 / 36 |
| 82 | 31.2% / 2.00 / 255 | -11.2% / -1.01 / 236 | 39.8% / 1.34 / 265 | -1.4% / -0.07 / 254 | 20.4% / 1.25 / 224 |
| 83 | 15.1% / 1.05 / 182 | -5.5% / -0.52 / 199 | 50.1% / 1.63 / 185 | -0.7% / -0.01 / 221 | 8.6% / 0.62 / 217 |
| 84 | 18.9% / 1.48 / 121 | -3.4% / -0.35 / 136 | 38.2% / 1.66 / 131 | -3.3% / -0.30 / 147 | 13.0% / 1.01 / 129 |
| 85 | -1.2% / -0.16 / 19 | 16.5% / 2.28 / 24 | 20.4% / 1.32 / 29 | 2.3% / 0.38 / 34 | 1.2% / 0.17 / 28 |
| 86 | 9.3% / 1.26 / 71 | 5.2% / 0.78 / 62 | 20.2% / 1.27 / 74 | 9.4% / 1.53 / 75 | -0.3% / 0.01 / 74 |
| 87 | 4.4% / 0.43 / 182 | -4.7% / -0.61 / 199 | 63.2% / 2.07 / 185 | 3.8% / 0.45 / 221 | 11.9% / 0.89 / 218 |
| 88 | 0.3% / 0.08 / 59 | 7.6% / 1.09 / 54 | 38.3% / 2.15 / 58 | 10.9% / 1.47 / 65 | -2.2% / -0.18 / 68 |
| 89 | 3.1% / 0.42 / 71 | 0.4% / 0.10 / 62 | 23.4% / 1.29 / 74 | 10.8% / 1.48 / 75 | 5.4% / 0.56 / 74 |
| 90 | 13.3% / 1.51 / 229 | 5.0% / 0.68 / 258 | 13.9% / 0.82 / 258 | 7.3% / 0.95 / 259 | 2.3% / 0.25 / 242 |
| 91 | 5.5% / 0.67 / 39 | 9.2% / 1.17 / 39 | 35.0% / 1.87 / 39 | 7.0% / 0.92 / 41 | -4.9% / -0.38 / 45 |
| 92 | 1.5% / 0.23 / 34 | 5.2% / 0.72 / 37 | 27.0% / 1.54 / 36 | 8.8% / 1.28 / 45 | 1.4% / 0.18 / 38 |
| 93 | 1.5% / 0.24 / 60 | 0.1% / 0.05 / 67 | 22.9% / 1.52 / 64 | 8.5% / 1.26 / 73 | 4.1% / 0.46 / 73 |
| 94 | -4.2% / -0.39 / 517 | 3.4% / 0.57 / 419 | 6.8% / 0.64 / 453 | 12.1% / 1.96 / 427 | 19.4% / 1.97 / 501 |
| 95 | 0.2% / 0.07 / 44 | 8.6% / 1.23 / 44 | 32.8% / 1.90 / 49 | 13.5% / 1.95 / 55 | -3.9% / -0.40 / 59 |
| 96 | 3.5% / 0.48 / 84 | 2.4% / 0.37 / 83 | 40.0% / 2.19 / 78 | 6.2% / 0.92 / 89 | -3.0% / -0.26 / 81 |
| 97 | 8.1% / 0.57 / 214 | -0.8% / -0.03 / 159 | 40.0% / 1.30 / 197 | 1.9% / 0.23 / 198 | 23.2% / 1.42 / 202 |
| 98 | 9.7% / 1.56 / 300 | 3.3% / 0.61 / 329 | 6.6% / 0.88 / 288 | -2.0% / -0.43 / 381 | 12.7% / 1.44 / 417 |
| 99 | 0.4% / 0.09 / 81 | -2.8% / -0.39 / 92 | 25.7% / 1.73 / 83 | 17.5% / 2.83 / 89 | -1.8% / -0.16 / 90 |
| 100 | -0.7% / -0.07 / 20 | 15.3% / 2.07 / 22 | 21.9% / 1.38 / 24 | 1.7% / 0.29 / 27 | -0.6% / -0.01 / 26 |
| 101 | 4.1% / 0.55 / 88 | 0.7% / 0.13 / 95 | 30.2% / 1.46 / 94 | 5.1% / 0.76 / 102 | 5.0% / 0.52 / 93 |
| 102 | -1.2% / -0.15 / 39 | 9.4% / 1.35 / 39 | 27.5% / 1.91 / 39 | 3.9% / 0.76 / 41 | -1.7% / -0.13 / 45 |
| 103 | 21.4% / 1.31 / 156 | -6.7% / -0.58 / 135 | 49.2% / 1.60 / 145 | -4.4% / -0.33 / 158 | 12.1% / 0.78 / 168 |
| 104 | 37.0% / 2.34 / 150 | -4.8% / -0.46 / 167 | 20.7% / 0.88 / 167 | -7.1% / -0.73 / 181 | 14.8% / 1.07 / 162 |
| 105 | 11.3% / 1.45 / 142 | 4.0% / 0.62 / 165 | 10.9% / 0.72 / 158 | 15.5% / 2.10 / 165 | -0.4% / 0.01 / 167 |
| 106 | 13.5% / 1.61 / 189 | 2.8% / 0.41 / 221 | 17.0% / 1.03 / 212 | 6.2% / 0.90 / 225 | 1.1% / 0.15 / 198 |
| 107 | 23.5% / 1.79 / 149 | -6.6% / -0.73 / 173 | 32.2% / 1.45 / 171 | -4.4% / -0.45 / 168 | 15.7% / 1.19 / 145 |
| 108 | 31.4% / 2.25 / 121 | -4.7% / -0.55 / 128 | 17.5% / 0.92 / 131 | -3.8% / -0.42 / 133 | 15.3% / 1.19 / 129 |
| 109 | -0.1% / 0.02 / 52 | 10.9% / 1.60 / 52 | 16.5% / 1.42 / 47 | 1.7% / 0.35 / 59 | 2.9% / 0.34 / 52 |
| 110 | 4.5% / 0.49 / 142 | 3.0% / 0.37 / 125 | 52.2% / 1.68 / 147 | 0.6% / 0.11 / 150 | 6.3% / 0.57 / 149 |
| 111 | 9.0% / 1.15 / 263 | -2.5% / -0.54 / 275 | 5.0% / 0.60 / 257 | -1.0% / -0.20 / 305 | 18.5% / 2.11 / 311 |
| 112 | 21.6% / 1.52 / 154 | 1.5% / 0.20 / 175 | 50.4% / 1.79 / 157 | -5.8% / -0.52 / 194 | 4.9% / 0.41 / 175 |
| 113 | 1.6% / 0.19 / 172 | -4.7% / -0.56 / 142 | 37.9% / 1.31 / 170 | 10.2% / 1.14 / 168 | 17.9% / 1.32 / 162 |
| 114 | 19.6% / 1.36 / 134 | -2.2% / -0.18 / 121 | 35.5% / 1.32 / 125 | -1.8% / -0.15 / 138 | 8.8% / 0.67 / 153 |
| 115 | 7.0% / 0.94 / 49 | 7.3% / 1.02 / 45 | 26.3% / 1.61 / 45 | 2.7% / 0.46 / 53 | -4.2% / -0.39 / 57 |
| 116 | 5.2% / 0.94 / 168 | -4.5% / -1.60 / 181 | 8.2% / 0.94 / 183 | 0.6% / 0.19 / 197 | 14.3% / 1.95 / 176 |
| 117 | 9.5% / 0.76 / 61 | 4.3% / 0.51 / 106 | 43.0% / 1.55 / 84 | -3.9% / -0.31 / 124 | 7.7% / 0.58 / 105 |
| 118 | 5.8% / 0.92 / 85 | 4.0% / 0.69 / 107 | 21.9% / 1.61 / 106 | 3.3% / 0.69 / 107 | -0.5% / -0.01 / 99 |
| 119 | 8.0% / 1.00 / 162 | 3.7% / 0.55 / 173 | 17.0% / 1.07 / 167 | 7.6% / 1.20 / 182 | 3.3% / 0.36 / 158 |
| 120 | 1.8% / 0.26 / 21 | 9.3% / 1.44 / 38 | 20.4% / 1.53 / 36 | 4.4% / 0.70 / 45 | -0.1% / 0.04 / 36 |
| 121 | 20.0% / 1.54 / 108 | -4.8% / -0.61 / 118 | 42.9% / 1.84 / 121 | -5.2% / -0.52 / 126 | 18.0% / 1.36 / 122 |
| 122 | 2.7% / 0.51 / 176 | 3.6% / 1.08 / 180 | 2.4% / 0.31 / 170 | -0.2% / -0.03 / 168 | 14.3% / 2.04 / 166 |
| 123 | 9.3% / 1.05 / 336 | 1.5% / 0.30 / 341 | 3.4% / 0.31 / 331 | 3.9% / 0.71 / 329 | 18.6% / 1.96 / 324 |
| 124 | 22.3% / 1.68 / 222 | -7.0% / -0.75 / 264 | 16.5% / 0.85 / 246 | 3.2% / 0.39 / 262 | 17.2% / 1.24 / 239 |
| 125 | 8.5% / 1.24 / 49 | 3.2% / 0.55 / 46 | 18.4% / 1.31 / 58 | 11.6% / 2.10 / 56 | -5.2% / -0.65 / 58 |
| 126 | 11.6% / 1.43 / 203 | 14.0% / 1.90 / 215 | 10.9% / 0.69 / 208 | 15.7% / 2.09 / 211 | -7.0% / -0.62 / 218 |
| 127 | 20.2% / 1.52 / 167 | -8.0% / -0.84 / 177 | 25.9% / 1.25 / 177 | 7.4% / 0.85 / 187 | 8.3% / 0.65 / 184 |
| 128 | 15.9% / 1.92 / 262 | -3.5% / -0.71 / 261 | 10.0% / 0.99 / 281 | -5.7% / -1.33 / 282 | 14.7% / 1.82 / 275 |
| 129 | 4.0% / 0.70 / 264 | 0.6% / 0.14 / 288 | 7.6% / 0.97 / 257 | -0.3% / -0.05 / 337 | 15.3% / 1.71 / 365 |
| 130 | 3.6% / 0.36 / 55 | 7.4% / 0.84 / 85 | 41.9% / 1.48 / 79 | -5.1% / -0.42 / 108 | 14.2% / 0.97 / 87 |
| 131 | 4.9% / 0.65 / 216 | 9.2% / 1.31 / 216 | 13.9% / 0.97 / 216 | 16.5% / 2.38 / 221 | -6.8% / -0.65 / 217 |
| 132 | 17.2% / 1.28 / 128 | -10.7% / -1.21 / 149 | 47.9% / 1.69 / 151 | -7.7% / -0.77 / 151 | 19.0% / 1.31 / 144 |
| 133 | 1.7% / 0.28 / 49 | 5.1% / 0.94 / 62 | 20.0% / 1.34 / 60 | 7.7% / 1.28 / 59 | -1.0% / -0.10 / 55 |
| 134 | 6.7% / 1.39 / 137 | -2.0% / -0.69 / 133 | 9.1% / 1.18 / 146 | -3.1% / -1.24 / 145 | 9.9% / 1.65 / 138 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_ddea` | 19 | 0.85 | 0.83/0.90 | 0.77/0.86 |
| 1 | `cfg_0162` | 2 | 0.83 | 0.81/0.81 | 0.67/0.67 |
| 2 | `cfg_0260` | 1 | n/a | n/a/n/a | n/a/n/a |
| 3 | `cfg_0297` | 6 | 0.87 | 0.85/0.91 | 0.68/0.80 |
| 4 | `cfg_717b` | 24 | 0.84 | 0.75/0.86 | 0.68/0.85 |
| 5 | `cfg_551b` | 8 | 0.88 | 0.90/0.91 | 0.80/0.83 |
| 6 | `cfg_960f` | 9 | 0.90 | 0.92/0.94 | 0.83/0.85 |
| 7 | `cfg_8d76` | 11 | 0.83 | 0.90/0.94 | 0.83/0.88 |
| 8 | `cfg_fe21` | 12 | 0.82 | 0.83/0.94 | 0.71/0.90 |
| 9 | `cfg_07d9` | 7 | 0.86 | 0.78/0.85 | 0.63/0.75 |
| 10 | `cfg_bb12` | 4 | 0.87 | 0.94/0.96 | 0.84/0.90 |
| 11 | `cfg_ca43` | 22 | 0.83 | 0.88/0.93 | 0.75/0.81 |
| 12 | `cfg_097f` | 1 | n/a | n/a/n/a | n/a/n/a |
| 13 | `cfg_2303` | 8 | 0.89 | 0.81/0.94 | 0.89/0.94 |
| 14 | `cfg_0a1b` | 5 | 0.84 | 0.88/0.88 | 0.77/0.79 |
| 15 | `cfg_5509` | 22 | 0.86 | 0.88/0.97 | 0.78/0.93 |
| 16 | `cfg_71a1` | 34 | 0.81 | 0.84/0.87 | 0.67/0.71 |
| 17 | `cfg_0cdf` | 3 | 0.90 | 0.82/0.89 | 0.74/0.84 |
| 18 | `cfg_6b22` | 2 | 0.91 | 0.89/0.89 | 0.90/0.90 |
| 19 | `cfg_de77` | 11 | 0.85 | 0.90/0.94 | 0.79/0.90 |
| 20 | `cfg_647c` | 5 | 0.89 | 0.90/0.90 | 0.83/0.85 |
| 21 | `cfg_5eca` | 26 | 0.85 | 0.78/0.90 | 0.74/0.85 |
| 22 | `cfg_11c3` | 1 | n/a | n/a/n/a | n/a/n/a |
| 23 | `cfg_132e` | 1 | n/a | n/a/n/a | n/a/n/a |
| 24 | `cfg_ff4b` | 12 | 0.82 | 0.76/0.82 | 0.58/0.79 |
| 25 | `cfg_fff7` | 6 | 0.80 | 0.82/0.88 | 0.72/0.80 |
| 26 | `cfg_a358` | 13 | 0.87 | 0.88/0.92 | 0.80/0.87 |
| 27 | `cfg_1d00` | 2 | 0.90 | 0.76/0.76 | 0.74/0.74 |
| 28 | `cfg_1e17` | 4 | 0.85 | 0.81/0.88 | 0.63/0.70 |
| 29 | `cfg_34b8` | 4 | 0.86 | 0.84/0.94 | 0.68/0.86 |
| 30 | `cfg_20f3` | 4 | 0.85 | 0.91/0.96 | 0.88/0.97 |
| 31 | `cfg_aaee` | 15 | 0.87 | 0.87/0.93 | 0.71/0.79 |
| 32 | `cfg_2920` | 1 | n/a | n/a/n/a | n/a/n/a |
| 33 | `cfg_3ddd` | 2 | 0.96 | 0.95/0.95 | 0.90/0.90 |
| 34 | `cfg_2a91` | 1 | n/a | n/a/n/a | n/a/n/a |
| 35 | `cfg_2b9c` | 2 | 0.86 | 0.80/0.80 | 0.77/0.77 |
| 36 | `cfg_2c91` | 5 | 0.86 | 0.91/0.96 | 0.98/0.99 |
| 37 | `cfg_2ebc` | 1 | n/a | n/a/n/a | n/a/n/a |
| 38 | `cfg_2faa` | 1 | n/a | n/a/n/a | n/a/n/a |
| 39 | `cfg_fe17` | 3 | 0.84 | 0.80/0.88 | 0.77/0.84 |
| 40 | `cfg_3a1f` | 1 | n/a | n/a/n/a | n/a/n/a |
| 41 | `cfg_3b52` | 1 | n/a | n/a/n/a | n/a/n/a |
| 42 | `cfg_d7a0` | 4 | 0.84 | 0.83/0.84 | 0.68/0.70 |
| 43 | `cfg_3c7d` | 2 | 0.90 | 0.77/0.77 | 0.71/0.71 |
| 44 | `cfg_bae1` | 2 | 0.96 | 0.94/0.94 | 0.87/0.87 |
| 45 | `cfg_8f96` | 6 | 0.82 | 0.77/0.95 | 0.61/0.86 |
| 46 | `cfg_a974` | 5 | 0.84 | 0.81/0.92 | 0.71/0.87 |
| 47 | `cfg_467e` | 1 | n/a | n/a/n/a | n/a/n/a |
| 48 | `cfg_46cd` | 1 | n/a | n/a/n/a | n/a/n/a |
| 49 | `cfg_53e2` | 2 | 0.81 | 0.72/0.72 | 0.62/0.62 |
| 50 | `cfg_9fb8` | 4 | 0.93 | 0.95/0.96 | 0.98/0.98 |
| 51 | `cfg_4b7e` | 2 | 0.89 | 0.86/0.86 | 0.73/0.73 |
| 52 | `cfg_5412` | 1 | n/a | n/a/n/a | n/a/n/a |
| 53 | `cfg_5e88` | 2 | 0.91 | 0.81/0.81 | 0.77/0.77 |
| 54 | `cfg_84ba` | 2 | 0.96 | 0.98/0.98 | 0.91/0.91 |
| 55 | `cfg_8c3b` | 2 | 0.85 | 0.77/0.77 | 0.72/0.72 |
| 56 | `cfg_68d2` | 2 | 0.89 | 0.93/0.93 | 0.86/0.86 |
| 57 | `cfg_6af9` | 1 | n/a | n/a/n/a | n/a/n/a |
| 58 | `cfg_6b17` | 1 | n/a | n/a/n/a | n/a/n/a |
| 59 | `cfg_6c38` | 1 | n/a | n/a/n/a | n/a/n/a |
| 60 | `cfg_7191` | 4 | 0.82 | 0.76/0.78 | 0.57/0.65 |
| 61 | `cfg_7b5a` | 3 | 0.87 | 0.78/0.83 | 0.74/0.75 |
| 62 | `cfg_faf5` | 2 | 0.82 | 0.75/0.75 | 0.72/0.72 |
| 63 | `cfg_823f` | 1 | n/a | n/a/n/a | n/a/n/a |
| 64 | `cfg_caaf` | 2 | 0.87 | 0.89/0.89 | 0.83/0.83 |
| 65 | `cfg_8c66` | 1 | n/a | n/a/n/a | n/a/n/a |
| 66 | `cfg_8d02` | 1 | n/a | n/a/n/a | n/a/n/a |
| 67 | `cfg_a782` | 6 | 0.83 | 0.78/0.96 | 0.58/0.90 |
| 68 | `cfg_9f6f` | 2 | 0.85 | 0.89/0.89 | 0.87/0.87 |
| 69 | `cfg_a3cb` | 2 | 0.84 | 0.88/0.88 | 0.74/0.74 |
| 70 | `cfg_a5ee` | 4 | 0.90 | 0.94/0.96 | 0.84/0.88 |
| 71 | `cfg_a744` | 1 | n/a | n/a/n/a | n/a/n/a |
| 72 | `cfg_b0b2` | 2 | 0.93 | 0.93/0.93 | 0.89/0.89 |
| 73 | `cfg_c4e7` | 3 | 0.84 | 0.80/0.86 | 0.68/0.76 |
| 74 | `cfg_b220` | 2 | 0.92 | 0.92/0.92 | 0.84/0.84 |
| 75 | `cfg_b5ae` | 1 | n/a | n/a/n/a | n/a/n/a |
| 76 | `cfg_d222` | 1 | n/a | n/a/n/a | n/a/n/a |
| 77 | `cfg_dedf` | 1 | n/a | n/a/n/a | n/a/n/a |
| 78 | `cfg_fd67` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 7.320e-04 over 5184 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 508.0, participation ratio 8.3, 95%-variance components 166 (rank bound T = 1259); raw grid 5184; raw + known prior 439260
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
