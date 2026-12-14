# Screening funnel -- gf_nq_v2 (development stages only)

- Code: `a8678d3211a9` (dirty working tree: True, diff sha256 `2ea3898df538`)
- Config: `configs/funnel/gf_funnel_nq_v2.yaml` sha256 `bd6fd16e055d2532`; seed 2026121305
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'NQ': '2026-10-16', 'ES': '2026-10-16'}
- Frozen manifest sha256: `25e05e036e5517f4` (253 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- Gap-fade v1 (11,664 configs) was scored on NQ 2023-2024 and its validation passers chose the four v2 setups, so a v2 validation pass is weak evidence: 2023-2024 is selection data for this run. NQ 2023-2024 also gated many other families (mean reversion, Bollinger, squeezes, noise band, Donchian, MA crossover, Fibonacci, value area) and the researcher has read those results. Only the holdout can confirm a v2 result.
- Holdout 2025+ previously inspected: **False** -- No metrics of this gap-fade engine have been computed on NQ 2025+. Other families were scored there, so the researcher has seen how that period treated intraday trading.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 6912 | 6912 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 6912 | 6912 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 6912 | 3032 | 3880 | 0 |  | 0 | 43.87 | 43.87 |  |
| 3 performance & risk | hard_gate | 3032 | 661 | 2371 | 0 |  | 0 | 9.56 | 21.80 |  |
| 4 parameter stability | hard_gate | 661 | 661 | 0 | 0 |  | 0 | 9.56 | 100.00 |  |
| 5 time stability | hard_gate | 661 | 659 | 2 | 0 |  | 394 | 9.53 | 99.70 |  |
| 6 deduplication | dedup | 659 | 253 |  |  | 406 |  | 3.66 | 38.39 | best 2 per cluster |
| 7 execution stress | hard_gate | 253 | 253 | 0 | 0 |  | 3 | 3.66 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 253 |  |  |  |  |  |  |  | diagnostic only: unverified: 253 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 3880 |
| s2:hard_reject:years_with_>=10_trades | 2304 |
| s3:hard_reject:net_return | 438 |
| s3:hard_reject:sharpe | 2371 |
| s5:hard_reject:profitable_years | 2 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | target/time/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_fed2` | timeframe=1min, setup=D, gap_min=0.1, side=both, filter=no_mon, plan=full, stop=gap1, exit=eod | 225/0/119/60 | 404 | 60.9% | 10.0% | 1.45 | -6.5% | 133 | 1.57 | 14.4% | 203.9 | 2/2 | 1.00 | 1.30 | 0.15 | 5 | 30.3% | 0.50 | 0.30 | 58.8% | 57.0% | 62.3% | 53.4%/44.6% | 18.5 (interpolated) | pass | 0.748 (unverified) | 0.54 |
| 2 | `cfg_b705` | timeframe=1min, setup=A, gap_min=0.1, side=both, filter=no_mon, plan=be50, stop=base, exit=120m | 55/26/0/282 | 363 | 24.9% | 4.5% | 1.43 | -3.6% | 180 | 1.86 | 1.4% | 184.0 | 2/2 | 1.00 | 1.38 | 0.05 | 5 | 17.4% | 0.28 | 0.42 | 23.3% | 21.7% | 9.4% | 21.8%/18.8% | 9.5 (interpolated) | pass | 0.783 (unverified) | -0.00 |
| 3 | `cfg_4722` | timeframe=1min, setup=B, gap_min=0.1, side=both, filter=no_mon, plan=full, stop=gap1, exit=120m | 81/91/0/10 | 182 | 27.0% | 4.9% | 1.40 | -1.4% | 123 | 1.95 | 2.6% | 91.1 | 2/2 | 1.00 | 1.31 | 0.09 | 5 | 13.1% | 0.51 | 0.41 | 26.1% | 25.6% | 28.0% | 23.7%/19.6% | 18.8 (interpolated) | pass | 0.730 (unverified) | 0.29 |
| 4 | `cfg_a99c` | timeframe=1min, setup=A, gap_min=0.25, side=both, filter=no_mon, plan=be50, stop=base, exit=120m | 40/26/0/239 | 305 | 23.8% | 4.4% | 1.40 | -2.8% | 165 | 1.93 | 1.4% | 154.8 | 3/3 | 1.00 | 1.34 | 0.06 | 5 | 15.8% | 0.32 | 0.44 | 22.3% | 21.2% | 9.4% | 21.6%/18.6% | 10.7 (interpolated) | pass | 0.759 (unverified) | 0.21 |
| 5 | `cfg_22cd` | timeframe=1min, setup=D, gap_min=0.25, side=both, filter=no_mon, plan=full, stop=gap1, exit=eod | 170/0/119/44 | 333 | 55.6% | 9.3% | 1.36 | -6.6% | 177 | 1.58 | 13.8% | 168.0 | 3/3 | 1.00 | 1.27 | 0.09 | 5 | 25.0% | 0.55 | 0.33 | 54.7% | 52.6% | 55.2% | 50.5%/38.9% | 20.4 (interpolated) | pass | 0.680 (unverified) | 0.52 |
| 6 | `cfg_3504` | timeframe=1min, setup=B, gap_min=0.25, side=both, filter=no_mon, plan=full, stop=gap1, exit=120m | 66/90/0/6 | 162 | 25.7% | 4.7% | 1.35 | -1.4% | 123 | 1.97 | 2.6% | 81.1 | 3/3 | 1.00 | 1.23 | 0.12 | 5 | 12.0% | 0.53 | 0.43 | 24.5% | 23.8% | 26.5% | 23.6%/19.2% | 19.9 (interpolated) | pass | 0.689 (unverified) | 0.25 |
| 7 | `cfg_146a` | timeframe=1min, setup=A, gap_min=0.1, side=both, filter=no_mon, plan=be50, stop=base, exit=eod | 67/0/4/292 | 363 | 26.3% | 4.8% | 1.36 | -3.7% | 179 | 1.88 | 1.9% | 184.5 | 2/2 | 1.00 | 1.38 | -0.02 | 5 | 18.7% | 0.27 | 0.45 | 24.8% | 23.2% | 9.3% | 23.6%/20.6% | 10.0 (interpolated) | pass | 0.728 (unverified) | 0.11 |
| 8 | `cfg_c3d6` | timeframe=1min, setup=A, gap_min=0.1, side=both, filter=no_mon, plan=p50, stop=base, exit=eod | 67/0/4/292 | 363 | 20.4% | 3.8% | 1.33 | -3.7% | 180 | 1.71 | 1.9% | 182.6 | 2/2 | 1.00 | 1.34 | -0.01 | 5 | 13.9% | 0.30 | 0.44 | 18.9% | 17.4% | 5.3% | 18.7%/14.9% | 8.3 (interpolated) | pass | 0.683 (unverified) | 0.03 |
| 9 | `cfg_e853` | timeframe=1min, setup=A, gap_min=0.1, side=short, filter=no_mon, plan=be50, stop=base, exit=120m | 41/8/0/177 | 226 | 14.1% | 2.7% | 1.28 | -1.6% | 325 | 2.05 | 0.7% | 112.6 | 2/2 | 1.00 | 1.24 | 0.04 | 5 | 9.5% | 0.32 | 0.50 | 13.0% | 11.8% | 5.1% | 12.8%/10.0% | 9.5 (interpolated) | pass | 0.644 (unverified) | -0.07 |
| 10 | `cfg_5710` | timeframe=1min, setup=A, gap_min=0.1, side=short, filter=no_mon, plan=be50, stop=base, exit=eod | 45/0/2/179 | 226 | 16.0% | 3.0% | 1.31 | -1.6% | 325 | 2.18 | 0.9% | 112.4 | 2/2 | 1.00 | 1.25 | 0.06 | 5 | 9.6% | 0.39 | 0.50 | 15.1% | 13.8% | 6.7% | 14.6%/11.4% | 10.6 (interpolated) | pass | 0.686 (unverified) | -0.15 |
| 11 | `cfg_00ab` | timeframe=1min, setup=D, gap_min=0.1, side=both, filter=no_mon, plan=half, stop=gap1, exit=eod | 301/0/64/39 | 404 | 37.2% | 6.5% | 1.26 | -5.1% | 145 | 1.48 | 8.7% | 203.9 | 2/2 | 1.00 | 1.16 | 0.10 | 5 | 23.2% | 0.31 | 0.30 | 35.1% | 33.9% | 47.0% | 33.8%/29.1% | 12.6 (interpolated) | pass | 0.583 (unverified) | 0.30 |
| 12 | `cfg_70f9` | timeframe=1min, setup=D, gap_min=0.1, side=both, filter=no_mon, plan=p50, stop=gap1, exit=eod | 149/0/83/172 | 404 | 38.9% | 6.8% | 1.25 | -4.9% | 155 | 1.52 | 11.2% | 203.1 | 2/2 | 1.00 | 1.17 | 0.08 | 5 | 22.8% | 0.41 | 0.35 | 37.3% | 36.5% | 45.3% | 35.2%/29.9% | 13.2 (interpolated) | pass | 0.579 (unverified) | 0.37 |
| 13 | `cfg_0000` | timeframe=1min, setup=D, gap_min=0.25, side=both, filter=no_mon, plan=half, stop=gap1, exit=eod | 241/0/64/28 | 333 | 35.9% | 6.3% | 1.24 | -4.8% | 145 | 1.51 | 8.4% | 167.8 | 3/3 | 1.00 | 1.17 | 0.08 | 5 | 21.7% | 0.32 | 0.31 | 34.7% | 34.2% | 43.9% | 32.3%/27.6% | 14.1 (interpolated) | pass | 0.571 (unverified) | 0.25 |
| 14 | `cfg_b086` | timeframe=1min, setup=B, gap_min=0.1, side=both, filter=no_mon, plan=full, stop=gap1, exit=eod | 111/0/52/19 | 182 | 35.1% | 6.2% | 1.28 | -4.1% | 120 | 1.81 | 6.3% | 91.7 | 2/2 | 1.00 | 1.32 | -0.04 | 5 | 19.0% | 0.46 | 0.38 | 34.2% | 33.5% | 35.3% | 31.1%/23.8% | 23.4 (interpolated) | pass | 0.604 (unverified) | 0.56 |
| 15 | `cfg_55e8` | timeframe=1min, setup=D, gap_min=0.25, side=both, filter=with, plan=none, stop=gap1, exit=eod | 0/0/273/45 | 318 | 71.0% | 11.3% | 1.23 | -6.3% | 164 | 1.51 | 22.5% | 161.7 | 3/3 | 1.00 | 0.78 | 0.44 | 5 | 43.4% | 0.39 | 0.43 | 68.7% | 68.4% | 71.6% | 63.1%/49.2% | 24.5 (interpolated) | pass | 0.566 (unverified) | 0.71 |
| 16 | `cfg_4f21` | timeframe=1min, setup=D, gap_min=0.25, side=both, filter=no_mon, plan=p50, stop=gap1, exit=eod | 115/0/83/135 | 333 | 37.9% | 6.6% | 1.25 | -4.7% | 280 | 1.55 | 10.9% | 167.9 | 3/3 | 1.00 | 1.21 | 0.04 | 5 | 20.1% | 0.47 | 0.35 | 36.4% | 34.9% | 40.8% | 34.8%/28.6% | 15.3 (interpolated) | pass | 0.577 (unverified) | 0.35 |
| 17 | `cfg_47db` | timeframe=1min, setup=A, gap_min=0.1, side=both, filter=no_mon, plan=half, stop=base, exit=120m | 119/3/0/241 | 363 | 15.3% | 2.9% | 1.26 | -3.5% | 209 | 1.57 | 0.7% | 181.2 | 2/2 | 1.00 | 1.18 | 0.08 | 5 | 8.9% | 0.41 | 0.41 | 13.2% | 11.8% | 3.0% | 13.4%/10.4% | 6.5 (interpolated) | pass | 0.607 (unverified) | -0.06 |
| 18 | `cfg_7440` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=with, plan=half, stop=gap1, exit=120m | 133/73/0/8 | 214 | 19.2% | 3.6% | 1.24 | -2.4% | 167 | 1.69 | 2.4% | 106.1 | 2/2 | 1.00 | 1.05 | 0.19 | 5 | 11.7% | 0.37 | 0.38 | 18.4% | 17.2% | 18.7% | 17.1%/13.8% | 12.7 (interpolated) | pass | 0.571 (unverified) | 0.05 |
| 19 | `cfg_1b5f` | timeframe=1min, setup=B, gap_min=0.25, side=both, filter=no_mon, plan=be50, stop=gap1, exit=eod | 70/0/36/56 | 162 | 27.9% | 5.0% | 1.19 | -4.9% | 277 | 1.93 | 4.9% | 82.3 | 3/3 | 1.00 | 1.20 | -0.01 | 4 | 18.2% | 0.35 | 0.47 | 27.4% | 27.0% | 29.0% | 24.9%/19.2% | 21.2 (interpolated) | pass | 0.534 (unverified) | 0.31 |
| 20 | `cfg_3da3` | timeframe=1min, setup=D, gap_min=0.1, side=both, filter=no_mon, plan=full, stop=gap1, exit=120m | 163/207/0/34 | 404 | 34.1% | 6.0% | 1.24 | -4.6% | 282 | 1.47 | 5.7% | 200.3 | 2/2 | 1.00 | 1.29 | -0.05 | 4 | 14.5% | 0.57 | 0.35 | 30.7% | 28.7% | 35.8% | 29.4%/24.2% | 11.6 (interpolated) | pass | 0.575 (unverified) | -0.00 |
| 21 | `cfg_84a8` | timeframe=1min, setup=B, gap_min=0.1, side=both, filter=no_mon, plan=p50, stop=gap1, exit=eod | 80/0/36/66 | 182 | 24.8% | 4.5% | 1.19 | -4.4% | 277 | 1.80 | 5.0% | 92.4 | 2/2 | 1.00 | 1.23 | -0.04 | 4 | 17.2% | 0.31 | 0.42 | 24.8% | 24.1% | 26.2% | 22.5%/18.9% | 17.4 (interpolated) | pass | 0.531 (unverified) | 0.33 |
| 22 | `cfg_0b44` | timeframe=1min, setup=D, gap_min=0.1, side=both, filter=with, plan=half, stop=gap1, exit=120m | 219/127/0/16 | 362 | 26.8% | 4.9% | 1.17 | -4.3% | 328 | 1.44 | 3.9% | 181.3 | 2/2 | 1.00 | 1.12 | 0.05 | 5 | 15.1% | 0.42 | 0.35 | 25.7% | 24.5% | 26.7% | 24.8%/20.2% | 10.5 (interpolated) | pass | 0.508 (unverified) | -0.25 |
| 23 | `cfg_a197` | timeframe=1min, setup=B, gap_min=0.4, side=both, filter=no_mon, plan=full, stop=gap1, exit=eod | 60/0/46/6 | 112 | 29.7% | 5.3% | 1.18 | -4.0% | 144 | 1.93 | 5.0% | 57.5 | 2/2 | 1.00 | 1.20 | -0.02 | 4 | 19.1% | 0.36 | 0.44 | 29.7% | 29.2% | 30.8% | 26.6%/21.7% | n/a (profitable_beyond_25.0x) | pass | 0.518 (unverified) | 0.74 |
| 24 | `cfg_df8d` | timeframe=1min, setup=D, gap_min=0.25, side=both, filter=no_mon, plan=trail, stop=gap1, exit=eod | 0/0/106/235 | 341 | 44.0% | 7.6% | 1.17 | -4.5% | 167 | 1.47 | 14.0% | 172.7 | 3/3 | 1.00 | 1.12 | 0.05 | 5 | 23.9% | 0.46 | 0.38 | 41.9% | 41.0% | 47.9% | 38.1%/30.5% | 16.1 (interpolated) | pass | 0.513 (unverified) | 0.44 |
| 25 | `cfg_25b3` | timeframe=1min, setup=A, gap_min=0.1, side=short, filter=no_mon, plan=full, stop=base, exit=eod | 50/0/2/174 | 226 | 14.6% | 2.8% | 1.20 | -2.1% | 325 | 1.93 | 1.0% | 112.6 | 2/2 | 1.00 | 1.20 | 0.01 | 5 | 9.4% | 0.34 | 0.53 | 13.8% | 13.0% | 7.7% | 13.5%/11.2% | 9.8 (interpolated) | pass | 0.556 (unverified) | -0.22 |
| 26 | `cfg_d827` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=with, plan=half, stop=base, exit=120m | 133/61/0/20 | 214 | 17.6% | 3.3% | 1.16 | -3.0% | 184 | 1.63 | 2.2% | 104.8 | 2/2 | 1.00 | 1.07 | 0.08 | 4 | 12.1% | 0.28 | 0.42 | 16.7% | 15.6% | 18.3% | 15.3%/11.9% | 11.9 (interpolated) | pass | 0.499 (unverified) | -0.05 |
| 27 | `cfg_c3ba` | timeframe=1min, setup=B, gap_min=0.1, side=both, filter=no_mon, plan=full, stop=base, exit=120m | 76/47/0/59 | 182 | 20.7% | 3.8% | 1.18 | -2.7% | 258 | 1.74 | 1.9% | 91.0 | 2/2 | 1.00 | 1.11 | 0.07 | 4 | 8.8% | 0.57 | 0.51 | 19.9% | 19.0% | 20.7% | 17.9%/14.5% | 15.1 (interpolated) | pass | 0.528 (unverified) | 0.59 |
| 28 | `cfg_7657` | timeframe=1min, setup=A, gap_min=0.25, side=both, filter=no_mon, plan=half, stop=base, exit=120m | 88/3/0/214 | 305 | 14.2% | 2.7% | 1.22 | -2.8% | 211 | 1.60 | 0.6% | 151.9 | 3/3 | 1.00 | 1.11 | 0.11 | 5 | 8.2% | 0.41 | 0.43 | 12.8% | 11.8% | 3.0% | 13.1%/11.3% | 7.2 (interpolated) | pass | 0.569 (unverified) | 0.12 |
| 29 | `cfg_9ace` | timeframe=1min, setup=C, gap_min=0.1, side=both, filter=no_mon, plan=p50, stop=gap1, exit=eod | 60/0/24/60 | 144 | 17.4% | 3.3% | 1.20 | -3.0% | 258 | 2.13 | 3.4% | 71.7 | 2/2 | 1.00 | 1.15 | 0.05 | 5 | 8.7% | 0.50 | 0.43 | 16.6% | 16.1% | 17.1% | 15.5%/13.2% | 16.0 (interpolated) | pass | 0.540 (unverified) | -0.14 |
| 30 | `cfg_8d5d` | timeframe=1min, setup=C, gap_min=0.1, side=both, filter=no_mon, plan=half, stop=gap1, exit=120m | 105/38/0/1 | 144 | 11.6% | 2.2% | 1.25 | -1.5% | 156 | 1.96 | 1.3% | 72.2 | 2/2 | 1.00 | 1.25 | -0.00 | 4 | 5.1% | 0.56 | 0.40 | 11.2% | 10.6% | 10.8% | 10.4%/8.7% | 11.2 (interpolated) | pass | 0.579 (unverified) | -0.17 |
| 31 | `cfg_55aa` | timeframe=1min, setup=D, gap_min=0.25, side=long, filter=no_mon, plan=half, stop=gap1, exit=eod | 95/0/24/11 | 130 | 20.3% | 3.8% | 1.12 | -4.0% | 279 | 1.88 | 3.2% | 65.4 | 3/3 | 1.00 | 1.11 | 0.00 | 5 | 10.7% | 0.47 | 0.45 | 19.6% | 19.3% | 25.4% | 18.4%/14.9% | 21.1 (interpolated) | pass | 0.465 (unverified) | 0.85 |
| 32 | `cfg_e071` | timeframe=1min, setup=D, gap_min=0.1, side=long, filter=no_mon, plan=half, stop=gap1, exit=eod | 124/0/24/16 | 164 | 20.5% | 3.8% | 1.11 | -3.8% | 279 | 1.79 | 3.3% | 81.6 | 2/2 | 1.00 | 0.91 | 0.20 | 5 | 11.3% | 0.45 | 0.44 | 19.7% | 18.9% | 25.9% | 17.8%/14.7% | 17.4 (interpolated) | pass | 0.464 (unverified) | 0.79 |
| 33 | `cfg_50b1` | timeframe=1min, setup=A, gap_min=0.4, side=both, filter=no_mon, plan=be50, stop=base, exit=120m | 23/23/0/157 | 203 | 17.7% | 3.3% | 1.15 | -2.6% | 153 | 1.93 | 1.1% | 102.5 | 2/2 | 1.00 | 1.27 | -0.12 | 5 | 12.2% | 0.28 | 0.59 | 17.1% | 16.4% | 10.3% | 15.9%/12.1% | 12.3 (interpolated) | pass | 0.495 (unverified) | 0.61 |
| 34 | `cfg_5bf1` | timeframe=1min, setup=D, gap_min=0.25, side=long, filter=no_mon, plan=p50, stop=gap1, exit=eod | 46/0/33/51 | 130 | 21.9% | 4.0% | 1.13 | -4.7% | 439 | 1.95 | 4.1% | 65.4 | 3/3 | 1.00 | 1.10 | 0.04 | 4 | 9.8% | 0.55 | 0.47 | 21.4% | 21.0% | 24.6% | 19.9%/15.2% | 22.1 (interpolated) | pass | 0.478 (unverified) | 0.84 |
| 35 | `cfg_294b` | timeframe=1min, setup=D, gap_min=0.1, side=both, filter=no_mon, plan=trail, stop=gap1, exit=eod | 0/0/116/334 | 450 | 46.7% | 8.0% | 1.12 | -6.8% | 156 | 1.40 | 16.1% | 226.4 | 2/2 | 1.00 | 1.05 | 0.06 | 5 | 24.8% | 0.47 | 0.38 | 44.1% | 43.1% | 50.4% | 41.6%/32.7% | 13.3 (interpolated) | pass | 0.465 (unverified) | 0.13 |
| 36 | `cfg_5a09` | timeframe=1min, setup=C, gap_min=0.1, side=both, filter=no_mon, plan=half, stop=gap1, exit=eod | 120/0/19/5 | 144 | 18.8% | 3.5% | 1.27 | -3.2% | 268 | 2.21 | 2.7% | 71.6 | 2/2 | 1.00 | 1.24 | 0.02 | 5 | 9.8% | 0.48 | 0.40 | 18.1% | 17.5% | 17.6% | 16.8%/14.3% | 17.5 (interpolated) | pass | 0.593 (unverified) | -0.22 |
| 37 | `cfg_e72f` | timeframe=1min, setup=A, gap_min=0.1, side=short, filter=none, plan=be50, stop=base, exit=eod | 48/0/3/229 | 280 | 13.7% | 2.6% | 1.13 | -2.0% | 325 | 1.82 | 1.1% | 139.7 | 2/2 | 1.00 | 1.07 | 0.07 | 5 | 9.6% | 0.29 | 0.57 | 12.6% | 11.3% | 4.7% | 12.3%/10.0% | 7.9 (interpolated) | pass | 0.474 (unverified) | -0.35 |
| 38 | `cfg_e7c1` | timeframe=1min, setup=A, gap_min=0.4, side=both, filter=no_mon, plan=full, stop=base, exit=120m | 24/23/0/156 | 203 | 17.1% | 3.2% | 1.11 | -2.8% | 153 | 1.85 | 1.2% | 102.4 | 2/2 | 1.00 | 1.21 | -0.10 | 5 | 11.9% | 0.28 | 0.61 | 16.5% | 15.6% | 11.0% | 16.2%/13.1% | 11.9 (interpolated) | pass | 0.446 (unverified) | 0.57 |
| 39 | `cfg_8c27` | timeframe=1min, setup=A, gap_min=0.1, side=both, filter=vol_hi, plan=full, stop=gap1, exit=120m | 72/102/0/37 | 211 | 28.7% | 5.2% | 1.11 | -4.3% | 259 | 1.57 | 3.4% | 105.3 | 2/2 | 1.00 | 0.74 | 0.38 | 3 | 13.2% | 0.54 | 0.49 | 27.9% | 27.2% | 15.3% | 25.8%/20.2% | 17.1 (interpolated) | pass | 0.457 (unverified) | -0.08 |
| 40 | `cfg_6693` | timeframe=1min, setup=D, gap_min=0.25, side=both, filter=no_mon, plan=full, stop=gap1, exit=120m | 113/200/0/20 | 333 | 29.4% | 5.3% | 1.13 | -3.7% | 284 | 1.46 | 5.3% | 164.9 | 3/3 | 1.00 | 1.24 | -0.11 | 3 | 10.7% | 0.64 | 0.39 | 27.7% | 26.3% | 29.6% | 26.2%/21.4% | 12.3 (interpolated) | pass | 0.474 (unverified) | 0.07 |
| 41 | `cfg_3798` | timeframe=1min, setup=A, gap_min=0.25, side=both, filter=no_mon, plan=none, stop=base, exit=120m | 0/63/0/242 | 305 | 21.0% | 3.9% | 1.16 | -3.3% | 152 | 1.72 | 2.1% | 153.5 | 3/3 | 1.00 | 0.92 | 0.24 | 5 | 12.7% | 0.38 | 0.54 | 19.9% | 18.9% | 10.1% | 19.3%/14.0% | 9.5 (interpolated) | pass | 0.507 (unverified) | 0.12 |
| 42 | `cfg_2ea1` | timeframe=1min, setup=D, gap_min=0.25, side=both, filter=with, plan=half, stop=gap1, exit=120m | 177/124/0/10 | 311 | 25.4% | 4.6% | 1.13 | -3.6% | 321 | 1.45 | 3.8% | 156.0 | 3/3 | 1.00 | 1.04 | 0.09 | 5 | 14.8% | 0.40 | 0.37 | 23.5% | 22.3% | 25.2% | 22.8%/18.7% | 11.2 (interpolated) | pass | 0.475 (unverified) | -0.31 |
| 43 | `cfg_9fdd` | timeframe=1min, setup=D, gap_min=0.1, side=long, filter=no_mon, plan=p50, stop=gap1, exit=eod | 59/0/33/72 | 164 | 21.6% | 4.0% | 1.10 | -4.2% | 438 | 1.83 | 4.2% | 81.7 | 2/2 | 1.00 | 0.95 | 0.15 | 4 | 10.3% | 0.52 | 0.48 | 21.0% | 20.5% | 25.2% | 19.8%/16.5% | 18.3 (interpolated) | pass | 0.446 (unverified) | 0.77 |
| 44 | `cfg_7eda` | timeframe=1min, setup=D, gap_min=0.25, side=both, filter=no_mon, plan=none, stop=gap1, exit=eod | 0/0/281/60 | 341 | 66.9% | 10.8% | 1.15 | -6.6% | 131 | 1.47 | 23.4% | 173.7 | 3/3 | 1.00 | 1.08 | 0.06 | 5 | 29.5% | 0.56 | 0.43 | 66.2% | 61.3% | 67.5% | 56.6%/47.3% | 21.8 (interpolated) | pass | 0.492 (unverified) | 0.25 |
| 45 | `cfg_9edf` | timeframe=1min, setup=D, gap_min=0.1, side=both, filter=with, plan=half, stop=gap1, exit=eod | 263/0/71/28 | 362 | 33.2% | 5.9% | 1.11 | -4.9% | 218 | 1.43 | 9.0% | 182.5 | 2/2 | 1.00 | 1.10 | 0.01 | 5 | 19.4% | 0.35 | 0.33 | 31.2% | 30.1% | 38.0% | 29.2%/23.9% | 12.8 (interpolated) | pass | 0.462 (unverified) | 0.45 |
| 46 | `cfg_5630` | timeframe=1min, setup=C, gap_min=0.1, side=both, filter=no_mon, plan=full, stop=gap1, exit=120m | 71/71/0/2 | 144 | 15.2% | 2.9% | 1.12 | -2.5% | 248 | 1.87 | 1.8% | 71.8 | 2/2 | 1.00 | 0.91 | 0.21 | 4 | 6.2% | 0.59 | 0.53 | 14.6% | 13.9% | 14.1% | 13.9%/10.8% | 14.6 (interpolated) | pass | 0.462 (unverified) | 0.05 |
| 47 | `cfg_c970` | timeframe=1min, setup=C, gap_min=0.1, side=both, filter=no_mon, plan=p50, stop=gap1, exit=120m | 49/52/0/43 | 144 | 12.0% | 2.3% | 1.14 | -1.8% | 227 | 1.99 | 1.5% | 72.3 | 2/2 | 1.00 | 1.16 | -0.02 | 4 | 5.0% | 0.58 | 0.52 | 11.0% | 10.4% | 11.7% | 10.4%/8.5% | 11.4 (interpolated) | pass | 0.486 (unverified) | -0.02 |
| 48 | `cfg_cedd` | timeframe=1min, setup=A, gap_min=0.1, side=short, filter=with, plan=be50, stop=base, exit=120m | 37/9/0/182 | 228 | 9.8% | 1.9% | 1.09 | -1.4% | 560 | 1.78 | 0.6% | 113.0 | 2/2 | 1.00 | 1.03 | 0.06 | 4 | 6.3% | 0.35 | 0.56 | 8.8% | 8.0% | 3.5% | 8.6%/7.0% | 7.0 (interpolated) | pass | 0.426 (unverified) | -0.24 |
| 49 | `cfg_aacc` | timeframe=1min, setup=C, gap_min=0.25, side=both, filter=no_mon, plan=half, stop=gap1, exit=120m | 95/38/0/0 | 133 | 11.4% | 2.2% | 1.23 | -1.3% | 164 | 1.98 | 1.2% | 66.7 | 3/3 | 1.00 | 1.24 | -0.01 | 4 | 4.9% | 0.57 | 0.41 | 10.9% | 10.3% | 10.5% | 10.3%/8.7% | 11.9 (interpolated) | pass | 0.568 (unverified) | -0.23 |
| 50 | `cfg_ae33` | timeframe=1min, setup=B, gap_min=0.1, side=both, filter=no_mon, plan=half, stop=gap1, exit=eod | 142/0/27/13 | 182 | 20.3% | 3.8% | 1.10 | -4.0% | 285 | 1.67 | 3.8% | 92.2 | 2/2 | 1.00 | 1.12 | -0.03 | 5 | 11.7% | 0.38 | 0.36 | 19.5% | 18.5% | 21.9% | 17.1%/13.8% | 14.7 (interpolated) | pass | 0.453 (unverified) | 0.29 |
| 51 | `cfg_4aaf` | timeframe=1min, setup=C, gap_min=0.25, side=both, filter=no_mon, plan=half, stop=gap1, exit=eod | 110/0/19/4 | 133 | 18.4% | 3.4% | 1.24 | -3.2% | 297 | 2.21 | 2.7% | 66.1 | 3/3 | 1.00 | 1.23 | 0.01 | 5 | 9.5% | 0.48 | 0.41 | 17.9% | 17.2% | 17.3% | 17.0%/14.2% | 19.0 (interpolated) | pass | 0.575 (unverified) | -0.29 |
| 52 | `cfg_596f` | timeframe=1min, setup=B, gap_min=0.4, side=both, filter=no_mon, plan=full, stop=base, exit=120m | 35/38/0/39 | 112 | 17.9% | 3.3% | 1.15 | -2.3% | 207 | 1.97 | 1.4% | 56.3 | 2/2 | 1.00 | 1.09 | 0.06 | 5 | 10.0% | 0.44 | 0.57 | 17.6% | 17.1% | 18.5% | 16.3%/12.4% | 20.9 (interpolated) | pass | 0.495 (unverified) | 0.68 |
| 53 | `cfg_7e90` | timeframe=1min, setup=B, gap_min=0.1, side=both, filter=no_mon, plan=half, stop=gap1, exit=120m | 124/48/0/10 | 182 | 15.8% | 3.0% | 1.14 | -1.6% | 145 | 1.69 | 1.8% | 90.7 | 2/2 | 1.00 | 1.13 | 0.02 | 5 | 9.7% | 0.39 | 0.41 | 15.2% | 14.4% | 17.3% | 14.6%/12.6% | 11.9 (interpolated) | pass | 0.488 (unverified) | 0.33 |
| 54 | `cfg_3b9d` | timeframe=1min, setup=A, gap_min=0.1, side=both, filter=with, plan=p50, stop=base, exit=120m | 50/21/0/284 | 355 | 13.5% | 2.6% | 1.08 | -3.7% | 209 | 1.55 | 1.2% | 176.4 | 2/2 | 1.00 | 1.02 | 0.05 | 4 | 7.8% | 0.41 | 0.58 | 11.5% | 10.4% | 0.8% | 11.8%/9.3% | 6.0 (interpolated) | pass | 0.417 (unverified) | -0.83 |
| 55 | `cfg_5452` | timeframe=1min, setup=D, gap_min=0.25, side=short, filter=on_in, plan=none, stop=gap1, exit=eod | 0/0/103/21 | 124 | 33.4% | 5.9% | 1.08 | -4.9% | 187 | 1.86 | 8.6% | 61.1 | 3/3 | 1.00 | 0.72 | 0.36 | 5 | 15.6% | 0.51 | 0.60 | 32.9% | 32.4% | 34.4% | 30.4%/25.2% | n/a (profitable_beyond_25.0x) | pass | 0.418 (unverified) | 0.10 |
| 56 | `cfg_8a86` | timeframe=1min, setup=B, gap_min=0.4, side=both, filter=no_mon, plan=none, stop=gap1, exit=eod | 0/0/103/10 | 113 | 34.4% | 6.1% | 1.05 | -4.5% | 405 | 1.83 | 8.2% | 58.1 | 2/2 | 1.00 | 0.96 | 0.09 | 4 | 18.3% | 0.47 | 0.58 | 33.8% | 33.3% | 38.7% | 31.3%/24.5% | n/a (profitable_beyond_25.0x) | pass | 0.396 (unverified) | 0.50 |
| 57 | `cfg_ed95` | timeframe=1min, setup=A, gap_min=0.25, side=both, filter=vol_hi, plan=full, stop=gap1, exit=120m | 50/101/0/27 | 178 | 26.7% | 4.8% | 1.06 | -4.6% | 246 | 1.60 | 3.2% | 88.4 | 3/3 | 1.00 | 0.78 | 0.29 | 3 | 10.2% | 0.62 | 0.52 | 25.6% | 25.2% | 13.7% | 22.9%/15.9% | 18.2 (interpolated) | pass | 0.408 (unverified) | -0.10 |
| 58 | `cfg_9ffb` | timeframe=1min, setup=A, gap_min=0.1, side=both, filter=with, plan=be50, stop=base, exit=120m | 50/21/0/284 | 355 | 16.0% | 3.0% | 1.08 | -4.1% | 209 | 1.63 | 1.2% | 176.6 | 2/2 | 1.00 | 1.03 | 0.04 | 5 | 9.8% | 0.38 | 0.60 | 14.9% | 13.5% | 1.9% | 14.8%/11.8% | 6.8 (interpolated) | pass | 0.410 (unverified) | -0.82 |
| 59 | `cfg_3a3e` | timeframe=1min, setup=D, gap_min=0.4, side=both, filter=no_mon, plan=trail, stop=gap1, exit=eod | 0/0/97/134 | 231 | 34.9% | 6.2% | 1.07 | -4.9% | 165 | 1.51 | 11.5% | 117.8 | 2/2 | 1.00 | 1.11 | -0.04 | 5 | 23.9% | 0.31 | 0.43 | 33.6% | 32.9% | 39.1% | 31.5%/24.6% | 18.9 (interpolated) | pass | 0.426 (unverified) | 0.06 |
| 60 | `cfg_48b1` | timeframe=1min, setup=D, gap_min=0.25, side=both, filter=no_mon, plan=trail, stop=gap1, exit=120m | 0/214/0/127 | 341 | 32.1% | 5.7% | 1.13 | -3.8% | 279 | 1.46 | 6.0% | 168.5 | 3/3 | 1.00 | 1.04 | 0.09 | 4 | 15.5% | 0.52 | 0.41 | 31.0% | 29.6% | 32.4% | 29.2%/24.5% | 13.0 (interpolated) | pass | 0.479 (unverified) | 0.45 |
| 61 | `cfg_3694` | timeframe=1min, setup=B, gap_min=0.25, side=both, filter=no_mon, plan=half, stop=gap1, exit=eod | 126/0/27/9 | 162 | 20.4% | 3.8% | 1.11 | -4.0% | 285 | 1.70 | 3.7% | 82.2 | 3/3 | 1.00 | 1.10 | 0.01 | 5 | 11.6% | 0.38 | 0.35 | 19.6% | 18.7% | 21.9% | 17.7%/14.2% | 16.3 (interpolated) | pass | 0.460 (unverified) | 0.24 |
| 62 | `cfg_e86d` | timeframe=1min, setup=A, gap_min=0.1, side=both, filter=vol_hi, plan=full, stop=base, exit=120m | 38/20/0/153 | 211 | 15.1% | 2.9% | 1.06 | -2.6% | 501 | 1.78 | 0.9% | 104.9 | 2/2 | 1.00 | 0.94 | 0.12 | 4 | 9.3% | 0.38 | 0.67 | 14.4% | 13.4% | 7.3% | 14.2%/10.7% | 10.6 (interpolated) | pass | 0.385 (unverified) | -0.16 |
| 63 | `cfg_f7c8` | timeframe=1min, setup=A, gap_min=0.1, side=both, filter=vol_hi, plan=be50, stop=base, exit=120m | 32/20/0/159 | 211 | 15.1% | 2.9% | 1.07 | -2.5% | 501 | 1.87 | 0.9% | 104.9 | 2/2 | 1.00 | 0.93 | 0.15 | 4 | 9.8% | 0.35 | 0.67 | 14.1% | 13.2% | 6.7% | 13.5%/9.8% | 10.4 (interpolated) | pass | 0.401 (unverified) | -0.06 |
| 64 | `cfg_821c` | timeframe=1min, setup=B, gap_min=0.1, side=both, filter=no_mon, plan=none, stop=gap1, exit=eod | 0/0/161/40 | 201 | 44.3% | 7.6% | 1.10 | -6.1% | 159 | 1.63 | 13.4% | 101.8 | 2/2 | 1.00 | 1.05 | 0.05 | 5 | 16.6% | 0.63 | 0.51 | 43.1% | 42.6% | 45.2% | 38.2%/28.9% | n/a (profitable_beyond_25.0x) | pass | 0.441 (unverified) | 0.58 |
| 65 | `cfg_beae` | timeframe=1min, setup=D, gap_min=0.1, side=both, filter=on_in, plan=p50, stop=gap1, exit=eod | 92/0/42/121 | 255 | 20.3% | 3.8% | 1.13 | -3.5% | 327 | 1.59 | 6.1% | 127.4 | 2/2 | 1.00 | 0.64 | 0.48 | 5 | 11.7% | 0.38 | 0.40 | 19.3% | 17.5% | 19.1% | 17.5%/13.8% | 11.3 (interpolated) | pass | 0.474 (unverified) | -0.41 |
| 66 | `cfg_0f06` | timeframe=1min, setup=B, gap_min=0.25, side=both, filter=no_mon, plan=half, stop=gap1, exit=120m | 108/48/0/6 | 162 | 15.8% | 3.0% | 1.16 | -1.7% | 167 | 1.74 | 1.8% | 80.7 | 3/3 | 1.00 | 1.11 | 0.05 | 5 | 9.5% | 0.40 | 0.41 | 15.2% | 14.5% | 17.3% | 14.5%/12.1% | 13.2 (interpolated) | pass | 0.500 (unverified) | 0.25 |
| 67 | `cfg_e4ff` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=no_mon, plan=full, stop=gap1, exit=eod | 131/0/76/33 | 240 | 27.8% | 5.0% | 1.03 | -5.2% | 313 | 1.50 | 9.1% | 119.2 | 2/2 | 1.00 | 0.84 | 0.19 | 5 | 14.6% | 0.43 | 0.43 | 26.8% | 25.8% | 28.7% | 24.8%/18.8% | 15.0 (interpolated) | pass | 0.392 (unverified) | 0.07 |
| 68 | `cfg_8968` | timeframe=1min, setup=A, gap_min=0.1, side=short, filter=with, plan=be50, stop=base, exit=eod | 41/0/3/184 | 228 | 10.9% | 2.1% | 1.08 | -1.5% | 570 | 1.84 | 0.9% | 113.2 | 2/2 | 1.00 | 1.05 | 0.04 | 4 | 6.6% | 0.40 | 0.62 | 10.2% | 9.2% | 4.7% | 10.2%/8.1% | 7.7 (interpolated) | pass | 0.415 (unverified) | -0.18 |
| 69 | `cfg_b222` | timeframe=1min, setup=B, gap_min=0.25, side=both, filter=no_mon, plan=none, stop=gap1, exit=eod | 0/0/144/24 | 168 | 44.8% | 7.7% | 1.14 | -7.2% | 137 | 1.76 | 11.8% | 85.1 | 3/3 | 1.00 | 1.06 | 0.08 | 5 | 16.5% | 0.63 | 0.51 | 44.2% | 43.9% | 46.4% | 39.2%/29.7% | n/a (profitable_beyond_25.0x) | pass | 0.483 (unverified) | 0.64 |
| 70 | `cfg_61dd` | timeframe=1min, setup=D, gap_min=0.1, side=both, filter=with, plan=none, stop=gap1, exit=eod | 0/0/313/89 | 402 | 66.0% | 10.7% | 1.10 | -7.6% | 127 | 1.38 | 26.5% | 204.4 | 2/2 | 1.00 | 0.87 | 0.22 | 5 | 38.0% | 0.36 | 0.45 | 64.7% | 62.0% | 65.3% | 60.3%/45.4% | 18.1 (interpolated) | pass | 0.446 (unverified) | 0.74 |
| 71 | `cfg_4f69` | timeframe=1min, setup=D, gap_min=0.1, side=both, filter=on_in, plan=half, stop=gap1, exit=eod | 197/0/35/23 | 255 | 21.3% | 3.9% | 1.26 | -3.7% | 322 | 1.62 | 4.8% | 128.0 | 2/2 | 1.00 | 0.78 | 0.48 | 5 | 11.1% | 0.43 | 0.27 | 19.9% | 18.4% | 20.6% | 18.2%/14.2% | 11.6 (interpolated) | pass | 0.583 (unverified) | -0.54 |
| 72 | `cfg_ce01` | timeframe=1min, setup=B, gap_min=0.1, side=short, filter=with, plan=be50, stop=gap1, exit=120m | 41/32/0/31 | 104 | 10.8% | 2.1% | 1.04 | -1.9% | 318 | 1.99 | 1.2% | 51.2 | 2/2 | 1.00 | 0.93 | 0.10 | 5 | 5.6% | 0.48 | 0.59 | 10.4% | 10.0% | 11.2% | 9.9%/7.6% | 15.4 (interpolated) | pass | 0.382 (unverified) | 0.00 |
| 73 | `cfg_bc69` | timeframe=1min, setup=D, gap_min=0.1, side=both, filter=with, plan=p50, stop=gap1, exit=120m | 80/175/0/107 | 362 | 24.7% | 4.5% | 1.05 | -4.3% | 345 | 1.41 | 4.9% | 180.2 | 2/2 | 1.00 | 0.98 | 0.07 | 4 | 14.0% | 0.41 | 0.41 | 23.2% | 22.2% | 24.5% | 22.0%/18.6% | 9.4 (interpolated) | pass | 0.406 (unverified) | -0.26 |
| 74 | `cfg_5ec4` | timeframe=1min, setup=B, gap_min=0.1, side=short, filter=with, plan=full, stop=gap1, exit=120m | 52/44/0/8 | 104 | 11.5% | 2.2% | 1.04 | -1.9% | 187 | 1.85 | 1.5% | 51.1 | 2/2 | 1.00 | 0.96 | 0.07 | 5 | 5.4% | 0.53 | 0.55 | 11.1% | 10.8% | 12.6% | 10.2%/8.4% | 16.1 (interpolated) | pass | 0.385 (unverified) | 0.05 |
| 75 | `cfg_d0fa` | timeframe=1min, setup=D, gap_min=0.1, side=long, filter=no_mon, plan=full, stop=gap1, exit=eod | 94/0/43/27 | 164 | 27.5% | 5.0% | 1.05 | -4.0% | 193 | 1.72 | 5.3% | 81.4 | 2/2 | 1.00 | 0.96 | 0.09 | 5 | 9.0% | 0.67 | 0.52 | 27.1% | 26.4% | 28.1% | 23.7%/18.2% | 22.9 (interpolated) | pass | 0.405 (unverified) | 0.80 |
| 76 | `cfg_a9b9` | timeframe=1min, setup=B, gap_min=0.1, side=both, filter=no_mon, plan=trail, stop=gap1, exit=eod | 0/0/52/149 | 201 | 25.0% | 4.6% | 1.00 | -4.6% | 190 | 1.54 | 7.5% | 100.8 | 2/2 | 1.00 | 1.02 | -0.02 | 5 | 16.0% | 0.36 | 0.46 | 23.4% | 22.4% | 28.2% | 22.2%/17.2% | 15.6 (interpolated) | pass | 0.364 (unverified) | 0.22 |
| 77 | `cfg_37e5` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=on_in, plan=none, stop=gap1, exit=eod | 0/0/125/41 | 166 | 37.6% | 6.6% | 1.06 | -3.4% | 307 | 1.71 | 10.8% | 82.0 | 2/2 | 1.00 | 0.85 | 0.21 | 4 | 19.2% | 0.44 | 0.56 | 37.0% | 36.7% | 37.2% | 34.2%/28.8% | n/a (profitable_beyond_25.0x) | pass | 0.403 (unverified) | 0.03 |
| 78 | `cfg_cfec` | timeframe=1min, setup=B, gap_min=0.25, side=both, filter=no_mon, plan=p50, stop=base, exit=120m | 47/34/0/81 | 162 | 14.3% | 2.7% | 1.06 | -2.4% | 227 | 1.69 | 1.6% | 81.1 | 3/3 | 1.00 | 1.00 | 0.06 | 5 | 7.9% | 0.45 | 0.58 | 13.8% | 13.1% | 15.1% | 12.4%/9.7% | 11.8 (interpolated) | pass | 0.399 (unverified) | 0.53 |
| 79 | `cfg_e777` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=with, plan=half, stop=base, exit=eod | 157/0/27/30 | 214 | 18.1% | 3.4% | 1.04 | -4.0% | 312 | 1.53 | 4.4% | 105.3 | 2/2 | 1.00 | 1.04 | -0.00 | 5 | 12.8% | 0.26 | 0.45 | 16.9% | 15.9% | 19.3% | 15.9%/12.8% | 12.1 (interpolated) | pass | 0.399 (unverified) | 0.06 |
| 80 | `cfg_67c1` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=with, plan=full, stop=gap1, exit=eod | 110/0/81/23 | 214 | 26.0% | 4.7% | 1.02 | -6.1% | 313 | 1.52 | 9.2% | 106.0 | 2/2 | 1.00 | 0.93 | 0.09 | 5 | 16.5% | 0.33 | 0.45 | 25.6% | 24.9% | 26.1% | 23.6%/19.0% | 17.0 (interpolated) | pass | 0.381 (unverified) | 0.26 |
| 81 | `cfg_44bd` | timeframe=1min, setup=D, gap_min=0.4, side=both, filter=no_mon, plan=p50, stop=gap1, exit=120m | 39/150/0/39 | 228 | 23.2% | 4.3% | 1.09 | -3.3% | 286 | 1.54 | 4.0% | 113.7 | 2/2 | 1.00 | 1.15 | -0.06 | 4 | 11.7% | 0.46 | 0.44 | 21.9% | 20.0% | 22.3% | 20.1%/16.4% | 13.4 (interpolated) | pass | 0.439 (unverified) | -0.28 |
| 82 | `cfg_22a4` | timeframe=1min, setup=D, gap_min=0.1, side=both, filter=with, plan=full, stop=gap1, exit=eod | 179/0/136/47 | 362 | 41.6% | 7.2% | 1.05 | -7.4% | 313 | 1.38 | 15.3% | 183.6 | 2/2 | 1.00 | 0.97 | 0.08 | 4 | 24.4% | 0.38 | 0.43 | 40.5% | 39.1% | 42.7% | 38.2%/31.1% | 15.2 (interpolated) | pass | 0.405 (unverified) | 0.50 |
| 83 | `cfg_9c1c` | timeframe=1min, setup=B, gap_min=0.1, side=both, filter=no_mon, plan=p50, stop=base, exit=120m | 57/34/0/91 | 182 | 14.3% | 2.7% | 1.04 | -2.4% | 215 | 1.64 | 1.6% | 90.5 | 2/2 | 1.00 | 0.88 | 0.16 | 5 | 8.3% | 0.42 | 0.58 | 13.6% | 13.2% | 15.3% | 12.9%/10.1% | 10.9 (interpolated) | pass | 0.386 (unverified) | 0.63 |
| 84 | `cfg_190d` | timeframe=1min, setup=D, gap_min=0.25, side=both, filter=no_mon, plan=none, stop=gap1, exit=120m | 0/317/0/24 | 341 | 34.2% | 6.1% | 1.09 | -4.3% | 313 | 1.42 | 7.1% | 169.1 | 3/3 | 1.00 | 0.89 | 0.20 | 4 | 16.7% | 0.51 | 0.43 | 32.2% | 31.0% | 35.2% | 30.8%/25.7% | 13.8 (interpolated) | pass | 0.436 (unverified) | 0.57 |
| 85 | `cfg_c2e6` | timeframe=1min, setup=A, gap_min=0.25, side=both, filter=no_mon, plan=none, stop=base, exit=eod | 0/0/49/256 | 305 | 27.9% | 5.0% | 1.06 | -4.1% | 206 | 1.83 | 5.1% | 156.2 | 3/3 | 1.00 | 0.94 | 0.12 | 5 | 17.1% | 0.33 | 0.66 | 26.9% | 25.1% | 16.5% | 25.1%/20.2% | 12.3 (interpolated) | pass | 0.382 (unverified) | 0.24 |
| 86 | `cfg_114a` | timeframe=1min, setup=B, gap_min=0.1, side=short, filter=with, plan=full, stop=base, exit=120m | 48/26/0/30 | 104 | 10.5% | 2.0% | 1.02 | -2.5% | 187 | 1.82 | 1.1% | 51.3 | 2/2 | 1.00 | 1.02 | -0.00 | 5 | 6.2% | 0.41 | 0.60 | 10.2% | 9.8% | 12.2% | 9.7%/7.2% | 14.9 (interpolated) | pass | 0.361 (unverified) | 0.14 |
| 87 | `cfg_a8d5` | timeframe=1min, setup=A, gap_min=0.1, side=both, filter=no_mon, plan=none, stop=base, exit=eod | 0/0/55/309 | 364 | 25.2% | 4.6% | 0.94 | -5.6% | 209 | 1.61 | 5.8% | 186.6 | 2/2 | 1.00 | 0.99 | -0.05 | 5 | 13.9% | 0.40 | 0.75 | 22.8% | 21.6% | 14.5% | 22.5%/16.6% | 9.2 (interpolated) | pass | 0.259 (unverified) | -0.08 |
| 88 | `cfg_f2d9` | timeframe=1min, setup=B, gap_min=0.25, side=both, filter=no_mon, plan=trail, stop=gap1, exit=120m | 0/105/0/63 | 168 | 19.2% | 3.6% | 1.04 | -2.5% | 125 | 1.62 | 3.0% | 84.0 | 3/3 | 1.00 | 1.00 | 0.03 | 5 | 10.4% | 0.46 | 0.45 | 17.4% | 17.0% | 20.9% | 16.5%/13.7% | 15.6 (interpolated) | pass | 0.395 (unverified) | 0.37 |
| 89 | `cfg_c62a` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=with, plan=full, stop=base, exit=eod | 108/0/70/36 | 214 | 23.1% | 4.2% | 1.00 | -4.2% | 268 | 1.48 | 8.5% | 106.0 | 2/2 | 1.00 | 0.88 | 0.13 | 5 | 15.3% | 0.29 | 0.48 | 22.4% | 21.3% | 21.7% | 20.5%/15.1% | 14.7 (interpolated) | pass | 0.362 (unverified) | 0.29 |
| 90 | `cfg_da3a` | timeframe=1min, setup=C, gap_min=0.1, side=both, filter=none, plan=full, stop=gap1, exit=120m | 85/91/0/2 | 178 | 16.0% | 3.0% | 1.04 | -3.1% | 447 | 1.68 | 2.3% | 89.0 | 2/2 | 1.00 | 0.70 | 0.34 | 4 | 7.2% | 0.55 | 0.57 | 14.9% | 14.2% | 13.1% | 14.1%/10.8% | 12.3 (interpolated) | pass | 0.387 (unverified) | -0.04 |
| 91 | `cfg_6208` | timeframe=1min, setup=D, gap_min=0.25, side=short, filter=with, plan=trail, stop=gap1, exit=120m | 0/129/0/60 | 189 | 20.1% | 3.7% | 1.09 | -3.3% | 184 | 1.65 | 3.4% | 92.5 | 3/3 | 1.00 | 0.84 | 0.25 | 5 | 10.9% | 0.46 | 0.49 | 19.4% | 18.9% | 18.6% | 18.4%/14.6% | 14.4 (interpolated) | pass | 0.436 (unverified) | 0.32 |
| 92 | `cfg_5eb6` | timeframe=1min, setup=B, gap_min=0.4, side=both, filter=with, plan=full, stop=base, exit=120m | 34/29/0/38 | 101 | 15.0% | 2.8% | 1.03 | -2.6% | 345 | 1.91 | 1.2% | 50.4 | 2/2 | 1.00 | 0.94 | 0.10 | 5 | 8.8% | 0.41 | 0.68 | 14.6% | 14.4% | 15.9% | 13.8%/10.7% | 20.0 (interpolated) | pass | 0.363 (unverified) | 0.36 |
| 93 | `cfg_cf3a` | timeframe=1min, setup=A, gap_min=0.1, side=both, filter=on_ext, plan=be50, stop=base, exit=120m | 32/22/0/229 | 283 | 15.7% | 3.0% | 1.02 | -4.0% | 301 | 1.70 | 1.2% | 141.3 | 2/2 | 1.00 | 0.94 | 0.08 | 5 | 11.1% | 0.30 | 0.66 | 14.8% | 13.8% | 2.0% | 14.3%/11.3% | 8.1 (interpolated) | pass | 0.352 (unverified) | -0.22 |
| 94 | `cfg_46eb` | timeframe=1min, setup=C, gap_min=0.25, side=both, filter=no_mon, plan=p50, stop=gap1, exit=eod | 53/0/24/56 | 133 | 16.7% | 3.1% | 1.17 | -3.1% | 264 | 2.12 | 3.4% | 66.1 | 3/3 | 1.00 | 1.20 | -0.04 | 5 | 8.2% | 0.51 | 0.44 | 16.2% | 15.8% | 16.7% | 14.7%/12.0% | 16.6 (interpolated) | pass | 0.509 (unverified) | -0.19 |
| 95 | `cfg_1289` | timeframe=1min, setup=B, gap_min=0.1, side=both, filter=no_mon, plan=trail, stop=gap1, exit=120m | 0/116/0/85 | 201 | 19.6% | 3.6% | 1.03 | -2.7% | 157 | 1.55 | 3.4% | 100.4 | 2/2 | 1.00 | 1.02 | 0.01 | 5 | 12.2% | 0.37 | 0.45 | 18.4% | 16.8% | 19.9% | 15.7%/12.4% | 12.9 (interpolated) | pass | 0.389 (unverified) | 0.29 |
| 96 | `cfg_6304` | timeframe=1min, setup=B, gap_min=0.1, side=short, filter=with, plan=p50, stop=gap1, exit=120m | 41/32/0/31 | 104 | 9.3% | 1.8% | 0.99 | -2.0% | 350 | 1.87 | 1.2% | 51.5 | 2/2 | 1.00 | 0.86 | 0.14 | 4 | 4.7% | 0.50 | 0.60 | 8.9% | 8.6% | 10.0% | 8.3%/7.0% | 13.4 (interpolated) | pass | 0.349 (unverified) | 0.18 |
| 97 | `cfg_2c15` | timeframe=1min, setup=A, gap_min=0.1, side=both, filter=with, plan=be50, stop=base, exit=eod | 59/0/5/291 | 355 | 16.9% | 3.2% | 1.02 | -4.0% | 209 | 1.63 | 1.7% | 177.2 | 2/2 | 1.00 | 1.04 | -0.02 | 5 | 11.5% | 0.31 | 0.67 | 16.0% | 14.9% | 3.4% | 16.5%/13.0% | 7.3 (interpolated) | pass | 0.345 (unverified) | -0.50 |
| 98 | `cfg_1120` | timeframe=1min, setup=D, gap_min=0.1, side=both, filter=no_mon, plan=none, stop=gap1, exit=eod | 0/0/334/116 | 450 | 67.7% | 10.9% | 1.08 | -9.3% | 152 | 1.37 | 28.5% | 229.4 | 2/2 | 1.00 | 1.02 | 0.07 | 5 | 34.4% | 0.49 | 0.42 | 66.1% | 58.8% | 67.7% | 57.3%/40.1% | 16.6 (interpolated) | pass | 0.432 (unverified) | 0.29 |
| 99 | `cfg_b15a` | timeframe=1min, setup=A, gap_min=0.25, side=short, filter=no_mon, plan=none, stop=base, exit=120m | 0/35/0/149 | 184 | 11.1% | 2.1% | 0.98 | -2.0% | 561 | 1.81 | 1.2% | 91.7 | 3/3 | 1.00 | 0.73 | 0.25 | 4 | 5.1% | 0.54 | 0.70 | 10.1% | 9.4% | 6.4% | 9.8%/7.5% | 9.5 (interpolated) | pass | 0.307 (unverified) | -0.03 |
| 100 | `cfg_7fe9` | timeframe=1min, setup=B, gap_min=0.25, side=both, filter=no_mon, plan=trail, stop=gap1, exit=eod | 0/0/48/120 | 168 | 24.0% | 4.4% | 1.00 | -4.1% | 263 | 1.59 | 6.8% | 84.1 | 3/3 | 1.00 | 1.00 | 0.01 | 5 | 14.8% | 0.38 | 0.45 | 23.2% | 21.7% | 28.5% | 20.8%/15.9% | 17.6 (interpolated) | pass | 0.371 (unverified) | 0.30 |
| 101 | `cfg_5d0f` | timeframe=1min, setup=B, gap_min=0.1, side=short, filter=with, plan=be50, stop=base, exit=120m | 37/18/0/49 | 104 | 9.5% | 1.8% | 0.98 | -2.3% | 303 | 1.92 | 0.9% | 51.3 | 2/2 | 1.00 | 0.93 | 0.05 | 5 | 6.2% | 0.35 | 0.67 | 9.1% | 8.7% | 11.2% | 8.8%/7.0% | 13.4 (interpolated) | pass | 0.321 (unverified) | 0.02 |
| 102 | `cfg_926f` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=with, plan=p50, stop=gap1, exit=120m | 49/104/0/61 | 214 | 14.8% | 2.8% | 0.99 | -2.9% | 184 | 1.54 | 2.9% | 104.6 | 2/2 | 1.00 | 0.90 | 0.09 | 4 | 9.6% | 0.33 | 0.45 | 14.5% | 14.2% | 15.0% | 14.0%/11.7% | 10.9 (interpolated) | pass | 0.357 (unverified) | 0.05 |
| 103 | `cfg_a8e4` | timeframe=1min, setup=B, gap_min=0.1, side=both, filter=no_mon, plan=full, stop=base, exit=eod | 95/0/14/73 | 182 | 22.7% | 4.2% | 1.06 | -6.0% | 266 | 1.64 | 3.3% | 90.6 | 2/2 | 1.00 | 1.10 | -0.04 | 4 | 10.1% | 0.56 | 0.54 | 20.9% | 20.5% | 21.4% | 19.5%/15.3% | 16.5 (interpolated) | pass | 0.406 (unverified) | 0.47 |
| 104 | `cfg_5995` | timeframe=1min, setup=D, gap_min=0.25, side=short, filter=on_in, plan=none, stop=base, exit=eod | 0/0/95/29 | 124 | 33.0% | 5.9% | 1.07 | -5.7% | 326 | 1.84 | 8.1% | 60.9 | 3/3 | 1.00 | 0.71 | 0.36 | 5 | 20.4% | 0.35 | 0.61 | 32.5% | 32.0% | 33.8% | 30.6%/24.8% | n/a (profitable_beyond_25.0x) | pass | 0.405 (unverified) | 0.16 |
| 105 | `cfg_d824` | timeframe=1min, setup=B, gap_min=0.25, side=both, filter=no_mon, plan=none, stop=gap1, exit=120m | 0/159/0/9 | 168 | 23.3% | 4.3% | 1.06 | -3.3% | 123 | 1.68 | 3.6% | 83.8 | 3/3 | 1.00 | 0.95 | 0.11 | 5 | 9.2% | 0.61 | 0.52 | 22.5% | 21.9% | 24.1% | 20.5%/15.7% | 18.6 (interpolated) | pass | 0.409 (unverified) | 0.38 |
| 106 | `cfg_5e7f` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=with, plan=p50, stop=base, exit=120m | 49/91/0/74 | 214 | 14.3% | 2.7% | 0.98 | -3.7% | 370 | 1.53 | 2.8% | 104.4 | 2/2 | 1.00 | 0.89 | 0.09 | 4 | 9.2% | 0.36 | 0.46 | 13.4% | 12.9% | 15.2% | 13.0%/10.5% | 10.4 (interpolated) | pass | 0.352 (unverified) | -0.08 |
| 107 | `cfg_61f5` | timeframe=1min, setup=D, gap_min=0.1, side=both, filter=with, plan=p50, stop=gap1, exit=eod | 116/0/92/154 | 362 | 29.7% | 5.3% | 0.98 | -6.9% | 270 | 1.40 | 11.8% | 182.3 | 2/2 | 1.00 | 1.00 | -0.02 | 5 | 17.9% | 0.34 | 0.43 | 29.0% | 27.8% | 31.0% | 26.7%/21.5% | 11.5 (interpolated) | pass | 0.351 (unverified) | 0.48 |
| 108 | `cfg_cc59` | timeframe=1min, setup=D, gap_min=0.25, side=both, filter=with, plan=half, stop=gap1, exit=eod | 218/0/71/22 | 311 | 30.2% | 5.4% | 1.04 | -5.0% | 231 | 1.42 | 8.8% | 156.2 | 3/3 | 1.00 | 1.11 | -0.07 | 5 | 16.3% | 0.39 | 0.36 | 29.4% | 27.2% | 33.1% | 27.3%/20.8% | 13.3 (interpolated) | pass | 0.402 (unverified) | 0.41 |
| 109 | `cfg_d14c` | timeframe=1min, setup=B, gap_min=0.1, side=short, filter=with, plan=p50, stop=base, exit=120m | 37/18/0/49 | 104 | 8.3% | 1.6% | 0.96 | -2.3% | 508 | 1.82 | 0.9% | 51.5 | 2/2 | 1.00 | 0.91 | 0.05 | 5 | 5.3% | 0.36 | 0.67 | 7.9% | 7.5% | 10.6% | 7.5%/5.5% | 11.9 (interpolated) | pass | 0.305 (unverified) | 0.23 |
| 110 | `cfg_0371` | timeframe=1min, setup=A, gap_min=0.1, side=both, filter=with, plan=p50, stop=base, exit=eod | 59/0/5/291 | 355 | 13.4% | 2.6% | 1.01 | -3.7% | 209 | 1.53 | 1.7% | 176.8 | 2/2 | 1.00 | 1.02 | -0.02 | 5 | 8.9% | 0.33 | 0.63 | 11.4% | 10.3% | 0.9% | 11.7%/9.4% | 6.0 (interpolated) | pass | 0.342 (unverified) | -0.63 |
| 111 | `cfg_8870` | timeframe=1min, setup=D, gap_min=0.25, side=both, filter=with, plan=full, stop=gap1, exit=eod | 140/0/136/35 | 311 | 37.8% | 6.6% | 0.98 | -7.1% | 313 | 1.38 | 14.6% | 157.2 | 3/3 | 1.00 | 0.85 | 0.13 | 4 | 25.1% | 0.33 | 0.47 | 35.9% | 35.2% | 37.5% | 32.9%/25.8% | 16.0 (interpolated) | pass | 0.346 (unverified) | 0.50 |
| 112 | `cfg_6c08` | timeframe=1min, setup=A, gap_min=0.1, side=both, filter=no_mon, plan=none, stop=base, exit=120m | 0/72/0/292 | 364 | 16.6% | 3.1% | 0.92 | -4.7% | 209 | 1.46 | 2.4% | 182.4 | 2/2 | 1.00 | 1.05 | -0.13 | 5 | 9.7% | 0.41 | 0.66 | 15.3% | 13.9% | 6.4% | 15.0%/11.1% | 6.8 (interpolated) | pass | 0.265 (unverified) | -0.25 |
| 113 | `cfg_8677` | timeframe=1min, setup=D, gap_min=0.4, side=both, filter=no_mon, plan=trail, stop=gap1, exit=120m | 0/175/0/56 | 231 | 25.0% | 4.6% | 1.04 | -2.9% | 342 | 1.51 | 4.5% | 115.6 | 2/2 | 1.00 | 1.10 | -0.06 | 4 | 15.1% | 0.40 | 0.50 | 23.6% | 22.3% | 22.7% | 21.4%/15.6% | 13.8 (interpolated) | pass | 0.395 (unverified) | -0.07 |
| 114 | `cfg_2103` | timeframe=1min, setup=D, gap_min=0.25, side=both, filter=with, plan=p50, stop=gap1, exit=120m | 57/172/0/82 | 311 | 22.5% | 4.1% | 0.99 | -3.6% | 328 | 1.41 | 4.7% | 154.8 | 3/3 | 1.00 | 0.94 | 0.05 | 4 | 13.6% | 0.37 | 0.45 | 20.9% | 20.0% | 21.5% | 19.6%/14.3% | 10.1 (interpolated) | pass | 0.351 (unverified) | -0.29 |
| 115 | `cfg_5004` | timeframe=1min, setup=D, gap_min=0.25, side=short, filter=no_mon, plan=full, stop=gap1, exit=eod | 102/0/76/25 | 203 | 23.3% | 4.3% | 0.91 | -5.4% | 313 | 1.44 | 8.6% | 100.7 | 3/3 | 1.00 | 0.87 | 0.04 | 5 | 14.3% | 0.36 | 0.47 | 21.4% | 20.7% | 23.7% | 20.2%/14.1% | 15.8 (interpolated) | pass | 0.289 (unverified) | 0.02 |
| 116 | `cfg_9610` | timeframe=1min, setup=C, gap_min=0.1, side=both, filter=none, plan=half, stop=gap1, exit=120m | 121/56/0/1 | 178 | 11.2% | 2.1% | 1.00 | -2.0% | 355 | 1.63 | 1.7% | 89.3 | 2/2 | 1.00 | 0.85 | 0.15 | 5 | 5.2% | 0.54 | 0.51 | 10.5% | 9.5% | 9.6% | 10.4%/7.7% | 8.8 (interpolated) | pass | 0.362 (unverified) | -0.24 |
| 117 | `cfg_fe33` | timeframe=1min, setup=D, gap_min=0.25, side=long, filter=no_mon, plan=full, stop=gap1, exit=eod | 68/0/43/19 | 130 | 25.8% | 4.7% | 1.01 | -4.4% | 214 | 1.75 | 5.1% | 65.2 | 3/3 | 1.00 | 0.99 | 0.02 | 5 | 7.7% | 0.70 | 0.55 | 25.0% | 24.6% | 26.0% | 24.4%/17.3% | n/a (profitable_beyond_25.0x) | pass | 0.367 (unverified) | 0.85 |
| 118 | `cfg_39a1` | timeframe=1min, setup=C, gap_min=0.1, side=both, filter=on_ext, plan=half, stop=gap1, exit=120m | 77/38/0/1 | 116 | 10.1% | 1.9% | 1.00 | -2.3% | 425 | 1.80 | 1.2% | 58.0 | 2/2 | 1.00 | 0.86 | 0.15 | 4 | 5.0% | 0.51 | 0.56 | 9.7% | 9.1% | 8.8% | 8.9%/6.8% | 12.0 (interpolated) | pass | 0.361 (unverified) | 0.07 |
| 119 | `cfg_9939` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=on_in, plan=half, stop=gap1, exit=eod | 116/0/23/12 | 151 | 11.4% | 2.2% | 1.00 | -2.2% | 348 | 1.64 | 3.1% | 73.7 | 2/2 | 1.00 | 0.80 | 0.20 | 5 | 6.5% | 0.40 | 0.44 | 10.9% | 10.1% | 11.9% | 10.1%/8.8% | 11.5 (interpolated) | pass | 0.380 (unverified) | -0.50 |
| 120 | `cfg_262b` | timeframe=1min, setup=C, gap_min=0.1, side=short, filter=none, plan=half, stop=base, exit=120m | 76/28/0/2 | 106 | 6.9% | 1.3% | 0.99 | -1.1% | 165 | 1.90 | 0.9% | 53.6 | 2/2 | 1.00 | 0.87 | 0.12 | 4 | 4.0% | 0.42 | 0.52 | 6.4% | 5.9% | 5.6% | 6.2%/5.0% | 9.2 (interpolated) | pass | 0.365 (unverified) | 0.04 |
| 121 | `cfg_6000` | timeframe=1min, setup=A, gap_min=0.1, side=both, filter=with, plan=half, stop=base, exit=120m | 105/7/0/243 | 355 | 10.3% | 2.0% | 0.97 | -3.6% | 209 | 1.42 | 0.6% | 177.0 | 2/2 | 1.00 | 0.90 | 0.07 | 4 | 5.7% | 0.45 | 0.57 | 9.1% | 7.9% | -1.1% | 9.3%/7.3% | 5.1 (interpolated) | pass | 0.320 (unverified) | -0.82 |
| 122 | `cfg_660a` | timeframe=1min, setup=D, gap_min=0.25, side=short, filter=on_in, plan=trail, stop=gap1, exit=eod | 0/0/40/84 | 124 | 15.3% | 2.9% | 0.96 | -5.3% | 444 | 1.69 | 5.1% | 61.2 | 3/3 | 1.00 | 0.81 | 0.14 | 5 | 8.5% | 0.41 | 0.57 | 14.7% | 14.9% | 16.6% | 13.9%/10.8% | 17.9 (interpolated) | pass | 0.325 (unverified) | -0.14 |
| 123 | `cfg_f783` | timeframe=1min, setup=A, gap_min=0.1, side=both, filter=on_ext, plan=p50, stop=base, exit=120m | 32/22/0/229 | 283 | 12.6% | 2.4% | 0.97 | -3.9% | 301 | 1.57 | 1.2% | 140.8 | 2/2 | 1.00 | 0.86 | 0.10 | 5 | 8.6% | 0.29 | 0.66 | 11.0% | 10.0% | -0.6% | 11.1%/9.0% | 6.9 (interpolated) | pass | 0.306 (unverified) | -0.36 |
| 124 | `cfg_5681` | timeframe=1min, setup=B, gap_min=0.1, side=both, filter=no_mon, plan=none, stop=base, exit=120m | 0/124/0/77 | 201 | 21.2% | 3.9% | 1.04 | -3.1% | 253 | 1.58 | 3.2% | 99.7 | 2/2 | 1.00 | 1.03 | 0.01 | 4 | 8.1% | 0.62 | 0.57 | 20.7% | 19.8% | 21.4% | 20.4%/15.2% | 15.6 (interpolated) | pass | 0.385 (unverified) | 0.61 |
| 125 | `cfg_0230` | timeframe=1min, setup=A, gap_min=0.25, side=short, filter=none, plan=none, stop=base, exit=120m | 0/38/0/191 | 229 | 10.3% | 2.0% | 0.88 | -2.1% | 373 | 1.63 | 1.3% | 114.3 | 3/3 | 1.00 | 0.65 | 0.23 | 5 | 6.0% | 0.41 | 0.75 | 9.6% | 8.9% | 5.3% | 9.5%/7.2% | 7.5 (interpolated) | pass | 0.226 (unverified) | 0.08 |
| 126 | `cfg_b2e7` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=on_in, plan=none, stop=base, exit=eod | 0/0/127/39 | 166 | 34.6% | 6.1% | 0.97 | -7.3% | 355 | 1.62 | 11.0% | 81.4 | 2/2 | 1.00 | 0.81 | 0.15 | 4 | 19.5% | 0.44 | 0.59 | 34.1% | 33.5% | 35.8% | 32.0%/24.9% | n/a (profitable_beyond_25.0x) | pass | 0.320 (unverified) | 0.22 |
| 127 | `cfg_c295` | timeframe=1min, setup=B, gap_min=0.1, side=both, filter=with, plan=full, stop=gap1, exit=120m | 78/81/0/12 | 171 | 17.1% | 3.2% | 0.95 | -2.6% | 345 | 1.57 | 2.4% | 84.7 | 2/2 | 1.00 | 0.81 | 0.14 | 5 | 9.1% | 0.47 | 0.60 | 16.5% | 16.0% | 18.4% | 15.7%/10.9% | 13.3 (interpolated) | pass | 0.311 (unverified) | -0.16 |
| 128 | `cfg_9b02` | timeframe=1min, setup=A, gap_min=0.4, side=short, filter=no_mon, plan=be50, stop=base, exit=eod | 21/0/1/92 | 114 | 10.1% | 1.9% | 1.00 | -1.8% | 543 | 2.17 | 0.7% | 56.9 | 2/2 | 1.00 | 1.06 | -0.06 | 4 | 6.4% | 0.36 | 0.73 | 9.6% | 9.3% | 6.4% | 9.6%/7.3% | 13.5 (interpolated) | pass | 0.315 (unverified) | 0.39 |
| 129 | `cfg_9b4c` | timeframe=1min, setup=B, gap_min=0.1, side=short, filter=no_mon, plan=be50, stop=gap1, exit=120m | 44/34/0/30 | 108 | 10.7% | 2.1% | 0.95 | -1.6% | 318 | 1.80 | 1.3% | 53.2 | 2/2 | 1.00 | 0.86 | 0.09 | 5 | 5.9% | 0.45 | 0.60 | 10.6% | 10.2% | 11.3% | 9.8%/8.1% | 14.6 (interpolated) | pass | 0.307 (unverified) | 0.12 |
| 130 | `cfg_01a9` | timeframe=1min, setup=B, gap_min=0.1, side=both, filter=with, plan=full, stop=base, exit=120m | 74/38/0/59 | 171 | 15.7% | 3.0% | 0.97 | -3.1% | 345 | 1.59 | 1.7% | 84.8 | 2/2 | 1.00 | 0.90 | 0.06 | 5 | 6.9% | 0.56 | 0.65 | 15.3% | 14.0% | 17.4% | 14.1%/10.4% | 12.8 (interpolated) | pass | 0.312 (unverified) | 0.05 |
| 131 | `cfg_45d1` | timeframe=1min, setup=D, gap_min=0.25, side=short, filter=with, plan=none, stop=gap1, exit=eod | 0/0/163/26 | 189 | 36.7% | 6.5% | 0.99 | -6.5% | 187 | 1.58 | 13.5% | 93.5 | 3/3 | 1.00 | 0.80 | 0.19 | 5 | 25.1% | 0.32 | 0.55 | 36.3% | 35.7% | 36.7% | 33.4%/27.3% | n/a (profitable_beyond_25.0x) | pass | 0.338 (unverified) | 0.46 |
| 132 | `cfg_dfc3` | timeframe=1min, setup=D, gap_min=0.25, side=both, filter=with, plan=p50, stop=gap1, exit=eod | 92/0/92/127 | 311 | 27.9% | 5.1% | 0.94 | -7.0% | 275 | 1.40 | 11.5% | 157.1 | 3/3 | 1.00 | 0.98 | -0.04 | 5 | 15.7% | 0.38 | 0.46 | 26.7% | 25.3% | 27.6% | 24.1%/18.5% | 11.9 (interpolated) | pass | 0.321 (unverified) | 0.45 |
| 133 | `cfg_a422` | timeframe=1min, setup=C, gap_min=0.1, side=short, filter=none, plan=half, stop=gap1, exit=120m | 75/30/0/1 | 106 | 6.8% | 1.3% | 0.99 | -1.1% | 165 | 1.89 | 0.9% | 53.5 | 2/2 | 1.00 | 0.95 | 0.05 | 4 | 3.9% | 0.43 | 0.53 | 6.3% | 5.9% | 5.7% | 5.9%/4.9% | 9.1 (interpolated) | pass | 0.366 (unverified) | 0.08 |
| 134 | `cfg_1400` | timeframe=1min, setup=B, gap_min=0.1, side=short, filter=with, plan=trail, stop=base, exit=120m | 0/45/0/74 | 119 | 10.3% | 2.0% | 0.97 | -2.3% | 350 | 1.69 | 1.6% | 58.4 | 2/2 | 1.00 | 0.90 | 0.07 | 5 | 5.9% | 0.43 | 0.60 | 9.9% | 9.4% | 11.4% | 9.5%/7.0% | 13.3 (interpolated) | pass | 0.314 (unverified) | 0.23 |
| 135 | `cfg_14ad` | timeframe=1min, setup=C, gap_min=0.1, side=both, filter=none, plan=p50, stop=gap1, exit=120m | 60/70/0/48 | 178 | 11.9% | 2.3% | 0.98 | -2.0% | 426 | 1.67 | 2.0% | 89.3 | 2/2 | 1.00 | 0.77 | 0.21 | 5 | 5.5% | 0.54 | 0.61 | 10.5% | 9.8% | 10.0% | 9.9%/7.3% | 9.0 (interpolated) | pass | 0.333 (unverified) | -0.13 |
| 136 | `cfg_cfbd` | timeframe=1min, setup=A, gap_min=0.1, side=short, filter=on_in, plan=be50, stop=base, exit=eod | 21/0/1/84 | 106 | 6.9% | 1.3% | 0.96 | -1.9% | 592 | 2.37 | 0.3% | 52.3 | 2/2 | 1.00 | 0.85 | 0.11 | 3 | 1.9% | 0.73 | 0.87 | 6.5% | 6.1% | 3.9% | 6.5%/5.1% | 10.0 (interpolated) | pass | 0.257 (unverified) | -1.14 |
| 137 | `cfg_0934` | timeframe=1min, setup=A, gap_min=0.1, side=both, filter=on_in, plan=half, stop=base, exit=120m | 65/2/0/105 | 172 | 5.4% | 1.1% | 0.90 | -1.5% | 334 | 1.53 | 0.2% | 86.0 | 2/2 | 1.00 | 0.90 | -0.00 | 4 | 1.4% | 0.75 | 0.60 | 4.7% | 4.1% | 2.7% | 5.0%/4.0% | 5.4 (interpolated) | pass | 0.275 (unverified) | 0.14 |
| 138 | `cfg_03d0` | timeframe=1min, setup=C, gap_min=0.1, side=both, filter=on_ext, plan=full, stop=gap1, exit=120m | 53/62/0/1 | 116 | 12.9% | 2.5% | 0.93 | -3.4% | 564 | 1.75 | 1.6% | 58.1 | 2/2 | 1.00 | 0.59 | 0.34 | 4 | 6.3% | 0.51 | 0.68 | 12.3% | 11.9% | 11.4% | 11.6%/9.2% | 15.7 (interpolated) | pass | 0.291 (unverified) | 0.18 |
| 139 | `cfg_32aa` | timeframe=1min, setup=D, gap_min=0.25, side=short, filter=with, plan=trail, stop=base, exit=120m | 0/113/0/76 | 189 | 18.6% | 3.5% | 1.03 | -3.8% | 298 | 1.60 | 3.3% | 92.0 | 3/3 | 1.00 | 0.70 | 0.33 | 3 | 8.5% | 0.54 | 0.53 | 17.8% | 16.9% | 18.5% | 16.0%/12.8% | 13.5 (interpolated) | pass | 0.382 (unverified) | 0.23 |
| 140 | `cfg_b868` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=on_in, plan=p50, stop=gap1, exit=eod | 57/0/27/67 | 151 | 11.1% | 2.1% | 0.92 | -2.2% | 282 | 1.62 | 3.9% | 73.7 | 2/2 | 1.00 | 0.70 | 0.22 | 5 | 6.8% | 0.36 | 0.56 | 10.5% | 9.9% | 12.0% | 9.8%/7.9% | 11.6 (interpolated) | pass | 0.306 (unverified) | -0.37 |
| 141 | `cfg_4fef` | timeframe=1min, setup=A, gap_min=0.4, side=both, filter=with, plan=be50, stop=base, exit=120m | 18/19/0/148 | 185 | 12.4% | 2.4% | 0.94 | -2.0% | 192 | 1.81 | 0.9% | 92.5 | 2/2 | 1.00 | 0.99 | -0.05 | 5 | 7.6% | 0.37 | 0.77 | 11.3% | 10.7% | 3.6% | 11.1%/8.4% | 9.3 (interpolated) | pass | 0.263 (unverified) | -0.00 |
| 142 | `cfg_98c6` | timeframe=1min, setup=A, gap_min=0.25, side=both, filter=with, plan=half, stop=base, exit=120m | 71/7/0/208 | 286 | 10.0% | 1.9% | 0.97 | -3.0% | 204 | 1.48 | 0.6% | 142.5 | 3/3 | 1.00 | 0.81 | 0.16 | 4 | 5.1% | 0.49 | 0.59 | 8.8% | 7.9% | -0.7% | 9.3%/7.4% | 5.7 (interpolated) | pass | 0.320 (unverified) | -0.57 |
| 143 | `cfg_88bf` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=with, plan=none, stop=gap1, exit=eod | 0/0/187/43 | 230 | 37.6% | 6.6% | 0.95 | -6.4% | 172 | 1.49 | 15.8% | 113.9 | 2/2 | 1.00 | 0.79 | 0.17 | 5 | 26.4% | 0.30 | 0.53 | 36.8% | 36.0% | 36.8% | 34.0%/28.3% | 22.2 (interpolated) | pass | 0.313 (unverified) | 0.46 |
| 144 | `cfg_cb0f` | timeframe=1min, setup=A, gap_min=0.4, side=both, filter=with, plan=p50, stop=base, exit=120m | 18/19/0/148 | 185 | 10.0% | 1.9% | 0.91 | -1.8% | 192 | 1.67 | 0.9% | 92.2 | 2/2 | 1.00 | 0.95 | -0.04 | 5 | 6.4% | 0.35 | 0.76 | 9.4% | 8.7% | 2.0% | 9.0%/7.4% | 8.1 (interpolated) | pass | 0.245 (unverified) | 0.01 |
| 145 | `cfg_11ee` | timeframe=1min, setup=B, gap_min=0.1, side=short, filter=no_mon, plan=full, stop=gap1, exit=120m | 54/47/0/7 | 108 | 11.4% | 2.2% | 0.96 | -1.8% | 173 | 1.72 | 1.5% | 53.2 | 2/2 | 1.00 | 0.86 | 0.09 | 5 | 5.6% | 0.51 | 0.57 | 11.0% | 10.7% | 11.9% | 10.6%/7.8% | 15.3 (interpolated) | pass | 0.317 (unverified) | 0.10 |
| 146 | `cfg_44ae` | timeframe=1min, setup=B, gap_min=0.25, side=both, filter=no_mon, plan=full, stop=base, exit=eod | 80/0/14/68 | 162 | 21.3% | 3.9% | 1.02 | -6.1% | 266 | 1.64 | 3.2% | 81.0 | 3/3 | 1.00 | 1.06 | -0.04 | 4 | 9.4% | 0.56 | 0.56 | 20.7% | 19.7% | 19.1% | 18.2%/14.6% | 17.2 (interpolated) | pass | 0.368 (unverified) | 0.40 |
| 147 | `cfg_bd28` | timeframe=1min, setup=C, gap_min=0.1, side=both, filter=on_ext, plan=p50, stop=gap1, exit=120m | 37/46/0/33 | 116 | 9.7% | 1.9% | 0.91 | -2.7% | 653 | 1.75 | 1.4% | 57.9 | 2/2 | 1.00 | 0.77 | 0.14 | 4 | 5.0% | 0.48 | 0.67 | 9.1% | 8.7% | 8.8% | 8.7%/6.8% | 11.9 (interpolated) | pass | 0.278 (unverified) | 0.16 |
| 148 | `cfg_c022` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=with, plan=p50, stop=base, exit=eod | 72/0/37/105 | 214 | 15.6% | 2.9% | 0.91 | -4.0% | 203 | 1.47 | 6.0% | 104.4 | 2/2 | 1.00 | 0.88 | 0.03 | 5 | 10.5% | 0.33 | 0.49 | 14.9% | 14.0% | 16.4% | 13.6%/10.0% | 10.7 (interpolated) | pass | 0.288 (unverified) | 0.13 |
| 149 | `cfg_7e12` | timeframe=1min, setup=D, gap_min=0.1, side=both, filter=no_mon, plan=trail, stop=gap1, exit=120m | 0/244/0/206 | 450 | 29.4% | 5.3% | 0.94 | -6.2% | 355 | 1.32 | 7.2% | 222.8 | 2/2 | 1.00 | 1.13 | -0.19 | 4 | 11.4% | 0.61 | 0.45 | 27.4% | 26.1% | 27.7% | 27.2%/21.6% | 10.0 (interpolated) | pass | 0.309 (unverified) | 0.19 |
| 150 | `cfg_efde` | timeframe=1min, setup=D, gap_min=0.1, side=both, filter=on_in, plan=be50, stop=gap1, exit=eod | 92/0/42/121 | 255 | 18.8% | 3.5% | 0.93 | -4.3% | 282 | 1.53 | 6.1% | 126.9 | 2/2 | 1.00 | 0.47 | 0.46 | 5 | 11.8% | 0.33 | 0.55 | 17.2% | 15.5% | 16.7% | 15.6%/12.9% | 11.1 (interpolated) | pass | 0.311 (unverified) | -0.31 |
| 151 | `cfg_54f6` | timeframe=1min, setup=A, gap_min=0.1, side=short, filter=on_in, plan=be50, stop=base, exit=120m | 19/3/0/84 | 106 | 5.5% | 1.1% | 0.89 | -1.9% | 592 | 2.11 | 0.2% | 52.5 | 2/2 | 1.00 | 0.84 | 0.05 | 3 | 2.0% | 0.64 | 0.86 | 5.2% | 4.8% | 2.6% | 5.1%/3.8% | 8.2 (interpolated) | pass | 0.208 (unverified) | -0.38 |
| 152 | `cfg_c729` | timeframe=1min, setup=B, gap_min=0.1, side=both, filter=vol_hi, plan=full, stop=gap1, exit=120m | 43/56/0/4 | 103 | 14.0% | 2.7% | 0.89 | -2.6% | 187 | 1.75 | 1.6% | 50.7 | 2/2 | 1.00 | 0.62 | 0.27 | 3 | 3.9% | 0.72 | 0.69 | 13.3% | 13.3% | 14.6% | 12.7%/9.7% | 18.9 (interpolated) | pass | 0.260 (unverified) | 0.34 |
| 153 | `cfg_ed8a` | timeframe=1min, setup=A, gap_min=0.1, side=both, filter=on_in, plan=p50, stop=base, exit=120m | 30/9/0/133 | 172 | 5.9% | 1.2% | 0.87 | -2.1% | 572 | 1.57 | 0.5% | 86.0 | 2/2 | 1.00 | 0.90 | -0.03 | 3 | 1.8% | 0.70 | 0.70 | 5.3% | 4.7% | 3.1% | 5.4%/4.2% | 5.9 (interpolated) | pass | 0.238 (unverified) | 0.00 |
| 154 | `cfg_73f3` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=on_in, plan=full, stop=gap1, exit=eod | 87/0/44/20 | 151 | 15.2% | 2.9% | 0.90 | -4.6% | 512 | 1.53 | 5.5% | 75.2 | 2/2 | 1.00 | 0.72 | 0.18 | 4 | 8.2% | 0.42 | 0.57 | 15.1% | 13.7% | 16.2% | 13.6%/11.0% | 15.0 (interpolated) | pass | 0.281 (unverified) | -0.24 |
| 155 | `cfg_c341` | timeframe=1min, setup=D, gap_min=0.25, side=both, filter=on_in, plan=none, stop=gap1, exit=eod | 0/0/169/36 | 205 | 37.2% | 6.5% | 0.99 | -5.5% | 292 | 1.50 | 14.1% | 102.7 | 3/3 | 1.00 | 0.46 | 0.53 | 4 | 13.5% | 0.61 | 0.54 | 35.8% | 35.0% | 38.7% | 33.2%/27.4% | n/a (profitable_beyond_25.0x) | pass | 0.339 (unverified) | -0.03 |
| 156 | `cfg_0131` | timeframe=1min, setup=D, gap_min=0.1, side=long, filter=no_mon, plan=full, stop=gap1, exit=120m | 73/75/0/16 | 164 | 16.5% | 3.1% | 0.91 | -3.3% | 321 | 1.56 | 2.1% | 82.3 | 2/2 | 1.00 | 0.95 | -0.04 | 4 | 5.1% | 0.69 | 0.60 | 15.3% | 14.7% | 17.2% | 14.7%/12.5% | 14.3 (interpolated) | pass | 0.276 (unverified) | -0.15 |
| 157 | `cfg_2ba6` | timeframe=1min, setup=A, gap_min=0.4, side=short, filter=no_mon, plan=be50, stop=base, exit=120m | 17/6/0/91 | 114 | 8.0% | 1.5% | 0.89 | -1.8% | 543 | 1.93 | 0.5% | 56.9 | 2/2 | 1.00 | 1.08 | -0.19 | 4 | 4.2% | 0.46 | 0.80 | 7.6% | 7.2% | 4.3% | 7.2%/5.8% | 10.8 (interpolated) | pass | 0.220 (unverified) | 0.49 |
| 158 | `cfg_d160` | timeframe=1min, setup=B, gap_min=0.1, side=both, filter=none, plan=full, stop=gap1, exit=120m | 95/117/0/12 | 224 | 18.4% | 3.4% | 0.90 | -2.8% | 161 | 1.44 | 3.3% | 111.1 | 2/2 | 1.00 | 0.71 | 0.19 | 5 | 9.8% | 0.47 | 0.58 | 16.9% | 16.1% | 20.2% | 15.8%/11.3% | 11.3 (interpolated) | pass | 0.277 (unverified) | -0.05 |
| 159 | `cfg_cd2f` | timeframe=1min, setup=D, gap_min=0.25, side=both, filter=on_in, plan=half, stop=gap1, exit=eod | 147/0/35/16 | 198 | 17.0% | 3.2% | 1.04 | -3.0% | 327 | 1.54 | 4.6% | 99.6 | 3/3 | 1.00 | 0.93 | 0.12 | 5 | 6.9% | 0.55 | 0.34 | 16.1% | 15.1% | 17.1% | 15.1%/11.9% | 12.6 (interpolated) | pass | 0.411 (unverified) | -0.60 |
| 160 | `cfg_d473` | timeframe=1min, setup=B, gap_min=0.1, side=both, filter=on_ext, plan=full, stop=gap1, exit=120m | 52/80/0/5 | 137 | 15.9% | 3.0% | 0.89 | -2.5% | 143 | 1.58 | 2.2% | 68.5 | 2/2 | 1.00 | 0.68 | 0.21 | 5 | 6.8% | 0.57 | 0.64 | 15.5% | 14.5% | 17.8% | 14.3%/11.2% | 15.0 (interpolated) | pass | 0.258 (unverified) | 0.19 |
| 161 | `cfg_d9c2` | timeframe=1min, setup=A, gap_min=0.25, side=long, filter=no_mon, plan=half, stop=base, exit=120m | 38/3/0/80 | 121 | 9.0% | 1.7% | 0.97 | -1.9% | 246 | 1.80 | 0.3% | 60.8 | 3/3 | 1.00 | 0.84 | 0.13 | 5 | 5.2% | 0.41 | 0.66 | 8.3% | 7.9% | 2.1% | 8.1%/6.4% | 10.4 (interpolated) | pass | 0.307 (unverified) | 0.13 |
| 162 | `cfg_f870` | timeframe=1min, setup=A, gap_min=0.25, side=short, filter=with, plan=none, stop=base, exit=120m | 0/31/0/149 | 180 | 8.8% | 1.7% | 0.88 | -1.8% | 479 | 1.71 | 1.0% | 89.3 | 3/3 | 1.00 | 0.57 | 0.31 | 5 | 5.0% | 0.43 | 0.78 | 8.1% | 7.4% | 6.0% | 7.8%/6.2% | 7.8 (interpolated) | pass | 0.223 (unverified) | 0.04 |
| 163 | `cfg_b6c0` | timeframe=1min, setup=D, gap_min=0.1, side=both, filter=none, plan=full, stop=gap1, exit=eod | 250/0/155/74 | 479 | 38.1% | 6.7% | 0.87 | -6.7% | 199 | 1.27 | 18.1% | 241.7 | 2/2 | 1.00 | 0.77 | 0.11 | 4 | 21.4% | 0.44 | 0.46 | 36.4% | 34.6% | 40.7% | 35.1%/23.6% | 11.2 (interpolated) | pass | 0.268 (unverified) | 0.21 |
| 164 | `cfg_a5a8` | timeframe=1min, setup=B, gap_min=0.1, side=short, filter=no_mon, plan=full, stop=base, exit=120m | 49/25/0/34 | 108 | 9.8% | 1.9% | 0.89 | -1.8% | 192 | 1.65 | 1.1% | 53.3 | 2/2 | 1.00 | 0.88 | 0.02 | 5 | 6.0% | 0.39 | 0.66 | 9.4% | 8.7% | 11.3% | 8.6%/6.6% | 13.0 (interpolated) | pass | 0.254 (unverified) | 0.36 |
| 165 | `cfg_a543` | timeframe=1min, setup=D, gap_min=0.1, side=both, filter=no_mon, plan=none, stop=gap1, exit=120m | 0/387/0/63 | 450 | 30.6% | 5.5% | 0.89 | -6.0% | 321 | 1.28 | 8.9% | 223.1 | 2/2 | 1.00 | 1.09 | -0.20 | 5 | 15.5% | 0.50 | 0.45 | 29.4% | 27.1% | 30.6% | 27.7%/22.8% | 10.3 (interpolated) | pass | 0.270 (unverified) | 0.36 |
| 166 | `cfg_6766` | timeframe=1min, setup=B, gap_min=0.1, side=both, filter=with, plan=be50, stop=gap1, exit=120m | 61/62/0/48 | 171 | 14.3% | 2.7% | 0.86 | -5.0% | 347 | 1.57 | 2.1% | 85.4 | 2/2 | 1.00 | 0.75 | 0.11 | 5 | 9.3% | 0.33 | 0.71 | 13.7% | 13.1% | 15.6% | 12.8%/8.6% | 11.4 (interpolated) | pass | 0.241 (unverified) | -0.25 |
| 167 | `cfg_e073` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=on_in, plan=half, stop=base, exit=eod | 116/0/16/19 | 151 | 9.4% | 1.8% | 0.84 | -4.3% | 512 | 1.49 | 2.7% | 74.1 | 2/2 | 1.00 | 0.74 | 0.10 | 5 | 5.3% | 0.41 | 0.52 | 8.8% | 8.2% | 10.8% | 8.4%/6.4% | 9.6 (interpolated) | pass | 0.260 (unverified) | -0.59 |
| 168 | `cfg_4b32` | timeframe=1min, setup=A, gap_min=0.1, side=long, filter=no_mon, plan=half, stop=base, exit=120m | 46/3/0/88 | 137 | 8.6% | 1.7% | 0.91 | -2.4% | 260 | 1.68 | 0.4% | 68.7 | 2/2 | 1.00 | 0.88 | 0.04 | 5 | 5.3% | 0.38 | 0.69 | 7.9% | 7.4% | 1.8% | 7.5%/5.9% | 8.9 (interpolated) | pass | 0.262 (unverified) | -0.00 |
| 169 | `cfg_e995` | timeframe=1min, setup=D, gap_min=0.25, side=both, filter=none, plan=full, stop=gap1, exit=eod | 187/0/155/53 | 395 | 35.3% | 6.2% | 0.84 | -7.5% | 199 | 1.28 | 17.4% | 199.2 | 3/3 | 1.00 | 0.76 | 0.08 | 5 | 17.8% | 0.50 | 0.48 | 31.1% | 28.5% | 34.9% | 30.0%/18.4% | 11.5 (interpolated) | pass | 0.244 (unverified) | 0.23 |
| 170 | `cfg_5aa2` | timeframe=1min, setup=A, gap_min=0.4, side=short, filter=with, plan=be50, stop=base, exit=eod | 17/0/2/89 | 108 | 7.3% | 1.4% | 0.86 | -2.0% | 582 | 2.02 | 0.7% | 54.1 | 2/2 | 1.00 | 0.90 | -0.04 | 4 | 4.2% | 0.41 | 0.91 | 6.9% | 6.5% | 5.1% | 6.7%/5.0% | 10.5 (interpolated) | pass | 0.188 (unverified) | 0.50 |
| 171 | `cfg_d306` | timeframe=1min, setup=B, gap_min=0.1, side=short, filter=with, plan=none, stop=base, exit=120m | 0/81/0/38 | 119 | 10.5% | 2.0% | 0.88 | -2.4% | 147 | 1.61 | 2.0% | 58.4 | 2/2 | 1.00 | 0.78 | 0.09 | 4 | 5.1% | 0.51 | 0.65 | 10.0% | 9.6% | 11.3% | 9.7%/7.2% | 13.7 (interpolated) | pass | 0.241 (unverified) | 0.26 |
| 172 | `cfg_091c` | timeframe=1min, setup=A, gap_min=0.25, side=short, filter=vol_lo, plan=be50, stop=base, exit=eod | 19/0/0/109 | 128 | 6.5% | 1.3% | 0.83 | -1.4% | 373 | 1.92 | 0.5% | 64.1 | 3/3 | 1.00 | 0.81 | 0.01 | 5 | 3.8% | 0.41 | 0.91 | 6.0% | 5.6% | 1.8% | 5.8%/4.3% | 8.2 (interpolated) | pass | 0.167 (unverified) | 0.34 |
| 173 | `cfg_829b` | timeframe=1min, setup=D, gap_min=0.25, side=short, filter=with, plan=trail, stop=gap1, exit=eod | 0/0/65/124 | 189 | 18.7% | 3.5% | 0.84 | -5.3% | 324 | 1.47 | 8.3% | 92.9 | 3/3 | 1.00 | 0.79 | 0.05 | 4 | 11.0% | 0.42 | 0.56 | 17.2% | 16.5% | 18.1% | 17.3%/12.2% | 13.1 (interpolated) | pass | 0.246 (unverified) | 0.18 |
| 174 | `cfg_1a86` | timeframe=1min, setup=D, gap_min=0.4, side=both, filter=vol_lo, plan=full, stop=gap1, exit=eod | 60/0/68/13 | 141 | 16.4% | 3.1% | 0.82 | -5.8% | 373 | 1.45 | 7.1% | 70.9 | 2/2 | 1.00 | 0.50 | 0.31 | 4 | 7.9% | 0.48 | 0.50 | 15.8% | 15.3% | 16.2% | 15.2%/13.0% | 17.0 (interpolated) | pass | 0.235 (unverified) | 0.20 |
| 175 | `cfg_f031` | timeframe=1min, setup=A, gap_min=0.1, side=short, filter=with, plan=half, stop=base, exit=120m | 66/2/0/160 | 228 | 5.0% | 1.0% | 0.79 | -2.0% | 560 | 1.41 | 0.3% | 113.3 | 2/2 | 1.00 | 0.74 | 0.05 | 3 | 2.6% | 0.48 | 0.68 | 4.2% | 3.4% | 1.5% | 4.3%/3.5% | 4.1 (interpolated) | pass | 0.181 (unverified) | -0.41 |
| 176 | `cfg_fb44` | timeframe=1min, setup=D, gap_min=0.25, side=long, filter=no_mon, plan=trail, stop=gap1, exit=eod | 0/0/46/88 | 134 | 19.9% | 3.7% | 0.82 | -4.6% | 352 | 1.55 | 5.8% | 67.3 | 3/3 | 1.00 | 0.82 | -0.00 | 5 | 9.2% | 0.54 | 0.68 | 19.3% | 19.1% | 25.2% | 18.6%/13.8% | 20.4 (interpolated) | pass | 0.222 (unverified) | 0.85 |
| 177 | `cfg_e0df` | timeframe=1min, setup=A, gap_min=0.25, side=long, filter=no_mon, plan=p50, stop=base, exit=120m | 11/18/0/92 | 121 | 9.2% | 1.8% | 0.88 | -2.0% | 246 | 1.81 | 0.7% | 60.8 | 3/3 | 1.00 | 0.82 | 0.07 | 5 | 6.2% | 0.32 | 0.82 | 8.5% | 8.2% | 3.3% | 8.4%/6.6% | 11.0 (interpolated) | pass | 0.221 (unverified) | 0.14 |
| 178 | `cfg_61ec` | timeframe=1min, setup=B, gap_min=0.1, side=short, filter=no_mon, plan=full, stop=base, exit=eod | 58/0/8/42 | 108 | 12.8% | 2.4% | 0.89 | -2.6% | 192 | 1.69 | 1.9% | 53.0 | 2/2 | 1.00 | 0.88 | 0.01 | 5 | 8.2% | 0.36 | 0.73 | 12.4% | 12.1% | 13.6% | 11.2%/8.2% | 16.6 (interpolated) | pass | 0.249 (unverified) | 0.09 |
| 179 | `cfg_aa28` | timeframe=1min, setup=A, gap_min=0.1, side=short, filter=vol_lo, plan=be50, stop=base, exit=eod | 26/0/0/132 | 158 | 6.7% | 1.3% | 0.84 | -1.5% | 364 | 1.84 | 0.5% | 79.1 | 2/2 | 1.00 | 0.82 | 0.02 | 5 | 3.5% | 0.47 | 0.88 | 6.1% | 5.6% | 2.3% | 6.2%/4.9% | 7.0 (interpolated) | pass | 0.180 (unverified) | 0.20 |
| 180 | `cfg_17d3` | timeframe=1min, setup=D, gap_min=0.4, side=both, filter=with, plan=full, stop=gap1, exit=eod | 87/0/126/22 | 235 | 30.0% | 5.4% | 0.85 | -7.9% | 319 | 1.36 | 12.9% | 118.9 | 2/2 | 1.00 | 0.76 | 0.09 | 5 | 18.7% | 0.32 | 0.55 | 29.0% | 28.3% | 30.6% | 27.6%/21.2% | 16.5 (interpolated) | pass | 0.245 (unverified) | 0.36 |
| 181 | `cfg_345b` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=vol_hi, plan=half, stop=gap1, exit=120m | 84/44/0/8 | 136 | 11.3% | 2.2% | 0.87 | -2.4% | 281 | 1.59 | 1.4% | 66.3 | 2/2 | 1.00 | 0.61 | 0.26 | 5 | 7.4% | 0.34 | 0.53 | 10.8% | 10.4% | 11.7% | 10.2%/8.0% | 13.2 (interpolated) | pass | 0.263 (unverified) | -0.01 |
| 182 | `cfg_6f75` | timeframe=1min, setup=B, gap_min=0.1, side=short, filter=no_mon, plan=none, stop=base, exit=120m | 0/80/0/42 | 122 | 11.3% | 2.2% | 0.86 | -2.4% | 177 | 1.58 | 2.0% | 60.2 | 2/2 | 1.00 | 0.78 | 0.08 | 5 | 6.4% | 0.44 | 0.67 | 11.0% | 10.6% | 11.7% | 10.4%/8.3% | 13.9 (interpolated) | pass | 0.232 (unverified) | 0.41 |
| 183 | `cfg_44c5` | timeframe=1min, setup=A, gap_min=0.25, side=both, filter=vol_lo, plan=be50, stop=base, exit=eod | 28/0/3/173 | 204 | 9.7% | 1.9% | 0.87 | -2.7% | 291 | 1.68 | 1.1% | 101.8 | 3/3 | 1.00 | 0.84 | 0.02 | 4 | 6.2% | 0.36 | 0.82 | 8.9% | 8.2% | 0.0% | 8.6%/6.1% | 7.2 (interpolated) | pass | 0.208 (unverified) | 0.08 |
| 184 | `cfg_cfe3` | timeframe=1min, setup=A, gap_min=0.4, side=both, filter=vol_lo, plan=none, stop=base, exit=eod | 0/0/22/126 | 148 | 9.6% | 1.9% | 0.77 | -4.1% | 290 | 1.72 | 2.4% | 74.1 | 2/2 | 1.00 | 0.63 | 0.14 | 4 | 3.7% | 0.65 | 0.93 | 9.2% | 8.6% | 4.4% | 9.0%/6.5% | 9.1 (interpolated) | pass | 0.138 (unverified) | 0.56 |
| 185 | `cfg_68dc` | timeframe=1min, setup=C, gap_min=0.1, side=short, filter=none, plan=half, stop=gap1, exit=eod | 85/0/18/3 | 106 | 8.7% | 1.7% | 0.92 | -2.7% | 425 | 1.86 | 2.1% | 53.7 | 2/2 | 1.00 | 0.95 | -0.03 | 5 | 4.7% | 0.46 | 0.56 | 8.3% | 7.8% | 7.0% | 7.9%/6.3% | 11.1 (interpolated) | pass | 0.319 (unverified) | 0.25 |
| 186 | `cfg_296c` | timeframe=1min, setup=D, gap_min=0.25, side=short, filter=vol_hi, plan=half, stop=gap1, exit=120m | 63/42/0/4 | 109 | 10.9% | 2.1% | 0.85 | -2.7% | 285 | 1.62 | 1.3% | 53.2 | 3/3 | 1.00 | 0.70 | 0.15 | 5 | 7.6% | 0.31 | 0.57 | 10.5% | 10.2% | 11.2% | 9.6%/7.6% | 15.9 (interpolated) | pass | 0.251 (unverified) | -0.17 |
| 187 | `cfg_41f7` | timeframe=1min, setup=D, gap_min=0.25, side=long, filter=no_mon, plan=full, stop=gap1, exit=120m | 47/73/0/10 | 130 | 14.5% | 2.7% | 0.84 | -2.9% | 461 | 1.57 | 2.0% | 65.8 | 3/3 | 1.00 | 0.91 | -0.07 | 4 | 3.6% | 0.75 | 0.65 | 14.2% | 13.8% | 14.1% | 13.4%/10.1% | 15.7 (interpolated) | pass | 0.223 (unverified) | -0.09 |
| 188 | `cfg_6873` | timeframe=1min, setup=B, gap_min=0.1, side=short, filter=no_mon, plan=trail, stop=base, exit=120m | 0/43/0/79 | 122 | 10.7% | 2.0% | 0.88 | -1.8% | 213 | 1.60 | 1.6% | 60.0 | 2/2 | 1.00 | 0.84 | 0.04 | 5 | 6.8% | 0.36 | 0.67 | 10.3% | 9.9% | 11.3% | 9.6%/7.6% | 13.6 (interpolated) | pass | 0.250 (unverified) | 0.41 |
| 189 | `cfg_dca3` | timeframe=1min, setup=A, gap_min=0.1, side=short, filter=on_in, plan=none, stop=gap1, exit=eod | 0/0/62/46 | 108 | 18.6% | 3.5% | 0.86 | -4.1% | 406 | 1.73 | 5.6% | 53.8 | 2/2 | 1.00 | 0.70 | 0.16 | 5 | 11.1% | 0.40 | 0.85 | 18.2% | 16.1% | 12.9% | 16.2%/12.1% | 21.5 (interpolated) | pass | 0.211 (unverified) | -0.12 |
| 190 | `cfg_c4e1` | timeframe=1min, setup=D, gap_min=0.1, side=both, filter=no_mon, plan=full, stop=base, exit=eod | 224/0/92/88 | 404 | 29.0% | 5.2% | 0.83 | -7.5% | 427 | 1.29 | 12.9% | 199.5 | 2/2 | 1.00 | 0.73 | 0.10 | 3 | 9.6% | 0.67 | 0.51 | 26.9% | 24.7% | 33.5% | 24.7%/16.5% | 10.4 (interpolated) | pass | 0.239 (unverified) | 0.21 |
| 191 | `cfg_c8e1` | timeframe=1min, setup=C, gap_min=0.1, side=both, filter=with, plan=full, stop=gap1, exit=120m | 69/60/0/2 | 131 | 10.4% | 2.0% | 0.84 | -3.2% | 649 | 1.60 | 1.7% | 65.7 | 2/2 | 1.00 | 0.61 | 0.23 | 4 | 3.7% | 0.64 | 0.71 | 10.0% | 9.5% | 9.1% | 9.5%/6.9% | 10.7 (interpolated) | pass | 0.222 (unverified) | -0.50 |
| 192 | `cfg_c038` | timeframe=1min, setup=D, gap_min=0.25, side=short, filter=vol_hi, plan=none, stop=gap1, exit=120m | 0/105/0/6 | 111 | 15.2% | 2.9% | 0.83 | -4.8% | 452 | 1.63 | 2.4% | 53.9 | 3/3 | 1.00 | 0.55 | 0.28 | 5 | 6.2% | 0.59 | 0.70 | 15.1% | 14.3% | 17.1% | 14.0%/10.3% | 19.6 (interpolated) | pass | 0.214 (unverified) | 0.56 |
| 193 | `cfg_77cb` | timeframe=1min, setup=A, gap_min=0.4, side=both, filter=vol_lo, plan=be50, stop=base, exit=eod | 22/0/3/123 | 148 | 8.7% | 1.7% | 0.84 | -2.7% | 290 | 1.79 | 1.0% | 73.8 | 2/2 | 1.00 | 0.79 | 0.05 | 4 | 4.7% | 0.47 | 0.91 | 8.1% | 7.5% | 2.2% | 7.9%/5.3% | 8.3 (interpolated) | pass | 0.184 (unverified) | 0.31 |
| 194 | `cfg_f78c` | timeframe=1min, setup=D, gap_min=0.25, side=short, filter=on_in, plan=trail, stop=base, exit=eod | 0/0/29/95 | 124 | 12.9% | 2.5% | 0.83 | -7.7% | 578 | 1.55 | 4.4% | 60.6 | 3/3 | 1.00 | 0.63 | 0.21 | 4 | 6.3% | 0.48 | 0.65 | 12.5% | 12.0% | 13.5% | 11.8%/9.6% | 14.6 (interpolated) | pass | 0.225 (unverified) | -0.09 |
| 195 | `cfg_ff25` | timeframe=1min, setup=A, gap_min=0.1, side=long, filter=no_mon, plan=p50, stop=base, exit=120m | 14/18/0/105 | 137 | 8.7% | 1.7% | 0.82 | -2.6% | 260 | 1.67 | 0.7% | 68.7 | 2/2 | 1.00 | 0.80 | 0.02 | 5 | 6.2% | 0.28 | 0.88 | 8.3% | 7.7% | 2.9% | 7.6%/5.6% | 9.1 (interpolated) | pass | 0.176 (unverified) | 0.02 |
| 196 | `cfg_5f1e` | timeframe=1min, setup=B, gap_min=0.1, side=both, filter=no_mon, plan=none, stop=base, exit=eod | 0/0/95/106 | 201 | 30.4% | 5.5% | 0.96 | -6.5% | 534 | 1.58 | 9.2% | 99.8 | 2/2 | 1.00 | 1.01 | -0.06 | 4 | 9.4% | 0.69 | 0.63 | 29.9% | 28.6% | 28.5% | 28.8%/21.1% | 20.9 (interpolated) | pass | 0.312 (unverified) | 0.34 |
| 197 | `cfg_1bb6` | timeframe=1min, setup=D, gap_min=0.1, side=long, filter=no_mon, plan=trail, stop=gap1, exit=eod | 0/0/50/139 | 189 | 21.3% | 3.9% | 0.82 | -5.1% | 464 | 1.46 | 6.9% | 94.5 | 2/2 | 1.00 | 0.73 | 0.10 | 4 | 9.8% | 0.54 | 0.65 | 20.4% | 19.3% | 24.3% | 18.4%/13.7% | 16.3 (interpolated) | pass | 0.223 (unverified) | 0.68 |
| 198 | `cfg_ce52` | timeframe=1min, setup=C, gap_min=0.1, side=short, filter=none, plan=full, stop=gap1, exit=120m | 56/49/0/1 | 106 | 7.6% | 1.5% | 0.83 | -1.9% | 225 | 1.69 | 1.3% | 53.4 | 2/2 | 1.00 | 0.70 | 0.13 | 4 | 4.1% | 0.46 | 0.63 | 7.2% | 6.8% | 6.2% | 6.8%/5.0% | 10.6 (interpolated) | pass | 0.228 (unverified) | 0.24 |
| 199 | `cfg_60ec` | timeframe=1min, setup=A, gap_min=0.4, side=short, filter=with, plan=full, stop=base, exit=eod | 17/0/2/89 | 108 | 7.0% | 1.4% | 0.82 | -2.1% | 582 | 1.94 | 0.7% | 53.9 | 2/2 | 1.00 | 0.85 | -0.02 | 4 | 4.0% | 0.42 | 0.95 | 6.6% | 6.2% | 4.9% | 6.5%/5.0% | 10.1 (interpolated) | pass | 0.164 (unverified) | 0.46 |
| 200 | `cfg_aad3` | timeframe=1min, setup=C, gap_min=0.1, side=both, filter=vol_lo, plan=half, stop=gap1, exit=120m | 72/28/0/0 | 100 | 5.6% | 1.1% | 0.89 | -2.2% | 328 | 1.74 | 0.9% | 50.7 | 2/2 | 1.00 | 0.56 | 0.33 | 4 | 3.1% | 0.43 | 0.44 | 5.0% | 4.6% | 4.4% | 4.8%/3.7% | 8.1 (interpolated) | pass | 0.293 (unverified) | -0.55 |
| 201 | `cfg_256f` | timeframe=1min, setup=C, gap_min=0.1, side=short, filter=none, plan=full, stop=base, exit=120m | 56/47/0/3 | 106 | 7.6% | 1.5% | 0.83 | -1.9% | 194 | 1.70 | 1.3% | 53.4 | 2/2 | 1.00 | 0.67 | 0.16 | 4 | 4.1% | 0.46 | 0.63 | 7.3% | 6.9% | 6.1% | 7.0%/4.9% | 10.6 (interpolated) | pass | 0.228 (unverified) | 0.23 |
| 202 | `cfg_5fd2` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=on_in, plan=trail, stop=gap1, exit=eod | 0/0/45/121 | 166 | 16.2% | 3.1% | 0.81 | -4.0% | 321 | 1.50 | 6.1% | 81.2 | 2/2 | 1.00 | 0.81 | 0.00 | 5 | 9.2% | 0.43 | 0.64 | 15.8% | 15.2% | 17.3% | 14.3%/11.1% | 14.1 (interpolated) | pass | 0.223 (unverified) | -0.51 |
| 203 | `cfg_9170` | timeframe=1min, setup=D, gap_min=0.4, side=both, filter=on_in, plan=p50, stop=gap1, exit=eod | 42/0/40/49 | 131 | 14.2% | 2.7% | 0.89 | -3.4% | 281 | 1.61 | 4.9% | 64.9 | 2/2 | 1.00 | 0.55 | 0.34 | 4 | 6.1% | 0.53 | 0.52 | 13.7% | 13.2% | 14.3% | 13.0%/9.8% | 15.9 (interpolated) | pass | 0.288 (unverified) | -0.74 |
| 204 | `cfg_5208` | timeframe=1min, setup=B, gap_min=0.1, side=short, filter=none, plan=full, stop=gap1, exit=120m | 63/60/0/8 | 131 | 10.3% | 2.0% | 0.80 | -2.3% | 316 | 1.51 | 1.9% | 64.7 | 2/2 | 1.00 | 0.65 | 0.15 | 4 | 3.9% | 0.62 | 0.62 | 9.7% | 9.4% | 11.8% | 9.4%/6.8% | 11.4 (interpolated) | pass | 0.209 (unverified) | -0.06 |
| 205 | `cfg_c419` | timeframe=1min, setup=C, gap_min=0.1, side=short, filter=none, plan=half, stop=base, exit=eod | 86/0/14/6 | 106 | 7.9% | 1.5% | 0.86 | -1.9% | 326 | 1.75 | 1.9% | 53.8 | 2/2 | 1.00 | 0.89 | -0.02 | 5 | 3.9% | 0.51 | 0.62 | 7.3% | 7.0% | 6.2% | 7.3%/5.6% | 10.2 (interpolated) | pass | 0.263 (unverified) | 0.30 |
| 206 | `cfg_fb4f` | timeframe=1min, setup=A, gap_min=0.1, side=short, filter=on_in, plan=none, stop=base, exit=eod | 0/0/18/89 | 107 | 8.3% | 1.6% | 0.78 | -3.1% | 610 | 2.02 | 1.6% | 53.5 | 2/2 | 1.00 | 0.76 | 0.02 | 3 | 2.6% | 0.70 | 1.09 | 7.9% | 7.2% | 8.0% | 7.6%/5.0% | 11.4 (interpolated) | pass | 0.123 (unverified) | -0.78 |
| 207 | `cfg_4bd2` | timeframe=1min, setup=D, gap_min=0.25, side=both, filter=vol_lo, plan=full, stop=gap1, exit=eod | 103/0/74/27 | 204 | 16.9% | 3.2% | 0.78 | -4.5% | 196 | 1.35 | 8.4% | 101.9 | 3/3 | 1.00 | 0.74 | 0.04 | 5 | 10.3% | 0.35 | 0.48 | 16.2% | 15.0% | 17.1% | 15.9%/11.3% | 12.3 (interpolated) | pass | 0.208 (unverified) | 0.27 |
| 208 | `cfg_e681` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=with, plan=trail, stop=gap1, exit=eod | 0/0/71/159 | 230 | 19.9% | 3.7% | 0.79 | -7.2% | 287 | 1.41 | 9.3% | 111.8 | 2/2 | 1.00 | 0.84 | -0.05 | 4 | 12.4% | 0.38 | 0.58 | 18.8% | 17.9% | 17.9% | 18.6%/13.4% | 12.0 (interpolated) | pass | 0.214 (unverified) | -0.10 |
| 209 | `cfg_9b48` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=no_mon, plan=full, stop=base, exit=eod | 132/0/66/42 | 240 | 20.2% | 3.7% | 0.80 | -5.2% | 203 | 1.35 | 8.7% | 119.3 | 2/2 | 1.00 | 0.69 | 0.10 | 5 | 12.5% | 0.36 | 0.54 | 19.5% | 16.7% | 17.6% | 18.0%/13.3% | 12.7 (interpolated) | pass | 0.211 (unverified) | -0.02 |
| 210 | `cfg_d98e` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=on_in, plan=be50, stop=gap1, exit=eod | 57/0/27/67 | 151 | 10.9% | 2.1% | 0.80 | -2.3% | 297 | 1.59 | 3.9% | 74.1 | 2/2 | 1.00 | 0.57 | 0.22 | 5 | 7.1% | 0.33 | 0.73 | 10.4% | 9.8% | 11.6% | 9.9%/7.5% | 11.8 (interpolated) | pass | 0.204 (unverified) | -0.28 |
| 211 | `cfg_f6d8` | timeframe=1min, setup=B, gap_min=0.4, side=both, filter=with, plan=full, stop=base, exit=eod | 45/0/10/46 | 101 | 17.3% | 3.2% | 0.98 | -3.8% | 515 | 1.81 | 2.2% | 50.7 | 2/2 | 1.00 | 0.94 | 0.04 | 5 | 9.8% | 0.43 | 0.68 | 16.9% | 16.5% | 16.5% | 15.9%/12.0% | 22.4 (interpolated) | pass | 0.319 (unverified) | 0.44 |
| 212 | `cfg_5143` | timeframe=1min, setup=B, gap_min=0.1, side=short, filter=no_mon, plan=full, stop=gap1, exit=eod | 68/0/26/14 | 108 | 14.2% | 2.7% | 0.79 | -3.0% | 308 | 1.61 | 3.4% | 53.1 | 2/2 | 1.00 | 0.87 | -0.07 | 5 | 6.8% | 0.52 | 0.66 | 13.8% | 14.0% | 14.9% | 13.4%/10.5% | 20.0 (interpolated) | pass | 0.216 (unverified) | -0.10 |
| 213 | `cfg_4106` | timeframe=1min, setup=D, gap_min=0.25, side=both, filter=vol_hi, plan=none, stop=gap1, exit=120m | 0/184/0/13 | 197 | 20.8% | 3.9% | 0.81 | -7.6% | 422 | 1.42 | 4.1% | 97.6 | 3/3 | 1.00 | 0.58 | 0.23 | 3 | 3.5% | 0.83 | 0.62 | 20.1% | 19.7% | 23.3% | 19.6%/14.5% | 15.7 (interpolated) | pass | 0.204 (unverified) | 0.37 |
| 214 | `cfg_9b4b` | timeframe=1min, setup=D, gap_min=0.1, side=both, filter=on_in, plan=full, stop=gap1, exit=eod | 146/0/67/42 | 255 | 22.7% | 4.2% | 0.93 | -6.0% | 490 | 1.40 | 8.6% | 127.0 | 2/2 | 1.00 | 0.53 | 0.41 | 4 | 11.5% | 0.48 | 0.47 | 21.5% | 20.2% | 23.7% | 19.1%/14.8% | 11.9 (interpolated) | pass | 0.310 (unverified) | -0.40 |
| 215 | `cfg_6465` | timeframe=1min, setup=B, gap_min=0.1, side=short, filter=no_mon, plan=trail, stop=gap1, exit=120m | 0/68/0/54 | 122 | 10.7% | 2.0% | 0.82 | -2.6% | 213 | 1.54 | 2.1% | 59.8 | 2/2 | 1.00 | 0.77 | 0.05 | 4 | 5.9% | 0.45 | 0.67 | 10.4% | 10.0% | 11.6% | 9.8%/7.5% | 14.0 (interpolated) | pass | 0.215 (unverified) | 0.18 |
| 216 | `cfg_b97d` | timeframe=1min, setup=B, gap_min=0.1, side=short, filter=none, plan=be50, stop=gap1, exit=120m | 50/46/0/35 | 131 | 9.3% | 1.8% | 0.78 | -2.3% | 417 | 1.55 | 1.6% | 64.7 | 2/2 | 1.00 | 0.57 | 0.21 | 5 | 3.9% | 0.58 | 0.68 | 8.8% | 8.4% | 10.4% | 8.5%/6.2% | 10.7 (interpolated) | pass | 0.189 (unverified) | -0.11 |
| 217 | `cfg_4657` | timeframe=1min, setup=D, gap_min=0.25, side=short, filter=on_in, plan=full, stop=gap1, exit=eod | 65/0/44/14 | 123 | 11.9% | 2.3% | 0.77 | -5.4% | 610 | 1.47 | 5.0% | 60.5 | 3/3 | 1.00 | 0.71 | 0.07 | 4 | 4.9% | 0.56 | 0.68 | 11.5% | 11.1% | 12.8% | 10.5%/8.2% | 15.2 (interpolated) | pass | 0.194 (unverified) | -0.27 |
| 218 | `cfg_41a5` | timeframe=1min, setup=D, gap_min=0.25, side=short, filter=vol_hi, plan=trail, stop=gap1, exit=120m | 0/82/0/29 | 111 | 13.5% | 2.6% | 0.82 | -3.3% | 309 | 1.61 | 2.1% | 53.6 | 3/3 | 1.00 | 0.57 | 0.24 | 5 | 5.2% | 0.62 | 0.70 | 13.1% | 12.7% | 14.1% | 12.1%/8.8% | 18.3 (interpolated) | pass | 0.209 (unverified) | 0.20 |
| 219 | `cfg_83b7` | timeframe=1min, setup=A, gap_min=0.1, side=short, filter=on_ext, plan=be50, stop=base, exit=120m | 25/7/0/142 | 174 | 6.8% | 1.3% | 0.77 | -3.1% | 687 | 1.63 | 0.6% | 86.4 | 2/2 | 1.00 | 0.73 | 0.04 | 3 | 3.0% | 0.56 | 0.88 | 6.2% | 5.7% | 0.9% | 6.3%/4.8% | 6.5 (interpolated) | pass | 0.146 (unverified) | -0.12 |
| 220 | `cfg_365d` | timeframe=1min, setup=B, gap_min=0.1, side=short, filter=no_mon, plan=be50, stop=gap1, exit=eod | 52/0/19/37 | 108 | 12.0% | 2.3% | 0.77 | -3.0% | 299 | 1.68 | 2.7% | 53.3 | 2/2 | 1.00 | 0.85 | -0.08 | 4 | 6.1% | 0.49 | 0.71 | 11.6% | 11.5% | 13.3% | 11.1%/8.9% | 16.8 (interpolated) | pass | 0.202 (unverified) | -0.15 |
| 221 | `cfg_c3fd` | timeframe=1min, setup=D, gap_min=0.25, side=short, filter=no_mon, plan=trail, stop=gap1, exit=120m | 0/130/0/77 | 207 | 19.4% | 3.6% | 0.95 | -4.5% | 379 | 1.50 | 3.6% | 102.4 | 3/3 | 1.00 | 0.73 | 0.22 | 4 | 9.4% | 0.51 | 0.57 | 18.4% | 18.0% | 18.2% | 17.0%/12.9% | 12.9 (interpolated) | pass | 0.313 (unverified) | 0.44 |
| 222 | `cfg_6e85` | timeframe=1min, setup=A, gap_min=0.1, side=short, filter=vol_hi, plan=be50, stop=base, exit=120m | 20/7/0/95 | 122 | 6.2% | 1.2% | 0.79 | -2.0% | 690 | 1.77 | 0.4% | 60.4 | 2/2 | 1.00 | 0.71 | 0.08 | 4 | 3.5% | 0.43 | 0.94 | 5.8% | 5.3% | 2.2% | 5.6%/3.8% | 8.3 (interpolated) | pass | 0.154 (unverified) | -0.66 |
| 223 | `cfg_cedc` | timeframe=1min, setup=D, gap_min=0.4, side=both, filter=none, plan=full, stop=gap1, exit=eod | 110/0/144/27 | 281 | 29.6% | 5.3% | 0.76 | -7.3% | 515 | 1.29 | 15.1% | 142.4 | 2/2 | 1.00 | 0.62 | 0.14 | 5 | 15.0% | 0.43 | 0.55 | 28.7% | 28.2% | 30.2% | 26.3%/19.4% | 13.0 (interpolated) | pass | 0.193 (unverified) | -0.03 |
| 224 | `cfg_7cbb` | timeframe=1min, setup=A, gap_min=0.1, side=short, filter=vol_hi, plan=full, stop=base, exit=120m | 22/7/0/93 | 122 | 6.0% | 1.2% | 0.76 | -2.1% | 687 | 1.68 | 0.4% | 60.4 | 2/2 | 1.00 | 0.72 | 0.05 | 5 | 3.4% | 0.44 | 0.97 | 5.5% | 5.1% | 3.1% | 5.6%/4.2% | 8.1 (interpolated) | pass | 0.138 (unverified) | -0.74 |
| 225 | `cfg_0f2d` | timeframe=1min, setup=D, gap_min=0.1, side=both, filter=on_in, plan=none, stop=gap1, exit=eod | 0/0/212/84 | 296 | 41.3% | 7.2% | 0.94 | -7.6% | 307 | 1.38 | 18.5% | 149.5 | 2/2 | 1.00 | 0.70 | 0.24 | 5 | 15.5% | 0.57 | 0.52 | 40.6% | 36.8% | 40.7% | 35.5%/26.7% | 18.1 (interpolated) | pass | 0.300 (unverified) | -0.02 |
| 226 | `cfg_2b6c` | timeframe=1min, setup=D, gap_min=0.25, side=long, filter=no_mon, plan=none, stop=gap1, exit=eod | 0/0/110/24 | 134 | 26.0% | 4.7% | 0.81 | -6.6% | 649 | 1.54 | 9.1% | 68.6 | 3/3 | 1.00 | 0.68 | 0.13 | 4 | 8.6% | 0.67 | 0.76 | 23.7% | 22.7% | 26.3% | 22.3%/17.3% | n/a (profitable_beyond_25.0x) | pass | 0.195 (unverified) | 0.62 |
| 227 | `cfg_c13a` | timeframe=1min, setup=D, gap_min=0.4, side=both, filter=vol_lo, plan=full, stop=base, exit=eod | 57/0/48/36 | 141 | 14.6% | 2.8% | 0.80 | -6.0% | 373 | 1.42 | 5.7% | 70.9 | 2/2 | 1.00 | 0.45 | 0.35 | 4 | 7.2% | 0.48 | 0.56 | 14.2% | 13.6% | 13.0% | 13.6%/10.2% | 15.3 (interpolated) | pass | 0.209 (unverified) | -0.11 |
| 228 | `cfg_1bce` | timeframe=1min, setup=A, gap_min=0.1, side=short, filter=with, plan=half, stop=base, exit=eod | 67/0/0/161 | 228 | 5.0% | 1.0% | 0.76 | -2.0% | 560 | 1.40 | 0.4% | 113.3 | 2/2 | 1.00 | 0.74 | 0.03 | 3 | 2.9% | 0.43 | 0.76 | 4.2% | 3.4% | 1.7% | 4.6%/3.3% | 4.1 (interpolated) | pass | 0.159 (unverified) | -0.24 |
| 229 | `cfg_365d` | timeframe=1min, setup=D, gap_min=0.25, side=short, filter=no_mon, plan=trail, stop=gap1, exit=eod | 0/0/60/147 | 207 | 18.4% | 3.4% | 0.77 | -5.5% | 520 | 1.38 | 8.2% | 102.1 | 3/3 | 1.00 | 0.70 | 0.07 | 5 | 11.5% | 0.34 | 0.58 | 18.2% | 17.4% | 18.4% | 17.6%/12.9% | 13.5 (interpolated) | pass | 0.198 (unverified) | -0.08 |
| 230 | `cfg_ba2f` | timeframe=1min, setup=C, gap_min=0.1, side=short, filter=no_mon, plan=trail, stop=base, exit=120m | 0/59/0/43 | 102 | 7.4% | 1.4% | 0.75 | -1.6% | 270 | 1.61 | 1.5% | 50.7 | 2/2 | 1.00 | 0.60 | 0.15 | 4 | 4.0% | 0.45 | 0.78 | 7.0% | 6.6% | 6.3% | 6.8%/5.3% | 11.1 (interpolated) | pass | 0.173 (unverified) | 0.51 |
| 231 | `cfg_e713` | timeframe=1min, setup=C, gap_min=0.1, side=short, filter=no_mon, plan=trail, stop=gap1, exit=120m | 0/60/0/42 | 102 | 7.3% | 1.4% | 0.75 | -2.0% | 373 | 1.60 | 1.5% | 50.8 | 2/2 | 1.00 | 0.82 | -0.07 | 4 | 3.8% | 0.48 | 0.79 | 6.9% | 6.6% | 6.5% | 6.6%/5.2% | 11.4 (interpolated) | pass | 0.171 (unverified) | 0.57 |
| 232 | `cfg_5d7d` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=no_mon, plan=full, stop=gap1, exit=120m | 90/132/0/18 | 240 | 13.6% | 2.6% | 0.78 | -3.6% | 382 | 1.35 | 3.5% | 118.2 | 2/2 | 1.00 | 0.89 | -0.11 | 3 | 7.0% | 0.46 | 0.56 | 12.7% | 12.1% | 13.9% | 12.3%/8.9% | 9.1 (interpolated) | pass | 0.195 (unverified) | 0.11 |
| 233 | `cfg_5910` | timeframe=1min, setup=B, gap_min=0.25, side=both, filter=no_mon, plan=none, stop=base, exit=eod | 0/0/81/87 | 168 | 30.6% | 5.5% | 0.99 | -6.5% | 325 | 1.70 | 7.7% | 84.5 | 3/3 | 1.00 | 0.96 | 0.04 | 4 | 8.7% | 0.72 | 0.63 | 29.4% | 28.8% | 27.9% | 26.3%/18.2% | 25.0 (interpolated) | pass | 0.344 (unverified) | 0.45 |
| 234 | `cfg_b0b0` | timeframe=1min, setup=C, gap_min=0.1, side=both, filter=no_mon, plan=full, stop=gap1, exit=eod | 91/0/43/10 | 144 | 14.6% | 2.8% | 0.75 | -4.9% | 333 | 1.52 | 4.7% | 72.0 | 2/2 | 1.00 | 0.92 | -0.16 | 4 | 6.5% | 0.56 | 0.64 | 13.5% | 13.0% | 13.0% | 12.6%/9.6% | 13.6 (interpolated) | pass | 0.201 (unverified) | 0.02 |
| 235 | `cfg_564f` | timeframe=1min, setup=D, gap_min=0.1, side=both, filter=with, plan=trail, stop=gap1, exit=eod | 0/0/129/273 | 402 | 28.5% | 5.1% | 0.76 | -7.8% | 258 | 1.26 | 16.4% | 202.0 | 2/2 | 1.00 | 0.69 | 0.07 | 5 | 19.2% | 0.29 | 0.57 | 26.3% | 25.5% | 27.6% | 25.4%/16.8% | 9.4 (interpolated) | pass | 0.190 (unverified) | 0.26 |
| 236 | `cfg_a7cd` | timeframe=1min, setup=C, gap_min=0.1, side=both, filter=vol_lo, plan=p50, stop=gap1, exit=120m | 35/36/0/29 | 100 | 4.9% | 1.0% | 0.76 | -2.3% | 386 | 1.65 | 1.0% | 50.5 | 2/2 | 1.00 | 0.50 | 0.26 | 4 | 2.6% | 0.46 | 0.60 | 4.5% | 4.1% | 4.0% | 4.5%/3.3% | 7.3 (interpolated) | pass | 0.204 (unverified) | -0.61 |
| 237 | `cfg_7813` | timeframe=1min, setup=D, gap_min=0.25, side=short, filter=no_mon, plan=none, stop=gap1, exit=120m | 0/195/0/12 | 207 | 18.5% | 3.5% | 0.83 | -4.6% | 379 | 1.43 | 4.4% | 102.5 | 3/3 | 1.00 | 0.67 | 0.16 | 3 | 8.8% | 0.52 | 0.65 | 17.6% | 16.9% | 18.3% | 16.0%/11.7% | 12.6 (interpolated) | pass | 0.217 (unverified) | 0.65 |
| 238 | `cfg_6493` | timeframe=1min, setup=A, gap_min=0.25, side=short, filter=on_ext, plan=be50, stop=base, exit=120m | 19/7/0/130 | 156 | 6.5% | 1.3% | 0.76 | -2.7% | 687 | 1.67 | 0.6% | 77.7 | 3/3 | 1.00 | 0.69 | 0.07 | 3 | 3.0% | 0.54 | 0.91 | 6.0% | 5.5% | 0.3% | 6.0%/4.6% | 6.8 (interpolated) | pass | 0.136 (unverified) | -0.09 |
| 239 | `cfg_960b` | timeframe=1min, setup=D, gap_min=0.4, side=both, filter=on_in, plan=be50, stop=gap1, exit=eod | 42/0/40/49 | 131 | 14.0% | 2.7% | 0.79 | -4.0% | 297 | 1.59 | 4.9% | 65.2 | 2/2 | 1.00 | 0.43 | 0.35 | 4 | 6.6% | 0.49 | 0.69 | 13.6% | 13.2% | 13.2% | 13.1%/10.3% | 16.3 (interpolated) | pass | 0.202 (unverified) | -0.58 |
| 240 | `cfg_affa` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=no_mon, plan=none, stop=gap1, exit=eod | 0/0/201/60 | 261 | 33.4% | 5.9% | 0.79 | -8.8% | 148 | 1.36 | 17.0% | 128.8 | 2/2 | 1.00 | 0.73 | 0.07 | 5 | 16.1% | 0.52 | 0.59 | 31.7% | 31.0% | 33.3% | 30.0%/20.9% | 17.3 (interpolated) | pass | 0.200 (unverified) | -0.12 |
| 241 | `cfg_5246` | timeframe=1min, setup=D, gap_min=0.25, side=short, filter=no_mon, plan=half, stop=gap1, exit=120m | 121/73/0/9 | 203 | 12.1% | 2.3% | 0.80 | -4.2% | 544 | 1.38 | 2.4% | 100.5 | 3/3 | 1.00 | 0.69 | 0.11 | 4 | 4.4% | 0.63 | 0.56 | 11.1% | 10.7% | 12.2% | 10.3%/8.6% | 9.6 (interpolated) | pass | 0.214 (unverified) | -0.08 |
| 242 | `cfg_4dc1` | timeframe=1min, setup=D, gap_min=0.1, side=short, filter=no_mon, plan=half, stop=gap1, exit=120m | 150/75/0/15 | 240 | 12.0% | 2.3% | 0.78 | -4.3% | 544 | 1.35 | 2.5% | 119.2 | 2/2 | 1.00 | 0.74 | 0.05 | 4 | 3.1% | 0.74 | 0.55 | 10.6% | 10.0% | 12.9% | 10.8%/7.7% | 8.4 (interpolated) | pass | 0.206 (unverified) | -0.01 |
| 243 | `cfg_e53f` | timeframe=1min, setup=D, gap_min=0.25, side=both, filter=on_in, plan=none, stop=base, exit=eod | 0/0/145/60 | 205 | 28.0% | 5.1% | 0.78 | -6.3% | 320 | 1.38 | 12.5% | 101.1 | 3/3 | 1.00 | 0.19 | 0.59 | 5 | 9.8% | 0.61 | 0.71 | 27.0% | 26.5% | 30.9% | 25.5%/17.8% | 17.8 (interpolated) | pass | 0.181 (unverified) | -0.08 |
| 244 | `cfg_647c` | timeframe=1min, setup=C, gap_min=0.25, side=both, filter=with, plan=full, stop=gap1, exit=120m | 58/59/0/1 | 118 | 9.4% | 1.8% | 0.77 | -3.8% | 654 | 1.56 | 1.6% | 59.1 | 3/3 | 1.00 | 0.74 | 0.03 | 4 | 2.7% | 0.71 | 0.78 | 9.0% | 8.6% | 8.1% | 8.7%/6.0% | 10.7 (interpolated) | pass | 0.177 (unverified) | -0.54 |
| 245 | `cfg_f8cd` | timeframe=1min, setup=D, gap_min=0.25, side=short, filter=no_mon, plan=none, stop=gap1, exit=eod | 0/0/171/36 | 207 | 30.0% | 5.4% | 0.78 | -5.7% | 189 | 1.39 | 14.3% | 102.2 | 3/3 | 1.00 | 0.79 | -0.01 | 5 | 16.9% | 0.44 | 0.66 | 29.5% | 28.3% | 31.1% | 26.9%/18.4% | 19.0 (interpolated) | pass | 0.188 (unverified) | -0.14 |
| 246 | `cfg_8ebb` | timeframe=1min, setup=D, gap_min=0.25, side=short, filter=no_mon, plan=trail, stop=base, exit=120m | 0/118/0/89 | 207 | 17.0% | 3.2% | 0.84 | -4.2% | 372 | 1.43 | 3.5% | 101.4 | 3/3 | 1.00 | 0.60 | 0.25 | 4 | 7.5% | 0.56 | 0.65 | 16.3% | 15.8% | 16.7% | 15.4%/10.9% | 11.3 (interpolated) | pass | 0.230 (unverified) | 0.28 |
| 247 | `cfg_3271` | timeframe=1min, setup=B, gap_min=0.25, side=both, filter=no_mon, plan=trail, stop=base, exit=eod | 0/0/9/159 | 168 | 13.7% | 2.6% | 0.77 | -6.5% | 720 | 1.41 | 3.6% | 83.9 | 3/3 | 1.00 | 0.75 | 0.02 | 4 | 4.7% | 0.65 | 0.65 | 12.9% | 12.4% | 11.4% | 12.9%/9.3% | 12.3 (interpolated) | pass | 0.179 (unverified) | 0.09 |
| 248 | `cfg_b81c` | timeframe=1min, setup=B, gap_min=0.1, side=both, filter=with, plan=full, stop=base, exit=eod | 88/0/12/71 | 171 | 17.7% | 3.3% | 0.92 | -4.9% | 414 | 1.54 | 2.9% | 84.8 | 2/2 | 1.00 | 0.91 | 0.01 | 4 | 8.2% | 0.54 | 0.67 | 17.2% | 16.8% | 17.5% | 16.4%/12.5% | 14.0 (interpolated) | pass | 0.274 (unverified) | 0.28 |
| 249 | `cfg_507f` | timeframe=1min, setup=B, gap_min=0.4, side=both, filter=no_mon, plan=none, stop=base, exit=eod | 0/0/53/60 | 113 | 26.0% | 4.7% | 0.93 | -5.7% | 524 | 1.86 | 5.1% | 57.5 | 2/2 | 1.00 | 0.96 | -0.03 | 4 | 10.9% | 0.58 | 0.75 | 25.6% | 25.2% | 23.3% | 23.5%/15.4% | n/a (profitable_beyond_25.0x) | pass | 0.260 (unverified) | 0.30 |
| 250 | `cfg_d15e` | timeframe=1min, setup=B, gap_min=0.1, side=both, filter=no_mon, plan=trail, stop=base, exit=eod | 0/0/12/189 | 201 | 13.9% | 2.6% | 0.75 | -6.6% | 464 | 1.36 | 4.3% | 99.5 | 2/2 | 1.00 | 0.87 | -0.11 | 4 | 5.9% | 0.57 | 0.64 | 12.8% | 12.3% | 11.4% | 11.7%/9.2% | 10.3 (interpolated) | pass | 0.171 (unverified) | 0.04 |
| 251 | `cfg_a07e` | timeframe=1min, setup=C, gap_min=0.25, side=both, filter=no_mon, plan=none, stop=gap1, exit=eod | 0/0/125/17 | 142 | 22.6% | 4.2% | 0.76 | -7.8% | 773 | 1.54 | 9.9% | 71.9 | 3/3 | 1.00 | 0.76 | 0.00 | 4 | 2.3% | 0.90 | 0.75 | 20.9% | 18.3% | 21.2% | 17.7%/13.1% | 21.7 (interpolated) | pass | 0.194 (unverified) | 0.23 |
| 252 | `cfg_b9fc` | timeframe=1min, setup=B, gap_min=0.1, side=both, filter=with, plan=none, stop=base, exit=120m | 0/118/0/77 | 195 | 14.1% | 2.7% | 0.75 | -3.9% | 263 | 1.39 | 3.1% | 95.9 | 2/2 | 1.00 | 0.75 | 0.01 | 5 | 6.6% | 0.53 | 0.77 | 13.4% | 12.8% | 14.6% | 12.8%/8.2% | 11.4 (interpolated) | pass | 0.170 (unverified) | 0.11 |
| 253 | `cfg_6c7f` | timeframe=1min, setup=B, gap_min=0.4, side=both, filter=with, plan=none, stop=base, exit=eod | 0/0/46/56 | 102 | 20.8% | 3.9% | 0.83 | -5.3% | 395 | 1.79 | 4.5% | 51.6 | 2/2 | 1.00 | 0.77 | 0.06 | 4 | 8.6% | 0.59 | 0.90 | 20.5% | 20.5% | 20.0% | 19.1%/11.1% | n/a (profitable_beyond_25.0x) | pass | 0.165 (unverified) | 0.64 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 7.9% / 1.46 / 67 | 3.8% / 0.97 / 74 | 14.6% / 1.65 / 97 | 1.6% / 0.33 / 86 | 23.5% / 2.35 / 80 |
| 2 | 5.4% / 1.97 / 56 | 4.4% / 1.58 / 88 | 6.4% / 1.80 / 82 | 2.7% / 1.14 / 69 | 3.9% / 0.94 / 68 |
| 3 | 1.4% / 0.66 / 27 | 2.7% / 1.02 / 42 | 4.4% / 1.26 / 46 | 4.0% / 1.43 / 31 | 12.3% / 2.22 / 36 |
| 4 | 4.7% / 1.77 / 43 | 4.7% / 1.68 / 80 | 6.9% / 1.97 / 71 | 1.2% / 0.54 / 51 | 4.5% / 1.08 / 60 |
| 5 | 8.6% / 1.62 / 57 | 2.7% / 0.71 / 64 | 9.7% / 1.16 / 75 | 2.1% / 0.47 / 68 | 24.5% / 2.38 / 69 |
| 6 | 1.3% / 0.61 / 24 | 2.4% / 0.92 / 39 | 4.1% / 1.19 / 43 | 3.7% / 1.34 / 23 | 12.3% / 2.22 / 33 |
| 7 | 6.2% / 1.94 / 56 | 4.2% / 1.51 / 88 | 6.4% / 1.52 / 82 | 3.9% / 1.36 / 69 | 3.2% / 0.78 / 68 |
| 8 | 4.7% / 1.86 / 56 | 3.6% / 1.65 / 88 | 5.7% / 1.64 / 82 | 2.9% / 1.27 / 69 | 2.1% / 0.60 / 68 |
| 9 | 2.7% / 1.42 / 29 | 3.2% / 1.76 / 62 | 4.2% / 1.65 / 58 | 0.4% / 0.32 / 46 | 3.0% / 1.12 / 31 |
| 10 | 3.0% / 1.35 / 29 | 3.0% / 1.68 / 62 | 5.9% / 1.86 / 58 | 0.4% / 0.29 / 46 | 2.9% / 1.12 / 31 |
| 11 | 11.4% / 3.15 / 67 | 3.5% / 1.15 / 74 | 6.2% / 0.90 / 97 | 3.9% / 1.17 / 86 | 7.9% / 1.09 / 80 |
| 12 | 9.7% / 2.72 / 67 | 3.2% / 1.02 / 74 | 3.7% / 0.58 / 97 | 4.5% / 1.25 / 86 | 13.1% / 1.57 / 80 |
| 13 | 11.6% / 3.27 / 57 | 3.0% / 1.01 / 64 | 4.3% / 0.66 / 75 | 3.7% / 1.14 / 68 | 9.2% / 1.28 / 69 |
| 14 | 5.1% / 1.52 / 27 | 4.8% / 1.59 / 42 | 0.7% / 0.13 / 46 | 7.3% / 2.39 / 31 | 13.5% / 1.91 / 36 |
| 15 | 11.9% / 1.51 / 54 | 6.2% / 1.45 / 56 | 17.7% / 1.50 / 78 | 2.5% / 0.45 / 64 | 19.3% / 1.39 / 66 |
| 16 | 10.2% / 2.88 / 57 | 2.6% / 0.82 / 64 | 1.6% / 0.28 / 75 | 4.5% / 1.28 / 68 | 14.8% / 1.78 / 69 |
| 17 | 2.8% / 1.56 / 56 | 3.2% / 1.77 / 88 | 5.9% / 1.84 / 82 | 2.2% / 1.22 / 69 | 0.5% / 0.19 / 68 |
| 18 | 4.4% / 2.10 / 31 | 0.1% / 0.06 / 39 | 6.7% / 1.73 / 61 | 3.6% / 1.81 / 49 | 3.1% / 0.82 / 34 |
| 19 | 6.5% / 2.55 / 24 | 4.7% / 1.77 / 39 | -0.7% / -0.10 / 43 | 6.6% / 2.31 / 23 | 8.2% / 1.27 / 33 |
| 20 | 2.2% / 0.61 / 67 | 0.7% / 0.25 / 74 | 11.8% / 2.15 / 97 | -0.4% / -0.09 / 86 | 17.1% / 2.23 / 80 |
| 21 | 7.1% / 3.20 / 27 | 4.1% / 1.86 / 42 | -0.2% / -0.02 / 46 | 5.3% / 2.26 / 31 | 6.5% / 1.12 / 36 |
| 22 | 7.1% / 2.25 / 59 | 2.1% / 0.90 / 61 | 10.2% / 1.97 / 93 | 0.2% / 0.07 / 75 | 5.1% / 0.84 / 74 |
| 23 | 6.8% / 2.46 / 18 | 6.0% / 2.35 / 27 | -1.1% / -0.15 / 31 | 6.4% / 2.32 / 15 | 8.9% / 1.32 / 21 |
| 24 | 8.6% / 1.69 / 58 | 7.0% / 1.66 / 64 | 3.6% / 0.52 / 76 | 2.9% / 0.67 / 71 | 16.2% / 1.64 / 72 |
| 25 | 2.9% / 1.30 / 29 | 2.7% / 1.46 / 62 | 4.7% / 1.59 / 58 | 0.5% / 0.36 / 46 | 3.0% / 1.12 / 31 |
| 26 | 4.9% / 2.36 / 31 | -0.2% / -0.08 / 39 | 3.8% / 0.97 / 61 | 4.1% / 2.08 / 49 | 4.0% / 1.09 / 34 |
| 27 | -0.3% / -0.14 / 27 | 3.2% / 1.38 / 42 | 1.1% / 0.36 / 46 | 4.7% / 1.96 / 31 | 10.9% / 2.04 / 36 |
| 28 | 2.5% / 1.39 / 43 | 3.3% / 1.89 / 80 | 5.6% / 1.87 / 71 | 1.1% / 0.66 / 51 | 1.0% / 0.42 / 60 |
| 29 | 1.0% / 0.38 / 24 | 1.4% / 0.70 / 37 | 1.0% / 0.32 / 30 | 5.1% / 3.07 / 25 | 8.0% / 2.24 / 28 |
| 30 | -1.0% / -0.58 / 24 | 2.1% / 1.59 / 37 | 1.9% / 0.94 / 30 | 2.0% / 1.62 / 25 | 6.2% / 2.53 / 28 |
| 31 | 5.9% / 2.65 / 30 | 1.1% / 0.66 / 23 | 0.2% / 0.06 / 23 | 3.1% / 1.43 / 22 | 8.7% / 1.86 / 32 |
| 32 | 6.2% / 2.77 / 33 | 1.5% / 0.87 / 27 | 0.2% / 0.07 / 33 | 3.0% / 1.36 / 30 | 8.3% / 1.76 / 41 |
| 33 | 3.8% / 1.53 / 30 | 4.8% / 1.80 / 50 | 3.0% / 1.02 / 49 | 1.3% / 0.63 / 36 | 3.6% / 0.94 / 38 |
| 34 | 5.7% / 2.34 / 30 | 1.5% / 0.80 / 23 | -0.6% / -0.10 / 23 | 2.9% / 1.30 / 22 | 11.0% / 1.95 / 32 |
| 35 | 5.0% / 0.96 / 72 | 8.9% / 1.91 / 86 | 1.6% / 0.23 / 104 | 7.4% / 1.45 / 97 | 17.6% / 1.69 / 91 |
| 36 | 1.2% / 0.47 / 24 | 1.3% / 0.70 / 37 | 2.6% / 0.66 / 30 | 4.4% / 3.53 / 25 | 8.2% / 2.59 / 28 |
| 37 | 3.2% / 1.38 / 37 | 2.8% / 1.50 / 75 | 3.8% / 1.26 / 73 | 0.3% / 0.21 / 59 | 3.1% / 1.17 / 36 |
| 38 | 3.8% / 1.53 / 30 | 4.6% / 1.71 / 50 | 2.7% / 0.92 / 49 | 1.5% / 0.71 / 36 | 3.4% / 0.89 / 38 |
| 39 | 3.1% / 0.93 / 37 | -1.1% / -0.28 / 37 | 12.5% / 2.27 / 54 | -1.4% / -0.40 / 42 | 13.6% / 1.97 / 41 |
| 40 | 3.2% / 0.90 / 57 | -0.3% / -0.08 / 64 | 7.9% / 1.60 / 75 | -0.3% / -0.07 / 68 | 17.0% / 2.26 / 69 |
| 41 | 4.3% / 1.57 / 43 | 3.2% / 1.22 / 80 | 7.4% / 1.77 / 71 | 1.4% / 0.61 / 51 | 3.2% / 0.74 / 60 |
| 42 | 7.9% / 2.55 / 52 | 1.9% / 0.81 / 56 | 9.2% / 1.84 / 76 | 0.2% / 0.07 / 63 | 4.3% / 0.72 / 64 |
| 43 | 5.9% / 2.39 / 33 | 1.9% / 0.98 / 27 | -0.5% / -0.09 / 33 | 2.8% / 1.24 / 30 | 10.2% / 1.81 / 41 |
| 44 | 13.1% / 1.63 / 58 | 4.3% / 0.89 / 64 | 7.0% / 0.63 / 76 | 2.6% / 0.48 / 71 | 28.8% / 1.96 / 72 |
| 45 | 11.6% / 3.31 / 59 | 4.5% / 1.62 / 61 | 5.9% / 0.82 / 93 | 3.4% / 1.03 / 75 | 4.3% / 0.60 / 74 |
| 46 | -1.2% / -0.58 / 24 | 3.0% / 1.34 / 37 | 0.1% / 0.07 / 30 | 4.2% / 2.38 / 25 | 8.5% / 2.09 / 28 |
| 47 | -1.2% / -0.74 / 24 | 2.7% / 1.66 / 37 | 1.6% / 0.86 / 30 | 1.9% / 1.38 / 25 | 6.6% / 2.15 / 28 |
| 48 | 2.9% / 1.53 / 30 | 2.6% / 1.54 / 55 | 3.2% / 1.33 / 66 | -0.2% / -0.18 / 51 | 0.9% / 0.71 / 26 |
| 49 | -0.8% / -0.47 / 21 | 2.0% / 1.48 / 35 | 1.6% / 0.82 / 27 | 2.0% / 1.65 / 22 | 6.2% / 2.53 / 28 |
| 50 | 7.7% / 3.44 / 27 | 3.3% / 1.74 / 42 | 0.1% / 0.04 / 46 | 3.6% / 1.93 / 31 | 4.3% / 0.90 / 36 |
| 51 | 1.4% / 0.56 / 21 | 1.1% / 0.62 / 35 | 2.4% / 0.60 / 27 | 4.3% / 3.46 / 22 | 8.1% / 2.57 / 28 |
| 52 | 0.4% / 0.20 / 18 | 3.3% / 1.53 / 27 | 2.4% / 0.89 / 31 | 3.6% / 1.64 / 15 | 7.1% / 1.53 / 21 |
| 53 | 2.2% / 1.12 / 27 | 1.9% / 1.05 / 42 | 3.6% / 1.18 / 46 | 1.7% / 0.85 / 31 | 5.6% / 1.49 / 36 |
| 54 | 3.4% / 1.81 / 56 | 3.1% / 1.45 / 79 | 5.3% / 1.65 / 88 | 1.3% / 0.70 / 71 | -0.1% / -0.02 / 61 |
| 55 | 8.6% / 1.51 / 21 | 1.0% / 0.51 / 22 | 15.4% / 2.03 / 27 | 0.1% / 0.05 / 33 | 5.2% / 0.77 / 21 |
| 56 | 11.9% / 2.48 / 18 | 5.5% / 1.80 / 27 | -3.2% / -0.42 / 32 | 3.4% / 1.33 / 15 | 13.6% / 1.47 / 21 |
| 57 | 1.7% / 0.53 / 30 | -1.4% / -0.37 / 35 | 11.6% / 2.15 / 49 | -1.5% / -0.48 / 29 | 14.9% / 2.15 / 35 |
| 58 | 3.9% / 1.74 / 56 | 3.6% / 1.35 / 79 | 5.6% / 1.62 / 88 | 1.4% / 0.70 / 71 | 0.6% / 0.19 / 61 |
| 59 | 10.7% / 2.27 / 41 | 3.7% / 1.09 / 43 | 3.0% / 0.46 / 51 | 4.9% / 1.26 / 44 | 8.8% / 1.04 / 52 |
| 60 | 2.9% / 0.86 / 58 | 2.4% / 0.71 / 64 | 10.8% / 2.00 / 76 | -1.1% / -0.27 / 71 | 14.3% / 1.76 / 72 |
| 61 | 7.8% / 3.52 / 24 | 3.2% / 1.68 / 39 | 0.1% / 0.05 / 43 | 3.4% / 1.85 / 23 | 4.6% / 0.95 / 33 |
| 62 | 3.9% / 1.74 / 37 | 2.4% / 1.00 / 37 | 3.0% / 1.05 / 54 | -0.3% / -0.19 / 42 | 5.3% / 1.33 / 41 |
| 63 | 3.8% / 1.73 / 37 | 2.6% / 1.05 / 37 | 3.5% / 1.22 / 54 | -0.3% / -0.31 / 42 | 4.8% / 1.22 / 41 |
| 64 | 7.7% / 1.48 / 31 | 4.6% / 1.27 / 43 | 1.0% / 0.17 / 52 | 2.4% / 0.60 / 36 | 23.8% / 2.03 / 39 |
| 65 | 7.8% / 3.28 / 47 | 1.7% / 1.16 / 41 | 4.2% / 1.05 / 59 | 1.3% / 0.53 / 58 | 4.0% / 0.80 / 50 |
| 66 | 2.2% / 1.17 / 24 | 1.8% / 0.99 / 39 | 3.6% / 1.20 / 43 | 1.6% / 0.78 / 23 | 5.8% / 1.57 / 33 |
| 67 | 4.7% / 1.41 / 34 | 0.6% / 0.23 / 47 | 11.5% / 1.75 / 64 | 1.4% / 0.40 / 56 | 7.3% / 1.08 / 39 |
| 68 | 3.1% / 1.41 / 30 | 2.6% / 1.54 / 55 | 4.1% / 1.42 / 66 | -0.2% / -0.18 / 51 | 0.9% / 0.71 / 26 |
| 69 | 8.1% / 1.61 / 25 | 3.5% / 1.02 / 39 | 0.3% / 0.08 / 46 | 3.8% / 1.18 / 23 | 24.3% / 2.09 / 35 |
| 70 | 10.3% / 1.28 / 66 | 5.9% / 1.27 / 69 | 20.3% / 1.57 / 100 | 3.3% / 0.54 / 86 | 14.3% / 1.04 / 81 |
| 71 | 9.2% / 3.81 / 47 | 2.0% / 1.44 / 41 | 2.6% / 0.75 / 59 | 1.5% / 0.62 / 58 | 4.5% / 0.96 / 50 |
| 72 | 1.6% / 1.38 / 8 | 0.1% / 0.08 / 28 | 2.1% / 0.73 / 35 | 1.7% / 1.10 / 21 | 4.9% / 2.01 / 12 |
| 73 | 5.9% / 1.96 / 59 | 1.4% / 0.61 / 61 | 9.4% / 1.84 / 93 | -0.5% / -0.15 / 75 | 6.6% / 1.00 / 74 |
| 74 | 1.6% / 1.32 / 8 | 0.5% / 0.28 / 28 | 1.5% / 0.53 / 35 | 1.6% / 0.96 / 21 | 5.8% / 2.32 / 12 |
| 75 | 3.0% / 0.73 / 33 | 3.2% / 1.31 / 27 | 1.8% / 0.35 / 33 | 0.7% / 0.24 / 30 | 16.9% / 2.36 / 41 |
| 76 | 4.1% / 1.29 / 31 | 4.6% / 1.47 / 43 | 2.9% / 0.49 / 52 | 3.5% / 1.32 / 36 | 7.8% / 1.20 / 39 |
| 77 | 7.0% / 1.17 / 31 | -0.1% / -0.05 / 28 | 15.5% / 1.75 / 38 | 1.0% / 0.25 / 41 | 10.5% / 1.28 / 28 |
| 78 | 0.2% / 0.10 / 24 | 2.4% / 1.29 / 39 | 1.8% / 0.68 / 43 | 3.3% / 1.68 / 23 | 6.0% / 1.53 / 33 |
| 79 | 4.7% / 1.74 / 31 | 0.9% / 0.39 / 39 | 3.9% / 0.85 / 61 | 3.9% / 1.81 / 49 | 3.6% / 0.93 / 34 |
| 80 | 6.2% / 1.87 / 31 | 0.8% / 0.29 / 39 | 8.1% / 1.19 / 61 | 2.9% / 0.86 / 49 | 5.8% / 1.01 / 34 |
| 81 | 4.4% / 1.76 / 40 | -1.3% / -0.53 / 43 | 10.3% / 2.42 / 51 | 0.7% / 0.25 / 43 | 7.6% / 1.20 / 51 |
| 82 | 7.8% / 1.47 / 59 | 5.9% / 1.62 / 61 | 13.8% / 1.50 / 93 | -1.7% / -0.33 / 75 | 10.8% / 1.11 / 74 |
| 83 | 0.2% / 0.13 / 27 | 2.6% / 1.40 / 42 | 1.9% / 0.68 / 46 | 3.4% / 1.69 / 31 | 5.6% / 1.41 / 36 |
| 84 | 4.3% / 1.18 / 58 | 0.5% / 0.14 / 64 | 13.6% / 2.18 / 76 | -1.9% / -0.46 / 71 | 15.0% / 1.66 / 72 |
| 85 | 9.3% / 1.83 / 43 | 2.4% / 0.79 / 80 | 4.1% / 0.84 / 71 | 4.0% / 1.30 / 51 | 5.6% / 0.84 / 60 |
| 86 | 1.9% / 1.53 / 8 | 1.2% / 0.76 / 28 | 0.6% / 0.25 / 35 | 2.4% / 1.61 / 21 | 4.0% / 1.61 / 12 |
| 87 | 10.0% / 1.88 / 56 | 2.4% / 0.78 / 88 | 3.3% / 0.65 / 83 | 3.6% / 1.09 / 69 | 3.8% / 0.58 / 68 |
| 88 | 1.7% / 0.75 / 25 | 2.4% / 0.90 / 39 | 4.2% / 1.03 / 46 | 1.6% / 0.69 / 23 | 8.0% / 1.60 / 35 |
| 89 | 6.7% / 2.02 / 31 | 0.4% / 0.16 / 39 | 6.2% / 1.07 / 61 | 2.4% / 0.70 / 49 | 5.7% / 1.08 / 34 |
| 90 | 0.4% / 0.19 / 29 | 3.7% / 1.51 / 48 | -0.1% / -0.01 / 41 | 3.1% / 1.60 / 29 | 8.2% / 1.96 / 31 |
| 91 | 5.2% / 2.16 / 27 | 0.1% / 0.07 / 36 | 1.4% / 0.39 / 52 | 3.9% / 1.51 / 43 | 8.4% / 1.52 / 31 |
| 92 | 1.9% / 1.09 / 14 | 3.3% / 1.56 / 24 | 2.4% / 0.93 / 34 | 0.9% / 0.54 / 15 | 5.7% / 1.24 / 14 |
| 93 | 2.1% / 1.05 / 41 | 4.2% / 1.49 / 63 | 2.2% / 0.76 / 70 | 2.1% / 0.94 / 56 | 4.2% / 1.03 / 53 |
| 94 | 1.0% / 0.42 / 21 | 1.2% / 0.58 / 35 | 0.8% / 0.26 / 27 | 5.0% / 3.03 / 22 | 7.9% / 2.20 / 28 |
| 95 | 2.0% / 0.84 / 31 | 2.5% / 0.90 / 43 | 5.8% / 1.33 / 52 | 1.6% / 0.61 / 36 | 6.5% / 1.31 / 39 |
| 96 | 1.7% / 1.60 / 8 | -0.1% / -0.04 / 28 | 1.7% / 0.64 / 35 | 1.2% / 0.94 / 21 | 4.5% / 2.08 / 12 |
| 97 | 4.2% / 1.65 / 56 | 3.6% / 1.34 / 79 | 4.8% / 1.18 / 88 | 2.3% / 0.89 / 71 | 1.0% / 0.30 / 61 |
| 98 | 10.3% / 1.24 / 72 | 4.6% / 0.84 / 86 | 9.2% / 0.74 / 104 | 6.7% / 1.06 / 97 | 24.7% / 1.65 / 91 |
| 99 | 2.4% / 1.40 / 19 | 2.1% / 1.31 / 56 | 5.7% / 1.68 / 50 | -0.5% / -0.42 / 31 | 1.0% / 0.45 / 28 |
| 100 | 3.8% / 1.23 / 25 | 4.2% / 1.40 / 39 | 1.6% / 0.30 / 46 | 4.4% / 1.82 / 23 | 8.0% / 1.31 / 35 |
| 101 | 1.9% / 1.60 / 8 | 0.4% / 0.27 / 28 | 1.5% / 0.61 / 35 | 2.3% / 1.64 / 21 | 3.1% / 1.28 / 12 |
| 102 | 3.9% / 1.98 / 31 | -0.6% / -0.31 / 39 | 4.8% / 1.32 / 61 | 2.7% / 1.28 / 49 | 3.3% / 0.83 / 34 |
| 103 | 1.4% / 0.52 / 27 | 3.9% / 1.46 / 42 | -1.3% / -0.26 / 46 | 5.9% / 2.12 / 31 | 11.5% / 1.92 / 36 |
| 104 | 8.6% / 1.49 / 21 | 0.8% / 0.38 / 22 | 10.5% / 1.44 / 27 | 3.3% / 0.78 / 33 | 6.5% / 0.97 / 21 |
| 105 | 1.9% / 0.83 / 25 | 2.0% / 0.75 / 39 | 3.1% / 0.73 / 46 | 1.9% / 0.71 / 23 | 13.0% / 1.89 / 35 |
| 106 | 4.3% / 2.22 / 31 | -0.9% / -0.45 / 39 | 2.2% / 0.60 / 61 | 3.3% / 1.72 / 49 | 4.7% / 1.26 / 34 |
| 107 | 10.0% / 2.84 / 59 | 4.4% / 1.48 / 61 | 2.9% / 0.43 / 93 | 2.8% / 0.81 / 75 | 6.7% / 0.85 / 74 |
| 108 | 11.9% / 3.47 / 52 | 4.2% / 1.52 / 56 | 4.2% / 0.60 / 76 | 2.8% / 0.86 / 63 | 4.2% / 0.60 / 64 |
| 109 | 1.9% / 1.84 / 8 | 0.2% / 0.16 / 28 | 1.3% / 0.55 / 35 | 1.9% / 1.61 / 21 | 2.8% / 1.30 / 12 |
| 110 | 3.8% / 1.79 / 56 | 3.1% / 1.46 / 79 | 4.1% / 1.22 / 88 | 1.7% / 0.84 / 71 | 0.0% / 0.03 / 61 |
| 111 | 8.4% / 1.59 / 52 | 5.2% / 1.44 / 56 | 9.8% / 1.11 / 76 | -0.1% / 0.01 / 63 | 10.1% / 1.04 / 64 |
| 112 | 4.0% / 1.41 / 56 | 2.9% / 1.10 / 88 | 6.3% / 1.46 / 83 | 1.6% / 0.64 / 69 | 0.8% / 0.22 / 68 |
| 113 | 3.9% / 1.35 / 41 | -0.2% / -0.07 / 43 | 9.5% / 2.06 / 51 | 1.4% / 0.46 / 44 | 8.7% / 1.21 / 52 |
| 114 | 6.7% / 2.24 / 52 | 0.8% / 0.36 / 56 | 7.8% / 1.63 / 76 | -0.4% / -0.12 / 63 | 6.1% / 0.92 / 64 |
| 115 | 5.2% / 1.58 / 27 | 0.2% / 0.09 / 41 | 7.9% / 1.27 / 52 | 1.3% / 0.36 / 46 | 7.0% / 1.07 / 37 |
| 116 | 0.0% / 0.01 / 29 | 2.4% / 1.58 / 48 | 1.9% / 0.62 / 41 | 0.9% / 0.60 / 29 | 5.7% / 2.22 / 31 |
| 117 | 3.3% / 0.81 / 30 | 2.6% / 1.06 / 23 | 1.1% / 0.24 / 23 | 0.5% / 0.18 / 22 | 16.8% / 2.33 / 32 |
| 118 | 0.6% / 0.48 / 18 | 3.4% / 2.65 / 27 | 1.0% / 0.35 / 31 | -0.0% / -0.03 / 18 | 4.9% / 2.03 / 22 |
| 119 | 4.6% / 2.31 / 29 | 0.9% / 0.89 / 24 | 3.1% / 1.22 / 36 | 1.4% / 0.73 / 38 | 1.0% / 0.34 / 24 |
| 120 | -0.2% / -0.19 / 12 | 0.8% / 0.66 / 38 | 2.4% / 1.28 / 26 | 0.9% / 1.77 / 15 | 2.8% / 1.79 / 15 |
| 121 | 2.9% / 1.76 / 56 | 2.4% / 1.45 / 79 | 4.4% / 1.51 / 88 | 1.4% / 0.84 / 71 | -1.1% / -0.51 / 61 |
| 122 | 6.3% / 2.46 / 21 | 1.6% / 1.09 / 22 | 2.2% / 0.71 / 27 | 0.8% / 0.29 / 33 | 3.7% / 0.83 / 21 |
| 123 | 1.6% / 0.95 / 41 | 3.6% / 1.55 / 63 | 2.3% / 0.83 / 70 | 1.6% / 0.82 / 56 | 2.9% / 0.87 / 53 |
| 124 | -0.1% / -0.04 / 31 | 2.7% / 1.09 / 43 | 3.0% / 0.80 / 52 | 2.3% / 0.89 / 36 | 12.1% / 1.89 / 39 |
| 125 | 2.8% / 1.54 / 25 | 1.7% / 1.07 / 66 | 4.1% / 1.26 / 65 | 0.4% / 0.24 / 43 | 0.9% / 0.39 / 30 |
| 126 | 6.8% / 1.12 / 31 | -0.3% / -0.14 / 28 | 9.0% / 1.03 / 38 | 3.1% / 0.65 / 41 | 12.6% / 1.56 / 28 |
| 127 | 2.1% / 1.03 / 22 | 1.9% / 0.75 / 39 | 3.8% / 1.07 / 49 | 1.0% / 0.44 / 32 | 7.3% / 1.34 / 29 |
| 128 | 2.6% / 1.27 / 12 | 3.5% / 2.00 / 34 | 2.0% / 0.81 / 31 | -0.2% / -0.21 / 20 | 1.9% / 0.88 / 17 |
| 129 | 0.9% / 0.65 / 9 | 1.1% / 0.69 / 30 | 2.2% / 0.79 / 31 | 1.6% / 0.85 / 19 | 4.6% / 1.60 / 19 |
| 130 | 1.2% / 0.61 / 22 | 2.7% / 1.15 / 39 | 0.6% / 0.20 / 49 | 2.3% / 1.19 / 32 | 8.2% / 1.63 / 29 |
| 131 | 6.9% / 1.18 / 27 | 1.0% / 0.33 / 36 | 10.3% / 1.11 / 52 | 5.0% / 1.12 / 43 | 9.3% / 1.13 / 31 |
| 132 | 10.6% / 3.04 / 52 | 3.9% / 1.32 / 56 | 1.5% / 0.25 / 76 | 3.1% / 0.89 / 63 | 6.5% / 0.82 / 64 |
| 133 | -0.6% / -0.52 / 12 | 1.3% / 1.14 / 38 | 2.3% / 1.23 / 26 | 0.9% / 1.77 / 15 | 2.8% / 1.79 / 15 |
| 134 | 2.0% / 1.50 / 12 | 0.6% / 0.35 / 29 | 2.0% / 0.81 / 39 | 1.2% / 0.88 / 25 | 4.2% / 1.44 / 14 |
| 135 | 0.0% / 0.03 / 29 | 3.0% / 1.71 / 48 | 1.4% / 0.49 / 41 | 1.0% / 0.60 / 29 | 6.1% / 1.92 / 31 |
| 136 | 3.0% / 1.72 / 17 | 0.2% / 0.21 / 30 | 4.8% / 2.03 / 23 | -0.4% / -0.95 / 24 | -0.8% / -1.38 / 12 |
| 137 | 1.9% / 1.39 / 29 | 0.0% / 0.01 / 46 | 4.0% / 2.48 / 34 | 0.2% / 0.22 / 33 | -0.7% / -0.64 / 30 |
| 138 | 1.7% / 1.04 / 18 | 3.6% / 1.64 / 27 | -0.4% / -0.10 / 31 | 1.2% / 0.77 / 18 | 6.2% / 1.60 / 22 |
| 139 | 5.7% / 2.40 / 27 | -0.2% / -0.07 / 36 | -1.3% / -0.34 / 52 | 4.2% / 1.70 / 43 | 9.4% / 1.76 / 31 |
| 140 | 4.0% / 2.14 / 29 | 0.8% / 0.77 / 24 | 3.0% / 1.15 / 36 | 1.0% / 0.51 / 38 | 1.8% / 0.54 / 24 |
| 141 | 2.7% / 1.45 / 26 | 4.4% / 1.68 / 47 | 3.3% / 1.13 / 52 | 0.5% / 0.27 / 34 | 0.9% / 0.32 / 26 |
| 142 | 2.5% / 1.60 / 41 | 2.7% / 1.63 / 69 | 4.7% / 1.65 / 75 | 0.5% / 0.33 / 53 | -0.7% / -0.32 / 48 |
| 143 | 6.9% / 1.16 / 34 | 1.1% / 0.35 / 43 | 10.3% / 1.01 / 62 | 6.1% / 1.27 / 53 | 8.8% / 1.04 / 38 |
| 144 | 2.3% / 1.45 / 26 | 3.4% / 1.65 / 47 | 3.2% / 1.19 / 52 | 0.4% / 0.25 / 34 | 0.3% / 0.15 / 26 |
| 145 | 1.1% / 0.77 / 9 | 1.2% / 0.64 / 30 | 1.6% / 0.55 / 31 | 1.7% / 0.88 / 19 | 5.5% / 1.85 / 19 |
| 146 | 1.3% / 0.46 / 24 | 3.6% / 1.37 / 39 | -1.5% / -0.30 / 43 | 5.9% / 2.15 / 23 | 10.8% / 1.89 / 33 |
| 147 | 1.1% / 0.76 / 18 | 3.7% / 2.35 / 27 | 0.2% / 0.10 / 31 | -0.1% / -0.06 / 18 | 4.4% / 1.69 / 22 |
| 148 | 3.9% / 1.49 / 31 | 0.3% / 0.13 / 39 | 2.2% / 0.53 / 61 | 3.8% / 1.57 / 49 | 4.6% / 1.12 / 34 |
| 149 | -0.0% / 0.01 / 72 | 4.8% / 1.19 / 86 | 5.9% / 0.92 / 104 | 0.4% / 0.12 / 97 | 16.2% / 1.81 / 91 |
| 150 | 6.2% / 2.28 / 47 | 1.4% / 0.91 / 41 | 5.1% / 1.10 / 59 | 1.4% / 0.49 / 58 | 3.5% / 0.63 / 50 |
| 151 | 3.1% / 1.75 / 17 | 0.2% / 0.21 / 30 | 3.4% / 1.95 / 23 | -0.4% / -0.95 / 24 | -0.8% / -1.38 / 12 |
| 152 | -0.1% / -0.02 / 17 | 1.9% / 0.86 / 12 | 3.5% / 1.13 / 32 | -1.4% / -0.67 / 19 | 9.8% / 2.03 / 23 |
| 153 | 2.6% / 1.58 / 29 | 0.2% / 0.21 / 46 | 4.0% / 2.21 / 34 | -0.2% / -0.28 / 33 | -0.8% / -0.65 / 30 |
| 154 | 6.5% / 2.29 / 29 | 1.1% / 0.68 / 24 | 5.8% / 1.71 / 36 | -1.7% / -0.56 / 38 | 2.9% / 0.65 / 24 |
| 155 | 7.0% / 1.05 / 37 | 2.3% / 0.89 / 36 | 20.9% / 2.31 / 42 | -0.3% / -0.04 / 47 | 4.1% / 0.51 / 43 |
| 156 | 0.2% / 0.09 / 33 | 0.9% / 0.39 / 27 | 4.6% / 1.39 / 33 | -0.6% / -0.23 / 30 | 10.8% / 1.89 / 41 |
| 157 | 1.8% / 1.12 / 12 | 3.6% / 2.07 / 34 | 0.6% / 0.34 / 31 | -0.2% / -0.19 / 20 | 2.0% / 0.89 / 17 |
| 158 | 2.6% / 1.07 / 31 | 2.4% / 0.84 / 51 | 2.4% / 0.63 / 58 | 2.0% / 0.66 / 42 | 7.9% / 1.32 / 42 |
| 159 | 9.4% / 4.02 / 36 | 1.9% / 1.33 / 36 | 0.8% / 0.24 / 40 | 1.4% / 0.62 / 45 | 2.7% / 0.60 / 41 |
| 160 | 1.2% / 0.59 / 20 | 3.2% / 1.18 / 28 | 1.9% / 0.57 / 37 | 0.4% / 0.15 / 22 | 8.5% / 1.57 / 30 |
| 161 | 1.5% / 1.10 / 24 | 0.5% / 0.41 / 24 | 3.6% / 1.51 / 21 | 2.2% / 1.35 / 20 | 1.0% / 0.45 / 32 |
| 162 | 2.4% / 1.51 / 18 | 1.9% / 1.21 / 48 | 3.6% / 1.27 / 58 | 0.2% / 0.12 / 36 | 0.4% / 0.28 / 20 |
| 163 | 9.4% / 1.63 / 78 | 4.4% / 1.04 / 86 | 7.1% / 0.72 / 115 | -0.8% / -0.12 / 103 | 13.8% / 1.26 / 97 |
| 164 | 1.0% / 0.70 / 9 | 1.3% / 0.82 / 30 | 1.1% / 0.41 / 31 | 2.6% / 1.51 / 19 | 3.6% / 1.24 / 19 |
| 165 | 1.1% / 0.30 / 72 | 3.0% / 0.75 / 86 | 9.2% / 1.23 / 104 | 1.4% / 0.33 / 97 | 13.1% / 1.39 / 91 |
| 166 | 2.4% / 1.23 / 22 | 2.1% / 0.94 / 39 | 4.6% / 1.34 / 49 | 0.8% / 0.35 / 32 | 3.7% / 0.76 / 29 |
| 167 | 3.9% / 1.81 / 29 | 0.9% / 0.84 / 24 | 1.1% / 0.40 / 36 | 1.1% / 0.61 / 38 | 2.0% / 0.80 / 24 |
| 168 | 1.7% / 1.24 / 27 | 0.4% / 0.30 / 26 | 3.2% / 1.31 / 24 | 2.7% / 1.62 / 23 | 0.5% / 0.23 / 37 |
| 169 | 10.4% / 1.81 / 65 | 3.2% / 0.77 / 75 | 3.2% / 0.37 / 90 | 0.1% / 0.05 / 83 | 14.8% / 1.39 / 82 |
| 170 | 2.9% / 1.42 / 10 | 2.9% / 1.82 / 33 | 1.9% / 0.78 / 36 | -0.7% / -0.89 / 21 | 0.1% / 0.17 / 8 |
| 171 | 1.6% / 1.57 / 12 | 0.3% / 0.20 / 29 | -0.3% / -0.10 / 39 | 3.5% / 1.67 / 25 | 5.2% / 1.60 / 14 |
| 172 | 1.5% / 1.01 / 9 | 1.9% / 1.29 / 45 | 2.5% / 1.17 / 33 | 0.2% / 0.16 / 26 | 0.2% / 0.21 / 15 |
| 173 | 6.4% / 2.02 / 27 | 0.6% / 0.25 / 36 | -0.6% / -0.09 / 52 | 4.2% / 1.37 / 43 | 7.0% / 1.25 / 31 |
| 174 | 7.8% / 2.92 / 20 | 3.0% / 1.16 / 43 | 4.8% / 1.07 / 27 | 1.3% / 0.43 / 26 | -1.3% / -0.21 / 25 |
| 175 | 1.6% / 1.23 / 30 | 2.1% / 1.72 / 55 | 2.3% / 1.28 / 66 | -0.7% / -1.00 / 51 | -0.4% / -0.48 / 26 |
| 176 | 2.1% / 0.54 / 31 | 4.8% / 1.52 / 23 | 0.4% / 0.10 / 23 | 1.6% / 0.54 / 24 | 9.9% / 1.50 / 33 |
| 177 | 2.1% / 1.25 / 24 | 0.9% / 0.57 / 24 | 2.9% / 1.27 / 21 | 1.7% / 1.03 / 20 | 1.3% / 0.51 / 32 |
| 178 | 2.1% / 1.04 / 9 | 1.1% / 0.60 / 30 | 2.5% / 0.64 / 31 | 2.3% / 1.37 / 19 | 4.2% / 1.18 / 19 |
| 179 | 1.2% / 0.80 / 15 | 1.6% / 1.07 / 53 | 3.1% / 1.37 / 38 | 0.4% / 0.37 / 32 | 0.3% / 0.25 / 20 |
| 180 | 9.5% / 1.96 / 37 | 2.9% / 0.87 / 45 | 7.8% / 0.92 / 59 | 0.1% / 0.05 / 43 | 6.8% / 0.77 / 51 |
| 181 | 2.1% / 1.10 / 26 | 1.3% / 0.99 / 10 | 2.8% / 0.79 / 40 | 1.0% / 0.50 / 33 | 3.6% / 1.20 / 27 |
| 182 | 1.2% / 0.86 / 13 | 0.8% / 0.48 / 31 | 2.1% / 0.68 / 35 | 2.1% / 1.13 / 23 | 4.6% / 1.25 / 20 |
| 183 | 1.9% / 1.07 / 24 | 2.8% / 1.35 / 62 | 2.6% / 1.13 / 42 | 3.2% / 1.16 / 41 | -1.2% / -0.73 / 35 |
| 184 | 4.8% / 1.63 / 20 | 2.2% / 1.02 / 46 | 0.6% / 0.29 / 26 | 5.8% / 1.72 / 31 | -3.8% / -4.45 / 25 |
| 185 | 1.4% / 1.75 / 12 | 1.1% / 0.60 / 38 | 1.0% / 0.40 / 26 | 1.1% / 2.04 / 15 | 3.8% / 1.57 / 15 |
| 186 | 3.3% / 1.70 / 19 | 1.2% / 0.94 / 8 | 2.3% / 0.67 / 31 | 0.6% / 0.28 / 28 | 3.1% / 1.04 / 23 |
| 187 | 0.3% / 0.13 / 30 | 0.2% / 0.11 / 23 | 3.8% / 1.28 / 23 | -0.7% / -0.28 / 22 | 10.5% / 1.90 / 32 |
| 188 | 1.1% / 0.73 / 13 | 1.4% / 0.78 / 31 | 3.3% / 1.16 / 35 | 1.0% / 0.66 / 23 | 3.6% / 1.05 / 20 |
| 189 | 2.5% / 0.81 / 18 | 1.0% / 0.39 / 30 | 7.2% / 1.40 / 23 | 0.1% / 0.04 / 25 | 6.8% / 1.22 / 12 |
| 190 | -0.9% / -0.15 / 67 | 1.7% / 0.45 / 74 | 8.9% / 1.17 / 97 | -0.2% / -0.01 / 86 | 17.7% / 1.90 / 80 |
| 191 | 0.8% / 0.48 / 22 | 2.7% / 1.20 / 34 | -1.1% / -0.38 / 33 | 1.2% / 0.79 / 21 | 6.5% / 1.90 / 21 |
| 192 | 1.5% / 0.77 / 19 | 1.0% / 0.64 / 8 | 3.1% / 0.71 / 31 | 0.5% / 0.20 / 28 | 8.4% / 1.60 / 25 |
| 193 | 2.3% / 1.27 / 20 | 3.3% / 1.62 / 46 | 1.5% / 0.79 / 26 | 3.8% / 1.35 / 31 | -2.4% / -2.30 / 25 |
| 194 | 6.2% / 2.45 / 21 | 1.5% / 0.97 / 22 | -0.3% / -0.07 / 27 | 1.0% / 0.37 / 33 | 4.0% / 1.00 / 21 |
| 195 | 2.2% / 1.34 / 27 | 0.8% / 0.49 / 26 | 2.3% / 0.98 / 24 | 2.3% / 1.31 / 23 | 0.8% / 0.30 / 37 |
| 196 | 3.1% / 0.67 / 31 | 2.9% / 0.89 / 43 | -0.0% / 0.03 / 52 | 3.3% / 0.90 / 36 | 19.1% / 1.99 / 39 |
| 197 | 1.2% / 0.32 / 36 | 6.8% / 1.85 / 35 | -1.5% / -0.25 / 37 | 3.2% / 0.94 / 37 | 10.5% / 1.49 / 44 |
| 198 | -0.4% / -0.33 / 12 | 1.5% / 0.83 / 38 | 0.8% / 0.36 / 26 | 2.2% / 2.27 / 15 | 3.4% / 1.58 / 15 |
| 199 | 2.9% / 1.42 / 10 | 2.8% / 1.75 / 33 | 1.7% / 0.70 / 36 | -0.7% / -0.88 / 21 | 0.1% / 0.17 / 8 |
| 200 | 1.4% / 2.15 / 14 | 2.4% / 2.28 / 36 | -0.8% / -0.42 / 19 | 1.9% / 1.69 / 19 | 0.7% / 0.54 / 12 |
| 201 | -0.1% / -0.06 / 12 | 1.1% / 0.58 / 38 | 0.9% / 0.39 / 26 | 2.2% / 2.27 / 15 | 3.4% / 1.58 / 15 |
| 202 | 3.9% / 1.39 / 31 | 1.1% / 0.71 / 28 | 2.1% / 0.40 / 38 | 1.8% / 0.55 / 41 | 6.5% / 1.40 / 28 |
| 203 | 7.6% / 3.47 / 26 | -0.2% / -0.12 / 24 | 2.7% / 0.82 / 23 | 2.2% / 1.02 / 29 | 1.3% / 0.28 / 29 |
| 204 | 0.9% / 0.62 / 11 | 1.9% / 0.94 / 36 | -0.2% / -0.05 / 38 | 1.3% / 0.68 / 26 | 6.1% / 2.02 / 20 |
| 205 | 0.5% / 0.36 / 12 | 0.8% / 0.45 / 38 | 1.5% / 0.69 / 26 | 1.1% / 2.04 / 15 | 3.9% / 1.57 / 15 |
| 206 | 4.3% / 1.59 / 17 | 0.2% / 0.26 / 30 | 5.5% / 1.56 / 23 | -0.7% / -0.55 / 25 | -1.1% / -2.57 / 12 |
| 207 | 6.0% / 2.11 / 27 | 3.9% / 1.40 / 57 | 3.8% / 0.76 / 42 | 1.9% / 0.56 / 41 | 0.5% / 0.11 / 37 |
| 208 | 5.6% / 1.71 / 34 | 0.3% / 0.11 / 43 | -0.0% / 0.03 / 62 | 6.2% / 1.77 / 53 | 6.8% / 1.19 / 38 |
| 209 | 5.2% / 1.53 / 34 | 0.1% / 0.04 / 47 | 6.8% / 1.05 / 64 | 1.8% / 0.49 / 56 | 4.9% / 0.83 / 39 |
| 210 | 3.5% / 1.62 / 29 | 0.8% / 0.66 / 24 | 2.9% / 1.02 / 36 | 0.8% / 0.35 / 38 | 2.4% / 0.63 / 24 |
| 211 | 3.0% / 1.35 / 14 | 4.4% / 1.78 / 24 | 0.6% / 0.17 / 34 | 1.5% / 0.80 / 15 | 6.8% / 1.36 / 14 |
| 212 | 2.6% / 1.17 / 9 | 1.6% / 0.73 / 30 | 1.0% / 0.23 / 31 | 1.4% / 0.69 / 19 | 7.0% / 1.47 / 19 |
| 213 | -0.2% / -0.04 / 38 | 1.1% / 0.38 / 18 | 7.5% / 1.37 / 50 | -4.5% / -1.29 / 43 | 16.7% / 2.18 / 48 |
| 214 | 6.1% / 1.38 / 47 | 2.2% / 1.07 / 41 | 10.0% / 1.94 / 59 | -3.1% / -0.79 / 58 | 6.1% / 0.99 / 50 |
| 215 | 1.2% / 0.80 / 13 | 1.2% / 0.61 / 31 | 3.7% / 1.21 / 35 | -0.2% / -0.13 / 23 | 4.5% / 1.24 / 20 |
| 216 | 0.7% / 0.50 / 11 | 1.5% / 0.93 / 36 | 0.3% / 0.11 / 38 | 1.3% / 0.72 / 26 | 5.2% / 1.76 / 20 |
| 217 | 6.7% / 2.45 / 21 | 1.1% / 0.70 / 22 | 2.6% / 0.83 / 27 | -1.0% / -0.35 / 33 | 2.1% / 0.54 / 20 |
| 218 | 2.1% / 1.03 / 19 | 1.2% / 0.80 / 8 | 0.8% / 0.22 / 31 | 1.1% / 0.45 / 28 | 7.9% / 1.61 / 25 |
| 219 | -0.2% / -0.18 / 20 | 2.7% / 1.72 / 45 | -0.4% / -0.20 / 50 | 0.8% / 0.63 / 35 | 3.7% / 1.48 / 24 |
| 220 | 3.2% / 1.78 / 9 | 1.9% / 1.02 / 30 | -0.8% / -0.19 / 31 | 1.9% / 0.95 / 19 | 5.5% / 1.29 / 19 |
| 221 | 3.0% / 1.20 / 27 | 1.2% / 0.53 / 41 | 5.9% / 1.39 / 53 | -0.9% / -0.27 / 47 | 9.1% / 1.53 / 39 |
| 222 | 1.6% / 1.30 / 22 | 1.5% / 1.21 / 22 | 0.6% / 0.33 / 35 | -0.2% / -0.30 / 27 | 2.6% / 1.15 / 16 |
| 223 | 12.7% / 2.40 / 48 | 2.5% / 0.68 / 53 | 2.3% / 0.28 / 65 | 0.8% / 0.20 / 54 | 8.7% / 0.89 / 61 |
| 224 | 1.6% / 1.21 / 22 | 1.4% / 1.13 / 22 | 0.4% / 0.21 / 35 | 0.0% / 0.04 / 27 | 2.6% / 1.15 / 16 |
| 225 | 4.1% / 0.61 / 52 | 1.9% / 0.56 / 52 | 22.3% / 2.04 / 68 | 1.1% / 0.23 / 68 | 7.6% / 0.79 / 56 |
| 226 | 7.0% / 1.24 / 31 | 3.0% / 0.85 / 23 | -2.3% / -0.39 / 23 | 0.9% / 0.27 / 24 | 16.1% / 1.65 / 33 |
| 227 | 6.9% / 2.59 / 20 | 0.9% / 0.33 / 43 | 6.4% / 1.53 / 27 | 1.9% / 0.70 / 26 | -2.0% / -0.41 / 25 |
| 228 | 2.1% / 1.33 / 30 | 2.1% / 1.71 / 55 | 1.9% / 1.05 / 66 | -0.7% / -1.00 / 51 | -0.4% / -0.48 / 26 |
| 229 | 6.2% / 2.05 / 27 | 1.6% / 0.59 / 41 | 3.3% / 0.65 / 53 | 1.0% / 0.31 / 47 | 5.1% / 0.76 / 39 |
| 230 | -0.2% / -0.11 / 13 | 1.0% / 0.55 / 29 | 2.2% / 1.25 / 25 | 0.9% / 0.81 / 18 | 3.2% / 1.09 / 17 |
| 231 | -0.7% / -0.47 / 13 | 1.4% / 0.80 / 29 | 2.2% / 1.23 / 25 | 0.9% / 0.73 / 18 | 3.4% / 1.18 / 17 |
| 232 | 2.0% / 0.74 / 34 | -0.1% / -0.02 / 47 | 6.2% / 1.56 / 64 | -0.3% / -0.10 / 56 | 5.4% / 1.16 / 39 |
| 233 | 4.2% / 0.95 / 25 | 2.6% / 0.84 / 39 | -1.7% / -0.26 / 46 | 3.4% / 1.27 / 23 | 20.1% / 2.08 / 35 |
| 234 | 0.5% / 0.17 / 24 | 1.9% / 0.67 / 37 | -3.3% / -0.62 / 30 | 7.6% / 3.81 / 25 | 7.6% / 1.61 / 28 |
| 235 | 5.7% / 1.14 / 66 | 7.8% / 1.93 / 69 | 2.3% / 0.29 / 100 | 4.7% / 0.99 / 86 | 5.3% / 0.58 / 81 |
| 236 | 1.3% / 1.84 / 14 | 2.1% / 2.05 / 36 | -1.3% / -0.75 / 19 | 2.2% / 1.65 / 19 | 0.6% / 0.46 / 12 |
| 237 | 1.9% / 0.80 / 27 | -0.1% / -0.02 / 41 | 8.1% / 1.57 / 53 | -1.2% / -0.33 / 47 | 8.9% / 1.37 / 39 |
| 238 | -0.0% / -0.01 / 17 | 2.7% / 1.70 / 41 | -0.2% / -0.08 / 48 | 0.5% / 0.44 / 28 | 3.4% / 1.39 / 22 |
| 239 | 6.9% / 2.69 / 26 | -0.4% / -0.27 / 24 | 3.1% / 0.80 / 23 | 2.4% / 0.99 / 29 | 1.4% / 0.29 / 29 |
| 240 | 3.8% / 0.69 / 36 | 0.6% / 0.19 / 51 | 7.2% / 0.69 / 67 | 3.7% / 0.76 / 60 | 14.9% / 1.43 / 47 |
| 241 | 3.2% / 1.50 / 27 | 0.5% / 0.24 / 41 | 7.4% / 1.99 / 52 | -0.6% / -0.21 / 46 | 1.3% / 0.35 / 37 |
| 242 | 2.1% / 0.97 / 34 | 0.5% / 0.24 / 47 | 8.6% / 2.26 / 64 | -0.4% / -0.14 / 56 | 1.0% / 0.27 / 39 |
| 243 | 2.6% / 0.42 / 37 | 0.4% / 0.15 / 36 | 16.5% / 1.91 / 42 | 1.4% / 0.30 / 47 | 5.1% / 0.63 / 43 |
| 244 | 0.8% / 0.50 / 19 | 2.3% / 1.02 / 30 | -1.4% / -0.51 / 29 | 1.0% / 0.68 / 19 | 6.5% / 1.90 / 21 |
| 245 | 5.5% / 1.03 / 27 | 0.8% / 0.24 / 41 | 8.3% / 0.85 / 53 | 1.5% / 0.34 / 47 | 11.2% / 1.19 / 39 |
| 246 | 3.5% / 1.44 / 27 | 0.9% / 0.40 / 41 | 3.1% / 0.74 / 53 | -0.2% / -0.06 / 47 | 8.8% / 1.47 / 39 |
| 247 | 1.0% / 0.35 / 25 | 3.8% / 1.40 / 39 | -3.3% / -0.84 / 46 | 3.4% / 1.70 / 23 | 8.5% / 1.73 / 35 |
| 248 | 2.6% / 1.03 / 22 | 3.4% / 1.29 / 39 | -1.0% / -0.20 / 49 | 2.9% / 1.33 / 32 | 8.8% / 1.61 / 29 |
| 249 | 6.3% / 1.47 / 18 | 3.2% / 1.13 / 27 | -1.4% / -0.25 / 32 | 2.5% / 1.10 / 15 | 13.7% / 1.55 / 21 |
| 250 | 0.7% / 0.24 / 31 | 3.9% / 1.37 / 43 | -1.7% / -0.39 / 52 | 2.9% / 1.36 / 36 | 7.5% / 1.51 / 39 |
| 251 | 1.7% / 0.39 / 24 | 0.1% / 0.04 / 35 | -2.2% / -0.31 / 30 | 2.7% / 1.04 / 23 | 19.9% / 2.18 / 30 |
| 252 | 0.9% / 0.49 / 26 | 2.0% / 0.81 / 40 | 1.4% / 0.40 / 56 | 2.1% / 0.81 / 38 | 7.0% / 1.20 / 35 |
| 253 | 4.9% / 1.68 / 14 | 3.6% / 1.27 / 24 | -2.0% / -0.39 / 35 | 2.1% / 0.81 / 15 | 11.2% / 1.37 / 14 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_00ab` | 3 | 0.94 | 0.94/0.97 | 0.88/0.93 |
| 1 | `cfg_146a` | 18 | 0.86 | 0.78/0.94 | 0.39/0.78 |
| 2 | `cfg_6000` | 5 | 0.87 | 0.89/0.95 | 0.74/0.82 |
| 3 | `cfg_0131` | 5 | 0.94 | 0.91/0.93 | 0.80/0.82 |
| 4 | `cfg_5eb6` | 10 | 0.84 | 0.88/0.91 | 0.70/0.73 |
| 5 | `cfg_9b02` | 10 | 0.92 | 0.93/0.97 | 0.62/0.71 |
| 6 | `cfg_b15a` | 4 | 0.89 | 0.90/0.94 | 0.73/0.80 |
| 7 | `cfg_2c15` | 9 | 0.88 | 0.90/0.96 | 0.79/0.92 |
| 8 | `cfg_da3a` | 9 | 0.87 | 0.84/0.91 | 0.65/0.71 |
| 9 | `cfg_7440` | 9 | 0.90 | 0.88/0.93 | 0.70/0.81 |
| 10 | `cfg_d9c2` | 8 | 0.94 | 0.91/0.94 | 0.58/0.77 |
| 11 | `cfg_bc69` | 7 | 0.90 | 0.86/0.94 | 0.72/0.90 |
| 12 | `cfg_14ad` | 8 | 0.91 | 0.89/0.91 | 0.69/0.70 |
| 13 | `cfg_44c5` | 8 | 0.82 | 0.90/0.97 | 0.70/0.93 |
| 14 | `cfg_0934` | 16 | 0.81 | 0.70/0.83 | 0.22/0.31 |
| 15 | `cfg_091c` | 8 | 0.95 | 0.96/0.97 | 0.79/0.80 |
| 16 | `cfg_45d1` | 4 | 0.81 | 0.80/0.89 | 0.73/0.86 |
| 17 | `cfg_44bd` | 5 | 0.89 | 0.89/0.94 | 0.79/0.87 |
| 18 | `cfg_e86d` | 20 | 0.80 | 0.83/0.91 | 0.42/0.64 |
| 19 | `cfg_0b44` | 6 | 0.86 | 0.81/0.83 | 0.62/0.68 |
| 20 | `cfg_fed2` | 3 | 0.87 | 0.93/0.95 | 0.82/0.89 |
| 21 | `cfg_cf3a` | 19 | 0.83 | 0.86/0.94 | 0.59/0.74 |
| 22 | `cfg_ae33` | 3 | 0.93 | 0.96/0.98 | 0.85/0.92 |
| 23 | `cfg_70f9` | 6 | 0.88 | 0.91/0.96 | 0.88/0.98 |
| 24 | `cfg_7e90` | 3 | 0.93 | 0.95/0.97 | 0.81/0.89 |
| 25 | `cfg_0f2d` | 1 | n/a | n/a/n/a | n/a/n/a |
| 26 | `cfg_55e8` | 4 | 0.81 | 0.78/0.87 | 0.68/0.84 |
| 27 | `cfg_3da3` | 7 | 0.84 | 0.90/0.92 | 0.82/0.85 |
| 28 | `cfg_50b1` | 18 | 0.82 | 0.84/0.91 | 0.44/0.71 |
| 29 | `cfg_e4ff` | 3 | 0.88 | 0.93/0.96 | 0.81/0.88 |
| 30 | `cfg_7eda` | 3 | 0.84 | 0.91/0.91 | 0.82/0.83 |
| 31 | `cfg_5ec4` | 2 | 0.93 | 0.89/0.89 | 0.75/0.75 |
| 32 | `cfg_9b4c` | 3 | 0.90 | 0.95/0.96 | 0.87/0.94 |
| 33 | `cfg_f2d9` | 4 | 0.82 | 0.83/0.85 | 0.64/0.71 |
| 34 | `cfg_c3ba` | 13 | 0.81 | 0.76/0.87 | 0.44/0.65 |
| 35 | `cfg_cfbd` | 6 | 0.86 | 0.86/0.93 | 0.28/0.53 |
| 36 | `cfg_1400` | 3 | 0.82 | 0.77/0.85 | 0.57/0.67 |
| 37 | `cfg_5aa2` | 4 | 0.93 | 0.93/0.98 | 0.62/0.99 |
| 38 | `cfg_1b5f` | 7 | 0.82 | 0.85/0.97 | 0.64/0.93 |
| 39 | `cfg_ce01` | 5 | 0.82 | 0.75/0.86 | 0.39/0.45 |
| 40 | `cfg_345b` | 5 | 0.80 | 0.91/0.94 | 0.81/0.89 |
| 41 | `cfg_17d3` | 2 | 0.89 | 0.90/0.90 | 0.86/0.86 |
| 42 | `cfg_48b1` | 2 | 0.93 | 0.92/0.92 | 0.84/0.84 |
| 43 | `cfg_61f5` | 4 | 0.94 | 0.96/0.97 | 0.98/0.98 |
| 44 | `cfg_9939` | 5 | 0.83 | 0.85/0.91 | 0.63/0.76 |
| 45 | `cfg_1a86` | 2 | 0.92 | 0.93/0.93 | 0.85/0.85 |
| 46 | `cfg_c295` | 6 | 0.90 | 0.91/0.93 | 0.72/0.86 |
| 47 | `cfg_fb44` | 2 | 0.91 | 0.94/0.94 | 0.85/0.85 |
| 48 | `cfg_f031` | 2 | 0.98 | 0.98/0.98 | 0.84/0.84 |
| 49 | `cfg_e853` | 20 | 0.84 | 0.80/0.95 | 0.42/0.72 |
| 50 | `cfg_926f` | 9 | 0.83 | 0.83/0.90 | 0.77/0.88 |
| 51 | `cfg_5d0f` | 6 | 0.81 | 0.78/0.90 | 0.58/0.63 |
| 52 | `cfg_e0df` | 11 | 0.83 | 0.83/0.93 | 0.29/0.80 |
| 53 | `cfg_22a4` | 3 | 0.84 | 0.84/0.91 | 0.66/0.81 |
| 54 | `cfg_c2e6` | 8 | 0.81 | 0.78/0.91 | 0.32/0.70 |
| 55 | `cfg_ce52` | 2 | 0.99 | 0.99/0.99 | 0.97/0.97 |
| 56 | `cfg_25b3` | 13 | 0.84 | 0.86/0.91 | 0.28/0.68 |
| 57 | `cfg_262b` | 4 | 0.91 | 0.92/0.94 | 0.81/0.83 |
| 58 | `cfg_b705` | 14 | 0.83 | 0.85/0.95 | 0.60/0.86 |
| 59 | `cfg_3798` | 4 | 0.93 | 0.92/0.95 | 0.75/0.86 |
| 60 | `cfg_5bf1` | 4 | 0.95 | 0.95/0.97 | 0.98/0.98 |
| 61 | `cfg_294b` | 2 | 0.87 | 0.81/0.81 | 0.67/0.67 |
| 62 | `cfg_cedd` | 12 | 0.85 | 0.88/0.93 | 0.61/0.65 |
| 63 | `cfg_a5a8` | 5 | 0.84 | 0.82/0.86 | 0.42/0.50 |
| 64 | `cfg_2b6c` | 1 | n/a | n/a/n/a | n/a/n/a |
| 65 | `cfg_d824` | 4 | 0.89 | 0.86/0.90 | 0.65/0.75 |
| 66 | `cfg_47db` | 13 | 0.82 | 0.82/0.91 | 0.60/0.76 |
| 67 | `cfg_3271` | 2 | 0.96 | 0.97/0.97 | 0.84/0.84 |
| 68 | `cfg_6208` | 4 | 0.83 | 0.87/0.93 | 0.85/0.87 |
| 69 | `cfg_4722` | 10 | 0.84 | 0.83/0.92 | 0.62/0.85 |
| 70 | `cfg_5143` | 2 | 0.92 | 0.89/0.89 | 0.80/0.80 |
| 71 | `cfg_829b` | 2 | 0.86 | 0.74/0.74 | 0.71/0.71 |
| 72 | `cfg_37e5` | 2 | 0.91 | 0.93/0.93 | 0.86/0.86 |
| 73 | `cfg_e777` | 7 | 0.83 | 0.82/0.90 | 0.59/0.73 |
| 74 | `cfg_9610` | 7 | 0.90 | 0.87/0.91 | 0.62/0.68 |
| 75 | `cfg_df8d` | 3 | 0.83 | 0.79/0.85 | 0.67/0.75 |
| 76 | `cfg_cfec` | 8 | 0.87 | 0.86/0.95 | 0.57/0.70 |
| 77 | `cfg_3b9d` | 8 | 0.85 | 0.85/0.95 | 0.65/0.93 |
| 78 | `cfg_5630` | 12 | 0.85 | 0.76/0.88 | 0.56/0.83 |
| 79 | `cfg_9ace` | 6 | 0.81 | 0.79/0.95 | 0.50/0.99 |
| 80 | `cfg_4106` | 1 | n/a | n/a/n/a | n/a/n/a |
| 81 | `cfg_c038` | 2 | 0.90 | 0.92/0.92 | 0.89/0.89 |
| 82 | `cfg_8c27` | 7 | 0.90 | 0.87/0.96 | 0.72/0.92 |
| 83 | `cfg_a8e4` | 7 | 0.88 | 0.86/0.91 | 0.62/0.76 |
| 84 | `cfg_73f3` | 2 | 0.92 | 0.97/0.97 | 0.93/0.93 |
| 85 | `cfg_d160` | 7 | 0.87 | 0.84/0.86 | 0.56/0.65 |
| 86 | `cfg_5a09` | 2 | 1.00 | 1.00/1.00 | 0.99/0.99 |
| 87 | `cfg_5246` | 2 | 0.98 | 0.99/0.99 | 0.96/0.96 |
| 88 | `cfg_4f69` | 3 | 0.92 | 0.90/0.94 | 0.83/0.89 |
| 89 | `cfg_4fef` | 4 | 0.93 | 0.94/0.98 | 0.78/0.97 |
| 90 | `cfg_507f` | 2 | 0.89 | 0.86/0.86 | 0.67/0.67 |
| 91 | `cfg_5208` | 3 | 0.92 | 0.95/0.97 | 0.87/0.91 |
| 92 | `cfg_5452` | 2 | 0.89 | 0.92/0.92 | 0.88/0.88 |
| 93 | `cfg_55aa` | 2 | 0.99 | 0.98/0.98 | 0.99/0.99 |
| 94 | `cfg_9170` | 3 | 0.88 | 0.83/0.90 | 0.78/0.89 |
| 95 | `cfg_5f1e` | 3 | 0.92 | 0.95/0.95 | 0.84/0.84 |
| 96 | `cfg_5d7d` | 1 | n/a | n/a/n/a | n/a/n/a |
| 97 | `cfg_5fd2` | 1 | n/a | n/a/n/a | n/a/n/a |
| 98 | `cfg_c8e1` | 2 | 0.99 | 0.99/0.99 | 0.95/0.95 |
| 99 | `cfg_83b7` | 2 | 0.99 | 0.98/0.98 | 0.98/0.98 |
| 100 | `cfg_660a` | 4 | 0.82 | 0.82/0.85 | 0.40/0.43 |
| 101 | `cfg_67c1` | 5 | 0.88 | 0.86/0.91 | 0.80/0.83 |
| 102 | `cfg_6f75` | 3 | 0.89 | 0.84/0.88 | 0.57/0.68 |
| 103 | `cfg_68dc` | 3 | 0.82 | 0.89/0.92 | 0.82/0.86 |
| 104 | `cfg_6e85` | 3 | 0.94 | 0.93/0.96 | 0.57/0.74 |
| 105 | `cfg_7813` | 1 | n/a | n/a/n/a | n/a/n/a |
| 106 | `cfg_7e12` | 2 | 0.93 | 0.92/0.92 | 0.81/0.81 |
| 107 | `cfg_a9b9` | 2 | 0.96 | 0.97/0.97 | 0.90/0.90 |
| 108 | `cfg_821c` | 3 | 0.82 | 0.81/0.89 | 0.63/0.76 |
| 109 | `cfg_8a86` | 1 | n/a | n/a/n/a | n/a/n/a |
| 110 | `cfg_8d5d` | 3 | 0.95 | 0.93/0.96 | 0.93/0.95 |
| 111 | `cfg_affa` | 3 | 0.86 | 0.83/0.87 | 0.74/0.79 |
| 112 | `cfg_c3fd` | 2 | 0.94 | 0.95/0.95 | 0.93/0.93 |
| 113 | `cfg_f6d8` | 3 | 0.92 | 0.92/0.92 | 0.74/0.76 |
| 114 | `cfg_9b48` | 1 | n/a | n/a/n/a | n/a/n/a |
| 115 | `cfg_9b4b` | 1 | n/a | n/a/n/a | n/a/n/a |
| 116 | `cfg_beae` | 3 | 0.92 | 0.97/0.97 | 0.95/0.98 |
| 117 | `cfg_9edf` | 3 | 0.97 | 0.97/0.98 | 0.91/0.94 |
| 118 | `cfg_a07e` | 1 | n/a | n/a/n/a | n/a/n/a |
| 119 | `cfg_b086` | 3 | 0.90 | 0.93/0.96 | 0.80/0.89 |
| 120 | `cfg_aad3` | 2 | 0.96 | 0.95/0.95 | 0.84/0.84 |
| 121 | `cfg_b0b0` | 1 | n/a | n/a/n/a | n/a/n/a |
| 122 | `cfg_b6c0` | 2 | 0.97 | 0.98/0.98 | 0.96/0.96 |
| 123 | `cfg_b868` | 3 | 0.90 | 0.97/0.97 | 0.95/0.97 |
| 124 | `cfg_b9fc` | 1 | n/a | n/a/n/a | n/a/n/a |
| 125 | `cfg_ba2f` | 2 | 0.98 | 0.99/0.99 | 0.95/0.95 |
| 126 | `cfg_c13a` | 1 | n/a | n/a/n/a | n/a/n/a |
| 127 | `cfg_c341` | 2 | 0.89 | 0.89/0.89 | 0.84/0.84 |
| 128 | `cfg_c4e1` | 1 | n/a | n/a/n/a | n/a/n/a |
| 129 | `cfg_c729` | 1 | n/a | n/a/n/a | n/a/n/a |
| 130 | `cfg_cfe3` | 1 | n/a | n/a/n/a | n/a/n/a |
| 131 | `cfg_d0fa` | 2 | 0.98 | 0.98/0.98 | 0.97/0.97 |
| 132 | `cfg_d306` | 1 | n/a | n/a/n/a | n/a/n/a |
| 133 | `cfg_dca3` | 1 | n/a | n/a/n/a | n/a/n/a |
| 134 | `cfg_e681` | 1 | n/a | n/a/n/a | n/a/n/a |
| 135 | `cfg_f870` | 1 | n/a | n/a/n/a | n/a/n/a |
| 136 | `cfg_fb4f` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 5.979e-04 over 6912 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 393.0, participation ratio 16.2, 95%-variance components 106 (rank bound T = 1259); raw grid 6912; raw + known prior 200196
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

- Entry bars are 1-minute ALL-HOURS bars anchored at 18:00 NY (a bar is a day-session bar only if its minute is); the gap, prior-session levels, ATR, entries, stops, targets and the time exit use the day-session bars only, and trading happens in the day session only.
- Gap: O = the session's first day-session open; anchor = the previous session's last day-session close (pc) or the midpoint of its day-session range (mid, the control); G = O - anchor; size = |G| / ATR, ATR = the mean true range of the 14 previous day sessions. Fade side = -sign(G).
- No session trades until 15 day sessions exist (the ATR); the first session after a contract roll (price_adjustment changed) is skipped.
- Setup filters: gap_min <= size <= gap_max, gap location (open inside / outside the previous day-session range), side. Entry: decision at the first 1-minute bar (open), at the close of the first 5 / 15-minute bracket only if it is back toward the anchor (conf), or at the first 1-minute close beyond the 15-minute opening range in the fade direction by 45 minutes after the open (brk); fill at the next bar's open. At most one trade per session.
- Exits: stop (one tick beyond the session extreme up to the decision, or the fill -/+ 0.25 / 0.5 ATR) live inside every bar, fills at the worse of open and stop with stop slippage; target (half the gap or the anchor) as a resting limit needing a 1-tick trade-through, fills at the better of open and target, a bar touching both is a stop; time exit at the open of the first bar at / after 60 or 120 minutes after the open; otherwise the session's last day-session bar close.
- Long and short: P&L = side x (exit fill - entry fill) x quantity - commissions; 1 tick of slippage on every fill; sizing is the mean-reversion funnel's (as many whole contracts as equity covers at full contract value, unlevered, compounding).
- Every config's trades are re-derived by an independent bar-by-bar reference loop (src/experiments/gf_integrity.py, with its own ATR and prior-session levels from raw bars) and must match exactly; the look-ahead truncation test covers the ATR and the levels.
- Sharpe: daily session-close mark-to-market returns over every trading day (flat days = 0), sqrt(252) annualization, rf = 0, idle cash earns 0.
- Look-ahead truncation test: 40 sampled configs x 3 cut points, failures: 0

## Futures data and execution

- Data: Databento GLBX.MDP3 ohlcv-1m continuous front month by volume (<ROOT>.v.0), built by scripts/build_futures_data.py.
- Rolls: difference back-adjusted at each instrument change (Databento rolls at 00:00 UTC; the 1-minute step there is taken as the roll spread). Point moves are preserved; pre-roll price levels are not real traded prices.
- Session: trades only in each root's day session (src/data/futures.py SESSIONS: NYSE 09:30-16:00 NY for equity indexes, 09:00-14:30 NY for crude, 08:20-13:30 NY for gold, 08:20-15:00 NY for FX and Treasuries; sessions under 5% of normal volume are skipped), on NYSE trading days. The gap, the prior-session levels and the ATR use the day-session bars only.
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
- Gaps are measured on back-adjusted prices; the roll session itself is skipped, so no gap spans a contract change. The day-session close (16:00 NY for the indexes) is not the exchange settlement price.
- Sizing ignores the stop distance (full equity per trade, as in the other families), so the stops change the exit, not the position size.
