# Screening funnel -- va_ym_v2 (development stages only)

- Code: `623fe98e69ec` (dirty working tree: True, diff sha256 `91b4c7db1c1a`)
- Config: `configs/funnel/va_funnel_ym_v2.yaml` sha256 `c4e8a271f562ce3b`; seed 2026121106
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'YM': '2026-10-16', 'ES': '2026-10-16'}
- Frozen manifest sha256: `7397aadf331cbf02` (439 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- Value-area v1 was never run on YM, but its ES / NQ / RTY validation results shaped this v2 grid. No config of this value-area engine has been scored on YM futures. YM 2023-2024 gated many other families (mean reversion, Bollinger fades and breakouts, the BB-inside-KC squeeze, noise band, Donchian, MA crossover, Fibonacci and more) and the researcher has read those results. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No metrics of this value-area engine have been computed on YM 2025+. Other families were scored there, so the researcher has seen how that period treated intraday trading.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 15552 | 15552 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 15552 | 15552 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 15552 | 7164 | 8388 | 0 |  | 0 | 46.06 | 46.06 |  |
| 3 performance & risk | hard_gate | 7164 | 1010 | 6154 | 0 |  | 0 | 6.49 | 14.10 |  |
| 4 parameter stability | hard_gate | 1010 | 1009 | 1 | 0 |  | 0 | 6.49 | 99.90 |  |
| 5 time stability | hard_gate | 1009 | 986 | 23 | 0 |  | 950 | 6.34 | 97.72 |  |
| 6 deduplication | dedup | 986 | 439 |  |  | 547 |  | 2.82 | 44.52 | best 2 per cluster |
| 7 execution stress | hard_gate | 439 | 439 | 0 | 0 |  | 2 | 2.82 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 439 |  |  |  |  |  |  |  | diagnostic only: unverified: 439 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 8388 |
| s2:hard_reject:years_with_>=10_trades | 3438 |
| s3:hard_reject:net_return | 1432 |
| s3:hard_reject:sharpe | 6154 |
| s4:hard_reject:local_median_sharpe | 1 |
| s5:hard_reject:profitable_years | 23 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | target/invalidate/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_fb4a` | timeframe=1min, profile=tpo, va=0.7, accept=60m, window=270, side=short, target=far, stop=va1.0, invalidate=off, open_dist=any | 84/0/20/19 | 123 | 16.6% | 3.1% | 1.51 | -1.9% | 210 | 2.74 | 2.6% | 54.1 | 4/4 | 1.00 | 1.29 | 0.22 | 5 | 6.1% | 0.60 | 0.44 | 16.0% | 15.3% | 16.8% | 15.1%/12.4% | 13.9 (interpolated) | pass | 0.737 (unverified) | 0.50 |
| 2 | `cfg_cc7d` | timeframe=1min, profile=tpo, va=0.5, accept=60m, window=270, side=short, target=beyond, stop=ext, invalidate=off, open_dist=any | 79/0/22/22 | 123 | 17.8% | 3.3% | 1.52 | -2.4% | 312 | 2.45 | 2.9% | 54.7 | 3/3 | 1.00 | 1.25 | 0.27 | 3 | 5.5% | 0.66 | 0.38 | 17.3% | 16.5% | 16.3% | 16.0%/14.0% | 15.1 (interpolated) | pass | 0.700 (unverified) | 0.74 |
| 3 | `cfg_203f` | timeframe=1min, profile=tpo, va=0.8, accept=15m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 89/0/29/34 | 152 | 21.5% | 4.0% | 1.50 | -1.9% | 103 | 2.17 | 3.6% | 66.7 | 3/3 | 1.00 | 1.25 | 0.24 | 5 | 10.1% | 0.51 | 0.40 | 20.6% | 19.8% | 20.3% | 19.0%/16.9% | 14.3 (interpolated) | pass | 0.709 (unverified) | 0.94 |
| 4 | `cfg_a89a` | timeframe=1min, profile=tpo, va=0.8, accept=60m, window=270, side=short, target=far, stop=va1.0, invalidate=off, open_dist=any | 75/0/33/18 | 126 | 16.2% | 3.0% | 1.50 | -1.9% | 196 | 2.46 | 3.2% | 55.7 | 3/3 | 1.00 | 1.40 | 0.10 | 4 | 7.2% | 0.54 | 0.40 | 15.5% | 14.8% | 15.5% | 14.7%/12.2% | 13.4 (interpolated) | pass | 0.722 (unverified) | 1.05 |
| 5 | `cfg_01e8` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=far | 60/0/25/17 | 102 | 17.1% | 3.2% | 1.57 | -2.1% | 156 | 2.81 | 2.9% | 45.3 | 3/3 | 1.00 | 1.48 | 0.09 | 5 | 8.7% | 0.47 | 0.42 | 16.4% | 15.8% | 17.2% | 15.7%/13.7% | 17.3 (interpolated) | pass | 0.788 (unverified) | 0.82 |
| 6 | `cfg_b60d` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 61/0/32/9 | 102 | 16.8% | 3.2% | 1.51 | -2.3% | 144 | 2.73 | 3.1% | 45.2 | 3/3 | 1.00 | 1.38 | 0.13 | 5 | 8.6% | 0.47 | 0.41 | 16.4% | 15.9% | 16.6% | 15.4%/13.0% | 17.2 (interpolated) | pass | 0.718 (unverified) | 0.68 |
| 7 | `cfg_6a8f` | timeframe=1min, profile=tpo, va=0.7, accept=2x30m, window=270, side=short, target=far, stop=ext, invalidate=on, open_dist=any | 67/25/6/5 | 103 | 9.2% | 1.8% | 1.38 | -1.4% | 269 | 2.37 | 1.4% | 45.6 | 5/5 | 1.00 | 0.97 | 0.42 | 5 | 4.2% | 0.53 | 0.42 | 8.7% | 8.2% | 9.5% | 8.2%/7.0% | 9.8 (interpolated) | pass | 0.591 (unverified) | 0.45 |
| 8 | `cfg_5089` | timeframe=1min, profile=tpo, va=0.5, accept=15m, window=270, side=short, target=beyond, stop=ext, invalidate=off, open_dist=any | 119/0/23/40 | 182 | 20.2% | 3.8% | 1.38 | -2.6% | 307 | 1.98 | 3.7% | 80.0 | 3/3 | 1.00 | 1.12 | 0.26 | 4 | 8.2% | 0.56 | 0.41 | 18.8% | 17.9% | 19.1% | 17.9%/15.5% | 11.4 (interpolated) | pass | 0.578 (unverified) | 0.56 |
| 9 | `cfg_28e7` | timeframe=1min, profile=tpo, va=0.7, accept=2x30m, window=270, side=short, target=far, stop=va1.0, invalidate=on, open_dist=any | 67/27/5/4 | 103 | 8.8% | 1.7% | 1.31 | -1.3% | 332 | 2.26 | 1.4% | 45.4 | 5/5 | 1.00 | 0.93 | 0.38 | 5 | 4.0% | 0.53 | 0.42 | 8.3% | 7.7% | 9.0% | 8.2%/7.0% | 9.4 (interpolated) | pass | 0.517 (unverified) | 0.36 |
| 10 | `cfg_3721` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=120, side=both, target=far, stop=ext, invalidate=off, open_dist=any | 114/0/53/87 | 254 | 31.6% | 5.7% | 1.47 | -5.5% | 308 | 1.76 | 7.7% | 112.8 | 3/3 | 1.00 | 0.99 | 0.47 | 4 | 6.4% | 0.79 | 0.37 | 29.7% | 27.7% | 31.7% | 28.1%/24.2% | 11.7 (interpolated) | pass | 0.673 (unverified) | 0.05 |
| 11 | `cfg_880b` | timeframe=1min, profile=tpo, va=0.7, accept=60m, window=270, side=short, target=beyond, stop=va1.0, invalidate=off, open_dist=any | 57/0/40/28 | 125 | 20.8% | 3.9% | 1.28 | -2.3% | 218 | 2.34 | 3.8% | 55.1 | 4/4 | 1.00 | 0.97 | 0.31 | 5 | 10.4% | 0.47 | 0.50 | 20.1% | 19.6% | 20.7% | 19.0%/15.6% | 16.3 (interpolated) | pass | 0.491 (unverified) | 0.37 |
| 12 | `cfg_b53e` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=any | 131/0/76/93 | 300 | 29.4% | 5.3% | 1.30 | -4.9% | 237 | 1.57 | 9.1% | 133.9 | 3/3 | 1.00 | 0.86 | 0.43 | 4 | 5.9% | 0.79 | 0.40 | 27.3% | 25.3% | 29.0% | 26.5%/21.8% | 9.9 (interpolated) | pass | 0.504 (unverified) | -0.03 |
| 13 | `cfg_0ea3` | timeframe=1min, profile=tpo, va=0.5, accept=15m, window=270, side=short, target=beyond, stop=ext, invalidate=off, open_dist=far | 78/0/12/20 | 110 | 13.7% | 2.6% | 1.30 | -2.1% | 307 | 2.32 | 2.0% | 48.7 | 3/3 | 1.00 | 1.25 | 0.04 | 4 | 4.7% | 0.64 | 0.48 | 13.0% | 12.3% | 12.3% | 12.4%/10.8% | 12.9 (interpolated) | pass | 0.504 (unverified) | 0.34 |
| 14 | `cfg_027f` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=270, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/110/101/89 | 300 | 29.3% | 5.3% | 1.19 | -4.6% | 281 | 1.64 | 9.4% | 132.1 | 3/3 | 1.00 | 0.97 | 0.22 | 5 | 18.7% | 0.33 | 0.44 | 27.6% | 26.0% | 27.0% | 26.2%/21.6% | 10.0 (interpolated) | pass | 0.392 (unverified) | 0.31 |
| 15 | `cfg_6a63` | timeframe=1min, profile=tpo, va=0.8, accept=15m, window=120, side=both, target=far, stop=va1.0, invalidate=off, open_dist=any | 134/0/59/69 | 262 | 25.8% | 4.7% | 1.14 | -4.4% | 362 | 1.52 | 8.2% | 117.3 | 3/3 | 1.00 | 1.03 | 0.11 | 3 | 6.8% | 0.74 | 0.43 | 23.7% | 22.6% | 26.4% | 22.8%/18.6% | 10.0 (interpolated) | pass | 0.370 (unverified) | 0.43 |
| 16 | `cfg_3ccf` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 78/0/38/39 | 155 | 18.3% | 3.4% | 1.27 | -3.2% | 312 | 1.91 | 4.4% | 68.2 | 3/3 | 1.00 | 0.99 | 0.28 | 4 | 6.6% | 0.62 | 0.47 | 17.5% | 16.5% | 17.7% | 16.6%/14.3% | 12.2 (interpolated) | pass | 0.478 (unverified) | 0.54 |
| 17 | `cfg_04ab` | timeframe=1min, profile=tpo, va=0.6, accept=15m, window=270, side=short, target=beyond, stop=ext, invalidate=off, open_dist=far | 65/0/23/13 | 101 | 14.2% | 2.7% | 1.32 | -1.9% | 307 | 2.38 | 2.6% | 44.6 | 4/4 | 1.00 | 1.07 | 0.25 | 4 | 6.8% | 0.51 | 0.48 | 13.7% | 13.0% | 12.7% | 12.5%/9.8% | 14.8 (interpolated) | pass | 0.526 (unverified) | 0.10 |
| 18 | `cfg_8831` | timeframe=1min, profile=tpo, va=0.5, accept=60m, window=270, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 57/0/5/61 | 123 | 12.3% | 2.4% | 1.26 | -1.9% | 314 | 2.25 | 1.4% | 54.6 | 3/3 | 1.00 | 0.84 | 0.42 | 5 | 5.8% | 0.51 | 0.53 | 11.8% | 11.1% | 4.6% | 11.1%/9.1% | 10.7 (interpolated) | pass | 0.466 (unverified) | 0.70 |
| 19 | `cfg_3330` | timeframe=1min, profile=vol, va=0.7, accept=15m, window=120, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=far | 0/0/48/65 | 113 | 20.3% | 3.8% | 1.19 | -3.8% | 349 | 2.25 | 4.0% | 50.5 | 4/4 | 1.00 | 0.99 | 0.21 | 5 | 11.4% | 0.44 | 0.55 | 19.6% | 18.9% | 20.0% | 18.3%/15.2% | 17.7 (interpolated) | pass | 0.386 (unverified) | 0.48 |
| 20 | `cfg_5b74` | timeframe=1min, profile=vol, va=0.7, accept=15m, window=270, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=far | 0/0/67/86 | 153 | 20.8% | 3.8% | 1.14 | -4.6% | 330 | 1.96 | 5.1% | 68.7 | 4/4 | 1.00 | 1.01 | 0.14 | 4 | 9.9% | 0.52 | 0.55 | 19.8% | 18.6% | 19.6% | 18.5%/15.8% | 13.4 (interpolated) | pass | 0.339 (unverified) | 0.56 |
| 21 | `cfg_9010` | timeframe=1min, profile=vol, va=0.5, accept=15m, window=270, side=short, target=beyond, stop=ext, invalidate=off, open_dist=far | 77/0/25/11 | 113 | 14.6% | 2.8% | 1.31 | -2.2% | 281 | 2.20 | 2.8% | 49.9 | 3/3 | 1.00 | 0.96 | 0.35 | 4 | 7.2% | 0.49 | 0.43 | 13.9% | 13.1% | 14.1% | 13.3%/11.6% | 13.5 (interpolated) | pass | 0.514 (unverified) | -0.09 |
| 22 | `cfg_0762` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=120, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/92/84/78 | 254 | 26.9% | 4.9% | 1.15 | -5.4% | 405 | 1.69 | 8.3% | 112.0 | 3/3 | 1.00 | 1.01 | 0.14 | 5 | 16.9% | 0.35 | 0.48 | 24.8% | 23.0% | 24.1% | 23.9%/17.6% | 10.4 (interpolated) | pass | 0.351 (unverified) | 0.35 |
| 23 | `cfg_1aff` | timeframe=1min, profile=tpo, va=0.8, accept=15m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=any | 158/0/82/79 | 319 | 27.1% | 4.9% | 1.13 | -3.5% | 196 | 1.46 | 9.8% | 142.8 | 3/3 | 1.00 | 1.14 | -0.02 | 3 | 7.0% | 0.74 | 0.40 | 25.0% | 23.2% | 28.0% | 23.9%/20.0% | 8.6 (interpolated) | pass | 0.355 (unverified) | 0.45 |
| 24 | `cfg_ee6a` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=120, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 67/0/27/38 | 132 | 16.0% | 3.0% | 1.19 | -3.1% | 311 | 1.95 | 3.7% | 58.1 | 3/3 | 1.00 | 0.93 | 0.26 | 4 | 5.7% | 0.62 | 0.53 | 15.3% | 14.4% | 15.7% | 14.1%/12.1% | 12.4 (interpolated) | pass | 0.396 (unverified) | 0.40 |
| 25 | `cfg_a194` | timeframe=1min, profile=tpo, va=0.7, accept=2x30m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=any | 132/0/32/46 | 210 | 16.0% | 3.0% | 1.23 | -2.7% | 329 | 1.73 | 4.4% | 91.9 | 5/5 | 1.00 | 0.67 | 0.56 | 5 | 3.5% | 0.76 | 0.46 | 14.7% | 13.6% | 16.6% | 14.2%/12.1% | 8.2 (interpolated) | pass | 0.443 (unverified) | 0.26 |
| 26 | `cfg_a665` | timeframe=1min, profile=range, va=0.8, accept=2x30m, window=270, side=both, target=far, stop=va0.5, invalidate=on, open_dist=any | 99/45/25/58 | 227 | 16.1% | 3.0% | 1.09 | -2.1% | 242 | 1.62 | 4.3% | 100.4 | 4/4 | 1.00 | 0.69 | 0.40 | 5 | 5.8% | 0.63 | 0.57 | 15.0% | 13.8% | 16.1% | 15.0%/12.6% | 8.0 (interpolated) | pass | 0.287 (unverified) | 0.28 |
| 27 | `cfg_d151` | timeframe=1min, profile=tpo, va=0.5, accept=30m, window=270, side=short, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 66/19/3/68 | 156 | 11.9% | 2.3% | 1.15 | -2.1% | 134 | 1.96 | 1.4% | 69.1 | 4/4 | 1.00 | 0.90 | 0.25 | 5 | 6.5% | 0.43 | 0.59 | 11.2% | 10.4% | 9.7% | 11.0%/8.5% | 8.3 (interpolated) | pass | 0.362 (unverified) | 0.30 |
| 28 | `cfg_9626` | timeframe=1min, profile=range, va=0.7, accept=60m, window=270, side=short, target=far, stop=va1.0, invalidate=off, open_dist=any | 82/0/33/22 | 137 | 14.1% | 2.7% | 1.15 | -2.4% | 161 | 1.98 | 3.5% | 60.2 | 4/4 | 1.00 | 0.75 | 0.40 | 4 | 4.4% | 0.68 | 0.57 | 13.4% | 12.5% | 13.0% | 12.6%/10.2% | 11.0 (interpolated) | pass | 0.342 (unverified) | 0.47 |
| 29 | `cfg_fbf0` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=270, side=short, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/106/65 | 171 | 24.5% | 4.5% | 1.17 | -6.3% | 172 | 1.78 | 8.3% | 75.4 | 4/4 | 1.00 | 0.99 | 0.18 | 5 | 16.2% | 0.29 | 0.44 | 23.4% | 22.6% | 21.7% | 22.2%/17.8% | 14.2 (interpolated) | pass | 0.388 (unverified) | 0.40 |
| 30 | `cfg_b3c9` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=270, side=short, target=far, stop=ext, invalidate=on, open_dist=any | 70/64/7/14 | 155 | 13.9% | 2.6% | 1.14 | -2.0% | 312 | 1.83 | 2.5% | 68.9 | 3/3 | 1.00 | 0.91 | 0.22 | 5 | 8.3% | 0.39 | 0.54 | 13.1% | 12.2% | 13.3% | 12.9%/10.5% | 9.6 (interpolated) | pass | 0.342 (unverified) | 0.00 |
| 31 | `cfg_f90f` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=270, side=both, target=far, stop=va1.0, invalidate=on, open_dist=far | 52/44/5/1 | 102 | 10.7% | 2.1% | 1.17 | -1.2% | 134 | 2.21 | 1.7% | 45.0 | 3/3 | 1.00 | 0.92 | 0.25 | 5 | 6.7% | 0.38 | 0.53 | 10.2% | 9.7% | 10.2% | 9.8%/8.1% | 11.3 (interpolated) | pass | 0.372 (unverified) | -0.10 |
| 32 | `cfg_2c13` | timeframe=1min, profile=tpo, va=0.8, accept=30m, window=120, side=both, target=far, stop=va0.5, invalidate=on, open_dist=near | 60/38/6/42 | 146 | 15.2% | 2.9% | 1.07 | -2.8% | 372 | 1.83 | 2.4% | 63.7 | 4/4 | 1.00 | 0.67 | 0.39 | 3 | 3.3% | 0.78 | 0.62 | 14.2% | 13.3% | 13.4% | 13.3%/10.7% | 10.7 (interpolated) | pass | 0.275 (unverified) | 0.64 |
| 33 | `cfg_c130` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=far | 115/0/20/47 | 182 | 12.3% | 2.3% | 1.16 | -2.2% | 206 | 1.69 | 3.0% | 80.5 | 4/4 | 1.00 | 0.90 | 0.26 | 5 | 6.4% | 0.46 | 0.48 | 11.3% | 10.3% | 12.2% | 11.4%/9.6% | 7.7 (interpolated) | pass | 0.379 (unverified) | 0.54 |
| 34 | `cfg_9248` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=120, side=both, target=far, stop=va0.5, invalidate=on, open_dist=any | 92/87/15/60 | 254 | 17.7% | 3.3% | 1.06 | -3.6% | 178 | 1.54 | 4.3% | 111.9 | 3/3 | 1.00 | 0.97 | 0.09 | 5 | 6.7% | 0.61 | 0.57 | 15.9% | 14.5% | 17.1% | 15.7%/12.9% | 7.4 (interpolated) | pass | 0.279 (unverified) | 0.28 |
| 35 | `cfg_5fda` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=270, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/62/99 | 161 | 19.6% | 3.6% | 1.14 | -5.7% | 438 | 1.91 | 5.4% | 71.7 | 5/5 | 1.00 | 0.99 | 0.15 | 4 | 11.2% | 0.43 | 0.51 | 18.3% | 17.4% | 15.2% | 17.2%/13.7% | 12.1 (interpolated) | pass | 0.335 (unverified) | 0.58 |
| 36 | `cfg_2432` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=270, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 71/0/14/76 | 161 | 14.5% | 2.7% | 1.20 | -2.5% | 283 | 1.80 | 2.7% | 71.4 | 5/5 | 1.00 | 0.85 | 0.35 | 5 | 8.7% | 0.40 | 0.44 | 13.3% | 12.4% | 9.8% | 12.8%/10.6% | 9.4 (interpolated) | pass | 0.410 (unverified) | 0.30 |
| 37 | `cfg_b11e` | timeframe=1min, profile=range, va=0.7, accept=60m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=any | 155/0/58/53 | 266 | 19.9% | 3.7% | 1.13 | -2.2% | 153 | 1.55 | 6.8% | 116.8 | 4/4 | 1.00 | 0.69 | 0.45 | 5 | 10.1% | 0.46 | 0.44 | 18.6% | 17.0% | 18.0% | 18.4%/14.6% | 8.1 (interpolated) | pass | 0.355 (unverified) | 0.17 |
| 38 | `cfg_e851` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=270, side=both, target=far, stop=ext, invalidate=on, open_dist=any | 113/131/20/36 | 300 | 19.8% | 3.7% | 1.11 | -2.9% | 111 | 1.51 | 5.3% | 132.5 | 3/3 | 1.00 | 0.81 | 0.29 | 5 | 9.2% | 0.52 | 0.51 | 17.9% | 15.9% | 19.1% | 18.1%/14.4% | 7.0 (interpolated) | pass | 0.325 (unverified) | 0.08 |
| 39 | `cfg_b9cc` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=270, side=both, target=far, stop=ext, invalidate=on, open_dist=far | 52/44/5/1 | 102 | 10.6% | 2.0% | 1.15 | -1.2% | 134 | 2.19 | 1.7% | 44.9 | 3/3 | 1.00 | 0.87 | 0.28 | 5 | 6.6% | 0.38 | 0.54 | 10.0% | 9.5% | 10.2% | 9.8%/8.3% | 11.1 (interpolated) | pass | 0.358 (unverified) | -0.10 |
| 40 | `cfg_0cda` | timeframe=1min, profile=tpo, va=0.7, accept=60m, window=270, side=short, target=far, stop=ext, invalidate=on, open_dist=any | 74/38/4/7 | 123 | 9.6% | 1.8% | 1.09 | -1.5% | 231 | 1.97 | 1.5% | 54.1 | 4/4 | 1.00 | 0.95 | 0.14 | 4 | 5.0% | 0.46 | 0.56 | 8.9% | 8.3% | 9.3% | 8.5%/6.8% | 8.6 (interpolated) | pass | 0.299 (unverified) | 0.32 |
| 41 | `cfg_83b0` | timeframe=1min, profile=tpo, va=0.8, accept=2x30m, window=270, side=short, target=far, stop=va1.0, invalidate=off, open_dist=any | 64/0/29/17 | 110 | 8.9% | 1.7% | 1.07 | -1.5% | 212 | 1.91 | 2.6% | 48.7 | 4/4 | 1.00 | 1.27 | -0.20 | 3 | 3.0% | 0.66 | 0.52 | 8.4% | 7.8% | 9.0% | 8.1%/6.6% | 9.0 (interpolated) | pass | 0.298 (unverified) | 0.45 |
| 42 | `cfg_f45d` | timeframe=1min, profile=tpo, va=0.7, accept=60m, window=270, side=short, target=far, stop=va1.0, invalidate=on, open_dist=any | 74/39/4/6 | 123 | 9.3% | 1.8% | 1.05 | -1.6% | 231 | 1.92 | 1.5% | 54.1 | 4/4 | 1.00 | 0.92 | 0.13 | 4 | 4.9% | 0.46 | 0.58 | 8.7% | 8.0% | 9.0% | 8.3%/6.7% | 8.4 (interpolated) | pass | 0.267 (unverified) | 0.34 |
| 43 | `cfg_0cef` | timeframe=1min, profile=tpo, va=0.6, accept=15m, window=270, side=short, target=beyond, stop=ext, invalidate=off, open_dist=any | 100/0/34/51 | 185 | 17.2% | 3.2% | 1.12 | -2.6% | 312 | 1.69 | 4.7% | 81.7 | 4/4 | 1.00 | 0.93 | 0.19 | 4 | 7.6% | 0.53 | 0.51 | 16.3% | 15.3% | 15.3% | 15.6%/13.2% | 9.9 (interpolated) | pass | 0.338 (unverified) | 0.21 |
| 44 | `cfg_532c` | timeframe=1min, profile=tpo, va=0.5, accept=30m, window=270, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 68/0/6/82 | 156 | 11.8% | 2.3% | 1.10 | -2.1% | 314 | 1.88 | 1.7% | 68.6 | 4/4 | 1.00 | 0.87 | 0.23 | 4 | 6.5% | 0.45 | 0.59 | 10.9% | 9.9% | 9.5% | 10.8%/8.7% | 8.1 (interpolated) | pass | 0.326 (unverified) | 0.17 |
| 45 | `cfg_024a` | timeframe=1min, profile=vol, va=0.8, accept=60m, window=120, side=both, target=far, stop=ext, invalidate=on, open_dist=any | 89/74/21/15 | 199 | 15.0% | 2.8% | 1.09 | -3.2% | 371 | 1.61 | 4.5% | 88.1 | 3/3 | 1.00 | 0.93 | 0.15 | 4 | 5.9% | 0.61 | 0.51 | 13.7% | 13.0% | 14.4% | 13.5%/10.7% | 8.4 (interpolated) | pass | 0.305 (unverified) | -0.02 |
| 46 | `cfg_667e` | timeframe=1min, profile=vol, va=0.7, accept=15m, window=270, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/75/94 | 169 | 19.5% | 3.6% | 1.07 | -4.4% | 159 | 1.72 | 6.3% | 74.8 | 4/4 | 1.00 | 0.94 | 0.13 | 5 | 13.2% | 0.31 | 0.53 | 18.6% | 17.4% | 14.9% | 17.7%/14.0% | 11.6 (interpolated) | pass | 0.279 (unverified) | 0.66 |
| 47 | `cfg_9e88` | timeframe=1min, profile=range, va=0.5, accept=30m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=any | 247/0/38/58 | 343 | 16.0% | 3.0% | 1.08 | -4.0% | 166 | 1.44 | 5.2% | 151.7 | 4/4 | 1.00 | 0.67 | 0.42 | 5 | 9.8% | 0.36 | 0.37 | 14.1% | 12.3% | 14.3% | 14.4%/11.8% | 5.5 (interpolated) | pass | 0.328 (unverified) | 0.20 |
| 48 | `cfg_3074` | timeframe=1min, profile=tpo, va=0.7, accept=2x30m, window=270, side=both, target=far, stop=ext, invalidate=on, open_dist=any | 123/61/13/13 | 210 | 12.3% | 2.4% | 1.18 | -1.5% | 237 | 1.66 | 3.0% | 92.5 | 5/5 | 0.80 | 0.66 | 0.51 | 5 | 5.4% | 0.54 | 0.44 | 10.9% | 9.9% | 12.8% | 11.2%/9.1% | 6.6 (interpolated) | pass | 0.394 (unverified) | 0.34 |
| 49 | `cfg_81fb` | timeframe=1min, profile=tpo, va=0.8, accept=15m, window=270, side=short, target=beyond, stop=ext, invalidate=on, open_dist=any | 53/72/12/16 | 153 | 14.8% | 2.8% | 1.06 | -4.6% | 244 | 1.71 | 3.0% | 68.1 | 3/3 | 1.00 | 0.85 | 0.21 | 5 | 6.8% | 0.50 | 0.52 | 14.1% | 13.1% | 13.4% | 13.5%/10.7% | 10.3 (interpolated) | pass | 0.275 (unverified) | 0.29 |
| 50 | `cfg_4c66` | timeframe=1min, profile=vol, va=0.7, accept=15m, window=120, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 72/0/20/21 | 113 | 12.3% | 2.4% | 1.11 | -2.9% | 329 | 1.87 | 3.0% | 50.1 | 4/4 | 1.00 | 1.05 | 0.05 | 5 | 6.3% | 0.48 | 0.53 | 11.8% | 11.1% | 13.3% | 11.0%/9.3% | 11.7 (interpolated) | pass | 0.327 (unverified) | 1.13 |
| 51 | `cfg_4098` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=270, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=any | 137/0/69/106 | 312 | 24.4% | 4.5% | 1.12 | -3.9% | 129 | 1.47 | 8.9% | 137.0 | 5/5 | 1.00 | 0.66 | 0.46 | 5 | 9.6% | 0.56 | 0.34 | 22.9% | 21.1% | 25.1% | 21.6%/18.3% | 8.3 (interpolated) | pass | 0.348 (unverified) | 0.10 |
| 52 | `cfg_bddd` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=270, side=short, target=far, stop=va1.0, invalidate=on, open_dist=any | 70/77/7/1 | 155 | 13.4% | 2.5% | 1.08 | -2.0% | 312 | 1.77 | 2.6% | 68.9 | 3/3 | 1.00 | 0.77 | 0.31 | 4 | 7.7% | 0.41 | 0.56 | 12.5% | 11.8% | 12.7% | 12.0%/10.3% | 9.2 (interpolated) | pass | 0.293 (unverified) | 0.02 |
| 53 | `cfg_06bd` | timeframe=1min, profile=tpo, va=0.7, accept=2x30m, window=270, side=short, target=far, stop=va0.5, invalidate=on, open_dist=any | 62/16/3/22 | 103 | 7.1% | 1.4% | 1.08 | -1.5% | 332 | 1.94 | 1.2% | 45.1 | 5/5 | 0.80 | 0.74 | 0.34 | 5 | 3.9% | 0.45 | 0.53 | 6.6% | 5.8% | 7.9% | 6.3%/4.9% | 7.8 (interpolated) | pass | 0.305 (unverified) | 0.34 |
| 54 | `cfg_1413` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=270, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/61/55/39 | 155 | 18.8% | 3.5% | 1.06 | -4.2% | 449 | 1.86 | 5.3% | 69.2 | 3/3 | 1.00 | 0.90 | 0.16 | 4 | 10.0% | 0.43 | 0.58 | 17.6% | 16.4% | 16.7% | 16.6%/13.4% | 12.4 (interpolated) | pass | 0.264 (unverified) | 0.33 |
| 55 | `cfg_d296` | timeframe=1min, profile=tpo, va=0.8, accept=60m, window=270, side=short, target=far, stop=ext, invalidate=on, open_dist=any | 68/48/4/6 | 126 | 10.3% | 2.0% | 1.02 | -2.0% | 198 | 1.84 | 1.6% | 55.9 | 3/3 | 1.00 | 0.97 | 0.05 | 5 | 4.6% | 0.54 | 0.61 | 9.5% | 8.7% | 10.1% | 9.2%/7.1% | 9.0 (interpolated) | pass | 0.231 (unverified) | 0.45 |
| 56 | `cfg_c93f` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=270, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/184/128 | 312 | 32.1% | 5.7% | 1.14 | -5.9% | 103 | 1.51 | 13.9% | 138.9 | 5/5 | 1.00 | 0.68 | 0.46 | 5 | 17.3% | 0.42 | 0.38 | 30.0% | 27.6% | 31.7% | 28.0%/23.3% | 10.1 (interpolated) | pass | 0.357 (unverified) | 0.24 |
| 57 | `cfg_30c6` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=270, side=short, target=eod, stop=ext, invalidate=on, open_dist=any | 0/76/58/21 | 155 | 18.9% | 3.5% | 1.07 | -4.6% | 449 | 1.85 | 5.5% | 69.1 | 3/3 | 1.00 | 0.88 | 0.19 | 4 | 10.3% | 0.41 | 0.58 | 17.8% | 17.0% | 18.0% | 17.1%/12.9% | 12.4 (interpolated) | pass | 0.269 (unverified) | 0.12 |
| 58 | `cfg_e57e` | timeframe=1min, profile=tpo, va=0.7, accept=2x30m, window=270, side=both, target=beyond, stop=ext, invalidate=off, open_dist=near | 41/0/34/35 | 110 | 15.2% | 2.9% | 1.11 | -2.4% | 299 | 1.88 | 3.6% | 48.6 | 5/5 | 1.00 | 0.20 | 0.91 | 3 | 5.3% | 0.65 | 0.58 | 14.7% | 14.1% | 15.3% | 13.8%/10.3% | 13.8 (interpolated) | pass | 0.316 (unverified) | -0.14 |
| 59 | `cfg_bb30` | timeframe=1min, profile=tpo, va=0.7, accept=15m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 110/0/23/42 | 175 | 13.4% | 2.6% | 1.06 | -2.2% | 307 | 1.66 | 3.4% | 77.4 | 4/4 | 1.00 | 0.82 | 0.24 | 4 | 3.7% | 0.71 | 0.53 | 12.6% | 11.5% | 11.6% | 11.8%/9.3% | 8.3 (interpolated) | pass | 0.289 (unverified) | 0.64 |
| 60 | `cfg_4879` | timeframe=1min, profile=tpo, va=0.7, accept=2x30m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=any | 132/0/42/36 | 210 | 13.1% | 2.5% | 1.08 | -2.3% | 242 | 1.59 | 4.7% | 92.3 | 5/5 | 1.00 | 0.45 | 0.63 | 5 | 3.0% | 0.76 | 0.48 | 12.1% | 11.0% | 13.6% | 12.0%/9.5% | 7.0 (interpolated) | pass | 0.315 (unverified) | 0.00 |
| 61 | `cfg_bb38` | timeframe=1min, profile=tpo, va=0.7, accept=2x30m, window=270, side=both, target=far, stop=va1.0, invalidate=on, open_dist=any | 123/54/12/21 | 210 | 11.5% | 2.2% | 1.09 | -1.7% | 237 | 1.60 | 3.0% | 92.5 | 5/5 | 0.80 | 0.60 | 0.49 | 5 | 5.4% | 0.51 | 0.46 | 10.4% | 9.3% | 12.0% | 10.7%/8.7% | 6.2 (interpolated) | pass | 0.323 (unverified) | 0.32 |
| 62 | `cfg_4a00` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=270, side=both, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 59/109/48/84 | 300 | 21.3% | 3.9% | 1.04 | -4.7% | 349 | 1.48 | 7.2% | 132.9 | 3/3 | 1.00 | 0.85 | 0.18 | 5 | 12.6% | 0.36 | 0.52 | 18.9% | 17.2% | 19.2% | 19.2%/14.8% | 7.6 (interpolated) | pass | 0.258 (unverified) | 0.17 |
| 63 | `cfg_5455` | timeframe=1min, profile=tpo, va=0.8, accept=15m, window=270, side=short, target=eod, stop=ext, invalidate=on, open_dist=any | 0/78/56/19 | 153 | 18.0% | 3.4% | 1.04 | -5.8% | 478 | 1.79 | 5.3% | 68.2 | 3/3 | 1.00 | 0.85 | 0.18 | 4 | 8.8% | 0.47 | 0.62 | 17.2% | 16.3% | 16.7% | 16.2%/13.0% | 12.3 (interpolated) | pass | 0.243 (unverified) | 0.37 |
| 64 | `cfg_981a` | timeframe=1min, profile=tpo, va=0.7, accept=2x30m, window=270, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=near | 42/0/34/34 | 110 | 17.3% | 3.2% | 1.10 | -4.2% | 299 | 1.91 | 3.6% | 48.4 | 5/5 | 1.00 | 0.52 | 0.58 | 4 | 4.0% | 0.76 | 0.60 | 16.3% | 15.5% | 17.6% | 15.6%/12.2% | 15.4 (interpolated) | pass | 0.300 (unverified) | 0.02 |
| 65 | `cfg_3664` | timeframe=1min, profile=range, va=0.7, accept=60m, window=270, side=both, target=far, stop=va0.5, invalidate=on, open_dist=any | 133/41/15/77 | 266 | 16.5% | 3.1% | 1.13 | -2.9% | 154 | 1.58 | 3.8% | 117.5 | 4/4 | 1.00 | 0.73 | 0.41 | 5 | 12.0% | 0.26 | 0.51 | 14.8% | 13.4% | 15.3% | 14.8%/12.4% | 6.8 (interpolated) | pass | 0.339 (unverified) | -0.05 |
| 66 | `cfg_dcf4` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 55/0/7/56 | 118 | 12.0% | 2.3% | 1.11 | -2.5% | 93 | 1.88 | 1.9% | 51.7 | 5/5 | 1.00 | 0.76 | 0.34 | 5 | 6.3% | 0.48 | 0.51 | 11.3% | 10.6% | 9.2% | 10.8%/9.3% | 10.9 (interpolated) | pass | 0.320 (unverified) | 0.51 |
| 67 | `cfg_1e79` | timeframe=1min, profile=tpo, va=0.8, accept=60m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=any | 132/0/64/58 | 254 | 17.5% | 3.3% | 0.95 | -4.5% | 263 | 1.46 | 7.1% | 111.6 | 3/3 | 1.00 | 0.71 | 0.24 | 3 | 3.1% | 0.82 | 0.50 | 16.2% | 14.7% | 16.1% | 15.8%/12.7% | 7.5 (interpolated) | pass | 0.224 (unverified) | 0.51 |
| 68 | `cfg_94f6` | timeframe=1min, profile=tpo, va=0.8, accept=60m, window=270, side=short, target=far, stop=va1.0, invalidate=on, open_dist=any | 68/49/4/5 | 126 | 10.0% | 1.9% | 1.00 | -2.0% | 198 | 1.81 | 1.6% | 56.0 | 3/3 | 1.00 | 0.93 | 0.06 | 5 | 4.4% | 0.55 | 0.62 | 9.3% | 8.5% | 9.9% | 9.2%/7.6% | 8.8 (interpolated) | pass | 0.215 (unverified) | 0.43 |
| 69 | `cfg_e4f2` | timeframe=1min, profile=vol, va=0.8, accept=30m, window=120, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/66/85/81 | 232 | 24.1% | 4.4% | 1.01 | -6.9% | 493 | 1.59 | 7.9% | 103.9 | 4/4 | 1.00 | 0.88 | 0.12 | 3 | 11.5% | 0.53 | 0.58 | 22.7% | 21.3% | 21.7% | 22.2%/18.0% | 10.7 (interpolated) | pass | 0.222 (unverified) | 0.25 |
| 70 | `cfg_6628` | timeframe=1min, profile=tpo, va=0.8, accept=2x30m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 64/0/30/16 | 110 | 8.1% | 1.6% | 0.99 | -1.7% | 212 | 1.81 | 2.6% | 48.7 | 4/4 | 1.00 | 1.17 | -0.18 | 3 | 2.2% | 0.73 | 0.55 | 7.5% | 6.9% | 9.0% | 7.3%/5.6% | 8.4 (interpolated) | pass | 0.239 (unverified) | 0.49 |
| 71 | `cfg_eaf1` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=270, side=short, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 67/29/9/56 | 161 | 12.3% | 2.4% | 1.11 | -2.6% | 314 | 1.76 | 2.3% | 70.7 | 5/5 | 0.80 | 0.88 | 0.23 | 5 | 7.8% | 0.37 | 0.49 | 11.6% | 10.5% | 8.4% | 11.1%/8.7% | 8.5 (interpolated) | pass | 0.325 (unverified) | 0.25 |
| 72 | `cfg_eeb8` | timeframe=1min, profile=vol, va=0.8, accept=60m, window=120, side=both, target=far, stop=va1.0, invalidate=on, open_dist=any | 89/79/21/10 | 199 | 14.3% | 2.7% | 1.04 | -3.4% | 357 | 1.57 | 4.5% | 88.2 | 3/3 | 1.00 | 0.89 | 0.14 | 4 | 5.5% | 0.61 | 0.53 | 13.3% | 12.6% | 13.6% | 13.3%/10.8% | 8.2 (interpolated) | pass | 0.266 (unverified) | -0.13 |
| 73 | `cfg_c043` | timeframe=1min, profile=range, va=0.7, accept=60m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=any | 151/0/67/48 | 266 | 18.7% | 3.5% | 1.09 | -2.8% | 206 | 1.52 | 6.8% | 116.9 | 4/4 | 1.00 | 0.66 | 0.43 | 5 | 8.4% | 0.53 | 0.47 | 17.2% | 15.6% | 17.5% | 16.7%/13.4% | 7.7 (interpolated) | pass | 0.318 (unverified) | -0.18 |
| 74 | `cfg_9153` | timeframe=1min, profile=tpo, va=0.8, accept=15m, window=270, side=short, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/110/43 | 153 | 21.5% | 4.0% | 1.01 | -5.4% | 159 | 1.67 | 8.5% | 67.9 | 3/3 | 1.00 | 0.73 | 0.27 | 4 | 10.6% | 0.46 | 0.52 | 20.7% | 19.9% | 21.0% | 19.3%/14.9% | 14.2 (interpolated) | pass | 0.254 (unverified) | 0.41 |
| 75 | `cfg_be16` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=far | 79/0/30/57 | 166 | 15.6% | 2.9% | 1.06 | -3.0% | 198 | 1.59 | 4.4% | 73.5 | 5/5 | 1.00 | 0.86 | 0.20 | 5 | 6.7% | 0.56 | 0.53 | 14.5% | 13.5% | 15.6% | 13.8%/11.0% | 9.9 (interpolated) | pass | 0.283 (unverified) | 0.41 |
| 76 | `cfg_483e` | timeframe=1min, profile=vol, va=0.7, accept=15m, window=120, side=both, target=beyond, stop=va0.5, invalidate=off, open_dist=far | 40/0/14/59 | 113 | 12.4% | 2.4% | 0.98 | -3.8% | 330 | 1.82 | 2.3% | 50.6 | 4/4 | 1.00 | 0.89 | 0.09 | 3 | 7.1% | 0.43 | 0.67 | 11.9% | 11.3% | 12.7% | 10.9%/8.6% | 11.3 (interpolated) | pass | 0.205 (unverified) | 0.49 |
| 77 | `cfg_b4d9` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=120, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 92/0/12/30 | 134 | 10.7% | 2.1% | 1.07 | -2.0% | 289 | 1.75 | 2.4% | 58.9 | 4/4 | 1.00 | 0.94 | 0.12 | 4 | 2.0% | 0.80 | 0.46 | 10.0% | 9.4% | 10.2% | 10.0%/7.9% | 9.0 (interpolated) | pass | 0.305 (unverified) | 0.51 |
| 78 | `cfg_ab11` | timeframe=1min, profile=tpo, va=0.7, accept=15m, window=270, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/40/54/81 | 175 | 18.1% | 3.4% | 1.05 | -6.0% | 473 | 1.78 | 4.9% | 77.8 | 4/4 | 1.00 | 0.84 | 0.21 | 4 | 10.6% | 0.38 | 0.58 | 17.1% | 16.0% | 19.3% | 16.1%/13.5% | 10.9 (interpolated) | pass | 0.256 (unverified) | 0.48 |
| 79 | `cfg_8867` | timeframe=1min, profile=vol, va=0.5, accept=15m, window=270, side=short, target=beyond, stop=ext, invalidate=on, open_dist=far | 61/48/2/2 | 113 | 9.5% | 1.8% | 1.07 | -1.3% | 219 | 1.97 | 1.3% | 49.5 | 3/3 | 1.00 | 0.82 | 0.25 | 5 | 6.2% | 0.34 | 0.56 | 8.8% | 8.3% | 8.9% | 8.5%/6.5% | 9.3 (interpolated) | pass | 0.289 (unverified) | 0.03 |
| 80 | `cfg_1ce5` | timeframe=1min, profile=range, va=0.7, accept=30m, window=270, side=short, target=far, stop=va1.0, invalidate=off, open_dist=any | 93/0/40/30 | 163 | 13.6% | 2.6% | 1.02 | -3.7% | 209 | 1.65 | 4.7% | 71.3 | 5/5 | 1.00 | 0.93 | 0.09 | 4 | 6.6% | 0.51 | 0.57 | 12.7% | 11.6% | 11.9% | 12.5%/8.9% | 8.9 (interpolated) | pass | 0.245 (unverified) | 0.13 |
| 81 | `cfg_72cc` | timeframe=1min, profile=tpo, va=0.5, accept=15m, window=270, side=short, target=beyond, stop=va1.0, invalidate=on, open_dist=any | 93/49/3/37 | 182 | 12.5% | 2.4% | 1.06 | -2.8% | 178 | 1.72 | 1.7% | 80.3 | 3/3 | 1.00 | 0.91 | 0.15 | 5 | 6.9% | 0.43 | 0.55 | 11.5% | 10.6% | 10.8% | 11.4%/9.1% | 7.5 (interpolated) | pass | 0.304 (unverified) | 0.42 |
| 82 | `cfg_4861` | timeframe=1min, profile=vol, va=0.5, accept=60m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 108/0/23/15 | 146 | 8.9% | 1.7% | 1.05 | -2.6% | 206 | 1.74 | 2.7% | 64.4 | 3/3 | 1.00 | 0.92 | 0.13 | 4 | 3.6% | 0.58 | 0.44 | 8.0% | 7.4% | 8.3% | 7.9%/6.1% | 7.1 (interpolated) | pass | 0.310 (unverified) | 0.11 |
| 83 | `cfg_945d` | timeframe=1min, profile=tpo, va=0.8, accept=15m, window=270, side=short, target=far, stop=ext, invalidate=on, open_dist=any | 76/60/3/13 | 152 | 10.9% | 2.1% | 1.03 | -3.2% | 187 | 1.66 | 1.7% | 67.4 | 3/3 | 1.00 | 0.87 | 0.17 | 5 | 5.8% | 0.44 | 0.48 | 10.0% | 9.2% | 9.6% | 9.8%/7.8% | 7.9 (interpolated) | pass | 0.272 (unverified) | 0.18 |
| 84 | `cfg_3505` | timeframe=1min, profile=range, va=0.7, accept=60m, window=270, side=both, target=far, stop=va0.5, invalidate=off, open_dist=any | 138/0/22/106 | 266 | 16.4% | 3.1% | 1.09 | -2.9% | 140 | 1.52 | 4.6% | 117.6 | 4/4 | 1.00 | 0.71 | 0.38 | 5 | 10.3% | 0.36 | 0.51 | 14.7% | 13.3% | 17.0% | 14.5%/12.2% | 6.7 (interpolated) | pass | 0.306 (unverified) | 0.13 |
| 85 | `cfg_ace8` | timeframe=1min, profile=vol, va=0.5, accept=15m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=far | 87/0/15/9 | 111 | 8.7% | 1.7% | 1.11 | -2.3% | 312 | 2.01 | 1.9% | 49.0 | 3/3 | 1.00 | 0.87 | 0.24 | 4 | 3.4% | 0.60 | 0.42 | 8.1% | 7.5% | 8.3% | 8.0%/6.6% | 8.7 (interpolated) | pass | 0.351 (unverified) | 0.43 |
| 86 | `cfg_9be6` | timeframe=1min, profile=tpo, va=0.7, accept=30m, window=270, side=short, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 61/26/11/63 | 161 | 13.6% | 2.6% | 0.99 | -3.7% | 319 | 1.69 | 2.2% | 71.4 | 5/5 | 1.00 | 0.80 | 0.20 | 4 | 9.0% | 0.34 | 0.61 | 12.9% | 12.1% | 16.6% | 12.6%/9.8% | 9.0 (interpolated) | pass | 0.218 (unverified) | 0.36 |
| 87 | `cfg_e997` | timeframe=1min, profile=tpo, va=0.7, accept=2x30m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=near | 67/0/17/25 | 109 | 11.8% | 2.3% | 1.04 | -1.7% | 247 | 1.88 | 2.6% | 48.2 | 5/5 | 1.00 | 0.41 | 0.63 | 4 | 3.3% | 0.70 | 0.59 | 11.2% | 10.6% | 12.4% | 10.9%/8.9% | 10.8 (interpolated) | pass | 0.267 (unverified) | -0.08 |
| 88 | `cfg_142f` | timeframe=1min, profile=tpo, va=0.5, accept=15m, window=270, side=short, target=beyond, stop=ext, invalidate=on, open_dist=any | 95/68/3/16 | 182 | 12.0% | 2.3% | 1.00 | -2.7% | 281 | 1.66 | 1.8% | 80.6 | 3/3 | 1.00 | 0.88 | 0.12 | 5 | 6.9% | 0.41 | 0.57 | 11.0% | 10.0% | 10.7% | 11.1%/8.1% | 7.2 (interpolated) | pass | 0.267 (unverified) | 0.30 |
| 89 | `cfg_acfd` | timeframe=1min, profile=tpo, va=0.8, accept=15m, window=270, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/50/52/51 | 153 | 17.9% | 3.3% | 1.02 | -5.9% | 478 | 1.79 | 4.8% | 68.2 | 3/3 | 1.00 | 0.83 | 0.19 | 4 | 9.0% | 0.46 | 0.62 | 16.8% | 16.0% | 16.7% | 16.0%/12.0% | 12.1 (interpolated) | pass | 0.234 (unverified) | 0.49 |
| 90 | `cfg_88f9` | timeframe=1min, profile=vol, va=0.7, accept=30m, window=270, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=far | 0/0/64/77 | 141 | 16.2% | 3.1% | 1.03 | -3.8% | 400 | 1.84 | 4.7% | 63.1 | 5/5 | 1.00 | 0.77 | 0.27 | 5 | 9.5% | 0.38 | 0.63 | 15.6% | 14.6% | 14.3% | 14.8%/11.8% | 11.9 (interpolated) | pass | 0.243 (unverified) | 0.50 |
| 91 | `cfg_557e` | timeframe=1min, profile=vol, va=0.8, accept=30m, window=270, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/83/105/96 | 284 | 24.4% | 4.5% | 0.97 | -6.5% | 439 | 1.49 | 9.1% | 126.8 | 4/4 | 1.00 | 0.90 | 0.06 | 3 | 9.7% | 0.55 | 0.57 | 22.2% | 20.4% | 22.7% | 22.3%/15.7% | 8.9 (interpolated) | pass | 0.199 (unverified) | 0.23 |
| 92 | `cfg_cc05` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=270, side=short, target=far, stop=va1.0, invalidate=off, open_dist=any | 114/0/20/36 | 170 | 13.0% | 2.5% | 1.14 | -1.9% | 307 | 1.70 | 3.2% | 75.2 | 4/4 | 0.75 | 0.86 | 0.28 | 4 | 4.8% | 0.61 | 0.43 | 12.0% | 11.2% | 12.4% | 11.8%/9.7% | 8.3 (interpolated) | pass | 0.366 (unverified) | 0.34 |
| 93 | `cfg_cab0` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=270, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=far | 0/32/41/29 | 102 | 14.1% | 2.7% | 1.03 | -3.6% | 826 | 2.17 | 3.4% | 44.2 | 3/3 | 1.00 | 0.86 | 0.17 | 3 | 4.1% | 0.71 | 0.74 | 13.5% | 13.2% | 13.8% | 12.8%/9.7% | 14.4 (interpolated) | pass | 0.227 (unverified) | 0.28 |
| 94 | `cfg_5ef7` | timeframe=1min, profile=tpo, va=0.7, accept=60m, window=270, side=short, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/85/40 | 125 | 22.5% | 4.1% | 1.04 | -4.3% | 320 | 2.06 | 5.9% | 55.0 | 4/4 | 1.00 | 0.71 | 0.33 | 4 | 11.9% | 0.44 | 0.63 | 21.8% | 21.2% | 22.0% | 19.9%/15.4% | 17.2 (interpolated) | pass | 0.233 (unverified) | 0.49 |
| 95 | `cfg_fc25` | timeframe=1min, profile=range, va=0.5, accept=15m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=near | 91/0/10/51 | 152 | 11.5% | 2.2% | 1.00 | -2.3% | 366 | 1.66 | 2.0% | 67.8 | 3/3 | 1.00 | 0.77 | 0.22 | 3 | 4.2% | 0.60 | 0.60 | 10.7% | 9.9% | 11.7% | 10.6%/8.8% | 8.2 (interpolated) | pass | 0.230 (unverified) | 0.19 |
| 96 | `cfg_8fd4` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=120, side=short, target=far, stop=va1.0, invalidate=on, open_dist=any | 80/47/2/5 | 134 | 8.9% | 1.7% | 1.08 | -1.3% | 419 | 1.82 | 1.3% | 59.0 | 4/4 | 0.75 | 0.77 | 0.31 | 4 | 4.5% | 0.47 | 0.47 | 8.3% | 7.6% | 8.6% | 7.9%/6.6% | 7.4 (interpolated) | pass | 0.316 (unverified) | 0.50 |
| 97 | `cfg_1c1c` | timeframe=1min, profile=vol, va=0.7, accept=15m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 96/0/32/40 | 168 | 12.4% | 2.4% | 0.99 | -3.2% | 284 | 1.57 | 4.1% | 74.2 | 4/4 | 1.00 | 0.99 | -0.00 | 4 | 4.3% | 0.64 | 0.47 | 11.5% | 10.6% | 11.5% | 11.4%/9.1% | 8.1 (interpolated) | pass | 0.246 (unverified) | 0.55 |
| 98 | `cfg_8721` | timeframe=1min, profile=tpo, va=0.8, accept=15m, window=270, side=short, target=beyond, stop=va1.0, invalidate=on, open_dist=any | 53/80/12/8 | 153 | 13.9% | 2.6% | 0.99 | -4.6% | 288 | 1.64 | 3.0% | 68.2 | 3/3 | 1.00 | 0.82 | 0.17 | 5 | 6.1% | 0.53 | 0.56 | 12.9% | 12.1% | 12.3% | 12.5%/9.6% | 9.6 (interpolated) | pass | 0.223 (unverified) | 0.26 |
| 99 | `cfg_df9f` | timeframe=1min, profile=range, va=0.7, accept=30m, window=270, side=both, target=far, stop=va1.0, invalidate=on, open_dist=any | 152/126/15/17 | 310 | 17.6% | 3.3% | 1.08 | -2.8% | 121 | 1.47 | 4.9% | 136.5 | 5/5 | 1.00 | 0.70 | 0.38 | 4 | 12.3% | 0.30 | 0.48 | 16.0% | 14.5% | 16.1% | 15.8%/11.9% | 6.4 (interpolated) | pass | 0.305 (unverified) | -0.32 |
| 100 | `cfg_0108` | timeframe=1min, profile=vol, va=0.6, accept=60m, window=270, side=short, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/81/45 | 126 | 20.9% | 3.9% | 1.03 | -3.1% | 197 | 2.01 | 5.7% | 55.6 | 4/4 | 1.00 | 0.75 | 0.28 | 4 | 8.5% | 0.56 | 0.64 | 20.2% | 19.4% | 19.1% | 19.7%/13.9% | 16.9 (interpolated) | pass | 0.221 (unverified) | 0.39 |
| 101 | `cfg_09f5` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=120, side=both, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 50/91/39/74 | 254 | 18.1% | 3.4% | 0.95 | -5.5% | 420 | 1.48 | 6.2% | 112.3 | 3/3 | 1.00 | 0.92 | 0.03 | 5 | 10.8% | 0.39 | 0.61 | 16.5% | 15.4% | 16.8% | 16.6%/13.4% | 7.8 (interpolated) | pass | 0.190 (unverified) | 0.29 |
| 102 | `cfg_ac1e` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=120, side=short, target=far, stop=ext, invalidate=on, open_dist=any | 80/43/2/9 | 134 | 9.0% | 1.7% | 1.12 | -1.2% | 419 | 1.87 | 1.3% | 59.0 | 4/4 | 1.00 | 0.83 | 0.28 | 4 | 5.0% | 0.43 | 0.47 | 8.4% | 7.6% | 8.5% | 8.3%/6.7% | 7.5 (interpolated) | pass | 0.346 (unverified) | 0.51 |
| 103 | `cfg_0a58` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, side=both, target=far, stop=va1.0, invalidate=off, open_dist=far | 78/0/6/28 | 112 | 7.9% | 1.5% | 0.89 | -2.2% | 182 | 1.72 | 1.7% | 49.0 | 5/5 | 1.00 | 0.96 | -0.07 | 5 | 3.4% | 0.56 | 0.68 | 7.3% | 6.9% | 8.9% | 7.3%/5.9% | 8.2 (interpolated) | pass | 0.171 (unverified) | 0.82 |
| 104 | `cfg_b857` | timeframe=1min, profile=tpo, va=0.8, accept=30m, window=120, side=both, target=far, stop=ext, invalidate=on, open_dist=near | 63/50/7/26 | 146 | 13.8% | 2.6% | 0.95 | -2.9% | 372 | 1.69 | 2.6% | 63.7 | 4/4 | 1.00 | 0.68 | 0.27 | 4 | 2.9% | 0.78 | 0.68 | 13.0% | 12.1% | 13.5% | 12.9%/9.7% | 10.1 (interpolated) | pass | 0.195 (unverified) | 0.68 |
| 105 | `cfg_bbea` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, side=short, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/73/45 | 118 | 16.5% | 3.1% | 0.93 | -6.3% | 136 | 1.72 | 6.1% | 52.0 | 5/5 | 1.00 | 0.65 | 0.29 | 5 | 11.7% | 0.29 | 0.58 | 16.0% | 15.4% | 23.3% | 15.3%/11.6% | 14.6 (interpolated) | pass | 0.198 (unverified) | 0.49 |
| 106 | `cfg_a7e6` | timeframe=1min, profile=tpo, va=0.8, accept=15m, window=120, side=both, target=far, stop=va1.0, invalidate=off, open_dist=near | 73/0/42/44 | 159 | 17.3% | 3.3% | 0.91 | -4.3% | 398 | 1.54 | 5.6% | 69.9 | 3/3 | 0.67 | 0.81 | 0.11 | 3 | 2.4% | 0.88 | 0.57 | 16.3% | 15.4% | 17.1% | 16.2%/12.8% | 11.2 (interpolated) | pass | 0.197 (unverified) | 0.27 |
| 107 | `cfg_d9ee` | timeframe=1min, profile=range, va=0.6, accept=2x30m, window=270, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=far | 0/0/79/43 | 122 | 16.6% | 3.1% | 0.97 | -3.2% | 361 | 1.77 | 4.7% | 54.1 | 5/5 | 1.00 | 0.75 | 0.22 | 4 | 5.7% | 0.66 | 0.67 | 16.1% | 15.7% | 16.2% | 15.7%/12.2% | 14.4 (interpolated) | pass | 0.196 (unverified) | 0.38 |
| 108 | `cfg_f619` | timeframe=1min, profile=range, va=0.8, accept=2x30m, window=270, side=both, target=eod, stop=ext, invalidate=on, open_dist=any | 0/89/123/16 | 228 | 20.0% | 3.7% | 0.92 | -3.2% | 277 | 1.51 | 8.8% | 101.0 | 4/4 | 1.00 | 0.75 | 0.17 | 3 | 6.5% | 0.68 | 0.65 | 18.8% | 17.6% | 19.8% | 18.4%/14.6% | 9.1 (interpolated) | pass | 0.164 (unverified) | 0.03 |
| 109 | `cfg_c3cc` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, side=short, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 52/17/5/44 | 118 | 10.5% | 2.0% | 1.03 | -2.6% | 124 | 1.85 | 1.7% | 51.6 | 5/5 | 1.00 | 0.78 | 0.25 | 5 | 5.3% | 0.49 | 0.56 | 9.9% | 9.4% | 7.8% | 9.6%/7.4% | 9.8 (interpolated) | pass | 0.255 (unverified) | 0.39 |
| 110 | `cfg_2547` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/46/72 | 118 | 15.1% | 2.9% | 1.00 | -4.3% | 239 | 1.93 | 4.3% | 52.0 | 5/5 | 1.00 | 0.86 | 0.14 | 5 | 7.6% | 0.49 | 0.64 | 14.2% | 13.6% | 12.7% | 13.8%/10.2% | 13.1 (interpolated) | pass | 0.214 (unverified) | 0.72 |
| 111 | `cfg_4083` | timeframe=1min, profile=vol, va=0.7, accept=15m, window=120, side=both, target=far, stop=va1.0, invalidate=off, open_dist=far | 69/0/12/32 | 113 | 11.0% | 2.1% | 1.01 | -3.5% | 352 | 1.75 | 2.5% | 50.2 | 4/4 | 1.00 | 1.07 | -0.06 | 4 | 5.6% | 0.49 | 0.60 | 10.4% | 9.8% | 7.9% | 9.9%/7.9% | 10.7 (interpolated) | pass | 0.245 (unverified) | 1.17 |
| 112 | `cfg_8e82` | timeframe=1min, profile=vol, va=0.7, accept=15m, window=270, side=both, target=beyond, stop=va0.5, invalidate=off, open_dist=far | 51/0/24/78 | 153 | 12.8% | 2.4% | 0.95 | -4.6% | 330 | 1.64 | 3.2% | 68.0 | 4/4 | 1.00 | 0.88 | 0.07 | 4 | 6.4% | 0.50 | 0.64 | 11.8% | 11.0% | 13.1% | 10.9%/8.2% | 8.8 (interpolated) | pass | 0.193 (unverified) | 0.52 |
| 113 | `cfg_235e` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=270, side=both, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 108/0/35/169 | 312 | 19.0% | 3.5% | 1.07 | -5.2% | 160 | 1.47 | 5.7% | 138.4 | 5/5 | 1.00 | 0.81 | 0.26 | 4 | 8.3% | 0.53 | 0.41 | 17.2% | 15.0% | 15.6% | 17.2%/13.7% | 6.6 (interpolated) | pass | 0.304 (unverified) | 0.01 |
| 114 | `cfg_5325` | timeframe=1min, profile=tpo, va=0.5, accept=30m, window=270, side=short, target=beyond, stop=ext, invalidate=on, open_dist=any | 83/56/4/13 | 156 | 11.3% | 2.2% | 0.96 | -2.7% | 240 | 1.70 | 2.0% | 68.4 | 4/4 | 1.00 | 0.93 | 0.03 | 5 | 6.4% | 0.43 | 0.62 | 10.5% | 9.7% | 9.8% | 10.5%/8.2% | 7.9 (interpolated) | pass | 0.243 (unverified) | 0.46 |
| 115 | `cfg_8ba5` | timeframe=1min, profile=range, va=0.8, accept=2x30m, window=270, side=both, target=far, stop=ext, invalidate=on, open_dist=any | 103/81/30/13 | 227 | 13.9% | 2.6% | 0.92 | -2.5% | 274 | 1.49 | 4.8% | 100.2 | 4/4 | 1.00 | 0.63 | 0.29 | 5 | 3.2% | 0.77 | 0.66 | 12.7% | 11.7% | 13.5% | 12.5%/8.9% | 7.0 (interpolated) | pass | 0.163 (unverified) | 0.20 |
| 116 | `cfg_9b07` | timeframe=1min, profile=range, va=0.8, accept=2x30m, window=270, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/48/100/80 | 228 | 19.6% | 3.6% | 0.95 | -4.0% | 326 | 1.55 | 7.8% | 100.7 | 4/4 | 1.00 | 0.58 | 0.36 | 3 | 7.1% | 0.64 | 0.65 | 18.0% | 17.0% | 17.8% | 17.4%/14.0% | 8.9 (interpolated) | pass | 0.169 (unverified) | 0.05 |
| 117 | `cfg_d674` | timeframe=1min, profile=vol, va=0.6, accept=60m, window=270, side=short, target=far, stop=va1.0, invalidate=off, open_dist=any | 82/0/15/25 | 122 | 10.1% | 1.9% | 1.01 | -1.7% | 369 | 1.85 | 2.2% | 53.8 | 4/4 | 1.00 | 0.65 | 0.36 | 3 | 2.6% | 0.71 | 0.59 | 9.5% | 8.9% | 10.4% | 9.1%/7.0% | 9.1 (interpolated) | pass | 0.238 (unverified) | 0.53 |
| 118 | `cfg_336a` | timeframe=1min, profile=vol, va=0.8, accept=60m, window=270, side=long, target=beyond, stop=ext, invalidate=on, open_dist=any | 25/46/33/10 | 114 | 13.4% | 2.5% | 0.95 | -3.1% | 572 | 1.77 | 3.8% | 51.1 | 3/3 | 1.00 | 0.81 | 0.13 | 5 | 7.6% | 0.43 | 0.71 | 12.8% | 12.3% | 12.4% | 12.4%/9.2% | 12.3 (interpolated) | pass | 0.178 (unverified) | -0.15 |
| 119 | `cfg_4881` | timeframe=1min, profile=tpo, va=0.5, accept=30m, window=270, side=short, target=beyond, stop=va1.0, invalidate=on, open_dist=any | 79/35/3/39 | 156 | 10.5% | 2.0% | 0.91 | -2.8% | 314 | 1.65 | 1.8% | 68.4 | 4/4 | 1.00 | 0.82 | 0.08 | 5 | 5.6% | 0.44 | 0.67 | 9.7% | 8.8% | 10.8% | 9.7%/7.3% | 7.4 (interpolated) | pass | 0.208 (unverified) | 0.54 |
| 120 | `cfg_a861` | timeframe=1min, profile=tpo, va=0.7, accept=15m, window=270, side=short, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 59/39/12/65 | 175 | 11.7% | 2.2% | 0.96 | -5.3% | 286 | 1.57 | 2.4% | 77.7 | 4/4 | 1.00 | 0.93 | 0.03 | 4 | 5.8% | 0.48 | 0.54 | 10.5% | 9.3% | 12.4% | 10.4%/8.0% | 7.3 (interpolated) | pass | 0.209 (unverified) | 0.27 |
| 121 | `cfg_3a57` | timeframe=1min, profile=vol, va=0.5, accept=30m, window=270, side=short, target=beyond, stop=ext, invalidate=off, open_dist=far | 65/0/28/9 | 102 | 10.5% | 2.0% | 0.96 | -2.3% | 281 | 1.83 | 2.6% | 45.2 | 4/4 | 1.00 | 0.64 | 0.31 | 4 | 5.1% | 0.50 | 0.57 | 10.0% | 9.6% | 10.3% | 9.6%/7.7% | 11.2 (interpolated) | pass | 0.226 (unverified) | 0.18 |
| 122 | `cfg_a3db` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=270, side=both, target=beyond, stop=va1.0, invalidate=on, open_dist=far | 31/49/16/6 | 102 | 10.0% | 1.9% | 1.00 | -3.2% | 571 | 1.86 | 2.6% | 44.3 | 3/3 | 1.00 | 0.73 | 0.27 | 4 | 3.9% | 0.61 | 0.57 | 9.5% | 8.9% | 9.6% | 8.9%/7.2% | 10.6 (interpolated) | pass | 0.236 (unverified) | 0.29 |
| 123 | `cfg_0866` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=270, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=far | 0/0/52/50 | 102 | 14.0% | 2.6% | 0.98 | -3.8% | 415 | 2.00 | 3.9% | 44.1 | 3/3 | 1.00 | 0.86 | 0.12 | 3 | 4.1% | 0.71 | 0.74 | 13.3% | 12.8% | 13.3% | 12.5%/10.1% | 14.3 (interpolated) | pass | 0.201 (unverified) | 0.25 |
| 124 | `cfg_8ca1` | timeframe=1min, profile=vol, va=0.8, accept=30m, window=120, side=both, target=far, stop=va0.5, invalidate=on, open_dist=any | 92/63/15/62 | 232 | 15.7% | 3.0% | 0.97 | -5.2% | 370 | 1.49 | 4.3% | 101.9 | 4/4 | 1.00 | 0.84 | 0.13 | 3 | 3.9% | 0.76 | 0.61 | 14.5% | 13.1% | 15.1% | 14.2%/11.0% | 7.2 (interpolated) | pass | 0.213 (unverified) | 0.09 |
| 125 | `cfg_ea69` | timeframe=1min, profile=vol, va=0.8, accept=2x30m, window=120, side=both, target=far, stop=ext, invalidate=on, open_dist=any | 71/53/17/13 | 154 | 11.2% | 2.1% | 0.93 | -3.9% | 371 | 1.59 | 3.7% | 68.7 | 4/4 | 1.00 | 0.90 | 0.03 | 4 | 2.0% | 0.82 | 0.64 | 10.4% | 9.7% | 11.9% | 10.1%/7.6% | 8.1 (interpolated) | pass | 0.180 (unverified) | 0.24 |
| 126 | `cfg_f6e1` | timeframe=1min, profile=range, va=0.7, accept=15m, window=120, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 64/0/23/19 | 106 | 10.5% | 2.0% | 1.04 | -2.9% | 359 | 1.86 | 3.2% | 46.9 | 4/4 | 1.00 | 0.89 | 0.14 | 4 | 2.6% | 0.76 | 0.63 | 9.7% | 9.1% | 10.8% | 9.3%/7.2% | 10.6 (interpolated) | pass | 0.262 (unverified) | 0.17 |
| 127 | `cfg_25d8` | timeframe=1min, profile=vol, va=0.8, accept=30m, window=120, side=both, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 49/66/41/76 | 232 | 17.9% | 3.3% | 0.92 | -6.0% | 362 | 1.47 | 6.2% | 101.7 | 4/4 | 1.00 | 0.88 | 0.05 | 3 | 8.0% | 0.56 | 0.62 | 16.7% | 15.1% | 16.7% | 16.1%/12.2% | 8.3 (interpolated) | pass | 0.175 (unverified) | 0.20 |
| 128 | `cfg_0ed0` | timeframe=1min, profile=tpo, va=0.8, accept=60m, window=270, side=both, target=far, stop=ext, invalidate=on, open_dist=any | 121/96/17/20 | 254 | 14.6% | 2.8% | 0.93 | -3.2% | 227 | 1.47 | 4.4% | 111.6 | 3/3 | 1.00 | 0.82 | 0.11 | 4 | 5.7% | 0.60 | 0.58 | 13.0% | 11.5% | 13.6% | 12.8%/9.7% | 6.2 (interpolated) | pass | 0.196 (unverified) | 0.31 |
| 129 | `cfg_15ff` | timeframe=1min, profile=tpo, va=0.5, accept=30m, window=270, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/22/41/93 | 156 | 14.7% | 2.8% | 1.00 | -2.3% | 323 | 1.95 | 3.9% | 69.0 | 4/4 | 1.00 | 0.76 | 0.24 | 3 | 3.4% | 0.75 | 0.71 | 13.9% | 13.2% | 10.9% | 13.4%/10.5% | 9.9 (interpolated) | pass | 0.192 (unverified) | 0.55 |
| 130 | `cfg_504f` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=270, side=both, target=beyond, stop=ext, invalidate=on, open_dist=far | 31/52/17/2 | 102 | 10.0% | 1.9% | 1.00 | -3.2% | 581 | 1.86 | 2.6% | 44.3 | 3/3 | 1.00 | 0.71 | 0.29 | 4 | 4.0% | 0.60 | 0.56 | 9.5% | 9.0% | 9.7% | 9.1%/7.6% | 10.6 (interpolated) | pass | 0.239 (unverified) | 0.33 |
| 131 | `cfg_540c` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=270, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=far | 0/0/105/78 | 183 | 19.3% | 3.6% | 0.99 | -6.0% | 437 | 1.61 | 7.8% | 81.7 | 4/4 | 1.00 | 0.89 | 0.10 | 5 | 10.4% | 0.42 | 0.58 | 18.4% | 17.3% | 16.7% | 17.5%/14.3% | 10.9 (interpolated) | pass | 0.228 (unverified) | 0.23 |
| 132 | `cfg_90fa` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, side=both, target=beyond, stop=va1.0, invalidate=on, open_dist=any | 130/133/29/39 | 331 | 19.0% | 3.6% | 1.00 | -5.6% | 275 | 1.39 | 6.7% | 145.6 | 5/5 | 1.00 | 0.73 | 0.26 | 4 | 5.1% | 0.72 | 0.51 | 17.3% | 15.3% | 19.9% | 17.3%/14.4% | 6.3 (interpolated) | pass | 0.247 (unverified) | -0.17 |
| 133 | `cfg_544a` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, side=both, target=beyond, stop=va1.0, invalidate=on, open_dist=far | 69/62/14/21 | 166 | 11.7% | 2.2% | 0.90 | -3.2% | 275 | 1.53 | 3.2% | 73.7 | 5/5 | 1.00 | 0.76 | 0.14 | 4 | 5.0% | 0.57 | 0.68 | 10.8% | 9.6% | 12.1% | 10.3%/7.8% | 7.8 (interpolated) | pass | 0.165 (unverified) | 0.09 |
| 134 | `cfg_52e7` | timeframe=1min, profile=range, va=0.8, accept=30m, window=270, side=both, target=eod, stop=ext, invalidate=on, open_dist=any | 0/148/115/33 | 296 | 19.6% | 3.6% | 0.90 | -6.6% | 329 | 1.41 | 10.2% | 130.7 | 4/4 | 1.00 | 0.87 | 0.03 | 4 | 11.2% | 0.39 | 0.56 | 17.8% | 16.1% | 21.9% | 16.9%/13.2% | 7.1 (interpolated) | pass | 0.163 (unverified) | -0.31 |
| 135 | `cfg_60d4` | timeframe=1min, profile=tpo, va=0.7, accept=60m, window=270, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=any | 98/0/74/78 | 250 | 22.9% | 4.2% | 1.02 | -5.1% | 324 | 1.53 | 7.9% | 110.4 | 4/4 | 1.00 | 0.70 | 0.32 | 3 | 7.5% | 0.65 | 0.53 | 21.2% | 19.2% | 22.1% | 19.9%/15.3% | 9.3 (interpolated) | pass | 0.262 (unverified) | 0.18 |
| 136 | `cfg_719e` | timeframe=1min, profile=tpo, va=0.6, accept=15m, window=120, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=far | 0/0/69/80 | 149 | 18.2% | 3.4% | 1.03 | -4.6% | 417 | 1.73 | 5.9% | 65.7 | 4/4 | 1.00 | 0.81 | 0.22 | 4 | 10.7% | 0.40 | 0.59 | 17.6% | 16.8% | 17.5% | 16.1%/12.3% | 12.6 (interpolated) | pass | 0.253 (unverified) | 0.14 |
| 137 | `cfg_4858` | timeframe=1min, profile=tpo, va=0.7, accept=60m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=any | 150/0/39/58 | 247 | 17.1% | 3.2% | 1.01 | -2.4% | 245 | 1.56 | 5.5% | 108.8 | 4/4 | 1.00 | 0.89 | 0.12 | 4 | 6.7% | 0.57 | 0.49 | 15.5% | 14.1% | 16.8% | 15.3%/12.2% | 7.3 (interpolated) | pass | 0.265 (unverified) | 0.27 |
| 138 | `cfg_f14c` | timeframe=1min, profile=vol, va=0.8, accept=60m, window=270, side=long, target=beyond, stop=va1.0, invalidate=on, open_dist=any | 25/47/33/9 | 114 | 12.9% | 2.5% | 0.91 | -3.2% | 601 | 1.73 | 3.8% | 51.2 | 3/3 | 1.00 | 0.80 | 0.11 | 5 | 7.4% | 0.42 | 0.73 | 12.4% | 11.8% | 11.5% | 11.7%/9.0% | 11.9 (interpolated) | pass | 0.157 (unverified) | -0.23 |
| 139 | `cfg_6830` | timeframe=1min, profile=range, va=0.5, accept=30m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 125/0/26/23 | 174 | 9.3% | 1.8% | 1.02 | -2.9% | 320 | 1.66 | 2.7% | 76.8 | 4/4 | 1.00 | 0.64 | 0.37 | 4 | 3.3% | 0.62 | 0.46 | 8.3% | 7.4% | 8.7% | 8.5%/6.9% | 6.3 (interpolated) | pass | 0.278 (unverified) | 0.35 |
| 140 | `cfg_e47a` | timeframe=1min, profile=range, va=0.8, accept=60m, window=120, side=both, target=eod, stop=ext, invalidate=on, open_dist=any | 0/90/90/17 | 197 | 18.6% | 3.5% | 0.90 | -4.5% | 259 | 1.57 | 7.8% | 86.4 | 3/3 | 1.00 | 0.74 | 0.16 | 4 | 9.7% | 0.46 | 0.68 | 17.5% | 16.5% | 17.2% | 17.8%/13.9% | 10.0 (interpolated) | pass | 0.142 (unverified) | -0.00 |
| 141 | `cfg_bc17` | timeframe=1min, profile=tpo, va=0.8, accept=30m, window=120, side=both, target=far, stop=va0.5, invalidate=off, open_dist=any | 112/0/18/105 | 235 | 14.9% | 2.8% | 0.88 | -4.5% | 247 | 1.43 | 4.7% | 103.5 | 4/4 | 1.00 | 0.68 | 0.20 | 4 | 6.5% | 0.56 | 0.63 | 13.7% | 12.4% | 13.8% | 13.3%/10.8% | 7.1 (interpolated) | pass | 0.175 (unverified) | 0.60 |
| 142 | `cfg_f141` | timeframe=1min, profile=tpo, va=0.7, accept=2x30m, window=270, side=both, target=beyond, stop=ext, invalidate=on, open_dist=near | 37/38/21/14 | 110 | 12.5% | 2.4% | 0.98 | -2.4% | 461 | 1.76 | 2.7% | 48.8 | 5/5 | 0.80 | 0.38 | 0.61 | 3 | 5.2% | 0.58 | 0.65 | 11.8% | 11.0% | 12.5% | 11.3%/9.2% | 11.3 (interpolated) | pass | 0.208 (unverified) | 0.25 |
| 143 | `cfg_5056` | timeframe=1min, profile=tpo, va=0.6, accept=30m, window=270, side=short, target=beyond, stop=ext, invalidate=off, open_dist=any | 88/0/38/42 | 168 | 13.9% | 2.6% | 0.95 | -3.0% | 312 | 1.59 | 4.6% | 74.4 | 5/5 | 1.00 | 0.93 | 0.02 | 4 | 6.8% | 0.49 | 0.62 | 13.1% | 12.2% | 12.6% | 12.6%/10.2% | 8.8 (interpolated) | pass | 0.205 (unverified) | 0.56 |
| 144 | `cfg_2f6e` | timeframe=1min, profile=tpo, va=0.6, accept=15m, window=270, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=far | 0/0/99/104 | 203 | 18.2% | 3.4% | 0.96 | -4.3% | 422 | 1.55 | 7.8% | 89.7 | 4/4 | 1.00 | 0.75 | 0.21 | 5 | 11.1% | 0.37 | 0.59 | 17.3% | 16.3% | 17.2% | 16.5%/13.4% | 9.5 (interpolated) | pass | 0.205 (unverified) | 0.10 |
| 145 | `cfg_b362` | timeframe=1min, profile=vol, va=0.8, accept=30m, window=120, side=both, target=far, stop=ext, invalidate=on, open_dist=any | 97/93/17/25 | 232 | 16.2% | 3.0% | 0.99 | -5.3% | 370 | 1.50 | 4.7% | 101.7 | 4/4 | 1.00 | 0.87 | 0.12 | 4 | 4.6% | 0.73 | 0.59 | 15.0% | 13.7% | 16.7% | 14.2%/11.2% | 7.6 (interpolated) | pass | 0.224 (unverified) | 0.22 |
| 146 | `cfg_8d74` | timeframe=1min, profile=tpo, va=0.6, accept=15m, window=270, side=both, target=beyond, stop=ext, invalidate=off, open_dist=far | 108/0/56/39 | 203 | 17.5% | 3.3% | 1.13 | -4.2% | 333 | 1.63 | 6.0% | 89.2 | 4/4 | 1.00 | 0.78 | 0.35 | 3 | 3.5% | 0.78 | 0.47 | 16.3% | 15.4% | 16.1% | 15.8%/13.2% | 9.2 (interpolated) | pass | 0.354 (unverified) | 0.21 |
| 147 | `cfg_b047` | timeframe=1min, profile=vol, va=0.8, accept=60m, window=120, side=both, target=eod, stop=ext, invalidate=on, open_dist=near | 0/60/65/18 | 143 | 18.0% | 3.4% | 0.94 | -4.4% | 362 | 1.74 | 5.5% | 63.3 | 3/3 | 1.00 | 0.83 | 0.11 | 4 | 7.1% | 0.61 | 0.72 | 17.3% | 16.3% | 17.4% | 16.6%/13.5% | 12.9 (interpolated) | pass | 0.158 (unverified) | -0.28 |
| 148 | `cfg_22d3` | timeframe=1min, profile=vol, va=0.8, accept=2x30m, window=120, side=both, target=far, stop=va1.0, invalidate=on, open_dist=any | 71/55/17/11 | 154 | 10.8% | 2.1% | 0.89 | -3.8% | 371 | 1.55 | 3.7% | 68.6 | 4/4 | 1.00 | 0.85 | 0.04 | 3 | 1.9% | 0.83 | 0.66 | 10.0% | 9.1% | 11.0% | 9.5%/6.9% | 7.7 (interpolated) | pass | 0.157 (unverified) | 0.14 |
| 149 | `cfg_4894` | timeframe=1min, profile=range, va=0.7, accept=30m, window=270, side=both, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 87/77/34/112 | 310 | 21.3% | 3.9% | 1.00 | -5.3% | 151 | 1.47 | 6.8% | 137.0 | 5/5 | 1.00 | 0.40 | 0.61 | 5 | 13.8% | 0.31 | 0.54 | 19.7% | 17.6% | 16.9% | 19.1%/14.9% | 7.4 (interpolated) | pass | 0.227 (unverified) | -0.34 |
| 150 | `cfg_8dab` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, side=both, target=far, stop=ext, invalidate=off, open_dist=any | 164/0/24/62 | 250 | 14.2% | 2.7% | 1.01 | -1.9% | 138 | 1.48 | 5.0% | 109.8 | 5/5 | 1.00 | 0.75 | 0.26 | 5 | 8.1% | 0.41 | 0.50 | 12.7% | 11.6% | 14.7% | 13.1%/10.8% | 6.3 (interpolated) | pass | 0.265 (unverified) | 0.26 |
| 151 | `cfg_a913` | timeframe=1min, profile=range, va=0.7, accept=15m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 81/0/41/21 | 143 | 11.0% | 2.1% | 0.95 | -4.1% | 338 | 1.60 | 4.2% | 63.3 | 4/4 | 1.00 | 0.90 | 0.04 | 3 | 2.1% | 0.83 | 0.68 | 10.0% | 9.3% | 11.2% | 10.0%/7.4% | 8.5 (interpolated) | pass | 0.204 (unverified) | -0.18 |
| 152 | `cfg_6496` | timeframe=1min, profile=tpo, va=0.8, accept=30m, window=120, side=both, target=far, stop=va0.5, invalidate=on, open_dist=any | 104/60/7/64 | 235 | 15.6% | 2.9% | 0.99 | -4.6% | 316 | 1.54 | 3.4% | 102.9 | 4/4 | 1.00 | 0.64 | 0.35 | 3 | 6.2% | 0.59 | 0.59 | 14.3% | 12.9% | 14.2% | 13.8%/10.6% | 7.3 (interpolated) | pass | 0.237 (unverified) | 0.61 |
| 153 | `cfg_b6b2` | timeframe=1min, profile=tpo, va=0.6, accept=60m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 94/0/17/20 | 131 | 7.6% | 1.5% | 0.91 | -1.7% | 330 | 1.66 | 2.4% | 57.6 | 4/4 | 1.00 | 0.79 | 0.12 | 3 | 2.2% | 0.71 | 0.57 | 6.9% | 6.3% | 6.8% | 6.7%/5.5% | 6.8 (interpolated) | pass | 0.188 (unverified) | 0.71 |
| 154 | `cfg_e8c5` | timeframe=1min, profile=vol, va=0.6, accept=2x30m, window=270, side=both, target=beyond, stop=ext, invalidate=off, open_dist=near | 39/0/39/29 | 107 | 12.0% | 2.3% | 0.92 | -3.8% | 217 | 1.70 | 4.0% | 47.6 | 5/5 | 1.00 | 0.46 | 0.47 | 4 | 1.7% | 0.85 | 0.66 | 11.4% | 10.9% | 12.2% | 10.4%/8.3% | 11.5 (interpolated) | pass | 0.183 (unverified) | -0.19 |
| 155 | `cfg_981b` | timeframe=1min, profile=range, va=0.5, accept=30m, window=270, side=short, target=beyond, stop=ext, invalidate=off, open_dist=any | 94/0/48/32 | 174 | 11.9% | 2.3% | 0.94 | -3.8% | 312 | 1.51 | 4.3% | 76.5 | 4/4 | 1.00 | 0.63 | 0.30 | 4 | 2.1% | 0.83 | 0.53 | 11.1% | 10.1% | 11.0% | 11.2%/9.2% | 7.9 (interpolated) | pass | 0.210 (unverified) | 0.33 |
| 156 | `cfg_78d4` | timeframe=1min, profile=tpo, va=0.6, accept=2x30m, window=270, side=short, target=beyond, stop=ext, invalidate=off, open_dist=any | 53/0/30/21 | 104 | 8.5% | 1.6% | 0.93 | -2.3% | 426 | 1.70 | 3.1% | 46.0 | 5/5 | 1.00 | 0.95 | -0.02 | 3 | 2.2% | 0.74 | 0.58 | 7.9% | 7.2% | 8.6% | 7.6%/5.7% | 9.1 (interpolated) | pass | 0.193 (unverified) | -0.20 |
| 157 | `cfg_371d` | timeframe=1min, profile=range, va=0.8, accept=15m, window=270, side=short, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/130/37 | 167 | 20.2% | 3.7% | 0.91 | -3.7% | 320 | 1.59 | 10.0% | 73.5 | 3/3 | 1.00 | 0.83 | 0.08 | 4 | 11.0% | 0.41 | 0.65 | 19.3% | 18.1% | 21.6% | 18.1%/13.9% | 12.3 (interpolated) | pass | 0.170 (unverified) | -0.22 |
| 158 | `cfg_02e0` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=270, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=near | 0/41/36/24 | 101 | 12.2% | 2.3% | 0.90 | -2.4% | 166 | 1.92 | 3.5% | 44.5 | 3/3 | 1.00 | 0.73 | 0.17 | 3 | 6.0% | 0.51 | 0.84 | 11.7% | 11.2% | 10.7% | 11.1%/8.6% | 13.5 (interpolated) | pass | 0.125 (unverified) | 0.34 |
| 159 | `cfg_3116` | timeframe=1min, profile=vol, va=0.8, accept=60m, window=120, side=both, target=eod, stop=va1.0, invalidate=on, open_dist=near | 0/64/65/14 | 143 | 17.3% | 3.2% | 0.90 | -4.4% | 574 | 1.70 | 5.5% | 62.9 | 3/3 | 1.00 | 0.78 | 0.13 | 4 | 6.8% | 0.61 | 0.75 | 16.2% | 15.3% | 16.7% | 14.9%/10.4% | 12.5 (interpolated) | pass | 0.137 (unverified) | -0.31 |
| 160 | `cfg_a838` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=270, side=short, target=eod, stop=ext, invalidate=on, open_dist=near | 0/44/37/20 | 101 | 12.3% | 2.3% | 0.89 | -1.7% | 239 | 1.89 | 3.6% | 44.7 | 3/3 | 1.00 | 0.75 | 0.14 | 4 | 6.2% | 0.49 | 0.84 | 11.7% | 11.2% | 12.0% | 11.0%/8.4% | 13.2 (interpolated) | pass | 0.124 (unverified) | 0.10 |
| 161 | `cfg_c5c0` | timeframe=1min, profile=vol, va=0.7, accept=15m, window=270, side=short, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/115/54 | 169 | 21.2% | 3.9% | 1.03 | -5.1% | 159 | 1.64 | 9.0% | 74.6 | 4/4 | 1.00 | 0.81 | 0.22 | 5 | 14.2% | 0.31 | 0.49 | 20.1% | 19.2% | 19.3% | 19.4%/15.2% | 12.3 (interpolated) | pass | 0.265 (unverified) | 0.45 |
| 162 | `cfg_649e` | timeframe=1min, profile=range, va=0.5, accept=30m, window=270, side=both, target=beyond, stop=ext, invalidate=off, open_dist=far | 116/0/55/34 | 205 | 13.1% | 2.5% | 0.92 | -3.0% | 220 | 1.43 | 5.7% | 91.2 | 4/4 | 1.00 | 0.57 | 0.36 | 5 | 8.2% | 0.36 | 0.46 | 11.8% | 10.7% | 12.3% | 11.3%/9.0% | 7.0 (interpolated) | pass | 0.206 (unverified) | -0.19 |
| 163 | `cfg_f13a` | timeframe=1min, profile=tpo, va=0.6, accept=15m, window=270, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 75/0/12/98 | 185 | 11.6% | 2.2% | 0.93 | -4.1% | 451 | 1.58 | 2.7% | 81.3 | 4/4 | 1.00 | 0.76 | 0.17 | 4 | 6.6% | 0.43 | 0.61 | 10.6% | 9.5% | 10.2% | 10.5%/7.6% | 6.9 (interpolated) | pass | 0.177 (unverified) | -0.12 |
| 164 | `cfg_cd81` | timeframe=1min, profile=range, va=0.8, accept=2x30m, window=270, side=short, target=eod, stop=va1.0, invalidate=on, open_dist=any | 0/46/66/5 | 117 | 15.5% | 2.9% | 0.89 | -2.6% | 320 | 1.87 | 4.6% | 51.6 | 4/4 | 1.00 | 0.59 | 0.31 | 3 | 5.6% | 0.64 | 0.79 | 14.8% | 14.3% | 14.8% | 14.4%/10.5% | 13.3 (interpolated) | pass | 0.117 (unverified) | -0.11 |
| 165 | `cfg_a661` | timeframe=1min, profile=tpo, va=0.8, accept=15m, window=120, side=short, target=far, stop=va0.5, invalidate=off, open_dist=any | 67/0/7/54 | 128 | 10.0% | 1.9% | 0.80 | -2.2% | 121 | 1.54 | 2.0% | 56.6 | 3/3 | 1.00 | 0.43 | 0.37 | 5 | 6.2% | 0.36 | 0.73 | 9.3% | 8.6% | 9.4% | 8.8%/6.5% | 8.3 (interpolated) | pass | 0.117 (unverified) | 0.65 |
| 166 | `cfg_115d` | timeframe=1min, profile=range, va=0.6, accept=15m, window=270, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=far | 80/0/35/70 | 185 | 13.9% | 2.6% | 0.86 | -4.1% | 369 | 1.45 | 4.8% | 82.0 | 4/4 | 1.00 | 0.76 | 0.10 | 4 | 7.1% | 0.49 | 0.62 | 12.8% | 11.8% | 14.3% | 12.9%/9.9% | 8.5 (interpolated) | pass | 0.164 (unverified) | 0.17 |
| 167 | `cfg_6496` | timeframe=1min, profile=range, va=0.7, accept=15m, window=270, side=both, target=eod, stop=va1.0, invalidate=on, open_dist=far | 0/77/55/11 | 143 | 12.8% | 2.4% | 0.91 | -3.0% | 181 | 1.68 | 4.8% | 63.8 | 4/4 | 1.00 | 0.75 | 0.15 | 5 | 8.8% | 0.31 | 0.72 | 11.9% | 11.1% | 13.6% | 12.0%/9.1% | 9.7 (interpolated) | pass | 0.151 (unverified) | -0.17 |
| 168 | `cfg_04d3` | timeframe=1min, profile=range, va=0.7, accept=30m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=any | 165/0/70/75 | 310 | 17.8% | 3.3% | 0.99 | -3.4% | 138 | 1.39 | 8.1% | 136.2 | 5/5 | 0.80 | 0.63 | 0.36 | 4 | 11.1% | 0.38 | 0.50 | 16.0% | 14.4% | 16.1% | 16.0%/13.5% | 6.6 (interpolated) | pass | 0.235 (unverified) | -0.25 |
| 169 | `cfg_50ce` | timeframe=1min, profile=vol, va=0.5, accept=60m, window=120, side=both, target=beyond, stop=ext, invalidate=off, open_dist=far | 60/0/22/19 | 101 | 9.8% | 1.9% | 0.94 | -3.4% | 444 | 1.80 | 3.1% | 45.1 | 3/3 | 1.00 | 0.55 | 0.40 | 3 | 2.8% | 0.72 | 0.65 | 9.4% | 8.9% | 9.3% | 8.8%/6.7% | 10.7 (interpolated) | pass | 0.208 (unverified) | -0.19 |
| 170 | `cfg_b787` | timeframe=1min, profile=tpo, va=0.5, accept=30m, window=270, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/47/109 | 156 | 14.3% | 2.7% | 0.94 | -3.2% | 390 | 1.84 | 4.3% | 69.2 | 4/4 | 1.00 | 0.73 | 0.21 | 3 | 3.6% | 0.72 | 0.73 | 13.4% | 12.7% | 10.2% | 12.9%/10.8% | 9.5 (interpolated) | pass | 0.160 (unverified) | 0.42 |
| 171 | `cfg_595b` | timeframe=1min, profile=tpo, va=0.7, accept=2x30m, window=120, side=both, target=far, stop=ext, invalidate=on, open_dist=any | 73/36/5/12 | 126 | 8.2% | 1.6% | 0.98 | -1.4% | 245 | 1.70 | 1.9% | 55.5 | 5/5 | 0.80 | 0.66 | 0.32 | 4 | 3.0% | 0.62 | 0.59 | 7.6% | 7.0% | 8.8% | 7.5%/6.3% | 7.4 (interpolated) | pass | 0.223 (unverified) | 0.40 |
| 172 | `cfg_dfe9` | timeframe=1min, profile=vol, va=0.7, accept=15m, window=120, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 81/0/19/39 | 139 | 10.8% | 2.1% | 0.93 | -1.9% | 181 | 1.59 | 3.3% | 61.4 | 4/4 | 1.00 | 1.03 | -0.10 | 4 | 3.6% | 0.65 | 0.53 | 10.4% | 9.5% | 10.5% | 10.2%/7.6% | 8.6 (interpolated) | pass | 0.200 (unverified) | 0.66 |
| 173 | `cfg_3104` | timeframe=1min, profile=range, va=0.7, accept=15m, window=270, side=both, target=eod, stop=ext, invalidate=on, open_dist=far | 0/83/56/4 | 143 | 13.1% | 2.5% | 0.92 | -3.0% | 181 | 1.70 | 4.8% | 63.6 | 4/4 | 1.00 | 0.77 | 0.15 | 5 | 9.0% | 0.30 | 0.70 | 12.1% | 11.3% | 13.6% | 11.5%/8.8% | 9.8 (interpolated) | pass | 0.161 (unverified) | -0.13 |
| 174 | `cfg_7c2b` | timeframe=1min, profile=tpo, va=0.8, accept=60m, window=270, side=both, target=far, stop=va0.5, invalidate=on, open_dist=any | 113/58/14/69 | 254 | 13.5% | 2.6% | 0.87 | -3.3% | 215 | 1.44 | 3.8% | 112.5 | 3/3 | 1.00 | 0.79 | 0.08 | 5 | 7.4% | 0.44 | 0.63 | 12.3% | 10.8% | 11.7% | 11.6%/9.2% | 5.9 (interpolated) | pass | 0.163 (unverified) | 0.38 |
| 175 | `cfg_d0b7` | timeframe=1min, profile=vol, va=0.8, accept=30m, window=120, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=near | 0/50/61/57 | 168 | 18.6% | 3.5% | 0.90 | -6.5% | 574 | 1.64 | 5.7% | 75.1 | 4/4 | 1.00 | 0.72 | 0.18 | 3 | 4.1% | 0.82 | 0.74 | 17.4% | 16.4% | 16.6% | 16.5%/12.5% | 11.1 (interpolated) | pass | 0.138 (unverified) | 0.18 |
| 176 | `cfg_5622` | timeframe=1min, profile=range, va=0.7, accept=60m, window=270, side=both, target=far, stop=va0.5, invalidate=on, open_dist=near | 74/24/9/46 | 153 | 11.0% | 2.1% | 0.91 | -2.4% | 279 | 1.67 | 2.3% | 67.5 | 4/4 | 1.00 | 0.49 | 0.42 | 5 | 6.6% | 0.39 | 0.69 | 10.3% | 9.4% | 10.0% | 10.1%/7.4% | 7.9 (interpolated) | pass | 0.144 (unverified) | -0.19 |
| 177 | `cfg_81a6` | timeframe=1min, profile=tpo, va=0.8, accept=60m, window=120, side=both, target=far, stop=ext, invalidate=on, open_dist=any | 91/70/9/20 | 190 | 11.6% | 2.2% | 0.82 | -3.5% | 228 | 1.48 | 3.3% | 83.7 | 3/3 | 1.00 | 0.86 | -0.04 | 3 | 3.3% | 0.71 | 0.71 | 10.6% | 9.5% | 10.9% | 10.8%/8.9% | 6.9 (interpolated) | pass | 0.128 (unverified) | 0.72 |
| 178 | `cfg_8392` | timeframe=1min, profile=range, va=0.5, accept=30m, window=270, side=both, target=far, stop=ext, invalidate=on, open_dist=any | 209/110/4/20 | 343 | 10.3% | 2.0% | 0.88 | -3.2% | 164 | 1.35 | 2.8% | 151.6 | 4/4 | 1.00 | 0.53 | 0.36 | 5 | 6.7% | 0.33 | 0.51 | 8.4% | 6.5% | 8.7% | 8.8%/6.6% | 3.8 (interpolated) | pass | 0.183 (unverified) | -0.06 |
| 179 | `cfg_528e` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=270, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=far | 0/0/99/69 | 168 | 16.6% | 3.1% | 0.94 | -4.9% | 238 | 1.59 | 7.1% | 74.4 | 5/5 | 1.00 | 0.79 | 0.15 | 5 | 11.3% | 0.29 | 0.61 | 15.8% | 14.7% | 14.2% | 15.2%/11.9% | 10.1 (interpolated) | pass | 0.193 (unverified) | 0.37 |
| 180 | `cfg_18fe` | timeframe=1min, profile=range, va=0.6, accept=15m, window=270, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=far | 0/0/104/81 | 185 | 17.2% | 3.2% | 0.87 | -4.1% | 239 | 1.48 | 7.7% | 82.1 | 4/4 | 1.00 | 0.74 | 0.14 | 4 | 9.9% | 0.39 | 0.60 | 16.3% | 15.7% | 17.8% | 16.1%/12.9% | 10.2 (interpolated) | pass | 0.162 (unverified) | 0.27 |
| 181 | `cfg_b1be` | timeframe=1min, profile=range, va=0.7, accept=30m, window=270, side=both, target=beyond, stop=va0.5, invalidate=on, open_dist=far | 42/28/14/48 | 132 | 9.9% | 1.9% | 0.88 | -3.2% | 235 | 1.61 | 2.9% | 58.6 | 5/5 | 1.00 | 0.53 | 0.35 | 5 | 5.8% | 0.41 | 0.69 | 9.1% | 8.4% | 9.1% | 8.7%/6.8% | 8.2 (interpolated) | pass | 0.155 (unverified) | 0.21 |
| 182 | `cfg_324f` | timeframe=1min, profile=vol, va=0.7, accept=15m, window=270, side=short, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 53/50/15/51 | 169 | 11.8% | 2.3% | 0.93 | -4.2% | 165 | 1.57 | 2.9% | 75.1 | 4/4 | 1.00 | 0.89 | 0.04 | 5 | 8.0% | 0.30 | 0.54 | 11.1% | 9.8% | 10.9% | 10.6%/8.4% | 7.5 (interpolated) | pass | 0.187 (unverified) | 0.37 |
| 183 | `cfg_9fc8` | timeframe=1min, profile=range, va=0.8, accept=2x30m, window=270, side=short, target=eod, stop=ext, invalidate=on, open_dist=any | 0/48/65/4 | 117 | 15.3% | 2.9% | 0.88 | -2.7% | 320 | 1.84 | 4.7% | 51.6 | 4/4 | 1.00 | 0.58 | 0.30 | 3 | 5.4% | 0.64 | 0.81 | 14.7% | 14.0% | 14.9% | 13.7%/8.7% | 13.1 (interpolated) | pass | 0.110 (unverified) | -0.00 |
| 184 | `cfg_7a94` | timeframe=1min, profile=tpo, va=0.8, accept=60m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=far | 63/0/25/17 | 105 | 6.4% | 1.2% | 0.89 | -1.7% | 206 | 1.70 | 2.6% | 45.7 | 3/3 | 1.00 | 0.90 | -0.00 | 4 | 1.8% | 0.70 | 0.65 | 5.9% | 5.4% | 5.9% | 5.7%/4.2% | 7.4 (interpolated) | pass | 0.176 (unverified) | 0.52 |
| 185 | `cfg_c466` | timeframe=1min, profile=range, va=0.8, accept=60m, window=120, side=both, target=eod, stop=va1.0, invalidate=on, open_dist=any | 0/94/91/12 | 197 | 18.1% | 3.4% | 0.87 | -4.5% | 259 | 1.54 | 7.8% | 86.4 | 3/3 | 1.00 | 0.63 | 0.24 | 4 | 8.9% | 0.49 | 0.70 | 17.0% | 16.0% | 15.8% | 16.5%/11.5% | 9.7 (interpolated) | pass | 0.128 (unverified) | -0.11 |
| 186 | `cfg_d3d1` | timeframe=1min, profile=vol, va=0.8, accept=60m, window=270, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/68/98/79 | 245 | 20.2% | 3.8% | 0.90 | -6.2% | 390 | 1.50 | 8.1% | 107.7 | 3/3 | 1.00 | 0.71 | 0.20 | 4 | 7.9% | 0.57 | 0.63 | 19.1% | 17.4% | 19.4% | 19.0%/15.2% | 9.0 (interpolated) | pass | 0.156 (unverified) | -0.44 |
| 187 | `cfg_184d` | timeframe=1min, profile=vol, va=0.7, accept=15m, window=270, side=short, target=beyond, stop=ext, invalidate=on, open_dist=any | 57/81/16/15 | 169 | 12.3% | 2.4% | 0.94 | -4.8% | 205 | 1.57 | 3.4% | 75.2 | 4/4 | 1.00 | 0.83 | 0.11 | 5 | 7.6% | 0.36 | 0.52 | 11.5% | 10.8% | 11.1% | 10.9%/8.7% | 7.9 (interpolated) | pass | 0.200 (unverified) | 0.23 |
| 188 | `cfg_2b81` | timeframe=1min, profile=tpo, va=0.5, accept=30m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 122/0/11/22 | 155 | 9.7% | 1.9% | 0.96 | -2.4% | 186 | 1.74 | 2.1% | 68.7 | 4/4 | 1.00 | 0.74 | 0.22 | 5 | 3.9% | 0.58 | 0.55 | 9.1% | 8.3% | 8.6% | 9.0%/7.6% | 7.3 (interpolated) | pass | 0.261 (unverified) | 0.25 |
| 189 | `cfg_0615` | timeframe=1min, profile=range, va=0.6, accept=60m, window=270, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=far | 67/0/25/44 | 136 | 13.2% | 2.5% | 1.00 | -2.3% | 269 | 1.64 | 3.6% | 60.5 | 4/4 | 1.00 | 0.77 | 0.22 | 4 | 6.0% | 0.54 | 0.55 | 12.5% | 11.8% | 12.5% | 12.0%/9.7% | 10.3 (interpolated) | pass | 0.239 (unverified) | 0.30 |
| 190 | `cfg_e3b4` | timeframe=1min, profile=tpo, va=0.7, accept=60m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=far | 77/0/21/23 | 121 | 7.2% | 1.4% | 0.95 | -1.3% | 199 | 1.77 | 2.4% | 52.6 | 4/4 | 1.00 | 0.76 | 0.19 | 5 | 3.2% | 0.55 | 0.61 | 6.7% | 6.1% | 6.5% | 6.5%/5.0% | 7.3 (interpolated) | pass | 0.202 (unverified) | 0.59 |
| 191 | `cfg_7974` | timeframe=1min, profile=range, va=0.5, accept=30m, window=270, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=far | 108/0/17/80 | 205 | 11.2% | 2.2% | 0.88 | -3.3% | 178 | 1.40 | 3.9% | 91.5 | 4/4 | 1.00 | 0.49 | 0.39 | 5 | 7.4% | 0.32 | 0.53 | 10.2% | 9.1% | 10.2% | 9.9%/8.2% | 6.2 (interpolated) | pass | 0.172 (unverified) | -0.28 |
| 192 | `cfg_da11` | timeframe=1min, profile=tpo, va=0.8, accept=15m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 78/0/36/22 | 136 | 9.5% | 1.8% | 0.91 | -1.2% | 196 | 1.59 | 3.9% | 60.1 | 3/3 | 1.00 | 0.88 | 0.03 | 5 | 5.1% | 0.46 | 0.63 | 8.9% | 8.1% | 9.7% | 8.5%/6.9% | 8.0 (interpolated) | pass | 0.182 (unverified) | 0.11 |
| 193 | `cfg_868d` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=120, side=both, target=far, stop=va0.5, invalidate=off, open_dist=any | 102/0/35/117 | 254 | 18.0% | 3.4% | 0.91 | -5.2% | 327 | 1.43 | 6.4% | 111.0 | 3/3 | 1.00 | 0.68 | 0.23 | 3 | 1.1% | 0.93 | 0.60 | 16.4% | 15.0% | 18.7% | 15.9%/12.3% | 7.6 (interpolated) | pass | 0.186 (unverified) | -0.22 |
| 194 | `cfg_75ce` | timeframe=1min, profile=vol, va=0.5, accept=60m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=any | 166/0/39/42 | 247 | 10.3% | 2.0% | 0.89 | -2.8% | 313 | 1.42 | 4.9% | 108.9 | 3/3 | 1.00 | 0.55 | 0.34 | 3 | 1.9% | 0.79 | 0.46 | 9.0% | 7.6% | 8.5% | 9.1%/7.3% | 4.9 (interpolated) | pass | 0.198 (unverified) | -0.08 |
| 195 | `cfg_cab2` | timeframe=1min, profile=vol, va=0.7, accept=15m, window=270, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 59/0/27/83 | 169 | 13.3% | 2.5% | 0.94 | -4.4% | 162 | 1.53 | 4.1% | 74.9 | 4/4 | 1.00 | 0.83 | 0.10 | 5 | 8.9% | 0.30 | 0.51 | 12.3% | 11.6% | 9.9% | 11.7%/8.8% | 8.3 (interpolated) | pass | 0.197 (unverified) | 0.42 |
| 196 | `cfg_41dc` | timeframe=1min, profile=tpo, va=0.6, accept=15m, window=270, side=short, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 71/36/6/72 | 185 | 8.6% | 1.7% | 0.91 | -5.0% | 598 | 1.51 | 2.0% | 80.2 | 4/4 | 1.00 | 0.88 | 0.02 | 4 | 3.3% | 0.61 | 0.52 | 7.5% | 6.6% | 6.8% | 7.8%/5.9% | 5.7 (interpolated) | pass | 0.183 (unverified) | 0.14 |
| 197 | `cfg_b23b` | timeframe=1min, profile=tpo, va=0.7, accept=60m, window=120, side=both, target=far, stop=ext, invalidate=on, open_dist=any | 95/62/7/16 | 180 | 9.8% | 1.9% | 0.86 | -2.7% | 279 | 1.52 | 2.6% | 79.4 | 4/4 | 0.75 | 0.85 | 0.00 | 4 | 3.6% | 0.62 | 0.69 | 8.7% | 7.8% | 8.9% | 9.0%/6.7% | 6.0 (interpolated) | pass | 0.144 (unverified) | 0.40 |
| 198 | `cfg_2d45` | timeframe=1min, profile=range, va=0.7, accept=30m, window=120, side=both, target=far, stop=ext, invalidate=off, open_dist=any | 133/0/40/70 | 243 | 16.1% | 3.0% | 1.00 | -2.2% | 179 | 1.47 | 6.4% | 107.1 | 5/5 | 0.80 | 0.78 | 0.23 | 5 | 10.7% | 0.33 | 0.50 | 14.5% | 13.3% | 15.6% | 14.2%/11.4% | 7.2 (interpolated) | pass | 0.245 (unverified) | -0.16 |
| 199 | `cfg_8eed` | timeframe=1min, profile=range, va=0.5, accept=2x30m, window=270, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=far | 0/0/66/62 | 128 | 15.3% | 2.9% | 0.90 | -3.5% | 523 | 1.71 | 4.2% | 56.9 | 4/4 | 1.00 | 0.70 | 0.20 | 3 | 7.9% | 0.48 | 0.76 | 14.5% | 13.8% | 16.4% | 14.2%/10.4% | 12.2 (interpolated) | pass | 0.135 (unverified) | -0.33 |
| 200 | `cfg_eea6` | timeframe=1min, profile=range, va=0.5, accept=30m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=near | 90/0/13/35 | 138 | 8.8% | 1.7% | 0.91 | -2.1% | 369 | 1.63 | 1.9% | 61.1 | 4/4 | 1.00 | 0.60 | 0.32 | 3 | 4.0% | 0.53 | 0.64 | 8.1% | 7.4% | 7.3% | 8.2%/6.2% | 7.0 (interpolated) | pass | 0.188 (unverified) | 0.52 |
| 201 | `cfg_1fad` | timeframe=1min, profile=range, va=0.5, accept=30m, window=270, side=short, target=beyond, stop=ext, invalidate=off, open_dist=far | 63/0/32/10 | 105 | 9.2% | 1.8% | 0.95 | -2.8% | 146 | 1.74 | 2.8% | 46.5 | 4/4 | 1.00 | 0.67 | 0.29 | 5 | 4.0% | 0.57 | 0.57 | 8.9% | 8.3% | 9.4% | 8.5%/7.0% | 10.0 (interpolated) | pass | 0.221 (unverified) | -0.03 |
| 202 | `cfg_db79` | timeframe=1min, profile=range, va=0.8, accept=15m, window=270, side=both, target=eod, stop=ext, invalidate=on, open_dist=any | 0/167/107/44 | 318 | 19.1% | 3.6% | 0.84 | -6.5% | 364 | 1.38 | 9.9% | 141.2 | 3/3 | 1.00 | 0.81 | 0.03 | 4 | 10.5% | 0.41 | 0.62 | 17.4% | 16.2% | 19.7% | 17.1%/12.6% | 6.5 (interpolated) | pass | 0.132 (unverified) | -0.30 |
| 203 | `cfg_064b` | timeframe=1min, profile=tpo, va=0.7, accept=30m, window=270, side=short, target=beyond, stop=va1.0, invalidate=off, open_dist=any | 79/0/36/46 | 161 | 17.5% | 3.3% | 0.99 | -3.1% | 224 | 1.66 | 4.5% | 71.2 | 5/5 | 1.00 | 0.70 | 0.28 | 5 | 10.4% | 0.38 | 0.53 | 16.4% | 15.6% | 17.0% | 15.1%/12.3% | 11.1 (interpolated) | pass | 0.242 (unverified) | 0.31 |
| 204 | `cfg_1759` | timeframe=1min, profile=range, va=0.7, accept=60m, window=270, side=long, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 36/0/27/66 | 129 | 11.9% | 2.3% | 0.96 | -2.6% | 200 | 1.66 | 3.7% | 57.1 | 4/4 | 1.00 | 0.57 | 0.40 | 5 | 8.0% | 0.31 | 0.64 | 11.1% | 10.5% | 13.5% | 11.0%/8.2% | 9.8 (interpolated) | pass | 0.200 (unverified) | -0.16 |
| 205 | `cfg_f5e9` | timeframe=1min, profile=range, va=0.8, accept=30m, window=270, side=short, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/124/33 | 157 | 18.8% | 3.5% | 0.85 | -3.9% | 320 | 1.59 | 9.0% | 69.3 | 4/4 | 1.00 | 0.78 | 0.07 | 4 | 9.7% | 0.46 | 0.74 | 18.0% | 17.2% | 19.8% | 17.2%/13.2% | 12.1 (interpolated) | pass | 0.127 (unverified) | -0.33 |
| 206 | `cfg_fca8` | timeframe=1min, profile=range, va=0.5, accept=30m, window=270, side=long, target=beyond, stop=va1.0, invalidate=on, open_dist=far | 44/29/4/23 | 100 | 6.3% | 1.2% | 0.84 | -1.5% | 204 | 1.62 | 1.5% | 43.5 | 4/4 | 1.00 | 0.55 | 0.29 | 5 | 4.4% | 0.30 | 0.71 | 5.6% | 5.2% | 5.7% | 5.7%/4.1% | 7.0 (interpolated) | pass | 0.131 (unverified) | -0.20 |
| 207 | `cfg_a073` | timeframe=1min, profile=tpo, va=0.8, accept=15m, window=120, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/167/95 | 262 | 23.1% | 4.2% | 0.79 | -7.8% | 308 | 1.35 | 14.4% | 116.2 | 3/3 | 1.00 | 0.63 | 0.16 | 3 | 7.2% | 0.64 | 0.63 | 21.5% | 18.8% | 23.4% | 20.4%/15.4% | 9.0 (interpolated) | pass | 0.138 (unverified) | -0.04 |
| 208 | `cfg_99d8` | timeframe=1min, profile=range, va=0.7, accept=15m, window=270, side=both, target=eod, stop=ext, invalidate=off, open_dist=far | 0/0/114/29 | 143 | 15.2% | 2.9% | 0.90 | -3.3% | 234 | 1.59 | 7.6% | 63.2 | 4/4 | 1.00 | 0.78 | 0.12 | 5 | 7.8% | 0.48 | 0.64 | 14.3% | 13.7% | 15.6% | 13.6%/9.9% | 11.0 (interpolated) | pass | 0.173 (unverified) | -0.30 |
| 209 | `cfg_9458` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=270, side=both, target=far, stop=va0.5, invalidate=off, open_dist=any | 118/0/44/138 | 300 | 17.5% | 3.3% | 0.85 | -5.4% | 342 | 1.35 | 7.5% | 131.5 | 3/3 | 1.00 | 0.66 | 0.19 | 3 | 1.5% | 0.90 | 0.61 | 15.7% | 13.9% | 18.1% | 14.5%/10.8% | 6.5 (interpolated) | pass | 0.151 (unverified) | -0.32 |
| 210 | `cfg_33c7` | timeframe=1min, profile=tpo, va=0.8, accept=30m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 77/0/36/15 | 128 | 8.7% | 1.7% | 0.89 | -1.3% | 163 | 1.61 | 3.5% | 56.4 | 4/4 | 1.00 | 0.69 | 0.20 | 5 | 3.4% | 0.60 | 0.61 | 8.0% | 7.4% | 8.3% | 7.9%/6.3% | 7.7 (interpolated) | pass | 0.174 (unverified) | 0.84 |
| 211 | `cfg_37b5` | timeframe=1min, profile=tpo, va=0.8, accept=30m, window=270, side=short, target=far, stop=ext, invalidate=on, open_dist=any | 78/54/3/13 | 148 | 9.6% | 1.9% | 0.85 | -2.6% | 372 | 1.56 | 1.7% | 65.4 | 4/4 | 1.00 | 0.86 | -0.01 | 4 | 4.7% | 0.49 | 0.68 | 9.0% | 8.2% | 9.3% | 8.7%/7.2% | 7.4 (interpolated) | pass | 0.138 (unverified) | 0.63 |
| 212 | `cfg_02f1` | timeframe=1min, profile=tpo, va=0.8, accept=15m, window=270, side=short, target=far, stop=va0.5, invalidate=off, open_dist=any | 79/0/11/62 | 152 | 10.9% | 2.1% | 0.83 | -2.2% | 108 | 1.50 | 2.5% | 67.8 | 3/3 | 1.00 | 0.51 | 0.31 | 5 | 6.9% | 0.35 | 0.67 | 10.3% | 9.4% | 10.4% | 9.7%/7.4% | 7.9 (interpolated) | pass | 0.133 (unverified) | 0.74 |
| 213 | `cfg_8aaf` | timeframe=1min, profile=tpo, va=0.7, accept=60m, window=270, side=both, target=far, stop=ext, invalidate=on, open_dist=any | 134/85/11/17 | 247 | 11.0% | 2.1% | 0.89 | -2.5% | 274 | 1.45 | 3.4% | 108.5 | 4/4 | 0.75 | 0.90 | -0.01 | 5 | 6.4% | 0.42 | 0.61 | 9.7% | 8.6% | 9.8% | 10.0%/6.9% | 5.2 (interpolated) | pass | 0.168 (unverified) | 0.22 |
| 214 | `cfg_3def` | timeframe=1min, profile=range, va=0.7, accept=60m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=near | 80/0/34/39 | 153 | 12.0% | 2.3% | 0.88 | -2.7% | 298 | 1.60 | 3.8% | 67.3 | 4/4 | 0.75 | 0.65 | 0.24 | 5 | 7.9% | 0.33 | 0.65 | 11.2% | 10.2% | 11.6% | 10.8%/8.0% | 8.1 (interpolated) | pass | 0.147 (unverified) | -0.29 |
| 215 | `cfg_9130` | timeframe=1min, profile=range, va=0.7, accept=30m, window=270, side=both, target=far, stop=ext, invalidate=on, open_dist=any | 150/117/16/27 | 310 | 16.0% | 3.0% | 1.02 | -2.8% | 144 | 1.43 | 4.8% | 136.4 | 5/5 | 1.00 | 0.69 | 0.32 | 4 | 10.6% | 0.34 | 0.52 | 14.4% | 12.6% | 14.4% | 14.6%/11.0% | 6.0 (interpolated) | pass | 0.249 (unverified) | -0.19 |
| 216 | `cfg_e571` | timeframe=1min, profile=tpo, va=0.8, accept=60m, window=120, side=both, target=far, stop=ext, invalidate=on, open_dist=near | 53/44/7/18 | 122 | 10.4% | 2.0% | 0.81 | -2.6% | 372 | 1.62 | 2.4% | 53.7 | 3/3 | 1.00 | 0.61 | 0.20 | 4 | 2.7% | 0.74 | 0.80 | 9.7% | 9.1% | 9.9% | 9.3%/6.8% | 9.1 (interpolated) | pass | 0.117 (unverified) | 0.57 |
| 217 | `cfg_aefa` | timeframe=1min, profile=vol, va=0.6, accept=60m, window=270, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/149/103 | 252 | 22.6% | 4.2% | 0.88 | -6.7% | 329 | 1.46 | 11.1% | 110.8 | 4/4 | 1.00 | 0.61 | 0.27 | 4 | 5.7% | 0.72 | 0.60 | 20.8% | 19.7% | 16.8% | 20.8%/14.7% | 9.5 (interpolated) | pass | 0.148 (unverified) | 0.43 |
| 218 | `cfg_1bd2` | timeframe=1min, profile=range, va=0.7, accept=30m, window=270, side=both, target=beyond, stop=va0.5, invalidate=off, open_dist=far | 46/0/22/64 | 132 | 10.2% | 2.0% | 0.87 | -3.2% | 235 | 1.56 | 3.4% | 58.5 | 5/5 | 1.00 | 0.62 | 0.25 | 5 | 6.7% | 0.34 | 0.67 | 9.4% | 8.9% | 9.2% | 9.2%/6.8% | 8.4 (interpolated) | pass | 0.154 (unverified) | 0.01 |
| 219 | `cfg_194b` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=270, side=both, target=beyond, stop=va1.0, invalidate=on, open_dist=any | 117/122/29/44 | 312 | 17.4% | 3.3% | 0.98 | -3.6% | 173 | 1.41 | 6.0% | 137.7 | 5/5 | 1.00 | 0.69 | 0.30 | 5 | 5.1% | 0.68 | 0.45 | 15.1% | 13.5% | 16.2% | 15.3%/12.4% | 6.2 (interpolated) | pass | 0.232 (unverified) | -0.15 |
| 220 | `cfg_1d69` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=270, side=both, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 102/52/22/136 | 312 | 16.0% | 3.0% | 0.98 | -4.1% | 245 | 1.43 | 4.9% | 137.9 | 5/5 | 1.00 | 0.80 | 0.18 | 4 | 5.6% | 0.62 | 0.48 | 14.1% | 12.5% | 13.8% | 14.1%/11.4% | 5.9 (interpolated) | pass | 0.230 (unverified) | -0.03 |
| 221 | `cfg_7ef4` | timeframe=1min, profile=range, va=0.7, accept=30m, window=270, side=long, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 38/27/23/59 | 147 | 13.7% | 2.6% | 1.05 | -2.7% | 282 | 1.72 | 3.7% | 65.2 | 5/5 | 1.00 | 0.37 | 0.69 | 5 | 10.1% | 0.25 | 0.61 | 12.8% | 12.1% | 10.3% | 12.3%/9.7% | 9.8 (interpolated) | pass | 0.261 (unverified) | -0.39 |
| 222 | `cfg_dddf` | timeframe=1min, profile=tpo, va=0.7, accept=15m, window=120, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 92/0/13/41 | 146 | 11.0% | 2.1% | 0.91 | -2.3% | 273 | 1.61 | 2.7% | 64.1 | 4/4 | 1.00 | 0.80 | 0.11 | 4 | 2.1% | 0.79 | 0.65 | 10.3% | 9.6% | 9.8% | 10.0%/7.9% | 8.2 (interpolated) | pass | 0.178 (unverified) | 0.55 |
| 223 | `cfg_34a6` | timeframe=1min, profile=vol, va=0.6, accept=60m, window=270, side=short, target=beyond, stop=va1.0, invalidate=off, open_dist=any | 61/0/30/35 | 126 | 11.7% | 2.2% | 0.87 | -3.1% | 197 | 1.67 | 3.6% | 55.7 | 4/4 | 1.00 | 0.62 | 0.25 | 5 | 5.6% | 0.50 | 0.62 | 11.2% | 10.7% | 10.1% | 10.8%/7.5% | 10.1 (interpolated) | pass | 0.157 (unverified) | 0.34 |
| 224 | `cfg_0a01` | timeframe=1min, profile=vol, va=0.6, accept=60m, window=120, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=any | 81/0/41/63 | 185 | 14.9% | 2.8% | 0.84 | -4.8% | 263 | 1.47 | 5.9% | 81.6 | 4/4 | 1.00 | 0.64 | 0.19 | 4 | 4.3% | 0.68 | 0.61 | 13.9% | 12.8% | 11.9% | 13.2%/10.2% | 9.0 (interpolated) | pass | 0.158 (unverified) | 0.38 |
| 225 | `cfg_780e` | timeframe=1min, profile=vol, va=0.6, accept=60m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 85/0/22/15 | 122 | 10.0% | 1.9% | 1.09 | -2.1% | 206 | 1.88 | 2.6% | 53.8 | 4/4 | 1.00 | 0.61 | 0.48 | 4 | 3.3% | 0.66 | 0.46 | 9.3% | 8.7% | 9.0% | 8.8%/7.4% | 9.1 (interpolated) | pass | 0.322 (unverified) | 0.69 |
| 226 | `cfg_42d5` | timeframe=1min, profile=tpo, va=0.8, accept=30m, window=120, side=short, target=far, stop=ext, invalidate=on, open_dist=any | 66/44/2/12 | 124 | 7.9% | 1.5% | 0.75 | -2.5% | 269 | 1.55 | 1.3% | 54.8 | 4/4 | 1.00 | 0.84 | -0.08 | 5 | 3.7% | 0.52 | 0.82 | 7.3% | 6.6% | 7.3% | 7.1%/5.0% | 7.1 (interpolated) | pass | 0.090 (unverified) | 0.55 |
| 227 | `cfg_2f2d` | timeframe=1min, profile=range, va=0.6, accept=2x30m, window=270, side=long, target=beyond, stop=va1.0, invalidate=on, open_dist=any | 51/39/17/22 | 129 | 9.9% | 1.9% | 0.91 | -1.8% | 222 | 1.60 | 2.9% | 57.5 | 5/5 | 1.00 | 0.64 | 0.27 | 4 | 4.5% | 0.53 | 0.65 | 9.0% | 8.4% | 9.9% | 8.9%/6.7% | 8.0 (interpolated) | pass | 0.169 (unverified) | 0.20 |
| 228 | `cfg_59ef` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, side=both, target=beyond, stop=ext, invalidate=on, open_dist=any | 131/139/31/30 | 331 | 18.9% | 3.5% | 1.01 | -6.4% | 275 | 1.39 | 6.7% | 145.5 | 5/5 | 1.00 | 0.78 | 0.23 | 4 | 5.0% | 0.73 | 0.52 | 17.2% | 15.6% | 18.0% | 16.8%/13.3% | 6.4 (interpolated) | pass | 0.255 (unverified) | -0.12 |
| 229 | `cfg_c199` | timeframe=1min, profile=range, va=0.7, accept=60m, window=270, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/118/148 | 266 | 21.0% | 3.9% | 0.89 | -6.7% | 291 | 1.45 | 9.4% | 117.3 | 4/4 | 1.00 | 0.52 | 0.37 | 5 | 6.9% | 0.63 | 0.71 | 19.6% | 18.3% | 21.8% | 19.3%/14.1% | 8.6 (interpolated) | pass | 0.143 (unverified) | -0.04 |
| 230 | `cfg_3af9` | timeframe=1min, profile=vol, va=0.6, accept=60m, window=270, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=any | 106/0/63/83 | 252 | 17.5% | 3.3% | 0.88 | -6.3% | 263 | 1.42 | 7.7% | 111.3 | 4/4 | 1.00 | 0.62 | 0.26 | 4 | 5.2% | 0.67 | 0.53 | 16.3% | 15.0% | 13.3% | 15.6%/11.5% | 7.6 (interpolated) | pass | 0.170 (unverified) | 0.37 |
| 231 | `cfg_dbd2` | timeframe=1min, profile=tpo, va=0.8, accept=15m, window=270, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/213/107 | 320 | 27.5% | 5.0% | 0.87 | -7.7% | 369 | 1.35 | 16.6% | 143.1 | 3/3 | 1.00 | 0.79 | 0.08 | 4 | 10.4% | 0.56 | 0.53 | 26.1% | 24.8% | 28.3% | 25.1%/19.0% | 9.0 (interpolated) | pass | 0.167 (unverified) | 0.00 |
| 232 | `cfg_cc7a` | timeframe=1min, profile=vol, va=0.5, accept=15m, window=270, side=short, target=eod, stop=ext, invalidate=on, open_dist=any | 0/97/66/24 | 187 | 16.6% | 3.1% | 0.92 | -4.6% | 436 | 1.63 | 5.9% | 83.4 | 3/3 | 1.00 | 0.73 | 0.20 | 4 | 11.3% | 0.32 | 0.60 | 15.7% | 14.0% | 15.5% | 15.3%/11.0% | 9.0 (interpolated) | pass | 0.174 (unverified) | 0.22 |
| 233 | `cfg_6c5c` | timeframe=1min, profile=vol, va=0.5, accept=15m, window=270, side=short, target=beyond, stop=ext, invalidate=on, open_dist=any | 86/77/5/19 | 187 | 11.3% | 2.2% | 0.90 | -2.7% | 429 | 1.60 | 2.2% | 82.0 | 3/3 | 1.00 | 0.70 | 0.20 | 5 | 6.5% | 0.42 | 0.64 | 10.2% | 9.3% | 10.2% | 10.4%/8.0% | 6.9 (interpolated) | pass | 0.185 (unverified) | -0.32 |
| 234 | `cfg_0a47` | timeframe=1min, profile=range, va=0.7, accept=60m, window=270, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/44/104/118 | 266 | 20.5% | 3.8% | 0.88 | -6.5% | 341 | 1.48 | 8.6% | 116.7 | 4/4 | 1.00 | 0.64 | 0.24 | 5 | 6.6% | 0.64 | 0.73 | 19.3% | 17.7% | 18.8% | 19.1%/14.7% | 8.6 (interpolated) | pass | 0.135 (unverified) | -0.30 |
| 235 | `cfg_68bc` | timeframe=1min, profile=range, va=0.7, accept=15m, window=270, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=far | 0/0/96/47 | 143 | 14.4% | 2.7% | 0.87 | -3.5% | 231 | 1.56 | 6.8% | 63.5 | 4/4 | 1.00 | 0.81 | 0.06 | 4 | 8.5% | 0.40 | 0.67 | 13.7% | 12.7% | 16.3% | 12.7%/9.8% | 10.3 (interpolated) | pass | 0.149 (unverified) | -0.26 |
| 236 | `cfg_72c0` | timeframe=1min, profile=tpo, va=0.8, accept=15m, window=120, side=both, target=far, stop=va0.5, invalidate=off, open_dist=any | 112/0/20/130 | 262 | 16.1% | 3.0% | 0.88 | -3.7% | 224 | 1.40 | 5.1% | 115.0 | 3/3 | 1.00 | 0.72 | 0.16 | 5 | 5.6% | 0.63 | 0.61 | 14.4% | 12.6% | 14.9% | 14.0%/11.0% | 6.9 (interpolated) | pass | 0.170 (unverified) | 0.50 |
| 237 | `cfg_d40e` | timeframe=1min, profile=range, va=0.7, accept=30m, window=270, side=short, target=far, stop=ext, invalidate=on, open_dist=any | 81/61/8/13 | 163 | 9.7% | 1.9% | 0.85 | -2.3% | 192 | 1.58 | 2.2% | 72.0 | 5/5 | 1.00 | 0.58 | 0.26 | 4 | 6.0% | 0.37 | 0.71 | 9.0% | 7.8% | 9.5% | 8.9%/6.6% | 6.8 (interpolated) | pass | 0.119 (unverified) | -0.10 |
| 238 | `cfg_0f0e` | timeframe=1min, profile=vol, va=0.8, accept=30m, window=120, side=both, target=eod, stop=ext, invalidate=on, open_dist=near | 0/73/65/30 | 168 | 18.0% | 3.4% | 0.86 | -6.3% | 574 | 1.59 | 6.2% | 74.8 | 4/4 | 1.00 | 0.68 | 0.18 | 3 | 4.7% | 0.77 | 0.76 | 17.1% | 16.2% | 18.8% | 16.5%/13.8% | 10.7 (interpolated) | pass | 0.120 (unverified) | 0.09 |
| 239 | `cfg_2ef2` | timeframe=1min, profile=vol, va=0.7, accept=15m, window=120, side=short, target=far, stop=ext, invalidate=on, open_dist=any | 70/53/3/13 | 139 | 7.7% | 1.5% | 0.84 | -1.4% | 145 | 1.55 | 1.7% | 61.0 | 4/4 | 1.00 | 0.97 | -0.13 | 5 | 4.8% | 0.37 | 0.60 | 6.9% | 6.3% | 7.1% | 7.0%/5.5% | 6.5 (interpolated) | pass | 0.153 (unverified) | 0.39 |
| 240 | `cfg_e84c` | timeframe=1min, profile=vol, va=0.8, accept=30m, window=120, side=both, target=beyond, stop=ext, invalidate=on, open_dist=any | 53/104/45/30 | 232 | 17.2% | 3.2% | 0.86 | -6.7% | 362 | 1.43 | 6.9% | 101.7 | 4/4 | 1.00 | 0.75 | 0.12 | 3 | 8.6% | 0.50 | 0.64 | 16.1% | 14.9% | 18.1% | 15.9%/12.4% | 8.4 (interpolated) | pass | 0.145 (unverified) | 0.23 |
| 241 | `cfg_795f` | timeframe=1min, profile=range, va=0.7, accept=2x30m, window=270, side=both, target=far, stop=va0.5, invalidate=off, open_dist=any | 123/0/23/97 | 243 | 12.3% | 2.3% | 0.86 | -2.5% | 271 | 1.45 | 4.0% | 107.2 | 5/5 | 1.00 | 0.64 | 0.22 | 3 | 3.7% | 0.68 | 0.72 | 11.2% | 9.8% | 14.2% | 10.5%/8.3% | 5.8 (interpolated) | pass | 0.128 (unverified) | 0.49 |
| 242 | `cfg_1662` | timeframe=1min, profile=range, va=0.7, accept=15m, window=270, side=both, target=beyond, stop=ext, invalidate=off, open_dist=far | 56/0/60/27 | 143 | 11.6% | 2.2% | 0.83 | -3.6% | 359 | 1.48 | 5.6% | 63.2 | 4/4 | 1.00 | 0.77 | 0.06 | 4 | 5.5% | 0.52 | 0.60 | 10.9% | 10.0% | 11.7% | 10.2%/8.0% | 8.5 (interpolated) | pass | 0.151 (unverified) | -0.34 |
| 243 | `cfg_6791` | timeframe=1min, profile=tpo, va=0.7, accept=2x30m, window=270, side=short, target=beyond, stop=va1.0, invalidate=off, open_dist=any | 41/0/37/26 | 104 | 11.1% | 2.1% | 0.86 | -2.7% | 324 | 1.79 | 3.1% | 46.1 | 5/5 | 1.00 | 0.89 | -0.03 | 3 | 4.4% | 0.60 | 0.76 | 10.5% | 10.1% | 11.3% | 10.0%/8.0% | 11.2 (interpolated) | pass | 0.138 (unverified) | 0.08 |
| 244 | `cfg_2432` | timeframe=1min, profile=vol, va=0.8, accept=60m, window=120, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/54/76/69 | 199 | 17.9% | 3.3% | 0.85 | -5.5% | 477 | 1.54 | 6.9% | 87.4 | 3/3 | 1.00 | 0.71 | 0.13 | 4 | 7.3% | 0.55 | 0.72 | 16.9% | 16.0% | 17.5% | 16.8%/12.5% | 10.0 (interpolated) | pass | 0.119 (unverified) | -0.12 |
| 245 | `cfg_9e39` | timeframe=1min, profile=tpo, va=0.7, accept=60m, window=270, side=short, target=beyond, stop=va1.0, invalidate=on, open_dist=any | 49/46/17/13 | 125 | 11.4% | 2.2% | 0.86 | -3.5% | 312 | 1.71 | 2.6% | 54.9 | 4/4 | 1.00 | 0.69 | 0.16 | 4 | 6.9% | 0.37 | 0.68 | 10.9% | 10.3% | 10.7% | 10.2%/7.5% | 10.0 (interpolated) | pass | 0.146 (unverified) | 0.19 |
| 246 | `cfg_ff5f` | timeframe=1min, profile=range, va=0.7, accept=60m, window=270, side=long, target=far, stop=va0.5, invalidate=on, open_dist=any | 66/15/5/43 | 129 | 8.2% | 1.6% | 0.90 | -1.8% | 306 | 1.60 | 2.0% | 56.4 | 4/4 | 1.00 | 0.48 | 0.43 | 4 | 5.6% | 0.31 | 0.61 | 7.4% | 6.8% | 7.4% | 7.2%/5.6% | 7.1 (interpolated) | pass | 0.175 (unverified) | -0.28 |
| 247 | `cfg_97c5` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=120, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=far | 0/0/46/84 | 130 | 12.9% | 2.5% | 0.91 | -3.5% | 154 | 1.82 | 3.9% | 56.7 | 4/4 | 1.00 | 0.74 | 0.16 | 5 | 4.7% | 0.64 | 0.78 | 12.1% | 11.3% | 9.1% | 11.9%/8.5% | 10.4 (interpolated) | pass | 0.145 (unverified) | 0.58 |
| 248 | `cfg_1846` | timeframe=1min, profile=tpo, va=0.7, accept=2x30m, window=120, side=both, target=far, stop=va1.0, invalidate=on, open_dist=any | 73/36/5/12 | 126 | 7.7% | 1.5% | 0.90 | -1.3% | 245 | 1.63 | 1.9% | 55.5 | 5/5 | 0.80 | 0.58 | 0.32 | 4 | 2.7% | 0.64 | 0.63 | 7.1% | 6.4% | 8.1% | 7.1%/5.1% | 6.9 (interpolated) | pass | 0.173 (unverified) | 0.34 |
| 249 | `cfg_42ad` | timeframe=1min, profile=tpo, va=0.6, accept=15m, window=120, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=far | 70/0/13/66 | 149 | 9.9% | 1.9% | 0.81 | -4.7% | 492 | 1.48 | 2.9% | 66.0 | 4/4 | 1.00 | 0.63 | 0.18 | 4 | 4.6% | 0.53 | 0.71 | 9.2% | 8.2% | 9.6% | 9.2%/7.1% | 7.5 (interpolated) | pass | 0.137 (unverified) | 0.30 |
| 250 | `cfg_1cfb` | timeframe=1min, profile=tpo, va=0.8, accept=15m, window=120, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 63/0/21/19 | 103 | 8.5% | 1.7% | 0.88 | -1.3% | 215 | 1.67 | 2.9% | 45.6 | 3/3 | 1.00 | 0.90 | -0.03 | 5 | 4.3% | 0.48 | 0.70 | 7.9% | 7.3% | 8.8% | 7.9%/6.1% | 9.2 (interpolated) | pass | 0.163 (unverified) | 0.27 |
| 251 | `cfg_aee2` | timeframe=1min, profile=range, va=0.6, accept=15m, window=270, side=both, target=beyond, stop=va0.5, invalidate=off, open_dist=far | 59/0/18/108 | 185 | 11.0% | 2.1% | 0.82 | -2.7% | 350 | 1.47 | 2.9% | 82.5 | 4/4 | 1.00 | 0.55 | 0.27 | 5 | 5.6% | 0.49 | 0.77 | 9.8% | 8.8% | 11.7% | 9.5%/7.3% | 6.8 (interpolated) | pass | 0.116 (unverified) | -0.19 |
| 252 | `cfg_6d75` | timeframe=1min, profile=vol, va=0.8, accept=30m, window=120, side=long, target=beyond, stop=ext, invalidate=on, open_dist=any | 20/48/24/13 | 105 | 14.0% | 2.6% | 0.94 | -4.5% | 553 | 1.83 | 3.4% | 46.6 | 4/4 | 1.00 | 0.59 | 0.35 | 4 | 4.0% | 0.72 | 0.78 | 13.4% | 12.8% | 14.7% | 12.7%/9.4% | 13.7 (interpolated) | pass | 0.159 (unverified) | 0.16 |
| 253 | `cfg_35f3` | timeframe=1min, profile=tpo, va=0.6, accept=30m, window=270, side=short, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 62/22/8/76 | 168 | 8.7% | 1.7% | 0.81 | -3.4% | 491 | 1.53 | 2.0% | 73.0 | 5/5 | 1.00 | 0.91 | -0.10 | 4 | 3.5% | 0.60 | 0.72 | 7.9% | 6.9% | 7.5% | 7.9%/6.1% | 6.1 (interpolated) | pass | 0.104 (unverified) | 0.42 |
| 254 | `cfg_3bfc` | timeframe=1min, profile=vol, va=0.7, accept=15m, window=270, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/138/195 | 333 | 20.6% | 3.8% | 0.83 | -9.2% | 263 | 1.34 | 11.8% | 147.9 | 4/4 | 1.00 | 0.83 | 0.00 | 4 | 13.1% | 0.37 | 0.55 | 18.9% | 17.1% | 18.8% | 18.3%/13.8% | 6.8 (interpolated) | pass | 0.137 (unverified) | 0.44 |
| 255 | `cfg_1960` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=far | 58/0/15/38 | 111 | 10.9% | 2.1% | 1.00 | -2.4% | 179 | 1.68 | 3.0% | 49.0 | 5/5 | 1.00 | 0.44 | 0.56 | 5 | 6.3% | 0.41 | 0.56 | 10.2% | 9.4% | 11.0% | 9.7%/7.6% | 10.4 (interpolated) | pass | 0.242 (unverified) | 0.55 |
| 256 | `cfg_c2bf` | timeframe=1min, profile=tpo, va=0.8, accept=15m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=near | 82/0/53/48 | 183 | 17.1% | 3.2% | 0.84 | -4.0% | 281 | 1.45 | 6.3% | 80.5 | 3/3 | 1.00 | 0.89 | -0.04 | 3 | 2.0% | 0.90 | 0.59 | 15.9% | 14.8% | 17.3% | 14.7%/12.0% | 9.9 (interpolated) | pass | 0.157 (unverified) | 0.31 |
| 257 | `cfg_69ae` | timeframe=1min, profile=tpo, va=0.7, accept=2x30m, window=270, side=both, target=far, stop=va1.0, invalidate=on, open_dist=far | 62/21/6/12 | 101 | 4.3% | 0.9% | 0.82 | -0.9% | 296 | 1.69 | 1.2% | 43.6 | 5/5 | 1.00 | 0.28 | 0.53 | 4 | 1.7% | 0.61 | 0.73 | 3.7% | 3.1% | 4.6% | 3.9%/3.0% | 5.4 (interpolated) | pass | 0.110 (unverified) | 0.39 |
| 258 | `cfg_1a08` | timeframe=1min, profile=tpo, va=0.8, accept=60m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 64/0/31/10 | 105 | 6.0% | 1.2% | 0.81 | -1.7% | 206 | 1.63 | 2.8% | 45.7 | 3/3 | 1.00 | 0.68 | 0.13 | 3 | 1.6% | 0.72 | 0.69 | 5.5% | 5.1% | 5.6% | 5.1%/4.0% | 7.0 (interpolated) | pass | 0.140 (unverified) | 0.74 |
| 259 | `cfg_ddb4` | timeframe=1min, profile=vol, va=0.7, accept=15m, window=270, side=short, target=far, stop=ext, invalidate=on, open_dist=any | 82/67/6/13 | 168 | 9.0% | 1.7% | 0.91 | -1.9% | 181 | 1.54 | 2.1% | 74.3 | 4/4 | 1.00 | 0.99 | -0.08 | 5 | 4.9% | 0.44 | 0.52 | 7.9% | 7.1% | 7.7% | 7.7%/6.2% | 6.1 (interpolated) | pass | 0.193 (unverified) | 0.22 |
| 260 | `cfg_3376` | timeframe=1min, profile=vol, va=0.8, accept=2x30m, window=270, side=long, target=beyond, stop=ext, invalidate=off, open_dist=any | 25/0/54/26 | 105 | 12.5% | 2.4% | 0.87 | -5.1% | 572 | 1.65 | 4.3% | 47.0 | 4/4 | 1.00 | 0.78 | 0.09 | 4 | 3.4% | 0.73 | 0.73 | 11.9% | 11.1% | 12.2% | 11.2%/8.4% | 12.4 (interpolated) | pass | 0.144 (unverified) | -0.26 |
| 261 | `cfg_edda` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=270, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=far | 85/0/36/62 | 183 | 12.3% | 2.3% | 0.88 | -4.6% | 552 | 1.48 | 4.6% | 81.2 | 4/4 | 1.00 | 0.75 | 0.13 | 5 | 7.5% | 0.39 | 0.55 | 11.4% | 10.7% | 11.0% | 10.7%/9.0% | 7.3 (interpolated) | pass | 0.180 (unverified) | 0.17 |
| 262 | `cfg_8680` | timeframe=1min, profile=tpo, va=0.8, accept=15m, window=270, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/135/185 | 320 | 23.4% | 4.3% | 0.90 | -10.1% | 422 | 1.39 | 11.8% | 141.6 | 3/3 | 1.00 | 0.79 | 0.10 | 4 | 15.1% | 0.33 | 0.53 | 21.8% | 18.9% | 23.8% | 20.9%/14.6% | 7.6 (interpolated) | pass | 0.179 (unverified) | 0.24 |
| 263 | `cfg_4f0b` | timeframe=1min, profile=range, va=0.6, accept=2x30m, window=270, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=far | 60/0/24/38 | 122 | 11.3% | 2.2% | 0.85 | -2.8% | 342 | 1.60 | 3.0% | 54.4 | 5/5 | 1.00 | 0.53 | 0.32 | 4 | 2.5% | 0.78 | 0.72 | 10.6% | 10.0% | 10.8% | 10.3%/7.5% | 9.8 (interpolated) | pass | 0.131 (unverified) | 0.13 |
| 264 | `cfg_567a` | timeframe=1min, profile=tpo, va=0.5, accept=15m, window=270, side=short, target=beyond, stop=va1.0, invalidate=off, open_dist=any | 104/0/11/67 | 182 | 10.8% | 2.1% | 0.81 | -3.6% | 313 | 1.48 | 2.7% | 79.9 | 3/3 | 1.00 | 0.61 | 0.19 | 3 | 5.0% | 0.51 | 0.64 | 9.8% | 8.8% | 8.3% | 9.9%/7.8% | 6.7 (interpolated) | pass | 0.162 (unverified) | 0.36 |
| 265 | `cfg_611d` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=any | 193/0/39/77 | 309 | 15.2% | 2.9% | 0.90 | -4.1% | 535 | 1.40 | 6.1% | 136.4 | 5/5 | 0.80 | 0.58 | 0.32 | 3 | 5.7% | 0.57 | 0.42 | 13.3% | 11.6% | 15.9% | 13.2%/11.1% | 5.7 (interpolated) | pass | 0.199 (unverified) | 0.40 |
| 266 | `cfg_e611` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=270, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/193/147 | 340 | 28.8% | 5.2% | 0.99 | -7.8% | 388 | 1.41 | 15.5% | 149.6 | 4/4 | 1.00 | 0.75 | 0.24 | 5 | 16.6% | 0.38 | 0.42 | 27.7% | 25.6% | 23.9% | 26.5%/21.0% | 8.5 (interpolated) | pass | 0.240 (unverified) | 0.22 |
| 267 | `cfg_8a36` | timeframe=1min, profile=vol, va=0.5, accept=15m, window=270, side=short, target=eod, stop=ext, invalidate=on, open_dist=far | 0/66/44/3 | 113 | 12.2% | 2.3% | 0.89 | -4.5% | 519 | 1.79 | 3.7% | 49.8 | 3/3 | 1.00 | 0.71 | 0.18 | 4 | 6.4% | 0.45 | 0.70 | 11.6% | 11.2% | 11.6% | 10.8%/8.0% | 11.1 (interpolated) | pass | 0.153 (unverified) | 0.65 |
| 268 | `cfg_5319` | timeframe=1min, profile=range, va=0.8, accept=30m, window=270, side=short, target=eod, stop=ext, invalidate=on, open_dist=any | 0/83/60/14 | 157 | 12.7% | 2.4% | 0.77 | -5.8% | 706 | 1.53 | 5.4% | 69.9 | 4/4 | 1.00 | 0.71 | 0.05 | 4 | 5.0% | 0.58 | 0.81 | 11.7% | 11.2% | 15.6% | 11.6%/8.7% | 9.1 (interpolated) | pass | 0.089 (unverified) | -0.40 |
| 269 | `cfg_d36f` | timeframe=1min, profile=range, va=0.5, accept=30m, window=270, side=both, target=beyond, stop=ext, invalidate=off, open_dist=any | 174/0/85/84 | 343 | 15.6% | 2.9% | 0.81 | -5.3% | 266 | 1.27 | 9.1% | 151.3 | 4/4 | 1.00 | 0.55 | 0.25 | 4 | 5.1% | 0.67 | 0.53 | 14.4% | 12.1% | 14.3% | 14.2%/10.9% | 5.5 (interpolated) | pass | 0.136 (unverified) | 0.38 |
| 270 | `cfg_cc69` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, side=both, target=beyond, stop=ext, invalidate=off, open_dist=any | 148/0/95/88 | 331 | 21.6% | 4.0% | 0.99 | -4.5% | 288 | 1.37 | 10.4% | 145.7 | 5/5 | 1.00 | 0.79 | 0.20 | 3 | 6.4% | 0.67 | 0.45 | 19.0% | 17.3% | 20.8% | 18.4%/15.0% | 7.0 (interpolated) | pass | 0.248 (unverified) | 0.13 |
| 271 | `cfg_51b6` | timeframe=1min, profile=range, va=0.6, accept=2x30m, window=270, side=long, target=beyond, stop=ext, invalidate=on, open_dist=any | 51/52/17/9 | 129 | 9.3% | 1.8% | 0.85 | -2.2% | 222 | 1.56 | 2.9% | 57.3 | 5/5 | 0.80 | 0.62 | 0.23 | 4 | 3.9% | 0.56 | 0.69 | 8.7% | 8.0% | 9.9% | 8.3%/6.1% | 7.7 (interpolated) | pass | 0.139 (unverified) | 0.05 |
| 272 | `cfg_17ef` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 89/0/17/26 | 132 | 8.2% | 1.6% | 0.92 | -2.0% | 191 | 1.64 | 2.6% | 58.1 | 5/5 | 1.00 | 0.79 | 0.12 | 3 | 2.5% | 0.68 | 0.56 | 7.5% | 6.8% | 8.0% | 7.2%/5.9% | 7.5 (interpolated) | pass | 0.194 (unverified) | 0.27 |
| 273 | `cfg_6362` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=270, side=short, target=beyond, stop=va1.0, invalidate=on, open_dist=any | 74/74/10/13 | 171 | 11.3% | 2.2% | 0.95 | -3.5% | 224 | 1.58 | 2.7% | 75.9 | 4/4 | 1.00 | 0.80 | 0.15 | 5 | 7.6% | 0.31 | 0.47 | 10.0% | 9.1% | 10.2% | 10.2%/7.6% | 7.3 (interpolated) | pass | 0.226 (unverified) | -0.05 |
| 274 | `cfg_57cd` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=far | 0/0/63/50 | 113 | 12.5% | 2.4% | 0.79 | -4.9% | 349 | 1.59 | 5.3% | 50.0 | 5/5 | 1.00 | 0.83 | -0.03 | 4 | 7.7% | 0.36 | 0.79 | 12.0% | 11.4% | 11.9% | 11.7%/9.4% | 11.3 (interpolated) | pass | 0.112 (unverified) | 0.47 |
| 275 | `cfg_038f` | timeframe=1min, profile=range, va=0.7, accept=30m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=far | 76/0/28/28 | 132 | 8.2% | 1.6% | 0.79 | -3.7% | 289 | 1.49 | 3.3% | 58.5 | 5/5 | 1.00 | 0.78 | 0.01 | 4 | 2.0% | 0.77 | 0.79 | 7.6% | 6.8% | 7.6% | 7.4%/5.2% | 7.1 (interpolated) | pass | 0.116 (unverified) | 0.06 |
| 276 | `cfg_2495` | timeframe=1min, profile=tpo, va=0.8, accept=15m, window=120, side=both, target=far, stop=ext, invalidate=on, open_dist=near | 59/58/7/35 | 159 | 9.9% | 1.9% | 0.77 | -3.7% | 270 | 1.46 | 2.6% | 70.0 | 3/3 | 1.00 | 0.70 | 0.07 | 4 | 2.8% | 0.71 | 0.76 | 9.2% | 8.3% | 9.5% | 9.3%/7.5% | 7.4 (interpolated) | pass | 0.106 (unverified) | 0.47 |
| 277 | `cfg_df53` | timeframe=1min, profile=tpo, va=0.8, accept=30m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=far | 75/0/29/24 | 128 | 7.9% | 1.5% | 0.83 | -1.9% | 147 | 1.54 | 3.2% | 56.4 | 4/4 | 1.00 | 0.74 | 0.09 | 5 | 3.5% | 0.54 | 0.68 | 7.1% | 6.4% | 7.7% | 6.7%/4.9% | 7.2 (interpolated) | pass | 0.133 (unverified) | 0.58 |
| 278 | `cfg_79eb` | timeframe=1min, profile=vol, va=0.6, accept=60m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=any | 152/0/34/60 | 246 | 14.2% | 2.7% | 0.91 | -3.2% | 418 | 1.47 | 5.2% | 108.7 | 4/4 | 1.00 | 0.48 | 0.43 | 3 | 4.3% | 0.66 | 0.49 | 12.6% | 11.3% | 11.2% | 12.4%/9.4% | 6.6 (interpolated) | pass | 0.201 (unverified) | 0.49 |
| 279 | `cfg_cefb` | timeframe=1min, profile=vol, va=0.8, accept=30m, window=120, side=long, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 16/24/22/43 | 105 | 12.3% | 2.4% | 0.86 | -4.2% | 553 | 1.76 | 3.0% | 46.6 | 4/4 | 1.00 | 0.59 | 0.27 | 3 | 2.5% | 0.82 | 0.88 | 11.8% | 11.2% | 12.3% | 11.0%/8.2% | 12.1 (interpolated) | pass | 0.112 (unverified) | -0.03 |
| 280 | `cfg_b30d` | timeframe=1min, profile=range, va=0.7, accept=30m, window=270, side=short, target=far, stop=va1.0, invalidate=on, open_dist=any | 81/70/8/4 | 163 | 9.2% | 1.8% | 0.79 | -2.3% | 196 | 1.53 | 2.2% | 72.0 | 5/5 | 1.00 | 0.59 | 0.20 | 4 | 5.9% | 0.35 | 0.75 | 8.2% | 7.2% | 8.9% | 8.4%/6.1% | 6.5 (interpolated) | pass | 0.099 (unverified) | -0.15 |
| 281 | `cfg_b877` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, side=both, target=far, stop=va1.0, invalidate=on, open_dist=any | 185/114/10/22 | 331 | 10.1% | 1.9% | 0.78 | -3.4% | 247 | 1.29 | 3.9% | 145.9 | 5/5 | 1.00 | 0.81 | -0.04 | 4 | 4.4% | 0.58 | 0.58 | 7.9% | 6.1% | 9.8% | 8.7%/5.7% | 3.8 (interpolated) | pass | 0.135 (unverified) | -0.19 |
| 282 | `cfg_449f` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=120, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=far | 62/0/19/49 | 130 | 10.4% | 2.0% | 0.85 | -3.4% | 563 | 1.56 | 3.2% | 57.7 | 4/4 | 1.00 | 0.70 | 0.15 | 3 | 5.8% | 0.42 | 0.65 | 9.8% | 8.9% | 10.9% | 9.7%/7.7% | 8.3 (interpolated) | pass | 0.157 (unverified) | 0.30 |
| 283 | `cfg_cf84` | timeframe=1min, profile=vol, va=0.7, accept=15m, window=120, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/109/166 | 275 | 19.2% | 3.6% | 0.83 | -7.1% | 289 | 1.39 | 10.1% | 121.6 | 4/4 | 1.00 | 0.82 | 0.01 | 5 | 12.5% | 0.35 | 0.59 | 17.6% | 16.1% | 17.3% | 17.5%/13.2% | 7.4 (interpolated) | pass | 0.126 (unverified) | 0.53 |
| 284 | `cfg_480c` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=270, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=far | 0/0/67/116 | 183 | 12.9% | 2.5% | 0.84 | -4.2% | 288 | 1.59 | 5.3% | 79.2 | 4/4 | 1.00 | 0.84 | 0.00 | 5 | 4.5% | 0.65 | 0.78 | 12.1% | 11.2% | 9.5% | 11.8%/8.8% | 8.0 (interpolated) | pass | 0.117 (unverified) | 0.26 |
| 285 | `cfg_6d3b` | timeframe=1min, profile=vol, va=0.6, accept=60m, window=120, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/106/79 | 185 | 18.0% | 3.4% | 0.78 | -5.1% | 357 | 1.48 | 8.9% | 81.3 | 4/4 | 1.00 | 0.55 | 0.23 | 3 | 3.1% | 0.81 | 0.74 | 16.9% | 16.2% | 14.7% | 16.6%/12.9% | 10.6 (interpolated) | pass | 0.098 (unverified) | 0.35 |
| 286 | `cfg_f791` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, side=long, target=beyond, stop=va1.0, invalidate=on, open_dist=any | 58/63/17/25 | 163 | 10.3% | 2.0% | 0.80 | -4.5% | 247 | 1.44 | 3.7% | 72.4 | 5/5 | 1.00 | 0.59 | 0.21 | 4 | 4.5% | 0.56 | 0.73 | 9.2% | 8.3% | 9.4% | 9.1%/6.2% | 6.8 (interpolated) | pass | 0.108 (unverified) | -0.26 |
| 287 | `cfg_f6d5` | timeframe=1min, profile=range, va=0.7, accept=30m, window=270, side=both, target=far, stop=va0.5, invalidate=off, open_dist=far | 70/0/13/49 | 132 | 7.6% | 1.5% | 0.84 | -1.9% | 289 | 1.53 | 2.3% | 58.5 | 5/5 | 1.00 | 0.70 | 0.14 | 4 | 3.6% | 0.52 | 0.72 | 7.1% | 6.4% | 7.0% | 7.2%/5.2% | 6.6 (interpolated) | pass | 0.138 (unverified) | 0.09 |
| 288 | `cfg_29ca` | timeframe=1min, profile=vol, va=0.5, accept=60m, window=120, side=both, target=beyond, stop=ext, invalidate=off, open_dist=any | 89/0/38/51 | 178 | 12.4% | 2.4% | 0.87 | -3.6% | 444 | 1.47 | 5.6% | 78.7 | 3/3 | 1.00 | 0.70 | 0.17 | 3 | -0.3% | 1.03 | 0.67 | 11.7% | 10.6% | 11.2% | 11.1%/9.0% | 8.2 (interpolated) | pass | 0.155 (unverified) | -0.25 |
| 289 | `cfg_e74d` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, side=both, target=beyond, stop=ext, invalidate=off, open_dist=far | 60/0/28/23 | 111 | 10.8% | 2.1% | 0.95 | -1.9% | 194 | 1.65 | 3.8% | 48.9 | 5/5 | 0.80 | 0.57 | 0.38 | 5 | 6.2% | 0.42 | 0.55 | 10.2% | 9.5% | 10.9% | 9.8%/7.5% | 10.3 (interpolated) | pass | 0.218 (unverified) | 0.77 |
| 290 | `cfg_e0e5` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=120, side=both, target=beyond, stop=va0.5, invalidate=off, open_dist=far | 48/0/11/71 | 130 | 8.4% | 1.6% | 0.85 | -1.7% | 320 | 1.62 | 2.0% | 56.7 | 4/4 | 0.75 | 0.75 | 0.09 | 4 | 3.1% | 0.63 | 0.73 | 7.8% | 7.2% | 6.2% | 7.7%/6.3% | 7.3 (interpolated) | pass | 0.132 (unverified) | 0.45 |
| 291 | `cfg_ee7c` | timeframe=1min, profile=vol, va=0.8, accept=60m, window=270, side=long, target=eod, stop=va1.0, invalidate=on, open_dist=any | 0/47/57/10 | 114 | 13.8% | 2.6% | 0.83 | -4.5% | 621 | 1.73 | 4.3% | 50.7 | 3/3 | 1.00 | 0.74 | 0.08 | 5 | 6.9% | 0.47 | 0.89 | 13.3% | 12.7% | 12.6% | 12.8%/9.0% | 12.8 (interpolated) | pass | 0.089 (unverified) | -0.28 |
| 292 | `cfg_e18c` | timeframe=1min, profile=tpo, va=0.8, accept=30m, window=270, side=both, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 72/84/40/102 | 298 | 16.6% | 3.1% | 0.83 | -8.7% | 359 | 1.36 | 6.4% | 131.7 | 4/4 | 1.00 | 0.74 | 0.10 | 4 | 5.5% | 0.63 | 0.63 | 15.2% | 13.6% | 16.3% | 15.3%/11.9% | 6.3 (interpolated) | pass | 0.148 (unverified) | 0.36 |
| 293 | `cfg_d091` | timeframe=1min, profile=vol, va=0.8, accept=60m, window=120, side=both, target=beyond, stop=va0.5, invalidate=on, open_dist=near | 25/38/35/45 | 143 | 11.6% | 2.2% | 0.78 | -4.2% | 362 | 1.53 | 4.3% | 63.5 | 3/3 | 1.00 | 0.56 | 0.22 | 4 | 4.1% | 0.65 | 0.85 | 10.9% | 10.1% | 10.7% | 10.5%/7.3% | 8.7 (interpolated) | pass | 0.092 (unverified) | -0.05 |
| 294 | `cfg_960c` | timeframe=1min, profile=range, va=0.5, accept=15m, window=270, side=long, target=beyond, stop=va1.0, invalidate=on, open_dist=far | 44/38/4/26 | 112 | 6.6% | 1.3% | 0.79 | -1.4% | 204 | 1.57 | 1.5% | 48.8 | 3/3 | 1.00 | 0.58 | 0.21 | 5 | 4.3% | 0.34 | 0.79 | 6.0% | 5.6% | 6.2% | 6.1%/4.7% | 6.7 (interpolated) | pass | 0.099 (unverified) | -0.36 |
| 295 | `cfg_e83e` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, side=both, target=far, stop=ext, invalidate=on, open_dist=any | 184/114/11/22 | 331 | 9.8% | 1.9% | 0.78 | -3.8% | 247 | 1.29 | 3.9% | 146.3 | 5/5 | 1.00 | 0.85 | -0.07 | 4 | 4.1% | 0.60 | 0.60 | 8.1% | 6.1% | 9.6% | 8.8%/6.6% | 3.9 (interpolated) | pass | 0.138 (unverified) | -0.08 |
| 296 | `cfg_2557` | timeframe=1min, profile=range, va=0.7, accept=60m, window=270, side=both, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 81/0/47/138 | 266 | 18.1% | 3.4% | 0.90 | -6.1% | 220 | 1.43 | 7.0% | 117.9 | 4/4 | 1.00 | 0.58 | 0.32 | 5 | 10.6% | 0.37 | 0.62 | 16.4% | 15.3% | 18.4% | 16.4%/13.0% | 7.2 (interpolated) | pass | 0.156 (unverified) | 0.01 |
| 297 | `cfg_7d3d` | timeframe=1min, profile=tpo, va=0.6, accept=15m, window=120, side=both, target=beyond, stop=ext, invalidate=off, open_dist=far | 83/0/31/35 | 149 | 16.0% | 3.0% | 1.13 | -5.3% | 463 | 1.74 | 4.5% | 65.1 | 4/4 | 1.00 | 0.71 | 0.41 | 3 | 1.5% | 0.91 | 0.51 | 15.3% | 14.6% | 15.6% | 14.9%/11.8% | 11.4 (interpolated) | pass | 0.345 (unverified) | 0.14 |
| 298 | `cfg_2789` | timeframe=1min, profile=range, va=0.7, accept=30m, window=270, side=both, target=far, stop=va0.5, invalidate=on, open_dist=any | 140/71/14/85 | 310 | 15.8% | 3.0% | 1.00 | -3.3% | 154 | 1.44 | 4.2% | 136.7 | 5/5 | 0.80 | 0.62 | 0.38 | 5 | 10.8% | 0.31 | 0.53 | 13.9% | 12.0% | 13.0% | 14.4%/10.8% | 5.7 (interpolated) | pass | 0.239 (unverified) | -0.44 |
| 299 | `cfg_0da2` | timeframe=1min, profile=range, va=0.7, accept=30m, window=270, side=both, target=far, stop=va0.5, invalidate=on, open_dist=far | 65/26/7/34 | 132 | 7.9% | 1.5% | 0.92 | -1.7% | 289 | 1.63 | 1.9% | 58.4 | 5/5 | 1.00 | 0.58 | 0.34 | 4 | 3.4% | 0.58 | 0.69 | 7.3% | 6.7% | 7.2% | 7.4%/5.7% | 6.8 (interpolated) | pass | 0.175 (unverified) | 0.30 |
| 300 | `cfg_74a6` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=270, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/112/200 | 312 | 19.9% | 3.7% | 0.89 | -8.4% | 318 | 1.43 | 9.5% | 138.3 | 5/5 | 1.00 | 0.60 | 0.28 | 5 | 11.5% | 0.39 | 0.57 | 17.6% | 16.2% | 16.5% | 18.0%/13.7% | 7.1 (interpolated) | pass | 0.162 (unverified) | 0.32 |
| 301 | `cfg_acd3` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, side=short, target=beyond, stop=ext, invalidate=off, open_dist=any | 82/0/48/38 | 168 | 13.4% | 2.5% | 0.93 | -3.7% | 315 | 1.54 | 5.0% | 73.9 | 5/5 | 1.00 | 0.80 | 0.13 | 3 | 1.5% | 0.88 | 0.60 | 12.3% | 11.3% | 13.4% | 11.4%/9.4% | 8.5 (interpolated) | pass | 0.189 (unverified) | 0.09 |
| 302 | `cfg_0112` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=120, side=long, target=beyond, stop=ext, invalidate=off, open_dist=any | 24/0/45/53 | 122 | 15.7% | 3.0% | 0.90 | -7.3% | 572 | 1.64 | 5.0% | 53.7 | 3/3 | 1.00 | 0.66 | 0.24 | 3 | 2.7% | 0.85 | 0.77 | 14.9% | 14.4% | 16.1% | 14.3%/11.1% | 13.2 (interpolated) | pass | 0.150 (unverified) | -0.23 |
| 303 | `cfg_14dd` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=270, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=far | 80/0/34/54 | 168 | 11.1% | 2.1% | 0.86 | -3.3% | 132 | 1.50 | 4.3% | 73.8 | 5/5 | 0.80 | 0.71 | 0.15 | 5 | 6.6% | 0.40 | 0.60 | 10.1% | 8.9% | 9.5% | 9.6%/7.2% | 7.2 (interpolated) | pass | 0.161 (unverified) | 0.40 |
| 304 | `cfg_6cb9` | timeframe=1min, profile=range, va=0.5, accept=30m, window=120, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 94/0/13/21 | 128 | 6.8% | 1.3% | 0.86 | -1.9% | 319 | 1.65 | 1.9% | 55.9 | 4/4 | 1.00 | 0.68 | 0.18 | 4 | 3.3% | 0.50 | 0.60 | 6.3% | 5.4% | 6.2% | 6.1%/4.4% | 6.4 (interpolated) | pass | 0.177 (unverified) | 0.67 |
| 305 | `cfg_f79e` | timeframe=1min, profile=range, va=0.7, accept=60m, window=270, side=long, target=far, stop=va0.5, invalidate=off, open_dist=any | 67/0/8/54 | 129 | 8.0% | 1.5% | 0.85 | -1.8% | 176 | 1.54 | 2.3% | 56.5 | 4/4 | 1.00 | 0.61 | 0.24 | 5 | 5.4% | 0.32 | 0.63 | 7.3% | 6.5% | 9.2% | 7.2%/5.3% | 7.0 (interpolated) | pass | 0.148 (unverified) | -0.15 |
| 306 | `cfg_da21` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 83/0/12/22 | 117 | 9.7% | 1.9% | 0.96 | -2.5% | 152 | 1.78 | 2.2% | 51.6 | 5/5 | 1.00 | 0.93 | 0.03 | 5 | 3.1% | 0.67 | 0.52 | 9.1% | 8.5% | 9.8% | 8.5%/7.2% | 9.3 (interpolated) | pass | 0.235 (unverified) | 1.01 |
| 307 | `cfg_8a75` | timeframe=1min, profile=vol, va=0.6, accept=60m, window=120, side=both, target=far, stop=va1.0, invalidate=off, open_dist=any | 116/0/18/48 | 182 | 10.5% | 2.0% | 0.76 | -3.7% | 450 | 1.45 | 3.9% | 79.9 | 4/4 | 1.00 | 0.56 | 0.20 | 3 | 3.5% | 0.63 | 0.60 | 9.6% | 8.5% | 9.2% | 9.3%/7.2% | 6.9 (interpolated) | pass | 0.123 (unverified) | 0.57 |
| 308 | `cfg_91d7` | timeframe=1min, profile=tpo, va=0.8, accept=60m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=any | 132/0/67/55 | 254 | 16.5% | 3.1% | 0.77 | -5.8% | 204 | 1.43 | 7.1% | 111.5 | 3/3 | 1.00 | 0.53 | 0.24 | 4 | 5.0% | 0.69 | 0.53 | 14.9% | 13.3% | 15.5% | 14.0%/11.3% | 6.8 (interpolated) | pass | 0.170 (unverified) | 0.36 |
| 309 | `cfg_2a38` | timeframe=1min, profile=tpo, va=0.6, accept=15m, window=270, side=both, target=beyond, stop=va0.5, invalidate=off, open_dist=far | 73/0/9/121 | 203 | 10.7% | 2.0% | 0.95 | -3.0% | 371 | 1.55 | 2.4% | 89.6 | 4/4 | 1.00 | 0.49 | 0.46 | 4 | 4.0% | 0.61 | 0.64 | 9.6% | 8.5% | 9.8% | 9.6%/7.4% | 6.1 (interpolated) | pass | 0.189 (unverified) | -0.10 |
| 310 | `cfg_952b` | timeframe=1min, profile=vol, va=0.8, accept=2x30m, window=270, side=long, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 21/0/29/55 | 105 | 11.1% | 2.1% | 0.85 | -4.0% | 621 | 1.69 | 3.3% | 46.9 | 4/4 | 1.00 | 0.63 | 0.22 | 5 | 6.3% | 0.42 | 0.81 | 10.3% | 9.8% | 12.1% | 10.4%/7.0% | 11.1 (interpolated) | pass | 0.118 (unverified) | -0.01 |
| 311 | `cfg_899c` | timeframe=1min, profile=tpo, va=0.6, accept=60m, window=270, side=short, target=beyond, stop=ext, invalidate=on, open_dist=any | 59/51/11/10 | 131 | 8.5% | 1.7% | 0.80 | -2.8% | 330 | 1.58 | 2.4% | 57.5 | 4/4 | 1.00 | 0.75 | 0.05 | 3 | 3.2% | 0.61 | 0.73 | 7.8% | 7.1% | 7.6% | 7.9%/5.3% | 7.1 (interpolated) | pass | 0.102 (unverified) | 0.28 |
| 312 | `cfg_3846` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=120, side=both, target=far, stop=ext, invalidate=on, open_dist=any | 139/92/3/35 | 269 | 9.9% | 1.9% | 0.81 | -4.8% | 462 | 1.36 | 2.8% | 118.6 | 4/4 | 0.75 | 0.64 | 0.17 | 3 | 0.9% | 0.87 | 0.55 | 8.5% | 6.9% | 10.1% | 8.7%/6.5% | 4.5 (interpolated) | pass | 0.133 (unverified) | 0.38 |
| 313 | `cfg_a299` | timeframe=1min, profile=vol, va=0.8, accept=60m, window=270, side=long, target=eod, stop=ext, invalidate=on, open_dist=any | 0/46/57/11 | 114 | 14.3% | 2.7% | 0.86 | -4.4% | 621 | 1.78 | 4.3% | 50.6 | 3/3 | 1.00 | 0.75 | 0.11 | 5 | 7.4% | 0.45 | 0.86 | 13.7% | 13.1% | 13.3% | 13.3%/10.6% | 13.4 (interpolated) | pass | 0.101 (unverified) | -0.19 |
| 314 | `cfg_e76c` | timeframe=1min, profile=vol, va=0.6, accept=60m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=far | 85/0/17/27 | 129 | 6.5% | 1.3% | 0.79 | -1.8% | 182 | 1.56 | 2.3% | 56.1 | 4/4 | 1.00 | 0.65 | 0.14 | 5 | 3.4% | 0.47 | 0.69 | 5.9% | 5.3% | 7.4% | 6.0%/4.4% | 6.2 (interpolated) | pass | 0.123 (unverified) | 0.78 |
| 315 | `cfg_4751` | timeframe=1min, profile=vol, va=0.5, accept=15m, window=120, side=both, target=beyond, stop=ext, invalidate=off, open_dist=far | 91/0/30/35 | 156 | 10.3% | 2.0% | 0.82 | -4.3% | 246 | 1.46 | 4.5% | 69.4 | 3/3 | 1.00 | 0.66 | 0.16 | 3 | 2.3% | 0.78 | 0.63 | 9.6% | 8.7% | 11.1% | 9.6%/7.6% | 7.5 (interpolated) | pass | 0.142 (unverified) | -0.25 |
| 316 | `cfg_6244` | timeframe=1min, profile=vol, va=0.8, accept=60m, window=270, side=both, target=beyond, stop=ext, invalidate=on, open_dist=near | 32/70/40/19 | 161 | 13.4% | 2.6% | 0.82 | -3.8% | 402 | 1.50 | 5.1% | 71.3 | 3/3 | 1.00 | 0.73 | 0.09 | 3 | 5.5% | 0.60 | 0.73 | 12.7% | 11.8% | 12.9% | 12.0%/9.4% | 9.1 (interpolated) | pass | 0.118 (unverified) | -0.33 |
| 317 | `cfg_5351` | timeframe=1min, profile=vol, va=0.5, accept=15m, window=270, side=both, target=beyond, stop=ext, invalidate=off, open_dist=far | 124/0/56/37 | 217 | 12.0% | 2.3% | 0.81 | -4.4% | 293 | 1.39 | 6.2% | 96.5 | 3/3 | 1.00 | 0.82 | -0.01 | 4 | 5.0% | 0.57 | 0.54 | 10.9% | 9.8% | 13.0% | 11.3%/8.4% | 6.3 (interpolated) | pass | 0.143 (unverified) | -0.27 |
| 318 | `cfg_c531` | timeframe=1min, profile=range, va=0.7, accept=60m, window=270, side=long, target=eod, stop=ext, invalidate=on, open_dist=any | 0/49/66/14 | 129 | 13.2% | 2.5% | 0.81 | -3.8% | 251 | 1.61 | 4.9% | 57.5 | 4/4 | 1.00 | 0.66 | 0.15 | 5 | 7.2% | 0.42 | 0.83 | 12.5% | 12.0% | 12.2% | 11.9%/8.1% | 10.9 (interpolated) | pass | 0.089 (unverified) | -0.00 |
| 319 | `cfg_4808` | timeframe=1min, profile=vol, va=0.7, accept=30m, window=270, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 57/0/28/75 | 160 | 11.5% | 2.2% | 0.85 | -4.3% | 205 | 1.49 | 3.8% | 70.9 | 5/5 | 0.80 | 0.76 | 0.09 | 5 | 7.3% | 0.34 | 0.59 | 10.4% | 9.8% | 8.3% | 10.4%/7.6% | 7.7 (interpolated) | pass | 0.145 (unverified) | 0.38 |
| 320 | `cfg_22f8` | timeframe=1min, profile=range, va=0.6, accept=15m, window=270, side=both, target=eod, stop=ext, invalidate=on, open_dist=far | 0/109/69/7 | 185 | 12.1% | 2.3% | 0.77 | -3.3% | 212 | 1.47 | 5.8% | 82.5 | 4/4 | 1.00 | 0.75 | 0.02 | 5 | 6.6% | 0.43 | 0.84 | 11.0% | 10.3% | 11.7% | 10.9%/8.0% | 7.3 (interpolated) | pass | 0.089 (unverified) | -0.42 |
| 321 | `cfg_defc` | timeframe=1min, profile=range, va=0.7, accept=60m, window=270, side=long, target=eod, stop=va1.0, invalidate=on, open_dist=any | 0/43/66/20 | 129 | 13.1% | 2.5% | 0.80 | -3.6% | 251 | 1.61 | 4.9% | 57.5 | 4/4 | 1.00 | 0.46 | 0.35 | 5 | 7.2% | 0.42 | 0.83 | 12.4% | 11.9% | 10.2% | 12.2%/8.5% | 10.8 (interpolated) | pass | 0.087 (unverified) | 0.03 |
| 322 | `cfg_eab0` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=270, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=any | 144/0/72/124 | 340 | 21.8% | 4.0% | 0.93 | -5.9% | 380 | 1.36 | 9.9% | 150.8 | 4/4 | 0.75 | 0.62 | 0.31 | 4 | 8.8% | 0.55 | 0.42 | 19.6% | 17.5% | 17.5% | 19.1%/14.5% | 6.8 (interpolated) | pass | 0.210 (unverified) | -0.11 |
| 323 | `cfg_fd51` | timeframe=1min, profile=vol, va=0.7, accept=15m, window=120, side=both, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 73/0/48/154 | 275 | 16.1% | 3.0% | 0.81 | -6.1% | 214 | 1.35 | 7.0% | 121.4 | 4/4 | 1.00 | 0.82 | -0.01 | 5 | 8.9% | 0.43 | 0.62 | 14.6% | 13.1% | 13.8% | 15.0%/10.2% | 6.5 (interpolated) | pass | 0.127 (unverified) | 0.44 |
| 324 | `cfg_0d7a` | timeframe=1min, profile=tpo, va=0.6, accept=15m, window=270, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=far | 94/0/24/85 | 203 | 10.3% | 2.0% | 0.77 | -4.1% | 420 | 1.39 | 4.2% | 89.6 | 4/4 | 1.00 | 0.54 | 0.23 | 4 | 5.1% | 0.49 | 0.66 | 9.2% | 8.3% | 9.5% | 9.7%/6.8% | 6.2 (interpolated) | pass | 0.125 (unverified) | 0.20 |
| 325 | `cfg_b7a9` | timeframe=1min, profile=tpo, va=0.6, accept=60m, window=270, side=both, target=beyond, stop=ext, invalidate=off, open_dist=far | 74/0/47/20 | 141 | 11.7% | 2.2% | 1.01 | -3.8% | 342 | 1.66 | 4.4% | 62.7 | 4/4 | 1.00 | 0.56 | 0.45 | 3 | 2.3% | 0.80 | 0.53 | 10.7% | 10.1% | 10.6% | 10.4%/8.2% | 9.1 (interpolated) | pass | 0.258 (unverified) | 0.17 |
| 326 | `cfg_7493` | timeframe=1min, profile=vol, va=0.8, accept=60m, window=270, side=long, target=beyond, stop=ext, invalidate=off, open_dist=any | 25/0/56/33 | 114 | 13.4% | 2.5% | 0.87 | -5.2% | 264 | 1.63 | 4.8% | 50.8 | 3/3 | 1.00 | 0.75 | 0.12 | 4 | 3.8% | 0.72 | 0.72 | 12.7% | 12.1% | 12.3% | 11.9%/8.6% | 11.8 (interpolated) | pass | 0.143 (unverified) | -0.51 |
| 327 | `cfg_214c` | timeframe=1min, profile=vol, va=0.6, accept=2x30m, window=270, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=near | 40/0/30/37 | 107 | 11.8% | 2.3% | 0.79 | -3.8% | 423 | 1.60 | 3.8% | 47.7 | 5/5 | 1.00 | 0.47 | 0.32 | 3 | 0.4% | 0.95 | 0.77 | 11.3% | 10.8% | 12.2% | 11.1%/7.9% | 12.0 (interpolated) | pass | 0.109 (unverified) | -0.06 |
| 328 | `cfg_512a` | timeframe=1min, profile=vol, va=0.8, accept=60m, window=270, side=long, target=far, stop=va0.5, invalidate=off, open_dist=any | 42/0/21/50 | 113 | 10.2% | 2.0% | 0.85 | -3.2% | 621 | 1.63 | 2.9% | 50.3 | 3/3 | 1.00 | 0.72 | 0.13 | 4 | 2.7% | 0.73 | 0.77 | 9.5% | 9.0% | 9.7% | 9.3%/6.4% | 9.7 (interpolated) | pass | 0.129 (unverified) | -0.30 |
| 329 | `cfg_e88b` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, side=both, target=eod, stop=ext, invalidate=on, open_dist=far | 0/85/77/4 | 166 | 12.4% | 2.4% | 0.76 | -4.0% | 275 | 1.47 | 5.9% | 73.6 | 5/5 | 1.00 | 0.77 | -0.01 | 4 | 6.5% | 0.48 | 0.86 | 11.6% | 10.8% | 12.3% | 11.5%/8.4% | 8.2 (interpolated) | pass | 0.088 (unverified) | 0.05 |
| 330 | `cfg_d534` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=270, side=short, target=beyond, stop=ext, invalidate=on, open_dist=any | 75/75/9/12 | 171 | 10.6% | 2.0% | 0.87 | -3.9% | 224 | 1.54 | 2.7% | 75.7 | 4/4 | 1.00 | 0.92 | -0.05 | 5 | 7.0% | 0.33 | 0.51 | 9.5% | 8.7% | 8.6% | 9.5%/7.6% | 7.0 (interpolated) | pass | 0.187 (unverified) | -0.05 |
| 331 | `cfg_b771` | timeframe=1min, profile=tpo, va=0.7, accept=30m, window=270, side=both, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 91/60/26/132 | 309 | 16.0% | 3.0% | 0.87 | -4.4% | 294 | 1.40 | 4.8% | 136.5 | 5/5 | 1.00 | 0.69 | 0.19 | 4 | 6.1% | 0.60 | 0.66 | 14.4% | 12.5% | 19.0% | 14.5%/11.9% | 5.7 (interpolated) | pass | 0.149 (unverified) | 0.33 |
| 332 | `cfg_a910` | timeframe=1min, profile=tpo, va=0.6, accept=60m, window=270, side=short, target=beyond, stop=va1.0, invalidate=on, open_dist=any | 58/45/9/19 | 131 | 8.5% | 1.7% | 0.80 | -2.8% | 330 | 1.59 | 2.3% | 57.3 | 4/4 | 1.00 | 0.76 | 0.03 | 3 | 3.3% | 0.60 | 0.73 | 7.8% | 7.2% | 7.8% | 7.5%/5.1% | 7.3 (interpolated) | pass | 0.103 (unverified) | 0.31 |
| 333 | `cfg_05ed` | timeframe=1min, profile=tpo, va=0.6, accept=15m, window=120, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=far | 0/0/40/109 | 149 | 12.0% | 2.3% | 0.84 | -2.8% | 210 | 1.70 | 3.8% | 65.5 | 4/4 | 1.00 | 0.62 | 0.22 | 5 | 6.9% | 0.42 | 0.83 | 11.1% | 10.4% | 11.4% | 11.0%/8.5% | 8.8 (interpolated) | pass | 0.105 (unverified) | 0.44 |
| 334 | `cfg_e2d7` | timeframe=1min, profile=range, va=0.6, accept=60m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=far | 93/0/12/31 | 136 | 8.7% | 1.7% | 0.97 | -2.4% | 247 | 1.63 | 2.3% | 60.3 | 4/4 | 1.00 | 0.75 | 0.22 | 4 | 4.4% | 0.50 | 0.53 | 8.0% | 7.5% | 7.9% | 8.1%/6.5% | 7.5 (interpolated) | pass | 0.228 (unverified) | 0.26 |
| 335 | `cfg_fe8b` | timeframe=1min, profile=range, va=0.5, accept=60m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=any | 199/0/30/46 | 275 | 9.5% | 1.8% | 0.75 | -3.6% | 226 | 1.34 | 4.1% | 122.2 | 3/3 | 1.00 | 0.46 | 0.29 | 5 | 4.3% | 0.53 | 0.54 | 8.4% | 6.6% | 7.6% | 8.9%/6.3% | 4.2 (interpolated) | pass | 0.128 (unverified) | 0.38 |
| 336 | `cfg_eee7` | timeframe=1min, profile=tpo, va=0.7, accept=2x30m, window=270, side=both, target=beyond, stop=va0.5, invalidate=on, open_dist=near | 33/14/17/46 | 110 | 9.4% | 1.8% | 0.81 | -2.7% | 247 | 1.60 | 2.3% | 48.8 | 5/5 | 0.80 | 0.68 | 0.13 | 4 | 4.3% | 0.52 | 0.79 | 8.6% | 8.1% | 8.8% | 8.6%/5.4% | 8.7 (interpolated) | pass | 0.108 (unverified) | 0.24 |
| 337 | `cfg_c252` | timeframe=1min, profile=range, va=0.8, accept=60m, window=120, side=both, target=far, stop=ext, invalidate=on, open_dist=any | 88/80/15/14 | 197 | 11.7% | 2.2% | 0.75 | -2.7% | 323 | 1.43 | 4.0% | 86.6 | 3/3 | 1.00 | 0.74 | 0.01 | 4 | 4.1% | 0.64 | 0.91 | 10.5% | 9.4% | 10.3% | 10.3%/7.7% | 6.3 (interpolated) | pass | 0.079 (unverified) | 0.09 |
| 338 | `cfg_a468` | timeframe=1min, profile=range, va=0.6, accept=60m, window=270, side=both, target=beyond, stop=ext, invalidate=on, open_dist=any | 109/121/30/19 | 279 | 14.2% | 2.7% | 0.81 | -6.6% | 291 | 1.36 | 6.0% | 122.9 | 4/4 | 1.00 | 0.72 | 0.08 | 3 | 2.3% | 0.81 | 0.66 | 12.5% | 11.0% | 13.0% | 12.6%/9.4% | 6.0 (interpolated) | pass | 0.127 (unverified) | -0.12 |
| 339 | `cfg_06da` | timeframe=1min, profile=vol, va=0.7, accept=30m, window=120, side=both, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 64/57/34/90 | 245 | 15.5% | 2.9% | 0.90 | -5.1% | 271 | 1.44 | 5.4% | 108.1 | 5/5 | 1.00 | 0.81 | 0.09 | 5 | 7.2% | 0.52 | 0.60 | 14.0% | 12.8% | 13.4% | 14.1%/10.8% | 6.8 (interpolated) | pass | 0.169 (unverified) | 0.45 |
| 340 | `cfg_cc41` | timeframe=1min, profile=vol, va=0.5, accept=30m, window=270, side=both, target=beyond, stop=ext, invalidate=off, open_dist=far | 109/0/56/30 | 195 | 11.7% | 2.2% | 0.82 | -4.7% | 223 | 1.42 | 5.6% | 86.6 | 4/4 | 1.00 | 0.62 | 0.21 | 3 | 3.2% | 0.71 | 0.58 | 10.8% | 9.6% | 12.4% | 10.5%/8.3% | 7.0 (interpolated) | pass | 0.145 (unverified) | -0.06 |
| 341 | `cfg_ce74` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=270, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/123/217 | 340 | 18.6% | 3.5% | 0.83 | -9.9% | 540 | 1.37 | 10.5% | 151.1 | 4/4 | 1.00 | 0.80 | 0.03 | 4 | 9.3% | 0.50 | 0.59 | 16.4% | 14.8% | 12.8% | 16.4%/12.7% | 6.3 (interpolated) | pass | 0.136 (unverified) | 0.39 |
| 342 | `cfg_44fa` | timeframe=1min, profile=tpo, va=0.7, accept=2x30m, window=270, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=near | 0/0/71/39 | 110 | 16.7% | 3.1% | 0.81 | -4.2% | 266 | 1.70 | 4.8% | 48.5 | 5/5 | 1.00 | 0.30 | 0.51 | 4 | 4.4% | 0.75 | 0.85 | 16.0% | 15.5% | 17.9% | 15.5%/11.8% | 15.4 (interpolated) | pass | 0.087 (unverified) | 0.16 |
| 343 | `cfg_aaf2` | timeframe=1min, profile=vol, va=0.7, accept=15m, window=270, side=both, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 90/0/63/180 | 333 | 17.6% | 3.3% | 0.82 | -8.4% | 198 | 1.31 | 8.4% | 147.7 | 4/4 | 1.00 | 0.82 | -0.00 | 5 | 11.2% | 0.33 | 0.56 | 15.9% | 13.9% | 14.9% | 16.3%/12.0% | 5.9 (interpolated) | pass | 0.142 (unverified) | 0.26 |
| 344 | `cfg_c3b5` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=270, side=both, target=beyond, stop=ext, invalidate=on, open_dist=any | 117/136/29/30 | 312 | 15.5% | 2.9% | 0.88 | -3.6% | 173 | 1.36 | 6.1% | 137.8 | 5/5 | 1.00 | 0.66 | 0.22 | 5 | 4.6% | 0.68 | 0.51 | 13.7% | 11.9% | 14.3% | 13.7%/10.0% | 5.7 (interpolated) | pass | 0.170 (unverified) | -0.14 |
| 345 | `cfg_dcd5` | timeframe=1min, profile=vol, va=0.8, accept=60m, window=270, side=long, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 21/0/36/57 | 114 | 11.0% | 2.1% | 0.78 | -3.7% | 354 | 1.59 | 3.8% | 50.8 | 3/3 | 1.00 | 0.57 | 0.21 | 5 | 5.5% | 0.50 | 0.86 | 10.4% | 9.9% | 11.0% | 9.9%/6.7% | 10.6 (interpolated) | pass | 0.090 (unverified) | -0.32 |
| 346 | `cfg_a5de` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=270, side=short, target=far, stop=va0.5, invalidate=off, open_dist=any | 74/0/24/57 | 155 | 10.7% | 2.0% | 0.77 | -3.7% | 419 | 1.46 | 3.9% | 69.0 | 3/3 | 1.00 | 0.69 | 0.09 | 4 | 5.1% | 0.51 | 0.71 | 9.7% | 8.8% | 10.8% | 8.9%/6.5% | 7.3 (interpolated) | pass | 0.112 (unverified) | -0.10 |
| 347 | `cfg_75be` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=far | 0/0/96/70 | 166 | 13.7% | 2.6% | 0.75 | -2.6% | 178 | 1.42 | 7.1% | 73.7 | 5/5 | 1.00 | 0.77 | -0.02 | 4 | 7.6% | 0.41 | 0.80 | 12.3% | 11.4% | 14.6% | 11.9%/8.2% | 8.9 (interpolated) | pass | 0.093 (unverified) | 0.46 |
| 348 | `cfg_d942` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=270, side=short, target=eod, stop=ext, invalidate=off, open_dist=any | 0/0/124/37 | 161 | 19.9% | 3.7% | 0.88 | -9.6% | 197 | 1.61 | 8.4% | 71.6 | 5/5 | 1.00 | 0.62 | 0.26 | 5 | 13.5% | 0.32 | 0.50 | 19.0% | 18.6% | 19.0% | 18.2%/14.1% | 12.4 (interpolated) | pass | 0.196 (unverified) | 0.32 |
| 349 | `cfg_bf18` | timeframe=1min, profile=tpo, va=0.7, accept=2x30m, window=270, side=both, target=far, stop=ext, invalidate=on, open_dist=far | 62/31/7/1 | 101 | 4.4% | 0.9% | 0.84 | -1.2% | 254 | 1.72 | 1.3% | 43.7 | 5/5 | 1.00 | 0.27 | 0.58 | 4 | 1.5% | 0.65 | 0.72 | 4.0% | 3.4% | 4.7% | 4.1%/3.1% | 5.6 (interpolated) | pass | 0.121 (unverified) | 0.41 |
| 350 | `cfg_6a43` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=270, side=both, target=beyond, stop=va0.5, invalidate=off, open_dist=far | 65/0/16/87 | 168 | 10.1% | 1.9% | 0.93 | -2.2% | 332 | 1.59 | 2.8% | 73.1 | 5/5 | 0.60 | 0.74 | 0.19 | 4 | 4.6% | 0.55 | 0.63 | 9.1% | 8.2% | 7.1% | 9.2%/6.8% | 6.8 (interpolated) | pass | 0.180 (unverified) | 0.04 |
| 351 | `cfg_caa1` | timeframe=1min, profile=tpo, va=0.7, accept=60m, window=270, side=both, target=beyond, stop=va1.0, invalidate=on, open_dist=any | 85/95/37/33 | 250 | 13.4% | 2.6% | 0.75 | -4.5% | 334 | 1.37 | 5.4% | 111.0 | 4/4 | 1.00 | 0.61 | 0.14 | 3 | 5.9% | 0.55 | 0.76 | 12.3% | 10.5% | 11.6% | 11.6%/8.4% | 6.0 (interpolated) | pass | 0.101 (unverified) | 0.13 |
| 352 | `cfg_ec85` | timeframe=1min, profile=vol, va=0.7, accept=60m, window=270, side=short, target=far, stop=va1.0, invalidate=off, open_dist=any | 79/0/34/20 | 133 | 8.0% | 1.6% | 0.79 | -1.9% | 307 | 1.53 | 3.5% | 58.6 | 4/4 | 1.00 | 0.78 | 0.01 | 4 | 3.8% | 0.52 | 0.56 | 7.4% | 6.6% | 7.1% | 7.5%/5.6% | 6.7 (interpolated) | pass | 0.146 (unverified) | 0.64 |
| 353 | `cfg_7dfd` | timeframe=1min, profile=vol, va=0.6, accept=60m, window=270, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=near | 46/0/31/42 | 119 | 12.9% | 2.5% | 0.81 | -4.7% | 259 | 1.58 | 4.2% | 52.6 | 4/4 | 1.00 | 0.43 | 0.37 | 3 | 2.1% | 0.81 | 0.70 | 12.2% | 11.6% | 10.2% | 11.2%/8.5% | 11.5 (interpolated) | pass | 0.123 (unverified) | 0.11 |
| 354 | `cfg_42b0` | timeframe=1min, profile=tpo, va=0.6, accept=15m, window=120, side=both, target=beyond, stop=va0.5, invalidate=off, open_dist=far | 52/0/6/91 | 149 | 8.8% | 1.7% | 0.87 | -2.4% | 364 | 1.60 | 1.6% | 65.6 | 4/4 | 1.00 | 0.47 | 0.40 | 4 | 3.0% | 0.65 | 0.77 | 8.0% | 7.3% | 8.1% | 7.8%/6.0% | 6.8 (interpolated) | pass | 0.132 (unverified) | 0.25 |
| 355 | `cfg_a85b` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, side=short, target=far, stop=va1.0, invalidate=on, open_dist=any | 77/34/2/4 | 117 | 7.7% | 1.5% | 0.84 | -2.4% | 167 | 1.73 | 1.3% | 51.0 | 5/5 | 1.00 | 0.60 | 0.24 | 5 | 4.6% | 0.40 | 0.57 | 7.1% | 6.5% | 7.7% | 6.9%/5.1% | 7.5 (interpolated) | pass | 0.177 (unverified) | 0.60 |
| 356 | `cfg_4586` | timeframe=1min, profile=range, va=0.6, accept=2x30m, window=270, side=long, target=eod, stop=ext, invalidate=on, open_dist=any | 0/54/66/9 | 129 | 9.4% | 1.8% | 0.76 | -3.5% | 222 | 1.52 | 4.5% | 57.7 | 5/5 | 1.00 | 0.64 | 0.12 | 3 | 4.0% | 0.56 | 0.81 | 8.9% | 8.1% | 10.2% | 8.4%/5.9% | 8.0 (interpolated) | pass | 0.093 (unverified) | 0.24 |
| 357 | `cfg_c02d` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=any | 204/0/41/94 | 339 | 17.8% | 3.3% | 0.97 | -4.6% | 433 | 1.39 | 6.9% | 150.3 | 4/4 | 0.75 | 0.62 | 0.35 | 3 | 3.7% | 0.74 | 0.41 | 15.8% | 14.0% | 15.6% | 16.2%/12.5% | 6.0 (interpolated) | pass | 0.236 (unverified) | 0.08 |
| 358 | `cfg_df9f` | timeframe=1min, profile=range, va=0.6, accept=2x30m, window=270, side=long, target=eod, stop=va1.0, invalidate=on, open_dist=any | 0/40/64/25 | 129 | 9.2% | 1.8% | 0.76 | -3.0% | 222 | 1.51 | 4.4% | 57.6 | 5/5 | 1.00 | 0.55 | 0.21 | 4 | 4.0% | 0.56 | 0.82 | 8.7% | 7.6% | 9.2% | 8.0%/5.4% | 7.8 (interpolated) | pass | 0.088 (unverified) | 0.14 |
| 359 | `cfg_d7ab` | timeframe=1min, profile=vol, va=0.6, accept=60m, window=270, side=both, target=beyond, stop=ext, invalidate=on, open_dist=near | 38/53/18/10 | 119 | 8.7% | 1.7% | 0.77 | -2.7% | 270 | 1.54 | 3.0% | 52.9 | 4/4 | 1.00 | 0.46 | 0.32 | 5 | 3.1% | 0.63 | 0.79 | 8.0% | 7.4% | 6.8% | 8.0%/6.0% | 7.7 (interpolated) | pass | 0.099 (unverified) | -0.28 |
| 360 | `cfg_208c` | timeframe=1min, profile=tpo, va=0.8, accept=30m, window=120, side=both, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 58/66/27/84 | 235 | 13.9% | 2.6% | 0.78 | -7.2% | 321 | 1.38 | 5.2% | 103.9 | 4/4 | 1.00 | 0.66 | 0.12 | 3 | 4.7% | 0.63 | 0.75 | 12.7% | 11.3% | 13.6% | 13.0%/8.9% | 6.7 (interpolated) | pass | 0.110 (unverified) | 0.41 |
| 361 | `cfg_12cf` | timeframe=1min, profile=tpo, va=0.6, accept=15m, window=270, side=short, target=beyond, stop=ext, invalidate=on, open_dist=any | 86/71/5/23 | 185 | 8.6% | 1.7% | 0.79 | -5.3% | 751 | 1.43 | 2.4% | 80.6 | 4/4 | 1.00 | 0.76 | 0.04 | 3 | 4.1% | 0.52 | 0.53 | 7.7% | 7.0% | 7.0% | 7.6%/5.6% | 5.9 (interpolated) | pass | 0.145 (unverified) | 0.11 |
| 362 | `cfg_500c` | timeframe=1min, profile=tpo, va=0.5, accept=15m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 137/0/12/31 | 180 | 8.2% | 1.6% | 0.76 | -2.6% | 313 | 1.48 | 2.4% | 79.2 | 3/3 | 1.00 | 0.74 | 0.03 | 4 | 2.3% | 0.69 | 0.65 | 7.3% | 6.2% | 7.5% | 7.8%/5.7% | 5.4 (interpolated) | pass | 0.150 (unverified) | 0.26 |
| 363 | `cfg_9b95` | timeframe=1min, profile=range, va=0.6, accept=2x30m, window=270, side=long, target=far, stop=va1.0, invalidate=on, open_dist=any | 76/33/4/16 | 129 | 6.4% | 1.3% | 0.76 | -1.3% | 266 | 1.53 | 1.6% | 56.6 | 5/5 | 1.00 | 0.50 | 0.26 | 4 | 3.5% | 0.44 | 0.81 | 5.8% | 5.0% | 6.5% | 5.9%/3.8% | 5.8 (interpolated) | pass | 0.084 (unverified) | 0.27 |
| 364 | `cfg_d000` | timeframe=1min, profile=tpo, va=0.5, accept=60m, window=270, side=short, target=eod, stop=ext, invalidate=off, open_dist=any | 0/0/91/32 | 123 | 15.9% | 3.0% | 0.76 | -6.2% | 396 | 1.68 | 5.9% | 54.7 | 3/3 | 1.00 | 0.60 | 0.16 | 3 | 4.9% | 0.67 | 0.74 | 15.3% | 14.9% | 14.6% | 13.9%/10.9% | 13.6 (interpolated) | pass | 0.126 (unverified) | 0.26 |
| 365 | `cfg_b067` | timeframe=1min, profile=range, va=0.6, accept=2x30m, window=270, side=both, target=beyond, stop=va1.0, invalidate=on, open_dist=any | 94/83/32/36 | 245 | 13.7% | 2.6% | 0.80 | -4.3% | 309 | 1.40 | 5.3% | 108.3 | 5/5 | 1.00 | 0.41 | 0.39 | 3 | -0.8% | 1.05 | 0.76 | 12.3% | 11.3% | 13.7% | 12.0%/8.8% | 6.5 (interpolated) | pass | 0.111 (unverified) | 0.01 |
| 366 | `cfg_d70e` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=near | 46/0/19/36 | 101 | 8.1% | 1.6% | 0.76 | -3.5% | 419 | 1.58 | 2.8% | 44.2 | 3/3 | 1.00 | 0.46 | 0.31 | 4 | 4.2% | 0.47 | 0.77 | 7.5% | 6.7% | 8.1% | 7.1%/5.1% | 8.7 (interpolated) | pass | 0.102 (unverified) | 0.23 |
| 367 | `cfg_66c4` | timeframe=1min, profile=range, va=0.5, accept=30m, window=270, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=far | 0/0/101/104 | 205 | 14.7% | 2.8% | 0.77 | -4.6% | 321 | 1.40 | 7.9% | 90.7 | 4/4 | 1.00 | 0.67 | 0.10 | 5 | 6.8% | 0.50 | 0.74 | 13.5% | 12.5% | 11.7% | 13.6%/10.4% | 8.1 (interpolated) | pass | 0.100 (unverified) | -0.29 |
| 368 | `cfg_e5ed` | timeframe=1min, profile=tpo, va=0.6, accept=15m, window=270, side=short, target=eod, stop=ext, invalidate=off, open_dist=far | 0/0/83/18 | 101 | 13.3% | 2.5% | 0.83 | -4.3% | 281 | 1.73 | 5.6% | 44.7 | 4/4 | 1.00 | 0.65 | 0.18 | 4 | 8.1% | 0.36 | 0.70 | 12.6% | 12.1% | 11.9% | 12.1%/8.3% | 13.6 (interpolated) | pass | 0.163 (unverified) | 0.08 |
| 369 | `cfg_f1c1` | timeframe=1min, profile=vol, va=0.5, accept=60m, window=120, side=both, target=far, stop=ext, invalidate=off, open_dist=any | 118/0/14/41 | 173 | 7.9% | 1.5% | 0.77 | -2.5% | 245 | 1.43 | 3.4% | 76.3 | 3/3 | 1.00 | 0.60 | 0.16 | 3 | 1.0% | 0.86 | 0.60 | 6.9% | 5.9% | 6.5% | 7.1%/5.3% | 5.3 (interpolated) | pass | 0.133 (unverified) | -0.11 |
| 370 | `cfg_0a2e` | timeframe=1min, profile=tpo, va=0.7, accept=15m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 112/0/40/27 | 179 | 8.6% | 1.7% | 0.76 | -2.0% | 197 | 1.43 | 4.4% | 78.6 | 4/4 | 1.00 | 0.71 | 0.05 | 4 | 1.4% | 0.82 | 0.78 | 7.6% | 6.7% | 8.2% | 8.1%/6.1% | 5.7 (interpolated) | pass | 0.107 (unverified) | 0.30 |
| 371 | `cfg_1b7a` | timeframe=1min, profile=vol, va=0.6, accept=60m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 89/0/29/11 | 129 | 8.4% | 1.6% | 0.95 | -2.3% | 193 | 1.72 | 2.8% | 56.8 | 4/4 | 1.00 | 0.76 | 0.19 | 5 | 2.4% | 0.71 | 0.55 | 7.6% | 7.0% | 8.2% | 7.3%/5.6% | 7.4 (interpolated) | pass | 0.223 (unverified) | 0.83 |
| 372 | `cfg_a31d` | timeframe=1min, profile=vol, va=0.7, accept=30m, window=270, side=both, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 80/78/42/108 | 308 | 16.4% | 3.1% | 0.88 | -6.7% | 275 | 1.38 | 6.6% | 136.5 | 5/5 | 1.00 | 0.85 | 0.02 | 5 | 8.1% | 0.49 | 0.56 | 14.9% | 13.1% | 11.9% | 14.3%/11.5% | 6.0 (interpolated) | pass | 0.167 (unverified) | 0.27 |
| 373 | `cfg_c87f` | timeframe=1min, profile=range, va=0.8, accept=60m, window=120, side=both, target=beyond, stop=ext, invalidate=on, open_dist=any | 47/88/45/17 | 197 | 14.5% | 2.7% | 0.79 | -4.2% | 253 | 1.46 | 6.3% | 86.5 | 3/3 | 1.00 | 0.59 | 0.19 | 4 | 7.3% | 0.48 | 0.79 | 13.1% | 12.1% | 12.9% | 13.2%/8.8% | 7.7 (interpolated) | pass | 0.086 (unverified) | 0.00 |
| 374 | `cfg_5943` | timeframe=1min, profile=range, va=0.7, accept=2x30m, window=270, side=both, target=far, stop=va0.5, invalidate=off, open_dist=near | 69/0/16/57 | 142 | 8.9% | 1.7% | 0.79 | -2.0% | 247 | 1.57 | 2.4% | 62.6 | 5/5 | 1.00 | 0.55 | 0.24 | 4 | 3.5% | 0.58 | 0.79 | 8.2% | 7.5% | 10.7% | 8.1%/5.6% | 7.3 (interpolated) | pass | 0.088 (unverified) | 0.50 |
| 375 | `cfg_340b` | timeframe=1min, profile=range, va=0.5, accept=30m, window=270, side=both, target=beyond, stop=va1.0, invalidate=on, open_dist=far | 91/70/7/37 | 205 | 8.2% | 1.6% | 0.76 | -2.3% | 237 | 1.36 | 2.7% | 90.3 | 4/4 | 1.00 | 0.43 | 0.32 | 5 | 5.2% | 0.35 | 0.72 | 6.9% | 5.9% | 8.2% | 7.0%/5.2% | 4.9 (interpolated) | pass | 0.101 (unverified) | -0.37 |
| 376 | `cfg_68ea` | timeframe=1min, profile=range, va=0.7, accept=15m, window=120, side=both, target=far, stop=va1.0, invalidate=off, open_dist=far | 60/0/17/29 | 106 | 7.8% | 1.5% | 0.78 | -3.0% | 361 | 1.56 | 2.7% | 47.2 | 4/4 | 1.00 | 0.74 | 0.04 | 3 | 1.7% | 0.80 | 0.83 | 7.1% | 6.7% | 10.5% | 7.3%/5.4% | 8.4 (interpolated) | pass | 0.110 (unverified) | 0.38 |
| 377 | `cfg_00a6` | timeframe=1min, profile=vol, va=0.5, accept=15m, window=270, side=short, target=eod, stop=ext, invalidate=off, open_dist=far | 0/0/95/18 | 113 | 15.0% | 2.8% | 0.79 | -7.4% | 341 | 1.64 | 6.2% | 50.1 | 3/3 | 1.00 | 0.52 | 0.27 | 4 | 5.7% | 0.58 | 0.57 | 14.1% | 13.6% | 14.3% | 12.9%/9.4% | 13.6 (interpolated) | pass | 0.155 (unverified) | 0.37 |
| 378 | `cfg_3467` | timeframe=1min, profile=tpo, va=0.7, accept=2x30m, window=270, side=both, target=beyond, stop=va1.0, invalidate=on, open_dist=any | 70/68/39/35 | 212 | 11.7% | 2.2% | 0.76 | -5.8% | 566 | 1.39 | 4.9% | 94.0 | 5/5 | 0.80 | 0.56 | 0.20 | 3 | 3.2% | 0.73 | 0.77 | 10.3% | 9.3% | 11.9% | 10.9%/7.8% | 6.4 (interpolated) | pass | 0.103 (unverified) | -0.03 |
| 379 | `cfg_7d4a` | timeframe=1min, profile=range, va=0.6, accept=60m, window=120, side=both, target=beyond, stop=ext, invalidate=on, open_dist=any | 83/81/18/19 | 201 | 12.4% | 2.4% | 0.86 | -5.2% | 222 | 1.46 | 4.5% | 88.5 | 4/4 | 1.00 | 0.49 | 0.37 | 4 | 3.1% | 0.73 | 0.61 | 11.4% | 10.1% | 11.6% | 11.0%/8.2% | 7.1 (interpolated) | pass | 0.144 (unverified) | 0.04 |
| 380 | `cfg_53b4` | timeframe=1min, profile=tpo, va=0.5, accept=30m, window=270, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/81/231 | 312 | 16.9% | 3.2% | 0.81 | -3.1% | 322 | 1.45 | 7.2% | 137.3 | 4/4 | 1.00 | 0.39 | 0.42 | 5 | 4.6% | 0.71 | 0.79 | 15.0% | 13.2% | 13.1% | 14.7%/10.5% | 5.9 (interpolated) | pass | 0.099 (unverified) | 0.15 |
| 381 | `cfg_996b` | timeframe=1min, profile=range, va=0.6, accept=30m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=far | 111/0/13/42 | 166 | 8.0% | 1.6% | 0.79 | -3.4% | 446 | 1.41 | 2.8% | 73.8 | 5/5 | 1.00 | 0.68 | 0.11 | 4 | 4.7% | 0.40 | 0.58 | 7.3% | 6.4% | 7.6% | 7.3%/6.0% | 5.9 (interpolated) | pass | 0.130 (unverified) | 0.27 |
| 382 | `cfg_47c8` | timeframe=1min, profile=vol, va=0.7, accept=60m, window=120, side=both, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 55/0/38/105 | 198 | 14.7% | 2.8% | 0.85 | -5.1% | 236 | 1.45 | 5.4% | 87.7 | 4/4 | 1.00 | 0.58 | 0.27 | 3 | 8.2% | 0.42 | 0.63 | 13.5% | 12.5% | 13.2% | 13.4%/9.7% | 7.8 (interpolated) | pass | 0.148 (unverified) | 0.29 |
| 383 | `cfg_60b9` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=270, side=short, target=far, stop=va1.0, invalidate=off, open_dist=any | 107/0/18/33 | 158 | 8.7% | 1.7% | 0.77 | -2.6% | 484 | 1.49 | 2.7% | 69.4 | 5/5 | 0.80 | 0.69 | 0.08 | 3 | 3.3% | 0.59 | 0.58 | 7.9% | 7.0% | 11.4% | 7.8%/5.6% | 6.7 (interpolated) | pass | 0.134 (unverified) | 0.58 |
| 384 | `cfg_72bd` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=270, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=near | 57/0/35/52 | 144 | 12.5% | 2.4% | 0.77 | -4.5% | 533 | 1.46 | 4.7% | 63.8 | 5/5 | 0.80 | 0.41 | 0.36 | 4 | 2.6% | 0.76 | 0.57 | 11.9% | 10.9% | 14.6% | 11.3%/8.5% | 9.1 (interpolated) | pass | 0.121 (unverified) | -0.22 |
| 385 | `cfg_ffd2` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, side=short, target=far, stop=ext, invalidate=on, open_dist=any | 76/32/2/7 | 117 | 7.3% | 1.4% | 0.82 | -2.3% | 183 | 1.70 | 1.2% | 51.1 | 5/5 | 1.00 | 0.74 | 0.09 | 5 | 4.2% | 0.43 | 0.60 | 6.6% | 6.0% | 7.4% | 6.4%/4.7% | 7.2 (interpolated) | pass | 0.164 (unverified) | 0.62 |
| 386 | `cfg_5734` | timeframe=1min, profile=vol, va=0.7, accept=60m, window=270, side=short, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/97/36 | 133 | 13.1% | 2.5% | 0.78 | -4.7% | 184 | 1.53 | 6.5% | 58.9 | 4/4 | 1.00 | 0.66 | 0.12 | 5 | 6.7% | 0.46 | 0.72 | 12.3% | 11.8% | 11.9% | 11.7%/9.1% | 10.9 (interpolated) | pass | 0.117 (unverified) | 0.59 |
| 387 | `cfg_b83e` | timeframe=1min, profile=tpo, va=0.7, accept=2x30m, window=270, side=both, target=eod, stop=ext, invalidate=off, open_dist=near | 0/0/72/38 | 110 | 13.2% | 2.5% | 0.78 | -3.3% | 188 | 1.59 | 4.8% | 48.4 | 5/5 | 0.60 | 0.03 | 0.75 | 5 | 6.3% | 0.49 | 0.78 | 12.6% | 12.0% | 13.2% | 12.0%/8.5% | 11.7 (interpolated) | pass | 0.113 (unverified) | -0.05 |
| 388 | `cfg_6596` | timeframe=1min, profile=range, va=0.7, accept=30m, window=270, side=long, target=far, stop=va1.0, invalidate=on, open_dist=any | 71/56/7/13 | 147 | 8.3% | 1.6% | 0.79 | -2.6% | 223 | 1.45 | 2.6% | 64.8 | 5/5 | 1.00 | 0.22 | 0.56 | 5 | 5.5% | 0.34 | 0.72 | 7.3% | 6.6% | 7.0% | 7.7%/5.2% | 6.3 (interpolated) | pass | 0.114 (unverified) | -0.32 |
| 389 | `cfg_a4a8` | timeframe=1min, profile=vol, va=0.5, accept=60m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 87/0/18/19 | 124 | 6.3% | 1.2% | 0.79 | -1.9% | 313 | 1.57 | 2.4% | 54.3 | 3/3 | 1.00 | 0.53 | 0.26 | 3 | 0.7% | 0.88 | 0.62 | 5.8% | 5.0% | 5.3% | 5.8%/4.3% | 6.0 (interpolated) | pass | 0.139 (unverified) | 0.44 |
| 390 | `cfg_eb68` | timeframe=1min, profile=vol, va=0.6, accept=2x30m, window=270, side=both, target=eod, stop=ext, invalidate=off, open_dist=near | 0/0/75/32 | 107 | 11.1% | 2.1% | 0.77 | -3.8% | 217 | 1.59 | 5.0% | 47.7 | 5/5 | 1.00 | 0.38 | 0.40 | 3 | 0.7% | 0.94 | 0.84 | 10.5% | 10.1% | 11.3% | 10.3%/7.5% | 11.1 (interpolated) | pass | 0.097 (unverified) | 0.08 |
| 391 | `cfg_b4b3` | timeframe=1min, profile=tpo, va=0.5, accept=60m, window=270, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/41/82 | 123 | 14.1% | 2.7% | 0.90 | -4.3% | 322 | 2.05 | 3.2% | 54.7 | 3/3 | 1.00 | 0.71 | 0.19 | 4 | 3.0% | 0.76 | 0.83 | 13.5% | 12.9% | -0.0% | 13.0%/9.2% | 12.0 (interpolated) | pass | 0.106 (unverified) | 0.76 |
| 392 | `cfg_f964` | timeframe=1min, profile=tpo, va=0.6, accept=15m, window=270, side=short, target=eod, stop=ext, invalidate=on, open_dist=far | 0/57/40/4 | 101 | 9.2% | 1.8% | 0.80 | -3.2% | 281 | 1.74 | 3.4% | 43.7 | 4/4 | 1.00 | 0.62 | 0.18 | 4 | 6.3% | 0.31 | 0.88 | 8.6% | 7.8% | 7.9% | 8.1%/6.0% | 10.5 (interpolated) | pass | 0.104 (unverified) | 0.16 |
| 393 | `cfg_e1ee` | timeframe=1min, profile=range, va=0.7, accept=30m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=near | 93/0/42/43 | 178 | 11.8% | 2.3% | 0.78 | -3.0% | 171 | 1.43 | 5.4% | 78.4 | 5/5 | 0.80 | 0.48 | 0.31 | 5 | 5.9% | 0.50 | 0.61 | 11.1% | 10.0% | 9.4% | 10.9%/7.5% | 7.1 (interpolated) | pass | 0.115 (unverified) | -0.38 |
| 394 | `cfg_2542` | timeframe=1min, profile=range, va=0.6, accept=15m, window=270, side=both, target=beyond, stop=ext, invalidate=off, open_dist=any | 150/0/98/115 | 363 | 17.5% | 3.3% | 0.79 | -3.8% | 315 | 1.27 | 11.2% | 159.5 | 4/4 | 1.00 | 0.71 | 0.08 | 3 | 8.2% | 0.51 | 0.59 | 15.7% | 13.4% | 17.5% | 15.7%/11.1% | 5.5 (interpolated) | pass | 0.130 (unverified) | -0.16 |
| 395 | `cfg_9066` | timeframe=1min, profile=tpo, va=0.7, accept=60m, window=120, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=any | 71/0/46/63 | 180 | 16.2% | 3.1% | 0.81 | -5.9% | 337 | 1.48 | 6.0% | 78.6 | 4/4 | 1.00 | 0.55 | 0.26 | 3 | 2.4% | 0.85 | 0.73 | 15.3% | 14.4% | 17.3% | 14.8%/10.4% | 9.7 (interpolated) | pass | 0.143 (unverified) | 0.34 |
| 396 | `cfg_917d` | timeframe=1min, profile=tpo, va=0.6, accept=60m, window=270, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=far | 66/0/20/55 | 141 | 7.9% | 1.5% | 0.77 | -4.5% | 471 | 1.46 | 3.3% | 61.8 | 4/4 | 1.00 | 0.68 | 0.09 | 4 | 2.6% | 0.67 | 0.73 | 7.1% | 6.3% | 7.4% | 6.8%/5.4% | 6.5 (interpolated) | pass | 0.117 (unverified) | 0.31 |
| 397 | `cfg_1e62` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 81/0/12/18 | 111 | 6.8% | 1.3% | 0.81 | -1.7% | 220 | 1.56 | 2.4% | 49.0 | 5/5 | 0.80 | 0.54 | 0.27 | 4 | 4.0% | 0.41 | 0.59 | 6.4% | 5.9% | 6.9% | 6.2%/4.6% | 7.3 (interpolated) | pass | 0.149 (unverified) | 0.38 |
| 398 | `cfg_f0e2` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=120, side=short, target=far, stop=va0.5, invalidate=on, open_dist=any | 70/27/2/35 | 134 | 5.7% | 1.1% | 0.77 | -1.7% | 466 | 1.52 | 1.1% | 58.1 | 4/4 | 1.00 | 0.65 | 0.12 | 4 | 2.6% | 0.53 | 0.64 | 4.8% | 4.1% | 4.8% | 5.1%/3.4% | 5.4 (interpolated) | pass | 0.120 (unverified) | 0.41 |
| 399 | `cfg_c486` | timeframe=1min, profile=range, va=0.6, accept=15m, window=120, side=both, target=far, stop=ext, invalidate=off, open_dist=any | 171/0/26/91 | 288 | 12.5% | 2.4% | 0.75 | -2.4% | 199 | 1.31 | 5.9% | 126.9 | 4/4 | 1.00 | 0.74 | 0.01 | 5 | 7.3% | 0.40 | 0.61 | 11.4% | 9.9% | 12.7% | 11.5%/8.6% | 5.2 (interpolated) | pass | 0.120 (unverified) | 0.06 |
| 400 | `cfg_2cf2` | timeframe=1min, profile=range, va=0.5, accept=30m, window=270, side=both, target=far, stop=va1.0, invalidate=on, open_dist=any | 206/94/4/39 | 343 | 9.4% | 1.8% | 0.81 | -3.5% | 164 | 1.32 | 2.8% | 151.4 | 4/4 | 1.00 | 0.45 | 0.36 | 5 | 6.1% | 0.34 | 0.55 | 7.5% | 5.6% | 8.3% | 8.3%/6.3% | 3.6 (interpolated) | pass | 0.143 (unverified) | -0.10 |
| 401 | `cfg_f7ae` | timeframe=1min, profile=tpo, va=0.6, accept=15m, window=270, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=far | 0/0/55/148 | 203 | 12.8% | 2.4% | 0.83 | -3.2% | 410 | 1.56 | 5.1% | 89.1 | 4/4 | 1.00 | 0.66 | 0.17 | 4 | 7.2% | 0.44 | 0.78 | 11.9% | 11.0% | 11.9% | 11.4%/7.9% | 7.3 (interpolated) | pass | 0.108 (unverified) | 0.19 |
| 402 | `cfg_7b7f` | timeframe=1min, profile=tpo, va=0.5, accept=30m, window=270, side=short, target=eod, stop=ext, invalidate=off, open_dist=any | 0/0/107/49 | 156 | 14.7% | 2.8% | 0.76 | -6.3% | 323 | 1.50 | 7.7% | 69.3 | 4/4 | 1.00 | 0.60 | 0.16 | 3 | 6.8% | 0.53 | 0.71 | 14.1% | 13.1% | 13.4% | 13.5%/10.0% | 9.8 (interpolated) | pass | 0.116 (unverified) | 0.31 |
| 403 | `cfg_a8c9` | timeframe=1min, profile=tpo, va=0.5, accept=30m, window=270, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/33/71/208 | 312 | 15.0% | 2.8% | 0.75 | -3.0% | 281 | 1.42 | 6.6% | 137.4 | 4/4 | 0.75 | 0.44 | 0.32 | 4 | 4.6% | 0.68 | 0.87 | 13.5% | 12.0% | 11.9% | 14.4%/9.4% | 5.5 (interpolated) | pass | 0.077 (unverified) | 0.20 |
| 404 | `cfg_ed91` | timeframe=1min, profile=range, va=0.7, accept=15m, window=120, side=both, target=far, stop=ext, invalidate=off, open_dist=any | 138/0/44/97 | 279 | 13.3% | 2.5% | 0.78 | -3.3% | 204 | 1.32 | 7.4% | 122.8 | 4/4 | 1.00 | 0.69 | 0.08 | 5 | 7.7% | 0.41 | 0.59 | 12.1% | 10.8% | 12.7% | 12.2%/9.2% | 5.5 (interpolated) | pass | 0.123 (unverified) | -0.28 |
| 405 | `cfg_4b30` | timeframe=1min, profile=range, va=0.6, accept=60m, window=270, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=far | 0/0/83/53 | 136 | 13.8% | 2.6% | 0.82 | -2.4% | 225 | 1.55 | 5.7% | 60.3 | 4/4 | 1.00 | 0.70 | 0.12 | 4 | 6.6% | 0.48 | 0.75 | 12.9% | 12.1% | 13.4% | 12.0%/9.1% | 11.0 (interpolated) | pass | 0.121 (unverified) | 0.59 |
| 406 | `cfg_7381` | timeframe=1min, profile=tpo, va=0.5, accept=60m, window=270, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/16/35/72 | 123 | 14.2% | 2.7% | 0.88 | -3.6% | 322 | 2.10 | 3.0% | 54.7 | 3/3 | 1.00 | 0.67 | 0.21 | 3 | 2.0% | 0.84 | 0.86 | 13.6% | 12.9% | -0.2% | 13.1%/9.9% | 11.6 (interpolated) | pass | 0.085 (unverified) | 0.80 |
| 407 | `cfg_bd99` | timeframe=1min, profile=range, va=0.6, accept=15m, window=120, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 94/0/18/38 | 150 | 10.1% | 2.0% | 0.85 | -3.2% | 219 | 1.58 | 3.1% | 66.2 | 4/4 | 1.00 | 0.62 | 0.23 | 5 | 4.8% | 0.51 | 0.65 | 9.3% | 8.4% | 9.7% | 9.1%/7.1% | 7.9 (interpolated) | pass | 0.174 (unverified) | -0.10 |
| 408 | `cfg_0ebc` | timeframe=1min, profile=range, va=0.7, accept=30m, window=270, side=both, target=far, stop=va1.0, invalidate=on, open_dist=near | 83/78/8/9 | 178 | 9.6% | 1.9% | 0.76 | -2.4% | 250 | 1.44 | 2.8% | 78.2 | 5/5 | 0.80 | 0.38 | 0.37 | 5 | 5.2% | 0.46 | 0.74 | 8.7% | 7.7% | 9.2% | 8.5%/6.2% | 6.3 (interpolated) | pass | 0.088 (unverified) | -0.48 |
| 409 | `cfg_e54a` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, side=both, target=beyond, stop=va1.0, invalidate=on, open_dist=far | 51/40/6/14 | 111 | 8.3% | 1.6% | 0.84 | -2.5% | 370 | 1.61 | 2.2% | 49.1 | 5/5 | 1.00 | 0.38 | 0.47 | 4 | 5.4% | 0.34 | 0.72 | 7.7% | 6.9% | 8.4% | 7.5%/5.7% | 8.2 (interpolated) | pass | 0.139 (unverified) | 0.23 |
| 410 | `cfg_a797` | timeframe=1min, profile=range, va=0.6, accept=15m, window=120, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=far | 60/0/16/55 | 131 | 11.1% | 2.1% | 0.77 | -4.1% | 369 | 1.49 | 3.3% | 58.2 | 4/4 | 1.00 | 0.73 | 0.04 | 4 | 5.6% | 0.49 | 0.76 | 10.4% | 9.6% | 12.2% | 9.6%/6.8% | 9.3 (interpolated) | pass | 0.116 (unverified) | 0.57 |
| 411 | `cfg_d02c` | timeframe=1min, profile=tpo, va=0.7, accept=60m, window=270, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/153/97 | 250 | 21.3% | 3.9% | 0.79 | -8.0% | 229 | 1.40 | 11.1% | 110.9 | 4/4 | 1.00 | 0.52 | 0.27 | 4 | 8.6% | 0.59 | 0.72 | 19.6% | 18.2% | 17.7% | 19.5%/13.2% | 8.8 (interpolated) | pass | 0.107 (unverified) | 0.24 |
| 412 | `cfg_f0a5` | timeframe=1min, profile=range, va=0.6, accept=15m, window=120, side=both, target=beyond, stop=ext, invalidate=off, open_dist=far | 66/0/29/36 | 131 | 11.5% | 2.2% | 0.78 | -3.1% | 256 | 1.50 | 4.4% | 58.1 | 4/4 | 1.00 | 0.77 | 0.01 | 5 | 6.1% | 0.46 | 0.73 | 10.8% | 9.9% | 11.7% | 10.5%/7.7% | 9.5 (interpolated) | pass | 0.121 (unverified) | 0.55 |
| 413 | `cfg_bbb9` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, side=both, target=beyond, stop=ext, invalidate=off, open_dist=any | 116/0/56/78 | 250 | 16.4% | 3.1% | 0.92 | -4.6% | 217 | 1.40 | 8.1% | 110.4 | 5/5 | 1.00 | 0.48 | 0.45 | 4 | 6.8% | 0.55 | 0.50 | 14.9% | 13.6% | 17.4% | 14.9%/11.6% | 7.0 (interpolated) | pass | 0.196 (unverified) | 0.19 |
| 414 | `cfg_4fec` | timeframe=1min, profile=range, va=0.6, accept=15m, window=270, side=short, target=beyond, stop=ext, invalidate=off, open_dist=any | 85/0/51/50 | 186 | 12.7% | 2.4% | 0.80 | -3.3% | 312 | 1.44 | 5.6% | 82.2 | 4/4 | 0.75 | 0.68 | 0.12 | 3 | 4.0% | 0.67 | 0.68 | 11.5% | 10.4% | 11.7% | 11.5%/9.3% | 7.7 (interpolated) | pass | 0.123 (unverified) | -0.12 |
| 415 | `cfg_0280` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=120, side=short, target=far, stop=va0.5, invalidate=off, open_dist=any | 75/0/3/56 | 134 | 7.1% | 1.4% | 0.83 | -1.5% | 439 | 1.55 | 1.4% | 58.0 | 4/4 | 1.00 | 0.60 | 0.23 | 3 | 3.1% | 0.56 | 0.64 | 6.2% | 5.4% | 6.4% | 6.2%/4.7% | 6.1 (interpolated) | pass | 0.136 (unverified) | 0.51 |
| 416 | `cfg_b824` | timeframe=1min, profile=vol, va=0.7, accept=60m, window=120, side=both, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 50/40/29/79 | 198 | 13.8% | 2.6% | 0.85 | -4.3% | 344 | 1.48 | 4.6% | 87.7 | 4/4 | 1.00 | 0.63 | 0.22 | 4 | 6.0% | 0.54 | 0.67 | 12.8% | 11.6% | 11.3% | 12.5%/8.6% | 7.5 (interpolated) | pass | 0.142 (unverified) | 0.48 |
| 417 | `cfg_d70a` | timeframe=1min, profile=tpo, va=0.6, accept=15m, window=270, side=long, target=eod, stop=va1.0, invalidate=off, open_dist=far | 0/0/50/52 | 102 | 9.8% | 1.9% | 0.78 | -3.6% | 566 | 1.70 | 3.9% | 45.5 | 4/4 | 1.00 | 0.25 | 0.52 | 4 | 3.6% | 0.63 | 0.98 | 9.3% | 8.7% | 8.6% | 8.7%/6.4% | 10.2 (interpolated) | pass | 0.078 (unverified) | -0.16 |
| 418 | `cfg_6517` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=270, side=short, target=far, stop=va0.5, invalidate=off, open_dist=any | 94/0/8/68 | 170 | 8.0% | 1.6% | 0.87 | -1.7% | 396 | 1.50 | 1.9% | 73.8 | 4/4 | 1.00 | 0.64 | 0.23 | 4 | 4.4% | 0.46 | 0.56 | 7.0% | 5.9% | 7.2% | 7.1%/5.7% | 5.6 (interpolated) | pass | 0.160 (unverified) | 0.15 |
| 419 | `cfg_8abe` | timeframe=1min, profile=range, va=0.7, accept=30m, window=270, side=long, target=far, stop=va0.5, invalidate=on, open_dist=any | 66/26/6/49 | 147 | 9.1% | 1.8% | 0.93 | -1.9% | 306 | 1.57 | 2.2% | 64.2 | 5/5 | 1.00 | 0.33 | 0.59 | 5 | 6.2% | 0.31 | 0.65 | 8.3% | 7.5% | 6.6% | 8.1%/6.3% | 6.9 (interpolated) | pass | 0.177 (unverified) | -0.44 |
| 420 | `cfg_5d0c` | timeframe=1min, profile=range, va=0.5, accept=2x30m, window=270, side=long, target=eod, stop=va1.0, invalidate=off, open_dist=any | 0/0/62/57 | 119 | 11.8% | 2.3% | 0.83 | -3.6% | 309 | 1.57 | 4.2% | 53.1 | 4/4 | 1.00 | 0.43 | 0.40 | 4 | 3.7% | 0.68 | 0.76 | 11.2% | 10.6% | 11.1% | 11.1%/8.4% | 10.5 (interpolated) | pass | 0.119 (unverified) | -0.29 |
| 421 | `cfg_9b13` | timeframe=1min, profile=vol, va=0.6, accept=60m, window=270, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/50/76 | 126 | 11.5% | 2.2% | 0.82 | -5.8% | 451 | 1.67 | 4.1% | 55.2 | 4/4 | 1.00 | 0.47 | 0.35 | 4 | 4.5% | 0.61 | 0.80 | 11.0% | 10.3% | 5.5% | 11.3%/8.3% | 9.9 (interpolated) | pass | 0.109 (unverified) | 0.28 |
| 422 | `cfg_798a` | timeframe=1min, profile=range, va=0.6, accept=60m, window=120, side=both, target=far, stop=ext, invalidate=off, open_dist=any | 132/0/22/47 | 201 | 11.3% | 2.2% | 0.85 | -2.2% | 192 | 1.46 | 4.0% | 88.9 | 4/4 | 1.00 | 0.45 | 0.40 | 4 | 4.0% | 0.62 | 0.61 | 10.2% | 8.8% | 10.6% | 10.1%/7.6% | 6.4 (interpolated) | pass | 0.161 (unverified) | 0.14 |
| 423 | `cfg_f65f` | timeframe=1min, profile=tpo, va=0.7, accept=30m, window=270, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=any | 123/0/78/108 | 309 | 20.1% | 3.7% | 0.82 | -5.4% | 329 | 1.34 | 9.3% | 136.2 | 5/5 | 1.00 | 0.63 | 0.19 | 5 | 6.2% | 0.68 | 0.57 | 17.9% | 16.2% | 17.5% | 18.2%/14.2% | 6.8 (interpolated) | pass | 0.143 (unverified) | 0.08 |
| 424 | `cfg_a835` | timeframe=1min, profile=vol, va=0.5, accept=2x30m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 88/0/17/9 | 114 | 5.5% | 1.1% | 0.81 | -2.0% | 330 | 1.67 | 2.0% | 49.6 | 4/4 | 1.00 | 0.74 | 0.06 | 4 | 2.7% | 0.50 | 0.61 | 4.9% | 4.4% | 5.5% | 5.0%/3.9% | 6.0 (interpolated) | pass | 0.166 (unverified) | 0.19 |
| 425 | `cfg_0c4e` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, side=both, target=beyond, stop=ext, invalidate=on, open_dist=far | 52/50/6/3 | 111 | 8.2% | 1.6% | 0.83 | -2.4% | 323 | 1.60 | 2.2% | 49.1 | 5/5 | 1.00 | 0.40 | 0.43 | 4 | 5.4% | 0.34 | 0.73 | 7.4% | 6.9% | 8.3% | 7.6%/5.3% | 8.2 (interpolated) | pass | 0.133 (unverified) | 0.26 |
| 426 | `cfg_55d6` | timeframe=1min, profile=tpo, va=0.6, accept=30m, window=120, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=far | 0/0/61/58 | 119 | 11.3% | 2.2% | 0.77 | -4.6% | 493 | 1.55 | 5.0% | 53.1 | 5/5 | 1.00 | 0.68 | 0.09 | 4 | 4.9% | 0.54 | 0.86 | 10.5% | 9.9% | 9.7% | 10.2%/7.9% | 10.0 (interpolated) | pass | 0.100 (unverified) | 0.20 |
| 427 | `cfg_b33d` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=270, side=both, target=beyond, stop=va0.5, invalidate=off, open_dist=far | 65/0/20/98 | 183 | 8.4% | 1.6% | 0.77 | -2.4% | 248 | 1.43 | 3.0% | 79.5 | 4/4 | 0.75 | 0.89 | -0.12 | 4 | 2.9% | 0.65 | 0.73 | 7.5% | 6.5% | 6.4% | 7.6%/5.9% | 5.6 (interpolated) | pass | 0.101 (unverified) | -0.04 |
| 428 | `cfg_3bee` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=270, side=both, target=beyond, stop=ext, invalidate=on, open_dist=any | 120/155/23/42 | 340 | 13.9% | 2.6% | 0.78 | -4.6% | 199 | 1.31 | 5.9% | 150.5 | 4/4 | 1.00 | 0.66 | 0.12 | 3 | 3.5% | 0.73 | 0.58 | 12.1% | 10.3% | 13.0% | 12.8%/9.3% | 4.7 (interpolated) | pass | 0.122 (unverified) | -0.28 |
| 429 | `cfg_58eb` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=270, side=short, target=far, stop=va0.5, invalidate=on, open_dist=any | 87/39/3/41 | 170 | 6.6% | 1.3% | 0.84 | -1.7% | 423 | 1.48 | 1.4% | 74.2 | 4/4 | 1.00 | 0.69 | 0.14 | 4 | 3.0% | 0.54 | 0.56 | 5.7% | 4.5% | 5.4% | 5.8%/4.0% | 4.8 (interpolated) | pass | 0.150 (unverified) | 0.16 |
| 430 | `cfg_b63f` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=120, side=both, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 82/57/16/115 | 270 | 12.9% | 2.5% | 0.84 | -4.5% | 535 | 1.39 | 3.8% | 119.0 | 4/4 | 0.75 | 0.73 | 0.11 | 3 | 3.0% | 0.73 | 0.61 | 11.0% | 9.7% | 9.4% | 11.5%/8.7% | 5.5 (interpolated) | pass | 0.138 (unverified) | 0.19 |
| 431 | `cfg_e910` | timeframe=1min, profile=range, va=0.7, accept=60m, window=120, side=both, target=eod, stop=ext, invalidate=off, open_dist=any | 0/0/136/62 | 198 | 18.9% | 3.5% | 0.80 | -5.2% | 318 | 1.45 | 10.3% | 86.5 | 4/4 | 1.00 | 0.42 | 0.38 | 3 | 8.0% | 0.53 | 0.79 | 17.9% | 16.9% | 17.7% | 17.8%/13.0% | 10.3 (interpolated) | pass | 0.102 (unverified) | -0.10 |
| 432 | `cfg_2c6f` | timeframe=1min, profile=range, va=0.7, accept=30m, window=120, side=long, target=eod, stop=ext, invalidate=off, open_dist=any | 0/0/67/41 | 108 | 12.3% | 2.4% | 0.76 | -3.5% | 642 | 1.61 | 5.6% | 47.9 | 5/5 | 0.80 | 0.43 | 0.34 | 5 | 6.8% | 0.42 | 0.88 | 11.9% | 11.5% | 12.3% | 11.4%/7.1% | 11.7 (interpolated) | pass | 0.075 (unverified) | -0.12 |
| 433 | `cfg_9482` | timeframe=1min, profile=range, va=0.7, accept=15m, window=120, side=long, target=eod, stop=ext, invalidate=off, open_dist=any | 0/0/75/58 | 133 | 13.6% | 2.6% | 0.85 | -3.5% | 293 | 1.57 | 6.3% | 59.4 | 4/4 | 1.00 | 0.45 | 0.40 | 5 | 8.6% | 0.37 | 0.72 | 12.9% | 12.1% | 13.0% | 12.4%/9.7% | 10.6 (interpolated) | pass | 0.134 (unverified) | -0.12 |
| 434 | `cfg_958e` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, side=both, target=far, stop=va1.0, invalidate=off, open_dist=far | 78/0/5/28 | 111 | 6.1% | 1.2% | 0.76 | -1.8% | 323 | 1.50 | 1.8% | 48.9 | 5/5 | 0.60 | 0.51 | 0.25 | 4 | 3.3% | 0.46 | 0.66 | 5.5% | 4.9% | 5.7% | 5.3%/4.2% | 6.4 (interpolated) | pass | 0.118 (unverified) | 0.24 |
| 435 | `cfg_8591` | timeframe=1min, profile=vol, va=0.6, accept=2x30m, window=120, side=both, target=far, stop=ext, invalidate=off, open_dist=any | 83/0/12/31 | 126 | 7.0% | 1.4% | 0.77 | -2.5% | 257 | 1.52 | 2.9% | 55.3 | 5/5 | 1.00 | 0.47 | 0.30 | 4 | 1.7% | 0.74 | 0.64 | 6.4% | 5.5% | 6.0% | 6.1%/4.4% | 6.3 (interpolated) | pass | 0.125 (unverified) | 0.33 |
| 436 | `cfg_0934` | timeframe=1min, profile=range, va=0.7, accept=30m, window=120, side=long, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 31/19/13/45 | 108 | 8.6% | 1.7% | 0.82 | -1.8% | 290 | 1.62 | 3.0% | 47.4 | 5/5 | 1.00 | 0.35 | 0.47 | 5 | 6.1% | 0.29 | 0.81 | 7.9% | 7.5% | 6.7% | 7.8%/5.6% | 8.9 (interpolated) | pass | 0.109 (unverified) | -0.35 |
| 437 | `cfg_967b` | timeframe=1min, profile=range, va=0.6, accept=60m, window=120, side=both, target=beyond, stop=ext, invalidate=off, open_dist=any | 92/0/52/57 | 201 | 13.2% | 2.5% | 0.81 | -5.2% | 331 | 1.41 | 6.7% | 88.5 | 4/4 | 1.00 | 0.41 | 0.40 | 4 | 3.4% | 0.70 | 0.57 | 12.0% | 10.7% | 12.1% | 12.4%/8.6% | 7.3 (interpolated) | pass | 0.131 (unverified) | 0.07 |
| 438 | `cfg_3e1b` | timeframe=1min, profile=range, va=0.6, accept=15m, window=120, side=both, target=beyond, stop=ext, invalidate=off, open_dist=any | 121/0/59/108 | 288 | 15.0% | 2.8% | 0.75 | -4.0% | 199 | 1.30 | 8.8% | 127.6 | 4/4 | 1.00 | 0.67 | 0.08 | 4 | 7.4% | 0.48 | 0.68 | 13.7% | 12.5% | 14.9% | 13.9%/9.7% | 6.0 (interpolated) | pass | 0.109 (unverified) | 0.08 |
| 439 | `cfg_5704` | timeframe=1min, profile=tpo, va=0.8, accept=30m, window=120, side=long, target=far, stop=va0.5, invalidate=off, open_dist=any | 45/0/12/54 | 111 | 9.9% | 1.9% | 0.82 | -2.5% | 410 | 1.65 | 3.0% | 48.9 | 4/4 | 0.75 | 0.43 | 0.39 | 4 | 3.8% | 0.61 | 0.84 | 9.1% | 8.5% | 8.2% | 8.6%/6.3% | 9.8 (interpolated) | pass | 0.118 (unverified) | 0.09 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 0.7% / 0.37 / 23 | 0.6% / 0.55 / 22 | 9.9% / 2.88 / 26 | 0.5% / 0.47 / 30 | 4.2% / 2.15 / 22 |
| 2 | 1.5% / 0.78 / 18 | -0.6% / -0.36 / 24 | 11.7% / 3.45 / 24 | -0.6% / -0.46 / 35 | 5.1% / 2.28 / 22 |
| 3 | 5.3% / 2.02 / 24 | 0.7% / 0.41 / 32 | 10.3% / 2.68 / 28 | 2.2% / 1.59 / 35 | 1.6% / 0.54 / 33 |
| 4 | 3.8% / 1.90 / 23 | -0.2% / -0.13 / 23 | 8.3% / 2.91 / 23 | 0.9% / 0.69 / 32 | 2.5% / 1.16 / 25 |
| 5 | 2.4% / 1.45 / 13 | 1.9% / 1.97 / 20 | 7.8% / 2.37 / 25 | 1.8% / 1.35 / 25 | 2.3% / 1.04 / 19 |
| 6 | 2.1% / 1.20 / 13 | 1.6% / 1.61 / 20 | 7.6% / 2.30 / 25 | 2.2% / 1.75 / 25 | 2.4% / 1.01 / 19 |
| 7 | 1.7% / 1.19 / 19 | 0.6% / 0.62 / 19 | 4.8% / 2.78 / 22 | 0.5% / 0.56 / 26 | 1.5% / 1.08 / 17 |
| 8 | 3.6% / 1.85 / 29 | -0.6% / -0.33 / 41 | 11.1% / 2.45 / 35 | 0.5% / 0.34 / 46 | 4.6% / 1.65 / 31 |
| 9 | 1.4% / 0.97 / 19 | 0.6% / 0.74 / 19 | 4.6% / 2.57 / 22 | 0.4% / 0.48 / 26 | 1.5% / 1.15 / 17 |
| 10 | 3.0% / 1.04 / 35 | 1.9% / 0.79 / 60 | 23.7% / 3.54 / 55 | 1.5% / 0.80 / 52 | -0.2% / -0.03 / 52 |
| 11 | 3.5% / 1.24 / 24 | 0.1% / 0.16 / 22 | 9.4% / 1.75 / 26 | 0.6% / 0.47 / 31 | 5.9% / 2.21 / 22 |
| 12 | 3.1% / 1.03 / 42 | 1.5% / 0.63 / 66 | 22.2% / 3.19 / 67 | 2.2% / 1.06 / 61 | -1.0% / -0.20 / 64 |
| 13 | 3.3% / 2.34 / 15 | -1.4% / -1.07 / 25 | 8.6% / 2.68 / 24 | 0.6% / 0.73 / 26 | 2.2% / 0.91 / 20 |
| 14 | 8.9% / 1.97 / 42 | 0.4% / 0.18 / 66 | 9.0% / 1.44 / 67 | 0.6% / 0.33 / 61 | 7.8% / 1.40 / 64 |
| 15 | 8.1% / 2.25 / 41 | -0.5% / -0.15 / 65 | 17.8% / 2.65 / 55 | 0.9% / 0.45 / 53 | -1.6% / -0.35 / 48 |
| 16 | 3.3% / 1.23 / 25 | -0.7% / -0.43 / 34 | 11.0% / 2.85 / 29 | 1.5% / 1.07 / 37 | 2.4% / 0.73 / 30 |
| 17 | 3.8% / 2.21 / 13 | -0.7% / -0.50 / 25 | 7.0% / 2.36 / 20 | 1.5% / 1.20 / 25 | 2.1% / 0.86 / 18 |
| 18 | 0.0% / 0.01 / 18 | 0.5% / 0.38 / 24 | 6.2% / 1.96 / 24 | 0.6% / 0.62 / 35 | 4.7% / 2.65 / 22 |
| 19 | 6.7% / 1.99 / 11 | 2.0% / 1.10 / 33 | 2.3% / 0.55 / 24 | 0.1% / 0.10 / 23 | 8.0% / 1.97 / 22 |
| 20 | 6.5% / 1.86 / 16 | 1.6% / 0.87 / 38 | 1.7% / 0.41 / 36 | -0.2% / -0.09 / 32 | 9.9% / 2.18 / 31 |
| 21 | 4.8% / 2.89 / 19 | -0.4% / -0.24 / 24 | 6.9% / 2.31 / 24 | 1.2% / 1.06 / 25 | 1.5% / 0.54 / 21 |
| 22 | 7.5% / 1.75 / 35 | 0.9% / 0.37 / 60 | 8.6% / 1.45 / 55 | 0.2% / 0.12 / 52 | 7.6% / 1.40 / 52 |
| 23 | 7.8% / 2.03 / 49 | -0.6% / -0.19 / 70 | 18.8% / 2.58 / 71 | 1.7% / 0.79 / 64 | -1.8% / -0.37 / 65 |
| 24 | 2.2% / 0.87 / 21 | -0.7% / -0.46 / 31 | 9.8% / 2.60 / 27 | 1.8% / 1.33 / 31 | 2.3% / 0.83 / 22 |
| 25 | 0.8% / 0.43 / 37 | 0.4% / 0.30 / 36 | 12.0% / 2.88 / 50 | 1.0% / 0.81 / 44 | 1.3% / 0.51 / 43 |
| 26 | 2.3% / 1.02 / 28 | 1.8% / 1.09 / 53 | 9.7% / 1.95 / 58 | 1.0% / 0.58 / 50 | 0.7% / 0.33 / 38 |
| 27 | 0.1% / 0.09 / 24 | 1.1% / 0.86 / 32 | 5.1% / 1.47 / 31 | 1.0% / 1.11 / 40 | 4.2% / 2.22 / 29 |
| 28 | 2.1% / 1.32 / 19 | 0.8% / 0.62 / 30 | 9.3% / 2.25 / 29 | 1.9% / 1.29 / 38 | -0.5% / -0.20 / 21 |
| 29 | 7.1% / 2.09 / 28 | 0.3% / 0.15 / 32 | 5.3% / 0.99 / 33 | 4.2% / 1.35 / 45 | 5.6% / 1.30 / 33 |
| 30 | 4.8% / 1.99 / 25 | 0.3% / 0.26 / 34 | 5.2% / 1.51 / 29 | 0.8% / 0.63 / 37 | 2.2% / 0.85 / 30 |
| 31 | 2.9% / 1.83 / 13 | 1.0% / 1.18 / 20 | 1.5% / 0.53 / 25 | 1.2% / 1.17 / 25 | 3.8% / 2.16 / 19 |
| 32 | 3.7% / 1.54 / 27 | -1.0% / -0.74 / 32 | 11.5% / 2.31 / 33 | -0.0% / -0.01 / 26 | 0.7% / 0.36 / 28 |
| 33 | 2.6% / 2.24 / 22 | 0.2% / 0.14 / 48 | 5.5% / 1.74 / 42 | 1.6% / 1.43 / 37 | 1.8% / 0.80 / 33 |
| 34 | 3.7% / 1.46 / 35 | 1.0% / 0.52 / 60 | 10.2% / 1.96 / 55 | 0.8% / 0.52 / 52 | 1.1% / 0.34 / 52 |
| 35 | 2.6% / 0.95 / 25 | -0.8% / -0.72 / 30 | 5.2% / 1.13 / 33 | 3.9% / 1.37 / 42 | 7.6% / 2.00 / 31 |
| 36 | 1.2% / 0.64 / 25 | 0.8% / 0.73 / 30 | 4.4% / 1.32 / 33 | 2.0% / 1.29 / 42 | 5.4% / 1.89 / 31 |
| 37 | 1.6% / 0.63 / 38 | 2.1% / 1.23 / 54 | 8.9% / 1.60 / 63 | 4.5% / 2.24 / 63 | 1.5% / 0.50 / 48 |
| 38 | 4.7% / 1.72 / 42 | 1.1% / 0.55 / 66 | 9.8% / 1.78 / 67 | 1.2% / 0.71 / 61 | 1.9% / 0.55 / 64 |
| 39 | 2.9% / 1.83 / 13 | 1.0% / 1.18 / 20 | 1.5% / 0.53 / 25 | 1.1% / 1.03 / 25 | 3.8% / 2.16 / 19 |
| 40 | 1.9% / 1.14 / 23 | 0.7% / 0.58 / 22 | 4.3% / 1.59 / 26 | -0.2% / -0.20 / 30 | 2.5% / 1.69 / 22 |
| 41 | 3.4% / 1.83 / 21 | -0.8% / -0.56 / 21 | 5.8% / 3.30 / 21 | 0.7% / 0.56 / 29 | -0.3% / -0.18 / 18 |
| 42 | 1.8% / 1.02 / 23 | 0.8% / 0.71 / 22 | 4.1% / 1.50 / 26 | -0.2% / -0.26 / 30 | 2.5% / 1.69 / 22 |
| 43 | 4.9% / 1.95 / 28 | -1.8% / -1.11 / 41 | 8.9% / 1.94 / 34 | 1.0% / 0.54 / 49 | 3.4% / 1.12 / 33 |
| 44 | -0.4% / -0.24 / 24 | 0.6% / 0.47 / 32 | 5.0% / 1.43 / 31 | 1.1% / 1.21 / 40 | 5.0% / 2.54 / 29 |
| 45 | 4.2% / 1.64 / 29 | 0.9% / 0.49 / 39 | 8.6% / 2.19 / 50 | -0.3% / -0.17 / 41 | 0.9% / 0.35 / 40 |
| 46 | 5.1% / 1.46 / 28 | 1.8% / 0.89 / 34 | 5.6% / 1.18 / 35 | 0.9% / 0.48 / 38 | 4.8% / 1.20 / 34 |
| 47 | 0.4% / 0.19 / 45 | 2.1% / 1.31 / 69 | 5.7% / 1.29 / 82 | 4.0% / 2.33 / 75 | 3.0% / 0.98 / 72 |
| 48 | 1.2% / 0.77 / 37 | 0.5% / 0.44 / 36 | 6.5% / 2.00 / 50 | 1.2% / 1.20 / 44 | 2.4% / 1.10 / 43 |
| 49 | 7.4% / 2.19 / 24 | 0.4% / 0.27 / 33 | 2.2% / 0.73 / 28 | 2.2% / 1.14 / 35 | 1.9% / 0.66 / 33 |
| 50 | 2.8% / 1.77 / 11 | 2.1% / 1.37 / 33 | 5.6% / 1.68 / 24 | 0.2% / 0.14 / 23 | 1.2% / 0.50 / 22 |
| 51 | 1.0% / 0.34 / 49 | 0.7% / 0.31 / 59 | 13.5% / 2.02 / 72 | 2.1% / 0.95 / 69 | 5.5% / 1.28 / 63 |
| 52 | 4.9% / 2.03 / 25 | -0.1% / -0.08 / 34 | 5.2% / 1.52 / 29 | 0.7% / 0.54 / 37 | 2.1% / 0.78 / 30 |
| 53 | 1.9% / 1.37 / 19 | 0.3% / 0.39 / 19 | 3.1% / 1.74 / 22 | 0.3% / 0.41 / 26 | 1.2% / 0.96 / 17 |
| 54 | 8.0% / 2.11 / 25 | -0.2% / -0.08 / 34 | 4.4% / 1.01 / 29 | 0.4% / 0.27 / 37 | 5.1% / 1.26 / 30 |
| 55 | 3.4% / 1.72 / 23 | 0.0% / 0.03 / 23 | 5.4% / 1.80 / 23 | 0.3% / 0.24 / 32 | 0.9% / 0.51 / 25 |
| 56 | 5.4% / 1.03 / 49 | 2.0% / 0.66 / 59 | 12.6% / 1.67 / 72 | 4.4% / 1.32 / 69 | 4.5% / 0.92 / 63 |
| 57 | 7.8% / 2.03 / 25 | -0.4% / -0.22 / 34 | 4.3% / 1.01 / 29 | 0.5% / 0.28 / 37 | 5.7% / 1.41 / 30 |
| 58 | 4.5% / 1.66 / 25 | -0.1% / -0.06 / 13 | 9.4% / 2.14 / 31 | -0.3% / -0.23 / 20 | 1.2% / 0.56 / 21 |
| 59 | 1.4% / 0.67 / 29 | -0.3% / -0.15 / 35 | 9.4% / 2.67 / 35 | 0.7% / 0.44 / 43 | 1.9% / 0.68 / 33 |
| 60 | 0.9% / 0.52 / 37 | 0.6% / 0.39 / 36 | 9.8% / 2.67 / 50 | 0.2% / 0.17 / 44 | 1.2% / 0.48 / 43 |
| 61 | 0.7% / 0.41 / 37 | 0.5% / 0.43 / 36 | 5.8% / 1.76 / 50 | 1.1% / 1.10 / 44 | 2.9% / 1.39 / 43 |
| 62 | 7.7% / 1.97 / 42 | 0.9% / 0.37 / 66 | 6.8% / 1.23 / 67 | 0.5% / 0.31 / 61 | 3.9% / 0.92 / 64 |
| 63 | 8.4% / 2.28 / 24 | -1.3% / -0.93 / 33 | 3.6% / 0.89 / 28 | 1.9% / 0.79 / 35 | 4.4% / 1.13 / 33 |
| 64 | 4.1% / 1.48 / 25 | -0.4% / -0.26 / 13 | 12.7% / 2.39 / 31 | 0.3% / 0.23 / 20 | 0.1% / 0.03 / 21 |
| 65 | 3.3% / 1.54 / 38 | 3.1% / 2.03 / 54 | 3.9% / 0.84 / 63 | 3.2% / 1.73 / 63 | 1.9% / 0.88 / 48 |
| 66 | 0.5% / 0.35 / 20 | 1.1% / 1.20 / 21 | 3.2% / 1.00 / 28 | 1.4% / 1.10 / 29 | 5.4% / 2.02 / 20 |
| 67 | 5.2% / 1.71 / 46 | -2.7% / -1.09 / 49 | 14.1% / 2.45 / 57 | 0.9% / 0.52 / 53 | -0.2% / -0.04 / 49 |
| 68 | 3.4% / 1.72 / 23 | 0.1% / 0.08 / 23 | 5.4% / 1.80 / 23 | 0.2% / 0.21 / 32 | 0.7% / 0.38 / 25 |
| 69 | 12.0% / 2.07 / 35 | 0.7% / 0.34 / 51 | 11.4% / 1.73 / 52 | -0.6% / -0.33 / 47 | -0.6% / -0.12 / 47 |
| 70 | 2.5% / 1.43 / 21 | -0.4% / -0.27 / 21 | 5.8% / 3.30 / 21 | 0.7% / 0.50 / 29 | -0.6% / -0.30 / 18 |
| 71 | 1.3% / 0.73 / 25 | 0.3% / 0.29 / 30 | 3.3% / 1.08 / 33 | 2.8% / 1.85 / 42 | 4.2% / 1.57 / 31 |
| 72 | 4.1% / 1.64 / 29 | 0.6% / 0.32 / 39 | 8.4% / 2.11 / 50 | -0.2% / -0.14 / 41 | 1.0% / 0.36 / 40 |
| 73 | 2.4% / 1.03 / 38 | 1.4% / 0.78 / 54 | 9.5% / 1.79 / 63 | 3.5% / 1.71 / 63 | 0.8% / 0.25 / 48 |
| 74 | 9.9% / 2.49 / 24 | -0.5% / -0.19 / 33 | 4.4% / 0.82 / 28 | 2.5% / 1.03 / 35 | 3.8% / 0.82 / 33 |
| 75 | 2.8% / 1.22 / 19 | 2.3% / 1.31 / 38 | 8.3% / 1.78 / 47 | 1.4% / 0.73 / 37 | 0.1% / 0.04 / 25 |
| 76 | 4.9% / 2.04 / 11 | 2.4% / 1.42 / 33 | -0.0% / 0.01 / 24 | -0.2% / -0.20 / 23 | 5.0% / 1.86 / 22 |
| 77 | 1.1% / 0.84 / 21 | -0.8% / -0.58 / 27 | 8.6% / 3.31 / 29 | 1.5% / 0.85 / 34 | 0.2% / 0.11 / 23 |
| 78 | 6.8% / 1.90 / 29 | -1.9% / -1.99 / 35 | 4.9% / 1.11 / 35 | 2.0% / 0.84 / 43 | 5.3% / 1.41 / 33 |
| 79 | 2.1% / 1.32 / 19 | 0.5% / 0.61 / 24 | 2.5% / 0.97 / 24 | 1.1% / 1.06 / 25 | 3.0% / 1.53 / 21 |
| 80 | 3.3% / 1.51 / 25 | 2.2% / 1.70 / 36 | 6.6% / 1.67 / 31 | 3.3% / 1.83 / 43 | -2.3% / -0.82 / 28 |
| 81 | 1.4% / 0.80 / 29 | 0.3% / 0.20 / 41 | 5.2% / 1.35 / 35 | 1.1% / 1.00 / 46 | 3.9% / 1.88 / 31 |
| 82 | 2.2% / 1.98 / 20 | -0.0% / -0.03 / 27 | 5.1% / 2.66 / 35 | 0.1% / 0.09 / 35 | 1.3% / 0.55 / 29 |
| 83 | 4.7% / 2.13 / 24 | 1.2% / 0.84 / 32 | 1.6% / 0.64 / 28 | 1.0% / 0.81 / 35 | 1.9% / 0.83 / 33 |
| 84 | 3.4% / 1.48 / 38 | 2.4% / 1.54 / 54 | 5.6% / 1.15 / 63 | 3.4% / 1.80 / 63 | 0.7% / 0.31 / 48 |
| 85 | 2.6% / 2.58 / 18 | -1.1% / -0.82 / 24 | 5.1% / 2.87 / 24 | 1.7% / 1.58 / 24 | 0.2% / 0.10 / 21 |
| 86 | 4.4% / 1.56 / 29 | -0.6% / -0.63 / 31 | 4.3% / 1.03 / 34 | 0.7% / 0.52 / 37 | 4.2% / 1.66 / 30 |
| 87 | 0.7% / 0.44 / 25 | -0.1% / -0.07 / 13 | 8.2% / 2.19 / 30 | 0.5% / 0.55 / 20 | 2.1% / 0.95 / 21 |
| 88 | 1.5% / 0.86 / 29 | 0.4% / 0.31 / 41 | 4.8% / 1.20 / 35 | 1.1% / 1.00 / 46 | 3.7% / 1.73 / 31 |
| 89 | 8.1% / 2.21 / 24 | -0.9% / -0.65 / 33 | 2.7% / 0.65 / 28 | 2.5% / 1.04 / 35 | 4.4% / 1.13 / 33 |
| 90 | 6.1% / 1.89 / 16 | 1.5% / 0.90 / 34 | 2.0% / 0.49 / 34 | 0.4% / 0.29 / 29 | 5.4% / 1.67 / 28 |
| 91 | 13.3% / 2.22 / 41 | -0.0% / -0.00 / 59 | 9.9% / 1.44 / 67 | -0.4% / -0.18 / 57 | 0.2% / 0.07 / 60 |
| 92 | 1.6% / 1.03 / 27 | -0.2% / -0.16 / 32 | 7.8% / 2.71 / 33 | 1.6% / 0.90 / 45 | 1.7% / 0.62 / 33 |
| 93 | 4.4% / 1.66 / 13 | -0.4% / -0.42 / 20 | -0.4% / -0.12 / 25 | 0.5% / 0.39 / 25 | 9.6% / 2.36 / 19 |
| 94 | 5.7% / 1.53 / 24 | -0.5% / -0.38 / 22 | 9.5% / 1.30 / 26 | 0.5% / 0.29 / 31 | 5.9% / 1.81 / 22 |
| 95 | -0.2% / -0.10 / 26 | -0.3% / -0.30 / 25 | 7.0% / 1.95 / 32 | 1.7% / 1.38 / 29 | 3.1% / 1.32 / 40 |
| 96 | 0.5% / 0.41 / 21 | -0.3% / -0.47 / 27 | 4.1% / 1.75 / 29 | 3.0% / 2.23 / 34 | 1.3% / 0.69 / 23 |
| 97 | 2.5% / 1.33 / 28 | -0.0% / -0.03 / 33 | 7.8% / 2.34 / 35 | 1.6% / 1.19 / 38 | 0.1% / 0.06 / 34 |
| 98 | 7.4% / 2.16 / 24 | 0.2% / 0.13 / 33 | 2.2% / 0.71 / 28 | 2.0% / 1.03 / 35 | 1.6% / 0.55 / 33 |
| 99 | 3.5% / 1.31 / 47 | 4.4% / 2.54 / 64 | 4.6% / 0.97 / 68 | 4.7% / 2.22 / 73 | -0.6% / -0.17 / 58 |
| 100 | 2.7% / 0.91 / 22 | -0.4% / -0.25 / 20 | 11.4% / 1.64 / 27 | 0.4% / 0.24 / 34 | 5.6% / 1.60 / 23 |
| 101 | 6.3% / 1.75 / 35 | 1.2% / 0.47 / 60 | 6.6% / 1.26 / 55 | 0.2% / 0.13 / 52 | 2.8% / 0.73 / 52 |
| 102 | 0.5% / 0.46 / 21 | -0.2% / -0.41 / 27 | 3.8% / 1.66 / 29 | 3.0% / 2.25 / 34 | 1.6% / 0.87 / 23 |
| 103 | 0.6% / 0.52 / 15 | 0.2% / 0.20 / 30 | 4.4% / 1.61 / 26 | 1.0% / 1.06 / 21 | 1.5% / 0.76 / 20 |
| 104 | 4.0% / 1.67 / 27 | -1.2% / -0.79 / 32 | 10.5% / 2.07 / 33 | 0.1% / 0.10 / 26 | 0.1% / 0.05 / 28 |
| 105 | 1.4% / 0.52 / 20 | 2.3% / 1.25 / 21 | 4.4% / 0.86 / 28 | 3.1% / 1.33 / 29 | 4.4% / 1.23 / 20 |
| 106 | 6.1% / 2.01 / 29 | -1.9% / -0.74 / 37 | 14.6% / 2.43 / 34 | 1.3% / 0.85 / 28 | -2.9% / -0.80 / 31 |
| 107 | 6.2% / 1.96 / 14 | 0.8% / 0.50 / 22 | 10.3% / 1.74 / 40 | 0.3% / 0.25 / 26 | -1.6% / -0.72 / 20 |
| 108 | 7.0% / 1.83 / 28 | -0.4% / -0.16 / 53 | 12.7% / 1.82 / 58 | -0.2% / -0.07 / 51 | 0.1% / 0.04 / 38 |
| 109 | 0.4% / 0.28 / 20 | 0.5% / 0.66 / 21 | 2.4% / 0.80 / 28 | 2.0% / 1.68 / 29 | 4.9% / 1.88 / 20 |
| 110 | 1.3% / 0.60 / 20 | 0.3% / 0.33 / 21 | 3.5% / 0.81 / 28 | 2.4% / 1.05 / 29 | 6.9% / 2.06 / 20 |
| 111 | 3.0% / 2.02 / 11 | 2.2% / 1.47 / 33 | 5.1% / 1.52 / 24 | -0.6% / -0.48 / 23 | 0.9% / 0.42 / 22 |
| 112 | 4.4% / 1.74 / 16 | 2.2% / 1.29 / 38 | 0.0% / 0.02 / 36 | -0.3% / -0.23 / 32 | 6.1% / 2.07 / 31 |
| 113 | -0.4% / -0.18 / 49 | 1.7% / 0.89 / 59 | 9.9% / 1.79 / 72 | 1.7% / 0.86 / 69 | 5.2% / 1.43 / 63 |
| 114 | 1.1% / 0.65 / 24 | 0.4% / 0.33 / 32 | 4.2% / 1.08 / 31 | 0.5% / 0.54 / 40 | 4.6% / 2.17 / 29 |
| 115 | 2.2% / 0.99 / 28 | 0.8% / 0.44 / 53 | 10.4% / 2.03 / 58 | 0.1% / 0.08 / 50 | 0.0% / 0.03 / 38 |
| 116 | 7.1% / 1.87 / 28 | -0.1% / -0.05 / 53 | 11.7% / 1.73 / 58 | 0.6% / 0.28 / 51 | -0.5% / -0.16 / 38 |
| 117 | -0.7% / -0.40 / 20 | -0.1% / -0.08 / 19 | 7.2% / 2.33 / 27 | 0.7% / 0.49 / 33 | 2.7% / 1.41 / 23 |
| 118 | 3.6% / 1.32 / 15 | 1.9% / 0.99 / 22 | 5.4% / 1.33 / 30 | 0.3% / 0.30 / 19 | 1.5% / 0.56 / 28 |
| 119 | 0.2% / 0.10 / 24 | 0.5% / 0.38 / 32 | 4.6% / 1.19 / 31 | 0.6% / 0.59 / 40 | 4.3% / 2.03 / 29 |
| 120 | 5.6% / 1.89 / 29 | -0.3% / -0.30 / 35 | 0.9% / 0.31 / 35 | 1.3% / 0.76 / 43 | 3.8% / 1.46 / 33 |
| 121 | 3.6% / 2.32 / 17 | -0.2% / -0.19 / 20 | 5.1% / 1.70 / 20 | 0.4% / 0.37 / 24 | 1.3% / 0.47 / 21 |
| 122 | 4.0% / 1.89 / 13 | 0.2% / 0.18 / 20 | -0.7% / -0.29 / 25 | 0.4% / 0.35 / 25 | 5.8% / 2.47 / 19 |
| 123 | 3.6% / 1.29 / 13 | -0.1% / -0.10 / 20 | -0.4% / -0.10 / 25 | 1.0% / 0.69 / 25 | 9.4% / 2.30 / 19 |
| 124 | 5.1% / 1.88 / 35 | 0.9% / 0.54 / 51 | 11.3% / 2.21 / 52 | -0.2% / -0.15 / 47 | -1.8% / -0.55 / 47 |
| 125 | 2.5% / 1.40 / 21 | 0.2% / 0.12 / 29 | 9.0% / 2.47 / 44 | -0.9% / -0.60 / 34 | 0.2% / 0.09 / 26 |
| 126 | 0.9% / 0.79 / 12 | 2.4% / 1.80 / 25 | 7.7% / 2.24 / 27 | -0.9% / -0.76 / 25 | 0.2% / 0.11 / 17 |
| 127 | 8.7% / 2.15 / 35 | 0.6% / 0.31 / 51 | 9.2% / 1.59 / 52 | -0.1% / -0.05 / 47 | -1.2% / -0.31 / 47 |
| 128 | 4.4% / 1.61 / 46 | -0.8% / -0.40 / 49 | 8.5% / 1.70 / 57 | 0.6% / 0.36 / 53 | 1.5% / 0.56 / 49 |
| 129 | 0.9% / 0.43 / 24 | -0.9% / -0.96 / 32 | 11.0% / 2.06 / 31 | -0.4% / -0.36 / 40 | 3.9% / 1.57 / 29 |
| 130 | 4.0% / 1.89 / 13 | 0.4% / 0.38 / 20 | -0.7% / -0.29 / 25 | 0.2% / 0.19 / 25 | 5.8% / 2.47 / 19 |
| 131 | 8.0% / 2.31 / 23 | 1.4% / 0.53 / 48 | 0.7% / 0.17 / 42 | 1.8% / 0.77 / 37 | 6.2% / 1.46 / 33 |
| 132 | 3.0% / 1.19 / 45 | 0.2% / 0.13 / 72 | 13.3% / 2.17 / 78 | 5.2% / 1.90 / 76 | -3.2% / -0.94 / 60 |
| 133 | 2.1% / 1.06 / 19 | 3.0% / 2.01 / 38 | 6.4% / 1.48 / 47 | 1.1% / 0.61 / 37 | -1.2% / -0.59 / 25 |
| 134 | 7.6% / 1.75 / 38 | -0.1% / -0.02 / 68 | 4.8% / 0.89 / 67 | 3.8% / 1.32 / 63 | 2.3% / 0.51 / 60 |
| 135 | 4.7% / 1.37 / 44 | -0.5% / -0.26 / 45 | 14.3% / 1.88 / 60 | -0.0% / -0.01 / 50 | 3.3% / 0.87 / 51 |
| 136 | 6.2% / 2.13 / 17 | 1.3% / 0.55 / 42 | 6.8% / 1.35 / 34 | -0.5% / -0.28 / 32 | 3.4% / 0.93 / 24 |
| 137 | 0.3% / 0.12 / 43 | -0.3% / -0.16 / 45 | 9.7% / 1.71 / 59 | 1.4% / 0.97 / 49 | 5.3% / 1.75 / 51 |
| 138 | 3.6% / 1.32 / 15 | 1.5% / 0.78 / 22 | 5.1% / 1.26 / 30 | 0.4% / 0.40 / 19 | 1.6% / 0.58 / 28 |
| 139 | 0.2% / 0.13 / 25 | -0.7% / -0.68 / 38 | 5.8% / 2.51 / 35 | 1.8% / 1.63 / 44 | 2.0% / 0.92 / 32 |
| 140 | 6.7% / 1.78 / 25 | -0.4% / -0.15 / 48 | 8.1% / 1.28 / 47 | 0.7% / 0.32 / 46 | 2.5% / 0.73 / 31 |
| 141 | 4.6% / 1.61 / 39 | 0.2% / 0.11 / 55 | 7.9% / 1.46 / 52 | -0.1% / -0.03 / 47 | 1.6% / 0.57 / 42 |
| 142 | 4.6% / 1.80 / 25 | -0.3% / -0.19 / 13 | 6.9% / 1.72 / 31 | -0.0% / -0.01 / 20 | 0.9% / 0.42 / 21 |
| 143 | 4.5% / 1.84 / 27 | -1.3% / -0.98 / 36 | 6.6% / 1.47 / 32 | 0.1% / 0.09 / 44 | 3.4% / 1.18 / 29 |
| 144 | 4.9% / 1.54 / 25 | 0.6% / 0.26 / 50 | 6.4% / 1.23 / 49 | 1.2% / 0.54 / 45 | 4.0% / 1.02 / 34 |
| 145 | 5.2% / 1.92 / 35 | 0.9% / 0.53 / 51 | 11.1% / 2.16 / 52 | 0.0% / 0.03 / 47 | -1.6% / -0.48 / 47 |
| 146 | 3.0% / 1.49 / 25 | -1.9% / -0.84 / 50 | 13.5% / 2.89 / 49 | -0.1% / -0.06 / 45 | 2.6% / 0.84 / 34 |
| 147 | 7.8% / 1.53 / 23 | 0.8% / 0.41 / 26 | 10.2% / 1.97 / 34 | 0.2% / 0.21 / 27 | -1.7% / -0.59 / 33 |
| 148 | 2.5% / 1.38 / 21 | -0.0% / -0.01 / 29 | 8.7% / 2.37 / 44 | -0.8% / -0.53 / 34 | 0.2% / 0.09 / 26 |
| 149 | 6.5% / 1.88 / 47 | 2.6% / 1.26 / 64 | 3.9% / 0.62 / 68 | 3.8% / 1.52 / 73 | 2.9% / 0.81 / 58 |
| 150 | 0.6% / 0.29 / 36 | 1.6% / 1.07 / 55 | 5.7% / 1.28 / 57 | 5.0% / 2.65 / 59 | 0.7% / 0.30 / 43 |
| 151 | 1.1% / 0.92 / 16 | 3.0% / 2.01 / 33 | 8.7% / 2.28 / 37 | -0.2% / -0.15 / 32 | -1.8% / -0.77 / 25 |
| 152 | 4.3% / 1.67 / 39 | -0.3% / -0.15 / 55 | 8.8% / 1.66 / 52 | -0.3% / -0.22 / 47 | 2.4% / 0.98 / 42 |
| 153 | 1.2% / 0.93 / 21 | -0.3% / -0.23 / 29 | 5.3% / 2.36 / 24 | -1.3% / -0.91 / 35 | 2.5% / 1.40 / 22 |
| 154 | 0.5% / 0.35 / 17 | 0.4% / 0.30 / 12 | 10.1% / 2.59 / 29 | 1.1% / 0.62 / 25 | -0.2% / -0.05 / 24 |
| 155 | 1.8% / 0.76 / 25 | 0.6% / 0.45 / 38 | 9.6% / 3.00 / 35 | 0.9% / 0.55 / 44 | -1.2% / -0.36 / 32 |
| 156 | 3.9% / 2.16 / 16 | -1.6% / -1.39 / 22 | 6.2% / 2.55 / 18 | -1.5% / -1.10 / 30 | 1.5% / 0.79 / 18 |
| 157 | 8.2% / 2.01 / 24 | -2.8% / -1.20 / 39 | 7.8% / 1.30 / 30 | 4.4% / 1.50 / 43 | 1.4% / 0.34 / 31 |
| 158 | 6.2% / 1.73 / 17 | 0.4% / 0.22 / 23 | 5.9% / 1.70 / 18 | -0.1% / -0.07 / 22 | -0.5% / -0.18 / 21 |
| 159 | 7.8% / 1.53 / 23 | 0.5% / 0.26 / 26 | 9.8% / 1.88 / 34 | 0.1% / 0.12 / 27 | -1.6% / -0.52 / 33 |
| 160 | 5.9% / 1.64 / 17 | 0.2% / 0.11 / 23 | 5.7% / 1.63 / 18 | -0.2% / -0.12 / 22 | 0.2% / 0.11 / 21 |
| 161 | 6.3% / 1.71 / 28 | 0.6% / 0.28 / 34 | 6.2% / 1.13 / 35 | 3.2% / 1.30 / 38 | 3.5% / 0.81 / 34 |
| 162 | 2.4% / 1.34 / 23 | 2.8% / 1.47 / 46 | 4.5% / 1.08 / 52 | 1.1% / 0.53 / 49 | 1.7% / 0.60 / 35 |
| 163 | 2.8% / 1.17 / 28 | -1.5% / -1.53 / 41 | 3.7% / 0.99 / 34 | 1.5% / 0.95 / 49 | 4.7% / 1.93 / 33 |
| 164 | 6.7% / 1.93 / 17 | -1.9% / -1.23 / 27 | 9.4% / 1.60 / 24 | -0.2% / -0.12 / 31 | 1.1% / 0.58 / 18 |
| 165 | 3.6% / 1.39 / 20 | 1.1% / 0.77 / 31 | 2.7% / 0.76 / 25 | 1.1% / 0.96 / 28 | 1.1% / 0.46 / 24 |
| 166 | 3.8% / 1.50 / 20 | 2.6% / 1.38 / 43 | 6.4% / 1.21 / 49 | 0.6% / 0.31 / 44 | -0.1% / -0.03 / 29 |
| 167 | 3.0% / 1.24 / 16 | 2.4% / 1.21 / 33 | 3.7% / 1.04 / 37 | 0.4% / 0.22 / 32 | 2.8% / 0.83 / 25 |
| 168 | 3.0% / 1.10 / 47 | 3.0% / 1.50 / 64 | 6.0% / 1.14 / 68 | 6.0% / 2.54 / 73 | -1.3% / -0.34 / 58 |
| 169 | 2.9% / 2.24 / 16 | -0.4% / -0.35 / 15 | 6.9% / 2.32 / 27 | -1.6% / -1.22 / 22 | 1.9% / 0.70 / 21 |
| 170 | 0.7% / 0.32 / 24 | -1.4% / -1.36 / 32 | 10.4% / 1.91 / 31 | -0.0% / -0.03 / 40 | 4.3% / 1.73 / 29 |
| 171 | 0.6% / 0.52 / 20 | -0.3% / -0.27 / 21 | 5.1% / 2.02 / 37 | 0.3% / 0.30 / 26 | 2.4% / 1.27 / 22 |
| 172 | 1.5% / 0.90 / 23 | -0.2% / -0.12 / 30 | 6.9% / 2.13 / 31 | 1.6% / 1.29 / 29 | 0.6% / 0.22 / 26 |
| 173 | 3.0% / 1.24 / 16 | 2.3% / 1.14 / 33 | 3.7% / 1.04 / 37 | 0.5% / 0.31 / 32 | 3.0% / 0.89 / 25 |
| 174 | 4.5% / 1.67 / 46 | 0.0% / 0.02 / 49 | 5.6% / 1.10 / 57 | 0.7% / 0.45 / 53 | 2.1% / 0.86 / 49 |
| 175 | 8.3% / 1.58 / 27 | 1.0% / 0.46 / 36 | 14.0% / 2.38 / 35 | -0.7% / -0.51 / 32 | -4.1% / -1.32 / 38 |
| 176 | 2.8% / 1.40 / 25 | 0.2% / 0.17 / 29 | 1.8% / 0.46 / 30 | 4.1% / 2.30 / 40 | 1.8% / 0.98 / 29 |
| 177 | 3.0% / 1.28 / 35 | -1.1% / -0.62 / 40 | 8.1% / 1.76 / 44 | -0.2% / -0.11 / 39 | 1.6% / 0.61 / 32 |
| 178 | 0.1% / 0.07 / 45 | 1.5% / 1.23 / 69 | 3.3% / 0.95 / 82 | 2.7% / 1.78 / 75 | 2.2% / 1.01 / 72 |
| 179 | 4.8% / 1.62 / 21 | 1.4% / 0.59 / 44 | 3.8% / 0.80 / 37 | 1.6% / 0.74 / 35 | 4.0% / 1.11 / 31 |
| 180 | 6.7% / 1.77 / 20 | 2.6% / 1.12 / 43 | 3.7% / 0.68 / 49 | -0.2% / -0.06 / 44 | 3.5% / 0.91 / 29 |
| 181 | 1.6% / 1.18 / 15 | 3.0% / 1.72 / 33 | 3.9% / 1.03 / 36 | 0.5% / 0.40 / 28 | 0.7% / 0.38 / 20 |
| 182 | 3.6% / 1.53 / 28 | 0.8% / 0.74 / 34 | 3.0% / 0.89 / 35 | 1.4% / 0.80 / 38 | 2.5% / 0.85 / 34 |
| 183 | 6.7% / 1.95 / 17 | -2.1% / -1.32 / 27 | 9.3% / 1.57 / 24 | -0.2% / -0.12 / 31 | 1.1% / 0.58 / 18 |
| 184 | 0.1% / 0.09 / 16 | 0.4% / 0.38 / 21 | 4.4% / 2.50 / 22 | -0.1% / -0.09 / 25 | 1.4% / 0.78 / 21 |
| 185 | 6.3% / 1.66 / 25 | -0.5% / -0.18 / 48 | 8.4% / 1.32 / 47 | 0.4% / 0.21 / 46 | 2.5% / 0.72 / 31 |
| 186 | 11.5% / 1.99 / 36 | 1.9% / 0.78 / 49 | 4.5% / 0.81 / 57 | -1.4% / -0.98 / 50 | 2.7% / 0.68 / 53 |
| 187 | 4.4% / 1.90 / 28 | 0.8% / 0.73 / 34 | 2.6% / 0.75 / 35 | 1.9% / 1.10 / 38 | 2.0% / 0.65 / 34 |
| 188 | 0.1% / 0.11 / 24 | 0.9% / 0.82 / 31 | 5.6% / 1.76 / 31 | 0.9% / 0.82 / 40 | 1.9% / 0.86 / 29 |
| 189 | 3.8% / 1.86 / 16 | 1.1% / 0.76 / 28 | 6.8% / 1.53 / 40 | 2.0% / 1.30 / 29 | -1.0% / -0.49 / 23 |
| 190 | 0.5% / 0.87 / 14 | 0.3% / 0.32 / 28 | 3.9% / 1.61 / 26 | 0.6% / 0.64 / 28 | 1.8% / 0.98 / 25 |
| 191 | 2.4% / 1.37 / 23 | 3.5% / 2.15 / 46 | 2.0% / 0.51 / 52 | 1.0% / 0.59 / 49 | 1.8% / 0.76 / 35 |
| 192 | 1.5% / 0.83 / 17 | 0.9% / 0.57 / 31 | 4.3% / 1.50 / 31 | 0.7% / 0.58 / 31 | 1.9% / 0.80 / 26 |
| 193 | 1.8% / 0.57 / 35 | -1.1% / -0.48 / 60 | 16.7% / 2.62 / 55 | 1.1% / 0.65 / 52 | -0.6% / -0.14 / 52 |
| 194 | 0.3% / 0.20 / 37 | -1.5% / -0.91 / 46 | 8.2% / 2.88 / 55 | -0.6% / -0.31 / 60 | 3.8% / 1.35 / 49 |
| 195 | 4.0% / 1.37 / 28 | 1.7% / 1.15 / 34 | 3.2% / 0.90 / 35 | 0.9% / 0.52 / 38 | 2.8% / 0.88 / 34 |
| 196 | 1.3% / 0.74 / 28 | -0.9% / -1.05 / 41 | 1.2% / 0.52 / 34 | 1.8% / 1.33 / 49 | 5.1% / 2.09 / 33 |
| 197 | 0.6% / 0.40 / 30 | -0.4% / -0.27 / 34 | 6.0% / 1.61 / 46 | 0.2% / 0.18 / 34 | 3.1% / 1.40 / 36 |
| 198 | 2.5% / 0.99 / 40 | 2.5% / 1.33 / 50 | 3.8% / 0.81 / 51 | 4.9% / 2.19 / 61 | 1.5% / 0.53 / 41 |
| 199 | 6.9% / 2.10 / 18 | -0.9% / -0.55 / 26 | 6.8% / 1.24 / 34 | -0.0% / -0.01 / 30 | 1.8% / 0.68 / 20 |
| 200 | -0.3% / -0.16 / 22 | -0.3% / -0.24 / 23 | 4.7% / 1.60 / 30 | 1.3% / 1.17 / 26 | 3.2% / 1.72 / 37 |
| 201 | 2.8% / 1.84 / 14 | 1.1% / 0.93 / 24 | 5.0% / 1.91 / 21 | 0.0% / 0.04 / 30 | 0.0% / 0.02 / 16 |
| 202 | 7.9% / 1.82 / 41 | -1.4% / -0.50 / 74 | 3.3% / 0.63 / 69 | 3.2% / 1.12 / 69 | 5.0% / 0.93 / 65 |
| 203 | 3.1% / 0.98 / 29 | 0.2% / 0.19 / 31 | 6.4% / 1.15 / 34 | 1.7% / 1.04 / 37 | 5.0% / 1.58 / 30 |
| 204 | 2.1% / 0.95 / 19 | 2.0% / 1.33 / 24 | 3.6% / 1.00 / 34 | 2.9% / 2.08 / 25 | 0.7% / 0.31 / 27 |
| 205 | 7.9% / 1.95 / 22 | -2.8% / -1.55 / 36 | 8.3% / 1.28 / 29 | 4.6% / 1.68 / 39 | 0.0% / 0.03 / 31 |
| 206 | 0.3% / 0.45 / 9 | 1.2% / 1.22 / 22 | 1.2% / 0.53 / 31 | 1.6% / 1.45 / 19 | 1.8% / 1.14 / 19 |
| 207 | 14.8% / 2.28 / 41 | -0.8% / -0.21 / 65 | 7.8% / 1.04 / 55 | -0.8% / -0.34 / 53 | 1.0% / 0.20 / 48 |
| 208 | 3.7% / 1.42 / 16 | 2.4% / 1.09 / 33 | 6.9% / 1.52 / 37 | 0.5% / 0.24 / 32 | 1.0% / 0.28 / 25 |
| 209 | 1.8% / 0.53 / 42 | -1.3% / -0.54 / 66 | 15.7% / 2.39 / 67 | 1.6% / 0.87 / 61 | -0.6% / -0.13 / 64 |
| 210 | 0.1% / 0.10 / 17 | 1.8% / 1.35 / 29 | 5.1% / 1.79 / 29 | 0.5% / 0.38 / 28 | 1.0% / 0.46 / 25 |
| 211 | 4.7% / 2.09 / 24 | -0.0% / -0.01 / 31 | 3.4% / 1.03 / 27 | 0.4% / 0.36 / 33 | 0.8% / 0.37 / 33 |
| 212 | 3.8% / 1.34 / 24 | 1.2% / 0.82 / 32 | 3.2% / 0.87 / 28 | 1.5% / 1.10 / 35 | 0.8% / 0.32 / 33 |
| 213 | 0.9% / 0.47 / 43 | 0.2% / 0.16 / 45 | 4.4% / 1.12 / 59 | 0.8% / 0.62 / 49 | 4.3% / 1.82 / 51 |
| 214 | 1.7% / 0.80 / 25 | 0.1% / 0.12 / 29 | 3.0% / 0.71 / 30 | 3.8% / 1.97 / 40 | 2.9% / 1.17 / 29 |
| 215 | 3.4% / 1.28 / 47 | 4.5% / 2.61 / 64 | 3.8% / 0.81 / 68 | 4.9% / 2.32 / 73 | -1.3% / -0.46 / 58 |
| 216 | 3.0% / 1.40 / 25 | -1.4% / -0.91 / 24 | 7.5% / 1.75 / 30 | 0.7% / 0.60 / 22 | 0.3% / 0.16 / 21 |
| 217 | 2.0% / 0.59 / 42 | -0.8% / -0.29 / 41 | 16.0% / 1.82 / 61 | 0.0% / 0.01 / 57 | 4.4% / 0.97 / 51 |
| 218 | 1.9% / 1.19 / 15 | 3.2% / 1.77 / 33 | 3.3% / 0.87 / 36 | 1.1% / 0.83 / 28 | 0.4% / 0.21 / 20 |
| 219 | 0.3% / 0.14 / 49 | 0.7% / 0.36 / 59 | 11.7% / 2.15 / 72 | 2.3% / 1.13 / 69 | 1.8% / 0.48 / 63 |
| 220 | -0.7% / -0.32 / 49 | 1.0% / 0.55 / 59 | 9.9% / 1.90 / 72 | 2.5% / 1.32 / 69 | 2.8% / 0.84 / 63 |
| 221 | 1.7% / 0.78 / 22 | 2.9% / 1.72 / 28 | 3.3% / 0.90 / 37 | 3.2% / 1.92 / 30 | 2.0% / 0.77 / 30 |
| 222 | 0.5% / 0.26 / 24 | -0.1% / -0.07 / 32 | 8.7% / 2.48 / 32 | 0.3% / 0.17 / 35 | 1.5% / 0.59 / 23 |
| 223 | 0.9% / 0.44 / 22 | 0.1% / 0.08 / 20 | 5.8% / 1.33 / 27 | 0.6% / 0.40 / 34 | 4.0% / 1.48 / 23 |
| 224 | 0.5% / 0.27 / 30 | 0.0% / 0.03 / 30 | 10.2% / 1.72 / 49 | -0.3% / -0.12 / 38 | 4.0% / 1.10 / 38 |
| 225 | 1.2% / 1.00 / 20 | -0.1% / -0.05 / 19 | 6.5% / 2.78 / 27 | 0.4% / 0.24 / 33 | 1.7% / 0.75 / 23 |
| 226 | 4.1% / 2.00 / 20 | 0.1% / 0.10 / 28 | 2.7% / 0.83 / 25 | 0.0% / 0.03 / 27 | 0.8% / 0.41 / 24 |
| 227 | 0.7% / 0.74 / 14 | -0.0% / -0.01 / 24 | 5.2% / 1.51 / 38 | 3.2% / 1.98 / 25 | 0.6% / 0.26 / 28 |
| 228 | 3.1% / 1.25 / 45 | 0.5% / 0.28 / 72 | 13.3% / 2.25 / 78 | 5.4% / 1.94 / 76 | -3.8% / -1.09 / 60 |
| 229 | 13.2% / 2.33 / 38 | 0.3% / 0.16 / 54 | 5.1% / 0.76 / 63 | 1.0% / 0.48 / 63 | 0.3% / 0.11 / 48 |
| 230 | 0.9% / 0.33 / 42 | -0.3% / -0.14 / 41 | 11.7% / 1.79 / 61 | 0.7% / 0.32 / 57 | 4.0% / 1.04 / 51 |
| 231 | 15.4% / 2.29 / 49 | -1.1% / -0.29 / 71 | 10.4% / 1.26 / 71 | 0.9% / 0.30 / 64 | 0.3% / 0.08 / 65 |
| 232 | 4.3% / 1.47 / 30 | -1.7% / -1.63 / 36 | 4.3% / 0.80 / 37 | 4.1% / 1.43 / 48 | 4.7% / 1.42 / 36 |
| 233 | 0.7% / 0.43 / 30 | 0.2% / 0.24 / 36 | 3.7% / 0.88 / 37 | 1.8% / 1.25 / 48 | 4.5% / 1.78 / 36 |
| 234 | 13.0% / 2.33 / 38 | 0.9% / 0.46 / 54 | 3.4% / 0.53 / 63 | 0.8% / 0.36 / 63 | 1.3% / 0.42 / 48 |
| 235 | 3.8% / 1.44 / 16 | 2.5% / 1.12 / 33 | 5.4% / 1.18 / 37 | -0.1% / -0.06 / 32 | 2.2% / 0.60 / 25 |
| 236 | 2.6% / 0.83 / 41 | 0.3% / 0.12 / 65 | 9.9% / 1.74 / 55 | 1.0% / 0.64 / 53 | 1.6% / 0.50 / 48 |
| 237 | 2.7% / 1.36 / 25 | 1.7% / 1.54 / 36 | 3.4% / 0.95 / 31 | 2.1% / 1.36 / 43 | -0.5% / -0.24 / 28 |
| 238 | 7.8% / 1.49 / 27 | 0.4% / 0.20 / 36 | 12.7% / 2.13 / 35 | -0.0% / -0.03 / 32 | -3.3% / -0.99 / 38 |
| 239 | 1.3% / 1.07 / 23 | 0.6% / 0.82 / 30 | 2.8% / 1.05 / 31 | 1.8% / 1.59 / 29 | 1.0% / 0.42 / 26 |
| 240 | 8.5% / 2.11 / 35 | 0.7% / 0.33 / 51 | 7.9% / 1.34 / 52 | -0.1% / -0.07 / 47 | -0.5% / -0.10 / 47 |
| 241 | 1.0% / 0.69 / 34 | -0.2% / -0.19 / 50 | 8.3% / 1.61 / 57 | 3.0% / 1.62 / 58 | -0.1% / -0.04 / 44 |
| 242 | 2.2% / 1.32 / 16 | 3.5% / 1.65 / 33 | 5.7% / 1.35 / 37 | 1.2% / 0.70 / 32 | -1.4% / -0.49 / 25 |
| 243 | 3.9% / 1.60 / 19 | -0.4% / -0.39 / 19 | 6.5% / 1.47 / 22 | -0.3% / -0.21 / 27 | 1.1% / 0.57 / 17 |
| 244 | 9.8% / 1.77 / 29 | 2.0% / 0.85 / 39 | 5.0% / 0.94 / 50 | -1.5% / -1.10 / 41 | 1.6% / 0.45 / 40 |
| 245 | 4.2% / 1.59 / 24 | 0.2% / 0.22 / 22 | 3.0% / 0.70 / 26 | -0.3% / -0.20 / 31 | 3.8% / 1.79 / 22 |
| 246 | 1.4% / 0.89 / 19 | 2.1% / 1.97 / 24 | -0.2% / -0.06 / 34 | 2.5% / 1.76 / 25 | 2.3% / 1.31 / 27 |
| 247 | 0.7% / 0.36 / 18 | 0.9% / 0.50 / 39 | 1.9% / 0.53 / 27 | 1.1% / 0.83 / 24 | 7.8% / 2.03 / 22 |
| 248 | 0.2% / 0.17 / 20 | -0.3% / -0.28 / 21 | 4.9% / 1.88 / 37 | 0.2% / 0.20 / 26 | 2.6% / 1.40 / 22 |
| 249 | 3.7% / 2.02 / 17 | 0.4% / 0.23 / 42 | 5.0% / 1.28 / 34 | -0.9% / -0.76 / 32 | 1.4% / 0.60 / 24 |
| 250 | 1.6% / 0.93 / 12 | 1.0% / 0.63 / 28 | 4.0% / 1.57 / 21 | 0.3% / 0.28 / 25 | 1.3% / 0.64 / 17 |
| 251 | 2.7% / 1.22 / 20 | 2.1% / 1.35 / 43 | 5.1% / 1.14 / 49 | 0.6% / 0.33 / 44 | 0.2% / 0.13 / 29 |
| 252 | 3.7% / 1.34 / 14 | 0.9% / 0.51 / 23 | 9.6% / 2.01 / 25 | -0.7% / -0.64 / 17 | 0.1% / 0.07 / 26 |
| 253 | 1.9% / 1.05 / 27 | -1.0% / -1.25 / 36 | 2.2% / 0.65 / 32 | 0.4% / 0.38 / 44 | 5.0% / 2.16 / 29 |
| 254 | 6.6% / 1.48 / 51 | 1.6% / 0.55 / 69 | 4.3% / 0.67 / 75 | -0.0% / 0.01 / 67 | 6.6% / 1.20 / 71 |
| 255 | 2.6% / 1.37 / 15 | 1.5% / 1.02 / 28 | 4.3% / 1.37 / 29 | 1.5% / 0.85 / 26 | 0.6% / 0.34 / 13 |
| 256 | 5.8% / 1.76 / 32 | -2.0% / -0.74 / 39 | 14.8% / 2.28 / 40 | 1.9% / 1.13 / 33 | -3.5% / -0.92 / 39 |
| 257 | -0.3% / -0.45 / 12 | 0.4% / 0.56 / 23 | 2.6% / 1.47 / 20 | 0.9% / 1.50 / 24 | 0.6% / 0.58 / 22 |
| 258 | -0.1% / -0.06 / 16 | 0.8% / 0.76 / 21 | 4.3% / 2.40 / 22 | -0.4% / -0.31 / 25 | 1.2% / 0.62 / 21 |
| 259 | 2.0% / 1.34 / 28 | 0.8% / 1.01 / 33 | 3.9% / 1.39 / 35 | 1.5% / 1.26 / 38 | 0.5% / 0.20 / 34 |
| 260 | 3.6% / 1.59 / 12 | 1.0% / 0.49 / 20 | 8.8% / 2.08 / 29 | 0.1% / 0.07 / 19 | -1.2% / -0.38 / 25 |
| 261 | 4.4% / 2.37 / 23 | 0.7% / 0.34 / 48 | 1.4% / 0.37 / 42 | 0.8% / 0.56 / 37 | 4.4% / 1.49 / 33 |
| 262 | 6.8% / 1.40 / 49 | -0.2% / -0.06 / 71 | 7.2% / 1.05 / 71 | 2.3% / 0.86 / 64 | 5.5% / 1.03 / 65 |
| 263 | 3.3% / 1.85 / 14 | 0.5% / 0.43 / 22 | 8.5% / 1.71 / 40 | 0.9% / 0.75 / 26 | -2.0% / -1.12 / 20 |
| 264 | -0.3% / -0.09 / 29 | -0.1% / -0.07 / 41 | 5.5% / 1.34 / 35 | 0.4% / 0.28 / 46 | 5.0% / 2.10 / 31 |
| 265 | -2.3% / -0.93 / 47 | -0.2% / -0.07 / 58 | 9.0% / 1.68 / 72 | 3.1% / 1.64 / 69 | 5.1% / 1.60 / 63 |
| 266 | 4.1% / 0.88 / 55 | 1.2% / 0.37 / 64 | 10.4% / 1.33 / 78 | 3.0% / 0.89 / 75 | 7.4% / 1.26 / 68 |
| 267 | 5.4% / 1.93 / 19 | -0.9% / -0.89 / 24 | 1.2% / 0.33 / 24 | 2.4% / 1.16 / 25 | 3.6% / 1.33 / 21 |
| 268 | 7.4% / 1.87 / 22 | -2.1% / -1.35 / 36 | 0.1% / 0.04 / 29 | 2.7% / 1.05 / 39 | 4.4% / 1.17 / 31 |
| 269 | 1.2% / 0.45 / 45 | 3.1% / 1.36 / 69 | 9.9% / 1.74 / 82 | 2.5% / 1.00 / 75 | -1.7% / -0.38 / 72 |
| 270 | 3.1% / 1.10 / 45 | -1.4% / -0.61 / 72 | 14.3% / 2.22 / 78 | 6.7% / 2.25 / 76 | -1.9% / -0.38 / 60 |
| 271 | 0.6% / 0.67 / 14 | -0.3% / -0.24 / 24 | 5.2% / 1.54 / 38 | 3.2% / 2.04 / 25 | 0.3% / 0.13 / 28 |
| 272 | -0.0% / -0.02 / 20 | -0.1% / -0.07 / 30 | 5.5% / 2.09 / 28 | 2.6% / 1.95 / 34 | 0.0% / 0.01 / 20 |
| 273 | 2.9% / 1.45 / 28 | 0.4% / 0.49 / 32 | 3.4% / 0.99 / 33 | 3.2% / 1.83 / 45 | 0.8% / 0.35 / 33 |
| 274 | 4.4% / 1.57 / 16 | 2.0% / 0.94 / 30 | 2.9% / 0.64 / 26 | -0.2% / -0.12 / 21 | 2.8% / 0.85 / 20 |
| 275 | 0.8% / 0.70 / 15 | 2.2% / 1.59 / 33 | 6.1% / 1.76 / 36 | 0.5% / 0.43 / 28 | -1.6% / -0.85 / 20 |
| 276 | 1.9% / 0.92 / 29 | -0.3% / -0.18 / 37 | 7.0% / 1.69 / 34 | 0.9% / 0.70 / 28 | 0.3% / 0.13 / 31 |
| 277 | 0.4% / 0.33 / 17 | 1.8% / 1.40 / 29 | 4.2% / 1.47 / 29 | 0.4% / 0.32 / 28 | 0.9% / 0.44 / 25 |
| 278 | -1.3% / -0.59 / 40 | -0.3% / -0.15 / 40 | 9.5% / 1.91 / 59 | 1.5% / 0.81 / 56 | 4.3% / 1.45 / 51 |
| 279 | 3.8% / 1.39 / 14 | 0.6% / 0.39 / 23 | 9.6% / 2.03 / 25 | -0.7% / -0.66 / 17 | -1.2% / -0.50 / 26 |
| 280 | 2.7% / 1.39 / 25 | 1.7% / 1.49 / 36 | 3.1% / 0.83 / 31 | 2.1% / 1.40 / 43 | -0.7% / -0.31 / 28 |
| 281 | 0.6% / 0.30 / 45 | 2.5% / 1.76 / 72 | 3.8% / 0.95 / 78 | 5.4% / 2.85 / 76 | -2.4% / -1.00 / 60 |
| 282 | 4.3% / 2.39 / 18 | -0.1% / -0.07 / 39 | 2.4% / 0.67 / 27 | -0.1% / -0.09 / 24 | 3.6% / 1.38 / 22 |
| 283 | 4.5% / 1.13 / 41 | 1.6% / 0.56 / 61 | 5.7% / 0.92 / 59 | 0.2% / 0.13 / 55 | 5.9% / 1.11 / 59 |
| 284 | 0.6% / 0.27 / 23 | 1.1% / 0.56 / 48 | 0.7% / 0.20 / 42 | 2.1% / 1.06 / 37 | 8.0% / 1.98 / 33 |
| 285 | 1.3% / 0.46 / 30 | -0.4% / -0.19 / 30 | 14.5% / 1.75 / 49 | -1.1% / -0.60 / 38 | 3.3% / 0.80 / 38 |
| 286 | 1.7% / 1.05 / 22 | 1.1% / 0.73 / 33 | 5.6% / 1.34 / 43 | 4.3% / 2.26 / 32 | -2.6% / -1.05 / 33 |
| 287 | 0.9% / 0.75 / 15 | 2.5% / 2.02 / 33 | 3.9% / 1.23 / 36 | 0.7% / 0.71 / 28 | -0.5% / -0.36 / 20 |
| 288 | 2.0% / 1.33 / 28 | -2.1% / -1.27 / 30 | 12.8% / 2.89 / 43 | -1.7% / -0.83 / 39 | 1.6% / 0.49 / 38 |
| 289 | 2.6% / 1.41 / 15 | 0.4% / 0.25 / 28 | 4.4% / 1.33 / 29 | 2.0% / 1.17 / 26 | 1.0% / 0.51 / 13 |
| 290 | -0.2% / -0.11 / 18 | 0.5% / 0.35 / 39 | 2.2% / 0.74 / 27 | 0.5% / 0.60 / 24 | 5.1% / 2.28 / 22 |
| 291 | 6.5% / 1.35 / 15 | 1.4% / 0.72 / 22 | 4.6% / 1.15 / 30 | 0.2% / 0.23 / 19 | 0.6% / 0.21 / 28 |
| 292 | 10.5% / 2.36 / 48 | -0.7% / -0.36 / 64 | 4.4% / 0.76 / 67 | 0.1% / 0.07 / 59 | 1.6% / 0.51 / 60 |
| 293 | 3.8% / 1.23 / 23 | 0.7% / 0.44 / 26 | 7.2% / 1.69 / 34 | 0.2% / 0.15 / 27 | -0.7% / -0.21 / 33 |
| 294 | 0.6% / 0.85 / 11 | 1.2% / 1.09 / 26 | 1.6% / 0.59 / 32 | 2.2% / 1.50 / 20 | 0.9% / 0.55 / 23 |
| 295 | 0.8% / 0.40 / 45 | 2.5% / 1.78 / 72 | 3.7% / 0.97 / 78 | 5.5% / 2.88 / 76 | -2.7% / -1.13 / 60 |
| 296 | 6.8% / 2.08 / 38 | 1.1% / 0.56 / 54 | 4.7% / 0.74 / 63 | 3.3% / 1.46 / 63 | 1.1% / 0.37 / 48 |
| 297 | 3.9% / 2.13 / 17 | -1.4% / -0.62 / 42 | 14.3% / 3.29 / 34 | -1.3% / -0.86 / 32 | 0.3% / 0.13 / 24 |
| 298 | 3.6% / 1.40 / 47 | 3.5% / 2.09 / 64 | 1.7% / 0.36 / 68 | 4.6% / 2.18 / 73 | 1.6% / 0.62 / 58 |
| 299 | 0.7% / 0.79 / 15 | 2.5% / 2.10 / 33 | 4.4% / 1.44 / 36 | 0.3% / 0.37 / 28 | -0.2% / -0.16 / 20 |
| 300 | 1.8% / 0.45 / 49 | 0.4% / 0.20 / 59 | 7.5% / 1.19 / 72 | 3.0% / 1.02 / 69 | 5.8% / 1.34 / 63 |
| 301 | 2.4% / 1.10 / 23 | -2.2% / -1.45 / 39 | 11.7% / 2.71 / 35 | 2.7% / 1.36 / 44 | -1.4% / -0.45 / 27 |
| 302 | 1.6% / 0.81 / 14 | 3.8% / 1.44 / 29 | 12.7% / 2.24 / 28 | -0.8% / -0.55 / 21 | -1.9% / -0.52 / 30 |
| 303 | 1.7% / 1.06 / 21 | 0.5% / 0.25 / 44 | 3.8% / 0.99 / 37 | 0.6% / 0.46 / 35 | 4.2% / 1.45 / 31 |
| 304 | 0.3% / 0.21 / 19 | -0.7% / -0.71 / 28 | 3.5% / 1.70 / 28 | 1.6% / 1.50 / 30 | 2.0% / 1.14 / 23 |
| 305 | 1.4% / 0.89 / 19 | 1.7% / 1.58 / 24 | 0.9% / 0.35 / 34 | 2.4% / 1.74 / 25 | 1.2% / 0.65 / 27 |
| 306 | 0.8% / 0.71 / 19 | 0.1% / 0.06 / 21 | 6.4% / 2.12 / 28 | 1.2% / 0.84 / 29 | 1.0% / 0.42 / 20 |
| 307 | -1.0% / -0.57 / 29 | -0.8% / -0.51 / 30 | 6.8% / 1.52 / 47 | 1.0% / 0.56 / 38 | 4.3% / 1.51 / 38 |
| 308 | 4.5% / 1.53 / 46 | -1.1% / -0.50 / 49 | 10.9% / 1.44 / 57 | 0.9% / 0.48 / 53 | 0.7% / 0.23 / 49 |
| 309 | -0.1% / -0.04 / 25 | 0.5% / 0.38 / 50 | 6.4% / 1.82 / 49 | 0.5% / 0.37 / 45 | 3.1% / 1.43 / 34 |
| 310 | 2.9% / 1.31 / 12 | 1.3% / 0.77 / 20 | 4.5% / 1.11 / 29 | 0.8% / 0.87 / 19 | 1.2% / 0.45 / 25 |
| 311 | 1.9% / 1.01 / 21 | -1.4% / -1.21 / 29 | 5.2% / 1.53 / 24 | -1.0% / -0.80 / 35 | 3.7% / 1.86 / 22 |
| 312 | -1.8% / -1.12 / 43 | -1.7% / -1.18 / 54 | 9.0% / 2.44 / 59 | 4.0% / 2.21 / 59 | 0.4% / 0.16 / 54 |
| 313 | 6.5% / 1.36 / 15 | 1.7% / 0.93 / 22 | 5.0% / 1.25 / 30 | 0.1% / 0.13 / 19 | 0.5% / 0.17 / 28 |
| 314 | 0.0% / 0.01 / 19 | 1.1% / 0.91 / 27 | 3.1% / 1.23 / 27 | 0.8% / 0.94 / 30 | 1.4% / 0.77 / 26 |
| 315 | 3.9% / 2.37 / 23 | -1.5% / -0.82 / 35 | 7.9% / 2.25 / 38 | -0.1% / -0.05 / 31 | 0.1% / 0.04 / 29 |
| 316 | 5.7% / 1.62 / 25 | 0.7% / 0.35 / 32 | 7.5% / 1.59 / 37 | -0.0% / -0.01 / 30 | -0.9% / -0.26 / 37 |
| 317 | 4.7% / 2.55 / 31 | -1.9% / -0.87 / 46 | 6.7% / 1.62 / 56 | 1.0% / 0.66 / 43 | 1.1% / 0.31 / 41 |
| 318 | 5.5% / 1.19 / 19 | 2.1% / 1.19 / 24 | 3.0% / 0.84 / 34 | 1.9% / 1.45 / 25 | 0.1% / 0.03 / 27 |
| 319 | 3.9% / 1.36 / 27 | 0.9% / 0.70 / 31 | 2.1% / 0.61 / 34 | 1.2% / 0.77 / 36 | 2.9% / 0.95 / 32 |
| 320 | 5.2% / 1.52 / 20 | 1.1% / 0.61 / 43 | 1.9% / 0.50 / 49 | 0.2% / 0.10 / 44 | 3.3% / 0.89 / 29 |
| 321 | 5.5% / 1.17 / 19 | 2.0% / 1.15 / 24 | 3.1% / 0.87 / 34 | 1.8% / 1.31 / 25 | 0.2% / 0.07 / 27 |
| 322 | 1.1% / 0.34 / 55 | -0.2% / -0.05 / 64 | 11.9% / 1.69 / 78 | 1.4% / 0.53 / 75 | 6.3% / 1.37 / 68 |
| 323 | 4.1% / 1.31 / 41 | 0.9% / 0.35 / 61 | 6.6% / 1.14 / 59 | 0.4% / 0.19 / 55 | 3.3% / 0.78 / 59 |
| 324 | 2.2% / 0.99 / 25 | -0.3% / -0.18 / 50 | 5.0% / 1.22 / 49 | 0.3% / 0.25 / 45 | 2.8% / 1.07 / 34 |
| 325 | 2.3% / 1.68 / 19 | -0.1% / -0.05 / 28 | 9.2% / 2.58 / 34 | -1.8% / -1.32 / 33 | 1.9% / 0.73 / 27 |
| 326 | 3.2% / 1.14 / 15 | 1.8% / 0.86 / 22 | 9.2% / 2.14 / 30 | 0.4% / 0.33 / 19 | -1.6% / -0.47 / 28 |
| 327 | -0.4% / -0.23 / 17 | -0.6% / -0.40 / 12 | 11.4% / 2.25 / 29 | 1.3% / 0.78 / 25 | 0.2% / 0.07 / 24 |
| 328 | 1.4% / 0.76 / 15 | 1.2% / 0.87 / 21 | 7.3% / 1.91 / 30 | 1.1% / 1.26 / 19 | -1.0% / -0.40 / 28 |
| 329 | 4.7% / 1.39 / 19 | 2.7% / 1.42 / 38 | 5.5% / 1.11 / 47 | 0.7% / 0.34 / 37 | -1.6% / -0.65 / 25 |
| 330 | 2.9% / 1.47 / 28 | 0.5% / 0.50 / 32 | 2.5% / 0.68 / 33 | 3.3% / 1.87 / 45 | 1.0% / 0.41 / 33 |
| 331 | 3.9% / 1.19 / 52 | -1.7% / -1.16 / 62 | 9.3% / 1.54 / 73 | 0.4% / 0.24 / 60 | 3.5% / 1.09 / 62 |
| 332 | 1.9% / 1.03 / 21 | -1.4% / -1.25 / 29 | 5.1% / 1.47 / 24 | -0.9% / -0.74 / 35 | 3.7% / 1.87 / 22 |
| 333 | 0.2% / 0.10 / 17 | 1.4% / 0.74 / 42 | 4.9% / 1.18 / 34 | 0.3% / 0.24 / 32 | 4.8% / 1.38 / 24 |
| 334 | 2.1% / 1.48 / 16 | 2.0% / 1.88 / 28 | 4.2% / 1.44 / 40 | 2.1% / 1.88 / 29 | -1.9% / -1.15 / 23 |
| 335 | 0.8% / 0.41 / 36 | 0.3% / 0.25 / 53 | 5.0% / 1.27 / 67 | 2.9% / 1.78 / 60 | 0.2% / 0.11 / 59 |
| 336 | 4.9% / 1.96 / 25 | -0.1% / -0.05 / 13 | 3.0% / 0.87 / 31 | 0.2% / 0.18 / 20 | 1.1% / 0.54 / 21 |
| 337 | 2.0% / 0.92 / 25 | 1.4% / 0.76 / 48 | 7.2% / 1.34 / 47 | 1.1% / 0.64 / 46 | -0.5% / -0.19 / 31 |
| 338 | 1.5% / 0.68 / 37 | -1.7% / -1.00 / 57 | 11.6% / 1.95 / 69 | 4.2% / 1.73 / 63 | -1.5% / -0.49 / 53 |
| 339 | 3.1% / 1.10 / 39 | 0.5% / 0.29 / 50 | 7.8% / 1.47 / 57 | 1.7% / 0.96 / 47 | 1.7% / 0.50 / 52 |
| 340 | 3.2% / 1.90 / 27 | -1.6% / -0.83 / 41 | 8.2% / 2.04 / 46 | -0.2% / -0.13 / 41 | 1.8% / 0.51 / 40 |
| 341 | -0.5% / -0.15 / 55 | 0.5% / 0.20 / 64 | 6.1% / 0.96 / 78 | 3.1% / 1.08 / 75 | 8.5% / 1.66 / 68 |
| 342 | 6.3% / 1.47 / 25 | 0.1% / 0.07 / 13 | 11.7% / 1.63 / 31 | 0.8% / 0.58 / 20 | -2.7% / -1.16 / 21 |
| 343 | 5.8% / 1.55 / 51 | 1.5% / 0.58 / 69 | 5.3% / 0.87 / 75 | 0.3% / 0.14 / 67 | 3.7% / 0.85 / 71 |
| 344 | 0.5% / 0.21 / 49 | 0.8% / 0.42 / 59 | 10.4% / 1.93 / 72 | 1.9% / 0.93 / 69 | 1.4% / 0.38 / 63 |
| 345 | 2.7% / 0.98 / 15 | 1.1% / 0.67 / 22 | 5.3% / 1.27 / 30 | 1.5% / 1.43 / 19 | 0.1% / 0.05 / 28 |
| 346 | 2.4% / 0.79 / 25 | -0.4% / -0.26 / 34 | 5.3% / 1.46 / 29 | 0.9% / 0.64 / 37 | 2.0% / 0.68 / 30 |
| 347 | 5.6% / 1.55 / 19 | 2.4% / 1.13 / 38 | 4.9% / 0.88 / 47 | 0.5% / 0.22 / 37 | -0.3% / -0.10 / 25 |
| 348 | 6.1% / 1.93 / 25 | 0.6% / 0.27 / 30 | 2.7% / 0.42 / 33 | 3.6% / 1.23 / 42 | 5.6% / 1.28 / 31 |
| 349 | -0.2% / -0.33 / 12 | 0.4% / 0.64 / 23 | 2.9% / 1.67 / 20 | 0.9% / 1.54 / 24 | 0.3% / 0.29 / 22 |
| 350 | -1.2% / -0.85 / 21 | 1.4% / 0.96 / 44 | 3.5% / 1.07 / 37 | 0.8% / 0.69 / 35 | 5.3% / 2.12 / 31 |
| 351 | 4.6% / 1.48 / 44 | -0.4% / -0.27 / 45 | 7.0% / 1.18 / 60 | -1.0% / -0.70 / 50 | 2.8% / 0.93 / 51 |
| 352 | 2.4% / 1.58 / 22 | -0.9% / -0.83 / 25 | 4.1% / 1.49 / 28 | 0.5% / 0.40 / 31 | 1.8% / 0.66 / 27 |
| 353 | -0.2% / -0.07 / 22 | -0.7% / -0.43 / 13 | 10.6% / 1.96 / 33 | 1.2% / 0.65 / 26 | 1.7% / 0.59 / 25 |
| 354 | 0.6% / 0.37 / 17 | 0.6% / 0.52 / 42 | 5.7% / 1.71 / 34 | -0.3% / -0.27 / 32 | 2.0% / 1.05 / 24 |
| 355 | 0.1% / 0.07 / 19 | 0.3% / 0.70 / 21 | 1.9% / 0.64 / 28 | 2.3% / 1.95 / 29 | 2.9% / 1.43 / 20 |
| 356 | 2.3% / 1.25 / 14 | -0.2% / -0.12 / 24 | 5.2% / 1.50 / 38 | 1.9% / 1.55 / 25 | -0.1% / -0.00 / 28 |
| 357 | -1.3% / -0.47 / 54 | -1.3% / -0.53 / 64 | 13.6% / 2.46 / 78 | 2.2% / 0.90 / 75 | 4.3% / 1.21 / 68 |
| 358 | 2.4% / 1.29 / 14 | -0.6% / -0.39 / 24 | 5.0% / 1.45 / 38 | 1.9% / 1.50 / 25 | 0.2% / 0.09 / 28 |
| 359 | 0.5% / 0.31 / 22 | 0.3% / 0.26 / 13 | 5.5% / 1.76 / 33 | 1.7% / 1.00 / 26 | 0.6% / 0.22 / 25 |
| 360 | 8.8% / 2.18 / 39 | -0.2% / -0.09 / 55 | 3.9% / 0.74 / 52 | -0.6% / -0.36 / 47 | 1.6% / 0.54 / 42 |
| 361 | 3.4% / 1.79 / 28 | -0.5% / -0.48 / 41 | -0.4% / -0.12 / 34 | 1.6% / 1.13 / 49 | 4.3% / 1.70 / 33 |
| 362 | 0.9% / 0.70 / 29 | -1.2% / -0.73 / 41 | 5.7% / 1.76 / 34 | 1.0% / 0.68 / 45 | 1.6% / 0.71 / 31 |
| 363 | 1.1% / 1.04 / 14 | -0.2% / -0.23 / 24 | 2.8% / 1.01 / 38 | 2.2% / 1.88 / 25 | 0.3% / 0.21 / 28 |
| 364 | 3.0% / 1.07 / 18 | -2.0% / -1.32 / 24 | 10.5% / 1.36 / 24 | -1.3% / -0.75 / 35 | 5.2% / 1.82 / 22 |
| 365 | 0.9% / 0.46 / 30 | -2.2% / -1.44 / 48 | 14.5% / 2.32 / 66 | 2.3% / 1.12 / 56 | -1.7% / -0.60 / 45 |
| 366 | 2.0% / 0.81 / 17 | -0.8% / -0.51 / 23 | 3.7% / 1.78 / 18 | 0.3% / 0.25 / 22 | 2.6% / 0.96 / 21 |
| 367 | 7.4% / 2.03 / 23 | 1.0% / 0.49 / 46 | 4.6% / 0.81 / 52 | 0.5% / 0.22 / 49 | 0.6% / 0.20 / 35 |
| 368 | 4.9% / 2.10 / 13 | -0.6% / -0.29 / 25 | 2.8% / 0.61 / 20 | 2.6% / 1.13 / 25 | 3.1% / 0.92 / 18 |
| 369 | 0.9% / 0.70 / 26 | -1.8% / -1.39 / 30 | 6.9% / 2.64 / 42 | -0.4% / -0.19 / 39 | 2.4% / 0.89 / 36 |
| 370 | 0.5% / 0.49 / 19 | -1.2% / -0.63 / 47 | 7.1% / 1.95 / 42 | 1.5% / 1.17 / 37 | 0.6% / 0.25 / 34 |
| 371 | 1.2% / 1.24 / 19 | 0.8% / 0.69 / 27 | 5.8% / 2.43 / 27 | 0.1% / 0.09 / 30 | 0.3% / 0.14 / 26 |
| 372 | 4.0% / 1.27 / 49 | 0.6% / 0.30 / 61 | 7.6% / 1.34 / 72 | 1.0% / 0.56 / 61 | 2.3% / 0.63 / 65 |
| 373 | 4.5% / 1.60 / 25 | -0.2% / -0.09 / 48 | 6.7% / 1.10 / 47 | 1.9% / 0.84 / 46 | 1.1% / 0.39 / 31 |
| 374 | 0.1% / 0.05 / 24 | -1.0% / -1.15 / 27 | 5.2% / 1.36 / 26 | 3.3% / 1.85 / 38 | 1.1% / 0.54 / 27 |
| 375 | 0.5% / 0.39 / 23 | 2.9% / 2.03 / 46 | 2.2% / 0.65 / 52 | 1.0% / 0.68 / 49 | 1.3% / 0.63 / 35 |
| 376 | 1.0% / 0.81 / 12 | 2.4% / 1.74 / 25 | 6.0% / 1.77 / 27 | -1.6% / -1.33 / 25 | -0.0% / -0.01 / 17 |
| 377 | 8.7% / 2.78 / 19 | -0.9% / -0.45 / 24 | 0.9% / 0.19 / 24 | 2.6% / 1.17 / 25 | 3.0% / 0.89 / 21 |
| 378 | 4.4% / 1.58 / 37 | -0.6% / -0.37 / 36 | 8.3% / 1.59 / 51 | -1.7% / -1.23 / 45 | 1.1% / 0.44 / 43 |
| 379 | 1.7% / 0.78 / 30 | -2.0% / -1.31 / 42 | 9.1% / 2.00 / 50 | 2.7% / 1.26 / 48 | 0.7% / 0.28 / 31 |
| 380 | 1.8% / 0.47 / 48 | 0.1% / 0.04 / 61 | 11.8% / 1.67 / 71 | 0.3% / 0.17 / 68 | 2.4% / 0.79 / 64 |
| 381 | 1.0% / 0.61 / 19 | 3.2% / 2.64 / 38 | 2.8% / 0.89 / 47 | 2.1% / 1.45 / 37 | -1.2% / -0.67 / 25 |
| 382 | 4.1% / 1.49 / 31 | -0.4% / -0.21 / 40 | 6.0% / 1.16 / 49 | -0.1% / -0.06 / 35 | 4.5% / 1.17 / 43 |
| 383 | -0.7% / -0.38 / 23 | 0.0% / 0.01 / 29 | 5.2% / 1.53 / 33 | 2.1% / 1.47 / 42 | 1.9% / 0.78 / 31 |
| 384 | -0.8% / -0.28 / 28 | 0.2% / 0.12 / 15 | 9.6% / 1.80 / 35 | 1.8% / 0.99 / 34 | 1.4% / 0.48 / 32 |
| 385 | 0.1% / 0.10 / 19 | 0.3% / 0.70 / 21 | 1.4% / 0.50 / 28 | 2.3% / 1.95 / 29 | 3.0% / 1.47 / 20 |
| 386 | 6.0% / 1.95 / 22 | 0.2% / 0.10 / 25 | 4.7% / 0.97 / 28 | 0.2% / 0.12 / 31 | 1.5% / 0.43 / 27 |
| 387 | 6.5% / 1.52 / 25 | 0.3% / 0.18 / 13 | 5.8% / 1.13 / 31 | 0.0% / 0.01 / 20 | 0.1% / 0.08 / 21 |
| 388 | 0.8% / 0.47 / 22 | 2.4% / 2.00 / 28 | 1.8% / 0.61 / 37 | 2.7% / 1.69 / 30 | 0.3% / 0.14 / 30 |
| 389 | 0.6% / 0.56 / 20 | -1.5% / -1.21 / 21 | 5.6% / 2.75 / 26 | -0.3% / -0.17 / 35 | 1.9% / 1.02 / 22 |
| 390 | -0.1% / -0.03 / 17 | 0.5% / 0.33 / 12 | 10.3% / 2.29 / 29 | 0.4% / 0.27 / 25 | -0.2% / -0.03 / 24 |
| 391 | 0.8% / 0.37 / 18 | -1.3% / -1.70 / 24 | 10.9% / 1.79 / 24 | 0.5% / 0.42 / 35 | 3.0% / 1.64 / 22 |
| 392 | 2.0% / 1.42 / 13 | -0.1% / -0.10 / 25 | 2.3% / 0.72 / 20 | 2.0% / 0.98 / 25 | 2.7% / 1.02 / 18 |
| 393 | 1.5% / 0.54 / 32 | 1.5% / 1.23 / 31 | 2.0% / 0.50 / 32 | 5.6% / 2.47 / 45 | 0.8% / 0.26 / 38 |
| 394 | 3.3% / 1.12 / 48 | -0.4% / -0.14 / 78 | 8.6% / 1.28 / 83 | 6.9% / 2.23 / 86 | -1.7% / -0.35 / 68 |
| 395 | 2.4% / 0.85 / 30 | -0.4% / -0.22 / 34 | 13.5% / 1.88 / 46 | -0.7% / -0.45 / 34 | 1.1% / 0.32 / 36 |
| 396 | 1.6% / 0.93 / 19 | 0.4% / 0.39 / 28 | 5.2% / 1.58 / 34 | -1.4% / -1.41 / 33 | 1.9% / 0.91 / 27 |
| 397 | 1.0% / 0.82 / 15 | 2.8% / 2.57 / 28 | 1.8% / 0.69 / 29 | 1.8% / 1.44 / 26 | -0.7% / -0.39 / 13 |
| 398 | 0.2% / 0.18 / 21 | -0.7% / -1.15 / 27 | 1.2% / 0.57 / 29 | 3.0% / 2.43 / 34 | 1.9% / 1.11 / 23 |
| 399 | 0.8% / 0.36 / 38 | 1.3% / 0.72 / 62 | 4.9% / 0.89 / 62 | 4.4% / 1.79 / 74 | 0.7% / 0.28 / 52 |
| 400 | 0.2% / 0.10 / 45 | 1.0% / 0.82 / 69 | 3.1% / 0.89 / 82 | 2.8% / 1.84 / 75 | 2.0% / 0.90 / 72 |
| 401 | -0.3% / -0.13 / 25 | 0.8% / 0.45 / 50 | 5.2% / 1.22 / 49 | 1.3% / 0.59 / 45 | 5.2% / 1.44 / 34 |
| 402 | 4.5% / 1.61 / 24 | -0.8% / -0.50 / 32 | 7.5% / 1.12 / 31 | -1.0% / -0.53 / 40 | 4.0% / 1.18 / 29 |
| 403 | 1.8% / 0.52 / 48 | 0.6% / 0.34 / 61 | 9.9% / 1.46 / 71 | -0.3% / -0.19 / 68 | 2.4% / 0.80 / 64 |
| 404 | 0.4% / 0.19 / 43 | 2.2% / 1.12 / 58 | 2.6% / 0.50 / 59 | 5.2% / 1.89 / 67 | 2.4% / 0.79 / 52 |
| 405 | 6.7% / 1.93 / 16 | 0.2% / 0.11 / 28 | 6.1% / 1.15 / 40 | 0.7% / 0.40 / 29 | -0.4% / -0.14 / 23 |
| 406 | 0.9% / 0.41 / 18 | -1.3% / -1.67 / 24 | 11.9% / 1.88 / 24 | -0.1% / -0.12 / 35 | 2.6% / 1.43 / 22 |
| 407 | 0.8% / 0.59 / 20 | 0.0% / 0.03 / 34 | 5.2% / 1.26 / 29 | 2.0% / 1.17 / 44 | 1.8% / 0.92 / 23 |
| 408 | 2.6% / 1.08 / 32 | 1.1% / 1.01 / 31 | 0.6% / 0.17 / 32 | 4.2% / 2.14 / 45 | 0.8% / 0.32 / 38 |
| 409 | 2.8% / 1.57 / 15 | 1.8% / 1.46 / 28 | 2.7% / 0.92 / 29 | 0.9% / 0.58 / 26 | -0.1% / -0.07 / 13 |
| 410 | 3.0% / 1.51 / 15 | 1.8% / 1.10 / 32 | 5.2% / 1.07 / 32 | -0.0% / -0.01 / 34 | 0.7% / 0.36 / 18 |
| 411 | 8.9% / 1.73 / 44 | -0.7% / -0.29 / 45 | 11.7% / 1.31 / 60 | 0.2% / 0.11 / 50 | 0.3% / 0.09 / 51 |
| 412 | 3.0% / 1.47 / 15 | 0.7% / 0.37 / 32 | 5.1% / 1.03 / 32 | 0.1% / 0.07 / 34 | 2.2% / 1.02 / 18 |
| 413 | 2.4% / 0.97 / 36 | -2.2% / -1.04 / 55 | 8.9% / 1.66 / 57 | 5.6% / 2.23 / 59 | 1.1% / 0.33 / 43 |
| 414 | 4.2% / 1.70 / 25 | -2.1% / -1.40 / 43 | 8.4% / 1.61 / 36 | 2.3% / 1.12 / 51 | -0.3% / -0.11 / 31 |
| 415 | -0.3% / -0.24 / 21 | -0.1% / -0.19 / 27 | 1.6% / 0.72 / 29 | 1.9% / 1.40 / 34 | 3.9% / 1.68 / 23 |
| 416 | 2.3% / 0.86 / 31 | -0.8% / -0.49 / 40 | 7.4% / 1.48 / 49 | 0.2% / 0.12 / 35 | 4.3% / 1.21 / 43 |
| 417 | 1.4% / 0.71 / 12 | 1.0% / 0.53 / 25 | 6.0% / 1.59 / 29 | -1.1% / -1.33 / 20 | 2.3% / 0.81 / 16 |
| 418 | -0.1% / -0.07 / 27 | 0.0% / 0.01 / 32 | 2.0% / 0.87 / 33 | 2.5% / 1.60 / 45 | 3.5% / 1.46 / 33 |
| 419 | 1.0% / 0.59 / 22 | 2.0% / 1.77 / 28 | 1.3% / 0.44 / 37 | 2.8% / 1.83 / 30 | 1.9% / 0.99 / 30 |
| 420 | 3.0% / 1.43 / 14 | 0.6% / 0.38 / 22 | 7.8% / 1.70 / 32 | 1.4% / 1.23 / 23 | -1.3% / -0.41 / 28 |
| 421 | 2.6% / 0.95 / 22 | -1.1% / -1.25 / 20 | 2.5% / 0.64 / 27 | 0.4% / 0.32 / 34 | 6.7% / 2.04 / 23 |
| 422 | -0.6% / -0.32 / 30 | 0.3% / 0.25 / 42 | 7.0% / 1.65 / 50 | 4.3% / 2.45 / 48 | 0.0% / 0.01 / 31 |
| 423 | 3.9% / 0.99 / 52 | 0.0% / 0.01 / 62 | 13.1% / 1.60 / 73 | 0.1% / 0.07 / 60 | 2.1% / 0.50 / 62 |
| 424 | 1.6% / 1.56 / 17 | -1.4% / -1.14 / 21 | 2.7% / 1.57 / 30 | 0.8% / 1.35 / 24 | 1.7% / 0.96 / 22 |
| 425 | 2.8% / 1.57 / 15 | 1.7% / 1.27 / 28 | 2.7% / 0.91 / 29 | 1.3% / 0.82 / 26 | -0.4% / -0.21 / 13 |
| 426 | 6.1% / 2.16 / 15 | 2.1% / 1.07 / 28 | 4.2% / 0.90 / 31 | -1.6% / -1.30 / 26 | 0.3% / 0.12 / 19 |
| 427 | -0.7% / -0.44 / 23 | 1.5% / 0.88 / 48 | 1.0% / 0.32 / 42 | 1.1% / 0.93 / 37 | 5.3% / 2.11 / 33 |
| 428 | -0.3% / -0.11 / 55 | 0.7% / 0.37 / 64 | 10.1% / 1.74 / 78 | 3.0% / 1.32 / 75 | -0.1% / 0.00 / 68 |
| 429 | 0.8% / 0.58 / 27 | -0.5% / -0.74 / 32 | 1.7% / 0.80 / 33 | 3.5% / 2.48 / 45 | 1.0% / 0.56 / 33 |
| 430 | -1.6% / -0.84 / 44 | -0.5% / -0.29 / 54 | 9.6% / 1.91 / 59 | 3.2% / 1.57 / 59 | 1.9% / 0.66 / 54 |
| 431 | 10.1% / 1.83 / 32 | -0.1% / -0.03 / 42 | 7.6% / 1.11 / 45 | -0.4% / -0.17 / 49 | 0.9% / 0.27 / 30 |
| 432 | 5.2% / 1.13 / 18 | 0.9% / 0.48 / 22 | 0.4% / 0.13 / 23 | 1.8% / 1.12 / 24 | 3.6% / 1.08 / 21 |
| 433 | 0.7% / 0.32 / 20 | 2.4% / 1.14 / 26 | 2.3% / 0.60 / 30 | 3.0% / 1.51 / 28 | 4.6% / 1.06 / 29 |
| 434 | 1.0% / 0.84 / 15 | 2.8% / 2.65 / 28 | 1.7% / 0.69 / 29 | 1.4% / 1.11 / 26 | -0.9% / -0.55 / 13 |
| 435 | 0.4% / 0.55 / 17 | -1.0% / -0.79 / 22 | 5.2% / 2.04 / 35 | 1.2% / 0.78 / 28 | 1.2% / 0.54 / 24 |
| 436 | 2.0% / 0.95 / 18 | 1.7% / 1.23 / 22 | 0.7% / 0.28 / 23 | 1.5% / 1.14 / 24 | 2.4% / 1.01 / 21 |
| 437 | 0.5% / 0.23 / 30 | -2.9% / -1.45 / 42 | 9.4% / 1.89 / 50 | 4.1% / 1.78 / 48 | 1.8% / 0.58 / 31 |
| 438 | 2.6% / 1.00 / 38 | -1.3% / -0.59 / 62 | 7.1% / 1.09 / 62 | 5.1% / 1.78 / 74 | 0.9% / 0.28 / 52 |
| 439 | 2.0% / 1.06 / 19 | -0.1% / -0.07 / 27 | 5.9% / 1.44 / 27 | 0.3% / 0.23 / 20 | 1.6% / 0.84 / 18 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_cab2` | 5 | 0.86 | 0.85/0.90 | 0.61/0.70 |
| 1 | `cfg_d942` | 5 | 0.88 | 0.87/0.88 | 0.66/0.77 |
| 2 | `cfg_5622` | 10 | 0.81 | 0.78/0.94 | 0.52/0.72 |
| 3 | `cfg_0108` | 2 | 0.83 | 0.86/0.86 | 0.63/0.63 |
| 4 | `cfg_caa1` | 4 | 0.91 | 0.89/0.90 | 0.80/0.81 |
| 5 | `cfg_0112` | 5 | 0.81 | 0.75/0.85 | 0.38/0.60 |
| 6 | `cfg_04ab` | 4 | 0.88 | 0.69/0.72 | 0.35/0.46 |
| 7 | `cfg_14dd` | 4 | 0.86 | 0.79/0.79 | 0.55/0.55 |
| 8 | `cfg_01e8` | 2 | 0.99 | 0.98/0.98 | 0.93/0.93 |
| 9 | `cfg_024a` | 12 | 0.83 | 0.84/0.89 | 0.71/0.77 |
| 10 | `cfg_0cef` | 4 | 0.86 | 0.89/0.93 | 0.63/0.74 |
| 11 | `cfg_027f` | 11 | 0.84 | 0.70/0.92 | 0.52/0.80 |
| 12 | `cfg_0280` | 2 | 0.91 | 0.93/0.93 | 0.72/0.72 |
| 13 | `cfg_b23b` | 7 | 0.82 | 0.66/0.92 | 0.55/0.76 |
| 14 | `cfg_6d75` | 9 | 0.81 | 0.86/0.93 | 0.55/0.73 |
| 15 | `cfg_02e0` | 6 | 0.92 | 0.90/0.91 | 0.74/0.76 |
| 16 | `cfg_a661` | 2 | 0.92 | 0.95/0.95 | 0.80/0.80 |
| 17 | `cfg_9626` | 24 | 0.82 | 0.62/0.77 | 0.34/0.55 |
| 18 | `cfg_a913` | 5 | 0.83 | 0.80/0.88 | 0.60/0.78 |
| 19 | `cfg_cc7a` | 5 | 0.81 | 0.71/0.76 | 0.49/0.60 |
| 20 | `cfg_4894` | 5 | 0.81 | 0.88/0.91 | 0.58/0.73 |
| 21 | `cfg_04d3` | 2 | 0.89 | 0.88/0.88 | 0.79/0.79 |
| 22 | `cfg_fb4a` | 10 | 0.81 | 0.37/0.67 | 0.28/0.37 |
| 23 | `cfg_fbf0` | 18 | 0.81 | 0.70/0.77 | 0.53/0.62 |
| 24 | `cfg_05ed` | 2 | 0.94 | 0.92/0.92 | 0.75/0.75 |
| 25 | `cfg_0615` | 2 | 0.92 | 0.92/0.92 | 0.78/0.78 |
| 26 | `cfg_064b` | 1 | n/a | n/a/n/a | n/a/n/a |
| 27 | `cfg_3330` | 17 | 0.80 | 0.74/0.82 | 0.44/0.56 |
| 28 | `cfg_06bd` | 1 | n/a | n/a/n/a | n/a/n/a |
| 29 | `cfg_06da` | 3 | 0.84 | 0.85/0.89 | 0.67/0.75 |
| 30 | `cfg_945d` | 11 | 0.82 | 0.71/0.83 | 0.39/0.53 |
| 31 | `cfg_b11e` | 8 | 0.83 | 0.72/0.86 | 0.53/0.66 |
| 32 | `cfg_cab0` | 6 | 0.85 | 0.81/0.98 | 0.51/0.86 |
| 33 | `cfg_0934` | 1 | n/a | n/a/n/a | n/a/n/a |
| 34 | `cfg_88f9` | 12 | 0.81 | 0.70/0.80 | 0.42/0.54 |
| 35 | `cfg_f90f` | 4 | 0.91 | 0.95/0.99 | 0.71/0.89 |
| 36 | `cfg_4a00` | 10 | 0.85 | 0.73/0.93 | 0.54/0.81 |
| 37 | `cfg_0a01` | 2 | 0.91 | 0.89/0.89 | 0.76/0.76 |
| 38 | `cfg_bbea` | 11 | 0.82 | 0.70/0.79 | 0.52/0.65 |
| 39 | `cfg_e3b4` | 4 | 0.80 | 0.73/0.73 | 0.51/0.53 |
| 40 | `cfg_c199` | 6 | 0.86 | 0.84/0.91 | 0.55/0.74 |
| 41 | `cfg_c130` | 8 | 0.81 | 0.74/0.83 | 0.43/0.62 |
| 42 | `cfg_9248` | 7 | 0.86 | 0.72/0.94 | 0.49/0.82 |
| 43 | `cfg_a665` | 9 | 0.86 | 0.89/0.90 | 0.65/0.73 |
| 44 | `cfg_5455` | 7 | 0.90 | 0.89/0.96 | 0.74/0.86 |
| 45 | `cfg_e54a` | 2 | 0.99 | 0.99/0.99 | 0.97/0.97 |
| 46 | `cfg_0cda` | 3 | 0.91 | 0.92/0.96 | 0.90/0.94 |
| 47 | `cfg_42ad` | 3 | 0.81 | 0.47/0.69 | 0.21/0.46 |
| 48 | `cfg_f6d5` | 4 | 0.93 | 0.92/0.93 | 0.72/0.72 |
| 49 | `cfg_acd3` | 6 | 0.82 | 0.60/0.69 | 0.39/0.71 |
| 50 | `cfg_ee7c` | 6 | 0.88 | 0.91/0.93 | 0.62/0.73 |
| 51 | `cfg_81fb` | 12 | 0.87 | 0.78/0.92 | 0.50/0.79 |
| 52 | `cfg_1413` | 11 | 0.83 | 0.88/0.93 | 0.66/0.82 |
| 53 | `cfg_0ea3` | 4 | 0.84 | 0.63/0.69 | 0.38/0.40 |
| 54 | `cfg_0ebc` | 1 | n/a | n/a/n/a | n/a/n/a |
| 55 | `cfg_0ed0` | 6 | 0.84 | 0.85/0.89 | 0.57/0.66 |
| 56 | `cfg_d0b7` | 3 | 0.91 | 0.93/0.95 | 0.82/0.87 |
| 57 | `cfg_483e` | 7 | 0.81 | 0.76/0.85 | 0.42/0.56 |
| 58 | `cfg_203f` | 10 | 0.87 | 0.79/0.88 | 0.55/0.68 |
| 59 | `cfg_8d74` | 4 | 0.89 | 0.85/0.91 | 0.50/0.74 |
| 60 | `cfg_6a8f` | 3 | 0.92 | 0.92/0.96 | 0.65/0.82 |
| 61 | `cfg_115d` | 3 | 0.83 | 0.82/0.88 | 0.61/0.69 |
| 62 | `cfg_41dc` | 2 | 0.93 | 0.87/0.87 | 0.76/0.76 |
| 63 | `cfg_9e88` | 3 | 0.83 | 0.72/0.76 | 0.49/0.55 |
| 64 | `cfg_235e` | 7 | 0.80 | 0.70/0.88 | 0.48/0.68 |
| 65 | `cfg_72cc` | 4 | 0.91 | 0.96/0.96 | 0.80/0.85 |
| 66 | `cfg_1c1c` | 8 | 0.81 | 0.81/0.88 | 0.51/0.66 |
| 67 | `cfg_2c13` | 9 | 0.81 | 0.69/0.93 | 0.29/0.77 |
| 68 | `cfg_595b` | 4 | 0.83 | 0.90/0.94 | 0.64/0.82 |
| 69 | `cfg_15ff` | 5 | 0.85 | 0.91/0.92 | 0.60/0.83 |
| 70 | `cfg_b3c9` | 9 | 0.87 | 0.76/0.93 | 0.67/0.83 |
| 71 | `cfg_1662` | 1 | n/a | n/a/n/a | n/a/n/a |
| 72 | `cfg_b047` | 10 | 0.85 | 0.84/0.92 | 0.66/0.85 |
| 73 | `cfg_1759` | 6 | 0.83 | 0.85/0.87 | 0.63/0.67 |
| 74 | `cfg_17ef` | 2 | 0.81 | 0.78/0.78 | 0.78/0.78 |
| 75 | `cfg_324f` | 7 | 0.81 | 0.59/0.93 | 0.24/0.71 |
| 76 | `cfg_18fe` | 2 | 0.87 | 0.78/0.78 | 0.71/0.71 |
| 77 | `cfg_194b` | 5 | 0.85 | 0.82/0.88 | 0.61/0.71 |
| 78 | `cfg_1960` | 2 | 0.90 | 0.92/0.92 | 0.78/0.78 |
| 79 | `cfg_a468` | 5 | 0.83 | 0.64/0.74 | 0.58/0.66 |
| 80 | `cfg_da11` | 4 | 0.88 | 0.88/0.93 | 0.64/0.75 |
| 81 | `cfg_7a94` | 2 | 0.99 | 0.98/0.98 | 0.91/0.91 |
| 82 | `cfg_6a63` | 4 | 0.89 | 0.89/0.93 | 0.71/0.82 |
| 83 | `cfg_a073` | 9 | 0.87 | 0.73/0.78 | 0.49/0.57 |
| 84 | `cfg_e76c` | 2 | 0.86 | 0.83/0.83 | 0.82/0.82 |
| 85 | `cfg_b1be` | 9 | 0.82 | 0.87/0.90 | 0.59/0.66 |
| 86 | `cfg_3bee` | 4 | 0.90 | 0.86/0.89 | 0.62/0.80 |
| 87 | `cfg_1e62` | 2 | 0.90 | 0.89/0.89 | 0.75/0.75 |
| 88 | `cfg_1e79` | 2 | 0.89 | 0.93/0.93 | 0.85/0.85 |
| 89 | `cfg_981b` | 2 | 0.86 | 0.76/0.76 | 0.66/0.66 |
| 90 | `cfg_e18c` | 5 | 0.89 | 0.70/0.88 | 0.48/0.72 |
| 91 | `cfg_214c` | 2 | 0.89 | 0.89/0.89 | 0.85/0.85 |
| 92 | `cfg_ea69` | 5 | 0.84 | 0.74/0.85 | 0.52/0.70 |
| 93 | `cfg_72c0` | 6 | 0.81 | 0.68/0.70 | 0.46/0.52 |
| 94 | `cfg_d3d1` | 5 | 0.85 | 0.87/0.92 | 0.68/0.83 |
| 95 | `cfg_2432` | 9 | 0.80 | 0.66/0.81 | 0.41/0.61 |
| 96 | `cfg_dcf4` | 7 | 0.83 | 0.77/0.86 | 0.45/0.68 |
| 97 | `cfg_e4f2` | 12 | 0.85 | 0.86/0.91 | 0.66/0.78 |
| 98 | `cfg_2542` | 2 | 0.89 | 0.90/0.90 | 0.79/0.79 |
| 99 | `cfg_25d8` | 3 | 0.91 | 0.89/0.92 | 0.75/0.82 |
| 100 | `cfg_be16` | 4 | 0.86 | 0.82/0.83 | 0.71/0.73 |
| 101 | `cfg_2789` | 1 | n/a | n/a/n/a | n/a/n/a |
| 102 | `cfg_9be6` | 7 | 0.81 | 0.64/0.86 | 0.36/0.56 |
| 103 | `cfg_d151` | 8 | 0.83 | 0.89/0.93 | 0.46/0.60 |
| 104 | `cfg_29ca` | 1 | n/a | n/a/n/a | n/a/n/a |
| 105 | `cfg_2a38` | 2 | 0.95 | 0.92/0.92 | 0.68/0.68 |
| 106 | `cfg_336a` | 6 | 0.91 | 0.91/0.97 | 0.66/0.91 |
| 107 | `cfg_c531` | 5 | 0.88 | 0.85/0.92 | 0.72/0.86 |
| 108 | `cfg_2b81` | 2 | 0.89 | 0.93/0.93 | 0.67/0.67 |
| 109 | `cfg_2c6f` | 1 | n/a | n/a/n/a | n/a/n/a |
| 110 | `cfg_719e` | 6 | 0.82 | 0.79/0.85 | 0.56/0.70 |
| 111 | `cfg_8392` | 3 | 0.84 | 0.74/0.86 | 0.44/0.69 |
| 112 | `cfg_4c66` | 6 | 0.85 | 0.85/0.87 | 0.56/0.64 |
| 113 | `cfg_3721` | 8 | 0.84 | 0.78/0.86 | 0.60/0.74 |
| 114 | `cfg_2ef2` | 3 | 0.90 | 0.94/0.94 | 0.79/0.79 |
| 115 | `cfg_a194` | 3 | 0.84 | 0.62/0.75 | 0.37/0.49 |
| 116 | `cfg_2f2d` | 4 | 0.93 | 0.93/0.93 | 0.84/0.85 |
| 117 | `cfg_3074` | 5 | 0.84 | 0.71/0.85 | 0.46/0.58 |
| 118 | `cfg_6496` | 5 | 0.85 | 0.79/0.92 | 0.61/0.80 |
| 119 | `cfg_8fd4` | 4 | 0.88 | 0.92/0.94 | 0.73/0.78 |
| 120 | `cfg_3376` | 4 | 0.90 | 0.88/0.93 | 0.81/0.89 |
| 121 | `cfg_33c7` | 2 | 0.96 | 0.94/0.94 | 0.89/0.89 |
| 122 | `cfg_cc05` | 3 | 0.85 | 0.64/0.79 | 0.51/0.64 |
| 123 | `cfg_340b` | 1 | n/a | n/a/n/a | n/a/n/a |
| 124 | `cfg_3664` | 8 | 0.86 | 0.87/0.90 | 0.64/0.74 |
| 125 | `cfg_f13a` | 3 | 0.86 | 0.84/0.88 | 0.49/0.56 |
| 126 | `cfg_667e` | 5 | 0.84 | 0.80/0.85 | 0.61/0.67 |
| 127 | `cfg_97c5` | 6 | 0.93 | 0.86/0.91 | 0.56/0.70 |
| 128 | `cfg_371d` | 5 | 0.83 | 0.92/0.93 | 0.81/0.87 |
| 129 | `cfg_37b5` | 4 | 0.92 | 0.95/0.99 | 0.77/0.91 |
| 130 | `cfg_3846` | 1 | n/a | n/a/n/a | n/a/n/a |
| 131 | `cfg_81a6` | 4 | 0.87 | 0.86/0.91 | 0.62/0.72 |
| 132 | `cfg_e47a` | 4 | 0.92 | 0.93/0.93 | 0.82/0.83 |
| 133 | `cfg_9010` | 4 | 0.89 | 0.72/0.75 | 0.49/0.64 |
| 134 | `cfg_3bfc` | 3 | 0.89 | 0.77/0.85 | 0.70/0.78 |
| 135 | `cfg_3ccf` | 5 | 0.86 | 0.86/0.92 | 0.63/0.79 |
| 136 | `cfg_9153` | 11 | 0.83 | 0.65/0.73 | 0.36/0.57 |
| 137 | `cfg_8ca1` | 5 | 0.90 | 0.89/0.95 | 0.75/0.86 |
| 138 | `cfg_4879` | 4 | 0.81 | 0.55/0.58 | 0.49/0.52 |
| 139 | `cfg_8867` | 3 | 0.82 | 0.70/0.82 | 0.59/0.65 |
| 140 | `cfg_4098` | 3 | 0.83 | 0.90/0.91 | 0.77/0.79 |
| 141 | `cfg_e611` | 6 | 0.85 | 0.71/0.76 | 0.55/0.67 |
| 142 | `cfg_e0e5` | 3 | 0.88 | 0.90/0.93 | 0.66/0.75 |
| 143 | `cfg_6362` | 5 | 0.86 | 0.88/0.94 | 0.63/0.81 |
| 144 | `cfg_edda` | 2 | 0.89 | 0.89/0.89 | 0.69/0.69 |
| 145 | `cfg_981a` | 3 | 0.91 | 0.79/0.82 | 0.76/0.78 |
| 146 | `cfg_8680` | 7 | 0.80 | 0.52/0.79 | 0.29/0.58 |
| 147 | `cfg_4586` | 3 | 0.88 | 0.88/0.93 | 0.71/0.85 |
| 148 | `cfg_52e7` | 7 | 0.88 | 0.85/0.90 | 0.74/0.83 |
| 149 | `cfg_50ce` | 2 | 0.87 | 0.78/0.78 | 0.63/0.63 |
| 150 | `cfg_47c8` | 2 | 0.96 | 0.95/0.95 | 0.85/0.85 |
| 151 | `cfg_fd51` | 4 | 0.85 | 0.80/0.86 | 0.66/0.76 |
| 152 | `cfg_4861` | 1 | n/a | n/a/n/a | n/a/n/a |
| 153 | `cfg_5325` | 4 | 0.84 | 0.93/0.96 | 0.75/0.80 |
| 154 | `cfg_75be` | 2 | 0.92 | 0.93/0.93 | 0.74/0.74 |
| 155 | `cfg_a85b` | 4 | 0.90 | 0.93/0.94 | 0.70/0.74 |
| 156 | `cfg_a3db` | 5 | 0.92 | 0.77/0.96 | 0.65/0.81 |
| 157 | `cfg_d40e` | 3 | 0.83 | 0.63/0.81 | 0.78/0.88 |
| 158 | `cfg_528e` | 3 | 0.87 | 0.81/0.86 | 0.69/0.72 |
| 159 | `cfg_5319` | 1 | n/a | n/a/n/a | n/a/n/a |
| 160 | `cfg_5351` | 2 | 0.93 | 0.91/0.91 | 0.80/0.80 |
| 161 | `cfg_53b4` | 2 | 0.96 | 0.97/0.97 | 0.92/0.92 |
| 162 | `cfg_55d6` | 1 | n/a | n/a/n/a | n/a/n/a |
| 163 | `cfg_567a` | 1 | n/a | n/a/n/a | n/a/n/a |
| 164 | `cfg_5704` | 1 | n/a | n/a/n/a | n/a/n/a |
| 165 | `cfg_5734` | 2 | 0.86 | 0.72/0.72 | 0.52/0.52 |
| 166 | `cfg_f0e2` | 2 | 0.90 | 0.94/0.94 | 0.75/0.75 |
| 167 | `cfg_795f` | 2 | 0.93 | 0.83/0.83 | 0.61/0.61 |
| 168 | `cfg_90fa` | 3 | 0.90 | 0.72/0.85 | 0.73/0.85 |
| 169 | `cfg_9b95` | 2 | 0.83 | 0.47/0.47 | 0.25/0.25 |
| 170 | `cfg_5ef7` | 2 | 0.82 | 0.78/0.78 | 0.54/0.54 |
| 171 | `cfg_cd81` | 5 | 0.91 | 0.92/0.94 | 0.66/0.77 |
| 172 | `cfg_da21` | 3 | 0.82 | 0.82/0.86 | 0.51/0.60 |
| 173 | `cfg_60d4` | 2 | 0.89 | 0.93/0.93 | 0.76/0.76 |
| 174 | `cfg_611d` | 2 | 0.81 | 0.83/0.83 | 0.78/0.78 |
| 175 | `cfg_d091` | 5 | 0.90 | 0.85/0.89 | 0.84/0.88 |
| 176 | `cfg_bc17` | 8 | 0.88 | 0.85/0.91 | 0.54/0.67 |
| 177 | `cfg_649e` | 2 | 0.84 | 0.79/0.79 | 0.69/0.69 |
| 178 | `cfg_6596` | 2 | 0.94 | 0.94/0.94 | 0.84/0.84 |
| 179 | `cfg_c93f` | 9 | 0.81 | 0.70/0.74 | 0.51/0.61 |
| 180 | `cfg_83b0` | 4 | 0.94 | 0.91/0.91 | 0.57/0.58 |
| 181 | `cfg_66c4` | 1 | n/a | n/a/n/a | n/a/n/a |
| 182 | `cfg_880b` | 2 | 0.91 | 0.90/0.90 | 0.75/0.75 |
| 183 | `cfg_cc7d` | 5 | 0.80 | 0.62/0.75 | 0.35/0.44 |
| 184 | `cfg_6830` | 2 | 0.94 | 0.87/0.87 | 0.70/0.70 |
| 185 | `cfg_99d8` | 3 | 0.88 | 0.90/0.93 | 0.82/0.85 |
| 186 | `cfg_f6e1` | 2 | 0.96 | 0.94/0.94 | 0.80/0.80 |
| 187 | `cfg_69ae` | 2 | 0.99 | 0.99/0.99 | 0.97/0.97 |
| 188 | `cfg_aefa` | 2 | 0.95 | 0.92/0.92 | 0.80/0.80 |
| 189 | `cfg_72bd` | 1 | n/a | n/a/n/a | n/a/n/a |
| 190 | `cfg_b4b3` | 2 | 0.99 | 0.99/0.99 | 0.91/0.91 |
| 191 | `cfg_75ce` | 2 | 0.93 | 0.90/0.90 | 0.70/0.70 |
| 192 | `cfg_780e` | 1 | n/a | n/a/n/a | n/a/n/a |
| 193 | `cfg_78d4` | 1 | n/a | n/a/n/a | n/a/n/a |
| 194 | `cfg_fe8b` | 2 | 0.81 | 0.67/0.67 | 0.46/0.46 |
| 195 | `cfg_79eb` | 2 | 0.87 | 0.89/0.89 | 0.75/0.75 |
| 196 | `cfg_7b7f` | 1 | n/a | n/a/n/a | n/a/n/a |
| 197 | `cfg_8591` | 1 | n/a | n/a/n/a | n/a/n/a |
| 198 | `cfg_868d` | 3 | 0.87 | 0.74/0.85 | 0.55/0.70 |
| 199 | `cfg_d296` | 3 | 0.96 | 0.97/0.98 | 0.89/0.94 |
| 200 | `cfg_899c` | 2 | 0.99 | 1.00/1.00 | 0.96/0.96 |
| 201 | `cfg_f619` | 6 | 0.85 | 0.87/0.95 | 0.67/0.82 |
| 202 | `cfg_d9ee` | 4 | 0.84 | 0.84/0.91 | 0.51/0.83 |
| 203 | `cfg_c252` | 3 | 0.84 | 0.84/0.84 | 0.62/0.62 |
| 204 | `cfg_df9f` | 4 | 0.82 | 0.86/0.89 | 0.76/0.79 |
| 205 | `cfg_b7a9` | 2 | 0.83 | 0.77/0.77 | 0.74/0.74 |
| 206 | `cfg_9482` | 1 | n/a | n/a/n/a | n/a/n/a |
| 207 | `cfg_952b` | 3 | 0.89 | 0.93/0.95 | 0.87/0.87 |
| 208 | `cfg_fca8` | 2 | 0.88 | 0.89/0.89 | 0.76/0.76 |
| 209 | `cfg_bbb9` | 2 | 0.85 | 0.85/0.85 | 0.77/0.77 |
| 210 | `cfg_e2d7` | 2 | 0.90 | 0.85/0.85 | 0.66/0.66 |
| 211 | `cfg_a4a8` | 1 | n/a | n/a/n/a | n/a/n/a |
| 212 | `cfg_a5de` | 2 | 0.90 | 0.71/0.71 | 0.60/0.60 |
| 213 | `cfg_a797` | 2 | 0.91 | 0.95/0.95 | 0.74/0.74 |
| 214 | `cfg_a7e6` | 4 | 0.90 | 0.91/0.93 | 0.74/0.82 |
| 215 | `cfg_a835` | 1 | n/a | n/a/n/a | n/a/n/a |
| 216 | `cfg_cc69` | 3 | 0.86 | 0.67/0.68 | 0.43/0.43 |
| 217 | `cfg_b6b2` | 1 | n/a | n/a/n/a | n/a/n/a |
| 218 | `cfg_eee7` | 2 | 0.84 | 0.42/0.42 | 0.48/0.48 |
| 219 | `cfg_b877` | 3 | 0.89 | 0.86/0.92 | 0.69/0.84 |
| 220 | `cfg_bb30` | 3 | 0.83 | 0.85/0.90 | 0.61/0.70 |
| 221 | `cfg_c486` | 1 | n/a | n/a/n/a | n/a/n/a |
| 222 | `cfg_d02c` | 1 | n/a | n/a/n/a | n/a/n/a |
| 223 | `cfg_d36f` | 1 | n/a | n/a/n/a | n/a/n/a |
| 224 | `cfg_fc25` | 3 | 0.90 | 0.85/0.89 | 0.64/0.72 |
| 225 | `cfg_d70a` | 1 | n/a | n/a/n/a | n/a/n/a |
| 226 | `cfg_d7ab` | 1 | n/a | n/a/n/a | n/a/n/a |
| 227 | `cfg_e1ee` | 1 | n/a | n/a/n/a | n/a/n/a |
| 228 | `cfg_e57e` | 3 | 0.90 | 0.88/0.89 | 0.75/0.75 |
| 229 | `cfg_e5ed` | 2 | 0.87 | 0.73/0.73 | 0.60/0.60 |
| 230 | `cfg_e88b` | 1 | n/a | n/a/n/a | n/a/n/a |
| 231 | `cfg_e8c5` | 2 | 0.89 | 0.90/0.90 | 0.80/0.80 |
| 232 | `cfg_e910` | 1 | n/a | n/a/n/a | n/a/n/a |
| 233 | `cfg_ec85` | 1 | n/a | n/a/n/a | n/a/n/a |
| 234 | `cfg_ed91` | 1 | n/a | n/a/n/a | n/a/n/a |
| 235 | `cfg_f65f` | 1 | n/a | n/a/n/a | n/a/n/a |
| 236 | `cfg_f791` | 1 | n/a | n/a/n/a | n/a/n/a |
| 237 | `cfg_ff5f` | 2 | 0.97 | 0.97/0.97 | 0.88/0.88 |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 6.873e-04 over 15552 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 594.0, participation ratio 23.0, 95%-variance components 146 (rank bound T = 1259); raw grid 15552; raw + known prior 181620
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
