# Screening funnel -- th_ym_v2 (development stages only)

- Code: `da230f9080e6` (dirty working tree: True, diff sha256 `ecdc5b7b50df`)
- Config: `configs/funnel/th_funnel_ym_v2.yaml` sha256 `a9e19a17d489e1d5`; seed 2026120205
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'ES': '2026-10-16', 'YM': '2026-10-16'}
- Frozen manifest sha256: `ce62c0f168e5c725` (87 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No Trendline Hedge has been scored on YM futures. YM 2023-2024 gated other families (MA crossover v1, Donchian v2, mean reversion and more), and the researcher has read those results; the NQ Trendline Hedge results (incl. NQ 2025+) shaped this grid. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No Trendline Hedge metrics have been computed on YM futures 2025+. The NQ Trendline Hedge holdout was read on 2026-12-02, and other families were scored on YM 2025+, so the researcher has seen how that period treated intraday trend following.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 960 | 960 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 960 | 960 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 960 | 960 | 0 | 0 |  | 960 | 100.00 | 100.00 |  |
| 3 performance & risk | hard_gate | 960 | 233 | 727 | 0 |  | 0 | 24.27 | 24.27 |  |
| 4 parameter stability | hard_gate | 233 | 233 | 0 | 0 |  | 0 | 24.27 | 100.00 |  |
| 5 time stability | hard_gate | 233 | 233 | 0 | 0 |  | 188 | 24.27 | 100.00 |  |
| 6 deduplication | dedup | 233 | 87 |  |  | 146 |  | 9.06 | 37.34 | best 2 per cluster |
| 7 execution stress | hard_gate | 87 | 87 | 0 | 0 |  | 3 | 9.06 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 87 |  |  |  |  |  |  |  | diagnostic only: unverified: 87 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s3:hard_reject:net_return | 147 |
| s3:hard_reject:sharpe | 727 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | signal/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_c2fc` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=120, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 372/288/891 | 1551 | 52.5% | 8.8% | 1.31 | -5.8% | 289 | 1.27 | 32.9% | 686.9 | 9/9 | 1.00 | 1.18 | 0.13 | 4 | 24.0% | 0.47 | 0.30 | 41.0% | 30.1% | 48.7% | 48.8%/40.7% | 3.7 (interpolated) | pass | 0.711 (unverified) | 0.84 |
| 2 | `cfg_7df9` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=120, dn_length=20, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 778/213/837 | 1828 | 52.9% | 8.9% | 1.35 | -5.3% | 290 | 1.27 | 29.2% | 802.0 | 9/9 | 1.00 | 1.14 | 0.21 | 4 | 26.8% | 0.41 | 0.29 | 38.8% | 26.9% | 35.6% | 46.5%/38.9% | 3.4 (interpolated) | pass | 0.747 (unverified) | 0.56 |
| 3 | `cfg_77d6` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=360, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 369/337/950 | 1656 | 47.8% | 8.1% | 1.19 | -7.2% | 294 | 1.23 | 34.0% | 729.4 | 7/7 | 1.00 | 1.12 | 0.07 | 4 | 28.4% | 0.33 | 0.33 | 36.4% | 25.0% | 44.9% | 44.7%/38.0% | 3.3 (interpolated) | pass | 0.603 (unverified) | 1.01 |
| 4 | `cfg_cc3d` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=360, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 479/580/446 | 1505 | 65.4% | 10.6% | 1.21 | -6.1% | 288 | 1.23 | 46.1% | 663.2 | 8/8 | 1.00 | 1.08 | 0.14 | 4 | 26.5% | 0.53 | 0.33 | 53.3% | 43.4% | 72.0% | 60.2%/50.8% | 4.5 (interpolated) | pass | 0.624 (unverified) | 1.32 |
| 5 | `cfg_f214` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=360, dn_length=50, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 686/481/405 | 1572 | 59.8% | 9.8% | 1.17 | -6.8% | 288 | 1.21 | 44.5% | 695.3 | 8/8 | 1.00 | 1.08 | 0.10 | 4 | 27.1% | 0.49 | 0.32 | 48.2% | 36.6% | 63.6% | 55.0%/47.4% | 4.0 (interpolated) | pass | 0.587 (unverified) | 1.23 |
| 6 | `cfg_7214` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=120, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 367/274/819 | 1460 | 41.2% | 7.1% | 1.19 | -6.1% | 290 | 1.24 | 30.6% | 642.7 | 8/8 | 1.00 | 1.13 | 0.07 | 4 | 22.1% | 0.39 | 0.34 | 31.6% | 23.3% | 32.4% | 38.4%/32.3% | 3.4 (interpolated) | pass | 0.608 (unverified) | 1.03 |
| 7 | `cfg_5036` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=360, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 375/376/1081 | 1832 | 53.8% | 9.0% | 1.18 | -6.5% | 290 | 1.22 | 37.7% | 806.4 | 8/8 | 1.00 | 1.13 | 0.05 | 4 | 27.7% | 0.40 | 0.31 | 38.2% | 27.1% | 52.1% | 49.4%/42.7% | 3.4 (interpolated) | pass | 0.591 (unverified) | 1.04 |
| 8 | `cfg_89a3` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=360, dn_length=50, dn_trend=on, dn_exit=mid, stop=none, sat_pivot=5 | 967/531/0 | 1498 | 56.4% | 9.4% | 1.10 | -7.7% | 295 | 1.20 | 46.5% | 662.4 | 7/7 | 1.00 | 1.03 | 0.07 | 4 | 28.6% | 0.42 | 0.33 | 46.3% | 36.2% | 60.5% | 51.9%/41.3% | 4.0 (interpolated) | pass | 0.518 (unverified) | 1.08 |
| 9 | `cfg_2b6e` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=60, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 366/261/817 | 1444 | 43.0% | 7.4% | 1.19 | -6.7% | 295 | 1.25 | 29.8% | 633.2 | 9/9 | 1.00 | 1.04 | 0.15 | 4 | 18.7% | 0.49 | 0.35 | 32.2% | 24.2% | 38.6% | 39.9%/34.1% | 3.5 (interpolated) | pass | 0.609 (unverified) | 0.85 |
| 10 | `cfg_d054` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=360, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 207/429/983 | 1619 | 47.8% | 8.1% | 1.14 | -7.5% | 294 | 1.23 | 35.2% | 714.2 | 7/7 | 1.00 | 1.08 | 0.06 | 4 | 26.2% | 0.37 | 0.36 | 35.1% | 25.3% | 48.6% | 44.1%/33.9% | 3.4 (interpolated) | pass | 0.555 (unverified) | 1.16 |
| 11 | `cfg_4abf` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=120, dn_length=20, dn_trend=on, dn_exit=mid, stop=0.75, sat_pivot=5 | 469/170/1543 | 2182 | 38.2% | 6.7% | 1.14 | -4.8% | 202 | 1.24 | 22.9% | 968.6 | 8/8 | 1.00 | 1.00 | 0.14 | 4 | 21.0% | 0.40 | 0.41 | 23.9% | 11.9% | 7.1% | 33.4%/27.4% | 2.5 (interpolated) | pass | 0.557 (unverified) | 0.13 |
| 12 | `cfg_b6a6` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=120, dn_length=50, dn_trend=on, dn_exit=mid, stop=0.75, sat_pivot=5 | 216/232/1485 | 1933 | 38.3% | 6.7% | 1.08 | -5.3% | 284 | 1.24 | 25.7% | 853.1 | 8/8 | 1.00 | 1.00 | 0.09 | 4 | 22.4% | 0.37 | 0.40 | 26.1% | 14.5% | 23.7% | 33.8%/28.4% | 2.7 (interpolated) | pass | 0.502 (unverified) | 0.26 |
| 13 | `cfg_01d0` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 458/449/380 | 1287 | 49.6% | 8.4% | 1.11 | -5.7% | 288 | 1.22 | 40.4% | 572.0 | 9/9 | 1.00 | 1.04 | 0.06 | 4 | 18.5% | 0.59 | 0.36 | 39.8% | 31.3% | 52.6% | 45.0%/38.8% | 4.2 (interpolated) | pass | 0.525 (unverified) | 1.06 |
| 14 | `cfg_0316` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 444/243/824 | 1511 | 38.4% | 6.7% | 1.14 | -6.7% | 315 | 1.22 | 29.9% | 668.5 | 9/9 | 1.00 | 1.03 | 0.11 | 4 | 25.2% | 0.34 | 0.35 | 29.2% | 19.5% | 31.4% | 35.9%/30.5% | 3.2 (interpolated) | pass | 0.552 (unverified) | 0.76 |
| 15 | `cfg_a8ac` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=360, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 484/299/969 | 1752 | 43.2% | 7.5% | 1.09 | -8.0% | 294 | 1.21 | 33.6% | 770.0 | 8/8 | 1.00 | 0.96 | 0.14 | 4 | 24.9% | 0.42 | 0.35 | 28.3% | 18.5% | 32.9% | 37.8%/31.7% | 2.9 (interpolated) | pass | 0.511 (unverified) | 0.78 |
| 16 | `cfg_4d46` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=120, dn_length=50, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 668/351/332 | 1351 | 43.9% | 7.6% | 1.05 | -6.4% | 284 | 1.20 | 38.8% | 599.1 | 9/9 | 1.00 | 1.05 | 0.00 | 4 | 19.7% | 0.51 | 0.36 | 35.1% | 27.0% | 43.7% | 40.5%/33.8% | 3.8 (interpolated) | pass | 0.474 (unverified) | 0.85 |
| 17 | `cfg_f73c` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=60, dn_length=20, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 781/184/765 | 1730 | 39.8% | 6.9% | 1.16 | -6.6% | 304 | 1.23 | 26.1% | 763.5 | 9/9 | 1.00 | 0.93 | 0.23 | 4 | 20.8% | 0.40 | 0.36 | 28.3% | 18.4% | 23.5% | 36.0%/29.6% | 3.0 (interpolated) | pass | 0.582 (unverified) | 0.54 |
| 18 | `cfg_135a` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 492/244/896 | 1632 | 40.6% | 7.1% | 1.13 | -5.5% | 290 | 1.21 | 31.7% | 720.7 | 10/10 | 1.00 | 1.04 | 0.08 | 4 | 21.3% | 0.41 | 0.32 | 29.9% | 19.8% | 39.1% | 37.6%/32.1% | 3.1 (interpolated) | pass | 0.543 (unverified) | 0.70 |
| 19 | `cfg_a445` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 661/386/323 | 1370 | 44.0% | 7.6% | 1.06 | -7.6% | 288 | 1.20 | 37.7% | 605.3 | 10/10 | 1.00 | 0.94 | 0.12 | 4 | 19.8% | 0.51 | 0.35 | 35.7% | 28.0% | 37.3% | 40.8%/35.0% | 3.7 (interpolated) | pass | 0.481 (unverified) | 0.83 |
| 20 | `cfg_6c97` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=360, dn_length=50, dn_trend=on, dn_exit=mid, stop=0.75, sat_pivot=5 | 221/290/1795 | 2306 | 38.2% | 6.7% | 1.00 | -6.7% | 288 | 1.20 | 29.3% | 1021.9 | 7/7 | 1.00 | 1.00 | -0.00 | 4 | 22.9% | 0.33 | 0.43 | 24.1% | 11.3% | 27.5% | 34.1%/27.9% | 2.5 (interpolated) | pass | 0.419 (unverified) | 0.59 |
| 21 | `cfg_b394` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=360, dn_length=80, dn_trend=on, dn_exit=mid, stop=0.75, sat_pivot=5 | 105/359/1819 | 2283 | 39.6% | 6.9% | 1.00 | -6.6% | 291 | 1.20 | 30.1% | 1015.1 | 7/7 | 1.00 | 1.00 | 0.00 | 4 | 23.7% | 0.35 | 0.43 | 21.9% | 11.9% | 23.6% | 32.9%/24.1% | 2.5 (interpolated) | pass | 0.421 (unverified) | 0.55 |
| 22 | `cfg_fff9` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=60, dn_length=50, dn_trend=on, dn_exit=mid, stop=0.75, sat_pivot=5 | 212/217/1379 | 1808 | 31.8% | 5.7% | 0.99 | -5.0% | 296 | 1.23 | 23.6% | 801.2 | 8/8 | 1.00 | 0.90 | 0.09 | 4 | 17.1% | 0.41 | 0.46 | 19.5% | 9.9% | 20.9% | 28.1%/23.2% | 2.6 (interpolated) | pass | 0.419 (unverified) | 0.22 |
| 23 | `cfg_7664` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=20, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 896/167/844 | 1907 | 37.2% | 6.5% | 1.09 | -6.5% | 307 | 1.20 | 28.1% | 843.1 | 10/10 | 1.00 | 0.94 | 0.15 | 4 | 24.7% | 0.34 | 0.34 | 25.4% | 12.9% | 23.6% | 33.4%/27.0% | 2.7 (interpolated) | pass | 0.511 (unverified) | 0.44 |
| 24 | `cfg_5198` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=50, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 877/284/274 | 1435 | 40.6% | 7.1% | 1.05 | -7.0% | 288 | 1.19 | 36.1% | 630.3 | 10/10 | 1.00 | 0.92 | 0.13 | 4 | 22.0% | 0.42 | 0.32 | 31.1% | 23.0% | 31.1% | 37.7%/31.9% | 3.4 (interpolated) | pass | 0.473 (unverified) | 0.64 |
| 25 | `cfg_c541` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 331/332/937 | 1600 | 39.2% | 6.8% | 1.04 | -5.9% | 304 | 1.20 | 32.9% | 707.4 | 10/10 | 1.00 | 0.98 | 0.07 | 4 | 18.3% | 0.47 | 0.37 | 28.7% | 19.4% | 42.0% | 36.8%/30.5% | 3.1 (interpolated) | pass | 0.463 (unverified) | 0.82 |
| 26 | `cfg_4f7f` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=60, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 364/252/763 | 1379 | 32.6% | 5.8% | 1.04 | -7.3% | 315 | 1.21 | 28.1% | 608.6 | 8/8 | 1.00 | 0.93 | 0.11 | 4 | 15.8% | 0.45 | 0.41 | 24.8% | 14.7% | 24.0% | 30.5%/26.6% | 3.0 (interpolated) | pass | 0.457 (unverified) | 1.06 |
| 27 | `cfg_d61a` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=360, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=10 | 439/524/405 | 1368 | 41.7% | 7.2% | 0.95 | -6.8% | 290 | 1.18 | 41.6% | 604.3 | 7/7 | 1.00 | 0.92 | 0.04 | 4 | 24.2% | 0.37 | 0.42 | 33.7% | 24.7% | 41.1% | 40.0%/31.3% | 3.6 (interpolated) | pass | 0.382 (unverified) | 0.94 |
| 28 | `cfg_c30e` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 445/235/832 | 1512 | 34.7% | 6.1% | 1.04 | -7.3% | 315 | 1.20 | 28.9% | 665.9 | 10/10 | 1.00 | 0.93 | 0.12 | 4 | 16.9% | 0.46 | 0.37 | 26.2% | 17.1% | 32.3% | 32.4%/27.5% | 3.0 (interpolated) | pass | 0.465 (unverified) | 0.82 |
| 29 | `cfg_d317` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=150, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 514/409/359 | 1282 | 41.7% | 7.2% | 1.01 | -8.2% | 288 | 1.19 | 37.8% | 563.1 | 9/9 | 1.00 | 0.87 | 0.15 | 4 | 18.2% | 0.52 | 0.37 | 33.2% | 26.4% | 31.9% | 39.0%/32.5% | 3.9 (interpolated) | pass | 0.437 (unverified) | 0.84 |
| 30 | `cfg_60bf` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=20, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 858/164/773 | 1795 | 31.7% | 5.7% | 1.02 | -7.1% | 461 | 1.19 | 26.2% | 780.6 | 9/9 | 1.00 | 0.90 | 0.13 | 4 | 16.6% | 0.48 | 0.39 | 20.5% | 10.0% | 14.8% | 26.9%/21.4% | 2.6 (interpolated) | pass | 0.446 (unverified) | 0.48 |
| 31 | `cfg_79c4` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=360, dn_length=20, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 943/259/1057 | 2259 | 37.5% | 6.6% | 0.95 | -8.0% | 295 | 1.16 | 33.8% | 988.7 | 9/9 | 1.00 | 0.86 | 0.08 | 4 | 23.0% | 0.39 | 0.40 | 22.7% | 10.2% | 28.1% | 35.5%/29.5% | 2.5 (interpolated) | pass | 0.375 (unverified) | 0.66 |
| 32 | `cfg_a6c4` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=360, dn_length=50, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=10 | 658/420/361 | 1439 | 37.1% | 6.5% | 0.91 | -7.4% | 294 | 1.16 | 40.0% | 636.8 | 7/7 | 1.00 | 0.86 | 0.05 | 4 | 21.7% | 0.34 | 0.42 | 27.5% | 18.0% | 32.2% | 32.7%/24.4% | 3.2 (interpolated) | pass | 0.343 (unverified) | 0.79 |
| 33 | `cfg_a820` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=0.75, sat_pivot=5 | 94/288/1401 | 1783 | 31.6% | 5.7% | 0.97 | -5.2% | 301 | 1.23 | 24.4% | 790.2 | 8/8 | 1.00 | 0.87 | 0.09 | 4 | 15.4% | 0.46 | 0.48 | 19.7% | 11.3% | 17.2% | 28.2%/19.9% | 2.6 (interpolated) | pass | 0.395 (unverified) | 0.25 |
| 34 | `cfg_1502` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=120, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 495/230/804 | 1529 | 32.9% | 5.9% | 1.03 | -7.0% | 425 | 1.20 | 28.3% | 665.6 | 9/9 | 1.00 | 0.95 | 0.08 | 4 | 19.0% | 0.42 | 0.37 | 22.3% | 13.8% | 25.3% | 31.3%/25.2% | 2.8 (interpolated) | pass | 0.453 (unverified) | 0.72 |
| 35 | `cfg_6d7a` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=360, dn_length=50, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 1013/401/317 | 1731 | 41.8% | 7.2% | 0.94 | -7.1% | 288 | 1.16 | 42.6% | 767.0 | 9/9 | 1.00 | 0.86 | 0.07 | 4 | 23.0% | 0.39 | 0.38 | 28.6% | 19.3% | 30.0% | 41.3%/31.1% | 3.0 (interpolated) | pass | 0.369 (unverified) | 0.80 |
| 36 | `cfg_a80a` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=150, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 258/338/944 | 1540 | 38.4% | 6.7% | 1.02 | -5.8% | 290 | 1.20 | 32.6% | 682.0 | 9/9 | 1.00 | 0.89 | 0.12 | 4 | 17.3% | 0.48 | 0.39 | 27.0% | 17.4% | 38.9% | 35.2%/29.5% | 3.0 (interpolated) | pass | 0.439 (unverified) | 0.81 |
| 37 | `cfg_5c53` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=120, dn_length=20, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=3 | 1179/285/285 | 1749 | 39.8% | 6.9% | 0.98 | -7.3% | 308 | 1.17 | 36.6% | 769.2 | 8/8 | 1.00 | 0.88 | 0.10 | 4 | 20.3% | 0.44 | 0.39 | 26.5% | 18.5% | 36.5% | 35.5%/27.5% | 3.0 (interpolated) | pass | 0.406 (unverified) | 0.39 |
| 38 | `cfg_eb65` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=120, dn_length=50, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=3 | 669/374/369 | 1412 | 40.5% | 7.0% | 0.96 | -7.7% | 366 | 1.17 | 41.1% | 623.7 | 8/8 | 1.00 | 0.99 | -0.03 | 3 | 15.9% | 0.58 | 0.39 | 32.4% | 23.4% | 45.0% | 38.5%/31.6% | 3.5 (interpolated) | pass | 0.390 (unverified) | 0.76 |
| 39 | `cfg_73b9` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=60, dn_length=50, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 648/314/308 | 1270 | 33.3% | 5.9% | 0.89 | -6.5% | 288 | 1.17 | 34.9% | 557.1 | 9/9 | 1.00 | 0.86 | 0.04 | 3 | 11.7% | 0.62 | 0.45 | 23.9% | 17.3% | 31.7% | 29.4%/24.6% | 3.3 (interpolated) | pass | 0.330 (unverified) | 0.69 |
| 40 | `cfg_2a83` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=360, dn_length=150, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=10 | 284/549/447 | 1280 | 38.9% | 6.8% | 0.90 | -6.6% | 186 | 1.17 | 41.9% | 567.9 | 6/6 | 1.00 | 0.88 | 0.02 | 4 | 22.5% | 0.37 | 0.45 | 30.0% | 21.6% | 33.5% | 35.1%/28.7% | 3.5 (interpolated) | pass | 0.338 (unverified) | 0.94 |
| 41 | `cfg_130e` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=30, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 418/229/774 | 1421 | 29.2% | 5.3% | 0.98 | -6.8% | 340 | 1.19 | 27.2% | 628.8 | 9/9 | 1.00 | 0.88 | 0.10 | 4 | 14.9% | 0.45 | 0.41 | 22.0% | 13.1% | 15.7% | 28.0%/24.3% | 2.9 (interpolated) | pass | 0.402 (unverified) | 0.69 |
| 42 | `cfg_59f5` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=30, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 391/229/735 | 1355 | 27.6% | 5.0% | 0.96 | -7.5% | 419 | 1.19 | 26.4% | 597.8 | 8/8 | 1.00 | 0.89 | 0.07 | 4 | 14.1% | 0.43 | 0.41 | 19.5% | 11.7% | 17.2% | 26.2%/22.5% | 2.8 (interpolated) | pass | 0.389 (unverified) | 0.80 |
| 43 | `cfg_0feb` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=60, dn_length=150, dn_trend=on, dn_exit=mid, stop=0.75, sat_pivot=5 | 63/288/1362 | 1713 | 30.6% | 5.5% | 0.94 | -5.3% | 296 | 1.23 | 23.9% | 757.4 | 7/7 | 1.00 | 0.76 | 0.18 | 4 | 15.0% | 0.45 | 0.49 | 19.4% | 11.5% | 13.9% | 27.1%/20.1% | 2.6 (interpolated) | pass | 0.372 (unverified) | 0.36 |
| 44 | `cfg_c87c` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=360, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 606/272/936 | 1814 | 34.9% | 6.2% | 0.95 | -8.8% | 294 | 1.18 | 32.0% | 791.7 | 8/8 | 1.00 | 0.88 | 0.08 | 4 | 17.6% | 0.50 | 0.41 | 22.4% | 12.8% | 26.5% | 33.4%/28.2% | 2.7 (interpolated) | pass | 0.384 (unverified) | 0.64 |
| 45 | `cfg_f388` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=360, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 799/498/364 | 1661 | 44.0% | 7.6% | 0.93 | -7.2% | 290 | 1.16 | 44.2% | 735.4 | 9/9 | 1.00 | 0.91 | 0.02 | 4 | 20.2% | 0.47 | 0.40 | 31.3% | 20.8% | 33.9% | 41.5%/32.5% | 3.1 (interpolated) | pass | 0.364 (unverified) | 0.93 |
| 46 | `cfg_b825` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 408/233/779 | 1420 | 29.4% | 5.3% | 0.95 | -8.2% | 419 | 1.19 | 27.6% | 627.0 | 9/9 | 1.00 | 0.86 | 0.10 | 4 | 15.3% | 0.42 | 0.44 | 19.9% | 11.8% | 21.7% | 28.4%/23.2% | 2.8 (interpolated) | pass | 0.380 (unverified) | 0.92 |
| 47 | `cfg_0c1b` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=360, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=10 | 675/462/331 | 1468 | 40.3% | 7.0% | 0.92 | -7.0% | 291 | 1.18 | 40.0% | 650.8 | 8/8 | 1.00 | 0.86 | 0.06 | 4 | 23.4% | 0.35 | 0.43 | 29.3% | 21.6% | 42.3% | 37.1%/30.0% | 3.3 (interpolated) | pass | 0.354 (unverified) | 0.91 |
| 48 | `cfg_ea0a` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 433/414/360 | 1207 | 36.1% | 6.4% | 0.90 | -6.1% | 294 | 1.18 | 36.6% | 530.4 | 9/9 | 1.00 | 0.86 | 0.05 | 3 | 9.6% | 0.70 | 0.47 | 29.3% | 20.4% | 41.4% | 33.0%/28.1% | 3.6 (interpolated) | pass | 0.337 (unverified) | 0.88 |
| 49 | `cfg_417e` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=360, dn_length=50, dn_trend=on, dn_exit=mid, stop=none, sat_pivot=10 | 916/474/0 | 1390 | 36.0% | 6.3% | 0.86 | -6.7% | 294 | 1.16 | 42.0% | 615.0 | 6/6 | 1.00 | 0.83 | 0.03 | 4 | 21.0% | 0.34 | 0.43 | 27.5% | 18.8% | 38.3% | 31.7%/24.6% | 3.2 (interpolated) | pass | 0.304 (unverified) | 0.78 |
| 50 | `cfg_87c2` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=120, dn_length=20, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 910/152/750 | 1812 | 28.5% | 5.2% | 0.95 | -10.3% | 708 | 1.18 | 24.6% | 793.2 | 9/9 | 1.00 | 0.74 | 0.21 | 4 | 11.7% | 0.59 | 0.41 | 17.0% | 6.8% | 9.8% | 24.6%/19.4% | 2.4 (interpolated) | pass | 0.380 (unverified) | 0.44 |
| 51 | `cfg_3849` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=360, dn_length=150, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 657/521/400 | 1578 | 42.7% | 7.4% | 0.91 | -7.9% | 288 | 1.16 | 44.2% | 700.7 | 8/8 | 1.00 | 0.79 | 0.12 | 4 | 20.3% | 0.45 | 0.42 | 29.1% | 20.5% | 30.7% | 39.5%/30.8% | 3.2 (interpolated) | pass | 0.346 (unverified) | 0.96 |
| 52 | `cfg_70c9` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=10 | 433/433/344 | 1210 | 35.9% | 6.3% | 0.92 | -6.8% | 290 | 1.19 | 37.5% | 535.6 | 8/8 | 1.00 | 0.85 | 0.07 | 4 | 16.9% | 0.48 | 0.44 | 26.8% | 20.3% | 34.0% | 33.5%/24.6% | 3.6 (interpolated) | pass | 0.350 (unverified) | 0.87 |
| 53 | `cfg_1792` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=60, dn_length=20, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 780/174/714 | 1668 | 27.5% | 5.0% | 0.93 | -8.2% | 449 | 1.18 | 24.3% | 726.1 | 8/8 | 0.88 | 0.79 | 0.14 | 4 | 16.0% | 0.39 | 0.48 | 16.8% | 8.5% | 10.2% | 23.9%/18.5% | 2.5 (interpolated) | pass | 0.361 (unverified) | 0.77 |
| 54 | `cfg_a9e3` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 197/343/802 | 1342 | 30.8% | 5.5% | 0.92 | -7.4% | 309 | 1.20 | 29.3% | 592.5 | 8/8 | 1.00 | 0.85 | 0.07 | 4 | 13.3% | 0.50 | 0.50 | 22.1% | 14.2% | 27.1% | 29.2%/23.8% | 2.9 (interpolated) | pass | 0.353 (unverified) | 1.22 |
| 55 | `cfg_1854` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=50, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=3 | 937/291/285 | 1513 | 35.1% | 6.2% | 0.91 | -7.4% | 370 | 1.15 | 37.8% | 666.2 | 9/9 | 1.00 | 0.76 | 0.15 | 4 | 18.1% | 0.45 | 0.38 | 24.3% | 16.0% | 24.4% | 32.2%/25.7% | 3.0 (interpolated) | pass | 0.344 (unverified) | 0.68 |
| 56 | `cfg_46cb` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=60, dn_length=50, dn_trend=on, dn_exit=mid, stop=0.75, sat_pivot=3 | 214/216/1438 | 1868 | 25.9% | 4.7% | 0.83 | -5.1% | 301 | 1.18 | 24.0% | 820.9 | 7/7 | 1.00 | 0.83 | 0.01 | 4 | 13.8% | 0.43 | 0.55 | 15.1% | 5.0% | 20.3% | 22.7%/16.4% | 2.3 (interpolated) | pass | 0.282 (unverified) | 0.21 |
| 57 | `cfg_e355` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=30, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 365/237/729 | 1331 | 25.1% | 4.6% | 0.89 | -6.7% | 315 | 1.18 | 26.8% | 581.6 | 7/7 | 1.00 | 0.84 | 0.05 | 4 | 13.0% | 0.42 | 0.48 | 17.1% | 9.5% | 14.8% | 23.7%/19.8% | 2.7 (interpolated) | pass | 0.328 (unverified) | 0.95 |
| 58 | `cfg_627f` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=30, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=3 | 434/229/796 | 1459 | 27.9% | 5.0% | 0.93 | -6.3% | 315 | 1.17 | 27.6% | 646.0 | 8/8 | 1.00 | 0.81 | 0.12 | 3 | 14.2% | 0.45 | 0.43 | 20.2% | 11.5% | 14.0% | 25.7%/21.7% | 2.8 (interpolated) | pass | 0.361 (unverified) | 0.72 |
| 59 | `cfg_ea1d` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=30, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 247/324/813 | 1384 | 29.4% | 5.3% | 0.92 | -6.7% | 309 | 1.18 | 28.4% | 612.6 | 9/9 | 1.00 | 0.87 | 0.05 | 4 | 12.7% | 0.52 | 0.48 | 21.4% | 13.7% | 19.0% | 28.0%/22.5% | 3.0 (interpolated) | pass | 0.347 (unverified) | 0.87 |
| 60 | `cfg_04d6` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=360, dn_length=50, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=10 | 894/359/284 | 1537 | 35.0% | 6.2% | 0.86 | -8.6% | 291 | 1.16 | 38.4% | 677.6 | 8/8 | 1.00 | 0.86 | -0.00 | 4 | 24.2% | 0.31 | 0.44 | 24.7% | 14.4% | 33.7% | 30.8%/24.1% | 2.9 (interpolated) | pass | 0.307 (unverified) | 0.72 |
| 61 | `cfg_86c7` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=120, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 573/228/870 | 1671 | 32.0% | 5.7% | 0.97 | -6.1% | 380 | 1.17 | 29.7% | 738.3 | 10/10 | 1.00 | 0.85 | 0.12 | 4 | 18.6% | 0.36 | 0.37 | 20.2% | 11.3% | 28.7% | 30.2%/24.4% | 2.6 (interpolated) | pass | 0.394 (unverified) | 0.68 |
| 62 | `cfg_6b5e` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 240/325/820 | 1385 | 28.1% | 5.1% | 0.86 | -8.3% | 314 | 1.18 | 28.9% | 611.0 | 9/9 | 1.00 | 0.91 | -0.05 | 4 | 12.5% | 0.49 | 0.53 | 18.4% | 10.9% | 24.0% | 25.7%/19.0% | 2.8 (interpolated) | pass | 0.296 (unverified) | 1.05 |
| 63 | `cfg_19e0` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=120, dn_length=50, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=10 | 654/332/296 | 1282 | 29.9% | 5.4% | 0.83 | -6.7% | 290 | 1.16 | 35.9% | 567.0 | 8/8 | 1.00 | 0.86 | -0.03 | 4 | 17.7% | 0.37 | 0.45 | 22.9% | 14.9% | 28.8% | 26.4%/21.0% | 3.1 (interpolated) | pass | 0.285 (unverified) | 0.72 |
| 64 | `cfg_9d06` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=20, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 859/156/781 | 1796 | 28.6% | 5.2% | 0.92 | -7.9% | 418 | 1.17 | 25.1% | 787.8 | 10/10 | 1.00 | 0.81 | 0.12 | 4 | 17.0% | 0.39 | 0.43 | 17.7% | 8.8% | 15.9% | 25.8%/20.9% | 2.5 (interpolated) | pass | 0.351 (unverified) | 0.49 |
| 65 | `cfg_bef2` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=30, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 411/224/729 | 1364 | 23.8% | 4.4% | 0.88 | -7.7% | 612 | 1.17 | 25.7% | 593.5 | 8/8 | 1.00 | 0.80 | 0.08 | 4 | 11.4% | 0.46 | 0.46 | 15.0% | 7.9% | 14.8% | 22.4%/17.7% | 2.6 (interpolated) | pass | 0.318 (unverified) | 0.78 |
| 66 | `cfg_ce3f` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=30, dn_length=150, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 172/331/818 | 1321 | 27.7% | 5.0% | 0.87 | -5.8% | 307 | 1.18 | 28.1% | 586.4 | 8/8 | 1.00 | 0.79 | 0.08 | 4 | 11.8% | 0.53 | 0.51 | 19.6% | 12.9% | 16.4% | 25.6%/21.7% | 2.9 (interpolated) | pass | 0.308 (unverified) | 0.86 |
| 67 | `cfg_a770` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=10 | 587/384/300 | 1271 | 33.1% | 5.9% | 0.87 | -8.4% | 306 | 1.17 | 35.5% | 563.3 | 9/9 | 1.00 | 0.81 | 0.05 | 4 | 16.2% | 0.46 | 0.46 | 25.8% | 18.4% | 38.7% | 30.6%/26.4% | 3.3 (interpolated) | pass | 0.309 (unverified) | 0.88 |
| 68 | `cfg_095b` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=50, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 799/273/268 | 1340 | 31.9% | 5.7% | 0.90 | -6.1% | 304 | 1.17 | 33.0% | 591.2 | 10/10 | 1.00 | 0.76 | 0.14 | 3 | 15.0% | 0.49 | 0.40 | 23.5% | 15.7% | 26.4% | 29.7%/23.4% | 3.1 (interpolated) | pass | 0.333 (unverified) | 0.64 |
| 69 | `cfg_37b5` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=30, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 369/237/767 | 1373 | 24.6% | 4.5% | 0.85 | -6.6% | 315 | 1.16 | 27.7% | 608.5 | 8/8 | 1.00 | 0.79 | 0.06 | 4 | 14.1% | 0.42 | 0.54 | 16.7% | 9.3% | 12.5% | 23.3%/18.1% | 2.7 (interpolated) | pass | 0.292 (unverified) | 0.76 |
| 70 | `cfg_66b1` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=360, dn_length=50, dn_trend=on, dn_exit=mid, stop=0.75, sat_pivot=5 | 318/259/1885 | 2462 | 26.5% | 4.8% | 0.79 | -7.6% | 295 | 1.14 | 29.3% | 1081.7 | 8/8 | 1.00 | 0.73 | 0.05 | 4 | 16.6% | 0.37 | 0.55 | 12.7% | -0.8% | 23.1% | 22.1%/15.5% | 2.0 (interpolated) | pass | 0.245 (unverified) | 0.36 |
| 71 | `cfg_17b0` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=360, dn_length=50, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 768/293/1060 | 2121 | 33.4% | 5.9% | 0.86 | -7.0% | 483 | 1.14 | 35.6% | 934.6 | 9/9 | 1.00 | 0.78 | 0.08 | 4 | 18.5% | 0.38 | 0.44 | 18.5% | 7.9% | 30.8% | 30.1%/24.4% | 2.4 (interpolated) | pass | 0.306 (unverified) | 0.81 |
| 72 | `cfg_b539` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 410/316/912 | 1638 | 30.2% | 5.4% | 0.87 | -6.2% | 306 | 1.16 | 30.9% | 721.7 | 10/10 | 1.00 | 0.77 | 0.10 | 4 | 15.5% | 0.42 | 0.46 | 20.1% | 10.4% | 31.2% | 28.0%/23.6% | 2.6 (interpolated) | pass | 0.310 (unverified) | 0.79 |
| 73 | `cfg_007c` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=360, dn_length=20, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=5 | 1156/223/1022 | 2401 | 30.7% | 5.5% | 0.83 | -7.0% | 421 | 1.13 | 32.1% | 1046.4 | 9/9 | 1.00 | 0.72 | 0.11 | 4 | 19.8% | 0.35 | 0.45 | 16.3% | 3.3% | 20.9% | 27.3%/21.4% | 2.2 (interpolated) | pass | 0.284 (unverified) | 0.65 |
| 74 | `cfg_b52e` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=20, dn_trend=on, dn_exit=mid, stop=0.75, sat_pivot=5 | 524/142/1591 | 2257 | 23.7% | 4.3% | 0.84 | -4.3% | 201 | 1.15 | 22.3% | 996.4 | 9/9 | 0.89 | 0.69 | 0.15 | 4 | 13.1% | 0.45 | 0.51 | 10.4% | -1.7% | 2.0% | 19.9%/15.2% | 1.9 (interpolated) | pass | 0.284 (unverified) | 0.04 |
| 75 | `cfg_98e5` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=50, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=10 | 806/281/251 | 1338 | 28.5% | 5.1% | 0.81 | -8.3% | 315 | 1.15 | 33.9% | 590.6 | 9/9 | 1.00 | 0.83 | -0.02 | 4 | 17.5% | 0.35 | 0.45 | 21.8% | 13.5% | 32.6% | 26.6%/22.3% | 2.9 (interpolated) | pass | 0.269 (unverified) | 0.71 |
| 76 | `cfg_ffb7` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=50, dn_trend=on, dn_exit=mid, stop=0.75, sat_pivot=5 | 274/205/1536 | 2015 | 24.9% | 4.5% | 0.81 | -5.9% | 290 | 1.16 | 25.1% | 884.2 | 9/9 | 1.00 | 0.77 | 0.04 | 4 | 14.0% | 0.38 | 0.50 | 12.7% | 2.4% | 17.5% | 22.6%/16.2% | 2.1 (interpolated) | pass | 0.270 (unverified) | 0.22 |
| 77 | `cfg_2009` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 769/368/291 | 1428 | 30.3% | 5.4% | 0.82 | -6.5% | 303 | 1.15 | 34.4% | 631.7 | 10/10 | 1.00 | 0.77 | 0.05 | 4 | 11.2% | 0.57 | 0.45 | 22.9% | 13.1% | 26.7% | 28.9%/22.8% | 2.9 (interpolated) | pass | 0.271 (unverified) | 0.67 |
| 78 | `cfg_9e09` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=30, dn_length=20, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 818/149/683 | 1650 | 20.4% | 3.8% | 0.80 | -9.0% | 542 | 1.15 | 22.6% | 721.9 | 8/8 | 0.88 | 0.77 | 0.03 | 4 | 10.1% | 0.48 | 0.47 | 11.8% | 2.6% | 4.3% | 17.8%/13.5% | 2.2 (interpolated) | pass | 0.251 (unverified) | 0.45 |
| 79 | `cfg_62eb` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=60, dn_length=20, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 829/153/727 | 1709 | 22.6% | 4.2% | 0.81 | -9.6% | 542 | 1.15 | 23.8% | 746.2 | 9/9 | 0.89 | 0.80 | 0.01 | 4 | 12.1% | 0.43 | 0.52 | 13.2% | 3.1% | 8.3% | 19.1%/14.4% | 2.2 (interpolated) | pass | 0.259 (unverified) | 0.63 |
| 80 | `cfg_5607` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=120, dn_length=80, dn_trend=on, dn_exit=mid, stop=0.75, sat_pivot=5 | 155/274/1563 | 1992 | 24.3% | 4.4% | 0.77 | -5.1% | 316 | 1.16 | 25.8% | 874.4 | 9/9 | 1.00 | 0.73 | 0.04 | 4 | 14.9% | 0.34 | 0.55 | 13.7% | 2.3% | 15.1% | 22.2%/16.9% | 2.1 (interpolated) | pass | 0.239 (unverified) | 0.22 |
| 81 | `cfg_8e5d` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=360, dn_length=80, dn_trend=on, dn_exit=mid, stop=0.75, sat_pivot=5 | 199/328/1912 | 2439 | 26.0% | 4.7% | 0.76 | -7.2% | 432 | 1.14 | 30.0% | 1070.1 | 8/8 | 1.00 | 0.76 | -0.00 | 4 | 16.4% | 0.37 | 0.59 | 13.1% | -0.9% | 18.2% | 22.0%/17.0% | 2.0 (interpolated) | pass | 0.223 (unverified) | 0.31 |
| 82 | `cfg_11b5` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=120, dn_length=50, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 989/265/238 | 1492 | 28.0% | 5.1% | 0.81 | -6.0% | 506 | 1.14 | 32.7% | 661.4 | 10/10 | 1.00 | 0.77 | 0.04 | 4 | 14.4% | 0.44 | 0.42 | 19.5% | 9.7% | 20.9% | 25.7%/19.6% | 2.7 (interpolated) | pass | 0.266 (unverified) | 0.53 |
| 83 | `cfg_fd76` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=30, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 521/375/301 | 1197 | 29.7% | 5.3% | 0.84 | -7.0% | 365 | 1.17 | 32.7% | 528.2 | 9/9 | 1.00 | 0.77 | 0.07 | 3 | 10.6% | 0.61 | 0.47 | 21.6% | 15.9% | 24.9% | 26.9%/22.8% | 3.3 (interpolated) | pass | 0.283 (unverified) | 0.93 |
| 84 | `cfg_38e8` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=30, dn_length=80, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=3 | 547/375/312 | 1234 | 27.6% | 5.0% | 0.78 | -7.4% | 365 | 1.15 | 33.1% | 546.4 | 8/8 | 1.00 | 0.71 | 0.06 | 3 | 9.2% | 0.65 | 0.51 | 19.3% | 13.3% | 20.1% | 25.7%/20.2% | 3.0 (interpolated) | pass | 0.240 (unverified) | 0.96 |
| 85 | `cfg_04e8` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=5.0, tw_cutoff=30, dn_length=20, dn_trend=on, dn_exit=mid, stop=1.5, sat_pivot=10 | 789/158/679 | 1626 | 19.9% | 3.7% | 0.77 | -8.5% | 667 | 1.14 | 23.0% | 711.2 | 7/7 | 0.86 | 0.75 | 0.02 | 4 | 9.8% | 0.48 | 0.54 | 11.4% | 2.5% | 2.4% | 18.4%/14.2% | 2.2 (interpolated) | pass | 0.232 (unverified) | 0.64 |
| 86 | `cfg_5080` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=3.0, tw_cutoff=30, dn_length=50, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=5 | 750/267/249 | 1266 | 24.9% | 4.6% | 0.77 | -6.9% | 452 | 1.14 | 31.0% | 561.1 | 9/9 | 1.00 | 0.66 | 0.11 | 3 | 10.6% | 0.52 | 0.47 | 18.2% | 11.0% | 20.8% | 23.5%/18.5% | 2.8 (interpolated) | pass | 0.235 (unverified) | 0.70 |
| 87 | `cfg_71e4` | timeframe=5min, legs=both, tw_direction=both, rsi_filter=tl, ce_mult=2.0, tw_cutoff=120, dn_length=50, dn_trend=on, dn_exit=mid, stop=3.0, sat_pivot=10 | 880/267/218 | 1365 | 25.1% | 4.6% | 0.76 | -6.8% | 612 | 1.14 | 31.2% | 594.9 | 9/9 | 1.00 | 0.70 | 0.06 | 4 | 15.6% | 0.35 | 0.48 | 15.1% | 8.0% | 25.1% | 23.1%/17.1% | 2.6 (interpolated) | pass | 0.231 (unverified) | 0.78 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 10.0% / 1.39 / 320 | -2.8% / -0.58 / 337 | 23.0% / 2.44 / 296 | 7.7% / 1.72 / 305 | 7.7% / 1.04 / 293 |
| 2 | 8.6% / 1.25 / 377 | -2.9% / -0.64 / 391 | 20.6% / 2.13 / 365 | 7.9% / 1.85 / 367 | 11.3% / 1.62 / 328 |
| 3 | 10.5% / 1.55 / 340 | -5.5% / -1.19 / 357 | 15.1% / 1.56 / 332 | 10.6% / 2.19 / 321 | 11.1% / 1.45 / 306 |
| 4 | 16.7% / 1.77 / 311 | -3.2% / -0.60 / 304 | 30.8% / 2.25 / 301 | 5.7% / 1.12 / 290 | 5.9% / 0.67 / 299 |
| 5 | 15.9% / 1.72 / 330 | -2.7% / -0.50 / 316 | 25.8% / 2.08 / 317 | 7.8% / 1.47 / 302 | 4.6% / 0.54 / 307 |
| 6 | 6.9% / 1.28 / 301 | -4.4% / -1.01 / 325 | 15.7% / 1.91 / 277 | 8.8% / 2.08 / 288 | 9.7% / 1.34 / 269 |
| 7 | 11.1% / 1.31 / 382 | -4.6% / -0.93 / 382 | 20.4% / 1.86 / 367 | 9.5% / 1.92 / 351 | 10.0% / 1.23 / 350 |
| 8 | 15.7% / 1.70 / 310 | -5.1% / -0.97 / 306 | 21.6% / 1.70 / 305 | 10.2% / 1.88 / 290 | 6.3% / 0.72 / 287 |
| 9 | 9.0% / 1.41 / 295 | -4.9% / -1.23 / 318 | 20.5% / 2.23 / 275 | 9.6% / 2.33 / 282 | 4.4% / 0.67 / 274 |
| 10 | 9.4% / 1.37 / 330 | -5.6% / -1.21 / 349 | 17.2% / 1.59 / 323 | 9.7% / 1.99 / 312 | 11.3% / 1.47 / 305 |
| 11 | 7.8% / 1.18 / 445 | -1.1% / -0.28 / 448 | 14.2% / 1.63 / 453 | 2.9% / 0.88 / 444 | 10.4% / 1.76 / 392 |
| 12 | 10.5% / 1.52 / 391 | -1.7% / -0.39 / 416 | 13.1% / 1.44 / 395 | 5.3% / 1.50 / 369 | 6.9% / 1.11 / 362 |
| 13 | 13.1% / 1.61 / 259 | -2.0% / -0.38 / 272 | 26.2% / 2.33 / 246 | 3.8% / 0.83 / 259 | 3.1% / 0.40 / 251 |
| 14 | 7.5% / 1.32 / 311 | -5.0% / -1.22 / 335 | 12.9% / 1.71 / 286 | 8.6% / 1.91 / 303 | 10.6% / 1.43 / 276 |
| 15 | 7.3% / 1.10 / 363 | -6.1% / -1.44 / 375 | 11.5% / 1.23 / 350 | 11.3% / 2.11 / 342 | 14.6% / 1.83 / 322 |
| 16 | 12.8% / 1.59 / 279 | -1.3% / -0.24 / 282 | 20.3% / 2.10 / 261 | 5.7% / 1.22 / 270 | 1.6% / 0.23 / 259 |
| 17 | 7.8% / 1.29 / 352 | -5.1% / -1.45 / 376 | 15.7% / 1.75 / 345 | 9.6% / 2.41 / 346 | 7.8% / 1.25 / 311 |
| 18 | 8.3% / 1.25 / 342 | -3.0% / -0.64 / 349 | 15.9% / 1.99 / 307 | 8.0% / 1.78 / 323 | 6.9% / 0.95 / 311 |
| 19 | 12.8% / 1.69 / 278 | -2.1% / -0.42 / 284 | 20.3% / 2.02 / 261 | 5.1% / 1.05 / 281 | 3.3% / 0.43 / 266 |
| 20 | 12.5% / 1.53 / 473 | -2.6% / -0.59 / 469 | 10.0% / 1.08 / 492 | 5.4% / 1.38 / 434 | 8.8% / 1.27 / 438 |
| 21 | 11.0% / 1.35 / 466 | -2.9% / -0.66 / 465 | 12.9% / 1.30 / 483 | 5.2% / 1.35 / 430 | 9.0% / 1.30 / 439 |
| 22 | 9.0% / 1.48 / 364 | -4.3% / -1.26 / 392 | 12.6% / 1.43 / 370 | 8.1% / 2.29 / 342 | 3.8% / 0.69 / 340 |
| 23 | 7.1% / 1.15 / 397 | -3.3% / -0.80 / 403 | 10.9% / 1.41 / 375 | 8.6% / 1.92 / 384 | 10.1% / 1.42 / 348 |
| 24 | 12.5% / 1.67 / 301 | -1.4% / -0.27 / 294 | 15.3% / 1.81 / 277 | 6.8% / 1.39 / 290 | 3.0% / 0.41 / 273 |
| 25 | 7.2% / 1.08 / 332 | -3.3% / -0.72 / 341 | 17.6% / 1.90 / 298 | 6.8% / 1.49 / 318 | 6.8% / 0.93 / 311 |
| 26 | 7.0% / 1.34 / 287 | -5.9% / -1.62 / 309 | 14.5% / 1.79 / 257 | 10.2% / 2.51 / 272 | 4.3% / 0.69 / 254 |
| 27 | 12.8% / 1.70 / 278 | -3.7% / -0.70 / 287 | 14.1% / 1.29 / 272 | 7.5% / 1.45 / 266 | 6.3% / 0.76 / 265 |
| 28 | 9.8% / 1.52 / 313 | -5.4% / -1.38 / 326 | 15.2% / 1.96 / 286 | 9.6% / 2.26 / 299 | 2.6% / 0.42 / 288 |
| 29 | 11.5% / 1.55 / 265 | -1.4% / -0.27 / 259 | 19.8% / 1.98 / 240 | 5.1% / 1.08 / 268 | 2.4% / 0.32 / 250 |
| 30 | 6.0% / 1.18 / 369 | -4.7% / -1.26 / 391 | 6.2% / 0.87 / 357 | 8.7% / 2.00 / 367 | 12.9% / 1.90 / 311 |
| 31 | 4.7% / 0.65 / 475 | -4.5% / -1.04 / 463 | 12.3% / 1.31 / 459 | 9.5% / 1.93 / 440 | 11.7% / 1.45 / 422 |
| 32 | 12.7% / 1.69 / 299 | -3.1% / -0.60 / 298 | 9.3% / 0.97 / 288 | 9.0% / 1.73 / 281 | 5.5% / 0.69 / 273 |
| 33 | 7.7% / 1.24 / 356 | -4.6% / -1.33 / 386 | 14.1% / 1.53 / 362 | 8.1% / 2.28 / 339 | 3.8% / 0.70 / 340 |
| 34 | 5.3% / 1.01 / 312 | -4.9% / -1.23 / 339 | 8.6% / 1.22 / 292 | 9.5% / 2.19 / 307 | 11.6% / 1.58 / 279 |
| 35 | 6.5% / 0.80 / 367 | -0.9% / -0.15 / 344 | 15.3% / 1.46 / 348 | 8.1% / 1.47 / 333 | 7.8% / 0.88 / 339 |
| 36 | 5.9% / 0.90 / 326 | -2.2% / -0.46 / 321 | 17.9% / 1.90 / 284 | 6.4% / 1.42 / 310 | 6.5% / 0.87 / 299 |
| 37 | 14.6% / 1.78 / 362 | -5.1% / -1.08 / 368 | 16.2% / 1.63 / 348 | 5.1% / 1.12 / 353 | 5.3% / 0.72 / 318 |
| 38 | 16.0% / 1.87 / 292 | -4.0% / -0.79 / 296 | 21.2% / 2.11 / 272 | 4.4% / 0.95 / 279 | -0.3% / 0.00 / 273 |
| 39 | 9.7% / 1.39 / 259 | -3.3% / -0.74 / 270 | 19.4% / 2.05 / 244 | 6.8% / 1.54 / 254 | -1.4% / -0.15 / 243 |
| 40 | 10.7% / 1.44 / 265 | -3.5% / -0.66 / 261 | 13.4% / 1.23 / 250 | 8.2% / 1.62 / 255 | 6.0% / 0.73 / 249 |
| 41 | 10.8% / 1.69 / 296 | -5.5% / -1.58 / 305 | 12.5% / 1.85 / 268 | 9.4% / 2.24 / 285 | 0.3% / 0.08 / 267 |
| 42 | 7.4% / 1.33 / 287 | -6.1% / -1.83 / 296 | 11.8% / 1.75 / 256 | 9.7% / 2.30 / 272 | 3.2% / 0.56 / 244 |
| 43 | 6.6% / 1.09 / 347 | -4.0% / -1.18 / 362 | 13.6% / 1.48 / 351 | 7.4% / 2.11 / 331 | 4.6% / 0.83 / 322 |
| 44 | 6.2% / 0.98 / 372 | -5.3% / -1.24 / 383 | 7.1% / 0.83 / 372 | 9.1% / 2.04 / 356 | 14.7% / 1.86 / 331 |
| 45 | 6.8% / 0.83 / 343 | -2.5% / -0.48 / 333 | 19.8% / 1.64 / 330 | 6.7% / 1.23 / 322 | 8.2% / 0.91 / 333 |
| 46 | 7.9% / 1.42 / 296 | -6.8% / -1.93 / 315 | 12.2% / 1.62 / 266 | 10.0% / 2.29 / 285 | 4.3% / 0.68 / 258 |
| 47 | 8.3% / 1.16 / 297 | -4.2% / -0.85 / 307 | 13.7% / 1.21 / 290 | 7.9% / 1.45 / 292 | 10.2% / 1.20 / 282 |
| 48 | 9.3% / 1.32 / 240 | -4.0% / -0.87 / 259 | 24.2% / 2.20 / 229 | 4.7% / 1.08 / 244 | -0.3% / -0.00 / 235 |
| 49 | 12.4% / 1.64 / 287 | -5.0% / -0.96 / 286 | 11.0% / 1.08 / 282 | 10.1% / 1.94 / 274 | 4.2% / 0.52 / 261 |
| 50 | 3.7% / 0.80 / 371 | -4.9% / -1.35 / 395 | 3.9% / 0.56 / 361 | 9.0% / 2.22 / 371 | 15.1% / 2.16 / 314 |
| 51 | 5.3% / 0.66 / 331 | -1.2% / -0.22 / 308 | 18.6% / 1.56 / 314 | 7.4% / 1.37 / 308 | 7.8% / 0.86 / 317 |
| 52 | 8.9% / 1.38 / 244 | -3.5% / -0.72 / 263 | 16.3% / 1.59 / 230 | 6.2% / 1.36 / 241 | 4.8% / 0.62 / 232 |
| 53 | 5.3% / 1.13 / 345 | -6.3% / -1.94 / 367 | 9.6% / 1.20 / 328 | 10.0% / 2.58 / 337 | 7.2% / 1.21 / 291 |
| 54 | 6.0% / 1.12 / 276 | -6.0% / -1.63 / 300 | 15.4% / 1.65 / 248 | 9.2% / 2.23 / 264 | 4.2% / 0.66 / 254 |
| 55 | 13.9% / 1.79 / 321 | -4.0% / -0.84 / 311 | 14.4% / 1.68 / 292 | 5.7% / 1.18 / 299 | 2.1% / 0.30 / 290 |
| 56 | 8.0% / 1.31 / 379 | -4.4% / -1.25 / 405 | 10.7% / 1.24 / 379 | 6.5% / 1.88 / 355 | 3.5% / 0.65 / 350 |
| 57 | 5.9% / 1.13 / 283 | -5.4% / -1.61 / 290 | 10.6% / 1.54 / 248 | 9.5% / 2.35 / 267 | 3.1% / 0.55 / 243 |
| 58 | 10.8% / 1.66 / 308 | -4.9% / -1.35 / 312 | 12.0% / 1.78 / 273 | 8.5% / 2.08 / 289 | -0.1% / 0.02 / 277 |
| 59 | 9.9% / 1.53 / 285 | -5.5% / -1.56 / 295 | 14.8% / 1.80 / 259 | 8.3% / 1.98 / 278 | 0.2% / 0.06 / 267 |
| 60 | 7.6% / 1.07 / 320 | -2.9% / -0.59 / 315 | 9.1% / 0.93 / 308 | 8.9% / 1.63 / 305 | 8.6% / 1.05 / 289 |
| 61 | 6.3% / 1.05 / 347 | -4.3% / -1.02 / 357 | 11.3% / 1.54 / 318 | 9.2% / 2.04 / 331 | 6.7% / 0.93 / 318 |
| 62 | 6.9% / 1.22 / 285 | -6.8% / -1.91 / 306 | 13.9% / 1.56 / 257 | 8.8% / 2.02 / 278 | 3.8% / 0.60 / 259 |
| 63 | 8.8% / 1.37 / 267 | -2.8% / -0.58 / 273 | 10.4% / 1.23 / 247 | 7.7% / 1.67 / 255 | 3.3% / 0.45 / 240 |
| 64 | 8.4% / 1.40 / 369 | -5.7% / -1.63 / 384 | 9.0% / 1.21 / 356 | 9.9% / 2.35 / 361 | 4.9% / 0.79 / 326 |
| 65 | 3.9% / 0.77 / 287 | -5.8% / -1.76 / 297 | 11.1% / 1.77 / 258 | 9.3% / 2.30 / 277 | 4.2% / 0.73 / 245 |
| 66 | 8.1% / 1.28 / 279 | -4.4% / -1.21 / 273 | 14.2% / 1.74 / 245 | 8.1% / 1.92 / 270 | 0.2% / 0.06 / 254 |
| 67 | 10.2% / 1.53 / 254 | -4.0% / -0.88 / 273 | 14.5% / 1.49 / 241 | 4.6% / 0.99 / 262 | 5.1% / 0.66 / 241 |
| 68 | 11.5% / 1.63 / 277 | -4.5% / -1.06 / 279 | 14.7% / 1.79 / 258 | 8.5% / 1.85 / 270 | -0.5% / -0.03 / 256 |
| 69 | 10.1% / 1.59 / 284 | -5.5% / -1.59 / 299 | 8.5% / 1.32 / 258 | 9.2% / 2.25 / 274 | 1.0% / 0.20 / 258 |
| 70 | 8.9% / 1.26 / 512 | -3.9% / -0.94 / 497 | 4.1% / 0.54 / 520 | 7.0% / 1.72 / 454 | 8.5% / 1.23 / 479 |
| 71 | 4.8% / 0.68 / 444 | -3.3% / -0.76 / 428 | 12.5% / 1.35 / 437 | 8.9% / 1.82 / 404 | 7.4% / 0.92 / 408 |
| 72 | 4.8% / 0.82 / 337 | -4.0% / -0.94 / 349 | 12.7% / 1.46 / 308 | 7.7% / 1.73 / 326 | 6.5% / 0.89 / 318 |
| 73 | 3.6% / 0.55 / 500 | -3.5% / -0.86 / 486 | 10.5% / 1.14 / 500 | 8.4% / 1.84 / 469 | 9.1% / 1.18 / 446 |
| 74 | 6.9% / 1.20 / 465 | -1.7% / -0.44 / 462 | 4.3% / 0.66 / 462 | 3.2% / 0.91 / 459 | 9.4% / 1.61 / 409 |
| 75 | 9.8% / 1.49 / 277 | -3.3% / -0.73 / 282 | 9.4% / 1.18 / 258 | 6.5% / 1.37 / 273 | 3.8% / 0.52 / 248 |
| 76 | 9.5% / 1.56 / 413 | -2.4% / -0.59 / 430 | 4.4% / 0.61 / 407 | 6.3% / 1.67 / 386 | 5.2% / 0.86 / 379 |
| 77 | 5.1% / 0.80 / 290 | -3.5% / -0.78 / 295 | 17.2% / 1.78 / 273 | 6.5% / 1.43 / 290 | 2.9% / 0.41 / 280 |
| 78 | 5.8% / 1.17 / 345 | -6.1% / -2.08 / 354 | 4.8% / 0.77 / 329 | 9.3% / 2.41 / 339 | 5.7% / 1.08 / 283 |
| 79 | 6.4% / 1.28 / 354 | -6.8% / -2.18 / 373 | 5.3% / 0.75 / 338 | 9.4% / 2.36 / 349 | 7.4% / 1.23 / 295 |
| 80 | 8.2% / 1.31 / 405 | -3.0% / -0.71 / 426 | 6.4% / 0.81 / 398 | 5.9% / 1.57 / 383 | 5.1% / 0.84 / 380 |
| 81 | 7.1% / 1.01 / 504 | -4.8% / -1.15 / 493 | 6.8% / 0.81 / 510 | 6.9% / 1.68 / 450 | 8.3% / 1.20 / 482 |
| 82 | 5.3% / 0.84 / 313 | -2.7% / -0.61 / 305 | 11.9% / 1.47 / 289 | 8.9% / 1.86 / 299 | 2.5% / 0.36 / 286 |
| 83 | 12.7% / 1.78 / 241 | -6.4% / -1.69 / 251 | 17.3% / 1.87 / 227 | 6.7% / 1.51 / 245 | -1.7% / -0.21 / 233 |
| 84 | 12.9% / 1.78 / 252 | -6.7% / -1.72 / 259 | 16.9% / 1.83 / 232 | 6.0% / 1.36 / 249 | -2.2% / -0.27 / 242 |
| 85 | 4.4% / 0.96 / 341 | -5.7% / -1.94 / 348 | 5.8% / 0.86 / 320 | 9.2% / 2.46 / 335 | 5.4% / 1.03 / 282 |
| 86 | 12.9% / 1.84 / 264 | -5.8% / -1.56 / 262 | 10.5% / 1.41 / 244 | 8.4% / 1.88 / 257 | -2.0% / -0.26 / 239 |
| 87 | 3.9% / 0.69 / 281 | -3.9% / -0.94 / 290 | 7.9% / 1.01 / 266 | 8.2% / 1.83 / 277 | 7.3% / 0.97 / 251 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_17b0` | 3 | 0.87 | 0.92/0.94 | 0.82/0.86 |
| 1 | `cfg_01d0` | 12 | 0.87 | 0.89/0.94 | 0.74/0.88 |
| 2 | `cfg_f388` | 4 | 0.88 | 0.88/0.89 | 0.82/0.85 |
| 3 | `cfg_f214` | 11 | 0.86 | 0.87/0.91 | 0.66/0.84 |
| 4 | `cfg_7214` | 10 | 0.80 | 0.83/0.89 | 0.74/0.83 |
| 5 | `cfg_a820` | 6 | 0.85 | 0.84/0.98 | 0.71/0.93 |
| 6 | `cfg_cc3d` | 14 | 0.81 | 0.78/0.85 | 0.65/0.80 |
| 7 | `cfg_0c1b` | 3 | 0.91 | 0.95/0.96 | 0.93/0.94 |
| 8 | `cfg_9e09` | 5 | 0.84 | 0.87/0.93 | 0.90/0.94 |
| 9 | `cfg_c2fc` | 8 | 0.90 | 0.91/0.94 | 0.75/0.89 |
| 10 | `cfg_135a` | 4 | 0.89 | 0.92/0.95 | 0.88/0.91 |
| 11 | `cfg_2b6e` | 8 | 0.86 | 0.90/0.93 | 0.75/0.90 |
| 12 | `cfg_bef2` | 6 | 0.81 | 0.89/0.95 | 0.89/0.96 |
| 13 | `cfg_095b` | 2 | 0.90 | 0.91/0.91 | 0.93/0.93 |
| 14 | `cfg_4abf` | 8 | 0.81 | 0.86/0.88 | 0.70/0.74 |
| 15 | `cfg_d61a` | 4 | 0.87 | 0.92/0.95 | 0.87/0.93 |
| 16 | `cfg_a445` | 9 | 0.83 | 0.92/0.95 | 0.86/0.91 |
| 17 | `cfg_6c97` | 8 | 0.88 | 0.92/0.95 | 0.75/0.87 |
| 18 | `cfg_a6c4` | 4 | 0.84 | 0.90/0.93 | 0.77/0.81 |
| 19 | `cfg_86c7` | 5 | 0.85 | 0.90/0.92 | 0.84/0.88 |
| 20 | `cfg_130e` | 4 | 0.84 | 0.88/0.90 | 0.73/0.75 |
| 21 | `cfg_1502` | 2 | 0.92 | 0.94/0.94 | 0.89/0.89 |
| 22 | `cfg_1792` | 2 | 0.88 | 0.93/0.93 | 0.94/0.94 |
| 23 | `cfg_5198` | 5 | 0.88 | 0.89/0.94 | 0.74/0.86 |
| 24 | `cfg_19e0` | 2 | 0.91 | 0.95/0.95 | 0.89/0.89 |
| 25 | `cfg_7664` | 4 | 0.88 | 0.91/0.93 | 0.86/0.89 |
| 26 | `cfg_b539` | 5 | 0.89 | 0.90/0.92 | 0.83/0.86 |
| 27 | `cfg_fd76` | 3 | 0.94 | 0.97/0.98 | 0.93/0.95 |
| 28 | `cfg_60bf` | 4 | 0.82 | 0.86/0.89 | 0.82/0.86 |
| 29 | `cfg_ea1d` | 6 | 0.86 | 0.95/0.97 | 0.92/0.94 |
| 30 | `cfg_79c4` | 5 | 0.83 | 0.83/0.87 | 0.70/0.77 |
| 31 | `cfg_a8ac` | 6 | 0.84 | 0.89/0.90 | 0.72/0.83 |
| 32 | `cfg_c541` | 8 | 0.86 | 0.92/0.95 | 0.83/0.90 |
| 33 | `cfg_fff9` | 2 | 0.98 | 0.99/0.99 | 0.98/0.98 |
| 34 | `cfg_73b9` | 7 | 0.85 | 0.90/0.92 | 0.78/0.88 |
| 35 | `cfg_4f7f` | 3 | 0.90 | 0.94/0.95 | 0.91/0.93 |
| 36 | `cfg_a9e3` | 4 | 0.91 | 0.95/0.97 | 0.89/0.94 |
| 37 | `cfg_59f5` | 6 | 0.83 | 0.88/0.90 | 0.88/0.88 |
| 38 | `cfg_ffb7` | 2 | 0.88 | 0.95/0.95 | 0.94/0.94 |
| 39 | `cfg_77d6` | 6 | 0.87 | 0.89/0.94 | 0.81/0.85 |
| 40 | `cfg_66b1` | 3 | 0.87 | 0.95/0.95 | 0.92/0.93 |
| 41 | `cfg_5c53` | 4 | 0.93 | 0.92/0.94 | 0.77/0.82 |
| 42 | `cfg_70c9` | 5 | 0.85 | 0.93/0.94 | 0.84/0.88 |
| 43 | `cfg_b52e` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 7.716e-04 over 960 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 80.0, participation ratio 2.3, 95%-variance components 22 (rank bound T = 1259); raw grid 960; raw + known prior 96266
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
