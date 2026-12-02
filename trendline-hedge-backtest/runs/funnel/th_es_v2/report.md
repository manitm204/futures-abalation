# Screening funnel -- th_es_v2 (development stages only)

- Code: `da230f9080e6` (dirty working tree: True, diff sha256 `ecdc5b7b50df`)
- Config: `configs/funnel/th_funnel_es_v2.yaml` sha256 `54572df074d336c1`; seed 2026120206
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'NQ': '2026-10-16', 'ES': '2026-10-16'}
- Frozen manifest sha256: `4b23b9bf0624eada` (53 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No Trendline Hedge has been scored on ES futures (ES was only the stage-9 transfer market of the NQ runs, 2018-2022). ES 2023-2024 gated many other families (MA crossover v1, Donchian v1, mean reversion, squeeze and more), and the researcher has read those results; the NQ Trendline Hedge results (incl. NQ 2025+) shaped this grid. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No Trendline Hedge metrics have been computed on ES futures 2025+. The NQ and YM Trendline Hedge holdouts were read on 2026-12-02, and other families were scored on ES 2025+, so the researcher has seen how that period treated intraday trend following.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 960 | 960 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 960 | 960 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 960 | 960 | 0 | 0 |  | 960 | 100.00 | 100.00 |  |
| 3 performance & risk | hard_gate | 960 | 210 | 750 | 0 |  | 0 | 21.88 | 21.88 |  |
| 4 parameter stability | hard_gate | 210 | 210 | 0 | 0 |  | 0 | 21.88 | 100.00 |  |
| 5 time stability | hard_gate | 210 | 210 | 0 | 0 |  | 195 | 21.88 | 100.00 |  |
| 6 deduplication | dedup | 210 | 53 |  |  | 157 |  | 5.52 | 25.24 | best 2 per cluster |
| 7 execution stress | hard_gate | 53 | 53 | 0 | 0 |  | 3 | 5.52 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 53 |  |  |  |  |  |  |  | diagnostic only: unverified: 53 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s3:hard_reject:max_drawdown | 56 |
| s3:hard_reject:net_return | 227 |
| s3:hard_reject:sharpe | 750 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | signal/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | NQ dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_d80a` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=360, dn_length=150, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 330/636/465 | 1431 | 76.8% | 12.1% | 1.32 | -7.0% | 169 | 1.25 | 46.7% | 669.5 | 7/7 | 1.00 | 1.11 | 0.21 | 4 | 41.9% | 0.32 | 0.30 | 55.0% | 37.2% | 65.8% | 70.6%/62.2% | 3.3 (interpolated) | pass | 0.279 (unverified) | 1.73 |
| 2 | `cfg_d2f2` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=360, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 474/624/421 | 1519 | 76.8% | 12.1% | 1.32 | -6.1% | 291 | 1.25 | 46.9% | 712.2 | 8/8 | 1.00 | 1.15 | 0.17 | 4 | 51.5% | 0.33 | 0.30 | 53.4% | 36.2% | 72.2% | 71.5%/59.6% | 3.2 (interpolated) | pass | 0.277 (unverified) | 1.86 |
| 3 | `cfg_0397` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 208/398/797 | 1403 | 46.5% | 7.9% | 1.22 | -5.7% | 259 | 1.25 | 31.3% | 644.8 | 8/8 | 1.00 | 1.05 | 0.16 | 4 | 27.0% | 0.33 | 0.34 | 30.0% | 13.9% | 41.5% | 42.0%/35.6% | 2.6 (interpolated) | pass | 0.201 (unverified) | 1.77 |
| 4 | `cfg_58ad` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=60, dn_length=150, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 128/401/799 | 1328 | 44.0% | 7.6% | 1.17 | -5.6% | 227 | 1.25 | 30.5% | 608.0 | 7/7 | 1.00 | 1.02 | 0.15 | 4 | 30.3% | 0.31 | 0.35 | 29.0% | 14.2% | 35.4% | 41.6%/34.5% | 2.7 (interpolated) | pass | 0.173 (unverified) | 1.57 |
| 5 | `cfg_c09a` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=360, dn_length=150, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 134/475/955 | 1564 | 51.2% | 8.6% | 1.15 | -9.0% | 284 | 1.22 | 35.5% | 730.5 | 6/6 | 1.00 | 1.02 | 0.13 | 4 | 25.0% | 0.41 | 0.34 | 30.2% | 14.1% | 52.1% | 47.2%/38.8% | 2.5 (interpolated) | pass | 0.164 (unverified) | 1.52 |
| 6 | `cfg_8af6` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=360, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 212/471/956 | 1639 | 51.5% | 8.7% | 1.16 | -9.0% | 305 | 1.22 | 36.3% | 764.2 | 7/7 | 1.00 | 1.01 | 0.14 | 3 | 24.3% | 0.43 | 0.33 | 30.9% | 13.3% | 60.1% | 46.5%/38.8% | 2.5 (interpolated) | pass | 0.170 (unverified) | 1.70 |
| 7 | `cfg_00bd` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 210/414/846 | 1470 | 45.4% | 7.8% | 1.12 | -9.4% | 339 | 1.23 | 33.2% | 681.0 | 8/8 | 1.00 | 1.00 | 0.12 | 3 | 23.2% | 0.40 | 0.34 | 29.3% | 14.3% | 41.5% | 42.9%/36.1% | 2.6 (interpolated) | pass | 0.152 (unverified) | 1.60 |
| 8 | `cfg_ca82` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=360, dn_length=150, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 146/518/1074 | 1738 | 53.3% | 8.9% | 1.11 | -6.4% | 169 | 1.19 | 39.1% | 816.5 | 7/7 | 1.00 | 1.01 | 0.09 | 4 | 23.8% | 0.45 | 0.36 | 33.0% | 15.7% | 62.4% | 52.3%/44.8% | 2.6 (interpolated) | pass | 0.142 (unverified) | 1.75 |
| 9 | `cfg_bab4` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=120, dn_length=150, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 130/417/847 | 1394 | 44.5% | 7.6% | 1.10 | -9.0% | 327 | 1.23 | 32.4% | 644.8 | 7/7 | 1.00 | 1.01 | 0.10 | 4 | 23.8% | 0.38 | 0.34 | 29.0% | 14.1% | 35.5% | 43.1%/36.2% | 2.6 (interpolated) | pass | 0.142 (unverified) | 1.42 |
| 10 | `cfg_1e27` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=360, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 217/513/1076 | 1806 | 53.1% | 8.9% | 1.10 | -6.4% | 278 | 1.19 | 39.7% | 848.8 | 8/8 | 1.00 | 1.01 | 0.10 | 5 | 24.0% | 0.44 | 0.36 | 31.5% | 12.4% | 65.2% | 50.8%/45.0% | 2.4 (interpolated) | pass | 0.141 (unverified) | 1.89 |
| 11 | `cfg_6466` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=30, dn_length=150, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 123/389/759 | 1271 | 37.1% | 6.5% | 1.07 | -5.8% | 259 | 1.23 | 29.1% | 587.9 | 6/6 | 1.00 | 0.92 | 0.14 | 4 | 21.9% | 0.41 | 0.38 | 23.3% | 10.1% | 31.5% | 35.1%/29.1% | 2.5 (interpolated) | pass | 0.121 (unverified) | 1.52 |
| 12 | `cfg_53cf` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=30, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 203/386/757 | 1346 | 37.7% | 6.6% | 1.08 | -5.6% | 259 | 1.23 | 29.9% | 622.1 | 7/7 | 1.00 | 0.95 | 0.13 | 3 | 23.0% | 0.39 | 0.38 | 25.3% | 9.6% | 38.5% | 36.1%/29.6% | 2.4 (interpolated) | pass | 0.130 (unverified) | 1.72 |
| 13 | `cfg_c3b8` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=60, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 375/287/770 | 1432 | 37.7% | 6.6% | 1.06 | -7.3% | 288 | 1.22 | 30.4% | 657.8 | 8/8 | 1.00 | 0.88 | 0.18 | 4 | 19.1% | 0.41 | 0.36 | 22.7% | 7.7% | 32.3% | 35.3%/28.8% | 2.3 (interpolated) | pass | 0.120 (unverified) | 1.53 |
| 14 | `cfg_68d4` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=120, dn_length=150, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 321/507/407 | 1235 | 46.2% | 7.9% | 1.02 | -7.7% | 169 | 1.19 | 41.6% | 574.1 | 8/8 | 1.00 | 0.87 | 0.15 | 5 | 25.4% | 0.36 | 0.35 | 32.2% | 17.1% | 34.2% | 42.7%/34.6% | 2.8 (interpolated) | pass | 0.102 (unverified) | 1.71 |
| 15 | `cfg_b3bb` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 259/378/816 | 1453 | 37.6% | 6.6% | 1.05 | -6.6% | 475 | 1.21 | 30.8% | 672.6 | 9/9 | 1.00 | 0.93 | 0.11 | 4 | 23.2% | 0.38 | 0.38 | 21.7% | 7.7% | 38.0% | 35.1%/30.2% | 2.3 (interpolated) | pass | 0.112 (unverified) | 1.84 |
| 16 | `cfg_25fe` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=150, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 180/381/817 | 1378 | 36.7% | 6.5% | 1.02 | -6.0% | 475 | 1.21 | 30.0% | 638.5 | 8/8 | 1.00 | 0.91 | 0.11 | 4 | 22.2% | 0.40 | 0.39 | 21.6% | 8.4% | 30.9% | 34.5%/28.5% | 2.4 (interpolated) | pass | 0.101 (unverified) | 1.62 |
| 17 | `cfg_9685` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=120, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 377/303/818 | 1498 | 39.8% | 6.9% | 1.03 | -10.3% | 307 | 1.21 | 32.3% | 692.3 | 8/8 | 1.00 | 0.80 | 0.23 | 3 | 18.0% | 0.46 | 0.35 | 23.3% | 8.0% | 31.7% | 34.6%/28.8% | 2.3 (interpolated) | pass | 0.110 (unverified) | 1.36 |
| 18 | `cfg_a7ac` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 473/496/359 | 1328 | 47.8% | 8.1% | 1.06 | -7.4% | 346 | 1.20 | 41.8% | 614.8 | 9/9 | 1.00 | 0.88 | 0.17 | 5 | 27.3% | 0.34 | 0.34 | 31.5% | 15.9% | 43.0% | 41.9%/35.5% | 2.7 (interpolated) | pass | 0.118 (unverified) | 1.91 |
| 19 | `cfg_88b0` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=10 | 555/417/276 | 1248 | 39.0% | 6.8% | 0.97 | -9.1% | 475 | 1.21 | 34.9% | 581.0 | 9/9 | 1.00 | 0.90 | 0.07 | 3 | 21.7% | 0.44 | 0.37 | 21.8% | 11.6% | 48.8% | 35.4%/30.0% | 2.5 (interpolated) | pass | 0.087 (unverified) | 1.48 |
| 20 | `cfg_67e0` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=30, dn_length=80, dn_trend=on, dn_exit=mid, stop=none, sat_pivot=10 | 721/426/0 | 1147 | 38.7% | 6.8% | 1.00 | -6.4% | 612 | 1.22 | 34.4% | 532.8 | 7/7 | 1.00 | 0.94 | 0.06 | 5 | 22.7% | 0.41 | 0.36 | 22.8% | 12.9% | 45.4% | 35.8%/29.4% | 2.6 (interpolated) | pass | 0.098 (unverified) | 1.41 |
| 21 | `cfg_19d4` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=none, sat_pivot=10 | 773/430/0 | 1203 | 38.9% | 6.8% | 0.96 | -6.4% | 479 | 1.21 | 35.9% | 559.0 | 8/8 | 1.00 | 0.82 | 0.14 | 4 | 20.8% | 0.41 | 0.39 | 23.2% | 12.3% | 47.3% | 37.3%/32.2% | 2.6 (interpolated) | pass | 0.081 (unverified) | 1.37 |
| 22 | `cfg_f447` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=30, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=10 | 511/413/266 | 1190 | 38.1% | 6.7% | 1.00 | -7.2% | 479 | 1.22 | 33.4% | 554.9 | 8/8 | 1.00 | 0.93 | 0.07 | 4 | 20.4% | 0.47 | 0.36 | 22.4% | 12.1% | 45.9% | 34.3%/27.2% | 2.6 (interpolated) | pass | 0.099 (unverified) | 1.50 |
| 23 | `cfg_9290` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=360, dn_length=80, dn_trend=on, dn_exit=mid, stop=none, sat_pivot=10 | 738/586/0 | 1324 | 49.3% | 8.3% | 0.99 | -7.3% | 366 | 1.19 | 44.5% | 613.7 | 6/6 | 1.00 | 0.84 | 0.15 | 4 | 25.7% | 0.38 | 0.40 | 33.2% | 19.0% | 61.5% | 47.4%/39.7% | 2.8 (interpolated) | pass | 0.093 (unverified) | 1.51 |
| 24 | `cfg_ea44` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=30, dn_length=80, dn_trend=on, dn_exit=mid, stop=none, sat_pivot=10 | 737/423/0 | 1160 | 38.6% | 6.8% | 1.01 | -5.8% | 506 | 1.23 | 33.2% | 540.7 | 7/7 | 1.00 | 0.85 | 0.17 | 4 | 22.2% | 0.43 | 0.36 | 23.0% | 12.5% | 48.2% | 36.1%/29.8% | 2.6 (interpolated) | pass | 0.100 (unverified) | 1.36 |
| 25 | `cfg_96c4` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=3 | 648/420/309 | 1377 | 42.2% | 7.3% | 0.99 | -7.2% | 349 | 1.20 | 37.8% | 639.7 | 9/9 | 1.00 | 0.85 | 0.14 | 4 | 21.8% | 0.48 | 0.36 | 26.6% | 13.1% | 39.2% | 39.7%/31.8% | 2.6 (interpolated) | pass | 0.092 (unverified) | 1.34 |
| 26 | `cfg_ebd8` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=30, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=3 | 573/413/294 | 1280 | 37.9% | 6.6% | 0.96 | -7.0% | 479 | 1.20 | 35.2% | 597.7 | 8/8 | 1.00 | 0.91 | 0.05 | 4 | 19.5% | 0.49 | 0.37 | 22.1% | 11.1% | 43.0% | 36.2%/28.9% | 2.5 (interpolated) | pass | 0.082 (unverified) | 1.38 |
| 27 | `cfg_ce96` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=30, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 371/275/731 | 1377 | 31.3% | 5.6% | 0.95 | -6.3% | 596 | 1.20 | 29.1% | 640.3 | 7/7 | 1.00 | 0.76 | 0.19 | 3 | 16.0% | 0.42 | 0.40 | 15.8% | 3.9% | 29.8% | 28.7%/24.3% | 2.2 (interpolated) | pass | 0.079 (unverified) | 1.49 |
| 28 | `cfg_ba9d` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=3 | 465/468/355 | 1288 | 38.9% | 6.8% | 0.95 | -7.2% | 372 | 1.18 | 39.8% | 596.5 | 8/8 | 1.00 | 0.87 | 0.08 | 4 | 23.0% | 0.37 | 0.37 | 24.4% | 12.2% | 35.1% | 36.0%/29.9% | 2.6 (interpolated) | pass | 0.076 (unverified) | 1.55 |
| 29 | `cfg_4802` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=360, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=10 | 469/557/373 | 1399 | 43.6% | 7.5% | 0.94 | -8.9% | 398 | 1.17 | 42.2% | 652.4 | 7/7 | 1.00 | 0.94 | 0.00 | 3 | 18.6% | 0.48 | 0.39 | 27.7% | 13.4% | 59.2% | 41.4%/35.5% | 2.5 (interpolated) | pass | 0.074 (unverified) | 1.88 |
| 30 | `cfg_258d` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=360, dn_length=150, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 660/542/377 | 1579 | 46.9% | 8.0% | 0.96 | -7.0% | 356 | 1.17 | 45.0% | 731.3 | 8/8 | 1.00 | 0.83 | 0.13 | 3 | 22.3% | 0.52 | 0.37 | 24.7% | 11.4% | 40.9% | 45.8%/39.6% | 2.5 (interpolated) | pass | 0.081 (unverified) | 1.72 |
| 31 | `cfg_1233` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=360, dn_length=150, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=10 | 313/571/419 | 1303 | 43.2% | 7.5% | 0.94 | -7.5% | 374 | 1.17 | 41.9% | 605.6 | 6/6 | 1.00 | 0.90 | 0.03 | 3 | 19.2% | 0.47 | 0.40 | 28.0% | 14.1% | 48.7% | 40.8%/33.1% | 2.7 (interpolated) | pass | 0.073 (unverified) | 1.70 |
| 32 | `cfg_5374` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=360, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=10 | 699/497/304 | 1500 | 41.0% | 7.1% | 0.91 | -10.4% | 418 | 1.17 | 41.1% | 695.1 | 8/8 | 1.00 | 0.87 | 0.04 | 3 | 18.8% | 0.54 | 0.40 | 21.7% | 8.9% | 44.9% | 38.5%/32.5% | 2.4 (interpolated) | pass | 0.067 (unverified) | 1.89 |
| 33 | `cfg_0f2b` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 458/461/329 | 1248 | 36.1% | 6.4% | 0.88 | -8.9% | 389 | 1.18 | 38.3% | 576.0 | 9/9 | 1.00 | 0.86 | 0.03 | 4 | 19.7% | 0.42 | 0.40 | 20.9% | 9.3% | 41.0% | 34.3%/27.7% | 2.5 (interpolated) | pass | 0.061 (unverified) | 1.68 |
| 34 | `cfg_9e65` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 291/381/859 | 1531 | 32.3% | 5.8% | 0.87 | -10.0% | 479 | 1.17 | 32.5% | 714.0 | 9/9 | 1.00 | 0.86 | 0.01 | 3 | 16.8% | 0.48 | 0.44 | 14.6% | 2.0% | 31.0% | 31.9%/24.5% | 2.1 (interpolated) | pass | 0.056 (unverified) | 1.74 |
| 35 | `cfg_8871` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=150, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 214/383/858 | 1455 | 32.0% | 5.7% | 0.86 | -9.0% | 481 | 1.17 | 31.7% | 678.7 | 8/8 | 1.00 | 0.85 | 0.02 | 3 | 16.4% | 0.49 | 0.44 | 14.9% | 2.6% | 23.8% | 30.7%/25.1% | 2.1 (interpolated) | pass | 0.054 (unverified) | 1.51 |
| 36 | `cfg_7628` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=150, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 449/431/347 | 1227 | 34.5% | 6.1% | 0.85 | -7.0% | 475 | 1.17 | 36.3% | 572.3 | 9/9 | 1.00 | 0.86 | -0.00 | 5 | 17.8% | 0.44 | 0.42 | 20.0% | 8.8% | 34.6% | 32.8%/25.1% | 2.5 (interpolated) | pass | 0.052 (unverified) | 1.27 |
| 37 | `cfg_f349` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 600/418/302 | 1320 | 34.5% | 6.1% | 0.86 | -8.5% | 475 | 1.17 | 36.5% | 616.0 | 10/10 | 1.00 | 0.87 | -0.01 | 4 | 17.0% | 0.45 | 0.42 | 18.2% | 7.7% | 42.0% | 32.6%/25.5% | 2.3 (interpolated) | pass | 0.053 (unverified) | 1.44 |
| 38 | `cfg_9dc5` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=10 | 453/446/300 | 1199 | 33.3% | 5.9% | 0.85 | -11.2% | 415 | 1.17 | 36.0% | 554.1 | 8/8 | 1.00 | 0.88 | -0.03 | 4 | 17.1% | 0.45 | 0.45 | 19.7% | 7.7% | 45.5% | 31.7%/26.4% | 2.4 (interpolated) | pass | 0.051 (unverified) | 1.61 |
| 39 | `cfg_1221` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=360, dn_length=150, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 318/459/1105 | 1882 | 35.5% | 6.3% | 0.83 | -7.4% | 380 | 1.14 | 38.9% | 874.8 | 8/8 | 1.00 | 0.81 | 0.01 | 3 | 17.8% | 0.50 | 0.47 | 15.6% | 0.6% | 38.1% | 36.2%/30.2% | 2.0 (interpolated) | pass | 0.045 (unverified) | 1.83 |
| 40 | `cfg_9f00` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=360, dn_length=150, dn_trend=on, dn_exit=mid, stop=none, sat_pivot=10 | 602/605/0 | 1207 | 39.8% | 6.9% | 0.83 | -7.9% | 393 | 1.16 | 44.7% | 559.6 | 5/5 | 1.00 | 0.94 | -0.10 | 4 | 18.7% | 0.45 | 0.50 | 26.8% | 13.1% | 47.8% | 39.3%/31.1% | 2.6 (interpolated) | pass | 0.046 (unverified) | 1.20 |
| 41 | `cfg_8c6a` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=150, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 533/438/352 | 1323 | 34.8% | 6.2% | 0.84 | -9.1% | 475 | 1.16 | 39.2% | 615.1 | 9/9 | 1.00 | 0.83 | 0.01 | 4 | 19.1% | 0.41 | 0.42 | 17.5% | 8.6% | 27.8% | 33.0%/26.9% | 2.4 (interpolated) | pass | 0.048 (unverified) | 1.62 |
| 42 | `cfg_0230` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 336/372/839 | 1547 | 30.2% | 5.4% | 0.85 | -9.1% | 481 | 1.16 | 31.1% | 722.2 | 9/9 | 1.00 | 0.79 | 0.06 | 3 | 17.2% | 0.43 | 0.44 | 12.5% | 0.7% | 29.6% | 29.3%/21.3% | 2.0 (interpolated) | pass | 0.052 (unverified) | 1.82 |
| 43 | `cfg_4897` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=120, dn_length=150, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 260/375/839 | 1474 | 29.4% | 5.3% | 0.83 | -8.3% | 809 | 1.16 | 30.3% | 688.5 | 8/8 | 1.00 | 0.81 | 0.01 | 3 | 16.5% | 0.44 | 0.45 | 12.2% | 1.3% | 22.9% | 28.7%/21.8% | 2.1 (interpolated) | pass | 0.046 (unverified) | 1.60 |
| 44 | `cfg_1471` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=360, dn_length=150, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 543/425/1038 | 2006 | 33.0% | 5.9% | 0.81 | -7.8% | 487 | 1.13 | 37.5% | 934.7 | 8/8 | 1.00 | 0.74 | 0.07 | 3 | 16.8% | 0.49 | 0.46 | 12.7% | -3.4% | 35.0% | 33.0%/25.3% | 1.9 (interpolated) | pass | 0.042 (unverified) | 1.67 |
| 45 | `cfg_2e4a` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 680/426/308 | 1414 | 34.3% | 6.1% | 0.83 | -10.6% | 475 | 1.16 | 39.3% | 659.6 | 10/10 | 1.00 | 0.84 | -0.01 | 4 | 18.5% | 0.46 | 0.42 | 17.4% | 6.9% | 37.9% | 33.3%/26.6% | 2.3 (interpolated) | pass | 0.046 (unverified) | 1.80 |
| 46 | `cfg_f8f1` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=30, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=3 | 647/407/261 | 1315 | 30.9% | 5.5% | 0.82 | -6.6% | 479 | 1.17 | 33.2% | 607.5 | 8/8 | 1.00 | 0.79 | 0.02 | 4 | 14.8% | 0.52 | 0.45 | 16.6% | 5.3% | 41.6% | 27.9%/22.5% | 2.3 (interpolated) | pass | 0.044 (unverified) | 1.38 |
| 47 | `cfg_afcd` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=none, sat_pivot=3 | 729/486/0 | 1215 | 33.9% | 6.0% | 0.81 | -5.3% | 301 | 1.16 | 42.2% | 562.0 | 7/7 | 1.00 | 0.80 | 0.01 | 4 | 18.6% | 0.42 | 0.43 | 19.9% | 9.9% | 38.8% | 33.6%/25.9% | 2.5 (interpolated) | pass | 0.041 (unverified) | 1.32 |
| 48 | `cfg_1060` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=30, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 412/258/749 | 1419 | 24.7% | 4.5% | 0.80 | -8.6% | 822 | 1.16 | 28.7% | 661.4 | 8/8 | 1.00 | 0.76 | 0.03 | 3 | 11.4% | 0.50 | 0.43 | 9.7% | -2.0% | 22.9% | 23.1%/17.9% | 1.9 (interpolated) | pass | 0.040 (unverified) | 1.58 |
| 49 | `cfg_2596` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=30, dn_length=80, dn_trend=on, dn_exit=mid, stop=none, sat_pivot=3 | 691/463/0 | 1154 | 31.7% | 5.7% | 0.80 | -7.2% | 785 | 1.17 | 38.8% | 537.9 | 6/6 | 1.00 | 0.80 | -0.00 | 4 | 17.5% | 0.41 | 0.44 | 19.6% | 8.9% | 40.6% | 32.0%/23.3% | 2.4 (interpolated) | pass | 0.040 (unverified) | 1.22 |
| 50 | `cfg_29ed` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=3 | 765/404/260 | 1429 | 31.0% | 5.6% | 0.81 | -7.2% | 435 | 1.15 | 34.8% | 663.1 | 9/9 | 1.00 | 0.73 | 0.08 | 4 | 15.3% | 0.51 | 0.47 | 14.6% | 3.5% | 33.8% | 29.1%/22.2% | 2.1 (interpolated) | pass | 0.040 (unverified) | 1.24 |
| 51 | `cfg_31f0` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=60, dn_length=50, dn_trend=on, dn_exit=mid, stop=none, sat_pivot=10 | 986/295/0 | 1281 | 27.4% | 5.0% | 0.77 | -7.5% | 485 | 1.16 | 32.2% | 599.7 | 8/8 | 1.00 | 0.70 | 0.06 | 3 | 7.1% | 0.71 | 0.46 | 13.3% | 2.9% | 36.1% | 25.7%/20.8% | 2.1 (interpolated) | pass | 0.034 (unverified) | 1.03 |
| 52 | `cfg_46e9` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=30, dn_length=50, dn_trend=on, dn_exit=mid, stop=none, sat_pivot=10 | 928/295/0 | 1223 | 26.5% | 4.8% | 0.77 | -7.0% | 772 | 1.16 | 31.5% | 573.8 | 7/7 | 1.00 | 0.70 | 0.07 | 3 | 7.3% | 0.68 | 0.44 | 14.3% | 4.1% | 34.1% | 25.6%/20.3% | 2.2 (interpolated) | pass | 0.035 (unverified) | 1.18 |
| 53 | `cfg_e0e6` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=60, dn_length=20, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 820/194/731 | 1745 | 24.9% | 4.5% | 0.77 | -6.6% | 287 | 1.14 | 26.7% | 808.2 | 8/8 | 0.88 | 0.59 | 0.18 | 4 | 13.4% | 0.45 | 0.53 | 7.4% | -5.9% | 14.2% | 23.0%/16.8% | 1.8 (interpolated) | pass | 0.032 (unverified) | 1.17 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 24.6% / 2.48 / 291 | -0.7% / -0.11 / 274 | 11.1% / 0.91 / 293 | 12.6% / 2.13 / 291 | 14.2% / 1.35 / 282 |
| 2 | 23.7% / 2.38 / 307 | -0.2% / -0.00 / 296 | 7.4% / 0.63 / 323 | 14.2% / 2.34 / 305 | 16.7% / 1.58 / 288 |
| 3 | 15.3% / 2.07 / 291 | -0.1% / -0.01 / 283 | 3.1% / 0.40 / 294 | 11.2% / 2.47 / 285 | 10.8% / 1.47 / 250 |
| 4 | 13.6% / 1.92 / 281 | -0.6% / -0.14 / 262 | 4.3% / 0.53 / 269 | 10.7% / 2.38 / 273 | 10.5% / 1.43 / 243 |
| 5 | 20.9% / 2.31 / 321 | -1.0% / -0.20 / 306 | 0.6% / 0.11 / 327 | 11.3% / 2.23 / 318 | 12.7% / 1.52 / 292 |
| 6 | 21.9% / 2.39 / 331 | -0.0% / 0.02 / 326 | -1.0% / -0.05 / 353 | 11.7% / 2.27 / 330 | 12.4% / 1.50 / 299 |
| 7 | 18.0% / 2.23 / 303 | -0.4% / -0.07 / 299 | -0.8% / -0.04 / 309 | 10.9% / 2.28 / 296 | 12.4% / 1.61 / 263 |
| 8 | 23.8% / 2.49 / 348 | -0.9% / -0.17 / 338 | 3.4% / 0.36 / 353 | 9.5% / 1.73 / 360 | 10.5% / 1.18 / 339 |
| 9 | 16.7% / 2.12 / 293 | -1.1% / -0.26 / 278 | 0.4% / 0.09 / 284 | 10.7% / 2.25 / 283 | 12.7% / 1.62 / 256 |
| 10 | 23.5% / 2.42 / 359 | 0.5% / 0.13 / 353 | 2.2% / 0.25 / 378 | 9.6% / 1.74 / 371 | 10.1% / 1.16 / 345 |
| 11 | 11.6% / 1.71 / 273 | -0.7% / -0.16 / 249 | 0.5% / 0.10 / 254 | 9.4% / 2.24 / 262 | 12.5% / 1.68 / 233 |
| 12 | 12.4% / 1.79 / 283 | -0.1% / -0.02 / 270 | -0.4% / -0.01 / 279 | 10.0% / 2.35 / 274 | 12.0% / 1.65 / 240 |
| 13 | 15.6% / 2.11 / 297 | -2.7% / -0.69 / 301 | 1.1% / 0.18 / 287 | 13.1% / 2.75 / 289 | 7.0% / 1.01 / 258 |
| 14 | 16.6% / 1.94 / 258 | 2.0% / 0.42 / 240 | 1.7% / 0.22 / 247 | 12.6% / 2.31 / 256 | 7.4% / 0.83 / 234 |
| 15 | 9.8% / 1.60 / 299 | -1.7% / -0.43 / 293 | 2.6% / 0.33 / 308 | 11.3% / 2.51 / 292 | 11.7% / 1.54 / 261 |
| 16 | 9.0% / 1.50 / 289 | -2.4% / -0.61 / 272 | 3.6% / 0.44 / 283 | 10.8% / 2.42 / 280 | 11.9% / 1.53 / 254 |
| 17 | 18.5% / 2.29 / 309 | -3.2% / -0.77 / 317 | -1.6% / -0.14 / 301 | 13.4% / 2.66 / 300 | 9.3% / 1.23 / 271 |
| 18 | 16.1% / 1.87 / 274 | 2.1% / 0.45 / 265 | 0.4% / 0.08 / 276 | 12.9% / 2.39 / 270 | 10.1% / 1.12 / 243 |
| 19 | 7.9% / 1.22 / 258 | -0.4% / -0.07 / 248 | -1.6% / -0.12 / 271 | 15.1% / 2.96 / 251 | 14.2% / 1.56 / 220 |
| 20 | 7.4% / 1.18 / 241 | 0.2% / 0.08 / 225 | 0.5% / 0.11 / 247 | 13.4% / 2.86 / 231 | 13.0% / 1.43 / 203 |
| 21 | 7.8% / 1.22 / 251 | -2.0% / -0.45 / 239 | 1.5% / 0.20 / 260 | 15.0% / 3.06 / 239 | 12.7% / 1.33 / 214 |
| 22 | 7.5% / 1.20 / 248 | 1.3% / 0.33 / 234 | -2.6% / -0.26 / 257 | 13.6% / 2.75 / 242 | 14.7% / 1.71 / 209 |
| 23 | 18.7% / 1.99 / 274 | -3.0% / -0.62 / 255 | 4.6% / 0.45 / 289 | 10.9% / 1.95 / 267 | 11.7% / 1.18 / 239 |
| 24 | 6.4% / 1.07 / 243 | 0.3% / 0.09 / 228 | -0.3% / 0.01 / 247 | 14.8% / 3.07 / 238 | 13.4% / 1.47 / 204 |
| 25 | 7.1% / 1.05 / 289 | 2.1% / 0.49 / 270 | -2.1% / -0.18 / 290 | 13.7% / 2.58 / 279 | 16.8% / 1.71 / 249 |
| 26 | 6.7% / 1.05 / 267 | 1.6% / 0.39 / 254 | -2.5% / -0.22 / 273 | 13.0% / 2.61 / 257 | 15.4% / 1.74 / 229 |
| 27 | 13.3% / 1.90 / 289 | -2.7% / -0.73 / 288 | -1.9% / -0.24 / 273 | 12.0% / 2.68 / 279 | 8.5% / 1.20 / 248 |
| 28 | 10.0% / 1.36 / 272 | 2.3% / 0.52 / 252 | -1.4% / -0.11 / 271 | 12.9% / 2.42 / 262 | 10.9% / 1.22 / 231 |
| 29 | 21.1% / 2.26 / 286 | -0.7% / -0.12 / 271 | -5.9% / -0.51 / 308 | 13.1% / 2.32 / 282 | 12.1% / 1.32 / 252 |
| 30 | 13.7% / 1.73 / 319 | -1.8% / -0.36 / 308 | -2.6% / -0.17 / 326 | 12.6% / 2.13 / 319 | 20.1% / 1.87 / 307 |
| 31 | 20.2% / 2.19 / 272 | -0.8% / -0.14 / 246 | -3.3% / -0.26 / 275 | 11.9% / 2.12 / 267 | 11.0% / 1.20 / 243 |
| 32 | 14.2% / 1.85 / 300 | -2.0% / -0.41 / 297 | -5.6% / -0.48 / 335 | 12.4% / 2.21 / 296 | 18.6% / 1.86 / 272 |
| 33 | 12.4% / 1.63 / 257 | 1.0% / 0.25 / 245 | -2.7% / -0.23 / 264 | 13.7% / 2.68 / 255 | 8.4% / 1.00 / 227 |
| 34 | 9.8% / 1.58 / 311 | -2.2% / -0.51 / 310 | -1.4% / -0.10 / 329 | 10.3% / 2.22 / 304 | 13.3% / 1.64 / 277 |
| 35 | 9.2% / 1.51 / 301 | -3.0% / -0.72 / 289 | -0.3% / 0.01 / 304 | 10.2% / 2.21 / 291 | 13.4% / 1.63 / 270 |
| 36 | 6.5% / 1.00 / 259 | 0.1% / 0.04 / 236 | 0.0% / 0.05 / 252 | 14.2% / 2.73 / 249 | 10.5% / 1.17 / 231 |
| 37 | 6.8% / 1.03 / 272 | 0.5% / 0.13 / 260 | -3.1% / -0.27 / 282 | 15.0% / 2.84 / 265 | 12.6% / 1.39 / 241 |
| 38 | 13.3% / 1.77 / 250 | 0.3% / 0.10 / 236 | -4.7% / -0.45 / 259 | 13.9% / 2.73 / 244 | 8.0% / 1.01 / 210 |
| 39 | 12.5% / 1.60 / 377 | -2.1% / -0.45 / 366 | -2.0% / -0.13 / 391 | 9.2% / 1.73 / 383 | 15.0% / 1.65 / 365 |
| 40 | 17.8% / 1.90 / 255 | -2.9% / -0.59 / 224 | 2.7% / 0.29 / 254 | 8.9% / 1.55 / 247 | 9.2% / 0.96 / 227 |
| 41 | 7.5% / 1.13 / 275 | 0.4% / 0.11 / 259 | -0.5% / 0.00 / 271 | 13.2% / 2.45 / 269 | 10.9% / 1.16 / 249 |
| 42 | 8.7% / 1.46 / 316 | -1.0% / -0.23 / 311 | -2.2% / -0.20 / 331 | 11.4% / 2.45 / 310 | 11.2% / 1.46 / 279 |
| 43 | 8.1% / 1.38 / 306 | -1.7% / -0.39 / 291 | -1.2% / -0.09 / 306 | 11.0% / 2.39 / 299 | 11.1% / 1.43 / 272 |
| 44 | 9.7% / 1.28 / 414 | -0.9% / -0.18 / 391 | -1.9% / -0.14 / 414 | 9.4% / 1.82 / 401 | 13.9% / 1.57 / 386 |
| 45 | 7.4% / 1.11 / 288 | 1.0% / 0.24 / 283 | -4.2% / -0.38 / 300 | 14.0% / 2.55 / 284 | 13.3% / 1.42 / 259 |
| 46 | 5.2% / 0.85 / 277 | 1.0% / 0.25 / 257 | -2.9% / -0.26 / 282 | 11.3% / 2.32 / 268 | 14.0% / 1.63 / 231 |
| 47 | 9.1% / 1.23 / 258 | -0.8% / -0.15 / 237 | 2.7% / 0.31 / 255 | 12.9% / 2.44 / 243 | 6.7% / 0.73 / 222 |
| 48 | 8.9% / 1.49 / 296 | -3.9% / -1.07 / 296 | -1.1% / -0.12 / 285 | 11.9% / 2.65 / 285 | 7.6% / 1.08 / 257 |
| 49 | 5.9% / 0.86 / 246 | 0.8% / 0.20 / 229 | -0.2% / 0.02 / 243 | 12.1% / 2.46 / 229 | 10.4% / 1.13 / 207 |
| 50 | 4.4% / 0.69 / 304 | 2.2% / 0.51 / 279 | -2.9% / -0.29 / 302 | 11.2% / 2.23 / 288 | 13.7% / 1.51 / 256 |
| 51 | 7.0% / 1.16 / 265 | -2.4% / -0.56 / 263 | -2.3% / -0.25 / 264 | 19.0% / 3.77 / 258 | 4.9% / 0.58 / 231 |
| 52 | 6.4% / 1.09 / 254 | -1.6% / -0.36 / 250 | -3.5% / -0.46 / 250 | 18.0% / 3.59 / 250 | 6.1% / 0.71 / 219 |
| 53 | 11.0% / 1.63 / 359 | -2.3% / -0.63 / 355 | 2.8% / 0.39 / 360 | 10.1% / 2.32 / 370 | 1.7% / 0.28 / 301 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_67e0` | 14 | 0.83 | 0.90/0.94 | 0.82/0.90 |
| 1 | `cfg_00bd` | 6 | 0.85 | 0.90/0.95 | 0.82/0.88 |
| 2 | `cfg_0230` | 7 | 0.81 | 0.78/0.93 | 0.68/0.89 |
| 3 | `cfg_ce96` | 5 | 0.91 | 0.95/0.96 | 0.94/0.95 |
| 4 | `cfg_0397` | 6 | 0.87 | 0.91/0.96 | 0.85/0.91 |
| 5 | `cfg_88b0` | 13 | 0.85 | 0.90/0.93 | 0.83/0.88 |
| 6 | `cfg_7628` | 6 | 0.80 | 0.83/0.92 | 0.77/0.85 |
| 7 | `cfg_0f2b` | 7 | 0.86 | 0.84/0.91 | 0.81/0.87 |
| 8 | `cfg_b3bb` | 10 | 0.86 | 0.92/0.95 | 0.87/0.92 |
| 9 | `cfg_c3b8` | 8 | 0.82 | 0.91/0.93 | 0.88/0.92 |
| 10 | `cfg_1221` | 6 | 0.87 | 0.89/0.94 | 0.82/0.89 |
| 11 | `cfg_4802` | 4 | 0.84 | 0.85/0.96 | 0.69/0.93 |
| 12 | `cfg_9e65` | 9 | 0.83 | 0.84/0.91 | 0.79/0.85 |
| 13 | `cfg_ca82` | 7 | 0.83 | 0.89/0.93 | 0.77/0.88 |
| 14 | `cfg_8c6a` | 5 | 0.86 | 0.88/0.93 | 0.80/0.87 |
| 15 | `cfg_c09a` | 7 | 0.83 | 0.88/0.93 | 0.75/0.88 |
| 16 | `cfg_6466` | 24 | 0.83 | 0.89/0.93 | 0.85/0.90 |
| 17 | `cfg_68d4` | 10 | 0.81 | 0.88/0.94 | 0.81/0.88 |
| 18 | `cfg_31f0` | 3 | 0.91 | 0.94/0.95 | 0.93/0.96 |
| 19 | `cfg_f8f1` | 4 | 0.85 | 0.92/0.95 | 0.88/0.93 |
| 20 | `cfg_96c4` | 8 | 0.82 | 0.84/0.94 | 0.80/0.87 |
| 21 | `cfg_258d` | 8 | 0.88 | 0.90/0.96 | 0.82/0.90 |
| 22 | `cfg_afcd` | 3 | 0.84 | 0.89/0.91 | 0.88/0.90 |
| 23 | `cfg_d80a` | 12 | 0.84 | 0.88/0.93 | 0.79/0.87 |
| 24 | `cfg_f447` | 14 | 0.81 | 0.88/0.93 | 0.82/0.89 |
| 25 | `cfg_9290` | 3 | 0.91 | 0.96/0.96 | 0.92/0.92 |
| 26 | `cfg_e0e6` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 1.660e-03 over 960 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 75.0, participation ratio 2.1, 95%-variance components 21 (rank bound T = 1259); raw grid 960; raw + known prior 98186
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
