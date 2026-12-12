# Screening funnel -- va_nq_v2 (development stages only)

- Code: `623fe98e69ec` (dirty working tree: True, diff sha256 `91b4c7db1c1a`)
- Config: `configs/funnel/va_funnel_nq_v2.yaml` sha256 `e8f1df5177d1dc76`; seed 2026121105
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'ES': '2026-10-16', 'NQ': '2026-10-16'}
- Frozen manifest sha256: `71e5f984dc4bfa25` (131 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- Value-area v1 (5,184 configs) was scored on NQ 2023-2024 and those results shaped this v2 grid. No config of this value-area engine has been scored on NQ futures. NQ 2023-2024 gated many other families (mean reversion, Bollinger fades and breakouts, the BB-inside-KC squeeze, noise band, Donchian, MA crossover, Fibonacci and more) and the researcher has read those results. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No metrics of this value-area engine have been computed on NQ 2025+. Other families were scored there, so the researcher has seen how that period treated intraday trading.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 15552 | 15552 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 15552 | 15552 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 15552 | 7980 | 7572 | 0 |  | 0 | 51.31 | 51.31 |  |
| 3 performance & risk | hard_gate | 7980 | 334 | 7646 | 0 |  | 0 | 2.15 | 4.19 |  |
| 4 parameter stability | hard_gate | 334 | 328 | 6 | 0 |  | 0 | 2.11 | 98.20 |  |
| 5 time stability | hard_gate | 328 | 327 | 1 | 0 |  | 308 | 2.10 | 99.70 |  |
| 6 deduplication | dedup | 327 | 131 |  |  | 196 |  | 0.84 | 40.06 | best 2 per cluster |
| 7 execution stress | hard_gate | 131 | 131 | 0 | 0 |  | 0 | 0.84 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 131 |  |  |  |  |  |  |  | diagnostic only: unverified: 131 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 7572 |
| s2:hard_reject:years_with_>=10_trades | 3060 |
| s3:hard_reject:net_return | 2875 |
| s3:hard_reject:sharpe | 7646 |
| s4:hard_reject:local_median_sharpe | 6 |
| s5:hard_reject:profitable_years | 1 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | target/invalidate/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_7a26` | timeframe=1min, profile=vol, va=0.7, accept=30m, window=270, side=short, target=eod, stop=ext, invalidate=off, open_dist=near | 0/0/69/38 | 107 | 23.4% | 4.3% | 1.05 | -2.5% | 289 | 2.00 | 5.2% | 51.6 | 5/5 | 1.00 | 0.90 | 0.15 | 4 | 12.6% | 0.46 | 0.63 | 23.0% | 22.7% | 23.2% | 22.0%/15.2% | n/a (profitable_beyond_25.0x) | pass | 0.377 (unverified) | 0.51 |
| 2 | `cfg_32f9` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, side=both, target=far, stop=va1.0, invalidate=off, open_dist=far | 85/0/11/32 | 128 | 15.8% | 3.0% | 1.32 | -3.0% | 207 | 2.09 | 2.1% | 62.9 | 5/5 | 1.00 | 0.59 | 0.73 | 4 | 8.3% | 0.48 | 0.44 | 15.4% | 14.7% | 14.0% | 13.8%/11.2% | 17.5 (interpolated) | pass | 0.664 (unverified) | 0.82 |
| 3 | `cfg_2716` | timeframe=1min, profile=vol, va=0.7, accept=30m, window=270, side=short, target=eod, stop=va1.0, invalidate=on, open_dist=near | 0/58/43/6 | 107 | 23.2% | 4.3% | 1.09 | -2.1% | 289 | 2.21 | 3.7% | 51.7 | 5/5 | 1.00 | 0.80 | 0.29 | 4 | 10.5% | 0.55 | 0.64 | 23.1% | 22.7% | 23.2% | 20.5%/15.9% | n/a (profitable_beyond_25.0x) | pass | 0.421 (unverified) | 0.61 |
| 4 | `cfg_f903` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=near | 0/0/63/107 | 170 | 30.4% | 5.5% | 1.08 | -3.8% | 148 | 1.80 | 5.4% | 85.1 | 5/5 | 1.00 | 0.63 | 0.44 | 5 | 12.9% | 0.58 | 0.56 | 29.7% | 29.4% | 33.3% | 27.2%/20.5% | 22.6 (interpolated) | pass | 0.410 (unverified) | 0.46 |
| 5 | `cfg_7c0c` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=120, side=both, target=eod, stop=ext, invalidate=off, open_dist=near | 0/0/116/91 | 207 | 37.3% | 6.6% | 1.10 | -4.2% | 307 | 1.61 | 10.2% | 104.2 | 3/3 | 1.00 | 0.89 | 0.21 | 5 | 22.2% | 0.41 | 0.46 | 36.7% | 36.4% | 36.2% | 35.1%/28.7% | 23.9 (interpolated) | pass | 0.447 (unverified) | -0.41 |
| 6 | `cfg_35c6` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=120, side=both, target=eod, stop=ext, invalidate=on, open_dist=near | 0/95/70/42 | 207 | 30.4% | 5.4% | 1.04 | -3.0% | 293 | 1.63 | 6.8% | 103.5 | 3/3 | 1.00 | 0.90 | 0.14 | 5 | 17.4% | 0.36 | 0.56 | 29.6% | 29.2% | 28.8% | 28.1%/22.7% | 19.2 (interpolated) | pass | 0.378 (unverified) | 0.09 |
| 7 | `cfg_a546` | timeframe=1min, profile=vol, va=0.7, accept=30m, window=120, side=both, target=eod, stop=ext, invalidate=on, open_dist=near | 0/76/77/26 | 179 | 27.8% | 5.0% | 1.05 | -5.1% | 308 | 1.70 | 6.8% | 88.9 | 5/5 | 1.00 | 0.90 | 0.15 | 4 | 13.7% | 0.51 | 0.57 | 27.2% | 26.7% | 26.7% | 26.1%/18.4% | 20.3 (interpolated) | pass | 0.379 (unverified) | 0.56 |
| 8 | `cfg_4013` | timeframe=1min, profile=vol, va=0.8, accept=30m, window=120, side=both, target=eod, stop=ext, invalidate=on, open_dist=near | 0/84/73/25 | 182 | 28.7% | 5.2% | 1.04 | -3.7% | 250 | 1.67 | 6.9% | 91.0 | 4/4 | 1.00 | 0.96 | 0.08 | 4 | 19.1% | 0.34 | 0.55 | 28.5% | 27.8% | 27.9% | 26.6%/20.0% | 20.1 (interpolated) | pass | 0.378 (unverified) | 0.09 |
| 9 | `cfg_3d4f` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=near | 0/0/37/65 | 102 | 23.3% | 4.3% | 0.96 | -2.3% | 291 | 2.04 | 3.3% | 51.4 | 5/5 | 1.00 | 0.68 | 0.28 | 4 | 12.2% | 0.44 | 0.74 | 23.0% | 22.0% | 24.2% | 20.2%/14.9% | n/a (profitable_beyond_25.0x) | pass | 0.276 (unverified) | 0.33 |
| 10 | `cfg_3b82` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=near | 0/0/107/63 | 170 | 29.9% | 5.4% | 0.94 | -7.5% | 139 | 1.59 | 8.4% | 84.5 | 5/5 | 1.00 | 0.51 | 0.42 | 5 | 13.8% | 0.54 | 0.57 | 29.7% | 29.0% | 29.9% | 27.6%/21.8% | 22.6 (interpolated) | pass | 0.305 (unverified) | 0.33 |
| 11 | `cfg_f04f` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, side=short, target=beyond, stop=ext, invalidate=on, open_dist=near | 38/44/10/10 | 102 | 16.1% | 3.0% | 0.99 | -2.4% | 353 | 1.95 | 2.1% | 51.3 | 5/5 | 0.80 | 0.45 | 0.54 | 4 | 5.9% | 0.61 | 0.69 | 15.8% | 14.9% | 14.3% | 14.1%/10.8% | 21.7 (interpolated) | pass | 0.311 (unverified) | 0.18 |
| 12 | `cfg_21da` | timeframe=1min, profile=vol, va=0.7, accept=30m, window=270, side=both, target=eod, stop=ext, invalidate=on, open_dist=near | 0/89/85/26 | 200 | 26.7% | 4.9% | 0.98 | -5.3% | 308 | 1.59 | 7.3% | 99.4 | 5/5 | 1.00 | 0.82 | 0.16 | 4 | 16.0% | 0.40 | 0.59 | 26.2% | 25.5% | 26.1% | 25.4%/20.0% | 17.5 (interpolated) | pass | 0.319 (unverified) | 0.45 |
| 13 | `cfg_6a96` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 92/0/18/18 | 128 | 16.4% | 3.1% | 1.26 | -2.5% | 270 | 2.04 | 2.9% | 62.8 | 5/5 | 1.00 | 0.69 | 0.57 | 4 | 8.5% | 0.48 | 0.41 | 16.1% | 15.7% | 16.3% | 15.0%/12.7% | 19.3 (interpolated) | pass | 0.590 (unverified) | 0.93 |
| 14 | `cfg_ba60` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, side=short, target=beyond, stop=va1.0, invalidate=on, open_dist=near | 38/48/10/6 | 102 | 16.4% | 3.1% | 1.00 | -2.5% | 389 | 1.98 | 2.1% | 51.3 | 5/5 | 0.80 | 0.45 | 0.55 | 4 | 6.2% | 0.60 | 0.68 | 16.0% | 15.1% | 14.6% | 14.5%/11.7% | 21.9 (interpolated) | pass | 0.323 (unverified) | 0.10 |
| 15 | `cfg_4b3e` | timeframe=1min, profile=vol, va=0.7, accept=2x30m, window=270, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/36/60/44 | 140 | 21.0% | 3.9% | 1.01 | -4.7% | 265 | 1.83 | 4.1% | 68.0 | 5/5 | 1.00 | 0.85 | 0.16 | 5 | 12.7% | 0.40 | 0.61 | 20.5% | 20.0% | 19.3% | 19.6%/15.5% | 20.4 (interpolated) | pass | 0.343 (unverified) | 0.12 |
| 16 | `cfg_ae53` | timeframe=1min, profile=vol, va=0.8, accept=30m, window=120, side=both, target=eod, stop=ext, invalidate=off, open_dist=near | 0/0/115/67 | 182 | 32.3% | 5.8% | 1.03 | -3.5% | 220 | 1.61 | 9.6% | 91.3 | 4/4 | 1.00 | 0.86 | 0.17 | 5 | 19.1% | 0.41 | 0.49 | 31.6% | 30.9% | 31.0% | 29.2%/23.9% | 23.4 (interpolated) | pass | 0.383 (unverified) | -0.51 |
| 17 | `cfg_5bad` | timeframe=1min, profile=vol, va=0.8, accept=30m, window=120, side=short, target=eod, stop=ext, invalidate=off, open_dist=near | 0/0/61/43 | 104 | 23.8% | 4.4% | 0.98 | -5.4% | 250 | 1.90 | 5.3% | 50.1 | 4/4 | 1.00 | 0.92 | 0.07 | 5 | 11.9% | 0.50 | 0.62 | 23.4% | 22.7% | 23.1% | 21.2%/16.2% | n/a (profitable_beyond_25.0x) | pass | 0.325 (unverified) | -0.15 |
| 18 | `cfg_d1d0` | timeframe=1min, profile=vol, va=0.7, accept=15m, window=120, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/106/92/120 | 318 | 29.5% | 5.3% | 0.96 | -4.9% | 346 | 1.44 | 8.9% | 158.9 | 4/4 | 1.00 | 0.93 | 0.02 | 4 | 16.6% | 0.44 | 0.57 | 28.4% | 27.3% | 27.6% | 27.5%/20.4% | 12.7 (interpolated) | pass | 0.301 (unverified) | 0.61 |
| 19 | `cfg_cb73` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, side=short, target=eod, stop=ext, invalidate=off, open_dist=near | 0/0/65/37 | 102 | 26.2% | 4.8% | 0.98 | -2.8% | 139 | 1.93 | 5.0% | 51.3 | 5/5 | 1.00 | 0.50 | 0.47 | 5 | 16.3% | 0.35 | 0.68 | 25.8% | 25.4% | 25.0% | 23.9%/18.7% | n/a (profitable_beyond_25.0x) | pass | 0.312 (unverified) | 0.16 |
| 20 | `cfg_c689` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=120, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/120/90/81 | 291 | 30.6% | 5.5% | 1.00 | -4.3% | 322 | 1.47 | 8.9% | 146.9 | 3/3 | 1.00 | 0.88 | 0.11 | 5 | 15.8% | 0.42 | 0.56 | 29.8% | 28.8% | 29.9% | 28.4%/22.1% | 14.4 (interpolated) | pass | 0.339 (unverified) | 0.35 |
| 21 | `cfg_0184` | timeframe=1min, profile=tpo, va=0.7, accept=15m, window=120, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/41/48/89 | 178 | 20.5% | 3.8% | 0.85 | -4.5% | 353 | 1.63 | 4.8% | 87.4 | 4/4 | 1.00 | 0.73 | 0.12 | 3 | 4.2% | 0.80 | 0.73 | 20.0% | 19.5% | 22.4% | 19.4%/12.5% | 17.5 (interpolated) | pass | 0.206 (unverified) | 0.60 |
| 22 | `cfg_d14a` | timeframe=1min, profile=vol, va=0.8, accept=30m, window=270, side=short, target=eod, stop=ext, invalidate=off, open_dist=near | 0/0/71/43 | 114 | 20.7% | 3.8% | 0.90 | -5.2% | 260 | 1.74 | 5.7% | 54.5 | 4/4 | 1.00 | 0.92 | -0.02 | 5 | 10.2% | 0.51 | 0.65 | 20.4% | 20.1% | 20.1% | 19.0%/13.7% | n/a (profitable_beyond_25.0x) | pass | 0.255 (unverified) | -0.03 |
| 23 | `cfg_588e` | timeframe=1min, profile=vol, va=0.5, accept=15m, window=120, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/29/38/102 | 169 | 19.1% | 3.6% | 0.91 | -3.4% | 436 | 1.77 | 3.7% | 83.7 | 3/3 | 1.00 | 0.80 | 0.12 | 3 | 3.3% | 0.83 | 0.71 | 18.5% | 17.9% | 18.2% | 18.2%/14.0% | 15.4 (interpolated) | pass | 0.247 (unverified) | 0.50 |
| 24 | `cfg_5f99` | timeframe=1min, profile=vol, va=0.7, accept=30m, window=270, side=short, target=eod, stop=va1.0, invalidate=on, open_dist=any | 0/105/73/16 | 194 | 23.5% | 4.3% | 0.91 | -4.7% | 200 | 1.56 | 6.1% | 94.9 | 5/5 | 1.00 | 0.66 | 0.25 | 5 | 11.5% | 0.51 | 0.63 | 22.7% | 22.1% | 21.4% | 22.1%/16.3% | 15.8 (interpolated) | pass | 0.262 (unverified) | 0.62 |
| 25 | `cfg_68a5` | timeframe=1min, profile=range, va=0.6, accept=60m, window=270, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 53/0/17/88 | 158 | 17.5% | 3.3% | 0.93 | -2.7% | 314 | 1.65 | 2.7% | 78.2 | 4/4 | 1.00 | 0.68 | 0.25 | 5 | 9.9% | 0.44 | 0.70 | 17.0% | 15.7% | 14.2% | 16.4%/13.1% | 16.8 (interpolated) | pass | 0.263 (unverified) | 0.31 |
| 26 | `cfg_6c00` | timeframe=1min, profile=tpo, va=0.7, accept=30m, window=270, side=short, target=eod, stop=va1.0, invalidate=on, open_dist=any | 0/93/71/23 | 187 | 21.7% | 4.0% | 0.87 | -4.8% | 499 | 1.54 | 6.1% | 91.7 | 5/5 | 1.00 | 0.65 | 0.21 | 4 | 6.6% | 0.70 | 0.68 | 20.8% | 19.9% | 22.7% | 18.8%/15.0% | 17.4 (interpolated) | pass | 0.228 (unverified) | 0.40 |
| 27 | `cfg_f6ce` | timeframe=1min, profile=vol, va=0.7, accept=30m, window=120, side=both, target=eod, stop=ext, invalidate=on, open_dist=any | 0/139/113/28 | 280 | 29.3% | 5.3% | 0.94 | -4.9% | 267 | 1.42 | 10.2% | 140.9 | 5/5 | 1.00 | 0.86 | 0.08 | 4 | 16.9% | 0.36 | 0.56 | 28.2% | 27.8% | 28.3% | 27.9%/22.4% | 14.0 (interpolated) | pass | 0.293 (unverified) | 0.75 |
| 28 | `cfg_451c` | timeframe=1min, profile=tpo, va=0.7, accept=15m, window=120, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/76/87/164 | 327 | 29.0% | 5.2% | 0.92 | -5.9% | 353 | 1.43 | 8.7% | 162.9 | 4/4 | 1.00 | 0.69 | 0.24 | 4 | 17.6% | 0.39 | 0.60 | 28.1% | 26.5% | 29.7% | 26.7%/21.3% | 12.6 (interpolated) | pass | 0.273 (unverified) | 0.53 |
| 29 | `cfg_dad7` | timeframe=1min, profile=range, va=0.6, accept=60m, window=120, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 45/0/14/61 | 120 | 18.4% | 3.4% | 1.03 | -2.6% | 304 | 1.91 | 2.2% | 59.3 | 4/4 | 1.00 | 0.73 | 0.29 | 5 | 10.4% | 0.43 | 0.66 | 17.7% | 17.1% | 14.7% | 16.6%/12.8% | 21.3 (interpolated) | pass | 0.348 (unverified) | 0.27 |
| 30 | `cfg_fdc3` | timeframe=1min, profile=vol, va=0.7, accept=2x30m, window=270, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=near | 0/31/71/54 | 156 | 22.3% | 4.1% | 0.99 | -3.5% | 350 | 1.70 | 5.0% | 77.1 | 5/5 | 1.00 | 0.67 | 0.32 | 4 | 11.1% | 0.45 | 0.61 | 22.0% | 21.5% | 21.0% | 20.5%/16.0% | 19.1 (interpolated) | pass | 0.327 (unverified) | 0.31 |
| 31 | `cfg_4fbf` | timeframe=1min, profile=range, va=0.6, accept=60m, window=270, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/59/99 | 158 | 21.9% | 4.0% | 0.94 | -3.4% | 231 | 1.70 | 4.8% | 77.9 | 4/4 | 1.00 | 0.77 | 0.17 | 5 | 12.7% | 0.42 | 0.68 | 21.4% | 20.9% | 19.8% | 20.2%/16.5% | 20.5 (interpolated) | pass | 0.275 (unverified) | 0.69 |
| 32 | `cfg_a4ff` | timeframe=1min, profile=range, va=0.8, accept=60m, window=270, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 37/0/45/72 | 154 | 20.7% | 3.8% | 0.93 | -3.6% | 135 | 1.61 | 4.6% | 76.1 | 3/3 | 1.00 | 0.74 | 0.19 | 5 | 13.4% | 0.32 | 0.61 | 20.3% | 19.6% | 22.1% | 18.9%/14.4% | 18.7 (interpolated) | pass | 0.270 (unverified) | 0.09 |
| 33 | `cfg_db07` | timeframe=1min, profile=range, va=0.8, accept=60m, window=270, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=near | 0/0/52/48 | 100 | 19.8% | 3.7% | 0.91 | -3.9% | 134 | 1.82 | 4.1% | 49.1 | 3/3 | 1.00 | 0.76 | 0.15 | 4 | 12.0% | 0.37 | 0.71 | 19.5% | 19.1% | 19.8% | 18.7%/15.1% | n/a (profitable_beyond_25.0x) | pass | 0.242 (unverified) | -0.02 |
| 34 | `cfg_2575` | timeframe=1min, profile=tpo, va=0.7, accept=15m, window=120, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=near | 0/50/47/76 | 173 | 25.1% | 4.6% | 0.95 | -4.8% | 318 | 1.68 | 4.8% | 86.5 | 4/4 | 1.00 | 0.61 | 0.33 | 4 | 13.4% | 0.42 | 0.66 | 24.7% | 23.9% | 24.8% | 21.9%/16.2% | 19.0 (interpolated) | pass | 0.282 (unverified) | 0.51 |
| 35 | `cfg_2bc7` | timeframe=1min, profile=vol, va=0.5, accept=15m, window=120, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/45/124 | 169 | 19.8% | 3.7% | 0.89 | -4.1% | 375 | 1.71 | 4.3% | 83.6 | 3/3 | 1.00 | 0.65 | 0.25 | 4 | 4.5% | 0.77 | 0.71 | 19.5% | 19.0% | 18.9% | 18.8%/14.7% | 16.2 (interpolated) | pass | 0.234 (unverified) | 0.73 |
| 36 | `cfg_6f14` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=far | 0/19/41/68 | 128 | 17.9% | 3.4% | 0.97 | -3.4% | 358 | 1.87 | 3.5% | 63.9 | 5/5 | 1.00 | 0.43 | 0.54 | 4 | 11.1% | 0.38 | 0.75 | 17.3% | 15.7% | 11.0% | 15.9%/11.6% | 18.4 (interpolated) | pass | 0.290 (unverified) | 0.70 |
| 37 | `cfg_c0a6` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=120, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=far | 0/31/44/76 | 151 | 19.4% | 3.6% | 1.00 | -3.7% | 381 | 1.81 | 3.9% | 76.0 | 4/4 | 1.00 | 0.55 | 0.44 | 4 | 9.2% | 0.48 | 0.69 | 18.8% | 18.1% | 13.7% | 17.7%/12.6% | 17.3 (interpolated) | pass | 0.321 (unverified) | 0.41 |
| 38 | `cfg_ec9e` | timeframe=1min, profile=vol, va=0.7, accept=15m, window=120, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/67/52/66 | 185 | 22.3% | 4.1% | 0.90 | -4.4% | 326 | 1.63 | 5.0% | 90.6 | 4/4 | 1.00 | 0.84 | 0.06 | 3 | 6.6% | 0.70 | 0.70 | 21.3% | 21.0% | 20.7% | 19.9%/15.2% | 16.7 (interpolated) | pass | 0.241 (unverified) | 0.62 |
| 39 | `cfg_01a3` | timeframe=1min, profile=range, va=0.8, accept=60m, window=270, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/77/77 | 154 | 20.6% | 3.8% | 0.86 | -4.1% | 159 | 1.58 | 5.9% | 76.4 | 3/3 | 1.00 | 0.80 | 0.06 | 5 | 12.0% | 0.39 | 0.68 | 20.1% | 19.5% | 22.2% | 19.1%/14.4% | 18.3 (interpolated) | pass | 0.215 (unverified) | 0.02 |
| 40 | `cfg_e72c` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, side=both, target=eod, stop=va1.0, invalidate=on, open_dist=near | 0/67/59/18 | 144 | 28.7% | 5.2% | 1.01 | -4.9% | 168 | 1.84 | 5.6% | 72.1 | 5/5 | 1.00 | 0.40 | 0.61 | 5 | 13.8% | 0.52 | 0.62 | 28.3% | 26.5% | 27.1% | 25.0%/18.3% | 24.8 (interpolated) | pass | 0.352 (unverified) | -0.01 |
| 41 | `cfg_a841` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/67/135 | 202 | 23.5% | 4.3% | 0.89 | -3.0% | 291 | 1.58 | 5.8% | 100.6 | 5/5 | 1.00 | 0.73 | 0.16 | 4 | 12.3% | 0.48 | 0.70 | 22.0% | 21.2% | 20.4% | 21.4%/15.7% | 16.2 (interpolated) | pass | 0.233 (unverified) | 0.29 |
| 42 | `cfg_8dd4` | timeframe=1min, profile=range, va=0.6, accept=60m, window=270, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=near | 0/0/56/83 | 139 | 20.4% | 3.8% | 0.85 | -5.5% | 200 | 1.65 | 4.5% | 68.9 | 4/4 | 1.00 | 0.55 | 0.30 | 5 | 9.9% | 0.51 | 0.77 | 19.9% | 19.4% | 15.1% | 16.6%/12.0% | 19.4 (interpolated) | pass | 0.203 (unverified) | 0.69 |
| 43 | `cfg_c545` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, side=both, target=beyond, stop=va1.0, invalidate=on, open_dist=near | 58/76/19/17 | 170 | 18.1% | 3.4% | 0.94 | -2.6% | 265 | 1.58 | 3.8% | 84.4 | 5/5 | 0.60 | 0.44 | 0.51 | 4 | 7.5% | 0.58 | 0.59 | 16.6% | 16.0% | 16.7% | 16.2%/12.0% | 14.7 (interpolated) | pass | 0.291 (unverified) | -0.24 |
| 44 | `cfg_84a2` | timeframe=1min, profile=range, va=0.8, accept=60m, window=120, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 35/0/32/58 | 125 | 17.9% | 3.4% | 0.87 | -3.0% | 135 | 1.64 | 3.9% | 62.3 | 3/3 | 1.00 | 0.66 | 0.21 | 5 | 11.2% | 0.35 | 0.69 | 17.5% | 17.1% | 19.0% | 15.9%/12.4% | 19.8 (interpolated) | pass | 0.220 (unverified) | 0.30 |
| 45 | `cfg_3815` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=120, side=both, target=eod, stop=ext, invalidate=on, open_dist=any | 0/149/99/43 | 291 | 31.3% | 5.6% | 0.98 | -5.4% | 422 | 1.44 | 9.5% | 147.2 | 3/3 | 1.00 | 0.89 | 0.09 | 5 | 15.1% | 0.45 | 0.56 | 30.3% | 28.7% | 30.1% | 29.0%/23.8% | 14.6 (interpolated) | pass | 0.325 (unverified) | 0.23 |
| 46 | `cfg_413e` | timeframe=1min, profile=vol, va=0.7, accept=2x30m, window=270, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=near | 0/0/82/74 | 156 | 20.8% | 3.9% | 0.92 | -3.9% | 434 | 1.61 | 5.7% | 76.9 | 5/5 | 1.00 | 0.62 | 0.30 | 4 | 10.4% | 0.46 | 0.66 | 20.4% | 19.8% | 18.8% | 18.6%/13.0% | 17.9 (interpolated) | pass | 0.271 (unverified) | 0.11 |
| 47 | `cfg_da93` | timeframe=1min, profile=vol, va=0.7, accept=30m, window=270, side=both, target=eod, stop=va1.0, invalidate=on, open_dist=any | 0/174/133/38 | 345 | 28.7% | 5.2% | 0.87 | -6.0% | 267 | 1.34 | 11.4% | 172.5 | 5/5 | 1.00 | 0.61 | 0.26 | 3 | 17.2% | 0.37 | 0.57 | 27.5% | 26.4% | 26.4% | 25.9%/20.6% | 11.3 (interpolated) | pass | 0.240 (unverified) | 0.56 |
| 48 | `cfg_fcf9` | timeframe=1min, profile=vol, va=0.5, accept=30m, window=120, side=short, target=eod, stop=ext, invalidate=on, open_dist=any | 0/70/52/10 | 132 | 19.4% | 3.6% | 0.95 | -3.3% | 301 | 1.78 | 4.6% | 65.1 | 4/4 | 1.00 | 0.80 | 0.15 | 5 | 6.2% | 0.68 | 0.65 | 19.0% | 18.5% | 17.9% | 17.2%/12.9% | 19.3 (interpolated) | pass | 0.289 (unverified) | 0.42 |
| 49 | `cfg_8be5` | timeframe=1min, profile=range, va=0.8, accept=2x30m, window=270, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/68/73 | 141 | 19.6% | 3.6% | 0.83 | -2.6% | 254 | 1.59 | 5.1% | 70.3 | 4/4 | 1.00 | 0.77 | 0.05 | 4 | 10.1% | 0.46 | 0.73 | 19.1% | 18.6% | 19.9% | 17.9%/13.9% | 19.1 (interpolated) | pass | 0.187 (unverified) | 0.28 |
| 50 | `cfg_21fc` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=120, side=both, target=far, stop=va1.0, invalidate=off, open_dist=far | 95/0/12/44 | 151 | 13.9% | 2.6% | 1.03 | -3.0% | 275 | 1.65 | 2.4% | 74.4 | 4/4 | 1.00 | 0.58 | 0.45 | 5 | 6.2% | 0.55 | 0.51 | 13.3% | 12.8% | 12.9% | 12.5%/10.0% | 13.9 (interpolated) | pass | 0.381 (unverified) | 0.62 |
| 51 | `cfg_6ba4` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/35/43/70 | 148 | 18.2% | 3.4% | 0.85 | -3.3% | 358 | 1.66 | 4.1% | 73.0 | 5/5 | 1.00 | 0.80 | 0.05 | 4 | 8.5% | 0.53 | 0.79 | 17.5% | 16.0% | 13.0% | 15.7%/10.0% | 17.0 (interpolated) | pass | 0.204 (unverified) | 0.63 |
| 52 | `cfg_52ac` | timeframe=1min, profile=vol, va=0.7, accept=30m, window=270, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/103/112/130 | 345 | 32.2% | 5.7% | 1.01 | -5.8% | 302 | 1.43 | 9.7% | 172.2 | 5/5 | 1.00 | 0.82 | 0.19 | 3 | 18.0% | 0.41 | 0.51 | 31.0% | 29.5% | 23.6% | 30.0%/23.7% | 13.0 (interpolated) | pass | 0.347 (unverified) | 0.49 |
| 53 | `cfg_0f99` | timeframe=1min, profile=tpo, va=0.7, accept=2x30m, window=270, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/22/53/55 | 130 | 18.3% | 3.4% | 0.90 | -4.0% | 438 | 1.77 | 3.7% | 64.4 | 5/5 | 1.00 | 0.66 | 0.24 | 5 | 10.0% | 0.45 | 0.72 | 17.1% | 16.9% | 13.4% | 16.1%/11.4% | 18.5 (interpolated) | pass | 0.237 (unverified) | 0.35 |
| 54 | `cfg_db54` | timeframe=1min, profile=vol, va=0.8, accept=30m, window=120, side=short, target=eod, stop=ext, invalidate=on, open_dist=near | 0/48/40/16 | 104 | 17.9% | 3.3% | 0.88 | -3.2% | 373 | 1.81 | 3.8% | 49.9 | 4/4 | 1.00 | 0.78 | 0.10 | 4 | 10.7% | 0.40 | 0.76 | 17.6% | 17.2% | 17.1% | 16.5%/12.1% | 23.3 (interpolated) | pass | 0.220 (unverified) | 0.18 |
| 55 | `cfg_be71` | timeframe=1min, profile=vol, va=0.7, accept=2x30m, window=270, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/75/65 | 140 | 19.2% | 3.6% | 0.93 | -5.1% | 265 | 1.70 | 4.8% | 68.2 | 5/5 | 1.00 | 0.71 | 0.22 | 5 | 11.4% | 0.41 | 0.65 | 18.8% | 18.3% | 17.9% | 17.0%/12.0% | 18.9 (interpolated) | pass | 0.273 (unverified) | 0.02 |
| 56 | `cfg_4057` | timeframe=1min, profile=range, va=0.8, accept=30m, window=120, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/66/80 | 146 | 20.9% | 3.9% | 0.84 | -3.9% | 143 | 1.58 | 6.1% | 72.8 | 4/4 | 1.00 | 0.72 | 0.12 | 5 | 14.7% | 0.28 | 0.72 | 20.3% | 19.9% | 32.0% | 19.7%/14.5% | 19.5 (interpolated) | pass | 0.199 (unverified) | -0.20 |
| 57 | `cfg_12f6` | timeframe=1min, profile=range, va=0.8, accept=60m, window=120, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/62/63 | 125 | 17.9% | 3.3% | 0.80 | -3.4% | 159 | 1.60 | 5.2% | 62.7 | 3/3 | 1.00 | 0.80 | 0.00 | 5 | 10.2% | 0.41 | 0.78 | 17.4% | 17.0% | 19.1% | 16.5%/11.2% | 21.0 (interpolated) | pass | 0.170 (unverified) | 0.24 |
| 58 | `cfg_c7e6` | timeframe=1min, profile=vol, va=0.5, accept=15m, window=120, side=short, target=eod, stop=ext, invalidate=on, open_dist=any | 0/101/52/16 | 169 | 18.8% | 3.5% | 0.84 | -4.6% | 552 | 1.58 | 5.1% | 83.6 | 3/3 | 1.00 | 0.77 | 0.06 | 4 | 3.8% | 0.80 | 0.72 | 18.3% | 17.7% | 18.7% | 17.8%/12.5% | 15.3 (interpolated) | pass | 0.201 (unverified) | 0.26 |
| 59 | `cfg_d60d` | timeframe=1min, profile=vol, va=0.5, accept=30m, window=120, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/18/33/81 | 132 | 16.4% | 3.1% | 0.89 | -2.7% | 333 | 1.84 | 3.1% | 65.4 | 4/4 | 1.00 | 0.84 | 0.05 | 3 | 3.2% | 0.81 | 0.76 | 16.0% | 15.5% | 15.1% | 15.3%/10.5% | 16.8 (interpolated) | pass | 0.222 (unverified) | 0.39 |
| 60 | `cfg_c1f2` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, side=both, target=beyond, stop=va1.0, invalidate=on, open_dist=near | 52/66/14/12 | 144 | 18.1% | 3.4% | 0.96 | -2.2% | 265 | 1.68 | 3.2% | 70.7 | 5/5 | 0.60 | 0.49 | 0.47 | 4 | 8.5% | 0.53 | 0.62 | 16.8% | 16.3% | 16.6% | 16.0%/12.1% | 17.9 (interpolated) | pass | 0.302 (unverified) | -0.23 |
| 61 | `cfg_2eb0` | timeframe=1min, profile=range, va=0.8, accept=60m, window=270, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=near | 23/0/31/46 | 100 | 17.1% | 3.2% | 0.85 | -3.7% | 282 | 1.73 | 3.3% | 49.0 | 3/3 | 1.00 | 0.70 | 0.15 | 4 | 10.6% | 0.36 | 0.74 | 16.9% | 16.1% | 17.3% | 14.9%/11.2% | n/a (profitable_beyond_25.0x) | pass | 0.198 (unverified) | -0.02 |
| 62 | `cfg_9e88` | timeframe=1min, profile=range, va=0.8, accept=2x30m, window=270, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=near | 0/0/89/79 | 168 | 26.6% | 4.8% | 0.91 | -4.8% | 179 | 1.56 | 6.5% | 84.0 | 4/4 | 1.00 | 0.59 | 0.32 | 4 | 15.1% | 0.41 | 0.62 | 26.0% | 25.3% | 25.1% | 23.3%/16.6% | 22.1 (interpolated) | pass | 0.276 (unverified) | 0.23 |
| 63 | `cfg_5b21` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=120, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=near | 0/0/101/106 | 207 | 27.4% | 5.0% | 0.89 | -5.1% | 213 | 1.46 | 9.2% | 102.6 | 3/3 | 1.00 | 0.63 | 0.26 | 5 | 17.8% | 0.35 | 0.62 | 27.5% | 27.0% | 25.6% | 25.9%/20.1% | 18.1 (interpolated) | pass | 0.266 (unverified) | -0.28 |
| 64 | `cfg_6655` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=120, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/85/88/160 | 333 | 26.1% | 4.7% | 0.87 | -5.6% | 386 | 1.40 | 8.7% | 167.3 | 4/4 | 1.00 | 0.62 | 0.25 | 3 | 14.6% | 0.44 | 0.63 | 25.2% | 23.1% | 23.1% | 23.6%/15.7% | 10.6 (interpolated) | pass | 0.230 (unverified) | 0.47 |
| 65 | `cfg_492a` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, side=short, target=eod, stop=ext, invalidate=on, open_dist=any | 0/78/57/13 | 148 | 18.8% | 3.5% | 0.83 | -3.9% | 163 | 1.58 | 5.1% | 73.1 | 5/5 | 1.00 | 0.77 | 0.06 | 5 | 10.9% | 0.42 | 0.76 | 18.5% | 18.0% | 18.8% | 17.7%/12.0% | 17.7 (interpolated) | pass | 0.202 (unverified) | 0.45 |
| 66 | `cfg_925e` | timeframe=1min, profile=tpo, va=0.5, accept=30m, window=270, side=short, target=beyond, stop=va1.0, invalidate=on, open_dist=far | 61/24/1/36 | 122 | 10.2% | 2.0% | 0.88 | -2.2% | 302 | 1.61 | 1.2% | 59.5 | 4/4 | 1.00 | 0.45 | 0.42 | 3 | 2.8% | 0.71 | 0.70 | 9.8% | 9.4% | 11.4% | 9.6%/6.9% | 12.9 (interpolated) | pass | 0.236 (unverified) | 0.05 |
| 67 | `cfg_0ae3` | timeframe=1min, profile=range, va=0.8, accept=2x30m, window=270, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/51/50/40 | 141 | 18.5% | 3.5% | 0.81 | -2.7% | 282 | 1.63 | 3.9% | 70.4 | 4/4 | 1.00 | 0.66 | 0.15 | 4 | 10.2% | 0.43 | 0.80 | 17.6% | 17.1% | 17.4% | 17.2%/12.6% | 17.2 (interpolated) | pass | 0.169 (unverified) | 0.15 |
| 68 | `cfg_7987` | timeframe=1min, profile=range, va=0.6, accept=60m, window=270, side=short, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/100/58 | 158 | 22.5% | 4.1% | 0.82 | -4.5% | 191 | 1.53 | 7.1% | 77.9 | 4/4 | 1.00 | 0.48 | 0.34 | 5 | 13.2% | 0.41 | 0.71 | 21.8% | 21.6% | 20.8% | 20.7%/16.2% | 19.6 (interpolated) | pass | 0.198 (unverified) | 0.61 |
| 69 | `cfg_b7fc` | timeframe=1min, profile=range, va=0.6, accept=2x30m, window=270, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/49/72 | 121 | 15.8% | 3.0% | 0.80 | -4.0% | 277 | 1.68 | 3.8% | 59.6 | 5/5 | 1.00 | 0.75 | 0.05 | 5 | 10.6% | 0.30 | 0.84 | 15.4% | 14.6% | 13.2% | 15.5%/11.4% | 19.0 (interpolated) | pass | 0.160 (unverified) | 0.56 |
| 70 | `cfg_ed38` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/54/106 | 160 | 23.1% | 4.2% | 0.92 | -3.1% | 291 | 1.71 | 5.1% | 79.3 | 5/5 | 1.00 | 0.70 | 0.22 | 4 | 11.3% | 0.51 | 0.72 | 22.4% | 21.8% | 20.6% | 20.8%/16.1% | 19.5 (interpolated) | pass | 0.252 (unverified) | 0.11 |
| 71 | `cfg_6527` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, side=both, target=eod, stop=va1.0, invalidate=on, open_dist=any | 0/134/102/39 | 275 | 28.2% | 5.1% | 0.87 | -6.5% | 244 | 1.43 | 9.8% | 138.4 | 5/5 | 1.00 | 0.52 | 0.35 | 5 | 17.4% | 0.38 | 0.63 | 25.3% | 24.8% | 21.3% | 25.3%/18.5% | 13.7 (interpolated) | pass | 0.237 (unverified) | 0.07 |
| 72 | `cfg_a1a8` | timeframe=1min, profile=tpo, va=0.8, accept=15m, window=120, side=long, target=far, stop=va1.0, invalidate=off, open_dist=any | 65/0/40/35 | 140 | 16.3% | 3.1% | 0.80 | -4.5% | 272 | 1.51 | 5.0% | 70.3 | 3/3 | 1.00 | 0.53 | 0.26 | 4 | 6.0% | 0.61 | 0.67 | 15.5% | 15.0% | 12.1% | 15.2%/11.4% | 15.5 (interpolated) | pass | 0.212 (unverified) | -0.13 |
| 73 | `cfg_c769` | timeframe=1min, profile=range, va=0.8, accept=2x30m, window=120, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=near | 0/0/62/61 | 123 | 20.4% | 3.8% | 0.88 | -4.4% | 325 | 1.67 | 5.1% | 60.6 | 4/4 | 0.75 | 0.57 | 0.31 | 4 | 13.0% | 0.37 | 0.68 | 19.8% | 19.5% | 19.7% | 18.0%/14.6% | 22.9 (interpolated) | pass | 0.240 (unverified) | 0.08 |
| 74 | `cfg_0ed8` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, side=both, target=far, stop=ext, invalidate=on, open_dist=far | 79/47/0/2 | 128 | 10.7% | 2.1% | 1.05 | -2.4% | 428 | 1.78 | 1.2% | 63.3 | 5/5 | 1.00 | 0.67 | 0.38 | 5 | 3.9% | 0.64 | 0.50 | 10.3% | 9.8% | 10.6% | 9.4%/7.5% | 12.2 (interpolated) | pass | 0.398 (unverified) | 0.84 |
| 75 | `cfg_6c50` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=120, side=both, target=far, stop=va1.0, invalidate=off, open_dist=near | 82/0/83/42 | 207 | 23.7% | 4.3% | 0.87 | -5.5% | 325 | 1.44 | 8.5% | 102.1 | 3/3 | 1.00 | 0.53 | 0.34 | 4 | 12.4% | 0.48 | 0.62 | 22.5% | 21.9% | 23.9% | 21.2%/16.9% | 15.9 (interpolated) | pass | 0.258 (unverified) | -0.31 |
| 76 | `cfg_9236` | timeframe=1min, profile=range, va=0.8, accept=30m, window=270, side=short, target=eod, stop=va1.0, invalidate=off, open_dist=near | 0/0/88/23 | 111 | 21.3% | 3.9% | 0.80 | -3.4% | 132 | 1.60 | 6.8% | 54.4 | 4/4 | 1.00 | 0.78 | 0.01 | 5 | 12.9% | 0.37 | 0.74 | 21.2% | 20.8% | 28.4% | 20.3%/14.4% | n/a (profitable_beyond_25.0x) | pass | 0.181 (unverified) | -0.26 |
| 77 | `cfg_bc0d` | timeframe=1min, profile=range, va=0.6, accept=15m, window=120, side=short, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/105/78 | 183 | 26.2% | 4.8% | 0.84 | -7.0% | 380 | 1.49 | 9.2% | 90.3 | 4/4 | 1.00 | 0.68 | 0.16 | 5 | 13.8% | 0.48 | 0.64 | 25.9% | 25.6% | 24.1% | 23.8%/18.3% | 19.6 (interpolated) | pass | 0.222 (unverified) | -0.01 |
| 78 | `cfg_9322` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, side=short, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/120/82 | 202 | 22.4% | 4.1% | 0.76 | -4.2% | 291 | 1.41 | 9.0% | 100.0 | 5/5 | 1.00 | 0.59 | 0.17 | 4 | 13.5% | 0.40 | 0.74 | 21.6% | 21.3% | 21.5% | 21.1%/16.2% | 16.2 (interpolated) | pass | 0.166 (unverified) | 0.41 |
| 79 | `cfg_0cfd` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=120, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/72/52/45 | 169 | 21.5% | 4.0% | 0.88 | -4.5% | 536 | 1.65 | 5.1% | 82.4 | 3/3 | 1.00 | 0.75 | 0.13 | 3 | 9.7% | 0.55 | 0.76 | 20.1% | 19.3% | 21.7% | 17.6%/12.9% | 16.2 (interpolated) | pass | 0.225 (unverified) | 0.20 |
| 80 | `cfg_8b8c` | timeframe=1min, profile=range, va=0.8, accept=30m, window=120, side=short, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/107/39 | 146 | 22.9% | 4.2% | 0.79 | -3.7% | 182 | 1.49 | 8.5% | 72.4 | 4/4 | 1.00 | 0.71 | 0.08 | 5 | 12.8% | 0.42 | 0.71 | 22.0% | 21.6% | 30.6% | 20.9%/15.3% | 21.6 (interpolated) | pass | 0.179 (unverified) | -0.12 |
| 81 | `cfg_bb25` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=120, side=both, target=eod, stop=ext, invalidate=on, open_dist=any | 0/177/110/46 | 333 | 26.4% | 4.8% | 0.82 | -4.2% | 359 | 1.34 | 10.7% | 167.1 | 4/4 | 1.00 | 0.68 | 0.14 | 5 | 15.1% | 0.37 | 0.62 | 25.4% | 23.8% | 25.7% | 24.3%/17.2% | 10.8 (interpolated) | pass | 0.205 (unverified) | 0.33 |
| 82 | `cfg_834b` | timeframe=1min, profile=tpo, va=0.8, accept=2x30m, window=270, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/25/59/49 | 133 | 16.3% | 3.1% | 0.81 | -6.0% | 471 | 1.62 | 4.2% | 65.4 | 4/4 | 1.00 | 0.66 | 0.15 | 4 | 6.3% | 0.61 | 0.72 | 15.7% | 14.7% | 14.6% | 13.5%/10.4% | 14.5 (interpolated) | pass | 0.190 (unverified) | 0.08 |
| 83 | `cfg_efc1` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=120, side=both, target=far, stop=ext, invalidate=off, open_dist=near | 76/0/51/80 | 207 | 22.5% | 4.1% | 0.88 | -4.0% | 308 | 1.47 | 6.4% | 102.2 | 3/3 | 1.00 | 0.50 | 0.38 | 4 | 11.3% | 0.50 | 0.65 | 21.6% | 20.8% | 21.0% | 19.9%/15.9% | 15.2 (interpolated) | pass | 0.262 (unverified) | -0.18 |
| 84 | `cfg_de3f` | timeframe=1min, profile=vol, va=0.5, accept=15m, window=120, side=short, target=eod, stop=ext, invalidate=on, open_dist=far | 0/70/36/2 | 108 | 15.0% | 2.8% | 0.84 | -4.0% | 545 | 1.73 | 3.4% | 53.1 | 3/3 | 1.00 | 0.58 | 0.26 | 4 | 3.0% | 0.80 | 0.74 | 14.6% | 13.9% | 15.2% | 13.3%/10.1% | 19.7 (interpolated) | pass | 0.205 (unverified) | 0.63 |
| 85 | `cfg_c936` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=120, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/206/85 | 291 | 31.0% | 5.5% | 0.81 | -5.4% | 265 | 1.31 | 17.0% | 147.5 | 3/3 | 1.00 | 0.60 | 0.20 | 5 | 19.7% | 0.36 | 0.55 | 30.2% | 29.0% | 30.9% | 27.9%/20.1% | 14.2 (interpolated) | pass | 0.211 (unverified) | -0.30 |
| 86 | `cfg_1f46` | timeframe=1min, profile=tpo, va=0.7, accept=15m, window=120, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/108/219 | 327 | 27.2% | 4.9% | 0.82 | -7.2% | 378 | 1.35 | 10.3% | 163.8 | 4/4 | 1.00 | 0.56 | 0.26 | 5 | 16.6% | 0.39 | 0.64 | 26.1% | 24.7% | 28.5% | 24.7%/19.6% | 11.9 (interpolated) | pass | 0.200 (unverified) | 0.58 |
| 87 | `cfg_c800` | timeframe=1min, profile=vol, va=0.5, accept=15m, window=120, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=far | 0/14/26/68 | 108 | 13.9% | 2.6% | 0.88 | -4.6% | 766 | 1.96 | 2.4% | 52.9 | 3/3 | 1.00 | 0.68 | 0.20 | 4 | 1.5% | 0.89 | 0.80 | 13.6% | 13.2% | 13.8% | 13.1%/9.2% | 19.1 (interpolated) | pass | 0.213 (unverified) | 0.84 |
| 88 | `cfg_ea1f` | timeframe=1min, profile=vol, va=0.8, accept=30m, window=120, side=both, target=far, stop=va0.5, invalidate=on, open_dist=near | 62/67/20/32 | 181 | 18.7% | 3.5% | 0.90 | -3.3% | 310 | 1.56 | 3.6% | 89.6 | 4/4 | 1.00 | 0.68 | 0.22 | 4 | 10.3% | 0.42 | 0.71 | 18.2% | 17.7% | 15.5% | 17.5%/13.7% | 14.4 (interpolated) | pass | 0.254 (unverified) | 0.24 |
| 89 | `cfg_3bdf` | timeframe=1min, profile=range, va=0.8, accept=2x30m, window=270, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=near | 0/49/68/51 | 168 | 21.9% | 4.0% | 0.83 | -5.0% | 266 | 1.52 | 5.2% | 84.3 | 4/4 | 1.00 | 0.51 | 0.32 | 4 | 11.0% | 0.48 | 0.75 | 21.3% | 20.8% | 20.2% | 19.2%/13.2% | 17.8 (interpolated) | pass | 0.199 (unverified) | 0.20 |
| 90 | `cfg_cf89` | timeframe=1min, profile=range, va=0.8, accept=60m, window=120, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/110/107 | 217 | 22.4% | 4.1% | 0.75 | -6.0% | 253 | 1.37 | 8.9% | 109.0 | 3/3 | 1.00 | 0.68 | 0.07 | 4 | 13.2% | 0.40 | 0.75 | 21.4% | 20.4% | 19.4% | 20.2%/14.3% | 14.6 (interpolated) | pass | 0.158 (unverified) | 0.03 |
| 91 | `cfg_f3a5` | timeframe=1min, profile=tpo, va=0.7, accept=15m, window=120, side=both, target=eod, stop=ext, invalidate=on, open_dist=near | 0/85/53/35 | 173 | 23.2% | 4.3% | 0.84 | -4.8% | 303 | 1.54 | 5.6% | 85.6 | 4/4 | 1.00 | 0.59 | 0.25 | 5 | 12.7% | 0.41 | 0.71 | 22.6% | 22.3% | 21.3% | 20.8%/14.8% | 18.3 (interpolated) | pass | 0.201 (unverified) | 0.41 |
| 92 | `cfg_c11d` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, side=both, target=eod, stop=ext, invalidate=on, open_dist=any | 0/145/102/28 | 275 | 27.8% | 5.0% | 0.86 | -7.0% | 277 | 1.41 | 9.9% | 138.4 | 5/5 | 1.00 | 0.58 | 0.28 | 5 | 17.6% | 0.37 | 0.64 | 26.3% | 24.3% | 26.2% | 25.5%/19.4% | 13.5 (interpolated) | pass | 0.226 (unverified) | 0.10 |
| 93 | `cfg_6127` | timeframe=1min, profile=range, va=0.6, accept=15m, window=120, side=both, target=eod, stop=ext, invalidate=on, open_dist=near | 0/79/59/32 | 170 | 20.9% | 3.9% | 0.82 | -8.3% | 503 | 1.54 | 6.0% | 84.5 | 4/4 | 1.00 | 0.44 | 0.38 | 4 | 8.6% | 0.59 | 0.77 | 20.2% | 18.4% | 20.3% | 18.5%/13.4% | 16.6 (interpolated) | pass | 0.205 (unverified) | -0.30 |
| 94 | `cfg_600d` | timeframe=1min, profile=vol, va=0.8, accept=30m, window=120, side=both, target=far, stop=ext, invalidate=on, open_dist=near | 62/76/21/22 | 181 | 18.0% | 3.4% | 0.86 | -3.6% | 310 | 1.52 | 3.7% | 89.6 | 4/4 | 1.00 | 0.60 | 0.26 | 4 | 9.8% | 0.43 | 0.74 | 17.5% | 16.9% | 16.9% | 16.1%/11.6% | 13.6 (interpolated) | pass | 0.225 (unverified) | 0.25 |
| 95 | `cfg_efd2` | timeframe=1min, profile=range, va=0.6, accept=60m, window=270, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/104/181 | 285 | 22.1% | 4.1% | 0.78 | -6.2% | 378 | 1.37 | 8.4% | 140.3 | 4/4 | 1.00 | 0.60 | 0.18 | 5 | 9.2% | 0.59 | 0.71 | 21.2% | 18.9% | 15.8% | 19.3%/12.9% | 10.6 (interpolated) | pass | 0.169 (unverified) | 0.61 |
| 96 | `cfg_88e4` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, side=both, target=far, stop=va1.0, invalidate=on, open_dist=far | 79/35/0/14 | 128 | 10.1% | 2.0% | 0.99 | -2.5% | 428 | 1.71 | 1.1% | 63.6 | 5/5 | 1.00 | 0.59 | 0.40 | 5 | 3.0% | 0.70 | 0.53 | 9.7% | 9.2% | 10.4% | 8.8%/7.4% | 11.6 (interpolated) | pass | 0.343 (unverified) | 0.84 |
| 97 | `cfg_6abd` | timeframe=1min, profile=range, va=0.8, accept=30m, window=120, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 36/0/34/76 | 146 | 18.6% | 3.5% | 0.82 | -3.4% | 135 | 1.54 | 4.6% | 71.9 | 4/4 | 1.00 | 0.57 | 0.25 | 5 | 12.8% | 0.30 | 0.73 | 18.1% | 16.6% | 29.7% | 15.9%/10.7% | 17.7 (interpolated) | pass | 0.187 (unverified) | -0.15 |
| 98 | `cfg_c849` | timeframe=1min, profile=range, va=0.6, accept=15m, window=120, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/35/52/96 | 183 | 20.2% | 3.7% | 0.87 | -5.0% | 450 | 1.61 | 5.3% | 90.9 | 4/4 | 1.00 | 0.56 | 0.32 | 3 | 9.3% | 0.54 | 0.73 | 19.7% | 19.2% | 13.5% | 18.7%/13.8% | 14.6 (interpolated) | pass | 0.223 (unverified) | -0.05 |
| 99 | `cfg_de60` | timeframe=1min, profile=vol, va=0.8, accept=30m, window=120, side=both, target=beyond, stop=ext, invalidate=on, open_dist=near | 35/84/38/25 | 182 | 18.6% | 3.5% | 0.80 | -4.6% | 276 | 1.46 | 5.3% | 90.3 | 4/4 | 1.00 | 0.62 | 0.18 | 4 | 10.4% | 0.40 | 0.77 | 17.9% | 17.2% | 18.0% | 17.2%/11.6% | 14.0 (interpolated) | pass | 0.185 (unverified) | 0.09 |
| 100 | `cfg_501e` | timeframe=1min, profile=range, va=0.7, accept=2x30m, window=270, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/62/71 | 133 | 16.2% | 3.1% | 0.75 | -4.5% | 232 | 1.57 | 4.5% | 65.0 | 5/5 | 1.00 | 0.74 | 0.01 | 5 | 12.0% | 0.26 | 0.84 | 15.4% | 14.9% | 10.0% | 15.3%/9.5% | 16.5 (interpolated) | pass | 0.143 (unverified) | 0.09 |
| 101 | `cfg_5d44` | timeframe=1min, profile=vol, va=0.5, accept=30m, window=270, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/29/43/107 | 179 | 15.0% | 2.8% | 0.76 | -3.5% | 388 | 1.57 | 3.8% | 88.3 | 4/4 | 1.00 | 0.80 | -0.04 | 3 | 3.9% | 0.74 | 0.84 | 14.4% | 13.2% | 12.8% | 13.6%/8.4% | 10.8 (interpolated) | pass | 0.146 (unverified) | 0.27 |
| 102 | `cfg_01c4` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=270, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=far | 0/0/37/69 | 106 | 13.7% | 2.6% | 0.78 | -3.7% | 449 | 1.74 | 3.1% | 51.4 | 5/5 | 1.00 | 0.57 | 0.20 | 3 | 7.6% | 0.41 | 0.92 | 12.7% | 12.3% | 9.1% | 12.6%/9.2% | 18.9 (interpolated) | pass | 0.144 (unverified) | 0.31 |
| 103 | `cfg_f569` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/158/117 | 275 | 29.4% | 5.3% | 0.81 | -8.3% | 280 | 1.36 | 13.3% | 136.2 | 5/5 | 1.00 | 0.60 | 0.22 | 4 | 13.0% | 0.56 | 0.58 | 28.4% | 27.9% | 21.0% | 26.3%/19.9% | 14.5 (interpolated) | pass | 0.210 (unverified) | 0.44 |
| 104 | `cfg_dd3a` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=120, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/131/160 | 291 | 25.9% | 4.7% | 0.77 | -6.2% | 231 | 1.31 | 12.3% | 146.4 | 3/3 | 1.00 | 0.65 | 0.12 | 5 | 18.0% | 0.31 | 0.66 | 24.4% | 22.6% | 22.1% | 22.8%/15.7% | 11.1 (interpolated) | pass | 0.183 (unverified) | -0.17 |
| 105 | `cfg_10f7` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/120/232 | 352 | 25.2% | 4.6% | 0.79 | -5.9% | 310 | 1.33 | 10.3% | 175.2 | 5/5 | 1.00 | 0.42 | 0.37 | 4 | 12.0% | 0.52 | 0.70 | 24.3% | 21.9% | 25.1% | 24.3%/16.2% | 10.0 (interpolated) | pass | 0.176 (unverified) | 0.46 |
| 106 | `cfg_f6e2` | timeframe=1min, profile=vol, va=0.6, accept=60m, window=120, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/137/67 | 204 | 24.4% | 4.5% | 0.87 | -3.8% | 332 | 1.42 | 10.1% | 102.8 | 4/4 | 1.00 | 0.47 | 0.40 | 5 | 11.3% | 0.48 | 0.55 | 23.8% | 23.0% | 13.8% | 21.8%/14.9% | 15.9 (interpolated) | pass | 0.255 (unverified) | 0.35 |
| 107 | `cfg_ca56` | timeframe=1min, profile=range, va=0.5, accept=2x30m, window=270, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/11/29/62 | 102 | 14.5% | 2.7% | 0.81 | -2.8% | 278 | 1.86 | 2.4% | 49.6 | 4/4 | 1.00 | 0.61 | 0.20 | 5 | 8.9% | 0.37 | 0.96 | 13.5% | 13.1% | 12.3% | 12.9%/9.5% | 20.9 (interpolated) | pass | 0.151 (unverified) | 0.48 |
| 108 | `cfg_1469` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/91/184 | 275 | 24.2% | 4.4% | 0.81 | -5.7% | 310 | 1.40 | 8.7% | 136.3 | 5/5 | 1.00 | 0.56 | 0.26 | 4 | 9.5% | 0.61 | 0.70 | 23.5% | 22.8% | 25.3% | 23.1%/18.4% | 12.2 (interpolated) | pass | 0.189 (unverified) | 0.22 |
| 109 | `cfg_c612` | timeframe=1min, profile=tpo, va=0.5, accept=30m, window=270, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=far | 0/7/29/86 | 122 | 12.9% | 2.5% | 0.76 | -2.9% | 321 | 1.76 | 2.5% | 59.7 | 4/4 | 1.00 | 0.51 | 0.25 | 3 | 4.6% | 0.64 | 0.98 | 12.4% | 12.2% | 12.0% | 12.1%/8.5% | 16.3 (interpolated) | pass | 0.128 (unverified) | 0.18 |
| 110 | `cfg_21f9` | timeframe=1min, profile=tpo, va=0.5, accept=30m, window=270, side=short, target=beyond, stop=ext, invalidate=on, open_dist=far | 64/55/1/2 | 122 | 9.5% | 1.8% | 0.80 | -2.1% | 302 | 1.53 | 1.3% | 59.5 | 4/4 | 1.00 | 0.42 | 0.37 | 3 | 3.4% | 0.62 | 0.76 | 9.1% | 8.6% | 10.3% | 8.3%/6.4% | 12.5 (interpolated) | pass | 0.185 (unverified) | -0.01 |
| 111 | `cfg_8f0b` | timeframe=1min, profile=vol, va=0.8, accept=30m, window=120, side=both, target=beyond, stop=va0.5, invalidate=on, open_dist=near | 31/70/33/48 | 182 | 17.5% | 3.3% | 0.76 | -4.9% | 277 | 1.43 | 4.8% | 90.1 | 4/4 | 1.00 | 0.63 | 0.13 | 4 | 10.0% | 0.39 | 0.82 | 16.9% | 16.4% | 13.4% | 16.3%/10.6% | 13.2 (interpolated) | pass | 0.160 (unverified) | 0.21 |
| 112 | `cfg_1bbd` | timeframe=1min, profile=vol, va=0.5, accept=2x30m, window=270, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/14/35/57 | 106 | 14.1% | 2.7% | 0.86 | -2.6% | 204 | 1.84 | 2.5% | 52.2 | 4/4 | 1.00 | 0.71 | 0.14 | 4 | 7.0% | 0.47 | 0.85 | 13.8% | 12.8% | 14.0% | 12.5%/8.5% | 18.5 (interpolated) | pass | 0.192 (unverified) | -0.61 |
| 113 | `cfg_047e` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, side=both, target=beyond, stop=va0.5, invalidate=on, open_dist=far | 43/18/7/60 | 128 | 9.8% | 1.9% | 0.78 | -1.6% | 305 | 1.56 | 1.5% | 62.9 | 5/5 | 0.60 | 0.16 | 0.63 | 3 | 5.8% | 0.41 | 0.84 | 9.3% | 8.9% | 7.0% | 9.1%/6.3% | 11.0 (interpolated) | pass | 0.165 (unverified) | 0.58 |
| 114 | `cfg_aeb6` | timeframe=1min, profile=range, va=0.5, accept=2x30m, window=270, side=short, target=far, stop=va0.5, invalidate=on, open_dist=any | 59/10/1/32 | 102 | 5.3% | 1.0% | 0.77 | -1.2% | 529 | 1.59 | 0.6% | 49.9 | 4/4 | 0.75 | 0.32 | 0.46 | 3 | 2.1% | 0.61 | 0.79 | 4.9% | 4.6% | 4.1% | 4.9%/3.7% | 8.5 (interpolated) | pass | 0.160 (unverified) | 0.31 |
| 115 | `cfg_f110` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=far | 68/0/28/10 | 106 | 10.2% | 2.0% | 0.85 | -2.5% | 269 | 1.68 | 2.6% | 52.1 | 5/5 | 0.60 | 0.33 | 0.52 | 3 | 3.4% | 0.65 | 0.67 | 9.8% | 9.4% | 10.2% | 9.0%/6.7% | 14.7 (interpolated) | pass | 0.239 (unverified) | 1.33 |
| 116 | `cfg_d5bf` | timeframe=1min, profile=range, va=0.6, accept=60m, window=120, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/77/129 | 206 | 20.3% | 3.8% | 0.79 | -6.7% | 746 | 1.46 | 6.9% | 101.6 | 4/4 | 1.00 | 0.60 | 0.19 | 4 | 7.5% | 0.63 | 0.75 | 18.6% | 17.4% | 15.2% | 17.4%/12.1% | 12.6 (interpolated) | pass | 0.168 (unverified) | 0.29 |
| 117 | `cfg_70b7` | timeframe=1min, profile=range, va=0.7, accept=60m, window=120, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/59/66 | 125 | 16.3% | 3.1% | 0.77 | -4.0% | 186 | 1.61 | 4.8% | 61.5 | 4/4 | 1.00 | 0.77 | 0.00 | 5 | 10.4% | 0.36 | 0.86 | 15.9% | 15.4% | 12.6% | 15.4%/10.8% | 18.5 (interpolated) | pass | 0.150 (unverified) | 0.31 |
| 118 | `cfg_7af8` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, side=short, target=beyond, stop=va1.0, invalidate=on, open_dist=any | 60/77/10/13 | 160 | 15.6% | 2.9% | 0.85 | -2.4% | 307 | 1.55 | 2.9% | 79.4 | 5/5 | 1.00 | 0.48 | 0.36 | 5 | 8.6% | 0.42 | 0.75 | 15.0% | 14.0% | 15.7% | 14.2%/11.6% | 13.9 (interpolated) | pass | 0.203 (unverified) | 0.17 |
| 119 | `cfg_6adc` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, side=both, target=eod, stop=ext, invalidate=off, open_dist=near | 0/0/105/65 | 170 | 25.9% | 4.7% | 0.75 | -11.1% | 389 | 1.48 | 8.3% | 84.3 | 5/5 | 1.00 | 0.33 | 0.42 | 5 | 12.2% | 0.53 | 0.66 | 26.2% | 26.0% | 25.7% | 24.0%/19.8% | 20.0 (interpolated) | pass | 0.222 (unverified) | 0.10 |
| 120 | `cfg_7865` | timeframe=1min, profile=vol, va=0.7, accept=60m, window=120, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=near | 0/32/58/52 | 142 | 15.9% | 3.0% | 0.78 | -5.3% | 775 | 1.56 | 4.7% | 69.8 | 4/4 | 1.00 | 0.64 | 0.13 | 3 | 4.5% | 0.69 | 0.84 | 15.5% | 14.8% | 15.8% | 14.4%/10.3% | 16.0 (interpolated) | pass | 0.156 (unverified) | 0.28 |
| 121 | `cfg_94cf` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, side=both, target=far, stop=va0.5, invalidate=on, open_dist=far | 67/15/0/46 | 128 | 8.6% | 1.7% | 0.92 | -3.0% | 428 | 1.68 | 0.8% | 63.4 | 5/5 | 0.60 | 0.29 | 0.62 | 3 | 1.7% | 0.80 | 0.62 | 8.1% | 7.7% | 7.8% | 8.0%/5.8% | 10.2 (interpolated) | pass | 0.275 (unverified) | 0.68 |
| 122 | `cfg_9137` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, side=both, target=beyond, stop=va1.0, invalidate=on, open_dist=any | 98/126/21/30 | 275 | 18.6% | 3.5% | 0.82 | -4.4% | 310 | 1.36 | 5.5% | 136.4 | 5/5 | 0.80 | 0.27 | 0.55 | 4 | 8.0% | 0.57 | 0.61 | 16.2% | 15.4% | 12.4% | 15.6%/12.2% | 9.4 (interpolated) | pass | 0.204 (unverified) | -0.11 |
| 123 | `cfg_6a0e` | timeframe=1min, profile=vol, va=0.5, accept=2x30m, window=270, side=short, target=eod, stop=va1.0, invalidate=on, open_dist=any | 0/39/47/20 | 106 | 13.2% | 2.5% | 0.75 | -3.9% | 300 | 1.64 | 3.1% | 52.2 | 4/4 | 1.00 | 0.57 | 0.18 | 4 | 5.9% | 0.52 | 0.90 | 12.2% | 11.8% | 11.8% | 12.1%/9.3% | 17.8 (interpolated) | pass | 0.143 (unverified) | -0.30 |
| 124 | `cfg_e144` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=120, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 106/0/22/23 | 151 | 13.3% | 2.5% | 0.82 | -4.0% | 217 | 1.54 | 3.6% | 74.5 | 4/4 | 1.00 | 0.42 | 0.40 | 5 | 5.1% | 0.62 | 0.53 | 12.8% | 12.3% | 12.5% | 12.1%/10.0% | 14.1 (interpolated) | pass | 0.252 (unverified) | 0.40 |
| 125 | `cfg_5e93` | timeframe=1min, profile=tpo, va=0.7, accept=30m, window=120, side=both, target=far, stop=va1.0, invalidate=off, open_dist=far | 84/0/16/30 | 130 | 11.3% | 2.2% | 0.90 | -2.2% | 308 | 1.64 | 2.2% | 64.4 | 5/5 | 0.80 | 0.42 | 0.48 | 4 | 6.2% | 0.45 | 0.55 | 10.8% | 10.3% | 8.7% | 10.1%/8.5% | 12.6 (interpolated) | pass | 0.296 (unverified) | 0.31 |
| 126 | `cfg_ccde` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, side=short, target=beyond, stop=ext, invalidate=on, open_dist=any | 61/79/9/11 | 160 | 15.2% | 2.9% | 0.83 | -2.4% | 307 | 1.53 | 2.9% | 79.4 | 5/5 | 1.00 | 0.53 | 0.30 | 5 | 8.4% | 0.42 | 0.76 | 14.3% | 13.7% | 15.2% | 14.3%/10.5% | 13.7 (interpolated) | pass | 0.192 (unverified) | 0.23 |
| 127 | `cfg_4c07` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=120, side=both, target=beyond, stop=va0.5, invalidate=on, open_dist=far | 49/29/6/67 | 151 | 10.5% | 2.0% | 0.78 | -2.3% | 318 | 1.52 | 1.5% | 74.6 | 4/4 | 1.00 | 0.28 | 0.51 | 4 | 5.1% | 0.49 | 0.86 | 10.0% | 9.4% | 9.8% | 9.6%/7.0% | 10.4 (interpolated) | pass | 0.168 (unverified) | 0.29 |
| 128 | `cfg_5dd6` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, side=both, target=beyond, stop=ext, invalidate=on, open_dist=any | 99/132/20/24 | 275 | 17.4% | 3.3% | 0.77 | -4.9% | 310 | 1.33 | 5.5% | 136.3 | 5/5 | 0.80 | 0.32 | 0.45 | 4 | 7.6% | 0.57 | 0.65 | 15.7% | 14.8% | 14.6% | 15.4%/11.7% | 8.8 (interpolated) | pass | 0.175 (unverified) | -0.01 |
| 129 | `cfg_cc35` | timeframe=1min, profile=tpo, va=0.7, accept=15m, window=120, side=both, target=far, stop=va1.0, invalidate=off, open_dist=far | 94/0/15/44 | 153 | 11.2% | 2.1% | 0.80 | -2.3% | 390 | 1.49 | 2.6% | 75.7 | 4/4 | 1.00 | 0.63 | 0.18 | 5 | 6.0% | 0.46 | 0.65 | 10.4% | 9.7% | 7.5% | 10.1%/7.4% | 10.5 (interpolated) | pass | 0.217 (unverified) | 0.05 |
| 130 | `cfg_7b0e` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, side=both, target=far, stop=va0.5, invalidate=off, open_dist=far | 67/0/2/59 | 128 | 7.7% | 1.5% | 0.81 | -3.8% | 780 | 1.56 | 1.1% | 63.5 | 5/5 | 0.80 | 0.28 | 0.53 | 3 | 1.2% | 0.85 | 0.69 | 7.1% | 6.5% | 6.7% | 6.8%/5.3% | 9.3 (interpolated) | pass | 0.198 (unverified) | 0.56 |
| 131 | `cfg_9175` | timeframe=1min, profile=vol, va=0.5, accept=2x30m, window=120, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/37/63 | 100 | 13.2% | 2.5% | 0.83 | -2.5% | 188 | 1.77 | 3.2% | 49.7 | 4/4 | 1.00 | 0.66 | 0.17 | 5 | 6.1% | 0.54 | 0.89 | 13.0% | 12.1% | 8.6% | 12.1%/8.3% | 19.2 (interpolated) | pass | 0.179 (unverified) | -0.32 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 5.3% / 1.09 / 17 | -1.3% / -0.90 / 17 | 7.2% / 1.68 / 20 | 1.1% / 0.39 / 34 | 9.5% / 1.66 / 19 |
| 2 | 1.6% / 0.78 / 12 | -1.0% / -0.57 / 32 | 5.7% / 1.74 / 31 | 1.8% / 1.19 / 26 | 7.0% / 2.93 / 27 |
| 3 | 5.2% / 1.13 / 17 | -0.8% / -0.63 / 17 | 4.4% / 1.16 / 20 | 1.4% / 0.49 / 34 | 11.5% / 2.02 / 19 |
| 4 | 2.8% / 0.53 / 34 | 0.4% / 0.18 / 29 | 7.2% / 1.05 / 39 | 2.1% / 0.86 / 33 | 15.5% / 2.31 / 35 |
| 5 | 9.3% / 1.34 / 29 | 5.5% / 1.40 / 40 | 3.4% / 0.54 / 46 | 2.4% / 0.74 / 46 | 12.4% / 1.54 / 46 |
| 6 | 11.0% / 1.70 / 29 | 2.2% / 0.72 / 40 | 3.1% / 0.62 / 46 | 2.3% / 0.77 / 46 | 8.9% / 1.21 / 46 |
| 7 | 9.0% / 1.49 / 29 | -3.1% / -1.41 / 35 | 7.4% / 1.35 / 40 | 0.3% / 0.14 / 39 | 12.4% / 1.86 / 36 |
| 8 | 8.5% / 1.43 / 27 | -0.2% / -0.05 / 36 | 6.4% / 1.19 / 38 | 3.2% / 1.15 / 39 | 8.1% / 1.19 / 42 |
| 9 | 4.5% / 0.92 / 23 | -0.7% / -0.38 / 17 | 9.8% / 1.41 / 24 | 1.7% / 0.80 / 18 | 6.3% / 1.36 / 20 |
| 10 | 2.5% / 0.44 / 34 | 2.8% / 1.01 / 29 | 5.5% / 0.71 / 39 | 2.3% / 0.79 / 33 | 14.1% / 1.94 / 35 |
| 11 | 1.8% / 0.58 / 23 | 0.9% / 0.92 / 17 | 9.7% / 1.85 / 24 | -1.5% / -1.68 / 18 | 4.7% / 1.47 / 20 |
| 12 | 9.2% / 1.52 / 33 | -3.3% / -1.51 / 38 | 8.5% / 1.53 / 43 | 1.3% / 0.42 / 45 | 9.2% / 1.37 / 41 |
| 13 | 0.5% / 0.21 / 12 | -1.1% / -0.54 / 32 | 7.9% / 2.45 / 31 | 1.3% / 0.67 / 26 | 7.2% / 2.64 / 27 |
| 14 | 1.6% / 0.54 / 23 | 1.0% / 0.96 / 17 | 9.6% / 1.84 / 24 | -1.4% / -1.62 / 18 | 5.0% / 1.56 / 20 |
| 15 | 6.1% / 1.32 / 18 | 0.9% / 0.44 / 26 | 2.7% / 0.62 / 31 | 2.5% / 0.90 / 40 | 7.4% / 1.57 / 25 |
| 16 | 7.0% / 1.09 / 27 | 3.0% / 0.89 / 36 | 6.1% / 0.96 / 38 | 1.9% / 0.64 / 39 | 11.1% / 1.48 / 42 |
| 17 | 7.2% / 1.32 / 13 | 0.8% / 0.42 / 16 | 2.4% / 0.49 / 24 | 1.1% / 0.42 / 31 | 10.6% / 1.81 / 20 |
| 18 | 10.9% / 1.66 / 44 | 0.0% / 0.02 / 70 | 7.1% / 1.05 / 74 | -1.9% / -0.65 / 71 | 11.1% / 1.54 / 59 |
| 19 | 6.7% / 1.20 / 23 | 1.1% / 0.50 / 17 | 8.5% / 1.16 / 24 | 1.2% / 0.55 / 18 | 6.4% / 1.27 / 20 |
| 20 | 12.8% / 1.83 / 41 | 2.8% / 0.75 / 65 | 4.4% / 0.79 / 65 | 1.2% / 0.38 / 62 | 6.7% / 0.95 / 58 |
| 21 | 3.5% / 0.70 / 24 | -0.1% / -0.04 / 37 | 2.4% / 0.50 / 39 | -1.6% / -0.60 / 48 | 15.6% / 2.38 / 30 |
| 22 | 6.1% / 1.21 / 15 | 0.7% / 0.33 / 17 | 2.6% / 0.51 / 28 | 0.6% / 0.24 / 33 | 9.6% / 1.71 / 21 |
| 23 | 4.8% / 1.23 / 24 | -2.5% / -1.75 / 39 | 1.4% / 0.39 / 39 | -0.3% / -0.15 / 37 | 15.2% / 2.28 / 30 |
| 24 | 5.0% / 1.05 / 27 | 0.6% / 0.25 / 38 | 4.4% / 0.76 / 46 | 1.1% / 0.34 / 52 | 10.8% / 1.68 / 31 |
| 25 | 1.4% / 0.47 / 25 | 0.4% / 0.29 / 28 | 7.3% / 1.26 / 33 | 0.6% / 0.29 / 38 | 6.9% / 1.80 / 34 |
| 26 | 4.7% / 0.92 / 27 | 2.0% / 0.76 / 36 | 2.3% / 0.43 / 45 | -2.5% / -0.95 / 46 | 14.2% / 2.23 / 33 |
| 27 | 10.6% / 1.66 / 39 | 0.6% / 0.18 / 62 | 8.2% / 1.17 / 66 | -1.2% / -0.42 / 60 | 8.7% / 1.20 / 53 |
| 28 | 6.7% / 1.05 / 48 | 0.8% / 0.26 / 68 | 9.6% / 1.37 / 74 | -0.1% / -0.03 / 72 | 9.7% / 1.30 / 65 |
| 29 | 2.2% / 0.77 / 19 | 0.3% / 0.24 / 21 | 6.4% / 1.16 / 26 | 1.3% / 0.69 / 27 | 7.2% / 1.96 / 27 |
| 30 | 10.1% / 1.79 / 26 | -1.4% / -0.74 / 30 | 4.8% / 1.12 / 30 | 0.7% / 0.27 / 37 | 6.8% / 1.30 / 33 |
| 31 | 4.0% / 0.86 / 25 | 1.5% / 0.61 / 28 | 6.1% / 1.01 / 33 | 0.6% / 0.29 / 38 | 8.1% / 1.68 / 34 |
| 32 | 2.1% / 0.52 / 23 | 0.9% / 0.47 / 32 | 6.5% / 1.03 / 37 | 4.3% / 1.33 / 36 | 5.6% / 1.34 / 26 |
| 33 | 4.1% / 0.88 / 16 | -0.0% / 0.00 / 17 | 7.0% / 1.14 / 25 | 5.0% / 1.62 / 24 | 2.4% / 0.72 / 18 |
| 34 | 2.5% / 0.49 / 31 | -0.2% / -0.10 / 28 | 10.3% / 1.68 / 38 | 2.2% / 0.75 / 42 | 8.5% / 1.30 / 34 |
| 35 | 4.8% / 1.25 / 24 | -3.5% / -2.19 / 39 | 3.2% / 0.69 / 39 | 0.0% / 0.02 / 37 | 14.7% / 2.21 / 30 |
| 36 | 5.6% / 1.29 / 12 | 2.7% / 1.03 / 32 | 3.5% / 0.89 / 31 | -1.1% / -0.72 / 26 | 6.2% / 1.45 / 27 |
| 37 | 9.3% / 1.95 / 19 | 2.5% / 0.93 / 37 | 2.4% / 0.60 / 37 | -1.8% / -1.34 / 29 | 6.0% / 1.39 / 29 |
| 38 | 7.2% / 1.35 / 23 | -0.7% / -0.32 / 39 | 0.7% / 0.16 / 42 | -0.6% / -0.20 / 50 | 14.7% / 2.17 / 31 |
| 39 | 2.9% / 0.61 / 23 | 0.5% / 0.21 / 32 | 7.7% / 1.17 / 37 | 3.9% / 1.22 / 36 | 4.2% / 1.02 / 26 |
| 40 | 3.8% / 0.76 / 30 | 2.2% / 0.97 / 21 | 6.3% / 0.86 / 33 | 0.9% / 0.45 / 31 | 13.1% / 1.97 / 29 |
| 41 | 3.4% / 0.69 / 32 | -1.1% / -0.46 / 43 | 7.2% / 1.01 / 46 | 2.5% / 0.85 / 45 | 9.9% / 1.79 / 36 |
| 42 | 2.5% / 0.49 / 29 | 1.0% / 0.45 / 19 | 5.5% / 0.92 / 31 | 0.7% / 0.42 / 26 | 9.5% / 1.69 / 34 |
| 43 | 1.1% / 0.35 / 34 | 1.5% / 1.00 / 29 | 6.3% / 1.18 / 39 | -1.4% / -0.91 / 33 | 9.8% / 2.06 / 35 |
| 44 | 2.7% / 0.71 / 20 | 1.5% / 0.78 / 28 | 6.1% / 1.03 / 28 | 1.4% / 0.60 / 26 | 5.2% / 1.27 / 23 |
| 45 | 14.0% / 1.98 / 41 | 4.0% / 1.06 / 65 | 3.0% / 0.52 / 65 | 0.3% / 0.12 / 62 | 7.2% / 0.95 / 58 |
| 46 | 9.5% / 1.70 / 26 | -1.7% / -0.87 / 30 | 4.6% / 1.05 / 30 | 0.5% / 0.20 / 37 | 6.8% / 1.28 / 33 |
| 47 | 10.5% / 1.63 / 52 | -0.8% / -0.18 / 73 | 9.8% / 1.30 / 79 | -0.1% / -0.01 / 74 | 7.0% / 0.94 / 67 |
| 48 | 1.6% / 0.43 / 21 | 2.2% / 0.95 / 30 | 0.0% / 0.03 / 29 | 2.3% / 1.20 / 28 | 12.5% / 2.08 / 24 |
| 49 | 4.2% / 0.85 / 22 | -0.6% / -0.23 / 31 | 8.6% / 1.29 / 36 | 2.1% / 0.68 / 32 | 4.1% / 1.06 / 20 |
| 50 | 1.2% / 0.55 / 19 | 0.5% / 0.28 / 37 | 2.4% / 0.65 / 37 | 2.0% / 1.25 / 29 | 7.2% / 2.54 / 29 |
| 51 | 6.2% / 1.29 / 22 | 0.1% / 0.05 / 33 | 4.2% / 0.91 / 29 | -2.0% / -1.12 / 35 | 8.9% / 1.59 / 29 |
| 52 | 10.4% / 1.61 / 52 | -0.7% / -0.21 / 73 | 12.0% / 1.62 / 79 | -1.6% / -0.48 / 74 | 9.4% / 1.30 / 67 |
| 53 | 4.3% / 0.84 / 23 | 1.2% / 0.56 / 26 | 1.1% / 0.28 / 31 | 3.1% / 1.21 / 30 | 7.5% / 1.71 / 20 |
| 54 | 6.0% / 1.27 / 13 | -0.2% / -0.13 / 16 | 2.8% / 0.73 / 24 | 1.7% / 0.71 / 31 | 6.5% / 1.21 / 20 |
| 55 | 4.9% / 1.15 / 18 | 0.7% / 0.32 / 26 | 2.2% / 0.50 / 31 | 3.2% / 1.11 / 40 | 7.0% / 1.45 / 25 |
| 56 | 4.1% / 0.80 / 22 | 0.3% / 0.13 / 31 | 4.9% / 0.74 / 36 | 5.4% / 1.47 / 33 | 4.7% / 1.15 / 24 |
| 57 | 3.6% / 0.76 / 20 | 1.1% / 0.43 / 28 | 7.0% / 1.12 / 28 | 1.3% / 0.54 / 26 | 3.9% / 0.97 / 23 |
| 58 | 3.7% / 0.93 / 24 | 1.3% / 0.59 / 39 | -2.9% / -0.66 / 39 | 1.7% / 0.68 / 37 | 14.5% / 2.14 / 30 |
| 59 | 2.4% / 0.70 / 21 | -0.8% / -0.52 / 30 | 3.2% / 0.87 / 29 | -1.6% / -1.31 / 28 | 12.8% / 2.19 / 24 |
| 60 | 1.8% / 0.56 / 30 | 0.6% / 0.56 / 21 | 6.8% / 1.23 / 33 | -0.8% / -0.54 / 31 | 8.9% / 2.01 / 29 |
| 61 | 3.0% / 0.79 / 16 | -0.2% / -0.18 / 17 | 5.9% / 1.00 / 25 | 4.5% / 1.48 / 24 | 2.9% / 0.81 / 18 |
| 62 | 9.3% / 1.54 / 25 | -0.3% / -0.12 / 33 | 10.0% / 1.29 / 39 | 3.6% / 1.14 / 36 | 1.9% / 0.35 / 35 |
| 63 | 6.0% / 0.89 / 29 | 3.0% / 0.84 / 40 | 4.2% / 0.74 / 46 | 3.6% / 1.10 / 46 | 8.2% / 1.08 / 46 |
| 64 | 11.1% / 1.69 / 49 | -0.6% / -0.16 / 73 | 4.8% / 0.79 / 73 | -1.0% / -0.35 / 69 | 10.0% / 1.33 / 69 |
| 65 | 6.2% / 1.27 / 22 | 1.2% / 0.53 / 33 | 2.2% / 0.46 / 29 | 1.0% / 0.47 / 35 | 7.2% / 1.22 / 29 |
| 66 | -0.1% / -0.04 / 16 | 0.0% / 0.03 / 23 | 7.3% / 2.13 / 33 | -0.3% / -0.23 / 28 | 3.1% / 1.30 / 22 |
| 67 | 6.3% / 1.22 / 22 | -1.8% / -0.95 / 31 | 7.5% / 1.19 / 36 | 1.9% / 0.62 / 32 | 3.6% / 0.94 / 20 |
| 68 | 5.1% / 0.91 / 25 | 1.8% / 0.66 / 28 | 4.2% / 0.59 / 33 | 1.5% / 0.59 / 38 | 8.2% / 1.50 / 34 |
| 69 | 4.7% / 1.08 / 21 | 0.8% / 0.33 / 25 | 4.2% / 0.78 / 26 | 3.2% / 1.49 / 27 | 2.1% / 0.61 / 22 |
| 70 | 3.9% / 0.78 / 27 | -1.6% / -0.86 / 33 | 7.3% / 1.08 / 37 | 1.5% / 0.65 / 32 | 10.6% / 1.94 / 31 |
| 71 | 5.5% / 0.98 / 44 | 1.4% / 0.45 / 56 | 5.6% / 0.70 / 60 | 3.9% / 1.31 / 56 | 9.2% / 1.23 / 59 |
| 72 | 3.3% / 1.33 / 22 | -0.7% / -0.28 / 31 | 9.8% / 1.70 / 34 | 1.8% / 0.90 / 21 | 1.5% / 0.32 / 32 |
| 73 | 6.8% / 1.21 / 19 | -0.8% / -0.36 / 27 | 4.3% / 0.88 / 25 | 2.2% / 0.83 / 28 | 6.6% / 1.27 / 24 |
| 74 | 1.9% / 0.98 / 12 | 0.3% / 0.19 / 32 | 0.9% / 0.34 / 31 | 0.8% / 0.62 / 26 | 6.6% / 2.86 / 27 |
| 75 | 3.5% / 0.73 / 29 | 1.5% / 0.54 / 40 | 8.2% / 1.36 / 46 | -1.2% / -0.36 / 46 | 10.1% / 1.42 / 46 |
| 76 | 6.0% / 1.16 / 19 | 0.8% / 0.39 / 18 | 7.5% / 0.96 / 28 | 5.3% / 1.45 / 28 | 0.3% / 0.09 / 18 |
| 77 | 3.2% / 0.56 / 32 | 0.6% / 0.24 / 37 | 2.4% / 0.32 / 42 | 6.9% / 1.91 / 39 | 10.9% / 1.73 / 33 |
| 78 | 2.0% / 0.37 / 32 | -0.3% / -0.09 / 43 | 8.4% / 1.03 / 46 | 2.9% / 0.89 / 45 | 7.9% / 1.33 / 36 |
| 79 | 8.5% / 1.50 / 20 | -0.3% / -0.12 / 35 | -0.5% / -0.11 / 41 | 1.9% / 0.66 / 44 | 10.8% / 1.61 / 29 |
| 80 | 6.2% / 1.17 / 22 | 0.2% / 0.08 / 31 | 9.0% / 1.05 / 36 | 3.4% / 0.90 / 33 | 2.5% / 0.53 / 24 |
| 81 | 9.9% / 1.47 / 49 | 2.3% / 0.66 / 73 | 4.1% / 0.67 / 73 | 0.1% / 0.05 / 69 | 7.9% / 0.96 / 69 |
| 82 | -0.7% / -0.18 / 18 | 1.4% / 0.58 / 28 | 0.2% / 0.06 / 33 | 5.5% / 1.68 / 31 | 9.4% / 1.92 / 23 |
| 83 | 4.0% / 0.88 / 29 | 1.7% / 0.67 / 40 | 5.4% / 0.92 / 46 | -0.2% / -0.05 / 46 | 10.1% / 1.50 / 46 |
| 84 | 2.2% / 0.73 / 12 | 0.5% / 0.26 / 23 | -2.2% / -0.54 / 29 | 2.6% / 1.25 / 25 | 11.7% / 2.25 / 19 |
| 85 | 9.7% / 1.21 / 41 | 4.3% / 0.86 / 65 | 4.6% / 0.60 / 65 | 0.0% / 0.02 / 62 | 9.4% / 1.09 / 58 |
| 86 | 4.9% / 0.75 / 48 | 0.0% / 0.02 / 68 | 8.6% / 1.17 / 74 | 2.3% / 0.60 / 72 | 9.1% / 1.14 / 65 |
| 87 | 2.7% / 0.95 / 12 | -2.3% / -4.35 / 23 | 0.9% / 0.28 / 29 | 0.3% / 0.21 / 25 | 12.2% / 2.40 / 19 |
| 88 | 4.8% / 1.37 / 27 | -1.3% / -0.78 / 35 | 7.6% / 1.49 / 38 | 0.5% / 0.27 / 39 | 6.1% / 1.09 / 42 |
| 89 | 9.5% / 1.59 / 25 | -2.5% / -1.51 / 33 | 9.9% / 1.41 / 39 | 2.8% / 0.90 / 36 | 1.2% / 0.24 / 35 |
| 90 | 8.0% / 1.33 / 36 | 3.6% / 1.12 / 47 | 8.1% / 1.02 / 48 | -0.3% / -0.08 / 41 | 1.5% / 0.27 / 45 |
| 91 | 1.6% / 0.33 / 31 | 0.5% / 0.25 / 28 | 9.3% / 1.48 / 38 | 2.0% / 0.68 / 42 | 8.1% / 1.12 / 34 |
| 92 | 5.7% / 1.01 / 44 | 2.3% / 0.71 / 56 | 4.8% / 0.61 / 60 | 3.7% / 1.24 / 56 | 8.7% / 1.15 / 59 |
| 93 | 4.9% / 0.93 / 35 | 5.6% / 1.97 / 26 | -4.0% / -0.68 / 38 | 2.0% / 0.90 / 36 | 11.3% / 1.75 / 35 |
| 94 | 5.0% / 1.44 / 27 | -1.6% / -0.87 / 35 | 7.5% / 1.46 / 38 | 0.6% / 0.28 / 39 | 5.6% / 0.98 / 42 |
| 95 | 3.6% / 0.68 / 41 | 0.0% / 0.03 / 49 | 4.4% / 0.64 / 64 | 0.9% / 0.32 / 61 | 11.8% / 1.69 / 70 |
| 96 | 1.9% / 0.98 / 12 | 0.1% / 0.06 / 32 | 0.7% / 0.27 / 31 | 0.3% / 0.23 / 26 | 6.9% / 3.06 / 27 |
| 97 | 3.2% / 0.75 / 22 | 1.1% / 0.58 / 31 | 3.0% / 0.50 / 36 | 5.2% / 1.45 / 33 | 4.8% / 1.16 / 24 |
| 98 | 4.7% / 0.92 / 32 | -0.5% / -0.26 / 37 | -0.9% / -0.16 / 42 | 5.9% / 1.92 / 39 | 10.0% / 1.80 / 33 |
| 99 | 7.4% / 1.44 / 27 | -0.9% / -0.40 / 36 | 4.7% / 0.96 / 38 | 1.3% / 0.58 / 39 | 5.0% / 0.84 / 42 |
| 100 | 4.0% / 0.82 / 21 | 1.1% / 0.54 / 28 | 3.1% / 0.55 / 32 | 3.3% / 1.16 / 30 | 3.7% / 1.00 / 22 |
| 101 | 1.7% / 0.50 / 27 | -1.3% / -0.82 / 39 | 6.1% / 1.32 / 43 | -2.5% / -1.66 / 38 | 10.7% / 1.82 / 32 |
| 102 | 5.6% / 1.31 / 8 | -0.9% / -0.47 / 23 | 4.9% / 1.06 / 32 | -1.4% / -1.30 / 25 | 5.0% / 1.39 / 18 |
| 103 | 3.4% / 0.54 / 44 | -0.0% / 0.02 / 56 | 4.7% / 0.54 / 60 | 4.5% / 1.30 / 56 | 14.5% / 1.70 / 59 |
| 104 | 7.7% / 1.04 / 41 | 3.7% / 0.86 / 65 | 3.3% / 0.51 / 65 | 2.3% / 0.68 / 62 | 6.7% / 0.85 / 58 |
| 105 | 5.3% / 0.85 / 53 | -0.4% / -0.11 / 74 | 4.5% / 0.60 / 79 | 2.2% / 0.66 / 73 | 11.8% / 1.57 / 73 |
| 106 | 11.9% / 1.94 / 31 | 2.7% / 0.84 / 42 | 0.4% / 0.10 / 43 | 1.3% / 0.56 / 38 | 6.5% / 0.93 / 50 |
| 107 | 4.2% / 1.02 / 20 | 0.8% / 0.41 / 15 | 5.1% / 1.13 / 19 | 1.9% / 0.76 / 28 | 1.7% / 0.53 / 20 |
| 108 | 4.9% / 0.84 / 44 | -1.1% / -0.40 / 56 | 3.4% / 0.48 / 60 | 2.1% / 0.77 / 56 | 13.4% / 1.88 / 59 |
| 109 | 2.4% / 0.66 / 16 | -2.1% / -3.64 / 23 | 5.2% / 1.14 / 33 | -0.9% / -0.69 / 28 | 7.9% / 1.93 / 22 |
| 110 | -0.3% / -0.11 / 16 | -0.2% / -0.15 / 23 | 5.9% / 1.65 / 33 | 0.3% / 0.27 / 28 | 3.5% / 1.47 / 22 |
| 111 | 6.8% / 1.30 / 27 | -1.6% / -0.72 / 36 | 5.2% / 1.07 / 38 | 1.3% / 0.56 / 39 | 4.8% / 0.83 / 42 |
| 112 | 6.7% / 1.57 / 20 | 0.6% / 0.27 / 23 | -0.3% / -0.07 / 24 | 1.9% / 1.40 / 20 | 4.7% / 1.20 / 19 |
| 113 | 3.6% / 1.23 / 12 | -0.0% / 0.00 / 32 | 3.3% / 1.10 / 31 | -1.2% / -1.07 / 26 | 3.8% / 1.34 / 27 |
| 114 | 2.1% / 1.53 / 20 | 0.3% / 0.48 / 15 | 3.1% / 1.58 / 19 | -0.1% / -0.07 / 28 | -0.3% / -0.17 / 20 |
| 115 | 1.2% / 0.54 / 8 | -1.0% / -0.64 / 23 | 6.5% / 1.75 / 32 | -1.4% / -0.82 / 25 | 4.7% / 2.81 / 18 |
| 116 | 4.4% / 0.83 / 31 | -1.1% / -0.46 / 35 | 1.6% / 0.27 / 46 | 2.5% / 0.98 / 46 | 11.9% / 1.96 / 48 |
| 117 | 3.2% / 0.68 / 20 | 1.9% / 0.84 / 26 | 3.5% / 0.61 / 26 | 1.5% / 0.79 / 29 | 5.3% / 1.42 / 24 |
| 118 | 1.2% / 0.37 / 27 | 0.9% / 0.68 / 33 | 6.4% / 1.18 / 37 | 1.4% / 0.62 / 32 | 5.0% / 1.24 / 31 |
| 119 | 5.0% / 0.91 / 34 | 3.7% / 1.27 / 29 | 0.8% / 0.13 / 39 | 2.3% / 0.78 / 33 | 12.2% / 1.62 / 35 |
| 120 | 11.0% / 1.83 / 23 | -3.2% / -2.03 / 30 | 1.5% / 0.41 / 27 | -0.9% / -0.47 / 32 | 7.3% / 1.52 / 30 |
| 121 | 1.8% / 0.92 / 12 | -0.3% / -0.21 / 32 | 0.4% / 0.17 / 31 | -0.1% / -0.10 / 26 | 6.7% / 3.05 / 27 |
| 122 | 1.3% / 0.39 / 44 | -0.1% / -0.06 / 56 | 4.0% / 0.69 / 60 | 2.6% / 0.97 / 56 | 9.9% / 1.67 / 59 |
| 123 | 6.9% / 1.61 / 20 | 0.2% / 0.12 / 23 | -0.3% / -0.06 / 24 | 1.8% / 1.23 / 20 | 4.2% / 0.99 / 19 |
| 124 | 0.6% / 0.27 / 19 | 0.9% / 0.42 / 37 | 3.2% / 0.67 / 37 | 0.3% / 0.13 / 29 | 7.9% / 2.47 / 29 |
| 125 | 0.9% / 0.69 / 14 | -0.0% / -0.01 / 33 | 4.6% / 1.31 / 33 | 0.7% / 0.58 / 22 | 4.7% / 1.41 / 28 |
| 126 | 1.2% / 0.39 / 27 | 0.7% / 0.47 / 33 | 6.3% / 1.18 / 37 | 1.5% / 0.66 / 32 | 4.9% / 1.22 / 31 |
| 127 | 5.1% / 1.66 / 19 | 0.6% / 0.35 / 37 | 1.4% / 0.45 / 37 | -1.7% / -1.40 / 29 | 4.8% / 1.53 / 29 |
| 128 | 1.4% / 0.41 / 44 | -0.3% / -0.13 / 56 | 3.6% / 0.62 / 60 | 2.7% / 1.00 / 56 | 9.2% / 1.58 / 59 |
| 129 | 1.6% / 1.11 / 17 | 0.1% / 0.07 / 40 | 4.1% / 1.12 / 36 | 0.2% / 0.11 / 30 | 4.8% / 1.24 / 30 |
| 130 | 1.9% / 0.98 / 12 | -0.9% / -0.64 / 32 | -0.2% / -0.08 / 31 | 0.4% / 0.38 / 26 | 6.4% / 2.88 / 27 |
| 131 | 3.6% / 1.04 / 15 | 0.2% / 0.08 / 25 | 1.0% / 0.39 / 19 | 1.3% / 0.92 / 18 | 6.7% / 1.45 / 23 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_6127` | 9 | 0.81 | 0.69/0.78 | 0.36/0.48 |
| 1 | `cfg_d1d0` | 7 | 0.90 | 0.88/0.90 | 0.62/0.72 |
| 2 | `cfg_0184` | 10 | 0.82 | 0.87/0.91 | 0.60/0.69 |
| 3 | `cfg_a4ff` | 3 | 0.87 | 0.93/0.94 | 0.68/0.73 |
| 4 | `cfg_01c4` | 1 | n/a | n/a/n/a | n/a/n/a |
| 5 | `cfg_7a26` | 17 | 0.87 | 0.83/0.87 | 0.43/0.57 |
| 6 | `cfg_047e` | 2 | 0.90 | 0.92/0.92 | 0.75/0.75 |
| 7 | `cfg_a841` | 8 | 0.84 | 0.88/0.91 | 0.66/0.73 |
| 8 | `cfg_2575` | 5 | 0.87 | 0.88/0.96 | 0.65/0.85 |
| 9 | `cfg_8be5` | 3 | 0.92 | 0.92/0.93 | 0.69/0.73 |
| 10 | `cfg_9e88` | 5 | 0.86 | 0.90/0.92 | 0.70/0.82 |
| 11 | `cfg_fcf9` | 5 | 0.86 | 0.89/0.92 | 0.71/0.79 |
| 12 | `cfg_3b82` | 3 | 0.88 | 0.94/0.95 | 0.88/0.89 |
| 13 | `cfg_db54` | 10 | 0.81 | 0.84/0.94 | 0.54/0.74 |
| 14 | `cfg_0ed8` | 4 | 0.83 | 0.81/0.86 | 0.56/0.75 |
| 15 | `cfg_0f99` | 1 | n/a | n/a/n/a | n/a/n/a |
| 16 | `cfg_c689` | 9 | 0.85 | 0.90/0.92 | 0.63/0.75 |
| 17 | `cfg_10f7` | 3 | 0.91 | 0.92/0.93 | 0.77/0.81 |
| 18 | `cfg_6527` | 4 | 0.93 | 0.95/0.96 | 0.84/0.86 |
| 19 | `cfg_84a2` | 2 | 0.92 | 0.94/0.94 | 0.75/0.75 |
| 20 | `cfg_de60` | 5 | 0.82 | 0.73/0.86 | 0.48/0.67 |
| 21 | `cfg_5bad` | 8 | 0.85 | 0.84/0.95 | 0.52/0.78 |
| 22 | `cfg_a546` | 15 | 0.81 | 0.83/0.91 | 0.59/0.80 |
| 23 | `cfg_5f99` | 12 | 0.85 | 0.80/0.88 | 0.49/0.73 |
| 24 | `cfg_1bbd` | 2 | 0.97 | 0.95/0.95 | 0.80/0.80 |
| 25 | `cfg_6f14` | 9 | 0.86 | 0.88/0.93 | 0.58/0.71 |
| 26 | `cfg_d60d` | 3 | 0.91 | 0.94/0.97 | 0.82/0.85 |
| 27 | `cfg_451c` | 3 | 0.86 | 0.93/0.95 | 0.84/0.88 |
| 28 | `cfg_925e` | 4 | 0.80 | 0.79/0.97 | 0.63/0.78 |
| 29 | `cfg_21fc` | 1 | n/a | n/a/n/a | n/a/n/a |
| 30 | `cfg_f903` | 8 | 0.89 | 0.89/0.92 | 0.69/0.73 |
| 31 | `cfg_de3f` | 5 | 0.85 | 0.83/0.91 | 0.66/0.69 |
| 32 | `cfg_bc0d` | 4 | 0.81 | 0.87/0.89 | 0.60/0.71 |
| 33 | `cfg_588e` | 2 | 0.95 | 0.94/0.94 | 0.87/0.87 |
| 34 | `cfg_35c6` | 15 | 0.83 | 0.74/0.92 | 0.44/0.73 |
| 35 | `cfg_db07` | 5 | 0.89 | 0.90/0.93 | 0.54/0.66 |
| 36 | `cfg_fdc3` | 8 | 0.82 | 0.88/0.94 | 0.71/0.78 |
| 37 | `cfg_32f9` | 2 | 0.90 | 0.88/0.88 | 0.70/0.70 |
| 38 | `cfg_68a5` | 6 | 0.84 | 0.85/0.93 | 0.49/0.68 |
| 39 | `cfg_c545` | 7 | 0.85 | 0.81/0.91 | 0.44/0.70 |
| 40 | `cfg_3d4f` | 7 | 0.83 | 0.78/0.93 | 0.40/0.69 |
| 41 | `cfg_4fbf` | 5 | 0.83 | 0.81/0.89 | 0.64/0.73 |
| 42 | `cfg_7c0c` | 9 | 0.87 | 0.90/0.93 | 0.63/0.79 |
| 43 | `cfg_4057` | 2 | 0.95 | 0.96/0.96 | 0.75/0.75 |
| 44 | `cfg_ea1f` | 6 | 0.82 | 0.85/0.93 | 0.62/0.82 |
| 45 | `cfg_4b3e` | 6 | 0.85 | 0.84/0.96 | 0.63/0.73 |
| 46 | `cfg_6ba4` | 3 | 0.95 | 0.95/0.96 | 0.80/0.80 |
| 47 | `cfg_da93` | 5 | 0.83 | 0.88/0.95 | 0.70/0.78 |
| 48 | `cfg_501e` | 2 | 0.87 | 0.87/0.87 | 0.63/0.63 |
| 49 | `cfg_6655` | 5 | 0.87 | 0.82/0.87 | 0.61/0.71 |
| 50 | `cfg_5b21` | 2 | 0.90 | 0.91/0.91 | 0.75/0.75 |
| 51 | `cfg_9137` | 2 | 0.99 | 0.99/0.99 | 0.98/0.98 |
| 52 | `cfg_5e93` | 2 | 0.88 | 0.92/0.92 | 0.79/0.79 |
| 53 | `cfg_6c50` | 3 | 0.89 | 0.88/0.90 | 0.68/0.71 |
| 54 | `cfg_7865` | 1 | n/a | n/a/n/a | n/a/n/a |
| 55 | `cfg_7af8` | 2 | 1.00 | 1.00/1.00 | 0.98/0.98 |
| 56 | `cfg_94cf` | 3 | 0.89 | 0.90/0.94 | 0.55/0.64 |
| 57 | `cfg_834b` | 1 | n/a | n/a/n/a | n/a/n/a |
| 58 | `cfg_9236` | 5 | 0.86 | 0.93/0.95 | 0.74/0.84 |
| 59 | `cfg_8dd4` | 1 | n/a | n/a/n/a | n/a/n/a |
| 60 | `cfg_9175` | 1 | n/a | n/a/n/a | n/a/n/a |
| 61 | `cfg_a1a8` | 1 | n/a | n/a/n/a | n/a/n/a |
| 62 | `cfg_f04f` | 5 | 0.86 | 0.90/0.91 | 0.54/0.60 |
| 63 | `cfg_aeb6` | 1 | n/a | n/a/n/a | n/a/n/a |
| 64 | `cfg_b7fc` | 2 | 0.87 | 0.79/0.79 | 0.54/0.54 |
| 65 | `cfg_c612` | 1 | n/a | n/a/n/a | n/a/n/a |
| 66 | `cfg_c769` | 2 | 0.84 | 0.77/0.77 | 0.56/0.56 |
| 67 | `cfg_c936` | 1 | n/a | n/a/n/a | n/a/n/a |
| 68 | `cfg_efd2` | 2 | 0.83 | 0.91/0.91 | 0.81/0.81 |
| 69 | `cfg_e144` | 1 | n/a | n/a/n/a | n/a/n/a |
| 70 | `cfg_f110` | 1 | n/a | n/a/n/a | n/a/n/a |
| 71 | `cfg_f569` | 1 | n/a | n/a/n/a | n/a/n/a |
| 72 | `cfg_f6e2` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 5.419e-04 over 15552 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 663.0, participation ratio 19.1, 95%-variance components 168 (rank bound T = 1259); raw grid 15552; raw + known prior 181620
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
