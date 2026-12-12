# Screening funnel -- va_nq_v1 (development stages only)

- Code: `623fe98e69ec` (dirty working tree: True, diff sha256 `91b4c7db1c1a`)
- Config: `configs/funnel/va_funnel_nq_v1.yaml` sha256 `58f5d2d9679482e6`; seed 2026121102
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'NQ': '2026-10-16', 'ES': '2026-10-16'}
- Frozen manifest sha256: `c3dcf672518bca2f` (48 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No config of this value-area engine has been scored on NQ futures. NQ 2023-2024 gated many other families (mean reversion, Bollinger fades and breakouts, the BB-inside-KC squeeze, noise band, Donchian, MA crossover, Fibonacci and more) and the researcher has read those results. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No metrics of this value-area engine have been computed on NQ 2025+. Other families were scored there, so the researcher has seen how that period treated intraday trading.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 5184 | 5184 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 5184 | 5184 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 5184 | 3102 | 2082 | 0 |  | 0 | 59.84 | 59.84 |  |
| 3 performance & risk | hard_gate | 3102 | 63 | 3039 | 0 |  | 0 | 1.22 | 2.03 |  |
| 4 parameter stability | hard_gate | 63 | 62 | 1 | 0 |  | 0 | 1.20 | 98.41 |  |
| 5 time stability | hard_gate | 62 | 62 | 0 | 0 |  | 54 | 1.20 | 100.00 |  |
| 6 deduplication | dedup | 62 | 48 |  |  | 14 |  | 0.93 | 77.42 | best 2 per cluster |
| 7 execution stress | hard_gate | 48 | 48 | 0 | 0 |  | 0 | 0.93 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 48 |  |  |  |  |  |  |  | diagnostic only: unverified: 48 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 2082 |
| s2:hard_reject:years_with_>=10_trades | 924 |
| s3:hard_reject:max_drawdown | 5 |
| s3:hard_reject:net_return | 1733 |
| s3:hard_reject:sharpe | 3039 |
| s4:hard_reject:local_median_sharpe | 1 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | target/invalidate/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_048b` | timeframe=1min, profile=tpo, va=0.7, accept=30m, window=270, open_loc=any, prior_close=any, target=poc, stop=ext, invalidate=off | 194/0/25/32 | 251 | 17.8% | 3.3% | 1.27 | -3.1% | 395 | 1.69 | 3.1% | 126.1 | 4/4 | 1.00 | 0.70 | 0.58 | 4 | 9.9% | 0.42 | 0.30 | 16.1% | 15.0% | 15.7% | 15.7%/12.5% | 9.8 (interpolated) | pass | 0.404 (unverified) | -0.22 |
| 2 | `cfg_c79a` | timeframe=1min, profile=tpo, va=0.6, accept=5m, window=270, open_loc=gap, prior_close=any, target=poc, stop=ext, invalidate=off | 124/0/12/12 | 148 | 8.8% | 1.7% | 1.15 | -2.3% | 364 | 1.85 | 1.4% | 73.3 | 4/4 | 1.00 | 0.88 | 0.26 | 5 | 3.0% | 0.66 | 0.32 | 8.3% | 7.8% | 7.9% | 7.8%/6.6% | 9.5 (interpolated) | pass | 0.302 (unverified) | -0.54 |
| 3 | `cfg_1cc0` | timeframe=1min, profile=tpo, va=0.7, accept=5m, window=120, open_loc=gap, prior_close=any, target=poc, stop=va0.5, invalidate=off | 89/0/2/33 | 124 | 6.2% | 1.2% | 0.96 | -1.9% | 338 | 1.66 | 0.6% | 61.5 | 4/4 | 1.00 | 0.56 | 0.40 | 4 | 3.5% | 0.43 | 0.49 | 5.7% | 5.3% | 5.3% | 5.6%/4.6% | 8.1 (interpolated) | pass | 0.162 (unverified) | -0.79 |
| 4 | `cfg_1bde` | timeframe=1min, profile=tpo, va=0.6, accept=1m, window=270, open_loc=gap, prior_close=any, target=poc, stop=ext, invalidate=off | 145/0/12/25 | 182 | 9.3% | 1.8% | 1.04 | -3.3% | 373 | 1.62 | 1.7% | 89.7 | 3/3 | 1.00 | 0.84 | 0.19 | 4 | 1.7% | 0.81 | 0.33 | 8.7% | 8.1% | 10.1% | 8.3%/7.1% | 8.2 (interpolated) | pass | 0.224 (unverified) | -0.75 |
| 5 | `cfg_7b29` | timeframe=1min, profile=tpo, va=0.7, accept=5m, window=120, open_loc=any, prior_close=any, target=eod, stop=va0.5, invalidate=on | 0/108/89/176 | 373 | 31.3% | 5.6% | 0.93 | -6.6% | 380 | 1.43 | 8.9% | 185.1 | 4/4 | 1.00 | 0.59 | 0.35 | 4 | 12.3% | 0.61 | 0.56 | 30.2% | 29.5% | 34.4% | 30.0%/21.4% | 11.9 (interpolated) | pass | 0.113 (unverified) | 0.18 |
| 6 | `cfg_2e9c` | timeframe=1min, profile=vol, va=0.7, accept=30m, window=120, open_loc=any, prior_close=any, target=eod, stop=ext, invalidate=on | 0/139/113/28 | 280 | 29.3% | 5.3% | 0.94 | -4.9% | 267 | 1.42 | 10.2% | 140.9 | 4/4 | 1.00 | 0.83 | 0.11 | 4 | 16.9% | 0.36 | 0.56 | 28.2% | 27.8% | 28.3% | 26.6%/20.6% | 14.0 (interpolated) | pass | 0.124 (unverified) | 0.75 |
| 7 | `cfg_0ed8` | timeframe=1min, profile=vol, va=0.7, accept=30m, window=120, open_loc=any, prior_close=any, target=eod, stop=va0.5, invalidate=on | 0/75/92/113 | 280 | 31.1% | 5.6% | 1.03 | -4.7% | 277 | 1.51 | 8.6% | 140.6 | 4/4 | 1.00 | 0.63 | 0.40 | 3 | 17.9% | 0.42 | 0.53 | 29.6% | 28.7% | 25.4% | 27.7%/23.1% | 14.8 (interpolated) | pass | 0.164 (unverified) | 0.60 |
| 8 | `cfg_fdf4` | timeframe=1min, profile=tpo, va=0.7, accept=1m, window=270, open_loc=gap, prior_close=any, target=poc, stop=ext, invalidate=off | 146/0/19/32 | 197 | 9.1% | 1.8% | 0.84 | -3.7% | 410 | 1.46 | 2.1% | 97.4 | 3/3 | 1.00 | 0.74 | 0.11 | 3 | 1.0% | 0.89 | 0.43 | 8.3% | 7.6% | 8.8% | 7.7%/5.9% | 7.5 (interpolated) | pass | 0.118 (unverified) | -0.64 |
| 9 | `cfg_b431` | timeframe=1min, profile=tpo, va=0.6, accept=5m, window=120, open_loc=gap, prior_close=any, target=poc, stop=ext, invalidate=off | 94/0/5/12 | 111 | 6.5% | 1.3% | 0.98 | -1.3% | 327 | 1.85 | 1.0% | 55.0 | 4/4 | 1.00 | 0.92 | 0.06 | 4 | 2.9% | 0.56 | 0.43 | 6.1% | 5.8% | 5.7% | 5.9%/4.8% | 9.8 (interpolated) | pass | 0.198 (unverified) | -0.49 |
| 10 | `cfg_36bd` | timeframe=1min, profile=tpo, va=0.7, accept=30m, window=270, open_loc=gap, prior_close=any, target=poc, stop=ext, invalidate=off | 93/0/12/6 | 111 | 8.9% | 1.7% | 1.11 | -2.8% | 400 | 2.09 | 1.3% | 55.1 | 4/4 | 0.75 | 0.76 | 0.35 | 5 | 3.8% | 0.57 | 0.41 | 8.5% | 8.3% | 9.0% | 8.0%/6.6% | 12.9 (interpolated) | pass | 0.283 (unverified) | -0.02 |
| 11 | `cfg_7b29` | timeframe=1min, profile=tpo, va=0.7, accept=5m, window=120, open_loc=any, prior_close=any, target=eod, stop=ext, invalidate=on | 0/196/99/78 | 373 | 33.0% | 5.9% | 0.94 | -7.1% | 382 | 1.40 | 10.2% | 186.4 | 4/4 | 1.00 | 0.65 | 0.28 | 5 | 17.4% | 0.47 | 0.55 | 30.9% | 29.6% | 34.9% | 30.1%/21.1% | 12.3 (interpolated) | pass | 0.117 (unverified) | -0.01 |
| 12 | `cfg_c639` | timeframe=1min, profile=vol, va=0.7, accept=30m, window=270, open_loc=any, prior_close=any, target=eod, stop=va0.5, invalidate=on | 0/103/112/130 | 345 | 32.2% | 5.7% | 1.01 | -5.8% | 302 | 1.43 | 9.7% | 172.2 | 4/4 | 1.00 | 0.69 | 0.32 | 3 | 18.0% | 0.41 | 0.51 | 31.0% | 29.5% | 23.6% | 28.7%/23.4% | 13.0 (interpolated) | pass | 0.154 (unverified) | 0.49 |
| 13 | `cfg_4705` | timeframe=1min, profile=tpo, va=0.6, accept=5m, window=270, open_loc=any, prior_close=any, target=poc, stop=ext, invalidate=off | 284/0/27/62 | 373 | 13.3% | 2.5% | 0.94 | -5.4% | 414 | 1.38 | 3.6% | 185.2 | 4/4 | 1.00 | 0.77 | 0.17 | 3 | 5.3% | 0.60 | 0.32 | 12.0% | 10.4% | 13.7% | 11.8%/10.1% | 5.9 (interpolated) | pass | 0.181 (unverified) | -0.58 |
| 14 | `cfg_f2ff` | timeframe=1min, profile=vol, va=0.7, accept=30m, window=270, open_loc=in_range, prior_close=any, target=eod, stop=ext, invalidate=on | 0/86/74/26 | 186 | 21.5% | 4.0% | 0.85 | -4.3% | 231 | 1.50 | 6.4% | 92.5 | 4/4 | 1.00 | 0.52 | 0.33 | 5 | 11.2% | 0.46 | 0.69 | 20.8% | 20.3% | 19.8% | 20.1%/15.4% | 16.4 (interpolated) | pass | 0.081 (unverified) | 0.66 |
| 15 | `cfg_f0a3` | timeframe=1min, profile=vol, va=0.7, accept=30m, window=270, open_loc=any, prior_close=any, target=eod, stop=ext, invalidate=on | 0/180/136/29 | 345 | 28.3% | 5.1% | 0.86 | -6.6% | 267 | 1.33 | 11.6% | 173.6 | 4/4 | 1.00 | 0.65 | 0.21 | 4 | 16.7% | 0.39 | 0.58 | 27.3% | 26.6% | 27.1% | 26.2%/20.3% | 12.0 (interpolated) | pass | 0.092 (unverified) | 0.58 |
| 16 | `cfg_057f` | timeframe=1min, profile=tpo, va=0.7, accept=5m, window=120, open_loc=gap, prior_close=any, target=poc, stop=ext, invalidate=off | 98/0/6/20 | 124 | 7.0% | 1.4% | 0.93 | -2.6% | 518 | 1.69 | 1.1% | 61.1 | 4/4 | 1.00 | 0.83 | 0.10 | 3 | 2.4% | 0.66 | 0.45 | 6.6% | 6.1% | 7.1% | 6.1%/5.1% | 9.0 (interpolated) | pass | 0.164 (unverified) | -0.47 |
| 17 | `cfg_f8eb` | timeframe=1min, profile=range, va=0.7, accept=30m, window=120, open_loc=any, prior_close=inside, target=far, stop=va0.5, invalidate=on | 50/18/3/29 | 100 | 9.0% | 1.7% | 0.88 | -2.2% | 437 | 1.74 | 1.3% | 50.2 | 4/4 | 1.00 | 0.67 | 0.21 | 4 | 4.7% | 0.47 | 0.78 | 8.6% | 8.3% | 9.7% | 8.3%/6.5% | 13.0 (interpolated) | pass | 0.087 (unverified) | -0.38 |
| 18 | `cfg_e947` | timeframe=1min, profile=vol, va=0.7, accept=30m, window=270, open_loc=in_range, prior_close=any, target=eod, stop=va0.5, invalidate=on | 0/52/63/71 | 186 | 23.3% | 4.3% | 0.95 | -3.8% | 261 | 1.61 | 5.4% | 92.5 | 4/4 | 1.00 | 0.51 | 0.45 | 4 | 12.4% | 0.45 | 0.64 | 22.6% | 22.3% | 18.7% | 21.7%/17.4% | 17.3 (interpolated) | pass | 0.117 (unverified) | 0.49 |
| 19 | `cfg_5b2f` | timeframe=1min, profile=tpo, va=0.6, accept=5m, window=120, open_loc=any, prior_close=inside, target=poc, stop=ext, invalidate=on | 86/24/0/14 | 124 | 5.3% | 1.0% | 0.89 | -1.4% | 454 | 1.61 | 0.3% | 61.7 | 4/4 | 1.00 | 0.38 | 0.51 | 4 | 2.8% | 0.46 | 0.56 | 4.9% | 4.4% | 4.3% | 4.9%/3.8% | 7.1 (interpolated) | pass | 0.119 (unverified) | -0.37 |
| 20 | `cfg_8b38` | timeframe=1min, profile=tpo, va=0.6, accept=30m, window=270, open_loc=any, prior_close=any, target=poc, stop=ext, invalidate=off | 184/0/18/27 | 229 | 10.2% | 2.0% | 0.85 | -4.3% | 436 | 1.48 | 2.5% | 113.3 | 4/4 | 1.00 | 0.81 | 0.04 | 4 | 5.5% | 0.46 | 0.40 | 9.1% | 8.3% | 8.7% | 8.9%/7.2% | 7.5 (interpolated) | pass | 0.150 (unverified) | -0.43 |
| 21 | `cfg_69f8` | timeframe=1min, profile=range, va=0.6, accept=2x30m, window=270, open_loc=any, prior_close=any, target=eod, stop=va0.25, invalidate=off | 0/0/42/186 | 228 | 17.8% | 3.3% | 0.80 | -3.9% | 330 | 1.58 | 3.7% | 112.4 | 3/3 | 1.00 | 0.57 | 0.23 | 4 | 9.0% | 0.49 | 0.82 | 16.9% | 15.9% | 8.4% | 16.5%/11.6% | 10.6 (interpolated) | pass | 0.046 (unverified) | 0.87 |
| 22 | `cfg_b2a4` | timeframe=1min, profile=range, va=0.7, accept=30m, window=270, open_loc=any, prior_close=inside, target=far, stop=va0.5, invalidate=on | 53/25/8/34 | 120 | 9.0% | 1.7% | 0.82 | -2.2% | 493 | 1.60 | 1.6% | 60.8 | 4/4 | 1.00 | 0.69 | 0.13 | 4 | 4.2% | 0.52 | 0.78 | 8.7% | 8.2% | 9.4% | 8.3%/6.4% | 11.1 (interpolated) | pass | 0.070 (unverified) | -0.25 |
| 23 | `cfg_3d79` | timeframe=1min, profile=range, va=0.6, accept=2x30m, window=270, open_loc=any, prior_close=any, target=eod, stop=va0.25, invalidate=on | 0/5/41/182 | 228 | 17.3% | 3.2% | 0.78 | -3.9% | 330 | 1.56 | 3.6% | 112.6 | 3/3 | 1.00 | 0.63 | 0.15 | 4 | 9.1% | 0.47 | 0.84 | 16.6% | 15.4% | 7.7% | 15.7%/11.2% | 10.4 (interpolated) | pass | 0.042 (unverified) | 0.80 |
| 24 | `cfg_3fbe` | timeframe=1min, profile=tpo, va=0.6, accept=5m, window=270, open_loc=any, prior_close=inside, target=poc, stop=ext, invalidate=off | 113/0/14/22 | 149 | 6.4% | 1.3% | 0.85 | -2.5% | 378 | 1.54 | 1.3% | 74.3 | 4/4 | 1.00 | 0.59 | 0.26 | 4 | 2.4% | 0.62 | 0.47 | 5.9% | 5.3% | 5.9% | 6.0%/4.2% | 6.9 (interpolated) | pass | 0.119 (unverified) | 0.05 |
| 25 | `cfg_46b0` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, open_loc=any, prior_close=any, target=eod, stop=ext, invalidate=on | 0/145/102/28 | 275 | 27.8% | 5.0% | 0.86 | -7.0% | 277 | 1.41 | 9.9% | 138.4 | 4/4 | 1.00 | 0.47 | 0.38 | 5 | 17.6% | 0.37 | 0.64 | 26.3% | 24.3% | 26.2% | 25.9%/20.7% | 13.5 (interpolated) | pass | 0.088 (unverified) | 0.10 |
| 26 | `cfg_167b` | timeframe=1min, profile=tpo, va=0.7, accept=30m, window=270, open_loc=any, prior_close=any, target=poc, stop=va0.5, invalidate=on | 160/46/1/44 | 251 | 8.6% | 1.7% | 0.85 | -2.0% | 417 | 1.38 | 1.2% | 123.7 | 4/4 | 1.00 | 0.41 | 0.44 | 3 | 4.7% | 0.45 | 0.52 | 7.7% | 6.8% | 7.0% | 7.6%/5.9% | 5.8 (interpolated) | pass | 0.127 (unverified) | -0.56 |
| 27 | `cfg_b386` | timeframe=1min, profile=vol, va=0.7, accept=2x30m, window=270, open_loc=any, prior_close=any, target=eod, stop=va0.5, invalidate=on | 0/47/100/100 | 247 | 20.8% | 3.9% | 0.82 | -5.8% | 405 | 1.40 | 7.1% | 123.5 | 3/3 | 1.00 | 0.52 | 0.30 | 4 | 9.4% | 0.50 | 0.67 | 19.3% | 18.5% | 19.8% | 18.1%/12.6% | 11.9 (interpolated) | pass | 0.074 (unverified) | -0.07 |
| 28 | `cfg_334d` | timeframe=1min, profile=tpo, va=0.6, accept=1m, window=270, open_loc=any, prior_close=any, target=poc, stop=ext, invalidate=off | 331/0/28/100 | 459 | 13.5% | 2.6% | 0.83 | -7.0% | 532 | 1.27 | 4.2% | 227.3 | 3/3 | 1.00 | 0.44 | 0.38 | 3 | 5.7% | 0.58 | 0.34 | 11.3% | 9.3% | 14.9% | 11.9%/9.3% | 4.9 (interpolated) | pass | 0.126 (unverified) | -0.69 |
| 29 | `cfg_330b` | timeframe=1min, profile=tpo, va=0.6, accept=1m, window=120, open_loc=gap, prior_close=any, target=poc, stop=ext, invalidate=off | 115/0/5/25 | 145 | 6.0% | 1.2% | 0.76 | -2.2% | 469 | 1.48 | 1.2% | 71.2 | 3/3 | 1.00 | 0.98 | -0.22 | 4 | 1.1% | 0.82 | 0.51 | 5.5% | 5.0% | 6.5% | 5.4%/4.1% | 7.0 (interpolated) | pass | 0.088 (unverified) | -0.60 |
| 30 | `cfg_e247` | timeframe=1min, profile=tpo, va=0.7, accept=5m, window=120, open_loc=gap, prior_close=any, target=eod, stop=va0.5, invalidate=on | 0/43/43/60 | 146 | 13.9% | 2.6% | 0.81 | -2.9% | 544 | 1.61 | 3.8% | 72.3 | 4/4 | 1.00 | 0.60 | 0.21 | 4 | 7.2% | 0.48 | 0.82 | 13.6% | 13.1% | 13.2% | 12.8%/9.2% | 14.6 (interpolated) | pass | 0.067 (unverified) | 0.23 |
| 31 | `cfg_8959` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, open_loc=any, prior_close=any, target=eod, stop=ext, invalidate=on | 0/193/130/29 | 352 | 26.2% | 4.8% | 0.77 | -7.1% | 310 | 1.32 | 11.6% | 177.2 | 4/4 | 1.00 | 0.32 | 0.45 | 5 | 17.8% | 0.32 | 0.72 | 25.2% | 23.6% | 23.5% | 23.9%/18.3% | 10.0 (interpolated) | pass | 0.063 (unverified) | 0.11 |
| 32 | `cfg_a7d9` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, open_loc=any, prior_close=any, target=eod, stop=ext, invalidate=on | 0/138/109/33 | 280 | 24.2% | 4.4% | 0.80 | -5.0% | 182 | 1.34 | 9.9% | 141.6 | 4/4 | 1.00 | 0.56 | 0.24 | 5 | 13.6% | 0.39 | 0.66 | 22.5% | 21.2% | 23.0% | 21.7%/14.5% | 11.3 (interpolated) | pass | 0.069 (unverified) | 0.28 |
| 33 | `cfg_471d` | timeframe=1min, profile=vol, va=0.7, accept=30m, window=270, open_loc=in_range, prior_close=any, target=poc, stop=ext, invalidate=off | 92/0/14/29 | 135 | 8.3% | 1.6% | 0.82 | -2.6% | 272 | 1.53 | 2.0% | 66.0 | 4/4 | 0.75 | 0.39 | 0.43 | 5 | 5.5% | 0.34 | 0.58 | 7.9% | 7.2% | 6.9% | 7.2%/5.4% | 9.8 (interpolated) | pass | 0.133 (unverified) | -0.15 |
| 34 | `cfg_0095` | timeframe=1min, profile=tpo, va=0.7, accept=30m, window=120, open_loc=any, prior_close=any, target=eod, stop=va0.25, invalidate=on | 0/11/50/219 | 280 | 21.3% | 3.9% | 0.86 | -4.9% | 353 | 1.52 | 5.1% | 140.7 | 4/4 | 1.00 | 0.27 | 0.59 | 3 | 7.9% | 0.59 | 0.74 | 20.6% | 19.6% | 16.6% | 19.1%/13.7% | 10.9 (interpolated) | pass | 0.071 (unverified) | 0.84 |
| 35 | `cfg_d47e` | timeframe=1min, profile=tpo, va=0.7, accept=30m, window=120, open_loc=in_range, prior_close=any, target=eod, stop=va0.25, invalidate=on | 0/5/28/137 | 170 | 16.0% | 3.0% | 0.75 | -3.7% | 353 | 1.62 | 3.0% | 83.8 | 4/4 | 1.00 | 0.37 | 0.39 | 3 | 5.5% | 0.63 | 0.96 | 15.4% | 14.4% | 13.9% | 14.4%/10.2% | 13.5 (interpolated) | pass | 0.036 (unverified) | 0.58 |
| 36 | `cfg_4a24` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, open_loc=any, prior_close=any, target=eod, stop=va0.5, invalidate=off | 0/0/120/232 | 352 | 25.2% | 4.6% | 0.79 | -5.9% | 310 | 1.33 | 10.3% | 175.2 | 4/4 | 0.75 | 0.56 | 0.23 | 4 | 12.0% | 0.52 | 0.70 | 24.3% | 21.9% | 25.1% | 23.6%/17.1% | 10.0 (interpolated) | pass | 0.061 (unverified) | 0.46 |
| 37 | `cfg_3ea1` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, open_loc=any, prior_close=any, target=eod, stop=va0.5, invalidate=off | 0/0/91/184 | 275 | 24.2% | 4.4% | 0.81 | -5.7% | 310 | 1.40 | 8.7% | 136.3 | 4/4 | 1.00 | 0.54 | 0.28 | 4 | 9.5% | 0.61 | 0.70 | 23.5% | 22.8% | 25.3% | 22.5%/16.7% | 12.2 (interpolated) | pass | 0.066 (unverified) | 0.22 |
| 38 | `cfg_86a0` | timeframe=1min, profile=tpo, va=0.7, accept=30m, window=270, open_loc=in_range, prior_close=any, target=poc, stop=va0.5, invalidate=on | 86/25/1/28 | 140 | 6.0% | 1.2% | 0.75 | -1.5% | 226 | 1.45 | 0.8% | 69.3 | 4/4 | 0.75 | 0.28 | 0.47 | 3 | 3.1% | 0.47 | 0.65 | 5.5% | 5.0% | 5.1% | 5.2%/4.4% | 6.9 (interpolated) | pass | 0.075 (unverified) | -0.42 |
| 39 | `cfg_348c` | timeframe=1min, profile=tpo, va=0.7, accept=5m, window=270, open_loc=gap, prior_close=any, target=poc, stop=va0.5, invalidate=on | 105/37/0/27 | 169 | 5.3% | 1.0% | 0.78 | -1.8% | 376 | 1.42 | 0.6% | 84.2 | 4/4 | 0.75 | 0.54 | 0.24 | 4 | 2.4% | 0.54 | 0.59 | 4.7% | 4.1% | 4.5% | 4.7%/3.5% | 5.3 (interpolated) | pass | 0.079 (unverified) | -1.26 |
| 40 | `cfg_e937` | timeframe=1min, profile=tpo, va=0.7, accept=30m, window=270, open_loc=any, prior_close=inside, target=poc, stop=ext, invalidate=off | 83/0/17/13 | 113 | 6.1% | 1.2% | 0.82 | -2.8% | 482 | 1.64 | 1.5% | 56.2 | 4/4 | 1.00 | 0.50 | 0.32 | 4 | 1.5% | 0.76 | 0.56 | 5.6% | 5.2% | 4.5% | 5.4%/4.1% | 8.7 (interpolated) | pass | 0.119 (unverified) | 0.12 |
| 41 | `cfg_7ac3` | timeframe=1min, profile=tpo, va=0.6, accept=5m, window=120, open_loc=any, prior_close=inside, target=poc, stop=ext, invalidate=off | 95/0/7/22 | 124 | 6.0% | 1.2% | 0.87 | -2.1% | 403 | 1.63 | 0.9% | 61.6 | 4/4 | 1.00 | 0.57 | 0.29 | 4 | 2.9% | 0.52 | 0.50 | 5.6% | 5.2% | 5.2% | 5.5%/4.2% | 7.8 (interpolated) | pass | 0.126 (unverified) | -0.11 |
| 42 | `cfg_1384` | timeframe=1min, profile=range, va=0.7, accept=5m, window=120, open_loc=any, prior_close=inside, target=far, stop=va0.5, invalidate=on | 49/39/2/38 | 128 | 8.9% | 1.7% | 0.77 | -2.4% | 540 | 1.55 | 1.3% | 64.2 | 4/4 | 1.00 | 0.57 | 0.20 | 5 | 5.9% | 0.34 | 0.83 | 8.4% | 7.9% | 10.6% | 7.8%/5.2% | 10.7 (interpolated) | pass | 0.059 (unverified) | -0.92 |
| 43 | `cfg_37ba` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=270, open_loc=in_range, prior_close=any, target=far, stop=va0.5, invalidate=on | 95/31/3/78 | 207 | 10.9% | 2.1% | 0.78 | -3.9% | 416 | 1.38 | 1.9% | 101.7 | 4/4 | 1.00 | 0.43 | 0.35 | 3 | 5.8% | 0.44 | 0.63 | 10.1% | 9.2% | 7.9% | 9.8%/7.3% | 8.0 (interpolated) | pass | 0.075 (unverified) | 0.22 |
| 44 | `cfg_97a7` | timeframe=1min, profile=tpo, va=0.6, accept=5m, window=120, open_loc=gap, prior_close=any, target=eod, stop=va0.5, invalidate=off | 0/0/44/95 | 139 | 14.8% | 2.8% | 0.85 | -3.5% | 394 | 1.65 | 3.8% | 69.1 | 4/4 | 1.00 | 0.53 | 0.32 | 3 | 6.4% | 0.53 | 0.78 | 14.4% | 14.0% | 3.2% | 13.5%/10.4% | 15.9 (interpolated) | pass | 0.081 (unverified) | 0.26 |
| 45 | `cfg_4372` | timeframe=1min, profile=tpo, va=0.6, accept=30m, window=270, open_loc=gap, prior_close=any, target=poc, stop=ext, invalidate=off | 85/0/10/5 | 100 | 5.4% | 1.1% | 0.78 | -2.8% | 454 | 1.73 | 1.1% | 49.5 | 4/4 | 0.75 | 1.01 | -0.22 | 4 | 1.8% | 0.68 | 0.54 | 5.0% | 4.7% | 5.7% | 4.7%/3.6% | 8.9 (interpolated) | pass | 0.114 (unverified) | -0.23 |
| 46 | `cfg_e8f2` | timeframe=1min, profile=range, va=0.7, accept=30m, window=120, open_loc=any, prior_close=inside, target=eod, stop=va0.25, invalidate=on | 0/7/25/68 | 100 | 10.0% | 1.9% | 0.76 | -3.0% | 437 | 1.78 | 2.4% | 50.1 | 4/4 | 1.00 | 0.59 | 0.17 | 4 | 5.9% | 0.39 | 0.99 | 9.7% | 9.3% | 10.3% | 9.5%/6.8% | 14.2 (interpolated) | pass | 0.035 (unverified) | 0.24 |
| 47 | `cfg_7214` | timeframe=1min, profile=range, va=0.7, accept=30m, window=120, open_loc=any, prior_close=inside, target=eod, stop=va0.25, invalidate=off | 0/0/26/74 | 100 | 10.4% | 2.0% | 0.78 | -3.0% | 437 | 1.79 | 2.5% | 50.1 | 4/4 | 1.00 | 0.58 | 0.20 | 5 | 6.2% | 0.38 | 0.95 | 10.0% | 9.7% | 9.3% | 9.5%/6.2% | 14.7 (interpolated) | pass | 0.039 (unverified) | 0.23 |
| 48 | `cfg_d970` | timeframe=1min, profile=tpo, va=0.7, accept=30m, window=120, open_loc=any, prior_close=inside, target=eod, stop=ext, invalidate=on | 0/66/48/17 | 131 | 16.7% | 3.1% | 0.80 | -4.4% | 398 | 1.58 | 4.5% | 64.5 | 4/4 | 1.00 | 0.55 | 0.25 | 3 | 7.5% | 0.55 | 0.75 | 15.3% | 14.8% | 17.5% | 14.3%/10.9% | 18.9 (interpolated) | pass | 0.061 (unverified) | 0.54 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 3.9% / 1.68 / 42 | -0.1% / -0.08 / 45 | 7.2% / 2.01 / 64 | 1.9% / 1.08 / 48 | 4.0% / 1.18 / 52 |
| 2 | 0.4% / 0.24 / 23 | 0.8% / 0.70 / 27 | 0.4% / 0.24 / 40 | 1.3% / 1.45 / 26 | 5.7% / 3.50 / 32 |
| 3 | 1.8% / 1.96 / 17 | -0.6% / -0.54 / 26 | 0.6% / 0.37 / 34 | 1.7% / 1.86 / 21 | 2.6% / 1.65 / 26 |
| 4 | -0.0% / -0.02 / 27 | 0.9% / 0.73 / 35 | 0.2% / 0.12 / 45 | 0.6% / 0.43 / 36 | 7.4% / 3.83 / 39 |
| 5 | 8.7% / 1.32 / 55 | -0.6% / -0.18 / 76 | 2.5% / 0.42 / 86 | 1.4% / 0.38 / 81 | 16.9% / 1.84 / 75 |
| 6 | 10.6% / 1.66 / 39 | 0.6% / 0.18 / 62 | 8.2% / 1.17 / 66 | -1.2% / -0.42 / 60 | 8.7% / 1.20 / 53 |
| 7 | 10.7% / 1.69 / 39 | -1.1% / -0.36 / 62 | 10.5% / 1.50 / 66 | -2.6% / -1.02 / 60 | 11.2% / 1.61 / 53 |
| 8 | -0.5% / -0.28 / 30 | 1.3% / 1.01 / 39 | 0.5% / 0.20 / 47 | -0.2% / -0.10 / 40 | 8.0% / 3.40 / 41 |
| 9 | -0.3% / -0.18 / 16 | 0.7% / 0.67 / 21 | 1.2% / 0.70 / 32 | 1.2% / 1.92 / 19 | 3.6% / 2.51 / 23 |
| 10 | 1.1% / 0.89 / 19 | 1.2% / 1.56 / 20 | 1.1% / 0.49 / 28 | 0.4% / 0.36 / 19 | 4.9% / 2.46 / 25 |
| 11 | 7.0% / 1.10 / 55 | 1.3% / 0.39 / 76 | 5.6% / 0.78 / 86 | 2.5% / 0.64 / 81 | 13.3% / 1.47 / 75 |
| 12 | 10.4% / 1.61 / 52 | -0.7% / -0.21 / 73 | 12.0% / 1.62 / 79 | -1.6% / -0.48 / 74 | 9.4% / 1.30 / 67 |
| 13 | 2.3% / 0.90 / 64 | -1.3% / -0.70 / 68 | 4.7% / 1.35 / 89 | -0.5% / -0.27 / 77 | 7.6% / 2.31 / 75 |
| 14 | 6.7% / 1.33 / 27 | 0.1% / 0.05 / 39 | 9.3% / 1.48 / 41 | 1.1% / 0.41 / 44 | 2.9% / 0.53 / 35 |
| 15 | 10.2% / 1.58 / 52 | 0.7% / 0.19 / 73 | 9.9% / 1.32 / 79 | -0.3% / -0.08 / 74 | 5.5% / 0.74 / 67 |
| 16 | -0.9% / -0.63 / 17 | -0.1% / -0.07 / 26 | 1.7% / 0.89 / 34 | 1.7% / 1.78 / 21 | 4.5% / 3.03 / 26 |
| 17 | 1.3% / 0.70 / 20 | 2.1% / 1.42 / 27 | 4.1% / 1.33 / 18 | -0.7% / -0.69 / 24 | 1.9% / 0.97 / 11 |
| 18 | 6.8% / 1.36 / 27 | 0.5% / 0.19 / 39 | 9.7% / 1.56 / 41 | -0.3% / -0.09 / 44 | 5.0% / 0.99 / 35 |
| 19 | 2.4% / 2.52 / 24 | -0.8% / -1.13 / 23 | 1.0% / 0.73 / 23 | 0.4% / 0.59 / 28 | 2.1% / 1.25 / 26 |
| 20 | 2.4% / 1.16 / 39 | -2.5% / -1.68 / 43 | 4.7% / 1.29 / 56 | 0.9% / 0.74 / 44 | 4.5% / 1.86 / 47 |
| 21 | 5.3% / 1.08 / 34 | 0.9% / 0.39 / 44 | 3.3% / 0.59 / 50 | -0.8% / -0.40 / 48 | 8.1% / 1.73 / 52 |
| 22 | 1.0% / 0.54 / 23 | 2.1% / 1.27 / 35 | 4.6% / 1.38 / 24 | -0.7% / -0.69 / 24 | 1.8% / 0.82 / 14 |
| 23 | 5.3% / 1.08 / 34 | 1.0% / 0.42 / 44 | 3.3% / 0.59 / 50 | -0.7% / -0.37 / 48 | 7.5% / 1.62 / 52 |
| 24 | 1.9% / 1.30 / 27 | 0.0% / 0.03 / 28 | 0.5% / 0.29 / 29 | -0.0% / -0.02 / 34 | 3.9% / 2.16 / 31 |
| 25 | 5.7% / 1.01 / 44 | 2.3% / 0.71 / 56 | 4.8% / 0.61 / 60 | 3.7% / 1.24 / 56 | 8.7% / 1.15 / 59 |
| 26 | 3.7% / 1.76 / 42 | -1.0% / -1.05 / 45 | 2.1% / 0.81 / 64 | -0.2% / -0.13 / 48 | 3.7% / 1.63 / 52 |
| 27 | 10.5% / 1.83 / 32 | -0.6% / -0.20 / 50 | 4.6% / 0.82 / 56 | 0.3% / 0.11 / 57 | 4.8% / 0.85 / 52 |
| 28 | 2.5% / 0.89 / 72 | -1.5% / -0.71 / 92 | 6.3% / 1.55 / 104 | -1.6% / -0.68 / 100 | 7.4% / 1.88 / 91 |
| 29 | -0.7% / -0.46 / 18 | 0.6% / 0.49 / 30 | 0.9% / 0.47 / 39 | 0.3% / 0.22 / 28 | 4.9% / 2.83 / 30 |
| 30 | 6.4% / 1.76 / 18 | -1.0% / -0.61 / 32 | 0.8% / 0.24 / 38 | 1.0% / 0.51 / 28 | 6.3% / 1.29 / 30 |
| 31 | 6.4% / 1.06 / 53 | 2.9% / 0.78 / 74 | 5.4% / 0.64 / 79 | 2.1% / 0.65 / 73 | 7.1% / 0.93 / 73 |
| 32 | 9.3% / 1.48 / 38 | 2.1% / 0.60 / 64 | 4.8% / 0.78 / 59 | 1.1% / 0.38 / 55 | 5.0% / 0.67 / 64 |
| 33 | 0.6% / 0.42 / 18 | 0.8% / 0.66 / 27 | 2.7% / 0.88 / 33 | 1.3% / 0.78 / 35 | 2.7% / 1.38 / 22 |
| 34 | 3.6% / 0.71 / 40 | -1.3% / -0.77 / 57 | 12.4% / 1.88 / 66 | -3.1% / -1.86 / 56 | 8.9% / 1.49 / 61 |
| 35 | 3.8% / 0.79 / 27 | -1.6% / -1.45 / 32 | 9.9% / 1.68 / 38 | -1.7% / -1.18 / 36 | 5.0% / 1.08 / 37 |
| 36 | 5.3% / 0.85 / 53 | -0.4% / -0.11 / 74 | 4.5% / 0.60 / 79 | 2.2% / 0.66 / 73 | 11.8% / 1.57 / 73 |
| 37 | 4.9% / 0.84 / 44 | -1.1% / -0.40 / 56 | 3.4% / 0.48 / 60 | 2.1% / 0.77 / 56 | 13.4% / 1.88 / 59 |
| 38 | 2.8% / 1.54 / 23 | -0.5% / -0.62 / 25 | 2.4% / 1.10 / 36 | -0.2% / -0.14 / 29 | 1.3% / 0.87 / 27 |
| 39 | 1.1% / 0.98 / 28 | -0.8% / -0.90 / 32 | 0.9% / 0.57 / 42 | 1.2% / 1.14 / 31 | 2.8% / 1.59 / 36 |
| 40 | 0.6% / 0.59 / 19 | 0.1% / 0.07 / 22 | 1.5% / 0.67 / 26 | -0.7% / -0.70 / 22 | 4.6% / 3.53 / 24 |
| 41 | 2.1% / 1.50 / 24 | -0.2% / -0.17 / 23 | 0.7% / 0.45 / 23 | 0.2% / 0.21 / 28 | 3.1% / 1.75 / 26 |
| 42 | 2.0% / 1.00 / 25 | 1.6% / 0.97 / 36 | 1.1% / 0.34 / 24 | 1.0% / 0.74 / 28 | 2.9% / 1.36 / 15 |
| 43 | 4.8% / 1.51 / 32 | -0.2% / -0.11 / 43 | 4.5% / 1.34 / 43 | -1.6% / -1.03 / 43 | 3.0% / 0.95 / 46 |
| 44 | 7.9% / 2.12 / 18 | -0.9% / -0.62 / 28 | -0.3% / -0.09 / 36 | 1.0% / 0.50 / 27 | 6.7% / 1.28 / 30 |
| 45 | 0.5% / 0.50 / 15 | 0.5% / 0.73 / 18 | 0.8% / 0.38 / 28 | -0.1% / -0.12 / 18 | 3.6% / 2.31 / 21 |
| 46 | 3.9% / 1.23 / 20 | 1.4% / 0.65 / 27 | 2.6% / 0.85 / 18 | -0.4% / -0.29 / 24 | 2.2% / 0.81 / 11 |
| 47 | 3.9% / 1.23 / 20 | 1.3% / 0.63 / 27 | 2.3% / 0.76 / 18 | 0.3% / 0.21 / 24 | 2.2% / 0.81 / 11 |
| 48 | 3.5% / 0.94 / 23 | -1.2% / -0.50 / 26 | 6.6% / 1.54 / 23 | -1.4% / -0.87 / 29 | 8.6% / 1.39 / 30 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_0095` | 4 | 0.87 | 0.88/0.94 | 0.58/0.88 |
| 1 | `cfg_048b` | 2 | 0.88 | 0.81/0.81 | 0.63/0.63 |
| 2 | `cfg_057f` | 1 | n/a | n/a/n/a | n/a/n/a |
| 3 | `cfg_f2ff` | 7 | 0.81 | 0.82/0.93 | 0.57/0.74 |
| 4 | `cfg_2e9c` | 5 | 0.83 | 0.81/0.89 | 0.61/0.69 |
| 5 | `cfg_1384` | 1 | n/a | n/a/n/a | n/a/n/a |
| 6 | `cfg_167b` | 2 | 0.84 | 0.79/0.79 | 0.64/0.64 |
| 7 | `cfg_1bde` | 2 | 0.92 | 0.90/0.90 | 0.73/0.73 |
| 8 | `cfg_1cc0` | 1 | n/a | n/a/n/a | n/a/n/a |
| 9 | `cfg_4a24` | 3 | 0.91 | 0.92/0.93 | 0.77/0.81 |
| 10 | `cfg_4705` | 2 | 0.90 | 0.83/0.83 | 0.75/0.75 |
| 11 | `cfg_348c` | 1 | n/a | n/a/n/a | n/a/n/a |
| 12 | `cfg_36bd` | 2 | 0.89 | 0.88/0.88 | 0.73/0.73 |
| 13 | `cfg_37ba` | 1 | n/a | n/a/n/a | n/a/n/a |
| 14 | `cfg_69f8` | 2 | 1.00 | 1.00/1.00 | 0.97/0.97 |
| 15 | `cfg_3fbe` | 2 | 0.93 | 0.93/0.93 | 0.67/0.67 |
| 16 | `cfg_46b0` | 2 | 0.94 | 0.96/0.96 | 0.86/0.86 |
| 17 | `cfg_471d` | 1 | n/a | n/a/n/a | n/a/n/a |
| 18 | `cfg_5b2f` | 1 | n/a | n/a/n/a | n/a/n/a |
| 19 | `cfg_e8f2` | 2 | 0.99 | 0.99/0.99 | 0.97/0.97 |
| 20 | `cfg_7b29` | 4 | 0.92 | 0.91/0.93 | 0.75/0.82 |
| 21 | `cfg_e247` | 2 | 0.94 | 0.92/0.92 | 0.73/0.73 |
| 22 | `cfg_a7d9` | 1 | n/a | n/a/n/a | n/a/n/a |
| 23 | `cfg_f8eb` | 2 | 0.91 | 0.94/0.94 | 0.78/0.78 |
| 24 | `cfg_b386` | 1 | n/a | n/a/n/a | n/a/n/a |
| 25 | `cfg_c79a` | 2 | 0.88 | 0.88/0.88 | 0.68/0.68 |
| 26 | `cfg_c639` | 3 | 0.91 | 0.96/0.97 | 0.82/0.83 |
| 27 | `cfg_d970` | 1 | n/a | n/a/n/a | n/a/n/a |
| 28 | `cfg_e937` | 1 | n/a | n/a/n/a | n/a/n/a |
| 29 | `cfg_fdf4` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 8.429e-04 over 5184 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 485.0, participation ratio 28.9, 95%-variance components 172 (rank bound T = 1259); raw grid 5184; raw + known prior 166068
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
