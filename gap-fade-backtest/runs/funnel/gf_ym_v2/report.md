# Screening funnel -- gf_ym_v2 (development stages only)

- Code: `a8678d3211a9` (dirty working tree: True, diff sha256 `2ea3898df538`)
- Config: `configs/funnel/gf_funnel_ym_v2.yaml` sha256 `0920753d74ec85c1`; seed 2026121307
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'YM': '2026-10-16', 'ES': '2026-10-16'}
- Frozen manifest sha256: `b3072dae7e2e9543` (116 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- Gap-fade v1 (11,664 configs) was scored on YM 2023-2024 and its validation passers chose this v2 grid, so a v2 validation pass is weak evidence: 2023-2024 is selection data for this run. YM 2023-2024 also gated many other families and the researcher has read those results. Only the holdout can confirm a v2 result.
- Holdout 2025+ previously inspected: **False** -- No metrics of this gap-fade engine have been computed on YM 2025+. Other families were scored there, so the researcher has seen how that period treated intraday trading.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 4608 | 4608 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 4608 | 4608 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 4608 | 1720 | 2888 | 0 |  | 0 | 37.33 | 37.33 |  |
| 3 performance & risk | hard_gate | 1720 | 295 | 1425 | 0 |  | 0 | 6.40 | 17.15 |  |
| 4 parameter stability | hard_gate | 295 | 295 | 0 | 0 |  | 0 | 6.40 | 100.00 |  |
| 5 time stability | hard_gate | 295 | 295 | 0 | 0 |  | 286 | 6.40 | 100.00 |  |
| 6 deduplication | dedup | 295 | 116 |  |  | 179 |  | 2.52 | 39.32 | best 2 per cluster |
| 7 execution stress | hard_gate | 116 | 116 | 0 | 0 |  | 0 | 2.52 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 116 |  |  |  |  |  |  |  | diagnostic only: unverified: 116 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 2888 |
| s2:hard_reject:years_with_>=10_trades | 1656 |
| s3:hard_reject:net_return | 194 |
| s3:hard_reject:sharpe | 1425 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | target/time/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_0079` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=none, plan=none, exit=eod | 0/0/86/155 | 241 | 30.5% | 5.5% | 1.26 | -4.1% | 119 | 1.82 | 8.6% | 106.1 | 5/5 | 1.00 | 1.02 | 0.24 | 5 | 18.7% | 0.39 | 0.51 | 29.2% | 27.6% | 28.7% | 27.4%/21.8% | 12.0 (interpolated) | pass | 0.839 (unverified) | 0.39 |
| 2 | `cfg_33f3` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=none, plan=none, exit=eod | 0/0/85/151 | 236 | 28.0% | 5.1% | 1.23 | -4.1% | 112 | 1.78 | 8.5% | 103.8 | 6/6 | 1.00 | 1.01 | 0.22 | 5 | 19.2% | 0.32 | 0.52 | 26.7% | 25.1% | 26.3% | 24.6%/19.5% | 11.5 (interpolated) | pass | 0.812 (unverified) | 0.52 |
| 3 | `cfg_c328` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf15, stop=atr0.25, side=both, filter=none, plan=full, exit=eod | 98/0/30/86 | 214 | 23.3% | 4.3% | 1.12 | -4.6% | 173 | 1.66 | 5.5% | 94.4 | 6/6 | 1.00 | 0.93 | 0.19 | 5 | 13.1% | 0.40 | 0.56 | 21.7% | 20.1% | 22.7% | 20.8%/17.1% | 10.6 (interpolated) | pass | 0.695 (unverified) | 0.30 |
| 4 | `cfg_49c8` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf15, stop=atr0.25, side=both, filter=none, plan=full, exit=eod | 97/0/30/86 | 213 | 23.2% | 4.3% | 1.12 | -4.6% | 173 | 1.66 | 5.5% | 93.9 | 7/7 | 1.00 | 0.93 | 0.19 | 5 | 13.1% | 0.40 | 0.57 | 21.7% | 20.1% | 22.9% | 21.0%/17.1% | 10.6 (interpolated) | pass | 0.694 (unverified) | 0.31 |
| 5 | `cfg_0d6e` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=with, plan=none, exit=eod | 0/0/67/122 | 189 | 25.8% | 4.7% | 1.21 | -3.2% | 176 | 1.96 | 6.5% | 83.6 | 5/5 | 1.00 | 1.02 | 0.19 | 5 | 14.8% | 0.43 | 0.58 | 23.2% | 22.2% | 25.1% | 22.4%/17.0% | 12.8 (interpolated) | pass | 0.804 (unverified) | 0.47 |
| 6 | `cfg_660b` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=with, plan=none, exit=eod | 0/0/66/118 | 184 | 22.9% | 4.2% | 1.17 | -3.2% | 176 | 1.89 | 6.4% | 81.1 | 6/6 | 1.00 | 0.98 | 0.19 | 5 | 12.7% | 0.41 | 0.58 | 21.5% | 20.0% | 22.5% | 20.3%/15.6% | 12.2 (interpolated) | pass | 0.765 (unverified) | 0.60 |
| 7 | `cfg_88ae` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf15, stop=atr0.25, side=both, filter=no_mon, plan=be50, exit=120m | 45/51/0/78 | 174 | 13.3% | 2.5% | 1.08 | -2.1% | 337 | 1.76 | 1.9% | 76.5 | 6/6 | 1.00 | 0.79 | 0.29 | 4 | 3.5% | 0.73 | 0.57 | 12.5% | 11.5% | 13.6% | 11.9%/9.8% | 8.2 (interpolated) | pass | 0.670 (unverified) | 0.58 |
| 8 | `cfg_2fb6` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf15, stop=atr0.25, side=both, filter=no_mon, plan=be50, exit=120m | 44/51/0/78 | 173 | 13.3% | 2.5% | 1.08 | -2.1% | 337 | 1.76 | 1.9% | 76.1 | 7/7 | 1.00 | 0.80 | 0.27 | 4 | 3.4% | 0.73 | 0.57 | 12.4% | 11.5% | 13.8% | 12.2%/10.3% | 8.3 (interpolated) | pass | 0.667 (unverified) | 0.60 |
| 9 | `cfg_073f` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=none, plan=full, exit=eod | 83/0/15/116 | 214 | 17.6% | 3.3% | 1.07 | -3.5% | 200 | 1.64 | 3.9% | 94.7 | 5/5 | 1.00 | 1.02 | 0.05 | 5 | 9.5% | 0.46 | 0.63 | 16.3% | 15.1% | 19.8% | 16.1%/12.9% | 8.6 (interpolated) | pass | 0.658 (unverified) | 0.21 |
| 10 | `cfg_ab70` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=with, plan=none, exit=eod | 0/0/56/93 | 149 | 21.4% | 4.0% | 1.20 | -3.2% | 272 | 2.06 | 5.3% | 66.4 | 5/5 | 1.00 | 1.10 | 0.09 | 5 | 12.9% | 0.40 | 0.58 | 20.5% | 19.7% | 21.7% | 19.5%/15.5% | 14.1 (interpolated) | pass | 0.798 (unverified) | 0.82 |
| 11 | `cfg_bd0d` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=none, plan=full, exit=eod | 82/0/15/116 | 213 | 17.5% | 3.3% | 1.07 | -3.5% | 200 | 1.64 | 3.9% | 94.3 | 6/6 | 1.00 | 1.02 | 0.04 | 5 | 9.5% | 0.46 | 0.63 | 16.3% | 15.1% | 19.9% | 15.8%/13.5% | 8.7 (interpolated) | pass | 0.655 (unverified) | 0.24 |
| 12 | `cfg_edbe` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf15, stop=atr0.25, side=both, filter=no_mon, plan=full, exit=eod | 84/0/22/68 | 174 | 19.3% | 3.6% | 1.05 | -3.5% | 153 | 1.69 | 4.4% | 76.6 | 6/6 | 1.00 | 0.94 | 0.11 | 4 | 9.5% | 0.48 | 0.63 | 18.3% | 17.3% | 18.8% | 17.6%/14.3% | 11.6 (interpolated) | pass | 0.629 (unverified) | 0.46 |
| 13 | `cfg_9f9e` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=no_mon, plan=full, exit=eod | 74/0/10/90 | 174 | 16.4% | 3.1% | 1.09 | -3.5% | 260 | 1.76 | 3.0% | 77.1 | 5/5 | 1.00 | 1.03 | 0.06 | 5 | 8.4% | 0.49 | 0.61 | 15.6% | 14.7% | 17.6% | 14.9%/12.8% | 10.1 (interpolated) | pass | 0.686 (unverified) | 0.31 |
| 14 | `cfg_b277` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=no_mon, plan=full, exit=eod | 73/0/10/90 | 173 | 16.4% | 3.1% | 1.09 | -3.5% | 260 | 1.76 | 3.0% | 76.6 | 6/6 | 1.00 | 1.04 | 0.06 | 5 | 8.4% | 0.49 | 0.61 | 15.5% | 14.7% | 17.7% | 14.7%/11.8% | 10.1 (interpolated) | pass | 0.686 (unverified) | 0.34 |
| 15 | `cfg_e2d8` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf15, stop=atr0.25, side=both, filter=no_mon, plan=full, exit=eod | 83/0/22/68 | 173 | 19.3% | 3.6% | 1.05 | -3.5% | 153 | 1.69 | 4.4% | 76.1 | 7/7 | 1.00 | 0.97 | 0.08 | 4 | 9.4% | 0.48 | 0.63 | 18.2% | 17.3% | 19.3% | 17.0%/14.0% | 11.7 (interpolated) | pass | 0.628 (unverified) | 0.47 |
| 16 | `cfg_7550` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=no_mon, plan=none, exit=eod | 0/0/70/124 | 194 | 28.2% | 5.1% | 1.26 | -4.4% | 251 | 1.96 | 7.1% | 85.9 | 5/5 | 1.00 | 0.89 | 0.38 | 5 | 15.1% | 0.47 | 0.53 | 26.5% | 24.3% | 27.0% | 25.7%/19.3% | 13.5 (interpolated) | pass | 0.843 (unverified) | 0.40 |
| 17 | `cfg_b639` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=none, plan=none, exit=eod | 0/0/73/125 | 198 | 26.5% | 4.8% | 1.24 | -3.7% | 109 | 1.91 | 7.2% | 87.6 | 5/5 | 1.00 | 1.04 | 0.20 | 5 | 15.9% | 0.40 | 0.53 | 24.9% | 23.9% | 24.6% | 23.2%/17.7% | 12.8 (interpolated) | pass | 0.829 (unverified) | 0.64 |
| 18 | `cfg_954a` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=no_mon, plan=be50, exit=120m | 43/34/0/97 | 174 | 10.7% | 2.1% | 1.08 | -2.0% | 163 | 1.71 | 1.5% | 77.0 | 5/5 | 1.00 | 0.93 | 0.15 | 4 | 6.7% | 0.38 | 0.55 | 9.8% | 8.8% | 11.4% | 9.5%/8.0% | 6.9 (interpolated) | pass | 0.663 (unverified) | 0.48 |
| 19 | `cfg_faa9` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=no_mon, plan=be50, exit=120m | 42/34/0/97 | 173 | 10.6% | 2.0% | 1.08 | -2.0% | 163 | 1.71 | 1.5% | 76.5 | 6/6 | 1.00 | 0.99 | 0.09 | 4 | 6.7% | 0.37 | 0.55 | 9.8% | 8.8% | 11.5% | 9.8%/8.0% | 6.9 (interpolated) | pass | 0.660 (unverified) | 0.48 |
| 20 | `cfg_255c` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=none, plan=be50, exit=120m | 38/44/0/106 | 188 | 11.5% | 2.2% | 1.06 | -2.6% | 166 | 1.61 | 1.8% | 83.2 | 5/5 | 1.00 | 0.94 | 0.12 | 5 | 7.5% | 0.33 | 0.52 | 10.6% | 9.6% | 12.5% | 10.7%/8.7% | 6.9 (interpolated) | pass | 0.635 (unverified) | 0.18 |
| 21 | `cfg_aacf` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=none, plan=be50, exit=120m | 48/45/0/121 | 214 | 11.7% | 2.2% | 1.06 | -2.5% | 173 | 1.59 | 1.9% | 94.6 | 5/5 | 1.00 | 0.94 | 0.12 | 5 | 7.7% | 0.33 | 0.51 | 10.7% | 9.5% | 12.7% | 10.6%/7.7% | 6.3 (interpolated) | pass | 0.638 (unverified) | 0.13 |
| 22 | `cfg_2579` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf15, stop=atr0.25, side=both, filter=with, plan=none, exit=eod | 0/0/79/70 | 149 | 21.8% | 4.0% | 1.10 | -1.8% | 163 | 1.82 | 7.0% | 66.3 | 6/6 | 1.00 | 0.95 | 0.15 | 5 | 12.0% | 0.42 | 0.59 | 20.1% | 19.5% | 21.9% | 19.6%/15.7% | 14.0 (interpolated) | pass | 0.683 (unverified) | 0.71 |
| 23 | `cfg_847f` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf15, stop=atr0.25, side=both, filter=on_ext, plan=full, exit=eod | 59/0/20/62 | 141 | 17.4% | 3.3% | 0.98 | -2.5% | 173 | 1.73 | 3.7% | 62.3 | 6/6 | 1.00 | 0.82 | 0.17 | 5 | 10.3% | 0.39 | 0.69 | 16.6% | 15.8% | 16.6% | 16.2%/12.9% | 12.7 (interpolated) | pass | 0.564 (unverified) | 0.45 |
| 24 | `cfg_63e3` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf30, stop=gap1, side=both, filter=vol_hi, plan=full, exit=120m | 29/69/0/4 | 102 | 11.5% | 2.2% | 0.98 | -2.8% | 480 | 1.96 | 1.5% | 44.8 | 4/4 | 1.00 | 0.96 | 0.02 | 3 | 4.4% | 0.60 | 0.65 | 10.9% | 10.4% | 11.3% | 10.4%/8.0% | 11.6 (interpolated) | pass | 0.561 (unverified) | 0.44 |
| 25 | `cfg_67fd` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf30, stop=gap1, side=both, filter=vol_hi, plan=full, exit=120m | 29/69/0/3 | 101 | 11.6% | 2.2% | 1.00 | -2.8% | 480 | 1.99 | 1.5% | 44.3 | 5/5 | 1.00 | 0.93 | 0.07 | 3 | 4.5% | 0.59 | 0.64 | 11.1% | 10.5% | 11.5% | 10.6%/8.7% | 11.9 (interpolated) | pass | 0.576 (unverified) | 0.46 |
| 26 | `cfg_e83e` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf15, stop=atr0.25, side=both, filter=on_ext, plan=full, exit=eod | 59/0/20/62 | 141 | 17.4% | 3.3% | 0.98 | -2.5% | 173 | 1.73 | 3.7% | 62.3 | 7/7 | 1.00 | 0.82 | 0.16 | 5 | 10.3% | 0.39 | 0.69 | 16.6% | 15.8% | 16.9% | 15.7%/12.9% | 12.7 (interpolated) | pass | 0.564 (unverified) | 0.45 |
| 27 | `cfg_d203` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=no_mon, plan=none, exit=eod | 0/0/69/121 | 190 | 24.9% | 4.5% | 1.21 | -4.4% | 251 | 1.87 | 7.0% | 83.9 | 6/6 | 1.00 | 0.87 | 0.34 | 5 | 15.5% | 0.38 | 0.54 | 23.8% | 21.5% | 24.0% | 22.0%/17.6% | 12.7 (interpolated) | pass | 0.793 (unverified) | 0.48 |
| 28 | `cfg_69a0` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=no_mon, plan=none, exit=eod | 0/0/60/99 | 159 | 22.6% | 4.2% | 1.21 | -3.7% | 243 | 1.98 | 6.0% | 70.8 | 5/5 | 1.00 | 0.89 | 0.32 | 5 | 12.2% | 0.46 | 0.54 | 21.4% | 20.3% | 22.4% | 20.0%/15.6% | 13.8 (interpolated) | pass | 0.799 (unverified) | 0.59 |
| 29 | `cfg_d53b` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf30, stop=gap1, side=both, filter=vol_hi, plan=full, exit=eod | 48/0/43/11 | 102 | 17.7% | 3.3% | 0.99 | -2.2% | 482 | 1.96 | 4.3% | 44.6 | 4/4 | 1.00 | 0.94 | 0.05 | 3 | 7.1% | 0.56 | 0.65 | 17.0% | 16.5% | 17.6% | 16.1%/13.1% | 17.5 (interpolated) | pass | 0.575 (unverified) | 0.20 |
| 30 | `cfg_5e5b` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf30, stop=atr0.15, side=both, filter=no_mon, plan=full, exit=120m | 55/56/0/77 | 188 | 12.0% | 2.3% | 0.99 | -2.6% | 511 | 1.63 | 1.7% | 83.5 | 5/5 | 1.00 | 0.77 | 0.22 | 4 | 5.2% | 0.55 | 0.62 | 11.2% | 10.1% | 9.4% | 11.0%/8.6% | 7.1 (interpolated) | pass | 0.572 (unverified) | 0.62 |
| 31 | `cfg_be21` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf30, stop=atr0.15, side=both, filter=no_mon, plan=full, exit=120m | 55/56/0/78 | 189 | 11.8% | 2.3% | 0.97 | -2.7% | 511 | 1.62 | 1.7% | 83.9 | 4/4 | 1.00 | 0.72 | 0.25 | 4 | 5.0% | 0.56 | 0.63 | 11.1% | 9.9% | 9.2% | 10.6%/8.4% | 7.0 (interpolated) | pass | 0.552 (unverified) | 0.58 |
| 32 | `cfg_a94b` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf30, stop=gap1, side=both, filter=vol_hi, plan=full, exit=eod | 48/0/43/10 | 101 | 17.8% | 3.3% | 1.00 | -2.2% | 467 | 1.97 | 4.3% | 44.2 | 5/5 | 1.00 | 0.94 | 0.07 | 3 | 7.3% | 0.56 | 0.64 | 17.2% | 16.7% | 17.8% | 16.5%/12.2% | 17.9 (interpolated) | pass | 0.584 (unverified) | 0.19 |
| 33 | `cfg_b8bd` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf20, stop=atr0.15, side=both, filter=none, plan=none, exit=eod | 0/0/77/133 | 210 | 25.4% | 4.6% | 1.12 | -2.9% | 207 | 1.81 | 7.7% | 93.1 | 5/5 | 1.00 | 0.93 | 0.19 | 5 | 14.6% | 0.42 | 0.63 | 24.3% | 22.2% | 19.8% | 22.2%/16.4% | 11.6 (interpolated) | pass | 0.713 (unverified) | 0.72 |
| 34 | `cfg_a2e0` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf20, stop=atr0.15, side=both, filter=none, plan=none, exit=eod | 0/0/90/162 | 252 | 23.9% | 4.4% | 1.04 | -3.8% | 221 | 1.62 | 9.3% | 111.6 | 6/6 | 1.00 | 0.99 | 0.05 | 5 | 14.8% | 0.38 | 0.67 | 22.0% | 20.4% | 17.5% | 21.0%/16.8% | 9.5 (interpolated) | pass | 0.620 (unverified) | 0.61 |
| 35 | `cfg_3e74` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf15, stop=atr0.25, side=both, filter=none, plan=none, exit=eod | 0/0/103/95 | 198 | 24.1% | 4.4% | 1.04 | -3.4% | 109 | 1.62 | 9.6% | 87.1 | 6/6 | 1.00 | 0.90 | 0.15 | 5 | 16.3% | 0.32 | 0.58 | 23.1% | 22.0% | 24.0% | 21.6%/17.2% | 11.9 (interpolated) | pass | 0.623 (unverified) | 0.45 |
| 36 | `cfg_7c70` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf20, stop=atr0.15, side=both, filter=with, plan=none, exit=eod | 0/0/61/97 | 158 | 21.2% | 3.9% | 1.12 | -2.3% | 258 | 2.00 | 5.7% | 70.5 | 5/5 | 1.00 | 0.89 | 0.22 | 4 | 12.5% | 0.41 | 0.66 | 20.3% | 19.0% | 16.5% | 19.4%/15.2% | 13.4 (interpolated) | pass | 0.718 (unverified) | 0.63 |
| 37 | `cfg_7768` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf20, stop=atr0.25, side=both, filter=vol_hi, plan=full, exit=120m | 32/45/0/24 | 101 | 10.1% | 1.9% | 0.93 | -1.3% | 216 | 1.87 | 1.3% | 44.6 | 6/6 | 1.00 | 0.88 | 0.05 | 4 | 5.6% | 0.44 | 0.73 | 9.6% | 9.1% | 9.1% | 9.2%/7.4% | 10.7 (interpolated) | pass | 0.510 (unverified) | 0.70 |
| 38 | `cfg_5eaa` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf20, stop=gap1, side=both, filter=vol_hi, plan=be50, exit=120m | 27/50/1/23 | 101 | 10.5% | 2.0% | 0.92 | -1.6% | 372 | 1.97 | 1.4% | 44.3 | 5/5 | 1.00 | 0.81 | 0.11 | 4 | 5.1% | 0.49 | 0.72 | 10.0% | 9.4% | 10.0% | 9.6%/7.6% | 10.5 (interpolated) | pass | 0.497 (unverified) | 0.98 |
| 39 | `cfg_80ab` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf20, stop=atr0.15, side=both, filter=none, plan=none, exit=120m | 0/124/0/128 | 252 | 11.8% | 2.3% | 0.88 | -2.8% | 336 | 1.42 | 3.4% | 110.9 | 6/6 | 1.00 | 0.92 | -0.04 | 5 | 6.1% | 0.48 | 0.62 | 10.6% | 9.2% | 8.1% | 10.6%/8.6% | 5.6 (interpolated) | pass | 0.460 (unverified) | 0.45 |
| 40 | `cfg_0a24` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=none, plan=be50, exit=eod | 56/0/10/122 | 188 | 13.2% | 2.5% | 0.94 | -3.9% | 158 | 1.64 | 3.2% | 82.8 | 5/5 | 1.00 | 0.93 | 0.01 | 5 | 6.7% | 0.49 | 0.72 | 12.3% | 11.2% | 13.3% | 11.6%/8.7% | 7.6 (interpolated) | pass | 0.516 (unverified) | 0.25 |
| 41 | `cfg_6a58` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf15, stop=atr0.25, side=both, filter=none, plan=be50, exit=eod | 65/0/18/105 | 188 | 15.8% | 3.0% | 0.93 | -3.4% | 242 | 1.60 | 4.3% | 83.3 | 6/6 | 1.00 | 0.78 | 0.15 | 4 | 9.0% | 0.41 | 0.69 | 14.7% | 13.5% | 14.7% | 13.9%/9.8% | 8.9 (interpolated) | pass | 0.506 (unverified) | 0.07 |
| 42 | `cfg_fc76` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf15, stop=atr0.25, side=both, filter=none, plan=none, exit=120m | 0/151/0/85 | 236 | 12.8% | 2.4% | 0.84 | -2.7% | 316 | 1.38 | 4.0% | 104.1 | 7/7 | 1.00 | 0.81 | 0.03 | 5 | 6.2% | 0.50 | 0.63 | 11.7% | 10.5% | 12.7% | 11.9%/8.7% | 6.2 (interpolated) | pass | 0.420 (unverified) | 0.35 |
| 43 | `cfg_7b32` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=none, plan=be50, exit=eod | 66/0/10/138 | 214 | 13.4% | 2.5% | 0.94 | -4.3% | 173 | 1.61 | 3.3% | 94.1 | 5/5 | 1.00 | 0.88 | 0.06 | 5 | 6.7% | 0.50 | 0.71 | 12.3% | 10.8% | 13.4% | 11.9%/9.2% | 6.9 (interpolated) | pass | 0.519 (unverified) | 0.19 |
| 44 | `cfg_5bbe` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf30, stop=atr0.15, side=both, filter=vol_hi, plan=full, exit=120m | 29/32/0/41 | 102 | 9.8% | 1.9% | 0.90 | -3.2% | 511 | 1.82 | 1.0% | 45.3 | 4/4 | 1.00 | 0.81 | 0.09 | 4 | 5.3% | 0.46 | 0.76 | 9.2% | 8.7% | 8.2% | 8.9%/6.7% | 10.0 (interpolated) | pass | 0.472 (unverified) | 0.49 |
| 45 | `cfg_21c8` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf30, stop=atr0.15, side=both, filter=vol_hi, plan=full, exit=120m | 29/32/0/40 | 101 | 10.0% | 1.9% | 0.91 | -3.2% | 511 | 1.85 | 0.9% | 45.0 | 5/5 | 1.00 | 0.86 | 0.05 | 4 | 5.4% | 0.45 | 0.75 | 9.4% | 8.9% | 8.4% | 9.2%/6.4% | 10.3 (interpolated) | pass | 0.491 (unverified) | 0.54 |
| 46 | `cfg_9a02` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf20, stop=atr0.15, side=both, filter=none, plan=full, exit=120m | 65/60/0/103 | 228 | 9.9% | 1.9% | 0.90 | -1.7% | 314 | 1.42 | 2.2% | 100.8 | 5/5 | 1.00 | 0.89 | 0.01 | 5 | 5.9% | 0.40 | 0.60 | 8.6% | 7.3% | 5.9% | 9.1%/6.7% | 5.3 (interpolated) | pass | 0.477 (unverified) | 0.38 |
| 47 | `cfg_f9d6` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf15, stop=atr0.35, side=both, filter=with, plan=none, exit=eod | 0/0/94/55 | 149 | 18.3% | 3.4% | 0.93 | -2.7% | 329 | 1.59 | 8.0% | 65.9 | 6/6 | 1.00 | 0.83 | 0.10 | 4 | 9.3% | 0.46 | 0.68 | 17.5% | 16.7% | 19.8% | 16.7%/12.5% | 12.7 (interpolated) | pass | 0.506 (unverified) | 0.44 |
| 48 | `cfg_1f2e` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=with, plan=full, exit=eod | 66/0/9/88 | 163 | 13.9% | 2.6% | 0.95 | -2.9% | 272 | 1.72 | 2.5% | 71.6 | 5/5 | 1.00 | 0.80 | 0.15 | 4 | 7.8% | 0.44 | 0.77 | 13.2% | 12.4% | 15.8% | 12.9%/9.8% | 9.1 (interpolated) | pass | 0.538 (unverified) | 0.27 |
| 49 | `cfg_cbed` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf15, stop=atr0.25, side=both, filter=none, plan=be50, exit=eod | 75/0/18/121 | 214 | 15.1% | 2.9% | 0.88 | -4.1% | 173 | 1.54 | 4.5% | 94.5 | 6/6 | 1.00 | 0.75 | 0.13 | 4 | 8.8% | 0.40 | 0.72 | 13.8% | 12.8% | 14.5% | 14.1%/11.4% | 7.5 (interpolated) | pass | 0.458 (unverified) | 0.09 |
| 50 | `cfg_ec7a` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf20, stop=atr0.25, side=both, filter=vol_hi, plan=full, exit=eod | 46/0/21/34 | 101 | 14.2% | 2.7% | 0.92 | -2.2% | 186 | 1.87 | 2.8% | 44.1 | 6/6 | 1.00 | 0.89 | 0.03 | 4 | 7.6% | 0.46 | 0.78 | 13.7% | 13.3% | 14.0% | 13.2%/10.3% | 14.3 (interpolated) | pass | 0.499 (unverified) | 0.44 |
| 51 | `cfg_192b` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf20, stop=atr0.25, side=both, filter=vol_hi, plan=full, exit=eod | 45/0/21/34 | 100 | 14.2% | 2.7% | 0.92 | -2.2% | 186 | 1.87 | 2.8% | 43.7 | 7/7 | 1.00 | 0.89 | 0.03 | 4 | 7.6% | 0.46 | 0.78 | 13.7% | 13.3% | 13.9% | 12.7%/9.8% | 14.4 (interpolated) | pass | 0.497 (unverified) | 0.44 |
| 52 | `cfg_b409` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf20, stop=atr0.15, side=both, filter=with, plan=none, exit=eod | 0/0/73/128 | 201 | 21.2% | 3.9% | 1.03 | -3.6% | 329 | 1.75 | 7.2% | 89.6 | 5/5 | 1.00 | 0.79 | 0.24 | 5 | 11.7% | 0.45 | 0.72 | 20.2% | 19.0% | 13.3% | 19.0%/15.5% | 10.9 (interpolated) | pass | 0.618 (unverified) | 0.46 |
| 53 | `cfg_181b` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf15, stop=atr0.25, side=both, filter=with, plan=full, exit=eod | 78/0/19/66 | 163 | 14.2% | 2.7% | 0.87 | -2.0% | 307 | 1.56 | 3.6% | 71.8 | 6/6 | 1.00 | 0.75 | 0.12 | 3 | 6.3% | 0.53 | 0.78 | 13.3% | 12.6% | 14.6% | 13.2%/10.3% | 9.6 (interpolated) | pass | 0.444 (unverified) | 0.28 |
| 54 | `cfg_9bd4` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf15, stop=atr0.35, side=both, filter=with, plan=none, exit=eod | 0/0/113/71 | 184 | 19.9% | 3.7% | 0.90 | -3.5% | 364 | 1.50 | 10.0% | 80.7 | 7/7 | 1.00 | 0.73 | 0.18 | 4 | 8.2% | 0.55 | 0.67 | 18.4% | 17.4% | 23.5% | 17.7%/13.2% | 11.4 (interpolated) | pass | 0.480 (unverified) | 0.14 |
| 55 | `cfg_b282` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf15, stop=atr0.35, side=both, filter=with, plan=none, exit=eod | 0/0/115/74 | 189 | 20.8% | 3.9% | 0.91 | -3.5% | 364 | 1.50 | 10.2% | 83.1 | 6/6 | 1.00 | 0.75 | 0.16 | 4 | 9.0% | 0.53 | 0.67 | 19.6% | 18.5% | 25.8% | 19.0%/15.9% | 11.5 (interpolated) | pass | 0.487 (unverified) | -0.04 |
| 56 | `cfg_a772` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf15, stop=atr0.25, side=both, filter=with, plan=full, exit=eod | 62/0/19/58 | 139 | 14.6% | 2.8% | 0.90 | -2.2% | 307 | 1.65 | 3.4% | 61.3 | 6/6 | 1.00 | 0.77 | 0.13 | 4 | 6.2% | 0.54 | 0.76 | 13.9% | 13.1% | 14.9% | 13.6%/9.9% | 11.4 (interpolated) | pass | 0.482 (unverified) | 0.26 |
| 57 | `cfg_28e8` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=vol_lo, plan=none, exit=eod | 0/0/47/89 | 136 | 14.5% | 2.8% | 0.98 | -2.3% | 236 | 1.86 | 4.8% | 59.9 | 5/5 | 1.00 | 0.82 | 0.15 | 5 | 10.2% | 0.28 | 0.76 | 13.8% | 13.0% | 14.4% | 13.6%/10.7% | 10.7 (interpolated) | pass | 0.564 (unverified) | 0.04 |
| 58 | `cfg_e4a6` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf15, stop=atr0.25, side=both, filter=no_mon, plan=none, exit=120m | 0/125/0/69 | 194 | 12.1% | 2.3% | 0.85 | -3.7% | 419 | 1.44 | 3.3% | 85.9 | 6/6 | 1.00 | 0.74 | 0.11 | 4 | 4.1% | 0.65 | 0.67 | 11.4% | 10.4% | 13.3% | 11.3%/8.5% | 7.1 (interpolated) | pass | 0.424 (unverified) | 0.53 |
| 59 | `cfg_6578` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf20, stop=atr0.15, side=both, filter=with, plan=none, exit=eod | 0/0/72/125 | 197 | 18.9% | 3.5% | 0.98 | -3.3% | 329 | 1.69 | 7.1% | 87.6 | 6/6 | 1.00 | 0.92 | 0.06 | 5 | 11.0% | 0.39 | 0.74 | 18.0% | 17.0% | 14.2% | 18.0%/14.0% | 10.2 (interpolated) | pass | 0.562 (unverified) | 0.54 |
| 60 | `cfg_e5dc` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf15, stop=atr0.25, side=both, filter=on_ext, plan=none, exit=eod | 0/0/66/67 | 133 | 17.6% | 3.3% | 0.93 | -2.8% | 129 | 1.66 | 6.2% | 59.0 | 6/6 | 1.00 | 0.75 | 0.17 | 5 | 11.9% | 0.29 | 0.70 | 17.1% | 16.2% | 16.6% | 14.7%/11.2% | 13.3 (interpolated) | pass | 0.504 (unverified) | 0.38 |
| 61 | `cfg_21ad` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf15, stop=atr0.35, side=both, filter=none, plan=none, exit=eod | 0/0/143/93 | 236 | 21.8% | 4.0% | 0.85 | -5.4% | 224 | 1.39 | 13.1% | 103.9 | 7/7 | 1.00 | 0.66 | 0.19 | 5 | 13.1% | 0.38 | 0.67 | 20.6% | 18.9% | 27.8% | 20.0%/13.7% | 9.1 (interpolated) | pass | 0.426 (unverified) | -0.09 |
| 62 | `cfg_7257` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf15, stop=atr0.35, side=both, filter=none, plan=none, exit=eod | 0/0/145/96 | 241 | 24.3% | 4.4% | 0.89 | -5.4% | 364 | 1.42 | 13.4% | 106.4 | 6/6 | 1.00 | 0.69 | 0.20 | 4 | 15.4% | 0.35 | 0.65 | 23.2% | 19.7% | 30.1% | 19.9%/15.3% | 9.6 (interpolated) | pass | 0.469 (unverified) | -0.21 |
| 63 | `cfg_5126` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf20, stop=atr0.15, side=long, filter=none, plan=none, exit=eod | 0/0/35/66 | 101 | 14.2% | 2.7% | 0.86 | -3.5% | 304 | 1.92 | 3.4% | 45.0 | 6/6 | 1.00 | 0.83 | 0.03 | 4 | 8.6% | 0.37 | 0.89 | 13.8% | 13.3% | 12.7% | 13.0%/9.0% | 14.4 (interpolated) | pass | 0.429 (unverified) | 0.55 |
| 64 | `cfg_19f3` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf20, stop=atr0.25, side=both, filter=on_ext, plan=none, exit=eod | 0/0/69/70 | 139 | 18.4% | 3.4% | 0.88 | -4.4% | 525 | 1.65 | 6.6% | 62.3 | 6/6 | 1.00 | 0.77 | 0.11 | 4 | 8.8% | 0.52 | 0.78 | 17.6% | 16.5% | 19.7% | 16.3%/13.3% | 13.0 (interpolated) | pass | 0.459 (unverified) | 0.36 |
| 65 | `cfg_8c78` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=vol_lo, plan=none, exit=eod | 0/0/46/89 | 135 | 11.5% | 2.2% | 0.87 | -2.3% | 311 | 1.68 | 4.7% | 59.4 | 6/6 | 1.00 | 0.76 | 0.11 | 5 | 7.3% | 0.35 | 0.79 | 10.8% | 10.0% | 11.3% | 10.4%/7.8% | 8.8 (interpolated) | pass | 0.441 (unverified) | 0.06 |
| 66 | `cfg_97a9` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf20, stop=atr0.25, side=long, filter=none, plan=none, exit=eod | 0/0/50/51 | 101 | 15.4% | 2.9% | 0.84 | -5.3% | 357 | 1.79 | 4.6% | 44.9 | 7/7 | 1.00 | 0.80 | 0.04 | 4 | 7.6% | 0.51 | 0.89 | 15.0% | 14.6% | 14.6% | 14.3%/10.4% | 14.8 (interpolated) | pass | 0.411 (unverified) | 0.69 |
| 67 | `cfg_ea55` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf30, stop=atr0.15, side=both, filter=none, plan=none, exit=120m | 0/112/0/108 | 220 | 13.3% | 2.5% | 0.92 | -3.2% | 583 | 1.52 | 2.6% | 97.9 | 4/4 | 1.00 | 0.85 | 0.07 | 4 | 8.1% | 0.39 | 0.69 | 12.2% | 10.8% | 9.5% | 12.2%/9.2% | 6.7 (interpolated) | pass | 0.497 (unverified) | 0.31 |
| 68 | `cfg_e77e` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf10, stop=atr0.25, side=both, filter=with, plan=none, exit=eod | 0/0/85/75 | 160 | 22.3% | 4.1% | 0.99 | -2.4% | 242 | 1.72 | 7.5% | 71.1 | 5/5 | 1.00 | 0.79 | 0.20 | 5 | 12.4% | 0.44 | 0.70 | 20.5% | 19.7% | 19.2% | 20.0%/15.0% | 13.6 (interpolated) | pass | 0.571 (unverified) | 0.40 |
| 69 | `cfg_be7d` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=vol_lo, plan=none, exit=120m | 0/63/0/73 | 136 | 7.4% | 1.4% | 0.82 | -1.4% | 192 | 1.54 | 1.8% | 60.0 | 5/5 | 1.00 | 0.70 | 0.12 | 5 | 4.0% | 0.45 | 0.83 | 6.8% | 6.1% | 8.0% | 6.8%/5.0% | 6.1 (interpolated) | pass | 0.398 (unverified) | -0.31 |
| 70 | `cfg_7da8` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf20, stop=atr0.15, side=both, filter=vol_lo, plan=none, exit=eod | 0/0/51/94 | 145 | 11.1% | 2.1% | 0.82 | -3.5% | 221 | 1.59 | 5.2% | 64.0 | 6/6 | 1.00 | 0.76 | 0.06 | 5 | 7.0% | 0.35 | 0.81 | 10.4% | 9.7% | 8.8% | 10.4%/7.4% | 8.3 (interpolated) | pass | 0.388 (unverified) | 0.09 |
| 71 | `cfg_779c` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf30, stop=atr0.15, side=both, filter=no_mon, plan=none, exit=120m | 0/114/0/100 | 214 | 13.0% | 2.5% | 0.90 | -3.7% | 512 | 1.53 | 2.7% | 94.9 | 5/5 | 1.00 | 0.81 | 0.10 | 4 | 6.2% | 0.52 | 0.69 | 11.6% | 10.2% | 11.1% | 11.7%/8.5% | 6.7 (interpolated) | pass | 0.481 (unverified) | 0.59 |
| 72 | `cfg_91ec` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf30, stop=atr0.15, side=both, filter=no_mon, plan=be50, exit=eod | 61/0/7/121 | 189 | 12.6% | 2.4% | 0.83 | -2.8% | 514 | 1.64 | 2.6% | 84.3 | 4/4 | 1.00 | 0.68 | 0.14 | 4 | 7.0% | 0.43 | 0.88 | 11.3% | 10.2% | 9.8% | 11.4%/7.7% | 7.3 (interpolated) | pass | 0.391 (unverified) | 0.43 |
| 73 | `cfg_80cc` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf20, stop=atr0.15, side=both, filter=none, plan=full, exit=eod | 88/0/17/123 | 228 | 12.8% | 2.4% | 0.84 | -3.4% | 100 | 1.45 | 4.2% | 101.1 | 5/5 | 1.00 | 0.84 | 0.00 | 5 | 8.1% | 0.37 | 0.75 | 11.2% | 10.0% | 8.7% | 11.6%/8.4% | 6.2 (interpolated) | pass | 0.419 (unverified) | 0.36 |
| 74 | `cfg_7459` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf20, stop=atr0.25, side=both, filter=on_ext, plan=full, exit=eod | 63/0/23/62 | 148 | 13.9% | 2.6% | 0.82 | -4.5% | 477 | 1.54 | 4.1% | 65.6 | 6/6 | 1.00 | 0.71 | 0.11 | 4 | 8.0% | 0.42 | 0.82 | 13.1% | 12.4% | 15.2% | 12.7%/9.1% | 10.3 (interpolated) | pass | 0.397 (unverified) | 0.32 |
| 75 | `cfg_8750` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf30, stop=atr0.15, side=both, filter=no_mon, plan=none, exit=120m | 0/94/0/85 | 179 | 13.2% | 2.5% | 0.97 | -3.3% | 511 | 1.65 | 2.2% | 79.9 | 4/4 | 1.00 | 0.77 | 0.19 | 4 | 7.3% | 0.45 | 0.68 | 12.4% | 11.6% | 8.9% | 11.8%/9.4% | 7.9 (interpolated) | pass | 0.549 (unverified) | 0.65 |
| 76 | `cfg_fbf1` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf20, stop=atr0.25, side=both, filter=on_ext, plan=full, exit=eod | 63/0/23/62 | 148 | 13.9% | 2.6% | 0.82 | -4.5% | 477 | 1.54 | 4.1% | 65.6 | 7/7 | 1.00 | 0.71 | 0.11 | 4 | 8.0% | 0.42 | 0.82 | 13.1% | 12.4% | 15.2% | 12.4%/9.6% | 10.3 (interpolated) | pass | 0.397 (unverified) | 0.32 |
| 77 | `cfg_c8de` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf20, stop=atr0.15, side=both, filter=vol_lo, plan=none, exit=eod | 0/0/52/94 | 146 | 14.1% | 2.7% | 0.93 | -3.5% | 221 | 1.75 | 5.3% | 64.4 | 5/5 | 1.00 | 0.76 | 0.17 | 5 | 9.9% | 0.30 | 0.77 | 13.4% | 12.7% | 8.6% | 13.2%/9.8% | 10.0 (interpolated) | pass | 0.511 (unverified) | 0.07 |
| 78 | `cfg_5818` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf20, stop=atr0.15, side=both, filter=none, plan=full, exit=eod | 69/0/17/112 | 198 | 12.6% | 2.4% | 0.84 | -2.7% | 164 | 1.48 | 3.9% | 87.7 | 5/5 | 1.00 | 0.84 | -0.00 | 5 | 8.4% | 0.33 | 0.76 | 11.3% | 10.4% | 9.4% | 11.4%/7.9% | 7.0 (interpolated) | pass | 0.417 (unverified) | 0.26 |
| 79 | `cfg_5309` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf30, stop=atr0.15, side=both, filter=no_mon, plan=be50, exit=eod | 61/0/7/120 | 188 | 12.6% | 2.4% | 0.83 | -2.8% | 514 | 1.64 | 2.6% | 83.9 | 5/5 | 1.00 | 0.83 | 0.00 | 4 | 7.0% | 0.43 | 0.88 | 11.3% | 10.2% | 9.8% | 11.8%/7.9% | 7.3 (interpolated) | pass | 0.392 (unverified) | 0.43 |
| 80 | `cfg_78a9` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf20, stop=atr0.25, side=both, filter=none, plan=full, exit=eod | 81/0/33/84 | 198 | 15.4% | 2.9% | 0.80 | -5.3% | 314 | 1.44 | 5.6% | 87.8 | 6/6 | 1.00 | 0.74 | 0.06 | 5 | 8.8% | 0.43 | 0.79 | 14.0% | 13.0% | 16.4% | 13.5%/9.1% | 8.1 (interpolated) | pass | 0.385 (unverified) | 0.32 |
| 81 | `cfg_e944` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=on_ext, plan=be50, exit=120m | 24/33/0/73 | 130 | 7.5% | 1.4% | 0.83 | -1.9% | 179 | 1.55 | 1.3% | 57.1 | 5/5 | 1.00 | 0.74 | 0.09 | 5 | 4.8% | 0.34 | 0.76 | 6.9% | 6.1% | 7.6% | 6.7%/5.0% | 7.0 (interpolated) | pass | 0.402 (unverified) | 0.39 |
| 82 | `cfg_92ef` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf30, stop=atr0.15, side=both, filter=no_mon, plan=none, exit=120m | 0/114/0/102 | 216 | 12.5% | 2.4% | 0.87 | -3.9% | 512 | 1.50 | 2.7% | 95.8 | 4/4 | 1.00 | 0.76 | 0.11 | 4 | 5.8% | 0.53 | 0.71 | 11.3% | 9.7% | 10.7% | 11.7%/8.9% | 6.5 (interpolated) | pass | 0.449 (unverified) | 0.40 |
| 83 | `cfg_31cf` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=vol_lo, plan=none, exit=120m | 0/55/0/58 | 113 | 7.0% | 1.4% | 0.88 | -1.5% | 274 | 1.64 | 1.5% | 49.9 | 5/5 | 1.00 | 0.70 | 0.18 | 4 | 3.6% | 0.48 | 0.75 | 6.5% | 6.0% | 7.6% | 6.4%/5.2% | 7.1 (interpolated) | pass | 0.461 (unverified) | -0.12 |
| 84 | `cfg_dcbc` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf10, stop=gap1, side=both, filter=with, plan=none, exit=eod | 0/0/134/26 | 160 | 21.6% | 4.0% | 0.83 | -5.4% | 492 | 1.53 | 11.1% | 71.4 | 4/4 | 0.75 | 0.72 | 0.12 | 5 | 8.0% | 0.63 | 0.74 | 19.8% | 18.8% | 23.3% | 18.3%/13.5% | 13.2 (interpolated) | pass | 0.418 (unverified) | 0.83 |
| 85 | `cfg_00b4` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=on_ext, plan=be50, exit=120m | 28/33/0/80 | 141 | 7.4% | 1.4% | 0.82 | -1.9% | 181 | 1.53 | 1.3% | 62.0 | 6/6 | 1.00 | 0.76 | 0.06 | 5 | 4.8% | 0.34 | 0.77 | 6.7% | 6.0% | 7.6% | 6.8%/5.0% | 6.4 (interpolated) | pass | 0.395 (unverified) | 0.36 |
| 86 | `cfg_d569` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=vol_hi, plan=none, exit=eod | 0/0/39/62 | 101 | 14.1% | 2.7% | 0.86 | -4.3% | 260 | 1.84 | 3.8% | 44.8 | 6/6 | 1.00 | 0.72 | 0.13 | 5 | 7.6% | 0.46 | 0.87 | 13.7% | 13.2% | 13.1% | 13.1%/10.4% | 15.0 (interpolated) | pass | 0.428 (unverified) | 0.54 |
| 87 | `cfg_cb34` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf30, stop=atr0.15, side=both, filter=none, plan=none, exit=eod | 0/0/78/142 | 220 | 18.3% | 3.4% | 0.87 | -4.3% | 576 | 1.53 | 7.6% | 98.4 | 4/4 | 1.00 | 0.90 | -0.03 | 3 | 10.0% | 0.46 | 0.80 | 17.2% | 16.0% | 17.2% | 17.0%/13.3% | 8.8 (interpolated) | pass | 0.449 (unverified) | 0.59 |
| 88 | `cfg_4fed` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf10, stop=atr0.35, side=long, filter=none, plan=full, exit=eod | 50/0/13/38 | 101 | 11.6% | 2.2% | 0.77 | -3.4% | 343 | 1.60 | 2.8% | 44.4 | 5/5 | 1.00 | 0.72 | 0.06 | 3 | 3.0% | 0.74 | 0.84 | 10.9% | 10.5% | 12.8% | 10.6%/8.1% | 12.5 (interpolated) | pass | 0.355 (unverified) | -0.12 |
| 89 | `cfg_89ed` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf10, stop=atr0.35, side=long, filter=none, plan=full, exit=eod | 49/0/13/38 | 100 | 11.6% | 2.2% | 0.77 | -3.4% | 343 | 1.60 | 2.8% | 43.9 | 6/6 | 1.00 | 0.74 | 0.03 | 3 | 3.0% | 0.74 | 0.84 | 10.8% | 10.4% | 12.8% | 10.9%/7.8% | 12.5 (interpolated) | pass | 0.354 (unverified) | -0.12 |
| 90 | `cfg_2b38` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf20, stop=atr0.25, side=both, filter=none, plan=none, exit=eod | 0/0/107/103 | 210 | 22.7% | 4.2% | 0.91 | -6.5% | 224 | 1.53 | 10.1% | 93.9 | 6/6 | 1.00 | 0.76 | 0.15 | 5 | 10.7% | 0.53 | 0.72 | 20.7% | 19.4% | 22.7% | 19.3%/14.9% | 10.5 (interpolated) | pass | 0.488 (unverified) | 0.53 |
| 91 | `cfg_0215` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf20, stop=atr0.25, side=both, filter=none, plan=full, exit=eod | 102/0/34/92 | 228 | 14.6% | 2.8% | 0.76 | -6.4% | 468 | 1.39 | 6.0% | 100.7 | 6/6 | 1.00 | 0.72 | 0.04 | 5 | 7.4% | 0.49 | 0.83 | 13.3% | 12.1% | 15.1% | 13.1%/9.9% | 7.2 (interpolated) | pass | 0.344 (unverified) | 0.41 |
| 92 | `cfg_2ad3` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf20, stop=atr0.25, side=both, filter=on_ext, plan=none, exit=eod | 0/0/76/81 | 157 | 16.2% | 3.1% | 0.78 | -5.5% | 577 | 1.50 | 7.4% | 69.8 | 7/7 | 1.00 | 0.76 | 0.01 | 4 | 8.1% | 0.50 | 0.87 | 15.6% | 14.5% | 17.4% | 14.9%/11.1% | 10.6 (interpolated) | pass | 0.353 (unverified) | 0.31 |
| 93 | `cfg_a13c` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf10, stop=gap1, side=both, filter=with, plan=none, exit=eod | 0/0/153/48 | 201 | 21.6% | 4.0% | 0.78 | -5.8% | 313 | 1.43 | 13.0% | 89.9 | 4/4 | 0.75 | 0.72 | 0.06 | 3 | 8.0% | 0.63 | 0.77 | 20.1% | 18.4% | 23.0% | 17.4%/12.9% | 10.8 (interpolated) | pass | 0.373 (unverified) | 0.45 |
| 94 | `cfg_594d` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=vol_lo, plan=none, exit=eod | 0/0/40/73 | 113 | 12.0% | 2.3% | 0.94 | -1.8% | 221 | 1.88 | 4.1% | 49.8 | 5/5 | 1.00 | 0.86 | 0.08 | 5 | 8.4% | 0.28 | 0.76 | 11.4% | 10.7% | 11.8% | 10.9%/9.1% | 10.9 (interpolated) | pass | 0.524 (unverified) | 0.23 |
| 95 | `cfg_c2e8` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf30, stop=atr0.15, side=both, filter=none, plan=none, exit=eod | 0/0/93/168 | 261 | 19.7% | 3.7% | 0.88 | -5.9% | 269 | 1.47 | 9.2% | 115.7 | 5/5 | 1.00 | 0.84 | 0.04 | 5 | 12.8% | 0.35 | 0.74 | 18.1% | 16.4% | 22.5% | 17.9%/13.5% | 7.9 (interpolated) | pass | 0.461 (unverified) | 0.45 |
| 96 | `cfg_3000` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf20, stop=atr0.35, side=both, filter=none, plan=none, exit=eod | 0/0/131/79 | 210 | 18.8% | 3.5% | 0.77 | -7.4% | 283 | 1.39 | 11.7% | 93.5 | 6/6 | 1.00 | 0.68 | 0.08 | 5 | 8.5% | 0.55 | 0.81 | 17.7% | 16.6% | 18.9% | 16.7%/10.7% | 9.3 (interpolated) | pass | 0.358 (unverified) | 0.46 |
| 97 | `cfg_b508` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf20, stop=atr0.15, side=both, filter=with, plan=full, exit=eod | 71/0/12/91 | 174 | 10.4% | 2.0% | 0.80 | -2.3% | 329 | 1.53 | 2.8% | 76.5 | 5/5 | 1.00 | 0.64 | 0.16 | 4 | 4.8% | 0.52 | 0.85 | 9.4% | 8.5% | 6.2% | 9.3%/6.5% | 6.7 (interpolated) | pass | 0.372 (unverified) | 0.27 |
| 98 | `cfg_0035` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf20, stop=atr0.15, side=both, filter=with, plan=full, exit=eod | 54/0/12/80 | 146 | 10.8% | 2.1% | 0.84 | -2.5% | 329 | 1.62 | 2.5% | 64.2 | 5/5 | 1.00 | 0.68 | 0.16 | 4 | 4.4% | 0.57 | 0.82 | 9.9% | 9.1% | 7.3% | 9.8%/7.8% | 8.0 (interpolated) | pass | 0.410 (unverified) | 0.21 |
| 99 | `cfg_7fb7` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf20, stop=atr0.15, side=both, filter=with, plan=none, exit=120m | 0/94/0/107 | 201 | 9.6% | 1.8% | 0.79 | -2.3% | 408 | 1.43 | 2.6% | 87.2 | 5/5 | 1.00 | 0.74 | 0.04 | 4 | 3.9% | 0.59 | 0.80 | 8.5% | 7.4% | 4.3% | 8.6%/6.2% | 5.4 (interpolated) | pass | 0.370 (unverified) | 0.12 |
| 100 | `cfg_5275` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=vol_hi, plan=none, exit=eod | 0/0/39/66 | 105 | 13.1% | 2.5% | 0.80 | -4.3% | 260 | 1.73 | 3.8% | 46.6 | 5/5 | 1.00 | 0.64 | 0.16 | 5 | 7.2% | 0.45 | 0.94 | 12.6% | 12.1% | 12.0% | 12.0%/9.5% | 13.8 (interpolated) | pass | 0.364 (unverified) | 0.44 |
| 101 | `cfg_9ca8` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=vol_lo, plan=full, exit=120m | 26/27/0/51 | 104 | 5.8% | 1.1% | 0.81 | -1.3% | 193 | 1.60 | 1.0% | 45.9 | 5/5 | 0.80 | 0.60 | 0.21 | 5 | 2.1% | 0.63 | 0.84 | 5.1% | 4.5% | 6.1% | 5.3%/3.9% | 6.2 (interpolated) | pass | 0.380 (unverified) | -0.16 |
| 102 | `cfg_0c0f` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=vol_lo, plan=be50, exit=120m | 22/22/0/60 | 104 | 5.4% | 1.1% | 0.78 | -1.2% | 261 | 1.62 | 0.9% | 45.8 | 5/5 | 0.80 | 0.49 | 0.29 | 4 | 1.4% | 0.73 | 0.90 | 4.8% | 4.1% | 5.7% | 4.7%/3.6% | 5.9 (interpolated) | pass | 0.351 (unverified) | -0.19 |
| 103 | `cfg_72eb` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf10, stop=atr0.25, side=both, filter=with, plan=full, exit=eod | 65/0/25/64 | 154 | 13.1% | 2.5% | 0.80 | -3.0% | 493 | 1.50 | 4.0% | 67.8 | 5/5 | 1.00 | 0.69 | 0.10 | 5 | 7.3% | 0.45 | 0.81 | 12.4% | 11.6% | 12.5% | 11.6%/9.0% | 9.4 (interpolated) | pass | 0.381 (unverified) | 0.07 |
| 104 | `cfg_d35a` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf20, stop=atr0.35, side=both, filter=with, plan=none, exit=eod | 0/0/123/78 | 201 | 17.6% | 3.3% | 0.75 | -4.8% | 426 | 1.42 | 11.0% | 88.3 | 6/6 | 1.00 | 0.70 | 0.06 | 4 | 7.2% | 0.59 | 0.87 | 16.5% | 15.6% | 17.1% | 15.7%/12.3% | 9.1 (interpolated) | pass | 0.346 (unverified) | 0.34 |
| 105 | `cfg_b6d3` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf20, stop=atr0.15, side=both, filter=vol_lo, plan=none, exit=120m | 0/61/0/60 | 121 | 5.7% | 1.1% | 0.77 | -1.2% | 324 | 1.50 | 1.6% | 53.2 | 5/5 | 1.00 | 0.63 | 0.13 | 4 | 2.5% | 0.56 | 0.83 | 5.2% | 4.6% | 4.4% | 5.3%/4.1% | 5.7 (interpolated) | pass | 0.345 (unverified) | -0.17 |
| 106 | `cfg_3d90` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf30, stop=atr0.15, side=both, filter=with, plan=none, exit=eod | 0/0/71/135 | 206 | 15.8% | 3.0% | 0.80 | -4.7% | 376 | 1.52 | 6.8% | 91.4 | 5/5 | 1.00 | 0.77 | 0.03 | 5 | 9.3% | 0.39 | 0.88 | 15.0% | 13.6% | 16.3% | 13.6%/10.2% | 8.2 (interpolated) | pass | 0.387 (unverified) | 0.46 |
| 107 | `cfg_67ba` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf30, stop=atr0.15, side=both, filter=with, plan=none, exit=eod | 0/0/71/138 | 209 | 15.2% | 2.9% | 0.77 | -4.9% | 376 | 1.48 | 6.8% | 92.7 | 4/4 | 1.00 | 0.72 | 0.05 | 5 | 8.6% | 0.41 | 0.92 | 14.3% | 12.7% | 15.6% | 13.6%/9.3% | 7.6 (interpolated) | pass | 0.359 (unverified) | 0.28 |
| 108 | `cfg_9afd` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf20, stop=atr0.25, side=both, filter=vol_hi, plan=none, exit=120m | 0/75/0/32 | 107 | 10.3% | 2.0% | 0.80 | -2.6% | 245 | 1.71 | 1.8% | 47.0 | 7/7 | 1.00 | 0.64 | 0.16 | 4 | 3.4% | 0.67 | 0.86 | 9.9% | 9.1% | 9.0% | 9.7%/6.8% | 10.1 (interpolated) | pass | 0.380 (unverified) | 0.75 |
| 109 | `cfg_2c28` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=with, plan=be50, exit=eod | 43/0/5/91 | 139 | 9.4% | 1.8% | 0.79 | -3.4% | 380 | 1.64 | 1.9% | 60.6 | 5/5 | 1.00 | 0.61 | 0.18 | 3 | 4.1% | 0.57 | 0.94 | 8.6% | 7.9% | 9.2% | 9.0%/6.4% | 7.2 (interpolated) | pass | 0.356 (unverified) | 0.28 |
| 110 | `cfg_8009` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf30, stop=atr0.35, side=both, filter=no_mon, plan=none, exit=eod | 0/0/112/67 | 179 | 16.6% | 3.1% | 0.75 | -4.0% | 391 | 1.42 | 9.7% | 79.9 | 5/5 | 1.00 | 0.58 | 0.17 | 4 | 8.7% | 0.48 | 0.83 | 15.6% | 15.1% | 16.3% | 15.3%/10.7% | 9.7 (interpolated) | pass | 0.345 (unverified) | 0.51 |
| 111 | `cfg_6920` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=with, plan=be50, exit=eod | 52/0/5/106 | 163 | 9.4% | 1.8% | 0.77 | -3.9% | 423 | 1.59 | 2.1% | 71.1 | 5/5 | 1.00 | 0.54 | 0.23 | 3 | 3.9% | 0.58 | 0.94 | 8.5% | 7.5% | 9.3% | 8.4%/5.8% | 6.3 (interpolated) | pass | 0.345 (unverified) | 0.19 |
| 112 | `cfg_2e55` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf20, stop=atr0.15, side=both, filter=vol_lo, plan=none, exit=120m | 0/71/0/75 | 146 | 6.7% | 1.3% | 0.76 | -1.7% | 236 | 1.46 | 1.9% | 64.4 | 5/5 | 1.00 | 0.63 | 0.13 | 4 | 3.5% | 0.46 | 0.86 | 6.0% | 5.1% | 3.2% | 5.6%/4.1% | 5.3 (interpolated) | pass | 0.339 (unverified) | -0.19 |
| 113 | `cfg_7140` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=outside, entry=conf15, stop=atr0.25, side=both, filter=vol_hi, plan=none, exit=120m | 0/70/0/31 | 101 | 8.7% | 1.7% | 0.75 | -2.5% | 403 | 1.60 | 1.8% | 44.2 | 7/7 | 1.00 | 0.62 | 0.13 | 4 | 5.1% | 0.42 | 0.82 | 8.2% | 7.5% | 8.1% | 7.8%/6.3% | 9.4 (interpolated) | pass | 0.327 (unverified) | 0.55 |
| 114 | `cfg_22a9` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf20, stop=atr0.15, side=both, filter=with, plan=none, exit=120m | 0/74/0/84 | 158 | 8.6% | 1.7% | 0.80 | -1.6% | 353 | 1.50 | 2.0% | 68.7 | 5/5 | 1.00 | 0.74 | 0.05 | 4 | 4.7% | 0.45 | 0.81 | 7.8% | 7.0% | 6.1% | 7.8%/6.1% | 6.3 (interpolated) | pass | 0.377 (unverified) | 0.36 |
| 115 | `cfg_ae0b` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=outside, entry=conf10, stop=atr0.25, side=both, filter=vol_lo, plan=none, exit=eod | 0/0/70/72 | 142 | 12.7% | 2.4% | 0.79 | -4.4% | 192 | 1.55 | 6.6% | 63.1 | 5/5 | 1.00 | 0.64 | 0.15 | 5 | 9.2% | 0.27 | 0.89 | 12.0% | 11.1% | 11.5% | 11.5%/7.9% | 9.2 (interpolated) | pass | 0.369 (unverified) | 0.05 |
| 116 | `cfg_8e1b` | timeframe=1min, anchor=pc, gap_min=0.25, gap_loc=outside, entry=conf15, stop=atr0.15, side=both, filter=with, plan=none, exit=120m | 0/68/0/81 | 149 | 7.9% | 1.5% | 0.81 | -2.2% | 194 | 1.48 | 1.9% | 65.1 | 5/5 | 1.00 | 0.72 | 0.08 | 5 | 4.5% | 0.43 | 0.71 | 7.0% | 6.3% | 7.6% | 6.9%/5.2% | 6.2 (interpolated) | pass | 0.385 (unverified) | 0.46 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 5.0% / 1.24 / 31 | 3.9% / 1.40 / 58 | 6.2% / 1.03 / 63 | 2.4% / 1.14 / 46 | 9.9% / 1.81 / 43 |
| 2 | 5.0% / 1.24 / 31 | 3.9% / 1.40 / 58 | 6.2% / 1.03 / 63 | 2.8% / 1.31 / 44 | 7.5% / 1.65 / 40 |
| 3 | 1.9% / 0.73 / 31 | 2.4% / 1.06 / 52 | 9.0% / 1.36 / 57 | 0.5% / 0.32 / 37 | 7.9% / 1.89 / 37 |
| 4 | 1.9% / 0.73 / 31 | 2.4% / 1.06 / 52 | 9.0% / 1.36 / 57 | 0.5% / 0.32 / 37 | 7.8% / 1.88 / 36 |
| 5 | 1.7% / 0.74 / 23 | 0.6% / 0.34 / 40 | 9.1% / 1.54 / 52 | 2.8% / 1.29 / 40 | 9.6% / 1.75 / 34 |
| 6 | 1.7% / 0.74 / 23 | 0.6% / 0.34 / 40 | 9.1% / 1.54 / 52 | 3.2% / 1.47 / 38 | 6.7% / 1.55 / 31 |
| 7 | 0.7% / 0.41 / 29 | 1.7% / 0.98 / 40 | 9.5% / 2.54 / 42 | -1.3% / -1.17 / 30 | 2.3% / 0.92 / 33 |
| 8 | 0.7% / 0.41 / 29 | 1.7% / 0.98 / 40 | 9.5% / 2.54 / 42 | -1.3% / -1.17 / 30 | 2.3% / 0.90 / 32 |
| 9 | 2.9% / 1.16 / 31 | 3.1% / 1.48 / 52 | 2.1% / 0.45 / 57 | 1.2% / 0.91 / 37 | 7.4% / 2.02 / 37 |
| 10 | 2.6% / 1.17 / 19 | 0.4% / 0.24 / 33 | 6.7% / 1.28 / 44 | 2.7% / 1.31 / 28 | 7.6% / 1.88 / 25 |
| 11 | 2.9% / 1.16 / 31 | 3.1% / 1.48 / 52 | 2.1% / 0.45 / 57 | 1.2% / 0.91 / 37 | 7.3% / 2.01 / 36 |
| 12 | 1.2% / 0.48 / 29 | 1.8% / 0.87 / 40 | 9.0% / 1.55 / 42 | -0.4% / -0.32 / 30 | 6.7% / 1.77 / 33 |
| 13 | 2.6% / 1.04 / 29 | 2.4% / 1.26 / 40 | 2.8% / 0.69 / 42 | 0.4% / 0.39 / 30 | 7.4% / 2.04 / 33 |
| 14 | 2.6% / 1.04 / 29 | 2.4% / 1.26 / 40 | 2.8% / 0.69 / 42 | 0.4% / 0.39 / 30 | 7.4% / 2.04 / 32 |
| 15 | 1.2% / 0.48 / 29 | 1.8% / 0.87 / 40 | 9.0% / 1.55 / 42 | -0.4% / -0.32 / 30 | 6.6% / 1.76 / 32 |
| 16 | 4.6% / 1.16 / 29 | 3.3% / 1.26 / 45 | 5.3% / 1.07 / 46 | 1.0% / 0.58 / 37 | 11.4% / 2.03 / 37 |
| 17 | 6.0% / 1.50 / 27 | 2.8% / 1.19 / 49 | 3.9% / 0.73 / 55 | 2.3% / 1.15 / 34 | 9.2% / 2.01 / 33 |
| 18 | 1.2% / 0.70 / 29 | 2.0% / 1.18 / 40 | 3.8% / 1.55 / 42 | -0.4% / -0.43 / 30 | 3.8% / 1.58 / 33 |
| 19 | 1.2% / 0.70 / 29 | 2.0% / 1.18 / 40 | 3.8% / 1.55 / 42 | -0.4% / -0.43 / 30 | 3.7% / 1.57 / 32 |
| 20 | 1.9% / 1.02 / 27 | 1.9% / 1.09 / 45 | 3.7% / 1.27 / 52 | 0.2% / 0.22 / 31 | 3.3% / 1.38 / 33 |
| 21 | 1.9% / 0.99 / 31 | 2.0% / 1.13 / 52 | 3.7% / 1.26 / 57 | 0.3% / 0.24 / 37 | 3.3% / 1.40 / 37 |
| 22 | 2.4% / 1.02 / 19 | 0.5% / 0.29 / 33 | 8.8% / 1.48 / 44 | 1.8% / 0.84 / 28 | 6.8% / 1.53 / 25 |
| 23 | 2.1% / 0.91 / 19 | 2.7% / 1.29 / 33 | 6.5% / 1.13 / 36 | 0.2% / 0.15 / 25 | 5.0% / 1.44 / 28 |
| 24 | -0.0% / 0.00 / 16 | 1.4% / 0.84 / 17 | 6.8% / 1.88 / 36 | -1.1% / -1.23 / 16 | 4.1% / 1.76 / 17 |
| 25 | -0.0% / 0.00 / 16 | 1.5% / 0.94 / 16 | 6.8% / 1.88 / 36 | -1.1% / -1.23 / 16 | 4.1% / 1.76 / 17 |
| 26 | 2.1% / 0.91 / 19 | 2.7% / 1.29 / 33 | 6.5% / 1.13 / 36 | 0.2% / 0.15 / 25 | 5.0% / 1.44 / 28 |
| 27 | 4.6% / 1.16 / 29 | 3.3% / 1.26 / 45 | 5.3% / 1.07 / 46 | 1.4% / 0.79 / 35 | 8.1% / 1.80 / 35 |
| 28 | 5.6% / 1.41 / 25 | 2.1% / 0.97 / 38 | 2.8% / 0.66 / 40 | 1.2% / 0.71 / 27 | 9.3% / 2.15 / 29 |
| 29 | -0.4% / -0.11 / 16 | 1.1% / 0.67 / 17 | 9.9% / 1.64 / 36 | -0.8% / -0.54 / 16 | 7.1% / 2.55 / 17 |
| 30 | 0.5% / 0.31 / 28 | 1.8% / 1.08 / 40 | 6.5% / 1.64 / 52 | -1.1% / -1.20 / 33 | 4.1% / 1.62 / 35 |
| 31 | 0.5% / 0.31 / 28 | 1.6% / 0.96 / 41 | 6.5% / 1.64 / 52 | -1.2% / -1.28 / 33 | 4.1% / 1.63 / 35 |
| 32 | -0.4% / -0.11 / 16 | 1.3% / 0.77 / 16 | 9.8% / 1.64 / 36 | -0.8% / -0.54 / 16 | 7.1% / 2.55 / 17 |
| 33 | 7.1% / 1.75 / 29 | 2.3% / 0.97 / 50 | 3.6% / 0.67 / 61 | 0.9% / 0.50 / 37 | 9.3% / 1.69 / 33 |
| 34 | 6.1% / 1.49 / 33 | 3.6% / 1.27 / 60 | 3.3% / 0.61 / 70 | 1.1% / 0.56 / 48 | 7.9% / 1.42 / 41 |
| 35 | 5.3% / 1.29 / 27 | 2.7% / 1.06 / 49 | 6.1% / 0.96 / 55 | 1.3% / 0.61 / 34 | 6.7% / 1.46 / 33 |
| 36 | 3.7% / 1.76 / 20 | -0.2% / -0.15 / 35 | 7.3% / 1.36 / 48 | 1.4% / 0.72 / 30 | 7.8% / 1.57 / 25 |
| 37 | 1.1% / 0.61 / 16 | 1.5% / 0.97 / 18 | 3.3% / 1.06 / 33 | -0.4% / -0.44 / 15 | 4.2% / 1.73 / 19 |
| 38 | 0.2% / 0.11 / 16 | 1.2% / 0.75 / 18 | 5.1% / 1.54 / 33 | -0.4% / -0.57 / 15 | 4.1% / 1.64 / 19 |
| 39 | 2.6% / 1.27 / 33 | 1.2% / 0.63 / 60 | 0.2% / 0.08 / 70 | 2.0% / 1.07 / 48 | 5.3% / 1.44 / 41 |
| 40 | 2.6% / 1.11 / 27 | 2.3% / 1.23 / 45 | 1.4% / 0.40 / 52 | 0.2% / 0.16 / 31 | 6.1% / 1.73 / 33 |
| 41 | 2.1% / 0.87 / 27 | 1.8% / 0.92 / 45 | 6.2% / 1.19 / 52 | -0.4% / -0.26 / 31 | 5.2% / 1.41 / 33 |
| 42 | 1.6% / 0.68 / 31 | 1.7% / 0.77 / 58 | 6.2% / 1.43 / 63 | 0.8% / 0.36 / 44 | 2.1% / 0.69 / 40 |
| 43 | 2.6% / 1.09 / 31 | 2.4% / 1.27 / 52 | 1.4% / 0.40 / 57 | 0.1% / 0.12 / 37 | 6.2% / 1.76 / 37 |
| 44 | 0.6% / 0.42 / 16 | 2.0% / 1.29 / 17 | 3.7% / 1.03 / 36 | -1.0% / -1.44 / 16 | 4.3% / 1.97 / 17 |
| 45 | 0.6% / 0.42 / 16 | 2.1% / 1.43 / 16 | 3.7% / 1.03 / 36 | -1.0% / -1.47 / 16 | 4.3% / 1.97 / 17 |
| 46 | 2.3% / 1.24 / 33 | 1.0% / 0.56 / 52 | 1.5% / 0.53 / 65 | 1.0% / 0.86 / 40 | 3.8% / 1.46 / 38 |
| 47 | 2.9% / 1.17 / 19 | -0.6% / -0.27 / 33 | 8.2% / 1.38 / 44 | 1.5% / 0.66 / 28 | 5.2% / 1.22 / 25 |
| 48 | 2.2% / 1.24 / 23 | -0.2% / -0.13 / 34 | 5.3% / 1.13 / 46 | 0.3% / 0.29 / 31 | 5.7% / 1.69 / 29 |
| 49 | 2.0% / 0.80 / 31 | 1.9% / 0.91 / 52 | 5.8% / 1.10 / 57 | -0.6% / -0.45 / 37 | 5.4% / 1.46 / 37 |
| 50 | 0.7% / 0.30 / 16 | 1.0% / 0.65 / 18 | 6.0% / 1.19 / 33 | -0.1% / -0.12 / 15 | 6.1% / 1.96 / 19 |
| 51 | 0.7% / 0.30 / 16 | 1.0% / 0.65 / 18 | 6.0% / 1.19 / 33 | -0.1% / -0.12 / 15 | 6.0% / 1.95 / 18 |
| 52 | 2.7% / 1.26 / 24 | 0.1% / 0.06 / 43 | 7.1% / 1.30 / 57 | 1.4% / 0.68 / 42 | 8.5% / 1.51 / 35 |
| 53 | 1.9% / 0.96 / 23 | -0.5% / -0.35 / 34 | 7.4% / 1.37 / 46 | -0.4% / -0.31 / 31 | 5.4% / 1.51 / 29 |
| 54 | 3.5% / 1.27 / 23 | -1.3% / -0.51 / 40 | 10.8% / 1.58 / 52 | 1.6% / 0.65 / 38 | 4.3% / 0.94 / 31 |
| 55 | 3.5% / 1.27 / 23 | -1.3% / -0.51 / 40 | 10.8% / 1.58 / 52 | 0.8% / 0.32 / 40 | 5.9% / 1.14 / 34 |
| 56 | 1.4% / 0.73 / 19 | -0.3% / -0.19 / 29 | 7.8% / 1.47 / 41 | 0.1% / 0.08 / 25 | 5.0% / 1.41 / 25 |
| 57 | 2.8% / 1.15 / 15 | 1.1% / 0.63 / 41 | 3.9% / 1.01 / 32 | 2.5% / 1.24 / 26 | 3.5% / 1.00 / 22 |
| 58 | 0.6% / 0.30 / 29 | 1.4% / 0.68 / 45 | 7.7% / 1.98 / 46 | -1.9% / -1.14 / 37 | 4.0% / 1.16 / 37 |
| 59 | 2.7% / 1.26 / 24 | 0.1% / 0.06 / 43 | 7.1% / 1.30 / 57 | 1.6% / 0.77 / 41 | 6.3% / 1.29 / 32 |
| 60 | 5.1% / 1.49 / 17 | 2.2% / 1.00 / 35 | 4.0% / 0.76 / 33 | 1.1% / 0.62 / 23 | 4.0% / 1.04 / 25 |
| 61 | 6.2% / 1.41 / 31 | 2.5% / 0.75 / 58 | 7.7% / 1.04 / 63 | 0.7% / 0.27 / 44 | 3.2% / 0.66 / 40 |
| 62 | 6.2% / 1.41 / 31 | 2.5% / 0.75 / 58 | 7.7% / 1.04 / 63 | -0.1% / -0.01 / 46 | 6.0% / 1.02 / 43 |
| 63 | 2.5% / 0.83 / 15 | 5.2% / 2.11 / 21 | 1.9% / 0.51 / 29 | -0.5% / -0.54 / 15 | 4.6% / 1.04 / 21 |
| 64 | 5.9% / 1.70 / 18 | 2.7% / 1.12 / 35 | -0.4% / -0.05 / 36 | 0.5% / 0.29 / 25 | 8.8% / 1.62 / 25 |
| 65 | 2.8% / 1.15 / 15 | 1.1% / 0.63 / 41 | 3.9% / 1.01 / 32 | 2.5% / 1.24 / 26 | 0.7% / 0.36 / 21 |
| 66 | 1.5% / 0.51 / 15 | 5.9% / 2.32 / 21 | 0.1% / 0.05 / 29 | -0.1% / -0.11 / 15 | 7.3% / 1.44 / 21 |
| 67 | 1.7% / 0.94 / 29 | 2.5% / 1.26 / 54 | 4.0% / 0.97 / 62 | -0.2% / -0.08 / 39 | 4.8% / 1.39 / 36 |
| 68 | 3.9% / 1.50 / 19 | 1.3% / 0.63 / 36 | 5.2% / 0.88 / 52 | 1.6% / 0.71 / 28 | 8.8% / 1.44 / 25 |
| 69 | 0.9% / 0.99 / 15 | 0.1% / 0.05 / 41 | 3.3% / 1.40 / 32 | 2.7% / 1.47 / 26 | 0.3% / 0.16 / 22 |
| 70 | 3.9% / 1.51 / 17 | 1.4% / 0.73 / 41 | 2.9% / 0.73 / 35 | 1.4% / 0.75 / 30 | 1.1% / 0.55 / 22 |
| 71 | 1.3% / 0.76 / 29 | 2.9% / 1.45 / 48 | 3.2% / 0.77 / 58 | -1.3% / -1.13 / 40 | 6.4% / 1.76 / 39 |
| 72 | 1.5% / 0.76 / 28 | 2.2% / 1.33 / 41 | 5.2% / 0.99 / 52 | -0.9% / -0.96 / 33 | 4.1% / 1.53 / 35 |
| 73 | 3.7% / 1.43 / 33 | 1.9% / 0.88 / 52 | 1.3% / 0.31 / 65 | 0.9% / 0.73 / 40 | 4.4% / 1.62 / 38 |
| 74 | 3.5% / 1.43 / 19 | 3.1% / 1.43 / 33 | 1.8% / 0.36 / 39 | -0.5% / -0.46 / 28 | 5.4% / 1.63 / 29 |
| 75 | 1.0% / 0.58 / 26 | 2.9% / 1.54 / 42 | 4.9% / 1.26 / 48 | -1.5% / -1.41 / 32 | 5.5% / 1.60 / 31 |
| 76 | 3.5% / 1.43 / 19 | 3.1% / 1.43 / 33 | 1.8% / 0.36 / 39 | -0.5% / -0.46 / 28 | 5.4% / 1.63 / 29 |
| 77 | 3.9% / 1.51 / 17 | 1.4% / 0.73 / 41 | 2.9% / 0.73 / 35 | 1.4% / 0.75 / 30 | 3.9% / 1.12 / 23 |
| 78 | 3.3% / 1.29 / 29 | 1.3% / 0.68 / 43 | 2.1% / 0.46 / 59 | 1.5% / 1.18 / 34 | 3.9% / 1.43 / 33 |
| 79 | 1.5% / 0.76 / 28 | 2.2% / 1.33 / 40 | 5.2% / 0.99 / 52 | -0.9% / -0.96 / 33 | 4.1% / 1.53 / 35 |
| 80 | 2.0% / 0.75 / 29 | 2.3% / 1.01 / 43 | 2.6% / 0.44 / 59 | 1.6% / 1.16 / 34 | 6.1% / 1.67 / 33 |
| 81 | 1.3% / 0.83 / 17 | 2.5% / 1.48 / 33 | 1.3% / 0.54 / 33 | 0.2% / 0.22 / 22 | 2.0% / 1.01 / 25 |
| 82 | 1.3% / 0.76 / 29 | 2.7% / 1.35 / 49 | 3.1% / 0.77 / 58 | -1.4% / -1.26 / 41 | 6.3% / 1.76 / 39 |
| 83 | 1.0% / 1.19 / 12 | 0.6% / 0.55 / 35 | 3.3% / 1.46 / 27 | 2.3% / 1.33 / 22 | -0.4% / -0.32 / 17 |
| 84 | 7.5% / 2.55 / 19 | 0.1% / 0.07 / 36 | 0.3% / 0.07 / 52 | 0.0% / 0.03 / 28 | 12.6% / 1.89 / 25 |
| 85 | 1.3% / 0.80 / 19 | 2.5% / 1.48 / 33 | 1.2% / 0.53 / 36 | 0.1% / 0.16 / 25 | 2.1% / 1.05 / 28 |
| 86 | 2.2% / 0.69 / 16 | 2.7% / 1.29 / 17 | 2.0% / 0.48 / 31 | 0.5% / 0.46 / 18 | 6.1% / 1.61 / 19 |
| 87 | 7.0% / 1.85 / 29 | 3.1% / 1.26 / 54 | -0.2% / -0.00 / 62 | -0.2% / -0.07 / 39 | 7.6% / 1.50 / 36 |
| 88 | -1.7% / -0.69 / 14 | 4.2% / 1.96 / 20 | 1.9% / 0.49 / 29 | -1.2% / -1.21 / 16 | 8.3% / 2.20 / 22 |
| 89 | -1.7% / -0.69 / 14 | 4.2% / 1.96 / 20 | 1.9% / 0.49 / 29 | -1.2% / -1.21 / 16 | 8.3% / 2.20 / 21 |
| 90 | 5.8% / 1.39 / 29 | 2.7% / 1.01 / 50 | 0.5% / 0.10 / 61 | 1.4% / 0.65 / 37 | 10.9% / 1.76 / 33 |
| 91 | 2.3% / 0.83 / 33 | 2.2% / 0.93 / 52 | 1.8% / 0.31 / 65 | 1.0% / 0.70 / 40 | 6.7% / 1.83 / 38 |
| 92 | 5.7% / 1.63 / 19 | 3.0% / 1.22 / 36 | -1.0% / -0.16 / 42 | 0.3% / 0.19 / 30 | 7.5% / 1.38 / 30 |
| 93 | 7.2% / 2.35 / 22 | -1.3% / -0.48 / 44 | 2.8% / 0.39 / 59 | -0.8% / -0.26 / 41 | 12.6% / 1.72 / 35 |
| 94 | 3.3% / 1.36 / 12 | 1.0% / 0.65 / 35 | 3.3% / 0.88 / 27 | 2.4% / 1.21 / 22 | 1.6% / 0.79 / 17 |
| 95 | 6.2% / 1.62 / 32 | 3.8% / 1.38 / 62 | 1.9% / 0.34 / 73 | 0.5% / 0.25 / 49 | 6.1% / 1.20 / 45 |
| 96 | 5.7% / 1.32 / 29 | 1.9% / 0.65 / 50 | 0.7% / 0.14 / 61 | 0.1% / 0.04 / 37 | 9.5% / 1.56 / 33 |
| 97 | 3.1% / 1.75 / 24 | -1.3% / -1.24 / 35 | 5.4% / 1.16 / 52 | 0.3% / 0.24 / 33 | 2.7% / 1.20 / 30 |
| 98 | 2.6% / 1.56 / 20 | -1.2% / -1.26 / 28 | 6.1% / 1.32 / 46 | 0.9% / 0.81 / 27 | 2.1% / 0.95 / 25 |
| 99 | 2.0% / 1.30 / 24 | -0.1% / -0.08 / 43 | 0.2% / 0.08 / 57 | 1.8% / 1.03 / 42 | 5.5% / 1.44 / 35 |
| 100 | 2.2% / 0.69 / 16 | 2.7% / 1.29 / 17 | 2.0% / 0.48 / 31 | 0.1% / 0.11 / 20 | 5.5% / 1.44 / 21 |
| 101 | 0.4% / 0.64 / 12 | 0.2% / 0.22 / 31 | 3.7% / 1.52 / 25 | 1.4% / 1.40 / 19 | 0.0% / 0.03 / 17 |
| 102 | 0.2% / 0.40 / 12 | 0.3% / 0.32 / 31 | 4.0% / 1.65 / 25 | 1.1% / 1.15 / 19 | -0.2% / -0.12 / 17 |
| 103 | 1.8% / 0.92 / 19 | 0.7% / 0.47 / 34 | 4.5% / 0.86 / 50 | 0.1% / 0.07 / 26 | 5.5% / 1.44 / 25 |
| 104 | 2.7% / 1.04 / 24 | -1.6% / -0.65 / 43 | 5.9% / 0.99 / 57 | 0.2% / 0.08 / 42 | 9.7% / 1.45 / 35 |
| 105 | 1.4% / 1.59 / 14 | 0.3% / 0.27 / 34 | 3.1% / 1.42 / 30 | 1.9% / 1.11 / 26 | -1.1% / -1.09 / 17 |
| 106 | 3.0% / 1.37 / 25 | 0.4% / 0.22 / 43 | 6.0% / 1.00 / 60 | 0.9% / 0.48 / 40 | 4.7% / 0.98 / 38 |
| 107 | 3.0% / 1.37 / 25 | 0.2% / 0.12 / 44 | 6.0% / 1.01 / 60 | 0.8% / 0.39 / 41 | 4.4% / 0.92 / 39 |
| 108 | 1.0% / 0.55 / 16 | 1.7% / 0.99 / 19 | 0.9% / 0.28 / 35 | -0.2% / -0.29 / 18 | 6.7% / 1.85 / 19 |
| 109 | 1.7% / 1.00 / 19 | -0.6% / -0.61 / 29 | 3.3% / 0.98 / 41 | -0.4% / -0.42 / 25 | 5.1% / 1.54 / 25 |
| 110 | 4.8% / 1.20 / 26 | 1.9% / 0.67 / 42 | 3.8% / 0.72 / 48 | -1.9% / -0.96 / 32 | 7.2% / 1.28 / 31 |
| 111 | 1.7% / 0.96 / 23 | -0.6% / -0.65 / 34 | 3.3% / 0.96 / 46 | -0.4% / -0.44 / 31 | 5.2% / 1.57 / 29 |
| 112 | 1.3% / 1.30 / 17 | -0.2% / -0.16 / 41 | 3.1% / 1.33 / 35 | 2.1% / 1.22 / 30 | 0.3% / 0.16 / 23 |
| 113 | 0.9% / 0.46 / 16 | 2.0% / 1.17 / 17 | 3.2% / 0.97 / 31 | -1.2% / -1.17 / 18 | 3.4% / 1.41 / 19 |
| 114 | 1.9% / 1.26 / 20 | -0.1% / -0.04 / 35 | 1.1% / 0.48 / 48 | 1.8% / 1.04 / 30 | 3.7% / 1.17 / 25 |
| 115 | 2.7% / 1.13 / 15 | 1.3% / 0.64 / 41 | 3.2% / 0.77 / 32 | 1.8% / 0.81 / 31 | 3.1% / 0.81 / 23 |
| 116 | 1.6% / 0.92 / 19 | 0.0% / 0.02 / 33 | 1.2% / 0.53 / 44 | 1.7% / 0.91 / 28 | 3.3% / 1.40 / 25 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_b508` | 3 | 0.98 | 0.98/0.99 | 0.91/0.96 |
| 1 | `cfg_0079` | 4 | 0.87 | 0.87/0.93 | 0.74/0.74 |
| 2 | `cfg_e944` | 4 | 0.99 | 0.99/1.00 | 0.95/0.98 |
| 3 | `cfg_88ae` | 22 | 0.82 | 0.82/0.91 | 0.53/0.76 |
| 4 | `cfg_78a9` | 3 | 0.98 | 0.99/0.99 | 0.94/0.94 |
| 5 | `cfg_edbe` | 12 | 0.84 | 0.86/0.88 | 0.60/0.68 |
| 6 | `cfg_fc76` | 4 | 0.85 | 0.87/0.90 | 0.81/0.82 |
| 7 | `cfg_073f` | 3 | 0.98 | 0.99/0.99 | 0.95/0.98 |
| 8 | `cfg_7768` | 8 | 0.92 | 0.91/0.92 | 0.73/0.81 |
| 9 | `cfg_0a24` | 6 | 0.86 | 0.88/0.89 | 0.72/0.74 |
| 10 | `cfg_9ca8` | 2 | 0.97 | 0.97/0.97 | 0.91/0.91 |
| 11 | `cfg_63e3` | 7 | 0.83 | 0.75/0.96 | 0.37/0.83 |
| 12 | `cfg_5e5b` | 16 | 0.88 | 0.84/0.94 | 0.52/0.78 |
| 13 | `cfg_0d6e` | 4 | 0.87 | 0.86/0.93 | 0.74/0.75 |
| 14 | `cfg_ec7a` | 6 | 0.89 | 0.90/0.97 | 0.66/0.81 |
| 15 | `cfg_255c` | 9 | 0.85 | 0.79/0.96 | 0.56/0.86 |
| 16 | `cfg_779c` | 5 | 0.85 | 0.88/0.95 | 0.45/0.84 |
| 17 | `cfg_6a58` | 7 | 0.84 | 0.88/0.88 | 0.70/0.74 |
| 18 | `cfg_7459` | 3 | 0.99 | 1.00/1.00 | 0.97/0.98 |
| 19 | `cfg_181b` | 3 | 0.97 | 0.98/0.99 | 0.93/0.97 |
| 20 | `cfg_954a` | 9 | 0.88 | 0.82/0.96 | 0.56/0.88 |
| 21 | `cfg_19f3` | 4 | 0.95 | 0.97/0.98 | 0.85/0.89 |
| 22 | `cfg_ab70` | 4 | 0.91 | 0.89/0.89 | 0.42/0.42 |
| 23 | `cfg_9f9e` | 6 | 0.86 | 0.90/0.90 | 0.60/0.61 |
| 24 | `cfg_21ad` | 4 | 0.82 | 0.87/0.91 | 0.80/0.81 |
| 25 | `cfg_5bbe` | 6 | 0.92 | 0.83/0.97 | 0.48/0.89 |
| 26 | `cfg_7fb7` | 2 | 0.92 | 0.89/0.89 | 0.78/0.78 |
| 27 | `cfg_80ab` | 7 | 0.83 | 0.82/0.84 | 0.53/0.64 |
| 28 | `cfg_b8bd` | 9 | 0.83 | 0.82/0.86 | 0.57/0.68 |
| 29 | `cfg_2579` | 2 | 0.95 | 0.96/0.96 | 0.88/0.88 |
| 30 | `cfg_28e8` | 2 | 0.90 | 0.88/0.88 | 0.61/0.61 |
| 31 | `cfg_3e74` | 7 | 0.81 | 0.83/0.86 | 0.60/0.69 |
| 32 | `cfg_7c70` | 7 | 0.84 | 0.81/0.89 | 0.57/0.65 |
| 33 | `cfg_2b38` | 3 | 0.85 | 0.82/0.89 | 0.67/0.77 |
| 34 | `cfg_5126` | 5 | 0.89 | 0.89/0.91 | 0.65/0.74 |
| 35 | `cfg_91ec` | 8 | 0.87 | 0.90/0.96 | 0.64/0.79 |
| 36 | `cfg_2c28` | 3 | 0.99 | 0.99/0.99 | 0.94/0.94 |
| 37 | `cfg_2e55` | 1 | n/a | n/a/n/a | n/a/n/a |
| 38 | `cfg_be7d` | 2 | 0.84 | 0.88/0.88 | 0.84/0.84 |
| 39 | `cfg_80cc` | 3 | 0.98 | 0.99/0.99 | 0.94/0.97 |
| 40 | `cfg_e77e` | 7 | 0.83 | 0.88/0.90 | 0.51/0.67 |
| 41 | `cfg_3d90` | 2 | 1.00 | 1.00/1.00 | 1.00/1.00 |
| 42 | `cfg_cb34` | 7 | 0.87 | 0.85/0.89 | 0.64/0.76 |
| 43 | `cfg_8c78` | 4 | 0.84 | 0.82/0.92 | 0.57/0.69 |
| 44 | `cfg_c328` | 9 | 0.84 | 0.86/0.96 | 0.68/0.80 |
| 45 | `cfg_4fed` | 2 | 1.00 | 1.00/1.00 | 1.00/1.00 |
| 46 | `cfg_d569` | 3 | 0.90 | 0.89/0.94 | 0.73/0.86 |
| 47 | `cfg_847f` | 6 | 0.95 | 0.97/0.97 | 0.80/0.81 |
| 48 | `cfg_7da8` | 3 | 0.82 | 0.90/0.93 | 0.86/0.92 |
| 49 | `cfg_d53b` | 4 | 0.87 | 0.94/0.94 | 0.81/0.81 |
| 50 | `cfg_ea55` | 3 | 0.92 | 0.87/0.91 | 0.62/0.73 |
| 51 | `cfg_b639` | 5 | 0.85 | 0.82/0.83 | 0.61/0.63 |
| 52 | `cfg_9afd` | 2 | 0.85 | 0.80/0.80 | 0.73/0.73 |
| 53 | `cfg_7550` | 4 | 0.87 | 0.87/0.93 | 0.75/0.75 |
| 54 | `cfg_8009` | 1 | n/a | n/a/n/a | n/a/n/a |
| 55 | `cfg_8e1b` | 1 | n/a | n/a/n/a | n/a/n/a |
| 56 | `cfg_9bd4` | 2 | 0.93 | 0.95/0.95 | 0.98/0.98 |
| 57 | `cfg_dcbc` | 2 | 0.89 | 0.93/0.93 | 0.86/0.86 |
| 58 | `cfg_b409` | 2 | 0.92 | 0.88/0.88 | 0.65/0.65 |
| 59 | `cfg_b6d3` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 4.319e-04 over 4608 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 219.0, participation ratio 8.1, 95%-variance components 53 (rank bound T = 1259); raw grid 4608; raw + known prior 192708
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
