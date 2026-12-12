# Screening funnel -- va_es_v2 (development stages only)

- Code: `623fe98e69ec` (dirty working tree: True, diff sha256 `91b4c7db1c1a`)
- Config: `configs/funnel/va_funnel_es_v2.yaml` sha256 `f80d68603463b894`; seed 2026121104
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'NQ': '2026-10-16', 'ES': '2026-10-16'}
- Frozen manifest sha256: `43b4c96b9fd044f0` (81 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- Value-area v1 (5,184 configs) was scored on ES 2023-2024 and those results shaped this v2 grid. No config of this value-area engine has been scored on ES futures. ES 2023-2024 gated many other families (mean reversion, Bollinger fades and breakouts, the BB-inside-KC squeeze, noise band, Donchian, MA crossover, Fibonacci and more) and the researcher has read those results. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No metrics of this value-area engine have been computed on ES 2025+. Other families were scored there, so the researcher has seen how that period treated intraday trading.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 15552 | 15552 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 15552 | 15552 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 15552 | 7194 | 8358 | 0 |  | 0 | 46.26 | 46.26 |  |
| 3 performance & risk | hard_gate | 7194 | 125 | 7069 | 0 |  | 0 | 0.80 | 1.74 |  |
| 4 parameter stability | hard_gate | 125 | 125 | 0 | 0 |  | 0 | 0.80 | 100.00 |  |
| 5 time stability | hard_gate | 125 | 121 | 4 | 0 |  | 123 | 0.78 | 96.80 |  |
| 6 deduplication | dedup | 121 | 81 |  |  | 40 |  | 0.52 | 66.94 | best 2 per cluster |
| 7 execution stress | hard_gate | 81 | 81 | 0 | 0 |  | 0 | 0.52 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 81 |  |  |  |  |  |  |  | diagnostic only: unverified: 81 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 8358 |
| s2:hard_reject:years_with_>=10_trades | 3618 |
| s3:hard_reject:net_return | 3502 |
| s3:hard_reject:sharpe | 7069 |
| s5:hard_reject:profitable_years | 4 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | target/invalidate/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | NQ dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_b7ae` | timeframe=1min, profile=tpo, va=0.8, accept=30m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 81/0/33/22 | 136 | 21.6% | 4.0% | 1.59 | -2.1% | 272 | 2.63 | 3.9% | 61.9 | 4/4 | 1.00 | 1.06 | 0.53 | 4 | 10.5% | 0.51 | 0.39 | 20.3% | 19.3% | 20.9% | 19.3%/17.1% | 10.2 (interpolated) | pass | 0.876 (unverified) | 0.23 |
| 2 | `cfg_8109` | timeframe=1min, profile=tpo, va=0.8, accept=30m, window=120, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 62/0/20/22 | 104 | 17.7% | 3.3% | 1.41 | -2.2% | 209 | 2.66 | 3.0% | 47.5 | 4/4 | 1.00 | 0.99 | 0.43 | 5 | 7.9% | 0.55 | 0.47 | 17.2% | 16.4% | 17.3% | 16.0%/13.3% | 10.8 (interpolated) | pass | 0.747 (unverified) | 0.33 |
| 3 | `cfg_f92d` | timeframe=1min, profile=vol, va=0.7, accept=30m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 78/0/42/12 | 132 | 13.1% | 2.5% | 1.26 | -2.0% | 275 | 2.22 | 3.6% | 60.0 | 5/5 | 1.00 | 0.93 | 0.32 | 4 | 6.2% | 0.51 | 0.56 | 11.9% | 10.9% | 11.4% | 12.1%/9.7% | 6.8 (interpolated) | pass | 0.598 (unverified) | 0.04 |
| 4 | `cfg_1a63` | timeframe=1min, profile=tpo, va=0.7, accept=30m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 96/0/25/31 | 152 | 14.2% | 2.7% | 1.17 | -2.4% | 418 | 1.88 | 3.3% | 69.4 | 5/5 | 1.00 | 0.93 | 0.24 | 4 | 6.4% | 0.55 | 0.51 | 12.0% | 10.7% | 11.6% | 11.8%/9.2% | 6.2 (interpolated) | pass | 0.499 (unverified) | 0.39 |
| 5 | `cfg_e198` | timeframe=1min, profile=tpo, va=0.7, accept=30m, window=120, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 74/0/11/27 | 112 | 12.9% | 2.5% | 1.16 | -2.0% | 511 | 2.08 | 2.4% | 50.7 | 5/5 | 1.00 | 0.91 | 0.26 | 3 | 5.1% | 0.60 | 0.56 | 11.7% | 10.7% | 11.1% | 11.6%/9.2% | 7.5 (interpolated) | pass | 0.489 (unverified) | 0.38 |
| 6 | `cfg_2a14` | timeframe=1min, profile=vol, va=0.7, accept=30m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=far | 74/0/27/31 | 132 | 11.7% | 2.2% | 1.12 | -1.5% | 271 | 1.99 | 3.1% | 60.1 | 5/5 | 1.00 | 0.91 | 0.21 | 5 | 5.2% | 0.54 | 0.62 | 10.8% | 9.7% | 10.2% | 10.8%/8.6% | 6.3 (interpolated) | pass | 0.437 (unverified) | 0.15 |
| 7 | `cfg_04df` | timeframe=1min, profile=range, va=0.5, accept=60m, window=270, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=near | 0/11/37/66 | 114 | 20.4% | 3.8% | 1.04 | -2.3% | 309 | 2.26 | 3.2% | 53.0 | 3/3 | 1.00 | 0.85 | 0.19 | 4 | 13.0% | 0.33 | 0.73 | 19.2% | 17.6% | 13.2% | 17.5%/13.6% | 11.4 (interpolated) | pass | 0.330 (unverified) | 0.42 |
| 8 | `cfg_16e5` | timeframe=1min, profile=range, va=0.5, accept=60m, window=270, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=near | 0/0/67/47 | 114 | 24.7% | 4.5% | 1.14 | -2.7% | 309 | 2.17 | 4.8% | 53.1 | 3/3 | 1.00 | 0.50 | 0.64 | 4 | 15.4% | 0.37 | 0.61 | 23.7% | 22.8% | 24.3% | 22.5%/18.5% | 12.8 (interpolated) | pass | 0.457 (unverified) | 0.33 |
| 9 | `cfg_40bd` | timeframe=1min, profile=range, va=0.5, accept=30m, window=270, side=both, target=eod, stop=va1.0, invalidate=off, open_dist=near | 0/0/71/65 | 136 | 22.9% | 4.2% | 1.04 | -6.6% | 684 | 1.85 | 5.9% | 62.0 | 4/4 | 1.00 | 0.55 | 0.49 | 4 | 11.0% | 0.52 | 0.57 | 21.2% | 19.8% | 23.4% | 20.2%/16.3% | 10.3 (interpolated) | pass | 0.362 (unverified) | 0.20 |
| 10 | `cfg_d754` | timeframe=1min, profile=range, va=0.5, accept=60m, window=270, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=near | 57/0/21/36 | 114 | 14.0% | 2.7% | 1.08 | -1.7% | 309 | 1.89 | 2.8% | 52.5 | 3/3 | 1.00 | 0.55 | 0.54 | 5 | 4.8% | 0.63 | 0.55 | 13.4% | 12.0% | 13.5% | 12.4%/9.5% | 7.6 (interpolated) | pass | 0.407 (unverified) | -0.01 |
| 11 | `cfg_6657` | timeframe=1min, profile=tpo, va=0.8, accept=60m, window=270, side=short, target=far, stop=va1.0, invalidate=off, open_dist=any | 69/0/32/21 | 122 | 11.8% | 2.3% | 1.05 | -2.5% | 237 | 1.84 | 3.4% | 55.4 | 3/3 | 1.00 | 0.50 | 0.55 | 5 | 5.7% | 0.52 | 0.44 | 10.4% | 9.3% | 11.7% | 10.3%/7.9% | 6.5 (interpolated) | pass | 0.396 (unverified) | -0.19 |
| 12 | `cfg_f106` | timeframe=1min, profile=tpo, va=0.8, accept=60m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 70/0/31/21 | 122 | 12.4% | 2.4% | 1.07 | -3.0% | 234 | 1.91 | 3.3% | 55.3 | 3/3 | 1.00 | 0.97 | 0.11 | 5 | 5.3% | 0.57 | 0.42 | 11.2% | 9.4% | 12.8% | 10.7%/8.5% | 6.8 (interpolated) | pass | 0.422 (unverified) | -0.07 |
| 13 | `cfg_2476` | timeframe=1min, profile=range, va=0.5, accept=30m, window=270, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=near | 0/0/41/95 | 136 | 19.1% | 3.6% | 1.00 | -4.6% | 378 | 1.95 | 3.6% | 62.5 | 4/4 | 1.00 | 0.66 | 0.35 | 4 | 11.6% | 0.39 | 0.69 | 17.3% | 16.2% | 19.1% | 17.2%/13.3% | 9.1 (interpolated) | pass | 0.304 (unverified) | 0.08 |
| 14 | `cfg_58ca` | timeframe=1min, profile=tpo, va=0.6, accept=30m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 109/0/16/37 | 162 | 9.8% | 1.9% | 0.93 | -1.9% | 454 | 1.64 | 2.7% | 73.7 | 5/5 | 1.00 | 0.50 | 0.43 | 4 | 5.0% | 0.49 | 0.66 | 8.5% | 7.1% | 9.3% | 9.1%/6.9% | 4.7 (interpolated) | pass | 0.271 (unverified) | 0.19 |
| 15 | `cfg_ca37` | timeframe=1min, profile=range, va=0.5, accept=30m, window=270, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=near | 67/0/16/53 | 136 | 12.9% | 2.5% | 0.90 | -4.2% | 367 | 1.60 | 3.2% | 62.0 | 4/4 | 0.75 | 0.53 | 0.36 | 4 | 8.2% | 0.37 | 0.59 | 11.8% | 10.4% | 13.8% | 12.0%/8.5% | 6.7 (interpolated) | pass | 0.258 (unverified) | -0.22 |
| 16 | `cfg_c48b` | timeframe=1min, profile=tpo, va=0.8, accept=15m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 83/0/37/43 | 163 | 16.6% | 3.1% | 0.94 | -4.7% | 526 | 1.69 | 4.6% | 74.4 | 3/3 | 1.00 | 0.81 | 0.14 | 5 | 7.6% | 0.54 | 0.60 | 14.8% | 13.9% | 16.5% | 14.9%/12.3% | 6.8 (interpolated) | pass | 0.313 (unverified) | -0.03 |
| 17 | `cfg_52f0` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=270, side=short, target=far, stop=va1.0, invalidate=off, open_dist=far | 68/0/9/23 | 100 | 8.8% | 1.7% | 0.90 | -1.9% | 526 | 1.88 | 1.6% | 45.6 | 4/4 | 1.00 | 1.00 | -0.10 | 3 | 4.3% | 0.49 | 0.72 | 7.8% | 7.0% | 7.5% | 7.8%/5.7% | 6.3 (interpolated) | pass | 0.270 (unverified) | 0.18 |
| 18 | `cfg_914e` | timeframe=1min, profile=tpo, va=0.8, accept=15m, window=270, side=short, target=far, stop=va1.0, invalidate=off, open_dist=any | 82/0/40/41 | 163 | 15.3% | 2.9% | 0.92 | -3.6% | 533 | 1.60 | 5.0% | 74.5 | 3/3 | 1.00 | 0.76 | 0.16 | 4 | 7.3% | 0.52 | 0.65 | 13.4% | 11.7% | 13.3% | 13.4%/10.4% | 6.3 (interpolated) | pass | 0.272 (unverified) | -0.02 |
| 19 | `cfg_f8f4` | timeframe=1min, profile=tpo, va=0.6, accept=60m, window=120, side=both, target=beyond, stop=va0.5, invalidate=off, open_dist=far | 41/0/4/57 | 102 | 6.6% | 1.3% | 0.85 | -2.0% | 406 | 1.72 | 1.4% | 46.8 | 4/4 | 1.00 | 0.54 | 0.31 | 3 | 2.1% | 0.68 | 0.75 | 5.5% | 4.6% | 6.1% | 5.7%/3.9% | 4.7 (interpolated) | pass | 0.207 (unverified) | 0.29 |
| 20 | `cfg_8441` | timeframe=1min, profile=vol, va=0.7, accept=60m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 66/0/37/8 | 111 | 8.2% | 1.6% | 1.10 | -1.7% | 347 | 1.92 | 3.0% | 50.9 | 4/4 | 1.00 | 0.75 | 0.35 | 3 | 4.6% | 0.44 | 0.52 | 7.1% | 6.3% | 8.0% | 7.5%/6.4% | 5.4 (interpolated) | pass | 0.430 (unverified) | -0.47 |
| 21 | `cfg_62ab` | timeframe=1min, profile=range, va=0.5, accept=60m, window=270, side=both, target=beyond, stop=va0.5, invalidate=on, open_dist=near | 46/10/5/53 | 114 | 8.3% | 1.6% | 0.85 | -1.2% | 309 | 1.65 | 1.5% | 52.4 | 3/3 | 1.00 | 0.95 | -0.09 | 4 | 4.0% | 0.51 | 0.74 | 7.5% | 6.4% | 6.0% | 7.1%/5.3% | 5.4 (interpolated) | pass | 0.201 (unverified) | -0.10 |
| 22 | `cfg_9889` | timeframe=1min, profile=range, va=0.5, accept=60m, window=270, side=both, target=beyond, stop=va0.5, invalidate=off, open_dist=near | 46/0/8/60 | 114 | 9.1% | 1.8% | 0.91 | -1.3% | 187 | 1.69 | 1.6% | 52.4 | 3/3 | 1.00 | 0.94 | -0.03 | 5 | 5.0% | 0.44 | 0.67 | 7.9% | 7.0% | 9.1% | 8.3%/6.3% | 5.6 (interpolated) | pass | 0.247 (unverified) | -0.22 |
| 23 | `cfg_dba8` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, side=both, target=far, stop=va1.0, invalidate=on, open_dist=far | 65/35/0/12 | 112 | 6.7% | 1.3% | 0.84 | -1.9% | 256 | 1.73 | 1.1% | 51.0 | 5/5 | 1.00 | 0.59 | 0.25 | 3 | 3.3% | 0.49 | 0.78 | 5.9% | 4.9% | 6.5% | 6.3%/4.6% | 4.5 (interpolated) | pass | 0.205 (unverified) | 0.99 |
| 24 | `cfg_03a9` | timeframe=1min, profile=tpo, va=0.7, accept=30m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 100/0/38/17 | 155 | 9.3% | 1.8% | 0.86 | -2.3% | 289 | 1.58 | 3.8% | 71.1 | 5/5 | 1.00 | 0.65 | 0.21 | 4 | 4.6% | 0.49 | 0.63 | 8.0% | 6.6% | 8.1% | 8.3%/6.6% | 4.5 (interpolated) | pass | 0.241 (unverified) | 0.48 |
| 25 | `cfg_e62c` | timeframe=1min, profile=tpo, va=0.5, accept=30m, window=120, side=short, target=beyond, stop=va1.0, invalidate=on, open_dist=any | 53/27/1/35 | 116 | 10.0% | 1.9% | 0.89 | -3.7% | 339 | 1.79 | 1.3% | 52.6 | 4/4 | 1.00 | 0.51 | 0.39 | 3 | 4.3% | 0.57 | 0.81 | 8.9% | 7.8% | 7.6% | 9.0%/6.7% | 5.9 (interpolated) | pass | 0.226 (unverified) | 0.47 |
| 26 | `cfg_6210` | timeframe=1min, profile=tpo, va=0.6, accept=30m, window=120, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 97/0/15/17 | 129 | 9.7% | 1.9% | 1.02 | -2.8% | 288 | 1.87 | 2.6% | 59.2 | 5/5 | 0.80 | 0.51 | 0.50 | 3 | 2.3% | 0.75 | 0.56 | 8.5% | 6.9% | 9.6% | 8.5%/7.0% | 5.0 (interpolated) | pass | 0.362 (unverified) | 0.42 |
| 27 | `cfg_fca1` | timeframe=1min, profile=tpo, va=0.8, accept=30m, window=270, side=short, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 40/0/23/73 | 136 | 12.8% | 2.4% | 0.86 | -6.4% | 856 | 1.62 | 3.5% | 61.7 | 4/4 | 1.00 | 0.45 | 0.41 | 3 | 0.9% | 0.93 | 0.68 | 11.6% | 10.6% | 13.9% | 11.8%/9.4% | 6.7 (interpolated) | pass | 0.214 (unverified) | 0.09 |
| 28 | `cfg_210b` | timeframe=1min, profile=vol, va=0.7, accept=60m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=far | 62/0/26/23 | 111 | 6.8% | 1.3% | 0.93 | -1.7% | 416 | 1.71 | 2.6% | 50.7 | 4/4 | 1.00 | 0.71 | 0.22 | 3 | 3.3% | 0.51 | 0.64 | 5.8% | 5.0% | 7.6% | 6.1%/5.2% | 4.8 (interpolated) | pass | 0.272 (unverified) | -0.18 |
| 29 | `cfg_80d8` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 76/0/12/28 | 116 | 12.2% | 2.3% | 1.01 | -2.4% | 304 | 1.87 | 2.7% | 52.7 | 5/5 | 1.00 | 0.58 | 0.42 | 3 | 5.0% | 0.56 | 0.68 | 11.4% | 9.8% | 10.4% | 10.7%/8.5% | 6.9 (interpolated) | pass | 0.333 (unverified) | 0.57 |
| 30 | `cfg_26d8` | timeframe=1min, profile=tpo, va=0.8, accept=30m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 60/0/36/10 | 106 | 6.9% | 1.3% | 0.84 | -1.8% | 454 | 1.69 | 3.1% | 48.3 | 4/4 | 1.00 | 0.47 | 0.36 | 3 | 3.6% | 0.48 | 0.77 | 6.0% | 5.1% | 6.4% | 6.5%/4.9% | 5.0 (interpolated) | pass | 0.196 (unverified) | -0.05 |
| 31 | `cfg_2b54` | timeframe=1min, profile=tpo, va=0.6, accept=30m, window=120, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 79/0/6/34 | 119 | 8.9% | 1.7% | 0.91 | -2.0% | 385 | 1.75 | 1.9% | 54.0 | 5/5 | 1.00 | 0.55 | 0.36 | 3 | 4.1% | 0.54 | 0.73 | 7.8% | 6.9% | 8.6% | 8.4%/6.8% | 5.4 (interpolated) | pass | 0.249 (unverified) | 0.26 |
| 32 | `cfg_377f` | timeframe=1min, profile=range, va=0.5, accept=30m, window=270, side=both, target=beyond, stop=ext, invalidate=off, open_dist=near | 68/0/15/53 | 136 | 11.3% | 2.2% | 0.79 | -4.0% | 322 | 1.49 | 3.2% | 62.0 | 4/4 | 0.75 | 0.53 | 0.26 | 4 | 7.3% | 0.34 | 0.67 | 10.2% | 8.8% | 12.5% | 10.3%/7.7% | 6.0 (interpolated) | pass | 0.184 (unverified) | -0.02 |
| 33 | `cfg_870f` | timeframe=1min, profile=tpo, va=0.6, accept=30m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 142/0/29/21 | 192 | 12.0% | 2.3% | 1.14 | -2.7% | 263 | 1.76 | 3.8% | 88.0 | 5/5 | 0.80 | 0.68 | 0.46 | 3 | 4.0% | 0.65 | 0.46 | 10.1% | 8.2% | 11.5% | 10.7%/9.0% | 4.3 (interpolated) | pass | 0.469 (unverified) | 0.26 |
| 34 | `cfg_1cd1` | timeframe=1min, profile=range, va=0.5, accept=30m, window=270, side=both, target=beyond, stop=ext, invalidate=on, open_dist=near | 60/53/6/17 | 136 | 9.9% | 1.9% | 0.84 | -3.9% | 367 | 1.55 | 2.0% | 62.2 | 4/4 | 0.75 | 0.63 | 0.21 | 4 | 5.3% | 0.45 | 0.67 | 8.6% | 7.4% | 10.4% | 9.2%/7.2% | 5.2 (interpolated) | pass | 0.209 (unverified) | -0.13 |
| 35 | `cfg_76fb` | timeframe=1min, profile=tpo, va=0.7, accept=60m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 83/0/30/13 | 126 | 7.4% | 1.4% | 0.91 | -1.9% | 235 | 1.68 | 2.9% | 58.0 | 4/4 | 1.00 | 0.73 | 0.18 | 3 | 3.0% | 0.60 | 0.62 | 6.1% | 5.0% | 6.9% | 6.9%/5.4% | 4.3 (interpolated) | pass | 0.271 (unverified) | -0.08 |
| 36 | `cfg_03a8` | timeframe=1min, profile=vol, va=0.5, accept=15m, window=270, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=far | 0/0/33/87 | 120 | 13.8% | 2.6% | 0.96 | -4.1% | 289 | 1.95 | 2.9% | 54.8 | 3/3 | 1.00 | 0.56 | 0.40 | 3 | 5.7% | 0.59 | 0.72 | 12.8% | 11.8% | 12.7% | 12.5%/10.1% | 7.7 (interpolated) | pass | 0.270 (unverified) | 0.35 |
| 37 | `cfg_c931` | timeframe=1min, profile=tpo, va=0.8, accept=30m, window=270, side=short, target=beyond, stop=ext, invalidate=off, open_dist=any | 51/0/55/30 | 136 | 16.2% | 3.1% | 0.91 | -7.5% | 537 | 1.73 | 5.3% | 61.3 | 4/4 | 1.00 | 0.58 | 0.32 | 3 | 3.5% | 0.79 | 0.58 | 14.9% | 13.8% | 15.6% | 14.4%/10.8% | 8.0 (interpolated) | pass | 0.281 (unverified) | 0.02 |
| 38 | `cfg_af7f` | timeframe=1min, profile=tpo, va=0.6, accept=60m, window=120, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=far | 0/0/32/70 | 102 | 9.3% | 1.8% | 0.81 | -2.4% | 320 | 1.82 | 2.9% | 46.7 | 4/4 | 1.00 | 0.64 | 0.17 | 3 | 3.3% | 0.64 | 0.92 | 8.2% | 7.4% | 9.2% | 8.2%/6.2% | 6.2 (interpolated) | pass | 0.157 (unverified) | 0.43 |
| 39 | `cfg_93c9` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, side=both, target=far, stop=ext, invalidate=on, open_dist=far | 66/43/0/3 | 112 | 6.7% | 1.3% | 0.84 | -1.9% | 256 | 1.73 | 1.2% | 51.0 | 5/5 | 1.00 | 0.58 | 0.26 | 3 | 3.4% | 0.48 | 0.78 | 5.7% | 4.8% | 6.4% | 6.4%/4.6% | 4.4 (interpolated) | pass | 0.206 (unverified) | 1.05 |
| 40 | `cfg_7548` | timeframe=1min, profile=range, va=0.5, accept=30m, window=270, side=both, target=beyond, stop=va1.0, invalidate=on, open_dist=near | 59/51/5/21 | 136 | 9.6% | 1.8% | 0.81 | -4.6% | 377 | 1.53 | 1.9% | 61.9 | 4/4 | 0.75 | 0.56 | 0.25 | 4 | 5.0% | 0.47 | 0.69 | 8.3% | 7.0% | 10.1% | 8.6%/6.3% | 5.0 (interpolated) | pass | 0.194 (unverified) | -0.22 |
| 41 | `cfg_ed2c` | timeframe=1min, profile=tpo, va=0.8, accept=60m, window=120, side=both, target=far, stop=va0.5, invalidate=on, open_dist=any | 87/39/6/49 | 181 | 9.1% | 1.8% | 0.78 | -3.1% | 414 | 1.44 | 2.6% | 82.8 | 3/3 | 1.00 | 0.50 | 0.28 | 3 | 2.2% | 0.76 | 0.65 | 7.3% | 6.0% | 9.3% | 8.0%/6.0% | 3.9 (interpolated) | pass | 0.175 (unverified) | 0.45 |
| 42 | `cfg_8f92` | timeframe=1min, profile=range, va=0.5, accept=60m, window=270, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/42/103 | 145 | 14.6% | 2.8% | 0.81 | -5.2% | 435 | 1.75 | 3.5% | 65.8 | 3/3 | 1.00 | 0.69 | 0.12 | 4 | 7.9% | 0.42 | 0.87 | 13.6% | 12.3% | 6.9% | 13.5%/10.2% | 6.7 (interpolated) | pass | 0.142 (unverified) | 0.52 |
| 43 | `cfg_c8e7` | timeframe=1min, profile=tpo, va=0.5, accept=30m, window=120, side=short, target=beyond, stop=ext, invalidate=off, open_dist=any | 69/0/10/37 | 116 | 11.9% | 2.3% | 0.95 | -3.4% | 302 | 1.80 | 2.5% | 52.7 | 4/4 | 1.00 | 0.61 | 0.34 | 4 | 5.3% | 0.55 | 0.71 | 10.8% | 9.7% | 11.3% | 11.1%/9.4% | 6.7 (interpolated) | pass | 0.285 (unverified) | 0.09 |
| 44 | `cfg_a0e1` | timeframe=1min, profile=tpo, va=0.6, accept=60m, window=120, side=both, target=far, stop=va0.5, invalidate=off, open_dist=far | 58/0/3/41 | 102 | 4.2% | 0.8% | 0.85 | -1.2% | 354 | 1.67 | 0.7% | 46.8 | 4/4 | 1.00 | 0.46 | 0.39 | 4 | 1.7% | 0.59 | 0.69 | 3.3% | 2.3% | 4.6% | 3.8%/2.9% | 3.4 (interpolated) | pass | 0.215 (unverified) | 0.44 |
| 45 | `cfg_8910` | timeframe=1min, profile=range, va=0.5, accept=60m, window=270, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/80/198 | 278 | 18.9% | 3.5% | 0.84 | -5.4% | 435 | 1.49 | 6.7% | 128.2 | 3/3 | 1.00 | 0.61 | 0.22 | 4 | 12.3% | 0.35 | 0.77 | 16.3% | 14.2% | 11.3% | 17.6%/13.4% | 4.8 (interpolated) | pass | 0.177 (unverified) | 0.51 |
| 46 | `cfg_ecc3` | timeframe=1min, profile=tpo, va=0.5, accept=60m, window=120, side=both, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 69/13/1/92 | 175 | 10.4% | 2.0% | 0.87 | -4.1% | 387 | 1.60 | 1.8% | 80.4 | 3/3 | 0.67 | 0.69 | 0.18 | 4 | 2.4% | 0.74 | 0.78 | 8.4% | 6.6% | 7.0% | 8.9%/6.7% | 4.4 (interpolated) | pass | 0.202 (unverified) | 0.09 |
| 47 | `cfg_bbbe` | timeframe=1min, profile=range, va=0.5, accept=60m, window=270, side=both, target=beyond, stop=ext, invalidate=off, open_dist=near | 57/0/23/34 | 114 | 11.6% | 2.2% | 0.89 | -1.9% | 222 | 1.64 | 3.0% | 52.4 | 3/3 | 1.00 | 0.64 | 0.24 | 5 | 2.9% | 0.73 | 0.66 | 10.7% | 9.1% | 11.7% | 10.0%/7.5% | 6.4 (interpolated) | pass | 0.237 (unverified) | -0.04 |
| 48 | `cfg_10f0` | timeframe=1min, profile=tpo, va=0.6, accept=60m, window=270, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/15/37/80 | 132 | 13.0% | 2.5% | 0.90 | -4.4% | 806 | 1.81 | 3.2% | 60.5 | 4/4 | 1.00 | 0.69 | 0.21 | 3 | 1.7% | 0.87 | 0.75 | 11.8% | 9.8% | 11.5% | 11.6%/8.2% | 6.7 (interpolated) | pass | 0.223 (unverified) | 0.50 |
| 49 | `cfg_a5ce` | timeframe=1min, profile=vol, va=0.8, accept=15m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=far | 49/0/38/19 | 106 | 7.5% | 1.5% | 0.82 | -2.0% | 476 | 1.69 | 3.2% | 48.7 | 3/3 | 1.00 | 0.93 | -0.11 | 4 | 3.7% | 0.51 | 0.83 | 6.4% | 5.5% | 7.3% | 7.0%/5.3% | 4.9 (interpolated) | pass | 0.170 (unverified) | -0.07 |
| 50 | `cfg_067e` | timeframe=1min, profile=tpo, va=0.5, accept=60m, window=120, side=both, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 70/0/2/103 | 175 | 10.9% | 2.1% | 0.88 | -4.8% | 349 | 1.59 | 1.9% | 80.2 | 3/3 | 0.67 | 0.69 | 0.19 | 4 | 2.3% | 0.76 | 0.73 | 9.3% | 7.7% | 8.0% | 10.1%/7.9% | 4.7 (interpolated) | pass | 0.217 (unverified) | 0.03 |
| 51 | `cfg_841a` | timeframe=1min, profile=tpo, va=0.6, accept=60m, window=120, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=far | 0/10/29/63 | 102 | 8.5% | 1.7% | 0.76 | -2.2% | 455 | 1.76 | 2.7% | 46.7 | 4/4 | 1.00 | 0.58 | 0.18 | 3 | 3.3% | 0.61 | 0.97 | 7.7% | 6.9% | 8.7% | 8.1%/5.7% | 5.9 (interpolated) | pass | 0.128 (unverified) | 0.31 |
| 52 | `cfg_2881` | timeframe=1min, profile=tpo, va=0.6, accept=60m, window=120, side=both, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 69/0/9/105 | 183 | 11.2% | 2.2% | 0.83 | -5.4% | 373 | 1.51 | 2.7% | 84.4 | 4/4 | 1.00 | 0.57 | 0.26 | 4 | 5.3% | 0.53 | 0.69 | 9.2% | 7.4% | 9.5% | 10.0%/7.4% | 4.5 (interpolated) | pass | 0.193 (unverified) | 0.25 |
| 53 | `cfg_f91c` | timeframe=1min, profile=tpo, va=0.7, accept=60m, window=270, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 82/0/21/23 | 126 | 8.4% | 1.6% | 0.97 | -1.5% | 281 | 1.70 | 2.7% | 57.4 | 4/4 | 1.00 | 0.81 | 0.16 | 5 | 4.5% | 0.46 | 0.60 | 7.2% | 6.2% | 8.4% | 7.4%/6.0% | 5.0 (interpolated) | pass | 0.310 (unverified) | -0.18 |
| 54 | `cfg_3de3` | timeframe=1min, profile=vol, va=0.6, accept=60m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 90/0/26/13 | 129 | 7.4% | 1.4% | 0.83 | -2.5% | 434 | 1.58 | 2.9% | 59.2 | 4/4 | 1.00 | 0.60 | 0.23 | 4 | 3.6% | 0.51 | 0.66 | 6.1% | 5.1% | 6.7% | 6.4%/4.9% | 4.4 (interpolated) | pass | 0.213 (unverified) | 0.36 |
| 55 | `cfg_3e1d` | timeframe=1min, profile=vol, va=0.7, accept=30m, window=270, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/44/48/64 | 156 | 13.9% | 2.6% | 0.77 | -6.8% | 806 | 1.57 | 4.2% | 70.9 | 5/5 | 1.00 | 0.54 | 0.23 | 3 | 1.9% | 0.86 | 0.83 | 11.9% | 10.8% | 12.1% | 13.6%/8.8% | 6.0 (interpolated) | pass | 0.150 (unverified) | 0.93 |
| 56 | `cfg_7bc9` | timeframe=1min, profile=vol, va=0.6, accept=15m, window=120, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/48/97 | 145 | 13.4% | 2.5% | 0.76 | -6.8% | 793 | 1.57 | 4.7% | 66.1 | 4/4 | 1.00 | 0.68 | 0.08 | 4 | 1.6% | 0.88 | 0.87 | 12.2% | 10.8% | 12.8% | 11.5%/8.1% | 6.3 (interpolated) | pass | 0.139 (unverified) | 0.63 |
| 57 | `cfg_2844` | timeframe=1min, profile=vol, va=0.6, accept=60m, window=270, side=both, target=far, stop=va1.0, invalidate=off, open_dist=far | 84/0/13/32 | 129 | 6.6% | 1.3% | 0.78 | -3.0% | 485 | 1.52 | 2.3% | 59.2 | 4/4 | 1.00 | 0.63 | 0.14 | 4 | 2.6% | 0.60 | 0.74 | 5.3% | 4.3% | 5.3% | 5.7%/4.6% | 4.1 (interpolated) | pass | 0.171 (unverified) | 0.84 |
| 58 | `cfg_179c` | timeframe=1min, profile=tpo, va=0.6, accept=60m, window=120, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=far | 54/0/10/38 | 102 | 7.4% | 1.4% | 0.76 | -3.5% | 289 | 1.59 | 2.5% | 46.6 | 4/4 | 1.00 | 0.32 | 0.44 | 3 | 1.8% | 0.75 | 0.67 | 6.2% | 5.3% | 5.3% | 6.4%/4.7% | 5.1 (interpolated) | pass | 0.191 (unverified) | 0.10 |
| 59 | `cfg_7b08` | timeframe=1min, profile=range, va=0.5, accept=30m, window=120, side=short, target=beyond, stop=ext, invalidate=off, open_dist=any | 76/0/21/40 | 137 | 11.6% | 2.2% | 0.82 | -2.4% | 301 | 1.55 | 3.4% | 62.6 | 4/4 | 1.00 | 0.31 | 0.51 | 4 | 5.2% | 0.52 | 0.70 | 9.9% | 8.8% | 11.3% | 9.8%/7.9% | 5.7 (interpolated) | pass | 0.204 (unverified) | 0.04 |
| 60 | `cfg_c639` | timeframe=1min, profile=tpo, va=0.6, accept=60m, window=270, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/41/91 | 132 | 11.9% | 2.3% | 0.83 | -5.0% | 806 | 1.70 | 3.4% | 60.5 | 4/4 | 1.00 | 0.66 | 0.17 | 3 | 1.0% | 0.92 | 0.82 | 10.0% | 8.8% | 10.8% | 10.7%/7.6% | 6.3 (interpolated) | pass | 0.171 (unverified) | 0.50 |
| 61 | `cfg_ab3e` | timeframe=1min, profile=tpo, va=0.5, accept=60m, window=120, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=far | 0/0/31/81 | 112 | 9.3% | 1.8% | 0.82 | -2.5% | 475 | 1.77 | 2.8% | 51.4 | 3/3 | 1.00 | 0.47 | 0.35 | 3 | 3.9% | 0.58 | 0.85 | 8.3% | 7.4% | 6.8% | 8.2%/6.2% | 5.8 (interpolated) | pass | 0.167 (unverified) | 0.04 |
| 62 | `cfg_0220` | timeframe=1min, profile=tpo, va=0.5, accept=60m, window=120, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/47/128 | 175 | 14.3% | 2.7% | 0.82 | -4.8% | 440 | 1.61 | 4.5% | 80.6 | 3/3 | 0.67 | 0.68 | 0.14 | 4 | 7.6% | 0.44 | 0.80 | 12.6% | 11.2% | 10.2% | 13.1%/9.6% | 5.6 (interpolated) | pass | 0.164 (unverified) | -0.23 |
| 63 | `cfg_7008` | timeframe=1min, profile=tpo, va=0.5, accept=60m, window=120, side=both, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/13/45/117 | 175 | 13.7% | 2.6% | 0.80 | -4.9% | 440 | 1.60 | 4.4% | 80.7 | 3/3 | 0.67 | 0.63 | 0.17 | 4 | 6.9% | 0.46 | 0.84 | 12.0% | 10.6% | 9.7% | 12.5%/8.4% | 5.5 (interpolated) | pass | 0.150 (unverified) | -0.17 |
| 64 | `cfg_7e5a` | timeframe=1min, profile=tpo, va=0.8, accept=2x30m, window=120, side=both, target=far, stop=va0.5, invalidate=on, open_dist=any | 62/22/4/35 | 123 | 6.7% | 1.3% | 0.75 | -1.8% | 337 | 1.52 | 1.7% | 55.9 | 4/4 | 1.00 | 0.50 | 0.26 | 3 | 1.0% | 0.83 | 0.83 | 5.8% | 4.7% | 5.8% | 6.1%/4.4% | 4.4 (interpolated) | pass | 0.141 (unverified) | 0.28 |
| 65 | `cfg_8df4` | timeframe=1min, profile=range, va=0.6, accept=2x30m, window=270, side=both, target=eod, stop=va0.5, invalidate=off, open_dist=near | 0/0/46/75 | 121 | 14.3% | 2.7% | 0.76 | -4.3% | 435 | 1.68 | 3.7% | 55.3 | 5/5 | 1.00 | 0.46 | 0.31 | 4 | 9.2% | 0.36 | 0.94 | 13.0% | 12.0% | 13.4% | 12.7%/9.1% | 8.1 (interpolated) | pass | 0.126 (unverified) | 0.74 |
| 66 | `cfg_7d47` | timeframe=1min, profile=tpo, va=0.8, accept=60m, window=120, side=both, target=far, stop=va0.5, invalidate=off, open_dist=any | 91/0/18/72 | 181 | 13.0% | 2.5% | 1.00 | -2.8% | 249 | 1.60 | 3.4% | 83.1 | 3/3 | 1.00 | 0.59 | 0.41 | 4 | 4.9% | 0.62 | 0.47 | 11.3% | 9.2% | 14.4% | 11.7%/8.9% | 5.1 (interpolated) | pass | 0.343 (unverified) | 0.25 |
| 67 | `cfg_ce3e` | timeframe=1min, profile=tpo, va=0.8, accept=2x30m, window=120, side=both, target=far, stop=va0.5, invalidate=off, open_dist=any | 63/0/12/48 | 123 | 8.1% | 1.6% | 0.84 | -1.9% | 225 | 1.58 | 2.2% | 56.3 | 4/4 | 1.00 | 0.50 | 0.34 | 3 | 2.5% | 0.68 | 0.69 | 7.1% | 5.9% | 8.3% | 7.4%/5.2% | 5.0 (interpolated) | pass | 0.202 (unverified) | 0.28 |
| 68 | `cfg_4876` | timeframe=1min, profile=tpo, va=0.8, accept=60m, window=120, side=both, target=far, stop=va0.5, invalidate=off, open_dist=near | 55/0/17/45 | 117 | 8.9% | 1.7% | 0.78 | -3.1% | 431 | 1.56 | 2.6% | 53.5 | 3/3 | 1.00 | 0.61 | 0.17 | 4 | 3.3% | 0.63 | 0.66 | 8.0% | 7.1% | 9.0% | 8.4%/6.6% | 5.6 (interpolated) | pass | 0.178 (unverified) | 0.30 |
| 69 | `cfg_8e61` | timeframe=1min, profile=tpo, va=0.5, accept=30m, window=120, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/11/26/79 | 116 | 10.9% | 2.1% | 0.79 | -3.7% | 786 | 1.82 | 2.5% | 52.8 | 4/4 | 1.00 | 0.60 | 0.19 | 4 | 2.8% | 0.75 | 0.95 | 9.7% | 8.7% | 12.3% | 9.7%/7.3% | 6.0 (interpolated) | pass | 0.137 (unverified) | 0.45 |
| 70 | `cfg_73af` | timeframe=1min, profile=tpo, va=0.8, accept=60m, window=120, side=both, target=beyond, stop=va0.5, invalidate=off, open_dist=near | 28/0/28/61 | 117 | 10.5% | 2.0% | 0.75 | -2.5% | 386 | 1.51 | 3.8% | 53.8 | 3/3 | 1.00 | 0.61 | 0.14 | 4 | 5.4% | 0.47 | 0.74 | 9.4% | 8.1% | 9.9% | 9.6%/7.2% | 6.3 (interpolated) | pass | 0.150 (unverified) | 0.22 |
| 71 | `cfg_0d3a` | timeframe=1min, profile=vol, va=0.5, accept=15m, window=270, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=far | 0/13/28/79 | 120 | 9.9% | 1.9% | 0.79 | -3.9% | 289 | 1.74 | 2.5% | 54.4 | 3/3 | 1.00 | 0.41 | 0.38 | 3 | 3.0% | 0.70 | 0.90 | 9.0% | 7.9% | 9.8% | 9.3%/6.6% | 5.9 (interpolated) | pass | 0.143 (unverified) | 0.47 |
| 72 | `cfg_02d8` | timeframe=1min, profile=tpo, va=0.5, accept=2x30m, window=270, side=both, target=beyond, stop=va1.0, invalidate=off, open_dist=far | 65/0/8/52 | 125 | 8.0% | 1.6% | 0.92 | -2.4% | 410 | 1.64 | 1.9% | 57.4 | 4/4 | 0.50 | 0.26 | 0.67 | 3 | 3.3% | 0.58 | 0.70 | 6.8% | 5.5% | 8.4% | 7.5%/5.6% | 4.6 (interpolated) | pass | 0.262 (unverified) | 0.01 |
| 73 | `cfg_6a61` | timeframe=1min, profile=tpo, va=0.5, accept=60m, window=270, side=short, target=eod, stop=va0.5, invalidate=on, open_dist=any | 0/13/33/81 | 127 | 10.3% | 2.0% | 0.80 | -3.5% | 510 | 1.72 | 2.8% | 57.6 | 3/3 | 0.67 | 0.90 | -0.10 | 3 | 2.9% | 0.72 | 0.87 | 9.2% | 8.2% | 7.1% | 9.7%/7.1% | 5.6 (interpolated) | pass | 0.154 (unverified) | 0.38 |
| 74 | `cfg_804f` | timeframe=1min, profile=tpo, va=0.8, accept=60m, window=120, side=both, target=beyond, stop=va0.5, invalidate=off, open_dist=any | 50/0/32/99 | 181 | 13.1% | 2.5% | 0.80 | -4.7% | 221 | 1.44 | 5.0% | 83.1 | 3/3 | 1.00 | 0.66 | 0.14 | 4 | 5.7% | 0.56 | 0.64 | 10.6% | 9.4% | 15.5% | 12.0%/8.7% | 5.2 (interpolated) | pass | 0.192 (unverified) | 0.13 |
| 75 | `cfg_c3b3` | timeframe=1min, profile=range, va=0.6, accept=30m, window=120, side=both, target=beyond, stop=ext, invalidate=off, open_dist=far | 59/0/32/24 | 115 | 8.0% | 1.6% | 0.77 | -2.7% | 327 | 1.51 | 3.9% | 53.1 | 5/5 | 1.00 | 0.37 | 0.40 | 5 | 4.7% | 0.41 | 0.67 | 7.0% | 5.9% | 8.3% | 7.3%/5.1% | 4.9 (interpolated) | pass | 0.177 (unverified) | 0.02 |
| 76 | `cfg_3b6b` | timeframe=1min, profile=vol, va=0.6, accept=30m, window=120, side=short, target=far, stop=va1.0, invalidate=off, open_dist=any | 70/0/14/32 | 116 | 10.0% | 1.9% | 0.81 | -3.2% | 333 | 1.64 | 2.6% | 52.4 | 5/5 | 0.80 | 0.58 | 0.23 | 3 | 2.1% | 0.76 | 0.78 | 8.9% | 7.9% | 8.5% | 9.2%/7.2% | 5.9 (interpolated) | pass | 0.196 (unverified) | 0.16 |
| 77 | `cfg_27f3` | timeframe=1min, profile=vol, va=0.7, accept=60m, window=120, side=short, target=far, stop=ext, invalidate=off, open_dist=any | 56/0/19/26 | 101 | 7.0% | 1.4% | 0.77 | -1.5% | 294 | 1.55 | 2.6% | 45.6 | 4/4 | 0.75 | 0.48 | 0.29 | 4 | 3.4% | 0.52 | 0.68 | 6.2% | 5.3% | 7.3% | 6.6%/4.9% | 5.3 (interpolated) | pass | 0.174 (unverified) | -0.05 |
| 78 | `cfg_4475` | timeframe=1min, profile=tpo, va=0.7, accept=60m, window=120, side=both, target=beyond, stop=va0.5, invalidate=on, open_dist=any | 56/30/11/81 | 178 | 11.5% | 2.2% | 0.76 | -3.9% | 388 | 1.46 | 3.3% | 81.9 | 4/4 | 1.00 | 0.46 | 0.30 | 3 | 5.1% | 0.56 | 0.78 | 9.6% | 7.5% | 3.4% | 10.3%/7.0% | 4.5 (interpolated) | pass | 0.150 (unverified) | 0.03 |
| 79 | `cfg_748d` | timeframe=1min, profile=tpo, va=0.6, accept=60m, window=270, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 116/0/26/15 | 157 | 8.1% | 1.6% | 0.99 | -2.7% | 287 | 1.65 | 3.0% | 72.4 | 4/4 | 0.75 | 0.49 | 0.50 | 3 | 4.1% | 0.49 | 0.46 | 6.4% | 4.9% | 7.5% | 7.2%/5.7% | 3.8 (interpolated) | pass | 0.346 (unverified) | -0.04 |
| 80 | `cfg_a9d8` | timeframe=1min, profile=tpo, va=0.5, accept=60m, window=270, side=short, target=eod, stop=va0.5, invalidate=off, open_dist=any | 0/0/33/94 | 127 | 9.7% | 1.9% | 0.76 | -3.7% | 510 | 1.66 | 2.8% | 57.7 | 3/3 | 0.67 | 0.83 | -0.07 | 3 | 2.5% | 0.75 | 0.92 | 8.6% | 7.2% | 6.2% | 9.0%/6.1% | 5.3 (interpolated) | pass | 0.129 (unverified) | 0.21 |
| 81 | `cfg_6f54` | timeframe=1min, profile=tpo, va=0.6, accept=60m, window=120, side=both, target=far, stop=ext, invalidate=off, open_dist=far | 77/0/13/12 | 102 | 5.6% | 1.1% | 0.81 | -2.7% | 351 | 1.67 | 1.9% | 47.0 | 4/4 | 0.75 | 0.40 | 0.41 | 3 | 1.7% | 0.71 | 0.58 | 4.7% | 3.8% | 5.5% | 5.1%/3.4% | 4.2 (interpolated) | pass | 0.221 (unverified) | 0.16 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 2.8% / 1.66 / 16 | -0.1% / -0.08 / 23 | 4.7% / 1.40 / 31 | 2.9% / 1.91 / 40 | 10.0% / 2.59 / 26 |
| 2 | 1.8% / 1.85 / 11 | 0.5% / 0.57 / 17 | 4.6% / 1.40 / 26 | 0.8% / 0.69 / 31 | 9.0% / 2.40 / 19 |
| 3 | 2.6% / 1.94 / 19 | -0.0% / -0.00 / 31 | 6.5% / 1.85 / 33 | 0.4% / 0.34 / 27 | 3.1% / 1.88 / 22 |
| 4 | 3.0% / 1.54 / 21 | -1.1% / -0.99 / 29 | 3.6% / 1.16 / 31 | 0.8% / 0.65 / 39 | 7.3% / 2.28 / 32 |
| 5 | 2.5% / 1.52 / 16 | -1.1% / -1.16 / 23 | 4.3% / 1.43 / 24 | -0.6% / -0.63 / 26 | 7.4% / 2.49 / 23 |
| 6 | 2.4% / 1.78 / 19 | 0.1% / 0.12 / 31 | 6.2% / 1.76 / 33 | 0.3% / 0.25 / 27 | 2.3% / 1.24 / 22 |
| 7 | 5.5% / 1.17 / 24 | -1.4% / -2.64 / 18 | 6.6% / 1.44 / 17 | 4.6% / 1.50 / 29 | 3.9% / 1.02 / 26 |
| 8 | 4.9% / 1.00 / 24 | -1.1% / -1.00 / 18 | 7.4% / 1.62 / 17 | 3.6% / 1.07 / 29 | 8.0% / 1.69 / 26 |
| 9 | 4.8% / 0.97 / 24 | -1.8% / -1.52 / 24 | 2.1% / 0.59 / 23 | 5.6% / 1.53 / 36 | 10.7% / 1.93 / 29 |
| 10 | 0.7% / 0.30 / 24 | 0.5% / 0.40 / 18 | 8.8% / 2.35 / 17 | 0.5% / 0.29 / 29 | 3.1% / 1.19 / 26 |
| 11 | 2.4% / 1.81 / 14 | 0.2% / 0.24 / 21 | 0.9% / 0.30 / 26 | 2.0% / 1.34 / 36 | 5.8% / 2.00 / 25 |
| 12 | 2.1% / 1.60 / 14 | 0.6% / 0.67 / 21 | 0.4% / 0.13 / 26 | 2.1% / 1.37 / 36 | 6.7% / 2.43 / 25 |
| 13 | 5.8% / 1.22 / 24 | -1.4% / -1.54 / 24 | 2.7% / 0.87 / 23 | 4.2% / 1.29 / 36 | 6.7% / 1.48 / 29 |
| 14 | 1.8% / 1.11 / 23 | -1.2% / -1.00 / 34 | 4.1% / 1.34 / 32 | 0.2% / 0.17 / 38 | 4.6% / 1.84 / 35 |
| 15 | 0.4% / 0.19 / 24 | -0.6% / -0.41 / 24 | 4.5% / 1.08 / 23 | 3.7% / 1.79 / 36 | 4.3% / 1.46 / 29 |
| 16 | 2.7% / 1.44 / 19 | 0.0% / 0.01 / 30 | 2.8% / 0.52 / 37 | 2.0% / 1.16 / 46 | 8.4% / 1.98 / 31 |
| 17 | 2.3% / 2.18 / 10 | -0.5% / -0.51 / 22 | 4.3% / 1.24 / 25 | -0.2% / -0.24 / 24 | 2.7% / 1.43 / 19 |
| 18 | 3.4% / 1.84 / 19 | -0.5% / -0.30 / 30 | 3.8% / 0.82 / 37 | 0.5% / 0.26 / 46 | 7.4% / 1.73 / 31 |
| 19 | 0.6% / 0.61 / 18 | -0.8% / -1.10 / 22 | 2.3% / 1.00 / 25 | -0.0% / -0.05 / 21 | 4.4% / 2.18 / 16 |
| 20 | 2.7% / 2.10 / 18 | -0.1% / -0.04 / 26 | 3.5% / 1.67 / 28 | -0.3% / -0.39 / 21 | 2.2% / 1.42 / 18 |
| 21 | 1.5% / 0.82 / 24 | -0.3% / -0.32 / 18 | 4.1% / 1.45 / 17 | 1.9% / 1.26 / 29 | 0.8% / 0.45 / 26 |
| 22 | 1.4% / 0.77 / 24 | 0.8% / 0.80 / 18 | 3.9% / 1.35 / 17 | 1.9% / 1.25 / 29 | 0.8% / 0.41 / 26 |
| 23 | 1.2% / 1.33 / 18 | -0.2% / -0.27 / 28 | 3.3% / 1.18 / 29 | -0.1% / -0.13 / 20 | 2.4% / 1.47 / 17 |
| 24 | 3.4% / 2.39 / 25 | -1.6% / -0.96 / 37 | 4.5% / 1.48 / 37 | 0.6% / 0.57 / 31 | 2.3% / 0.86 / 25 |
| 25 | 2.0% / 1.19 / 16 | -2.8% / -3.02 / 32 | 5.2% / 1.42 / 24 | -0.0% / -0.02 / 23 | 5.5% / 2.31 / 21 |
| 26 | 2.5% / 3.14 / 21 | -1.4% / -0.86 / 29 | 7.2% / 2.52 / 31 | -0.7% / -0.68 / 29 | 2.0% / 0.96 / 19 |
| 27 | 2.7% / 1.06 / 16 | -2.4% / -2.32 / 23 | -1.0% / -0.29 / 31 | 1.7% / 0.80 / 40 | 11.8% / 2.61 / 26 |
| 28 | 1.8% / 1.32 / 18 | -0.0% / -0.01 / 26 | 3.4% / 1.67 / 28 | -0.4% / -0.44 / 21 | 1.8% / 1.15 / 18 |
| 29 | 0.2% / 0.14 / 16 | -1.1% / -0.97 / 24 | 6.9% / 1.97 / 22 | -0.1% / -0.06 / 30 | 6.0% / 1.90 / 24 |
| 30 | 1.5% / 1.51 / 16 | -0.8% / -0.50 / 26 | 2.9% / 1.19 / 24 | -0.0% / -0.04 / 20 | 3.2% / 1.75 / 20 |
| 31 | 1.4% / 1.02 / 17 | -0.8% / -0.82 / 28 | 4.0% / 1.30 / 25 | -0.5% / -0.49 / 25 | 4.6% / 2.09 / 24 |
| 32 | 1.1% / 0.50 / 24 | -0.7% / -0.52 / 24 | 3.5% / 0.86 / 23 | 3.7% / 1.80 / 36 | 3.4% / 1.02 / 29 |
| 33 | 3.0% / 2.68 / 30 | -1.5% / -0.84 / 40 | 7.7% / 2.59 / 44 | -0.5% / -0.40 / 43 | 3.0% / 1.23 / 35 |
| 34 | 1.5% / 0.80 / 24 | -0.6% / -0.57 / 24 | 2.5% / 0.78 / 23 | 4.3% / 2.26 / 36 | 1.8% / 0.69 / 29 |
| 35 | 2.9% / 2.27 / 21 | -1.2% / -0.73 / 30 | 2.1% / 1.03 / 28 | -0.8% / -0.96 / 25 | 4.3% / 2.26 / 22 |
| 36 | 3.7% / 1.31 / 16 | -0.5% / -0.40 / 27 | 2.8% / 0.74 / 27 | -0.4% / -0.39 / 28 | 7.7% / 2.16 / 22 |
| 37 | 3.9% / 1.60 / 16 | -0.5% / -0.40 / 23 | -3.6% / -0.74 / 31 | 3.9% / 1.78 / 40 | 12.3% / 2.55 / 26 |
| 38 | 2.0% / 0.89 / 18 | -0.6% / -0.62 / 22 | 2.5% / 0.83 / 25 | -0.6% / -0.76 / 21 | 5.8% / 1.88 / 16 |
| 39 | 1.2% / 1.33 / 18 | -0.2% / -0.20 / 28 | 3.2% / 1.15 / 29 | -0.1% / -0.14 / 20 | 2.5% / 1.52 / 17 |
| 40 | 1.7% / 0.89 / 24 | -1.0% / -0.91 / 24 | 2.2% / 0.67 / 23 | 4.4% / 2.29 / 36 | 2.0% / 0.78 / 29 |
| 41 | 1.5% / 0.93 / 26 | -0.9% / -0.70 / 36 | 1.9% / 0.58 / 46 | -0.3% / -0.28 / 38 | 6.7% / 2.17 / 35 |
| 42 | 1.1% / 0.39 / 26 | -2.0% / -2.99 / 28 | 6.2% / 1.15 / 31 | 3.2% / 1.07 / 32 | 5.5% / 1.51 / 28 |
| 43 | 1.3% / 0.66 / 16 | -1.8% / -1.49 / 32 | 5.7% / 1.41 / 24 | 0.1% / 0.15 / 23 | 6.2% / 2.40 / 21 |
| 44 | 0.3% / 0.55 / 18 | -0.4% / -0.71 / 22 | 1.8% / 1.27 / 25 | 0.0% / 0.06 / 21 | 2.4% / 1.93 / 16 |
| 45 | 4.7% / 0.96 / 49 | -1.5% / -1.08 / 55 | 4.0% / 0.71 / 62 | 4.7% / 1.49 / 54 | 5.9% / 1.26 / 58 |
| 46 | 0.6% / 0.30 / 39 | -1.9% / -2.34 / 34 | 7.9% / 1.88 / 37 | 0.5% / 0.53 / 30 | 3.3% / 1.54 / 35 |
| 47 | 0.9% / 0.46 / 24 | 0.3% / 0.22 / 18 | 8.4% / 2.24 / 17 | 0.5% / 0.25 / 29 | 1.2% / 0.43 / 26 |
| 48 | 2.6% / 0.86 / 22 | -1.8% / -1.77 / 27 | 1.2% / 0.43 / 26 | -0.3% / -0.39 / 27 | 11.1% / 2.53 / 30 |
| 49 | 2.8% / 1.94 / 12 | 1.3% / 0.87 / 30 | 3.7% / 1.39 / 21 | -1.4% / -1.17 / 22 | 0.9% / 0.51 / 21 |
| 50 | 0.6% / 0.28 / 39 | -2.1% / -2.44 / 34 | 8.3% / 1.92 / 37 | 0.3% / 0.35 / 30 | 3.6% / 1.66 / 35 |
| 51 | 1.6% / 0.73 / 18 | -0.5% / -0.52 / 22 | 2.8% / 0.94 / 25 | -0.6% / -0.88 / 21 | 5.0% / 1.72 / 16 |
| 52 | 1.4% / 0.61 / 38 | -1.4% / -1.40 / 35 | 4.8% / 1.11 / 41 | 0.6% / 0.48 / 30 | 5.6% / 2.01 / 39 |
| 53 | 2.3% / 1.28 / 20 | 0.1% / 0.17 / 23 | 2.0% / 0.92 / 24 | 0.1% / 0.06 / 30 | 3.7% / 1.68 / 29 |
| 54 | 3.6% / 2.75 / 22 | 0.1% / 0.12 / 27 | 0.8% / 0.32 / 31 | -1.0% / -1.18 / 24 | 3.7% / 1.76 / 25 |
| 55 | 2.2% / 0.73 / 22 | -2.3% / -1.91 / 29 | -0.8% / -0.22 / 29 | 2.9% / 1.14 / 43 | 11.8% / 2.04 / 33 |
| 56 | 2.8% / 0.99 / 19 | -1.8% / -1.37 / 29 | 0.2% / 0.06 / 30 | 0.4% / 0.19 / 38 | 11.6% / 2.23 / 29 |
| 57 | 2.8% / 2.03 / 22 | 0.4% / 0.36 / 27 | 0.8% / 0.35 / 31 | -1.3% / -1.54 / 24 | 3.8% / 1.95 / 25 |
| 58 | 1.5% / 1.26 / 18 | -0.5% / -0.47 / 22 | 1.9% / 0.64 / 25 | -1.1% / -1.00 / 21 | 5.5% / 2.56 / 16 |
| 59 | 0.1% / 0.08 / 24 | -1.1% / -0.83 / 29 | 6.1% / 1.32 / 29 | 3.3% / 1.76 / 35 | 2.8% / 1.04 / 20 |
| 60 | 2.2% / 0.72 / 22 | -1.9% / -1.89 / 27 | 0.9% / 0.30 / 26 | -0.2% / -0.18 / 27 | 10.9% / 2.46 / 30 |
| 61 | 0.9% / 0.42 / 20 | -0.5% / -0.48 / 22 | 4.3% / 1.30 / 27 | -0.8% / -1.53 / 21 | 5.2% / 1.95 / 22 |
| 62 | 6.3% / 1.22 / 39 | -2.2% / -1.81 / 34 | 4.3% / 1.04 / 37 | 0.1% / 0.07 / 30 | 5.4% / 1.67 / 35 |
| 63 | 6.4% / 1.23 / 39 | -2.0% / -1.72 / 34 | 3.7% / 0.94 / 37 | 0.2% / 0.24 / 30 | 5.1% / 1.57 / 35 |
| 64 | 0.3% / 0.35 / 16 | -1.2% / -1.17 / 28 | 5.6% / 2.03 / 30 | -0.8% / -0.92 / 28 | 2.8% / 1.21 / 21 |
| 65 | 4.5% / 1.07 / 20 | -1.1% / -1.54 / 17 | 2.4% / 0.51 / 27 | 3.3% / 1.13 / 29 | 4.7% / 1.22 / 28 |
| 66 | 2.9% / 1.72 / 26 | -0.2% / -0.11 / 36 | 1.9% / 0.56 / 46 | 0.2% / 0.20 / 38 | 7.6% / 2.14 / 35 |
| 67 | 1.4% / 1.34 / 16 | -0.4% / -0.33 / 28 | 5.5% / 1.87 / 30 | -0.4% / -0.45 / 28 | 1.9% / 0.77 / 21 |
| 68 | 1.9% / 1.34 / 14 | -1.4% / -1.19 / 21 | 2.3% / 0.72 / 33 | 0.5% / 0.54 / 22 | 5.4% / 1.68 / 27 |
| 69 | 2.3% / 0.79 / 16 | -2.5% / -2.52 / 32 | 2.9% / 0.94 / 24 | 0.1% / 0.15 / 23 | 8.0% / 1.97 / 21 |
| 70 | 2.3% / 1.24 / 14 | -1.1% / -0.72 / 21 | 4.9% / 1.22 / 33 | 0.1% / 0.13 / 22 | 4.0% / 1.07 / 27 |
| 71 | 1.6% / 0.96 / 16 | -0.3% / -0.29 / 27 | 2.0% / 0.56 / 27 | -0.3% / -0.30 / 28 | 6.7% / 1.96 / 22 |
| 72 | 2.3% / 1.56 / 21 | -0.0% / -0.04 / 26 | 4.5% / 1.69 / 28 | -2.2% / -2.36 / 24 | 3.3% / 1.84 / 26 |
| 73 | 0.9% / 0.34 / 21 | -1.9% / -1.94 / 27 | 4.0% / 1.23 / 24 | -0.1% / -0.08 / 29 | 7.2% / 2.20 / 26 |
| 74 | 3.3% / 1.49 / 26 | -0.8% / -0.45 / 36 | 2.9% / 0.65 / 46 | 0.3% / 0.24 / 38 | 7.0% / 1.58 / 35 |
| 75 | 2.6% / 1.69 / 15 | 0.2% / 0.12 / 30 | 3.2% / 1.03 / 30 | 1.1% / 0.77 / 26 | 0.7% / 0.41 / 14 |
| 76 | 0.2% / 0.13 / 16 | -2.2% / -1.79 / 24 | 7.8% / 2.33 / 22 | -1.7% / -0.82 / 30 | 6.0% / 1.96 / 24 |
| 77 | 2.0% / 1.25 / 12 | -0.5% / -0.56 / 19 | 1.2% / 0.61 / 20 | 0.6% / 0.58 / 26 | 3.5% / 1.29 / 24 |
| 78 | 3.8% / 1.36 / 34 | -0.5% / -0.38 / 33 | 3.4% / 0.77 / 44 | -1.6% / -1.57 / 30 | 6.1% / 1.76 / 37 |
| 79 | 2.5% / 2.57 / 25 | -1.2% / -0.69 / 33 | 3.6% / 1.80 / 37 | -0.9% / -0.72 / 32 | 3.8% / 2.09 / 30 |
| 80 | 0.9% / 0.32 / 21 | -2.0% / -2.05 / 27 | 3.9% / 1.23 / 24 | -0.3% / -0.30 / 29 | 7.0% / 2.15 / 26 |
| 81 | 1.8% / 2.70 / 18 | -1.9% / -1.17 / 22 | 2.7% / 1.42 / 25 | -0.9% / -0.92 / 21 | 3.9% / 3.13 / 16 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_0220` | 2 | 0.98 | 0.98/0.98 | 0.97/0.97 |
| 1 | `cfg_02d8` | 1 | n/a | n/a/n/a | n/a/n/a |
| 2 | `cfg_03a8` | 2 | 0.92 | 0.86/0.86 | 0.88/0.88 |
| 3 | `cfg_03a9` | 1 | n/a | n/a/n/a | n/a/n/a |
| 4 | `cfg_f92d` | 10 | 0.82 | 0.60/0.80 | 0.27/0.55 |
| 5 | `cfg_04df` | 6 | 0.88 | 0.90/0.98 | 0.61/0.80 |
| 6 | `cfg_ecc3` | 2 | 0.94 | 0.95/0.95 | 0.93/0.93 |
| 7 | `cfg_1a63` | 6 | 0.80 | 0.72/0.76 | 0.35/0.53 |
| 8 | `cfg_10f0` | 2 | 1.00 | 1.00/1.00 | 0.95/0.95 |
| 9 | `cfg_40bd` | 12 | 0.81 | 0.84/0.88 | 0.50/0.67 |
| 10 | `cfg_179c` | 1 | n/a | n/a/n/a | n/a/n/a |
| 11 | `cfg_1cd1` | 4 | 0.89 | 0.90/0.91 | 0.63/0.69 |
| 12 | `cfg_d754` | 3 | 0.88 | 0.85/0.91 | 0.58/0.71 |
| 13 | `cfg_8441` | 2 | 0.95 | 0.93/0.93 | 0.86/0.86 |
| 14 | `cfg_fca1` | 5 | 0.81 | 0.85/0.89 | 0.47/0.63 |
| 15 | `cfg_26d8` | 1 | n/a | n/a/n/a | n/a/n/a |
| 16 | `cfg_f91c` | 2 | 0.84 | 0.72/0.72 | 0.39/0.39 |
| 17 | `cfg_3de3` | 2 | 0.95 | 0.94/0.94 | 0.79/0.79 |
| 18 | `cfg_2881` | 1 | n/a | n/a/n/a | n/a/n/a |
| 19 | `cfg_58ca` | 2 | 0.95 | 0.93/0.93 | 0.71/0.71 |
| 20 | `cfg_ca37` | 2 | 0.95 | 0.97/0.97 | 0.76/0.76 |
| 21 | `cfg_80d8` | 2 | 0.97 | 0.95/0.95 | 0.73/0.73 |
| 22 | `cfg_3e1d` | 1 | n/a | n/a/n/a | n/a/n/a |
| 23 | `cfg_4475` | 1 | n/a | n/a/n/a | n/a/n/a |
| 24 | `cfg_e62c` | 4 | 0.86 | 0.81/0.86 | 0.32/0.48 |
| 25 | `cfg_7d47` | 2 | 0.93 | 0.90/0.90 | 0.78/0.78 |
| 26 | `cfg_52f0` | 1 | n/a | n/a/n/a | n/a/n/a |
| 27 | `cfg_c48b` | 4 | 0.86 | 0.90/0.95 | 0.60/0.76 |
| 28 | `cfg_6210` | 2 | 0.93 | 0.91/0.91 | 0.68/0.68 |
| 29 | `cfg_62ab` | 2 | 0.97 | 0.98/0.98 | 0.92/0.92 |
| 30 | `cfg_6657` | 3 | 0.83 | 0.45/0.71 | 0.48/0.67 |
| 31 | `cfg_6a61` | 2 | 1.00 | 1.00/1.00 | 0.98/0.98 |
| 32 | `cfg_748d` | 2 | 0.88 | 0.86/0.86 | 0.64/0.64 |
| 33 | `cfg_73af` | 2 | 0.90 | 0.87/0.87 | 0.75/0.75 |
| 34 | `cfg_76fb` | 1 | n/a | n/a/n/a | n/a/n/a |
| 35 | `cfg_7b08` | 1 | n/a | n/a/n/a | n/a/n/a |
| 36 | `cfg_7bc9` | 1 | n/a | n/a/n/a | n/a/n/a |
| 37 | `cfg_7e5a` | 2 | 0.89 | 0.90/0.90 | 0.79/0.79 |
| 38 | `cfg_b7ae` | 4 | 0.93 | 0.88/0.92 | 0.61/0.76 |
| 39 | `cfg_af7f` | 2 | 0.99 | 0.99/0.99 | 0.94/0.94 |
| 40 | `cfg_8910` | 1 | n/a | n/a/n/a | n/a/n/a |
| 41 | `cfg_8df4` | 1 | n/a | n/a/n/a | n/a/n/a |
| 42 | `cfg_8e61` | 1 | n/a | n/a/n/a | n/a/n/a |
| 43 | `cfg_8f92` | 1 | n/a | n/a/n/a | n/a/n/a |
| 44 | `cfg_dba8` | 2 | 0.99 | 1.00/1.00 | 0.97/0.97 |
| 45 | `cfg_f8f4` | 3 | 0.88 | 0.80/0.89 | 0.48/0.68 |
| 46 | `cfg_a5ce` | 1 | n/a | n/a/n/a | n/a/n/a |
| 47 | `cfg_ab3e` | 1 | n/a | n/a/n/a | n/a/n/a |
| 48 | `cfg_c3b3` | 1 | n/a | n/a/n/a | n/a/n/a |
| 49 | `cfg_ed2c` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 5.650e-04 over 15552 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 617.0, participation ratio 20.5, 95%-variance components 151 (rank bound T = 1259); raw grid 15552; raw + known prior 181620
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
