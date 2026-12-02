# Screening funnel -- th_nq_v1 (development stages only)

- Code: `da230f9080e6` (dirty working tree: True, diff sha256 `ecdc5b7b50df`)
- Config: `configs/funnel/th_funnel_nq_v1.yaml` sha256 `980f46b704d22b00`; seed 2026120101
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'ES': '2026-10-16', 'NQ': '2026-10-16'}
- Frozen manifest sha256: `166f8897f750a65b` (321 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- The Trendline Hedge itself has not been scored on NQ 2023-2024. NQ 2023-2024 gated many other families (mean reversion, noise band, squeeze, NR-N, Donchian, MA crossover and more) and the researcher has read those results. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No Trendline Hedge metrics have been computed on NQ 2025+. Other families were scored there, so the researcher has seen how that period treated intraday trend following.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 2880 | 2880 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 2880 | 2880 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 2880 | 2874 | 6 | 0 |  | 2853 | 99.79 | 99.79 |  |
| 3 performance & risk | hard_gate | 2874 | 2471 | 403 | 0 |  | 0 | 85.80 | 85.98 |  |
| 4 parameter stability | hard_gate | 2471 | 2471 | 0 | 0 |  | 0 | 85.80 | 100.00 |  |
| 5 time stability | hard_gate | 2471 | 2470 | 1 | 0 |  | 1265 | 85.76 | 99.96 |  |
| 6 deduplication | dedup | 2470 | 321 |  |  | 2149 |  | 11.15 | 13.00 | best 2 per cluster |
| 7 execution stress | hard_gate | 321 | 321 | 0 | 0 |  | 0 | 11.15 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 321 |  |  |  |  |  |  |  | diagnostic only: unverified: 321 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 6 |
| s3:hard_reject:net_return | 8 |
| s3:hard_reject:sharpe | 403 |
| s5:hard_reject:profitable_years | 1 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | signal/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_f8f1` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5 | 378/391/916 | 1685 | 123.0% | 17.4% | 1.94 | -5.2% | 129 | 1.38 | 33.5% | 854.8 | 5/5 | 1.00 | 1.83 | 0.11 | 5 | 70.6% | 0.43 | 0.19 | 113.5% | 94.3% | 85.2% | 115.9%/105.8% | 7.5 (interpolated) | pass | 0.997 (unverified) | 0.79 |
| 2 | `cfg_006e` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5 | 335/413/963 | 1711 | 133.6% | 18.5% | 1.94 | -6.2% | 176 | 1.39 | 36.7% | 865.2 | 5/5 | 1.00 | 1.86 | 0.08 | 5 | 62.9% | 0.53 | 0.19 | 115.1% | 103.9% | 81.7% | 120.3%/107.9% | 7.8 (interpolated) | pass | 0.997 (unverified) | 0.84 |
| 3 | `cfg_48b8` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5 | 235/432/934 | 1601 | 129.8% | 18.1% | 1.88 | -6.0% | 196 | 1.39 | 35.9% | 812.2 | 5/5 | 1.00 | 1.86 | 0.02 | 5 | 68.9% | 0.47 | 0.20 | 116.6% | 104.9% | 89.5% | 119.5%/107.1% | 8.2 (interpolated) | pass | 0.996 (unverified) | 0.87 |
| 4 | `cfg_648b` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5 | 208/421/882 | 1511 | 121.2% | 17.2% | 1.88 | -6.1% | 218 | 1.40 | 33.4% | 769.1 | 4/4 | 1.00 | 1.82 | 0.07 | 5 | 66.8% | 0.45 | 0.20 | 108.8% | 96.5% | 77.3% | 115.4%/104.4% | 8.3 (interpolated) | pass | 0.996 (unverified) | 0.93 |
| 5 | `cfg_07ea` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=80, dn_trend=on, dn_exit=mid, stop=2.5 | 616/452/465 | 1533 | 137.1% | 18.9% | 1.82 | -5.0% | 220 | 1.36 | 40.7% | 776.1 | 6/6 | 1.00 | 1.71 | 0.11 | 5 | 67.2% | 0.51 | 0.19 | 125.6% | 111.5% | 111.0% | 132.8%/118.1% | 8.8 (interpolated) | pass | 0.992 (unverified) | 0.87 |
| 6 | `cfg_86b9` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5 | 255/404/877 | 1536 | 111.3% | 16.2% | 1.85 | -6.2% | 220 | 1.39 | 32.7% | 771.8 | 5/5 | 1.00 | 1.70 | 0.15 | 5 | 55.8% | 0.50 | 0.20 | 94.6% | 87.3% | 61.3% | 104.3%/89.5% | 7.4 (interpolated) | pass | 0.995 (unverified) | 0.93 |
| 7 | `cfg_9223` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=2.5 | 578/440/448 | 1466 | 132.6% | 18.4% | 1.83 | -5.8% | 239 | 1.37 | 38.8% | 743.5 | 7/7 | 1.00 | 1.74 | 0.10 | 5 | 70.8% | 0.47 | 0.20 | 114.1% | 106.4% | 97.3% | 121.0%/111.8% | 8.9 (interpolated) | pass | 0.993 (unverified) | 0.80 |
| 8 | `cfg_849e` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=2.5 | 467/477/483 | 1427 | 132.6% | 18.4% | 1.74 | -7.2% | 244 | 1.35 | 40.4% | 723.0 | 6/6 | 1.00 | 1.67 | 0.06 | 5 | 76.4% | 0.42 | 0.21 | 119.8% | 111.3% | 119.6% | 123.6%/111.1% | 9.1 (interpolated) | pass | 0.987 (unverified) | 0.68 |
| 9 | `cfg_75d9` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=orig, stop=1.5 | 286/387/873 | 1546 | 104.3% | 15.4% | 1.78 | -6.1% | 220 | 1.37 | 32.5% | 775.3 | 5/5 | 1.00 | 1.67 | 0.11 | 5 | 53.6% | 0.49 | 0.21 | 90.8% | 84.4% | 59.1% | 95.3%/85.8% | 7.3 (interpolated) | pass | 0.991 (unverified) | 0.87 |
| 10 | `cfg_503f` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=2.5 | 706/422/391 | 1519 | 117.7% | 16.9% | 1.78 | -5.4% | 131 | 1.35 | 36.2% | 773.7 | 6/6 | 1.00 | 1.70 | 0.08 | 5 | 68.9% | 0.41 | 0.20 | 108.8% | 90.7% | 95.8% | 111.0%/96.7% | 7.9 (interpolated) | pass | 0.989 (unverified) | 0.56 |
| 11 | `cfg_f4f0` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=180, dn_length=80, dn_trend=on, dn_exit=mid, stop=2.5 | 485/496/504 | 1485 | 133.2% | 18.5% | 1.71 | -8.0% | 287 | 1.33 | 42.3% | 752.8 | 5/5 | 1.00 | 1.74 | -0.03 | 5 | 72.5% | 0.46 | 0.21 | 122.6% | 110.0% | 125.6% | 127.1%/111.6% | 9.0 (interpolated) | pass | 0.984 (unverified) | 0.75 |
| 12 | `cfg_0d34` | timeframe=5min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5 | 191/393/733 | 1317 | 88.9% | 13.6% | 1.76 | -5.4% | 165 | 1.38 | 29.8% | 658.9 | 6/6 | 1.00 | 1.70 | 0.06 | 5 | 56.4% | 0.36 | 0.22 | 81.1% | 74.3% | 65.5% | 83.8%/76.5% | 7.9 (interpolated) | pass | 0.990 (unverified) | 0.78 |
| 13 | `cfg_070b` | timeframe=5min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=2.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5 | 213/388/743 | 1344 | 89.5% | 13.6% | 1.76 | -5.5% | 183 | 1.38 | 29.7% | 670.9 | 5/5 | 1.00 | 1.67 | 0.08 | 5 | 56.8% | 0.37 | 0.22 | 78.5% | 73.9% | 66.3% | 83.5%/75.8% | 7.7 (interpolated) | pass | 0.990 (unverified) | 0.76 |
| 14 | `cfg_4b96` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=mid, stop=1.5 | 535/294/889 | 1718 | 96.4% | 14.5% | 1.66 | -6.7% | 364 | 1.32 | 33.4% | 864.8 | 6/6 | 1.00 | 1.65 | 0.01 | 4 | 47.3% | 0.51 | 0.22 | 87.5% | 81.1% | 72.0% | 90.9%/83.1% | 6.6 (interpolated) | pass | 0.980 (unverified) | 0.70 |
| 15 | `cfg_8fd4` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=40, dn_trend=on, dn_exit=mid, stop=1.5 | 561/303/930 | 1794 | 103.6% | 15.3% | 1.68 | -6.1% | 220 | 1.32 | 35.0% | 903.8 | 5/5 | 1.00 | 1.66 | 0.02 | 5 | 48.0% | 0.54 | 0.21 | 89.5% | 82.5% | 71.0% | 95.4%/85.0% | 6.6 (interpolated) | pass | 0.983 (unverified) | 0.73 |
| 16 | `cfg_da57` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=orig, stop=2.5 | 744/404/388 | 1536 | 113.9% | 16.4% | 1.73 | -5.5% | 131 | 1.34 | 36.0% | 783.6 | 6/6 | 1.00 | 1.64 | 0.09 | 5 | 67.2% | 0.41 | 0.20 | 95.9% | 87.5% | 92.3% | 103.5%/90.9% | 7.6 (interpolated) | pass | 0.985 (unverified) | 0.52 |
| 17 | `cfg_1030` | timeframe=5min, legs=donchian, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5 | 155/398/687 | 1240 | 86.1% | 13.2% | 1.77 | -4.2% | 127 | 1.42 | 28.5% | 617.5 | 2/6 | 1.00 | 1.62 | 0.15 | 5 | 50.2% | 0.42 | 0.22 | 78.6% | 73.8% | 67.9% | 81.4%/72.3% | 8.2 (interpolated) | pass | 0.991 (unverified) | 1.05 |
| 18 | `cfg_07e3` | timeframe=5min, legs=donchian, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=mid, stop=1.5 | 219/351/684 | 1254 | 81.5% | 12.7% | 1.68 | -4.8% | 185 | 1.39 | 28.2% | 627.3 | 3/7 | 1.00 | 1.56 | 0.11 | 5 | 50.0% | 0.39 | 0.25 | 72.5% | 64.7% | 64.2% | 75.4%/66.0% | 7.8 (interpolated) | pass | 0.985 (unverified) | 0.90 |
| 19 | `cfg_740a` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=40, dn_trend=on, dn_exit=mid, stop=1.5 | 49/370/410 | 829 | 79.0% | 12.4% | 1.71 | -4.2% | 252 | 1.48 | 25.0% | 419.1 | 4/4 | 1.00 | 1.47 | 0.25 | 5 | 41.6% | 0.47 | 0.27 | 67.7% | 64.8% | 44.3% | 70.8%/59.9% | 10.6 (interpolated) | pass | 0.988 (unverified) | 0.84 |
| 20 | `cfg_157d` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=2.0, tw_cutoff=180, dn_length=40, dn_trend=on, dn_exit=mid, stop=1.5 | 54/372/399 | 825 | 71.8% | 11.4% | 1.66 | -4.1% | 108 | 1.45 | 25.0% | 417.9 | 4/4 | 1.00 | 1.56 | 0.10 | 5 | 39.6% | 0.45 | 0.26 | 67.1% | 59.8% | 33.8% | 64.1%/56.2% | 9.9 (interpolated) | pass | 0.983 (unverified) | 0.68 |
| 21 | `cfg_f792` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=mid, stop=1.5 | 49/379/430 | 858 | 79.6% | 12.4% | 1.68 | -5.1% | 101 | 1.45 | 26.3% | 432.1 | 5/5 | 1.00 | 1.57 | 0.11 | 5 | 42.8% | 0.46 | 0.27 | 73.4% | 68.4% | 37.2% | 71.6%/59.3% | 10.2 (interpolated) | pass | 0.984 (unverified) | 0.92 |
| 22 | `cfg_683e` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=40, dn_trend=on, dn_exit=mid, stop=1.5 | 51/370/401 | 822 | 70.7% | 11.3% | 1.65 | -4.2% | 108 | 1.45 | 24.9% | 415.8 | 5/5 | 1.00 | 1.59 | 0.06 | 5 | 41.0% | 0.42 | 0.27 | 66.0% | 61.0% | 31.6% | 63.8%/53.6% | 9.9 (interpolated) | pass | 0.982 (unverified) | 0.72 |
| 23 | `cfg_0ccc` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=40, dn_trend=on, dn_exit=mid, stop=1.5 | 493/288/842 | 1623 | 85.9% | 13.2% | 1.59 | -6.8% | 270 | 1.32 | 31.0% | 817.9 | 5/5 | 1.00 | 1.61 | -0.02 | 5 | 41.4% | 0.52 | 0.25 | 77.5% | 63.1% | 51.5% | 81.4%/67.0% | 6.4 (interpolated) | pass | 0.971 (unverified) | 0.81 |
| 24 | `cfg_5d56` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=40, dn_trend=on, dn_exit=orig, stop=1.5 | 507/282/837 | 1626 | 84.9% | 13.1% | 1.57 | -6.7% | 269 | 1.32 | 30.9% | 819.4 | 5/5 | 1.00 | 1.60 | -0.03 | 5 | 40.8% | 0.52 | 0.25 | 76.5% | 61.9% | 50.8% | 81.9%/68.9% | 6.3 (interpolated) | pass | 0.968 (unverified) | 0.81 |
| 25 | `cfg_d470` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=2.5 | 432/457/459 | 1348 | 104.1% | 15.3% | 1.57 | -6.5% | 220 | 1.32 | 37.2% | 680.7 | 5/5 | 1.00 | 1.55 | 0.02 | 5 | 60.3% | 0.42 | 0.22 | 92.0% | 84.3% | 101.8% | 96.4%/85.5% | 8.2 (interpolated) | pass | 0.966 (unverified) | 0.77 |
| 26 | `cfg_216f` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=2.0, tw_cutoff=180, dn_length=60, dn_trend=off, dn_exit=mid, stop=1.5 | 74/408/454 | 936 | 73.8% | 11.7% | 1.58 | -4.5% | 128 | 1.39 | 28.3% | 472.4 | 5/5 | 1.00 | 1.55 | 0.03 | 5 | 39.3% | 0.47 | 0.26 | 71.0% | 62.4% | 46.3% | 67.0%/59.6% | 9.1 (interpolated) | pass | 0.971 (unverified) | 0.47 |
| 27 | `cfg_35b1` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=2.5 | 506/436/436 | 1378 | 91.7% | 13.9% | 1.51 | -5.4% | 243 | 1.30 | 36.0% | 690.9 | 6/6 | 1.00 | 1.53 | -0.02 | 5 | 50.1% | 0.45 | 0.24 | 84.1% | 77.7% | 80.0% | 89.0%/80.6% | 7.5 (interpolated) | pass | 0.950 (unverified) | 0.91 |
| 28 | `cfg_e052` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=2.0, tw_cutoff=180, dn_length=40, dn_trend=off, dn_exit=mid, stop=1.5 | 73/412/462 | 947 | 72.0% | 11.5% | 1.57 | -4.8% | 136 | 1.37 | 28.8% | 478.8 | 4/4 | 1.00 | 1.54 | 0.03 | 5 | 39.9% | 0.45 | 0.26 | 66.6% | 62.4% | 37.6% | 66.6%/55.2% | 8.9 (interpolated) | pass | 0.969 (unverified) | 0.53 |
| 29 | `cfg_093c` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=40, dn_trend=off, dn_exit=mid, stop=1.5 | 70/416/476 | 962 | 75.5% | 11.9% | 1.56 | -4.8% | 255 | 1.38 | 29.4% | 486.8 | 5/5 | 1.00 | 1.52 | 0.05 | 5 | 38.6% | 0.49 | 0.28 | 72.5% | 64.1% | 40.1% | 70.9%/58.9% | 9.0 (interpolated) | pass | 0.966 (unverified) | 0.71 |
| 30 | `cfg_8589` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5 | 369/407/1093 | 1869 | 104.2% | 15.4% | 1.57 | -8.5% | 248 | 1.29 | 37.0% | 942.3 | 5/5 | 1.00 | 1.43 | 0.14 | 5 | 47.7% | 0.54 | 0.24 | 91.2% | 80.8% | 53.3% | 100.9%/87.2% | 6.4 (interpolated) | pass | 0.965 (unverified) | 0.46 |
| 31 | `cfg_5472` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5 | 265/438/1109 | 1812 | 111.2% | 16.1% | 1.58 | -8.1% | 239 | 1.31 | 38.6% | 915.2 | 4/4 | 1.00 | 1.40 | 0.18 | 5 | 46.5% | 0.58 | 0.24 | 94.8% | 83.7% | 64.5% | 108.1%/91.5% | 6.8 (interpolated) | pass | 0.969 (unverified) | 0.51 |
| 32 | `cfg_9eed` | timeframe=5min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=mid, stop=1.5 | 421/282/699 | 1402 | 72.1% | 11.5% | 1.53 | -4.5% | 217 | 1.32 | 28.2% | 704.3 | 6/6 | 1.00 | 1.48 | 0.04 | 5 | 44.5% | 0.38 | 0.27 | 59.5% | 51.8% | 53.3% | 66.2%/57.7% | 6.2 (interpolated) | pass | 0.961 (unverified) | 0.70 |
| 33 | `cfg_5393` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=40, dn_trend=off, dn_exit=mid, stop=1.5 | 70/409/466 | 945 | 73.7% | 11.7% | 1.55 | -4.3% | 297 | 1.38 | 28.6% | 479.4 | 4/4 | 1.00 | 1.45 | 0.10 | 5 | 36.1% | 0.51 | 0.28 | 66.8% | 59.3% | 40.1% | 65.9%/54.2% | 9.0 (interpolated) | pass | 0.965 (unverified) | 0.66 |
| 34 | `cfg_164b` | timeframe=5min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=2.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=mid, stop=1.5 | 450/276/704 | 1430 | 71.8% | 11.4% | 1.52 | -4.6% | 217 | 1.32 | 28.0% | 718.5 | 5/5 | 1.00 | 1.48 | 0.05 | 5 | 43.9% | 0.39 | 0.27 | 58.4% | 51.1% | 53.9% | 65.7%/57.7% | 6.1 (interpolated) | pass | 0.960 (unverified) | 0.71 |
| 35 | `cfg_3e14` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=orig, stop=2.5 | 471/439/455 | 1365 | 95.0% | 14.3% | 1.48 | -6.6% | 244 | 1.30 | 37.0% | 689.1 | 5/5 | 1.00 | 1.50 | -0.02 | 5 | 57.3% | 0.40 | 0.24 | 86.7% | 80.2% | 97.3% | 90.2%/81.1% | 7.9 (interpolated) | pass | 0.943 (unverified) | 0.74 |
| 36 | `cfg_5ed8` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=mid, stop=2.5 | 987/293/353 | 1633 | 89.9% | 13.7% | 1.52 | -4.8% | 127 | 1.28 | 34.2% | 826.9 | 6/6 | 1.00 | 1.56 | -0.03 | 5 | 57.1% | 0.36 | 0.24 | 83.3% | 68.7% | 84.8% | 86.4%/79.3% | 6.6 (interpolated) | pass | 0.953 (unverified) | 0.50 |
| 37 | `cfg_9f42` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=orig, stop=1.5 | 296/421/1105 | 1822 | 107.3% | 15.7% | 1.54 | -8.1% | 272 | 1.30 | 38.4% | 918.7 | 4/4 | 1.00 | 1.35 | 0.19 | 5 | 44.5% | 0.59 | 0.25 | 90.4% | 80.5% | 62.3% | 102.1%/86.1% | 6.6 (interpolated) | pass | 0.961 (unverified) | 0.43 |
| 38 | `cfg_a987` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=orig, stop=1.5 | 400/390/1089 | 1879 | 100.7% | 15.0% | 1.53 | -8.6% | 250 | 1.28 | 36.8% | 948.2 | 5/5 | 1.00 | 1.41 | 0.12 | 5 | 46.3% | 0.54 | 0.25 | 86.4% | 75.5% | 50.4% | 93.3%/83.2% | 6.2 (interpolated) | pass | 0.956 (unverified) | 0.43 |
| 39 | `cfg_05c0` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=orig, stop=2.5 | 1002/287/347 | 1636 | 89.1% | 13.6% | 1.51 | -4.8% | 127 | 1.28 | 34.1% | 828.5 | 6/6 | 1.00 | 1.55 | -0.03 | 5 | 56.7% | 0.36 | 0.24 | 82.2% | 68.8% | 84.5% | 85.3%/76.4% | 6.6 (interpolated) | pass | 0.950 (unverified) | 0.52 |
| 40 | `cfg_0273` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=orig, stop=2.5 | 545/418/432 | 1395 | 87.0% | 13.4% | 1.45 | -5.7% | 255 | 1.29 | 35.7% | 702.2 | 6/6 | 1.00 | 1.45 | -0.00 | 5 | 48.5% | 0.44 | 0.25 | 80.4% | 71.1% | 77.6% | 85.3%/77.5% | 7.2 (interpolated) | pass | 0.933 (unverified) | 0.86 |
| 41 | `cfg_af7e` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=40, dn_trend=on, dn_exit=orig, stop=none | 1255/334/0 | 1589 | 100.2% | 14.9% | 1.46 | -6.1% | 114 | 1.27 | 39.7% | 802.2 | 5/5 | 1.00 | 1.45 | 0.01 | 5 | 58.5% | 0.42 | 0.25 | 86.7% | 78.3% | 91.6% | 91.8%/80.0% | 7.0 (interpolated) | pass | 0.936 (unverified) | 0.67 |
| 42 | `cfg_5121` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5 | 459/387/1091 | 1937 | 91.8% | 13.9% | 1.50 | -7.0% | 229 | 1.26 | 34.9% | 981.1 | 4/4 | 1.00 | 1.42 | 0.08 | 5 | 55.2% | 0.40 | 0.25 | 82.5% | 64.7% | 60.4% | 88.8%/80.2% | 5.9 (interpolated) | pass | 0.950 (unverified) | 0.25 |
| 43 | `cfg_4e31` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=orig, stop=none | 1097/369/0 | 1466 | 103.8% | 15.3% | 1.44 | -8.2% | 224 | 1.27 | 40.3% | 747.0 | 5/5 | 1.00 | 1.45 | -0.01 | 5 | 73.5% | 0.29 | 0.26 | 97.2% | 81.8% | 101.9% | 94.7%/80.8% | 8.0 (interpolated) | pass | 0.928 (unverified) | 0.56 |
| 44 | `cfg_0aa7` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=40, dn_trend=on, dn_exit=mid, stop=none | 1242/342/0 | 1584 | 99.6% | 14.8% | 1.45 | -6.2% | 116 | 1.27 | 39.8% | 799.5 | 5/5 | 1.00 | 1.44 | 0.01 | 5 | 57.3% | 0.42 | 0.26 | 86.6% | 78.2% | 92.2% | 90.0%/79.4% | 7.0 (interpolated) | pass | 0.933 (unverified) | 0.64 |
| 45 | `cfg_9a66` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=mid, stop=none | 1084/377/0 | 1461 | 103.8% | 15.3% | 1.43 | -8.3% | 229 | 1.27 | 40.5% | 744.5 | 5/5 | 1.00 | 1.44 | -0.01 | 5 | 73.2% | 0.29 | 0.26 | 94.1% | 81.6% | 100.2% | 96.8%/79.1% | 8.0 (interpolated) | pass | 0.927 (unverified) | 0.53 |
| 46 | `cfg_e4ec` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 287/26/316 | 629 | 47.9% | 8.1% | 1.51 | -4.9% | 134 | 1.49 | 9.8% | 319.0 | 4/6 | 1.00 | 1.38 | 0.12 | 5 | 30.9% | 0.35 | 0.33 | 44.3% | 38.1% | 30.9% | 40.7%/32.1% | 9.5 (interpolated) | pass | 0.964 (unverified) | 0.21 |
| 47 | `cfg_1f32` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=orig, stop=1.5 | 490/370/1087 | 1947 | 87.9% | 13.5% | 1.45 | -7.1% | 229 | 1.25 | 34.7% | 986.4 | 4/4 | 1.00 | 1.39 | 0.06 | 5 | 54.1% | 0.38 | 0.26 | 79.4% | 61.2% | 57.8% | 85.2%/75.6% | 5.5 (interpolated) | pass | 0.936 (unverified) | 0.23 |
| 48 | `cfg_ef4b` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 187/62/341 | 590 | 49.2% | 8.3% | 1.46 | -2.7% | 100 | 1.50 | 12.3% | 300.3 | 5/7 | 1.00 | 1.38 | 0.08 | 5 | 26.6% | 0.46 | 0.33 | 46.3% | 42.7% | 31.0% | 44.9%/36.0% | 10.6 (interpolated) | pass | 0.952 (unverified) | 0.28 |
| 49 | `cfg_f887` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=3.0, tw_cutoff=180, dn_length=40, dn_trend=on, dn_exit=mid, stop=1.5 | 61/385/466 | 912 | 69.2% | 11.1% | 1.46 | -4.9% | 298 | 1.35 | 27.9% | 460.9 | 5/5 | 1.00 | 1.46 | -0.00 | 5 | 41.4% | 0.40 | 0.30 | 62.9% | 54.1% | 21.8% | 61.3%/51.2% | 8.9 (interpolated) | pass | 0.943 (unverified) | 0.70 |
| 50 | `cfg_db1b` | timeframe=15min, legs=donchian, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=mid, stop=1.5 | 38/353/356 | 747 | 53.2% | 8.9% | 1.43 | -5.2% | 138 | 1.39 | 22.6% | 376.4 | 3/7 | 1.00 | 1.27 | 0.16 | 5 | 34.5% | 0.35 | 0.31 | 49.4% | 44.3% | 36.9% | 49.4%/42.7% | 8.8 (interpolated) | pass | 0.934 (unverified) | 0.84 |
| 51 | `cfg_e459` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=180, dn_length=40, dn_trend=on, dn_exit=mid, stop=1.5 | 129/399/510 | 1038 | 78.7% | 12.3% | 1.50 | -5.6% | 219 | 1.36 | 30.2% | 526.1 | 4/4 | 1.00 | 1.37 | 0.13 | 5 | 42.3% | 0.46 | 0.28 | 72.3% | 64.5% | 40.6% | 70.6%/57.1% | 8.8 (interpolated) | pass | 0.953 (unverified) | 0.64 |
| 52 | `cfg_ae13` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=80, dn_trend=off, dn_exit=mid, stop=1.5 | 72/381/428 | 881 | 59.2% | 9.8% | 1.42 | -7.0% | 140 | 1.36 | 26.4% | 441.6 | 5/5 | 1.00 | 1.40 | 0.01 | 5 | 26.6% | 0.55 | 0.27 | 54.8% | 52.0% | 53.2% | 56.7%/51.5% | 8.6 (interpolated) | pass | 0.927 (unverified) | 0.67 |
| 53 | `cfg_c88e` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=2.0, tw_cutoff=180, dn_length=40, dn_trend=on, dn_exit=mid, stop=1.5 | 75/389/463 | 927 | 69.7% | 11.2% | 1.46 | -5.0% | 271 | 1.35 | 28.2% | 468.7 | 4/4 | 1.00 | 1.35 | 0.11 | 5 | 40.4% | 0.42 | 0.30 | 59.9% | 54.9% | 27.7% | 61.6%/51.2% | 8.8 (interpolated) | pass | 0.944 (unverified) | 0.80 |
| 54 | `cfg_dd5d` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=40, dn_trend=on, dn_exit=mid, stop=1.5 | 59/403/527 | 989 | 75.0% | 11.9% | 1.46 | -6.6% | 350 | 1.36 | 29.2% | 501.5 | 4/4 | 1.00 | 1.31 | 0.15 | 5 | 31.9% | 0.58 | 0.31 | 65.0% | 58.5% | 61.4% | 62.1%/55.1% | 8.7 (interpolated) | pass | 0.943 (unverified) | 0.64 |
| 55 | `cfg_89a4` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 117/126/417 | 660 | 54.4% | 9.1% | 1.35 | -5.1% | 310 | 1.42 | 15.9% | 335.4 | 3/5 | 1.00 | 1.38 | -0.03 | 5 | 30.6% | 0.44 | 0.34 | 51.7% | 49.1% | 41.9% | 51.3%/43.2% | 10.5 (interpolated) | pass | 0.917 (unverified) | 0.33 |
| 56 | `cfg_f6ca` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5 | 630/385/1192 | 2207 | 95.0% | 14.3% | 1.44 | -7.5% | 181 | 1.23 | 39.0% | 1110.3 | 5/5 | 1.00 | 1.38 | 0.06 | 5 | 56.1% | 0.41 | 0.25 | 82.0% | 65.1% | 60.7% | 89.1%/79.8% | 5.3 (interpolated) | pass | 0.930 (unverified) | 0.11 |
| 57 | `cfg_e096` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=180, dn_length=60, dn_trend=off, dn_exit=mid, stop=1.5 | 149/435/563 | 1147 | 79.4% | 12.4% | 1.45 | -6.6% | 196 | 1.31 | 33.4% | 580.0 | 5/5 | 1.00 | 1.32 | 0.13 | 5 | 40.9% | 0.48 | 0.28 | 72.7% | 64.3% | 53.1% | 74.9%/63.4% | 8.1 (interpolated) | pass | 0.937 (unverified) | 0.53 |
| 58 | `cfg_2ea9` | timeframe=5min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=80, dn_trend=on, dn_exit=mid, stop=none | 676/447/0 | 1123 | 75.5% | 11.9% | 1.38 | -5.5% | 248 | 1.30 | 33.8% | 564.7 | 5/5 | 1.00 | 1.39 | -0.01 | 5 | 49.1% | 0.35 | 0.25 | 71.0% | 64.1% | 73.9% | 73.7%/66.6% | 8.1 (interpolated) | pass | 0.908 (unverified) | 0.67 |
| 59 | `cfg_c183` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=4.0, tw_cutoff=180, dn_length=80, dn_trend=off, dn_exit=mid, stop=1.5 | 72/384/433 | 889 | 59.3% | 9.8% | 1.40 | -7.4% | 140 | 1.36 | 26.7% | 445.4 | 4/4 | 1.00 | 1.40 | 0.01 | 5 | 26.0% | 0.56 | 0.27 | 54.4% | 51.6% | 51.1% | 56.3%/50.1% | 8.4 (interpolated) | pass | 0.922 (unverified) | 0.53 |
| 60 | `cfg_4c4f` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 105/99/346 | 550 | 51.7% | 8.7% | 1.39 | -3.4% | 295 | 1.49 | 13.2% | 279.0 | 4/6 | 1.00 | 1.33 | 0.06 | 4 | 31.1% | 0.40 | 0.36 | 49.2% | 46.1% | 40.6% | 48.6%/38.2% | 11.9 (interpolated) | pass | 0.937 (unverified) | 0.35 |
| 61 | `cfg_550c` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 364/39/370 | 773 | 47.6% | 8.1% | 1.39 | -3.3% | 92 | 1.39 | 12.4% | 393.1 | 3/5 | 1.00 | 1.38 | 0.01 | 5 | 29.7% | 0.38 | 0.33 | 44.6% | 40.6% | 34.0% | 42.7%/35.9% | 8.2 (interpolated) | pass | 0.927 (unverified) | 0.22 |
| 62 | `cfg_1e55` | timeframe=5min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=4.0, tw_cutoff=180, dn_length=80, dn_trend=on, dn_exit=mid, stop=none | 644/455/0 | 1099 | 77.3% | 12.1% | 1.40 | -7.2% | 278 | 1.31 | 34.3% | 553.2 | 4/4 | 1.00 | 1.38 | 0.01 | 5 | 46.2% | 0.40 | 0.24 | 72.4% | 64.1% | 70.3% | 74.0%/66.0% | 8.1 (interpolated) | pass | 0.913 (unverified) | 0.75 |
| 63 | `cfg_d58e` | timeframe=5min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=40, dn_trend=on, dn_exit=mid, stop=2.5 | 674/302/308 | 1284 | 71.4% | 11.4% | 1.43 | -5.6% | 248 | 1.30 | 30.6% | 644.9 | 6/6 | 1.00 | 1.35 | 0.08 | 5 | 45.6% | 0.36 | 0.27 | 58.1% | 53.2% | 65.9% | 63.1%/53.8% | 6.7 (interpolated) | pass | 0.929 (unverified) | 0.59 |
| 64 | `cfg_b285` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=2.5 | 826/458/598 | 1882 | 112.3% | 16.3% | 1.43 | -8.8% | 274 | 1.24 | 47.7% | 948.2 | 7/7 | 1.00 | 1.36 | 0.08 | 5 | 54.2% | 0.52 | 0.25 | 103.5% | 93.3% | 75.5% | 107.1%/97.8% | 6.8 (interpolated) | pass | 0.924 (unverified) | 0.17 |
| 65 | `cfg_89b1` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=2.5 | 351/103/226 | 680 | 60.2% | 9.9% | 1.39 | -3.9% | 264 | 1.41 | 18.2% | 344.4 | 5/7 | 1.00 | 1.37 | 0.02 | 5 | 32.8% | 0.45 | 0.30 | 58.7% | 54.4% | 53.8% | 54.7%/46.7% | 10.9 (interpolated) | pass | 0.924 (unverified) | 0.58 |
| 66 | `cfg_a7e6` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=180, dn_length=40, dn_trend=on, dn_exit=mid, stop=1.5 | 56/417/518 | 991 | 76.5% | 12.1% | 1.47 | -5.8% | 278 | 1.36 | 29.9% | 502.8 | 4/4 | 1.00 | 1.38 | 0.09 | 5 | 37.9% | 0.51 | 0.28 | 68.5% | 60.3% | 52.8% | 67.3%/57.4% | 8.7 (interpolated) | pass | 0.945 (unverified) | 0.60 |
| 67 | `cfg_8201` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=60, dn_trend=off, dn_exit=mid, stop=1.5 | 465/434/1177 | 2076 | 100.7% | 15.0% | 1.41 | -6.3% | 227 | 1.25 | 43.7% | 1046.5 | 6/6 | 1.00 | 1.35 | 0.06 | 5 | 43.5% | 0.57 | 0.28 | 88.9% | 75.7% | 71.9% | 92.8%/85.6% | 5.8 (interpolated) | pass | 0.921 (unverified) | 0.12 |
| 68 | `cfg_eeea` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=none | 555/109/0 | 664 | 60.6% | 10.0% | 1.37 | -4.7% | 269 | 1.39 | 19.3% | 336.0 | 4/6 | 1.00 | 1.31 | 0.06 | 5 | 35.5% | 0.41 | 0.30 | 57.0% | 54.3% | 54.4% | 54.3%/46.0% | 10.9 (interpolated) | pass | 0.914 (unverified) | 0.40 |
| 69 | `cfg_d697` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=mid, stop=1.5 | 63/439/590 | 1092 | 82.3% | 12.8% | 1.49 | -8.7% | 367 | 1.34 | 32.9% | 549.9 | 5/5 | 1.00 | 1.35 | 0.14 | 5 | 30.2% | 0.63 | 0.28 | 75.5% | 63.7% | 54.5% | 75.2%/62.1% | 8.5 (interpolated) | pass | 0.948 (unverified) | 0.66 |
| 70 | `cfg_a444` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=mid, stop=1.5 | 99/444/620 | 1163 | 83.6% | 12.9% | 1.45 | -9.7% | 367 | 1.31 | 34.6% | 594.6 | 6/6 | 1.00 | 1.36 | 0.09 | 5 | 36.2% | 0.57 | 0.28 | 76.0% | 68.4% | 43.3% | 77.4%/63.9% | 8.3 (interpolated) | pass | 0.935 (unverified) | 0.55 |
| 71 | `cfg_9b1a` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=180, dn_length=40, dn_trend=off, dn_exit=mid, stop=1.5 | 148/439/573 | 1160 | 79.4% | 12.4% | 1.44 | -7.0% | 406 | 1.31 | 34.0% | 587.6 | 4/4 | 1.00 | 1.36 | 0.08 | 5 | 42.8% | 0.46 | 0.29 | 71.9% | 66.1% | 44.7% | 72.6%/63.4% | 7.9 (interpolated) | pass | 0.936 (unverified) | 0.53 |
| 72 | `cfg_3bd0` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=180, dn_length=40, dn_trend=on, dn_exit=orig, stop=1.5 | 136/395/510 | 1041 | 75.1% | 11.9% | 1.45 | -5.7% | 220 | 1.34 | 30.1% | 527.8 | 4/4 | 1.00 | 1.34 | 0.11 | 5 | 39.1% | 0.48 | 0.29 | 68.2% | 61.3% | 40.3% | 69.3%/56.1% | 8.6 (interpolated) | pass | 0.939 (unverified) | 0.61 |
| 73 | `cfg_cf52` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=180, dn_length=40, dn_trend=on, dn_exit=orig, stop=1.5 | 63/413/518 | 994 | 70.8% | 11.3% | 1.40 | -5.8% | 281 | 1.33 | 29.8% | 504.0 | 4/4 | 1.00 | 1.34 | 0.06 | 5 | 34.9% | 0.51 | 0.28 | 67.0% | 57.5% | 52.2% | 66.9%/55.6% | 8.4 (interpolated) | pass | 0.923 (unverified) | 0.59 |
| 74 | `cfg_26f2` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=2.5 | 687/444/555 | 1686 | 99.3% | 14.8% | 1.40 | -9.3% | 314 | 1.25 | 42.1% | 851.5 | 6/6 | 1.00 | 1.37 | 0.03 | 5 | 50.1% | 0.50 | 0.25 | 88.7% | 82.8% | 58.4% | 100.5%/85.1% | 6.9 (interpolated) | pass | 0.916 (unverified) | 0.24 |
| 75 | `cfg_9238` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=180, dn_length=60, dn_trend=off, dn_exit=mid, stop=1.5 | 385/466/1188 | 2039 | 102.2% | 15.1% | 1.38 | -9.9% | 287 | 1.24 | 44.5% | 1028.7 | 5/5 | 1.00 | 1.32 | 0.06 | 5 | 47.6% | 0.53 | 0.27 | 86.3% | 77.2% | 79.5% | 96.1%/84.1% | 5.9 (interpolated) | pass | 0.909 (unverified) | 0.10 |
| 76 | `cfg_ef23` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5 | 38/338/404 | 780 | 55.6% | 9.2% | 1.39 | -4.3% | 341 | 1.37 | 23.5% | 393.0 | 4/4 | 1.00 | 1.28 | 0.11 | 5 | 27.6% | 0.50 | 0.31 | 53.3% | 50.1% | 46.9% | 53.7%/47.4% | 9.1 (interpolated) | pass | 0.919 (unverified) | 0.91 |
| 77 | `cfg_c4fe` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 222/83/408 | 713 | 51.2% | 8.6% | 1.38 | -3.1% | 164 | 1.41 | 15.0% | 361.5 | 4/6 | 1.00 | 1.39 | -0.01 | 5 | 26.9% | 0.47 | 0.32 | 47.3% | 45.3% | 30.3% | 45.8%/37.1% | 9.4 (interpolated) | pass | 0.924 (unverified) | 0.33 |
| 78 | `cfg_2f17` | timeframe=5min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=40, dn_trend=on, dn_exit=orig, stop=2.5 | 688/296/303 | 1287 | 70.1% | 11.2% | 1.41 | -5.4% | 236 | 1.30 | 30.5% | 646.0 | 6/6 | 1.00 | 1.33 | 0.08 | 5 | 45.3% | 0.35 | 0.27 | 57.5% | 52.0% | 66.1% | 63.7%/55.2% | 6.6 (interpolated) | pass | 0.922 (unverified) | 0.59 |
| 79 | `cfg_bfe1` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=180, dn_length=40, dn_trend=off, dn_exit=mid, stop=1.5 | 77/457/580 | 1114 | 77.0% | 12.1% | 1.40 | -5.7% | 291 | 1.31 | 33.7% | 564.8 | 4/4 | 1.00 | 1.36 | 0.04 | 5 | 38.0% | 0.51 | 0.29 | 66.6% | 59.2% | 52.7% | 68.8%/58.9% | 7.7 (interpolated) | pass | 0.923 (unverified) | 0.52 |
| 80 | `cfg_3123` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=2.5 | 859/418/478 | 1755 | 90.3% | 13.7% | 1.39 | -7.9% | 252 | 1.23 | 38.2% | 890.2 | 5/5 | 1.00 | 1.36 | 0.04 | 5 | 56.1% | 0.38 | 0.27 | 83.6% | 64.6% | 70.2% | 88.3%/78.3% | 6.3 (interpolated) | pass | 0.913 (unverified) | 0.04 |
| 81 | `cfg_5a41` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=orig, stop=1.5 | 70/435/590 | 1095 | 79.7% | 12.4% | 1.45 | -8.6% | 367 | 1.33 | 32.8% | 551.7 | 5/5 | 1.00 | 1.24 | 0.21 | 5 | 28.2% | 0.65 | 0.29 | 73.7% | 61.6% | 54.0% | 70.3%/60.0% | 8.2 (interpolated) | pass | 0.937 (unverified) | 0.63 |
| 82 | `cfg_7f39` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=orig, stop=1.5 | 106/440/620 | 1166 | 82.8% | 12.8% | 1.43 | -9.2% | 367 | 1.31 | 34.4% | 594.9 | 6/6 | 1.00 | 1.31 | 0.13 | 5 | 35.1% | 0.58 | 0.28 | 72.7% | 63.9% | 43.0% | 75.3%/59.6% | 8.3 (interpolated) | pass | 0.932 (unverified) | 0.55 |
| 83 | `cfg_2e58` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=none | 841/461/0 | 1302 | 83.1% | 12.9% | 1.34 | -6.9% | 269 | 1.26 | 37.4% | 654.8 | 5/5 | 1.00 | 1.51 | -0.17 | 5 | 48.9% | 0.41 | 0.26 | 77.7% | 67.9% | 73.2% | 78.2%/67.6% | 7.6 (interpolated) | pass | 0.890 (unverified) | 0.83 |
| 84 | `cfg_4abc` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=orig, stop=1.5 | 661/368/1188 | 2217 | 90.3% | 13.7% | 1.39 | -7.4% | 181 | 1.22 | 38.8% | 1115.7 | 5/5 | 1.00 | 1.35 | 0.04 | 5 | 55.3% | 0.39 | 0.26 | 78.8% | 60.6% | 57.8% | 85.1%/74.3% | 5.1 (interpolated) | pass | 0.912 (unverified) | 0.07 |
| 85 | `cfg_870b` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=40, dn_trend=on, dn_exit=orig, stop=1.5 | 66/399/527 | 992 | 73.6% | 11.7% | 1.44 | -6.4% | 350 | 1.35 | 29.1% | 502.0 | 4/4 | 1.00 | 1.27 | 0.17 | 5 | 30.8% | 0.58 | 0.31 | 60.6% | 56.4% | 61.1% | 60.2%/51.7% | 8.5 (interpolated) | pass | 0.936 (unverified) | 0.62 |
| 86 | `cfg_677d` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=40, dn_trend=on, dn_exit=mid, stop=2.5 | 787/305/399 | 1491 | 71.5% | 11.4% | 1.30 | -6.6% | 267 | 1.25 | 33.9% | 751.8 | 6/6 | 1.00 | 1.36 | -0.06 | 5 | 40.4% | 0.43 | 0.27 | 61.8% | 53.5% | 62.7% | 66.5%/57.8% | 6.2 (interpolated) | pass | 0.874 (unverified) | 0.80 |
| 87 | `cfg_de98` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=2.5 | 301/72/195 | 568 | 53.1% | 8.9% | 1.37 | -3.7% | 226 | 1.45 | 14.9% | 287.0 | 6/8 | 1.00 | 1.34 | 0.03 | 5 | 32.8% | 0.38 | 0.34 | 50.3% | 48.6% | 45.0% | 48.6%/39.0% | 11.3 (interpolated) | pass | 0.920 (unverified) | 0.38 |
| 88 | `cfg_4140` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=180, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5 | 527/435/1290 | 2252 | 101.2% | 15.0% | 1.40 | -6.9% | 224 | 1.23 | 45.5% | 1139.4 | 5/5 | 1.00 | 1.37 | 0.04 | 5 | 40.3% | 0.60 | 0.25 | 88.3% | 75.0% | 50.3% | 95.6%/81.9% | 5.3 (interpolated) | pass | 0.917 (unverified) | 0.23 |
| 89 | `cfg_4c23` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=orig, stop=2.5 | 862/441/594 | 1897 | 108.0% | 15.8% | 1.39 | -8.9% | 275 | 1.23 | 47.5% | 957.6 | 7/7 | 1.00 | 1.34 | 0.05 | 5 | 51.9% | 0.52 | 0.26 | 97.4% | 87.4% | 73.0% | 105.8%/93.5% | 6.5 (interpolated) | pass | 0.908 (unverified) | 0.14 |
| 90 | `cfg_4135` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=40, dn_trend=off, dn_exit=mid, stop=1.5 | 77/440/550 | 1067 | 65.9% | 10.7% | 1.36 | -5.9% | 323 | 1.29 | 32.1% | 539.8 | 5/5 | 1.00 | 1.35 | 0.01 | 5 | 34.4% | 0.48 | 0.26 | 62.0% | 52.0% | 47.9% | 58.6%/49.7% | 7.6 (interpolated) | pass | 0.902 (unverified) | 0.53 |
| 91 | `cfg_4462` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5 | 36/334/371 | 741 | 50.3% | 8.5% | 1.35 | -5.5% | 124 | 1.37 | 22.5% | 373.8 | 5/5 | 1.00 | 1.35 | 0.01 | 5 | 25.9% | 0.49 | 0.30 | 46.8% | 43.1% | 39.1% | 47.8%/40.7% | 8.4 (interpolated) | pass | 0.906 (unverified) | 0.82 |
| 92 | `cfg_cd1d` | timeframe=15min, legs=donchian, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 55/345/352 | 752 | 50.3% | 8.5% | 1.36 | -5.3% | 150 | 1.36 | 22.3% | 379.4 | 3/7 | 1.00 | 1.21 | 0.14 | 5 | 31.7% | 0.37 | 0.33 | 46.0% | 41.2% | 36.0% | 46.0%/39.9% | 8.5 (interpolated) | pass | 0.907 (unverified) | 0.69 |
| 93 | `cfg_6ff0` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=2.5 | 1104/414/483 | 2001 | 93.4% | 14.1% | 1.36 | -9.1% | 185 | 1.21 | 42.5% | 1007.4 | 6/6 | 1.00 | 1.34 | 0.02 | 5 | 56.2% | 0.40 | 0.26 | 85.2% | 67.8% | 81.2% | 89.6%/81.3% | 5.6 (interpolated) | pass | 0.895 (unverified) | 0.03 |
| 94 | `cfg_e9e0` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=180, dn_length=80, dn_trend=on, dn_exit=mid, stop=2.5 | 912/482/622 | 2016 | 109.8% | 16.0% | 1.37 | -10.2% | 286 | 1.22 | 51.5% | 1018.4 | 6/6 | 1.00 | 1.28 | 0.09 | 5 | 48.9% | 0.55 | 0.25 | 98.1% | 79.4% | 61.4% | 105.9%/91.7% | 6.0 (interpolated) | pass | 0.899 (unverified) | 0.10 |
| 95 | `cfg_108a` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=2.5 | 195/160/272 | 627 | 57.0% | 9.5% | 1.23 | -5.7% | 278 | 1.36 | 20.0% | 318.0 | 4/6 | 1.00 | 1.33 | -0.10 | 5 | 35.3% | 0.38 | 0.37 | 54.4% | 51.3% | 59.9% | 51.0%/42.0% | 11.1 (interpolated) | pass | 0.854 (unverified) | 0.39 |
| 96 | `cfg_afd8` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=2.0, tw_cutoff=180, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5 | 46/340/382 | 768 | 51.3% | 8.6% | 1.33 | -6.7% | 140 | 1.36 | 23.3% | 388.2 | 4/4 | 1.00 | 1.31 | 0.02 | 5 | 26.1% | 0.49 | 0.32 | 48.4% | 45.4% | 36.6% | 49.5%/41.6% | 8.5 (interpolated) | pass | 0.896 (unverified) | 0.71 |
| 97 | `cfg_e448` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=40, dn_trend=on, dn_exit=orig, stop=2.5 | 802/299/393 | 1494 | 69.5% | 11.1% | 1.27 | -6.4% | 267 | 1.24 | 33.8% | 753.7 | 6/6 | 1.00 | 1.35 | -0.08 | 5 | 39.8% | 0.43 | 0.28 | 61.2% | 53.1% | 62.4% | 66.5%/56.0% | 6.1 (interpolated) | pass | 0.859 (unverified) | 0.81 |
| 98 | `cfg_42f9` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=orig, stop=1.5 | 60/326/398 | 784 | 54.0% | 9.0% | 1.35 | -5.2% | 342 | 1.37 | 23.1% | 395.4 | 4/4 | 1.00 | 1.21 | 0.14 | 5 | 25.2% | 0.53 | 0.32 | 51.0% | 48.1% | 45.9% | 51.3%/43.2% | 8.7 (interpolated) | pass | 0.907 (unverified) | 0.80 |
| 99 | `cfg_436f` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=2.5 | 572/42/132 | 746 | 49.3% | 8.3% | 1.36 | -3.9% | 206 | 1.38 | 13.8% | 378.2 | 4/6 | 1.00 | 1.38 | -0.02 | 5 | 28.4% | 0.42 | 0.31 | 44.0% | 39.1% | 50.0% | 42.8%/34.9% | 8.2 (interpolated) | pass | 0.912 (unverified) | 0.31 |
| 100 | `cfg_a20b` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=60, dn_trend=on, dn_exit=orig, stop=none | 956/391/0 | 1347 | 76.1% | 12.0% | 1.27 | -7.0% | 269 | 1.24 | 36.7% | 680.0 | 6/6 | 1.00 | 1.33 | -0.06 | 5 | 48.0% | 0.37 | 0.28 | 67.6% | 59.7% | 68.0% | 72.9%/63.0% | 6.9 (interpolated) | pass | 0.855 (unverified) | 0.67 |
| 101 | `cfg_e748` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=orig, stop=2.5 | 897/400/475 | 1772 | 87.2% | 13.4% | 1.35 | -8.0% | 260 | 1.23 | 38.0% | 898.8 | 5/5 | 1.00 | 1.32 | 0.03 | 5 | 54.7% | 0.37 | 0.28 | 77.1% | 62.2% | 66.7% | 86.1%/76.0% | 6.1 (interpolated) | pass | 0.896 (unverified) | 0.01 |
| 102 | `cfg_b212` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=2.5 | 459/27/123 | 609 | 44.7% | 7.7% | 1.38 | -6.6% | 134 | 1.43 | 11.1% | 309.4 | 5/7 | 1.00 | 1.36 | 0.02 | 5 | 30.1% | 0.33 | 0.34 | 40.8% | 36.5% | 38.9% | 37.9%/32.4% | 9.4 (interpolated) | pass | 0.921 (unverified) | 0.16 |
| 103 | `cfg_458e` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=180, dn_length=80, dn_trend=on, dn_exit=orig, stop=2.5 | 946/465/618 | 2029 | 109.0% | 15.9% | 1.36 | -10.4% | 287 | 1.22 | 51.3% | 1025.1 | 6/6 | 1.00 | 1.24 | 0.11 | 5 | 48.0% | 0.56 | 0.25 | 96.9% | 77.7% | 61.8% | 105.8%/87.7% | 5.8 (interpolated) | pass | 0.895 (unverified) | 0.09 |
| 104 | `cfg_54b3` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=mid, stop=2.5 | 128/420/235 | 783 | 66.2% | 10.7% | 1.37 | -6.1% | 252 | 1.35 | 29.8% | 395.9 | 6/6 | 1.00 | 1.25 | 0.12 | 5 | 34.1% | 0.48 | 0.29 | 58.4% | 53.5% | 36.7% | 59.7%/50.2% | 9.6 (interpolated) | pass | 0.905 (unverified) | 0.92 |
| 105 | `cfg_b33d` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=orig, stop=2.5 | 724/427/551 | 1702 | 94.9% | 14.3% | 1.36 | -9.3% | 314 | 1.24 | 41.9% | 858.3 | 6/6 | 1.00 | 1.32 | 0.04 | 5 | 49.1% | 0.48 | 0.27 | 86.3% | 78.7% | 56.9% | 89.6%/82.0% | 6.6 (interpolated) | pass | 0.898 (unverified) | 0.21 |
| 106 | `cfg_862b` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=180, dn_length=80, dn_trend=on, dn_exit=orig, stop=1.5 | 556/418/1287 | 2261 | 96.5% | 14.5% | 1.35 | -6.9% | 230 | 1.22 | 45.3% | 1145.2 | 5/5 | 1.00 | 1.35 | 0.00 | 5 | 39.0% | 0.60 | 0.26 | 84.5% | 65.2% | 48.3% | 92.3%/80.7% | 5.1 (interpolated) | pass | 0.897 (unverified) | 0.19 |
| 107 | `cfg_bf75` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=60, dn_length=40, dn_trend=on, dn_exit=mid, stop=1.5 | 81/408/552 | 1041 | 70.9% | 11.3% | 1.38 | -6.4% | 342 | 1.32 | 30.4% | 527.5 | 5/5 | 1.00 | 1.32 | 0.06 | 5 | 30.6% | 0.57 | 0.31 | 61.0% | 58.0% | 50.0% | 60.6%/51.7% | 8.2 (interpolated) | pass | 0.914 (unverified) | 0.66 |
| 108 | `cfg_7ae9` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=mid, stop=1.5 | 179/415/602 | 1196 | 77.4% | 12.2% | 1.37 | -9.1% | 376 | 1.29 | 34.1% | 608.9 | 5/5 | 1.00 | 1.23 | 0.14 | 5 | 34.6% | 0.55 | 0.30 | 68.5% | 59.2% | 37.8% | 68.8%/57.2% | 7.6 (interpolated) | pass | 0.910 (unverified) | 0.66 |
| 109 | `cfg_315d` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=none | 477/77/0 | 554 | 51.9% | 8.7% | 1.31 | -4.1% | 305 | 1.41 | 15.9% | 280.5 | 5/7 | 1.00 | 1.30 | 0.00 | 5 | 34.3% | 0.34 | 0.35 | 49.9% | 48.6% | 44.6% | 49.2%/41.5% | 12.1 (interpolated) | pass | 0.890 (unverified) | 0.06 |
| 110 | `cfg_92cf` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=40, dn_trend=off, dn_exit=mid, stop=2.5 | 172/459/250 | 881 | 67.8% | 10.9% | 1.33 | -5.9% | 271 | 1.31 | 33.0% | 448.1 | 6/6 | 1.00 | 1.25 | 0.08 | 5 | 38.0% | 0.44 | 0.29 | 59.2% | 53.8% | 30.0% | 63.5%/52.4% | 8.8 (interpolated) | pass | 0.887 (unverified) | 0.73 |
| 111 | `cfg_2d89` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=2.5 | 530/484/607 | 1621 | 100.4% | 14.9% | 1.35 | -9.5% | 310 | 1.25 | 44.7% | 820.8 | 5/5 | 1.00 | 1.32 | 0.03 | 5 | 45.6% | 0.55 | 0.25 | 86.0% | 76.2% | 88.8% | 91.0%/79.4% | 6.9 (interpolated) | pass | 0.895 (unverified) | 0.25 |
| 112 | `cfg_95c4` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=40, dn_trend=on, dn_exit=mid, stop=2.5 | 126/407/224 | 757 | 59.2% | 9.7% | 1.31 | -4.5% | 273 | 1.33 | 28.2% | 382.6 | 5/5 | 1.00 | 1.19 | 0.13 | 5 | 35.1% | 0.41 | 0.31 | 55.7% | 51.3% | 34.5% | 56.0%/49.2% | 9.7 (interpolated) | pass | 0.881 (unverified) | 0.93 |
| 113 | `cfg_d505` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=60, dn_length=40, dn_trend=on, dn_exit=mid, stop=1.5 | 135/390/536 | 1061 | 66.4% | 10.7% | 1.32 | -6.7% | 350 | 1.30 | 29.9% | 536.7 | 4/4 | 1.00 | 1.28 | 0.05 | 5 | 30.7% | 0.54 | 0.32 | 59.6% | 53.9% | 48.3% | 59.8%/51.4% | 7.9 (interpolated) | pass | 0.890 (unverified) | 0.67 |
| 114 | `cfg_4067` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=60, dn_length=40, dn_trend=on, dn_exit=mid, stop=1.5 | 53/381/460 | 894 | 55.2% | 9.2% | 1.32 | -5.7% | 324 | 1.32 | 26.2% | 452.2 | 4/4 | 1.00 | 1.26 | 0.06 | 5 | 32.4% | 0.41 | 0.30 | 50.4% | 45.2% | 48.7% | 51.6%/44.6% | 7.8 (interpolated) | pass | 0.886 (unverified) | 0.49 |
| 115 | `cfg_6be2` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=orig, stop=2.5 | 1141/396/480 | 2017 | 89.9% | 13.7% | 1.32 | -9.1% | 185 | 1.21 | 42.2% | 1015.3 | 6/6 | 1.00 | 1.31 | 0.01 | 5 | 54.9% | 0.39 | 0.27 | 81.8% | 62.8% | 79.0% | 85.4%/76.2% | 5.5 (interpolated) | pass | 0.878 (unverified) | -0.04 |
| 116 | `cfg_8795` | timeframe=5min, legs=twoway, tw_direction=long, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=none | 227/78/0 | 305 | 32.3% | 5.8% | 1.30 | -5.7% | 252 | 1.56 | 10.5% | 154.7 | 4/6 | 1.00 | 1.08 | 0.21 | 5 | 17.5% | 0.40 | 0.34 | 30.6% | 28.5% | 30.9% | 28.2%/23.2% | 13.9 (interpolated) | pass | 0.885 (unverified) | 0.16 |
| 117 | `cfg_7eb3` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=2.5 | 169/124/237 | 530 | 57.0% | 9.4% | 1.31 | -3.5% | 102 | 1.43 | 16.9% | 268.1 | 5/7 | 1.00 | 1.26 | 0.05 | 5 | 40.0% | 0.30 | 0.37 | 52.8% | 50.8% | 57.5% | 50.3%/43.6% | 13.0 (interpolated) | pass | 0.899 (unverified) | 0.21 |
| 118 | `cfg_93cf` | timeframe=5min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=3.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=2.5 | 502/423/387 | 1312 | 75.6% | 11.9% | 1.35 | -6.8% | 195 | 1.25 | 35.5% | 661.8 | 7/7 | 1.00 | 1.26 | 0.08 | 5 | 58.4% | 0.23 | 0.29 | 67.5% | 60.1% | 60.4% | 73.1%/62.7% | 7.0 (interpolated) | pass | 0.897 (unverified) | 0.31 |
| 119 | `cfg_473d` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=60, dn_trend=off, dn_exit=mid, stop=2.5 | 143/453/260 | 856 | 64.7% | 10.5% | 1.30 | -5.0% | 246 | 1.31 | 32.0% | 433.8 | 6/6 | 1.00 | 1.25 | 0.05 | 5 | 37.9% | 0.41 | 0.30 | 57.4% | 51.1% | 31.7% | 57.3%/50.1% | 8.9 (interpolated) | pass | 0.875 (unverified) | 0.46 |
| 120 | `cfg_aa85` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=60, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 70/60/265 | 395 | 39.5% | 6.9% | 1.28 | -3.0% | 169 | 1.57 | 8.6% | 200.0 | 3/5 | 1.00 | 1.14 | 0.14 | 5 | 25.7% | 0.35 | 0.44 | 37.2% | 36.1% | 22.4% | 34.2%/29.1% | 13.5 (interpolated) | pass | 0.899 (unverified) | 0.33 |
| 121 | `cfg_9064` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=none | 954/509/0 | 1463 | 104.0% | 15.3% | 1.32 | -12.3% | 368 | 1.24 | 46.6% | 743.6 | 4/4 | 1.00 | 1.25 | 0.07 | 5 | 59.8% | 0.42 | 0.27 | 96.4% | 83.5% | 99.0% | 96.8%/82.5% | 7.9 (interpolated) | pass | 0.883 (unverified) | -0.15 |
| 122 | `cfg_0e90` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=orig, stop=2.5 | 136/416/235 | 787 | 58.9% | 9.7% | 1.26 | -6.3% | 252 | 1.31 | 29.7% | 397.2 | 6/6 | 1.00 | 1.18 | 0.07 | 5 | 31.1% | 0.47 | 0.31 | 54.5% | 51.5% | 36.1% | 56.6%/49.1% | 9.4 (interpolated) | pass | 0.851 (unverified) | 0.91 |
| 123 | `cfg_63bd` | timeframe=15min, legs=donchian, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5 | 35/329/336 | 700 | 43.1% | 7.4% | 1.27 | -5.4% | 193 | 1.35 | 21.1% | 351.2 | 2/6 | 1.00 | 1.23 | 0.04 | 5 | 21.0% | 0.51 | 0.34 | 40.0% | 37.1% | 39.5% | 41.7%/35.5% | 8.3 (interpolated) | pass | 0.865 (unverified) | 0.94 |
| 124 | `cfg_636e` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=40, dn_trend=off, dn_exit=mid, stop=1.5 | 673/369/1163 | 2205 | 84.8% | 13.1% | 1.29 | -7.1% | 293 | 1.21 | 42.3% | 1114.2 | 5/5 | 1.00 | 1.25 | 0.04 | 5 | 40.1% | 0.53 | 0.31 | 73.5% | 54.8% | 50.2% | 78.8%/67.3% | 4.8 (interpolated) | pass | 0.869 (unverified) | 0.11 |
| 125 | `cfg_7c42` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=60, dn_length=40, dn_trend=on, dn_exit=orig, stop=1.5 | 60/377/460 | 897 | 52.8% | 8.9% | 1.27 | -5.8% | 324 | 1.30 | 26.1% | 452.9 | 4/4 | 1.00 | 1.22 | 0.05 | 5 | 29.9% | 0.43 | 0.31 | 48.6% | 43.4% | 48.4% | 49.2%/42.2% | 7.6 (interpolated) | pass | 0.860 (unverified) | 0.47 |
| 126 | `cfg_1b97` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=80, dn_trend=off, dn_exit=mid, stop=1.5 | 80/412/526 | 1018 | 60.5% | 9.9% | 1.31 | -8.0% | 301 | 1.30 | 30.2% | 511.1 | 5/5 | 1.00 | 1.21 | 0.09 | 5 | 25.1% | 0.58 | 0.26 | 56.5% | 51.4% | 60.5% | 57.0%/50.4% | 7.5 (interpolated) | pass | 0.878 (unverified) | 0.59 |
| 127 | `cfg_0cdc` | timeframe=5min, legs=twoway, tw_direction=long, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 73/50/151 | 274 | 26.3% | 4.8% | 1.30 | -3.3% | 273 | 1.67 | 7.1% | 137.6 | 5/7 | 1.00 | 1.14 | 0.16 | 5 | 17.4% | 0.31 | 0.42 | 24.9% | 23.9% | 21.1% | 23.7%/19.6% | 13.3 (interpolated) | pass | 0.905 (unverified) | 0.09 |
| 128 | `cfg_f9b0` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=orig, stop=2.5 | 567/467/603 | 1637 | 93.5% | 14.1% | 1.29 | -8.8% | 311 | 1.23 | 44.5% | 828.3 | 5/5 | 1.00 | 1.31 | -0.02 | 5 | 43.4% | 0.54 | 0.27 | 81.5% | 68.7% | 85.9% | 89.1%/76.1% | 6.7 (interpolated) | pass | 0.865 (unverified) | 0.22 |
| 129 | `cfg_a156` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=180, dn_length=40, dn_trend=off, dn_exit=mid, stop=1.5 | 593/402/1174 | 2169 | 84.7% | 13.1% | 1.25 | -10.6% | 452 | 1.20 | 43.2% | 1099.3 | 4/4 | 1.00 | 1.24 | 0.01 | 4 | 41.8% | 0.51 | 0.31 | 74.3% | 56.7% | 60.9% | 81.2%/69.6% | 4.8 (interpolated) | pass | 0.848 (unverified) | 0.12 |
| 130 | `cfg_086b` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=40, dn_trend=on, dn_exit=orig, stop=2.5 | 134/403/224 | 761 | 57.2% | 9.5% | 1.28 | -4.5% | 255 | 1.32 | 28.1% | 384.3 | 5/5 | 1.00 | 1.16 | 0.12 | 5 | 33.3% | 0.42 | 0.32 | 51.8% | 49.3% | 34.0% | 53.6%/47.7% | 9.5 (interpolated) | pass | 0.863 (unverified) | 0.91 |
| 131 | `cfg_77ba` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=120, dn_length=40, dn_trend=off, dn_exit=mid, stop=1.5 | 196/452/649 | 1297 | 78.0% | 12.2% | 1.35 | -10.6% | 378 | 1.26 | 37.1% | 663.2 | 5/5 | 1.00 | 1.24 | 0.12 | 5 | 36.1% | 0.54 | 0.30 | 66.8% | 58.6% | 38.7% | 71.0%/54.6% | 6.9 (interpolated) | pass | 0.901 (unverified) | 0.50 |
| 132 | `cfg_5087` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=40, dn_trend=off, dn_exit=mid, stop=2.5 | 172/449/244 | 865 | 61.1% | 10.0% | 1.26 | -5.7% | 293 | 1.29 | 32.0% | 437.6 | 5/5 | 1.00 | 1.30 | -0.04 | 5 | 35.6% | 0.42 | 0.30 | 53.5% | 49.4% | 28.6% | 57.3%/49.5% | 8.6 (interpolated) | pass | 0.855 (unverified) | 0.69 |
| 133 | `cfg_1912` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=60, dn_length=40, dn_trend=off, dn_exit=mid, stop=1.5 | 101/447/606 | 1154 | 66.4% | 10.7% | 1.26 | -7.9% | 342 | 1.27 | 33.9% | 583.4 | 5/5 | 1.00 | 1.24 | 0.02 | 5 | 27.5% | 0.59 | 0.32 | 58.4% | 53.1% | 48.4% | 59.8%/51.8% | 7.2 (interpolated) | pass | 0.854 (unverified) | 0.50 |
| 134 | `cfg_9b62` | timeframe=5min, legs=twoway, tw_direction=long, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=2.5 | 138/75/102 | 315 | 28.1% | 5.1% | 1.18 | -5.4% | 410 | 1.51 | 9.9% | 158.4 | 5/7 | 1.00 | 1.14 | 0.05 | 4 | 16.2% | 0.38 | 0.37 | 26.7% | 25.8% | 30.8% | 25.4%/22.1% | 12.5 (interpolated) | pass | 0.819 (unverified) | 0.26 |
| 135 | `cfg_dc34` | timeframe=15min, legs=donchian, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=orig, stop=1.5 | 57/317/330 | 704 | 40.9% | 7.1% | 1.21 | -5.4% | 311 | 1.34 | 20.7% | 353.1 | 2/6 | 1.00 | 1.16 | 0.05 | 5 | 18.1% | 0.56 | 0.36 | 37.8% | 35.7% | 37.7% | 39.0%/32.5% | 7.8 (interpolated) | pass | 0.832 (unverified) | 0.83 |
| 136 | `cfg_31d0` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=orig, stop=none | 986/491/0 | 1477 | 102.1% | 15.1% | 1.31 | -12.2% | 367 | 1.24 | 46.4% | 747.9 | 4/4 | 1.00 | 1.20 | 0.11 | 5 | 57.3% | 0.44 | 0.28 | 89.0% | 80.6% | 99.6% | 96.3%/80.3% | 7.8 (interpolated) | pass | 0.876 (unverified) | -0.18 |
| 137 | `cfg_8b68` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=80, dn_trend=off, dn_exit=orig, stop=1.5 | 110/399/517 | 1026 | 56.6% | 9.4% | 1.23 | -8.1% | 326 | 1.28 | 29.8% | 515.2 | 5/5 | 1.00 | 1.16 | 0.07 | 5 | 21.2% | 0.63 | 0.28 | 52.3% | 47.4% | 59.0% | 52.2%/42.4% | 7.0 (interpolated) | pass | 0.838 (unverified) | 0.49 |
| 138 | `cfg_69be` | timeframe=5min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=3.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=orig, stop=2.5 | 538/406/383 | 1327 | 72.2% | 11.5% | 1.30 | -7.0% | 214 | 1.24 | 35.3% | 670.2 | 7/7 | 1.00 | 1.23 | 0.07 | 5 | 51.8% | 0.23 | 0.30 | 63.6% | 57.6% | 57.8% | 69.6%/60.1% | 6.7 (interpolated) | pass | 0.874 (unverified) | 0.29 |
| 139 | `cfg_5263` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=60, dn_trend=off, dn_exit=mid, stop=2.5 | 143/463/269 | 875 | 68.2% | 11.0% | 1.31 | -6.7% | 246 | 1.31 | 33.0% | 445.1 | 7/7 | 1.00 | 1.20 | 0.11 | 5 | 37.8% | 0.45 | 0.29 | 57.2% | 51.4% | 31.4% | 62.7%/51.1% | 8.8 (interpolated) | pass | 0.880 (unverified) | 0.58 |
| 140 | `cfg_13da` | timeframe=5min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=2.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=none | 807/442/0 | 1249 | 67.4% | 10.9% | 1.22 | -6.8% | 296 | 1.24 | 34.7% | 628.8 | 4/4 | 1.00 | 1.19 | 0.03 | 5 | 46.3% | 0.31 | 0.32 | 60.7% | 51.3% | 64.4% | 66.1%/55.5% | 6.7 (interpolated) | pass | 0.831 (unverified) | 0.55 |
| 141 | `cfg_1048` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=80, dn_trend=off, dn_exit=mid, stop=2.5 | 128/433/260 | 821 | 59.1% | 9.7% | 1.24 | -5.9% | 300 | 1.31 | 31.0% | 413.6 | 5/5 | 1.00 | 1.18 | 0.06 | 5 | 24.7% | 0.58 | 0.30 | 57.1% | 53.5% | 36.3% | 57.5%/49.5% | 8.9 (interpolated) | pass | 0.842 (unverified) | 0.68 |
| 142 | `cfg_ed31` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=180, dn_length=80, dn_trend=off, dn_exit=mid, stop=1.5 | 155/411/548 | 1114 | 64.9% | 10.5% | 1.28 | -12.1% | 493 | 1.28 | 32.1% | 560.2 | 4/4 | 1.00 | 1.19 | 0.09 | 5 | 27.7% | 0.57 | 0.31 | 58.3% | 54.9% | 54.4% | 59.5%/50.7% | 7.4 (interpolated) | pass | 0.866 (unverified) | 0.56 |
| 143 | `cfg_66ad` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=60, dn_length=40, dn_trend=on, dn_exit=mid, stop=2.5 | 876/290/354 | 1520 | 61.9% | 10.1% | 1.21 | -5.2% | 220 | 1.22 | 31.9% | 765.7 | 5/5 | 1.00 | 1.35 | -0.13 | 5 | 41.3% | 0.33 | 0.31 | 55.5% | 46.6% | 58.6% | 60.3%/54.3% | 5.5 (interpolated) | pass | 0.828 (unverified) | 0.57 |
| 144 | `cfg_9506` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=none | 1262/476/0 | 1738 | 93.6% | 14.1% | 1.26 | -10.1% | 342 | 1.20 | 48.0% | 877.4 | 6/6 | 1.00 | 1.23 | 0.03 | 5 | 50.9% | 0.46 | 0.29 | 85.8% | 75.1% | 67.9% | 91.8%/75.7% | 6.4 (interpolated) | pass | 0.846 (unverified) | 0.05 |
| 145 | `cfg_b89c` | timeframe=5min, legs=twoway, tw_direction=long, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 84/63/182 | 329 | 24.5% | 4.5% | 1.14 | -4.5% | 304 | 1.49 | 8.5% | 166.0 | 4/6 | 1.00 | 1.17 | -0.03 | 5 | 14.6% | 0.37 | 0.42 | 23.5% | 22.1% | 20.2% | 22.5%/18.7% | 10.7 (interpolated) | pass | 0.795 (unverified) | 0.26 |
| 146 | `cfg_23d8` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=60, dn_length=40, dn_trend=off, dn_exit=mid, stop=1.5 | 154/429/591 | 1174 | 65.2% | 10.6% | 1.24 | -8.7% | 499 | 1.26 | 33.4% | 594.1 | 4/4 | 1.00 | 1.21 | 0.03 | 5 | 28.3% | 0.57 | 0.32 | 55.7% | 50.8% | 45.4% | 58.1%/47.4% | 6.9 (interpolated) | pass | 0.841 (unverified) | 0.50 |
| 147 | `cfg_7c26` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=80, dn_trend=off, dn_exit=mid, stop=2.5 | 742/530/541 | 1813 | 87.2% | 13.4% | 1.18 | -6.7% | 343 | 1.21 | 47.9% | 912.9 | 6/6 | 1.00 | 1.16 | 0.02 | 5 | 41.9% | 0.52 | 0.31 | 80.7% | 62.4% | 79.2% | 85.8%/79.5% | 6.1 (interpolated) | pass | 0.805 (unverified) | 0.31 |
| 148 | `cfg_8e07` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=60, dn_length=40, dn_trend=on, dn_exit=orig, stop=2.5 | 891/284/348 | 1523 | 60.4% | 9.9% | 1.19 | -5.2% | 220 | 1.22 | 31.9% | 767.6 | 5/5 | 1.00 | 1.33 | -0.14 | 5 | 41.0% | 0.32 | 0.32 | 55.2% | 45.7% | 58.4% | 57.3%/51.1% | 5.5 (interpolated) | pass | 0.814 (unverified) | 0.58 |
| 149 | `cfg_9bf4` | timeframe=5min, legs=twoway, tw_direction=long, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 41/62/149 | 252 | 26.8% | 4.9% | 1.30 | -3.9% | 311 | 1.71 | 7.2% | 126.0 | 4/6 | 1.00 | 1.15 | 0.15 | 5 | 18.5% | 0.30 | 0.43 | 25.9% | 24.1% | 23.1% | 23.4%/19.3% | 14.1 (interpolated) | pass | 0.910 (unverified) | 0.01 |
| 150 | `cfg_c615` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=3.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=mid, stop=2.5 | 150/418/238 | 806 | 62.2% | 10.2% | 1.27 | -7.1% | 287 | 1.31 | 30.4% | 409.4 | 7/7 | 1.00 | 1.16 | 0.11 | 5 | 33.8% | 0.46 | 0.32 | 54.5% | 50.6% | 33.9% | 54.0%/49.1% | 9.0 (interpolated) | pass | 0.861 (unverified) | 0.80 |
| 151 | `cfg_a34c` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=120, dn_length=80, dn_trend=off, dn_exit=mid, stop=1.5 | 140/396/528 | 1064 | 54.4% | 9.1% | 1.18 | -9.1% | 468 | 1.26 | 30.4% | 534.0 | 5/5 | 1.00 | 1.21 | -0.03 | 5 | 21.9% | 0.60 | 0.31 | 50.2% | 44.9% | 50.4% | 52.2%/43.5% | 6.8 (interpolated) | pass | 0.809 (unverified) | 0.62 |
| 152 | `cfg_7086` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=180, dn_length=60, dn_trend=off, dn_exit=mid, stop=1.5 | 621/452/1430 | 2503 | 95.2% | 14.3% | 1.26 | -9.2% | 233 | 1.19 | 49.9% | 1278.3 | 6/6 | 1.00 | 1.13 | 0.13 | 5 | 34.4% | 0.64 | 0.30 | 68.9% | 54.8% | 63.2% | 85.8%/68.3% | 4.5 (interpolated) | pass | 0.849 (unverified) | -0.02 |
| 153 | `cfg_c05a` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=80, dn_trend=off, dn_exit=orig, stop=2.5 | 789/509/532 | 1830 | 86.6% | 13.3% | 1.18 | -6.4% | 360 | 1.21 | 47.6% | 921.3 | 6/6 | 1.00 | 1.14 | 0.04 | 5 | 41.3% | 0.52 | 0.31 | 80.0% | 61.4% | 78.7% | 84.1%/74.7% | 6.0 (interpolated) | pass | 0.803 (unverified) | 0.28 |
| 154 | `cfg_ca34` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=60, dn_trend=off, dn_exit=mid, stop=2.5 | 720/499/550 | 1769 | 88.1% | 13.5% | 1.16 | -6.7% | 208 | 1.20 | 47.8% | 893.9 | 7/7 | 1.00 | 1.13 | 0.03 | 5 | 53.8% | 0.39 | 0.32 | 76.4% | 68.9% | 90.1% | 83.5%/68.6% | 6.1 (interpolated) | pass | 0.793 (unverified) | 0.07 |
| 155 | `cfg_6cde` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=80, dn_trend=off, dn_exit=mid, stop=2.5 | 141/433/244 | 818 | 56.9% | 9.4% | 1.24 | -7.2% | 141 | 1.32 | 30.6% | 408.4 | 6/6 | 1.00 | 1.18 | 0.06 | 5 | 23.2% | 0.59 | 0.29 | 52.4% | 48.6% | 35.5% | 53.6%/43.5% | 8.7 (interpolated) | pass | 0.843 (unverified) | 0.68 |
| 156 | `cfg_1422` | timeframe=5min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=2.0, tw_cutoff=60, dn_length=60, dn_trend=on, dn_exit=mid, stop=none | 892/385/0 | 1277 | 62.9% | 10.3% | 1.17 | -7.3% | 287 | 1.23 | 34.2% | 643.5 | 5/5 | 1.00 | 1.16 | 0.02 | 5 | 46.9% | 0.25 | 0.34 | 53.9% | 46.1% | 63.2% | 60.7%/51.4% | 6.2 (interpolated) | pass | 0.798 (unverified) | 0.52 |
| 157 | `cfg_91ca` | timeframe=5min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=60, dn_trend=off, dn_exit=mid, stop=1.5 | 324/415/951 | 1690 | 67.7% | 10.9% | 1.18 | -8.8% | 227 | 1.22 | 37.0% | 857.5 | 7/7 | 1.00 | 1.12 | 0.06 | 5 | 39.9% | 0.41 | 0.37 | 56.1% | 44.1% | 57.5% | 63.7%/54.1% | 5.0 (interpolated) | pass | 0.810 (unverified) | 0.01 |
| 158 | `cfg_346e` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=mid, stop=2.5 | 124/399/212 | 735 | 49.4% | 8.4% | 1.19 | -5.1% | 132 | 1.31 | 27.1% | 368.5 | 6/6 | 1.00 | 1.17 | 0.03 | 5 | 26.5% | 0.46 | 0.34 | 46.4% | 43.0% | 32.9% | 48.1%/41.5% | 8.8 (interpolated) | pass | 0.816 (unverified) | 0.77 |
| 159 | `cfg_5977` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=4.0, tw_cutoff=60, dn_length=80, dn_trend=off, dn_exit=mid, stop=2.5 | 126/425/243 | 794 | 54.3% | 9.1% | 1.22 | -7.7% | 311 | 1.32 | 29.7% | 395.9 | 5/5 | 1.00 | 1.17 | 0.05 | 5 | 20.3% | 0.63 | 0.29 | 50.6% | 43.2% | 37.0% | 50.4%/42.0% | 8.4 (interpolated) | pass | 0.828 (unverified) | 0.62 |
| 160 | `cfg_25a8` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=60, dn_trend=off, dn_exit=orig, stop=2.5 | 761/482/539 | 1782 | 86.5% | 13.3% | 1.15 | -6.9% | 218 | 1.20 | 47.6% | 900.0 | 7/7 | 1.00 | 1.12 | 0.04 | 5 | 51.6% | 0.40 | 0.32 | 74.9% | 66.3% | 92.9% | 83.1%/73.2% | 6.0 (interpolated) | pass | 0.784 (unverified) | 0.05 |
| 161 | `cfg_b4b3` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=60, dn_trend=off, dn_exit=mid, stop=1.5 | 397/460/1280 | 2137 | 87.6% | 13.4% | 1.21 | -11.3% | 409 | 1.21 | 44.9% | 1088.3 | 5/5 | 1.00 | 1.10 | 0.11 | 5 | 34.6% | 0.61 | 0.29 | 74.2% | 59.2% | 61.0% | 84.7%/69.3% | 5.0 (interpolated) | pass | 0.824 (unverified) | -0.06 |
| 162 | `cfg_876a` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=2.5 | 600/519/673 | 1792 | 92.3% | 14.0% | 1.20 | -9.9% | 326 | 1.20 | 50.9% | 906.7 | 6/6 | 1.00 | 1.22 | -0.02 | 5 | 41.0% | 0.56 | 0.28 | 79.4% | 68.3% | 75.9% | 90.3%/76.1% | 5.9 (interpolated) | pass | 0.817 (unverified) | 0.13 |
| 163 | `cfg_041a` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=4.0, tw_cutoff=180, dn_length=40, dn_trend=on, dn_exit=mid, stop=2.5 | 124/404/215 | 743 | 50.0% | 8.5% | 1.19 | -5.7% | 139 | 1.31 | 27.6% | 372.8 | 5/5 | 1.00 | 1.19 | -0.00 | 5 | 26.1% | 0.48 | 0.33 | 47.3% | 43.5% | 32.8% | 48.5%/42.3% | 8.8 (interpolated) | pass | 0.816 (unverified) | 0.59 |
| 164 | `cfg_051d` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=180, dn_length=60, dn_trend=off, dn_exit=mid, stop=1.5 | 832/411/1392 | 2635 | 79.8% | 12.5% | 1.16 | -7.3% | 106 | 1.16 | 46.9% | 1337.1 | 5/5 | 1.00 | 1.11 | 0.05 | 5 | 42.3% | 0.47 | 0.33 | 65.1% | 45.8% | 60.1% | 76.9%/63.6% | 4.0 (interpolated) | pass | 0.788 (unverified) | -0.17 |
| 165 | `cfg_1e51` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=80, dn_trend=off, dn_exit=mid, stop=2.5 | 128/443/273 | 844 | 57.5% | 9.5% | 1.18 | -7.6% | 301 | 1.30 | 32.0% | 423.7 | 6/6 | 1.00 | 1.20 | -0.02 | 5 | 22.5% | 0.61 | 0.31 | 53.9% | 48.0% | 32.4% | 55.0%/47.2% | 8.5 (interpolated) | pass | 0.807 (unverified) | 0.75 |
| 166 | `cfg_9125` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=180, dn_length=80, dn_trend=off, dn_exit=mid, stop=1.5 | 751/461/1392 | 2604 | 79.8% | 12.5% | 1.16 | -8.1% | 100 | 1.16 | 47.0% | 1317.1 | 4/4 | 1.00 | 1.15 | 0.01 | 5 | 43.4% | 0.46 | 0.33 | 67.1% | 45.5% | 50.9% | 77.8%/66.0% | 4.0 (interpolated) | pass | 0.787 (unverified) | -0.18 |
| 167 | `cfg_0539` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=orig, stop=none | 1297/457/0 | 1754 | 87.9% | 13.5% | 1.20 | -10.3% | 335 | 1.19 | 47.8% | 885.9 | 6/6 | 1.00 | 1.18 | 0.02 | 5 | 47.2% | 0.46 | 0.30 | 76.0% | 70.6% | 67.1% | 82.8%/73.9% | 6.1 (interpolated) | pass | 0.814 (unverified) | 0.02 |
| 168 | `cfg_a56c` | timeframe=5min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=60, dn_trend=off, dn_exit=mid, stop=1.5 | 329/414/952 | 1695 | 66.4% | 10.7% | 1.17 | -9.2% | 217 | 1.22 | 37.1% | 858.2 | 6/6 | 1.00 | 1.09 | 0.08 | 5 | 39.4% | 0.41 | 0.36 | 56.8% | 42.2% | 57.6% | 64.1%/54.8% | 4.9 (interpolated) | pass | 0.801 (unverified) | 0.04 |
| 169 | `cfg_40eb` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=40, dn_trend=on, dn_exit=mid, stop=none | 377/495/0 | 872 | 71.1% | 11.4% | 1.17 | -6.2% | 134 | 1.27 | 37.8% | 444.6 | 4/4 | 1.00 | 0.97 | 0.20 | 5 | 40.7% | 0.43 | 0.33 | 60.9% | 55.1% | 58.2% | 60.3%/49.6% | 9.2 (interpolated) | pass | 0.793 (unverified) | 0.55 |
| 170 | `cfg_1a7b` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=40, dn_trend=off, dn_exit=mid, stop=none | 365/472/0 | 837 | 61.8% | 10.1% | 1.18 | -7.1% | 319 | 1.28 | 34.1% | 425.1 | 4/4 | 1.00 | 1.12 | 0.07 | 5 | 37.4% | 0.40 | 0.32 | 55.4% | 49.2% | 37.8% | 58.5%/48.1% | 8.7 (interpolated) | pass | 0.804 (unverified) | 0.65 |
| 171 | `cfg_bf4f` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=40, dn_trend=off, dn_exit=mid, stop=2.5 | 186/499/299 | 984 | 63.0% | 10.3% | 1.16 | -7.3% | 278 | 1.25 | 37.2% | 500.5 | 6/6 | 1.00 | 1.09 | 0.07 | 5 | 38.5% | 0.39 | 0.29 | 50.1% | 45.3% | 42.3% | 55.6%/44.4% | 7.4 (interpolated) | pass | 0.786 (unverified) | 0.59 |
| 172 | `cfg_ca25` | timeframe=5min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=2.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=mid, stop=2.5 | 859/286/331 | 1476 | 63.0% | 10.3% | 1.23 | -5.9% | 227 | 1.23 | 32.9% | 742.7 | 6/6 | 1.00 | 1.17 | 0.06 | 5 | 46.1% | 0.27 | 0.31 | 50.1% | 42.2% | 53.5% | 56.7%/48.4% | 5.4 (interpolated) | pass | 0.837 (unverified) | 0.32 |
| 173 | `cfg_06f3` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=60, dn_trend=off, dn_exit=mid, stop=2.5 | 156/507/341 | 1004 | 62.5% | 10.2% | 1.10 | -9.9% | 401 | 1.23 | 38.4% | 508.2 | 6/6 | 1.00 | 1.06 | 0.04 | 5 | 34.8% | 0.44 | 0.34 | 54.0% | 50.3% | 47.4% | 59.1%/48.7% | 7.6 (interpolated) | pass | 0.743 (unverified) | 0.19 |
| 174 | `cfg_81c9` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=40, dn_trend=off, dn_exit=mid, stop=2.5 | 187/503/327 | 1017 | 61.9% | 10.1% | 1.09 | -9.9% | 412 | 1.23 | 38.5% | 513.9 | 5/5 | 1.00 | 1.10 | -0.01 | 5 | 35.1% | 0.43 | 0.35 | 50.9% | 46.0% | 39.7% | 55.1%/44.5% | 7.4 (interpolated) | pass | 0.740 (unverified) | 0.40 |
| 175 | `cfg_5e83` | timeframe=5min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=2.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=orig, stop=2.5 | 874/280/325 | 1479 | 60.7% | 10.0% | 1.20 | -6.2% | 227 | 1.22 | 32.8% | 743.2 | 6/6 | 1.00 | 1.15 | 0.05 | 5 | 44.9% | 0.26 | 0.33 | 49.5% | 41.7% | 53.1% | 53.1%/46.4% | 5.4 (interpolated) | pass | 0.818 (unverified) | 0.33 |
| 176 | `cfg_e071` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=3.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=orig, stop=2.5 | 158/414/238 | 810 | 55.8% | 9.3% | 1.18 | -7.2% | 287 | 1.28 | 30.2% | 409.4 | 7/7 | 1.00 | 1.12 | 0.07 | 5 | 31.8% | 0.43 | 0.34 | 51.7% | 48.1% | 33.8% | 53.3%/45.5% | 8.9 (interpolated) | pass | 0.809 (unverified) | 0.79 |
| 177 | `cfg_c0f3` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=mid, stop=2.5 | 153/513/341 | 1007 | 69.9% | 11.2% | 1.18 | -11.3% | 454 | 1.26 | 39.6% | 507.8 | 6/6 | 1.00 | 1.00 | 0.18 | 5 | 31.5% | 0.55 | 0.31 | 58.4% | 54.0% | 50.2% | 60.2%/50.3% | 8.1 (interpolated) | pass | 0.801 (unverified) | 0.79 |
| 178 | `cfg_d5fa` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=120, dn_length=80, dn_trend=off, dn_exit=mid, stop=2.5 | 906/533/643 | 2082 | 95.2% | 14.3% | 1.19 | -8.7% | 229 | 1.19 | 52.9% | 1054.0 | 7/7 | 1.00 | 1.07 | 0.12 | 5 | 40.0% | 0.58 | 0.30 | 84.2% | 64.6% | 72.7% | 87.7%/79.8% | 5.5 (interpolated) | pass | 0.804 (unverified) | -0.04 |
| 179 | `cfg_1062` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=40, dn_trend=on, dn_exit=mid, stop=none | 307/427/0 | 734 | 53.7% | 9.0% | 1.13 | -6.2% | 326 | 1.28 | 30.3% | 371.1 | 4/4 | 1.00 | 1.13 | 0.00 | 5 | 35.4% | 0.34 | 0.35 | 51.7% | 48.6% | 40.7% | 52.7%/45.2% | 9.6 (interpolated) | pass | 0.769 (unverified) | 0.86 |
| 180 | `cfg_c008` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 123/35/264 | 422 | 29.5% | 5.3% | 1.14 | -3.5% | 219 | 1.46 | 7.6% | 210.1 | 4/6 | 1.00 | 1.08 | 0.05 | 5 | 16.0% | 0.46 | 0.45 | 27.5% | 25.7% | 13.5% | 26.9%/22.4% | 10.1 (interpolated) | pass | 0.801 (unverified) | 0.40 |
| 181 | `cfg_ad12` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=60, dn_length=60, dn_trend=off, dn_exit=mid, stop=1.5 | 429/415/1098 | 1942 | 64.6% | 10.5% | 1.11 | -7.6% | 220 | 1.19 | 39.0% | 982.9 | 5/5 | 1.00 | 1.08 | 0.02 | 5 | 37.5% | 0.42 | 0.35 | 56.7% | 42.3% | 53.0% | 63.3%/54.5% | 4.6 (interpolated) | pass | 0.753 (unverified) | -0.01 |
| 182 | `cfg_06ff` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=120, dn_length=80, dn_trend=off, dn_exit=mid, stop=2.5 | 824/507/468 | 1799 | 73.6% | 11.7% | 1.12 | -9.1% | 138 | 1.19 | 43.8% | 904.8 | 6/6 | 1.00 | 1.11 | 0.01 | 5 | 42.2% | 0.43 | 0.34 | 62.3% | 51.4% | 68.2% | 70.6%/59.6% | 5.1 (interpolated) | pass | 0.762 (unverified) | 0.16 |
| 183 | `cfg_3377` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=orig, stop=2.5 | 636/502/669 | 1807 | 84.8% | 13.1% | 1.14 | -10.3% | 326 | 1.18 | 50.7% | 914.1 | 6/6 | 1.00 | 1.18 | -0.04 | 5 | 39.1% | 0.54 | 0.29 | 76.0% | 62.7% | 74.0% | 86.2%/71.5% | 5.6 (interpolated) | pass | 0.772 (unverified) | 0.09 |
| 184 | `cfg_f281` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=mid, stop=none | 318/440/0 | 758 | 59.1% | 9.7% | 1.17 | -7.8% | 218 | 1.29 | 32.0% | 385.2 | 5/5 | 1.00 | 1.10 | 0.07 | 5 | 35.1% | 0.41 | 0.32 | 51.2% | 47.8% | 39.4% | 52.0%/44.7% | 9.3 (interpolated) | pass | 0.795 (unverified) | 0.96 |
| 185 | `cfg_4a74` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=60, dn_length=40, dn_trend=off, dn_exit=mid, stop=none | 400/506/0 | 906 | 60.6% | 9.9% | 1.11 | -8.3% | 138 | 1.26 | 37.6% | 458.0 | 4/4 | 1.00 | 1.00 | 0.12 | 5 | 32.6% | 0.46 | 0.29 | 57.1% | 51.0% | 51.0% | 55.1%/46.8% | 8.5 (interpolated) | pass | 0.753 (unverified) | 0.30 |
| 186 | `cfg_63a5` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=60, dn_length=40, dn_trend=off, dn_exit=mid, stop=2.5 | 182/475/284 | 941 | 53.1% | 8.9% | 1.06 | -7.9% | 143 | 1.22 | 35.0% | 477.1 | 5/5 | 1.00 | 1.11 | -0.05 | 5 | 37.6% | 0.29 | 0.32 | 44.9% | 39.7% | 39.8% | 49.9%/39.7% | 7.1 (interpolated) | pass | 0.719 (unverified) | 0.37 |
| 187 | `cfg_c9c4` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=60, dn_trend=off, dn_exit=mid, stop=2.5 | 154/500/314 | 968 | 57.5% | 9.5% | 1.09 | -7.1% | 260 | 1.23 | 36.8% | 490.3 | 7/7 | 1.00 | 1.11 | -0.01 | 5 | 36.4% | 0.37 | 0.29 | 49.1% | 44.9% | 44.1% | 54.0%/42.1% | 7.4 (interpolated) | pass | 0.740 (unverified) | 0.53 |
| 188 | `cfg_2762` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=120, dn_length=60, dn_trend=off, dn_exit=mid, stop=2.5 | 1007/478/637 | 2122 | 93.4% | 14.1% | 1.16 | -9.8% | 260 | 1.18 | 52.9% | 1077.7 | 8/8 | 1.00 | 1.09 | 0.08 | 5 | 37.7% | 0.60 | 0.30 | 81.8% | 65.5% | 77.2% | 90.1%/74.9% | 5.3 (interpolated) | pass | 0.790 (unverified) | -0.05 |
| 189 | `cfg_9feb` | timeframe=5min, legs=twoway, tw_direction=long, rsi_filter=tl, ce_mult=4.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=2.5 | 75/94/121 | 290 | 26.4% | 4.8% | 1.10 | -6.8% | 500 | 1.48 | 10.3% | 145.1 | 4/6 | 1.00 | 1.15 | -0.05 | 4 | 16.7% | 0.35 | 0.41 | 25.4% | 23.3% | 27.0% | 23.6%/19.3% | 11.9 (interpolated) | pass | 0.765 (unverified) | 0.19 |
| 190 | `cfg_e95b` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5 | 42/348/438 | 828 | 43.0% | 7.4% | 1.12 | -5.2% | 324 | 1.27 | 24.3% | 416.8 | 4/4 | 1.00 | 1.14 | -0.02 | 5 | 22.1% | 0.48 | 0.34 | 40.0% | 34.1% | 51.9% | 40.7%/33.2% | 6.9 (interpolated) | pass | 0.765 (unverified) | 0.49 |
| 191 | `cfg_50d4` | timeframe=5min, legs=twoway, tw_direction=long, rsi_filter=tl, ce_mult=2.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=2.5 | 189/24/66 | 279 | 23.4% | 4.3% | 1.16 | -4.5% | 242 | 1.54 | 6.8% | 139.3 | 5/7 | 1.00 | 1.14 | 0.02 | 5 | 14.9% | 0.35 | 0.44 | 22.3% | 21.1% | 23.4% | 21.2%/16.6% | 11.8 (interpolated) | pass | 0.813 (unverified) | 0.02 |
| 192 | `cfg_d5ee` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=40, dn_trend=off, dn_exit=mid, stop=none | 431/537/0 | 968 | 69.3% | 11.1% | 1.11 | -6.6% | 281 | 1.24 | 41.4% | 493.7 | 4/4 | 1.00 | 0.98 | 0.13 | 5 | 38.4% | 0.45 | 0.34 | 65.7% | 55.2% | 58.9% | 65.4%/53.6% | 8.6 (interpolated) | pass | 0.749 (unverified) | 0.41 |
| 193 | `cfg_b910` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=60, dn_length=80, dn_trend=off, dn_exit=mid, stop=2.5 | 788/524/601 | 1913 | 86.4% | 13.3% | 1.14 | -10.5% | 250 | 1.19 | 48.5% | 965.8 | 6/6 | 1.00 | 1.09 | 0.05 | 5 | 41.8% | 0.52 | 0.32 | 75.2% | 59.6% | 54.5% | 84.8%/69.7% | 5.4 (interpolated) | pass | 0.772 (unverified) | -0.11 |
| 194 | `cfg_731d` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=180, dn_length=80, dn_trend=off, dn_exit=mid, stop=2.5 | 903/509/469 | 1881 | 78.2% | 12.3% | 1.14 | -8.5% | 163 | 1.19 | 45.2% | 955.6 | 5/5 | 1.00 | 1.14 | -0.00 | 5 | 37.4% | 0.52 | 0.34 | 57.4% | 50.2% | 73.8% | 74.2%/59.1% | 4.9 (interpolated) | pass | 0.773 (unverified) | 0.17 |
| 195 | `cfg_c3c9` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=60, dn_length=60, dn_trend=off, dn_exit=orig, stop=1.5 | 467/400/1083 | 1950 | 62.8% | 10.2% | 1.08 | -7.7% | 220 | 1.18 | 38.9% | 988.5 | 5/5 | 1.00 | 1.05 | 0.03 | 5 | 36.4% | 0.42 | 0.36 | 55.2% | 40.8% | 51.8% | 60.7%/51.0% | 4.6 (interpolated) | pass | 0.735 (unverified) | -0.08 |
| 196 | `cfg_8501` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=mid, stop=none | 347/492/0 | 839 | 57.4% | 9.5% | 1.10 | -7.1% | 141 | 1.27 | 35.7% | 422.8 | 5/5 | 1.00 | 1.03 | 0.07 | 5 | 28.5% | 0.50 | 0.29 | 53.7% | 52.3% | 51.0% | 54.7%/47.1% | 9.0 (interpolated) | pass | 0.741 (unverified) | 0.56 |
| 197 | `cfg_2b0c` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=180, dn_length=60, dn_trend=off, dn_exit=mid, stop=2.5 | 155/528/327 | 1010 | 63.3% | 10.3% | 1.11 | -11.3% | 416 | 1.23 | 38.6% | 511.1 | 6/6 | 1.00 | 1.09 | 0.01 | 5 | 37.6% | 0.40 | 0.31 | 55.8% | 47.6% | 46.4% | 61.2%/48.4% | 7.4 (interpolated) | pass | 0.748 (unverified) | 0.49 |
| 198 | `cfg_18f9` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=2.5 | 74/376/220 | 670 | 41.5% | 7.2% | 1.08 | -7.9% | 259 | 1.29 | 25.6% | 334.1 | 6/6 | 1.00 | 1.08 | 0.00 | 5 | 18.9% | 0.55 | 0.34 | 37.3% | 33.9% | 25.8% | 41.6%/33.7% | 8.0 (interpolated) | pass | 0.733 (unverified) | 0.68 |
| 199 | `cfg_af4d` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=60, dn_length=60, dn_trend=off, dn_exit=mid, stop=2.5 | 895/468/596 | 1959 | 82.0% | 12.7% | 1.09 | -11.3% | 308 | 1.18 | 48.5% | 992.6 | 7/7 | 1.00 | 1.05 | 0.05 | 5 | 36.7% | 0.55 | 0.32 | 66.6% | 55.0% | 59.7% | 75.8%/62.1% | 5.1 (interpolated) | pass | 0.740 (unverified) | -0.16 |
| 200 | `cfg_0105` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=80, dn_trend=on, dn_exit=mid, stop=2.5 | 91/384/217 | 692 | 47.3% | 8.1% | 1.17 | -6.9% | 139 | 1.31 | 26.5% | 348.1 | 6/6 | 1.00 | 1.08 | 0.09 | 5 | 24.1% | 0.49 | 0.34 | 43.5% | 40.0% | 28.8% | 45.5%/38.4% | 8.3 (interpolated) | pass | 0.797 (unverified) | 0.63 |
| 201 | `cfg_0694` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=orig, stop=2.5 | 160/509/342 | 1011 | 60.3% | 9.9% | 1.06 | -11.4% | 498 | 1.22 | 39.4% | 507.6 | 6/6 | 1.00 | 0.96 | 0.10 | 5 | 27.7% | 0.54 | 0.34 | 56.5% | 51.5% | 46.1% | 57.2%/48.5% | 7.9 (interpolated) | pass | 0.716 (unverified) | 0.78 |
| 202 | `cfg_6a34` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=orig, stop=1.5 | 63/337/432 | 832 | 41.1% | 7.1% | 1.07 | -5.3% | 342 | 1.26 | 24.0% | 418.5 | 4/4 | 1.00 | 1.09 | -0.02 | 5 | 19.7% | 0.52 | 0.35 | 36.2% | 30.4% | 50.4% | 37.5%/30.2% | 6.5 (interpolated) | pass | 0.729 (unverified) | 0.38 |
| 203 | `cfg_3e03` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=80, dn_trend=off, dn_exit=mid, stop=2.5 | 138/487/341 | 966 | 61.3% | 10.0% | 1.10 | -10.7% | 393 | 1.25 | 37.4% | 488.8 | 5/5 | 1.00 | 1.05 | 0.05 | 5 | 26.8% | 0.56 | 0.32 | 57.5% | 54.2% | 50.7% | 56.9%/48.3% | 8.2 (interpolated) | pass | 0.746 (unverified) | 0.40 |
| 204 | `cfg_5fe0` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=40, dn_trend=off, dn_exit=mid, stop=2.5 | 962/426/527 | 1915 | 76.9% | 12.1% | 1.08 | -6.5% | 268 | 1.17 | 46.2% | 970.3 | 6/6 | 1.00 | 1.07 | 0.01 | 5 | 50.4% | 0.35 | 0.36 | 64.2% | 54.8% | 78.6% | 71.0%/59.2% | 5.1 (interpolated) | pass | 0.735 (unverified) | 0.06 |
| 205 | `cfg_1301` | timeframe=5min, legs=twoway, tw_direction=long, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 47/27/115 | 189 | 16.8% | 3.2% | 1.03 | -3.8% | 246 | 1.66 | 4.3% | 94.2 | 4/6 | 1.00 | 1.03 | 0.00 | 4 | 11.3% | 0.32 | 0.60 | 16.0% | 15.5% | 11.8% | 15.7%/11.7% | 12.6 (interpolated) | pass | 0.726 (unverified) | 0.27 |
| 206 | `cfg_3daa` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=180, dn_length=40, dn_trend=on, dn_exit=mid, stop=2.5 | 140/483/290 | 913 | 58.6% | 9.7% | 1.11 | -9.4% | 400 | 1.25 | 34.9% | 462.7 | 5/5 | 1.00 | 1.08 | 0.02 | 5 | 34.2% | 0.42 | 0.34 | 51.7% | 46.6% | 46.3% | 54.1%/44.0% | 8.1 (interpolated) | pass | 0.750 (unverified) | 0.57 |
| 207 | `cfg_6f31` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=120, dn_length=80, dn_trend=off, dn_exit=mid, stop=2.5 | 1163/499/536 | 2198 | 75.7% | 11.9% | 1.06 | -10.7% | 156 | 1.16 | 48.0% | 1111.3 | 6/6 | 1.00 | 1.03 | 0.03 | 5 | 43.7% | 0.42 | 0.35 | 59.7% | 48.2% | 72.4% | 65.7%/56.3% | 4.5 (interpolated) | pass | 0.719 (unverified) | -0.29 |
| 208 | `cfg_79b4` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=40, dn_trend=off, dn_exit=mid, stop=none | 411/534/0 | 945 | 61.0% | 10.0% | 1.08 | -8.7% | 290 | 1.25 | 40.0% | 473.9 | 5/5 | 1.00 | 1.00 | 0.08 | 5 | 28.0% | 0.54 | 0.29 | 56.5% | 52.7% | 48.9% | 59.1%/49.6% | 8.5 (interpolated) | pass | 0.729 (unverified) | 0.45 |
| 209 | `cfg_65e3` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=180, dn_length=40, dn_trend=off, dn_exit=mid, stop=2.5 | 974/442/546 | 1962 | 74.4% | 11.8% | 1.04 | -9.7% | 339 | 1.16 | 47.9% | 992.5 | 5/5 | 1.00 | 1.11 | -0.07 | 5 | 44.3% | 0.40 | 0.37 | 64.1% | 51.8% | 78.5% | 70.6%/58.5% | 4.8 (interpolated) | pass | 0.700 (unverified) | 0.09 |
| 210 | `cfg_cc8f` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=none | 238/419/0 | 657 | 52.5% | 8.8% | 1.12 | -7.5% | 326 | 1.30 | 30.7% | 332.7 | 4/4 | 1.00 | 1.00 | 0.13 | 5 | 33.8% | 0.36 | 0.33 | 49.3% | 45.9% | 41.7% | 50.3%/43.8% | 9.9 (interpolated) | pass | 0.760 (unverified) | 0.48 |
| 211 | `cfg_772b` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=40, dn_trend=off, dn_exit=orig, stop=none | 377/467/0 | 844 | 54.2% | 9.1% | 1.08 | -7.5% | 323 | 1.25 | 33.9% | 427.5 | 4/4 | 1.00 | 1.00 | 0.08 | 5 | 33.1% | 0.39 | 0.36 | 48.8% | 43.8% | 38.5% | 50.7%/42.8% | 8.2 (interpolated) | pass | 0.728 (unverified) | 0.69 |
| 212 | `cfg_030c` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=mid, stop=2.5 | 139/454/276 | 869 | 52.6% | 8.8% | 1.08 | -6.3% | 134 | 1.25 | 32.9% | 440.6 | 6/6 | 1.00 | 1.04 | 0.04 | 5 | 31.1% | 0.41 | 0.32 | 46.8% | 44.2% | 44.1% | 51.8%/42.8% | 7.8 (interpolated) | pass | 0.732 (unverified) | 0.71 |
| 213 | `cfg_0792` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=40, dn_trend=on, dn_exit=orig, stop=none | 317/422/0 | 739 | 49.1% | 8.3% | 1.07 | -6.7% | 325 | 1.26 | 30.0% | 374.3 | 4/4 | 1.00 | 0.99 | 0.08 | 5 | 31.4% | 0.36 | 0.37 | 45.6% | 40.6% | 38.2% | 46.5%/38.0% | 8.7 (interpolated) | pass | 0.720 (unverified) | 0.88 |
| 214 | `cfg_7094` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=180, dn_length=60, dn_trend=off, dn_exit=mid, stop=2.5 | 1411/443/528 | 2382 | 75.4% | 11.9% | 1.05 | -9.5% | 156 | 1.15 | 50.5% | 1211.1 | 6/6 | 1.00 | 1.03 | 0.02 | 5 | 37.5% | 0.50 | 0.34 | 59.6% | 48.9% | 78.0% | 67.4%/55.2% | 4.2 (interpolated) | pass | 0.707 (unverified) | -0.31 |
| 215 | `cfg_98e8` | timeframe=5min, legs=twoway, tw_direction=long, rsi_filter=tl, ce_mult=2.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=none | 254/24/0 | 278 | 24.1% | 4.4% | 1.17 | -5.2% | 215 | 1.54 | 7.0% | 138.3 | 4/6 | 1.00 | 1.07 | 0.10 | 5 | 14.9% | 0.37 | 0.43 | 23.1% | 22.1% | 22.8% | 22.2%/18.8% | 12.0 (interpolated) | pass | 0.818 (unverified) | -0.07 |
| 216 | `cfg_ae58` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=40, dn_trend=off, dn_exit=mid, stop=1.5 | 604/393/1263 | 2260 | 73.9% | 11.7% | 1.10 | -14.2% | 511 | 1.18 | 43.4% | 1144.0 | 4/4 | 1.00 | 0.92 | 0.18 | 4 | 28.9% | 0.61 | 0.34 | 56.5% | 47.9% | 39.0% | 63.3%/54.9% | 4.3 (interpolated) | pass | 0.747 (unverified) | -0.10 |
| 217 | `cfg_f069` | timeframe=15min, legs=twoway, tw_direction=long, rsi_filter=tl, ce_mult=4.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 4/65/88 | 157 | 19.0% | 3.5% | 1.08 | -3.9% | 282 | 1.73 | 5.8% | 78.4 | 3/5 | 1.00 | 1.01 | 0.08 | 4 | 9.4% | 0.50 | 0.55 | 18.5% | 17.5% | 11.3% | 17.2%/13.2% | 15.0 (interpolated) | pass | 0.772 (unverified) | 0.34 |
| 218 | `cfg_1c47` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=40, dn_trend=off, dn_exit=mid, stop=2.5 | 236/525/301 | 1062 | 62.7% | 10.2% | 1.08 | -13.3% | 487 | 1.22 | 39.8% | 541.0 | 6/6 | 1.00 | 1.07 | 0.01 | 5 | 37.4% | 0.40 | 0.36 | 57.1% | 45.7% | 43.1% | 59.0%/44.2% | 7.1 (interpolated) | pass | 0.731 (unverified) | 0.53 |
| 219 | `cfg_406b` | timeframe=15min, legs=donchian, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=mid, stop=none | 277/417/0 | 694 | 48.6% | 8.3% | 1.16 | -6.3% | 244 | 1.30 | 27.3% | 350.0 | 2/6 | 1.00 | 0.98 | 0.18 | 5 | 32.8% | 0.33 | 0.34 | 43.0% | 40.2% | 36.2% | 43.0%/37.2% | 9.1 (interpolated) | pass | 0.786 (unverified) | 0.71 |
| 220 | `cfg_c095` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=40, dn_trend=off, dn_exit=mid, stop=none | 455/583/0 | 1038 | 61.7% | 10.1% | 0.99 | -7.9% | 326 | 1.21 | 45.3% | 523.8 | 5/5 | 1.00 | 0.85 | 0.14 | 5 | 23.8% | 0.61 | 0.35 | 53.9% | 49.2% | 43.2% | 57.6%/46.5% | 7.2 (interpolated) | pass | 0.657 (unverified) | 0.56 |
| 221 | `cfg_c2c9` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=60, dn_length=80, dn_trend=off, dn_exit=mid, stop=2.5 | 574/539/530 | 1643 | 67.5% | 10.9% | 1.00 | -8.6% | 193 | 1.18 | 44.9% | 830.4 | 5/5 | 1.00 | 1.00 | 0.01 | 5 | 40.7% | 0.40 | 0.36 | 58.9% | 46.8% | 76.1% | 63.5%/53.8% | 5.2 (interpolated) | pass | 0.669 (unverified) | 0.24 |
| 222 | `cfg_07a8` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=40, dn_trend=off, dn_exit=mid, stop=1.5 | 609/356/1085 | 2050 | 60.1% | 9.9% | 1.05 | -8.7% | 404 | 1.17 | 38.8% | 1039.3 | 5/5 | 1.00 | 1.17 | -0.11 | 4 | 31.1% | 0.48 | 0.37 | 47.7% | 39.4% | 34.8% | 56.5%/43.4% | 4.3 (interpolated) | pass | 0.712 (unverified) | 0.10 |
| 223 | `cfg_b10e` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=60, dn_trend=off, dn_exit=orig, stop=none | 1269/506/0 | 1775 | 81.7% | 12.7% | 1.03 | -11.5% | 365 | 1.16 | 52.5% | 898.9 | 5/5 | 1.00 | 1.02 | 0.01 | 5 | 52.9% | 0.35 | 0.35 | 74.1% | 59.9% | 83.7% | 78.9%/66.9% | 5.9 (interpolated) | pass | 0.691 (unverified) | -0.56 |
| 224 | `cfg_c048` | timeframe=5min, legs=twoway, tw_direction=long, rsi_filter=tl, ce_mult=2.0, tw_cutoff=60, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 71/9/114 | 194 | 14.3% | 2.7% | 0.97 | -4.1% | 246 | 1.58 | 3.6% | 96.2 | 3/5 | 1.00 | 1.03 | -0.07 | 4 | 9.2% | 0.35 | 0.63 | 13.6% | 12.9% | 9.2% | 13.0%/10.1% | 11.2 (interpolated) | pass | 0.659 (unverified) | 0.03 |
| 225 | `cfg_7dfa` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=orig, stop=2.5 | 147/450/276 | 873 | 48.7% | 8.3% | 1.02 | -6.4% | 220 | 1.23 | 32.7% | 442.1 | 6/6 | 1.00 | 0.99 | 0.04 | 5 | 27.9% | 0.43 | 0.33 | 46.2% | 41.9% | 44.0% | 48.1%/40.0% | 7.6 (interpolated) | pass | 0.684 (unverified) | 0.70 |
| 226 | `cfg_d87c` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=4.0, tw_cutoff=60, dn_length=40, dn_trend=on, dn_exit=mid, stop=none | 292/419/0 | 711 | 43.4% | 7.5% | 1.02 | -7.1% | 269 | 1.26 | 28.4% | 359.1 | 4/4 | 1.00 | 1.03 | -0.01 | 5 | 28.8% | 0.34 | 0.37 | 41.4% | 37.6% | 35.9% | 41.7%/35.9% | 8.3 (interpolated) | pass | 0.683 (unverified) | 0.67 |
| 227 | `cfg_1b27` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=60, dn_trend=off, dn_exit=mid, stop=2.5 | 204/526/315 | 1045 | 61.6% | 10.1% | 1.06 | -12.4% | 472 | 1.22 | 39.3% | 532.7 | 7/7 | 1.00 | 1.04 | 0.03 | 5 | 37.0% | 0.40 | 0.35 | 50.8% | 43.6% | 48.8% | 57.0%/44.9% | 7.1 (interpolated) | pass | 0.719 (unverified) | 0.50 |
| 228 | `cfg_5024` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=80, dn_trend=off, dn_exit=mid, stop=2.5 | 187/505/312 | 1004 | 56.9% | 9.4% | 1.04 | -14.3% | 509 | 1.23 | 38.1% | 503.0 | 6/6 | 1.00 | 1.04 | -0.00 | 5 | 22.0% | 0.61 | 0.35 | 50.9% | 45.8% | 45.8% | 53.6%/44.4% | 7.2 (interpolated) | pass | 0.695 (unverified) | 0.65 |
| 229 | `cfg_2c38` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=80, dn_trend=off, dn_exit=mid, stop=none | 337/528/0 | 865 | 58.5% | 9.7% | 1.06 | -6.8% | 283 | 1.27 | 39.6% | 432.1 | 5/5 | 1.00 | 0.98 | 0.08 | 5 | 17.7% | 0.70 | 0.28 | 52.7% | 45.0% | 50.4% | 57.2%/44.4% | 8.4 (interpolated) | pass | 0.712 (unverified) | 0.26 |
| 230 | `cfg_881d` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=none | 271/479/0 | 750 | 54.5% | 9.1% | 1.06 | -5.9% | 203 | 1.27 | 35.4% | 377.9 | 5/5 | 1.00 | 0.99 | 0.08 | 5 | 26.1% | 0.52 | 0.28 | 52.9% | 49.1% | 51.8% | 52.4%/44.2% | 9.0 (interpolated) | pass | 0.713 (unverified) | 0.32 |
| 231 | `cfg_3792` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=60, dn_trend=off, dn_exit=mid, stop=none | 1236/525/0 | 1761 | 80.4% | 12.5% | 1.02 | -12.3% | 365 | 1.16 | 52.7% | 891.4 | 5/5 | 1.00 | 1.03 | -0.01 | 5 | 51.0% | 0.37 | 0.36 | 72.1% | 59.0% | 87.5% | 78.5%/60.3% | 5.9 (interpolated) | pass | 0.682 (unverified) | -0.52 |
| 232 | `cfg_1acf` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=80, dn_trend=off, dn_exit=orig, stop=2.5 | 176/471/334 | 981 | 55.6% | 9.3% | 1.02 | -11.5% | 447 | 1.23 | 36.8% | 494.3 | 5/5 | 1.00 | 0.95 | 0.07 | 5 | 21.5% | 0.61 | 0.35 | 50.3% | 45.8% | 47.8% | 51.1%/39.8% | 7.1 (interpolated) | pass | 0.683 (unverified) | 0.22 |
| 233 | `cfg_375c` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=orig, stop=none | 328/435/0 | 763 | 48.5% | 8.2% | 1.01 | -7.9% | 280 | 1.25 | 31.8% | 386.7 | 5/5 | 1.00 | 0.98 | 0.03 | 5 | 28.1% | 0.42 | 0.38 | 45.2% | 41.2% | 37.4% | 45.9%/37.5% | 8.5 (interpolated) | pass | 0.674 (unverified) | 0.99 |
| 234 | `cfg_d844` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=none | 1066/544/0 | 1610 | 80.7% | 12.6% | 1.06 | -12.3% | 343 | 1.17 | 53.0% | 814.1 | 5/5 | 1.00 | 1.20 | -0.15 | 5 | 49.5% | 0.39 | 0.32 | 73.4% | 60.6% | 72.8% | 77.7%/60.9% | 6.0 (interpolated) | pass | 0.713 (unverified) | -0.09 |
| 235 | `cfg_cb48` | timeframe=15min, legs=twoway, tw_direction=long, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 11/66/95 | 172 | 20.3% | 3.8% | 1.07 | -3.4% | 268 | 1.69 | 6.2% | 86.5 | 4/6 | 1.00 | 0.89 | 0.18 | 4 | 12.4% | 0.39 | 0.58 | 19.5% | 19.1% | 8.1% | 18.3%/14.9% | 16.1 (interpolated) | pass | 0.766 (unverified) | 0.41 |
| 236 | `cfg_a297` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=orig, stop=none | 1096/527/0 | 1623 | 79.4% | 12.4% | 1.04 | -12.5% | 342 | 1.17 | 52.8% | 820.0 | 5/5 | 1.00 | 1.14 | -0.09 | 5 | 48.1% | 0.39 | 0.32 | 69.7% | 59.7% | 74.8% | 78.0%/66.6% | 5.9 (interpolated) | pass | 0.702 (unverified) | -0.11 |
| 237 | `cfg_e60f` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=40, dn_trend=off, dn_exit=orig, stop=1.5 | 632/347/1076 | 2055 | 57.8% | 9.6% | 1.02 | -8.8% | 404 | 1.17 | 38.7% | 1042.3 | 5/5 | 1.00 | 1.15 | -0.13 | 4 | 29.2% | 0.49 | 0.39 | 46.7% | 37.8% | 33.2% | 54.0%/43.7% | 4.1 (interpolated) | pass | 0.684 (unverified) | 0.12 |
| 238 | `cfg_703c` | timeframe=5min, legs=twoway, tw_direction=long, rsi_filter=off, ce_mult=3.0, tw_cutoff=60, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 116/45/253 | 414 | 25.4% | 4.6% | 1.02 | -6.8% | 312 | 1.38 | 9.0% | 210.2 | 4/6 | 1.00 | 0.87 | 0.15 | 4 | 16.0% | 0.36 | 0.52 | 23.4% | 21.5% | 9.8% | 22.7%/18.5% | 8.5 (interpolated) | pass | 0.701 (unverified) | 0.29 |
| 239 | `cfg_4821` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=60, dn_length=60, dn_trend=off, dn_exit=mid, stop=2.5 | 691/479/527 | 1697 | 67.6% | 10.9% | 1.00 | -8.8% | 196 | 1.17 | 45.1% | 857.2 | 6/6 | 1.00 | 0.98 | 0.01 | 5 | 41.1% | 0.39 | 0.36 | 59.2% | 50.4% | 80.5% | 62.5%/51.9% | 5.1 (interpolated) | pass | 0.664 (unverified) | 0.08 |
| 240 | `cfg_5b28` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=60, dn_length=80, dn_trend=off, dn_exit=mid, stop=none | 1244/534/0 | 1778 | 80.9% | 12.6% | 1.09 | -10.2% | 269 | 1.18 | 49.3% | 895.1 | 5/5 | 1.00 | 1.04 | 0.05 | 5 | 45.5% | 0.44 | 0.34 | 63.2% | 55.3% | 58.0% | 74.6%/58.2% | 5.3 (interpolated) | pass | 0.738 (unverified) | -0.22 |
| 241 | `cfg_5720` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=60, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 262/59/545 | 866 | 42.0% | 7.3% | 1.06 | -5.9% | 287 | 1.28 | 15.0% | 440.6 | 4/6 | 1.00 | 0.91 | 0.15 | 5 | 22.3% | 0.47 | 0.45 | 35.5% | 31.3% | 8.1% | 37.3%/27.9% | 6.5 (interpolated) | pass | 0.731 (unverified) | -0.17 |
| 242 | `cfg_601c` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=40, dn_trend=off, dn_exit=orig, stop=1.5 | 627/384/1254 | 2265 | 66.4% | 10.7% | 1.03 | -14.0% | 512 | 1.16 | 43.3% | 1142.9 | 4/4 | 1.00 | 0.90 | 0.12 | 4 | 26.8% | 0.60 | 0.35 | 55.9% | 46.9% | 38.7% | 64.7%/54.3% | 4.3 (interpolated) | pass | 0.689 (unverified) | -0.09 |
| 243 | `cfg_e7ce` | timeframe=5min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=40, dn_trend=off, dn_exit=mid, stop=1.5 | 535/349/936 | 1820 | 51.2% | 8.6% | 1.01 | -8.5% | 248 | 1.17 | 35.7% | 924.0 | 6/6 | 1.00 | 0.99 | 0.02 | 5 | 35.4% | 0.31 | 0.42 | 38.6% | 32.6% | 37.6% | 47.6%/38.1% | 4.1 (interpolated) | pass | 0.677 (unverified) | 0.00 |
| 244 | `cfg_c9a6` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=none | 259/452/0 | 711 | 51.9% | 8.7% | 1.06 | -5.7% | 100 | 1.27 | 33.0% | 359.4 | 4/4 | 1.00 | 0.92 | 0.14 | 5 | 29.8% | 0.43 | 0.30 | 48.8% | 46.3% | 50.0% | 49.3%/42.6% | 9.3 (interpolated) | pass | 0.712 (unverified) | 0.08 |
| 245 | `cfg_6a51` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=60, dn_length=60, dn_trend=off, dn_exit=orig, stop=none | 1384/465/0 | 1849 | 78.0% | 12.2% | 1.05 | -10.1% | 365 | 1.17 | 49.1% | 934.4 | 6/6 | 1.00 | 1.02 | 0.03 | 5 | 42.3% | 0.46 | 0.35 | 60.2% | 50.4% | 56.3% | 68.6%/54.3% | 5.1 (interpolated) | pass | 0.708 (unverified) | -0.49 |
| 246 | `cfg_2dfe` | timeframe=15min, legs=twoway, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=none | 92/165/0 | 257 | 32.0% | 5.7% | 1.03 | -6.3% | 310 | 1.45 | 15.0% | 128.5 | 4/6 | 1.00 | 0.91 | 0.11 | 5 | 19.0% | 0.41 | 0.44 | 29.5% | 27.6% | 25.7% | 28.4%/20.5% | 14.8 (interpolated) | pass | 0.692 (unverified) | 0.85 |
| 247 | `cfg_58ef` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=none | 252/436/0 | 688 | 48.7% | 8.3% | 1.02 | -6.9% | 279 | 1.26 | 32.5% | 348.6 | 5/5 | 1.00 | 0.92 | 0.09 | 5 | 28.2% | 0.42 | 0.35 | 44.4% | 41.3% | 39.7% | 47.3%/40.1% | 9.0 (interpolated) | pass | 0.680 (unverified) | 0.68 |
| 248 | `cfg_12d9` | timeframe=5min, legs=twoway, tw_direction=long, rsi_filter=off, ce_mult=3.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 164/85/336 | 585 | 32.7% | 5.8% | 1.08 | -6.1% | 293 | 1.32 | 14.1% | 296.8 | 5/7 | 1.00 | 0.86 | 0.21 | 5 | 20.3% | 0.35 | 0.42 | 30.7% | 27.6% | 19.4% | 29.5%/25.2% | 7.9 (interpolated) | pass | 0.742 (unverified) | -0.14 |
| 249 | `cfg_f627` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=60, dn_length=40, dn_trend=on, dn_exit=mid, stop=2.5 | 192/465/309 | 966 | 52.5% | 8.8% | 0.99 | -9.9% | 506 | 1.21 | 35.8% | 486.8 | 6/6 | 1.00 | 0.97 | 0.03 | 4 | 24.9% | 0.53 | 0.39 | 44.8% | 41.8% | 45.6% | 49.7%/41.5% | 7.2 (interpolated) | pass | 0.663 (unverified) | 0.53 |
| 250 | `cfg_d47c` | timeframe=5min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=40, dn_trend=off, dn_exit=mid, stop=1.5 | 537/349/938 | 1824 | 50.9% | 8.6% | 1.00 | -8.8% | 248 | 1.17 | 35.8% | 928.2 | 5/5 | 1.00 | 0.99 | 0.01 | 5 | 35.4% | 0.30 | 0.43 | 38.4% | 31.3% | 35.1% | 46.8%/37.1% | 4.0 (interpolated) | pass | 0.670 (unverified) | 0.00 |
| 251 | `cfg_e82a` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=180, dn_length=60, dn_trend=off, dn_exit=orig, stop=none | 1430/445/0 | 1875 | 67.3% | 10.9% | 0.99 | -7.6% | 329 | 1.16 | 46.0% | 950.3 | 5/5 | 1.00 | 1.01 | -0.02 | 5 | 36.8% | 0.45 | 0.37 | 56.8% | 45.9% | 66.4% | 65.7%/55.0% | 4.7 (interpolated) | pass | 0.660 (unverified) | 0.04 |
| 252 | `cfg_4a9e` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=60, dn_length=40, dn_trend=on, dn_exit=orig, stop=2.5 | 200/461/309 | 970 | 49.6% | 8.4% | 0.95 | -9.9% | 508 | 1.20 | 35.7% | 489.2 | 6/6 | 1.00 | 0.93 | 0.02 | 4 | 23.1% | 0.53 | 0.40 | 43.2% | 39.3% | 45.1% | 44.8%/38.1% | 6.9 (interpolated) | pass | 0.623 (unverified) | 0.52 |
| 253 | `cfg_a951` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=120, dn_length=60, dn_trend=off, dn_exit=orig, stop=none | 1352/442/0 | 1794 | 67.7% | 10.9% | 1.01 | -8.3% | 132 | 1.17 | 44.7% | 904.4 | 6/6 | 1.00 | 0.92 | 0.09 | 5 | 43.7% | 0.35 | 0.35 | 56.2% | 46.4% | 64.1% | 64.0%/53.5% | 4.8 (interpolated) | pass | 0.678 (unverified) | 0.00 |
| 254 | `cfg_1394` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=mid, stop=2.5 | 380/452/277 | 1109 | 56.3% | 9.4% | 1.01 | -8.6% | 376 | 1.19 | 38.9% | 563.3 | 6/6 | 1.00 | 0.90 | 0.11 | 5 | 31.3% | 0.44 | 0.38 | 49.8% | 45.5% | 42.1% | 51.4%/42.0% | 6.6 (interpolated) | pass | 0.677 (unverified) | 0.72 |
| 255 | `cfg_5851` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=mid, stop=2.5 | 230/511/339 | 1080 | 56.6% | 9.4% | 1.00 | -14.4% | 517 | 1.19 | 41.0% | 543.9 | 7/7 | 1.00 | 0.99 | 0.01 | 4 | 26.2% | 0.54 | 0.36 | 52.7% | 45.4% | 44.5% | 54.2%/46.1% | 6.8 (interpolated) | pass | 0.667 (unverified) | 0.49 |
| 256 | `cfg_5b75` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=40, dn_trend=off, dn_exit=orig, stop=none | 465/578/0 | 1043 | 58.1% | 9.6% | 0.94 | -8.6% | 367 | 1.20 | 45.1% | 526.9 | 5/5 | 1.00 | 0.82 | 0.12 | 5 | 21.3% | 0.63 | 0.37 | 50.0% | 45.5% | 43.5% | 53.1%/41.0% | 7.0 (interpolated) | pass | 0.615 (unverified) | 0.59 |
| 257 | `cfg_b2a0` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=60, dn_length=80, dn_trend=off, dn_exit=mid, stop=2.5 | 945/503/530 | 1978 | 64.1% | 10.4% | 0.98 | -10.7% | 219 | 1.15 | 44.7% | 993.9 | 5/5 | 1.00 | 1.04 | -0.06 | 5 | 42.2% | 0.34 | 0.36 | 57.5% | 49.5% | 59.3% | 63.6%/56.5% | 4.7 (interpolated) | pass | 0.648 (unverified) | -0.37 |
| 258 | `cfg_b45b` | timeframe=15min, legs=twoway, tw_direction=long, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 4/48/72 | 124 | 16.1% | 3.0% | 1.01 | -3.1% | 257 | 1.78 | 4.6% | 61.9 | 4/6 | 1.00 | 0.80 | 0.21 | 4 | 8.5% | 0.47 | 0.65 | 15.3% | 14.9% | 8.4% | 14.8%/11.7% | 16.3 (interpolated) | pass | 0.707 (unverified) | 0.43 |
| 259 | `cfg_3c30` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 141/106/560 | 807 | 45.0% | 7.7% | 1.04 | -5.1% | 301 | 1.30 | 16.8% | 408.3 | 3/5 | 1.00 | 0.84 | 0.21 | 3 | 16.8% | 0.63 | 0.44 | 40.8% | 37.5% | 17.7% | 40.9%/31.8% | 7.4 (interpolated) | pass | 0.719 (unverified) | -0.19 |
| 260 | `cfg_1912` | timeframe=5min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=3.0, tw_cutoff=180, dn_length=60, dn_trend=off, dn_exit=mid, stop=2.5 | 698/444/426 | 1568 | 58.5% | 9.7% | 0.98 | -10.1% | 253 | 1.17 | 41.1% | 789.8 | 7/7 | 1.00 | 0.96 | 0.03 | 5 | 42.4% | 0.28 | 0.40 | 50.3% | 39.3% | 59.7% | 55.9%/48.2% | 5.1 (interpolated) | pass | 0.655 (unverified) | 0.07 |
| 261 | `cfg_d30b` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=120, dn_length=40, dn_trend=off, dn_exit=mid, stop=2.5 | 416/489/291 | 1196 | 53.4% | 8.9% | 0.94 | -9.8% | 505 | 1.17 | 41.9% | 606.4 | 6/6 | 1.00 | 0.89 | 0.06 | 5 | 31.7% | 0.41 | 0.40 | 46.7% | 38.4% | 36.5% | 50.8%/40.7% | 6.1 (interpolated) | pass | 0.618 (unverified) | 0.62 |
| 262 | `cfg_d777` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=2.5 | 722/186/457 | 1365 | 52.0% | 8.7% | 0.92 | -10.9% | 359 | 1.17 | 35.2% | 686.3 | 5/7 | 1.00 | 0.91 | 0.01 | 5 | 20.2% | 0.61 | 0.39 | 45.0% | 40.9% | 31.1% | 47.8%/38.3% | 5.5 (interpolated) | pass | 0.597 (unverified) | -0.25 |
| 263 | `cfg_0b14` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=120, dn_length=40, dn_trend=on, dn_exit=orig, stop=2.5 | 237/507/340 | 1084 | 55.5% | 9.2% | 0.98 | -14.4% | 515 | 1.19 | 40.9% | 545.8 | 7/7 | 1.00 | 0.94 | 0.04 | 4 | 25.0% | 0.55 | 0.37 | 50.3% | 44.3% | 41.6% | 52.1%/40.6% | 6.6 (interpolated) | pass | 0.652 (unverified) | 0.48 |
| 264 | `cfg_a5f2` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=120, dn_length=60, dn_trend=off, dn_exit=orig, stop=none | 1528/476/0 | 2004 | 76.2% | 12.0% | 1.01 | -11.2% | 342 | 1.15 | 53.2% | 1019.0 | 7/7 | 1.00 | 0.95 | 0.06 | 5 | 36.0% | 0.53 | 0.33 | 58.0% | 48.7% | 53.8% | 71.6%/55.1% | 4.8 (interpolated) | pass | 0.671 (unverified) | -0.35 |
| 265 | `cfg_99d8` | timeframe=5min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=3.0, tw_cutoff=60, dn_length=80, dn_trend=off, dn_exit=mid, stop=2.5 | 554/503/431 | 1488 | 56.7% | 9.4% | 0.98 | -8.8% | 204 | 1.18 | 40.1% | 747.9 | 6/6 | 1.00 | 0.95 | 0.03 | 5 | 38.2% | 0.30 | 0.39 | 49.9% | 40.0% | 54.0% | 55.8%/48.6% | 5.2 (interpolated) | pass | 0.653 (unverified) | 0.09 |
| 266 | `cfg_cef8` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=2.5 | 614/132/406 | 1152 | 50.4% | 8.5% | 0.96 | -8.1% | 349 | 1.19 | 29.1% | 584.3 | 6/8 | 1.00 | 0.90 | 0.05 | 5 | 25.2% | 0.50 | 0.41 | 46.5% | 38.7% | 31.1% | 47.1%/38.2% | 5.9 (interpolated) | pass | 0.632 (unverified) | -0.25 |
| 267 | `cfg_613c` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 582/42/672 | 1296 | 41.7% | 7.2% | 0.99 | -8.4% | 434 | 1.20 | 19.0% | 657.8 | 4/6 | 1.00 | 0.92 | 0.07 | 5 | 26.3% | 0.37 | 0.42 | 31.9% | 24.9% | 21.0% | 35.4%/24.0% | 4.6 (interpolated) | pass | 0.661 (unverified) | -0.50 |
| 268 | `cfg_a21d` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=4.0, tw_cutoff=60, dn_length=80, dn_trend=off, dn_exit=mid, stop=none | 288/464/0 | 752 | 42.4% | 7.3% | 0.93 | -5.9% | 281 | 1.25 | 32.9% | 374.0 | 4/4 | 1.00 | 0.90 | 0.03 | 4 | 14.9% | 0.65 | 0.33 | 39.6% | 31.8% | 36.9% | 42.6%/35.0% | 7.8 (interpolated) | pass | 0.605 (unverified) | 0.24 |
| 269 | `cfg_6bf0` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=60, dn_length=80, dn_trend=off, dn_exit=orig, stop=2.5 | 994/482/522 | 1998 | 61.1% | 10.0% | 0.94 | -10.8% | 220 | 1.15 | 44.4% | 1006.1 | 5/5 | 1.00 | 0.99 | -0.05 | 5 | 40.8% | 0.33 | 0.38 | 56.1% | 45.8% | 57.7% | 60.4%/52.9% | 4.6 (interpolated) | pass | 0.619 (unverified) | -0.43 |
| 270 | `cfg_b252` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=120, dn_length=60, dn_trend=off, dn_exit=mid, stop=none | 1494/496/0 | 1990 | 75.0% | 11.9% | 0.99 | -11.7% | 342 | 1.15 | 53.4% | 1013.0 | 7/7 | 1.00 | 0.95 | 0.05 | 5 | 35.1% | 0.53 | 0.33 | 57.7% | 48.9% | 59.2% | 69.2%/54.5% | 4.9 (interpolated) | pass | 0.661 (unverified) | -0.29 |
| 271 | `cfg_6725` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=120, dn_length=60, dn_trend=off, dn_exit=orig, stop=none | 1695/439/0 | 2134 | 65.1% | 10.6% | 0.95 | -9.7% | 288 | 1.14 | 48.5% | 1080.3 | 6/6 | 1.00 | 0.92 | 0.03 | 5 | 39.6% | 0.39 | 0.35 | 55.6% | 42.5% | 67.0% | 62.1%/53.8% | 4.3 (interpolated) | pass | 0.623 (unverified) | -0.43 |
| 272 | `cfg_a338` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=120, dn_length=60, dn_trend=off, dn_exit=mid, stop=none | 380/542/0 | 922 | 50.2% | 8.5% | 0.91 | -8.5% | 283 | 1.20 | 40.2% | 461.6 | 6/6 | 1.00 | 0.99 | -0.08 | 5 | 23.9% | 0.52 | 0.35 | 44.3% | 41.2% | 45.7% | 47.7%/40.1% | 7.1 (interpolated) | pass | 0.585 (unverified) | 0.41 |
| 273 | `cfg_d771` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=120, dn_length=60, dn_trend=off, dn_exit=mid, stop=none | 1659/460/0 | 2119 | 64.8% | 10.5% | 0.95 | -9.6% | 195 | 1.14 | 48.7% | 1072.6 | 6/6 | 1.00 | 0.91 | 0.03 | 5 | 39.4% | 0.39 | 0.36 | 55.2% | 40.9% | 72.6% | 60.3%/51.5% | 4.3 (interpolated) | pass | 0.620 (unverified) | -0.32 |
| 274 | `cfg_683e` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=60, dn_length=60, dn_trend=on, dn_exit=orig, stop=2.5 | 119/71/197 | 387 | 30.5% | 5.5% | 0.92 | -4.0% | 313 | 1.34 | 11.1% | 193.9 | 4/6 | 1.00 | 1.10 | -0.18 | 5 | 18.6% | 0.33 | 0.56 | 29.0% | 25.3% | 40.1% | 26.7%/20.9% | 11.0 (interpolated) | pass | 0.605 (unverified) | 0.14 |
| 275 | `cfg_e341` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=60, dn_length=60, dn_trend=off, dn_exit=mid, stop=none | 369/516/0 | 885 | 49.1% | 8.3% | 0.92 | -8.2% | 270 | 1.21 | 38.1% | 444.9 | 5/5 | 1.00 | 1.05 | -0.13 | 5 | 28.2% | 0.43 | 0.36 | 43.7% | 39.6% | 46.4% | 50.0%/39.4% | 7.1 (interpolated) | pass | 0.596 (unverified) | 0.21 |
| 276 | `cfg_757a` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 378/108/726 | 1212 | 45.1% | 7.7% | 0.98 | -8.1% | 303 | 1.21 | 23.6% | 607.4 | 5/7 | 1.00 | 0.96 | 0.02 | 5 | 18.6% | 0.59 | 0.43 | 41.4% | 32.4% | 22.3% | 43.0%/33.1% | 5.4 (interpolated) | pass | 0.652 (unverified) | -0.40 |
| 277 | `cfg_fe58` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=80, dn_trend=off, dn_exit=mid, stop=none | 311/483/0 | 794 | 45.2% | 7.7% | 0.90 | -9.4% | 371 | 1.22 | 35.8% | 398.3 | 5/5 | 1.00 | 0.89 | 0.01 | 5 | 18.8% | 0.58 | 0.37 | 41.9% | 34.5% | 37.5% | 43.1%/34.6% | 7.7 (interpolated) | pass | 0.583 (unverified) | 0.41 |
| 278 | `cfg_1796` | timeframe=15min, legs=both, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=60, dn_trend=off, dn_exit=mid, stop=none | 337/483/0 | 820 | 49.2% | 8.3% | 0.96 | -8.8% | 291 | 1.22 | 34.8% | 416.6 | 5/5 | 1.00 | 1.02 | -0.06 | 5 | 31.4% | 0.36 | 0.39 | 42.5% | 39.0% | 38.9% | 46.7%/37.6% | 7.4 (interpolated) | pass | 0.632 (unverified) | 0.40 |
| 279 | `cfg_75a2` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=60, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 175/10/256 | 441 | 20.3% | 3.8% | 0.89 | -8.4% | 270 | 1.33 | 5.9% | 218.3 | 3/5 | 1.00 | 1.14 | -0.25 | 5 | 15.0% | 0.26 | 0.61 | 18.4% | 16.6% | 10.4% | 18.2%/13.5% | 7.2 (interpolated) | pass | 0.578 (unverified) | 0.03 |
| 280 | `cfg_b5c6` | timeframe=15min, legs=twoway, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 7/96/163 | 266 | 25.9% | 4.7% | 1.03 | -5.3% | 356 | 1.48 | 9.4% | 132.4 | 4/6 | 1.00 | 0.90 | 0.13 | 5 | 13.1% | 0.49 | 0.52 | 24.1% | 23.0% | 9.7% | 23.1%/17.4% | 13.1 (interpolated) | pass | 0.705 (unverified) | 0.80 |
| 281 | `cfg_ad8d` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=none | 1092/188/0 | 1280 | 51.1% | 8.6% | 0.89 | -11.6% | 363 | 1.16 | 35.8% | 644.7 | 4/6 | 1.00 | 0.88 | 0.01 | 4 | 19.6% | 0.62 | 0.40 | 46.6% | 41.7% | 27.9% | 47.3%/38.3% | 5.7 (interpolated) | pass | 0.575 (unverified) | -0.44 |
| 282 | `cfg_7395` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=60, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 372/17/524 | 913 | 28.2% | 5.1% | 0.85 | -12.0% | 312 | 1.20 | 11.9% | 465.0 | 3/5 | 1.00 | 0.99 | -0.14 | 5 | 16.1% | 0.37 | 0.54 | 23.5% | 20.7% | 10.5% | 25.5%/20.0% | 5.0 (interpolated) | pass | 0.535 (unverified) | -0.56 |
| 283 | `cfg_867a` | timeframe=15min, legs=twoway, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 7/121/196 | 324 | 26.8% | 4.9% | 0.99 | -4.5% | 213 | 1.40 | 11.4% | 161.8 | 3/5 | 1.00 | 0.97 | 0.02 | 5 | 15.3% | 0.43 | 0.51 | 25.4% | 23.4% | 10.3% | 25.1%/19.6% | 11.4 (interpolated) | pass | 0.669 (unverified) | 0.56 |
| 284 | `cfg_0893` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=60, dn_length=40, dn_trend=off, dn_exit=mid, stop=2.5 | 326/467/292 | 1085 | 44.9% | 7.7% | 0.86 | -10.6% | 511 | 1.17 | 37.9% | 546.4 | 5/5 | 1.00 | 0.94 | -0.08 | 4 | 24.5% | 0.45 | 0.44 | 38.7% | 36.4% | 32.1% | 43.7%/34.9% | 6.1 (interpolated) | pass | 0.547 (unverified) | 0.47 |
| 285 | `cfg_2fc4` | timeframe=15min, legs=donchian, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=60, dn_trend=off, dn_exit=mid, stop=none | 316/472/0 | 788 | 36.9% | 6.5% | 0.82 | -8.5% | 313 | 1.19 | 32.4% | 394.1 | 3/7 | 1.00 | 1.15 | -0.33 | 5 | 24.6% | 0.33 | 0.46 | 33.7% | 29.2% | 30.8% | 36.9%/29.6% | 6.5 (interpolated) | pass | 0.505 (unverified) | 0.40 |
| 286 | `cfg_e5f1` | timeframe=5min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=60, dn_trend=off, dn_exit=mid, stop=none | 989/463/0 | 1452 | 54.9% | 9.2% | 0.92 | -10.8% | 376 | 1.17 | 41.2% | 731.8 | 6/6 | 1.00 | 0.83 | 0.09 | 5 | 35.3% | 0.32 | 0.43 | 45.5% | 36.0% | 53.2% | 52.8%/45.0% | 5.0 (interpolated) | pass | 0.598 (unverified) | -0.01 |
| 287 | `cfg_cabe` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=2.5 | 1166/67/269 | 1502 | 45.6% | 7.8% | 0.93 | -10.7% | 417 | 1.17 | 26.9% | 752.5 | 4/6 | 1.00 | 0.90 | 0.03 | 4 | 21.2% | 0.54 | 0.41 | 33.2% | 27.2% | 36.8% | 39.6%/27.9% | 4.3 (interpolated) | pass | 0.613 (unverified) | -0.43 |
| 288 | `cfg_f5ec` | timeframe=5min, legs=both, tw_direction=long, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=60, dn_trend=off, dn_exit=orig, stop=none | 1025/441/0 | 1466 | 55.0% | 9.2% | 0.92 | -10.8% | 376 | 1.17 | 40.8% | 737.8 | 6/6 | 1.00 | 0.83 | 0.09 | 5 | 36.2% | 0.31 | 0.43 | 45.6% | 36.0% | 53.7% | 53.2%/45.5% | 4.9 (interpolated) | pass | 0.602 (unverified) | -0.01 |
| 289 | `cfg_3b03` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 738/62/772 | 1572 | 42.8% | 7.4% | 0.95 | -9.8% | 420 | 1.17 | 23.9% | 793.0 | 3/5 | 1.00 | 0.93 | 0.01 | 5 | 23.6% | 0.45 | 0.42 | 32.3% | 25.1% | 22.1% | 37.2%/24.8% | 4.1 (interpolated) | pass | 0.623 (unverified) | -0.44 |
| 290 | `cfg_c12d` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 450/148/849 | 1447 | 44.7% | 7.7% | 0.91 | -8.0% | 458 | 1.17 | 28.8% | 726.9 | 4/6 | 1.00 | 0.93 | -0.03 | 5 | 15.9% | 0.64 | 0.43 | 33.4% | 26.1% | 18.3% | 42.6%/30.5% | 4.3 (interpolated) | pass | 0.588 (unverified) | -0.27 |
| 291 | `cfg_d0a4` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=60, dn_length=40, dn_trend=off, dn_exit=mid, stop=none | 491/527/0 | 1018 | 53.2% | 8.9% | 0.92 | -10.5% | 501 | 1.19 | 41.3% | 514.6 | 5/5 | 1.00 | 0.85 | 0.06 | 5 | 26.8% | 0.50 | 0.42 | 49.2% | 43.8% | 46.8% | 50.8%/42.0% | 6.9 (interpolated) | pass | 0.595 (unverified) | 0.38 |
| 292 | `cfg_24ec` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=40, dn_trend=off, dn_exit=mid, stop=none | 474/549/0 | 1023 | 54.0% | 9.0% | 0.92 | -16.2% | 499 | 1.19 | 41.7% | 517.1 | 5/5 | 1.00 | 1.00 | -0.08 | 5 | 23.5% | 0.56 | 0.40 | 49.6% | 41.9% | 47.0% | 54.2%/43.0% | 7.0 (interpolated) | pass | 0.593 (unverified) | 0.37 |
| 293 | `cfg_0594` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=60, dn_length=60, dn_trend=off, dn_exit=mid, stop=2.5 | 300/471/306 | 1077 | 46.0% | 7.9% | 0.88 | -10.5% | 511 | 1.17 | 37.8% | 544.7 | 6/6 | 1.00 | 0.91 | -0.03 | 4 | 24.2% | 0.47 | 0.41 | 42.6% | 37.1% | 38.5% | 44.2%/36.4% | 6.1 (interpolated) | pass | 0.562 (unverified) | 0.30 |
| 294 | `cfg_e861` | timeframe=15min, legs=twoway, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=2.5 | 22/133/107 | 262 | 26.0% | 4.7% | 0.93 | -7.5% | 394 | 1.40 | 12.4% | 130.5 | 5/7 | 1.00 | 0.97 | -0.04 | 4 | 11.8% | 0.54 | 0.51 | 25.1% | 23.6% | 13.5% | 24.3%/19.3% | 13.9 (interpolated) | pass | 0.611 (unverified) | 0.49 |
| 295 | `cfg_2d42` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=60, dn_length=40, dn_trend=on, dn_exit=mid, stop=none | 439/484/0 | 923 | 52.5% | 8.8% | 0.94 | -9.1% | 512 | 1.20 | 37.7% | 468.8 | 5/5 | 1.00 | 0.89 | 0.04 | 4 | 28.2% | 0.46 | 0.42 | 49.2% | 45.4% | 49.7% | 52.0%/40.3% | 7.9 (interpolated) | pass | 0.612 (unverified) | 0.44 |
| 296 | `cfg_b4b2` | timeframe=15min, legs=twoway, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=none | 102/210/0 | 312 | 32.0% | 5.7% | 0.96 | -7.5% | 324 | 1.37 | 17.6% | 155.7 | 3/5 | 1.00 | 0.97 | -0.01 | 5 | 18.4% | 0.42 | 0.42 | 30.2% | 28.5% | 29.1% | 28.6%/20.3% | 13.5 (interpolated) | pass | 0.638 (unverified) | 0.55 |
| 297 | `cfg_2c4f` | timeframe=15min, legs=twoway, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=60, dn_trend=on, dn_exit=orig, stop=none | 72/115/0 | 187 | 21.9% | 4.1% | 0.90 | -4.2% | 273 | 1.44 | 11.2% | 93.2 | 3/5 | 1.00 | 0.85 | 0.05 | 5 | 15.5% | 0.27 | 0.55 | 21.2% | 20.8% | 18.3% | 19.9%/15.4% | 15.5 (interpolated) | pass | 0.582 (unverified) | 0.38 |
| 298 | `cfg_7456` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 206/174/748 | 1128 | 40.0% | 7.0% | 0.84 | -11.0% | 842 | 1.19 | 25.5% | 563.3 | 4/6 | 1.00 | 0.87 | -0.04 | 3 | 8.4% | 0.79 | 0.49 | 30.6% | 25.7% | 21.8% | 35.4%/26.5% | 5.1 (interpolated) | pass | 0.524 (unverified) | -0.41 |
| 299 | `cfg_f4c7` | timeframe=5min, legs=twoway, tw_direction=long, rsi_filter=off, ce_mult=2.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 256/38/326 | 620 | 28.3% | 5.1% | 1.00 | -7.2% | 396 | 1.29 | 12.2% | 314.2 | 4/6 | 1.00 | 0.87 | 0.12 | 5 | 19.5% | 0.30 | 0.45 | 25.4% | 22.5% | 17.5% | 23.4%/19.0% | 6.4 (interpolated) | pass | 0.674 (unverified) | 0.01 |
| 300 | `cfg_266a` | timeframe=5min, legs=twoway, tw_direction=long, rsi_filter=off, ce_mult=2.0, tw_cutoff=60, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 161/16/258 | 435 | 21.8% | 4.0% | 0.93 | -7.0% | 331 | 1.32 | 7.8% | 221.2 | 3/5 | 1.00 | 1.00 | -0.07 | 4 | 14.3% | 0.32 | 0.55 | 19.8% | 17.8% | 8.7% | 19.6%/14.2% | 7.2 (interpolated) | pass | 0.616 (unverified) | 0.08 |
| 301 | `cfg_b8bd` | timeframe=15min, legs=twoway, tw_direction=long, rsi_filter=off, ce_mult=3.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=2.5 | 62/175/123 | 360 | 28.6% | 5.2% | 0.89 | -6.5% | 416 | 1.32 | 16.0% | 180.9 | 5/7 | 1.00 | 0.79 | 0.10 | 4 | 13.5% | 0.53 | 0.53 | 26.2% | 23.6% | 11.9% | 25.0%/19.4% | 10.7 (interpolated) | pass | 0.573 (unverified) | 0.41 |
| 302 | `cfg_5654` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=none | 940/131/0 | 1071 | 49.8% | 8.4% | 0.94 | -8.6% | 366 | 1.18 | 29.5% | 542.4 | 5/7 | 1.00 | 0.81 | 0.12 | 4 | 24.1% | 0.52 | 0.42 | 45.4% | 40.5% | 27.5% | 46.1%/36.2% | 6.4 (interpolated) | pass | 0.615 (unverified) | -0.56 |
| 303 | `cfg_4d12` | timeframe=15min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=40, dn_trend=on, dn_exit=mid, stop=none | 416/506/0 | 922 | 46.6% | 8.0% | 0.87 | -14.7% | 506 | 1.19 | 37.6% | 462.6 | 5/5 | 1.00 | 0.94 | -0.07 | 5 | 21.9% | 0.53 | 0.42 | 44.8% | 39.2% | 44.5% | 46.8%/37.2% | 7.2 (interpolated) | pass | 0.548 (unverified) | 0.30 |
| 304 | `cfg_25db` | timeframe=5min, legs=twoway, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 63/64/258 | 385 | 19.6% | 3.6% | 0.82 | -5.5% | 292 | 1.31 | 9.4% | 192.7 | 3/5 | 1.00 | 0.86 | -0.05 | 5 | 12.5% | 0.34 | 0.66 | 18.0% | 16.3% | 8.8% | 18.2%/12.4% | 7.6 (interpolated) | pass | 0.505 (unverified) | 0.13 |
| 305 | `cfg_0264` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=none | 1396/68/0 | 1464 | 40.5% | 7.0% | 0.85 | -10.8% | 420 | 1.15 | 27.3% | 730.0 | 3/5 | 1.00 | 0.89 | -0.04 | 4 | 19.6% | 0.52 | 0.44 | 33.4% | 27.5% | 33.6% | 37.3%/27.8% | 4.0 (interpolated) | pass | 0.538 (unverified) | -0.52 |
| 306 | `cfg_4054` | timeframe=15min, legs=twoway, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 6/58/124 | 188 | 17.4% | 3.3% | 0.86 | -4.3% | 295 | 1.49 | 6.2% | 93.7 | 3/5 | 1.00 | 0.85 | 0.01 | 4 | 9.4% | 0.46 | 0.68 | 16.9% | 15.5% | 9.4% | 15.5%/12.0% | 13.3 (interpolated) | pass | 0.552 (unverified) | 0.21 |
| 307 | `cfg_e9e5` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=80, dn_trend=off, dn_exit=mid, stop=none | 1214/608/0 | 1822 | 66.9% | 10.8% | 0.88 | -11.5% | 293 | 1.13 | 57.9% | 926.1 | 5/5 | 1.00 | 0.99 | -0.12 | 5 | 38.1% | 0.43 | 0.37 | 50.5% | 42.4% | 71.4% | 59.3%/46.9% | 4.7 (interpolated) | pass | 0.560 (unverified) | -0.28 |
| 308 | `cfg_4899` | timeframe=15min, legs=twoway, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=2.5 | 48/228/214 | 490 | 33.2% | 5.9% | 0.81 | -10.0% | 536 | 1.24 | 22.3% | 245.3 | 5/7 | 1.00 | 0.67 | 0.14 | 5 | 11.4% | 0.66 | 0.51 | 25.5% | 24.4% | 29.3% | 27.9%/19.0% | 8.1 (interpolated) | pass | 0.503 (unverified) | 0.35 |
| 309 | `cfg_507d` | timeframe=15min, legs=twoway, tw_direction=long, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=2.5 | 31/83/57 | 171 | 18.5% | 3.5% | 0.91 | -5.6% | 458 | 1.52 | 7.6% | 85.7 | 5/7 | 1.00 | 0.65 | 0.26 | 4 | 10.1% | 0.45 | 0.64 | 17.8% | 17.0% | 10.1% | 16.4%/12.1% | 14.0 (interpolated) | pass | 0.601 (unverified) | 0.29 |
| 310 | `cfg_1950` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=60, dn_trend=off, dn_exit=orig, stop=none | 1354/538/0 | 1892 | 64.8% | 10.5% | 0.85 | -12.5% | 364 | 1.13 | 57.5% | 961.2 | 6/6 | 1.00 | 0.91 | -0.06 | 5 | 36.3% | 0.44 | 0.38 | 51.7% | 41.0% | 64.1% | 60.9%/49.2% | 4.6 (interpolated) | pass | 0.537 (unverified) | -0.37 |
| 311 | `cfg_db73` | timeframe=15min, legs=twoway, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=60, dn_trend=on, dn_exit=orig, stop=none | 148/188/0 | 336 | 30.8% | 5.5% | 0.77 | -7.8% | 270 | 1.28 | 19.3% | 168.9 | 3/5 | 1.00 | 0.59 | 0.18 | 5 | 15.8% | 0.49 | 0.58 | 29.9% | 26.4% | 33.9% | 26.2%/17.0% | 11.7 (interpolated) | pass | 0.466 (unverified) | -0.06 |
| 312 | `cfg_6a56` | timeframe=15min, legs=twoway, tw_direction=long, rsi_filter=off, ce_mult=3.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 23/125/219 | 367 | 22.0% | 4.1% | 0.79 | -3.9% | 398 | 1.28 | 12.3% | 184.4 | 4/6 | 1.00 | 0.84 | -0.05 | 5 | 15.0% | 0.32 | 0.68 | 19.5% | 17.9% | 5.1% | 20.1%/14.2% | 8.7 (interpolated) | pass | 0.481 (unverified) | 0.64 |
| 313 | `cfg_e2f2` | timeframe=15min, legs=twoway, tw_direction=long, rsi_filter=off, ce_mult=3.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 21/94/182 | 297 | 19.9% | 3.7% | 0.79 | -6.3% | 380 | 1.33 | 9.9% | 148.6 | 5/7 | 1.00 | 0.78 | 0.00 | 4 | 11.8% | 0.38 | 0.73 | 18.9% | 17.7% | 5.3% | 18.9%/13.7% | 9.8 (interpolated) | pass | 0.475 (unverified) | 0.78 |
| 314 | `cfg_819e` | timeframe=15min, legs=twoway, tw_direction=both, rsi_filter=tl, ce_mult=4.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 13/112/213 | 338 | 23.5% | 4.3% | 0.81 | -5.5% | 430 | 1.31 | 11.0% | 168.8 | 3/5 | 1.00 | 0.74 | 0.07 | 4 | 10.0% | 0.57 | 0.64 | 22.6% | 21.1% | 25.8% | 20.1%/14.9% | 9.0 (interpolated) | pass | 0.498 (unverified) | 0.33 |
| 315 | `cfg_32b4` | timeframe=15min, legs=twoway, tw_direction=long, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=60, dn_trend=on, dn_exit=orig, stop=2.5 | 17/86/84 | 187 | 18.7% | 3.5% | 0.85 | -5.2% | 413 | 1.43 | 8.7% | 93.0 | 4/6 | 1.00 | 0.88 | -0.03 | 4 | 11.0% | 0.41 | 0.63 | 18.1% | 17.0% | 8.0% | 17.1%/12.8% | 14.2 (interpolated) | pass | 0.536 (unverified) | 0.08 |
| 316 | `cfg_8a67` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=off, ce_mult=2.0, tw_cutoff=60, dn_length=60, dn_trend=on, dn_exit=orig, stop=2.5 | 634/19/238 | 891 | 27.0% | 4.9% | 0.76 | -14.2% | 312 | 1.16 | 14.1% | 453.1 | 4/6 | 1.00 | 0.80 | -0.04 | 5 | 16.6% | 0.35 | 0.59 | 24.0% | 19.3% | 21.1% | 24.6%/18.7% | 4.7 (interpolated) | pass | 0.451 (unverified) | -0.53 |
| 317 | `cfg_d379` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=60, dn_length=60, dn_trend=on, dn_exit=orig, stop=none | 709/77/0 | 786 | 35.0% | 6.2% | 0.81 | -12.6% | 434 | 1.19 | 20.2% | 395.1 | 4/6 | 1.00 | 0.77 | 0.05 | 4 | 18.1% | 0.48 | 0.51 | 31.9% | 27.2% | 18.0% | 31.3%/23.5% | 6.3 (interpolated) | pass | 0.502 (unverified) | -0.73 |
| 318 | `cfg_4491` | timeframe=5min, legs=twoway, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=60, dn_length=60, dn_trend=on, dn_exit=orig, stop=none | 550/156/0 | 706 | 38.8% | 6.8% | 0.78 | -13.5% | 473 | 1.18 | 25.5% | 357.8 | 3/5 | 1.00 | 0.63 | 0.15 | 5 | 20.4% | 0.39 | 0.57 | 37.7% | 30.0% | 27.3% | 31.9%/23.8% | 7.3 (interpolated) | pass | 0.472 (unverified) | -1.04 |
| 319 | `cfg_26fc` | timeframe=15min, legs=twoway, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=180, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 40/115/219 | 374 | 23.2% | 4.3% | 0.77 | -6.8% | 425 | 1.29 | 11.9% | 187.6 | 4/6 | 1.00 | 0.67 | 0.10 | 4 | 11.0% | 0.53 | 0.70 | 22.1% | 21.0% | 17.6% | 22.2%/15.2% | 8.5 (interpolated) | pass | 0.458 (unverified) | 0.32 |
| 320 | `cfg_e194` | timeframe=15min, legs=twoway, tw_direction=both, rsi_filter=off, ce_mult=4.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 21/156/323 | 500 | 25.9% | 4.7% | 0.77 | -12.1% | 554 | 1.24 | 16.0% | 250.7 | 4/6 | 1.00 | 0.70 | 0.07 | 4 | 4.0% | 0.85 | 0.59 | 23.8% | 22.2% | 18.3% | 22.8%/16.1% | 7.8 (interpolated) | pass | 0.465 (unverified) | 0.39 |
| 321 | `cfg_8cdd` | timeframe=15min, legs=twoway, tw_direction=both, rsi_filter=off, ce_mult=3.0, tw_cutoff=120, dn_length=60, dn_trend=on, dn_exit=orig, stop=1.5 | 62/161/357 | 580 | 29.2% | 5.3% | 0.80 | -11.3% | 455 | 1.23 | 17.8% | 291.4 | 5/7 | 1.00 | 0.56 | 0.24 | 4 | 8.7% | 0.70 | 0.59 | 25.2% | 21.6% | 14.3% | 25.1%/18.5% | 7.0 (interpolated) | pass | 0.487 (unverified) | 0.37 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 20.8% / 2.32 / 328 | 8.7% / 1.47 / 323 | 13.7% / 1.32 / 365 | 14.3% / 2.27 / 375 | 30.7% / 2.51 / 294 |
| 2 | 18.1% / 2.07 / 327 | 7.4% / 1.25 / 328 | 13.0% / 1.19 / 370 | 13.7% / 2.09 / 380 | 43.4% / 3.05 / 306 |
| 3 | 30.1% / 2.70 / 308 | 7.2% / 1.21 / 313 | 7.1% / 0.73 / 345 | 13.0% / 2.04 / 357 | 36.1% / 2.68 / 278 |
| 4 | 26.3% / 2.54 / 292 | 7.0% / 1.21 / 296 | 11.3% / 1.14 / 322 | 10.9% / 1.82 / 337 | 32.6% / 2.61 / 264 |
| 5 | 18.8% / 2.05 / 292 | 3.6% / 0.60 / 299 | 21.3% / 1.66 / 329 | 12.0% / 1.56 / 338 | 41.9% / 2.81 / 275 |
| 6 | 17.7% / 2.14 / 292 | 6.8% / 1.21 / 301 | 13.0% / 1.29 / 330 | 9.6% / 1.63 / 344 | 35.6% / 2.85 / 269 |
| 7 | 20.1% / 2.19 / 281 | 5.3% / 0.89 / 287 | 19.2% / 1.57 / 316 | 13.2% / 1.74 / 324 | 36.2% / 2.58 / 258 |
| 8 | 30.6% / 2.66 / 277 | 5.2% / 0.86 / 281 | 14.6% / 1.20 / 308 | 12.0% / 1.52 / 316 | 31.8% / 2.27 / 245 |
| 9 | 17.7% / 2.13 / 292 | 6.0% / 1.08 / 303 | 12.8% / 1.28 / 334 | 9.2% / 1.56 / 345 | 33.0% / 2.67 / 272 |
| 10 | 23.6% / 2.56 / 296 | 6.8% / 1.14 / 296 | 13.0% / 1.21 / 325 | 13.1% / 1.77 / 338 | 28.9% / 2.26 / 264 |
| 11 | 28.7% / 2.50 / 287 | 4.1% / 0.67 / 292 | 15.3% / 1.22 / 320 | 11.6% / 1.46 / 327 | 35.2% / 2.40 / 259 |
| 12 | 11.1% / 1.51 / 262 | 7.8% / 1.46 / 260 | 15.0% / 1.62 / 287 | 13.6% / 2.46 / 285 | 20.7% / 2.04 / 223 |
| 13 | 12.9% / 1.66 / 267 | 7.1% / 1.33 / 266 | 14.8% / 1.60 / 293 | 13.1% / 2.41 / 292 | 20.8% / 2.06 / 226 |
| 14 | 21.6% / 2.50 / 318 | 9.3% / 1.62 / 321 | -0.7% / -0.03 / 387 | 11.7% / 1.92 / 377 | 33.3% / 2.68 / 315 |
| 15 | 20.3% / 2.35 / 332 | 8.7% / 1.48 / 335 | 1.2% / 0.17 / 402 | 11.9% / 1.90 / 393 | 37.6% / 2.83 / 332 |
| 16 | 23.5% / 2.55 / 297 | 6.2% / 1.04 / 301 | 12.4% / 1.15 / 331 | 13.4% / 1.81 / 339 | 27.9% / 2.17 / 268 |
| 17 | 11.7% / 1.63 / 242 | 6.9% / 1.33 / 248 | 13.1% / 1.44 / 273 | 11.3% / 2.15 / 275 | 23.9% / 2.43 / 202 |
| 18 | 13.7% / 1.82 / 238 | 5.7% / 1.09 / 255 | 12.6% / 1.37 / 277 | 10.9% / 2.11 / 275 | 21.0% / 2.17 / 209 |
| 19 | 11.5% / 1.63 / 166 | 7.4% / 1.52 / 158 | 13.2% / 1.62 / 189 | 4.4% / 0.98 / 179 | 26.4% / 2.53 / 137 |
| 20 | 8.8% / 1.31 / 167 | 5.8% / 1.26 / 161 | 13.7% / 1.70 / 184 | 6.6% / 1.49 / 176 | 23.0% / 2.40 / 137 |
| 21 | 11.6% / 1.59 / 174 | 8.3% / 1.63 / 165 | 11.4% / 1.39 / 196 | 6.1% / 1.26 / 181 | 25.7% / 2.43 / 142 |
| 22 | 8.5% / 1.27 / 167 | 6.4% / 1.37 / 159 | 13.8% / 1.70 / 182 | 7.3% / 1.62 / 176 | 21.1% / 2.26 / 138 |
| 23 | 19.8% / 2.42 / 298 | 7.8% / 1.43 / 309 | 1.6% / 0.21 / 363 | 7.8% / 1.38 / 357 | 31.5% / 2.69 / 296 |
| 24 | 19.4% / 2.38 / 298 | 7.7% / 1.41 / 309 | 1.9% / 0.24 / 364 | 7.5% / 1.33 / 358 | 31.3% / 2.66 / 297 |
| 25 | 26.6% / 2.49 / 263 | 3.8% / 0.64 / 266 | 9.1% / 0.86 / 287 | 11.8% / 1.62 / 297 | 27.3% / 2.10 / 235 |
| 26 | 7.9% / 1.11 / 198 | 6.2% / 1.24 / 180 | 14.1% / 1.65 / 199 | 6.6% / 1.36 / 198 | 24.8% / 2.38 / 161 |
| 27 | 19.2% / 2.18 / 263 | 3.1% / 0.54 / 274 | 11.0% / 1.03 / 295 | 10.1% / 1.39 / 305 | 27.7% / 2.22 / 241 |
| 28 | 11.1% / 1.53 / 200 | 6.5% / 1.29 / 179 | 11.5% / 1.37 / 208 | 6.1% / 1.28 / 200 | 22.9% / 2.27 / 160 |
| 29 | 11.6% / 1.54 / 203 | 7.9% / 1.52 / 183 | 8.1% / 0.99 / 214 | 6.5% / 1.27 / 202 | 26.7% / 2.41 / 160 |
| 30 | 21.3% / 2.20 / 350 | 5.0% / 0.86 / 367 | 11.1% / 1.00 / 401 | 4.3% / 0.73 / 403 | 38.3% / 2.60 / 348 |
| 31 | 25.1% / 2.27 / 344 | 2.8% / 0.49 / 353 | 9.1% / 0.84 / 388 | 4.5% / 0.74 / 394 | 44.2% / 2.82 / 333 |
| 32 | 13.7% / 1.83 / 268 | 9.0% / 1.72 / 267 | 3.8% / 0.47 / 319 | 12.2% / 2.31 / 298 | 19.1% / 1.93 / 250 |
| 33 | 12.4% / 1.68 / 197 | 6.4% / 1.28 / 178 | 9.1% / 1.09 / 210 | 4.3% / 0.91 / 202 | 27.6% / 2.49 / 158 |
| 34 | 14.7% / 1.93 / 273 | 8.2% / 1.57 / 274 | 3.6% / 0.45 / 325 | 11.9% / 2.29 / 305 | 19.4% / 1.96 / 253 |
| 35 | 26.4% / 2.48 / 264 | 3.0% / 0.52 / 271 | 8.7% / 0.82 / 293 | 11.2% / 1.53 / 298 | 23.9% / 1.89 / 239 |
| 36 | 23.5% / 2.61 / 310 | 7.1% / 1.22 / 310 | 5.1% / 0.54 / 362 | 13.0% / 1.83 / 353 | 20.8% / 1.76 / 298 |
| 37 | 24.7% / 2.25 / 344 | 2.3% / 0.42 / 355 | 8.4% / 0.79 / 392 | 4.5% / 0.74 / 395 | 43.4% / 2.75 / 336 |
| 38 | 21.1% / 2.18 / 350 | 4.7% / 0.80 / 369 | 10.7% / 0.97 / 405 | 4.3% / 0.72 / 404 | 37.2% / 2.50 / 351 |
| 39 | 23.2% / 2.58 / 310 | 7.4% / 1.26 / 310 | 5.3% / 0.55 / 363 | 12.6% / 1.77 / 354 | 20.6% / 1.74 / 299 |
| 40 | 19.0% / 2.16 / 264 | 2.4% / 0.43 / 279 | 10.7% / 1.00 / 301 | 10.1% / 1.39 / 306 | 26.0% / 2.08 / 245 |
| 41 | 17.8% / 1.95 / 293 | 4.1% / 0.68 / 305 | 16.8% / 1.34 / 351 | 10.6% / 1.45 / 340 | 26.3% / 1.85 / 300 |
| 42 | 20.6% / 2.20 / 364 | 7.9% / 1.29 / 379 | 11.2% / 1.08 / 418 | 7.2% / 1.18 / 417 | 23.6% / 1.82 / 359 |
| 43 | 27.3% / 2.34 / 277 | 8.7% / 1.38 / 282 | 10.8% / 0.88 / 325 | 13.1% / 1.67 / 314 | 17.5% / 1.32 / 268 |
| 44 | 18.1% / 1.97 / 293 | 4.1% / 0.68 / 304 | 14.8% / 1.18 / 350 | 11.5% / 1.56 / 338 | 26.9% / 1.89 / 299 |
| 45 | 27.6% / 2.36 / 277 | 9.0% / 1.42 / 281 | 9.4% / 0.77 / 324 | 13.9% / 1.78 / 312 | 17.7% / 1.33 / 267 |
| 46 | 8.8% / 1.87 / 121 | 6.0% / 1.61 / 110 | 5.9% / 0.96 / 120 | 7.2% / 1.76 / 150 | 12.9% / 1.73 / 128 |
| 47 | 20.6% / 2.19 / 364 | 7.5% / 1.22 / 381 | 11.0% / 1.06 / 422 | 7.1% / 1.16 / 418 | 21.9% / 1.70 / 362 |
| 48 | 8.6% / 1.89 / 106 | 5.1% / 1.39 / 106 | 4.0% / 0.63 / 112 | 6.5% / 1.58 / 143 | 17.9% / 2.09 / 123 |
| 49 | 13.2% / 1.67 / 186 | 7.7% / 1.48 / 169 | 11.8% / 1.33 / 205 | 3.7% / 0.77 / 196 | 19.7% / 1.94 / 156 |
| 50 | 9.1% / 1.47 / 148 | 5.0% / 1.13 / 140 | 11.0% / 1.49 / 169 | 5.8% / 1.50 / 158 | 13.9% / 1.64 / 132 |
| 51 | 11.6% / 1.54 / 201 | 4.0% / 0.80 / 201 | 15.2% / 1.40 / 232 | 6.5% / 1.12 / 220 | 25.6% / 2.39 / 184 |
| 52 | 3.7% / 0.62 / 184 | 6.2% / 1.24 / 166 | 9.3% / 1.24 / 190 | 5.2% / 1.12 / 191 | 25.7% / 2.50 / 150 |
| 53 | 14.4% / 1.82 / 188 | 6.2% / 1.22 / 174 | 11.9% / 1.34 / 210 | 3.2% / 0.68 / 197 | 20.8% / 2.00 / 158 |
| 54 | 13.6% / 1.74 / 194 | 4.2% / 0.82 / 194 | 8.1% / 0.93 / 214 | 3.1% / 0.66 / 206 | 32.7% / 2.59 / 181 |
| 55 | 17.7% / 2.20 / 122 | 4.2% / 0.99 / 120 | 0.7% / 0.14 / 126 | 5.6% / 1.32 / 152 | 18.2% / 1.91 / 140 |
| 56 | 17.3% / 1.76 / 427 | 6.6% / 1.02 / 428 | 15.4% / 1.35 / 482 | 8.1% / 1.26 / 458 | 25.0% / 1.79 / 412 |
| 57 | 10.3% / 1.32 / 232 | 4.4% / 0.84 / 218 | 15.1% / 1.36 / 247 | 6.4% / 1.06 / 242 | 27.3% / 2.37 / 208 |
| 58 | 11.1% / 1.40 / 228 | 4.5% / 0.80 / 230 | 12.9% / 1.26 / 237 | 13.7% / 2.11 / 237 | 17.7% / 1.54 / 191 |
| 59 | 3.4% / 0.56 / 187 | 6.3% / 1.25 / 167 | 9.1% / 1.20 / 191 | 5.1% / 1.11 / 192 | 26.4% / 2.55 / 152 |
| 60 | 18.4% / 2.33 / 99 | 4.8% / 1.20 / 102 | -0.1% / 0.01 / 102 | 5.8% / 1.42 / 134 | 15.7% / 1.82 / 113 |
| 61 | 7.6% / 1.55 / 145 | 5.9% / 1.47 / 134 | 3.2% / 0.55 / 150 | 10.2% / 2.08 / 181 | 13.8% / 1.66 / 163 |
| 62 | 8.2% / 1.01 / 225 | 5.5% / 0.95 / 227 | 13.6% / 1.32 / 231 | 12.8% / 1.96 / 233 | 21.3% / 1.82 / 183 |
| 63 | 13.4% / 1.74 / 249 | 7.0% / 1.29 / 248 | 6.7% / 0.75 / 289 | 12.4% / 2.05 / 268 | 17.7% / 1.68 / 230 |
| 64 | 18.9% / 1.73 / 364 | 6.0% / 0.89 / 364 | 14.8% / 1.15 / 406 | 6.5% / 0.87 / 390 | 37.7% / 2.21 / 358 |
| 65 | 4.3% / 0.85 / 124 | 2.7% / 0.65 / 123 | 17.1% / 1.75 / 132 | 5.9% / 1.15 / 154 | 20.6% / 2.06 / 147 |
| 66 | 12.7% / 1.60 / 194 | 3.7% / 0.76 / 194 | 11.0% / 1.07 / 217 | 6.3% / 1.12 / 213 | 28.1% / 2.55 / 173 |
| 67 | 10.1% / 1.01 / 419 | 8.4% / 1.32 / 396 | 7.7% / 0.69 / 443 | 11.6% / 1.58 / 433 | 39.9% / 2.47 / 385 |
| 68 | 5.9% / 1.09 / 120 | 1.1% / 0.26 / 120 | 20.7% / 2.07 / 129 | 4.9% / 0.91 / 152 | 18.5% / 1.85 / 143 |
| 69 | 13.5% / 1.64 / 214 | 6.2% / 1.12 / 215 | 3.9% / 0.46 / 238 | 4.0% / 0.74 / 227 | 40.0% / 2.96 / 198 |
| 70 | 17.4% / 1.90 / 224 | 7.1% / 1.21 / 227 | 5.5% / 0.62 / 253 | 2.6% / 0.47 / 239 | 34.8% / 2.57 / 220 |
| 71 | 14.4% / 1.78 / 234 | 4.4% / 0.83 / 219 | 12.8% / 1.15 / 256 | 5.9% / 1.00 / 244 | 25.7% / 2.30 / 207 |
| 72 | 10.9% / 1.49 / 202 | 3.4% / 0.68 / 202 | 14.0% / 1.31 / 233 | 6.4% / 1.11 / 220 | 25.8% / 2.39 / 184 |
| 73 | 12.3% / 1.56 / 195 | 3.2% / 0.66 / 195 | 9.9% / 0.99 / 218 | 5.9% / 1.08 / 213 | 26.6% / 2.49 / 173 |
| 74 | 20.6% / 2.01 / 319 | 7.7% / 1.18 / 334 | 9.9% / 0.85 / 358 | 5.1% / 0.71 / 358 | 32.8% / 2.13 / 317 |
| 75 | 20.6% / 1.69 / 413 | 7.1% / 1.09 / 396 | 3.5% / 0.35 / 434 | 10.4% / 1.44 / 422 | 37.0% / 2.26 / 374 |
| 76 | 8.0% / 1.30 / 157 | 6.6% / 1.35 / 143 | 8.5% / 1.13 / 180 | 2.2% / 0.55 / 173 | 21.9% / 2.26 / 127 |
| 77 | 6.9% / 1.44 / 129 | 5.1% / 1.26 / 126 | 6.5% / 0.88 / 140 | 6.1% / 1.44 / 165 | 19.1% / 2.04 / 153 |
| 78 | 13.1% / 1.71 / 249 | 6.9% / 1.27 / 248 | 6.9% / 0.77 / 290 | 12.3% / 2.04 / 269 | 17.1% / 1.63 / 231 |
| 79 | 15.3% / 1.79 / 227 | 4.6% / 0.86 / 212 | 8.2% / 0.79 / 242 | 5.8% / 0.99 / 237 | 28.3% / 2.46 / 196 |
| 80 | 20.9% / 2.14 / 332 | 10.8% / 1.61 / 346 | 8.8% / 0.83 / 377 | 7.1% / 0.99 / 375 | 21.9% / 1.61 / 325 |
| 81 | 13.3% / 1.61 / 215 | 5.5% / 1.01 / 216 | 3.5% / 0.42 / 239 | 3.6% / 0.68 / 227 | 40.1% / 2.95 / 198 |
| 82 | 17.2% / 1.87 / 225 | 6.4% / 1.10 / 228 | 5.0% / 0.56 / 254 | 3.2% / 0.56 / 239 | 35.3% / 2.60 / 220 |
| 83 | 19.7% / 2.13 / 252 | 3.0% / 0.53 / 262 | 9.3% / 0.86 / 274 | 10.5% / 1.42 / 282 | 23.0% / 1.74 / 232 |
| 84 | 17.3% / 1.76 / 427 | 6.2% / 0.95 / 430 | 15.2% / 1.32 / 486 | 8.3% / 1.28 / 459 | 22.6% / 1.64 / 415 |
| 85 | 13.3% / 1.71 / 195 | 3.9% / 0.76 / 195 | 7.6% / 0.88 / 215 | 3.3% / 0.69 / 206 | 32.7% / 2.57 / 181 |
| 86 | 18.7% / 2.20 / 276 | 4.6% / 0.81 / 289 | 2.9% / 0.33 / 331 | 9.9% / 1.46 / 320 | 22.1% / 1.87 / 275 |
| 87 | 6.4% / 1.30 / 104 | 2.7% / 0.71 / 104 | 13.1% / 1.51 / 107 | 7.5% / 1.51 / 135 | 15.3% / 1.72 / 118 |
| 88 | 18.7% / 1.78 / 437 | 3.1% / 0.49 / 432 | 8.0% / 0.70 / 486 | 6.2% / 0.92 / 470 | 43.3% / 2.61 / 427 |
| 89 | 18.7% / 1.72 / 365 | 5.0% / 0.74 / 368 | 14.5% / 1.13 / 411 | 6.5% / 0.86 / 391 | 36.9% / 2.15 / 362 |
| 90 | 11.9% / 1.54 / 221 | 6.0% / 1.15 / 202 | 6.2% / 0.70 / 230 | 6.7% / 1.20 / 226 | 23.5% / 2.19 / 188 |
| 91 | 4.2% / 0.77 / 149 | 5.8% / 1.25 / 139 | 7.4% / 1.04 / 168 | 6.3% / 1.49 / 163 | 19.4% / 2.15 / 122 |
| 92 | 9.1% / 1.47 / 149 | 4.5% / 1.02 / 141 | 9.9% / 1.36 / 171 | 5.1% / 1.31 / 159 | 14.1% / 1.64 / 132 |
| 93 | 17.2% / 1.70 / 390 | 9.2% / 1.34 / 390 | 13.4% / 1.15 / 434 | 7.7% / 1.04 / 414 | 23.8% / 1.64 / 373 |
| 94 | 17.1% / 1.54 / 393 | 4.3% / 0.63 / 387 | 14.7% / 1.10 / 430 | 6.3% / 0.81 / 418 | 40.9% / 2.31 / 388 |
| 95 | 13.6% / 1.66 / 117 | 2.8% / 0.61 / 115 | 8.7% / 0.94 / 120 | 6.6% / 1.27 / 142 | 16.1% / 1.63 / 133 |
| 96 | 5.0% / 0.86 / 156 | 5.3% / 1.16 / 143 | 8.8% / 1.12 / 174 | 4.7% / 1.13 / 169 | 20.0% / 2.24 / 126 |
| 97 | 18.4% / 2.17 / 276 | 4.3% / 0.78 / 289 | 3.3% / 0.37 / 332 | 9.5% / 1.41 / 321 | 21.2% / 1.80 / 276 |
| 98 | 7.2% / 1.18 / 158 | 6.1% / 1.25 / 144 | 8.3% / 1.10 / 181 | 1.6% / 0.40 / 174 | 23.1% / 2.37 / 127 |
| 99 | 6.3% / 1.24 / 141 | 4.7% / 1.15 / 132 | 4.0% / 0.65 / 142 | 11.0% / 2.00 / 173 | 16.2% / 1.82 / 158 |
| 100 | 21.3% / 2.30 / 249 | 1.7% / 0.32 / 275 | 10.2% / 0.94 / 290 | 8.8% / 1.26 / 290 | 19.0% / 1.47 / 243 |
| 101 | 20.7% / 2.11 / 333 | 10.0% / 1.50 / 351 | 8.9% / 0.84 / 383 | 7.1% / 0.97 / 376 | 21.0% / 1.54 / 329 |
| 102 | 8.3% / 1.70 / 119 | 5.4% / 1.41 / 109 | 5.2% / 0.88 / 115 | 8.3% / 1.76 / 142 | 11.3% / 1.46 / 124 |
| 103 | 16.8% / 1.52 / 394 | 3.9% / 0.57 / 391 | 14.8% / 1.10 / 435 | 6.2% / 0.80 / 419 | 41.3% / 2.32 / 390 |
| 104 | 7.4% / 1.00 / 159 | 7.1% / 1.31 / 155 | 9.0% / 1.02 / 179 | 7.0% / 1.26 / 159 | 23.9% / 2.19 / 131 |
| 105 | 20.5% / 2.00 / 320 | 6.7% / 1.02 / 339 | 10.1% / 0.86 / 363 | 5.5% / 0.75 / 359 | 30.7% / 2.01 / 321 |
| 106 | 18.6% / 1.77 / 437 | 2.7% / 0.43 / 434 | 7.4% / 0.65 / 490 | 6.3% / 0.93 / 471 | 41.3% / 2.48 / 429 |
| 107 | 15.5% / 1.87 / 201 | 5.1% / 0.95 / 202 | 5.9% / 0.70 / 222 | 1.6% / 0.33 / 219 | 30.9% / 2.43 / 197 |
| 108 | 16.3% / 1.81 / 231 | 8.0% / 1.37 / 235 | 6.1% / 0.67 / 261 | 1.0% / 0.20 / 242 | 31.8% / 2.37 / 227 |
| 109 | 8.2% / 1.57 / 100 | 1.7% / 0.44 / 101 | 15.9% / 1.79 / 104 | 5.3% / 1.05 / 134 | 13.1% / 1.45 / 115 |
| 110 | 8.9% / 1.13 / 183 | 6.0% / 1.08 / 172 | 9.3% / 1.04 / 197 | 9.4% / 1.50 / 179 | 21.6% / 1.88 / 150 |
| 111 | 24.4% / 2.12 / 314 | 4.5% / 0.71 / 318 | 4.9% / 0.45 / 342 | 6.7% / 0.89 / 346 | 37.6% / 2.30 / 301 |
| 112 | 8.7% / 1.21 / 151 | 6.9% / 1.34 / 148 | 9.4% / 1.12 / 172 | 6.4% / 1.24 / 157 | 17.8% / 1.73 / 129 |
| 113 | 12.6% / 1.57 / 204 | 7.3% / 1.38 / 207 | 4.4% / 0.54 / 228 | 3.6% / 0.71 / 220 | 27.3% / 2.22 / 202 |
| 114 | 10.7% / 1.51 / 178 | 4.2% / 0.90 / 176 | 8.8% / 1.08 / 194 | 5.5% / 1.15 / 191 | 17.3% / 1.85 / 155 |
| 115 | 17.2% / 1.70 / 391 | 8.6% / 1.25 / 395 | 13.3% / 1.14 / 440 | 7.4% / 1.00 / 415 | 22.6% / 1.56 / 376 |
| 116 | 0.3% / 0.11 / 66 | 3.7% / 1.06 / 57 | 12.5% / 2.34 / 51 | 8.7% / 2.37 / 65 | 3.9% / 0.71 / 66 |
| 117 | 15.2% / 1.89 / 97 | 3.6% / 0.84 / 99 | 8.4% / 0.99 / 99 | 8.3% / 1.58 / 127 | 12.1% / 1.36 / 108 |
| 118 | 16.9% / 1.87 / 261 | 7.5% / 1.26 / 259 | 13.2% / 1.27 / 287 | 11.4% / 1.75 / 274 | 10.9% / 0.98 / 231 |
| 119 | 8.2% / 1.08 / 177 | 5.1% / 0.97 / 167 | 9.0% / 1.02 / 189 | 11.2% / 1.84 / 172 | 19.5% / 1.71 / 151 |
| 120 | 13.0% / 1.92 / 71 | 4.0% / 1.12 / 77 | 3.1% / 0.60 / 66 | 3.8% / 1.11 / 96 | 11.0% / 1.53 / 85 |
| 121 | 26.3% / 2.10 / 292 | 4.3% / 0.66 / 294 | 16.6% / 1.20 / 302 | 4.1% / 0.56 / 308 | 27.7% / 1.74 / 267 |
| 122 | 7.4% / 1.00 / 160 | 6.5% / 1.20 / 156 | 7.4% / 0.85 / 180 | 6.7% / 1.23 / 159 | 21.2% / 1.99 / 132 |
| 123 | 6.4% / 1.18 / 139 | 4.0% / 1.05 / 126 | 5.3% / 0.77 / 163 | 3.9% / 1.02 / 155 | 18.3% / 2.20 / 117 |
| 124 | 14.0% / 1.39 / 430 | 11.1% / 1.70 / 411 | 0.4% / 0.09 / 487 | 10.1% / 1.39 / 456 | 31.9% / 2.12 / 421 |
| 125 | 10.2% / 1.44 / 179 | 3.8% / 0.80 / 177 | 7.8% / 0.97 / 195 | 5.4% / 1.12 / 191 | 17.6% / 1.86 / 155 |
| 126 | 6.7% / 0.95 / 211 | 5.6% / 1.06 / 191 | 6.6% / 0.79 / 214 | 4.2% / 0.80 / 221 | 28.3% / 2.55 / 181 |
| 127 | 1.7% / 0.65 / 56 | 4.7% / 1.54 / 52 | 7.6% / 1.66 / 44 | 6.9% / 2.28 / 64 | 3.1% / 0.67 / 58 |
| 128 | 24.3% / 2.10 / 315 | 3.7% / 0.58 / 323 | 4.9% / 0.45 / 347 | 6.1% / 0.82 / 347 | 34.9% / 2.16 / 305 |
| 129 | 24.1% / 1.97 / 424 | 9.1% / 1.40 / 412 | -4.5% / -0.38 / 479 | 9.7% / 1.35 / 445 | 30.2% / 2.00 / 409 |
| 130 | 8.8% / 1.24 / 152 | 6.2% / 1.22 / 149 | 8.8% / 1.05 / 173 | 6.0% / 1.19 / 157 | 17.9% / 1.72 / 130 |
| 131 | 17.1% / 1.88 / 259 | 7.3% / 1.23 / 252 | 6.3% / 0.67 / 278 | 1.9% / 0.33 / 263 | 30.8% / 2.28 / 245 |
| 132 | 10.9% / 1.41 / 178 | 5.0% / 0.94 / 167 | 8.1% / 0.93 / 193 | 7.8% / 1.32 / 178 | 18.8% / 1.70 / 149 |
| 133 | 17.1% / 1.95 / 231 | 4.0% / 0.75 / 221 | 3.1% / 0.37 / 243 | 1.5% / 0.31 / 241 | 30.6% / 2.36 / 218 |
| 134 | -0.8% / -0.25 / 68 | 4.9% / 1.46 / 58 | 10.2% / 1.81 / 54 | 7.6% / 2.19 / 66 | 3.8% / 0.73 / 69 |
| 135 | 5.4% / 1.01 / 140 | 3.3% / 0.88 / 127 | 5.3% / 0.78 / 164 | 3.0% / 0.80 / 156 | 19.3% / 2.27 / 117 |
| 136 | 26.2% / 2.09 / 293 | 3.8% / 0.59 / 299 | 14.8% / 1.09 / 307 | 4.6% / 0.63 / 309 | 28.5% / 1.77 / 269 |
| 137 | 5.7% / 0.83 / 213 | 4.7% / 0.89 / 193 | 6.3% / 0.74 / 216 | 3.1% / 0.60 / 222 | 29.2% / 2.59 / 182 |
| 138 | 16.7% / 1.85 / 262 | 6.6% / 1.12 / 263 | 13.5% / 1.29 / 292 | 11.2% / 1.72 / 275 | 9.7% / 0.88 / 235 |
| 139 | 6.6% / 0.85 / 182 | 6.6% / 1.19 / 171 | 9.5% / 1.04 / 194 | 10.8% / 1.69 / 176 | 22.0% / 1.87 / 152 |
| 140 | 13.6% / 1.56 / 247 | 6.5% / 1.10 / 256 | 8.4% / 0.83 / 272 | 11.6% / 1.76 / 259 | 14.5% / 1.23 / 215 |
| 141 | 4.7% / 0.68 / 170 | 5.0% / 0.94 / 159 | 9.3% / 1.04 / 181 | 3.8% / 0.69 / 172 | 27.6% / 2.40 / 139 |
| 142 | 7.5% / 1.07 / 225 | 4.5% / 0.85 / 208 | 10.0% / 0.95 / 241 | 3.3% / 0.61 / 239 | 29.2% / 2.54 / 201 |
| 143 | 19.3% / 2.29 / 280 | 5.0% / 0.90 / 295 | 2.0% / 0.25 / 336 | 10.6% / 1.58 / 331 | 14.6% / 1.36 / 278 |
| 144 | 18.4% / 1.68 / 342 | 4.2% / 0.64 / 339 | 18.3% / 1.40 / 373 | 3.4% / 0.47 / 357 | 28.3% / 1.71 / 327 |
| 145 | 0.2% / 0.08 / 69 | 5.4% / 1.69 / 59 | 8.6% / 1.70 / 57 | 7.1% / 2.32 / 70 | 1.4% / 0.29 / 74 |
| 146 | 14.7% / 1.72 / 234 | 6.5% / 1.17 / 226 | 1.5% / 0.20 / 249 | 3.5% / 0.67 / 242 | 28.8% / 2.24 / 223 |
| 147 | 6.4% / 0.65 / 361 | 2.4% / 0.38 / 351 | 15.1% / 1.15 / 381 | 13.2% / 1.52 / 383 | 31.9% / 1.91 / 337 |
| 148 | 19.1% / 2.27 / 280 | 5.1% / 0.91 / 295 | 2.2% / 0.27 / 337 | 10.2% / 1.52 / 332 | 13.8% / 1.29 / 279 |
| 149 | 1.4% / 0.46 / 51 | 5.4% / 1.57 / 49 | 7.0% / 1.69 / 39 | 7.0% / 2.29 / 61 | 3.6% / 0.78 / 52 |
| 150 | 7.9% / 1.05 / 165 | 6.9% / 1.27 / 156 | 8.9% / 0.97 / 182 | 6.4% / 1.16 / 165 | 21.3% / 1.91 / 138 |
| 151 | 4.1% / 0.63 / 218 | 5.2% / 0.98 / 198 | 8.7% / 0.95 / 227 | 2.4% / 0.48 / 228 | 26.7% / 2.39 / 193 |
| 152 | 10.4% / 0.98 / 502 | 5.3% / 0.79 / 477 | 8.0% / 0.68 / 527 | 7.0% / 0.93 / 510 | 45.3% / 2.47 / 487 |
| 153 | 6.8% / 0.69 / 363 | 1.9% / 0.31 / 355 | 14.9% / 1.14 / 388 | 13.0% / 1.50 / 385 | 32.1% / 1.91 / 339 |
| 154 | 20.5% / 1.60 / 352 | 4.1% / 0.63 / 349 | 9.0% / 0.72 / 376 | 12.5% / 1.49 / 365 | 22.3% / 1.42 / 327 |
| 155 | 1.2% / 0.20 / 175 | 5.3% / 1.02 / 158 | 9.8% / 1.10 / 176 | 5.2% / 0.97 / 171 | 27.4% / 2.53 / 138 |
| 156 | 15.9% / 1.81 / 241 | 4.7% / 0.83 / 266 | 8.5% / 0.86 / 283 | 11.6% / 1.86 / 263 | 10.9% / 0.95 / 224 |
| 157 | 4.3% / 0.50 / 354 | 9.0% / 1.47 / 328 | 9.2% / 0.92 / 362 | 12.6% / 2.00 / 339 | 19.9% / 1.53 / 307 |
| 158 | 4.9% / 0.77 / 145 | 5.2% / 1.06 / 147 | 6.3% / 0.78 / 166 | 7.9% / 1.52 / 153 | 18.1% / 1.90 / 124 |
| 159 | 1.6% / 0.27 / 164 | 5.0% / 0.95 / 156 | 6.8% / 0.83 / 174 | 5.6% / 1.02 / 167 | 28.3% / 2.55 / 133 |
| 160 | 20.7% / 1.63 / 353 | 3.0% / 0.47 / 354 | 9.1% / 0.72 / 381 | 11.8% / 1.42 / 367 | 23.0% / 1.47 / 327 |
| 161 | 18.1% / 1.52 / 427 | 4.1% / 0.66 / 413 | 2.6% / 0.27 / 450 | 6.7% / 0.97 / 436 | 39.4% / 2.32 / 411 |
| 162 | 24.0% / 1.93 / 352 | 3.2% / 0.49 / 347 | 4.0% / 0.36 / 386 | 6.0% / 0.77 / 377 | 36.4% / 2.12 / 330 |
| 163 | 4.3% / 0.64 / 148 | 5.3% / 1.07 / 148 | 6.9% / 0.86 / 166 | 7.5% / 1.43 / 156 | 19.0% / 1.98 / 125 |
| 164 | 9.0% / 0.89 / 528 | 6.8% / 1.00 / 498 | 10.8% / 0.92 / 553 | 10.3% / 1.39 / 540 | 26.4% / 1.67 / 516 |
| 165 | 2.2% / 0.33 / 178 | 6.4% / 1.16 / 163 | 9.0% / 0.98 / 186 | 3.3% / 0.58 / 177 | 28.6% / 2.45 / 140 |
| 166 | 6.5% / 0.65 / 524 | 8.3% / 1.19 / 487 | 11.3% / 0.96 / 550 | 11.8% / 1.53 / 539 | 25.4% / 1.62 / 504 |
| 167 | 18.0% / 1.65 / 343 | 3.7% / 0.56 / 343 | 17.1% / 1.33 / 379 | 2.8% / 0.39 / 359 | 27.6% / 1.68 / 330 |
| 168 | 3.0% / 0.37 / 359 | 8.6% / 1.41 / 329 | 10.2% / 1.00 / 361 | 13.0% / 2.05 / 339 | 19.4% / 1.53 / 307 |
| 169 | 16.4% / 1.86 / 172 | 6.6% / 1.13 / 175 | 7.9% / 0.68 / 186 | 5.1% / 0.73 / 176 | 21.6% / 1.64 / 163 |
| 170 | 13.3% / 1.63 / 171 | 5.6% / 1.03 / 161 | 6.8% / 0.74 / 186 | 7.6% / 1.17 / 173 | 17.8% / 1.47 / 146 |
| 171 | 14.4% / 1.72 / 198 | 3.1% / 0.56 / 190 | 5.7% / 0.57 / 214 | 11.1% / 1.49 / 206 | 17.7% / 1.53 / 176 |
| 172 | 15.1% / 1.77 / 285 | 8.1% / 1.41 / 285 | 5.9% / 0.65 / 337 | 10.9% / 1.73 / 301 | 11.5% / 1.08 / 268 |
| 173 | 12.0% / 1.41 / 202 | 4.4% / 0.80 / 201 | 3.0% / 0.32 / 212 | 11.9% / 1.67 / 199 | 20.5% / 1.56 / 190 |
| 174 | 16.4% / 1.88 / 203 | 3.4% / 0.62 / 202 | 3.7% / 0.38 / 216 | 8.2% / 1.18 / 205 | 19.8% / 1.52 / 191 |
| 175 | 14.8% / 1.73 / 285 | 8.2% / 1.42 / 285 | 5.8% / 0.64 / 338 | 10.2% / 1.64 / 302 | 10.9% / 1.03 / 269 |
| 176 | 8.1% / 1.07 / 166 | 6.3% / 1.16 / 157 | 8.4% / 0.92 / 183 | 5.8% / 1.07 / 165 | 18.2% / 1.73 / 139 |
| 177 | 12.5% / 1.44 / 195 | 6.5% / 1.14 / 202 | 2.6% / 0.28 / 220 | 7.0% / 0.99 / 204 | 29.2% / 2.18 / 186 |
| 178 | 7.4% / 0.69 / 417 | 6.8% / 0.95 / 400 | 11.8% / 0.91 / 437 | 9.1% / 1.05 / 424 | 39.4% / 2.09 / 404 |
| 179 | 12.0% / 1.56 / 147 | 7.9% / 1.54 / 142 | 6.2% / 0.70 / 166 | 5.5% / 0.97 / 152 | 13.5% / 1.25 / 127 |
| 180 | 4.6% / 1.24 / 74 | 3.5% / 1.06 / 81 | 4.7% / 0.86 / 74 | 2.5% / 0.73 / 103 | 11.6% / 1.73 / 90 |
| 181 | 9.4% / 0.99 / 392 | 7.6% / 1.24 / 377 | 5.6% / 0.56 / 409 | 10.6% / 1.57 / 405 | 19.7% / 1.51 / 359 |
| 182 | 9.8% / 0.99 / 362 | 5.9% / 0.92 / 347 | 7.8% / 0.71 / 378 | 13.4% / 1.63 / 384 | 22.1% / 1.49 / 328 |
| 183 | 23.8% / 1.92 / 353 | 2.5% / 0.39 / 352 | 3.3% / 0.31 / 391 | 6.1% / 0.78 / 378 | 32.8% / 1.96 / 333 |
| 184 | 10.1% / 1.25 / 154 | 7.0% / 1.28 / 149 | 5.0% / 0.55 / 173 | 9.2% / 1.58 / 153 | 17.7% / 1.55 / 129 |
| 185 | 11.9% / 1.43 / 184 | 1.8% / 0.33 / 178 | 4.1% / 0.44 / 192 | 11.8% / 1.66 / 190 | 21.1% / 1.67 / 162 |
| 186 | 15.0% / 1.82 / 191 | 2.9% / 0.54 / 185 | 4.7% / 0.51 / 202 | 11.1% / 1.59 / 196 | 11.3% / 1.07 / 167 |
| 187 | 9.5% / 1.18 / 196 | 4.4% / 0.80 / 188 | 5.6% / 0.57 / 207 | 13.1% / 1.73 / 200 | 15.5% / 1.38 / 177 |
| 188 | 12.6% / 1.08 / 418 | 4.9% / 0.70 / 413 | 9.4% / 0.75 / 447 | 6.6% / 0.79 / 427 | 40.5% / 2.12 / 417 |
| 189 | -2.5% / -0.65 / 64 | 5.7% / 1.54 / 53 | 7.7% / 1.55 / 48 | 8.3% / 2.28 / 63 | 5.1% / 0.92 / 62 |
| 190 | 7.4% / 1.17 / 166 | 3.8% / 0.83 / 156 | 5.8% / 0.74 / 182 | 3.5% / 0.80 / 182 | 17.1% / 1.88 / 142 |
| 191 | 0.4% / 0.17 / 60 | 5.1% / 1.57 / 52 | 5.5% / 1.40 / 45 | 7.4% / 2.19 / 64 | 3.3% / 0.68 / 58 |
| 192 | 17.0% / 1.86 / 194 | 3.6% / 0.60 / 192 | 7.2% / 0.62 / 204 | 6.6% / 0.88 / 197 | 22.3% / 1.59 / 181 |
| 193 | 10.4% / 0.95 / 381 | 9.1% / 1.32 / 374 | 7.6% / 0.62 / 393 | 9.4% / 1.09 / 394 | 31.5% / 1.81 / 371 |
| 194 | 8.3% / 0.84 / 376 | 4.2% / 0.66 / 363 | 5.8% / 0.54 / 393 | 15.1% / 1.74 / 401 | 29.7% / 1.83 / 348 |
| 195 | 9.6% / 1.00 / 392 | 6.7% / 1.09 / 380 | 5.7% / 0.57 / 413 | 10.3% / 1.51 / 406 | 19.4% / 1.49 / 359 |
| 196 | 9.0% / 1.14 / 165 | 3.1% / 0.55 / 165 | 4.3% / 0.45 / 182 | 9.6% / 1.36 / 178 | 22.5% / 1.94 / 149 |
| 197 | 9.1% / 1.08 / 203 | 5.6% / 1.00 / 194 | 7.4% / 0.65 / 218 | 11.3% / 1.54 / 210 | 18.6% / 1.55 / 185 |
| 198 | 1.3% / 0.25 / 135 | 5.7% / 1.18 / 128 | 4.6% / 0.59 / 155 | 6.2% / 1.25 / 144 | 19.0% / 2.08 / 108 |
| 199 | 13.0% / 1.14 / 386 | 6.9% / 1.01 / 388 | 6.3% / 0.53 / 403 | 6.4% / 0.80 / 398 | 33.1% / 1.90 / 384 |
| 200 | 2.6% / 0.43 / 143 | 5.7% / 1.18 / 130 | 8.6% / 1.02 / 156 | 5.3% / 1.11 / 149 | 18.6% / 2.00 / 114 |
| 201 | 12.2% / 1.40 / 196 | 5.8% / 1.02 / 203 | 0.8% / 0.13 / 221 | 6.7% / 0.96 / 204 | 25.5% / 1.96 / 187 |
| 202 | 6.6% / 1.05 / 167 | 3.3% / 0.72 / 157 | 5.7% / 0.73 / 183 | 2.8% / 0.65 / 183 | 17.9% / 1.94 / 142 |
| 203 | 8.6% / 1.09 / 195 | 4.6% / 0.83 / 193 | 5.7% / 0.55 / 204 | 5.5% / 0.84 / 196 | 27.3% / 2.04 / 178 |
| 204 | 20.2% / 1.62 / 377 | 6.1% / 0.93 / 370 | 4.9% / 0.44 / 418 | 12.4% / 1.46 / 386 | 17.7% / 1.19 / 364 |
| 205 | -0.8% / -0.35 / 38 | 5.2% / 1.85 / 39 | 5.0% / 1.30 / 27 | 5.0% / 1.87 / 45 | 1.6% / 0.44 / 40 |
| 206 | 9.8% / 1.23 / 176 | 4.8% / 0.90 / 179 | 7.1% / 0.64 / 201 | 8.8% / 1.29 / 194 | 18.2% / 1.71 / 163 |
| 207 | 7.6% / 0.73 / 440 | 9.3% / 1.28 / 425 | 11.7% / 0.99 / 465 | 9.4% / 1.10 / 447 | 22.3% / 1.38 / 421 |
| 208 | 11.2% / 1.34 / 190 | 1.0% / 0.18 / 181 | 4.4% / 0.46 / 204 | 9.2% / 1.22 / 201 | 25.8% / 1.95 / 169 |
| 209 | 19.4% / 1.56 / 382 | 3.8% / 0.59 / 381 | 4.6% / 0.42 / 430 | 11.2% / 1.31 / 396 | 20.9% / 1.34 / 373 |
| 210 | 7.2% / 0.99 / 135 | 9.7% / 1.86 / 122 | 8.0% / 0.88 / 152 | 5.3% / 0.95 / 139 | 14.0% / 1.30 / 109 |
| 211 | 11.7% / 1.49 / 174 | 5.3% / 0.98 / 162 | 5.0% / 0.57 / 188 | 7.8% / 1.27 / 173 | 15.9% / 1.31 / 147 |
| 212 | 9.3% / 1.24 / 169 | 4.3% / 0.81 / 172 | 5.0% / 0.52 / 190 | 9.6% / 1.41 / 183 | 16.4% / 1.60 / 155 |
| 213 | 8.7% / 1.18 / 148 | 7.7% / 1.48 / 143 | 5.8% / 0.67 / 168 | 6.0% / 1.11 / 152 | 13.5% / 1.24 / 128 |
| 214 | 9.0% / 0.83 / 471 | 6.4% / 0.90 / 460 | 10.7% / 0.88 / 497 | 7.1% / 0.86 / 486 | 27.6% / 1.64 / 468 |
| 215 | 0.8% / 0.29 / 60 | 4.6% / 1.40 / 52 | 5.4% / 1.39 / 45 | 8.0% / 2.29 / 64 | 3.4% / 0.69 / 57 |
| 216 | 19.6% / 1.66 / 442 | 5.6% / 0.90 / 429 | -2.9% / -0.20 / 491 | 5.1% / 0.76 / 458 | 34.9% / 2.14 / 440 |
| 217 | -0.9% / -0.28 / 33 | 1.8% / 0.59 / 39 | 3.9% / 1.05 / 26 | 4.3% / 1.71 / 36 | 8.7% / 2.28 / 23 |
| 218 | 17.4% / 1.95 / 211 | 3.4% / 0.60 / 201 | 4.3% / 0.40 / 236 | 8.5% / 1.21 / 220 | 18.4% / 1.53 / 194 |
| 219 | 10.9% / 1.57 / 134 | 5.8% / 1.24 / 135 | 4.7% / 0.58 / 157 | 8.0% / 1.64 / 146 | 11.9% / 1.24 / 122 |
| 220 | 9.0% / 1.00 / 205 | 2.8% / 0.45 / 205 | 5.0% / 0.45 / 223 | 5.2% / 0.68 / 213 | 30.7% / 2.06 / 192 |
| 221 | 15.0% / 1.30 / 333 | 3.0% / 0.49 / 319 | 3.7% / 0.35 / 344 | 14.5% / 1.75 / 344 | 19.0% / 1.28 / 303 |
| 222 | 12.5% / 1.30 / 401 | 9.1% / 1.49 / 387 | -1.0% / -0.04 / 450 | 8.0% / 1.17 / 421 | 22.1% / 1.67 / 391 |
| 223 | 20.3% / 1.51 / 359 | 4.2% / 0.62 / 355 | 14.0% / 0.98 / 366 | 7.1% / 0.86 / 358 | 18.8% / 1.12 / 337 |
| 224 | -0.4% / -0.18 / 39 | 4.9% / 1.70 / 39 | 3.1% / 1.16 / 29 | 4.7% / 1.90 / 47 | 1.3% / 0.37 / 40 |
| 225 | 9.4% / 1.26 / 170 | 3.8% / 0.72 / 173 | 3.6% / 0.39 / 191 | 8.8% / 1.31 / 183 | 16.3% / 1.59 / 156 |
| 226 | 7.7% / 1.10 / 140 | 6.3% / 1.26 / 140 | 4.6% / 0.56 / 159 | 7.5% / 1.44 / 149 | 11.4% / 1.17 / 123 |
| 227 | 12.1% / 1.41 / 209 | 5.1% / 0.91 / 198 | 5.6% / 0.49 / 229 | 10.1% / 1.44 / 214 | 17.9% / 1.46 / 195 |
| 228 | 6.7% / 0.85 / 204 | 4.7% / 0.83 / 188 | 4.3% / 0.40 / 220 | 4.7% / 0.73 / 209 | 28.6% / 2.34 / 183 |
| 229 | 0.9% / 0.15 / 178 | 3.6% / 0.62 / 166 | 7.8% / 0.76 / 183 | 4.5% / 0.60 / 183 | 34.6% / 2.63 / 155 |
| 230 | 5.3% / 0.72 / 150 | 4.1% / 0.73 / 143 | 7.3% / 0.73 / 165 | 7.2% / 1.02 / 161 | 22.5% / 1.93 / 131 |
| 231 | 19.2% / 1.45 / 358 | 5.1% / 0.75 / 350 | 12.9% / 0.92 / 361 | 6.7% / 0.82 / 356 | 19.5% / 1.15 / 336 |
| 232 | 7.1% / 0.91 / 198 | 3.2% / 0.58 / 195 | 4.7% / 0.47 / 206 | 5.0% / 0.77 / 199 | 28.0% / 2.09 / 183 |
| 233 | 6.9% / 0.89 / 155 | 6.9% / 1.22 / 150 | 3.0% / 0.36 / 175 | 8.9% / 1.57 / 153 | 15.9% / 1.41 / 130 |
| 234 | 21.7% / 1.73 / 320 | 3.6% / 0.53 / 315 | 12.1% / 0.88 / 339 | 5.8% / 0.71 / 337 | 20.9% / 1.28 / 299 |
| 235 | -0.1% / -0.03 / 38 | 2.0% / 0.65 / 42 | 6.8% / 1.41 / 26 | 3.4% / 1.35 / 39 | 7.0% / 1.93 / 27 |
| 236 | 21.5% / 1.71 / 321 | 3.4% / 0.51 / 319 | 11.8% / 0.86 / 344 | 5.5% / 0.68 / 338 | 21.1% / 1.29 / 301 |
| 237 | 12.4% / 1.29 / 401 | 8.5% / 1.39 / 388 | -1.2% / -0.06 / 452 | 7.2% / 1.06 / 422 | 22.1% / 1.66 / 392 |
| 238 | 6.1% / 1.45 / 78 | 5.9% / 1.65 / 85 | 8.0% / 1.38 / 86 | 5.0% / 1.47 / 84 | -1.7% / -0.29 / 81 |
| 239 | 17.4% / 1.44 / 341 | 2.0% / 0.34 / 335 | 4.5% / 0.41 / 357 | 12.7% / 1.64 / 346 | 18.8% / 1.26 / 318 |
| 240 | 12.9% / 1.16 / 361 | 5.9% / 0.86 / 347 | 14.8% / 1.15 / 364 | 6.1% / 0.74 / 362 | 24.3% / 1.43 / 344 |
| 241 | 11.6% / 1.82 / 154 | 2.1% / 0.54 / 172 | 6.6% / 0.85 / 176 | 0.7% / 0.18 / 182 | 16.1% / 1.57 / 182 |
| 242 | 19.3% / 1.63 / 442 | 5.1% / 0.82 / 430 | -2.7% / -0.18 / 493 | 3.9% / 0.60 / 459 | 31.2% / 2.00 / 441 |
| 243 | 7.3% / 0.83 / 367 | 11.2% / 1.88 / 343 | 1.6% / 0.22 / 406 | 11.6% / 1.81 / 362 | 11.7% / 1.04 / 342 |
| 244 | 6.0% / 0.82 / 144 | 5.3% / 0.98 / 137 | 7.7% / 0.79 / 155 | 7.9% / 1.23 / 151 | 17.1% / 1.54 / 124 |
| 245 | 16.4% / 1.42 / 366 | 5.7% / 0.85 / 366 | 11.8% / 0.92 / 386 | 3.4% / 0.45 / 372 | 25.1% / 1.45 / 359 |
| 246 | 0.9% / 0.20 / 52 | 3.4% / 0.77 / 60 | 7.7% / 1.08 / 57 | 6.0% / 1.39 / 51 | 10.9% / 1.63 / 37 |
| 247 | 5.8% / 0.77 / 144 | 8.5% / 1.50 / 129 | 6.1% / 0.67 / 159 | 5.3% / 0.92 / 143 | 16.1% / 1.43 / 113 |
| 248 | 5.5% / 1.08 / 119 | 5.9% / 1.49 / 111 | 10.3% / 1.50 / 124 | 7.2% / 1.85 / 117 | 0.5% / 0.11 / 114 |
| 249 | 17.0% / 1.94 / 185 | 5.2% / 0.92 / 193 | -0.4% / 0.02 / 206 | 1.9% / 0.34 / 197 | 22.1% / 1.71 / 185 |
| 250 | 6.3% / 0.73 / 370 | 11.1% / 1.84 / 344 | 2.6% / 0.32 / 405 | 11.7% / 1.82 / 362 | 11.5% / 1.02 / 343 |
| 251 | 10.5% / 1.00 / 371 | 2.7% / 0.42 / 370 | 9.6% / 0.82 / 392 | 10.0% / 1.24 / 389 | 22.3% / 1.39 / 353 |
| 252 | 17.1% / 1.96 / 186 | 4.7% / 0.84 / 194 | -1.4% / -0.08 / 207 | 1.9% / 0.35 / 197 | 21.5% / 1.65 / 186 |
| 253 | 12.9% / 1.21 / 357 | 4.4% / 0.67 / 354 | 11.4% / 0.96 / 377 | 9.5% / 1.17 / 373 | 16.6% / 1.12 / 333 |
| 254 | 15.6% / 1.68 / 211 | 5.9% / 0.99 / 223 | 3.1% / 0.34 / 241 | 4.1% / 0.64 / 219 | 19.1% / 1.45 / 215 |
| 255 | 18.7% / 1.93 / 207 | 6.4% / 1.04 / 215 | -2.5% / -0.17 / 235 | 2.5% / 0.41 / 216 | 24.1% / 1.80 / 207 |
| 256 | 8.8% / 0.98 / 206 | 2.4% / 0.40 / 206 | 3.6% / 0.34 / 225 | 5.1% / 0.67 / 213 | 30.3% / 2.02 / 193 |
| 257 | 9.6% / 0.92 / 392 | 11.0% / 1.57 / 386 | 5.8% / 0.54 / 412 | 10.5% / 1.23 / 410 | 15.4% / 1.06 / 378 |
| 258 | -1.5% / -0.65 / 25 | 1.8% / 0.63 / 33 | 4.0% / 1.09 / 21 | 4.0% / 1.60 / 28 | 7.0% / 1.97 / 17 |
| 259 | 12.9% / 1.63 / 143 | -0.1% / -0.01 / 156 | 3.6% / 0.49 / 167 | -0.1% / 0.00 / 173 | 24.2% / 2.09 / 168 |
| 260 | 8.2% / 0.84 / 320 | 6.4% / 1.02 / 310 | 11.5% / 1.03 / 330 | 10.8% / 1.51 / 316 | 11.3% / 0.88 / 292 |
| 261 | 15.6% / 1.64 / 232 | 4.4% / 0.74 / 237 | 3.0% / 0.33 / 258 | 5.8% / 0.84 / 236 | 16.5% / 1.23 / 233 |
| 262 | 2.5% / 0.31 / 267 | 2.9% / 0.54 / 250 | 12.1% / 1.08 / 286 | 1.7% / 0.29 / 278 | 26.4% / 1.83 / 284 |
| 263 | 18.4% / 1.90 / 208 | 5.6% / 0.93 / 216 | -2.4% / -0.16 / 236 | 2.4% / 0.39 / 216 | 24.4% / 1.81 / 208 |
| 264 | 11.7% / 1.02 / 397 | 3.9% / 0.56 / 390 | 15.6% / 1.15 / 428 | 1.5% / 0.20 / 402 | 29.5% / 1.65 / 387 |
| 265 | 6.3% / 0.70 / 306 | 8.8% / 1.36 / 293 | 8.2% / 0.75 / 311 | 13.4% / 1.78 / 305 | 10.5% / 0.86 / 273 |
| 266 | 7.0% / 0.83 / 220 | 3.0% / 0.58 / 216 | 10.7% / 1.02 / 244 | 2.7% / 0.47 / 235 | 20.1% / 1.54 / 237 |
| 267 | 6.0% / 0.88 / 249 | 4.8% / 1.02 / 243 | 8.6% / 1.07 / 276 | 4.7% / 0.91 / 262 | 12.2% / 1.16 / 266 |
| 268 | -1.5% / -0.17 / 156 | 4.2% / 0.78 / 149 | 6.8% / 0.75 / 163 | 4.9% / 0.81 / 157 | 23.9% / 2.10 / 127 |
| 269 | 9.7% / 0.93 / 394 | 10.4% / 1.48 / 391 | 5.4% / 0.50 / 419 | 10.3% / 1.23 / 412 | 14.5% / 1.01 / 382 |
| 270 | 11.1% / 0.97 / 396 | 4.7% / 0.68 / 386 | 13.6% / 1.03 / 423 | 2.2% / 0.28 / 399 | 29.5% / 1.64 / 386 |
| 271 | 9.3% / 0.88 / 423 | 5.9% / 0.84 / 423 | 14.8% / 1.17 / 454 | 5.1% / 0.62 / 428 | 18.2% / 1.17 / 406 |
| 272 | 4.4% / 0.55 / 188 | 3.6% / 0.60 / 177 | 4.4% / 0.45 / 196 | 9.8% / 1.24 / 191 | 21.2% / 1.58 / 170 |
| 273 | 9.1% / 0.86 / 422 | 6.6% / 0.94 / 418 | 13.7% / 1.10 / 449 | 5.4% / 0.66 / 425 | 18.2% / 1.16 / 405 |
| 274 | 10.0% / 1.45 / 70 | 1.7% / 0.46 / 75 | 3.0% / 0.47 / 65 | 7.1% / 1.60 / 94 | 5.7% / 0.78 / 83 |
| 275 | 5.7% / 0.70 / 183 | 3.5% / 0.60 / 175 | 4.4% / 0.46 / 184 | 12.3% / 1.66 / 180 | 16.4% / 1.28 / 163 |
| 276 | 7.7% / 1.04 / 229 | 2.5% / 0.55 / 230 | 5.5% / 0.64 / 256 | 1.8% / 0.37 / 249 | 22.4% / 1.82 / 248 |
| 277 | 0.6% / 0.12 / 168 | 7.5% / 1.30 / 154 | 6.4% / 0.66 / 173 | 3.2% / 0.50 / 165 | 22.2% / 1.83 / 134 |
| 278 | 8.0% / 0.98 / 170 | 7.2% / 1.33 / 159 | 4.2% / 0.47 / 179 | 8.9% / 1.35 / 165 | 13.5% / 1.10 / 147 |
| 279 | 4.7% / 1.30 / 78 | 4.2% / 1.24 / 84 | 1.5% / 0.35 / 77 | 3.9% / 1.13 / 109 | 4.6% / 0.79 / 93 |
| 280 | 1.2% / 0.32 / 52 | 5.2% / 1.34 / 61 | 3.9% / 0.68 / 60 | 2.3% / 0.73 / 56 | 11.3% / 1.94 / 37 |
| 281 | 5.8% / 0.62 / 250 | 1.2% / 0.24 / 237 | 13.9% / 1.26 / 271 | -1.9% / -0.26 / 262 | 26.3% / 1.78 / 260 |
| 282 | 10.4% / 1.79 / 163 | 5.9% / 1.38 / 176 | 2.8% / 0.45 / 189 | 3.2% / 0.73 / 193 | 3.3% / 0.43 / 192 |
| 283 | 3.0% / 0.67 / 63 | 4.0% / 1.01 / 72 | 4.5% / 0.76 / 71 | 3.0% / 0.87 / 70 | 9.9% / 1.59 / 48 |
| 284 | 15.1% / 1.71 / 212 | 4.3% / 0.76 / 214 | -2.5% / -0.19 / 231 | 6.4% / 1.00 / 217 | 16.4% / 1.26 / 211 |
| 285 | 3.9% / 0.54 / 164 | 4.9% / 0.94 / 152 | 6.7% / 0.75 / 170 | 7.1% / 1.24 / 160 | 9.9% / 0.90 / 142 |
| 286 | 5.3% / 0.58 / 300 | 3.6% / 0.58 / 295 | 12.0% / 1.04 / 304 | 14.5% / 1.98 / 286 | 10.8% / 0.80 / 267 |
| 287 | -1.3% / -0.11 / 294 | 7.3% / 1.32 / 273 | 9.5% / 1.07 / 309 | 4.4% / 0.74 / 315 | 20.2% / 1.61 / 311 |
| 288 | 5.6% / 0.62 / 301 | 2.8% / 0.46 / 299 | 13.3% / 1.14 / 309 | 13.8% / 1.91 / 289 | 10.7% / 0.80 / 268 |
| 289 | 3.3% / 0.47 / 306 | 4.5% / 0.90 / 285 | 7.8% / 0.93 / 328 | 6.2% / 1.08 / 329 | 15.5% / 1.36 / 324 |
| 290 | 8.2% / 0.99 / 281 | 1.6% / 0.33 / 266 | 3.5% / 0.41 / 304 | 1.9% / 0.35 / 298 | 24.9% / 1.89 / 298 |
| 291 | 20.0% / 2.09 / 203 | 3.4% / 0.58 / 198 | 0.5% / 0.10 / 214 | 1.7% / 0.29 / 207 | 20.7% / 1.49 / 196 |
| 292 | 16.8% / 1.82 / 204 | 0.6% / 0.12 / 193 | 0.2% / 0.08 / 222 | 5.0% / 0.74 / 216 | 24.7% / 1.82 / 188 |
| 293 | 11.3% / 1.34 / 211 | 4.8% / 0.85 / 216 | -2.6% / -0.20 / 227 | 9.3% / 1.41 / 212 | 17.6% / 1.33 / 211 |
| 294 | -1.7% / -0.35 / 52 | 4.0% / 1.02 / 60 | 7.1% / 1.09 / 60 | 2.2% / 0.57 / 53 | 12.6% / 2.02 / 37 |
| 295 | 18.8% / 2.02 / 181 | 6.1% / 1.06 / 181 | 1.8% / 0.20 / 196 | -0.1% / 0.02 / 188 | 18.9% / 1.47 / 177 |
| 296 | 0.5% / 0.12 / 62 | 2.3% / 0.54 / 71 | 7.8% / 1.07 / 68 | 6.8% / 1.49 / 63 | 11.5% / 1.55 / 48 |
| 297 | 2.2% / 0.63 / 34 | 4.5% / 1.16 / 45 | 5.6% / 1.02 / 45 | 3.9% / 1.03 / 39 | 4.0% / 0.74 / 24 |
| 298 | 9.7% / 1.06 / 214 | -0.4% / -0.05 / 213 | -2.1% / -0.20 / 240 | 1.3% / 0.26 / 236 | 29.1% / 2.17 / 225 |
| 299 | 2.8% / 0.60 / 127 | 5.7% / 1.44 / 117 | 7.3% / 1.24 / 132 | 7.4% / 1.92 / 123 | 2.5% / 0.39 / 121 |
| 300 | 5.6% / 1.35 / 83 | 6.6% / 1.80 / 87 | 4.4% / 0.91 / 91 | 5.4% / 1.62 / 89 | -1.6% / -0.27 / 85 |
| 301 | -0.5% / -0.06 / 74 | 2.7% / 0.65 / 76 | 9.6% / 1.30 / 76 | 1.3% / 0.31 / 75 | 13.3% / 1.84 / 59 |
| 302 | 10.2% / 1.15 / 203 | 1.5% / 0.30 / 203 | 11.3% / 1.12 / 230 | -0.3% / -0.01 / 220 | 20.7% / 1.53 / 215 |
| 303 | 13.1% / 1.52 / 178 | 2.6% / 0.48 / 176 | 1.3% / 0.16 / 203 | 3.7% / 0.57 / 196 | 20.2% / 1.74 / 169 |
| 304 | 1.5% / 0.42 / 72 | 4.5% / 1.22 / 77 | 6.3% / 1.15 / 82 | 4.5% / 1.32 / 83 | 1.6% / 0.29 / 71 |
| 305 | -1.4% / -0.12 / 287 | 6.8% / 1.23 / 268 | 8.1% / 0.92 / 302 | 5.0% / 0.83 / 308 | 17.5% / 1.45 / 299 |
| 306 | -0.2% / -0.06 / 34 | 3.9% / 1.15 / 45 | 4.6% / 0.99 / 45 | 0.9% / 0.36 / 40 | 7.3% / 1.45 / 24 |
| 307 | 9.3% / 0.77 / 376 | 3.0% / 0.43 / 351 | 12.9% / 0.89 / 377 | 8.6% / 0.94 / 373 | 20.9% / 1.22 / 345 |
| 308 | 1.8% / 0.32 / 91 | 3.9% / 0.86 / 107 | 1.4% / 0.20 / 102 | 3.8% / 0.65 / 98 | 19.5% / 1.95 / 92 |
| 309 | -2.5% / -0.65 / 38 | 1.8% / 0.55 / 42 | 8.1% / 1.59 / 26 | 2.6% / 0.94 / 38 | 7.6% / 1.97 / 27 |
| 310 | 15.7% / 1.20 / 379 | 2.9% / 0.42 / 371 | 7.6% / 0.56 / 401 | 6.4% / 0.74 / 382 | 20.9% / 1.23 / 359 |
| 311 | 5.7% / 1.10 / 60 | 3.3% / 0.72 / 79 | 3.1% / 0.35 / 67 | 2.9% / 0.55 / 66 | 12.9% / 1.37 / 64 |
| 312 | 2.3% / 0.49 / 74 | 4.4% / 1.07 / 77 | 6.3% / 0.93 / 76 | 1.3% / 0.36 / 81 | 6.1% / 1.04 / 59 |
| 313 | -0.2% / -0.02 / 60 | 5.0% / 1.34 / 64 | 7.3% / 1.11 / 62 | 0.3% / 0.10 / 64 | 6.4% / 1.16 / 47 |
| 314 | 3.8% / 0.80 / 64 | -0.6% / -0.14 / 75 | 3.8% / 0.51 / 63 | 2.7% / 0.72 / 75 | 12.2% / 2.09 / 61 |
| 315 | -1.1% / -0.29 / 34 | 4.5% / 1.24 / 45 | 5.8% / 1.16 / 45 | 1.5% / 0.53 / 39 | 6.9% / 1.30 / 24 |
| 316 | 7.3% / 1.18 / 160 | 8.9% / 1.84 / 174 | 4.1% / 0.62 / 184 | 3.6% / 0.72 / 188 | 0.8% / 0.13 / 185 |
| 317 | 13.3% / 1.77 / 145 | 3.5% / 0.74 / 155 | 2.6% / 0.33 / 162 | -1.9% / -0.34 / 161 | 14.4% / 1.30 / 163 |
| 318 | 15.2% / 1.60 / 130 | 0.5% / 0.12 / 135 | 8.6% / 0.81 / 147 | 0.4% / 0.09 / 151 | 9.9% / 0.87 / 143 |
| 319 | 3.7% / 0.77 / 69 | -0.4% / -0.10 / 80 | 4.4% / 0.55 / 72 | 3.0% / 0.75 / 81 | 11.1% / 1.78 / 72 |
| 320 | 2.7% / 0.53 / 92 | 2.7% / 0.64 / 111 | -1.7% / -0.19 / 102 | 0.2% / 0.07 / 102 | 21.1% / 2.35 / 93 |
| 321 | 5.3% / 0.84 / 104 | 3.4% / 0.75 / 126 | 0.3% / 0.07 / 116 | -0.5% / -0.08 / 116 | 18.9% / 1.90 / 118 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_0d34` | 124 | 0.82 | 0.89/0.94 | 0.85/0.90 |
| 1 | `cfg_636e` | 14 | 0.86 | 0.91/0.96 | 0.88/0.93 |
| 2 | `cfg_8201` | 32 | 0.82 | 0.89/0.94 | 0.85/0.90 |
| 3 | `cfg_2dfe` | 3 | 0.86 | 0.87/0.90 | 0.71/0.78 |
| 4 | `cfg_6f31` | 13 | 0.87 | 0.89/0.95 | 0.82/0.91 |
| 5 | `cfg_f8f1` | 16 | 0.85 | 0.93/0.96 | 0.87/0.93 |
| 6 | `cfg_030c` | 17 | 0.84 | 0.85/0.93 | 0.76/0.88 |
| 7 | `cfg_e9e0` | 12 | 0.85 | 0.90/0.94 | 0.85/0.92 |
| 8 | `cfg_18f9` | 29 | 0.83 | 0.87/0.95 | 0.84/0.95 |
| 9 | `cfg_d58e` | 40 | 0.84 | 0.93/0.96 | 0.90/0.95 |
| 10 | `cfg_ca25` | 30 | 0.82 | 0.89/0.94 | 0.84/0.92 |
| 11 | `cfg_1394` | 23 | 0.81 | 0.88/0.93 | 0.80/0.89 |
| 12 | `cfg_e459` | 24 | 0.82 | 0.83/0.91 | 0.77/0.89 |
| 13 | `cfg_e5f1` | 48 | 0.89 | 0.92/0.97 | 0.90/0.95 |
| 14 | `cfg_346e` | 51 | 0.81 | 0.90/0.95 | 0.90/0.91 |
| 15 | `cfg_cabe` | 4 | 0.87 | 0.88/0.90 | 0.77/0.80 |
| 16 | `cfg_35b1` | 8 | 0.87 | 0.94/0.95 | 0.90/0.94 |
| 17 | `cfg_54b3` | 12 | 0.90 | 0.93/0.96 | 0.84/0.92 |
| 18 | `cfg_1c47` | 20 | 0.81 | 0.82/0.91 | 0.68/0.79 |
| 19 | `cfg_c0f3` | 23 | 0.86 | 0.88/0.93 | 0.81/0.89 |
| 20 | `cfg_1912` | 50 | 0.87 | 0.92/0.95 | 0.86/0.94 |
| 21 | `cfg_406b` | 12 | 0.84 | 0.91/0.93 | 0.85/0.88 |
| 22 | `cfg_849e` | 20 | 0.86 | 0.93/0.96 | 0.86/0.91 |
| 23 | `cfg_473d` | 68 | 0.82 | 0.89/0.94 | 0.85/0.90 |
| 24 | `cfg_216f` | 40 | 0.83 | 0.88/0.93 | 0.89/0.97 |
| 25 | `cfg_dd5d` | 12 | 0.85 | 0.90/0.95 | 0.81/0.89 |
| 26 | `cfg_d470` | 12 | 0.85 | 0.91/0.94 | 0.85/0.90 |
| 27 | `cfg_5851` | 23 | 0.81 | 0.86/0.92 | 0.80/0.89 |
| 28 | `cfg_051d` | 12 | 0.80 | 0.93/0.96 | 0.86/0.92 |
| 29 | `cfg_9506` | 8 | 0.91 | 0.94/0.95 | 0.89/0.92 |
| 30 | `cfg_c2c9` | 12 | 0.84 | 0.91/0.94 | 0.83/0.91 |
| 31 | `cfg_e096` | 16 | 0.86 | 0.87/0.93 | 0.86/0.91 |
| 32 | `cfg_2ea9` | 40 | 0.84 | 0.94/0.97 | 0.91/0.94 |
| 33 | `cfg_0893` | 5 | 0.91 | 0.94/0.97 | 0.93/0.93 |
| 34 | `cfg_9eed` | 44 | 0.80 | 0.90/0.95 | 0.83/0.92 |
| 35 | `cfg_5ed8` | 8 | 0.88 | 0.94/0.97 | 0.93/0.95 |
| 36 | `cfg_91ca` | 120 | 0.83 | 0.90/0.95 | 0.85/0.93 |
| 37 | `cfg_e7ce` | 38 | 0.94 | 0.96/0.98 | 0.94/0.98 |
| 38 | `cfg_c615` | 19 | 0.81 | 0.91/0.95 | 0.87/0.92 |
| 39 | `cfg_1b97` | 19 | 0.82 | 0.83/0.91 | 0.77/0.86 |
| 40 | `cfg_48b8` | 18 | 0.82 | 0.90/0.95 | 0.84/0.92 |
| 41 | `cfg_d697` | 24 | 0.85 | 0.85/0.92 | 0.79/0.89 |
| 42 | `cfg_06f3` | 10 | 0.87 | 0.92/0.94 | 0.82/0.89 |
| 43 | `cfg_06ff` | 16 | 0.85 | 0.91/0.95 | 0.84/0.92 |
| 44 | `cfg_1062` | 9 | 0.84 | 0.94/0.96 | 0.89/0.95 |
| 45 | `cfg_bf4f` | 18 | 0.87 | 0.89/0.93 | 0.86/0.92 |
| 46 | `cfg_07a8` | 6 | 0.89 | 0.92/0.97 | 0.91/0.96 |
| 47 | `cfg_1796` | 32 | 0.85 | 0.92/0.94 | 0.89/0.93 |
| 48 | `cfg_93cf` | 40 | 0.81 | 0.90/0.94 | 0.85/0.92 |
| 49 | `cfg_1030` | 8 | 0.92 | 0.95/0.96 | 0.90/0.92 |
| 50 | `cfg_07ea` | 20 | 0.83 | 0.91/0.96 | 0.86/0.93 |
| 51 | `cfg_95c4` | 12 | 0.90 | 0.95/0.97 | 0.90/0.95 |
| 52 | `cfg_157d` | 38 | 0.87 | 0.92/0.95 | 0.91/0.95 |
| 53 | `cfg_6cde` | 22 | 0.87 | 0.87/0.96 | 0.84/0.96 |
| 54 | `cfg_093c` | 20 | 0.87 | 0.93/0.96 | 0.89/0.94 |
| 55 | `cfg_9064` | 6 | 0.90 | 0.95/0.99 | 0.90/0.97 |
| 56 | `cfg_4a74` | 17 | 0.86 | 0.85/0.91 | 0.79/0.89 |
| 57 | `cfg_c9c4` | 14 | 0.88 | 0.88/0.93 | 0.87/0.91 |
| 58 | `cfg_1048` | 23 | 0.85 | 0.90/0.94 | 0.85/0.92 |
| 59 | `cfg_1a7b` | 34 | 0.89 | 0.92/0.94 | 0.90/0.95 |
| 60 | `cfg_af7e` | 4 | 0.94 | 0.96/0.96 | 0.94/0.95 |
| 61 | `cfg_5fe0` | 8 | 0.87 | 0.94/0.95 | 0.90/0.94 |
| 62 | `cfg_5121` | 6 | 0.88 | 0.95/0.99 | 0.91/0.97 |
| 63 | `cfg_ca34` | 20 | 0.85 | 0.90/0.94 | 0.85/0.90 |
| 64 | `cfg_4067` | 16 | 0.84 | 0.86/0.95 | 0.77/0.92 |
| 65 | `cfg_0ccc` | 4 | 0.91 | 0.96/0.96 | 0.95/0.96 |
| 66 | `cfg_0cdc` | 4 | 0.84 | 0.86/0.93 | 0.67/0.78 |
| 67 | `cfg_503f` | 16 | 0.84 | 0.93/0.96 | 0.89/0.93 |
| 68 | `cfg_a21d` | 21 | 0.82 | 0.90/0.96 | 0.88/0.95 |
| 69 | `cfg_7ae9` | 24 | 0.84 | 0.86/0.92 | 0.79/0.88 |
| 70 | `cfg_92cf` | 16 | 0.82 | 0.90/0.95 | 0.84/0.91 |
| 71 | `cfg_a444` | 24 | 0.85 | 0.86/0.92 | 0.79/0.89 |
| 72 | `cfg_876a` | 24 | 0.81 | 0.88/0.93 | 0.80/0.88 |
| 73 | `cfg_7086` | 22 | 0.80 | 0.87/0.93 | 0.79/0.87 |
| 74 | `cfg_108a` | 4 | 0.81 | 0.89/0.94 | 0.75/0.84 |
| 75 | `cfg_ed31` | 8 | 0.88 | 0.88/0.92 | 0.89/0.94 |
| 76 | `cfg_4462` | 18 | 0.90 | 0.94/0.97 | 0.94/0.97 |
| 77 | `cfg_740a` | 44 | 0.81 | 0.85/0.93 | 0.78/0.87 |
| 78 | `cfg_8589` | 12 | 0.83 | 0.88/0.93 | 0.80/0.88 |
| 79 | `cfg_6725` | 12 | 0.85 | 0.92/0.95 | 0.88/0.93 |
| 80 | `cfg_f281` | 6 | 0.90 | 0.95/0.97 | 0.92/0.96 |
| 81 | `cfg_d844` | 12 | 0.87 | 0.92/0.95 | 0.85/0.91 |
| 82 | `cfg_e861` | 4 | 0.85 | 0.78/0.80 | 0.61/0.69 |
| 83 | `cfg_12d9` | 4 | 0.85 | 0.88/0.89 | 0.71/0.79 |
| 84 | `cfg_1301` | 3 | 0.89 | 0.93/0.94 | 0.79/0.84 |
| 85 | `cfg_f887` | 22 | 0.82 | 0.81/0.93 | 0.67/0.87 |
| 86 | `cfg_ae13` | 38 | 0.82 | 0.89/0.95 | 0.88/0.95 |
| 87 | `cfg_13da` | 16 | 0.89 | 0.94/0.96 | 0.89/0.93 |
| 88 | `cfg_ef23` | 28 | 0.82 | 0.84/0.93 | 0.73/0.84 |
| 89 | `cfg_8501` | 20 | 0.83 | 0.80/0.89 | 0.74/0.86 |
| 90 | `cfg_5472` | 12 | 0.88 | 0.90/0.93 | 0.81/0.88 |
| 91 | `cfg_9bf4` | 6 | 0.81 | 0.81/0.86 | 0.61/0.72 |
| 92 | `cfg_6ff0` | 24 | 0.80 | 0.90/0.95 | 0.82/0.90 |
| 93 | `cfg_1912` | 12 | 0.86 | 0.90/0.95 | 0.81/0.91 |
| 94 | `cfg_ae58` | 8 | 0.87 | 0.91/0.95 | 0.86/0.91 |
| 95 | `cfg_e9e5` | 6 | 0.94 | 0.97/0.97 | 0.94/0.95 |
| 96 | `cfg_bfe1` | 20 | 0.86 | 0.84/0.87 | 0.81/0.87 |
| 97 | `cfg_b285` | 10 | 0.86 | 0.88/0.97 | 0.80/0.92 |
| 98 | `cfg_7c26` | 24 | 0.80 | 0.87/0.94 | 0.81/0.91 |
| 99 | `cfg_3e03` | 5 | 0.91 | 0.91/0.93 | 0.88/0.91 |
| 100 | `cfg_bf75` | 12 | 0.86 | 0.92/0.96 | 0.84/0.92 |
| 101 | `cfg_c095` | 16 | 0.81 | 0.86/0.94 | 0.78/0.87 |
| 102 | `cfg_63bd` | 6 | 0.87 | 0.85/0.93 | 0.77/0.85 |
| 103 | `cfg_a7e6` | 12 | 0.85 | 0.85/0.91 | 0.81/0.90 |
| 104 | `cfg_86b9` | 8 | 0.91 | 0.95/0.96 | 0.93/0.96 |
| 105 | `cfg_4b96` | 8 | 0.85 | 0.94/0.95 | 0.90/0.93 |
| 106 | `cfg_a338` | 9 | 0.87 | 0.87/0.92 | 0.84/0.93 |
| 107 | `cfg_2d89` | 6 | 0.95 | 0.97/0.99 | 0.92/0.97 |
| 108 | `cfg_24ec` | 6 | 0.88 | 0.82/0.94 | 0.72/0.89 |
| 109 | `cfg_25db` | 1 | n/a | n/a/n/a | n/a/n/a |
| 110 | `cfg_703c` | 2 | 0.93 | 0.95/0.95 | 0.80/0.80 |
| 111 | `cfg_26f2` | 12 | 0.87 | 0.92/0.94 | 0.86/0.91 |
| 112 | `cfg_819e` | 2 | 0.87 | 0.88/0.88 | 0.80/0.80 |
| 113 | `cfg_d5fa` | 6 | 0.91 | 0.95/0.98 | 0.90/0.96 |
| 114 | `cfg_b910` | 12 | 0.85 | 0.91/0.95 | 0.82/0.89 |
| 115 | `cfg_f6ca` | 12 | 0.82 | 0.92/0.95 | 0.85/0.92 |
| 116 | `cfg_cc8f` | 9 | 0.82 | 0.90/0.94 | 0.88/0.93 |
| 117 | `cfg_66ad` | 4 | 0.93 | 0.97/0.97 | 0.97/0.97 |
| 118 | `cfg_3123` | 12 | 0.89 | 0.93/0.96 | 0.87/0.93 |
| 119 | `cfg_5024` | 17 | 0.81 | 0.76/0.90 | 0.74/0.84 |
| 120 | `cfg_4140` | 18 | 0.82 | 0.86/0.94 | 0.77/0.88 |
| 121 | `cfg_d0a4` | 8 | 0.83 | 0.90/0.95 | 0.79/0.90 |
| 122 | `cfg_2e58` | 8 | 0.84 | 0.93/0.95 | 0.89/0.93 |
| 123 | `cfg_2c4f` | 1 | n/a | n/a/n/a | n/a/n/a |
| 124 | `cfg_881d` | 7 | 0.89 | 0.88/0.92 | 0.87/0.92 |
| 125 | `cfg_5b28` | 6 | 0.85 | 0.92/0.97 | 0.87/0.95 |
| 126 | `cfg_de98` | 2 | 0.92 | 0.95/0.95 | 0.93/0.93 |
| 127 | `cfg_4054` | 2 | 0.90 | 0.92/0.92 | 0.69/0.69 |
| 128 | `cfg_e95b` | 10 | 0.83 | 0.76/0.97 | 0.61/0.94 |
| 129 | `cfg_b10e` | 6 | 0.84 | 0.95/0.97 | 0.90/0.95 |
| 130 | `cfg_a5f2` | 12 | 0.83 | 0.92/0.95 | 0.86/0.91 |
| 131 | `cfg_613c` | 2 | 0.88 | 0.91/0.91 | 0.79/0.79 |
| 132 | `cfg_3c30` | 2 | 0.92 | 0.87/0.87 | 0.66/0.66 |
| 133 | `cfg_f627` | 13 | 0.84 | 0.91/0.95 | 0.82/0.90 |
| 134 | `cfg_40eb` | 12 | 0.83 | 0.90/0.94 | 0.81/0.87 |
| 135 | `cfg_550c` | 3 | 0.88 | 0.93/0.93 | 0.86/0.87 |
| 136 | `cfg_4491` | 1 | n/a | n/a/n/a | n/a/n/a |
| 137 | `cfg_ad12` | 8 | 0.89 | 0.92/0.95 | 0.89/0.94 |
| 138 | `cfg_4899` | 2 | 0.89 | 0.86/0.86 | 0.70/0.70 |
| 139 | `cfg_89a4` | 2 | 0.92 | 0.93/0.93 | 0.83/0.83 |
| 140 | `cfg_4e31` | 4 | 0.95 | 0.97/0.97 | 0.94/0.95 |
| 141 | `cfg_aa85` | 3 | 0.89 | 0.84/0.87 | 0.61/0.69 |
| 142 | `cfg_cb48` | 3 | 0.90 | 0.90/0.92 | 0.79/0.79 |
| 143 | `cfg_50d4` | 4 | 0.89 | 0.90/0.93 | 0.80/0.83 |
| 144 | `cfg_f069` | 5 | 0.82 | 0.80/0.89 | 0.64/0.79 |
| 145 | `cfg_677d` | 4 | 0.90 | 0.96/0.96 | 0.96/0.96 |
| 146 | `cfg_cef8` | 2 | 0.93 | 0.93/0.93 | 0.89/0.89 |
| 147 | `cfg_5720` | 2 | 0.89 | 0.85/0.85 | 0.67/0.67 |
| 148 | `cfg_b2a0` | 6 | 0.93 | 0.94/0.97 | 0.87/0.95 |
| 149 | `cfg_e82a` | 13 | 0.89 | 0.91/0.95 | 0.84/0.92 |
| 150 | `cfg_6a56` | 2 | 0.88 | 0.92/0.92 | 0.80/0.80 |
| 151 | `cfg_7395` | 3 | 0.88 | 0.90/0.92 | 0.77/0.79 |
| 152 | `cfg_757a` | 2 | 0.90 | 0.91/0.91 | 0.82/0.82 |
| 153 | `cfg_c008` | 2 | 0.82 | 0.87/0.87 | 0.73/0.73 |
| 154 | `cfg_db1b` | 6 | 0.90 | 0.92/0.94 | 0.83/0.87 |
| 155 | `cfg_b5c6` | 2 | 0.89 | 0.94/0.94 | 0.83/0.83 |
| 156 | `cfg_8795` | 4 | 0.82 | 0.88/0.93 | 0.78/0.83 |
| 157 | `cfg_89b1` | 2 | 0.95 | 0.96/0.96 | 0.94/0.94 |
| 158 | `cfg_8cdd` | 1 | n/a | n/a/n/a | n/a/n/a |
| 159 | `cfg_d777` | 2 | 0.93 | 0.95/0.95 | 0.91/0.91 |
| 160 | `cfg_e4ec` | 3 | 0.86 | 0.93/0.94 | 0.84/0.86 |
| 161 | `cfg_ef4b` | 2 | 0.87 | 0.91/0.91 | 0.82/0.82 |
| 162 | `cfg_db73` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 3.644e-04 over 2880 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 152.0, participation ratio 2.3, 95%-variance components 29 (rank bound T = 1259); raw grid 2880; raw + known prior 92426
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

- Indicators run on ALL-HOURS bars of the entry size (CME Globex, anchored at 18:00 NY, as TradingView draws them); the 15m trend EMAs and the 1h RSI run on all-hours bars of that size built from the entry bars, and a higher-timeframe value is used only once its bar has closed (nominal close <= the entry bar's close). A bar is a day-session bar only if every minute in it is.
- Two-Way: a Simple Auto Trend Lines 'Crossed & Closed' alert, replayed as live (the script rebuilds its lines on the last bar only, so each bar's line set is rebuilt from the pivots confirmed by that bar); bars with both a long and a short alert are skipped. Filters: the last closed 1h RSI-trendline signal agrees (rsi_filter = tl; an approximation of OskarGallard's script, see pine/SOURCES.md) and the Chandelier Exit direction agrees. Fill window [open, open + tw_cutoff) minutes.
- Donchian: the close crosses zard96's falling upper trendline, the last closed 15m EMA(38) > EMA(62) (dn_trend = on) and the close is above EMA(200) of the entry bars. Fill window from the open until 30 minutes before the session close. Long only.
- Decision at bar k's close while flat, fill at bar k+1's open (a day-session bar of the same session) with market slippage; Donchian wins a same-bar tie. Flat only at a bar close: an exit signal at bar j fills at j+1's open and the next decision can be j+1; after a stop at bar s the next decision can be s.
- Exits: Two-Way when the Chandelier flips against the trade, Donchian when the close crosses under the midpoint or the rising lower line (orig) / the midpoint (mid), both at the next open; optional stop = fill-bar open -/+ k x ATR(14) at the decision bar, live intrabar, fills at the worse of open and stop; everything is closed at the session's last day-session bar close.
- Long and short: P&L = side x (exit fill - entry fill) x quantity - commissions; sizing is the mean-reversion funnel's (as many whole contracts as equity covers at full contract value, unlevered, compounding).
- Every config's trades are re-derived by an independent bar-by-bar reference loop (src/experiments/th_integrity.py) and must match exactly; the indicator ports are covered by hand-worked unit tests and the look-ahead truncation test.
- Sharpe: daily session-close mark-to-market returns over every trading day (flat days = 0), sqrt(252) annualization, rf = 0, idle cash earns 0.
- Look-ahead truncation test: 40 sampled configs x 3 cut points, failures: 0

## Futures data and execution

- Data: Databento GLBX.MDP3 ohlcv-1m continuous front month by volume (<ROOT>.v.0), built by scripts/build_futures_data.py.
- Rolls: difference back-adjusted at each instrument change (Databento rolls at 00:00 UTC; the 1-minute step there is taken as the roll spread). Point moves are preserved; pre-roll price levels are not real traded prices.
- Session: trades only in each root's day session (src/data/futures.py SESSIONS: NYSE 09:30-16:00 NY for equity indexes, 09:00-14:30 NY for crude, 08:20-13:30 NY for gold, 08:20-15:00 NY for FX and Treasuries; sessions under 5% of normal volume are skipped), on NYSE trading days. Unlike the other families, the indicators also see the overnight Globex bars (the video's TradingView chart shows the full session).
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
- All lengths count bars of the config's timeframe over ALL-HOURS bars across sessions; the video's settings (pivot strength 5, Donchian 60, Chandelier 22, EMA 38/62 on 15m, RSI on 1h) were chosen for NQ 5m and are reused unchanged on every market and on 15m bars.
- The Two-Way and Donchian clock windows of the video (NQ 09:30-11:30 and 09:30-15:30) are restated as minutes from each market's day-session open and to its close.
- Sizing ignores the stop distance (full equity per trade, as in the other families), so the stops change the exit, not the position size.
