# Screening funnel -- gf_ym_v1 (development stages only)

- Code: `a8678d3211a9` (dirty working tree: True, diff sha256 `2ea3898df538`)
- Config: `configs/funnel/gf_funnel_ym_v1.yaml` sha256 `26bf30819aa49cd2`; seed 2026121304
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'YM': '2026-10-16', 'ES': '2026-10-16'}
- Frozen manifest sha256: `17bd0e9b681c2785` (98 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No config of this gap-fade engine has been scored on YM futures. YM 2023-2024 gated many other families (mean reversion, Bollinger fades and breakouts, the BB-inside-KC squeeze, noise band, Donchian, MA crossover, Fibonacci, value area and more) and the researcher has read those results. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No metrics of this gap-fade engine have been computed on YM 2025+. Other families were scored there, so the researcher has seen how that period treated intraday trading.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 11664 | 11664 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 11664 | 11664 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 11664 | 7830 | 3834 | 0 |  | 0 | 67.13 | 67.13 |  |
| 3 performance & risk | hard_gate | 7830 | 219 | 7611 | 0 |  | 0 | 1.88 | 2.80 |  |
| 4 parameter stability | hard_gate | 219 | 219 | 0 | 0 |  | 0 | 1.88 | 100.00 |  |
| 5 time stability | hard_gate | 219 | 219 | 0 | 0 |  | 211 | 1.88 | 100.00 |  |
| 6 deduplication | dedup | 219 | 98 |  |  | 121 |  | 0.84 | 44.75 | best 2 per cluster |
| 7 execution stress | hard_gate | 98 | 98 | 0 | 0 |  | 0 | 0.84 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 98 |  |  |  |  |  |  |  | diagnostic only: unverified: 98 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 3834 |
| s2:hard_reject:years_with_>=10_trades | 1737 |
| s3:hard_reject:max_drawdown | 9 |
| s3:hard_reject:net_return | 4981 |
| s3:hard_reject:sharpe | 7611 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | target/time/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_7ba9` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=any, entry=conf15, target=none, stop=ext, exit=120m, side=both | 0/118/0/86 | 204 | 17.6% | 3.3% | 1.21 | -4.0% | 312 | 1.68 | 3.1% | 89.4 | 5/5 | 1.00 | 0.92 | 0.29 | 4 | 7.7% | 0.55 | 0.49 | 16.5% | 15.3% | 18.0% | 16.2%/13.7% | 9.4 (interpolated) | pass | 0.221 (unverified) | -0.17 |
| 2 | `cfg_e8b0` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=none, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=eod, side=both | 84/0/30/82 | 196 | 23.9% | 4.4% | 1.15 | -3.5% | 172 | 1.71 | 5.3% | 86.1 | 5/5 | 1.00 | 0.95 | 0.20 | 5 | 13.3% | 0.41 | 0.55 | 22.7% | 21.3% | 23.2% | 20.8%/17.6% | 11.9 (interpolated) | pass | 0.183 (unverified) | 0.26 |
| 3 | `cfg_3d46` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=eod, side=both | 101/0/30/91 | 222 | 23.0% | 4.2% | 1.09 | -4.6% | 204 | 1.61 | 5.7% | 97.7 | 4/4 | 1.00 | 0.76 | 0.33 | 5 | 13.0% | 0.40 | 0.57 | 21.4% | 19.9% | 22.7% | 20.8%/16.0% | 10.3 (interpolated) | pass | 0.147 (unverified) | 0.31 |
| 4 | `cfg_fa72` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=conf15, target=none, stop=ext, exit=120m, side=both | 0/93/0/67 | 160 | 15.3% | 2.9% | 1.15 | -2.3% | 218 | 1.82 | 2.5% | 70.4 | 5/5 | 1.00 | 1.01 | 0.15 | 5 | 6.2% | 0.58 | 0.56 | 14.2% | 13.2% | 16.3% | 13.6%/10.8% | 10.1 (interpolated) | pass | 0.166 (unverified) | 0.23 |
| 5 | `cfg_b60c` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=none, stop=ext, exit=120m, side=both | 0/115/0/89 | 204 | 15.0% | 2.8% | 1.08 | -3.0% | 307 | 1.63 | 3.1% | 89.7 | 5/5 | 1.00 | 0.99 | 0.09 | 5 | 6.2% | 0.57 | 0.57 | 13.7% | 12.8% | 16.1% | 13.7%/11.2% | 8.1 (interpolated) | pass | 0.128 (unverified) | 0.41 |
| 6 | `cfg_d1d9` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=conf15, target=full, stop=ext, exit=eod, side=both | 89/0/19/114 | 222 | 20.5% | 3.8% | 1.07 | -1.8% | 173 | 1.63 | 4.3% | 97.7 | 4/4 | 1.00 | 0.77 | 0.30 | 5 | 11.5% | 0.42 | 0.63 | 19.2% | 18.0% | 21.0% | 18.9%/15.5% | 9.5 (interpolated) | pass | 0.125 (unverified) | 0.46 |
| 7 | `cfg_a535` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=any, entry=conf15, target=full, stop=ext, exit=eod, side=both | 70/0/28/104 | 202 | 19.8% | 3.7% | 1.21 | -3.4% | 385 | 1.71 | 5.0% | 88.5 | 4/4 | 1.00 | 0.57 | 0.63 | 4 | 4.2% | 0.76 | 0.46 | 18.4% | 17.2% | 20.3% | 17.4%/13.3% | 10.1 (interpolated) | pass | 0.222 (unverified) | -0.39 |
| 8 | `cfg_c87e` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=ext, exit=eod, side=both | 49/0/28/82 | 159 | 17.5% | 3.3% | 1.16 | -2.8% | 385 | 1.81 | 4.5% | 69.4 | 4/4 | 1.00 | 0.81 | 0.35 | 4 | 2.7% | 0.83 | 0.52 | 16.8% | 16.0% | 19.1% | 16.3%/13.2% | 11.7 (interpolated) | pass | 0.178 (unverified) | -0.13 |
| 9 | `cfg_c6a1` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=any, entry=conf15, target=full, stop=ext, exit=120m, side=both | 46/72/0/84 | 202 | 12.2% | 2.3% | 1.08 | -2.2% | 262 | 1.54 | 2.5% | 88.9 | 5/5 | 0.80 | 0.61 | 0.47 | 4 | 4.0% | 0.67 | 0.47 | 11.3% | 10.3% | 13.0% | 11.2%/9.5% | 7.0 (interpolated) | pass | 0.151 (unverified) | -0.33 |
| 10 | `cfg_c212` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=conf15, target=none, stop=ext, exit=eod, side=both | 0/0/74/86 | 160 | 23.6% | 4.3% | 1.16 | -3.2% | 315 | 1.94 | 7.1% | 70.0 | 4/4 | 1.00 | 0.85 | 0.31 | 4 | 9.1% | 0.59 | 0.62 | 22.7% | 21.8% | 24.8% | 22.0%/17.6% | 14.4 (interpolated) | pass | 0.165 (unverified) | 0.03 |
| 11 | `cfg_9c5b` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=none, gap_loc=outside, entry=conf15, target=full, stop=ext, exit=eod, side=both | 74/0/19/103 | 196 | 20.0% | 3.7% | 1.05 | -1.8% | 186 | 1.66 | 4.1% | 86.3 | 5/5 | 1.00 | 0.95 | 0.10 | 5 | 10.9% | 0.44 | 0.64 | 18.7% | 17.8% | 20.7% | 17.5%/14.0% | 10.4 (interpolated) | pass | 0.116 (unverified) | 0.45 |
| 12 | `cfg_f607` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=none, gap_loc=any, entry=conf15, target=half, stop=ext, exit=eod, side=short | 69/0/4/65 | 138 | 11.7% | 2.2% | 1.05 | -1.3% | 326 | 1.79 | 1.6% | 61.1 | 4/4 | 1.00 | 0.80 | 0.25 | 3 | 5.6% | 0.51 | 0.66 | 11.0% | 10.4% | 12.4% | 10.8%/8.3% | 9.2 (interpolated) | pass | 0.112 (unverified) | 0.18 |
| 13 | `cfg_3eb1` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=none, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=120m, side=both | 52/79/0/65 | 196 | 14.0% | 2.7% | 1.01 | -2.1% | 323 | 1.54 | 2.6% | 86.3 | 6/6 | 1.00 | 0.72 | 0.29 | 4 | 5.3% | 0.61 | 0.54 | 12.9% | 11.7% | 13.2% | 12.1%/9.4% | 7.8 (interpolated) | pass | 0.109 (unverified) | 0.11 |
| 14 | `cfg_fd31` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=120m, side=both | 67/84/0/71 | 222 | 14.0% | 2.7% | 0.99 | -2.1% | 313 | 1.48 | 2.8% | 97.8 | 5/5 | 1.00 | 0.57 | 0.42 | 4 | 6.0% | 0.57 | 0.54 | 12.8% | 11.6% | 14.2% | 12.6%/10.4% | 7.1 (interpolated) | pass | 0.098 (unverified) | 0.23 |
| 15 | `cfg_63de` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=ext, exit=60m, side=both | 32/103/0/65 | 200 | 8.0% | 1.5% | 1.03 | -1.5% | 204 | 1.50 | 1.4% | 88.2 | 4/4 | 0.75 | 0.63 | 0.41 | 5 | 3.7% | 0.52 | 0.46 | 6.9% | 5.9% | 8.9% | 7.2%/6.0% | 5.0 (interpolated) | pass | 0.135 (unverified) | -0.20 |
| 16 | `cfg_ec9d` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=ext, exit=60m, side=both | 30/102/0/63 | 195 | 7.8% | 1.5% | 1.02 | -1.5% | 204 | 1.50 | 1.3% | 86.0 | 5/5 | 0.80 | 0.91 | 0.11 | 5 | 3.4% | 0.56 | 0.46 | 6.8% | 5.9% | 9.0% | 7.0%/5.8% | 5.1 (interpolated) | pass | 0.129 (unverified) | -0.31 |
| 17 | `cfg_88bf` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=none, gap_loc=any, entry=conf15, target=full, stop=ext, exit=eod, side=both | 74/0/40/138 | 252 | 21.0% | 3.9% | 1.03 | -3.6% | 349 | 1.51 | 6.3% | 110.6 | 4/4 | 1.00 | 0.44 | 0.59 | 4 | 9.1% | 0.54 | 0.55 | 19.5% | 18.0% | 21.6% | 17.9%/12.7% | 8.8 (interpolated) | pass | 0.120 (unverified) | -0.16 |
| 18 | `cfg_7e8f` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=none, gap_loc=any, entry=conf15, target=half, stop=ext, exit=eod, side=short | 98/0/4/82 | 184 | 12.4% | 2.4% | 1.07 | -1.3% | 270 | 1.70 | 1.7% | 81.4 | 5/5 | 1.00 | 0.94 | 0.13 | 3 | 6.3% | 0.48 | 0.64 | 11.2% | 10.2% | 12.4% | 11.4%/9.1% | 7.4 (interpolated) | pass | 0.125 (unverified) | 0.16 |
| 19 | `cfg_74a8` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=conf15, target=half, stop=ext, exit=120m, side=both | 66/22/0/56 | 144 | 7.9% | 1.5% | 1.07 | -1.8% | 343 | 1.67 | 1.1% | 63.5 | 5/5 | 0.80 | 0.92 | 0.16 | 4 | 2.0% | 0.74 | 0.52 | 7.1% | 6.4% | 9.1% | 7.0%/5.9% | 6.5 (interpolated) | pass | 0.143 (unverified) | -0.19 |
| 20 | `cfg_7bd4` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=half, stop=ext, exit=120m, side=both | 89/22/0/66 | 177 | 8.2% | 1.6% | 1.06 | -1.8% | 415 | 1.59 | 1.2% | 78.0 | 5/5 | 0.80 | 0.93 | 0.14 | 4 | 2.0% | 0.76 | 0.50 | 7.4% | 6.4% | 9.0% | 7.5%/5.7% | 5.7 (interpolated) | pass | 0.142 (unverified) | -0.14 |
| 21 | `cfg_05e7` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=outside, entry=conf15, target=full, stop=ext, exit=eod, side=both | 70/0/42/137 | 249 | 17.9% | 3.4% | 0.93 | -3.4% | 372 | 1.46 | 6.2% | 109.0 | 4/4 | 0.75 | 0.40 | 0.53 | 4 | 6.6% | 0.60 | 0.62 | 16.3% | 14.8% | 18.3% | 15.7%/12.6% | 7.7 (interpolated) | pass | 0.077 (unverified) | -0.01 |
| 22 | `cfg_d853` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=conf15, target=none, stop=atr0.25, exit=120m, side=both | 0/157/0/89 | 246 | 13.4% | 2.6% | 0.86 | -2.7% | 316 | 1.38 | 4.2% | 108.4 | 5/5 | 1.00 | 0.69 | 0.17 | 5 | 6.6% | 0.49 | 0.60 | 12.0% | 11.0% | 12.9% | 12.1%/9.1% | 6.1 (interpolated) | pass | 0.061 (unverified) | 0.32 |
| 23 | `cfg_13a4` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=inside, entry=open, target=half, stop=atr0.5, exit=120m, side=short | 74/28/0/11 | 113 | 6.5% | 1.3% | 0.90 | -2.5% | 395 | 1.61 | 1.1% | 49.2 | 5/5 | 0.80 | 0.56 | 0.34 | 4 | 4.1% | 0.38 | 0.51 | 5.9% | 5.3% | 6.9% | 5.7%/4.9% | 6.6 (interpolated) | pass | 0.098 (unverified) | -0.18 |
| 24 | `cfg_aff0` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=none, gap_loc=any, entry=conf15, target=full, stop=ext, exit=eod, side=short | 37/0/27/85 | 149 | 13.1% | 2.5% | 0.89 | -2.7% | 222 | 1.61 | 4.0% | 65.6 | 4/4 | 1.00 | 0.50 | 0.39 | 5 | 3.3% | 0.73 | 0.71 | 12.6% | 11.8% | 13.7% | 12.0%/9.5% | 9.1 (interpolated) | pass | 0.054 (unverified) | -0.02 |
| 25 | `cfg_07ee` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=conf15, target=none, stop=ext, exit=eod, side=both | 0/0/101/145 | 246 | 19.6% | 3.6% | 0.87 | -5.2% | 190 | 1.45 | 10.0% | 107.5 | 4/4 | 1.00 | 0.63 | 0.24 | 4 | 10.4% | 0.45 | 0.73 | 18.3% | 16.1% | 20.1% | 17.6%/12.2% | 8.4 (interpolated) | pass | 0.059 (unverified) | 0.31 |
| 26 | `cfg_9f4f` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=half, stop=ext, exit=60m, side=both | 73/49/0/55 | 177 | 6.3% | 1.2% | 0.98 | -1.6% | 427 | 1.53 | 0.9% | 77.9 | 4/4 | 0.75 | 0.62 | 0.36 | 4 | 1.5% | 0.76 | 0.52 | 5.4% | 4.4% | 6.9% | 5.7%/4.7% | 4.6 (interpolated) | pass | 0.103 (unverified) | -0.24 |
| 27 | `cfg_8241` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=conf15, target=none, stop=atr0.25, exit=eod, side=both | 0/0/121/125 | 246 | 20.1% | 3.7% | 0.83 | -4.6% | 153 | 1.40 | 11.8% | 107.8 | 4/4 | 1.00 | 0.73 | 0.10 | 5 | 11.8% | 0.39 | 0.69 | 18.6% | 17.0% | 20.8% | 17.9%/13.2% | 8.7 (interpolated) | pass | 0.053 (unverified) | 0.11 |
| 28 | `cfg_d2b0` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=60m, side=both | 33/136/0/31 | 200 | 7.9% | 1.5% | 0.96 | -1.5% | 172 | 1.45 | 1.6% | 88.1 | 4/4 | 0.50 | 0.39 | 0.57 | 5 | 4.2% | 0.46 | 0.46 | 6.8% | 5.6% | 7.8% | 6.9%/5.7% | 4.9 (interpolated) | pass | 0.106 (unverified) | -0.24 |
| 29 | `cfg_a56b` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=eod, side=both | 74/0/60/115 | 249 | 18.7% | 3.5% | 0.91 | -3.4% | 526 | 1.43 | 8.0% | 109.1 | 4/4 | 1.00 | 0.47 | 0.44 | 4 | 7.2% | 0.57 | 0.60 | 16.7% | 15.6% | 18.8% | 16.4%/13.1% | 8.0 (interpolated) | pass | 0.071 (unverified) | -0.20 |
| 30 | `cfg_8ccc` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=any, entry=conf15, target=none, stop=atr0.25, exit=120m, side=both | 0/135/0/69 | 204 | 13.4% | 2.5% | 0.91 | -4.0% | 312 | 1.45 | 3.5% | 89.5 | 5/5 | 1.00 | 0.58 | 0.32 | 3 | 6.1% | 0.54 | 0.64 | 12.4% | 11.4% | 12.6% | 11.9%/9.7% | 7.4 (interpolated) | pass | 0.069 (unverified) | -0.25 |
| 31 | `cfg_23b4` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=none, gap_loc=outside, entry=conf15, target=none, stop=atr0.25, exit=eod, side=both | 0/0/102/107 | 209 | 24.2% | 4.4% | 0.99 | -3.5% | 184 | 1.58 | 9.7% | 92.0 | 4/4 | 1.00 | 0.68 | 0.31 | 5 | 13.8% | 0.43 | 0.61 | 22.5% | 20.2% | 26.1% | 20.7%/16.3% | 11.3 (interpolated) | pass | 0.101 (unverified) | -0.14 |
| 32 | `cfg_eb44` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=conf15, target=none, stop=atr0.25, exit=eod, side=both | 0/0/88/72 | 160 | 19.0% | 3.5% | 0.93 | -3.3% | 203 | 1.61 | 8.3% | 70.4 | 4/4 | 1.00 | 0.69 | 0.24 | 5 | 9.8% | 0.46 | 0.73 | 18.2% | 17.3% | 19.8% | 17.5%/13.1% | 12.6 (interpolated) | pass | 0.070 (unverified) | -0.18 |
| 33 | `cfg_b83e` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=none, gap_loc=any, entry=conf15, target=full, stop=ext, exit=120m, side=short | 48/45/0/79 | 172 | 11.3% | 2.2% | 0.90 | -2.9% | 633 | 1.58 | 1.7% | 76.1 | 6/6 | 1.00 | 0.59 | 0.31 | 5 | 4.3% | 0.62 | 0.76 | 10.4% | 9.4% | 12.9% | 10.3%/7.8% | 7.3 (interpolated) | pass | 0.050 (unverified) | 0.18 |
| 34 | `cfg_0d71` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=none, gap_loc=outside, entry=conf15, target=none, stop=ext, exit=eod, side=both | 0/0/89/118 | 207 | 18.6% | 3.5% | 0.89 | -4.5% | 180 | 1.51 | 8.5% | 90.9 | 5/5 | 1.00 | 0.77 | 0.12 | 5 | 11.8% | 0.34 | 0.70 | 17.7% | 16.6% | 19.5% | 16.6%/12.5% | 9.5 (interpolated) | pass | 0.063 (unverified) | 0.46 |
| 35 | `cfg_91d0` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=none, gap_loc=any, entry=conf15, target=full, stop=ext, exit=120m, side=short | 19/38/0/51 | 108 | 9.8% | 1.9% | 0.85 | -2.4% | 629 | 1.74 | 1.2% | 48.0 | 5/5 | 1.00 | 0.45 | 0.40 | 4 | 3.4% | 0.65 | 0.85 | 9.2% | 8.3% | 10.7% | 8.5%/6.1% | 9.5 (interpolated) | pass | 0.031 (unverified) | 0.38 |
| 36 | `cfg_48a4` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=60m, side=both | 31/133/0/31 | 195 | 7.6% | 1.5% | 0.93 | -1.5% | 172 | 1.44 | 1.5% | 86.0 | 5/5 | 0.60 | 0.81 | 0.12 | 5 | 3.8% | 0.50 | 0.48 | 6.6% | 5.5% | 7.8% | 6.7%/5.2% | 4.9 (interpolated) | pass | 0.094 (unverified) | -0.36 |
| 37 | `cfg_dd54` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf15, target=half, stop=ext, exit=60m, side=both | 70/49/0/55 | 174 | 6.2% | 1.2% | 0.96 | -1.7% | 427 | 1.52 | 0.9% | 76.6 | 5/5 | 0.80 | 0.98 | -0.02 | 4 | 1.4% | 0.77 | 0.53 | 5.3% | 4.3% | 6.9% | 5.7%/4.2% | 4.6 (interpolated) | pass | 0.095 (unverified) | -0.28 |
| 38 | `cfg_462b` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=outside, entry=conf15, target=none, stop=ext, exit=eod, side=both | 0/0/102/151 | 253 | 20.7% | 3.8% | 0.87 | -5.2% | 236 | 1.45 | 10.1% | 110.9 | 4/4 | 1.00 | 0.55 | 0.32 | 4 | 11.4% | 0.43 | 0.71 | 18.7% | 16.8% | 22.2% | 18.3%/13.8% | 8.7 (interpolated) | pass | 0.059 (unverified) | 0.17 |
| 39 | `cfg_15ff` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=none, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=eod, side=both | 70/0/60/114 | 244 | 18.4% | 3.4% | 0.89 | -3.4% | 526 | 1.43 | 7.9% | 107.0 | 5/5 | 1.00 | 0.65 | 0.24 | 4 | 6.9% | 0.58 | 0.61 | 16.4% | 15.2% | 18.9% | 16.2%/12.9% | 8.0 (interpolated) | pass | 0.067 (unverified) | -0.25 |
| 40 | `cfg_cbfd` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=120m, side=both | 51/70/0/49 | 170 | 11.1% | 2.1% | 0.90 | -2.1% | 193 | 1.52 | 2.3% | 75.3 | 6/6 | 1.00 | 0.76 | 0.13 | 5 | 3.8% | 0.65 | 0.68 | 10.4% | 9.5% | 10.4% | 10.1%/8.1% | 7.3 (interpolated) | pass | 0.060 (unverified) | 0.13 |
| 41 | `cfg_5d3f` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=none, gap_loc=any, entry=conf15, target=full, stop=ext, exit=120m, side=both | 39/64/0/94 | 197 | 12.9% | 2.5% | 0.90 | -2.2% | 495 | 1.48 | 2.2% | 86.9 | 5/5 | 1.00 | 0.25 | 0.65 | 5 | 6.9% | 0.46 | 0.68 | 12.0% | 11.0% | 13.0% | 11.8%/8.9% | 7.4 (interpolated) | pass | 0.064 (unverified) | 0.45 |
| 42 | `cfg_372a` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=any, entry=conf15, target=none, stop=ext, exit=eod, side=long | 0/0/60/72 | 132 | 15.6% | 2.9% | 0.92 | -4.0% | 340 | 1.66 | 5.6% | 58.4 | 5/5 | 1.00 | 0.58 | 0.34 | 4 | 10.1% | 0.33 | 0.72 | 15.0% | 14.5% | 15.4% | 14.8%/12.4% | 12.4 (interpolated) | pass | 0.062 (unverified) | 0.34 |
| 43 | `cfg_8a03` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=any, entry=conf15, target=none, stop=ext, exit=eod, side=both | 0/0/89/115 | 204 | 23.7% | 4.4% | 1.07 | -4.3% | 323 | 1.68 | 8.7% | 89.8 | 4/4 | 1.00 | 0.67 | 0.40 | 4 | 8.8% | 0.60 | 0.62 | 22.7% | 21.3% | 24.4% | 21.8%/16.6% | 11.8 (interpolated) | pass | 0.125 (unverified) | -0.29 |
| 44 | `cfg_51e0` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=none, gap_loc=any, entry=conf15, target=full, stop=ext, exit=120m, side=both | 88/73/0/145 | 306 | 14.2% | 2.7% | 0.91 | -2.3% | 305 | 1.37 | 2.9% | 134.7 | 6/6 | 1.00 | 0.44 | 0.46 | 5 | 6.4% | 0.54 | 0.63 | 12.5% | 10.8% | 16.4% | 12.6%/9.9% | 5.4 (interpolated) | pass | 0.073 (unverified) | 0.33 |
| 45 | `cfg_a366` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=120m, side=both | 66/75/0/55 | 196 | 11.2% | 2.1% | 0.88 | -1.9% | 193 | 1.46 | 2.5% | 86.8 | 5/5 | 1.00 | 0.75 | 0.13 | 4 | 4.4% | 0.61 | 0.68 | 10.2% | 9.2% | 10.8% | 10.4%/7.7% | 6.5 (interpolated) | pass | 0.057 (unverified) | 0.23 |
| 46 | `cfg_e65c` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=eod, side=both | 51/0/42/66 | 159 | 15.1% | 2.9% | 0.93 | -2.3% | 385 | 1.56 | 5.8% | 70.1 | 4/4 | 1.00 | 0.64 | 0.29 | 4 | 4.8% | 0.65 | 0.59 | 14.4% | 13.5% | 15.3% | 13.5%/10.0% | 10.2 (interpolated) | pass | 0.079 (unverified) | -0.35 |
| 47 | `cfg_11b2` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=any, entry=conf15, target=none, stop=ext, exit=60m, side=both | 0/141/0/63 | 204 | 7.9% | 1.5% | 0.92 | -3.1% | 312 | 1.45 | 1.6% | 90.0 | 4/4 | 0.75 | 0.49 | 0.42 | 4 | 3.1% | 0.61 | 0.60 | 6.8% | 5.8% | 8.6% | 7.1%/5.4% | 4.9 (interpolated) | pass | 0.080 (unverified) | -0.52 |
| 48 | `cfg_7908` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=conf15, target=none, stop=ext, exit=120m, side=short | 0/79/0/67 | 146 | 9.8% | 1.9% | 0.80 | -2.9% | 306 | 1.54 | 2.1% | 64.1 | 5/5 | 1.00 | 0.47 | 0.33 | 4 | 6.5% | 0.33 | 0.75 | 8.9% | 8.2% | 10.7% | 8.6%/6.4% | 7.3 (interpolated) | pass | 0.032 (unverified) | 0.31 |
| 49 | `cfg_fbe9` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=outside, entry=conf15, target=none, stop=ext, exit=120m, side=short | 0/80/0/70 | 150 | 10.8% | 2.1% | 0.83 | -2.9% | 306 | 1.57 | 2.1% | 66.0 | 5/5 | 0.80 | 0.53 | 0.30 | 4 | 7.2% | 0.33 | 0.76 | 9.8% | 8.9% | 11.4% | 9.4%/6.4% | 7.7 (interpolated) | pass | 0.038 (unverified) | 0.13 |
| 50 | `cfg_4f86` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=none, gap_loc=any, entry=conf15, target=none, stop=ext, exit=120m, side=both | 0/137/0/117 | 254 | 14.1% | 2.7% | 0.86 | -3.7% | 324 | 1.37 | 3.7% | 111.8 | 5/5 | 0.80 | 0.38 | 0.48 | 5 | 8.4% | 0.39 | 0.61 | 13.0% | 11.6% | 14.4% | 12.6%/9.9% | 6.2 (interpolated) | pass | 0.063 (unverified) | -0.45 |
| 51 | `cfg_9804` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=conf15, target=none, stop=atr0.5, exit=eod, side=both | 0/0/131/29 | 160 | 23.1% | 4.2% | 0.98 | -4.4% | 172 | 1.64 | 10.9% | 70.4 | 4/4 | 1.00 | 0.71 | 0.27 | 5 | 13.7% | 0.41 | 0.62 | 22.2% | 21.2% | 24.4% | 20.7%/16.0% | 14.2 (interpolated) | pass | 0.096 (unverified) | -0.29 |
| 52 | `cfg_549a` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=atr0.5, exit=eod, side=both | 53/0/78/28 | 159 | 16.8% | 3.2% | 0.93 | -2.7% | 385 | 1.54 | 8.2% | 70.2 | 4/4 | 0.75 | 0.48 | 0.44 | 3 | 5.5% | 0.64 | 0.54 | 16.0% | 15.0% | 17.7% | 15.0%/11.6% | 11.0 (interpolated) | pass | 0.086 (unverified) | -0.41 |
| 53 | `cfg_6d6c` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=none, gap_loc=any, entry=conf15, target=none, stop=ext, exit=eod, side=long | 0/0/48/56 | 104 | 15.9% | 3.0% | 0.92 | -3.5% | 330 | 1.79 | 4.3% | 45.6 | 4/4 | 1.00 | 0.48 | 0.44 | 5 | 9.7% | 0.36 | 0.79 | 15.3% | 14.5% | 15.7% | 14.5%/10.9% | 15.7 (interpolated) | pass | 0.054 (unverified) | -0.03 |
| 54 | `cfg_5744` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=none, gap_loc=outside, entry=conf15, target=none, stop=atr0.25, exit=120m, side=both | 0/129/0/80 | 209 | 12.6% | 2.4% | 0.82 | -2.7% | 405 | 1.40 | 3.4% | 92.3 | 5/5 | 0.80 | 0.53 | 0.30 | 4 | 5.6% | 0.54 | 0.68 | 11.6% | 10.7% | 13.0% | 12.1%/9.6% | 6.7 (interpolated) | pass | 0.050 (unverified) | -0.10 |
| 55 | `cfg_1780` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=none, gap_loc=any, entry=conf15, target=none, stop=ext, exit=120m, side=short | 0/79/0/71 | 150 | 10.1% | 1.9% | 0.77 | -3.2% | 293 | 1.48 | 2.1% | 66.1 | 5/5 | 0.80 | 0.38 | 0.39 | 5 | 6.7% | 0.33 | 0.81 | 9.3% | 8.6% | 10.9% | 9.1%/6.5% | 7.5 (interpolated) | pass | 0.029 (unverified) | 0.04 |
| 56 | `cfg_b030` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=none, gap_loc=outside, entry=conf15, target=none, stop=atr0.25, exit=eod, side=both | 0/0/106/101 | 207 | 20.6% | 3.8% | 0.91 | -3.4% | 109 | 1.50 | 10.0% | 91.2 | 5/5 | 1.00 | 0.76 | 0.15 | 5 | 13.5% | 0.34 | 0.64 | 19.5% | 18.4% | 20.5% | 18.1%/14.2% | 10.2 (interpolated) | pass | 0.073 (unverified) | 0.30 |
| 57 | `cfg_a9d2` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=ext, exit=eod, side=both | 83/0/12/101 | 196 | 12.2% | 2.3% | 0.81 | -3.0% | 218 | 1.47 | 3.4% | 86.7 | 4/4 | 1.00 | 0.60 | 0.21 | 5 | 6.0% | 0.50 | 0.80 | 11.0% | 10.2% | 12.5% | 11.2%/8.6% | 7.0 (interpolated) | pass | 0.035 (unverified) | 0.40 |
| 58 | `cfg_ecbb` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=eod, side=both | 78/0/26/66 | 170 | 14.8% | 2.8% | 0.88 | -3.0% | 207 | 1.52 | 4.7% | 75.1 | 5/5 | 1.00 | 0.65 | 0.22 | 5 | 8.2% | 0.43 | 0.71 | 13.8% | 12.9% | 14.0% | 13.4%/10.6% | 9.3 (interpolated) | pass | 0.062 (unverified) | 0.09 |
| 59 | `cfg_fe0b` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=none, stop=ext, exit=120m, side=short | 0/72/0/58 | 130 | 9.3% | 1.8% | 0.81 | -1.9% | 430 | 1.66 | 1.9% | 57.2 | 5/5 | 1.00 | 0.51 | 0.30 | 4 | 4.6% | 0.48 | 0.88 | 8.4% | 7.9% | 10.1% | 8.3%/5.6% | 7.8 (interpolated) | pass | 0.025 (unverified) | 0.26 |
| 60 | `cfg_3fd8` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=outside, entry=conf15, target=full, stop=ext, exit=eod, side=short | 36/0/28/84 | 148 | 11.7% | 2.2% | 0.81 | -2.4% | 320 | 1.55 | 3.9% | 65.2 | 4/4 | 1.00 | 0.55 | 0.25 | 4 | 2.8% | 0.74 | 0.80 | 10.8% | 9.9% | 12.3% | 10.6%/7.9% | 8.0 (interpolated) | pass | 0.034 (unverified) | -0.05 |
| 61 | `cfg_3c39` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=any, entry=conf15, target=full, stop=ext, exit=60m, side=both | 27/112/0/63 | 202 | 6.5% | 1.3% | 0.84 | -2.1% | 312 | 1.38 | 1.4% | 88.9 | 4/4 | 0.75 | 0.32 | 0.52 | 4 | 2.0% | 0.69 | 0.55 | 5.4% | 4.3% | 7.1% | 5.9%/4.3% | 4.2 (interpolated) | pass | 0.063 (unverified) | -0.52 |
| 62 | `cfg_a44a` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=none, stop=atr0.25, exit=60m, side=both | 0/182/0/38 | 220 | 8.4% | 1.6% | 0.86 | -1.6% | 172 | 1.40 | 1.9% | 97.3 | 4/4 | 0.50 | 0.30 | 0.56 | 5 | 6.0% | 0.28 | 0.63 | 7.3% | 5.7% | 7.8% | 7.7%/5.9% | 4.6 (interpolated) | pass | 0.065 (unverified) | 0.06 |
| 63 | `cfg_a2c4` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=none, stop=atr0.25, exit=120m, side=both | 0/147/0/73 | 220 | 10.8% | 2.1% | 0.76 | -3.0% | 264 | 1.36 | 3.9% | 97.3 | 5/5 | 1.00 | 0.54 | 0.22 | 5 | 5.2% | 0.50 | 0.74 | 9.7% | 8.6% | 10.3% | 9.8%/7.3% | 5.8 (interpolated) | pass | 0.035 (unverified) | 0.37 |
| 64 | `cfg_dbc5` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=ext, exit=eod, side=both | 68/0/12/90 | 170 | 11.6% | 2.2% | 0.81 | -2.9% | 301 | 1.50 | 3.2% | 74.9 | 5/5 | 1.00 | 0.67 | 0.13 | 5 | 5.3% | 0.53 | 0.81 | 10.7% | 9.7% | 11.9% | 10.9%/6.9% | 7.5 (interpolated) | pass | 0.036 (unverified) | 0.39 |
| 65 | `cfg_53de` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=eod, side=both | 95/0/26/75 | 196 | 13.9% | 2.6% | 0.80 | -4.2% | 226 | 1.43 | 5.0% | 86.7 | 4/4 | 1.00 | 0.56 | 0.24 | 5 | 7.8% | 0.42 | 0.76 | 12.9% | 11.9% | 13.5% | 12.7%/9.7% | 7.8 (interpolated) | pass | 0.044 (unverified) | 0.14 |
| 66 | `cfg_932b` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=none, gap_loc=any, entry=conf15, target=none, stop=ext, exit=eod, side=long | 0/0/68/94 | 162 | 15.6% | 2.9% | 0.80 | -5.1% | 340 | 1.49 | 6.4% | 71.7 | 5/5 | 1.00 | 0.36 | 0.44 | 5 | 9.9% | 0.37 | 0.83 | 14.6% | 13.8% | 14.9% | 14.2%/9.4% | 10.2 (interpolated) | pass | 0.035 (unverified) | 0.28 |
| 67 | `cfg_b201` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf15, target=none, stop=atr0.25, exit=120m, side=both | 0/123/0/58 | 181 | 10.9% | 2.1% | 0.82 | -2.0% | 207 | 1.45 | 3.2% | 79.8 | 6/6 | 1.00 | 0.56 | 0.25 | 5 | 4.8% | 0.55 | 0.74 | 9.7% | 8.7% | 9.5% | 9.8%/6.4% | 6.6 (interpolated) | pass | 0.041 (unverified) | 0.28 |
| 68 | `cfg_1d7b` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=conf15, target=half, stop=ext, exit=120m, side=both | 111/17/0/68 | 196 | 7.2% | 1.4% | 0.80 | -1.7% | 414 | 1.42 | 1.1% | 86.2 | 5/5 | 0.80 | 0.34 | 0.45 | 4 | 1.5% | 0.80 | 0.69 | 6.4% | 5.4% | 7.4% | 6.8%/5.3% | 4.7 (interpolated) | pass | 0.062 (unverified) | -0.08 |
| 69 | `cfg_a8be` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=atr0.25, exit=eod, side=both | 72/0/48/80 | 200 | 15.3% | 2.9% | 0.89 | -2.7% | 385 | 1.46 | 6.7% | 88.0 | 4/4 | 1.00 | 0.60 | 0.29 | 4 | 4.9% | 0.64 | 0.58 | 14.1% | 12.8% | 14.4% | 13.5%/10.5% | 8.1 (interpolated) | pass | 0.070 (unverified) | -0.23 |
| 70 | `cfg_ab9f` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=outside, entry=conf15, target=half, stop=ext, exit=eod, side=short | 66/0/3/45 | 114 | 6.4% | 1.2% | 0.82 | -1.5% | 383 | 1.68 | 0.9% | 49.9 | 4/4 | 1.00 | 0.58 | 0.24 | 4 | 0.8% | 0.87 | 0.86 | 5.8% | 5.2% | 7.0% | 6.0%/3.9% | 6.5 (interpolated) | pass | 0.035 (unverified) | 0.20 |
| 71 | `cfg_126e` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf15, target=none, stop=ext, exit=120m, side=short | 0/71/0/58 | 129 | 8.7% | 1.7% | 0.77 | -1.9% | 430 | 1.62 | 1.9% | 56.7 | 6/6 | 1.00 | 0.58 | 0.19 | 4 | 4.1% | 0.51 | 0.91 | 8.1% | 7.5% | 9.9% | 8.2%/6.1% | 7.6 (interpolated) | pass | 0.020 (unverified) | 0.22 |
| 72 | `cfg_fbf7` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=inside, entry=open, target=half, stop=atr0.5, exit=120m, side=short | 182/53/1/17 | 253 | 8.0% | 1.6% | 0.81 | -2.6% | 373 | 1.36 | 2.2% | 111.3 | 4/4 | 0.75 | 0.60 | 0.21 | 5 | 4.6% | 0.42 | 0.43 | 6.7% | 5.3% | 8.6% | 7.1%/5.4% | 4.0 (interpolated) | pass | 0.073 (unverified) | -0.33 |
| 73 | `cfg_b82f` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=any, entry=conf15, target=half, stop=ext, exit=120m, side=short | 110/18/0/71 | 199 | 6.1% | 1.2% | 0.87 | -1.3% | 301 | 1.45 | 1.1% | 87.1 | 5/5 | 0.80 | 0.82 | 0.05 | 4 | 3.4% | 0.44 | 0.64 | 5.0% | 4.1% | 6.3% | 5.5%/4.3% | 4.2 (interpolated) | pass | 0.062 (unverified) | 0.09 |
| 74 | `cfg_a03e` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=none, gap_loc=any, entry=conf15, target=none, stop=atr0.25, exit=eod, side=long | 0/0/44/60 | 104 | 12.4% | 2.4% | 0.76 | -4.3% | 440 | 1.62 | 4.0% | 45.8 | 4/4 | 1.00 | 0.56 | 0.20 | 4 | 6.0% | 0.51 | 0.92 | 11.7% | 11.2% | 12.6% | 11.6%/8.5% | 11.9 (interpolated) | pass | 0.026 (unverified) | -0.32 |
| 75 | `cfg_041f` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=any, entry=conf15, target=none, stop=ext, exit=120m, side=short | 0/71/0/59 | 130 | 8.8% | 1.7% | 0.75 | -2.8% | 306 | 1.56 | 1.9% | 57.2 | 5/5 | 1.00 | 0.41 | 0.34 | 4 | 3.9% | 0.55 | 0.93 | 7.9% | 7.3% | 9.5% | 7.6%/5.3% | 7.6 (interpolated) | pass | 0.021 (unverified) | 0.15 |
| 76 | `cfg_dcbd` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=any, entry=conf15, target=half, stop=ext, exit=eod, side=short | 61/0/3/54 | 118 | 6.8% | 1.3% | 0.89 | -1.2% | 326 | 1.66 | 1.3% | 51.7 | 4/4 | 1.00 | 0.65 | 0.24 | 3 | 2.8% | 0.57 | 0.73 | 6.1% | 5.5% | 7.7% | 6.3%/4.9% | 6.9 (interpolated) | pass | 0.048 (unverified) | -0.26 |
| 77 | `cfg_e7da` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=none, gap_loc=any, entry=conf15, target=full, stop=ext, exit=eod, side=both | 117/0/22/167 | 306 | 15.9% | 3.0% | 0.78 | -3.8% | 214 | 1.34 | 5.4% | 134.8 | 5/5 | 1.00 | 0.65 | 0.13 | 5 | 11.4% | 0.27 | 0.79 | 13.9% | 12.5% | 18.0% | 15.0%/11.2% | 5.7 (interpolated) | pass | 0.047 (unverified) | 0.17 |
| 78 | `cfg_be76` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=half, stop=atr0.25, exit=60m, side=both | 76/78/0/23 | 177 | 6.0% | 1.2% | 0.86 | -1.9% | 415 | 1.45 | 1.1% | 77.9 | 4/4 | 0.50 | 0.41 | 0.45 | 4 | 1.8% | 0.69 | 0.54 | 5.1% | 4.2% | 5.6% | 5.3%/4.0% | 4.5 (interpolated) | pass | 0.069 (unverified) | -0.29 |
| 79 | `cfg_1e27` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=none, gap_loc=outside, entry=conf15, target=none, stop=atr0.25, exit=eod, side=both | 0/0/64/75 | 139 | 15.1% | 2.8% | 0.76 | -2.7% | 125 | 1.52 | 6.3% | 61.3 | 4/4 | 1.00 | 0.64 | 0.13 | 5 | 9.0% | 0.38 | 0.87 | 14.3% | 13.6% | 14.8% | 13.5%/9.3% | 10.8 (interpolated) | pass | 0.033 (unverified) | 0.26 |
| 80 | `cfg_f730` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=any, entry=conf15, target=full, stop=ext, exit=eod, side=short | 37/0/19/73 | 129 | 10.0% | 1.9% | 0.83 | -2.3% | 553 | 1.61 | 3.3% | 56.8 | 4/4 | 1.00 | 0.41 | 0.42 | 3 | -0.1% | 1.00 | 0.80 | 9.0% | 8.3% | 10.8% | 8.9%/6.2% | 8.6 (interpolated) | pass | 0.032 (unverified) | -0.14 |
| 81 | `cfg_4667` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf15, target=none, stop=atr0.25, exit=60m, side=both | 0/148/0/33 | 181 | 7.5% | 1.5% | 0.83 | -1.7% | 176 | 1.44 | 1.6% | 79.8 | 5/5 | 0.60 | 0.59 | 0.25 | 5 | 4.5% | 0.39 | 0.70 | 6.6% | 5.2% | 6.6% | 6.9%/5.0% | 4.9 (interpolated) | pass | 0.056 (unverified) | 0.19 |
| 82 | `cfg_49c7` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=none, stop=atr0.25, exit=eod, side=both | 0/0/109/95 | 204 | 17.2% | 3.2% | 0.79 | -4.8% | 218 | 1.42 | 10.6% | 89.8 | 4/4 | 1.00 | 0.62 | 0.18 | 5 | 10.3% | 0.39 | 0.80 | 15.9% | 14.9% | 16.5% | 15.1%/11.3% | 9.1 (interpolated) | pass | 0.039 (unverified) | -0.06 |
| 83 | `cfg_dfa2` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=any, entry=conf15, target=none, stop=ext, exit=eod, side=long | 0/0/83/137 | 220 | 15.5% | 2.9% | 0.76 | -4.4% | 295 | 1.37 | 7.9% | 96.9 | 4/4 | 0.75 | 0.39 | 0.38 | 4 | 9.8% | 0.35 | 0.81 | 14.4% | 13.2% | 15.5% | 13.6%/9.1% | 7.8 (interpolated) | pass | 0.032 (unverified) | 0.25 |
| 84 | `cfg_7c58` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=half, stop=atr0.5, exit=60m, side=both | 77/99/0/1 | 177 | 6.6% | 1.3% | 0.91 | -1.2% | 323 | 1.49 | 1.2% | 77.9 | 4/4 | 0.50 | 0.36 | 0.56 | 4 | 2.4% | 0.64 | 0.50 | 5.6% | 4.7% | 7.5% | 6.0%/4.4% | 4.8 (interpolated) | pass | 0.091 (unverified) | -0.46 |
| 85 | `cfg_f49d` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=none, gap_loc=outside, entry=conf15, target=none, stop=ext, exit=eod, side=both | 0/0/57/82 | 139 | 14.4% | 2.7% | 0.77 | -3.6% | 172 | 1.54 | 5.6% | 61.3 | 4/4 | 1.00 | 0.61 | 0.16 | 5 | 8.5% | 0.39 | 0.90 | 13.8% | 13.0% | 14.2% | 13.1%/10.2% | 11.2 (interpolated) | pass | 0.031 (unverified) | 0.36 |
| 86 | `cfg_d5b0` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=full, stop=atr0.5, exit=eod, side=both | 77/0/89/34 | 200 | 16.2% | 3.1% | 0.86 | -3.1% | 552 | 1.43 | 9.6% | 87.8 | 4/4 | 0.75 | 0.48 | 0.38 | 4 | 5.5% | 0.62 | 0.54 | 15.2% | 13.9% | 17.5% | 14.9%/10.8% | 9.0 (interpolated) | pass | 0.066 (unverified) | -0.43 |
| 87 | `cfg_2ca8` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=none, gap_loc=outside, entry=conf15, target=none, stop=atr0.5, exit=eod, side=both | 0/0/154/55 | 209 | 24.3% | 4.4% | 0.89 | -5.0% | 242 | 1.46 | 13.2% | 92.2 | 4/4 | 1.00 | 0.47 | 0.42 | 4 | 11.4% | 0.53 | 0.61 | 21.8% | 20.3% | 21.5% | 22.1%/15.7% | 11.0 (interpolated) | pass | 0.072 (unverified) | -0.32 |
| 88 | `cfg_7b13` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=none, gap_loc=outside, entry=conf15, target=half, stop=ext, exit=eod, side=both | 94/0/6/92 | 192 | 10.2% | 2.0% | 0.78 | -2.7% | 330 | 1.42 | 2.2% | 84.8 | 4/4 | 0.75 | 0.53 | 0.26 | 4 | 4.6% | 0.54 | 0.79 | 9.2% | 8.1% | 11.0% | 9.2%/6.4% | 6.1 (interpolated) | pass | 0.047 (unverified) | -0.13 |
| 89 | `cfg_c29c` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=outside, entry=conf15, target=half, stop=atr0.25, exit=120m, side=both | 108/48/0/69 | 225 | 8.9% | 1.7% | 0.76 | -3.1% | 429 | 1.34 | 2.2% | 99.3 | 5/5 | 0.80 | 0.60 | 0.16 | 3 | 2.4% | 0.72 | 0.65 | 7.8% | 6.5% | 8.9% | 8.2%/6.1% | 4.9 (interpolated) | pass | 0.050 (unverified) | -0.10 |
| 90 | `cfg_607b` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=conf5, target=none, stop=ext, exit=eod, side=both | 0/0/57/125 | 182 | 14.0% | 2.6% | 0.77 | -3.6% | 409 | 1.56 | 5.9% | 80.7 | 4/4 | 1.00 | 0.54 | 0.23 | 5 | 6.0% | 0.55 | 0.98 | 13.0% | 11.9% | 17.3% | 12.9%/10.0% | 8.3 (interpolated) | pass | 0.018 (unverified) | 0.07 |
| 91 | `cfg_813b` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=inside, entry=open, target=none, stop=atr0.5, exit=120m, side=short | 0/97/0/17 | 114 | 12.8% | 2.4% | 0.78 | -2.5% | 388 | 1.72 | 2.6% | 49.8 | 5/5 | 1.00 | 0.56 | 0.22 | 5 | 4.9% | 0.60 | 0.93 | 12.1% | 11.3% | 13.0% | 11.2%/8.2% | 11.6 (interpolated) | pass | 0.022 (unverified) | 0.34 |
| 92 | `cfg_b6a5` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=any, entry=conf15, target=full, stop=ext, exit=120m, side=long | 45/31/0/47 | 123 | 6.1% | 1.2% | 0.77 | -1.9% | 347 | 1.47 | 1.2% | 54.1 | 6/6 | 0.67 | 0.39 | 0.38 | 3 | 2.1% | 0.66 | 0.70 | 5.5% | 4.8% | 6.3% | 5.6%/4.5% | 6.0 (interpolated) | pass | 0.042 (unverified) | -0.29 |
| 93 | `cfg_4951` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=any, entry=conf15, target=none, stop=atr0.5, exit=eod, side=both | 0/0/158/46 | 204 | 19.2% | 3.6% | 0.78 | -5.1% | 224 | 1.39 | 13.5% | 89.4 | 4/4 | 1.00 | 0.37 | 0.41 | 5 | 10.1% | 0.45 | 0.70 | 18.0% | 17.1% | 18.3% | 18.3%/13.6% | 10.3 (interpolated) | pass | 0.042 (unverified) | -0.57 |
| 94 | `cfg_0eac` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=any, entry=conf15, target=none, stop=ext, exit=120m, side=long | 0/77/0/55 | 132 | 8.2% | 1.6% | 0.83 | -3.0% | 359 | 1.49 | 2.0% | 58.4 | 6/6 | 0.83 | 0.28 | 0.55 | 3 | 3.5% | 0.55 | 0.64 | 7.3% | 6.6% | 7.8% | 7.0%/5.3% | 7.1 (interpolated) | pass | 0.053 (unverified) | 0.02 |
| 95 | `cfg_d015` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=outside, entry=conf15, target=none, stop=ext, exit=60m, side=short | 0/84/0/46 | 130 | 5.6% | 1.1% | 0.84 | -1.4% | 218 | 1.54 | 1.0% | 57.0 | 4/4 | 1.00 | 0.67 | 0.17 | 4 | 3.0% | 0.45 | 0.71 | 5.0% | 4.2% | 6.7% | 5.1%/3.5% | 5.4 (interpolated) | pass | 0.050 (unverified) | -0.15 |
| 96 | `cfg_9357` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=conf5, target=none, stop=atr0.5, exit=eod, side=both | 0/0/136/46 | 182 | 20.6% | 3.8% | 0.78 | -5.4% | 386 | 1.44 | 11.9% | 80.5 | 4/4 | 1.00 | 0.37 | 0.41 | 4 | 11.8% | 0.40 | 0.79 | 19.0% | 16.9% | 21.0% | 18.2%/13.3% | 11.2 (interpolated) | pass | 0.040 (unverified) | -0.11 |
| 97 | `cfg_5c5f` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=outside, entry=conf15, target=none, stop=ext, exit=60m, side=short | 0/83/0/46 | 129 | 5.4% | 1.1% | 0.81 | -1.4% | 218 | 1.53 | 1.0% | 56.5 | 5/5 | 1.00 | 0.57 | 0.24 | 4 | 2.8% | 0.47 | 0.73 | 4.7% | 4.0% | 6.6% | 5.1%/3.7% | 5.3 (interpolated) | pass | 0.044 (unverified) | -0.22 |
| 98 | `cfg_c8b5` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=1.0, gap_loc=any, entry=brk15, target=none, stop=atr0.25, exit=eod, side=both | 0/0/107/108 | 215 | 18.6% | 3.5% | 0.77 | -7.3% | 285 | 1.41 | 9.9% | 93.8 | 3/3 | 1.00 | 0.48 | 0.28 | 4 | 7.3% | 0.58 | 0.76 | 17.1% | 15.7% | 16.9% | 17.8%/13.4% | 9.1 (interpolated) | pass | 0.041 (unverified) | 0.11 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 0.4% / 0.22 / 34 | 4.8% / 2.10 / 44 | 9.2% / 2.39 / 45 | 3.2% / 1.23 / 46 | -0.7% / -0.25 / 35 |
| 2 | 2.0% / 0.68 / 35 | 2.3% / 1.04 / 45 | 9.4% / 1.44 / 52 | 0.9% / 0.64 / 31 | 7.6% / 1.83 / 33 |
| 3 | 1.8% / 0.60 / 40 | 2.4% / 1.06 / 52 | 8.9% / 1.35 / 57 | 0.5% / 0.32 / 37 | 7.8% / 1.88 / 36 |
| 4 | 0.7% / 0.42 / 25 | 2.7% / 1.41 / 38 | 8.6% / 2.26 / 39 | 0.7% / 0.34 / 33 | 2.0% / 0.77 / 25 |
| 5 | 0.8% / 0.45 / 30 | 2.6% / 1.33 / 52 | 8.3% / 2.12 / 46 | 1.0% / 0.45 / 42 | 1.7% / 0.60 / 34 |
| 6 | 2.0% / 0.69 / 40 | 4.6% / 2.02 / 52 | 8.1% / 1.38 / 57 | 0.1% / 0.09 / 37 | 4.3% / 1.15 / 36 |
| 7 | -3.0% / -1.64 / 34 | 4.1% / 2.14 / 44 | 14.9% / 2.68 / 45 | 2.8% / 1.42 / 45 | 0.4% / 0.17 / 34 |
| 8 | -2.3% / -1.35 / 25 | 3.0% / 1.66 / 38 | 14.5% / 2.71 / 39 | 0.4% / 0.30 / 32 | 1.6% / 0.65 / 25 |
| 9 | 0.3% / 0.19 / 34 | 2.3% / 1.42 / 44 | 8.0% / 2.53 / 45 | 1.6% / 0.90 / 45 | -0.3% / -0.12 / 34 |
| 10 | -0.7% / -0.23 / 25 | 5.1% / 2.06 / 38 | 13.3% / 2.17 / 39 | 0.9% / 0.45 / 33 | 3.6% / 0.92 / 25 |
| 11 | 1.5% / 0.54 / 35 | 4.2% / 1.85 / 45 | 8.2% / 1.40 / 52 | 0.4% / 0.29 / 31 | 4.4% / 1.17 / 33 |
| 12 | 3.2% / 1.65 / 19 | -0.2% / -0.19 / 31 | 5.8% / 1.64 / 37 | -0.5% / -0.48 / 27 | 3.0% / 1.38 / 24 |
| 13 | 2.3% / 0.93 / 35 | 1.4% / 0.77 / 45 | 8.2% / 2.00 / 52 | -0.0% / -0.01 / 31 | 1.5% / 0.59 / 33 |
| 14 | 2.9% / 1.14 / 40 | 1.5% / 0.78 / 52 | 7.6% / 1.80 / 57 | -0.3% / -0.21 / 37 | 1.7% / 0.67 / 36 |
| 15 | 0.8% / 0.74 / 30 | 1.1% / 0.93 / 50 | 4.1% / 2.15 / 46 | 1.6% / 1.21 / 41 | 0.2% / 0.12 / 33 |
| 16 | 0.8% / 0.74 / 30 | 0.9% / 0.82 / 47 | 4.3% / 2.28 / 45 | 1.4% / 1.07 / 40 | 0.2% / 0.12 / 33 |
| 17 | -1.5% / -0.52 / 46 | 4.4% / 1.93 / 51 | 10.9% / 1.83 / 62 | 2.1% / 0.99 / 49 | 3.9% / 0.89 / 44 |
| 18 | 4.0% / 2.00 / 28 | -0.4% / -0.36 / 44 | 5.7% / 1.55 / 46 | -0.4% / -0.38 / 35 | 3.0% / 1.37 / 31 |
| 19 | 0.9% / 0.64 / 24 | 0.3% / 0.33 / 35 | 5.8% / 2.68 / 36 | -1.3% / -1.49 / 26 | 2.1% / 1.45 / 23 |
| 20 | 0.9% / 0.63 / 29 | 0.6% / 0.56 / 44 | 6.1% / 2.74 / 41 | -1.1% / -1.22 / 33 | 1.5% / 0.99 / 30 |
| 21 | -2.4% / -0.94 / 41 | 3.7% / 1.62 / 57 | 10.6% / 1.78 / 63 | 0.8% / 0.46 / 45 | 4.4% / 1.05 / 43 |
| 22 | 2.0% / 0.78 / 41 | 1.7% / 0.74 / 58 | 6.4% / 1.47 / 63 | 0.8% / 0.36 / 44 | 2.0% / 0.67 / 40 |
| 23 | 1.2% / 0.75 / 26 | 1.0% / 1.16 / 23 | 2.3% / 1.23 / 21 | -0.5% / -0.35 / 24 | 2.4% / 2.20 / 19 |
| 24 | 0.5% / 0.29 / 20 | 0.0% / 0.01 / 33 | 9.6% / 1.93 / 38 | 2.1% / 1.25 / 32 | 0.6% / 0.22 / 26 |
| 25 | -0.4% / -0.09 / 41 | 6.1% / 2.01 / 58 | 8.4% / 1.28 / 63 | 1.1% / 0.46 / 44 | 3.3% / 0.74 / 40 |
| 26 | 0.3% / 0.39 / 29 | 0.9% / 0.92 / 44 | 4.7% / 2.39 / 41 | -0.9% / -1.03 / 33 | 1.2% / 0.91 / 30 |
| 27 | 2.3% / 0.54 / 41 | 3.2% / 1.07 / 58 | 7.3% / 1.07 / 63 | 1.4% / 0.61 / 44 | 4.4% / 0.96 / 40 |
| 28 | 1.4% / 1.20 / 30 | 0.8% / 0.65 / 50 | 3.6% / 1.76 / 46 | 1.5% / 1.08 / 41 | 0.4% / 0.22 / 33 |
| 29 | -1.6% / -0.54 / 41 | 0.7% / 0.32 / 57 | 10.8% / 1.68 / 63 | 1.0% / 0.55 / 45 | 7.1% / 1.56 / 43 |
| 30 | -0.4% / -0.16 / 34 | 4.6% / 1.89 / 44 | 6.9% / 1.78 / 45 | 2.9% / 1.08 / 46 | -1.1% / -0.35 / 35 |
| 31 | 0.5% / 0.15 / 36 | 2.9% / 1.09 / 45 | 9.6% / 1.39 / 56 | 0.4% / 0.19 / 37 | 9.1% / 1.66 / 35 |
| 32 | 0.5% / 0.16 / 25 | 3.8% / 1.49 / 38 | 8.3% / 1.34 / 39 | 1.2% / 0.55 / 33 | 4.0% / 1.06 / 25 |
| 33 | 3.2% / 1.56 / 30 | 0.3% / 0.26 / 38 | 6.8% / 1.60 / 45 | 0.6% / 0.50 / 33 | 0.1% / 0.06 / 26 |
| 34 | 0.6% / 0.18 / 36 | 4.6% / 1.79 / 49 | 6.1% / 1.03 / 55 | 1.0% / 0.48 / 34 | 5.1% / 1.23 / 33 |
| 35 | 2.4% / 1.31 / 20 | 0.3% / 0.28 / 24 | 6.3% / 1.53 / 29 | 0.9% / 0.85 / 22 | -0.2% / -0.11 / 13 |
| 36 | 1.4% / 1.20 / 30 | 0.7% / 0.55 / 47 | 3.7% / 1.82 / 45 | 1.3% / 0.94 / 40 | 0.4% / 0.19 / 33 |
| 37 | 0.3% / 0.39 / 29 | 0.8% / 0.88 / 42 | 4.7% / 2.39 / 41 | -1.0% / -1.14 / 32 | 1.2% / 0.91 / 30 |
| 38 | -0.4% / -0.09 / 41 | 5.8% / 1.91 / 59 | 8.4% / 1.28 / 63 | 0.6% / 0.25 / 46 | 5.0% / 0.95 / 44 |
| 39 | -1.6% / -0.54 / 41 | 0.6% / 0.31 / 54 | 10.7% / 1.67 / 62 | 0.8% / 0.45 / 44 | 7.1% / 1.56 / 43 |
| 40 | 1.5% / 0.70 / 30 | 1.5% / 0.83 / 42 | 7.1% / 1.87 / 42 | 0.2% / 0.13 / 27 | 0.6% / 0.28 / 29 |
| 41 | 3.0% / 1.18 / 38 | 2.4% / 1.29 / 38 | 5.7% / 1.27 / 47 | 0.7% / 0.46 / 38 | 0.7% / 0.27 / 36 |
| 42 | -0.5% / -0.14 / 21 | 5.0% / 2.10 / 25 | 4.9% / 1.15 / 28 | 2.2% / 1.05 / 25 | 3.1% / 0.85 / 33 |
| 43 | -2.0% / -0.64 / 34 | 6.0% / 2.17 / 44 | 13.8% / 2.11 / 45 | 3.7% / 1.22 / 46 | 1.0% / 0.26 / 35 |
| 44 | 3.8% / 1.39 / 58 | 1.9% / 0.91 / 62 | 7.3% / 1.55 / 75 | 0.4% / 0.28 / 54 | 0.1% / 0.06 / 57 |
| 45 | 2.1% / 0.95 / 35 | 1.5% / 0.80 / 49 | 6.6% / 1.68 / 47 | -0.1% / -0.09 / 33 | 0.9% / 0.37 / 32 |
| 46 | -1.1% / -0.54 / 25 | 1.8% / 0.92 / 38 | 9.8% / 1.76 / 39 | 0.6% / 0.35 / 32 | 3.6% / 1.33 / 25 |
| 47 | 0.7% / 0.55 / 34 | 1.1% / 0.94 / 44 | 4.7% / 2.40 / 45 | 2.1% / 1.17 / 46 | -0.8% / -0.35 / 35 |
| 48 | 2.7% / 1.55 / 20 | -0.9% / -0.70 / 38 | 3.1% / 0.83 / 38 | 2.3% / 1.24 / 30 | 2.2% / 0.90 / 20 |
| 49 | 2.7% / 1.55 / 20 | -0.9% / -0.70 / 38 | 3.1% / 0.83 / 38 | 2.1% / 1.11 / 31 | 3.3% / 1.12 / 23 |
| 50 | 0.9% / 0.38 / 46 | 4.8% / 1.93 / 51 | 5.2% / 1.22 / 62 | 2.5% / 0.96 / 50 | 0.0% / 0.02 / 45 |
| 51 | 1.0% / 0.28 / 25 | 3.5% / 1.28 / 38 | 8.4% / 1.24 / 39 | 0.4% / 0.17 / 33 | 8.3% / 1.67 / 25 |
| 52 | -0.8% / -0.27 / 25 | 1.3% / 0.58 / 38 | 10.7% / 1.86 / 39 | -0.0% / 0.01 / 32 | 5.0% / 1.46 / 25 |
| 53 | 0.2% / 0.06 / 26 | 5.6% / 2.31 / 18 | 4.4% / 1.02 / 24 | 0.7% / 0.38 / 18 | 4.2% / 1.27 / 18 |
| 54 | 0.8% / 0.33 / 36 | 1.9% / 0.88 / 45 | 6.6% / 1.57 / 56 | -0.1% / -0.03 / 37 | 3.0% / 0.92 / 35 |
| 55 | 2.3% / 1.41 / 20 | 0.6% / 0.40 / 33 | 3.2% / 0.86 / 38 | 3.0% / 1.37 / 32 | 0.6% / 0.21 / 27 |
| 56 | 3.0% / 0.70 / 36 | 2.5% / 0.98 / 49 | 6.1% / 0.97 / 55 | 1.4% / 0.62 / 34 | 6.2% / 1.41 / 33 |
| 57 | 0.7% / 0.32 / 35 | 3.5% / 1.77 / 49 | 5.8% / 1.15 / 47 | 0.6% / 0.54 / 33 | 1.0% / 0.46 / 32 |
| 58 | 0.8% / 0.35 / 30 | 2.2% / 1.07 / 42 | 6.1% / 1.07 / 42 | 1.1% / 0.79 / 27 | 3.9% / 1.43 / 29 |
| 59 | 1.0% / 0.79 / 18 | -0.8% / -0.78 / 34 | 4.5% / 1.27 / 30 | 2.1% / 1.12 / 31 | 2.3% / 0.93 / 17 |
| 60 | 0.7% / 0.40 / 20 | -0.7% / -0.49 / 36 | 8.7% / 1.75 / 38 | 1.1% / 0.81 / 31 | 1.6% / 0.56 / 23 |
| 61 | 0.6% / 0.49 / 34 | 0.9% / 0.87 / 44 | 4.4% / 2.32 / 45 | 1.1% / 0.76 / 45 | -0.6% / -0.33 / 34 |
| 62 | 2.3% / 1.43 / 36 | 0.9% / 0.76 / 55 | 2.3% / 0.92 / 53 | 1.3% / 0.89 / 40 | 1.4% / 0.56 / 36 |
| 63 | 1.2% / 0.54 / 36 | 1.6% / 0.75 / 55 | 5.3% / 1.32 / 53 | 1.1% / 0.49 / 40 | 1.3% / 0.48 / 36 |
| 64 | 0.3% / 0.12 / 30 | 3.0% / 1.53 / 42 | 6.0% / 1.23 / 42 | 0.8% / 0.74 / 27 | 1.2% / 0.52 / 29 |
| 65 | 0.6% / 0.26 / 35 | 2.4% / 1.10 / 49 | 5.7% / 0.97 / 47 | 0.5% / 0.39 / 33 | 4.0% / 1.48 / 32 |
| 66 | 0.3% / 0.10 / 31 | 5.6% / 2.10 / 28 | 2.3% / 0.53 / 37 | 1.4% / 0.62 / 29 | 5.2% / 1.14 / 37 |
| 67 | 0.9% / 0.44 / 31 | 1.6% / 0.86 / 46 | 5.8% / 1.54 / 45 | 1.2% / 0.57 / 30 | 1.0% / 0.40 / 29 |
| 68 | 0.7% / 0.45 / 36 | 1.3% / 1.15 / 46 | 5.7% / 1.92 / 51 | -0.9% / -1.16 / 30 | 0.4% / 0.27 / 33 |
| 69 | -1.6% / -0.67 / 30 | 1.5% / 0.76 / 50 | 9.8% / 1.71 / 46 | 1.8% / 1.03 / 41 | 3.1% / 1.06 / 33 |
| 70 | 0.6% / 0.58 / 16 | 0.3% / 0.34 / 30 | 5.5% / 1.94 / 31 | 0.1% / 0.10 / 21 | -0.1% / -0.11 / 16 |
| 71 | 1.0% / 0.79 / 18 | -0.8% / -0.78 / 34 | 4.5% / 1.27 / 30 | 1.8% / 0.96 / 30 | 2.1% / 0.89 / 17 |
| 72 | 2.1% / 1.10 / 52 | 1.2% / 0.76 / 47 | 3.3% / 1.45 / 42 | 0.4% / 0.23 / 65 | 0.8% / 0.43 / 47 |
| 73 | 2.0% / 1.32 / 34 | -0.7% / -0.76 / 46 | 2.6% / 1.38 / 44 | 0.2% / 0.25 / 46 | 1.8% / 1.36 / 29 |
| 74 | -3.0% / -0.97 / 26 | 3.9% / 1.78 / 18 | 4.8% / 1.07 / 24 | 0.4% / 0.28 / 18 | 6.0% / 1.67 / 18 |
| 75 | 0.6% / 0.53 / 18 | 0.7% / 0.51 / 29 | 4.7% / 1.36 / 30 | 3.1% / 1.37 / 32 | -0.5% / -0.19 / 21 |
| 76 | 1.2% / 0.92 / 17 | -0.1% / -0.08 / 27 | 3.8% / 1.57 / 29 | -0.4% / -0.38 / 27 | 2.0% / 1.58 / 18 |
| 77 | 4.3% / 1.27 / 58 | 3.5% / 1.39 / 62 | 4.0% / 0.66 / 75 | 0.5% / 0.30 / 54 | 2.7% / 0.68 / 57 |
| 78 | 0.7% / 0.76 / 29 | 0.7% / 0.67 / 44 | 4.1% / 1.97 / 41 | -0.9% / -0.99 / 33 | 1.4% / 0.88 / 30 |
| 79 | 1.4% / 0.41 / 27 | 2.3% / 1.15 / 28 | 5.6% / 0.91 / 38 | 0.1% / 0.10 / 22 | 4.9% / 1.30 / 24 |
| 80 | -1.4% / -1.63 / 18 | 0.1% / 0.08 / 29 | 10.2% / 2.25 / 30 | 2.1% / 1.25 / 32 | -0.9% / -0.48 / 20 |
| 81 | 2.0% / 1.34 / 31 | 0.7% / 0.66 / 46 | 2.9% / 1.28 / 45 | 0.9% / 0.64 / 30 | 0.9% / 0.38 / 29 |
| 82 | 2.1% / 0.55 / 30 | 4.0% / 1.37 / 52 | 6.3% / 1.02 / 46 | 1.7% / 0.69 / 42 | 2.1% / 0.54 / 34 |
| 83 | 4.2% / 0.89 / 42 | 5.2% / 1.86 / 42 | 4.0% / 0.88 / 46 | -1.4% / -0.69 / 38 | 2.7% / 0.62 / 52 |
| 84 | 0.9% / 0.98 / 29 | 0.7% / 0.72 / 44 | 4.1% / 1.96 / 41 | -0.8% / -0.74 / 33 | 1.5% / 0.93 / 30 |
| 85 | 0.9% / 0.27 / 27 | 4.0% / 1.79 / 28 | 5.4% / 0.96 / 38 | 0.2% / 0.13 / 22 | 3.3% / 0.91 / 24 |
| 86 | -1.4% / -0.49 / 30 | 0.2% / 0.09 / 50 | 10.1% / 1.72 / 46 | 1.0% / 0.49 / 41 | 5.8% / 1.56 / 33 |
| 87 | 2.1% / 0.51 / 36 | 2.7% / 0.85 / 45 | 6.9% / 0.94 / 56 | -0.6% / -0.23 / 37 | 11.6% / 1.85 / 35 |
| 88 | 1.8% / 0.78 / 35 | 0.6% / 0.49 / 42 | 5.4% / 1.35 / 52 | -2.2% / -1.98 / 30 | 4.3% / 1.53 / 33 |
| 89 | 1.9% / 0.80 / 40 | -0.5% / -0.34 / 51 | 6.4% / 1.93 / 57 | -1.8% / -1.56 / 37 | 2.9% / 1.13 / 40 |
| 90 | 0.2% / 0.07 / 31 | 2.1% / 1.13 / 40 | 7.5% / 1.54 / 43 | 0.0% / 0.02 / 39 | 3.7% / 0.81 / 29 |
| 91 | 1.0% / 0.40 / 26 | 1.4% / 0.84 / 24 | 7.6% / 1.45 / 21 | 0.9% / 0.39 / 24 | 1.5% / 0.54 / 19 |
| 92 | -0.1% / -0.05 / 21 | 2.0% / 1.49 / 24 | 3.9% / 1.99 / 26 | 0.7% / 0.63 / 21 | -0.5% / -0.28 / 31 |
| 93 | 0.1% / 0.06 / 34 | 3.9% / 1.30 / 44 | 8.2% / 1.19 / 45 | 2.4% / 0.70 / 46 | 3.3% / 0.67 / 35 |
| 94 | 0.1% / 0.05 / 21 | 4.5% / 2.18 / 25 | 4.0% / 2.03 / 28 | -0.5% / -0.28 / 25 | -0.1% / -0.03 / 33 |
| 95 | 0.7% / 0.67 / 18 | -0.0% / -0.04 / 34 | 2.5% / 1.49 / 30 | 2.0% / 1.51 / 31 | 0.4% / 0.24 / 17 |
| 96 | 1.6% / 0.38 / 31 | 4.0% / 1.35 / 40 | 7.9% / 1.09 / 43 | -0.5% / -0.15 / 39 | 6.3% / 1.07 / 29 |
| 97 | 0.7% / 0.67 / 18 | -0.0% / -0.04 / 34 | 2.5% / 1.49 / 30 | 1.9% / 1.38 / 30 | 0.4% / 0.24 / 17 |
| 98 | -0.6% / -0.13 / 35 | 3.3% / 1.16 / 51 | 10.6% / 1.46 / 48 | 3.2% / 1.16 / 44 | 1.1% / 0.25 / 37 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_1780` | 3 | 0.84 | 0.89/0.92 | 0.81/0.85 |
| 1 | `cfg_1d7b` | 3 | 0.81 | 0.75/0.80 | 0.45/0.58 |
| 2 | `cfg_63de` | 10 | 0.88 | 0.82/0.89 | 0.68/0.80 |
| 3 | `cfg_88bf` | 4 | 0.92 | 0.93/0.93 | 0.86/0.87 |
| 4 | `cfg_b83e` | 7 | 0.82 | 0.68/0.87 | 0.38/0.65 |
| 5 | `cfg_07ee` | 5 | 0.86 | 0.84/0.94 | 0.71/0.90 |
| 6 | `cfg_7b13` | 8 | 0.85 | 0.78/0.85 | 0.51/0.67 |
| 7 | `cfg_74a8` | 11 | 0.80 | 0.74/0.88 | 0.65/0.67 |
| 8 | `cfg_0d71` | 2 | 0.94 | 0.92/0.92 | 0.66/0.66 |
| 9 | `cfg_0eac` | 1 | n/a | n/a/n/a | n/a/n/a |
| 10 | `cfg_11b2` | 2 | 0.95 | 0.95/0.95 | 0.90/0.90 |
| 11 | `cfg_fe0b` | 2 | 1.00 | 1.00/1.00 | 0.99/0.99 |
| 12 | `cfg_f607` | 12 | 0.90 | 0.86/0.92 | 0.60/0.66 |
| 13 | `cfg_13a4` | 1 | n/a | n/a/n/a | n/a/n/a |
| 14 | `cfg_a56b` | 4 | 0.88 | 0.92/0.97 | 0.83/0.89 |
| 15 | `cfg_d853` | 8 | 0.85 | 0.88/0.93 | 0.66/0.80 |
| 16 | `cfg_3eb1` | 8 | 0.82 | 0.83/0.92 | 0.56/0.74 |
| 17 | `cfg_b030` | 2 | 0.88 | 0.89/0.89 | 0.63/0.63 |
| 18 | `cfg_fa72` | 13 | 0.80 | 0.80/0.91 | 0.60/0.74 |
| 19 | `cfg_8241` | 5 | 0.84 | 0.87/0.93 | 0.70/0.88 |
| 20 | `cfg_7908` | 6 | 0.88 | 0.91/0.95 | 0.77/0.80 |
| 21 | `cfg_d2b0` | 8 | 0.92 | 0.94/0.96 | 0.81/0.88 |
| 22 | `cfg_2ca8` | 1 | n/a | n/a/n/a | n/a/n/a |
| 23 | `cfg_372a` | 2 | 0.86 | 0.87/0.87 | 0.87/0.87 |
| 24 | `cfg_5d3f` | 4 | 0.88 | 0.84/0.93 | 0.55/0.75 |
| 25 | `cfg_e8b0` | 5 | 0.85 | 0.90/0.94 | 0.62/0.73 |
| 26 | `cfg_e65c` | 4 | 0.88 | 0.95/0.96 | 0.87/0.87 |
| 27 | `cfg_aff0` | 4 | 0.96 | 0.96/0.96 | 0.89/0.89 |
| 28 | `cfg_a44a` | 3 | 0.85 | 0.86/0.89 | 0.66/0.74 |
| 29 | `cfg_cbfd` | 7 | 0.88 | 0.76/0.92 | 0.48/0.71 |
| 30 | `cfg_b82f` | 9 | 0.84 | 0.75/0.86 | 0.57/0.68 |
| 31 | `cfg_9804` | 2 | 0.89 | 0.91/0.91 | 0.81/0.81 |
| 32 | `cfg_eb44` | 2 | 0.93 | 0.93/0.93 | 0.78/0.78 |
| 33 | `cfg_c6a1` | 3 | 0.80 | 0.79/0.80 | 0.67/0.74 |
| 34 | `cfg_9f4f` | 4 | 0.90 | 0.86/0.95 | 0.82/0.90 |
| 35 | `cfg_ecbb` | 2 | 0.97 | 0.98/0.98 | 0.94/0.94 |
| 36 | `cfg_549a` | 4 | 0.84 | 0.93/0.95 | 0.86/0.87 |
| 37 | `cfg_d015` | 2 | 1.00 | 1.00/1.00 | 0.99/0.99 |
| 38 | `cfg_607b` | 1 | n/a | n/a/n/a | n/a/n/a |
| 39 | `cfg_7ba9` | 4 | 0.82 | 0.76/0.79 | 0.53/0.66 |
| 40 | `cfg_a535` | 4 | 0.91 | 0.91/0.91 | 0.83/0.84 |
| 41 | `cfg_6d6c` | 1 | n/a | n/a/n/a | n/a/n/a |
| 42 | `cfg_be76` | 6 | 0.92 | 0.91/0.96 | 0.81/0.92 |
| 43 | `cfg_813b` | 1 | n/a | n/a/n/a | n/a/n/a |
| 44 | `cfg_c212` | 4 | 0.91 | 0.92/0.97 | 0.81/0.81 |
| 45 | `cfg_9357` | 1 | n/a | n/a/n/a | n/a/n/a |
| 46 | `cfg_d1d9` | 3 | 0.95 | 0.96/0.98 | 0.83/0.89 |
| 47 | `cfg_a03e` | 1 | n/a | n/a/n/a | n/a/n/a |
| 48 | `cfg_a2c4` | 2 | 0.93 | 0.94/0.94 | 0.82/0.82 |
| 49 | `cfg_a9d2` | 2 | 0.98 | 0.99/0.99 | 0.95/0.95 |
| 50 | `cfg_b6a5` | 1 | n/a | n/a/n/a | n/a/n/a |
| 51 | `cfg_c8b5` | 1 | n/a | n/a/n/a | n/a/n/a |
| 52 | `cfg_dfa2` | 1 | n/a | n/a/n/a | n/a/n/a |
| 53 | `cfg_e7da` | 1 | n/a | n/a/n/a | n/a/n/a |
| 54 | `cfg_f730` | 1 | n/a | n/a/n/a | n/a/n/a |
| 55 | `cfg_fbf7` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 9.019e-04 over 11664 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 669.0, participation ratio 26.2, 95%-variance components 182 (rank bound T = 1259); raw grid 11664; raw + known prior 188100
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
