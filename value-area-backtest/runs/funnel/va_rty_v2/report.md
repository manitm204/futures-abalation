# Screening funnel -- va_rty_v2 (development stages only)

- Code: `d12db1b0bc1b` (dirty working tree: True, diff sha256 `9ccfb81c90f7`)
- Config: `configs/funnel/va_funnel_rty_v2.yaml` sha256 `cc7dbf2d3ee7a732`; seed 2026121107
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'ES': '2026-10-16', 'RTY': '2026-10-16'}
- Frozen manifest sha256: `e94b9a409832f11a` (67 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- Value-area v1 (5,184 configs) was scored on RTY 2023-2024 and those results shaped this v2 grid. No config of this value-area engine has been scored on RTY futures. RTY 2023-2024 gated many other families (mean reversion, Bollinger fades and breakouts, the BB-inside-KC squeeze, noise band, Donchian, MA crossover, Fibonacci and more) and the researcher has read those results. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No metrics of this value-area engine have been computed on RTY 2025+. Other families were scored there, so the researcher has seen how that period treated intraday trading.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 5184 | 5184 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 5184 | 5184 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 5184 | 3264 | 1920 | 0 |  | 0 | 62.96 | 62.96 |  |
| 3 performance & risk | hard_gate | 3264 | 100 | 3164 | 0 |  | 0 | 1.93 | 3.06 |  |
| 4 parameter stability | hard_gate | 100 | 100 | 0 | 0 |  | 0 | 1.93 | 100.00 |  |
| 5 time stability | hard_gate | 100 | 100 | 0 | 0 |  | 98 | 1.93 | 100.00 |  |
| 6 deduplication | dedup | 100 | 67 |  |  | 33 |  | 1.29 | 67.00 | best 2 per cluster |
| 7 execution stress | hard_gate | 67 | 67 | 0 | 0 |  | 0 | 1.29 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 67 |  |  |  |  |  |  |  | diagnostic only: unverified: 67 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 1920 |
| s2:hard_reject:years_with_>=10_trades | 824 |
| s3:hard_reject:net_return | 1643 |
| s3:hard_reject:sharpe | 3164 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | target/invalidate/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_a2c9` | timeframe=1min, profile=range, va=0.7, accept=5m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=near | 65/0/23/45 | 133 | 19.0% | 3.5% | 1.07 | -3.2% | 297 | 1.74 | 2.7% | 59.7 | 5/5 | 1.00 | 0.74 | 0.33 | 4 | 11.8% | 0.38 | 0.51 | 17.7% | 16.2% | 17.7% | 17.2%/14.2% | 8.8 (interpolated) | pass | 0.302 (unverified) | 0.57 |
| 2 | `cfg_78bc` | timeframe=1min, profile=range, va=0.6, accept=1m, window=120, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=near | 43/0/9/73 | 125 | 20.7% | 3.8% | 1.04 | -3.6% | 335 | 1.83 | 2.3% | 56.3 | 4/4 | 0.75 | 0.79 | 0.25 | 5 | 9.7% | 0.48 | 0.65 | 19.6% | 18.1% | 17.3% | 19.0%/15.0% | 10.2 (interpolated) | pass | 0.245 (unverified) | 0.23 |
| 3 | `cfg_44eb` | timeframe=1min, profile=range, va=0.7, accept=5m, window=120, side=short, target=far, stop=va0.5, invalidate=off, open_dist=near | 60/0/10/57 | 127 | 19.1% | 3.6% | 1.09 | -5.6% | 334 | 1.79 | 2.1% | 57.0 | 5/5 | 1.00 | 0.74 | 0.35 | 4 | 10.6% | 0.45 | 0.53 | 17.9% | 16.9% | 19.0% | 17.6%/14.6% | 9.3 (interpolated) | pass | 0.314 (unverified) | 0.31 |
| 4 | `cfg_4097` | timeframe=1min, profile=vol, va=0.7, accept=1m, window=120, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=near | 37/0/30/74 | 141 | 24.2% | 4.4% | 0.99 | -3.2% | 301 | 1.70 | 3.8% | 63.4 | 4/4 | 1.00 | 0.74 | 0.25 | 4 | 9.4% | 0.56 | 0.61 | 23.1% | 21.4% | 20.4% | 21.4%/17.0% | 10.3 (interpolated) | pass | 0.235 (unverified) | 0.21 |
| 5 | `cfg_c377` | timeframe=1min, profile=range, va=0.7, accept=5m, window=120, side=short, target=beyond, stop=ext, invalidate=off, open_dist=near | 40/0/36/51 | 127 | 20.9% | 3.9% | 0.93 | -3.2% | 256 | 1.70 | 4.1% | 57.3 | 5/5 | 1.00 | 0.71 | 0.22 | 5 | 12.1% | 0.39 | 0.70 | 19.7% | 18.6% | 19.6% | 18.8%/14.6% | 10.1 (interpolated) | pass | 0.165 (unverified) | 0.12 |
| 6 | `cfg_628e` | timeframe=1min, profile=vol, va=0.5, accept=1m, window=270, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=near | 40/0/9/65 | 114 | 18.9% | 3.5% | 0.96 | -2.0% | 213 | 1.88 | 1.7% | 51.3 | 3/3 | 1.00 | 0.70 | 0.26 | 5 | 11.1% | 0.38 | 0.79 | 18.0% | 16.6% | 17.6% | 18.0%/13.7% | 9.8 (interpolated) | pass | 0.186 (unverified) | -0.17 |
| 7 | `cfg_46fe` | timeframe=1min, profile=vol, va=0.5, accept=1m, window=120, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=near | 40/0/9/63 | 112 | 19.6% | 3.6% | 1.00 | -1.9% | 213 | 1.93 | 1.6% | 50.3 | 3/3 | 1.00 | 0.76 | 0.24 | 5 | 11.7% | 0.37 | 0.76 | 18.5% | 17.6% | 17.0% | 17.9%/13.2% | 10.2 (interpolated) | pass | 0.211 (unverified) | -0.15 |
| 8 | `cfg_688b` | timeframe=1min, profile=range, va=0.6, accept=1m, window=120, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=near | 0/0/47/78 | 125 | 25.4% | 4.6% | 1.04 | -3.8% | 168 | 1.86 | 4.6% | 56.2 | 4/4 | 1.00 | 0.67 | 0.37 | 5 | 18.7% | 0.26 | 0.67 | 23.9% | 22.8% | 19.2% | 23.4%/17.4% | 11.7 (interpolated) | pass | 0.258 (unverified) | 0.22 |
| 9 | `cfg_152a` | timeframe=1min, profile=range, va=0.6, accept=1m, window=270, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=near | 44/0/11/75 | 130 | 20.6% | 3.8% | 1.02 | -3.8% | 335 | 1.78 | 2.4% | 58.8 | 4/4 | 0.75 | 0.72 | 0.30 | 5 | 10.0% | 0.47 | 0.65 | 19.6% | 18.0% | 17.1% | 18.8%/14.4% | 9.8 (interpolated) | pass | 0.233 (unverified) | 0.14 |
| 10 | `cfg_b1df` | timeframe=1min, profile=range, va=0.7, accept=5m, window=270, side=short, target=eod, stop=ext, invalidate=off, open_dist=near | 0/0/79/54 | 133 | 25.0% | 4.6% | 0.99 | -4.0% | 287 | 1.73 | 6.4% | 60.1 | 5/5 | 1.00 | 0.80 | 0.19 | 5 | 17.6% | 0.28 | 0.67 | 23.6% | 22.1% | 25.3% | 22.3%/16.7% | 11.1 (interpolated) | pass | 0.231 (unverified) | 0.32 |
| 11 | `cfg_11f6` | timeframe=1min, profile=range, va=0.7, accept=5m, window=270, side=short, target=beyond, stop=ext, invalidate=off, open_dist=near | 41/0/41/51 | 133 | 22.7% | 4.2% | 0.98 | -3.3% | 256 | 1.72 | 4.3% | 60.2 | 5/5 | 1.00 | 0.77 | 0.21 | 5 | 11.7% | 0.45 | 0.64 | 21.6% | 20.6% | 23.3% | 21.1%/15.6% | 10.4 (interpolated) | pass | 0.204 (unverified) | 0.35 |
| 12 | `cfg_b51a` | timeframe=1min, profile=range, va=0.6, accept=1m, window=120, side=both, target=eod, stop=ext, invalidate=off, open_dist=near | 0/0/96/137 | 233 | 31.0% | 5.6% | 0.93 | -8.3% | 334 | 1.47 | 8.6% | 104.8 | 4/4 | 1.00 | 0.75 | 0.18 | 5 | 16.0% | 0.46 | 0.62 | 28.4% | 26.4% | 28.0% | 28.4%/22.5% | 7.9 (interpolated) | pass | 0.192 (unverified) | -0.69 |
| 13 | `cfg_500b` | timeframe=1min, profile=range, va=0.7, accept=5m, window=120, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=near | 35/0/26/66 | 127 | 22.3% | 4.1% | 0.95 | -5.4% | 247 | 1.77 | 3.5% | 57.2 | 5/5 | 1.00 | 0.71 | 0.24 | 4 | 13.0% | 0.38 | 0.73 | 21.1% | 19.4% | 22.3% | 19.9%/14.1% | 10.4 (interpolated) | pass | 0.165 (unverified) | -0.01 |
| 14 | `cfg_0ab6` | timeframe=1min, profile=vol, va=0.7, accept=1m, window=120, side=short, target=far, stop=va0.5, invalidate=off, open_dist=near | 55/0/20/66 | 141 | 20.8% | 3.9% | 0.96 | -3.8% | 489 | 1.66 | 2.9% | 63.6 | 4/4 | 1.00 | 0.68 | 0.28 | 3 | 5.5% | 0.67 | 0.64 | 19.0% | 17.7% | 17.9% | 18.2%/13.5% | 9.1 (interpolated) | pass | 0.219 (unverified) | 0.13 |
| 15 | `cfg_2e67` | timeframe=1min, profile=range, va=0.6, accept=1m, window=120, side=short, target=eod, stop=ext, invalidate=off, open_dist=near | 0/0/56/69 | 125 | 23.3% | 4.3% | 0.94 | -3.1% | 182 | 1.74 | 4.9% | 56.2 | 4/4 | 1.00 | 0.73 | 0.22 | 5 | 13.4% | 0.40 | 0.73 | 21.3% | 20.5% | 22.0% | 21.8%/16.8% | 10.9 (interpolated) | pass | 0.184 (unverified) | -0.30 |
| 16 | `cfg_7b8a` | timeframe=1min, profile=range, va=0.7, accept=5m, window=120, side=short, target=eod, stop=ext, invalidate=off, open_dist=near | 0/0/73/54 | 127 | 24.2% | 4.4% | 0.97 | -4.0% | 256 | 1.74 | 6.2% | 57.2 | 5/5 | 1.00 | 0.76 | 0.22 | 5 | 16.7% | 0.29 | 0.69 | 23.0% | 21.7% | 22.9% | 20.6%/15.7% | 11.2 (interpolated) | pass | 0.215 (unverified) | 0.03 |
| 17 | `cfg_ed16` | timeframe=1min, profile=range, va=0.7, accept=5m, window=120, side=short, target=far, stop=ext, invalidate=off, open_dist=near | 63/0/19/45 | 127 | 17.3% | 3.2% | 1.01 | -3.8% | 288 | 1.72 | 2.6% | 56.9 | 5/5 | 1.00 | 0.72 | 0.29 | 4 | 10.8% | 0.37 | 0.54 | 16.1% | 14.9% | 14.8% | 15.2%/12.1% | 8.6 (interpolated) | pass | 0.250 (unverified) | 0.48 |
| 18 | `cfg_95cf` | timeframe=1min, profile=vol, va=0.7, accept=1m, window=120, side=short, target=far, stop=ext, invalidate=off, open_dist=near | 57/0/17/67 | 141 | 19.1% | 3.6% | 0.95 | -4.8% | 555 | 1.66 | 2.5% | 63.2 | 4/4 | 1.00 | 0.62 | 0.33 | 3 | 9.0% | 0.48 | 0.62 | 17.4% | 16.3% | 18.2% | 17.3%/13.1% | 8.5 (interpolated) | pass | 0.218 (unverified) | 0.13 |
| 19 | `cfg_6588` | timeframe=1min, profile=vol, va=0.5, accept=1m, window=120, side=short, target=beyond, stop=ext, invalidate=off, open_dist=near | 45/0/11/56 | 112 | 19.6% | 3.7% | 0.92 | -3.2% | 189 | 1.79 | 1.9% | 50.3 | 3/3 | 1.00 | 0.64 | 0.27 | 5 | 13.2% | 0.31 | 0.77 | 18.1% | 16.8% | 19.3% | 17.9%/14.6% | 10.4 (interpolated) | pass | 0.182 (unverified) | -0.05 |
| 20 | `cfg_b2e8` | timeframe=1min, profile=range, va=0.6, accept=1m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=near | 62/0/9/59 | 130 | 13.2% | 2.5% | 0.88 | -4.1% | 448 | 1.57 | 1.8% | 58.5 | 4/4 | 1.00 | 0.59 | 0.29 | 4 | 7.0% | 0.45 | 0.62 | 11.8% | 10.7% | 11.9% | 12.2%/10.1% | 6.7 (interpolated) | pass | 0.163 (unverified) | -0.02 |
| 21 | `cfg_fc46` | timeframe=1min, profile=vol, va=0.7, accept=1m, window=120, side=short, target=beyond, stop=ext, invalidate=off, open_dist=near | 38/0/28/75 | 141 | 19.0% | 3.5% | 0.89 | -3.9% | 253 | 1.58 | 3.5% | 63.4 | 4/4 | 1.00 | 0.61 | 0.27 | 4 | 11.5% | 0.36 | 0.66 | 17.8% | 16.8% | 18.6% | 17.4%/13.2% | 8.7 (interpolated) | pass | 0.177 (unverified) | 0.20 |
| 22 | `cfg_72a8` | timeframe=1min, profile=vol, va=0.7, accept=1m, window=270, side=short, target=beyond, stop=ext, invalidate=off, open_dist=near | 39/0/31/76 | 146 | 20.3% | 3.8% | 0.90 | -3.7% | 225 | 1.57 | 3.7% | 65.7 | 4/4 | 1.00 | 0.62 | 0.28 | 5 | 12.9% | 0.33 | 0.63 | 18.5% | 17.1% | 19.5% | 17.8%/13.9% | 8.7 (interpolated) | pass | 0.186 (unverified) | 0.17 |
| 23 | `cfg_53b6` | timeframe=1min, profile=vol, va=0.5, accept=1m, window=270, side=short, target=beyond, stop=ext, invalidate=off, open_dist=near | 45/0/13/56 | 114 | 19.9% | 3.7% | 0.93 | -3.2% | 158 | 1.80 | 2.0% | 51.1 | 3/3 | 1.00 | 0.62 | 0.31 | 5 | 13.5% | 0.31 | 0.76 | 18.7% | 17.0% | 19.9% | 18.2%/13.0% | 10.4 (interpolated) | pass | 0.190 (unverified) | -0.11 |
| 24 | `cfg_89b8` | timeframe=1min, profile=range, va=0.6, accept=1m, window=120, side=short, target=far, stop=ext, invalidate=off, open_dist=near | 59/0/8/58 | 125 | 12.2% | 2.3% | 0.86 | -4.1% | 448 | 1.58 | 1.6% | 56.0 | 4/4 | 1.00 | 0.59 | 0.28 | 4 | 6.1% | 0.49 | 0.64 | 11.2% | 10.0% | 11.3% | 11.2%/8.6% | 6.5 (interpolated) | pass | 0.147 (unverified) | 0.03 |
| 25 | `cfg_ac15` | timeframe=1min, profile=vol, va=0.7, accept=1m, window=270, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=near | 37/0/33/76 | 146 | 20.9% | 3.9% | 0.86 | -3.9% | 332 | 1.56 | 3.9% | 65.6 | 4/4 | 1.00 | 0.71 | 0.14 | 4 | 6.6% | 0.63 | 0.71 | 19.2% | 18.0% | 17.3% | 19.3%/14.7% | 9.0 (interpolated) | pass | 0.148 (unverified) | 0.19 |
| 26 | `cfg_83aa` | timeframe=1min, profile=range, va=0.6, accept=1m, window=270, side=short, target=eod, stop=ext, invalidate=off, open_dist=any | 0/0/163/110 | 273 | 34.5% | 6.1% | 0.90 | -6.5% | 130 | 1.39 | 12.9% | 123.6 | 4/4 | 1.00 | 0.63 | 0.27 | 5 | 18.2% | 0.47 | 0.55 | 30.8% | 28.4% | 31.1% | 30.2%/22.7% | 7.5 (interpolated) | pass | 0.196 (unverified) | -0.29 |
| 27 | `cfg_3d06` | timeframe=1min, profile=range, va=0.6, accept=1m, window=270, side=both, target=eod, stop=ext, invalidate=off, open_dist=near | 0/0/104/138 | 242 | 27.0% | 4.9% | 0.81 | -8.5% | 334 | 1.38 | 8.9% | 109.7 | 4/4 | 1.00 | 0.70 | 0.11 | 5 | 15.8% | 0.39 | 0.70 | 24.0% | 21.7% | 23.5% | 23.3%/17.2% | 6.9 (interpolated) | pass | 0.127 (unverified) | -0.55 |
| 28 | `cfg_6c84` | timeframe=1min, profile=range, va=0.8, accept=5m, window=270, side=short, target=eod, stop=ext, invalidate=off, open_dist=near | 0/0/93/61 | 154 | 24.4% | 4.5% | 0.95 | -3.8% | 231 | 1.58 | 7.4% | 69.6 | 4/4 | 1.00 | 0.88 | 0.07 | 5 | 12.3% | 0.46 | 0.69 | 22.5% | 21.5% | 24.8% | 21.9%/16.7% | 9.6 (interpolated) | pass | 0.204 (unverified) | -0.54 |
| 29 | `cfg_d206` | timeframe=1min, profile=range, va=0.6, accept=1m, window=120, side=both, target=beyond, stop=ext, invalidate=off, open_dist=near | 71/0/31/131 | 233 | 22.6% | 4.2% | 0.77 | -4.9% | 448 | 1.39 | 5.1% | 104.5 | 4/4 | 1.00 | 0.63 | 0.15 | 4 | 8.0% | 0.60 | 0.78 | 19.8% | 18.0% | 20.1% | 20.0%/13.5% | 6.2 (interpolated) | pass | 0.095 (unverified) | -0.63 |
| 30 | `cfg_b025` | timeframe=1min, profile=range, va=0.7, accept=5m, window=120, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 55/0/41/121 | 217 | 24.4% | 4.5% | 0.91 | -7.1% | 349 | 1.48 | 5.5% | 98.1 | 5/5 | 1.00 | 0.60 | 0.31 | 5 | 16.2% | 0.32 | 0.66 | 22.4% | 20.2% | 24.0% | 22.2%/17.3% | 7.3 (interpolated) | pass | 0.168 (unverified) | -0.10 |
| 31 | `cfg_bdc8` | timeframe=1min, profile=range, va=0.6, accept=1m, window=120, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=near | 0/0/77/156 | 233 | 29.5% | 5.3% | 0.92 | -6.6% | 169 | 1.45 | 7.6% | 105.4 | 4/4 | 1.00 | 0.45 | 0.47 | 4 | 17.8% | 0.38 | 0.66 | 27.0% | 24.9% | 18.9% | 26.9%/20.3% | 7.6 (interpolated) | pass | 0.185 (unverified) | -0.45 |
| 32 | `cfg_c4fd` | timeframe=1min, profile=range, va=0.8, accept=5m, window=270, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/109/114 | 223 | 27.1% | 4.9% | 0.87 | -9.8% | 244 | 1.43 | 9.5% | 100.5 | 4/4 | 1.00 | 0.74 | 0.13 | 5 | 12.7% | 0.51 | 0.65 | 24.0% | 22.3% | 33.1% | 23.4%/17.1% | 7.4 (interpolated) | pass | 0.169 (unverified) | -0.40 |
| 33 | `cfg_367c` | timeframe=1min, profile=range, va=0.7, accept=5m, window=270, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 58/0/47/131 | 236 | 26.1% | 4.8% | 0.91 | -6.2% | 251 | 1.46 | 6.0% | 106.5 | 5/5 | 1.00 | 0.66 | 0.25 | 4 | 14.3% | 0.43 | 0.62 | 23.9% | 21.3% | 25.4% | 23.4%/17.6% | 6.9 (interpolated) | pass | 0.180 (unverified) | -0.08 |
| 34 | `cfg_98be` | timeframe=1min, profile=range, va=0.6, accept=1m, window=120, side=short, target=eod, stop=ext, invalidate=off, open_dist=any | 0/0/145/108 | 253 | 31.7% | 5.7% | 0.88 | -7.6% | 185 | 1.40 | 12.0% | 114.8 | 4/4 | 1.00 | 0.64 | 0.24 | 5 | 20.8% | 0.33 | 0.60 | 30.0% | 27.0% | 30.2% | 27.3%/21.8% | 7.7 (interpolated) | pass | 0.182 (unverified) | -0.33 |
| 35 | `cfg_ef9a` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, side=both, target=beyond, stop=ext, invalidate=off, open_dist=near | 66/0/39/55 | 160 | 20.2% | 3.8% | 0.83 | -4.3% | 402 | 1.49 | 5.2% | 72.0 | 5/5 | 1.00 | 0.62 | 0.21 | 3 | 7.9% | 0.59 | 0.75 | 18.4% | 16.8% | 19.9% | 17.9%/13.5% | 7.7 (interpolated) | pass | 0.126 (unverified) | -0.24 |
| 36 | `cfg_0a59` | timeframe=1min, profile=range, va=0.7, accept=2x30m, window=120, side=both, target=far, stop=ext, invalidate=off, open_dist=near | 65/0/26/20 | 111 | 11.8% | 2.3% | 0.77 | -3.3% | 191 | 1.58 | 3.0% | 50.2 | 4/4 | 1.00 | 0.54 | 0.23 | 5 | 6.4% | 0.45 | 0.71 | 10.7% | 9.6% | 10.8% | 10.4%/8.1% | 7.1 (interpolated) | pass | 0.117 (unverified) | -0.05 |
| 37 | `cfg_92b9` | timeframe=1min, profile=range, va=0.6, accept=2x30m, window=270, side=short, target=beyond, stop=ext, invalidate=off, open_dist=any | 58/0/65/19 | 142 | 15.1% | 2.9% | 0.75 | -3.2% | 417 | 1.47 | 5.2% | 63.8 | 4/4 | 1.00 | 0.38 | 0.37 | 5 | 6.8% | 0.53 | 0.76 | 13.9% | 12.2% | 13.1% | 13.7%/9.4% | 6.9 (interpolated) | pass | 0.094 (unverified) | 0.00 |
| 38 | `cfg_52a6` | timeframe=1min, profile=range, va=0.8, accept=5m, window=120, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/98/104 | 202 | 23.4% | 4.3% | 0.84 | -6.8% | 191 | 1.41 | 8.8% | 91.1 | 4/4 | 1.00 | 0.72 | 0.12 | 5 | 13.7% | 0.40 | 0.71 | 21.8% | 20.0% | 23.3% | 21.7%/16.4% | 7.4 (interpolated) | pass | 0.145 (unverified) | -0.32 |
| 39 | `cfg_98cb` | timeframe=1min, profile=range, va=0.6, accept=2x30m, window=120, side=both, target=beyond, stop=ext, invalidate=off, open_dist=any | 64/0/69/30 | 163 | 19.5% | 3.6% | 0.86 | -5.6% | 243 | 1.50 | 6.5% | 73.7 | 4/4 | 1.00 | 0.39 | 0.47 | 4 | 4.4% | 0.77 | 0.75 | 18.2% | 16.7% | 18.4% | 18.3%/13.7% | 7.7 (interpolated) | pass | 0.146 (unverified) | -0.07 |
| 40 | `cfg_135e` | timeframe=1min, profile=range, va=0.6, accept=1m, window=120, side=both, target=eod, stop=ext, invalidate=off, open_dist=any | 0/0/234/207 | 441 | 41.9% | 7.2% | 0.86 | -16.9% | 361 | 1.27 | 19.8% | 200.8 | 4/4 | 1.00 | 0.70 | 0.16 | 4 | 20.2% | 0.48 | 0.50 | 37.5% | 31.2% | 37.9% | 38.3%/29.5% | 5.8 (interpolated) | pass | 0.172 (unverified) | -0.33 |
| 41 | `cfg_9f84` | timeframe=1min, profile=range, va=0.7, accept=5m, window=270, side=short, target=beyond, stop=ext, invalidate=off, open_dist=any | 70/0/89/77 | 236 | 25.6% | 4.7% | 0.84 | -5.2% | 195 | 1.39 | 8.6% | 106.7 | 5/5 | 1.00 | 0.54 | 0.30 | 5 | 12.9% | 0.49 | 0.60 | 23.2% | 20.9% | 24.7% | 22.6%/18.1% | 6.8 (interpolated) | pass | 0.155 (unverified) | -0.09 |
| 42 | `cfg_ee5c` | timeframe=1min, profile=range, va=0.7, accept=5m, window=120, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/91/126 | 217 | 21.1% | 3.9% | 0.80 | -6.6% | 282 | 1.41 | 8.3% | 97.3 | 5/5 | 1.00 | 0.60 | 0.20 | 4 | 9.3% | 0.52 | 0.74 | 18.9% | 16.2% | 24.3% | 18.7%/13.5% | 6.5 (interpolated) | pass | 0.125 (unverified) | -0.10 |
| 43 | `cfg_096e` | timeframe=1min, profile=range, va=0.7, accept=5m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=near | 100/0/46/93 | 239 | 23.2% | 4.3% | 0.93 | -3.7% | 290 | 1.40 | 5.7% | 108.1 | 5/5 | 1.00 | 0.65 | 0.28 | 4 | 14.4% | 0.34 | 0.52 | 20.3% | 18.4% | 22.2% | 20.7%/15.8% | 6.2 (interpolated) | pass | 0.209 (unverified) | -0.18 |
| 44 | `cfg_3bfe` | timeframe=1min, profile=range, va=0.6, accept=1m, window=270, side=both, target=eod, stop=ext, invalidate=off, open_dist=any | 0/0/276/211 | 487 | 43.8% | 7.5% | 0.86 | -14.1% | 347 | 1.25 | 21.7% | 222.1 | 4/4 | 1.00 | 0.71 | 0.15 | 4 | 21.1% | 0.47 | 0.48 | 36.6% | 31.5% | 36.2% | 37.2%/26.8% | 5.4 (interpolated) | pass | 0.170 (unverified) | -0.35 |
| 45 | `cfg_1d57` | timeframe=1min, profile=range, va=0.7, accept=5m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 113/0/54/69 | 236 | 19.3% | 3.6% | 0.76 | -5.2% | 353 | 1.34 | 6.1% | 106.0 | 5/5 | 1.00 | 0.47 | 0.29 | 3 | 6.3% | 0.67 | 0.56 | 16.5% | 15.1% | 17.1% | 17.0%/12.4% | 5.6 (interpolated) | pass | 0.135 (unverified) | 0.26 |
| 46 | `cfg_2264` | timeframe=1min, profile=range, va=0.8, accept=5m, window=120, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=near | 0/0/75/71 | 146 | 19.8% | 3.7% | 0.80 | -3.8% | 248 | 1.48 | 6.8% | 66.1 | 4/4 | 1.00 | 0.64 | 0.16 | 5 | 12.5% | 0.34 | 0.82 | 17.9% | 16.4% | 18.0% | 17.4%/12.6% | 8.4 (interpolated) | pass | 0.121 (unverified) | -0.53 |
| 47 | `cfg_7ea5` | timeframe=1min, profile=range, va=0.7, accept=5m, window=270, side=both, target=eod, stop=ext, invalidate=off, open_dist=near | 0/0/130/109 | 239 | 27.4% | 5.0% | 0.86 | -5.9% | 249 | 1.39 | 10.8% | 108.4 | 5/5 | 1.00 | 0.77 | 0.09 | 4 | 17.2% | 0.31 | 0.63 | 23.5% | 21.6% | 27.0% | 24.4%/16.7% | 6.9 (interpolated) | pass | 0.157 (unverified) | -0.26 |
| 48 | `cfg_dc15` | timeframe=1min, profile=range, va=0.7, accept=1m, window=270, side=both, target=eod, stop=ext, invalidate=off, open_dist=near | 0/0/118/134 | 252 | 25.5% | 4.6% | 0.77 | -10.1% | 286 | 1.35 | 10.1% | 113.9 | 4/4 | 1.00 | 0.75 | 0.02 | 4 | 15.0% | 0.39 | 0.68 | 23.3% | 20.8% | 21.8% | 23.4%/15.8% | 6.5 (interpolated) | pass | 0.117 (unverified) | -0.36 |
| 49 | `cfg_9fff` | timeframe=1min, profile=range, va=0.7, accept=5m, window=120, side=short, target=far, stop=va0.5, invalidate=off, open_dist=any | 91/0/19/107 | 217 | 19.3% | 3.6% | 0.93 | -7.1% | 297 | 1.44 | 3.7% | 97.5 | 5/5 | 1.00 | 0.53 | 0.41 | 4 | 9.6% | 0.47 | 0.55 | 17.4% | 15.6% | 19.0% | 17.9%/13.8% | 6.1 (interpolated) | pass | 0.204 (unverified) | 0.26 |
| 50 | `cfg_512d` | timeframe=1min, profile=vol, va=0.8, accept=1m, window=270, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=near | 30/0/50/76 | 156 | 20.1% | 3.7% | 0.79 | -5.1% | 188 | 1.45 | 5.5% | 70.5 | 3/3 | 1.00 | 0.70 | 0.08 | 5 | 8.6% | 0.54 | 0.81 | 18.6% | 17.2% | 9.6% | 18.8%/13.5% | 8.2 (interpolated) | pass | 0.110 (unverified) | -0.09 |
| 51 | `cfg_73f7` | timeframe=1min, profile=range, va=0.6, accept=2x30m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 94/0/33/15 | 142 | 10.8% | 2.1% | 0.77 | -3.1% | 352 | 1.50 | 3.2% | 63.8 | 4/4 | 1.00 | 0.74 | 0.02 | 5 | 4.1% | 0.60 | 0.68 | 9.4% | 8.2% | 9.1% | 9.8%/7.0% | 5.4 (interpolated) | pass | 0.116 (unverified) | -0.01 |
| 52 | `cfg_cf57` | timeframe=1min, profile=range, va=0.8, accept=30m, window=270, side=short, target=eod, stop=ext, invalidate=off, open_dist=near | 0/0/100/26 | 126 | 20.2% | 3.7% | 0.90 | -3.7% | 307 | 1.59 | 7.1% | 57.3 | 4/4 | 1.00 | 0.72 | 0.18 | 5 | 11.0% | 0.44 | 0.74 | 19.1% | 17.6% | 20.7% | 18.4%/13.4% | 9.7 (interpolated) | pass | 0.178 (unverified) | -0.40 |
| 53 | `cfg_de34` | timeframe=1min, profile=range, va=0.7, accept=1m, window=270, side=both, target=eod, stop=ext, invalidate=off, open_dist=any | 0/0/241/192 | 433 | 34.9% | 6.2% | 0.76 | -13.8% | 201 | 1.25 | 19.4% | 196.2 | 4/4 | 1.00 | 0.68 | 0.08 | 5 | 16.9% | 0.50 | 0.55 | 30.7% | 25.8% | 29.7% | 31.5%/21.2% | 5.2 (interpolated) | pass | 0.122 (unverified) | -0.39 |
| 54 | `cfg_dbe3` | timeframe=1min, profile=range, va=0.7, accept=5m, window=270, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/100/136 | 236 | 21.6% | 4.0% | 0.77 | -9.0% | 316 | 1.38 | 8.8% | 105.5 | 5/5 | 1.00 | 0.67 | 0.10 | 3 | 5.3% | 0.69 | 0.75 | 19.5% | 17.4% | 25.9% | 19.6%/13.4% | 6.0 (interpolated) | pass | 0.113 (unverified) | -0.02 |
| 55 | `cfg_f15d` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, side=both, target=eod, stop=ext, invalidate=off, open_dist=near | 0/0/102/58 | 160 | 23.2% | 4.3% | 0.81 | -6.6% | 243 | 1.45 | 8.2% | 72.0 | 5/5 | 1.00 | 0.46 | 0.35 | 4 | 12.7% | 0.42 | 0.70 | 22.1% | 19.9% | 23.0% | 21.1%/15.2% | 8.7 (interpolated) | pass | 0.141 (unverified) | 0.05 |
| 56 | `cfg_586c` | timeframe=1min, profile=range, va=0.7, accept=5m, window=120, side=both, target=far, stop=ext, invalidate=off, open_dist=near | 98/0/35/93 | 226 | 19.8% | 3.7% | 0.83 | -3.7% | 186 | 1.36 | 5.1% | 102.3 | 5/5 | 1.00 | 0.53 | 0.30 | 4 | 11.8% | 0.39 | 0.61 | 17.6% | 14.9% | 17.4% | 17.7%/12.8% | 5.7 (interpolated) | pass | 0.149 (unverified) | -0.27 |
| 57 | `cfg_0b79` | timeframe=1min, profile=range, va=0.6, accept=1m, window=270, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=near | 0/0/81/161 | 242 | 27.2% | 4.9% | 0.86 | -6.8% | 183 | 1.40 | 7.9% | 109.4 | 4/4 | 1.00 | 0.36 | 0.49 | 4 | 17.8% | 0.33 | 0.72 | 24.4% | 22.2% | 15.7% | 24.1%/18.1% | 6.9 (interpolated) | pass | 0.145 (unverified) | -0.45 |
| 58 | `cfg_3030` | timeframe=1min, profile=range, va=0.7, accept=5m, window=270, side=short, target=far, stop=va0.5, invalidate=off, open_dist=any | 98/0/21/117 | 236 | 20.7% | 3.8% | 0.91 | -5.8% | 256 | 1.42 | 4.0% | 106.0 | 5/5 | 0.80 | 0.58 | 0.33 | 4 | 8.1% | 0.57 | 0.53 | 17.9% | 15.7% | 20.0% | 18.4%/13.8% | 5.8 (interpolated) | pass | 0.196 (unverified) | 0.19 |
| 59 | `cfg_8e45` | timeframe=1min, profile=range, va=0.8, accept=5m, window=270, side=both, target=eod, stop=ext, invalidate=off, open_dist=any | 0/0/228/141 | 369 | 35.0% | 6.2% | 0.82 | -10.1% | 227 | 1.29 | 17.8% | 168.3 | 4/4 | 1.00 | 0.53 | 0.29 | 5 | 18.7% | 0.41 | 0.55 | 30.3% | 27.8% | 36.3% | 31.4%/23.1% | 5.8 (interpolated) | pass | 0.158 (unverified) | -0.52 |
| 60 | `cfg_f7df` | timeframe=1min, profile=range, va=0.8, accept=5m, window=270, side=short, target=beyond, stop=ext, invalidate=off, open_dist=near | 31/0/63/60 | 154 | 19.3% | 3.6% | 0.89 | -2.9% | 181 | 1.48 | 6.0% | 69.9 | 4/4 | 1.00 | 0.74 | 0.15 | 5 | 9.6% | 0.47 | 0.57 | 17.6% | 15.9% | 19.7% | 16.7%/13.4% | 7.8 (interpolated) | pass | 0.182 (unverified) | -0.46 |
| 61 | `cfg_ac5a` | timeframe=1min, profile=range, va=0.8, accept=5m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=near | 59/0/39/56 | 154 | 19.5% | 3.6% | 0.94 | -3.2% | 160 | 1.51 | 4.6% | 70.1 | 4/4 | 1.00 | 0.77 | 0.17 | 4 | 9.1% | 0.50 | 0.51 | 17.5% | 16.0% | 19.8% | 17.8%/13.6% | 7.9 (interpolated) | pass | 0.214 (unverified) | -0.11 |
| 62 | `cfg_8018` | timeframe=1min, profile=range, va=0.8, accept=30m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=near | 59/0/45/22 | 126 | 14.2% | 2.7% | 0.81 | -4.3% | 390 | 1.48 | 4.4% | 57.4 | 4/4 | 1.00 | 0.73 | 0.08 | 4 | 6.3% | 0.55 | 0.68 | 13.1% | 12.1% | 15.0% | 13.0%/9.9% | 7.4 (interpolated) | pass | 0.140 (unverified) | 0.08 |
| 63 | `cfg_74c9` | timeframe=1min, profile=range, va=0.8, accept=30m, window=120, side=short, target=eod, stop=ext, invalidate=off, open_dist=near | 0/0/89/25 | 114 | 18.3% | 3.4% | 0.85 | -4.4% | 307 | 1.60 | 6.7% | 51.9 | 4/4 | 1.00 | 0.74 | 0.12 | 5 | 9.4% | 0.48 | 0.80 | 17.3% | 16.0% | 18.5% | 16.9%/12.3% | 10.0 (interpolated) | pass | 0.148 (unverified) | -0.42 |
| 64 | `cfg_1352` | timeframe=1min, profile=range, va=0.5, accept=2x30m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 92/0/22/12 | 126 | 10.5% | 2.0% | 0.98 | -2.6% | 291 | 1.75 | 2.1% | 56.6 | 3/3 | 0.67 | 0.37 | 0.61 | 4 | 4.7% | 0.54 | 0.53 | 9.3% | 8.2% | 7.8% | 9.6%/7.7% | 5.9 (interpolated) | pass | 0.255 (unverified) | 0.49 |
| 65 | `cfg_4213` | timeframe=1min, profile=range, va=0.8, accept=5m, window=270, side=both, target=eod, stop=ext, invalidate=off, open_dist=near | 0/0/152/112 | 264 | 27.0% | 4.9% | 0.81 | -12.2% | 361 | 1.32 | 12.3% | 120.6 | 4/4 | 1.00 | 0.54 | 0.27 | 4 | 6.7% | 0.74 | 0.70 | 23.2% | 20.9% | 27.6% | 23.4%/16.7% | 6.5 (interpolated) | pass | 0.135 (unverified) | -0.67 |
| 66 | `cfg_341b` | timeframe=1min, profile=range, va=0.8, accept=30m, window=270, side=short, target=beyond, stop=ext, invalidate=off, open_dist=near | 29/0/72/25 | 126 | 13.9% | 2.6% | 0.77 | -3.6% | 432 | 1.43 | 6.0% | 57.5 | 4/4 | 1.00 | 0.73 | 0.04 | 5 | 7.1% | 0.49 | 0.62 | 12.7% | 11.8% | 14.4% | 12.6%/8.9% | 7.3 (interpolated) | pass | 0.124 (unverified) | -0.26 |
| 67 | `cfg_96d2` | timeframe=1min, profile=range, va=0.6, accept=2x30m, window=120, side=both, target=far, stop=ext, invalidate=off, open_dist=any | 103/0/37/23 | 163 | 12.0% | 2.3% | 0.79 | -4.1% | 264 | 1.46 | 4.1% | 73.3 | 4/4 | 1.00 | 0.34 | 0.44 | 4 | 3.3% | 0.72 | 0.71 | 10.5% | 9.2% | 11.7% | 10.6%/7.9% | 5.2 (interpolated) | pass | 0.136 (unverified) | 0.23 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | -0.7% / -0.29 / 22 | 1.5% / 0.72 / 27 | 5.4% / 1.05 / 30 | 5.2% / 1.75 / 28 | 6.4% / 1.98 / 26 |
| 2 | 0.3% / 0.14 / 24 | 0.1% / 0.06 / 30 | 10.0% / 1.59 / 24 | 5.2% / 1.91 / 24 | 4.0% / 1.02 / 23 |
| 3 | -1.2% / -0.55 / 22 | 1.5% / 0.79 / 26 | 3.5% / 0.70 / 27 | 6.5% / 2.26 / 28 | 7.7% / 2.16 / 24 |
| 4 | -1.7% / -0.94 / 22 | 1.1% / 0.42 / 30 | 13.6% / 1.86 / 29 | 3.5% / 0.89 / 36 | 6.3% / 1.23 / 24 |
| 5 | 0.5% / 0.18 / 22 | 4.6% / 1.70 / 26 | 7.8% / 1.11 / 27 | 2.9% / 0.90 / 28 | 3.7% / 1.07 / 24 |
| 6 | 2.3% / 0.98 / 23 | 0.5% / 0.31 / 27 | 7.0% / 1.31 / 21 | 4.7% / 1.09 / 25 | 3.2% / 0.93 / 18 |
| 7 | 2.3% / 0.98 / 23 | 1.0% / 0.58 / 25 | 7.1% / 1.31 / 21 | 4.8% / 1.10 / 25 | 3.2% / 0.93 / 18 |
| 8 | 5.9% / 1.23 / 24 | 3.2% / 0.94 / 30 | 5.9% / 0.99 / 24 | 5.7% / 1.58 / 24 | 2.6% / 0.63 / 23 |
| 9 | 0.3% / 0.14 / 24 | 0.1% / 0.06 / 30 | 9.7% / 1.51 / 27 | 5.2% / 1.91 / 24 | 4.2% / 1.06 / 25 |
| 10 | 0.2% / 0.08 / 22 | 5.3% / 1.48 / 27 | 6.1% / 0.96 / 30 | 6.3% / 1.30 / 28 | 5.0% / 1.05 / 26 |
| 11 | 0.5% / 0.18 / 22 | 4.1% / 1.49 / 27 | 9.9% / 1.33 / 30 | 2.9% / 0.89 / 28 | 3.8% / 1.08 / 26 |
| 12 | 1.5% / 0.34 / 43 | 7.6% / 1.56 / 59 | 13.0% / 1.47 / 39 | 5.3% / 0.99 / 46 | 0.8% / 0.16 / 46 |
| 13 | -0.1% / -0.03 / 22 | 3.2% / 1.28 / 26 | 8.2% / 1.07 / 27 | 3.8% / 1.30 / 28 | 5.6% / 1.44 / 24 |
| 14 | -2.5% / -1.67 / 22 | -0.8% / -0.36 / 30 | 14.5% / 2.14 / 29 | 2.4% / 0.76 / 36 | 6.6% / 1.38 / 24 |
| 15 | 4.3% / 0.94 / 24 | 3.0% / 0.91 / 30 | 8.7% / 1.30 / 24 | 4.7% / 1.27 / 24 | 0.9% / 0.24 / 23 |
| 16 | 0.2% / 0.08 / 22 | 5.7% / 1.60 / 26 | 5.0% / 0.82 / 27 | 6.4% / 1.31 / 28 | 5.0% / 1.05 / 24 |
| 17 | -0.7% / -0.29 / 22 | 2.1% / 0.99 / 26 | 3.8% / 0.79 / 27 | 5.3% / 1.75 / 28 | 5.9% / 1.89 / 24 |
| 18 | -1.6% / -1.04 / 22 | -0.5% / -0.22 / 30 | 9.2% / 1.59 / 29 | 4.9% / 1.53 / 36 | 6.0% / 1.31 / 24 |
| 19 | 1.2% / 0.47 / 23 | 1.3% / 0.67 / 25 | 5.8% / 1.01 / 21 | 5.7% / 1.25 / 25 | 4.3% / 1.08 / 18 |
| 20 | -2.0% / -1.18 / 24 | 0.8% / 0.44 / 30 | 5.1% / 1.14 / 27 | 5.8% / 2.53 / 24 | 2.9% / 0.96 / 25 |
| 21 | -0.5% / -0.23 / 22 | 1.3% / 0.53 / 30 | 6.7% / 1.21 / 29 | 5.7% / 1.39 / 36 | 4.6% / 0.94 / 24 |
| 22 | 1.7% / 0.60 / 23 | 1.2% / 0.50 / 31 | 6.6% / 1.18 / 30 | 4.2% / 0.97 / 37 | 5.2% / 1.05 / 25 |
| 23 | 1.2% / 0.47 / 23 | 1.6% / 0.79 / 27 | 5.8% / 1.01 / 21 | 5.7% / 1.25 / 25 | 4.3% / 1.08 / 18 |
| 24 | -2.0% / -1.18 / 24 | 0.8% / 0.44 / 30 | 4.4% / 1.07 / 24 | 5.7% / 2.50 / 24 | 2.8% / 0.96 / 23 |
| 25 | -2.4% / -1.25 / 23 | 0.8% / 0.32 / 31 | 13.4% / 1.83 / 30 | 1.9% / 0.47 / 37 | 6.4% / 1.23 / 25 |
| 26 | 5.0% / 0.95 / 43 | 3.7% / 0.84 / 60 | 7.1% / 0.78 / 59 | 13.8% / 1.95 / 60 | 1.5% / 0.23 / 51 |
| 27 | 1.3% / 0.30 / 44 | 7.7% / 1.56 / 59 | 9.6% / 1.11 / 44 | 5.3% / 0.96 / 47 | 0.9% / 0.17 / 48 |
| 28 | 2.0% / 0.69 / 21 | 1.3% / 0.41 / 30 | 10.8% / 1.70 / 36 | 4.8% / 0.92 / 39 | 3.6% / 0.71 / 28 |
| 29 | -2.5% / -0.81 / 43 | 2.5% / 0.74 / 59 | 13.5% / 1.45 / 39 | 4.2% / 1.05 / 46 | 3.7% / 0.69 / 46 |
| 30 | 0.5% / 0.19 / 32 | 3.4% / 1.19 / 44 | 5.8% / 0.75 / 50 | 7.0% / 1.66 / 52 | 5.7% / 1.18 / 39 |
| 31 | 4.6% / 0.90 / 43 | 7.4% / 1.52 / 59 | 9.9% / 1.25 / 39 | 6.8% / 1.30 / 46 | -1.8% / -0.29 / 46 |
| 32 | 5.3% / 1.51 / 30 | 1.6% / 0.40 / 49 | 1.0% / 0.17 / 53 | 12.9% / 1.87 / 54 | 4.3% / 0.72 / 37 |
| 33 | -0.1% / -0.01 / 35 | 2.5% / 0.86 / 48 | 5.4% / 0.65 / 56 | 10.3% / 2.13 / 54 | 6.0% / 1.19 / 43 |
| 34 | 6.3% / 1.18 / 41 | 4.6% / 1.06 / 56 | 5.8% / 0.67 / 51 | 9.0% / 1.48 / 58 | 2.7% / 0.42 / 47 |
| 35 | -1.0% / -0.36 / 28 | 5.0% / 1.63 / 42 | 11.5% / 1.57 / 27 | -2.0% / -0.55 / 30 | 5.9% / 1.14 / 33 |
| 36 | 0.9% / 0.55 / 16 | 2.6% / 1.80 / 22 | 5.1% / 1.11 / 25 | 1.9% / 0.62 / 23 | 0.8% / 0.30 / 25 |
| 37 | 1.1% / 0.56 / 20 | 0.2% / 0.11 / 27 | 7.8% / 1.24 / 31 | 1.2% / 0.37 / 38 | 4.1% / 1.05 / 26 |
| 38 | 4.5% / 1.45 / 26 | 2.9% / 0.72 / 44 | 2.7% / 0.43 / 47 | 8.5% / 1.50 / 49 | 3.0% / 0.53 / 36 |
| 39 | 0.8% / 0.37 / 25 | 2.9% / 1.19 / 36 | 14.4% / 1.93 / 35 | -3.8% / -1.05 / 39 | 4.7% / 1.15 / 28 |
| 40 | 5.0% / 0.81 / 69 | 7.5% / 1.22 / 101 | 18.0% / 1.50 / 89 | 9.6% / 1.24 / 89 | -2.8% / -0.23 / 93 |
| 41 | 0.0% / 0.02 / 35 | 2.6% / 0.79 / 48 | 9.9% / 1.09 / 56 | 11.2% / 2.12 / 54 | 0.2% / 0.06 / 43 |
| 42 | 0.4% / 0.15 / 32 | 5.5% / 1.40 / 44 | -5.0% / -0.90 / 50 | 10.8% / 1.96 / 52 | 8.7% / 1.35 / 39 |
| 43 | -0.7% / -0.17 / 44 | 3.2% / 1.05 / 47 | 7.7% / 1.15 / 49 | 6.9% / 1.67 / 48 | 4.3% / 0.90 / 51 |
| 44 | 3.3% / 0.55 / 74 | 6.6% / 1.07 / 106 | 18.7% / 1.49 / 105 | 13.2% / 1.53 / 100 | -2.8% / -0.22 / 102 |
| 45 | -1.3% / -0.44 / 35 | -0.4% / -0.14 / 48 | 6.3% / 0.86 / 56 | 12.3% / 2.66 / 54 | 1.6% / 0.36 / 43 |
| 46 | 1.4% / 0.59 / 19 | 2.5% / 0.69 / 28 | 6.5% / 1.08 / 34 | 5.9% / 1.14 / 38 | 2.2% / 0.45 / 27 |
| 47 | -1.0% / -0.22 / 44 | 8.7% / 1.83 / 47 | 5.2% / 0.73 / 49 | 7.4% / 1.21 / 48 | 4.9% / 0.75 / 51 |
| 48 | 0.6% / 0.17 / 47 | 9.3% / 2.03 / 49 | -1.3% / -0.12 / 51 | 9.1% / 1.46 / 50 | 5.9% / 0.87 / 55 |
| 49 | -0.6% / -0.28 / 32 | 1.7% / 0.75 / 44 | 1.8% / 0.34 / 50 | 8.8% / 2.31 / 52 | 6.6% / 1.51 / 39 |
| 50 | 2.4% / 0.91 / 24 | 0.7% / 0.28 / 31 | 10.6% / 1.51 / 32 | 4.1% / 0.79 / 42 | 1.1% / 0.24 / 27 |
| 51 | 0.0% / 0.02 / 20 | 0.8% / 0.49 / 27 | 6.4% / 1.51 / 31 | 0.9% / 0.41 / 38 | 2.3% / 0.75 / 26 |
| 52 | 3.1% / 1.34 / 15 | 5.3% / 1.59 / 21 | 8.2% / 1.53 / 33 | 1.1% / 0.27 / 32 | 1.0% / 0.24 / 25 |
| 53 | 0.5% / 0.12 / 69 | 6.4% / 1.11 / 87 | 5.9% / 0.57 / 97 | 15.4% / 1.79 / 91 | 3.2% / 0.37 / 89 |
| 54 | -0.2% / -0.06 / 35 | 4.3% / 1.10 / 48 | -6.8% / -1.11 / 56 | 15.4% / 2.33 / 54 | 8.6% / 1.34 / 43 |
| 55 | 4.0% / 0.84 / 28 | 9.3% / 2.14 / 42 | 7.5% / 1.04 / 27 | -1.5% / -0.32 / 30 | 2.4% / 0.45 / 33 |
| 56 | -0.5% / -0.13 / 43 | 3.6% / 1.21 / 46 | 5.0% / 0.79 / 44 | 7.1% / 1.75 / 46 | 3.4% / 0.72 / 47 |
| 57 | 4.5% / 0.87 / 44 | 7.4% / 1.52 / 59 | 8.0% / 1.01 / 44 | 6.8% / 1.29 / 47 | -1.7% / -0.28 / 48 |
| 58 | -1.2% / -0.49 / 35 | 0.7% / 0.30 / 48 | 1.2% / 0.22 / 56 | 11.7% / 2.71 / 54 | 7.3% / 1.59 / 43 |
| 59 | 2.0% / 0.43 / 51 | 1.2% / 0.26 / 72 | 13.8% / 1.34 / 88 | 10.5% / 1.34 / 81 | 4.1% / 0.48 / 77 |
| 60 | 1.7% / 0.60 / 21 | 1.2% / 0.41 / 30 | 8.9% / 1.69 / 36 | 3.7% / 0.86 / 39 | 2.7% / 0.60 / 28 |
| 61 | 2.3% / 0.74 / 21 | -0.3% / -0.11 / 30 | 9.5% / 1.79 / 36 | 2.3% / 0.69 / 39 | 4.5% / 1.01 / 28 |
| 62 | 3.4% / 1.30 / 15 | 2.5% / 1.17 / 21 | 7.4% / 1.50 / 33 | -1.3% / -0.43 / 32 | 1.6% / 0.45 / 25 |
| 63 | 1.6% / 0.80 / 13 | 5.7% / 1.69 / 19 | 8.1% / 1.60 / 29 | 1.0% / 0.24 / 30 | 0.9% / 0.21 / 23 |
| 64 | -0.5% / -0.21 / 18 | 1.7% / 1.70 / 22 | 5.5% / 2.15 / 25 | 0.8% / 0.43 / 34 | 2.5% / 1.11 / 27 |
| 65 | 1.8% / 0.46 / 36 | 3.7% / 0.89 / 47 | 19.1% / 2.20 / 62 | 3.3% / 0.57 / 61 | -2.3% / -0.28 / 58 |
| 66 | 2.8% / 1.23 / 15 | 4.2% / 1.64 / 21 | 6.3% / 1.40 / 33 | 0.0% / 0.03 / 32 | 0.0% / 0.03 / 25 |
| 67 | 0.7% / 0.38 / 25 | 2.1% / 1.25 / 36 | 8.4% / 1.82 / 35 | -2.3% / -0.78 / 39 | 2.8% / 0.96 / 28 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_de34` | 4 | 0.83 | 0.76/0.83 | 0.65/0.79 |
| 1 | `cfg_628e` | 5 | 0.86 | 0.91/0.94 | 0.64/0.68 |
| 2 | `cfg_096e` | 2 | 0.98 | 0.97/0.97 | 0.91/0.91 |
| 3 | `cfg_0a59` | 1 | n/a | n/a/n/a | n/a/n/a |
| 4 | `cfg_0ab6` | 4 | 0.83 | 0.86/0.88 | 0.70/0.74 |
| 5 | `cfg_a2c9` | 3 | 0.87 | 0.73/0.85 | 0.62/0.77 |
| 6 | `cfg_bdc8` | 2 | 0.99 | 1.00/1.00 | 0.96/0.96 |
| 7 | `cfg_c4fd` | 4 | 0.82 | 0.75/0.85 | 0.59/0.73 |
| 8 | `cfg_c377` | 3 | 0.84 | 0.84/0.91 | 0.62/0.78 |
| 9 | `cfg_1352` | 1 | n/a | n/a/n/a | n/a/n/a |
| 10 | `cfg_135e` | 3 | 0.86 | 0.96/0.96 | 0.91/0.91 |
| 11 | `cfg_78bc` | 9 | 0.86 | 0.69/0.90 | 0.44/0.57 |
| 12 | `cfg_9f84` | 2 | 0.92 | 0.92/0.92 | 0.71/0.71 |
| 13 | `cfg_6c84` | 3 | 0.90 | 0.90/0.94 | 0.74/0.85 |
| 14 | `cfg_b2e8` | 4 | 0.87 | 0.85/0.86 | 0.59/0.63 |
| 15 | `cfg_b51a` | 3 | 0.92 | 0.96/0.97 | 0.88/0.92 |
| 16 | `cfg_688b` | 4 | 0.88 | 0.90/0.91 | 0.75/0.77 |
| 17 | `cfg_367c` | 2 | 0.90 | 0.91/0.91 | 0.67/0.67 |
| 18 | `cfg_8018` | 2 | 0.86 | 0.86/0.86 | 0.74/0.74 |
| 19 | `cfg_7ea5` | 3 | 0.89 | 0.88/0.93 | 0.88/0.91 |
| 20 | `cfg_4097` | 3 | 0.90 | 0.95/0.97 | 0.78/0.87 |
| 21 | `cfg_4213` | 1 | n/a | n/a/n/a | n/a/n/a |
| 22 | `cfg_6588` | 3 | 0.90 | 0.93/0.96 | 0.65/0.80 |
| 23 | `cfg_44eb` | 3 | 0.92 | 0.86/0.88 | 0.57/0.58 |
| 24 | `cfg_512d` | 1 | n/a | n/a/n/a | n/a/n/a |
| 25 | `cfg_fc46` | 2 | 0.94 | 0.96/0.96 | 0.95/0.95 |
| 26 | `cfg_92b9` | 2 | 0.87 | 0.84/0.84 | 0.62/0.62 |
| 27 | `cfg_cf57` | 2 | 0.98 | 0.97/0.97 | 0.94/0.94 |
| 28 | `cfg_b1df` | 4 | 0.89 | 0.84/0.84 | 0.87/0.88 |
| 29 | `cfg_83aa` | 4 | 0.85 | 0.86/0.90 | 0.80/0.85 |
| 30 | `cfg_98cb` | 2 | 0.85 | 0.85/0.85 | 0.62/0.62 |
| 31 | `cfg_b025` | 2 | 0.90 | 0.90/0.90 | 0.66/0.66 |
| 32 | `cfg_f7df` | 2 | 0.90 | 0.89/0.89 | 0.76/0.76 |
| 33 | `cfg_d206` | 1 | n/a | n/a/n/a | n/a/n/a |
| 34 | `cfg_ee5c` | 2 | 0.94 | 0.92/0.92 | 0.94/0.94 |
| 35 | `cfg_ef9a` | 1 | n/a | n/a/n/a | n/a/n/a |
| 36 | `cfg_f15d` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 6.814e-04 over 5184 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 503.0, participation ratio 21.2, 95%-variance components 178 (rank bound T = 1259); raw grid 5184; raw + known prior 171252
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
