# Screening funnel -- gf_rty_v1 (development stages only)

- Code: `a8678d3211a9` (dirty working tree: True, diff sha256 `2ea3898df538`)
- Config: `configs/funnel/gf_funnel_rty_v1.yaml` sha256 `53d9ad32541be066`; seed 2026121303
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'RTY': '2026-10-16', 'ES': '2026-10-16'}
- Frozen manifest sha256: `1d8eb7c5fee42cec` (45 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No config of this gap-fade engine has been scored on RTY futures. RTY 2023-2024 gated many other families (mean reversion, Bollinger fades and breakouts, the BB-inside-KC squeeze, noise band, Donchian, MA crossover, Fibonacci, value area and more) and the researcher has read those results. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No metrics of this gap-fade engine have been computed on RTY 2025+. Other families were scored there, so the researcher has seen how that period treated intraday trading.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 11664 | 11664 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 11664 | 11664 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 11664 | 7287 | 4377 | 0 |  | 0 | 62.47 | 62.47 |  |
| 3 performance & risk | hard_gate | 7287 | 74 | 7213 | 0 |  | 0 | 0.63 | 1.02 |  |
| 4 parameter stability | hard_gate | 74 | 73 | 1 | 0 |  | 0 | 0.63 | 98.65 |  |
| 5 time stability | hard_gate | 73 | 71 | 2 | 0 |  | 71 | 0.61 | 97.26 |  |
| 6 deduplication | dedup | 71 | 45 |  |  | 26 |  | 0.39 | 63.38 | best 2 per cluster |
| 7 execution stress | hard_gate | 45 | 45 | 0 | 0 |  | 0 | 0.39 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 45 |  |  |  |  |  |  |  | diagnostic only: unverified: 45 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 4377 |
| s2:hard_reject:years_with_>=10_trades | 2286 |
| s3:hard_reject:max_drawdown | 58 |
| s3:hard_reject:net_return | 4449 |
| s3:hard_reject:sharpe | 7213 |
| s4:hard_reject:local_frac_profitable | 1 |
| s5:hard_reject:profitable_years | 2 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | target/time/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_f154` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=inside, entry=conf5, target=none, stop=atr0.25, exit=120m, side=short | 0/90/0/63 | 153 | 24.2% | 4.4% | 0.96 | -4.4% | 357 | 1.66 | 2.6% | 69.0 | 5/5 | 1.00 | 0.50 | 0.46 | 4 | 14.1% | 0.42 | 0.73 | 22.8% | 20.7% | 24.9% | 21.9%/16.4% | 9.2 (interpolated) | pass | 0.236 (unverified) | 0.17 |
| 2 | `cfg_aed2` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=inside, entry=conf5, target=none, stop=atr0.25, exit=120m, side=short | 0/90/0/63 | 153 | 24.2% | 4.4% | 0.96 | -4.4% | 357 | 1.66 | 2.6% | 69.0 | 5/5 | 1.00 | 0.50 | 0.46 | 4 | 14.1% | 0.42 | 0.73 | 22.8% | 20.7% | 24.9% | 21.9%/15.1% | 9.2 (interpolated) | pass | 0.236 (unverified) | 0.17 |
| 3 | `cfg_a0ad` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=any, entry=conf5, target=none, stop=atr0.25, exit=120m, side=short | 0/174/0/115 | 289 | 27.2% | 4.9% | 0.90 | -8.2% | 303 | 1.36 | 5.0% | 130.0 | 5/5 | 1.00 | 0.53 | 0.37 | 4 | 16.8% | 0.38 | 0.68 | 24.4% | 21.2% | 30.1% | 25.9%/19.8% | 6.1 (interpolated) | pass | 0.214 (unverified) | 0.09 |
| 4 | `cfg_e4fd` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=none, gap_loc=inside, entry=conf5, target=none, stop=atr0.5, exit=120m, side=both | 0/124/0/22 | 146 | 23.8% | 4.4% | 0.89 | -4.2% | 259 | 1.59 | 3.2% | 65.7 | 6/6 | 0.67 | 0.41 | 0.48 | 4 | 12.7% | 0.47 | 0.68 | 21.7% | 20.2% | 23.7% | 21.9%/16.0% | 9.5 (interpolated) | pass | 0.203 (unverified) | 0.07 |
| 5 | `cfg_c7cb` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=any, entry=conf5, target=none, stop=atr0.25, exit=120m, side=short | 0/180/0/122 | 302 | 27.4% | 5.0% | 0.89 | -9.9% | 303 | 1.34 | 5.2% | 136.5 | 5/5 | 1.00 | 0.54 | 0.35 | 4 | 17.3% | 0.37 | 0.70 | 23.4% | 20.5% | 33.3% | 24.0%/17.8% | 5.8 (interpolated) | pass | 0.203 (unverified) | -0.00 |
| 6 | `cfg_785a` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=inside, entry=conf5, target=none, stop=ext, exit=120m, side=both | 0/58/0/88 | 146 | 20.2% | 3.8% | 0.92 | -2.5% | 273 | 1.72 | 1.7% | 65.5 | 6/6 | 0.83 | 0.56 | 0.36 | 5 | 11.3% | 0.44 | 0.76 | 18.7% | 17.5% | 19.9% | 18.0%/14.9% | 8.8 (interpolated) | pass | 0.202 (unverified) | 0.20 |
| 7 | `cfg_b1ed` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=any, entry=open, target=full, stop=ext, exit=eod, side=both | 203/0/4/725 | 932 | 27.1% | 4.9% | 0.88 | -9.1% | 493 | 1.30 | 2.4% | 422.2 | 3/3 | 1.00 | 0.76 | 0.12 | 4 | 8.9% | 0.60 | 0.69 | 16.9% | 8.9% | 15.8% | 23.7%/18.9% | 2.5 (interpolated) | pass | 0.187 (unverified) | -0.50 |
| 8 | `cfg_237b` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=none, gap_loc=any, entry=open, target=full, stop=ext, exit=eod, side=both | 96/0/4/481 | 581 | 25.8% | 4.7% | 0.89 | -8.2% | 489 | 1.42 | 2.1% | 262.6 | 4/4 | 1.00 | 0.83 | 0.05 | 4 | 9.6% | 0.57 | 0.71 | 19.7% | 13.7% | 19.0% | 23.8%/16.4% | 3.4 (interpolated) | pass | 0.188 (unverified) | -0.14 |
| 9 | `cfg_d7b4` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=any, entry=conf5, target=none, stop=atr0.5, exit=120m, side=short | 0/263/0/39 | 302 | 27.0% | 4.9% | 0.78 | -9.2% | 231 | 1.29 | 6.6% | 136.5 | 5/5 | 1.00 | 0.40 | 0.37 | 5 | 14.9% | 0.42 | 0.71 | 23.0% | 20.2% | 23.6% | 24.9%/18.0% | 5.7 (interpolated) | pass | 0.148 (unverified) | -0.23 |
| 10 | `cfg_dd58` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=none, gap_loc=outside, entry=open, target=full, stop=ext, exit=eod, side=both | 56/0/4/279 | 339 | 21.1% | 3.9% | 0.89 | -8.4% | 456 | 1.59 | 1.6% | 152.2 | 4/4 | 1.00 | 0.78 | 0.11 | 4 | 4.8% | 0.71 | 0.73 | 17.1% | 14.5% | 18.6% | 19.0%/13.2% | 4.2 (interpolated) | pass | 0.201 (unverified) | 0.23 |
| 11 | `cfg_ddcc` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=any, entry=open, target=full, stop=ext, exit=eod, side=short | 118/0/3/415 | 536 | 18.6% | 3.5% | 0.79 | -6.4% | 414 | 1.42 | 1.3% | 239.9 | 3/3 | 1.00 | 0.73 | 0.05 | 4 | 5.6% | 0.63 | 0.91 | 13.1% | 7.9% | 13.9% | 16.8%/11.1% | 2.9 (interpolated) | pass | 0.104 (unverified) | -0.65 |
| 12 | `cfg_0784` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=any, entry=open, target=none, stop=ext, exit=eod, side=short | 0/0/71/516 | 587 | 24.6% | 4.5% | 0.80 | -7.4% | 549 | 1.40 | 7.2% | 263.8 | 3/3 | 1.00 | 0.73 | 0.07 | 3 | 9.2% | 0.62 | 0.74 | 19.3% | 12.7% | 22.1% | 22.7%/17.7% | 3.3 (interpolated) | pass | 0.138 (unverified) | -1.02 |
| 13 | `cfg_9a77` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=inside, entry=conf5, target=none, stop=atr0.25, exit=120m, side=both | 0/152/0/121 | 273 | 22.6% | 4.2% | 0.78 | -6.2% | 347 | 1.31 | 4.5% | 123.1 | 5/5 | 1.00 | 0.31 | 0.46 | 4 | 11.6% | 0.42 | 0.79 | 20.1% | 16.8% | 21.4% | 20.5%/14.8% | 5.3 (interpolated) | pass | 0.135 (unverified) | -0.18 |
| 14 | `cfg_c6e9` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=inside, entry=conf5, target=none, stop=atr0.25, exit=120m, side=both | 0/152/0/121 | 273 | 22.6% | 4.2% | 0.78 | -6.2% | 347 | 1.31 | 4.5% | 123.1 | 5/5 | 1.00 | 0.31 | 0.46 | 4 | 11.6% | 0.42 | 0.79 | 20.1% | 16.8% | 21.4% | 20.6%/14.1% | 5.3 (interpolated) | pass | 0.135 (unverified) | -0.19 |
| 15 | `cfg_7c68` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=any, entry=conf5, target=none, stop=atr0.5, exit=120m, side=short | 0/188/0/26 | 214 | 22.1% | 4.1% | 0.76 | -6.1% | 209 | 1.36 | 4.7% | 96.3 | 6/6 | 1.00 | 0.23 | 0.53 | 5 | 14.8% | 0.30 | 0.75 | 19.4% | 17.2% | 19.3% | 19.5%/12.5% | 6.6 (interpolated) | pass | 0.135 (unverified) | 0.19 |
| 16 | `cfg_02bd` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=none, gap_loc=any, entry=open, target=none, stop=ext, exit=eod, side=short | 0/0/59/368 | 427 | 24.5% | 4.5% | 0.89 | -6.8% | 605 | 1.54 | 5.8% | 191.6 | 4/4 | 1.00 | 0.71 | 0.18 | 3 | 10.1% | 0.57 | 0.72 | 21.0% | 15.9% | 19.4% | 22.7%/17.4% | 4.2 (interpolated) | pass | 0.187 (unverified) | -0.54 |
| 17 | `cfg_9fa7` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=none, gap_loc=any, entry=open, target=none, stop=ext, exit=120m, side=short | 0/70/0/357 | 427 | 22.4% | 4.1% | 0.89 | -4.8% | 492 | 1.52 | 2.3% | 191.9 | 5/5 | 1.00 | 0.73 | 0.16 | 3 | 8.0% | 0.62 | 0.74 | 18.9% | 14.1% | 18.8% | 21.0%/16.2% | 3.9 (interpolated) | pass | 0.187 (unverified) | -0.19 |
| 18 | `cfg_fc05` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=none, gap_loc=outside, entry=open, target=full, stop=ext, exit=eod, side=both | 32/0/4/185 | 221 | 20.2% | 3.7% | 0.89 | -8.0% | 489 | 1.78 | 1.4% | 99.4 | 3/3 | 1.00 | 0.74 | 0.15 | 4 | 5.7% | 0.66 | 0.76 | 17.3% | 15.3% | 18.6% | 17.6%/13.5% | 5.7 (interpolated) | pass | 0.192 (unverified) | 0.59 |
| 19 | `cfg_7712` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=any, entry=open, target=none, stop=ext, exit=120m, side=short | 0/66/0/340 | 406 | 18.9% | 3.5% | 0.80 | -4.7% | 492 | 1.47 | 2.2% | 182.4 | 5/5 | 0.80 | 0.61 | 0.18 | 3 | 4.4% | 0.74 | 0.87 | 15.1% | 11.2% | 14.6% | 16.7%/12.2% | 3.6 (interpolated) | pass | 0.128 (unverified) | -0.16 |
| 20 | `cfg_0866` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=none, gap_loc=any, entry=open, target=full, stop=atr0.25, exit=120m, side=both | 70/97/0/157 | 324 | 34.6% | 6.1% | 0.86 | -9.1% | 414 | 1.29 | 4.1% | 148.0 | 4/4 | 1.00 | 0.47 | 0.39 | 3 | 8.1% | 0.77 | 0.62 | 29.6% | 26.7% | 15.5% | 30.7%/22.7% | 6.2 (interpolated) | pass | 0.204 (unverified) | -0.42 |
| 21 | `cfg_af7b` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=none, gap_loc=any, entry=open, target=full, stop=ext, exit=eod, side=short | 55/0/3/275 | 333 | 17.0% | 3.2% | 0.76 | -4.7% | 344 | 1.57 | 1.2% | 149.9 | 4/4 | 1.00 | 0.71 | 0.05 | 4 | 6.3% | 0.58 | 1.00 | 13.8% | 11.2% | 14.3% | 16.0%/11.1% | 3.8 (interpolated) | pass | 0.085 (unverified) | -0.44 |
| 22 | `cfg_2410` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=none, gap_loc=any, entry=open, target=full, stop=atr0.25, exit=120m, side=short | 38/61/0/76 | 175 | 23.6% | 4.3% | 0.81 | -4.8% | 143 | 1.44 | 2.4% | 79.5 | 4/4 | 1.00 | 0.45 | 0.36 | 5 | 7.6% | 0.66 | 0.80 | 21.8% | 20.3% | 9.6% | 21.7%/16.1% | 7.8 (interpolated) | pass | 0.152 (unverified) | 0.01 |
| 23 | `cfg_7e1b` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=none, gap_loc=any, entry=open, target=full, stop=ext, exit=eod, side=short | 66/0/8/353 | 427 | 16.7% | 3.1% | 0.80 | -6.8% | 659 | 1.41 | 2.1% | 192.3 | 4/4 | 1.00 | 0.54 | 0.27 | 3 | 6.1% | 0.62 | 0.72 | 11.4% | 8.0% | 12.3% | 15.0%/10.5% | 3.1 (interpolated) | pass | 0.147 (unverified) | -0.69 |
| 24 | `cfg_7f76` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=none, gap_loc=any, entry=open, target=full, stop=atr0.25, exit=eod, side=short | 57/0/29/89 | 175 | 30.0% | 5.4% | 0.86 | -6.4% | 137 | 1.48 | 4.6% | 79.5 | 3/3 | 1.00 | 0.54 | 0.32 | 5 | 9.1% | 0.67 | 0.73 | 27.9% | 25.1% | 17.1% | 25.9%/19.0% | 9.6 (interpolated) | pass | 0.180 (unverified) | -0.36 |
| 25 | `cfg_e79a` | timeframe=1min, anchor=mid, gap_min=0.4, gap_max=none, gap_loc=outside, entry=open, target=none, stop=ext, exit=eod, side=short | 0/0/31/202 | 233 | 16.5% | 3.1% | 0.84 | -3.9% | 556 | 1.74 | 3.0% | 104.3 | 3/3 | 1.00 | 0.51 | 0.33 | 3 | 5.7% | 0.66 | 0.82 | 14.3% | 12.2% | 12.8% | 14.8%/8.8% | 4.9 (interpolated) | pass | 0.148 (unverified) | -0.48 |
| 26 | `cfg_d07b` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=none, gap_loc=outside, entry=open, target=full, stop=ext, exit=eod, side=short | 34/0/3/157 | 194 | 13.0% | 2.5% | 0.77 | -4.7% | 569 | 1.79 | 0.9% | 86.7 | 4/4 | 1.00 | 0.65 | 0.11 | 4 | 4.5% | 0.61 | 1.00 | 11.4% | 9.6% | 13.0% | 12.3%/9.1% | 4.7 (interpolated) | pass | 0.079 (unverified) | -0.12 |
| 27 | `cfg_b987` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=any, entry=open, target=none, stop=ext, exit=eod, side=short | 0/0/56/350 | 406 | 20.0% | 3.7% | 0.80 | -7.4% | 618 | 1.48 | 5.5% | 182.4 | 4/4 | 1.00 | 0.66 | 0.14 | 3 | 5.2% | 0.72 | 0.78 | 15.8% | 12.0% | 15.2% | 17.9%/14.0% | 3.7 (interpolated) | pass | 0.134 (unverified) | -0.59 |
| 28 | `cfg_5bf9` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=1.0, gap_loc=inside, entry=open, target=none, stop=ext, exit=120m, side=short | 0/23/0/130 | 153 | 15.0% | 2.8% | 0.77 | -2.4% | 411 | 1.92 | 0.7% | 68.7 | 5/5 | 0.80 | 0.58 | 0.19 | 4 | 8.6% | 0.39 | 1.09 | 13.9% | 12.6% | 16.2% | 13.8%/9.7% | 6.6 (interpolated) | pass | 0.091 (unverified) | 0.15 |
| 29 | `cfg_04f3` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=any, entry=brk15, target=none, stop=atr0.25, exit=eod, side=long | 0/0/81/100 | 181 | 25.2% | 4.6% | 0.82 | -7.4% | 269 | 1.45 | 7.5% | 82.1 | 3/3 | 1.00 | 0.73 | 0.09 | 4 | 11.9% | 0.53 | 0.74 | 23.7% | 21.7% | 14.5% | 22.9%/16.6% | 8.2 (interpolated) | pass | 0.155 (unverified) | 0.13 |
| 30 | `cfg_6e53` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=any, entry=conf15, target=none, stop=ext, exit=eod, side=long | 0/0/78/99 | 177 | 26.9% | 4.9% | 0.89 | -7.8% | 318 | 1.50 | 7.1% | 80.3 | 4/4 | 1.00 | 0.52 | 0.38 | 4 | 11.8% | 0.55 | 0.69 | 25.2% | 23.1% | 24.6% | 24.9%/18.7% | 9.0 (interpolated) | pass | 0.203 (unverified) | 0.18 |
| 31 | `cfg_ef28` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=inside, entry=conf15, target=none, stop=ext, exit=eod, side=long | 0/0/49/55 | 104 | 18.1% | 3.4% | 0.94 | -4.6% | 157 | 1.70 | 4.3% | 47.0 | 4/4 | 1.00 | 0.49 | 0.44 | 4 | 13.2% | 0.27 | 0.63 | 17.1% | 16.3% | 16.9% | 16.0%/11.8% | 10.3 (interpolated) | pass | 0.243 (unverified) | -0.10 |
| 32 | `cfg_c917` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=inside, entry=conf15, target=none, stop=ext, exit=eod, side=long | 0/0/50/56 | 106 | 19.1% | 3.6% | 0.98 | -4.6% | 157 | 1.74 | 4.4% | 47.8 | 4/4 | 1.00 | 0.54 | 0.44 | 5 | 13.5% | 0.27 | 0.59 | 18.1% | 17.1% | 17.9% | 17.4%/14.1% | 10.5 (interpolated) | pass | 0.275 (unverified) | -0.16 |
| 33 | `cfg_cc6f` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=any, entry=conf15, target=none, stop=ext, exit=60m, side=long | 0/70/0/38 | 108 | 9.9% | 1.9% | 0.83 | -3.2% | 366 | 1.51 | 0.8% | 49.0 | 5/5 | 1.00 | 0.57 | 0.26 | 4 | 4.1% | 0.58 | 0.59 | 8.8% | 7.8% | 8.9% | 8.8%/7.2% | 6.0 (interpolated) | pass | 0.192 (unverified) | 0.42 |
| 34 | `cfg_2550` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=none, gap_loc=any, entry=open, target=none, stop=atr0.25, exit=120m, side=short | 0/98/0/77 | 175 | 24.7% | 4.5% | 0.81 | -5.6% | 137 | 1.45 | 2.9% | 79.5 | 4/4 | 1.00 | 0.35 | 0.45 | 4 | 10.9% | 0.53 | 0.84 | 22.5% | 21.2% | 9.4% | 22.7%/17.8% | 8.5 (interpolated) | pass | 0.146 (unverified) | 0.18 |
| 35 | `cfg_4f72` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=none, gap_loc=inside, entry=open, target=none, stop=ext, exit=120m, side=short | 0/23/0/130 | 153 | 15.0% | 2.8% | 0.77 | -2.4% | 411 | 1.92 | 0.7% | 68.7 | 5/5 | 0.80 | 0.58 | 0.19 | 4 | 8.6% | 0.39 | 1.09 | 13.9% | 12.6% | 16.2% | 13.6%/9.1% | 6.6 (interpolated) | pass | 0.091 (unverified) | 0.14 |
| 36 | `cfg_829f` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=none, gap_loc=inside, entry=open, target=none, stop=atr0.25, exit=120m, side=both | 0/52/0/49 | 101 | 21.0% | 3.9% | 0.81 | -5.7% | 251 | 1.65 | 1.5% | 45.9 | 4/4 | 0.75 | 0.25 | 0.56 | 4 | 6.9% | 0.67 | 1.01 | 20.3% | 18.8% | 12.4% | 20.2%/14.7% | 12.0 (interpolated) | pass | 0.128 (unverified) | -0.23 |
| 37 | `cfg_c3b3` | timeframe=1min, anchor=mid, gap_min=0.25, gap_max=none, gap_loc=any, entry=open, target=none, stop=ext, exit=120m, side=both | 0/117/0/622 | 739 | 24.6% | 4.5% | 0.79 | -8.4% | 652 | 1.29 | 3.8% | 334.1 | 5/5 | 0.80 | 0.38 | 0.41 | 3 | 8.9% | 0.63 | 0.69 | 17.7% | 9.9% | 16.4% | 21.8%/16.0% | 2.8 (interpolated) | pass | 0.142 (unverified) | -0.33 |
| 38 | `cfg_91e6` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=any, entry=conf15, target=full, stop=ext, exit=60m, side=long | 63/30/0/45 | 138 | 8.3% | 1.6% | 0.76 | -3.2% | 366 | 1.43 | 0.6% | 62.7 | 4/4 | 0.75 | 0.39 | 0.37 | 3 | 2.3% | 0.72 | 0.62 | 7.1% | 5.9% | 5.6% | 7.6%/5.8% | 4.3 (interpolated) | pass | 0.158 (unverified) | 0.15 |
| 39 | `cfg_7948` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=inside, entry=brk15, target=none, stop=atr0.25, exit=eod, side=long | 0/0/51/56 | 107 | 14.8% | 2.8% | 0.76 | -3.7% | 190 | 1.49 | 4.6% | 48.4 | 3/3 | 0.67 | 0.74 | 0.02 | 4 | 8.7% | 0.38 | 0.75 | 14.2% | 13.1% | 8.8% | 13.7%/10.1% | 8.8 (interpolated) | pass | 0.132 (unverified) | -0.21 |
| 40 | `cfg_269e` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=any, entry=conf15, target=none, stop=ext, exit=eod, side=long | 0/0/47/61 | 108 | 19.6% | 3.6% | 0.78 | -8.9% | 470 | 1.59 | 4.3% | 48.9 | 5/5 | 1.00 | 0.57 | 0.21 | 4 | 7.3% | 0.63 | 0.89 | 18.5% | 17.4% | 18.5% | 18.0%/12.7% | 10.8 (interpolated) | pass | 0.117 (unverified) | 0.67 |
| 41 | `cfg_e875` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=any, entry=conf15, target=none, stop=ext, exit=60m, side=long | 0/113/0/64 | 177 | 13.7% | 2.6% | 0.86 | -3.9% | 259 | 1.42 | 1.3% | 80.4 | 4/4 | 0.75 | 0.55 | 0.31 | 4 | 8.0% | 0.41 | 0.51 | 12.2% | 10.4% | 11.5% | 12.6%/9.5% | 5.2 (interpolated) | pass | 0.214 (unverified) | 0.02 |
| 42 | `cfg_bb3d` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=1.0, gap_loc=any, entry=conf15, target=none, stop=atr0.25, exit=eod, side=long | 0/0/78/99 | 177 | 22.9% | 4.2% | 0.75 | -8.5% | 318 | 1.40 | 7.3% | 80.5 | 4/4 | 1.00 | 0.50 | 0.25 | 4 | 10.5% | 0.52 | 0.78 | 21.4% | 19.4% | 22.3% | 20.9%/14.2% | 7.8 (interpolated) | pass | 0.125 (unverified) | 0.18 |
| 43 | `cfg_1cff` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=none, gap_loc=any, entry=open, target=none, stop=atr0.25, exit=120m, side=both | 0/164/0/160 | 324 | 34.2% | 6.1% | 0.84 | -11.6% | 414 | 1.29 | 5.0% | 147.7 | 4/4 | 1.00 | 0.42 | 0.42 | 3 | 9.3% | 0.73 | 0.68 | 31.0% | 27.0% | 15.1% | 29.8%/21.9% | 6.2 (interpolated) | pass | 0.176 (unverified) | -0.35 |
| 44 | `cfg_bab6` | timeframe=1min, anchor=pc, gap_min=0.1, gap_max=none, gap_loc=inside, entry=brk15, target=none, stop=atr0.25, exit=eod, side=long | 0/0/51/57 | 108 | 14.6% | 2.8% | 0.75 | -3.7% | 270 | 1.48 | 4.6% | 48.8 | 3/3 | 0.67 | 0.79 | -0.04 | 4 | 8.5% | 0.38 | 0.75 | 13.8% | 12.8% | 8.5% | 14.3%/10.5% | 8.5 (interpolated) | pass | 0.128 (unverified) | -0.24 |
| 45 | `cfg_c904` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=none, gap_loc=outside, entry=open, target=full, stop=atr0.25, exit=eod, side=short | 39/0/23/59 | 121 | 19.5% | 3.6% | 0.76 | -5.4% | 226 | 1.51 | 3.4% | 54.7 | 3/3 | 1.00 | 0.54 | 0.22 | 4 | 8.0% | 0.57 | 0.87 | 17.9% | 16.3% | 12.3% | 17.2%/12.1% | 9.4 (interpolated) | pass | 0.122 (unverified) | -0.05 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | -3.2% / -1.29 / 28 | 6.0% / 1.96 / 35 | 5.4% / 0.81 / 34 | 5.6% / 1.21 / 30 | 8.8% / 1.67 / 26 |
| 2 | -3.2% / -1.29 / 28 | 6.0% / 1.96 / 35 | 5.4% / 0.81 / 34 | 5.6% / 1.21 / 30 | 8.8% / 1.67 / 26 |
| 3 | -0.9% / -0.28 / 45 | 8.5% / 2.07 / 67 | 6.6% / 0.88 / 60 | 8.9% / 1.45 / 70 | 1.9% / 0.36 / 47 |
| 4 | -0.8% / -0.18 / 32 | 4.8% / 1.44 / 28 | 3.7% / 0.58 / 29 | 4.6% / 0.89 / 29 | 9.8% / 1.81 / 28 |
| 5 | -1.1% / -0.36 / 46 | 8.8% / 2.12 / 68 | 8.9% / 1.13 / 67 | 8.6% / 1.37 / 71 | 0.1% / 0.05 / 50 |
| 6 | 0.2% / 0.08 / 32 | 4.4% / 1.68 / 28 | 3.1% / 0.59 / 29 | 3.2% / 0.79 / 29 | 8.0% / 1.59 / 28 |
| 7 | 5.5% / 1.74 / 169 | -7.1% / -3.64 / 182 | 16.7% / 1.60 / 206 | 8.8% / 1.90 / 192 | 2.1% / 0.45 / 183 |
| 8 | 5.5% / 1.91 / 92 | -4.8% / -2.55 / 109 | 14.8% / 1.47 / 146 | 6.6% / 1.54 / 123 | 2.5% / 0.57 / 111 |
| 9 | 1.2% / 0.38 / 46 | 5.9% / 1.29 / 68 | 10.6% / 1.14 / 67 | 4.8% / 0.73 / 71 | 2.3% / 0.37 / 50 |
| 10 | 0.5% / 0.39 / 40 | -4.1% / -4.34 / 67 | 15.5% / 1.86 / 97 | 3.6% / 1.03 / 72 | 5.0% / 1.17 / 63 |
| 11 | 0.3% / 0.17 / 96 | -4.9% / -4.82 / 111 | 12.3% / 1.39 / 119 | 9.7% / 2.58 / 125 | 0.9% / 0.35 / 85 |
| 12 | -1.2% / -0.28 / 102 | -2.3% / -0.89 / 127 | 11.6% / 1.31 / 125 | 14.1% / 2.16 / 132 | 1.3% / 0.29 / 101 |
| 13 | -2.2% / -0.51 / 56 | 9.8% / 2.43 / 63 | 4.3% / 0.61 / 54 | 5.1% / 0.99 / 49 | 4.2% / 0.72 / 51 |
| 14 | -2.2% / -0.51 / 56 | 9.8% / 2.43 / 63 | 4.3% / 0.61 / 54 | 5.1% / 0.99 / 49 | 4.2% / 0.72 / 51 |
| 15 | 1.6% / 0.68 / 31 | 3.9% / 1.00 / 46 | 6.3% / 0.86 / 46 | 5.5% / 0.89 / 56 | 3.1% / 0.56 / 35 |
| 16 | -2.4% / -0.93 / 69 | -0.6% / -0.25 / 88 | 10.9% / 1.35 / 93 | 13.0% / 2.20 / 100 | 2.4% / 0.52 / 77 |
| 17 | -2.5% / -1.55 / 69 | -0.5% / -0.22 / 88 | 7.9% / 1.12 / 93 | 13.3% / 2.25 / 100 | 3.3% / 0.73 / 77 |
| 18 | 0.5% / 0.50 / 18 | -3.2% / -4.41 / 47 | 13.7% / 1.70 / 71 | 2.9% / 0.90 / 42 | 5.7% / 1.35 / 43 |
| 19 | -2.4% / -1.46 / 68 | -0.4% / -0.15 / 86 | 3.1% / 0.53 / 84 | 13.8% / 2.31 / 96 | 4.1% / 0.89 / 72 |
| 20 | 9.3% / 2.13 / 41 | -0.3% / -0.07 / 62 | 24.5% / 1.83 / 98 | 2.0% / 0.42 / 58 | -2.7% / -0.37 / 65 |
| 21 | 1.8% / 1.01 / 51 | -3.7% / -4.13 / 67 | 10.0% / 1.19 / 84 | 7.3% / 2.12 / 80 | 1.0% / 0.45 / 51 |
| 22 | 4.2% / 1.61 / 21 | 0.4% / 0.18 / 36 | 14.9% / 1.43 / 58 | 2.7% / 0.78 / 34 | 0.2% / 0.06 / 26 |
| 23 | -2.5% / -1.33 / 69 | -2.5% / -1.70 / 88 | 9.3% / 1.35 / 93 | 10.0% / 2.44 / 100 | 2.0% / 0.64 / 77 |
| 24 | 3.4% / 1.20 / 21 | 1.6% / 0.58 / 36 | 19.1% / 1.51 / 58 | 3.1% / 0.77 / 34 | 0.8% / 0.18 / 26 |
| 25 | 0.3% / 0.15 / 26 | -2.8% / -2.10 / 55 | 9.5% / 1.51 / 58 | 10.2% / 2.17 / 54 | -1.1% / -0.58 / 40 |
| 26 | 0.1% / 0.11 / 20 | -2.1% / -2.61 / 45 | 8.1% / 1.26 / 55 | 3.9% / 1.46 / 46 | 2.6% / 1.23 / 28 |
| 27 | -2.3% / -0.87 / 68 | -0.4% / -0.18 / 86 | 4.8% / 0.77 / 84 | 14.1% / 2.30 / 96 | 3.2% / 0.68 / 72 |
| 28 | -1.4% / -1.26 / 36 | 1.4% / 0.77 / 27 | 5.8% / 1.03 / 27 | 4.3% / 1.07 / 32 | 4.2% / 1.06 / 31 |
| 29 | 2.4% / 0.55 / 42 | 2.0% / 0.56 / 40 | 10.5% / 1.43 / 35 | -3.1% / -0.90 / 27 | 11.9% / 1.44 / 37 |
| 30 | 2.0% / 0.51 / 40 | 6.4% / 1.84 / 29 | 13.6% / 1.90 / 34 | -4.1% / -1.03 / 31 | 7.3% / 0.94 / 43 |
| 31 | 4.4% / 1.16 / 29 | 4.0% / 1.55 / 20 | 4.3% / 1.14 / 18 | -0.0% / 0.00 / 17 | 4.3% / 0.89 / 20 |
| 32 | 4.4% / 1.16 / 29 | 4.9% / 1.77 / 22 | 4.3% / 1.13 / 18 | 0.0% / 0.02 / 17 | 4.2% / 0.89 / 20 |
| 33 | 4.4% / 2.16 / 23 | 0.1% / 0.09 / 16 | 5.5% / 1.90 / 24 | -2.4% / -1.25 / 20 | 2.2% / 0.75 / 25 |
| 34 | 4.8% / 1.77 / 21 | 0.4% / 0.17 / 36 | 12.5% / 1.25 / 58 | 6.1% / 1.12 / 34 | -0.7% / -0.13 / 26 |
| 35 | -1.4% / -1.26 / 36 | 1.4% / 0.77 / 27 | 5.8% / 1.03 / 27 | 4.3% / 1.07 / 32 | 4.2% / 1.06 / 31 |
| 36 | 4.8% / 1.49 / 23 | 2.6% / 0.91 / 15 | 13.1% / 1.61 / 25 | 3.3% / 0.81 / 16 | -3.7% / -0.83 / 22 |
| 37 | -1.5% / -0.49 / 124 | -2.1% / -0.64 / 143 | 10.7% / 1.26 / 159 | 14.4% / 2.13 / 157 | 2.0% / 0.35 / 156 |
| 38 | 1.4% / 0.81 / 35 | -0.5% / -0.38 / 20 | 5.9% / 2.19 / 25 | -0.8% / -0.40 / 24 | 2.2% / 0.85 / 34 |
| 39 | 5.6% / 1.35 / 28 | 1.1% / 0.39 / 28 | 5.0% / 1.26 / 16 | -0.2% / -0.08 / 14 | 2.6% / 0.58 / 21 |
| 40 | 4.2% / 1.12 / 23 | 3.7% / 1.31 / 16 | 11.4% / 1.70 / 24 | -3.9% / -1.35 / 20 | 3.2% / 0.55 / 25 |
| 41 | 2.9% / 1.28 / 40 | 2.3% / 1.01 / 29 | 5.3% / 1.60 / 34 | -2.2% / -0.84 / 31 | 4.9% / 1.14 / 43 |
| 42 | 1.1% / 0.28 / 40 | 5.4% / 1.50 / 29 | 11.2% / 1.43 / 34 | -5.8% / -1.49 / 31 | 10.1% / 1.29 / 43 |
| 43 | 9.5% / 2.25 / 41 | -0.0% / 0.01 / 62 | 22.8% / 1.75 / 98 | 5.5% / 0.86 / 58 | -5.3% / -0.75 / 65 |
| 44 | 5.6% / 1.35 / 28 | 0.8% / 0.29 / 29 | 5.1% / 1.27 / 16 | -0.2% / -0.08 / 14 | 2.7% / 0.61 / 21 |
| 45 | 3.2% / 1.77 / 8 | 1.7% / 0.65 / 31 | 10.7% / 1.15 / 42 | -0.1% / -0.02 / 24 | 3.0% / 0.83 / 16 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_a0ad` | 7 | 0.80 | 0.75/0.80 | 0.47/0.64 |
| 1 | `cfg_02bd` | 2 | 0.92 | 0.92/0.92 | 0.94/0.94 |
| 2 | `cfg_04f3` | 1 | n/a | n/a/n/a | n/a/n/a |
| 3 | `cfg_0784` | 1 | n/a | n/a/n/a | n/a/n/a |
| 4 | `cfg_0866` | 2 | 0.93 | 0.94/0.94 | 0.81/0.81 |
| 5 | `cfg_dd58` | 5 | 0.91 | 0.80/0.89 | 0.34/0.66 |
| 6 | `cfg_7e1b` | 5 | 0.86 | 0.77/0.86 | 0.44/0.82 |
| 7 | `cfg_e4fd` | 6 | 0.87 | 0.84/0.86 | 0.53/0.75 |
| 8 | `cfg_b1ed` | 6 | 0.87 | 0.87/0.93 | 0.53/0.76 |
| 9 | `cfg_2410` | 2 | 0.87 | 0.92/0.92 | 0.50/0.50 |
| 10 | `cfg_2550` | 1 | n/a | n/a/n/a | n/a/n/a |
| 11 | `cfg_269e` | 1 | n/a | n/a/n/a | n/a/n/a |
| 12 | `cfg_5bf9` | 2 | 1.00 | 1.00/1.00 | 1.00/1.00 |
| 13 | `cfg_f154` | 6 | 0.87 | 0.81/0.89 | 0.64/0.77 |
| 14 | `cfg_6e53` | 3 | 0.92 | 0.95/0.96 | 0.83/0.88 |
| 15 | `cfg_9fa7` | 2 | 0.92 | 0.95/0.95 | 0.95/0.95 |
| 16 | `cfg_7948` | 2 | 1.00 | 1.00/1.00 | 1.00/1.00 |
| 17 | `cfg_d7b4` | 3 | 0.84 | 0.85/0.86 | 0.71/0.73 |
| 18 | `cfg_829f` | 1 | n/a | n/a/n/a | n/a/n/a |
| 19 | `cfg_cc6f` | 2 | 0.90 | 0.86/0.86 | 0.57/0.57 |
| 20 | `cfg_9a77` | 2 | 1.00 | 1.00/1.00 | 1.00/1.00 |
| 21 | `cfg_ddcc` | 2 | 0.95 | 0.96/0.96 | 0.92/0.92 |
| 22 | `cfg_c3b3` | 1 | n/a | n/a/n/a | n/a/n/a |
| 23 | `cfg_c904` | 1 | n/a | n/a/n/a | n/a/n/a |
| 24 | `cfg_ef28` | 3 | 0.93 | 0.95/0.97 | 0.82/0.90 |
| 25 | `cfg_d07b` | 1 | n/a | n/a/n/a | n/a/n/a |
| 26 | `cfg_e875` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 5.973e-04 over 11664 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 679.0, participation ratio 28.9, 95%-variance components 188 (rank bound T = 1259); raw grid 11664; raw + known prior 182916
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
