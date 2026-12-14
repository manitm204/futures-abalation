# Screening funnel -- gf_nq_v1 (development stages only)

- Code: `a8678d3211a9` (dirty working tree: True, diff sha256 `2ea3898df538`)
- Config: `configs/funnel/gf_funnel_nq_v1.yaml` sha256 `ff68e221a55397d7`; seed 2026121302
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'NQ': '2026-10-16', 'ES': '2026-10-16'}
- Frozen manifest sha256: `2a295db5916e5894` (160 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No config of this gap-fade engine has been scored on NQ futures. NQ 2023-2024 gated many other families (mean reversion, Bollinger fades and breakouts, the BB-inside-KC squeeze, noise band, Donchian, MA crossover, Fibonacci, value area and more) and the researcher has read those results. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No metrics of this gap-fade engine have been computed on NQ 2025+. Other families were scored there, so the researcher has seen how that period treated intraday trading.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 11664 | 11664 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 11664 | 11664 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 11664 | 7893 | 3771 | 0 |  | 0 | 67.67 | 67.67 |  |
| 3 performance & risk | hard_gate | 7893 | 372 | 7521 | 0 |  | 0 | 3.19 | 4.71 |  |
| 4 parameter stability | hard_gate | 372 | 369 | 3 | 0 |  | 0 | 3.16 | 99.19 |  |
| 5 time stability | hard_gate | 369 | 369 | 0 | 0 |  | 288 | 3.16 | 100.00 |  |
| 6 deduplication | dedup | 369 | 160 |  |  | 209 |  | 1.37 | 43.36 | best 2 per cluster |
| 7 execution stress | hard_gate | 160 | 160 | 0 | 0 |  | 7 | 1.37 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 160 |  |  |  |  |  |  |  | diagnostic only: unverified: 160 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 3771 |
| s2:hard_reject:years_with_>=10_trades | 1845 |
| s3:hard_reject:max_drawdown | 15 |
| s3:hard_reject:net_return | 3653 |
| s3:hard_reject:sharpe | 7521 |
| s4:hard_reject:local_median_sharpe | 3 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | target/time/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_e52b` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=open, target=full, stop=ext, exit=60m, side=both | 62/48/0/330 | 440 | 21.4% | 4.0% | 1.40 | -2.8% | 170 | 1.62 | 1.1% | 223.0 | 3/3 | 1.00 | 1.29 | 0.11 | 5 | 11.9% | 0.39 | 0.36 | 19.5% | 17.0% | 7.3% | 18.8%/15.6% | 7.1 (interpolated) | pass | 0.427 (unverified) | -0.63 |
| 2 | `cfg_9261` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=open, target=full, stop=ext, exit=120m, side=both | 78/31/0/366 | 475 | 26.2% | 4.8% | 1.35 | -5.0% | 209 | 1.60 | 1.8% | 242.1 | 4/4 | 1.00 | 1.31 | 0.04 | 5 | 15.2% | 0.36 | 0.41 | 24.7% | 23.0% | 9.3% | 24.8%/21.2% | 7.7 (interpolated) | pass | 0.378 (unverified) | -0.12 |
| 3 | `cfg_0e7b` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=open, target=full, stop=ext, exit=60m, side=both | 64/56/0/355 | 475 | 23.2% | 4.3% | 1.37 | -3.4% | 170 | 1.58 | 1.3% | 241.8 | 3/3 | 1.00 | 1.34 | 0.03 | 5 | 14.4% | 0.33 | 0.38 | 20.9% | 19.1% | 4.5% | 21.2%/17.5% | 6.9 (interpolated) | pass | 0.399 (unverified) | -0.50 |
| 4 | `cfg_356c` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=open, target=half, stop=ext, exit=120m, side=both | 134/3/0/294 | 431 | 15.7% | 3.0% | 1.35 | -3.3% | 192 | 1.57 | 0.6% | 216.7 | 4/4 | 1.00 | 1.21 | 0.14 | 4 | 8.5% | 0.46 | 0.38 | 13.8% | 11.6% | 2.3% | 13.9%/11.7% | 5.6 (interpolated) | pass | 0.387 (unverified) | -0.54 |
| 5 | `cfg_370f` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=none, gap_loc=outside, entry=open, target=full, stop=ext, exit=120m, side=both | 53/31/0/314 | 398 | 25.5% | 4.7% | 1.35 | -4.2% | 180 | 1.69 | 1.8% | 202.8 | 5/5 | 1.00 | 1.25 | 0.10 | 5 | 15.8% | 0.33 | 0.42 | 24.0% | 22.6% | 9.2% | 23.4%/19.8% | 8.6 (interpolated) | pass | 0.375 (unverified) | 0.12 |
| 6 | `cfg_21e3` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=open, target=full, stop=ext, exit=120m, side=both | 75/25/0/340 | 440 | 21.8% | 4.0% | 1.29 | -4.7% | 319 | 1.58 | 1.5% | 225.1 | 4/4 | 1.00 | 1.22 | 0.07 | 5 | 10.3% | 0.48 | 0.42 | 20.0% | 17.7% | 8.1% | 19.4%/16.0% | 7.0 (interpolated) | pass | 0.319 (unverified) | -0.29 |
| 7 | `cfg_5af9` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=open, target=half, stop=ext, exit=120m, side=both | 141/5/0/320 | 466 | 17.0% | 3.2% | 1.29 | -4.1% | 192 | 1.51 | 0.8% | 235.5 | 4/4 | 1.00 | 1.23 | 0.06 | 4 | 8.5% | 0.50 | 0.37 | 14.9% | 12.7% | -0.6% | 14.8%/12.3% | 5.6 (interpolated) | pass | 0.331 (unverified) | -0.12 |
| 8 | `cfg_89bf` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=open, target=half, stop=ext, exit=60m, side=both | 133/14/0/319 | 466 | 15.6% | 2.9% | 1.25 | -3.4% | 192 | 1.49 | 0.7% | 234.3 | 3/3 | 1.00 | 1.14 | 0.11 | 5 | 8.3% | 0.46 | 0.38 | 13.1% | 11.3% | -1.8% | 14.0%/11.6% | 5.2 (interpolated) | pass | 0.298 (unverified) | -0.48 |
| 9 | `cfg_6bbb` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=open, target=full, stop=ext, exit=120m, side=both | 50/25/0/288 | 363 | 20.6% | 3.8% | 1.27 | -4.2% | 319 | 1.66 | 1.5% | 185.9 | 5/5 | 1.00 | 1.20 | 0.07 | 5 | 10.4% | 0.45 | 0.43 | 18.2% | 16.8% | 8.5% | 18.3%/14.8% | 7.8 (interpolated) | pass | 0.303 (unverified) | -0.02 |
| 10 | `cfg_ba3a` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=open, target=half, stop=ext, exit=eod, side=both | 135/0/0/296 | 431 | 15.8% | 3.0% | 1.34 | -3.3% | 192 | 1.57 | 0.7% | 216.9 | 3/3 | 1.00 | 1.22 | 0.13 | 4 | 8.6% | 0.45 | 0.38 | 13.8% | 11.8% | 2.4% | 14.1%/11.8% | 5.6 (interpolated) | pass | 0.376 (unverified) | -0.66 |
| 11 | `cfg_db8f` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=none, gap_loc=outside, entry=open, target=half, stop=ext, exit=120m, side=both | 110/12/0/373 | 495 | 22.1% | 4.1% | 1.29 | -6.4% | 209 | 1.50 | 1.3% | 251.1 | 5/5 | 1.00 | 1.14 | 0.16 | 4 | 12.5% | 0.42 | 0.40 | 20.2% | 18.3% | 4.6% | 20.2%/16.9% | 6.7 (interpolated) | pass | 0.328 (unverified) | -0.47 |
| 12 | `cfg_0b38` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=outside, entry=open, target=half, stop=ext, exit=120m, side=both | 115/12/0/381 | 508 | 21.6% | 4.0% | 1.26 | -6.4% | 209 | 1.47 | 1.3% | 257.9 | 4/4 | 1.00 | 1.10 | 0.16 | 4 | 12.5% | 0.41 | 0.41 | 19.9% | 17.9% | 4.6% | 19.9%/15.6% | 6.5 (interpolated) | pass | 0.297 (unverified) | -0.52 |
| 13 | `cfg_91fa` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf5, target=full, stop=ext, exit=60m, side=both | 44/61/0/93 | 198 | 15.6% | 2.9% | 1.27 | -1.6% | 207 | 1.68 | 1.1% | 99.3 | 5/5 | 1.00 | 1.21 | 0.05 | 5 | 8.2% | 0.47 | 0.37 | 14.8% | 14.0% | 14.2% | 13.7%/11.4% | 11.4 (interpolated) | pass | 0.309 (unverified) | 0.44 |
| 14 | `cfg_467b` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=conf5, target=full, stop=ext, exit=120m, side=both | 35/26/0/68 | 129 | 17.6% | 3.3% | 1.19 | -2.2% | 215 | 1.96 | 1.3% | 65.0 | 5/5 | 1.00 | 1.09 | 0.10 | 5 | 9.7% | 0.45 | 0.57 | 17.1% | 16.6% | 16.1% | 16.1%/12.2% | 18.4 (interpolated) | pass | 0.216 (unverified) | 0.92 |
| 15 | `cfg_df58` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf5, target=full, stop=ext, exit=120m, side=both | 62/29/0/107 | 198 | 19.9% | 3.7% | 1.20 | -2.2% | 202 | 1.72 | 1.6% | 99.7 | 6/6 | 1.00 | 1.18 | 0.02 | 5 | 9.2% | 0.54 | 0.52 | 18.7% | 17.7% | 18.1% | 17.1%/14.6% | 13.8 (interpolated) | pass | 0.238 (unverified) | 0.75 |
| 16 | `cfg_5949` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=open, target=full, stop=ext, exit=60m, side=both | 15/41/0/180 | 236 | 13.9% | 2.6% | 1.12 | -1.9% | 215 | 1.73 | 0.8% | 119.5 | 3/3 | 1.00 | 1.21 | -0.10 | 4 | 7.2% | 0.45 | 0.55 | 12.8% | 12.0% | 6.2% | 12.6%/9.7% | 8.6 (interpolated) | pass | 0.176 (unverified) | 0.24 |
| 17 | `cfg_7360` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf5, target=full, stop=ext, exit=60m, side=both | 69/63/0/111 | 243 | 15.7% | 3.0% | 1.23 | -1.6% | 153 | 1.58 | 1.2% | 121.9 | 4/4 | 1.00 | 1.22 | 0.01 | 5 | 8.7% | 0.45 | 0.37 | 14.6% | 13.5% | 13.7% | 14.0%/11.5% | 9.6 (interpolated) | pass | 0.277 (unverified) | 0.15 |
| 18 | `cfg_6478` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=none, gap_loc=outside, entry=open, target=none, stop=ext, exit=120m, side=both | 0/75/0/323 | 398 | 23.8% | 4.4% | 1.20 | -4.3% | 204 | 1.61 | 2.5% | 203.0 | 5/5 | 1.00 | 1.00 | 0.19 | 5 | 14.6% | 0.38 | 0.47 | 22.5% | 20.7% | 6.8% | 21.7%/16.7% | 7.9 (interpolated) | pass | 0.231 (unverified) | 0.17 |
| 19 | `cfg_49a9` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=conf5, target=full, stop=ext, exit=60m, side=both | 19/53/0/57 | 129 | 13.0% | 2.5% | 1.21 | -1.6% | 206 | 1.87 | 0.8% | 65.4 | 4/4 | 1.00 | 1.15 | 0.06 | 5 | 7.8% | 0.40 | 0.45 | 12.5% | 12.0% | 11.4% | 11.9%/10.3% | 13.7 (interpolated) | pass | 0.254 (unverified) | 0.74 |
| 20 | `cfg_6d2f` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=none, gap_loc=outside, entry=open, target=full, stop=ext, exit=60m, side=both | 17/49/0/205 | 271 | 15.8% | 3.0% | 1.11 | -3.5% | 503 | 1.65 | 1.0% | 137.3 | 3/3 | 1.00 | 1.21 | -0.10 | 4 | 9.8% | 0.35 | 0.54 | 14.6% | 13.6% | 3.4% | 14.3%/11.4% | 8.2 (interpolated) | pass | 0.181 (unverified) | 0.19 |
| 21 | `cfg_ba28` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=open, target=half, stop=ext, exit=60m, side=long | 59/7/0/115 | 181 | 11.3% | 2.2% | 1.13 | -2.5% | 186 | 1.73 | 0.4% | 91.7 | 3/3 | 1.00 | 1.05 | 0.08 | 5 | 6.1% | 0.45 | 0.48 | 10.5% | 9.9% | 2.1% | 10.3%/8.6% | 9.0 (interpolated) | pass | 0.198 (unverified) | 0.14 |
| 22 | `cfg_c03e` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf5, target=full, stop=ext, exit=120m, side=short | 41/12/0/66 | 119 | 11.9% | 2.3% | 1.14 | -0.9% | 130 | 1.91 | 0.8% | 59.5 | 6/6 | 1.00 | 1.00 | 0.14 | 5 | 7.8% | 0.35 | 0.56 | 11.5% | 10.9% | 11.1% | 11.1%/9.0% | 14.7 (interpolated) | pass | 0.182 (unverified) | 0.09 |
| 23 | `cfg_9c81` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf5, target=full, stop=ext, exit=eod, side=short | 46/0/5/68 | 119 | 14.9% | 2.8% | 1.19 | -0.9% | 130 | 2.08 | 1.3% | 59.8 | 5/5 | 1.00 | 1.10 | 0.09 | 5 | 9.0% | 0.38 | 0.57 | 14.3% | 13.8% | 14.0% | 13.6%/11.0% | 17.5 (interpolated) | pass | 0.204 (unverified) | 0.00 |
| 24 | `cfg_f231` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=none, gap_loc=outside, entry=open, target=none, stop=ext, exit=120m, side=both | 0/55/0/216 | 271 | 16.2% | 3.0% | 1.00 | -4.6% | 192 | 1.60 | 1.8% | 138.6 | 4/4 | 1.00 | 0.94 | 0.06 | 4 | 7.8% | 0.48 | 0.62 | 15.1% | 14.2% | 3.2% | 14.6%/10.9% | 8.3 (interpolated) | pass | 0.106 (unverified) | 0.50 |
| 25 | `cfg_ee19` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=open, target=half, stop=ext, exit=60m, side=long | 54/4/0/98 | 156 | 9.4% | 1.8% | 1.15 | -2.2% | 275 | 1.83 | 0.2% | 79.2 | 3/3 | 1.00 | 1.10 | 0.05 | 4 | 4.7% | 0.47 | 0.51 | 8.8% | 8.3% | 3.0% | 8.7%/6.8% | 9.0 (interpolated) | pass | 0.210 (unverified) | -0.09 |
| 26 | `cfg_0b86` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=inside, entry=conf15, target=half, stop=atr0.5, exit=120m, side=both | 122/21/0/5 | 148 | 8.9% | 1.7% | 1.11 | -2.3% | 322 | 1.82 | 0.9% | 73.2 | 5/5 | 0.60 | 0.74 | 0.37 | 4 | 5.0% | 0.42 | 0.35 | 8.3% | 7.7% | 10.0% | 7.8%/6.7% | 9.5 (interpolated) | pass | 0.242 (unverified) | -0.15 |
| 27 | `cfg_9ea7` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=open, target=half, stop=ext, exit=120m, side=long | 56/2/0/98 | 156 | 9.2% | 1.8% | 1.10 | -2.1% | 275 | 1.80 | 0.3% | 79.1 | 4/4 | 1.00 | 1.03 | 0.07 | 4 | 4.6% | 0.48 | 0.56 | 8.6% | 8.0% | 2.9% | 8.1%/6.7% | 8.9 (interpolated) | pass | 0.170 (unverified) | -0.01 |
| 28 | `cfg_f8f3` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=none, gap_loc=outside, entry=open, target=full, stop=ext, exit=120m, side=short | 34/10/0/192 | 236 | 10.6% | 2.0% | 1.00 | -2.2% | 378 | 1.67 | 0.8% | 117.9 | 5/5 | 1.00 | 0.92 | 0.08 | 5 | 7.7% | 0.26 | 0.62 | 9.8% | 8.9% | 4.5% | 9.7%/7.9% | 7.4 (interpolated) | pass | 0.101 (unverified) | 0.04 |
| 29 | `cfg_8818` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=open, target=full, stop=ext, exit=120m, side=short | 33/10/0/183 | 226 | 10.6% | 2.0% | 1.01 | -2.1% | 334 | 1.71 | 0.8% | 112.5 | 5/5 | 1.00 | 1.01 | 0.00 | 5 | 7.8% | 0.27 | 0.62 | 9.8% | 8.9% | 5.7% | 9.8%/7.1% | 7.7 (interpolated) | pass | 0.105 (unverified) | -0.22 |
| 30 | `cfg_2484` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=inside, entry=conf15, target=half, stop=atr0.5, exit=120m, side=both | 123/21/0/6 | 150 | 9.3% | 1.8% | 1.07 | -2.3% | 322 | 1.80 | 0.9% | 74.3 | 5/5 | 0.60 | 0.80 | 0.27 | 4 | 5.9% | 0.36 | 0.41 | 8.8% | 8.2% | 10.1% | 8.4%/6.6% | 9.8 (interpolated) | pass | 0.206 (unverified) | -0.10 |
| 31 | `cfg_4d28` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=open, target=none, stop=ext, exit=120m, side=both | 0/87/0/391 | 478 | 20.1% | 3.7% | 0.99 | -6.2% | 209 | 1.42 | 2.9% | 243.7 | 4/4 | 1.00 | 0.92 | 0.07 | 4 | 11.5% | 0.42 | 0.56 | 18.1% | 15.4% | 2.6% | 17.0%/13.7% | 5.8 (interpolated) | pass | 0.106 (unverified) | -0.20 |
| 32 | `cfg_50eb` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=none, gap_loc=outside, entry=open, target=none, stop=ext, exit=eod, side=both | 0/0/57/341 | 398 | 33.5% | 6.0% | 1.09 | -5.2% | 206 | 1.74 | 6.1% | 201.8 | 4/4 | 1.00 | 0.95 | 0.14 | 5 | 14.6% | 0.49 | 0.64 | 31.6% | 30.3% | 17.2% | 29.9%/24.8% | 10.8 (interpolated) | pass | 0.130 (unverified) | 0.23 |
| 33 | `cfg_d668` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=open, target=half, stop=ext, exit=120m, side=long | 62/4/0/115 | 181 | 10.8% | 2.1% | 1.06 | -2.5% | 186 | 1.69 | 0.4% | 91.6 | 4/4 | 1.00 | 0.99 | 0.07 | 5 | 5.8% | 0.46 | 0.53 | 10.2% | 9.4% | 1.8% | 9.9%/8.3% | 8.8 (interpolated) | pass | 0.153 (unverified) | 0.21 |
| 34 | `cfg_529a` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf5, target=full, stop=ext, exit=eod, side=both | 100/0/9/134 | 243 | 19.6% | 3.6% | 1.08 | -2.6% | 171 | 1.57 | 2.5% | 122.1 | 4/4 | 1.00 | 1.14 | -0.06 | 5 | 11.3% | 0.42 | 0.56 | 18.5% | 17.0% | 17.5% | 16.9%/13.2% | 11.3 (interpolated) | pass | 0.151 (unverified) | 0.44 |
| 35 | `cfg_06d3` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=open, target=none, stop=ext, exit=eod, side=both | 0/0/66/412 | 478 | 30.0% | 5.4% | 0.97 | -7.1% | 270 | 1.54 | 7.1% | 241.9 | 3/3 | 1.00 | 0.99 | -0.01 | 5 | 11.3% | 0.56 | 0.72 | 28.3% | 25.8% | 16.0% | 28.0%/20.2% | 8.3 (interpolated) | pass | 0.078 (unverified) | -0.13 |
| 36 | `cfg_f6b4` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=none, gap_loc=outside, entry=open, target=none, stop=ext, exit=60m, side=both | 0/90/0/308 | 398 | 18.8% | 3.5% | 1.13 | -3.0% | 346 | 1.53 | 1.5% | 202.0 | 4/4 | 1.00 | 0.91 | 0.23 | 4 | 11.6% | 0.34 | 0.49 | 16.2% | 14.1% | 1.0% | 16.1%/13.0% | 6.4 (interpolated) | pass | 0.199 (unverified) | -0.06 |
| 37 | `cfg_a9c2` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=120m, side=both | 94/51/0/63 | 208 | 17.3% | 3.2% | 1.04 | -2.6% | 190 | 1.54 | 2.1% | 103.6 | 5/5 | 1.00 | 0.83 | 0.21 | 5 | 10.0% | 0.42 | 0.55 | 16.5% | 15.8% | 18.8% | 15.9%/12.9% | 11.8 (interpolated) | pass | 0.143 (unverified) | 0.23 |
| 38 | `cfg_d55c` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=none, gap_loc=outside, entry=open, target=half, stop=ext, exit=120m, side=short | 52/6/0/210 | 268 | 10.3% | 2.0% | 1.07 | -1.7% | 321 | 1.57 | 0.7% | 133.5 | 4/4 | 1.00 | 0.93 | 0.13 | 5 | 5.9% | 0.42 | 0.45 | 8.9% | 7.9% | 4.4% | 8.8%/6.9% | 6.3 (interpolated) | pass | 0.152 (unverified) | 0.01 |
| 39 | `cfg_6ba3` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=none, gap_loc=outside, entry=open, target=half, stop=ext, exit=120m, side=short | 63/6/0/237 | 306 | 10.1% | 1.9% | 1.03 | -1.8% | 321 | 1.51 | 0.7% | 152.2 | 5/5 | 1.00 | 0.91 | 0.12 | 5 | 5.4% | 0.46 | 0.46 | 8.7% | 7.7% | 3.8% | 8.9%/7.6% | 5.6 (interpolated) | pass | 0.133 (unverified) | -0.21 |
| 40 | `cfg_10f5` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf5, target=full, stop=ext, exit=eod, side=both | 74/0/9/115 | 198 | 19.8% | 3.7% | 1.10 | -2.5% | 212 | 1.66 | 2.5% | 99.5 | 5/5 | 1.00 | 1.09 | 0.02 | 5 | 10.9% | 0.45 | 0.55 | 18.7% | 18.2% | 18.5% | 17.2%/12.8% | 13.2 (interpolated) | pass | 0.165 (unverified) | 0.67 |
| 41 | `cfg_0348` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=none, gap_loc=outside, entry=open, target=half, stop=ext, exit=60m, side=both | 104/24/0/367 | 495 | 17.3% | 3.2% | 1.12 | -5.3% | 209 | 1.41 | 1.0% | 249.2 | 4/4 | 1.00 | 1.06 | 0.05 | 5 | 10.5% | 0.36 | 0.45 | 15.7% | 12.8% | -0.0% | 15.6%/12.5% | 5.5 (interpolated) | pass | 0.190 (unverified) | -0.85 |
| 42 | `cfg_1054` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=any, entry=conf15, target=half, stop=atr0.5, exit=120m, side=both | 246/65/0/22 | 333 | 19.7% | 3.7% | 1.18 | -3.6% | 308 | 1.51 | 2.6% | 166.2 | 5/5 | 0.80 | 0.59 | 0.59 | 3 | 11.8% | 0.40 | 0.33 | 18.2% | 16.9% | 23.1% | 17.4%/13.8% | 9.0 (interpolated) | pass | 0.271 (unverified) | -0.67 |
| 43 | `cfg_a39e` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=outside, entry=open, target=half, stop=ext, exit=60m, side=both | 109/24/0/375 | 508 | 16.9% | 3.2% | 1.08 | -5.3% | 209 | 1.39 | 1.1% | 256.1 | 3/3 | 1.00 | 1.12 | -0.04 | 5 | 10.3% | 0.35 | 0.46 | 14.9% | 12.3% | 0.1% | 15.2%/12.3% | 5.3 (interpolated) | pass | 0.173 (unverified) | -0.94 |
| 44 | `cfg_1a3b` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=open, target=none, stop=ext, exit=120m, side=both | 0/46/0/190 | 236 | 11.8% | 2.3% | 0.89 | -4.5% | 319 | 1.55 | 1.5% | 120.2 | 4/4 | 1.00 | 0.84 | 0.06 | 4 | 3.0% | 0.73 | 0.71 | 10.6% | 9.8% | 3.7% | 10.7%/8.4% | 7.5 (interpolated) | pass | 0.069 (unverified) | 0.40 |
| 45 | `cfg_2b66` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=none, gap_loc=outside, entry=open, target=none, stop=ext, exit=eod, side=both | 0/0/40/231 | 271 | 24.9% | 4.6% | 0.94 | -5.6% | 501 | 1.78 | 4.5% | 139.1 | 3/3 | 1.00 | 1.00 | -0.07 | 4 | 9.2% | 0.58 | 0.83 | 24.0% | 23.0% | 10.2% | 23.3%/18.4% | 11.8 (interpolated) | pass | 0.051 (unverified) | 0.51 |
| 46 | `cfg_79e3` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=open, target=none, stop=ext, exit=60m, side=both | 0/80/0/283 | 363 | 15.8% | 3.0% | 1.10 | -2.4% | 314 | 1.54 | 1.3% | 183.1 | 4/4 | 1.00 | 0.92 | 0.19 | 4 | 8.0% | 0.46 | 0.49 | 14.1% | 12.5% | 3.5% | 14.3%/11.8% | 6.6 (interpolated) | pass | 0.176 (unverified) | -0.08 |
| 47 | `cfg_28ee` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=any, entry=conf15, target=half, stop=atr0.5, exit=120m, side=short | 152/45/0/12 | 209 | 13.0% | 2.5% | 1.11 | -3.5% | 394 | 1.65 | 1.8% | 103.7 | 5/5 | 1.00 | 0.65 | 0.46 | 4 | 6.6% | 0.49 | 0.40 | 12.2% | 11.4% | 13.6% | 11.2%/9.4% | 9.2 (interpolated) | pass | 0.220 (unverified) | -0.46 |
| 48 | `cfg_9a7f` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=any, entry=brk15, target=half, stop=atr0.5, exit=120m, side=short | 115/39/0/1 | 155 | 7.0% | 1.4% | 1.04 | -1.2% | 257 | 1.76 | 1.1% | 78.4 | 4/4 | 1.00 | 0.74 | 0.30 | 4 | 4.1% | 0.40 | 0.45 | 6.3% | 5.7% | 4.7% | 6.3%/5.3% | 6.9 (interpolated) | pass | 0.181 (unverified) | -0.57 |
| 49 | `cfg_c246` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=inside, entry=open, target=half, stop=atr0.25, exit=60m, side=short | 88/28/0/36 | 152 | 10.1% | 1.9% | 1.00 | -2.5% | 314 | 1.55 | 0.7% | 74.9 | 4/4 | 0.75 | 0.43 | 0.57 | 4 | 5.8% | 0.43 | 0.43 | 9.4% | 8.4% | 7.3% | 8.9%/6.9% | 9.7 (interpolated) | pass | 0.149 (unverified) | 0.21 |
| 50 | `cfg_fbec` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=open, target=full, stop=ext, exit=60m, side=long | 23/31/0/131 | 185 | 10.9% | 2.1% | 0.93 | -2.7% | 503 | 1.57 | 0.6% | 94.0 | 3/3 | 1.00 | 0.90 | 0.02 | 4 | 4.7% | 0.54 | 0.66 | 10.2% | 9.4% | 1.4% | 10.3%/8.0% | 8.3 (interpolated) | pass | 0.097 (unverified) | -0.25 |
| 51 | `cfg_a968` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=outside, entry=conf5, target=none, stop=ext, exit=eod, side=both | 0/0/90/207 | 297 | 34.3% | 6.1% | 0.96 | -5.5% | 431 | 1.51 | 9.2% | 149.5 | 4/4 | 1.00 | 0.83 | 0.13 | 5 | 13.9% | 0.60 | 0.64 | 33.0% | 32.0% | 33.4% | 29.9%/22.2% | 15.1 (interpolated) | pass | 0.093 (unverified) | 0.28 |
| 52 | `cfg_5a27` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=120m, side=both | 42/40/0/40 | 122 | 14.9% | 2.8% | 1.01 | -3.8% | 212 | 1.74 | 1.5% | 61.2 | 5/5 | 1.00 | 0.80 | 0.21 | 5 | 10.8% | 0.28 | 0.61 | 14.4% | 14.0% | 15.2% | 13.6%/10.7% | 16.7 (interpolated) | pass | 0.119 (unverified) | 0.43 |
| 53 | `cfg_578a` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=none, gap_loc=outside, entry=conf5, target=none, stop=ext, exit=eod, side=both | 0/0/87/201 | 288 | 34.4% | 6.1% | 0.97 | -5.1% | 376 | 1.52 | 8.9% | 145.0 | 5/5 | 1.00 | 0.88 | 0.09 | 5 | 14.1% | 0.59 | 0.63 | 33.5% | 32.2% | 33.8% | 32.2%/24.7% | 15.5 (interpolated) | pass | 0.095 (unverified) | 0.29 |
| 54 | `cfg_eaf5` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=none, gap_loc=outside, entry=open, target=none, stop=ext, exit=120m, side=short | 0/39/0/197 | 236 | 10.7% | 2.1% | 0.91 | -2.1% | 373 | 1.64 | 1.3% | 118.1 | 5/5 | 1.00 | 0.73 | 0.18 | 5 | 6.3% | 0.41 | 0.72 | 9.8% | 9.0% | 5.3% | 9.8%/7.7% | 7.5 (interpolated) | pass | 0.063 (unverified) | 0.13 |
| 55 | `cfg_077b` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=inside, entry=conf15, target=half, stop=atr0.5, exit=eod, side=both | 132/0/5/11 | 148 | 9.1% | 1.8% | 0.95 | -2.2% | 237 | 1.73 | 1.4% | 73.3 | 4/4 | 0.75 | 0.58 | 0.37 | 4 | 5.2% | 0.40 | 0.34 | 8.5% | 8.0% | 10.8% | 7.7%/6.5% | 9.8 (interpolated) | pass | 0.166 (unverified) | -0.04 |
| 56 | `cfg_67ef` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=open, target=full, stop=ext, exit=60m, side=long | 13/24/0/100 | 137 | 9.4% | 1.8% | 0.98 | -1.5% | 263 | 1.77 | 0.5% | 69.6 | 4/4 | 1.00 | 0.90 | 0.08 | 4 | 3.5% | 0.60 | 0.66 | 8.9% | 8.4% | 3.4% | 8.5%/6.6% | 9.9 (interpolated) | pass | 0.112 (unverified) | 0.07 |
| 57 | `cfg_d3d8` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=none, gap_loc=outside, entry=open, target=full, stop=ext, exit=60m, side=long | 14/31/0/117 | 162 | 10.3% | 2.0% | 0.90 | -2.1% | 494 | 1.61 | 0.6% | 82.4 | 4/4 | 1.00 | 0.89 | 0.01 | 4 | 5.1% | 0.48 | 0.70 | 9.6% | 9.0% | 1.5% | 9.4%/7.4% | 9.1 (interpolated) | pass | 0.087 (unverified) | -0.02 |
| 58 | `cfg_c472` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=open, target=none, stop=ext, exit=120m, side=short | 0/38/0/188 | 226 | 11.2% | 2.1% | 0.95 | -2.0% | 373 | 1.70 | 1.3% | 113.0 | 5/5 | 1.00 | 0.79 | 0.16 | 5 | 6.6% | 0.41 | 0.69 | 10.3% | 9.5% | 7.0% | 10.2%/8.0% | 8.0 (interpolated) | pass | 0.076 (unverified) | -0.05 |
| 59 | `cfg_9bb2` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=none, gap_loc=outside, entry=open, target=none, stop=ext, exit=eod, side=long | 0/0/22/101 | 123 | 21.5% | 4.0% | 0.89 | -3.9% | 417 | 2.25 | 2.4% | 62.6 | 3/3 | 1.00 | 0.78 | 0.11 | 5 | 10.1% | 0.48 | 0.95 | 21.0% | 20.1% | 12.2% | 19.8%/13.9% | 21.4 (interpolated) | pass | 0.027 (unverified) | 0.49 |
| 60 | `cfg_50a7` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf5, target=half, stop=ext, exit=120m, side=both | 110/4/0/87 | 201 | 9.6% | 1.9% | 0.98 | -1.5% | 379 | 1.52 | 0.7% | 101.6 | 5/5 | 1.00 | 0.91 | 0.07 | 4 | 5.4% | 0.42 | 0.56 | 8.2% | 7.5% | 7.2% | 8.4%/6.8% | 7.1 (interpolated) | pass | 0.116 (unverified) | 0.34 |
| 61 | `cfg_46cc` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=open, target=full, stop=ext, exit=60m, side=long | 22/24/0/114 | 160 | 9.8% | 1.9% | 0.98 | -1.9% | 270 | 1.68 | 0.5% | 81.1 | 3/3 | 1.00 | 0.88 | 0.11 | 5 | 3.0% | 0.68 | 0.63 | 9.1% | 8.6% | 3.4% | 9.0%/6.9% | 9.2 (interpolated) | pass | 0.115 (unverified) | -0.20 |
| 62 | `cfg_d936` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=open, target=full, stop=ext, exit=120m, side=long | 28/21/0/136 | 185 | 13.3% | 2.5% | 0.92 | -3.7% | 303 | 1.65 | 1.0% | 93.9 | 4/4 | 1.00 | 0.86 | 0.06 | 5 | 6.2% | 0.50 | 0.75 | 12.5% | 11.5% | 4.1% | 11.8%/8.3% | 9.6 (interpolated) | pass | 0.070 (unverified) | -0.08 |
| 63 | `cfg_6034` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=none, gap_loc=outside, entry=open, target=full, stop=ext, exit=120m, side=long | 12/20/0/91 | 123 | 12.5% | 2.4% | 0.92 | -3.3% | 186 | 1.87 | 0.8% | 62.3 | 4/4 | 1.00 | 0.84 | 0.08 | 5 | 6.4% | 0.46 | 0.80 | 12.0% | 11.3% | 6.1% | 11.3%/9.0% | 13.1 (interpolated) | pass | 0.064 (unverified) | 0.28 |
| 64 | `cfg_82c3` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=conf5, target=full, stop=ext, exit=60m, side=both | 71/70/0/125 | 266 | 12.2% | 2.3% | 0.88 | -2.5% | 342 | 1.37 | 1.3% | 134.4 | 4/4 | 1.00 | 0.97 | -0.08 | 5 | 5.7% | 0.53 | 0.52 | 10.8% | 9.3% | 9.5% | 10.6%/7.9% | 7.2 (interpolated) | pass | 0.084 (unverified) | -0.03 |
| 65 | `cfg_69f1` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=ext, exit=eod, side=short | 63/0/6/59 | 128 | 10.6% | 2.0% | 0.87 | -2.7% | 540 | 1.65 | 1.8% | 63.4 | 4/4 | 1.00 | 0.82 | 0.06 | 5 | 6.9% | 0.35 | 0.76 | 10.2% | 9.7% | 11.9% | 9.5%/7.6% | 12.9 (interpolated) | pass | 0.064 (unverified) | 0.05 |
| 66 | `cfg_2e50` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=atr0.5, exit=120m, side=short | 67/52/0/9 | 128 | 10.8% | 2.1% | 0.88 | -2.2% | 316 | 1.59 | 1.7% | 63.5 | 5/5 | 1.00 | 0.76 | 0.12 | 5 | 4.4% | 0.59 | 0.55 | 10.4% | 9.8% | 13.9% | 10.2%/8.0% | 12.4 (interpolated) | pass | 0.091 (unverified) | -0.15 |
| 67 | `cfg_bf09` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=inside, entry=open, target=half, stop=atr0.25, exit=120m, side=short | 95/13/0/44 | 152 | 9.8% | 1.9% | 0.90 | -2.8% | 466 | 1.47 | 1.0% | 75.0 | 5/5 | 1.00 | 0.75 | 0.14 | 4 | 4.9% | 0.50 | 0.49 | 9.0% | 8.4% | 6.7% | 8.8%/6.6% | 9.7 (interpolated) | pass | 0.100 (unverified) | 0.12 |
| 68 | `cfg_70fe` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=none, gap_loc=outside, entry=open, target=full, stop=ext, exit=eod, side=short | 22/0/2/124 | 148 | 8.7% | 1.7% | 0.84 | -2.2% | 543 | 1.80 | 0.9% | 74.5 | 3/3 | 1.00 | 0.91 | -0.06 | 4 | 5.6% | 0.35 | 0.85 | 8.1% | 7.6% | 4.4% | 7.6%/5.4% | 9.1 (interpolated) | pass | 0.039 (unverified) | 0.22 |
| 69 | `cfg_5b9f` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=none, gap_loc=outside, entry=open, target=full, stop=ext, exit=120m, side=short | 18/8/0/122 | 148 | 7.2% | 1.4% | 0.78 | -2.0% | 685 | 1.68 | 0.6% | 74.7 | 4/4 | 1.00 | 0.79 | -0.01 | 3 | 3.9% | 0.44 | 0.89 | 6.6% | 6.1% | 2.9% | 6.7%/4.4% | 7.7 (interpolated) | pass | 0.030 (unverified) | 0.40 |
| 70 | `cfg_5478` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=any, entry=conf15, target=half, stop=atr0.5, exit=120m, side=short | 126/42/0/12 | 180 | 11.3% | 2.2% | 0.98 | -3.6% | 405 | 1.57 | 1.7% | 89.6 | 6/6 | 1.00 | 0.73 | 0.25 | 4 | 5.3% | 0.53 | 0.46 | 10.8% | 10.4% | 13.4% | 10.4%/8.9% | 9.3 (interpolated) | pass | 0.145 (unverified) | -0.62 |
| 71 | `cfg_2887` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=open, target=none, stop=ext, exit=eod, side=both | 0/0/57/386 | 443 | 19.8% | 3.7% | 0.79 | -7.6% | 615 | 1.41 | 6.3% | 225.6 | 3/3 | 1.00 | 0.86 | -0.08 | 4 | 1.7% | 0.90 | 0.85 | 17.6% | 16.0% | 9.2% | 17.6%/13.6% | 6.5 (interpolated) | pass | 0.033 (unverified) | -0.51 |
| 72 | `cfg_4f6b` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=open, target=none, stop=ext, exit=eod, side=both | 0/0/48/315 | 363 | 23.4% | 4.3% | 0.95 | -4.7% | 291 | 1.61 | 5.3% | 184.8 | 4/4 | 1.00 | 0.84 | 0.10 | 4 | 5.2% | 0.74 | 0.71 | 21.7% | 20.4% | 10.7% | 21.7%/17.5% | 8.8 (interpolated) | pass | 0.067 (unverified) | -0.04 |
| 73 | `cfg_ef76` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=brk15, target=full, stop=atr0.5, exit=120m, side=short | 59/50/0/3 | 112 | 8.2% | 1.6% | 0.87 | -1.8% | 194 | 1.70 | 1.4% | 57.0 | 4/4 | 1.00 | 0.66 | 0.21 | 5 | 4.6% | 0.43 | 0.59 | 7.8% | 7.3% | 6.7% | 7.2%/5.4% | 10.4 (interpolated) | pass | 0.089 (unverified) | 0.24 |
| 74 | `cfg_bf69` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=120m, side=both | 96/56/0/82 | 234 | 16.0% | 3.0% | 0.88 | -3.1% | 263 | 1.42 | 2.3% | 116.6 | 5/5 | 1.00 | 0.53 | 0.35 | 4 | 7.1% | 0.56 | 0.64 | 14.4% | 13.8% | 16.0% | 13.7%/9.5% | 9.5 (interpolated) | pass | 0.074 (unverified) | 0.23 |
| 75 | `cfg_2815` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=eod, side=both | 114/0/16/78 | 208 | 19.0% | 3.5% | 0.94 | -5.2% | 286 | 1.48 | 3.7% | 103.7 | 4/4 | 1.00 | 0.71 | 0.23 | 4 | 10.9% | 0.43 | 0.55 | 18.0% | 16.9% | 17.2% | 17.0%/12.5% | 12.7 (interpolated) | pass | 0.105 (unverified) | 0.14 |
| 76 | `cfg_5e7f` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=inside, entry=conf15, target=half, stop=atr0.5, exit=60m, side=both | 112/35/0/3 | 150 | 6.9% | 1.4% | 0.86 | -1.8% | 279 | 1.62 | 0.5% | 74.6 | 4/4 | 0.75 | 0.41 | 0.46 | 5 | 4.9% | 0.29 | 0.55 | 6.3% | 5.6% | 6.6% | 6.2%/4.4% | 7.4 (interpolated) | pass | 0.101 (unverified) | -0.13 |
| 77 | `cfg_2ea3` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=brk15, target=full, stop=atr0.5, exit=120m, side=both | 87/73/0/9 | 169 | 11.8% | 2.3% | 0.86 | -3.2% | 605 | 1.53 | 2.1% | 85.5 | 4/4 | 1.00 | 0.71 | 0.14 | 4 | 5.6% | 0.53 | 0.64 | 11.1% | 10.7% | 10.0% | 10.7%/8.6% | 10.1 (interpolated) | pass | 0.079 (unverified) | -0.06 |
| 78 | `cfg_9638` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=inside, entry=conf15, target=half, stop=atr0.5, exit=eod, side=both | 86/0/5/9 | 100 | 7.2% | 1.4% | 0.82 | -2.2% | 370 | 1.70 | 1.2% | 49.7 | 5/5 | 0.80 | 0.80 | 0.03 | 4 | 3.1% | 0.56 | 0.43 | 6.8% | 6.5% | 9.4% | 6.3%/4.8% | 11.3 (interpolated) | pass | 0.110 (unverified) | -0.32 |
| 79 | `cfg_6c57` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=open, target=full, stop=atr0.25, exit=120m, side=both | 149/119/0/209 | 477 | 23.2% | 4.3% | 0.80 | -12.5% | 351 | 1.21 | 5.4% | 242.2 | 4/4 | 1.00 | 0.56 | 0.24 | 4 | 13.5% | 0.37 | 0.55 | 19.6% | 17.7% | 8.0% | 20.3%/15.6% | 6.9 (interpolated) | pass | 0.060 (unverified) | -0.37 |
| 80 | `cfg_04f8` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=open, target=full, stop=atr0.25, exit=120m, side=both | 146/109/0/187 | 442 | 21.2% | 3.9% | 0.80 | -12.3% | 561 | 1.22 | 5.0% | 224.4 | 4/4 | 1.00 | 0.63 | 0.16 | 4 | 10.9% | 0.44 | 0.55 | 19.2% | 16.4% | 10.0% | 18.3%/13.6% | 7.5 (interpolated) | pass | 0.059 (unverified) | -0.52 |
| 81 | `cfg_6983` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=ext, exit=60m, side=both | 63/82/0/63 | 208 | 9.6% | 1.9% | 0.83 | -1.9% | 343 | 1.41 | 1.1% | 104.2 | 4/4 | 1.00 | 0.77 | 0.06 | 5 | 4.8% | 0.51 | 0.56 | 9.0% | 7.6% | 9.7% | 8.1%/6.5% | 7.2 (interpolated) | pass | 0.073 (unverified) | 0.06 |
| 82 | `cfg_ebdd` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=atr0.5, exit=60m, side=both | 67/131/0/10 | 208 | 11.1% | 2.1% | 0.85 | -2.7% | 331 | 1.44 | 1.5% | 104.0 | 4/4 | 1.00 | 0.59 | 0.26 | 5 | 5.1% | 0.54 | 0.49 | 10.2% | 8.8% | 11.9% | 9.6%/7.2% | 8.3 (interpolated) | pass | 0.088 (unverified) | -0.06 |
| 83 | `cfg_297a` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf5, target=half, stop=ext, exit=eod, side=both | 112/0/0/89 | 201 | 10.5% | 2.0% | 1.02 | -1.5% | 147 | 1.56 | 0.7% | 101.8 | 4/4 | 1.00 | 0.96 | 0.06 | 4 | 6.0% | 0.43 | 0.53 | 9.1% | 8.3% | 8.0% | 9.0%/6.3% | 7.8 (interpolated) | pass | 0.135 (unverified) | 0.09 |
| 84 | `cfg_5b23` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=none, gap_loc=outside, entry=conf5, target=full, stop=ext, exit=60m, side=both | 46/68/0/107 | 221 | 12.2% | 2.3% | 0.91 | -2.5% | 345 | 1.42 | 1.3% | 111.9 | 5/5 | 1.00 | 0.88 | 0.03 | 5 | 5.2% | 0.58 | 0.52 | 11.0% | 10.3% | 10.3% | 10.5%/7.5% | 8.3 (interpolated) | pass | 0.092 (unverified) | 0.18 |
| 85 | `cfg_40e1` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=conf5, target=full, stop=atr0.5, exit=60m, side=both | 20/99/0/10 | 129 | 10.7% | 2.1% | 0.84 | -2.7% | 362 | 1.53 | 1.3% | 66.0 | 4/4 | 1.00 | 0.59 | 0.25 | 5 | 6.4% | 0.40 | 0.56 | 9.8% | 8.5% | 7.6% | 9.4%/6.0% | 10.9 (interpolated) | pass | 0.076 (unverified) | 0.32 |
| 86 | `cfg_699d` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=ext, exit=eod, side=short | 51/0/6/54 | 111 | 10.0% | 1.9% | 0.83 | -2.7% | 540 | 1.65 | 1.7% | 55.3 | 5/5 | 1.00 | 0.87 | -0.04 | 5 | 6.4% | 0.36 | 0.80 | 9.6% | 9.2% | 11.1% | 9.2%/7.0% | 13.6 (interpolated) | pass | 0.051 (unverified) | 0.03 |
| 87 | `cfg_9135` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=any, entry=conf15, target=half, stop=atr0.25, exit=120m, side=both | 231/28/0/74 | 333 | 14.1% | 2.7% | 0.98 | -2.5% | 278 | 1.38 | 1.8% | 165.8 | 5/5 | 1.00 | 0.64 | 0.34 | 4 | 8.5% | 0.38 | 0.45 | 12.9% | 12.0% | 18.3% | 13.2%/10.7% | 7.0 (interpolated) | pass | 0.138 (unverified) | -0.53 |
| 88 | `cfg_5e51` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=any, entry=conf5, target=full, stop=ext, exit=120m, side=short | 61/15/0/107 | 183 | 12.4% | 2.4% | 0.85 | -2.1% | 345 | 1.52 | 1.1% | 91.6 | 6/6 | 0.83 | 0.63 | 0.23 | 3 | 6.8% | 0.45 | 0.80 | 11.8% | 11.3% | 11.0% | 11.5%/8.8% | 10.4 (interpolated) | pass | 0.047 (unverified) | 0.15 |
| 89 | `cfg_a1fc` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=120m, side=short | 61/31/0/36 | 128 | 9.6% | 1.8% | 0.85 | -2.2% | 251 | 1.55 | 1.3% | 63.5 | 5/5 | 1.00 | 0.73 | 0.12 | 4 | 5.7% | 0.41 | 0.62 | 9.1% | 8.6% | 11.5% | 8.6%/6.4% | 11.1 (interpolated) | pass | 0.071 (unverified) | -0.16 |
| 90 | `cfg_f112` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=ext, exit=120m, side=both | 87/40/0/81 | 208 | 12.8% | 2.4% | 0.81 | -2.5% | 282 | 1.43 | 1.8% | 103.7 | 5/5 | 1.00 | 0.81 | 0.00 | 5 | 6.7% | 0.48 | 0.73 | 11.4% | 10.5% | 13.2% | 11.2%/7.8% | 9.1 (interpolated) | pass | 0.053 (unverified) | 0.38 |
| 91 | `cfg_c95d` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=ext, exit=eod, side=both | 103/0/9/96 | 208 | 14.4% | 2.7% | 0.81 | -4.3% | 518 | 1.42 | 2.8% | 104.0 | 4/4 | 1.00 | 0.76 | 0.05 | 5 | 8.2% | 0.43 | 0.72 | 13.0% | 12.1% | 15.1% | 12.5%/9.2% | 10.0 (interpolated) | pass | 0.052 (unverified) | 0.40 |
| 92 | `cfg_d531` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=any, entry=brk15, target=half, stop=atr0.5, exit=120m, side=short | 91/39/0/1 | 131 | 5.8% | 1.1% | 0.88 | -1.3% | 257 | 1.64 | 1.1% | 66.2 | 5/5 | 1.00 | 0.63 | 0.25 | 4 | 3.2% | 0.43 | 0.55 | 5.4% | 4.9% | 3.4% | 5.4%/4.3% | 6.7 (interpolated) | pass | 0.100 (unverified) | -0.60 |
| 93 | `cfg_fc05` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=none, gap_loc=any, entry=open, target=half, stop=atr0.25, exit=120m, side=short | 214/74/0/173 | 461 | 20.2% | 3.8% | 0.89 | -3.8% | 282 | 1.25 | 4.2% | 228.7 | 5/5 | 1.00 | 0.76 | 0.13 | 3 | 9.6% | 0.48 | 0.42 | 16.7% | 14.3% | 9.9% | 17.6%/12.9% | 6.4 (interpolated) | pass | 0.092 (unverified) | -0.30 |
| 94 | `cfg_11ba` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=none, gap_loc=inside, entry=conf15, target=half, stop=atr0.5, exit=eod, side=both | 87/0/5/10 | 102 | 7.5% | 1.5% | 0.79 | -2.4% | 350 | 1.66 | 1.2% | 51.0 | 5/5 | 0.80 | 0.80 | -0.01 | 4 | 4.2% | 0.43 | 0.52 | 7.1% | 7.1% | 9.5% | 6.8%/5.5% | 11.8 (interpolated) | pass | 0.088 (unverified) | -0.24 |
| 95 | `cfg_e721` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=none, gap_loc=outside, entry=conf5, target=half, stop=ext, exit=120m, side=short | 63/7/0/76 | 146 | 8.0% | 1.6% | 0.81 | -1.4% | 167 | 1.48 | 0.7% | 73.1 | 5/5 | 1.00 | 0.80 | 0.01 | 4 | 3.9% | 0.50 | 0.69 | 7.6% | 7.2% | 7.3% | 7.6%/6.0% | 8.8 (interpolated) | pass | 0.051 (unverified) | -0.10 |
| 96 | `cfg_f606` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=inside, entry=open, target=half, stop=atr0.25, exit=60m, side=short | 186/37/0/67 | 290 | 10.4% | 2.0% | 0.83 | -2.2% | 285 | 1.30 | 1.2% | 143.6 | 3/3 | 0.67 | 0.84 | -0.01 | 4 | 6.6% | 0.35 | 0.42 | 9.0% | 7.5% | 4.2% | 8.8%/6.4% | 5.6 (interpolated) | pass | 0.080 (unverified) | -0.06 |
| 97 | `cfg_f8bc` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=outside, entry=conf5, target=half, stop=ext, exit=120m, side=short | 77/7/0/87 | 171 | 8.0% | 1.6% | 0.79 | -1.5% | 240 | 1.43 | 0.8% | 85.7 | 5/5 | 1.00 | 0.80 | -0.01 | 4 | 3.6% | 0.54 | 0.69 | 7.7% | 7.1% | 7.2% | 7.4%/5.4% | 7.7 (interpolated) | pass | 0.049 (unverified) | -0.12 |
| 98 | `cfg_5629` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf5, target=half, stop=ext, exit=120m, side=short | 68/4/0/70 | 142 | 6.4% | 1.3% | 0.79 | -1.7% | 448 | 1.49 | 0.5% | 70.7 | 5/5 | 1.00 | 0.65 | 0.13 | 3 | 3.4% | 0.46 | 0.74 | 5.9% | 5.6% | 5.9% | 6.1%/4.6% | 7.7 (interpolated) | pass | 0.045 (unverified) | -0.14 |
| 99 | `cfg_c51d` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=conf5, target=full, stop=atr0.25, exit=60m, side=both | 18/71/0/40 | 129 | 9.7% | 1.9% | 0.81 | -2.3% | 366 | 1.49 | 1.1% | 66.0 | 4/4 | 1.00 | 0.71 | 0.10 | 5 | 5.4% | 0.44 | 0.59 | 8.4% | 7.9% | 5.7% | 8.2%/5.8% | 10.4 (interpolated) | pass | 0.061 (unverified) | 0.30 |
| 100 | `cfg_b2cd` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=inside, entry=conf15, target=half, stop=atr0.5, exit=120m, side=both | 77/18/0/5 | 100 | 6.0% | 1.2% | 0.80 | -2.5% | 427 | 1.62 | 0.7% | 49.7 | 6/6 | 0.67 | 0.70 | 0.09 | 4 | 2.2% | 0.63 | 0.51 | 5.6% | 5.2% | 7.8% | 5.3%/3.5% | 9.2 (interpolated) | pass | 0.092 (unverified) | -0.49 |
| 101 | `cfg_4d47` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=none, gap_loc=any, entry=conf5, target=half, stop=atr0.25, exit=120m, side=short | 132/23/0/76 | 231 | 12.5% | 2.4% | 0.87 | -3.2% | 165 | 1.37 | 1.7% | 114.6 | 6/6 | 1.00 | 0.79 | 0.08 | 4 | 4.9% | 0.59 | 0.55 | 11.6% | 10.7% | 6.2% | 10.7%/8.0% | 7.9 (interpolated) | pass | 0.084 (unverified) | -0.04 |
| 102 | `cfg_1f26` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=any, entry=conf15, target=half, stop=atr0.5, exit=120m, side=both | 196/61/0/22 | 279 | 15.2% | 2.9% | 0.94 | -3.9% | 335 | 1.41 | 2.4% | 139.6 | 6/6 | 1.00 | 0.65 | 0.29 | 3 | 7.9% | 0.44 | 0.41 | 13.6% | 13.2% | 19.7% | 13.6%/11.4% | 8.7 (interpolated) | pass | 0.133 (unverified) | -0.87 |
| 103 | `cfg_6b02` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=conf5, target=half, stop=ext, exit=120m, side=short | 54/4/0/59 | 117 | 6.4% | 1.3% | 0.81 | -1.7% | 338 | 1.57 | 0.5% | 58.3 | 5/5 | 1.00 | 0.72 | 0.10 | 3 | 3.7% | 0.41 | 0.74 | 6.0% | 5.7% | 6.0% | 5.9%/4.3% | 9.1 (interpolated) | pass | 0.049 (unverified) | -0.14 |
| 104 | `cfg_bf9c` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=none, gap_loc=outside, entry=conf5, target=half, stop=atr0.25, exit=120m, side=short | 89/18/0/58 | 165 | 10.5% | 2.0% | 0.84 | -2.4% | 316 | 1.44 | 1.4% | 82.0 | 6/6 | 1.00 | 0.70 | 0.14 | 5 | 5.4% | 0.47 | 0.57 | 9.7% | 9.2% | 4.1% | 9.6%/7.8% | 9.8 (interpolated) | pass | 0.074 (unverified) | -0.00 |
| 105 | `cfg_905f` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=outside, entry=open, target=half, stop=ext, exit=120m, side=long | 50/6/0/138 | 194 | 11.0% | 2.1% | 0.85 | -5.0% | 209 | 1.53 | 0.5% | 98.2 | 4/4 | 1.00 | 0.72 | 0.13 | 4 | 5.4% | 0.48 | 0.79 | 10.2% | 9.5% | -0.1% | 10.0%/7.3% | 8.1 (interpolated) | pass | 0.058 (unverified) | -0.57 |
| 106 | `cfg_7b60` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=brk15, target=full, stop=atr0.5, exit=120m, side=both | 90/81/0/16 | 187 | 11.8% | 2.3% | 0.76 | -3.3% | 493 | 1.42 | 2.3% | 94.6 | 4/4 | 1.00 | 0.49 | 0.27 | 3 | 4.0% | 0.66 | 0.70 | 11.3% | 10.8% | 10.6% | 10.9%/8.7% | 8.9 (interpolated) | pass | 0.052 (unverified) | -0.11 |
| 107 | `cfg_f59a` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=inside, entry=open, target=half, stop=atr0.25, exit=120m, side=short | 197/17/0/76 | 290 | 11.2% | 2.1% | 0.84 | -2.6% | 285 | 1.30 | 1.4% | 143.4 | 4/4 | 1.00 | 0.77 | 0.07 | 4 | 6.4% | 0.41 | 0.43 | 9.6% | 8.5% | 3.9% | 9.3%/6.1% | 6.0 (interpolated) | pass | 0.082 (unverified) | -0.17 |
| 108 | `cfg_4936` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=open, target=none, stop=ext, exit=eod, side=short | 0/0/37/245 | 282 | 13.2% | 2.5% | 0.76 | -2.6% | 405 | 1.58 | 4.0% | 142.1 | 3/3 | 1.00 | 0.81 | -0.06 | 5 | 5.2% | 0.58 | 0.95 | 12.2% | 10.5% | 9.4% | 12.1%/7.3% | 7.0 (interpolated) | pass | 0.022 (unverified) | -0.83 |
| 109 | `cfg_d27f` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=any, entry=conf15, target=half, stop=atr0.5, exit=120m, side=short | 162/56/0/20 | 238 | 11.4% | 2.2% | 0.80 | -4.5% | 415 | 1.39 | 2.2% | 118.2 | 5/5 | 1.00 | 0.56 | 0.24 | 4 | 5.0% | 0.56 | 0.52 | 11.0% | 10.1% | 12.2% | 10.1%/7.8% | 7.0 (interpolated) | pass | 0.075 (unverified) | -0.07 |
| 110 | `cfg_de13` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=none, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=120m, side=both | 44/45/0/59 | 148 | 13.4% | 2.5% | 0.80 | -3.2% | 158 | 1.48 | 1.7% | 74.9 | 5/5 | 1.00 | 0.53 | 0.28 | 5 | 7.5% | 0.44 | 0.76 | 12.3% | 11.4% | 13.4% | 11.7%/9.0% | 12.1 (interpolated) | pass | 0.049 (unverified) | 0.43 |
| 111 | `cfg_f77f` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=120m, side=short | 61/34/0/41 | 136 | 9.0% | 1.7% | 0.75 | -2.5% | 251 | 1.46 | 1.4% | 67.5 | 5/5 | 1.00 | 0.56 | 0.20 | 4 | 4.7% | 0.48 | 0.71 | 8.4% | 8.1% | 11.0% | 8.1%/6.1% | 9.7 (interpolated) | pass | 0.046 (unverified) | 0.05 |
| 112 | `cfg_3cc6` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=none, gap_loc=any, entry=open, target=none, stop=ext, exit=120m, side=both | 0/98/0/557 | 655 | 18.6% | 3.5% | 0.82 | -7.1% | 330 | 1.29 | 3.4% | 333.9 | 5/5 | 1.00 | 0.57 | 0.25 | 4 | 11.0% | 0.42 | 0.67 | 15.3% | 13.0% | -2.5% | 16.4%/12.6% | 4.4 (interpolated) | pass | 0.052 (unverified) | 0.01 |
| 113 | `cfg_bfc5` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=outside, entry=conf5, target=half, stop=ext, exit=120m, side=both | 124/13/0/142 | 279 | 11.2% | 2.2% | 0.77 | -2.9% | 555 | 1.31 | 1.3% | 140.0 | 5/5 | 1.00 | 0.68 | 0.09 | 4 | 5.5% | 0.48 | 0.63 | 9.9% | 8.6% | 7.8% | 10.0%/6.6% | 6.2 (interpolated) | pass | 0.051 (unverified) | -0.02 |
| 114 | `cfg_5323` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=atr0.5, exit=120m, side=short | 52/50/0/9 | 111 | 9.3% | 1.8% | 0.76 | -2.2% | 316 | 1.52 | 1.6% | 55.4 | 6/6 | 1.00 | 0.69 | 0.07 | 5 | 3.0% | 0.68 | 0.64 | 8.9% | 8.4% | 12.0% | 8.0%/5.8% | 12.3 (interpolated) | pass | 0.055 (unverified) | -0.21 |
| 115 | `cfg_d54b` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=none, gap_loc=outside, entry=open, target=none, stop=ext, exit=eod, side=short | 0/0/31/205 | 236 | 13.1% | 2.5% | 0.79 | -2.6% | 436 | 1.72 | 3.3% | 118.5 | 4/4 | 1.00 | 0.70 | 0.09 | 5 | 5.9% | 0.52 | 0.93 | 12.2% | 11.4% | 7.4% | 11.7%/8.7% | 8.3 (interpolated) | pass | 0.023 (unverified) | -0.17 |
| 116 | `cfg_6328` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf5, target=none, stop=ext, exit=120m, side=short | 0/46/0/74 | 120 | 10.0% | 1.9% | 0.79 | -1.8% | 160 | 1.56 | 1.4% | 60.2 | 6/6 | 1.00 | 0.62 | 0.17 | 5 | 6.6% | 0.34 | 0.79 | 9.7% | 9.3% | 9.2% | 9.4%/6.3% | 13.0 (interpolated) | pass | 0.043 (unverified) | 0.08 |
| 117 | `cfg_7271` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=1.0, gap_loc=any, entry=conf5, target=full, stop=ext, exit=120m, side=both | 46/30/0/112 | 188 | 14.8% | 2.8% | 0.80 | -4.8% | 633 | 1.46 | 1.7% | 94.7 | 5/5 | 1.00 | 0.52 | 0.28 | 4 | 9.2% | 0.38 | 0.85 | 14.0% | 13.1% | 11.8% | 13.0%/9.6% | 11.4 (interpolated) | pass | 0.041 (unverified) | 0.62 |
| 118 | `cfg_2996` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=brk15, target=full, stop=atr0.5, exit=120m, side=short | 58/48/0/3 | 109 | 7.1% | 1.4% | 0.77 | -1.9% | 194 | 1.61 | 1.3% | 55.4 | 4/4 | 1.00 | 0.57 | 0.20 | 5 | 4.1% | 0.43 | 0.68 | 6.6% | 6.2% | 5.5% | 6.3%/5.0% | 9.3 (interpolated) | pass | 0.057 (unverified) | 0.04 |
| 119 | `cfg_419a` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf5, target=half, stop=atr0.25, exit=120m, side=short | 79/13/0/44 | 136 | 8.2% | 1.6% | 0.80 | -3.8% | 622 | 1.48 | 1.0% | 67.1 | 6/6 | 1.00 | 0.66 | 0.14 | 3 | 4.5% | 0.45 | 0.61 | 7.8% | 7.4% | 4.3% | 7.4%/5.6% | 9.8 (interpolated) | pass | 0.062 (unverified) | -0.20 |
| 120 | `cfg_ac7f` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=eod, side=both | 92/0/16/73 | 181 | 16.9% | 3.2% | 0.85 | -5.3% | 283 | 1.46 | 3.5% | 90.3 | 5/5 | 1.00 | 0.89 | -0.03 | 4 | 8.9% | 0.47 | 0.61 | 16.5% | 16.0% | 15.5% | 15.5%/11.8% | 13.2 (interpolated) | pass | 0.072 (unverified) | 0.09 |
| 121 | `cfg_109b` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=none, gap_loc=outside, entry=open, target=half, stop=ext, exit=120m, side=long | 47/6/0/136 | 189 | 10.5% | 2.0% | 0.82 | -5.0% | 209 | 1.51 | 0.5% | 95.6 | 5/5 | 1.00 | 0.72 | 0.10 | 3 | 4.9% | 0.50 | 0.83 | 9.7% | 9.1% | -0.3% | 9.6%/7.8% | 7.9 (interpolated) | pass | 0.049 (unverified) | -0.51 |
| 122 | `cfg_a122` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=any, entry=conf5, target=full, stop=ext, exit=120m, side=both | 102/34/0/190 | 326 | 15.5% | 2.9% | 0.78 | -4.3% | 229 | 1.31 | 2.3% | 164.0 | 6/6 | 1.00 | 0.59 | 0.19 | 4 | 6.9% | 0.55 | 0.77 | 14.3% | 12.5% | 12.3% | 13.5%/10.4% | 7.8 (interpolated) | pass | 0.043 (unverified) | 0.46 |
| 123 | `cfg_3b66` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=eod, side=short | 72/0/11/45 | 128 | 12.4% | 2.4% | 0.86 | -3.6% | 518 | 1.59 | 2.4% | 63.2 | 4/4 | 1.00 | 0.79 | 0.07 | 5 | 7.6% | 0.39 | 0.68 | 11.9% | 11.5% | 13.8% | 11.4%/8.7% | 13.7 (interpolated) | pass | 0.074 (unverified) | -0.26 |
| 124 | `cfg_9ed0` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=any, entry=open, target=half, stop=atr0.25, exit=120m, side=short | 321/79/0/207 | 607 | 19.6% | 3.6% | 0.81 | -5.7% | 302 | 1.20 | 4.8% | 301.5 | 4/4 | 1.00 | 0.74 | 0.07 | 4 | 8.6% | 0.52 | 0.44 | 16.5% | 13.8% | 6.2% | 16.6%/12.6% | 5.1 (interpolated) | pass | 0.069 (unverified) | -0.41 |
| 125 | `cfg_57dc` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=open, target=half, stop=ext, exit=eod, side=short | 79/0/0/196 | 275 | 5.7% | 1.1% | 0.78 | -2.4% | 561 | 1.39 | 0.4% | 137.6 | 3/3 | 1.00 | 0.70 | 0.08 | 4 | 3.6% | 0.37 | 0.72 | 4.7% | 3.8% | -0.1% | 5.2%/3.9% | 4.0 (interpolated) | pass | 0.042 (unverified) | -0.98 |
| 126 | `cfg_d265` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf5, target=full, stop=atr0.25, exit=eod, side=short | 77/0/12/59 | 148 | 11.3% | 2.2% | 0.77 | -2.4% | 480 | 1.46 | 2.4% | 73.4 | 4/4 | 1.00 | 0.75 | 0.02 | 3 | 6.6% | 0.39 | 0.73 | 10.7% | 10.2% | 7.3% | 10.0%/7.2% | 11.3 (interpolated) | pass | 0.044 (unverified) | -0.31 |
| 127 | `cfg_17a8` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=eod, side=short | 72/0/13/51 | 136 | 12.8% | 2.4% | 0.82 | -4.1% | 518 | 1.55 | 2.6% | 67.3 | 4/4 | 1.00 | 0.69 | 0.13 | 4 | 6.9% | 0.46 | 0.74 | 12.3% | 11.9% | 14.0% | 12.0%/9.1% | 12.8 (interpolated) | pass | 0.060 (unverified) | 0.02 |
| 128 | `cfg_a756` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf5, target=half, stop=atr0.25, exit=120m, side=short | 83/14/0/45 | 142 | 8.2% | 1.6% | 0.79 | -4.3% | 639 | 1.46 | 1.1% | 70.1 | 5/5 | 1.00 | 0.65 | 0.14 | 3 | 4.5% | 0.45 | 0.61 | 7.7% | 7.1% | 4.3% | 7.7%/5.9% | 9.2 (interpolated) | pass | 0.059 (unverified) | -0.17 |
| 129 | `cfg_19fb` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=none, gap_loc=outside, entry=open, target=full, stop=ext, exit=120m, side=short | 15/32/0/221 | 268 | 8.8% | 1.7% | 0.77 | -2.4% | 344 | 1.44 | 1.3% | 133.6 | 4/4 | 1.00 | 0.65 | 0.11 | 5 | 4.7% | 0.45 | 0.77 | 7.9% | 6.7% | 3.5% | 8.1%/5.7% | 5.8 (interpolated) | pass | 0.035 (unverified) | -0.41 |
| 130 | `cfg_d240` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=any, entry=conf5, target=half, stop=atr0.25, exit=120m, side=short | 122/18/0/61 | 201 | 10.4% | 2.0% | 0.85 | -2.8% | 304 | 1.40 | 1.4% | 99.3 | 6/6 | 1.00 | 0.74 | 0.11 | 4 | 5.0% | 0.50 | 0.54 | 9.6% | 8.7% | 6.2% | 9.1%/7.0% | 7.7 (interpolated) | pass | 0.076 (unverified) | -0.25 |
| 131 | `cfg_3a66` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=any, entry=conf15, target=half, stop=atr0.5, exit=60m, side=both | 212/111/0/10 | 333 | 12.5% | 2.4% | 0.92 | -3.1% | 214 | 1.39 | 1.6% | 165.4 | 4/4 | 0.75 | 0.66 | 0.26 | 4 | 5.4% | 0.57 | 0.45 | 11.0% | 10.2% | 12.8% | 11.2%/8.9% | 5.8 (interpolated) | pass | 0.117 (unverified) | -0.47 |
| 132 | `cfg_2938` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=inside, entry=open, target=full, stop=atr0.25, exit=60m, side=short | 43/64/0/45 | 152 | 11.6% | 2.2% | 0.86 | -2.5% | 425 | 1.49 | 1.3% | 74.6 | 4/4 | 0.50 | 0.15 | 0.71 | 4 | 5.1% | 0.56 | 0.62 | 10.5% | 10.0% | 7.9% | 10.6%/7.7% | 10.8 (interpolated) | pass | 0.073 (unverified) | 0.54 |
| 133 | `cfg_66bf` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=none, gap_loc=outside, entry=conf5, target=half, stop=ext, exit=120m, side=both | 120/13/0/140 | 273 | 11.4% | 2.2% | 0.77 | -2.9% | 545 | 1.31 | 1.3% | 137.0 | 6/6 | 1.00 | 0.73 | 0.04 | 4 | 5.3% | 0.50 | 0.65 | 9.9% | 8.6% | 7.4% | 9.8%/7.0% | 6.5 (interpolated) | pass | 0.049 (unverified) | -0.02 |
| 134 | `cfg_dc4d` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=atr0.5, exit=eod, side=short | 83/0/25/20 | 128 | 13.2% | 2.5% | 0.76 | -4.8% | 487 | 1.51 | 3.7% | 63.3 | 4/4 | 1.00 | 0.56 | 0.19 | 4 | 5.7% | 0.57 | 0.64 | 12.7% | 12.5% | 14.5% | 12.0%/9.3% | 14.3 (interpolated) | pass | 0.064 (unverified) | -0.37 |
| 135 | `cfg_759f` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=any, entry=conf15, target=half, stop=atr0.25, exit=120m, side=both | 251/36/0/110 | 397 | 14.7% | 2.8% | 0.83 | -4.3% | 413 | 1.28 | 2.4% | 197.4 | 5/5 | 0.80 | 0.55 | 0.28 | 5 | 8.9% | 0.37 | 0.51 | 13.4% | 12.4% | 18.0% | 13.6%/10.5% | 6.2 (interpolated) | pass | 0.076 (unverified) | -0.28 |
| 136 | `cfg_0b38` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf5, target=full, stop=atr0.25, exit=eod, side=short | 55/0/12/52 | 119 | 11.1% | 2.1% | 0.78 | -2.3% | 288 | 1.51 | 2.3% | 59.4 | 5/5 | 1.00 | 0.74 | 0.04 | 4 | 6.9% | 0.38 | 0.75 | 10.6% | 10.2% | 7.2% | 10.2%/7.8% | 13.7 (interpolated) | pass | 0.044 (unverified) | -0.32 |
| 137 | `cfg_b697` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=any, entry=conf15, target=half, stop=atr0.5, exit=120m, side=short | 83/34/0/10 | 127 | 9.8% | 1.9% | 0.95 | -4.1% | 451 | 1.65 | 1.4% | 63.4 | 5/5 | 1.00 | 0.57 | 0.37 | 4 | 5.3% | 0.45 | 0.53 | 9.3% | 8.7% | 10.9% | 8.5%/6.5% | 10.7 (interpolated) | pass | 0.121 (unverified) | -0.77 |
| 138 | `cfg_6af8` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=any, entry=conf15, target=half, stop=atr0.25, exit=120m, side=both | 183/26/0/70 | 279 | 12.2% | 2.3% | 0.89 | -3.0% | 318 | 1.36 | 1.7% | 138.5 | 6/6 | 0.83 | 0.58 | 0.30 | 4 | 7.0% | 0.40 | 0.51 | 11.0% | 10.2% | 17.0% | 11.2%/8.7% | 7.1 (interpolated) | pass | 0.096 (unverified) | -0.68 |
| 139 | `cfg_426c` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=brk15, target=half, stop=atr0.5, exit=120m, side=both | 93/36/0/6 | 135 | 6.4% | 1.3% | 0.80 | -1.7% | 485 | 1.55 | 1.2% | 68.8 | 4/4 | 1.00 | 0.53 | 0.27 | 4 | 2.2% | 0.64 | 0.60 | 5.8% | 5.2% | 5.5% | 5.4%/4.1% | 7.1 (interpolated) | pass | 0.081 (unverified) | -0.74 |
| 140 | `cfg_a3b6` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=half, stop=atr0.5, exit=120m, side=short | 80/35/0/8 | 123 | 8.3% | 1.6% | 0.86 | -3.7% | 421 | 1.61 | 1.3% | 60.9 | 5/5 | 1.00 | 0.48 | 0.38 | 4 | 3.8% | 0.54 | 0.58 | 7.7% | 7.2% | 9.3% | 7.2%/5.7% | 10.0 (interpolated) | pass | 0.092 (unverified) | -0.52 |
| 141 | `cfg_bd02` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=any, entry=conf15, target=half, stop=atr0.25, exit=120m, side=short | 150/31/0/57 | 238 | 10.1% | 1.9% | 0.82 | -3.8% | 506 | 1.37 | 1.6% | 118.2 | 5/5 | 1.00 | 0.72 | 0.09 | 5 | 6.8% | 0.32 | 0.59 | 9.4% | 8.7% | 10.1% | 9.1%/7.0% | 6.8 (interpolated) | pass | 0.071 (unverified) | 0.04 |
| 142 | `cfg_d036` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf5, target=none, stop=ext, exit=60m, side=both | 0/102/0/98 | 200 | 12.7% | 2.4% | 0.90 | -2.7% | 378 | 1.45 | 1.4% | 100.6 | 5/5 | 1.00 | 0.80 | 0.11 | 5 | 6.5% | 0.49 | 0.56 | 11.9% | 11.1% | 11.5% | 11.8%/9.6% | 10.0 (interpolated) | pass | 0.084 (unverified) | 0.54 |
| 143 | `cfg_5fb1` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=any, entry=conf5, target=half, stop=atr0.25, exit=120m, side=short | 160/19/0/67 | 246 | 10.0% | 1.9% | 0.77 | -3.4% | 322 | 1.34 | 1.5% | 121.8 | 5/5 | 1.00 | 0.72 | 0.05 | 4 | 3.8% | 0.59 | 0.57 | 8.6% | 7.7% | 6.0% | 9.0%/7.0% | 6.4 (interpolated) | pass | 0.058 (unverified) | -0.29 |
| 144 | `cfg_c51a` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf5, target=none, stop=ext, exit=eod, side=short | 0/0/38/82 | 120 | 17.2% | 3.2% | 0.85 | -3.9% | 406 | 1.83 | 3.8% | 60.0 | 5/5 | 1.00 | 0.69 | 0.16 | 4 | 9.2% | 0.46 | 0.90 | 16.0% | 13.9% | 14.1% | 13.4%/9.8% | 19.2 (interpolated) | pass | 0.038 (unverified) | -0.07 |
| 145 | `cfg_1d07` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=half, stop=atr0.25, exit=120m, side=both | 115/24/0/46 | 185 | 9.3% | 1.8% | 0.79 | -2.7% | 194 | 1.41 | 1.3% | 92.0 | 5/5 | 1.00 | 0.42 | 0.37 | 5 | 6.2% | 0.33 | 0.66 | 8.8% | 8.2% | 10.2% | 8.6%/6.6% | 8.0 (interpolated) | pass | 0.060 (unverified) | -0.38 |
| 146 | `cfg_88cb` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf5, target=none, stop=ext, exit=120m, side=both | 0/81/0/119 | 200 | 16.4% | 3.1% | 0.86 | -3.1% | 328 | 1.48 | 2.5% | 100.6 | 6/6 | 1.00 | 0.81 | 0.05 | 4 | 6.8% | 0.58 | 0.68 | 15.2% | 14.0% | 12.9% | 14.4%/10.4% | 12.4 (interpolated) | pass | 0.066 (unverified) | 0.71 |
| 147 | `cfg_4a3c` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=brk15, target=half, stop=atr0.5, exit=120m, side=both | 90/36/0/6 | 132 | 6.1% | 1.2% | 0.77 | -1.8% | 524 | 1.52 | 1.2% | 67.0 | 5/5 | 1.00 | 0.63 | 0.14 | 4 | 2.0% | 0.66 | 0.63 | 5.6% | 5.0% | 5.4% | 5.6%/4.6% | 7.1 (interpolated) | pass | 0.069 (unverified) | -0.76 |
| 148 | `cfg_f481` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=none, gap_loc=outside, entry=open, target=full, stop=ext, exit=eod, side=short | 26/0/12/230 | 268 | 10.3% | 2.0% | 0.75 | -2.5% | 344 | 1.48 | 2.6% | 133.4 | 3/3 | 1.00 | 0.69 | 0.07 | 5 | 4.1% | 0.58 | 0.83 | 9.1% | 8.2% | 5.3% | 9.6%/7.2% | 6.4 (interpolated) | pass | 0.030 (unverified) | -0.63 |
| 149 | `cfg_59b4` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=conf5, target=none, stop=ext, exit=60m, side=both | 0/71/0/58 | 129 | 8.4% | 1.6% | 0.80 | -1.8% | 336 | 1.49 | 1.0% | 65.7 | 4/4 | 1.00 | 0.81 | -0.02 | 5 | 5.4% | 0.34 | 0.67 | 8.0% | 7.5% | 6.5% | 7.8%/5.5% | 9.3 (interpolated) | pass | 0.051 (unverified) | 0.78 |
| 150 | `cfg_369c` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=none, stop=atr0.25, exit=120m, side=both | 0/147/0/86 | 233 | 15.2% | 2.9% | 0.76 | -3.0% | 214 | 1.35 | 3.8% | 115.4 | 5/5 | 1.00 | 0.60 | 0.15 | 5 | 8.1% | 0.47 | 0.73 | 14.2% | 13.7% | 15.1% | 13.7%/10.3% | 10.3 (interpolated) | pass | 0.046 (unverified) | 0.37 |
| 151 | `cfg_4e38` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=none, gap_loc=inside, entry=open, target=full, stop=atr0.25, exit=60m, side=short | 43/64/0/46 | 153 | 11.2% | 2.1% | 0.82 | -2.6% | 425 | 1.46 | 1.3% | 75.5 | 4/4 | 0.50 | 0.13 | 0.70 | 4 | 4.7% | 0.58 | 0.64 | 10.1% | 9.6% | 7.3% | 9.6%/7.0% | 10.4 (interpolated) | pass | 0.063 (unverified) | 0.50 |
| 152 | `cfg_244c` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf15, target=half, stop=atr0.25, exit=120m, side=both | 110/23/0/46 | 179 | 9.1% | 1.7% | 0.77 | -2.7% | 269 | 1.41 | 1.3% | 89.2 | 6/6 | 1.00 | 0.43 | 0.35 | 5 | 6.0% | 0.33 | 0.68 | 8.4% | 7.7% | 9.8% | 8.3%/6.2% | 7.9 (interpolated) | pass | 0.055 (unverified) | -0.40 |
| 153 | `cfg_4a40` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=none, gap_loc=any, entry=open, target=half, stop=atr0.25, exit=60m, side=short | 180/143/0/138 | 461 | 14.8% | 2.8% | 0.76 | -2.9% | 314 | 1.21 | 3.0% | 228.4 | 4/4 | 1.00 | 0.59 | 0.17 | 4 | 6.6% | 0.55 | 0.44 | 13.2% | 11.7% | 5.4% | 13.6%/9.9% | 5.4 (interpolated) | pass | 0.054 (unverified) | -0.53 |
| 154 | `cfg_0d69` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=any, entry=brk15, target=half, stop=atr0.5, exit=120m, side=short | 98/29/0/3 | 130 | 6.6% | 1.3% | 0.82 | -2.0% | 345 | 1.61 | 1.0% | 66.5 | 4/4 | 0.75 | 0.21 | 0.62 | 4 | 2.8% | 0.58 | 0.56 | 6.1% | 5.6% | 5.7% | 5.9%/4.5% | 7.2 (interpolated) | pass | 0.091 (unverified) | -0.36 |
| 155 | `cfg_47a9` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=any, entry=conf15, target=half, stop=atr0.5, exit=60m, side=both | 166/103/0/10 | 279 | 10.8% | 2.1% | 0.82 | -3.5% | 710 | 1.37 | 1.5% | 139.0 | 5/5 | 0.80 | 0.60 | 0.23 | 3 | 3.8% | 0.64 | 0.53 | 10.0% | 8.6% | 12.2% | 9.8%/6.8% | 6.1 (interpolated) | pass | 0.079 (unverified) | -0.65 |
| 156 | `cfg_b7e2` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=any, entry=conf15, target=half, stop=atr0.5, exit=60m, side=long | 87/32/0/5 | 124 | 7.5% | 1.5% | 0.80 | -2.6% | 378 | 1.59 | 0.5% | 62.1 | 4/4 | 0.75 | 0.36 | 0.45 | 4 | 4.2% | 0.45 | 0.60 | 6.9% | 6.5% | 9.4% | 6.7%/5.2% | 9.7 (interpolated) | pass | 0.081 (unverified) | -0.54 |
| 157 | `cfg_dd44` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=none, gap_loc=any, entry=conf15, target=half, stop=atr0.25, exit=120m, side=both | 203/34/0/106 | 343 | 13.3% | 2.5% | 0.78 | -4.8% | 413 | 1.27 | 2.2% | 170.0 | 6/6 | 0.83 | 0.47 | 0.31 | 5 | 7.7% | 0.42 | 0.57 | 12.0% | 10.1% | 16.6% | 12.0%/9.1% | 6.0 (interpolated) | pass | 0.057 (unverified) | -0.34 |
| 158 | `cfg_38d4` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=any, entry=conf5, target=half, stop=ext, exit=60m, side=long | 75/9/0/44 | 128 | 5.9% | 1.1% | 0.77 | -1.4% | 234 | 1.50 | 0.3% | 64.7 | 5/5 | 1.00 | 0.65 | 0.12 | 5 | 3.1% | 0.47 | 0.70 | 5.4% | 4.9% | 3.9% | 5.4%/3.9% | 7.6 (interpolated) | pass | 0.051 (unverified) | -0.01 |
| 159 | `cfg_579a` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=any, entry=brk15, target=half, stop=ext, exit=120m, side=short | 96/14/0/20 | 130 | 5.8% | 1.1% | 0.77 | -1.8% | 276 | 1.52 | 0.8% | 66.4 | 4/4 | 0.75 | 0.41 | 0.36 | 4 | 3.3% | 0.43 | 0.64 | 5.3% | 4.8% | 4.4% | 5.5%/4.0% | 6.8 (interpolated) | pass | 0.072 (unverified) | -0.23 |
| 160 | `cfg_e0c9` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=none, gap_loc=any, entry=open, target=half, stop=atr0.5, exit=eod, side=long | 119/0/25/68 | 212 | 23.3% | 4.3% | 0.75 | -9.9% | 208 | 1.30 | 4.7% | 107.1 | 3/3 | 1.00 | 0.51 | 0.24 | 3 | 2.8% | 0.91 | 0.73 | 22.1% | 21.4% | 4.7% | 19.5%/13.0% | 14.7 (interpolated) | pass | 0.054 (unverified) | -1.19 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 8.4% / 2.58 / 86 | 2.3% / 1.14 / 101 | 4.4% / 1.44 / 93 | 0.7% / 0.40 / 83 | 4.0% / 1.13 / 77 |
| 2 | 9.5% / 2.51 / 90 | 4.0% / 1.33 / 109 | 5.6% / 1.45 / 104 | 1.8% / 0.71 / 89 | 3.1% / 0.74 / 83 |
| 3 | 7.6% / 2.32 / 90 | 3.1% / 1.32 / 109 | 5.0% / 1.42 / 104 | 0.3% / 0.14 / 89 | 5.5% / 1.34 / 83 |
| 4 | 6.0% / 2.56 / 85 | 2.1% / 1.20 / 99 | 6.6% / 2.22 / 91 | 0.9% / 0.59 / 81 | -0.5% / -0.24 / 75 |
| 5 | 8.4% / 2.31 / 70 | 4.3% / 1.41 / 97 | 6.5% / 1.72 / 91 | 1.0% / 0.45 / 70 | 3.2% / 0.78 / 70 |
| 6 | 10.4% / 2.76 / 86 | 2.9% / 1.09 / 101 | 4.0% / 1.22 / 93 | 1.3% / 0.61 / 83 | 1.7% / 0.51 / 77 |
| 7 | 5.2% / 2.17 / 89 | 2.6% / 1.29 / 107 | 7.8% / 2.33 / 102 | 0.9% / 0.50 / 87 | -0.4% / -0.13 / 81 |
| 8 | 4.0% / 1.84 / 89 | 2.2% / 1.18 / 107 | 6.8% / 2.22 / 102 | 1.0% / 0.54 / 87 | 0.8% / 0.33 / 81 |
| 9 | 9.3% / 2.55 / 66 | 3.1% / 1.16 / 89 | 4.9% / 1.50 / 80 | 0.6% / 0.30 / 64 | 1.5% / 0.47 / 64 |
| 10 | 6.4% / 2.59 / 85 | 2.0% / 1.19 / 99 | 6.6% / 2.22 / 91 | 0.9% / 0.56 / 81 | -0.8% / -0.36 / 75 |
| 11 | 7.5% / 2.18 / 93 | 1.6% / 0.78 / 110 | 8.6% / 2.18 / 106 | 3.4% / 1.30 / 94 | -0.5% / -0.12 / 92 |
| 12 | 7.3% / 2.13 / 95 | 1.8% / 0.85 / 115 | 8.1% / 2.01 / 109 | 3.6% / 1.36 / 97 | -0.7% / -0.18 / 92 |
| 13 | 1.7% / 0.78 / 41 | 1.5% / 0.89 / 45 | 3.2% / 1.09 / 50 | 1.7% / 1.07 / 29 | 6.8% / 2.27 / 33 |
| 14 | 2.8% / 1.20 / 29 | 3.2% / 1.42 / 30 | 1.6% / 0.61 / 34 | 1.8% / 1.19 / 17 | 7.2% / 1.64 / 19 |
| 15 | 1.9% / 0.75 / 41 | 2.4% / 1.02 / 45 | 2.3% / 0.75 / 50 | 2.3% / 1.28 / 29 | 9.8% / 2.02 / 33 |
| 16 | 6.2% / 2.18 / 46 | 2.5% / 1.36 / 57 | 2.0% / 0.88 / 52 | -0.5% / -0.38 / 41 | 3.1% / 1.00 / 40 |
| 17 | 1.5% / 0.72 / 51 | 1.6% / 0.92 / 52 | 3.0% / 1.01 / 57 | 2.3% / 1.31 / 41 | 6.5% / 2.05 / 42 |
| 18 | 8.0% / 2.18 / 70 | 3.2% / 1.09 / 97 | 8.0% / 1.82 / 91 | 1.6% / 0.61 / 70 | 1.2% / 0.30 / 70 |
| 19 | 2.1% / 1.06 / 29 | 2.0% / 1.31 / 30 | 2.4% / 0.91 / 34 | 1.1% / 0.99 / 17 | 4.8% / 1.87 / 19 |
| 20 | 5.4% / 1.88 / 50 | 3.2% / 1.50 / 65 | 2.8% / 0.95 / 63 | -0.9% / -0.61 / 47 | 4.5% / 1.25 / 46 |
| 21 | 3.8% / 1.95 / 43 | 0.3% / 0.20 / 34 | 4.9% / 2.09 / 30 | 1.4% / 0.91 / 29 | 0.5% / 0.25 / 45 |
| 22 | 1.3% / 0.92 / 15 | 1.3% / 0.83 / 35 | 3.3% / 1.27 / 36 | 1.7% / 1.17 / 19 | 3.8% / 1.46 / 14 |
| 23 | 1.5% / 0.82 / 15 | 1.2% / 0.75 / 35 | 5.5% / 1.51 / 36 | 1.7% / 1.12 / 19 | 4.4% / 1.60 / 14 |
| 24 | 7.8% / 2.28 / 50 | 3.2% / 1.20 / 65 | 2.9% / 0.94 / 63 | 2.2% / 0.86 / 47 | -0.7% / -0.20 / 46 |
| 25 | 4.4% / 2.37 / 41 | 0.2% / 0.19 / 28 | 3.5% / 2.00 / 22 | 1.3% / 1.08 / 23 | -0.3% / -0.16 / 42 |
| 26 | 3.7% / 2.33 / 33 | -0.3% / -0.31 / 19 | 1.9% / 1.17 / 30 | 0.4% / 0.25 / 36 | 2.9% / 1.55 / 30 |
| 27 | 4.4% / 2.37 / 41 | 0.2% / 0.19 / 28 | 3.7% / 1.83 / 22 | 1.4% / 1.09 / 23 | -0.8% / -0.45 / 42 |
| 28 | 2.7% / 1.40 / 32 | 2.7% / 1.49 / 66 | 2.4% / 0.97 / 65 | 0.1% / 0.07 / 43 | 2.3% / 0.98 / 30 |
| 29 | 2.8% / 1.47 / 30 | 2.1% / 1.23 / 64 | 2.6% / 1.05 / 62 | 0.0% / 0.03 / 43 | 2.6% / 1.11 / 27 |
| 30 | 2.8% / 1.59 / 34 | -0.3% / -0.31 / 19 | 3.3% / 1.54 / 31 | 0.4% / 0.25 / 36 | 2.9% / 1.55 / 30 |
| 31 | 7.8% / 2.03 / 90 | 2.7% / 0.93 / 109 | 7.7% / 1.66 / 105 | 1.5% / 0.52 / 90 | -0.8% / -0.16 / 84 |
| 32 | 16.5% / 2.11 / 70 | 2.8% / 0.81 / 97 | 3.7% / 0.72 / 91 | 4.0% / 1.19 / 70 | 3.4% / 0.55 / 70 |
| 33 | 3.8% / 1.95 / 43 | 0.5% / 0.31 / 34 | 4.8% / 1.89 / 30 | 1.5% / 0.93 / 29 | 0.0% / 0.02 / 45 |
| 34 | 2.6% / 0.89 / 51 | 2.4% / 0.99 / 52 | 1.9% / 0.50 / 57 | 4.0% / 1.65 / 41 | 7.4% / 1.56 / 42 |
| 35 | 16.9% / 2.10 / 90 | 2.8% / 0.82 / 109 | 3.5% / 0.66 / 105 | 3.3% / 0.92 / 90 | 1.2% / 0.22 / 84 |
| 36 | 6.4% / 1.95 / 70 | 2.7% / 1.22 / 97 | 5.5% / 1.55 / 91 | -0.9% / -0.49 / 70 | 3.9% / 0.96 / 70 |
| 37 | 2.7% / 1.05 / 38 | 2.9% / 1.23 / 45 | 0.8% / 0.26 / 50 | 3.3% / 1.50 / 38 | 6.6% / 1.43 / 37 |
| 38 | 2.5% / 1.45 / 43 | 1.7% / 1.07 / 65 | 4.2% / 1.58 / 67 | 0.9% / 0.65 / 53 | 0.7% / 0.40 / 40 |
| 39 | 2.2% / 1.27 / 48 | 1.7% / 1.08 / 77 | 4.4% / 1.62 / 76 | 0.7% / 0.51 / 63 | 0.6% / 0.38 / 42 |
| 40 | 2.7% / 0.93 / 41 | 2.3% / 0.97 / 45 | 2.3% / 0.60 / 50 | 3.2% / 1.45 / 29 | 8.0% / 1.71 / 33 |
| 41 | 6.1% / 1.88 / 93 | 1.4% / 0.70 / 110 | 5.2% / 1.56 / 106 | 2.5% / 1.13 / 94 | 1.1% / 0.34 / 92 |
| 42 | 6.9% / 2.52 / 70 | -0.7% / -0.36 / 56 | 6.1% / 1.67 / 70 | -0.7% / -0.22 / 74 | 7.0% / 1.71 / 63 |
| 43 | 6.0% / 1.83 / 95 | 1.5% / 0.78 / 115 | 4.6% / 1.34 / 109 | 2.7% / 1.20 / 97 | 1.1% / 0.34 / 92 |
| 44 | 8.6% / 2.53 / 46 | 2.5% / 1.06 / 57 | 1.1% / 0.45 / 52 | 1.8% / 0.81 / 41 | -2.4% / -1.10 / 40 |
| 45 | 14.4% / 2.13 / 50 | 3.9% / 1.14 / 65 | -1.0% / -0.23 / 63 | 3.9% / 1.21 / 47 | 2.2% / 0.37 / 46 |
| 46 | 7.2% / 2.21 / 66 | 2.1% / 1.08 / 89 | 4.7% / 1.53 / 80 | -0.5% / -0.30 / 64 | 1.6% / 0.50 / 64 |
| 47 | 3.9% / 1.70 / 40 | -1.2% / -0.75 / 38 | 2.9% / 0.95 / 48 | 0.9% / 0.41 / 53 | 6.0% / 3.33 / 30 |
| 48 | 0.3% / 0.22 / 36 | -0.0% / -0.02 / 38 | 2.8% / 1.62 / 25 | 1.8% / 3.10 / 31 | 2.0% / 1.52 / 25 |
| 49 | 2.5% / 1.50 / 31 | -0.4% / -0.42 / 20 | 1.0% / 0.46 / 30 | 2.7% / 1.55 / 45 | 4.1% / 1.52 / 26 |
| 50 | 5.9% / 2.16 / 43 | 0.7% / 0.42 / 34 | 1.9% / 0.85 / 31 | -0.1% / -0.06 / 30 | 2.1% / 0.72 / 47 |
| 51 | 6.6% / 0.98 / 61 | 2.7% / 0.78 / 61 | 2.0% / 0.35 / 68 | 2.0% / 0.56 / 52 | 18.0% / 1.79 / 55 |
| 52 | 2.8% / 1.27 / 24 | 2.7% / 1.34 / 26 | 3.0% / 1.03 / 32 | 1.8% / 0.94 / 19 | 3.8% / 0.90 / 21 |
| 53 | 6.8% / 1.01 / 60 | 2.9% / 0.85 / 57 | 2.2% / 0.39 / 66 | 1.5% / 0.44 / 50 | 17.8% / 1.78 / 55 |
| 54 | 3.2% / 1.60 / 32 | 1.7% / 1.06 / 66 | 4.2% / 1.28 / 65 | 0.4% / 0.24 / 43 | 0.9% / 0.39 / 30 |
| 55 | 3.7% / 2.10 / 33 | -0.2% / -0.13 / 19 | 2.4% / 1.07 / 30 | 0.5% / 0.29 / 36 | 2.4% / 1.13 / 30 |
| 56 | 5.7% / 2.15 / 36 | 0.7% / 0.47 / 25 | 1.8% / 1.26 / 18 | -0.3% / -0.27 / 21 | 1.3% / 0.56 / 37 |
| 57 | 4.9% / 1.85 / 38 | 0.7% / 0.43 / 31 | 2.3% / 1.07 / 26 | -0.6% / -0.55 / 27 | 2.7% / 0.91 / 40 |
| 58 | 3.3% / 1.67 / 30 | 1.5% / 0.97 / 64 | 4.3% / 1.34 / 62 | 0.4% / 0.24 / 43 | 1.2% / 0.51 / 27 |
| 59 | 10.4% / 1.69 / 30 | 2.7% / 0.94 / 21 | 1.7% / 0.48 / 23 | 3.0% / 1.14 / 21 | 2.3% / 0.41 / 28 |
| 60 | -0.6% / -0.39 / 41 | 0.8% / 0.63 / 49 | 4.0% / 1.57 / 45 | 1.4% / 1.05 / 34 | 3.8% / 1.55 / 32 |
| 61 | 6.6% / 2.44 / 41 | 0.6% / 0.45 / 28 | 1.2% / 0.79 / 23 | 0.3% / 0.26 / 24 | 0.8% / 0.35 / 44 |
| 62 | 6.7% / 2.11 / 43 | 1.5% / 0.64 / 34 | 2.9% / 1.10 / 31 | 1.3% / 0.67 / 30 | 0.3% / 0.12 / 47 |
| 63 | 5.7% / 1.91 / 30 | 1.4% / 0.63 / 21 | 3.7% / 1.41 / 23 | 1.2% / 0.63 / 21 | 0.0% / 0.03 / 28 |
| 64 | 0.3% / 0.12 / 54 | 1.1% / 0.57 / 58 | 2.3% / 0.70 / 63 | 1.9% / 1.07 / 43 | 6.2% / 1.73 / 48 |
| 65 | 2.0% / 1.06 / 15 | 1.4% / 0.86 / 34 | 2.1% / 0.62 / 36 | 1.1% / 0.82 / 26 | 3.5% / 1.32 / 17 |
| 66 | 1.6% / 0.91 / 15 | 0.8% / 0.44 / 34 | 0.5% / 0.15 / 36 | 1.5% / 0.76 / 26 | 6.2% / 2.44 / 17 |
| 67 | 2.7% / 1.44 / 31 | -0.8% / -0.71 / 20 | 1.4% / 0.57 / 30 | 1.5% / 0.80 / 45 | 4.7% / 1.70 / 26 |
| 68 | 2.8% / 1.33 / 20 | 2.9% / 1.67 / 44 | 0.8% / 0.34 / 40 | -0.1% / -0.07 / 26 | 1.9% / 0.88 / 18 |
| 69 | 2.1% / 1.23 / 20 | 3.1% / 1.78 / 44 | -0.1% / -0.06 / 40 | -0.1% / -0.04 / 26 | 2.0% / 0.88 / 18 |
| 70 | 4.0% / 1.77 / 34 | -1.3% / -0.84 / 34 | 2.1% / 0.70 / 40 | 0.4% / 0.21 / 45 | 5.7% / 3.20 / 27 |
| 71 | 17.8% / 2.21 / 86 | 1.8% / 0.58 / 101 | 0.3% / 0.08 / 94 | 2.7% / 0.86 / 84 | -3.0% / -0.75 / 78 |
| 72 | 17.4% / 2.22 / 66 | 1.8% / 0.58 / 89 | 0.4% / 0.13 / 80 | 3.4% / 1.13 / 64 | -0.5% / -0.11 / 64 |
| 73 | 0.4% / 0.28 / 18 | 1.2% / 0.61 / 38 | 0.8% / 0.37 / 26 | 2.2% / 2.27 / 15 | 3.4% / 1.58 / 15 |
| 74 | 1.2% / 0.46 / 41 | 3.0% / 1.20 / 51 | -1.2% / -0.33 / 58 | 4.0% / 1.58 / 42 | 8.3% / 1.55 / 42 |
| 75 | 4.3% / 1.38 / 38 | 3.2% / 1.26 / 45 | -1.5% / -0.30 / 50 | 4.6% / 1.85 / 38 | 7.3% / 1.41 / 37 |
| 76 | 2.0% / 1.27 / 34 | 0.1% / 0.18 / 19 | 1.9% / 0.90 / 31 | 0.8% / 0.61 / 36 | 1.9% / 1.09 / 30 |
| 77 | 1.6% / 0.66 / 36 | 1.6% / 0.66 / 44 | -0.6% / -0.22 / 36 | 2.9% / 2.07 / 24 | 5.9% / 1.58 / 29 |
| 78 | 4.0% / 2.57 / 26 | -0.5% / -0.39 / 13 | 0.5% / 0.24 / 14 | 0.3% / 0.19 / 25 | 2.7% / 1.48 / 22 |
| 79 | 8.5% / 1.66 / 91 | 3.3% / 0.76 / 110 | 6.1% / 1.08 / 104 | -1.0% / -0.24 / 89 | 4.7% / 0.67 / 83 |
| 80 | 9.3% / 1.84 / 87 | 1.1% / 0.28 / 102 | 8.1% / 1.54 / 93 | -0.7% / -0.18 / 83 | 2.2% / 0.36 / 77 |
| 81 | 0.6% / 0.36 / 38 | 1.2% / 0.83 / 45 | 1.9% / 0.68 / 50 | 0.9% / 0.54 / 38 | 4.7% / 1.56 / 37 |
| 82 | 0.0% / 0.03 / 38 | 1.1% / 0.68 / 45 | 1.6% / 0.51 / 50 | 2.3% / 1.23 / 38 | 5.7% / 1.73 / 37 |
| 83 | -0.2% / -0.09 / 41 | 0.9% / 0.71 / 49 | 3.8% / 1.49 / 45 | 1.3% / 1.01 / 34 | 4.2% / 1.62 / 32 |
| 84 | 0.4% / 0.17 / 44 | 1.0% / 0.53 / 51 | 2.5% / 0.79 / 56 | 1.2% / 0.73 / 31 | 6.7% / 1.94 / 39 |
| 85 | 1.3% / 0.59 / 29 | 0.5% / 0.29 / 30 | 2.2% / 0.68 / 34 | 2.3% / 1.37 / 17 | 4.1% / 1.36 / 19 |
| 86 | 2.2% / 1.15 / 13 | 0.9% / 0.56 / 30 | 2.2% / 0.63 / 34 | 1.0% / 0.79 / 18 | 3.4% / 1.27 / 16 |
| 87 | 4.8% / 1.87 / 70 | -0.3% / -0.20 / 56 | 5.1% / 1.47 / 70 | 1.2% / 0.55 / 74 | 2.7% / 0.78 / 63 |
| 88 | -1.0% / -0.52 / 33 | -0.1% / -0.08 / 42 | 5.5% / 1.36 / 48 | 2.3% / 1.30 / 34 | 5.2% / 1.40 / 26 |
| 89 | 1.5% / 0.93 / 15 | 1.7% / 1.05 / 34 | -0.3% / -0.08 / 36 | 2.7% / 1.60 / 26 | 3.7% / 1.42 / 17 |
| 90 | 0.9% / 0.36 / 38 | 2.8% / 1.23 / 45 | 1.3% / 0.42 / 50 | 1.5% / 0.77 / 38 | 5.8% / 1.25 / 37 |
| 91 | 2.8% / 0.90 / 38 | 2.2% / 0.96 / 45 | 0.4% / 0.13 / 50 | 2.5% / 1.11 / 38 | 5.7% / 1.19 / 37 |
| 92 | 0.1% / 0.05 / 30 | -0.2% / -0.14 / 36 | 2.5% / 1.47 / 20 | 1.6% / 2.75 / 23 | 1.8% / 1.36 / 22 |
| 93 | 2.8% / 0.78 / 81 | -1.4% / -0.43 / 98 | 9.6% / 1.71 / 106 | -0.3% / -0.06 / 108 | 8.4% / 1.64 / 68 |
| 94 | 3.2% / 1.80 / 27 | -0.5% / -0.39 / 13 | 1.8% / 0.72 / 15 | 0.1% / 0.07 / 25 | 2.7% / 1.48 / 22 |
| 95 | -0.1% / -0.03 / 24 | 0.4% / 0.31 / 35 | 4.0% / 1.34 / 39 | 1.6% / 1.32 / 26 | 1.8% / 0.89 / 22 |
| 96 | 2.3% / 1.09 / 58 | -0.6% / -0.38 / 43 | 3.6% / 1.32 / 60 | 3.1% / 1.49 / 75 | 1.6% / 0.50 / 54 |
| 97 | -0.3% / -0.18 / 27 | 0.4% / 0.29 / 44 | 4.3% / 1.39 / 45 | 1.5% / 1.17 / 32 | 1.9% / 0.92 / 23 |
| 98 | -0.5% / -0.38 / 24 | -0.3% / -0.32 / 37 | 3.0% / 1.25 / 33 | 1.7% / 1.39 / 30 | 2.5% / 1.48 / 18 |
| 99 | 0.4% / 0.19 / 29 | 0.9% / 0.52 / 30 | 2.1% / 0.69 / 34 | 2.0% / 1.28 / 17 | 4.0% / 1.49 / 19 |
| 100 | 3.8% / 2.43 / 26 | -0.6% / -0.62 / 13 | 0.0% / 0.04 / 14 | 0.2% / 0.13 / 25 | 2.5% / 1.39 / 22 |
| 101 | 1.9% / 0.83 / 37 | -0.3% / -0.15 / 49 | 7.3% / 1.77 / 59 | 2.0% / 1.02 / 50 | 1.2% / 0.40 / 36 |
| 102 | 6.8% / 2.49 / 62 | -1.0% / -0.53 / 49 | 4.3% / 1.25 / 53 | -1.3% / -0.43 / 60 | 5.9% / 1.47 / 55 |
| 103 | -0.3% / -0.21 / 21 | -0.4% / -0.39 / 28 | 2.7% / 1.19 / 27 | 1.9% / 1.59 / 24 | 2.4% / 1.43 / 17 |
| 104 | 0.2% / 0.09 / 26 | 0.1% / 0.04 / 41 | 4.9% / 1.34 / 45 | 2.8% / 1.62 / 30 | 2.3% / 0.97 / 23 |
| 105 | 5.3% / 1.80 / 45 | 0.0% / 0.03 / 35 | 3.5% / 1.38 / 32 | 2.8% / 1.20 / 32 | -1.0% / -0.33 / 50 |
| 106 | -0.2% / -0.06 / 38 | 2.8% / 1.11 / 48 | -0.4% / -0.09 / 41 | 1.8% / 0.91 / 29 | 7.4% / 1.90 / 31 |
| 107 | 2.3% / 0.97 / 58 | -0.4% / -0.27 / 43 | 4.5% / 1.50 / 60 | 2.0% / 0.91 / 75 | 2.4% / 0.72 / 54 |
| 108 | 7.6% / 1.56 / 45 | 0.5% / 0.30 / 73 | 1.8% / 0.47 / 71 | 1.5% / 0.59 / 60 | 1.3% / 0.48 / 33 |
| 109 | 3.5% / 1.39 / 44 | -0.1% / -0.07 / 45 | 1.0% / 0.27 / 58 | 0.7% / 0.31 / 55 | 6.0% / 2.04 / 36 |
| 110 | 1.4% / 0.60 / 27 | 2.9% / 1.28 / 32 | 0.7% / 0.24 / 40 | 2.3% / 0.96 / 23 | 5.5% / 1.11 / 26 |
| 111 | 1.0% / 0.62 / 16 | 2.0% / 1.15 / 36 | -1.1% / -0.32 / 38 | 2.7% / 1.60 / 26 | 4.1% / 1.39 / 20 |
| 112 | 5.6% / 1.47 / 119 | 6.7% / 1.63 / 142 | 6.9% / 1.32 / 145 | 1.7% / 0.47 / 130 | -3.1% / -0.68 / 119 |
| 113 | -1.6% / -0.59 / 58 | 0.1% / 0.09 / 58 | 5.4% / 1.57 / 62 | 3.1% / 1.49 / 48 | 3.8% / 1.01 / 53 |
| 114 | 1.1% / 0.64 / 13 | 0.3% / 0.15 / 30 | 0.3% / 0.10 / 34 | 1.3% / 0.70 / 18 | 6.1% / 2.38 / 16 |
| 115 | 6.8% / 1.52 / 32 | 0.5% / 0.33 / 66 | 2.3% / 0.59 / 65 | 1.4% / 0.64 / 43 | 1.5% / 0.57 / 30 |
| 116 | 1.8% / 1.22 / 15 | 0.7% / 0.48 / 35 | 2.5% / 0.74 / 37 | 1.4% / 0.73 / 19 | 3.2% / 0.99 / 14 |
| 117 | 1.6% / 0.68 / 35 | 3.2% / 1.29 / 42 | 4.4% / 0.99 / 47 | -0.3% / -0.16 / 34 | 5.1% / 1.01 / 30 |
| 118 | 0.4% / 0.28 / 18 | 0.5% / 0.30 / 36 | 0.9% / 0.39 / 26 | 2.2% / 2.27 / 15 | 2.9% / 1.38 / 14 |
| 119 | -0.2% / -0.12 / 23 | -1.2% / -0.80 / 34 | 3.1% / 1.10 / 33 | 2.9% / 1.77 / 28 | 3.5% / 1.85 / 18 |
| 120 | 4.0% / 1.32 / 33 | 2.4% / 0.95 / 39 | -2.2% / -0.44 / 46 | 4.6% / 1.89 / 29 | 7.3% / 1.42 / 34 |
| 121 | 5.3% / 1.80 / 45 | -0.1% / -0.05 / 33 | 3.1% / 1.22 / 30 | 2.9% / 1.23 / 31 | -1.0% / -0.33 / 50 |
| 122 | -0.6% / -0.19 / 62 | 2.2% / 0.84 / 72 | 5.1% / 1.11 / 74 | 0.2% / 0.09 / 60 | 8.0% / 1.41 / 58 |
| 123 | 2.5% / 1.16 / 15 | 1.4% / 0.80 / 34 | 0.6% / 0.17 / 36 | 2.8% / 1.51 / 26 | 4.5% / 1.49 / 17 |
| 124 | 2.6% / 0.67 / 110 | -1.3% / -0.36 / 124 | 10.1% / 1.65 / 137 | 0.6% / 0.18 / 140 | 6.6% / 1.21 / 96 |
| 125 | 2.0% / 1.21 / 44 | 1.9% / 1.53 / 71 | 2.0% / 1.10 / 69 | -0.5% / -0.57 / 58 | 0.1% / 0.09 / 33 |
| 126 | -0.2% / -0.05 / 22 | -0.1% / -0.02 / 40 | 4.4% / 1.05 / 41 | 3.2% / 1.59 / 28 | 3.5% / 1.18 / 17 |
| 127 | 2.1% / 0.93 / 16 | 1.7% / 0.93 / 36 | -0.2% / -0.02 / 38 | 3.1% / 1.68 / 26 | 5.6% / 1.46 / 20 |
| 128 | -0.2% / -0.07 / 24 | -1.7% / -1.07 / 37 | 3.2% / 1.13 / 33 | 3.1% / 1.88 / 30 | 3.6% / 1.85 / 18 |
| 129 | 4.0% / 1.56 / 43 | 0.6% / 0.43 / 65 | 1.7% / 0.64 / 67 | 1.1% / 0.62 / 53 | 1.2% / 0.49 / 40 |
| 130 | 2.0% / 0.91 / 33 | -1.5% / -0.96 / 42 | 5.2% / 1.54 / 47 | 1.9% / 1.01 / 48 | 2.6% / 1.01 / 31 |
| 131 | 2.5% / 1.08 / 70 | -0.1% / -0.03 / 56 | 0.9% / 0.29 / 70 | 2.0% / 0.84 / 74 | 6.7% / 1.99 / 63 |
| 132 | 2.4% / 1.17 / 31 | -0.3% / -0.22 / 20 | 1.6% / 0.51 / 30 | 1.3% / 0.63 / 45 | 6.2% / 1.65 / 26 |
| 133 | -1.7% / -0.63 / 57 | 0.4% / 0.23 / 55 | 5.7% / 1.58 / 62 | 2.8% / 1.35 / 46 | 3.8% / 1.01 / 53 |
| 134 | 3.1% / 1.27 / 15 | 1.5% / 0.64 / 34 | -0.1% / 0.01 / 36 | 1.1% / 0.48 / 26 | 7.1% / 2.11 / 17 |
| 135 | 3.2% / 1.13 / 78 | 0.4% / 0.21 / 67 | 5.3% / 1.25 / 91 | 0.8% / 0.33 / 84 | 4.3% / 0.94 / 77 |
| 136 | 0.6% / 0.28 / 15 | -0.1% / -0.05 / 35 | 3.5% / 0.85 / 36 | 2.8% / 1.48 / 19 | 3.9% / 1.33 / 14 |
| 137 | 3.6% / 1.65 / 26 | -1.8% / -1.17 / 27 | 2.7% / 0.98 / 29 | 0.8% / 0.54 / 26 | 4.2% / 2.48 / 19 |
| 138 | 4.9% / 1.93 / 62 | -0.4% / -0.23 / 49 | 3.0% / 0.91 / 53 | 0.7% / 0.34 / 60 | 3.6% / 1.08 / 55 |
| 139 | -1.0% / -0.59 / 30 | 0.3% / 0.21 / 35 | 4.1% / 2.35 / 23 | 1.5% / 1.38 / 23 | 1.5% / 0.81 / 24 |
| 140 | 1.7% / 0.89 / 19 | -1.0% / -0.66 / 29 | 2.2% / 0.80 / 31 | 1.0% / 0.64 / 28 | 4.3% / 3.06 / 16 |
| 141 | 3.0% / 1.30 / 44 | 0.5% / 0.35 / 45 | 1.3% / 0.41 / 58 | 1.8% / 1.01 / 55 | 3.0% / 1.20 / 36 |
| 142 | 2.3% / 0.96 / 41 | 1.2% / 0.76 / 45 | 0.8% / 0.26 / 51 | 2.0% / 1.09 / 29 | 5.8% / 1.54 / 34 |
| 143 | 2.4% / 1.11 / 39 | -3.0% / -1.65 / 52 | 6.0% / 1.69 / 57 | 2.7% / 1.40 / 58 | 1.8% / 0.67 / 40 |
| 144 | 5.5% / 1.33 / 15 | -0.5% / -0.32 / 35 | 2.6% / 0.56 / 37 | 1.4% / 0.66 / 19 | 7.3% / 1.41 / 14 |
| 145 | 1.8% / 0.92 / 37 | 0.3% / 0.26 / 37 | 3.0% / 0.99 / 40 | 1.2% / 0.68 / 38 | 2.7% / 0.93 / 33 |
| 146 | 2.3% / 0.85 / 41 | 1.9% / 0.80 / 45 | -0.2% / -0.05 / 51 | 2.8% / 1.17 / 29 | 9.0% / 1.54 / 34 |
| 147 | -1.2% / -0.69 / 28 | 0.2% / 0.20 / 35 | 4.1% / 2.33 / 23 | 1.5% / 1.34 / 22 | 1.5% / 0.81 / 24 |
| 148 | 6.0% / 1.72 / 43 | 0.3% / 0.22 / 65 | 0.8% / 0.26 / 67 | 2.1% / 0.95 / 53 | 0.8% / 0.35 / 40 |
| 149 | 2.8% / 1.23 / 29 | 1.8% / 1.22 / 30 | 0.7% / 0.28 / 34 | 0.7% / 0.67 / 17 | 2.1% / 0.88 / 19 |
| 150 | 1.6% / 0.59 / 43 | 2.2% / 0.87 / 46 | 2.3% / 0.57 / 57 | 1.9% / 0.68 / 44 | 6.6% / 1.09 / 43 |
| 151 | 1.9% / 0.95 / 32 | -0.3% / -0.22 / 20 | 1.6% / 0.51 / 30 | 1.3% / 0.63 / 45 | 6.2% / 1.65 / 26 |
| 152 | 1.6% / 0.82 / 36 | 0.3% / 0.26 / 36 | 2.9% / 0.97 / 39 | 1.1% / 0.62 / 35 | 2.8% / 0.98 / 33 |
| 153 | 0.7% / 0.24 / 81 | -0.6% / -0.20 / 98 | 5.8% / 1.24 / 106 | 0.7% / 0.23 / 108 | 7.7% / 1.63 / 68 |
| 154 | 1.4% / 0.83 / 32 | 0.2% / 0.16 / 31 | -0.5% / -0.22 / 31 | 1.7% / 2.70 / 19 | 3.7% / 2.41 / 17 |
| 155 | 2.6% / 1.13 / 62 | -0.2% / -0.13 / 49 | -0.5% / -0.13 / 53 | 1.9% / 0.84 / 60 | 6.7% / 2.03 / 55 |
| 156 | 1.5% / 1.07 / 30 | 0.6% / 0.79 / 18 | 2.8% / 1.62 / 22 | -0.7% / -0.47 / 21 | 3.2% / 1.08 / 33 |
| 157 | 3.3% / 1.18 / 70 | 0.3% / 0.19 / 60 | 3.2% / 0.78 / 74 | 0.7% / 0.30 / 70 | 5.2% / 1.16 / 69 |
| 158 | 1.0% / 0.77 / 26 | 0.7% / 0.66 / 28 | 0.4% / 0.27 / 23 | 1.0% / 0.94 / 23 | 2.7% / 1.24 / 28 |
| 159 | 2.1% / 1.34 / 32 | 0.3% / 0.32 / 31 | -0.2% / -0.11 / 31 | 1.1% / 1.53 / 19 | 2.4% / 1.36 / 17 |
| 160 | 8.5% / 1.44 / 51 | -1.3% / -0.46 / 33 | 19.9% / 2.31 / 38 | 2.7% / 0.82 / 34 | -6.5% / -0.90 / 56 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_d55c` | 11 | 0.84 | 0.90/0.95 | 0.76/0.80 |
| 1 | `cfg_0348` | 4 | 0.96 | 0.93/0.98 | 0.87/0.96 |
| 2 | `cfg_c03e` | 10 | 0.80 | 0.87/0.91 | 0.59/0.68 |
| 3 | `cfg_21e3` | 7 | 0.81 | 0.79/0.87 | 0.55/0.68 |
| 4 | `cfg_6c57` | 2 | 0.94 | 0.93/0.93 | 0.92/0.92 |
| 5 | `cfg_eaf5` | 6 | 0.81 | 0.83/0.96 | 0.74/0.76 |
| 6 | `cfg_529a` | 6 | 0.83 | 0.81/0.91 | 0.68/0.82 |
| 7 | `cfg_50eb` | 8 | 0.86 | 0.84/0.94 | 0.57/0.78 |
| 8 | `cfg_2484` | 4 | 0.86 | 0.78/0.87 | 0.59/0.60 |
| 9 | `cfg_d936` | 9 | 0.85 | 0.86/0.91 | 0.59/0.70 |
| 10 | `cfg_6478` | 10 | 0.81 | 0.84/0.89 | 0.68/0.77 |
| 11 | `cfg_db8f` | 10 | 0.88 | 0.88/0.94 | 0.73/0.81 |
| 12 | `cfg_d265` | 2 | 0.97 | 0.98/0.98 | 0.95/0.95 |
| 13 | `cfg_0b86` | 2 | 0.94 | 0.96/0.96 | 0.79/0.79 |
| 14 | `cfg_0d69` | 3 | 0.87 | 0.88/0.93 | 0.78/0.87 |
| 15 | `cfg_ee19` | 15 | 0.82 | 0.77/0.85 | 0.58/0.69 |
| 16 | `cfg_e52b` | 7 | 0.82 | 0.75/0.85 | 0.39/0.63 |
| 17 | `cfg_f8f3` | 12 | 0.85 | 0.90/0.94 | 0.62/0.70 |
| 18 | `cfg_1054` | 3 | 0.91 | 0.91/0.95 | 0.76/0.84 |
| 19 | `cfg_905f` | 3 | 0.92 | 0.90/0.95 | 0.80/0.90 |
| 20 | `cfg_9638` | 2 | 0.94 | 0.93/0.93 | 0.98/0.98 |
| 21 | `cfg_c246` | 7 | 0.87 | 0.92/0.94 | 0.57/0.75 |
| 22 | `cfg_ba28` | 17 | 0.85 | 0.82/0.90 | 0.51/0.71 |
| 23 | `cfg_3b66` | 3 | 0.91 | 0.93/0.96 | 0.92/0.93 |
| 24 | `cfg_19fb` | 2 | 0.91 | 0.88/0.88 | 0.51/0.51 |
| 25 | `cfg_f231` | 2 | 0.88 | 0.83/0.83 | 0.82/0.82 |
| 26 | `cfg_1d07` | 2 | 1.00 | 1.00/1.00 | 0.98/0.98 |
| 27 | `cfg_467b` | 8 | 0.86 | 0.82/0.89 | 0.56/0.74 |
| 28 | `cfg_28ee` | 4 | 0.83 | 0.83/0.84 | 0.70/0.75 |
| 29 | `cfg_5949` | 4 | 0.86 | 0.79/0.88 | 0.71/0.79 |
| 30 | `cfg_5af9` | 9 | 0.83 | 0.86/0.95 | 0.75/0.84 |
| 31 | `cfg_e721` | 6 | 0.96 | 0.95/0.97 | 0.77/0.81 |
| 32 | `cfg_2815` | 4 | 0.86 | 0.91/0.92 | 0.76/0.90 |
| 33 | `cfg_9261` | 11 | 0.82 | 0.80/0.89 | 0.48/0.68 |
| 34 | `cfg_2887` | 2 | 0.97 | 0.97/0.97 | 0.84/0.84 |
| 35 | `cfg_2938` | 2 | 1.00 | 1.00/1.00 | 0.99/0.99 |
| 36 | `cfg_50a7` | 9 | 0.83 | 0.82/0.93 | 0.71/0.85 |
| 37 | `cfg_ef76` | 3 | 0.97 | 0.99/0.99 | 0.92/0.95 |
| 38 | `cfg_f6b4` | 6 | 0.86 | 0.87/0.92 | 0.73/0.80 |
| 39 | `cfg_2b66` | 4 | 0.91 | 0.89/0.89 | 0.48/0.49 |
| 40 | `cfg_2e50` | 2 | 0.98 | 0.99/0.99 | 0.94/0.94 |
| 41 | `cfg_2ea3` | 3 | 0.93 | 0.88/0.94 | 0.90/0.92 |
| 42 | `cfg_356c` | 6 | 0.93 | 0.89/0.98 | 0.81/0.92 |
| 43 | `cfg_a968` | 7 | 0.85 | 0.82/0.94 | 0.70/0.84 |
| 44 | `cfg_88cb` | 4 | 0.81 | 0.67/0.75 | 0.21/0.46 |
| 45 | `cfg_38d4` | 1 | n/a | n/a/n/a | n/a/n/a |
| 46 | `cfg_3a66` | 2 | 0.98 | 0.97/0.97 | 0.91/0.91 |
| 47 | `cfg_3cc6` | 1 | n/a | n/a/n/a | n/a/n/a |
| 48 | `cfg_70fe` | 4 | 0.94 | 0.94/0.95 | 0.60/0.66 |
| 49 | `cfg_40e1` | 2 | 0.91 | 0.94/0.94 | 0.82/0.82 |
| 50 | `cfg_419a` | 4 | 0.94 | 0.95/0.95 | 0.69/0.72 |
| 51 | `cfg_6983` | 3 | 0.82 | 0.86/0.86 | 0.75/0.78 |
| 52 | `cfg_426c` | 2 | 1.00 | 1.00/1.00 | 1.00/1.00 |
| 53 | `cfg_fbec` | 5 | 0.95 | 0.90/0.92 | 0.80/0.86 |
| 54 | `cfg_67ef` | 5 | 0.87 | 0.83/0.89 | 0.60/0.75 |
| 55 | `cfg_4936` | 4 | 0.90 | 0.95/0.95 | 0.79/0.81 |
| 56 | `cfg_d27f` | 4 | 0.84 | 0.84/0.85 | 0.69/0.73 |
| 57 | `cfg_49a9` | 2 | 0.87 | 0.86/0.86 | 0.87/0.87 |
| 58 | `cfg_4d47` | 8 | 0.82 | 0.86/0.89 | 0.59/0.73 |
| 59 | `cfg_4a40` | 1 | n/a | n/a/n/a | n/a/n/a |
| 60 | `cfg_5629` | 6 | 0.92 | 0.93/0.96 | 0.78/0.86 |
| 61 | `cfg_57dc` | 1 | n/a | n/a/n/a | n/a/n/a |
| 62 | `cfg_a9c2` | 4 | 0.88 | 0.88/0.91 | 0.72/0.75 |
| 63 | `cfg_82c3` | 3 | 0.90 | 0.87/0.92 | 0.75/0.85 |
| 64 | `cfg_5e51` | 1 | n/a | n/a/n/a | n/a/n/a |
| 65 | `cfg_5e7f` | 1 | n/a | n/a/n/a | n/a/n/a |
| 66 | `cfg_d240` | 2 | 0.95 | 0.95/0.95 | 0.95/0.95 |
| 67 | `cfg_6328` | 2 | 0.87 | 0.80/0.80 | 0.37/0.37 |
| 68 | `cfg_bfc5` | 3 | 0.99 | 0.98/0.99 | 0.96/0.98 |
| 69 | `cfg_69f1` | 3 | 0.90 | 0.90/0.94 | 0.60/0.78 |
| 70 | `cfg_9135` | 2 | 0.96 | 0.98/0.98 | 0.92/0.92 |
| 71 | `cfg_7271` | 2 | 0.90 | 0.90/0.90 | 0.75/0.75 |
| 72 | `cfg_91fa` | 3 | 0.84 | 0.88/0.92 | 0.72/0.84 |
| 73 | `cfg_759f` | 2 | 0.98 | 0.98/0.98 | 0.94/0.94 |
| 74 | `cfg_f606` | 4 | 0.96 | 0.96/0.96 | 0.79/0.79 |
| 75 | `cfg_9a7f` | 2 | 0.99 | 0.99/0.99 | 0.99/0.99 |
| 76 | `cfg_fc05` | 2 | 0.91 | 0.92/0.92 | 0.89/0.89 |
| 77 | `cfg_a1fc` | 3 | 0.92 | 0.95/0.97 | 0.94/0.94 |
| 78 | `cfg_b697` | 3 | 0.87 | 0.91/0.91 | 0.80/0.80 |
| 79 | `cfg_b7e2` | 1 | n/a | n/a/n/a | n/a/n/a |
| 80 | `cfg_bf69` | 3 | 0.92 | 0.91/0.95 | 0.74/0.85 |
| 81 | `cfg_f112` | 2 | 0.92 | 0.91/0.91 | 0.64/0.64 |
| 82 | `cfg_d036` | 1 | n/a | n/a/n/a | n/a/n/a |
| 83 | `cfg_dc4d` | 1 | n/a | n/a/n/a | n/a/n/a |
| 84 | `cfg_e0c9` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 8.544e-04 over 11664 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 709.0, participation ratio 30.2, 95%-variance components 202 (rank bound T = 1259); raw grid 11664; raw + known prior 193284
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
