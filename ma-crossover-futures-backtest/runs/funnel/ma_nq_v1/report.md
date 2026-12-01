# Screening funnel -- ma_nq_v1 (development stages only)

- Code: `075819f750cc` (dirty working tree: True, diff sha256 `920bb881a8a2`)
- Config: `configs/funnel/ma_funnel_nq_v1.yaml` sha256 `a319bb94eb1f2f96`; seed 2026113002
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'ES': '2026-10-16', 'NQ': '2026-10-16'}
- Frozen manifest sha256: `0ba81a208835215e` (820 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No MA crossover has been scored on NQ futures. NQ 2023-2024 gated many other families (mean reversion, noise band, squeeze, NR-N, Donchian and more), and the researcher has read those results; the SPY/QQQ MA crossover funnels also covered 2023-2024 on the ETFs. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No MA crossover metrics have been computed on NQ futures 2025+. Other families were scored there (Donchian NQ 15m picks included), so the researcher has seen how that period treated intraday trend following.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 5184 | 5184 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 5184 | 5181 | 3 | 0 |  | 0 | 99.94 | 99.94 |  |
| 2 trade count & coverage | hard_gate | 5181 | 5136 | 45 | 0 |  | 5022 | 99.07 | 99.13 |  |
| 3 performance & risk | hard_gate | 5136 | 2007 | 3129 | 0 |  | 0 | 38.72 | 39.08 |  |
| 4 parameter stability | hard_gate | 2007 | 2006 | 1 | 0 |  | 0 | 38.70 | 99.95 |  |
| 5 time stability | hard_gate | 2006 | 2001 | 5 | 0 |  | 1945 | 38.60 | 99.75 |  |
| 6 deduplication | dedup | 2001 | 820 |  |  | 1181 |  | 15.82 | 40.98 | best 2 per cluster |
| 7 execution stress | hard_gate | 820 | 820 | 0 | 0 |  | 0 | 15.82 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 820 |  |  |  |  |  |  |  | diagnostic only: unverified: 820 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s1:hard_reject:integrity:signal_not_taken | 3 |
| s2:hard_reject:completed_trades | 45 |
| s3:hard_reject:max_drawdown | 406 |
| s3:hard_reject:net_return | 581 |
| s3:hard_reject:sharpe | 3127 |
| s4:hard_reject:local_median_sharpe | 1 |
| s5:hard_reject:profitable_years | 5 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | cross/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_5f11` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 977/685/1147 | 2809 | 174.8% | 22.4% | 1.61 | -13.4% | 433 | 1.25 | 53.4% | 1431.1 | 6/6 | 1.00 | 1.22 | 0.38 | 4 | 58.9% | 0.66 | 0.22 | 144.4% | 118.3% | 171.8% | 146.2%/116.2% | 6.0 (interpolated) | pass | 0.765 (unverified) | 0.38 |
| 2 | `cfg_de85` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=30 | 124/354/557 | 1035 | 90.3% | 13.7% | 1.52 | -9.6% | 230 | 1.40 | 26.7% | 525.1 | 6/6 | 1.00 | 1.46 | 0.06 | 5 | 33.0% | 0.63 | 0.26 | 86.5% | 76.9% | 87.4% | 78.7%/61.7% | 9.6 (interpolated) | pass | 0.720 (unverified) | 0.41 |
| 3 | `cfg_d86a` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=30 | 193/374/572 | 1139 | 92.6% | 14.0% | 1.53 | -9.9% | 327 | 1.39 | 27.7% | 572.6 | 6/6 | 1.00 | 1.46 | 0.07 | 5 | 28.3% | 0.70 | 0.23 | 87.1% | 78.4% | 78.8% | 78.4%/63.0% | 9.1 (interpolated) | pass | 0.729 (unverified) | 0.29 |
| 4 | `cfg_d4f3` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=30 | 92/332/549 | 973 | 88.3% | 13.5% | 1.49 | -12.3% | 231 | 1.40 | 25.2% | 492.7 | 6/6 | 1.00 | 1.38 | 0.11 | 5 | 41.5% | 0.53 | 0.25 | 80.9% | 75.6% | 90.9% | 75.8%/60.5% | 9.8 (interpolated) | pass | 0.700 (unverified) | 0.50 |
| 5 | `cfg_f804` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=30 | 186/411/664 | 1261 | 116.5% | 16.7% | 1.68 | -8.8% | 197 | 1.39 | 30.6% | 645.1 | 6/6 | 1.00 | 1.55 | 0.13 | 5 | 39.5% | 0.66 | 0.23 | 107.5% | 97.3% | 79.2% | 97.0%/83.7% | 9.5 (interpolated) | pass | 0.837 (unverified) | 0.50 |
| 6 | `cfg_2186` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=30 | 49/325/551 | 925 | 86.0% | 13.2% | 1.53 | -9.2% | 184 | 1.42 | 24.0% | 470.4 | 5/5 | 1.00 | 1.28 | 0.24 | 5 | 37.7% | 0.56 | 0.26 | 81.1% | 76.6% | 69.7% | 76.2%/60.5% | 10.1 (interpolated) | pass | 0.729 (unverified) | 0.98 |
| 7 | `cfg_1a62` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 1469/715/1094 | 3278 | 179.0% | 22.8% | 1.57 | -13.6% | 357 | 1.24 | 57.5% | 1665.6 | 5/5 | 1.00 | 1.31 | 0.26 | 5 | 54.9% | 0.69 | 0.22 | 152.8% | 117.7% | 158.3% | 151.6%/126.7% | 5.4 (interpolated) | pass | 0.739 (unverified) | 0.44 |
| 8 | `cfg_3e63` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 536/631/1147 | 2314 | 165.9% | 21.6% | 1.66 | -11.8% | 391 | 1.29 | 48.2% | 1175.4 | 6/6 | 1.00 | 1.23 | 0.43 | 5 | 52.1% | 0.69 | 0.20 | 148.8% | 125.1% | 120.6% | 143.8%/119.1% | 6.7 (interpolated) | pass | 0.809 (unverified) | 0.41 |
| 9 | `cfg_2bac` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=30 | 55/303/496 | 854 | 84.9% | 13.1% | 1.58 | -8.5% | 162 | 1.45 | 22.5% | 434.7 | 6/6 | 1.00 | 1.29 | 0.30 | 5 | 41.0% | 0.52 | 0.24 | 81.6% | 76.7% | 54.3% | 71.8%/58.9% | 10.9 (interpolated) | pass | 0.777 (unverified) | 0.67 |
| 10 | `cfg_feee` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=30 | 126/237/312 | 675 | 60.1% | 9.9% | 1.53 | -4.1% | 150 | 1.51 | 17.6% | 340.4 | 5/5 | 1.00 | 1.33 | 0.20 | 5 | 33.8% | 0.44 | 0.32 | 56.7% | 49.7% | 45.9% | 50.7%/43.0% | 10.5 (interpolated) | pass | 0.746 (unverified) | 0.40 |
| 11 | `cfg_1dae` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=30 | 86/231/309 | 626 | 60.1% | 9.9% | 1.56 | -3.1% | 150 | 1.53 | 16.9% | 315.8 | 6/6 | 1.00 | 1.47 | 0.09 | 5 | 32.9% | 0.45 | 0.32 | 53.9% | 50.7% | 45.9% | 51.1%/44.9% | 11.4 (interpolated) | pass | 0.767 (unverified) | 0.54 |
| 12 | `cfg_acaf` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=off | 477/391/580 | 1448 | 84.1% | 13.0% | 1.41 | -8.3% | 355 | 1.30 | 29.7% | 733.5 | 6/6 | 1.00 | 1.19 | 0.22 | 5 | 44.2% | 0.47 | 0.28 | 74.3% | 64.6% | 78.1% | 72.2%/56.0% | 6.8 (interpolated) | pass | 0.624 (unverified) | 0.53 |
| 13 | `cfg_a669` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 205/0/463 | 668 | 217.8% | 26.0% | 1.58 | -11.3% | 281 | 1.77 | 57.9% | 337.9 | 6/6 | 1.00 | 1.23 | 0.36 | 4 | 91.8% | 0.58 | 0.40 | 214.6% | 203.0% | 171.6% | 181.2%/140.5% | 23.5 (interpolated) | pass | 0.759 (unverified) | 0.69 |
| 14 | `cfg_2ba8` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 761/660/1204 | 2625 | 120.1% | 17.1% | 1.37 | -11.6% | 266 | 1.19 | 51.0% | 1339.1 | 6/6 | 1.00 | 1.27 | 0.11 | 5 | 53.3% | 0.56 | 0.25 | 97.1% | 76.8% | 148.6% | 103.8%/81.5% | 5.2 (interpolated) | pass | 0.586 (unverified) | 0.86 |
| 15 | `cfg_d6a5` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 91/362/728 | 1181 | 81.9% | 12.7% | 1.37 | -6.0% | 313 | 1.30 | 27.3% | 605.2 | 6/6 | 1.00 | 1.16 | 0.21 | 5 | 45.4% | 0.45 | 0.27 | 75.9% | 64.8% | 115.1% | 73.8%/59.5% | 8.0 (interpolated) | pass | 0.586 (unverified) | 0.89 |
| 16 | `cfg_7bc7` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 170/0/475 | 645 | 230.4% | 27.0% | 1.68 | -9.3% | 182 | 1.76 | 52.0% | 326.1 | 5/5 | 1.00 | 1.21 | 0.48 | 5 | 121.3% | 0.47 | 0.38 | 222.1% | 218.3% | 104.7% | 193.7%/145.6% | n/a (profitable_beyond_25.0x) | pass | 0.827 (unverified) | 0.82 |
| 17 | `cfg_2e94` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=144, direction=both, hold=session, stop=3.0, adx_filter=30 | 410/636/353 | 1399 | 144.8% | 19.6% | 1.57 | -11.3% | 393 | 1.31 | 46.6% | 719.6 | 7/7 | 1.00 | 1.29 | 0.28 | 5 | 46.3% | 0.68 | 0.21 | 121.7% | 116.8% | 113.2% | 122.8%/96.4% | 9.4 (interpolated) | pass | 0.748 (unverified) | 0.49 |
| 18 | `cfg_121f` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=30 | 112/218/315 | 645 | 57.6% | 9.5% | 1.50 | -3.4% | 189 | 1.50 | 16.9% | 325.5 | 5/5 | 1.00 | 1.20 | 0.31 | 5 | 33.1% | 0.43 | 0.34 | 51.5% | 47.8% | 41.2% | 49.1%/40.1% | 10.5 (interpolated) | pass | 0.721 (unverified) | 0.29 |
| 19 | `cfg_4e04` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=144, direction=both, hold=session, stop=3.0, adx_filter=30 | 487/644/358 | 1489 | 127.8% | 17.9% | 1.44 | -10.6% | 392 | 1.27 | 47.7% | 763.6 | 6/6 | 1.00 | 1.31 | 0.13 | 4 | 39.3% | 0.69 | 0.23 | 118.5% | 102.7% | 114.9% | 109.9%/87.0% | 8.7 (interpolated) | pass | 0.648 (unverified) | 0.36 |
| 20 | `cfg_8ac6` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=55, direction=long, hold=session, stop=1.5, adx_filter=30 | 33/210/323 | 566 | 52.8% | 8.8% | 1.45 | -3.3% | 113 | 1.48 | 15.8% | 286.7 | 6/6 | 1.00 | 1.28 | 0.17 | 5 | 35.8% | 0.27 | 0.35 | 49.5% | 47.4% | 41.5% | 46.7%/39.0% | 11.8 (interpolated) | pass | 0.674 (unverified) | 0.33 |
| 21 | `cfg_6305` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=30 | 49/300/517 | 866 | 62.8% | 10.2% | 1.26 | -10.4% | 346 | 1.34 | 22.7% | 435.3 | 6/6 | 1.00 | 1.25 | 0.02 | 4 | 26.4% | 0.58 | 0.30 | 58.6% | 54.1% | 69.0% | 55.3%/46.9% | 9.0 (interpolated) | pass | 0.484 (unverified) | 0.81 |
| 22 | `cfg_a434` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=30 | 66/224/327 | 617 | 65.0% | 10.5% | 1.64 | -3.7% | 116 | 1.57 | 17.3% | 310.4 | 6/6 | 1.00 | 1.26 | 0.38 | 5 | 38.8% | 0.40 | 0.29 | 62.3% | 57.4% | 45.1% | 56.8%/49.9% | 12.3 (interpolated) | pass | 0.825 (unverified) | 0.35 |
| 23 | `cfg_17ef` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 1164/691/1147 | 3002 | 180.0% | 22.9% | 1.73 | -7.5% | 297 | 1.24 | 54.2% | 1532.5 | 5/5 | 1.00 | 1.14 | 0.60 | 5 | 74.9% | 0.58 | 0.20 | 149.7% | 120.0% | 152.4% | 153.6%/128.9% | 5.7 (interpolated) | pass | 0.856 (unverified) | 0.57 |
| 24 | `cfg_7e23` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 100/0/212 | 312 | 116.7% | 16.7% | 1.47 | -10.2% | 345 | 2.10 | 34.7% | 154.6 | 6/6 | 1.00 | 1.25 | 0.22 | 4 | 35.0% | 0.50 | 0.53 | 112.8% | 109.8% | 101.6% | 101.0%/79.6% | n/a (profitable_beyond_25.0x) | pass | 0.676 (unverified) | 0.64 |
| 25 | `cfg_73a1` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=34, direction=long, hold=session, stop=1.5, adx_filter=30 | 48/205/329 | 582 | 53.5% | 9.0% | 1.52 | -2.5% | 119 | 1.50 | 16.3% | 296.2 | 4/4 | 1.00 | 1.21 | 0.31 | 5 | 34.5% | 0.36 | 0.33 | 51.9% | 47.3% | 42.5% | 48.8%/39.8% | 11.1 (interpolated) | pass | 0.730 (unverified) | 0.31 |
| 26 | `cfg_d7c6` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=30 | 39/215/328 | 582 | 54.3% | 9.1% | 1.48 | -2.3% | 119 | 1.50 | 16.3% | 294.2 | 6/6 | 1.00 | 1.32 | 0.16 | 5 | 35.7% | 0.34 | 0.33 | 52.0% | 47.7% | 35.3% | 49.6%/38.4% | 11.1 (interpolated) | pass | 0.696 (unverified) | 0.38 |
| 27 | `cfg_bc0f` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=30 | 69/304/529 | 902 | 81.4% | 12.7% | 1.44 | -12.4% | 371 | 1.39 | 22.9% | 459.3 | 6/6 | 1.00 | 1.39 | 0.04 | 5 | 40.3% | 0.51 | 0.28 | 74.9% | 71.2% | 70.8% | 71.2%/57.2% | 10.0 (interpolated) | pass | 0.650 (unverified) | 0.38 |
| 28 | `cfg_852f` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=144, direction=long, hold=session, stop=3.0, adx_filter=30 | 178/356/177 | 711 | 69.8% | 11.2% | 1.50 | -7.8% | 349 | 1.43 | 25.2% | 361.8 | 7/7 | 1.00 | 1.26 | 0.24 | 5 | 34.6% | 0.50 | 0.29 | 64.0% | 59.3% | 60.2% | 59.8%/49.3% | 10.7 (interpolated) | pass | 0.706 (unverified) | 0.37 |
| 29 | `cfg_36c8` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 201/0/534 | 735 | 150.8% | 20.2% | 1.34 | -9.8% | 183 | 1.53 | 52.1% | 373.5 | 6/6 | 1.00 | 1.17 | 0.16 | 4 | 74.8% | 0.50 | 0.44 | 140.5% | 138.1% | 101.4% | 132.0%/100.8% | 18.5 (interpolated) | pass | 0.552 (unverified) | 0.87 |
| 30 | `cfg_d824` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 77/0/207 | 284 | 90.9% | 13.8% | 1.28 | -11.3% | 267 | 1.96 | 32.1% | 141.3 | 6/6 | 1.00 | 1.26 | 0.03 | 4 | 29.7% | 0.52 | 0.59 | 89.7% | 87.5% | 89.3% | 78.0%/58.0% | n/a (profitable_beyond_25.0x) | pass | 0.501 (unverified) | 0.73 |
| 31 | `cfg_340d` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 269/0/327 | 596 | 67.4% | 10.9% | 1.49 | -8.6% | 197 | 1.52 | 17.7% | 299.0 | 4/4 | 1.00 | 1.15 | 0.34 | 5 | 35.1% | 0.40 | 0.34 | 64.3% | 62.2% | 53.6% | 61.4%/52.3% | 13.3 (interpolated) | pass | 0.692 (unverified) | 0.77 |
| 32 | `cfg_5484` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 202/0/303 | 505 | 65.0% | 10.5% | 1.35 | -7.2% | 482 | 1.54 | 19.9% | 254.6 | 6/6 | 0.83 | 1.22 | 0.13 | 5 | 29.9% | 0.42 | 0.36 | 60.6% | 55.0% | 53.0% | 54.2%/44.9% | 14.4 (interpolated) | pass | 0.563 (unverified) | 0.66 |
| 33 | `cfg_b835` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 111/0/225 | 336 | 89.7% | 13.7% | 1.31 | -9.3% | 503 | 1.85 | 30.6% | 166.7 | 6/6 | 1.00 | 1.15 | 0.15 | 4 | 29.2% | 0.52 | 0.50 | 88.7% | 87.5% | 85.6% | 81.8%/66.3% | n/a (profitable_beyond_25.0x) | pass | 0.526 (unverified) | 0.88 |
| 34 | `cfg_8499` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 270/0/488 | 758 | 167.5% | 21.8% | 1.33 | -14.7% | 515 | 1.58 | 59.1% | 384.0 | 6/6 | 1.00 | 1.12 | 0.21 | 3 | 67.5% | 0.60 | 0.45 | 160.7% | 143.5% | 119.8% | 138.4%/103.9% | 18.3 (interpolated) | pass | 0.549 (unverified) | 0.74 |
| 35 | `cfg_d74f` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 88/0/219 | 307 | 100.4% | 14.9% | 1.43 | -11.3% | 307 | 2.04 | 29.5% | 153.2 | 6/6 | 1.00 | 1.16 | 0.27 | 4 | 42.6% | 0.42 | 0.46 | 98.5% | 97.3% | 96.8% | 86.6%/69.8% | n/a (profitable_beyond_25.0x) | pass | 0.635 (unverified) | 0.82 |
| 36 | `cfg_5306` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 290/441/873 | 1604 | 94.4% | 14.2% | 1.35 | -12.6% | 297 | 1.25 | 34.9% | 814.8 | 6/6 | 1.00 | 1.24 | 0.11 | 5 | 47.7% | 0.49 | 0.24 | 84.5% | 71.8% | 108.2% | 82.9%/68.7% | 6.8 (interpolated) | pass | 0.561 (unverified) | 0.57 |
| 37 | `cfg_438b` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=both, hold=session, stop=3.0, adx_filter=30 | 247/566/342 | 1155 | 107.2% | 15.7% | 1.37 | -8.4% | 189 | 1.29 | 41.2% | 587.4 | 7/7 | 1.00 | 1.18 | 0.19 | 5 | 49.0% | 0.54 | 0.24 | 97.2% | 88.7% | 105.8% | 94.2%/72.2% | 9.3 (interpolated) | pass | 0.578 (unverified) | 0.34 |
| 38 | `cfg_bbef` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=both, hold=session, stop=1.5, adx_filter=off | 292/668/624 | 1584 | 131.9% | 18.3% | 1.42 | -16.2% | 343 | 1.28 | 50.8% | 804.5 | 6/6 | 1.00 | 1.16 | 0.25 | 4 | 45.0% | 0.66 | 0.21 | 116.8% | 105.2% | 78.3% | 108.0%/85.4% | 8.1 (interpolated) | pass | 0.621 (unverified) | 0.71 |
| 39 | `cfg_991a` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=30 | 85/213/273 | 571 | 48.6% | 8.2% | 1.43 | -3.2% | 195 | 1.50 | 15.0% | 285.6 | 6/6 | 1.00 | 1.27 | 0.16 | 4 | 27.9% | 0.42 | 0.36 | 46.8% | 42.5% | 35.0% | 43.7%/34.2% | 10.8 (interpolated) | pass | 0.651 (unverified) | 0.18 |
| 40 | `cfg_f417` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=55, direction=both, hold=session, stop=3.0, adx_filter=off | 1118/1013/280 | 2411 | 182.1% | 23.1% | 1.44 | -10.5% | 299 | 1.20 | 86.0% | 1230.8 | 6/6 | 1.00 | 1.22 | 0.22 | 5 | 69.2% | 0.62 | 0.19 | 162.5% | 133.4% | 89.7% | 167.5%/133.1% | 6.8 (interpolated) | pass | 0.638 (unverified) | 0.60 |
| 41 | `cfg_d24f` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=off | 257/361/582 | 1200 | 95.6% | 14.4% | 1.64 | -8.3% | 331 | 1.40 | 26.9% | 605.2 | 6/6 | 1.00 | 1.13 | 0.50 | 5 | 46.4% | 0.51 | 0.25 | 87.2% | 77.3% | 57.5% | 79.1%/63.0% | 8.8 (interpolated) | pass | 0.812 (unverified) | 0.69 |
| 42 | `cfg_9264` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=30 | 58/197/261 | 516 | 41.8% | 7.2% | 1.31 | -4.4% | 206 | 1.47 | 14.1% | 258.3 | 6/6 | 1.00 | 1.32 | -0.01 | 5 | 28.1% | 0.33 | 0.38 | 40.4% | 37.9% | 39.4% | 36.6%/29.5% | 10.9 (interpolated) | pass | 0.531 (unverified) | 0.40 |
| 43 | `cfg_80e2` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=55, direction=both, hold=session, stop=1.5, adx_filter=off | 539/738/661 | 1938 | 109.3% | 15.9% | 1.22 | -16.0% | 451 | 1.20 | 58.0% | 987.3 | 6/6 | 1.00 | 1.31 | -0.09 | 4 | 31.7% | 0.71 | 0.23 | 89.2% | 80.1% | 65.8% | 97.6%/71.7% | 6.0 (interpolated) | pass | 0.448 (unverified) | 0.54 |
| 44 | `cfg_6000` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=144, direction=long, hold=session, stop=3.0, adx_filter=30 | 220/357/178 | 755 | 67.2% | 10.8% | 1.46 | -6.6% | 220 | 1.40 | 25.6% | 383.2 | 6/6 | 1.00 | 1.22 | 0.24 | 5 | 33.6% | 0.50 | 0.29 | 61.4% | 54.2% | 54.6% | 57.5%/45.7% | 10.2 (interpolated) | pass | 0.671 (unverified) | 0.32 |
| 45 | `cfg_bf74` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 225/0/307 | 532 | 67.4% | 10.9% | 1.43 | -6.4% | 477 | 1.54 | 19.4% | 267.1 | 6/6 | 1.00 | 1.27 | 0.15 | 5 | 31.8% | 0.42 | 0.35 | 63.6% | 61.5% | 64.7% | 58.7%/49.2% | 14.5 (interpolated) | pass | 0.635 (unverified) | 0.35 |
| 46 | `cfg_980a` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=both, hold=session, stop=3.0, adx_filter=30 | 279/577/340 | 1196 | 112.4% | 16.3% | 1.39 | -7.5% | 141 | 1.29 | 42.5% | 607.8 | 7/7 | 1.00 | 1.29 | 0.10 | 5 | 53.4% | 0.52 | 0.24 | 106.4% | 100.4% | 102.8% | 101.5%/78.5% | 9.7 (interpolated) | pass | 0.603 (unverified) | 0.32 |
| 47 | `cfg_1807` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=off | 65/272/487 | 824 | 57.0% | 9.4% | 1.28 | -7.0% | 264 | 1.36 | 19.8% | 418.0 | 6/6 | 1.00 | 0.95 | 0.33 | 5 | 34.0% | 0.40 | 0.33 | 49.6% | 43.4% | 53.7% | 47.2%/37.0% | 8.0 (interpolated) | pass | 0.502 (unverified) | 0.55 |
| 48 | `cfg_31c1` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=55, direction=both, hold=session, stop=3.0, adx_filter=off | 890/1001/293 | 2184 | 159.4% | 21.0% | 1.33 | -13.3% | 237 | 1.19 | 83.7% | 1114.2 | 7/7 | 1.00 | 1.19 | 0.13 | 5 | 55.5% | 0.65 | 0.20 | 133.6% | 117.4% | 86.3% | 145.0%/105.2% | 6.9 (interpolated) | pass | 0.541 (unverified) | 0.56 |
| 49 | `cfg_4369` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=233, direction=both, hold=session, stop=3.0, adx_filter=30 | 375/582/329 | 1286 | 114.3% | 16.5% | 1.40 | -8.5% | 145 | 1.29 | 43.1% | 655.4 | 7/7 | 1.00 | 1.39 | 0.01 | 5 | 41.9% | 0.63 | 0.23 | 107.1% | 96.1% | 76.9% | 101.1%/77.4% | 9.1 (interpolated) | pass | 0.612 (unverified) | 0.22 |
| 50 | `cfg_0796` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=off | 721/406/559 | 1686 | 90.9% | 13.8% | 1.43 | -7.3% | 159 | 1.29 | 32.2% | 852.2 | 5/5 | 1.00 | 1.20 | 0.23 | 5 | 54.7% | 0.40 | 0.26 | 83.4% | 72.5% | 68.8% | 79.8%/65.9% | 6.2 (interpolated) | pass | 0.639 (unverified) | 0.43 |
| 51 | `cfg_2206` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=144, direction=long, hold=overnight, stop=none, adx_filter=30 | 533/0/0 | 533 | 102.3% | 15.2% | 1.27 | -9.5% | 185 | 1.50 | 43.8% | 268.0 | 5/5 | 1.00 | 1.19 | 0.08 | 5 | 40.7% | 0.51 | 0.44 | 100.2% | 95.6% | 96.2% | 92.5%/73.3% | 20.1 (interpolated) | pass | 0.494 (unverified) | 1.04 |
| 52 | `cfg_5ba8` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=144, direction=both, hold=session, stop=3.0, adx_filter=off | 2072/886/479 | 3437 | 163.0% | 21.4% | 1.35 | -17.2% | 782 | 1.19 | 76.0% | 1742.4 | 6/6 | 1.00 | 1.22 | 0.12 | 3 | 26.5% | 0.84 | 0.22 | 145.1% | 115.7% | 123.7% | 158.9%/115.7% | 5.0 (interpolated) | pass | 0.558 (unverified) | 0.20 |
| 53 | `cfg_90e0` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=34, direction=long, hold=session, stop=1.5, adx_filter=30 | 176/146/367 | 689 | 51.8% | 8.7% | 1.40 | -4.3% | 134 | 1.41 | 15.3% | 349.5 | 5/5 | 1.00 | 1.07 | 0.33 | 5 | 36.5% | 0.25 | 0.36 | 48.4% | 44.8% | 52.8% | 46.3%/39.8% | 9.5 (interpolated) | pass | 0.621 (unverified) | -0.10 |
| 54 | `cfg_1ab0` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 185/0/292 | 477 | 75.6% | 11.9% | 1.41 | -8.4% | 208 | 1.61 | 21.2% | 238.5 | 5/5 | 1.00 | 1.32 | 0.10 | 5 | 44.9% | 0.38 | 0.34 | 72.0% | 68.9% | 59.9% | 63.1%/49.1% | 16.9 (interpolated) | pass | 0.622 (unverified) | 0.42 |
| 55 | `cfg_81d7` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 184/0/128 | 312 | 124.7% | 17.6% | 1.38 | -9.6% | 240 | 1.78 | 44.5% | 155.5 | 7/7 | 1.00 | 1.23 | 0.14 | 5 | 38.8% | 0.52 | 0.52 | 118.6% | 116.7% | 115.4% | 105.7%/80.6% | n/a (profitable_beyond_25.0x) | pass | 0.587 (unverified) | 0.71 |
| 56 | `cfg_7355` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=20 | 365/544/1000 | 1909 | 106.2% | 15.6% | 1.36 | -11.3% | 341 | 1.24 | 41.6% | 975.1 | 7/7 | 1.00 | 1.08 | 0.28 | 4 | 39.4% | 0.63 | 0.25 | 87.0% | 74.2% | 82.4% | 93.1%/72.5% | 5.9 (interpolated) | pass | 0.573 (unverified) | 0.60 |
| 57 | `cfg_9b92` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 140/487/969 | 1596 | 77.8% | 12.2% | 1.16 | -14.2% | 469 | 1.22 | 36.2% | 814.3 | 6/6 | 1.00 | 1.11 | 0.06 | 4 | 28.7% | 0.63 | 0.28 | 64.9% | 54.0% | 100.0% | 71.8%/52.4% | 5.8 (interpolated) | pass | 0.391 (unverified) | 0.61 |
| 58 | `cfg_2b04` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=30 | 359/0/0 | 359 | 119.1% | 17.0% | 1.27 | -13.6% | 253 | 1.58 | 50.5% | 180.9 | 6/6 | 1.00 | 1.24 | 0.02 | 5 | 32.4% | 0.62 | 0.58 | 115.7% | 110.5% | 110.8% | 103.2%/80.3% | n/a (profitable_beyond_25.0x) | pass | 0.486 (unverified) | 1.07 |
| 59 | `cfg_7cd1` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=144, direction=both, hold=session, stop=3.0, adx_filter=off | 1152/842/524 | 2518 | 145.2% | 19.7% | 1.31 | -13.5% | 470 | 1.20 | 68.6% | 1271.8 | 7/7 | 1.00 | 1.27 | 0.04 | 4 | 25.9% | 0.82 | 0.21 | 112.7% | 99.2% | 108.2% | 126.0%/97.2% | 5.5 (interpolated) | pass | 0.525 (unverified) | 0.46 |
| 60 | `cfg_2b6a` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=144, direction=long, hold=overnight, stop=none, adx_filter=30 | 481/0/0 | 481 | 113.0% | 16.3% | 1.32 | -9.4% | 160 | 1.54 | 44.9% | 243.3 | 6/6 | 1.00 | 1.22 | 0.10 | 5 | 41.7% | 0.53 | 0.44 | 109.0% | 107.2% | 112.1% | 100.3%/80.9% | 22.9 (interpolated) | pass | 0.536 (unverified) | 0.98 |
| 61 | `cfg_c9ec` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=off | 143/306/552 | 1001 | 45.7% | 7.8% | 1.06 | -9.0% | 367 | 1.24 | 23.2% | 507.4 | 6/6 | 1.00 | 1.14 | -0.08 | 5 | 29.2% | 0.36 | 0.37 | 41.3% | 35.9% | 56.5% | 41.0%/31.1% | 6.2 (interpolated) | pass | 0.299 (unverified) | 0.95 |
| 62 | `cfg_5c5c` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 413/617/1167 | 2197 | 111.1% | 16.1% | 1.38 | -14.1% | 242 | 1.21 | 46.7% | 1123.4 | 6/6 | 1.00 | 1.20 | 0.18 | 5 | 48.8% | 0.56 | 0.26 | 98.1% | 75.7% | 91.5% | 103.9%/86.5% | 5.8 (interpolated) | pass | 0.588 (unverified) | 0.77 |
| 63 | `cfg_9c0a` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 709/536/893 | 2138 | 83.5% | 12.9% | 1.14 | -11.6% | 267 | 1.18 | 40.6% | 1087.4 | 6/6 | 1.00 | 1.14 | -0.00 | 4 | 38.5% | 0.54 | 0.27 | 69.9% | 57.8% | 107.2% | 78.0%/56.4% | 5.1 (interpolated) | pass | 0.378 (unverified) | 0.01 |
| 64 | `cfg_1648` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=55, direction=long, hold=session, stop=1.5, adx_filter=30 | 53/216/333 | 602 | 50.9% | 8.6% | 1.42 | -3.1% | 93 | 1.45 | 16.7% | 306.3 | 6/6 | 1.00 | 1.26 | 0.17 | 5 | 35.7% | 0.30 | 0.35 | 49.3% | 46.1% | 41.5% | 42.8%/37.5% | 10.5 (interpolated) | pass | 0.644 (unverified) | 0.20 |
| 65 | `cfg_56c8` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 222/0/481 | 703 | 152.4% | 20.4% | 1.30 | -12.2% | 227 | 1.57 | 53.4% | 354.2 | 6/6 | 1.00 | 1.11 | 0.19 | 4 | 69.0% | 0.55 | 0.42 | 151.7% | 148.8% | 125.7% | 128.5%/102.7% | 18.1 (interpolated) | pass | 0.513 (unverified) | 0.65 |
| 66 | `cfg_c4d5` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 295/0/612 | 907 | 242.3% | 27.9% | 1.48 | -11.4% | 178 | 1.57 | 69.2% | 458.9 | 7/7 | 1.00 | 0.99 | 0.49 | 5 | 122.0% | 0.50 | 0.41 | 222.7% | 216.4% | 161.2% | 196.4%/150.0% | 18.3 (interpolated) | pass | 0.678 (unverified) | 0.50 |
| 67 | `cfg_c21f` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=30 | 27/167/235 | 429 | 45.8% | 7.8% | 1.55 | -3.1% | 270 | 1.64 | 12.1% | 216.9 | 6/6 | 1.00 | 1.18 | 0.37 | 5 | 31.4% | 0.31 | 0.34 | 42.0% | 40.1% | 33.8% | 40.5%/33.1% | 13.1 (interpolated) | pass | 0.771 (unverified) | 0.60 |
| 68 | `cfg_b251` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 159/0/284 | 443 | 72.5% | 11.5% | 1.34 | -8.0% | 386 | 1.59 | 22.8% | 222.8 | 4/4 | 1.00 | 0.99 | 0.35 | 5 | 38.6% | 0.37 | 0.38 | 70.1% | 68.2% | 61.7% | 63.6%/52.7% | 18.4 (interpolated) | pass | 0.556 (unverified) | 0.58 |
| 69 | `cfg_1953` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 114/0/229 | 343 | 92.2% | 14.0% | 1.49 | -8.3% | 119 | 1.87 | 27.0% | 175.0 | 5/5 | 1.00 | 1.25 | 0.24 | 4 | 37.1% | 0.49 | 0.41 | 88.7% | 86.1% | 70.4% | 80.5%/66.9% | n/a (profitable_beyond_25.0x) | pass | 0.689 (unverified) | 0.45 |
| 70 | `cfg_32c8` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=30 | 41/183/264 | 488 | 40.7% | 7.1% | 1.29 | -5.9% | 276 | 1.48 | 13.7% | 244.5 | 6/6 | 1.00 | 1.25 | 0.04 | 5 | 23.6% | 0.35 | 0.39 | 39.2% | 36.2% | 39.2% | 37.5%/32.5% | 11.1 (interpolated) | pass | 0.509 (unverified) | 0.44 |
| 71 | `cfg_9f45` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=30 | 26/210/321 | 557 | 50.3% | 8.5% | 1.41 | -3.5% | 162 | 1.47 | 15.7% | 282.5 | 6/6 | 1.00 | 1.17 | 0.24 | 5 | 35.6% | 0.29 | 0.36 | 48.4% | 43.5% | 31.3% | 41.1%/34.3% | 10.9 (interpolated) | pass | 0.631 (unverified) | 0.35 |
| 72 | `cfg_d3c3` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 321/546/1072 | 1939 | 81.3% | 12.6% | 1.14 | -16.4% | 490 | 1.19 | 41.9% | 976.8 | 6/6 | 1.00 | 1.16 | -0.02 | 5 | 26.7% | 0.67 | 0.27 | 67.9% | 56.0% | 96.8% | 69.3%/51.9% | 5.3 (interpolated) | pass | 0.377 (unverified) | 0.75 |
| 73 | `cfg_50f5` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=20 | 212/416/784 | 1412 | 81.9% | 12.7% | 1.27 | -11.7% | 243 | 1.24 | 32.9% | 720.4 | 7/7 | 1.00 | 1.17 | 0.10 | 5 | 54.3% | 0.34 | 0.27 | 74.5% | 60.4% | 86.4% | 72.3%/58.2% | 6.9 (interpolated) | pass | 0.491 (unverified) | 0.72 |
| 74 | `cfg_9cb4` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 148/0/276 | 424 | 78.0% | 12.2% | 1.32 | -9.1% | 258 | 1.59 | 23.9% | 213.6 | 6/6 | 1.00 | 1.03 | 0.28 | 5 | 33.0% | 0.48 | 0.47 | 76.2% | 74.3% | 69.7% | 68.8%/57.9% | 20.3 (interpolated) | pass | 0.532 (unverified) | 0.51 |
| 75 | `cfg_b01f` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=both, hold=session, stop=3.0, adx_filter=30 | 205/561/338 | 1104 | 104.9% | 15.4% | 1.37 | -7.0% | 178 | 1.29 | 40.9% | 563.1 | 7/7 | 1.00 | 1.21 | 0.16 | 5 | 49.4% | 0.53 | 0.25 | 98.8% | 82.7% | 89.5% | 91.8%/69.8% | 9.6 (interpolated) | pass | 0.579 (unverified) | 0.25 |
| 76 | `cfg_de6a` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 540/485/894 | 1919 | 95.9% | 14.4% | 1.31 | -10.4% | 218 | 1.23 | 38.7% | 974.0 | 6/6 | 1.00 | 1.20 | 0.11 | 5 | 46.1% | 0.52 | 0.23 | 77.5% | 64.4% | 127.2% | 82.3%/62.8% | 5.5 (interpolated) | pass | 0.527 (unverified) | 0.79 |
| 77 | `cfg_b57d` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=30 | 39/193/279 | 511 | 38.7% | 6.8% | 1.36 | -4.0% | 198 | 1.46 | 13.7% | 256.9 | 5/5 | 1.00 | 1.21 | 0.15 | 5 | 26.2% | 0.28 | 0.35 | 36.5% | 34.8% | 33.4% | 33.2%/26.1% | 10.1 (interpolated) | pass | 0.580 (unverified) | 0.35 |
| 78 | `cfg_01a8` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=20 | 69/334/664 | 1067 | 62.0% | 10.1% | 1.15 | -8.9% | 349 | 1.26 | 26.1% | 544.2 | 7/7 | 1.00 | 1.05 | 0.10 | 4 | 33.2% | 0.46 | 0.33 | 56.1% | 49.8% | 98.8% | 54.6%/41.7% | 7.6 (interpolated) | pass | 0.374 (unverified) | 0.87 |
| 79 | `cfg_a79c` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 882/516/866 | 2264 | 80.7% | 12.6% | 1.13 | -11.0% | 153 | 1.18 | 41.6% | 1150.5 | 5/5 | 1.00 | 1.21 | -0.09 | 5 | 38.4% | 0.52 | 0.26 | 67.4% | 53.1% | 85.5% | 74.3%/55.7% | 4.7 (interpolated) | pass | 0.363 (unverified) | 0.56 |
| 80 | `cfg_f8ba` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=34, direction=long, hold=session, stop=1.5, adx_filter=30 | 184/154/371 | 709 | 48.3% | 8.2% | 1.40 | -3.6% | 141 | 1.40 | 15.2% | 358.4 | 4/4 | 1.00 | 1.05 | 0.35 | 5 | 30.8% | 0.32 | 0.35 | 42.5% | 40.2% | 42.4% | 42.2%/35.8% | 8.9 (interpolated) | pass | 0.617 (unverified) | 0.19 |
| 81 | `cfg_d6b7` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=30 | 34/173/256 | 463 | 46.7% | 8.0% | 1.45 | -6.5% | 302 | 1.59 | 12.7% | 233.2 | 6/6 | 1.00 | 1.17 | 0.28 | 4 | 27.4% | 0.41 | 0.37 | 43.0% | 41.5% | 33.0% | 41.8%/35.8% | 12.7 (interpolated) | pass | 0.677 (unverified) | 0.24 |
| 82 | `cfg_4d9a` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=long, hold=session, stop=1.5, adx_filter=off | 126/389/330 | 845 | 81.8% | 12.7% | 1.41 | -10.2% | 310 | 1.36 | 28.8% | 425.8 | 6/6 | 1.00 | 1.06 | 0.35 | 5 | 47.7% | 0.42 | 0.28 | 76.6% | 73.1% | 27.0% | 68.5%/54.8% | 10.7 (interpolated) | pass | 0.622 (unverified) | 0.51 |
| 83 | `cfg_cf62` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 154/0/446 | 600 | 124.7% | 17.6% | 1.17 | -15.9% | 554 | 1.57 | 52.8% | 302.7 | 6/6 | 1.00 | 1.21 | -0.04 | 4 | 51.2% | 0.59 | 0.52 | 123.2% | 110.0% | 115.7% | 105.5%/82.0% | 18.2 (interpolated) | pass | 0.397 (unverified) | 0.48 |
| 84 | `cfg_ecb9` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=144, direction=long, hold=session, stop=none, adx_filter=30 | 344/466/0 | 810 | 60.4% | 9.9% | 1.18 | -8.9% | 397 | 1.31 | 34.5% | 407.6 | 5/5 | 1.00 | 1.09 | 0.09 | 5 | 21.9% | 0.64 | 0.31 | 55.9% | 52.3% | 63.4% | 56.0%/44.5% | 9.3 (interpolated) | pass | 0.412 (unverified) | 0.39 |
| 85 | `cfg_02a3` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=55, direction=both, hold=session, stop=1.5, adx_filter=off | 770/778/642 | 2190 | 140.2% | 19.2% | 1.40 | -11.7% | 343 | 1.22 | 62.2% | 1108.9 | 5/5 | 1.00 | 1.22 | 0.18 | 5 | 47.8% | 0.66 | 0.20 | 132.3% | 115.6% | 57.7% | 135.1%/108.0% | 6.5 (interpolated) | pass | 0.608 (unverified) | 0.64 |
| 86 | `cfg_48fc` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 1058/557/853 | 2468 | 107.4% | 15.7% | 1.31 | -13.3% | 221 | 1.21 | 43.8% | 1255.9 | 5/5 | 1.00 | 1.14 | 0.17 | 5 | 51.9% | 0.52 | 0.22 | 85.6% | 69.0% | 130.8% | 94.4%/73.4% | 5.1 (interpolated) | pass | 0.527 (unverified) | 0.25 |
| 87 | `cfg_8af8` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 381/484/889 | 1754 | 79.2% | 12.4% | 1.13 | -12.1% | 435 | 1.20 | 36.5% | 898.2 | 6/6 | 1.00 | 1.10 | 0.03 | 5 | 43.3% | 0.45 | 0.29 | 64.2% | 52.8% | 86.0% | 67.8%/52.5% | 5.6 (interpolated) | pass | 0.367 (unverified) | 0.26 |
| 88 | `cfg_2ff5` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 125/0/286 | 411 | 103.6% | 15.3% | 1.27 | -12.6% | 240 | 1.66 | 40.2% | 210.2 | 6/6 | 1.00 | 1.12 | 0.15 | 5 | 33.9% | 0.57 | 0.63 | 102.6% | 96.0% | 92.7% | 87.0%/65.4% | 24.5 (interpolated) | pass | 0.488 (unverified) | 0.91 |
| 89 | `cfg_3175` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=off | 237/0/586 | 823 | 188.4% | 23.6% | 1.27 | -15.9% | 496 | 1.56 | 64.7% | 421.3 | 6/6 | 1.00 | 1.19 | 0.08 | 4 | 86.5% | 0.54 | 0.46 | 178.5% | 166.2% | 171.0% | 158.1%/123.3% | 17.7 (interpolated) | pass | 0.493 (unverified) | 0.84 |
| 90 | `cfg_850b` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=233, direction=both, hold=session, stop=3.0, adx_filter=20 | 961/699/429 | 2089 | 108.0% | 15.8% | 1.20 | -11.0% | 224 | 1.19 | 56.1% | 1064.3 | 7/7 | 1.00 | 1.10 | 0.09 | 5 | 33.4% | 0.69 | 0.24 | 86.5% | 78.0% | 52.3% | 95.2%/71.3% | 5.8 (interpolated) | pass | 0.422 (unverified) | 0.64 |
| 91 | `cfg_b369` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=55, direction=both, hold=session, stop=1.5, adx_filter=off | 394/732/725 | 1851 | 118.0% | 16.9% | 1.28 | -17.1% | 445 | 1.20 | 57.4% | 945.6 | 6/6 | 1.00 | 1.03 | 0.26 | 5 | 49.5% | 0.58 | 0.25 | 102.5% | 88.3% | 70.4% | 109.4%/83.9% | 6.6 (interpolated) | pass | 0.503 (unverified) | 0.60 |
| 92 | `cfg_9f15` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=off | 24/240/408 | 672 | 69.9% | 11.2% | 1.57 | -7.0% | 244 | 1.53 | 17.3% | 343.4 | 5/5 | 1.00 | 1.04 | 0.53 | 5 | 38.6% | 0.45 | 0.28 | 64.0% | 56.2% | 31.8% | 59.7%/48.2% | 11.1 (interpolated) | pass | 0.768 (unverified) | 0.96 |
| 93 | `cfg_0e38` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=144, direction=both, hold=session, stop=3.0, adx_filter=off | 1766/902/533 | 3201 | 173.3% | 22.3% | 1.48 | -11.1% | 397 | 1.18 | 74.3% | 1625.6 | 6/6 | 1.00 | 1.22 | 0.26 | 4 | 56.8% | 0.67 | 0.24 | 144.1% | 109.3% | 125.1% | 152.7%/122.3% | 5.3 (interpolated) | pass | 0.673 (unverified) | 0.39 |
| 94 | `cfg_e782` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 128/0/145 | 273 | 114.9% | 16.5% | 1.37 | -9.4% | 178 | 1.88 | 39.9% | 137.2 | 7/7 | 1.00 | 1.15 | 0.22 | 5 | 41.2% | 0.50 | 0.44 | 111.8% | 111.0% | 95.6% | 99.3%/79.0% | n/a (profitable_beyond_25.0x) | pass | 0.578 (unverified) | 1.03 |
| 95 | `cfg_55c6` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 156/385/802 | 1343 | 73.7% | 11.7% | 1.21 | -12.1% | 697 | 1.24 | 29.9% | 683.5 | 6/6 | 1.00 | 1.04 | 0.16 | 4 | 29.0% | 0.61 | 0.31 | 66.3% | 58.8% | 108.1% | 71.3%/54.8% | 6.7 (interpolated) | pass | 0.432 (unverified) | 0.24 |
| 96 | `cfg_53bb` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=144, direction=long, hold=session, stop=3.0, adx_filter=off | 994/500/279 | 1773 | 91.2% | 13.9% | 1.30 | -7.7% | 323 | 1.24 | 41.8% | 894.6 | 6/6 | 1.00 | 1.15 | 0.15 | 5 | 43.1% | 0.53 | 0.26 | 80.0% | 69.3% | 47.4% | 81.6%/67.5% | 6.0 (interpolated) | pass | 0.519 (unverified) | 0.36 |
| 97 | `cfg_7d9d` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=30 | 63/342/574 | 979 | 78.3% | 12.3% | 1.47 | -7.8% | 135 | 1.36 | 24.6% | 501.9 | 5/5 | 1.00 | 1.22 | 0.25 | 5 | 44.7% | 0.43 | 0.26 | 69.7% | 63.2% | 51.2% | 66.3%/52.7% | 8.8 (interpolated) | pass | 0.678 (unverified) | 0.45 |
| 98 | `cfg_2fe0` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=both, hold=session, stop=3.0, adx_filter=20 | 734/691/437 | 1862 | 113.6% | 16.4% | 1.25 | -12.0% | 259 | 1.21 | 54.7% | 952.4 | 8/8 | 1.00 | 1.15 | 0.10 | 5 | 39.1% | 0.66 | 0.23 | 100.4% | 88.8% | 82.9% | 104.9%/75.9% | 6.6 (interpolated) | pass | 0.469 (unverified) | 0.73 |
| 99 | `cfg_adcf` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=34, direction=both, hold=session, stop=none, adx_filter=off | 1872/1180/0 | 3052 | 134.8% | 18.6% | 1.08 | -12.9% | 277 | 1.12 | 105.0% | 1553.8 | 4/4 | 1.00 | 1.11 | -0.03 | 4 | 52.4% | 0.61 | 0.28 | 107.5% | 77.8% | 131.5% | 116.7%/84.7% | 4.7 (interpolated) | pass | 0.327 (unverified) | 0.53 |
| 100 | `cfg_b07f` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 176/0/172 | 348 | 111.6% | 16.2% | 1.35 | -9.8% | 435 | 1.74 | 43.3% | 171.4 | 7/7 | 1.00 | 1.12 | 0.23 | 4 | 43.1% | 0.44 | 0.49 | 104.7% | 102.9% | 80.4% | 100.2%/82.4% | n/a (profitable_beyond_25.0x) | pass | 0.560 (unverified) | 0.89 |
| 101 | `cfg_7278` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 64/347/713 | 1124 | 67.6% | 10.9% | 1.24 | -9.3% | 290 | 1.29 | 26.5% | 569.5 | 6/6 | 1.00 | 1.04 | 0.19 | 5 | 28.6% | 0.58 | 0.28 | 61.5% | 56.5% | 55.6% | 62.1%/51.1% | 7.3 (interpolated) | pass | 0.461 (unverified) | 0.61 |
| 102 | `cfg_4bea` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=89, direction=both, hold=session, stop=1.5, adx_filter=30 | 74/397/705 | 1176 | 74.2% | 11.7% | 1.26 | -10.1% | 434 | 1.29 | 29.0% | 598.3 | 6/6 | 1.00 | 1.17 | 0.08 | 4 | 27.0% | 0.64 | 0.28 | 63.2% | 56.4% | 74.7% | 59.2%/49.7% | 7.2 (interpolated) | pass | 0.475 (unverified) | 0.42 |
| 103 | `cfg_5981` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=20 | 124/399/756 | 1279 | 75.7% | 11.9% | 1.23 | -9.5% | 242 | 1.27 | 30.5% | 653.4 | 7/7 | 1.00 | 1.07 | 0.16 | 5 | 35.2% | 0.54 | 0.29 | 61.8% | 58.0% | 84.1% | 64.3%/53.0% | 6.7 (interpolated) | pass | 0.456 (unverified) | 0.52 |
| 104 | `cfg_c3b5` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=30 | 39/280/477 | 796 | 60.2% | 9.9% | 1.28 | -9.6% | 336 | 1.38 | 20.5% | 400.2 | 5/5 | 1.00 | 1.14 | 0.14 | 5 | 18.1% | 0.70 | 0.29 | 53.6% | 50.0% | 46.1% | 49.8%/39.7% | 9.3 (interpolated) | pass | 0.504 (unverified) | 0.29 |
| 105 | `cfg_774f` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=144, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 409/0/124 | 533 | 93.4% | 14.1% | 1.24 | -9.1% | 187 | 1.50 | 39.7% | 271.1 | 6/6 | 1.00 | 1.10 | 0.13 | 5 | 32.9% | 0.54 | 0.46 | 90.6% | 85.2% | 75.1% | 77.4%/60.5% | 17.8 (interpolated) | pass | 0.458 (unverified) | 0.94 |
| 106 | `cfg_49e2` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 210/0/600 | 810 | 176.7% | 22.6% | 1.36 | -13.0% | 250 | 1.54 | 58.9% | 400.4 | 6/6 | 1.00 | 1.14 | 0.22 | 5 | 85.8% | 0.51 | 0.39 | 167.6% | 164.5% | 94.2% | 157.2%/119.7% | 17.9 (interpolated) | pass | 0.574 (unverified) | 0.76 |
| 107 | `cfg_3ee8` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=20 | 279/325/525 | 1129 | 43.6% | 7.5% | 0.98 | -10.6% | 407 | 1.21 | 24.6% | 570.6 | 7/7 | 1.00 | 1.20 | -0.22 | 5 | 20.0% | 0.46 | 0.42 | 36.5% | 31.0% | 40.0% | 38.9%/30.1% | 5.7 (interpolated) | pass | 0.235 (unverified) | 0.88 |
| 108 | `cfg_ae7c` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=144, direction=both, hold=session, stop=none, adx_filter=off | 1673/1150/0 | 2823 | 179.7% | 22.9% | 1.30 | -22.3% | 314 | 1.18 | 100.9% | 1434.3 | 6/6 | 1.00 | 1.04 | 0.26 | 3 | 41.1% | 0.77 | 0.21 | 142.7% | 113.4% | 198.9% | 160.2%/126.9% | 5.7 (interpolated) | pass | 0.516 (unverified) | 0.39 |
| 109 | `cfg_cef7` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=144, direction=long, hold=session, stop=3.0, adx_filter=off | 767/493/281 | 1541 | 79.3% | 12.4% | 1.22 | -9.9% | 430 | 1.23 | 39.6% | 780.8 | 7/7 | 1.00 | 1.09 | 0.12 | 5 | 34.0% | 0.57 | 0.30 | 67.6% | 59.7% | 52.2% | 72.3%/57.2% | 6.4 (interpolated) | pass | 0.441 (unverified) | 0.45 |
| 110 | `cfg_9161` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=off | 405/0/207 | 612 | 110.3% | 16.0% | 1.11 | -15.7% | 316 | 1.41 | 54.8% | 308.0 | 6/6 | 1.00 | 1.16 | -0.05 | 4 | 46.6% | 0.43 | 0.53 | 101.2% | 100.0% | 128.8% | 95.6%/71.5% | 17.5 (interpolated) | pass | 0.350 (unverified) | 0.87 |
| 111 | `cfg_edc4` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 176/0/460 | 636 | 117.6% | 16.8% | 1.15 | -16.6% | 375 | 1.52 | 49.3% | 320.6 | 6/6 | 1.00 | 1.15 | 0.00 | 4 | 61.6% | 0.48 | 0.42 | 115.6% | 113.7% | 158.8% | 104.2%/78.3% | 17.0 (interpolated) | pass | 0.382 (unverified) | 0.49 |
| 112 | `cfg_c516` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=34, direction=both, hold=session, stop=3.0, adx_filter=off | 945/1074/299 | 2318 | 144.9% | 19.6% | 1.24 | -17.7% | 370 | 1.16 | 88.9% | 1189.9 | 6/6 | 1.00 | 1.09 | 0.14 | 4 | 57.1% | 0.61 | 0.22 | 122.4% | 103.8% | 87.2% | 127.0%/90.9% | 6.3 (interpolated) | pass | 0.459 (unverified) | 0.91 |
| 113 | `cfg_9842` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=34, direction=long, hold=session, stop=1.5, adx_filter=30 | 108/178/348 | 634 | 43.5% | 7.5% | 1.23 | -5.0% | 93 | 1.36 | 16.3% | 322.3 | 5/5 | 0.80 | 1.32 | -0.08 | 5 | 31.5% | 0.27 | 0.41 | 40.2% | 36.4% | 50.1% | 38.6%/30.5% | 8.9 (interpolated) | pass | 0.450 (unverified) | -0.20 |
| 114 | `cfg_e9ac` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=55, direction=long, hold=session, stop=1.5, adx_filter=off | 356/442/345 | 1143 | 82.4% | 12.8% | 1.35 | -9.8% | 330 | 1.29 | 34.9% | 576.8 | 5/5 | 1.00 | 1.18 | 0.17 | 5 | 48.9% | 0.41 | 0.28 | 72.9% | 67.5% | 40.4% | 70.0%/54.3% | 7.8 (interpolated) | pass | 0.566 (unverified) | 0.52 |
| 115 | `cfg_4083` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=off | 255/0/156 | 411 | 124.0% | 17.5% | 1.22 | -10.6% | 192 | 1.54 | 54.5% | 212.1 | 7/7 | 1.00 | 1.20 | 0.01 | 5 | 41.5% | 0.54 | 0.55 | 120.3% | 119.8% | 140.2% | 110.1%/82.4% | n/a (profitable_beyond_25.0x) | pass | 0.442 (unverified) | 0.91 |
| 116 | `cfg_6d5c` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=89, direction=long, hold=session, stop=3.0, adx_filter=30 | 147/336/198 | 681 | 58.6% | 9.7% | 1.31 | -4.6% | 179 | 1.36 | 24.9% | 343.1 | 7/7 | 1.00 | 1.11 | 0.20 | 5 | 34.5% | 0.41 | 0.31 | 55.1% | 53.1% | 50.1% | 52.2%/44.3% | 10.2 (interpolated) | pass | 0.527 (unverified) | 0.30 |
| 117 | `cfg_0bc1` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=89, direction=both, hold=session, stop=1.5, adx_filter=off | 347/605/534 | 1486 | 103.0% | 15.2% | 1.30 | -9.7% | 173 | 1.23 | 46.5% | 760.4 | 6/6 | 1.00 | 1.15 | 0.14 | 4 | 49.5% | 0.52 | 0.25 | 93.8% | 86.2% | 49.2% | 92.2%/71.0% | 7.4 (interpolated) | pass | 0.513 (unverified) | 0.59 |
| 118 | `cfg_73b5` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=20 | 740/0/0 | 740 | 220.7% | 26.3% | 1.23 | -14.5% | 205 | 1.41 | 98.1% | 378.8 | 7/7 | 1.00 | 1.10 | 0.13 | 4 | 111.4% | 0.49 | 0.42 | 218.5% | 205.0% | 190.5% | 174.5%/130.1% | 21.5 (interpolated) | pass | 0.451 (unverified) | 0.85 |
| 119 | `cfg_d207` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 190/0/166 | 356 | 88.0% | 13.5% | 1.05 | -12.2% | 216 | 1.48 | 51.3% | 179.6 | 6/6 | 1.00 | 1.07 | -0.02 | 4 | 27.6% | 0.61 | 0.67 | 86.9% | 85.3% | 65.0% | 82.6%/60.7% | n/a (profitable_beyond_25.0x) | pass | 0.299 (unverified) | 1.05 |
| 120 | `cfg_9888` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 167/0/176 | 343 | 100.2% | 14.9% | 1.32 | -9.2% | 178 | 1.60 | 36.9% | 175.1 | 6/6 | 1.00 | 1.12 | 0.20 | 5 | 42.1% | 0.48 | 0.42 | 99.2% | 96.4% | 78.3% | 87.4%/70.6% | n/a (profitable_beyond_25.0x) | pass | 0.539 (unverified) | 0.61 |
| 121 | `cfg_c7ef` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=20 | 60/340/659 | 1059 | 64.4% | 10.5% | 1.23 | -8.3% | 210 | 1.27 | 25.9% | 538.5 | 7/7 | 1.00 | 1.09 | 0.14 | 5 | 40.2% | 0.38 | 0.29 | 59.6% | 55.8% | 79.3% | 60.8%/50.2% | 7.5 (interpolated) | pass | 0.447 (unverified) | 0.71 |
| 122 | `cfg_d887` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=89, direction=long, hold=session, stop=3.0, adx_filter=30 | 201/333/195 | 729 | 56.5% | 9.4% | 1.24 | -4.3% | 179 | 1.33 | 25.2% | 369.3 | 6/6 | 1.00 | 1.11 | 0.13 | 5 | 32.9% | 0.42 | 0.33 | 52.9% | 49.4% | 53.4% | 49.6%/41.0% | 9.7 (interpolated) | pass | 0.461 (unverified) | 0.33 |
| 123 | `cfg_d1d1` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=144, direction=long, hold=session, stop=none, adx_filter=30 | 301/477/0 | 778 | 66.5% | 10.7% | 1.26 | -7.4% | 304 | 1.34 | 34.8% | 394.4 | 6/6 | 1.00 | 1.15 | 0.11 | 5 | 27.6% | 0.59 | 0.31 | 60.9% | 57.8% | 72.1% | 60.0%/49.0% | 10.1 (interpolated) | pass | 0.482 (unverified) | 0.43 |
| 124 | `cfg_8ebc` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 194/0/546 | 740 | 165.8% | 21.6% | 1.20 | -14.2% | 513 | 1.57 | 59.9% | 377.5 | 7/7 | 1.00 | 1.17 | 0.03 | 4 | 71.2% | 0.57 | 0.46 | 144.9% | 140.4% | 140.0% | 139.7%/108.1% | 17.9 (interpolated) | pass | 0.427 (unverified) | 0.63 |
| 125 | `cfg_c621` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=55, direction=long, hold=session, stop=1.5, adx_filter=30 | 25/198/312 | 535 | 43.8% | 7.5% | 1.29 | -3.1% | 196 | 1.44 | 15.0% | 270.4 | 5/5 | 1.00 | 1.32 | -0.02 | 5 | 31.2% | 0.29 | 0.39 | 40.2% | 38.1% | 31.0% | 36.6%/28.0% | 10.3 (interpolated) | pass | 0.514 (unverified) | 0.34 |
| 126 | `cfg_056b` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=off | 411/0/0 | 411 | 135.6% | 18.7% | 1.26 | -11.7% | 107 | 1.53 | 58.9% | 208.9 | 6/6 | 1.00 | 1.12 | 0.14 | 5 | 46.6% | 0.55 | 0.57 | 132.1% | 125.1% | 124.5% | 116.9%/86.6% | n/a (profitable_beyond_25.0x) | pass | 0.479 (unverified) | 1.00 |
| 127 | `cfg_2845` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=both, hold=session, stop=3.0, adx_filter=30 | 161/534/353 | 1048 | 96.7% | 14.5% | 1.35 | -9.1% | 312 | 1.30 | 38.7% | 533.2 | 7/7 | 1.00 | 1.03 | 0.31 | 5 | 41.6% | 0.57 | 0.23 | 88.0% | 82.1% | 71.5% | 83.9%/67.2% | 9.7 (interpolated) | pass | 0.560 (unverified) | 0.08 |
| 128 | `cfg_f870` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=both, hold=session, stop=3.0, adx_filter=20 | 404/734/543 | 1681 | 104.8% | 15.4% | 1.15 | -16.4% | 727 | 1.19 | 56.3% | 868.2 | 8/8 | 1.00 | 1.02 | 0.13 | 4 | 37.3% | 0.64 | 0.24 | 98.3% | 80.1% | 96.4% | 99.8%/77.2% | 6.8 (interpolated) | pass | 0.385 (unverified) | 0.70 |
| 129 | `cfg_d4df` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=34, direction=both, hold=session, stop=3.0, adx_filter=off | 1310/1091/278 | 2679 | 140.8% | 19.2% | 1.19 | -13.4% | 339 | 1.14 | 92.1% | 1374.9 | 6/6 | 1.00 | 1.17 | 0.02 | 4 | 48.3% | 0.66 | 0.25 | 114.1% | 102.5% | 93.2% | 134.7%/96.1% | 5.5 (interpolated) | pass | 0.417 (unverified) | 0.69 |
| 130 | `cfg_9d66` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=off | 1091/454/635 | 2180 | 68.3% | 11.0% | 1.13 | -11.0% | 203 | 1.18 | 38.1% | 1099.1 | 5/5 | 1.00 | 1.08 | 0.04 | 5 | 42.3% | 0.38 | 0.28 | 51.8% | 41.9% | 62.9% | 57.5%/42.7% | 4.2 (interpolated) | pass | 0.360 (unverified) | -0.07 |
| 131 | `cfg_0824` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=34, direction=long, hold=session, stop=1.5, adx_filter=30 | 151/180/365 | 696 | 50.1% | 8.5% | 1.32 | -5.1% | 179 | 1.38 | 16.9% | 353.2 | 5/5 | 1.00 | 0.99 | 0.33 | 5 | 32.5% | 0.35 | 0.39 | 47.4% | 42.0% | 45.0% | 45.7%/37.4% | 9.1 (interpolated) | pass | 0.535 (unverified) | -0.35 |
| 132 | `cfg_956f` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 119/0/181 | 300 | 88.8% | 13.6% | 1.18 | -10.7% | 460 | 1.60 | 41.3% | 151.1 | 7/7 | 1.00 | 0.98 | 0.20 | 3 | 28.1% | 0.57 | 0.51 | 83.1% | 81.8% | 64.4% | 78.6%/59.2% | n/a (profitable_beyond_25.0x) | pass | 0.406 (unverified) | 0.83 |
| 133 | `cfg_5aca` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=off | 258/0/204 | 462 | 139.9% | 19.1% | 1.31 | -16.5% | 382 | 1.60 | 52.7% | 232.6 | 6/6 | 1.00 | 1.08 | 0.23 | 4 | 81.3% | 0.37 | 0.44 | 130.3% | 126.6% | 93.9% | 114.9%/97.7% | n/a (profitable_beyond_25.0x) | pass | 0.526 (unverified) | 0.98 |
| 134 | `cfg_49b0` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=20 | 449/0/0 | 449 | 115.9% | 16.7% | 1.15 | -13.4% | 213 | 1.44 | 57.2% | 226.8 | 7/7 | 1.00 | 1.15 | -0.00 | 4 | 36.1% | 0.60 | 0.61 | 113.6% | 108.2% | 107.1% | 99.4%/76.5% | 24.0 (interpolated) | pass | 0.382 (unverified) | 0.92 |
| 135 | `cfg_0b81` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 95/0/236 | 331 | 93.8% | 14.2% | 1.27 | -10.5% | 311 | 1.84 | 36.9% | 169.4 | 5/5 | 1.00 | 1.24 | 0.03 | 5 | 48.2% | 0.37 | 0.60 | 92.7% | 91.4% | 86.4% | 86.3%/66.7% | n/a (profitable_beyond_25.0x) | pass | 0.487 (unverified) | 0.71 |
| 136 | `cfg_482c` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=55, direction=both, hold=session, stop=none, adx_filter=off | 1171/1204/0 | 2375 | 152.7% | 20.4% | 1.19 | -14.1% | 276 | 1.16 | 103.0% | 1202.3 | 6/6 | 1.00 | 1.23 | -0.04 | 4 | 55.3% | 0.64 | 0.21 | 128.3% | 106.6% | 110.2% | 145.4%/104.9% | 6.4 (interpolated) | pass | 0.424 (unverified) | 0.43 |
| 137 | `cfg_064c` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=34, direction=both, hold=session, stop=1.5, adx_filter=off | 68/550/576 | 1194 | 81.7% | 12.7% | 1.17 | -11.4% | 530 | 1.21 | 41.3% | 611.3 | 4/4 | 1.00 | 0.79 | 0.38 | 4 | 40.9% | 0.50 | 0.25 | 77.3% | 63.1% | 32.8% | 74.7%/54.9% | 7.8 (interpolated) | pass | 0.400 (unverified) | 0.61 |
| 138 | `cfg_0067` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=55, direction=long, hold=session, stop=1.5, adx_filter=30 | 172/156/345 | 673 | 41.9% | 7.3% | 1.22 | -5.1% | 144 | 1.35 | 16.4% | 341.1 | 5/5 | 1.00 | 0.92 | 0.30 | 5 | 30.0% | 0.28 | 0.40 | 38.2% | 35.5% | 40.0% | 38.7%/30.6% | 8.1 (interpolated) | pass | 0.440 (unverified) | 0.04 |
| 139 | `cfg_6db8` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=20 | 907/0/0 | 907 | 198.6% | 24.5% | 1.15 | -16.1% | 166 | 1.34 | 97.7% | 456.4 | 7/7 | 1.00 | 1.07 | 0.08 | 4 | 111.5% | 0.44 | 0.45 | 182.8% | 169.0% | 163.6% | 159.6%/121.4% | 16.2 (interpolated) | pass | 0.383 (unverified) | 0.77 |
| 140 | `cfg_a97f` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=off | 69/0/81 | 150 | 98.1% | 14.7% | 1.13 | -11.1% | 200 | 2.06 | 55.5% | 77.9 | 5/5 | 1.00 | 1.04 | 0.09 | 4 | 39.6% | 0.52 | 0.68 | 96.1% | 95.6% | 72.2% | 86.9%/63.5% | n/a (profitable_beyond_25.0x) | pass | 0.374 (unverified) | 0.72 |
| 141 | `cfg_7b41` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=377, direction=long, hold=overnight, stop=none, adx_filter=30 | 358/0/0 | 358 | 105.7% | 15.5% | 1.17 | -10.5% | 271 | 1.68 | 52.8% | 180.5 | 4/4 | 1.00 | 1.15 | 0.02 | 5 | 41.6% | 0.50 | 0.60 | 104.4% | 103.6% | 110.0% | 96.1%/73.6% | n/a (profitable_beyond_25.0x) | pass | 0.404 (unverified) | 0.67 |
| 142 | `cfg_01cd` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=off | 377/362/605 | 1344 | 54.1% | 9.0% | 1.07 | -9.2% | 221 | 1.21 | 27.9% | 678.4 | 6/6 | 1.00 | 1.12 | -0.05 | 5 | 35.9% | 0.32 | 0.36 | 49.3% | 40.1% | 71.5% | 50.0%/40.3% | 5.5 (interpolated) | pass | 0.306 (unverified) | 0.90 |
| 143 | `cfg_025b` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 251/0/327 | 578 | 58.8% | 9.7% | 1.26 | -8.8% | 210 | 1.46 | 17.7% | 292.3 | 5/5 | 1.00 | 1.21 | 0.04 | 5 | 34.0% | 0.34 | 0.38 | 57.4% | 51.6% | 48.2% | 51.4%/42.2% | 12.2 (interpolated) | pass | 0.476 (unverified) | 0.30 |
| 144 | `cfg_e261` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=20 | 229/483/936 | 1648 | 67.0% | 10.8% | 1.07 | -11.4% | 279 | 1.19 | 36.9% | 838.9 | 7/7 | 1.00 | 1.23 | -0.15 | 4 | 32.5% | 0.51 | 0.31 | 52.9% | 43.6% | 79.0% | 59.1%/44.5% | 5.1 (interpolated) | pass | 0.314 (unverified) | 0.93 |
| 145 | `cfg_097c` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=20 | 23/215/374 | 612 | 48.8% | 8.3% | 1.31 | -5.2% | 252 | 1.42 | 15.7% | 308.5 | 6/6 | 1.00 | 0.93 | 0.38 | 5 | 31.3% | 0.29 | 0.35 | 44.0% | 38.7% | 23.3% | 42.3%/32.5% | 9.8 (interpolated) | pass | 0.529 (unverified) | 1.02 |
| 146 | `cfg_8102` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=34, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 354/0/161 | 515 | 75.1% | 11.9% | 1.22 | -8.2% | 161 | 1.40 | 27.0% | 261.9 | 6/6 | 1.00 | 1.06 | 0.16 | 5 | 55.5% | 0.26 | 0.35 | 69.2% | 66.3% | 75.2% | 68.6%/52.7% | 15.3 (interpolated) | pass | 0.442 (unverified) | 0.68 |
| 147 | `cfg_839d` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=377, direction=long, hold=overnight, stop=none, adx_filter=30 | 400/0/0 | 400 | 104.4% | 15.4% | 1.18 | -11.3% | 141 | 1.60 | 52.1% | 203.2 | 4/4 | 1.00 | 1.11 | 0.07 | 5 | 30.4% | 0.61 | 0.62 | 102.4% | 101.7% | 103.5% | 90.9%/72.7% | 24.8 (interpolated) | pass | 0.409 (unverified) | 0.71 |
| 148 | `cfg_3cb9` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=144, direction=long, hold=session, stop=3.0, adx_filter=off | 537/472/298 | 1307 | 77.0% | 12.1% | 1.24 | -9.6% | 395 | 1.26 | 37.2% | 659.6 | 7/7 | 1.00 | 1.10 | 0.14 | 5 | 28.5% | 0.63 | 0.28 | 70.1% | 62.5% | 50.3% | 69.4%/50.8% | 7.1 (interpolated) | pass | 0.459 (unverified) | 0.65 |
| 149 | `cfg_c929` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=off | 823/0/0 | 823 | 236.9% | 27.5% | 1.27 | -14.7% | 170 | 1.41 | 100.4% | 421.0 | 6/6 | 1.00 | 1.08 | 0.18 | 4 | 119.2% | 0.50 | 0.43 | 220.2% | 200.6% | 210.6% | 203.6%/141.5% | 20.6 (interpolated) | pass | 0.486 (unverified) | 0.90 |
| 150 | `cfg_9313` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 190/0/371 | 561 | 129.5% | 18.1% | 1.37 | -11.2% | 282 | 1.67 | 43.2% | 278.0 | 6/6 | 1.00 | 1.15 | 0.22 | 4 | 46.5% | 0.45 | 0.41 | 125.4% | 121.5% | 87.2% | 113.7%/92.3% | 20.6 (interpolated) | pass | 0.576 (unverified) | 0.95 |
| 151 | `cfg_bbaa` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 63/0/174 | 237 | 92.9% | 14.1% | 1.28 | -7.6% | 200 | 2.12 | 33.1% | 119.9 | 5/5 | 1.00 | 1.21 | 0.07 | 5 | 35.7% | 0.48 | 0.66 | 92.1% | 91.2% | 69.9% | 84.0%/64.2% | n/a (profitable_beyond_25.0x) | pass | 0.495 (unverified) | 0.79 |
| 152 | `cfg_dafb` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 243/0/285 | 528 | 76.9% | 12.1% | 1.26 | -9.0% | 256 | 1.56 | 24.8% | 262.6 | 5/5 | 1.00 | 1.17 | 0.09 | 5 | 33.2% | 0.46 | 0.45 | 72.4% | 67.7% | 57.5% | 64.9%/51.7% | 15.6 (interpolated) | pass | 0.481 (unverified) | 0.59 |
| 153 | `cfg_c33c` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 118/0/371 | 489 | 135.6% | 18.7% | 1.21 | -11.3% | 205 | 1.67 | 55.3% | 251.9 | 5/5 | 1.00 | 1.09 | 0.13 | 5 | 71.1% | 0.48 | 0.51 | 131.4% | 130.3% | 92.0% | 121.2%/92.4% | 25.0 (interpolated) | pass | 0.438 (unverified) | 0.53 |
| 154 | `cfg_19c0` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 334/0/378 | 712 | 160.5% | 21.1% | 1.27 | -17.2% | 578 | 1.50 | 72.4% | 349.2 | 7/7 | 1.00 | 1.01 | 0.25 | 4 | 61.7% | 0.62 | 0.42 | 152.4% | 148.0% | 123.5% | 135.2%/109.3% | 18.5 (interpolated) | pass | 0.486 (unverified) | 0.66 |
| 155 | `cfg_8e00` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=20 | 484/562/1067 | 2113 | 69.3% | 11.1% | 0.99 | -12.0% | 307 | 1.15 | 43.5% | 1072.5 | 7/7 | 1.00 | 1.14 | -0.15 | 5 | 36.7% | 0.47 | 0.34 | 56.3% | 40.9% | 101.2% | 66.7%/48.0% | 4.5 (interpolated) | pass | 0.249 (unverified) | 0.58 |
| 156 | `cfg_dfa7` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 51/394/817 | 1262 | 66.7% | 10.8% | 1.12 | -15.0% | 470 | 1.25 | 29.8% | 639.0 | 5/5 | 1.00 | 1.03 | 0.10 | 4 | 18.5% | 0.72 | 0.28 | 61.6% | 54.7% | 52.0% | 58.0%/45.5% | 6.4 (interpolated) | pass | 0.359 (unverified) | 1.29 |
| 157 | `cfg_6274` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=long, hold=session, stop=3.0, adx_filter=30 | 125/316/170 | 611 | 49.3% | 8.3% | 1.21 | -5.2% | 163 | 1.35 | 22.5% | 309.0 | 7/7 | 1.00 | 1.17 | 0.05 | 5 | 32.0% | 0.29 | 0.36 | 47.2% | 40.5% | 47.7% | 40.0%/33.9% | 9.6 (interpolated) | pass | 0.436 (unverified) | 0.09 |
| 158 | `cfg_04d2` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 136/0/289 | 425 | 86.6% | 13.3% | 1.18 | -13.0% | 269 | 1.62 | 36.2% | 216.8 | 7/7 | 1.00 | 0.99 | 0.19 | 4 | 39.2% | 0.43 | 0.55 | 85.3% | 83.0% | 88.3% | 77.2%/56.8% | 21.7 (interpolated) | pass | 0.405 (unverified) | 1.08 |
| 159 | `cfg_879a` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=20 | 125/364/728 | 1217 | 62.6% | 10.2% | 1.11 | -11.2% | 405 | 1.22 | 28.6% | 621.2 | 7/7 | 1.00 | 1.21 | -0.09 | 5 | 34.6% | 0.45 | 0.35 | 55.1% | 47.6% | 101.7% | 58.1%/42.8% | 6.4 (interpolated) | pass | 0.345 (unverified) | 0.39 |
| 160 | `cfg_6fab` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 148/0/428 | 576 | 116.6% | 16.7% | 1.17 | -12.5% | 185 | 1.56 | 50.0% | 290.4 | 6/6 | 1.00 | 1.14 | 0.03 | 5 | 57.3% | 0.51 | 0.47 | 114.7% | 107.1% | 69.1% | 100.1%/74.7% | 18.5 (interpolated) | pass | 0.401 (unverified) | 0.80 |
| 161 | `cfg_7cd0` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 126/0/267 | 393 | 66.1% | 10.7% | 1.13 | -9.6% | 223 | 1.57 | 27.3% | 197.5 | 6/6 | 1.00 | 1.17 | -0.04 | 4 | 21.1% | 0.56 | 0.53 | 62.8% | 61.4% | 44.5% | 58.4%/49.7% | 18.3 (interpolated) | pass | 0.357 (unverified) | 0.53 |
| 162 | `cfg_34e0` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=233, direction=long, hold=session, stop=3.0, adx_filter=30 | 168/320/165 | 653 | 50.6% | 8.5% | 1.24 | -5.0% | 125 | 1.35 | 22.7% | 329.3 | 7/7 | 1.00 | 1.18 | 0.06 | 5 | 32.6% | 0.36 | 0.36 | 47.2% | 43.0% | 39.3% | 43.2%/35.4% | 9.4 (interpolated) | pass | 0.459 (unverified) | -0.07 |
| 163 | `cfg_f1b2` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 191/435/845 | 1471 | 74.8% | 11.8% | 1.16 | -11.9% | 134 | 1.22 | 32.4% | 755.6 | 6/6 | 1.00 | 1.14 | 0.02 | 5 | 40.7% | 0.46 | 0.30 | 63.7% | 55.2% | 68.9% | 68.6%/52.5% | 6.1 (interpolated) | pass | 0.392 (unverified) | 0.60 |
| 164 | `cfg_e1a8` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=34, direction=long, hold=session, stop=1.5, adx_filter=off | 550/521/398 | 1469 | 96.2% | 14.4% | 1.33 | -10.3% | 149 | 1.25 | 42.3% | 743.6 | 4/4 | 1.00 | 1.05 | 0.27 | 5 | 59.2% | 0.39 | 0.29 | 80.0% | 72.5% | 49.3% | 80.1%/61.9% | 7.2 (interpolated) | pass | 0.542 (unverified) | 0.46 |
| 165 | `cfg_ec39` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=55, direction=both, hold=session, stop=3.0, adx_filter=off | 975/1026/301 | 2302 | 137.7% | 18.9% | 1.24 | -16.8% | 400 | 1.16 | 85.6% | 1181.2 | 6/6 | 1.00 | 0.99 | 0.24 | 4 | 48.5% | 0.65 | 0.25 | 112.9% | 94.2% | 95.2% | 131.6%/98.4% | 5.8 (interpolated) | pass | 0.459 (unverified) | 0.50 |
| 166 | `cfg_6088` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 95/0/270 | 365 | 67.6% | 10.9% | 1.01 | -10.7% | 255 | 1.55 | 35.5% | 185.7 | 7/7 | 1.00 | 1.10 | -0.09 | 4 | 18.5% | 0.63 | 0.73 | 64.6% | 62.9% | 68.4% | 60.9%/46.6% | 20.5 (interpolated) | pass | 0.265 (unverified) | 0.82 |
| 167 | `cfg_fe75` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=off | 388/0/663 | 1051 | 220.9% | 26.3% | 1.37 | -11.9% | 179 | 1.46 | 75.1% | 536.5 | 6/6 | 1.00 | 1.11 | 0.26 | 5 | 126.4% | 0.43 | 0.46 | 199.7% | 195.5% | 149.7% | 185.8%/143.3% | 15.5 (interpolated) | pass | 0.580 (unverified) | 0.67 |
| 168 | `cfg_d947` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=144, direction=long, hold=session, stop=3.0, adx_filter=off | 849/488/299 | 1636 | 96.8% | 14.5% | 1.38 | -7.6% | 323 | 1.25 | 40.4% | 826.5 | 6/6 | 1.00 | 1.09 | 0.28 | 5 | 58.2% | 0.40 | 0.30 | 85.9% | 72.6% | 59.8% | 87.1%/70.0% | 6.9 (interpolated) | pass | 0.588 (unverified) | 0.54 |
| 169 | `cfg_ddb3` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 88/0/320 | 408 | 136.2% | 18.8% | 1.30 | -15.9% | 267 | 1.85 | 50.5% | 206.1 | 4/4 | 1.00 | 1.02 | 0.28 | 5 | 58.3% | 0.57 | 0.47 | 134.9% | 133.3% | 114.3% | 113.2%/88.7% | n/a (profitable_beyond_25.0x) | pass | 0.514 (unverified) | 0.50 |
| 170 | `cfg_e0a5` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=89, direction=both, hold=session, stop=3.0, adx_filter=30 | 173/632/424 | 1229 | 94.1% | 14.2% | 1.19 | -8.1% | 269 | 1.22 | 44.6% | 626.0 | 6/6 | 1.00 | 1.11 | 0.08 | 5 | 48.2% | 0.49 | 0.27 | 83.2% | 72.9% | 85.2% | 83.2%/59.6% | 8.3 (interpolated) | pass | 0.421 (unverified) | 0.40 |
| 171 | `cfg_893c` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=34, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 302/0/175 | 477 | 71.1% | 11.3% | 1.16 | -8.3% | 210 | 1.39 | 28.3% | 241.6 | 6/6 | 1.00 | 1.05 | 0.11 | 5 | 48.8% | 0.29 | 0.37 | 67.6% | 64.8% | 64.8% | 59.4%/48.1% | 16.2 (interpolated) | pass | 0.388 (unverified) | 0.67 |
| 172 | `cfg_9b79` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=55, direction=both, hold=session, stop=1.5, adx_filter=30 | 74/381/734 | 1189 | 73.4% | 11.6% | 1.24 | -10.0% | 419 | 1.26 | 29.1% | 607.5 | 6/6 | 1.00 | 1.09 | 0.15 | 4 | 35.4% | 0.52 | 0.30 | 62.9% | 56.6% | 62.4% | 63.1%/47.5% | 7.4 (interpolated) | pass | 0.461 (unverified) | 0.15 |
| 173 | `cfg_0794` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=144, direction=both, hold=session, stop=3.0, adx_filter=30 | 187/614/413 | 1214 | 91.5% | 13.9% | 1.21 | -8.2% | 169 | 1.23 | 43.4% | 621.7 | 7/7 | 1.00 | 1.07 | 0.14 | 5 | 41.3% | 0.55 | 0.27 | 79.2% | 68.2% | 83.0% | 84.0%/62.3% | 7.9 (interpolated) | pass | 0.431 (unverified) | 0.32 |
| 174 | `cfg_2484` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=55, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 365/0/167 | 532 | 72.7% | 11.6% | 1.25 | -6.9% | 161 | 1.39 | 26.0% | 270.0 | 7/7 | 1.00 | 1.08 | 0.17 | 5 | 47.8% | 0.28 | 0.36 | 66.3% | 62.5% | 67.7% | 63.0%/48.1% | 14.6 (interpolated) | pass | 0.471 (unverified) | 0.57 |
| 175 | `cfg_600c` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 204/0/321 | 525 | 80.6% | 12.6% | 1.02 | -11.2% | 344 | 1.45 | 43.7% | 263.1 | 6/6 | 1.00 | 1.12 | -0.10 | 3 | 19.6% | 0.66 | 0.72 | 75.0% | 73.9% | 82.8% | 69.2%/50.5% | 16.6 (interpolated) | pass | 0.275 (unverified) | 0.63 |
| 176 | `cfg_0bcb` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=both, hold=session, stop=1.5, adx_filter=20 | 146/530/524 | 1200 | 80.9% | 12.6% | 1.16 | -15.5% | 452 | 1.25 | 40.4% | 607.5 | 7/7 | 1.00 | 0.82 | 0.34 | 4 | 19.1% | 0.76 | 0.26 | 69.2% | 62.2% | 68.6% | 74.5%/55.3% | 7.9 (interpolated) | pass | 0.386 (unverified) | 0.43 |
| 177 | `cfg_3209` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=144, direction=long, hold=overnight, stop=none, adx_filter=20 | 711/0/0 | 711 | 111.3% | 16.2% | 1.12 | -13.6% | 216 | 1.35 | 55.2% | 359.7 | 7/7 | 1.00 | 1.06 | 0.07 | 5 | 28.6% | 0.67 | 0.44 | 104.4% | 98.2% | 113.3% | 95.6%/73.8% | 15.3 (interpolated) | pass | 0.360 (unverified) | 1.01 |
| 178 | `cfg_15c2` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=34, direction=both, hold=session, stop=1.5, adx_filter=off | 1159/905/744 | 2808 | 115.2% | 16.6% | 1.11 | -9.0% | 270 | 1.15 | 74.5% | 1432.3 | 4/4 | 1.00 | 1.06 | 0.05 | 5 | 36.2% | 0.69 | 0.30 | 91.5% | 76.7% | 106.7% | 100.9%/75.4% | 4.7 (interpolated) | pass | 0.350 (unverified) | 0.35 |
| 179 | `cfg_4a3d` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=long, hold=overnight, stop=none, adx_filter=20 | 596/0/0 | 596 | 118.3% | 16.9% | 1.17 | -13.4% | 199 | 1.39 | 55.4% | 299.0 | 7/7 | 1.00 | 1.08 | 0.09 | 5 | 32.0% | 0.64 | 0.52 | 111.5% | 106.5% | 106.5% | 101.0%/73.5% | 19.1 (interpolated) | pass | 0.404 (unverified) | 1.02 |
| 180 | `cfg_c631` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=both, hold=overnight, stop=3.0, adx_filter=off | 791/0/134 | 925 | 206.0% | 25.1% | 1.19 | -22.0% | 481 | 1.38 | 99.5% | 455.8 | 7/7 | 1.00 | 1.04 | 0.15 | 5 | 94.0% | 0.54 | 0.39 | 197.0% | 194.4% | 201.4% | 174.2%/133.1% | 17.4 (interpolated) | pass | 0.419 (unverified) | 0.85 |
| 181 | `cfg_45aa` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 127/0/407 | 534 | 106.1% | 15.6% | 1.09 | -12.9% | 311 | 1.56 | 50.2% | 269.2 | 5/5 | 1.00 | 1.17 | -0.08 | 5 | 42.4% | 0.60 | 0.50 | 102.2% | 97.4% | 91.5% | 91.6%/67.9% | 20.4 (interpolated) | pass | 0.328 (unverified) | 0.12 |
| 182 | `cfg_7c5a` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=34, direction=both, hold=session, stop=1.5, adx_filter=off | 836/880/777 | 2493 | 110.2% | 16.0% | 1.13 | -12.3% | 439 | 1.16 | 70.1% | 1277.6 | 5/5 | 1.00 | 1.11 | 0.02 | 4 | 22.6% | 0.79 | 0.27 | 85.9% | 68.4% | 91.1% | 96.5%/65.2% | 5.0 (interpolated) | pass | 0.364 (unverified) | 0.51 |
| 183 | `cfg_bfa3` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=long, hold=session, stop=none, adx_filter=30 | 248/528/0 | 776 | 51.1% | 8.6% | 1.02 | -6.3% | 249 | 1.27 | 36.8% | 386.3 | 6/6 | 1.00 | 1.14 | -0.12 | 5 | 21.0% | 0.59 | 0.35 | 49.8% | 46.3% | 57.1% | 48.4%/38.3% | 8.5 (interpolated) | pass | 0.276 (unverified) | 0.30 |
| 184 | `cfg_1a5e` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 81/0/193 | 274 | 96.2% | 14.4% | 1.26 | -9.4% | 257 | 1.97 | 35.8% | 137.6 | 5/5 | 1.00 | 1.10 | 0.16 | 5 | 28.4% | 0.56 | 0.67 | 95.3% | 91.0% | 81.4% | 81.9%/61.9% | n/a (profitable_beyond_25.0x) | pass | 0.483 (unverified) | 0.69 |
| 185 | `cfg_5e51` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=both, hold=session, stop=3.0, adx_filter=off | 957/716/473 | 2146 | 99.8% | 14.9% | 1.12 | -16.6% | 465 | 1.18 | 57.5% | 1089.4 | 7/7 | 1.00 | 1.21 | -0.09 | 4 | 26.9% | 0.73 | 0.26 | 82.9% | 70.7% | 67.3% | 88.0%/64.0% | 5.6 (interpolated) | pass | 0.364 (unverified) | 0.47 |
| 186 | `cfg_3fd6` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 267/0/350 | 617 | 51.8% | 8.7% | 1.21 | -7.5% | 217 | 1.38 | 17.8% | 310.4 | 5/5 | 0.80 | 0.94 | 0.27 | 5 | 26.0% | 0.42 | 0.44 | 48.2% | 44.4% | 45.5% | 43.8%/34.9% | 10.5 (interpolated) | pass | 0.435 (unverified) | 0.10 |
| 187 | `cfg_849a` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=20 | 122/297/530 | 949 | 46.6% | 8.0% | 1.09 | -7.6% | 221 | 1.25 | 22.6% | 479.2 | 7/7 | 1.00 | 0.90 | 0.19 | 5 | 27.9% | 0.35 | 0.40 | 41.2% | 33.6% | 24.3% | 42.5%/30.4% | 6.5 (interpolated) | pass | 0.322 (unverified) | 0.99 |
| 188 | `cfg_7847` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=34, direction=long, hold=session, stop=1.5, adx_filter=off | 395/504/409 | 1308 | 69.9% | 11.2% | 1.14 | -10.3% | 195 | 1.22 | 39.7% | 661.3 | 5/5 | 1.00 | 1.09 | 0.04 | 5 | 32.9% | 0.53 | 0.32 | 64.5% | 57.2% | 53.2% | 62.6%/48.5% | 6.8 (interpolated) | pass | 0.370 (unverified) | 0.67 |
| 189 | `cfg_c7ce` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=both, hold=session, stop=3.0, adx_filter=20 | 518/674/460 | 1652 | 102.6% | 15.2% | 1.17 | -14.4% | 546 | 1.19 | 52.5% | 851.0 | 8/8 | 1.00 | 1.05 | 0.13 | 5 | 47.5% | 0.54 | 0.26 | 93.0% | 81.1% | 77.2% | 98.1%/75.1% | 6.8 (interpolated) | pass | 0.402 (unverified) | 0.54 |
| 190 | `cfg_1941` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 163/0/321 | 484 | 101.9% | 15.1% | 1.25 | -13.6% | 299 | 1.64 | 40.2% | 245.0 | 6/6 | 1.00 | 1.02 | 0.23 | 5 | 54.1% | 0.34 | 0.49 | 99.2% | 97.6% | 105.4% | 95.1%/73.0% | 20.6 (interpolated) | pass | 0.471 (unverified) | 0.82 |
| 191 | `cfg_fa9c` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=off | 561/0/338 | 899 | 190.9% | 23.8% | 1.21 | -13.1% | 176 | 1.37 | 90.3% | 462.1 | 6/6 | 1.00 | 1.07 | 0.14 | 5 | 109.1% | 0.43 | 0.48 | 189.1% | 180.1% | 134.6% | 171.5%/117.3% | 16.5 (interpolated) | pass | 0.437 (unverified) | 0.81 |
| 192 | `cfg_d5c5` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=off | 230/0/641 | 871 | 180.7% | 23.0% | 1.33 | -17.2% | 485 | 1.54 | 63.0% | 433.4 | 5/5 | 1.00 | 1.16 | 0.17 | 4 | 67.4% | 0.63 | 0.40 | 175.6% | 158.2% | 121.9% | 145.5%/119.6% | 16.3 (interpolated) | pass | 0.541 (unverified) | 0.89 |
| 193 | `cfg_5478` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 393/0/628 | 1021 | 157.2% | 20.8% | 1.16 | -12.0% | 291 | 1.42 | 67.6% | 517.1 | 7/7 | 1.00 | 0.92 | 0.24 | 4 | 82.7% | 0.47 | 0.44 | 146.7% | 139.4% | 79.8% | 134.7%/100.2% | 13.1 (interpolated) | pass | 0.389 (unverified) | 0.71 |
| 194 | `cfg_c350` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=30 | 273/0/0 | 273 | 127.7% | 17.9% | 1.31 | -9.7% | 257 | 1.72 | 51.0% | 138.2 | 6/6 | 1.00 | 1.11 | 0.20 | 5 | 49.5% | 0.47 | 0.44 | 126.1% | 122.8% | 117.8% | 112.4%/91.2% | n/a (profitable_beyond_25.0x) | pass | 0.524 (unverified) | 0.91 |
| 195 | `cfg_6769` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 434/0/421 | 855 | 116.6% | 16.7% | 1.17 | -13.0% | 362 | 1.43 | 51.1% | 430.8 | 6/6 | 1.00 | 1.00 | 0.17 | 4 | 35.2% | 0.53 | 0.40 | 113.3% | 105.8% | 108.7% | 103.2%/71.8% | 13.1 (interpolated) | pass | 0.399 (unverified) | 0.69 |
| 196 | `cfg_2be4` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 190/0/505 | 695 | 97.4% | 14.6% | 1.11 | -10.5% | 283 | 1.39 | 44.7% | 356.1 | 5/5 | 1.00 | 1.12 | -0.02 | 5 | 49.4% | 0.39 | 0.42 | 96.6% | 91.3% | 75.5% | 89.4%/71.6% | 15.3 (interpolated) | pass | 0.345 (unverified) | 0.41 |
| 197 | `cfg_3238` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 81/0/224 | 305 | 75.1% | 11.9% | 1.12 | -11.0% | 312 | 1.79 | 34.0% | 152.2 | 6/6 | 1.00 | 1.10 | 0.02 | 4 | 37.0% | 0.39 | 0.64 | 73.3% | 71.7% | 66.1% | 70.3%/55.3% | n/a (profitable_beyond_25.0x) | pass | 0.359 (unverified) | 0.87 |
| 198 | `cfg_d3da` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=both, hold=session, stop=3.0, adx_filter=off | 522/766/586 | 1874 | 93.6% | 14.1% | 1.04 | -19.0% | 500 | 1.16 | 59.7% | 961.1 | 7/7 | 1.00 | 1.15 | -0.11 | 4 | 23.3% | 0.75 | 0.26 | 81.7% | 70.9% | 77.9% | 87.9%/68.4% | 5.8 (interpolated) | pass | 0.296 (unverified) | 0.33 |
| 199 | `cfg_68a8` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=both, hold=overnight, stop=none, adx_filter=20 | 1201/0/0 | 1201 | 193.7% | 24.1% | 1.19 | -21.0% | 447 | 1.30 | 96.2% | 595.8 | 7/7 | 1.00 | 1.10 | 0.10 | 4 | 103.3% | 0.47 | 0.41 | 172.4% | 165.2% | 168.6% | 173.7%/128.0% | 13.3 (interpolated) | pass | 0.423 (unverified) | 0.88 |
| 200 | `cfg_2ae4` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=89, direction=long, hold=session, stop=3.0, adx_filter=30 | 79/337/220 | 636 | 49.4% | 8.4% | 1.14 | -5.5% | 221 | 1.31 | 24.1% | 322.5 | 7/7 | 1.00 | 1.04 | 0.10 | 5 | 32.0% | 0.35 | 0.36 | 47.0% | 42.7% | 45.5% | 43.2%/35.9% | 9.7 (interpolated) | pass | 0.372 (unverified) | 0.23 |
| 201 | `cfg_ccad` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=55, direction=both, hold=overnight, stop=none, adx_filter=off | 1225/0/0 | 1225 | 147.9% | 19.9% | 1.00 | -22.9% | 447 | 1.24 | 103.3% | 611.9 | 6/6 | 1.00 | 1.07 | -0.06 | 4 | 80.8% | 0.45 | 0.48 | 136.8% | 129.8% | 184.0% | 133.1%/88.8% | 11.2 (interpolated) | pass | 0.271 (unverified) | 0.71 |
| 202 | `cfg_e803` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=144, direction=both, hold=session, stop=3.0, adx_filter=off | 1380/897/582 | 2859 | 126.8% | 17.8% | 1.22 | -13.6% | 340 | 1.14 | 73.1% | 1469.9 | 7/7 | 1.00 | 1.12 | 0.10 | 3 | 47.9% | 0.62 | 0.29 | 99.3% | 83.2% | 112.9% | 122.9%/85.4% | 5.0 (interpolated) | pass | 0.446 (unverified) | 0.64 |
| 203 | `cfg_ddc4` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=off | 349/0/774 | 1123 | 198.1% | 24.4% | 1.31 | -20.3% | 479 | 1.47 | 70.5% | 559.8 | 6/6 | 1.00 | 1.13 | 0.18 | 4 | 79.9% | 0.60 | 0.38 | 181.6% | 164.9% | 101.7% | 158.9%/127.4% | 13.4 (interpolated) | pass | 0.528 (unverified) | 0.90 |
| 204 | `cfg_f2e5` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 277/0/71 | 348 | 96.9% | 14.5% | 1.12 | -10.6% | 237 | 1.51 | 50.6% | 172.8 | 8/8 | 1.00 | 1.00 | 0.12 | 4 | 26.9% | 0.58 | 0.54 | 95.6% | 94.7% | 79.4% | 89.1%/65.7% | n/a (profitable_beyond_25.0x) | pass | 0.357 (unverified) | 0.93 |
| 205 | `cfg_5667` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=20 | 343/308/525 | 1176 | 47.8% | 8.1% | 1.04 | -8.6% | 328 | 1.22 | 24.6% | 594.2 | 6/6 | 1.00 | 1.09 | -0.05 | 5 | 25.2% | 0.42 | 0.42 | 43.8% | 37.6% | 50.0% | 44.5%/33.9% | 6.0 (interpolated) | pass | 0.281 (unverified) | 0.83 |
| 206 | `cfg_bc46` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 590/0/638 | 1228 | 161.8% | 21.2% | 1.16 | -14.5% | 314 | 1.37 | 73.3% | 614.8 | 7/7 | 1.00 | 0.96 | 0.20 | 5 | 91.7% | 0.43 | 0.42 | 153.7% | 143.2% | 145.3% | 142.4%/102.7% | 11.4 (interpolated) | pass | 0.394 (unverified) | 0.78 |
| 207 | `cfg_0368` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 205/0/149 | 354 | 88.3% | 13.5% | 1.10 | -10.7% | 160 | 1.54 | 47.8% | 180.7 | 7/7 | 1.00 | 1.02 | 0.08 | 4 | 27.6% | 0.57 | 0.62 | 85.8% | 82.8% | 72.8% | 81.5%/59.1% | n/a (profitable_beyond_25.0x) | pass | 0.341 (unverified) | 0.81 |
| 208 | `cfg_3494` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=55, direction=long, hold=session, stop=3.0, adx_filter=30 | 70/332/221 | 623 | 49.0% | 8.3% | 1.15 | -4.9% | 237 | 1.32 | 23.8% | 315.2 | 6/6 | 1.00 | 1.08 | 0.07 | 5 | 28.6% | 0.42 | 0.37 | 47.0% | 44.3% | 41.3% | 42.5%/32.0% | 9.8 (interpolated) | pass | 0.379 (unverified) | 0.30 |
| 209 | `cfg_5963` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=233, direction=both, hold=session, stop=3.0, adx_filter=off | 1283/730/459 | 2472 | 112.4% | 16.3% | 1.21 | -12.5% | 420 | 1.18 | 59.9% | 1260.8 | 6/6 | 1.00 | 1.13 | 0.09 | 4 | 32.4% | 0.71 | 0.24 | 91.8% | 73.9% | 45.4% | 102.3%/78.2% | 5.2 (interpolated) | pass | 0.439 (unverified) | 0.42 |
| 210 | `cfg_8361` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=both, hold=overnight, stop=none, adx_filter=off | 924/0/0 | 924 | 223.0% | 26.5% | 1.24 | -19.3% | 446 | 1.39 | 102.3% | 455.1 | 6/6 | 1.00 | 1.00 | 0.24 | 5 | 109.0% | 0.51 | 0.38 | 221.5% | 197.4% | 194.8% | 187.0%/142.6% | 17.7 (interpolated) | pass | 0.464 (unverified) | 0.74 |
| 211 | `cfg_23df` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 44/0/156 | 200 | 71.4% | 11.4% | 1.21 | -9.1% | 225 | 2.10 | 28.9% | 100.1 | 4/4 | 1.00 | 1.18 | 0.03 | 5 | 36.0% | 0.39 | 0.69 | 70.7% | 69.8% | 56.9% | 66.6%/50.4% | n/a (profitable_beyond_25.0x) | pass | 0.435 (unverified) | 0.71 |
| 212 | `cfg_2a78` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=144, direction=long, hold=session, stop=3.0, adx_filter=20 | 558/453/286 | 1297 | 73.4% | 11.6% | 1.21 | -9.2% | 243 | 1.25 | 36.4% | 656.4 | 7/7 | 1.00 | 1.04 | 0.17 | 5 | 37.1% | 0.49 | 0.32 | 63.9% | 57.6% | 40.0% | 63.1%/48.3% | 6.9 (interpolated) | pass | 0.430 (unverified) | 0.70 |
| 213 | `cfg_3826` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=55, direction=both, hold=session, stop=1.5, adx_filter=off | 134/632/663 | 1429 | 107.4% | 15.7% | 1.31 | -6.7% | 255 | 1.22 | 47.3% | 728.4 | 6/6 | 1.00 | 0.83 | 0.47 | 5 | 54.2% | 0.50 | 0.27 | 96.0% | 89.3% | 58.1% | 96.4%/71.0% | 7.9 (interpolated) | pass | 0.527 (unverified) | 0.62 |
| 214 | `cfg_9828` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 239/565/1118 | 1922 | 64.7% | 10.5% | 0.97 | -20.9% | 672 | 1.14 | 42.1% | 984.6 | 6/6 | 1.00 | 1.07 | -0.10 | 3 | 25.0% | 0.61 | 0.37 | 54.8% | 44.2% | 71.3% | 59.1%/45.3% | 4.7 (interpolated) | pass | 0.240 (unverified) | 0.75 |
| 215 | `cfg_01b6` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=89, direction=both, hold=session, stop=1.5, adx_filter=off | 188/541/514 | 1243 | 77.8% | 12.2% | 1.17 | -10.4% | 381 | 1.22 | 40.9% | 637.1 | 6/6 | 1.00 | 0.95 | 0.22 | 5 | 30.5% | 0.61 | 0.27 | 69.3% | 61.5% | 16.2% | 74.7%/57.2% | 7.2 (interpolated) | pass | 0.398 (unverified) | 0.68 |
| 216 | `cfg_a236` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=both, hold=session, stop=3.0, adx_filter=off | 655/701/503 | 1859 | 96.8% | 14.5% | 1.09 | -21.4% | 633 | 1.17 | 55.0% | 959.7 | 7/7 | 1.00 | 1.12 | -0.04 | 4 | 33.7% | 0.65 | 0.27 | 79.5% | 72.0% | 61.7% | 91.6%/62.7% | 5.9 (interpolated) | pass | 0.335 (unverified) | 0.13 |
| 217 | `cfg_3951` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 186/0/205 | 391 | 83.8% | 13.0% | 1.12 | -10.8% | 440 | 1.50 | 40.0% | 195.4 | 6/6 | 1.00 | 1.03 | 0.09 | 4 | 28.9% | 0.52 | 0.54 | 78.3% | 76.9% | 48.2% | 69.9%/55.0% | 21.5 (interpolated) | pass | 0.359 (unverified) | 0.91 |
| 218 | `cfg_6c26` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 147/0/471 | 618 | 112.9% | 16.3% | 1.10 | -15.3% | 617 | 1.55 | 55.7% | 313.5 | 6/6 | 1.00 | 1.12 | -0.03 | 4 | 45.3% | 0.60 | 0.47 | 108.1% | 104.6% | 73.7% | 102.0%/78.1% | 17.3 (interpolated) | pass | 0.337 (unverified) | 0.26 |
| 219 | `cfg_a84c` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=off | 135/245/445 | 825 | 46.1% | 7.9% | 1.12 | -6.9% | 252 | 1.30 | 19.0% | 418.6 | 6/6 | 1.00 | 0.99 | 0.13 | 5 | 27.6% | 0.36 | 0.37 | 37.6% | 34.2% | 41.5% | 37.7%/29.3% | 7.0 (interpolated) | pass | 0.351 (unverified) | 0.60 |
| 220 | `cfg_1189` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=34, direction=long, hold=session, stop=1.5, adx_filter=off | 227/464/402 | 1093 | 61.5% | 10.1% | 1.09 | -11.5% | 292 | 1.22 | 35.4% | 554.2 | 5/5 | 1.00 | 1.12 | -0.03 | 5 | 33.0% | 0.46 | 0.32 | 54.5% | 47.8% | 47.5% | 56.3%/42.2% | 7.0 (interpolated) | pass | 0.331 (unverified) | 0.72 |
| 221 | `cfg_9845` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 149/0/300 | 449 | 77.1% | 12.1% | 1.04 | -9.0% | 344 | 1.53 | 39.2% | 224.7 | 7/7 | 1.00 | 1.02 | 0.02 | 4 | 20.0% | 0.61 | 0.73 | 74.6% | 65.9% | 67.2% | 66.7%/49.0% | 17.9 (interpolated) | pass | 0.287 (unverified) | 0.56 |
| 222 | `cfg_beb9` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=off | 48/0/76 | 124 | 97.3% | 14.6% | 1.13 | -11.1% | 144 | 2.21 | 51.5% | 64.3 | 5/5 | 1.00 | 1.07 | 0.06 | 5 | 30.0% | 0.63 | 0.69 | 96.8% | 96.5% | 80.6% | 86.2%/64.9% | n/a (profitable_beyond_25.0x) | pass | 0.374 (unverified) | 0.62 |
| 223 | `cfg_4ab9` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=377, direction=long, hold=overnight, stop=none, adx_filter=off | 511/0/0 | 511 | 113.2% | 16.4% | 1.13 | -15.7% | 171 | 1.48 | 58.5% | 260.6 | 5/5 | 1.00 | 1.03 | 0.10 | 4 | 43.8% | 0.54 | 0.66 | 105.3% | 97.6% | 95.0% | 92.1%/71.7% | 19.9 (interpolated) | pass | 0.365 (unverified) | 0.72 |
| 224 | `cfg_a121` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=long, hold=session, stop=none, adx_filter=30 | 217/538/0 | 755 | 59.3% | 9.8% | 1.15 | -5.6% | 248 | 1.32 | 37.2% | 380.1 | 6/6 | 1.00 | 0.98 | 0.17 | 5 | 25.6% | 0.57 | 0.32 | 54.5% | 51.3% | 57.6% | 54.3%/40.2% | 9.5 (interpolated) | pass | 0.388 (unverified) | 0.21 |
| 225 | `cfg_c79a` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=off | 491/0/434 | 925 | 158.4% | 20.9% | 1.11 | -21.4% | 494 | 1.37 | 85.5% | 457.0 | 6/6 | 1.00 | 1.01 | 0.10 | 4 | 71.2% | 0.55 | 0.41 | 152.9% | 151.3% | 173.6% | 146.5%/116.0% | 14.9 (interpolated) | pass | 0.349 (unverified) | 0.81 |
| 226 | `cfg_1210` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 283/0/714 | 997 | 148.3% | 20.0% | 1.18 | -17.3% | 481 | 1.41 | 62.6% | 498.4 | 7/7 | 1.00 | 1.20 | -0.02 | 4 | 78.8% | 0.47 | 0.45 | 139.2% | 127.6% | 65.3% | 118.1%/87.3% | 12.9 (interpolated) | pass | 0.407 (unverified) | 0.96 |
| 227 | `cfg_363d` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=off | 196/350/595 | 1141 | 59.9% | 9.8% | 1.22 | -9.2% | 143 | 1.25 | 26.2% | 575.7 | 6/6 | 1.00 | 1.08 | 0.15 | 5 | 43.0% | 0.26 | 0.33 | 52.5% | 47.3% | 29.8% | 51.9%/43.6% | 6.6 (interpolated) | pass | 0.446 (unverified) | 0.87 |
| 228 | `cfg_5b6a` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 220/0/570 | 790 | 117.3% | 16.8% | 1.21 | -10.4% | 281 | 1.44 | 46.1% | 400.7 | 5/5 | 1.00 | 1.03 | 0.18 | 4 | 46.3% | 0.61 | 0.46 | 99.1% | 95.8% | 72.5% | 96.5%/71.9% | 13.2 (interpolated) | pass | 0.433 (unverified) | 0.77 |
| 229 | `cfg_ec9a` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=off | 135/338/667 | 1140 | 42.0% | 7.3% | 0.88 | -7.3% | 357 | 1.19 | 25.7% | 568.9 | 5/5 | 1.00 | 0.74 | 0.14 | 3 | 17.1% | 0.59 | 0.46 | 38.0% | 34.7% | 51.4% | 39.1%/29.6% | 5.5 (interpolated) | pass | 0.174 (unverified) | 1.10 |
| 230 | `cfg_b750` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=off | 177/0/200 | 377 | 83.7% | 12.9% | 0.98 | -14.2% | 378 | 1.44 | 49.4% | 189.8 | 6/6 | 1.00 | 1.03 | -0.05 | 3 | 26.1% | 0.60 | 0.54 | 80.0% | 79.8% | 85.6% | 72.2%/54.3% | 22.6 (interpolated) | pass | 0.254 (unverified) | 1.03 |
| 231 | `cfg_05cf` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=20 | 105/432/869 | 1406 | 57.7% | 9.5% | 1.01 | -9.6% | 175 | 1.19 | 32.5% | 714.4 | 7/7 | 1.00 | 1.15 | -0.14 | 4 | 30.8% | 0.47 | 0.35 | 50.1% | 39.1% | 79.8% | 54.7%/39.6% | 5.5 (interpolated) | pass | 0.261 (unverified) | 0.73 |
| 232 | `cfg_63d6` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=34, direction=both, hold=session, stop=none, adx_filter=off | 1583/1194/0 | 2777 | 158.0% | 20.9% | 1.21 | -13.1% | 327 | 1.15 | 104.2% | 1414.6 | 5/5 | 1.00 | 1.08 | 0.13 | 4 | 55.3% | 0.65 | 0.25 | 132.0% | 107.5% | 116.8% | 136.2%/92.8% | 5.7 (interpolated) | pass | 0.437 (unverified) | 0.64 |
| 233 | `cfg_780c` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=off | 137/0/212 | 349 | 98.6% | 14.7% | 1.11 | -14.9% | 352 | 1.52 | 42.9% | 176.9 | 6/6 | 1.00 | 0.71 | 0.41 | 5 | 59.7% | 0.37 | 0.45 | 96.9% | 95.4% | 93.7% | 91.2%/73.8% | n/a (profitable_beyond_25.0x) | pass | 0.356 (unverified) | 0.55 |
| 234 | `cfg_af2a` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=off | 129/0/193 | 322 | 76.1% | 12.0% | 0.96 | -15.5% | 315 | 1.45 | 45.1% | 162.1 | 4/4 | 1.00 | 1.03 | -0.07 | 5 | 47.0% | 0.38 | 0.53 | 75.1% | 74.4% | 91.5% | 67.4%/50.1% | n/a (profitable_beyond_25.0x) | pass | 0.239 (unverified) | 0.80 |
| 235 | `cfg_3f39` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=34, direction=long, hold=session, stop=1.5, adx_filter=off | 114/412/391 | 917 | 45.0% | 7.7% | 0.90 | -11.1% | 385 | 1.19 | 30.8% | 467.4 | 5/5 | 1.00 | 1.07 | -0.18 | 4 | 22.4% | 0.50 | 0.43 | 40.4% | 36.4% | 30.2% | 40.4%/28.1% | 6.5 (interpolated) | pass | 0.185 (unverified) | 0.60 |
| 236 | `cfg_e261` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=30 | 392/0/276 | 668 | 147.1% | 19.8% | 1.11 | -13.8% | 449 | 1.39 | 75.8% | 339.1 | 7/7 | 1.00 | 1.03 | 0.08 | 4 | 69.8% | 0.53 | 0.50 | 144.7% | 132.5% | 145.2% | 128.1%/90.2% | 20.0 (interpolated) | pass | 0.348 (unverified) | 0.60 |
| 237 | `cfg_ffb0` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=89, direction=both, hold=session, stop=1.5, adx_filter=off | 2229/795/1229 | 4253 | 97.1% | 14.5% | 1.05 | -27.5% | 786 | 1.13 | 68.2% | 2154.8 | 5/5 | 1.00 | 0.92 | 0.13 | 3 | 24.6% | 0.75 | 0.26 | 68.5% | 36.6% | 107.8% | 89.2%/67.9% | 3.0 (interpolated) | pass | 0.304 (unverified) | -0.28 |
| 238 | `cfg_03b9` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=34, direction=both, hold=session, stop=1.5, adx_filter=off | 171/635/648 | 1454 | 90.6% | 13.8% | 1.16 | -11.7% | 214 | 1.21 | 47.7% | 742.7 | 5/5 | 1.00 | 0.96 | 0.20 | 5 | 40.4% | 0.55 | 0.24 | 76.8% | 67.5% | 40.6% | 81.2%/62.2% | 6.7 (interpolated) | pass | 0.391 (unverified) | 0.94 |
| 239 | `cfg_d984` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 134/0/359 | 493 | 147.4% | 19.9% | 1.26 | -12.9% | 538 | 1.85 | 54.8% | 248.6 | 5/5 | 1.00 | 1.06 | 0.20 | 4 | 48.0% | 0.67 | 0.45 | 140.9% | 137.0% | 102.1% | 123.2%/96.4% | 24.3 (interpolated) | pass | 0.483 (unverified) | 0.14 |
| 240 | `cfg_8c92` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=off | 789/0/436 | 1225 | 125.5% | 17.7% | 0.94 | -24.1% | 456 | 1.25 | 91.4% | 606.6 | 6/6 | 1.00 | 1.05 | -0.11 | 4 | 60.5% | 0.52 | 0.50 | 118.5% | 114.9% | 160.1% | 113.9%/78.0% | 10.6 (interpolated) | pass | 0.224 (unverified) | 0.82 |
| 241 | `cfg_ad90` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=55, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 343/0/158 | 501 | 70.9% | 11.3% | 1.10 | -7.9% | 162 | 1.36 | 30.1% | 254.4 | 7/7 | 1.00 | 1.02 | 0.08 | 5 | 43.2% | 0.33 | 0.40 | 68.5% | 67.0% | 66.8% | 63.3%/50.1% | 16.2 (interpolated) | pass | 0.344 (unverified) | 0.76 |
| 242 | `cfg_5829` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 106/0/283 | 389 | 76.8% | 12.1% | 1.07 | -13.3% | 225 | 1.61 | 36.2% | 194.2 | 6/6 | 1.00 | 1.05 | 0.02 | 5 | 41.2% | 0.36 | 0.55 | 74.2% | 72.3% | 82.4% | 70.7%/57.4% | 19.7 (interpolated) | pass | 0.315 (unverified) | 0.96 |
| 243 | `cfg_1364` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 193/0/313 | 506 | 72.7% | 11.6% | 0.99 | -10.2% | 401 | 1.46 | 38.2% | 256.2 | 7/7 | 1.00 | 1.03 | -0.05 | 4 | 25.6% | 0.55 | 0.63 | 67.6% | 62.7% | 57.4% | 58.5%/44.3% | 15.6 (interpolated) | pass | 0.251 (unverified) | 0.94 |
| 244 | `cfg_c149` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 171/0/187 | 358 | 92.8% | 14.0% | 1.07 | -16.6% | 431 | 1.52 | 45.5% | 181.7 | 8/8 | 1.00 | 1.05 | 0.02 | 4 | 28.5% | 0.55 | 0.51 | 90.8% | 86.6% | 100.1% | 79.7%/62.7% | n/a (profitable_beyond_25.0x) | pass | 0.314 (unverified) | 1.28 |
| 245 | `cfg_df55` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 131/0/304 | 435 | 112.4% | 16.3% | 1.31 | -11.1% | 205 | 1.73 | 39.2% | 216.5 | 5/5 | 1.00 | 1.19 | 0.12 | 4 | 48.6% | 0.40 | 0.46 | 106.4% | 104.1% | 82.4% | 93.6%/70.4% | 23.3 (interpolated) | pass | 0.530 (unverified) | 1.13 |
| 246 | `cfg_2116` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=both, hold=session, stop=none, adx_filter=off | 896/1217/0 | 2113 | 168.0% | 21.8% | 1.25 | -12.5% | 190 | 1.19 | 102.2% | 1070.5 | 6/6 | 1.00 | 1.04 | 0.21 | 5 | 54.8% | 0.67 | 0.19 | 143.2% | 133.6% | 97.4% | 156.0%/98.8% | 7.2 (interpolated) | pass | 0.473 (unverified) | 0.37 |
| 247 | `cfg_61ad` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=55, direction=long, hold=session, stop=3.0, adx_filter=off | 402/566/187 | 1155 | 70.2% | 11.2% | 1.05 | -9.7% | 286 | 1.20 | 46.3% | 583.2 | 7/7 | 1.00 | 1.04 | 0.01 | 5 | 45.3% | 0.35 | 0.35 | 62.8% | 58.5% | 49.3% | 62.2%/44.6% | 7.3 (interpolated) | pass | 0.295 (unverified) | 0.47 |
| 248 | `cfg_f809` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 387/0/281 | 668 | 210.2% | 25.4% | 1.24 | -14.8% | 170 | 1.49 | 84.8% | 342.6 | 6/6 | 1.00 | 0.99 | 0.25 | 5 | 74.8% | 0.45 | 0.47 | 202.7% | 196.5% | 175.2% | 180.5%/145.8% | 23.3 (interpolated) | pass | 0.463 (unverified) | 0.80 |
| 249 | `cfg_0388` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=session, stop=3.0, adx_filter=off | 331/618/488 | 1437 | 93.0% | 14.1% | 1.20 | -8.4% | 367 | 1.21 | 47.5% | 736.4 | 7/7 | 1.00 | 1.04 | 0.16 | 5 | 38.4% | 0.59 | 0.27 | 77.7% | 72.5% | 55.6% | 86.9%/67.9% | 7.2 (interpolated) | pass | 0.422 (unverified) | 0.65 |
| 250 | `cfg_de5f` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=377, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 222/0/93 | 315 | 92.8% | 14.0% | 1.10 | -11.2% | 279 | 1.67 | 46.1% | 160.4 | 6/6 | 1.00 | 1.12 | -0.02 | 5 | 26.8% | 0.60 | 0.66 | 91.4% | 90.3% | 83.4% | 81.1%/62.5% | n/a (profitable_beyond_25.0x) | pass | 0.344 (unverified) | 0.63 |
| 251 | `cfg_885e` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=34, direction=long, hold=session, stop=3.0, adx_filter=off | 426/610/192 | 1228 | 80.2% | 12.5% | 1.12 | -10.1% | 204 | 1.20 | 49.1% | 620.5 | 6/6 | 1.00 | 1.06 | 0.07 | 5 | 51.2% | 0.36 | 0.31 | 72.7% | 66.5% | 57.2% | 71.1%/56.4% | 7.7 (interpolated) | pass | 0.357 (unverified) | 0.82 |
| 252 | `cfg_3a81` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=20 | 1228/0/0 | 1228 | 195.9% | 24.3% | 1.18 | -17.6% | 174 | 1.34 | 97.7% | 616.8 | 7/7 | 1.00 | 0.96 | 0.22 | 4 | 101.2% | 0.48 | 0.39 | 175.5% | 159.1% | 183.4% | 160.0%/117.0% | 12.3 (interpolated) | pass | 0.414 (unverified) | 0.84 |
| 253 | `cfg_4039` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=34, direction=both, hold=session, stop=none, adx_filter=off | 1235/1202/0 | 2437 | 127.1% | 17.8% | 1.06 | -16.3% | 372 | 1.13 | 103.2% | 1252.0 | 5/5 | 1.00 | 1.21 | -0.15 | 4 | 54.9% | 0.57 | 0.25 | 102.2% | 84.8% | 117.8% | 124.9%/89.1% | 5.8 (interpolated) | pass | 0.314 (unverified) | 0.73 |
| 254 | `cfg_d1d6` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=34, direction=both, hold=session, stop=3.0, adx_filter=off | 455/967/349 | 1771 | 111.7% | 16.2% | 1.10 | -16.6% | 386 | 1.16 | 77.5% | 909.2 | 6/6 | 1.00 | 0.92 | 0.18 | 4 | 44.2% | 0.60 | 0.24 | 95.0% | 83.0% | 50.3% | 103.8%/72.5% | 6.7 (interpolated) | pass | 0.339 (unverified) | 0.55 |
| 255 | `cfg_a8e4` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=34, direction=long, hold=session, stop=3.0, adx_filter=30 | 120/310/216 | 646 | 47.7% | 8.1% | 1.13 | -5.4% | 246 | 1.29 | 23.9% | 329.7 | 5/5 | 1.00 | 1.11 | 0.02 | 5 | 31.0% | 0.35 | 0.38 | 45.3% | 39.9% | 46.6% | 40.7%/31.0% | 9.1 (interpolated) | pass | 0.357 (unverified) | 0.35 |
| 256 | `cfg_1193` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=55, direction=both, hold=session, stop=1.5, adx_filter=off | 183/579/1286 | 2048 | 80.4% | 12.5% | 1.08 | -7.5% | 291 | 1.16 | 43.8% | 1044.8 | 5/5 | 1.00 | 0.66 | 0.42 | 5 | 38.8% | 0.52 | 0.33 | 63.4% | 51.0% | 51.5% | 70.3%/50.7% | 4.9 (interpolated) | pass | 0.324 (unverified) | 0.19 |
| 257 | `cfg_92b9` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 115/0/146 | 261 | 102.3% | 15.1% | 1.28 | -10.2% | 160 | 1.79 | 39.4% | 132.4 | 6/6 | 1.00 | 1.12 | 0.15 | 5 | 44.9% | 0.45 | 0.48 | 101.0% | 97.3% | 90.7% | 88.5%/68.4% | n/a (profitable_beyond_25.0x) | pass | 0.497 (unverified) | 0.81 |
| 258 | `cfg_cce8` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=20 | 420/349/523 | 1292 | 61.2% | 10.0% | 1.20 | -10.9% | 407 | 1.26 | 27.0% | 647.2 | 6/6 | 1.00 | 1.12 | 0.08 | 5 | 28.2% | 0.43 | 0.36 | 52.1% | 41.6% | 53.6% | 52.9%/40.5% | 6.0 (interpolated) | pass | 0.422 (unverified) | 0.74 |
| 259 | `cfg_cd3b` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 147/0/345 | 492 | 81.1% | 12.6% | 1.10 | -9.5% | 218 | 1.52 | 36.6% | 246.7 | 7/7 | 1.00 | 1.07 | 0.03 | 4 | 22.6% | 0.60 | 0.55 | 68.7% | 66.4% | 49.4% | 66.0%/52.0% | 16.0 (interpolated) | pass | 0.338 (unverified) | 1.22 |
| 260 | `cfg_38d0` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=144, direction=both, hold=overnight, stop=none, adx_filter=20 | 1427/0/0 | 1427 | 185.7% | 23.4% | 1.16 | -21.8% | 450 | 1.27 | 95.8% | 713.9 | 7/7 | 1.00 | 0.99 | 0.17 | 3 | 86.0% | 0.54 | 0.40 | 165.9% | 152.6% | 167.2% | 152.8%/114.1% | 11.0 (interpolated) | pass | 0.391 (unverified) | 0.78 |
| 261 | `cfg_ee1b` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=144, direction=both, hold=session, stop=3.0, adx_filter=off | 956/888/621 | 2465 | 134.0% | 18.5% | 1.28 | -15.0% | 438 | 1.16 | 70.7% | 1261.1 | 7/7 | 1.00 | 0.88 | 0.40 | 4 | 56.1% | 0.58 | 0.28 | 105.8% | 87.7% | 71.7% | 125.4%/93.4% | 5.7 (interpolated) | pass | 0.500 (unverified) | 0.36 |
| 262 | `cfg_d5de` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=20 | 66/388/780 | 1234 | 58.6% | 9.7% | 1.04 | -8.7% | 321 | 1.21 | 29.3% | 625.5 | 6/6 | 1.00 | 1.09 | -0.05 | 5 | 35.7% | 0.39 | 0.34 | 50.9% | 45.3% | 85.7% | 53.1%/40.8% | 6.3 (interpolated) | pass | 0.288 (unverified) | 0.41 |
| 263 | `cfg_4088` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=off | 587/373/567 | 1527 | 77.5% | 12.2% | 1.37 | -6.0% | 209 | 1.27 | 29.5% | 770.6 | 5/5 | 1.00 | 1.07 | 0.30 | 5 | 55.9% | 0.25 | 0.29 | 68.5% | 58.6% | 69.9% | 66.5%/53.2% | 6.5 (interpolated) | pass | 0.583 (unverified) | 0.64 |
| 264 | `cfg_e5d1` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 98/0/260 | 358 | 68.6% | 11.0% | 1.06 | -8.9% | 243 | 1.62 | 33.0% | 179.7 | 7/7 | 1.00 | 1.07 | -0.01 | 5 | 30.9% | 0.45 | 0.55 | 67.2% | 62.7% | 61.3% | 60.3%/47.9% | 21.4 (interpolated) | pass | 0.305 (unverified) | 1.08 |
| 265 | `cfg_e2c3` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 217/0/379 | 596 | 81.8% | 12.7% | 1.07 | -10.7% | 434 | 1.42 | 39.6% | 302.3 | 7/7 | 1.00 | 1.04 | 0.03 | 4 | 18.0% | 0.67 | 0.59 | 78.3% | 66.1% | 92.9% | 67.2%/47.4% | 13.4 (interpolated) | pass | 0.311 (unverified) | 1.19 |
| 266 | `cfg_0a32` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=20 | 258/438/790 | 1486 | 63.2% | 10.3% | 1.05 | -10.5% | 266 | 1.20 | 33.5% | 752.6 | 7/7 | 1.00 | 1.13 | -0.08 | 5 | 27.4% | 0.57 | 0.33 | 55.4% | 47.7% | 95.7% | 56.5%/41.9% | 5.4 (interpolated) | pass | 0.296 (unverified) | 0.31 |
| 267 | `cfg_d294` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 240/0/603 | 843 | 118.9% | 17.0% | 1.27 | -9.6% | 226 | 1.41 | 41.3% | 428.4 | 5/5 | 1.00 | 1.10 | 0.17 | 5 | 56.6% | 0.52 | 0.42 | 115.2% | 106.6% | 72.3% | 103.6%/83.7% | 14.0 (interpolated) | pass | 0.490 (unverified) | 0.69 |
| 268 | `cfg_d374` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=89, direction=both, hold=session, stop=3.0, adx_filter=off | 599/879/275 | 1753 | 113.3% | 16.4% | 1.13 | -14.3% | 340 | 1.17 | 72.3% | 895.1 | 7/7 | 1.00 | 1.05 | 0.08 | 5 | 56.7% | 0.50 | 0.24 | 104.3% | 90.8% | 43.8% | 107.0%/73.3% | 7.0 (interpolated) | pass | 0.370 (unverified) | 0.35 |
| 269 | `cfg_c496` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=377, direction=long, hold=overnight, stop=none, adx_filter=20 | 359/0/0 | 359 | 102.7% | 15.2% | 1.08 | -15.0% | 191 | 1.47 | 57.7% | 181.7 | 6/6 | 1.00 | 1.08 | 0.00 | 4 | 22.3% | 0.75 | 0.74 | 100.1% | 98.2% | 99.5% | 94.9%/68.9% | n/a (profitable_beyond_25.0x) | pass | 0.328 (unverified) | 1.06 |
| 270 | `cfg_5646` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 438/0/647 | 1085 | 114.6% | 16.5% | 0.95 | -20.2% | 483 | 1.31 | 71.1% | 541.9 | 7/7 | 1.00 | 0.89 | 0.07 | 3 | 62.0% | 0.46 | 0.56 | 111.4% | 94.7% | 111.6% | 97.5%/75.4% | 10.2 (interpolated) | pass | 0.228 (unverified) | 0.58 |
| 271 | `cfg_803d` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=55, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 252/0/99 | 351 | 92.1% | 14.0% | 1.10 | -10.5% | 231 | 1.45 | 47.3% | 178.6 | 8/8 | 1.00 | 0.89 | 0.21 | 5 | 28.5% | 0.59 | 0.49 | 90.8% | 88.0% | 91.3% | 81.5%/61.8% | n/a (profitable_beyond_25.0x) | pass | 0.338 (unverified) | 1.05 |
| 272 | `cfg_547f` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=89, direction=long, hold=session, stop=3.0, adx_filter=off | 1439/529/285 | 2253 | 74.9% | 11.8% | 1.08 | -10.8% | 313 | 1.17 | 47.7% | 1137.9 | 6/6 | 1.00 | 0.94 | 0.14 | 5 | 37.5% | 0.50 | 0.30 | 58.5% | 45.3% | 42.9% | 61.3%/48.5% | 4.3 (interpolated) | pass | 0.324 (unverified) | -0.13 |
| 273 | `cfg_6bbc` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=34, direction=both, hold=overnight, stop=1.5, adx_filter=off | 234/0/411 | 645 | 129.7% | 18.1% | 1.01 | -18.5% | 123 | 1.36 | 75.2% | 325.1 | 4/4 | 1.00 | 0.93 | 0.07 | 5 | 58.4% | 0.55 | 0.44 | 124.1% | 122.2% | 127.4% | 111.3%/91.7% | 19.2 (interpolated) | pass | 0.271 (unverified) | 0.84 |
| 274 | `cfg_1521` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 858/0/618 | 1476 | 136.8% | 18.8% | 1.04 | -17.2% | 178 | 1.30 | 75.9% | 745.5 | 6/6 | 1.00 | 0.86 | 0.17 | 4 | 81.9% | 0.40 | 0.47 | 122.2% | 102.7% | 132.4% | 116.4%/88.7% | 8.7 (interpolated) | pass | 0.291 (unverified) | 0.70 |
| 275 | `cfg_c85d` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=off | 366/0/347 | 713 | 166.3% | 21.7% | 1.07 | -11.8% | 218 | 1.38 | 85.6% | 366.1 | 6/6 | 1.00 | 0.99 | 0.08 | 5 | 89.1% | 0.46 | 0.49 | 155.3% | 151.9% | 115.8% | 144.3%/99.6% | 20.0 (interpolated) | pass | 0.316 (unverified) | 0.92 |
| 276 | `cfg_19d9` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=20 | 54/359/746 | 1159 | 54.2% | 9.1% | 1.03 | -9.7% | 284 | 1.22 | 27.6% | 582.3 | 6/6 | 1.00 | 0.99 | 0.03 | 5 | 23.8% | 0.56 | 0.32 | 48.4% | 43.7% | 55.2% | 50.9%/38.7% | 6.1 (interpolated) | pass | 0.275 (unverified) | 1.07 |
| 277 | `cfg_d4e4` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=off | 228/383/684 | 1295 | 62.8% | 10.2% | 1.18 | -10.2% | 198 | 1.22 | 28.9% | 656.9 | 6/6 | 1.00 | 0.97 | 0.21 | 5 | 36.6% | 0.36 | 0.32 | 54.3% | 47.5% | 44.3% | 53.7%/42.5% | 6.2 (interpolated) | pass | 0.404 (unverified) | 0.35 |
| 278 | `cfg_a4b4` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 121/0/300 | 421 | 72.7% | 11.6% | 1.15 | -10.5% | 243 | 1.54 | 30.7% | 212.8 | 6/6 | 1.00 | 1.01 | 0.14 | 3 | 38.4% | 0.49 | 0.48 | 68.5% | 67.5% | 71.9% | 62.1%/50.0% | 18.5 (interpolated) | pass | 0.381 (unverified) | 0.69 |
| 279 | `cfg_b425` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=long, hold=overnight, stop=none, adx_filter=20 | 401/0/0 | 401 | 105.3% | 15.5% | 1.07 | -13.4% | 191 | 1.40 | 56.2% | 201.5 | 6/6 | 1.00 | 1.06 | 0.01 | 4 | 28.6% | 0.64 | 0.55 | 100.9% | 97.8% | 94.7% | 93.2%/72.2% | n/a (profitable_beyond_25.0x) | pass | 0.317 (unverified) | 1.12 |
| 280 | `cfg_4afe` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=34, direction=long, hold=session, stop=1.5, adx_filter=off | 437/511/446 | 1394 | 74.5% | 11.8% | 1.11 | -10.0% | 231 | 1.19 | 40.8% | 708.9 | 4/4 | 1.00 | 1.04 | 0.07 | 5 | 47.7% | 0.30 | 0.37 | 68.5% | 59.5% | 71.1% | 65.8%/48.6% | 6.6 (interpolated) | pass | 0.347 (unverified) | 0.51 |
| 281 | `cfg_079b` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=both, hold=overnight, stop=none, adx_filter=20 | 997/0/0 | 997 | 170.4% | 22.0% | 1.10 | -18.1% | 294 | 1.28 | 97.0% | 496.1 | 7/7 | 1.00 | 0.96 | 0.14 | 4 | 58.9% | 0.44 | 0.45 | 162.6% | 149.6% | 157.3% | 138.3%/111.5% | 14.1 (interpolated) | pass | 0.341 (unverified) | 0.95 |
| 282 | `cfg_355d` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=377, direction=long, hold=session, stop=1.5, adx_filter=20 | 23/129/103 | 255 | 30.0% | 5.4% | 1.14 | -3.7% | 234 | 1.53 | 9.8% | 128.3 | 6/6 | 1.00 | 0.97 | 0.17 | 5 | 15.3% | 0.49 | 0.43 | 29.5% | 28.6% | 35.0% | 26.8%/18.6% | 16.1 (interpolated) | pass | 0.363 (unverified) | 0.41 |
| 283 | `cfg_d123` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=34, direction=both, hold=session, stop=3.0, adx_filter=off | 673/1038/328 | 2039 | 124.9% | 17.6% | 1.12 | -17.8% | 380 | 1.15 | 84.5% | 1050.1 | 6/6 | 1.00 | 1.05 | 0.07 | 4 | 53.5% | 0.57 | 0.23 | 101.9% | 90.5% | 77.8% | 116.1%/83.7% | 6.3 (interpolated) | pass | 0.357 (unverified) | 0.65 |
| 284 | `cfg_a28b` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=144, direction=long, hold=session, stop=3.0, adx_filter=off | 661/487/320 | 1468 | 75.7% | 11.9% | 1.14 | -8.2% | 323 | 1.21 | 39.6% | 747.4 | 7/7 | 1.00 | 1.07 | 0.07 | 5 | 49.4% | 0.35 | 0.37 | 63.5% | 58.7% | 65.0% | 67.1%/53.5% | 6.4 (interpolated) | pass | 0.368 (unverified) | 0.75 |
| 285 | `cfg_69ad` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=34, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 396/0/200 | 596 | 55.2% | 9.2% | 1.06 | -7.1% | 225 | 1.30 | 22.8% | 303.3 | 5/5 | 1.00 | 0.98 | 0.08 | 5 | 30.3% | 0.41 | 0.41 | 51.9% | 49.1% | 64.1% | 49.5%/40.3% | 11.4 (interpolated) | pass | 0.311 (unverified) | 0.89 |
| 286 | `cfg_a03c` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=off | 751/452/667 | 1870 | 72.2% | 11.5% | 1.17 | -10.0% | 203 | 1.20 | 36.1% | 941.7 | 6/6 | 1.00 | 1.03 | 0.14 | 5 | 46.1% | 0.36 | 0.27 | 60.5% | 50.9% | 70.5% | 65.9%/49.4% | 5.0 (interpolated) | pass | 0.399 (unverified) | 0.04 |
| 287 | `cfg_feb5` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 237/0/584 | 821 | 107.4% | 15.7% | 1.12 | -9.9% | 281 | 1.38 | 47.0% | 415.6 | 6/6 | 1.00 | 1.04 | 0.09 | 4 | 47.9% | 0.55 | 0.51 | 96.8% | 85.0% | 73.8% | 90.3%/71.2% | 12.7 (interpolated) | pass | 0.357 (unverified) | 0.57 |
| 288 | `cfg_3bf4` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=20 | 701/575/1040 | 2316 | 86.7% | 13.3% | 1.14 | -11.0% | 307 | 1.17 | 45.3% | 1175.3 | 6/6 | 1.00 | 1.07 | 0.07 | 5 | 39.3% | 0.55 | 0.28 | 71.5% | 56.8% | 96.2% | 77.7%/59.9% | 4.6 (interpolated) | pass | 0.368 (unverified) | 0.52 |
| 289 | `cfg_7308` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=55, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 292/0/170 | 462 | 58.1% | 9.6% | 0.94 | -11.4% | 162 | 1.31 | 30.7% | 234.5 | 7/7 | 1.00 | 1.02 | -0.08 | 4 | 33.2% | 0.38 | 0.54 | 55.1% | 50.3% | 54.7% | 48.8%/38.8% | 15.2 (interpolated) | pass | 0.219 (unverified) | 0.80 |
| 290 | `cfg_92f7` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=long, hold=session, stop=3.0, adx_filter=off | 258/542/196 | 996 | 78.0% | 12.2% | 1.14 | -8.9% | 280 | 1.24 | 43.1% | 500.7 | 7/7 | 1.00 | 1.05 | 0.09 | 5 | 48.9% | 0.37 | 0.31 | 72.3% | 69.0% | 46.0% | 69.8%/51.8% | 9.2 (interpolated) | pass | 0.372 (unverified) | 0.53 |
| 291 | `cfg_bba2` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 83/0/153 | 236 | 70.3% | 11.2% | 1.03 | -7.3% | 139 | 1.57 | 38.2% | 118.8 | 6/6 | 1.00 | 0.87 | 0.16 | 5 | 36.9% | 0.41 | 0.71 | 68.8% | 68.2% | 64.6% | 65.3%/51.7% | n/a (profitable_beyond_25.0x) | pass | 0.284 (unverified) | 0.40 |
| 292 | `cfg_0029` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=144, direction=long, hold=overnight, stop=3.0, adx_filter=off | 361/0/47 | 408 | 99.7% | 14.8% | 1.05 | -12.8% | 134 | 1.45 | 59.5% | 207.2 | 6/6 | 1.00 | 1.04 | 0.01 | 4 | 21.8% | 0.75 | 0.75 | 99.1% | 96.6% | 118.6% | 91.7%/62.4% | n/a (profitable_beyond_25.0x) | pass | 0.304 (unverified) | 0.99 |
| 293 | `cfg_0971` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=off | 489/0/690 | 1179 | 151.5% | 20.3% | 1.12 | -18.4% | 470 | 1.40 | 73.0% | 586.6 | 6/6 | 1.00 | 0.94 | 0.18 | 4 | 63.9% | 0.58 | 0.45 | 130.8% | 124.6% | 110.6% | 118.0%/99.1% | 10.6 (interpolated) | pass | 0.358 (unverified) | 0.63 |
| 294 | `cfg_8565` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=89, direction=both, hold=overnight, stop=3.0, adx_filter=off | 793/0/105 | 898 | 195.4% | 24.2% | 1.14 | -16.0% | 300 | 1.33 | 100.9% | 460.2 | 7/7 | 1.00 | 0.99 | 0.15 | 5 | 72.8% | 0.42 | 0.48 | 184.4% | 172.1% | 153.9% | 171.9%/125.9% | 16.7 (interpolated) | pass | 0.379 (unverified) | 0.79 |
| 295 | `cfg_3e61` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=20 | 608/0/299 | 907 | 137.8% | 18.9% | 0.96 | -15.9% | 449 | 1.28 | 87.8% | 458.3 | 8/8 | 1.00 | 1.10 | -0.14 | 4 | 79.2% | 0.43 | 0.52 | 132.3% | 128.1% | 128.1% | 118.9%/90.8% | 14.5 (interpolated) | pass | 0.235 (unverified) | 0.68 |
| 296 | `cfg_3374` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=377, direction=long, hold=overnight, stop=3.0, adx_filter=off | 116/0/34 | 150 | 96.1% | 14.4% | 1.05 | -13.7% | 174 | 1.83 | 61.6% | 77.5 | 6/6 | 1.00 | 0.98 | 0.08 | 4 | 33.6% | 0.63 | 0.72 | 93.9% | 93.5% | 92.3% | 87.1%/63.2% | n/a (profitable_beyond_25.0x) | pass | 0.309 (unverified) | 0.77 |
| 297 | `cfg_42a9` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=off | 262/267/450 | 979 | 46.7% | 8.0% | 1.10 | -9.0% | 229 | 1.27 | 21.1% | 497.5 | 6/6 | 1.00 | 1.09 | 0.01 | 4 | 27.5% | 0.38 | 0.36 | 41.9% | 35.5% | 45.6% | 41.7%/30.5% | 6.6 (interpolated) | pass | 0.335 (unverified) | 0.44 |
| 298 | `cfg_6c62` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 353/0/702 | 1055 | 95.3% | 14.3% | 1.19 | -12.5% | 365 | 1.30 | 36.1% | 535.9 | 6/6 | 0.83 | 0.88 | 0.31 | 4 | 49.9% | 0.48 | 0.39 | 87.8% | 80.4% | 73.6% | 82.6%/61.1% | 9.7 (interpolated) | pass | 0.420 (unverified) | 0.36 |
| 299 | `cfg_7d5d` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=89, direction=both, hold=session, stop=1.5, adx_filter=off | 235/571/1234 | 2040 | 81.4% | 12.7% | 1.09 | -8.7% | 299 | 1.16 | 43.5% | 1041.7 | 6/6 | 1.00 | 0.84 | 0.25 | 4 | 33.6% | 0.59 | 0.32 | 64.3% | 53.5% | 80.4% | 69.7%/52.2% | 4.9 (interpolated) | pass | 0.329 (unverified) | 0.60 |
| 300 | `cfg_23b9` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 267/0/149 | 416 | 93.2% | 14.1% | 1.12 | -12.1% | 191 | 1.52 | 49.6% | 212.4 | 6/6 | 1.00 | 1.09 | 0.03 | 4 | 33.5% | 0.52 | 0.62 | 87.0% | 84.5% | 79.5% | 79.7%/62.5% | 22.3 (interpolated) | pass | 0.355 (unverified) | 0.68 |
| 301 | `cfg_8d47` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 292/0/318 | 610 | 86.1% | 13.2% | 1.08 | -11.5% | 225 | 1.45 | 42.3% | 307.9 | 7/7 | 1.00 | 0.99 | 0.09 | 4 | 30.1% | 0.56 | 0.57 | 83.0% | 80.0% | 87.8% | 73.3%/56.9% | 15.1 (interpolated) | pass | 0.322 (unverified) | 0.89 |
| 302 | `cfg_acc2` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=89, direction=both, hold=session, stop=1.5, adx_filter=30 | 76/374/664 | 1114 | 74.9% | 11.8% | 1.32 | -10.2% | 341 | 1.31 | 27.3% | 571.2 | 5/5 | 1.00 | 1.10 | 0.22 | 5 | 34.7% | 0.54 | 0.27 | 67.1% | 57.9% | 40.3% | 65.3%/52.0% | 8.1 (interpolated) | pass | 0.534 (unverified) | 0.09 |
| 303 | `cfg_f7ad` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=377, direction=long, hold=overnight, stop=3.0, adx_filter=off | 411/0/100 | 511 | 93.8% | 14.2% | 1.03 | -11.9% | 345 | 1.47 | 53.8% | 259.0 | 6/6 | 1.00 | 1.01 | 0.02 | 5 | 34.7% | 0.53 | 0.69 | 91.9% | 88.4% | 78.0% | 78.1%/54.6% | 17.9 (interpolated) | pass | 0.285 (unverified) | 0.70 |
| 304 | `cfg_b878` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 512/0/391 | 903 | 116.6% | 16.7% | 1.01 | -18.0% | 581 | 1.32 | 74.6% | 450.0 | 7/7 | 1.00 | 0.95 | 0.07 | 4 | 45.7% | 0.61 | 0.52 | 95.0% | 89.5% | 84.7% | 95.8%/67.4% | 11.9 (interpolated) | pass | 0.272 (unverified) | 0.66 |
| 305 | `cfg_1a02` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=55, direction=long, hold=session, stop=3.0, adx_filter=30 | 171/267/218 | 656 | 39.2% | 6.8% | 1.01 | -8.1% | 205 | 1.25 | 22.8% | 332.1 | 7/7 | 1.00 | 0.96 | 0.04 | 5 | 27.1% | 0.31 | 0.42 | 34.7% | 29.9% | 48.2% | 35.7%/26.7% | 8.1 (interpolated) | pass | 0.260 (unverified) | 0.17 |
| 306 | `cfg_aa9e` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=off | 644/0/0 | 644 | 84.4% | 13.0% | 0.88 | -18.1% | 274 | 1.29 | 59.2% | 325.9 | 6/6 | 1.00 | 0.97 | -0.08 | 4 | 33.5% | 0.52 | 0.75 | 78.5% | 75.2% | 104.7% | 76.1%/54.7% | 13.9 (interpolated) | pass | 0.190 (unverified) | 0.78 |
| 307 | `cfg_f429` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=377, direction=long, hold=session, stop=1.5, adx_filter=20 | 71/149/104 | 324 | 31.8% | 5.7% | 1.12 | -4.2% | 203 | 1.45 | 11.4% | 160.2 | 5/5 | 1.00 | 0.77 | 0.35 | 5 | 20.3% | 0.36 | 0.44 | 30.5% | 29.2% | 38.3% | 29.2%/21.9% | 13.7 (interpolated) | pass | 0.348 (unverified) | 0.50 |
| 308 | `cfg_d9f4` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 71/0/190 | 261 | 63.2% | 10.3% | 1.14 | -8.7% | 527 | 1.78 | 27.5% | 132.1 | 5/5 | 1.00 | 1.15 | -0.01 | 5 | 33.8% | 0.38 | 0.60 | 61.6% | 60.7% | 50.2% | 57.4%/43.4% | n/a (profitable_beyond_25.0x) | pass | 0.371 (unverified) | 0.61 |
| 309 | `cfg_cdec` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=long, hold=session, stop=3.0, adx_filter=off | 387/450/305 | 1142 | 62.1% | 10.1% | 1.10 | -10.2% | 385 | 1.22 | 35.1% | 577.3 | 7/7 | 1.00 | 0.99 | 0.11 | 5 | 30.3% | 0.51 | 0.31 | 55.5% | 48.9% | 31.1% | 52.8%/37.7% | 6.6 (interpolated) | pass | 0.334 (unverified) | 0.61 |
| 310 | `cfg_cef8` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 336/0/691 | 1027 | 86.6% | 13.3% | 1.13 | -10.3% | 343 | 1.27 | 37.1% | 519.8 | 6/6 | 1.00 | 0.82 | 0.31 | 4 | 58.3% | 0.33 | 0.41 | 83.1% | 78.4% | 39.1% | 81.1%/60.2% | 9.5 (interpolated) | pass | 0.363 (unverified) | 0.32 |
| 311 | `cfg_4b7f` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 170/0/377 | 547 | 89.8% | 13.7% | 1.16 | -10.6% | 368 | 1.50 | 37.8% | 273.4 | 6/6 | 1.00 | 1.03 | 0.13 | 4 | 32.6% | 0.49 | 0.47 | 82.6% | 78.4% | 66.9% | 76.3%/56.9% | 16.8 (interpolated) | pass | 0.391 (unverified) | 0.86 |
| 312 | `cfg_2d65` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=89, direction=long, hold=overnight, stop=3.0, adx_filter=off | 224/0/69 | 293 | 87.2% | 13.4% | 0.97 | -12.0% | 160 | 1.44 | 57.4% | 149.0 | 7/7 | 1.00 | 0.93 | 0.04 | 4 | 36.4% | 0.53 | 0.68 | 85.6% | 85.5% | 104.4% | 78.6%/58.6% | n/a (profitable_beyond_25.0x) | pass | 0.241 (unverified) | 0.96 |
| 313 | `cfg_593a` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=144, direction=both, hold=session, stop=3.0, adx_filter=20 | 1187/828/504 | 2519 | 94.5% | 14.2% | 1.03 | -16.6% | 605 | 1.14 | 66.4% | 1282.4 | 7/7 | 1.00 | 1.14 | -0.11 | 4 | 26.4% | 0.72 | 0.30 | 72.9% | 55.4% | 89.1% | 86.5%/59.8% | 4.5 (interpolated) | pass | 0.284 (unverified) | 0.46 |
| 314 | `cfg_543f` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=long, hold=session, stop=3.0, adx_filter=30 | 74/284/181 | 539 | 48.3% | 8.2% | 1.28 | -6.4% | 301 | 1.41 | 20.2% | 271.5 | 7/7 | 1.00 | 1.01 | 0.27 | 5 | 26.0% | 0.46 | 0.32 | 43.1% | 41.6% | 34.5% | 41.9%/33.9% | 11.1 (interpolated) | pass | 0.503 (unverified) | -0.11 |
| 315 | `cfg_dd30` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=34, direction=long, hold=session, stop=3.0, adx_filter=off | 760/627/175 | 1562 | 69.5% | 11.1% | 0.96 | -9.3% | 195 | 1.16 | 52.9% | 791.1 | 5/5 | 1.00 | 1.04 | -0.08 | 5 | 46.9% | 0.32 | 0.37 | 61.5% | 54.3% | 63.8% | 67.6%/42.0% | 5.5 (interpolated) | pass | 0.235 (unverified) | 0.63 |
| 316 | `cfg_0bbe` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=20 | 1021/0/0 | 1021 | 181.4% | 23.0% | 1.11 | -17.0% | 247 | 1.31 | 97.9% | 515.5 | 7/7 | 1.00 | 0.95 | 0.16 | 4 | 103.5% | 0.43 | 0.43 | 177.8% | 161.4% | 162.8% | 162.8%/117.2% | 14.2 (interpolated) | pass | 0.347 (unverified) | 0.68 |
| 317 | `cfg_66fc` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=30 | 668/0/0 | 668 | 152.5% | 20.4% | 1.07 | -16.2% | 269 | 1.35 | 88.0% | 337.1 | 6/6 | 1.00 | 0.98 | 0.09 | 4 | 74.8% | 0.51 | 0.52 | 148.1% | 147.0% | 126.1% | 132.8%/99.0% | 20.0 (interpolated) | pass | 0.317 (unverified) | 0.73 |
| 318 | `cfg_0fbf` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 327/0/692 | 1019 | 82.6% | 12.8% | 1.02 | -11.4% | 380 | 1.25 | 41.3% | 517.5 | 6/6 | 0.83 | 0.98 | 0.04 | 4 | 55.5% | 0.33 | 0.54 | 78.7% | 73.6% | 62.9% | 65.6%/48.5% | 9.2 (interpolated) | pass | 0.271 (unverified) | 0.33 |
| 319 | `cfg_45da` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=34, direction=both, hold=session, stop=1.5, adx_filter=off | 271/726/746 | 1743 | 61.7% | 10.1% | 0.83 | -18.9% | 534 | 1.13 | 55.6% | 890.5 | 5/5 | 1.00 | 1.12 | -0.29 | 4 | 19.2% | 0.69 | 0.36 | 52.1% | 47.8% | 55.0% | 60.2%/44.2% | 4.9 (interpolated) | pass | 0.152 (unverified) | 0.85 |
| 320 | `cfg_17a1` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=off | 726/0/0 | 726 | 107.6% | 15.7% | 1.04 | -17.6% | 138 | 1.37 | 58.1% | 366.2 | 6/6 | 1.00 | 1.09 | -0.05 | 5 | 54.0% | 0.39 | 0.54 | 103.8% | 92.5% | 114.9% | 92.5%/72.1% | 14.7 (interpolated) | pass | 0.299 (unverified) | 0.74 |
| 321 | `cfg_6274` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=20 | 93/266/487 | 846 | 31.0% | 5.6% | 0.86 | -8.7% | 380 | 1.19 | 20.1% | 429.0 | 7/7 | 1.00 | 1.04 | -0.19 | 5 | 17.1% | 0.41 | 0.48 | 26.3% | 22.8% | 37.3% | 28.8%/19.4% | 5.4 (interpolated) | pass | 0.156 (unverified) | 1.17 |
| 322 | `cfg_184d` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=both, hold=session, stop=none, adx_filter=off | 1025/1207/0 | 2232 | 125.7% | 17.7% | 1.04 | -14.3% | 324 | 1.14 | 100.4% | 1142.5 | 6/6 | 1.00 | 1.00 | 0.04 | 5 | 46.1% | 0.63 | 0.24 | 105.3% | 96.9% | 125.7% | 106.5%/65.2% | 5.8 (interpolated) | pass | 0.299 (unverified) | 0.08 |
| 323 | `cfg_e5e1` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=34, direction=long, hold=overnight, stop=none, adx_filter=off | 413/0/0 | 413 | 103.5% | 15.3% | 1.02 | -13.5% | 140 | 1.38 | 58.6% | 205.6 | 5/5 | 1.00 | 0.88 | 0.14 | 5 | 34.0% | 0.56 | 0.54 | 102.1% | 99.4% | 101.6% | 97.1%/71.3% | n/a (profitable_beyond_25.0x) | pass | 0.279 (unverified) | 0.79 |
| 324 | `cfg_6d7b` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=20 | 185/251/405 | 841 | 42.3% | 7.3% | 1.11 | -6.9% | 332 | 1.27 | 19.6% | 424.9 | 7/7 | 1.00 | 0.90 | 0.21 | 5 | 20.6% | 0.46 | 0.38 | 37.0% | 34.1% | 38.3% | 36.4%/26.0% | 6.8 (interpolated) | pass | 0.338 (unverified) | 0.47 |
| 325 | `cfg_5174` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=89, direction=both, hold=session, stop=1.5, adx_filter=off | 490/665/1329 | 2484 | 93.5% | 14.1% | 1.13 | -10.2% | 290 | 1.16 | 50.9% | 1268.4 | 6/6 | 1.00 | 0.91 | 0.22 | 4 | 42.6% | 0.55 | 0.28 | 76.0% | 62.7% | 121.5% | 83.7%/68.0% | 4.8 (interpolated) | pass | 0.368 (unverified) | 0.37 |
| 326 | `cfg_5c57` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 405/0/321 | 726 | 138.9% | 19.0% | 1.07 | -15.6% | 262 | 1.38 | 79.9% | 371.0 | 7/7 | 1.00 | 1.01 | 0.06 | 4 | 69.8% | 0.50 | 0.50 | 135.0% | 127.1% | 95.2% | 122.8%/85.0% | 16.9 (interpolated) | pass | 0.320 (unverified) | 0.60 |
| 327 | `cfg_ce91` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 50/423/854 | 1327 | 80.9% | 12.6% | 1.28 | -6.7% | 302 | 1.25 | 31.0% | 680.1 | 5/5 | 1.00 | 1.05 | 0.23 | 5 | 50.2% | 0.38 | 0.31 | 70.7% | 63.4% | 63.7% | 75.0%/60.8% | 7.1 (interpolated) | pass | 0.499 (unverified) | 0.14 |
| 328 | `cfg_a71b` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=30 | 600/0/0 | 600 | 146.8% | 19.8% | 0.99 | -15.0% | 303 | 1.35 | 90.2% | 306.6 | 6/6 | 1.00 | 0.94 | 0.05 | 4 | 71.9% | 0.51 | 0.50 | 137.4% | 128.6% | 128.2% | 121.2%/93.7% | 20.6 (interpolated) | pass | 0.254 (unverified) | 0.72 |
| 329 | `cfg_21bc` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=89, direction=long, hold=overnight, stop=none, adx_filter=off | 489/0/0 | 489 | 80.7% | 12.6% | 0.88 | -14.9% | 134 | 1.32 | 58.9% | 247.1 | 5/5 | 1.00 | 0.89 | -0.01 | 4 | 29.5% | 0.58 | 0.69 | 79.1% | 77.8% | 89.9% | 68.6%/49.5% | 18.3 (interpolated) | pass | 0.182 (unverified) | 0.53 |
| 330 | `cfg_01ed` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=55, direction=both, hold=session, stop=1.5, adx_filter=30 | 370/363/755 | 1488 | 64.8% | 10.5% | 1.08 | -12.8% | 670 | 1.20 | 32.5% | 758.7 | 5/5 | 1.00 | 0.65 | 0.43 | 4 | 27.9% | 0.57 | 0.33 | 54.4% | 48.0% | 59.1% | 57.0%/47.3% | 5.8 (interpolated) | pass | 0.318 (unverified) | 0.21 |
| 331 | `cfg_7b1c` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=off | 333/0/466 | 799 | 165.2% | 21.6% | 1.16 | -16.6% | 174 | 1.35 | 77.6% | 402.8 | 6/6 | 1.00 | 0.87 | 0.29 | 5 | 99.1% | 0.40 | 0.38 | 150.4% | 143.5% | 111.8% | 136.4%/95.3% | 16.7 (interpolated) | pass | 0.394 (unverified) | 0.80 |
| 332 | `cfg_c4f2` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=none, adx_filter=30 | 261/0/0 | 261 | 99.9% | 14.9% | 1.09 | -11.9% | 118 | 1.56 | 51.7% | 131.6 | 5/5 | 1.00 | 1.13 | -0.05 | 5 | 41.5% | 0.49 | 0.57 | 99.1% | 98.2% | 98.2% | 89.2%/70.9% | n/a (profitable_beyond_25.0x) | pass | 0.330 (unverified) | 0.77 |
| 333 | `cfg_76b5` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=377, direction=long, hold=overnight, stop=3.0, adx_filter=off | 88/0/36 | 124 | 96.5% | 14.5% | 1.07 | -14.5% | 174 | 1.89 | 60.8% | 64.4 | 6/6 | 1.00 | 0.96 | 0.12 | 3 | 29.0% | 0.69 | 0.73 | 95.8% | 93.9% | 88.8% | 87.0%/63.5% | n/a (profitable_beyond_25.0x) | pass | 0.323 (unverified) | 0.74 |
| 334 | `cfg_de7e` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=55, direction=long, hold=session, stop=3.0, adx_filter=30 | 312/299/169 | 780 | 39.8% | 6.9% | 0.97 | -6.7% | 223 | 1.24 | 24.7% | 394.1 | 6/6 | 1.00 | 0.78 | 0.18 | 4 | 21.1% | 0.47 | 0.42 | 33.7% | 31.0% | 45.9% | 36.1%/27.8% | 7.2 (interpolated) | pass | 0.232 (unverified) | 0.21 |
| 335 | `cfg_2d74` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=377, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 272/0/86 | 358 | 97.6% | 14.6% | 1.14 | -10.1% | 255 | 1.67 | 46.8% | 180.9 | 5/5 | 1.00 | 1.10 | 0.04 | 5 | 32.6% | 0.55 | 0.63 | 95.5% | 94.3% | 99.6% | 86.9%/66.0% | n/a (profitable_beyond_25.0x) | pass | 0.375 (unverified) | 0.45 |
| 336 | `cfg_b651` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=89, direction=long, hold=session, stop=3.0, adx_filter=off | 1107/541/306 | 1954 | 73.9% | 11.7% | 1.06 | -9.6% | 156 | 1.17 | 46.4% | 985.2 | 7/7 | 1.00 | 0.97 | 0.09 | 5 | 40.3% | 0.46 | 0.30 | 67.3% | 54.8% | 49.2% | 67.4%/48.6% | 5.2 (interpolated) | pass | 0.309 (unverified) | 0.04 |
| 337 | `cfg_e355` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=89, direction=long, hold=overnight, stop=none, adx_filter=off | 293/0/0 | 293 | 94.4% | 14.2% | 1.01 | -13.7% | 136 | 1.43 | 59.5% | 149.0 | 6/6 | 1.00 | 0.93 | 0.08 | 4 | 33.9% | 0.62 | 0.72 | 93.1% | 91.0% | 107.9% | 80.1%/62.1% | n/a (profitable_beyond_25.0x) | pass | 0.270 (unverified) | 0.87 |
| 338 | `cfg_d12c` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=55, direction=both, hold=session, stop=none, adx_filter=off | 1266/1203/0 | 2469 | 158.2% | 20.9% | 1.23 | -17.8% | 299 | 1.16 | 103.3% | 1253.8 | 5/5 | 1.00 | 0.98 | 0.25 | 4 | 59.1% | 0.63 | 0.24 | 133.1% | 113.9% | 127.7% | 147.5%/111.3% | 6.3 (interpolated) | pass | 0.453 (unverified) | 0.45 |
| 339 | `cfg_e5d3` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=long, hold=overnight, stop=3.0, adx_filter=off | 198/0/191 | 389 | 93.4% | 14.1% | 1.04 | -14.0% | 378 | 1.49 | 48.5% | 195.4 | 7/7 | 1.00 | 1.07 | -0.03 | 4 | 38.9% | 0.44 | 0.53 | 92.2% | 91.0% | 113.8% | 80.1%/62.6% | 23.1 (interpolated) | pass | 0.295 (unverified) | 1.09 |
| 340 | `cfg_24d4` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 240/0/349 | 589 | 81.3% | 12.7% | 1.03 | -11.5% | 340 | 1.46 | 42.0% | 295.9 | 6/6 | 1.00 | 0.99 | 0.04 | 5 | 36.5% | 0.43 | 0.57 | 78.7% | 68.7% | 82.8% | 68.6%/51.0% | 14.9 (interpolated) | pass | 0.287 (unverified) | 0.84 |
| 341 | `cfg_780c` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=off | 558/0/851 | 1409 | 146.0% | 19.7% | 1.08 | -18.2% | 449 | 1.30 | 76.8% | 700.5 | 6/6 | 1.00 | 1.02 | 0.06 | 3 | 76.4% | 0.48 | 0.43 | 111.4% | 108.2% | 225.1% | 115.1%/82.8% | 9.0 (interpolated) | pass | 0.329 (unverified) | 0.93 |
| 342 | `cfg_2f51` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=34, direction=both, hold=session, stop=1.5, adx_filter=off | 632/871/873 | 2376 | 113.6% | 16.4% | 1.15 | -9.9% | 350 | 1.14 | 69.4% | 1219.1 | 5/5 | 1.00 | 0.99 | 0.17 | 5 | 55.3% | 0.51 | 0.31 | 94.6% | 73.4% | 95.9% | 108.5%/83.4% | 5.4 (interpolated) | pass | 0.387 (unverified) | 0.57 |
| 343 | `cfg_cd4f` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=off | 1857/0/782 | 2639 | 172.3% | 22.2% | 1.09 | -26.6% | 293 | 1.26 | 92.3% | 1312.4 | 5/5 | 1.00 | 0.94 | 0.16 | 4 | 54.8% | 0.68 | 0.40 | 139.6% | 117.1% | 143.2% | 141.4%/103.0% | 5.8 (interpolated) | pass | 0.339 (unverified) | 0.60 |
| 344 | `cfg_e9bd` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=34, direction=both, hold=session, stop=none, adx_filter=off | 788/1229/0 | 2017 | 125.2% | 17.6% | 1.06 | -17.2% | 319 | 1.15 | 101.9% | 1035.5 | 5/5 | 1.00 | 0.78 | 0.28 | 4 | 46.3% | 0.63 | 0.23 | 104.8% | 94.4% | 106.1% | 116.2%/82.1% | 6.5 (interpolated) | pass | 0.309 (unverified) | 0.56 |
| 345 | `cfg_6c7d` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=session, stop=none, adx_filter=off | 813/1214/0 | 2027 | 141.3% | 19.3% | 1.12 | -17.0% | 362 | 1.16 | 100.2% | 1039.6 | 6/6 | 1.00 | 0.89 | 0.23 | 5 | 48.1% | 0.66 | 0.24 | 131.3% | 109.2% | 137.3% | 129.1%/91.1% | 7.1 (interpolated) | pass | 0.358 (unverified) | 0.26 |
| 346 | `cfg_2ea5` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 247/0/380 | 627 | 120.8% | 17.2% | 1.06 | -14.0% | 573 | 1.39 | 71.1% | 313.1 | 7/7 | 1.00 | 0.94 | 0.11 | 5 | 61.9% | 0.49 | 0.48 | 119.8% | 117.8% | 105.3% | 103.7%/74.0% | 18.0 (interpolated) | pass | 0.305 (unverified) | 0.70 |
| 347 | `cfg_9b33` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=both, hold=overnight, stop=3.0, adx_filter=20 | 575/0/137 | 712 | 137.6% | 18.9% | 1.04 | -21.5% | 486 | 1.35 | 88.1% | 353.8 | 8/8 | 1.00 | 0.87 | 0.17 | 4 | 57.0% | 0.59 | 0.46 | 133.5% | 108.7% | 114.2% | 112.1%/81.4% | 16.8 (interpolated) | pass | 0.297 (unverified) | 0.63 |
| 348 | `cfg_298a` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=89, direction=both, hold=session, stop=3.0, adx_filter=off | 401/850/294 | 1545 | 95.5% | 14.4% | 1.05 | -12.0% | 326 | 1.16 | 69.1% | 789.9 | 7/7 | 1.00 | 0.87 | 0.18 | 4 | 45.8% | 0.52 | 0.27 | 82.4% | 76.6% | 36.1% | 84.1%/63.0% | 6.8 (interpolated) | pass | 0.300 (unverified) | 0.30 |
| 349 | `cfg_3e30` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=89, direction=long, hold=overnight, stop=none, adx_filter=30 | 565/0/0 | 565 | 61.4% | 10.1% | 0.93 | -9.9% | 178 | 1.31 | 36.2% | 282.7 | 5/5 | 1.00 | 0.95 | -0.03 | 5 | 27.5% | 0.49 | 0.53 | 58.6% | 53.1% | 60.7% | 54.8%/41.5% | 13.0 (interpolated) | pass | 0.211 (unverified) | 0.52 |
| 350 | `cfg_7871` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 665/0/367 | 1032 | 136.1% | 18.8% | 1.11 | -19.9% | 575 | 1.34 | 76.4% | 510.5 | 6/6 | 1.00 | 1.02 | 0.09 | 4 | 57.8% | 0.58 | 0.48 | 129.7% | 117.3% | 77.6% | 113.4%/81.3% | 11.9 (interpolated) | pass | 0.349 (unverified) | 0.73 |
| 351 | `cfg_b400` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=20 | 236/301/540 | 1077 | 38.7% | 6.8% | 0.90 | -7.2% | 323 | 1.19 | 23.5% | 541.0 | 7/7 | 1.00 | 1.09 | -0.19 | 4 | 16.0% | 0.55 | 0.48 | 34.4% | 30.4% | 56.6% | 34.9%/24.4% | 5.5 (interpolated) | pass | 0.181 (unverified) | 0.81 |
| 352 | `cfg_5bad` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=144, direction=both, hold=overnight, stop=3.0, adx_filter=30 | 716/0/284 | 1000 | 116.8% | 16.8% | 1.01 | -14.8% | 298 | 1.26 | 69.2% | 508.4 | 7/7 | 1.00 | 0.96 | 0.05 | 3 | 41.4% | 0.50 | 0.51 | 113.6% | 112.5% | 115.1% | 105.5%/82.2% | 12.2 (interpolated) | pass | 0.266 (unverified) | 0.68 |
| 353 | `cfg_c366` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=89, direction=both, hold=session, stop=1.5, adx_filter=off | 543/646/530 | 1719 | 100.3% | 14.9% | 1.22 | -14.3% | 465 | 1.21 | 50.7% | 882.8 | 5/5 | 1.00 | 1.01 | 0.21 | 4 | 44.4% | 0.56 | 0.26 | 86.7% | 74.3% | 54.6% | 88.3%/67.9% | 6.1 (interpolated) | pass | 0.444 (unverified) | 0.36 |
| 354 | `cfg_7ebb` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=20 | 46/237/437 | 720 | 36.4% | 6.4% | 1.00 | -8.0% | 407 | 1.27 | 17.4% | 365.1 | 7/7 | 1.00 | 0.87 | 0.12 | 5 | 17.8% | 0.44 | 0.45 | 30.2% | 26.3% | 39.4% | 34.1%/23.3% | 6.9 (interpolated) | pass | 0.243 (unverified) | 0.77 |
| 355 | `cfg_7672` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=34, direction=long, hold=session, stop=3.0, adx_filter=off | 611/622/180 | 1413 | 75.2% | 11.9% | 1.04 | -9.6% | 195 | 1.18 | 51.3% | 716.4 | 6/6 | 1.00 | 1.01 | 0.03 | 5 | 45.1% | 0.40 | 0.36 | 69.7% | 60.4% | 61.1% | 67.5%/48.8% | 6.8 (interpolated) | pass | 0.290 (unverified) | 0.73 |
| 356 | `cfg_257d` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=55, direction=long, hold=session, stop=3.0, adx_filter=30 | 186/264/209 | 659 | 37.8% | 6.6% | 0.96 | -6.8% | 187 | 1.24 | 23.0% | 334.6 | 7/7 | 1.00 | 1.01 | -0.04 | 5 | 27.0% | 0.29 | 0.44 | 34.4% | 28.9% | 47.0% | 33.5%/25.3% | 8.0 (interpolated) | pass | 0.231 (unverified) | 0.25 |
| 357 | `cfg_cac8` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=both, hold=overnight, stop=3.0, adx_filter=30 | 314/0/381 | 695 | 140.0% | 19.1% | 1.12 | -13.7% | 233 | 1.34 | 66.1% | 357.4 | 6/6 | 1.00 | 1.06 | 0.07 | 4 | 71.7% | 0.49 | 0.45 | 124.6% | 123.3% | 90.4% | 118.6%/91.6% | 17.5 (interpolated) | pass | 0.360 (unverified) | 0.43 |
| 358 | `cfg_11e4` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=34, direction=both, hold=overnight, stop=1.5, adx_filter=off | 366/0/461 | 827 | 146.9% | 19.8% | 1.07 | -17.7% | 503 | 1.37 | 79.2% | 412.7 | 5/5 | 1.00 | 1.04 | 0.03 | 4 | 64.1% | 0.56 | 0.41 | 137.0% | 132.1% | 109.5% | 126.9%/95.2% | 16.2 (interpolated) | pass | 0.319 (unverified) | 0.87 |
| 359 | `cfg_d5b3` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 74/0/234 | 308 | 52.5% | 8.8% | 0.96 | -10.9% | 527 | 1.57 | 29.2% | 156.1 | 6/6 | 1.00 | 1.08 | -0.12 | 4 | 26.9% | 0.45 | 0.70 | 51.5% | 50.4% | 40.7% | 46.3%/31.7% | 20.5 (interpolated) | pass | 0.231 (unverified) | 0.87 |
| 360 | `cfg_9d56` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=55, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 409/0/158 | 567 | 59.9% | 9.8% | 1.10 | -7.7% | 167 | 1.33 | 25.5% | 286.4 | 6/6 | 1.00 | 0.93 | 0.16 | 5 | 44.0% | 0.24 | 0.39 | 55.7% | 54.8% | 55.4% | 53.8%/43.9% | 12.7 (interpolated) | pass | 0.339 (unverified) | 0.72 |
| 361 | `cfg_0d08` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=off | 63/221/413 | 697 | 45.4% | 7.8% | 1.16 | -7.6% | 320 | 1.35 | 16.6% | 354.3 | 6/6 | 1.00 | 0.87 | 0.29 | 4 | 23.0% | 0.49 | 0.41 | 38.9% | 36.9% | 44.7% | 39.4%/30.1% | 8.0 (interpolated) | pass | 0.385 (unverified) | 0.30 |
| 362 | `cfg_370b` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=30 | 494/0/264 | 758 | 134.1% | 18.6% | 1.04 | -16.6% | 488 | 1.35 | 76.9% | 384.0 | 7/7 | 1.00 | 0.95 | 0.08 | 4 | 61.9% | 0.54 | 0.54 | 129.9% | 126.0% | 122.4% | 114.0%/89.8% | 15.5 (interpolated) | pass | 0.293 (unverified) | 0.76 |
| 363 | `cfg_5c69` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=144, direction=long, hold=session, stop=3.0, adx_filter=20 | 459/452/300 | 1211 | 63.6% | 10.4% | 1.11 | -7.5% | 328 | 1.22 | 35.9% | 610.1 | 8/8 | 1.00 | 0.94 | 0.16 | 5 | 36.1% | 0.43 | 0.34 | 56.6% | 51.4% | 48.2% | 55.5%/42.4% | 6.6 (interpolated) | pass | 0.340 (unverified) | 0.75 |
| 364 | `cfg_b4d5` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=34, direction=both, hold=session, stop=1.5, adx_filter=off | 493/801/773 | 2067 | 67.2% | 10.8% | 0.86 | -15.2% | 719 | 1.12 | 62.5% | 1047.8 | 5/5 | 1.00 | 1.13 | -0.27 | 4 | 17.5% | 0.74 | 0.31 | 52.7% | 44.9% | 79.1% | 62.2%/48.6% | 4.2 (interpolated) | pass | 0.168 (unverified) | 0.83 |
| 365 | `cfg_efe5` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=34, direction=long, hold=session, stop=3.0, adx_filter=off | 183/536/214 | 933 | 62.7% | 10.2% | 0.99 | -9.4% | 371 | 1.21 | 41.9% | 472.9 | 6/6 | 1.00 | 0.80 | 0.20 | 5 | 35.6% | 0.43 | 0.34 | 57.9% | 51.6% | 23.6% | 52.8%/37.0% | 7.9 (interpolated) | pass | 0.253 (unverified) | 0.43 |
| 366 | `cfg_3f8a` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=89, direction=long, hold=session, stop=none, adx_filter=30 | 290/430/0 | 720 | 50.9% | 8.6% | 1.02 | -5.9% | 280 | 1.28 | 32.1% | 361.1 | 6/6 | 1.00 | 0.97 | 0.05 | 5 | 22.6% | 0.56 | 0.37 | 48.0% | 41.2% | 58.0% | 47.9%/36.1% | 8.9 (interpolated) | pass | 0.281 (unverified) | 0.32 |
| 367 | `cfg_24b1` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=off | 393/0/314 | 707 | 169.6% | 22.0% | 1.07 | -13.8% | 183 | 1.41 | 87.0% | 358.6 | 6/6 | 1.00 | 1.04 | 0.03 | 4 | 61.2% | 0.46 | 0.51 | 163.8% | 151.5% | 135.0% | 140.9%/104.5% | 18.9 (interpolated) | pass | 0.319 (unverified) | 0.95 |
| 368 | `cfg_4af9` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=30 | 268/0/308 | 576 | 146.8% | 19.8% | 1.13 | -13.6% | 488 | 1.47 | 71.4% | 289.4 | 7/7 | 1.00 | 1.04 | 0.09 | 4 | 51.9% | 0.65 | 0.41 | 145.8% | 144.5% | 99.4% | 122.0%/96.6% | 22.1 (interpolated) | pass | 0.368 (unverified) | 0.57 |
| 369 | `cfg_bffb` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=off | 334/0/421 | 755 | 117.7% | 16.8% | 0.94 | -18.1% | 491 | 1.32 | 80.9% | 375.0 | 6/6 | 1.00 | 1.00 | -0.05 | 4 | 54.8% | 0.53 | 0.47 | 112.2% | 105.6% | 123.0% | 107.6%/74.4% | 14.6 (interpolated) | pass | 0.225 (unverified) | 0.88 |
| 370 | `cfg_06c8` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=144, direction=long, hold=session, stop=none, adx_filter=off | 834/677/0 | 1511 | 79.1% | 12.4% | 1.05 | -12.8% | 366 | 1.19 | 58.5% | 763.7 | 6/6 | 1.00 | 0.93 | 0.13 | 5 | 35.5% | 0.55 | 0.31 | 70.8% | 58.8% | 79.2% | 69.0%/52.9% | 6.4 (interpolated) | pass | 0.304 (unverified) | 0.32 |
| 371 | `cfg_98c7` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=34, direction=both, hold=session, stop=1.5, adx_filter=off | 923/912/849 | 2684 | 100.2% | 14.9% | 1.03 | -8.9% | 271 | 1.12 | 73.2% | 1374.1 | 4/4 | 1.00 | 1.03 | 0.00 | 5 | 45.8% | 0.54 | 0.33 | 76.5% | 61.6% | 94.4% | 92.2%/67.3% | 4.4 (interpolated) | pass | 0.283 (unverified) | 0.34 |
| 372 | `cfg_1a3d` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=89, direction=long, hold=overnight, stop=none, adx_filter=30 | 460/0/0 | 460 | 72.9% | 11.6% | 1.00 | -8.7% | 160 | 1.35 | 38.7% | 233.2 | 6/6 | 1.00 | 1.00 | 0.01 | 5 | 32.2% | 0.50 | 0.49 | 73.9% | 71.7% | 72.4% | 65.5%/50.9% | 18.0 (interpolated) | pass | 0.266 (unverified) | 0.62 |
| 373 | `cfg_f132` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=off | 341/0/322 | 663 | 152.3% | 20.4% | 1.02 | -20.3% | 481 | 1.36 | 86.3% | 335.8 | 6/6 | 1.00 | 1.00 | 0.02 | 5 | 86.6% | 0.43 | 0.53 | 144.1% | 139.4% | 145.1% | 121.5%/91.4% | 19.6 (interpolated) | pass | 0.277 (unverified) | 0.62 |
| 374 | `cfg_4a11` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=377, direction=long, hold=session, stop=1.5, adx_filter=off | 29/156/125 | 310 | 36.0% | 6.3% | 1.19 | -4.5% | 202 | 1.49 | 11.9% | 154.8 | 5/5 | 1.00 | 1.05 | 0.13 | 4 | 23.3% | 0.30 | 0.40 | 35.1% | 34.2% | 29.7% | 30.7%/23.3% | 15.0 (interpolated) | pass | 0.407 (unverified) | 0.45 |
| 375 | `cfg_b4fb` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=session, stop=3.0, adx_filter=20 | 262/596/457 | 1315 | 77.0% | 12.1% | 1.05 | -11.6% | 339 | 1.19 | 45.9% | 673.9 | 8/8 | 1.00 | 1.06 | -0.01 | 4 | 36.0% | 0.53 | 0.29 | 64.6% | 56.1% | 50.8% | 74.4%/52.1% | 7.1 (interpolated) | pass | 0.300 (unverified) | 0.53 |
| 376 | `cfg_c45b` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 415/0/409 | 824 | 124.5% | 17.6% | 1.04 | -14.9% | 173 | 1.41 | 64.7% | 426.2 | 4/4 | 1.00 | 1.00 | 0.04 | 4 | 46.1% | 0.45 | 0.54 | 120.5% | 109.9% | 113.9% | 112.0%/75.3% | 14.5 (interpolated) | pass | 0.294 (unverified) | 0.35 |
| 377 | `cfg_54d2` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=off | 820/0/891 | 1711 | 148.8% | 20.0% | 1.05 | -20.7% | 483 | 1.27 | 83.7% | 842.2 | 6/6 | 1.00 | 0.98 | 0.08 | 4 | 67.7% | 0.54 | 0.38 | 125.0% | 108.6% | 130.0% | 125.8%/86.4% | 8.4 (interpolated) | pass | 0.307 (unverified) | 0.53 |
| 378 | `cfg_724e` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=20 | 97/228/397 | 722 | 29.5% | 5.3% | 0.86 | -8.0% | 337 | 1.22 | 17.5% | 364.6 | 7/7 | 1.00 | 1.09 | -0.23 | 5 | 19.1% | 0.32 | 0.54 | 24.9% | 21.7% | 30.4% | 25.6%/19.4% | 5.9 (interpolated) | pass | 0.155 (unverified) | 0.80 |
| 379 | `cfg_dc80` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=144, direction=both, hold=session, stop=none, adx_filter=30 | 656/855/0 | 1511 | 100.5% | 14.9% | 1.10 | -15.0% | 758 | 1.19 | 63.5% | 773.3 | 6/6 | 1.00 | 0.92 | 0.18 | 3 | 31.1% | 0.69 | 0.26 | 91.2% | 80.2% | 110.5% | 104.1%/79.5% | 7.2 (interpolated) | pass | 0.342 (unverified) | 0.31 |
| 380 | `cfg_a6c5` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=89, direction=both, hold=session, stop=3.0, adx_filter=30 | 192/632/459 | 1283 | 89.0% | 13.6% | 1.14 | -7.6% | 286 | 1.21 | 45.2% | 652.8 | 6/6 | 1.00 | 0.88 | 0.25 | 5 | 46.6% | 0.48 | 0.27 | 75.8% | 64.5% | 77.1% | 77.6%/53.4% | 7.2 (interpolated) | pass | 0.369 (unverified) | 0.04 |
| 381 | `cfg_20d6` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=off | 247/0/340 | 587 | 120.8% | 17.2% | 0.93 | -12.8% | 343 | 1.38 | 78.1% | 296.2 | 6/6 | 1.00 | 0.96 | -0.04 | 5 | 57.2% | 0.53 | 0.57 | 120.1% | 112.4% | 136.7% | 108.3%/79.2% | 19.8 (interpolated) | pass | 0.211 (unverified) | 1.08 |
| 382 | `cfg_7c38` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=34, direction=long, hold=session, stop=1.5, adx_filter=off | 71/364/334 | 769 | 56.0% | 9.3% | 1.15 | -9.8% | 372 | 1.29 | 26.3% | 392.8 | 5/5 | 1.00 | 0.90 | 0.25 | 5 | 33.7% | 0.40 | 0.34 | 49.5% | 47.5% | 19.7% | 48.7%/34.1% | 8.6 (interpolated) | pass | 0.378 (unverified) | 0.66 |
| 383 | `cfg_e484` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=377, direction=long, hold=session, stop=1.5, adx_filter=30 | 22/163/234 | 419 | 27.0% | 4.9% | 1.00 | -4.1% | 523 | 1.38 | 11.5% | 209.5 | 5/5 | 1.00 | 0.93 | 0.07 | 4 | 15.3% | 0.38 | 0.57 | 24.8% | 23.3% | 29.5% | 24.3%/18.3% | 9.3 (interpolated) | pass | 0.233 (unverified) | 0.59 |
| 384 | `cfg_b12d` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=34, direction=long, hold=session, stop=1.5, adx_filter=off | 77/398/423 | 898 | 65.4% | 10.6% | 1.13 | -9.7% | 410 | 1.26 | 29.8% | 457.1 | 5/5 | 1.00 | 0.82 | 0.31 | 5 | 39.8% | 0.39 | 0.36 | 59.9% | 56.5% | 34.6% | 57.1%/39.8% | 8.7 (interpolated) | pass | 0.355 (unverified) | 0.42 |
| 385 | `cfg_3c74` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=off | 1289/0/0 | 1289 | 102.8% | 15.2% | 0.79 | -27.9% | 456 | 1.19 | 100.8% | 652.0 | 6/6 | 1.00 | 0.86 | -0.08 | 4 | 57.7% | 0.44 | 0.68 | 82.8% | 80.2% | 109.3% | 85.2%/58.6% | 7.9 (interpolated) | pass | 0.143 (unverified) | 0.63 |
| 386 | `cfg_e970` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 162/0/385 | 547 | 113.6% | 16.4% | 1.06 | -16.5% | 626 | 1.61 | 57.0% | 273.3 | 5/5 | 1.00 | 0.94 | 0.12 | 4 | 38.0% | 0.67 | 0.55 | 111.2% | 108.2% | 105.7% | 100.3%/74.7% | 19.0 (interpolated) | pass | 0.310 (unverified) | 0.22 |
| 387 | `cfg_dbdf` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=long, hold=session, stop=3.0, adx_filter=20 | 278/421/284 | 983 | 50.5% | 8.5% | 0.99 | -9.6% | 415 | 1.21 | 32.0% | 496.5 | 8/8 | 1.00 | 0.87 | 0.12 | 5 | 22.8% | 0.55 | 0.38 | 46.2% | 37.3% | 30.1% | 45.3%/33.8% | 6.5 (interpolated) | pass | 0.246 (unverified) | 0.90 |
| 388 | `cfg_8399` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=377, direction=long, hold=overnight, stop=3.0, adx_filter=off | 210/0/131 | 341 | 76.7% | 12.1% | 0.96 | -14.2% | 447 | 1.44 | 51.1% | 171.1 | 6/6 | 1.00 | 0.97 | -0.01 | 3 | 24.0% | 0.61 | 0.78 | 75.1% | 73.3% | 114.6% | 64.8%/47.6% | 22.9 (interpolated) | pass | 0.234 (unverified) | 0.82 |
| 389 | `cfg_ad3e` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=377, direction=both, hold=overnight, stop=none, adx_filter=off | 1023/0/0 | 1023 | 157.9% | 20.9% | 1.00 | -17.1% | 185 | 1.31 | 100.6% | 521.9 | 5/5 | 1.00 | 0.91 | 0.09 | 5 | 93.4% | 0.41 | 0.54 | 150.0% | 141.0% | 134.1% | 137.8%/91.1% | 13.8 (interpolated) | pass | 0.264 (unverified) | 0.51 |
| 390 | `cfg_e9b9` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=144, direction=both, hold=overnight, stop=none, adx_filter=30 | 896/0/0 | 896 | 121.2% | 17.2% | 0.99 | -15.6% | 451 | 1.26 | 79.9% | 451.3 | 6/6 | 1.00 | 0.96 | 0.03 | 3 | 59.3% | 0.51 | 0.50 | 112.1% | 108.3% | 117.7% | 104.0%/77.2% | 13.0 (interpolated) | pass | 0.256 (unverified) | 0.61 |
| 391 | `cfg_42c4` | timeframe=15min, ma_type=SMA, fast_length=21, slow_length=34, direction=both, hold=session, stop=1.5, adx_filter=off | 221/690/770 | 1681 | 72.6% | 11.6% | 0.96 | -15.4% | 339 | 1.14 | 53.6% | 858.2 | 4/4 | 1.00 | 0.54 | 0.42 | 5 | 42.9% | 0.41 | 0.45 | 61.8% | 48.7% | 42.1% | 66.7%/42.9% | 5.6 (interpolated) | pass | 0.228 (unverified) | 0.25 |
| 392 | `cfg_a1af` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=34, direction=long, hold=session, stop=3.0, adx_filter=30 | 320/211/219 | 750 | 38.8% | 6.8% | 1.00 | -9.8% | 180 | 1.24 | 20.5% | 380.3 | 5/5 | 1.00 | 0.90 | 0.10 | 5 | 26.1% | 0.30 | 0.41 | 33.5% | 30.9% | 45.6% | 34.4%/25.8% | 7.0 (interpolated) | pass | 0.259 (unverified) | 0.42 |
| 393 | `cfg_183c` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 153/0/415 | 568 | 123.0% | 17.4% | 1.09 | -13.5% | 309 | 1.53 | 57.9% | 292.3 | 5/5 | 1.00 | 0.96 | 0.12 | 4 | 64.4% | 0.48 | 0.58 | 114.1% | 103.8% | 122.5% | 105.4%/77.4% | 19.6 (interpolated) | pass | 0.329 (unverified) | 0.56 |
| 394 | `cfg_d019` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=30 | 43/270/427 | 740 | 61.1% | 10.0% | 1.40 | -7.1% | 336 | 1.41 | 19.7% | 369.3 | 5/5 | 1.00 | 1.18 | 0.22 | 4 | 19.1% | 0.69 | 0.26 | 58.3% | 53.3% | 56.9% | 52.7%/41.5% | 10.0 (interpolated) | pass | 0.619 (unverified) | 0.28 |
| 395 | `cfg_3ec1` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=long, hold=session, stop=none, adx_filter=off | 686/687/0 | 1373 | 74.2% | 11.7% | 1.01 | -9.6% | 295 | 1.18 | 58.3% | 692.7 | 6/6 | 1.00 | 0.93 | 0.08 | 5 | 39.1% | 0.47 | 0.31 | 63.1% | 56.2% | 70.6% | 60.8%/39.8% | 6.4 (interpolated) | pass | 0.273 (unverified) | 0.31 |
| 396 | `cfg_f1c0` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=off | 1309/0/856 | 2165 | 160.9% | 21.2% | 1.06 | -21.7% | 295 | 1.24 | 89.3% | 1086.8 | 6/6 | 1.00 | 0.90 | 0.17 | 3 | 66.3% | 0.59 | 0.44 | 139.5% | 123.5% | 175.7% | 135.0%/98.0% | 7.0 (interpolated) | pass | 0.315 (unverified) | 0.47 |
| 397 | `cfg_34d4` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 36/0/79 | 115 | 66.8% | 10.8% | 0.97 | -10.1% | 191 | 1.99 | 41.7% | 58.2 | 5/5 | 1.00 | 0.91 | 0.06 | 4 | 20.9% | 0.63 | 0.79 | 66.5% | 65.1% | 82.5% | 60.8%/43.7% | n/a (profitable_beyond_25.0x) | pass | 0.248 (unverified) | 0.42 |
| 398 | `cfg_822d` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=off | 1454/0/0 | 1454 | 155.2% | 20.6% | 1.02 | -29.4% | 291 | 1.28 | 101.0% | 723.2 | 6/6 | 1.00 | 1.03 | -0.01 | 4 | 69.4% | 0.55 | 0.43 | 131.1% | 122.5% | 162.8% | 131.8%/92.3% | 9.2 (interpolated) | pass | 0.283 (unverified) | 0.65 |
| 399 | `cfg_4f28` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 124/0/329 | 453 | 70.3% | 11.2% | 1.05 | -11.6% | 434 | 1.50 | 32.8% | 227.2 | 5/5 | 1.00 | 0.99 | 0.06 | 4 | 30.9% | 0.44 | 0.47 | 66.4% | 64.0% | 77.8% | 63.5%/48.3% | 16.8 (interpolated) | pass | 0.301 (unverified) | 0.50 |
| 400 | `cfg_f2e0` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=off | 62/0/168 | 230 | 118.1% | 16.9% | 0.95 | -10.8% | 195 | 1.73 | 65.5% | 118.1 | 5/5 | 1.00 | 0.82 | 0.13 | 5 | 42.4% | 0.54 | 0.62 | 117.5% | 115.7% | 156.7% | 105.4%/78.2% | n/a (profitable_beyond_25.0x) | pass | 0.228 (unverified) | 0.17 |
| 401 | `cfg_7304` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=34, direction=both, hold=session, stop=3.0, adx_filter=off | 1453/1128/289 | 2870 | 94.3% | 14.2% | 0.90 | -19.1% | 353 | 1.09 | 95.6% | 1466.2 | 5/5 | 1.00 | 0.98 | -0.09 | 4 | 39.5% | 0.42 | 0.34 | 85.4% | 61.4% | 96.9% | 97.8%/71.0% | 4.4 (interpolated) | pass | 0.196 (unverified) | 0.49 |
| 402 | `cfg_f996` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 319/394/351 | 1064 | 41.3% | 7.2% | 0.83 | -17.9% | 912 | 1.17 | 31.4% | 531.3 | 5/5 | 1.00 | 0.79 | 0.04 | 3 | -3.7% | 1.09 | 0.41 | 35.4% | 31.8% | 21.6% | 39.1%/29.7% | 5.9 (interpolated) | pass | 0.149 (unverified) | 0.54 |
| 403 | `cfg_0866` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 96/0/174 | 270 | 60.8% | 10.0% | 0.91 | -12.1% | 581 | 1.48 | 35.9% | 136.5 | 5/5 | 1.00 | 0.96 | -0.05 | 4 | 22.2% | 0.54 | 0.61 | 59.1% | 58.0% | 54.1% | 49.7%/40.1% | n/a (profitable_beyond_25.0x) | pass | 0.201 (unverified) | 0.98 |
| 404 | `cfg_8cc6` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=55, direction=both, hold=overnight, stop=3.0, adx_filter=off | 581/0/173 | 754 | 138.5% | 19.0% | 0.96 | -18.7% | 456 | 1.30 | 98.3% | 375.1 | 7/7 | 1.00 | 0.94 | 0.01 | 4 | 61.0% | 0.56 | 0.46 | 138.1% | 134.5% | 172.6% | 122.7%/89.4% | 17.1 (interpolated) | pass | 0.233 (unverified) | 0.75 |
| 405 | `cfg_9ba2` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=89, direction=both, hold=session, stop=1.5, adx_filter=off | 102/471/481 | 1054 | 46.9% | 8.0% | 0.85 | -13.0% | 825 | 1.18 | 35.9% | 528.9 | 6/6 | 1.00 | 0.95 | -0.10 | 4 | 9.0% | 0.81 | 0.35 | 44.0% | 40.6% | 32.7% | 43.1%/32.8% | 6.2 (interpolated) | pass | 0.165 (unverified) | 0.85 |
| 406 | `cfg_d55f` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=55, direction=both, hold=session, stop=3.0, adx_filter=20 | 687/853/224 | 1764 | 101.2% | 15.0% | 1.11 | -20.3% | 784 | 1.18 | 70.0% | 901.9 | 7/7 | 1.00 | 0.95 | 0.16 | 3 | 19.6% | 0.81 | 0.23 | 83.4% | 78.8% | 33.9% | 93.6%/65.8% | 6.6 (interpolated) | pass | 0.346 (unverified) | 0.28 |
| 407 | `cfg_6fbe` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=89, direction=long, hold=session, stop=3.0, adx_filter=off | 564/515/344 | 1423 | 59.7% | 9.8% | 0.95 | -11.4% | 404 | 1.16 | 41.6% | 720.4 | 7/7 | 1.00 | 0.82 | 0.13 | 5 | 35.1% | 0.35 | 0.39 | 51.4% | 45.8% | 21.5% | 53.3%/39.6% | 5.4 (interpolated) | pass | 0.224 (unverified) | 0.27 |
| 408 | `cfg_b848` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=377, direction=long, hold=session, stop=1.5, adx_filter=off | 32/138/116 | 286 | 30.4% | 5.4% | 1.07 | -4.8% | 235 | 1.47 | 10.6% | 142.8 | 5/5 | 1.00 | 0.97 | 0.11 | 4 | 16.8% | 0.45 | 0.45 | 29.3% | 28.5% | 25.5% | 25.8%/17.6% | 14.9 (interpolated) | pass | 0.307 (unverified) | 0.00 |
| 409 | `cfg_93fc` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 228/0/630 | 858 | 87.7% | 13.4% | 1.03 | -8.8% | 272 | 1.32 | 41.5% | 437.0 | 5/5 | 1.00 | 1.10 | -0.07 | 4 | 47.4% | 0.46 | 0.50 | 77.3% | 72.7% | 66.9% | 74.8%/58.5% | 11.0 (interpolated) | pass | 0.282 (unverified) | 0.33 |
| 410 | `cfg_51de` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=233, direction=both, hold=session, stop=3.0, adx_filter=30 | 133/520/357 | 1010 | 62.4% | 10.2% | 1.03 | -11.6% | 256 | 1.21 | 37.7% | 512.1 | 6/6 | 1.00 | 1.05 | -0.01 | 5 | 29.0% | 0.54 | 0.32 | 59.9% | 51.4% | 51.6% | 55.6%/41.1% | 7.7 (interpolated) | pass | 0.282 (unverified) | 0.13 |
| 411 | `cfg_bc67` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=377, direction=long, hold=session, stop=1.5, adx_filter=30 | 63/161/226 | 450 | 26.0% | 4.7% | 0.96 | -4.6% | 363 | 1.34 | 11.6% | 226.0 | 5/5 | 1.00 | 0.95 | 0.01 | 4 | 16.2% | 0.38 | 0.58 | 24.6% | 23.4% | 31.6% | 24.3%/18.8% | 8.5 (interpolated) | pass | 0.210 (unverified) | 0.30 |
| 412 | `cfg_031e` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=20 | 106/438/869 | 1413 | 67.0% | 10.8% | 1.08 | -12.2% | 345 | 1.21 | 33.2% | 718.4 | 7/7 | 0.86 | 1.04 | 0.04 | 4 | 39.5% | 0.41 | 0.32 | 59.1% | 48.6% | 72.5% | 59.3%/45.9% | 5.9 (interpolated) | pass | 0.321 (unverified) | 0.62 |
| 413 | `cfg_f1a7` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 133/0/294 | 427 | 142.8% | 19.4% | 1.07 | -9.6% | 216 | 1.53 | 68.6% | 219.6 | 7/7 | 1.00 | 0.77 | 0.30 | 5 | 73.5% | 0.49 | 0.52 | 140.5% | 138.8% | 113.1% | 119.4%/96.3% | n/a (profitable_beyond_25.0x) | pass | 0.313 (unverified) | 0.68 |
| 414 | `cfg_6af4` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=55, direction=both, hold=session, stop=1.5, adx_filter=20 | 283/580/549 | 1412 | 49.7% | 8.4% | 0.82 | -21.1% | 1019 | 1.15 | 44.8% | 717.4 | 7/7 | 1.00 | 0.95 | -0.13 | 4 | -3.5% | 1.07 | 0.36 | 44.2% | 34.7% | 47.7% | 54.8%/37.0% | 5.3 (interpolated) | pass | 0.145 (unverified) | 0.34 |
| 415 | `cfg_8d9f` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=both, hold=session, stop=3.0, adx_filter=20 | 364/822/254 | 1440 | 97.9% | 14.6% | 1.08 | -19.7% | 746 | 1.20 | 65.3% | 730.9 | 8/8 | 1.00 | 0.90 | 0.19 | 3 | 20.2% | 0.79 | 0.23 | 82.6% | 78.6% | 52.8% | 94.4%/65.4% | 7.0 (interpolated) | pass | 0.329 (unverified) | 0.24 |
| 416 | `cfg_708a` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=55, direction=both, hold=session, stop=3.0, adx_filter=off | 410/921/331 | 1662 | 106.3% | 15.6% | 1.10 | -14.9% | 394 | 1.16 | 74.6% | 852.2 | 7/7 | 1.00 | 1.02 | 0.08 | 4 | 38.2% | 0.64 | 0.24 | 89.7% | 80.0% | 53.3% | 94.6%/65.4% | 7.0 (interpolated) | pass | 0.338 (unverified) | 0.49 |
| 417 | `cfg_2fb7` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=89, direction=long, hold=session, stop=none, adx_filter=30 | 354/410/0 | 764 | 43.3% | 7.5% | 0.90 | -6.1% | 279 | 1.23 | 31.5% | 383.2 | 6/6 | 1.00 | 0.99 | -0.08 | 5 | 18.2% | 0.58 | 0.42 | 38.0% | 35.0% | 48.8% | 37.8%/27.8% | 7.4 (interpolated) | pass | 0.196 (unverified) | 0.34 |
| 418 | `cfg_d933` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 34/0/75 | 109 | 59.1% | 9.7% | 0.92 | -8.6% | 184 | 1.99 | 39.8% | 56.2 | 6/6 | 1.00 | 0.94 | -0.02 | 3 | 26.3% | 0.49 | 0.86 | 58.4% | 57.7% | 70.1% | 54.7%/36.8% | n/a (profitable_beyond_25.0x) | pass | 0.209 (unverified) | 0.50 |
| 419 | `cfg_b56f` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=20 | 578/375/587 | 1540 | 37.6% | 6.6% | 0.80 | -9.2% | 255 | 1.14 | 30.2% | 775.8 | 6/6 | 1.00 | 0.98 | -0.19 | 5 | 22.2% | 0.35 | 0.49 | 33.7% | 24.4% | 48.1% | 35.1%/24.3% | 4.0 (interpolated) | pass | 0.129 (unverified) | 0.23 |
| 420 | `cfg_f396` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=144, direction=long, hold=session, stop=3.0, adx_filter=off | 445/490/344 | 1279 | 68.7% | 11.0% | 1.10 | -9.5% | 248 | 1.21 | 38.1% | 647.0 | 7/7 | 1.00 | 0.88 | 0.23 | 5 | 44.9% | 0.35 | 0.37 | 63.1% | 55.0% | 39.7% | 64.2%/48.0% | 6.7 (interpolated) | pass | 0.342 (unverified) | 0.45 |
| 421 | `cfg_10f3` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 974/0/605 | 1579 | 107.5% | 15.7% | 0.91 | -24.3% | 608 | 1.27 | 78.8% | 788.4 | 6/6 | 1.00 | 0.90 | 0.00 | 3 | 46.6% | 0.57 | 0.49 | 95.2% | 84.0% | 126.1% | 92.0%/60.3% | 7.3 (interpolated) | pass | 0.199 (unverified) | 0.60 |
| 422 | `cfg_002c` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 271/0/594 | 865 | 102.2% | 15.1% | 0.90 | -13.3% | 276 | 1.34 | 60.0% | 440.1 | 7/7 | 1.00 | 0.90 | 0.00 | 4 | 52.0% | 0.35 | 0.49 | 90.7% | 85.5% | 117.9% | 82.7%/66.0% | 11.6 (interpolated) | pass | 0.189 (unverified) | 0.70 |
| 423 | `cfg_8fc3` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=89, direction=both, hold=overnight, stop=3.0, adx_filter=off | 447/0/140 | 587 | 135.8% | 18.7% | 0.93 | -12.8% | 167 | 1.32 | 97.6% | 296.2 | 7/7 | 1.00 | 0.84 | 0.08 | 5 | 83.5% | 0.39 | 0.55 | 132.3% | 131.5% | 121.8% | 120.8%/82.7% | 21.8 (interpolated) | pass | 0.212 (unverified) | 0.68 |
| 424 | `cfg_698f` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=55, direction=both, hold=session, stop=1.5, adx_filter=20 | 196/570/583 | 1349 | 64.0% | 10.4% | 0.96 | -17.9% | 694 | 1.18 | 44.3% | 687.3 | 7/7 | 1.00 | 0.74 | 0.22 | 4 | 14.2% | 0.78 | 0.30 | 58.6% | 53.5% | 57.1% | 65.1%/46.7% | 6.3 (interpolated) | pass | 0.228 (unverified) | 0.35 |
| 425 | `cfg_79da` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 97/309/314 | 720 | 46.7% | 8.0% | 1.02 | -10.9% | 625 | 1.26 | 24.2% | 364.0 | 6/6 | 1.00 | 0.82 | 0.21 | 3 | 10.5% | 0.78 | 0.34 | 42.9% | 37.7% | 20.7% | 40.7%/31.5% | 8.2 (interpolated) | pass | 0.276 (unverified) | -0.28 |
| 426 | `cfg_403c` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=34, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 508/0/58 | 566 | 80.4% | 12.5% | 1.00 | -10.7% | 336 | 1.31 | 48.0% | 285.1 | 7/7 | 1.00 | 0.95 | 0.05 | 4 | 23.4% | 0.66 | 0.55 | 79.4% | 77.3% | 73.6% | 73.9%/54.4% | 16.2 (interpolated) | pass | 0.261 (unverified) | 0.95 |
| 427 | `cfg_3bfb` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=20 | 42/241/441 | 724 | 42.2% | 7.3% | 1.11 | -6.8% | 407 | 1.30 | 17.8% | 365.8 | 7/7 | 1.00 | 0.86 | 0.25 | 4 | 18.0% | 0.50 | 0.42 | 39.7% | 34.4% | 34.1% | 37.8%/29.5% | 7.9 (interpolated) | pass | 0.334 (unverified) | 0.69 |
| 428 | `cfg_0170` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 140/0/346 | 486 | 75.9% | 12.0% | 1.06 | -10.7% | 383 | 1.46 | 32.9% | 246.5 | 7/7 | 1.00 | 1.06 | 0.00 | 4 | 22.7% | 0.60 | 0.58 | 69.6% | 61.7% | 36.1% | 61.8%/47.3% | 16.2 (interpolated) | pass | 0.308 (unverified) | 0.90 |
| 429 | `cfg_3a41` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=long, hold=overnight, stop=none, adx_filter=20 | 421/0/0 | 421 | 90.7% | 13.8% | 0.97 | -16.7% | 198 | 1.32 | 54.8% | 214.0 | 6/6 | 1.00 | 0.94 | 0.03 | 4 | 21.8% | 0.73 | 0.56 | 89.0% | 87.3% | 93.9% | 79.4%/61.8% | 22.8 (interpolated) | pass | 0.242 (unverified) | 0.71 |
| 430 | `cfg_9907` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=30 | 627/0/244 | 871 | 115.7% | 16.6% | 0.95 | -16.1% | 483 | 1.31 | 76.1% | 436.5 | 7/7 | 1.00 | 1.01 | -0.05 | 4 | 52.2% | 0.55 | 0.50 | 112.2% | 106.5% | 97.5% | 100.0%/71.7% | 12.4 (interpolated) | pass | 0.232 (unverified) | 0.62 |
| 431 | `cfg_d344` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=34, direction=long, hold=session, stop=none, adx_filter=off | 933/683/0 | 1616 | 62.3% | 10.2% | 0.86 | -8.4% | 253 | 1.13 | 59.8% | 815.6 | 4/4 | 1.00 | 0.96 | -0.10 | 5 | 39.4% | 0.37 | 0.40 | 55.5% | 47.7% | 57.9% | 62.4%/42.8% | 5.2 (interpolated) | pass | 0.171 (unverified) | 0.46 |
| 432 | `cfg_ba1f` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=off | 415/413/704 | 1532 | 55.5% | 9.2% | 1.00 | -9.8% | 239 | 1.18 | 32.0% | 772.4 | 6/6 | 1.00 | 1.07 | -0.07 | 5 | 36.3% | 0.32 | 0.36 | 45.8% | 35.7% | 45.5% | 44.3%/30.7% | 4.9 (interpolated) | pass | 0.254 (unverified) | 0.29 |
| 433 | `cfg_ee55` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=55, direction=both, hold=session, stop=1.5, adx_filter=20 | 415/598/544 | 1557 | 70.1% | 11.2% | 1.00 | -22.0% | 999 | 1.18 | 47.5% | 794.9 | 6/6 | 1.00 | 0.81 | 0.19 | 3 | 8.1% | 0.88 | 0.30 | 62.7% | 49.7% | 37.8% | 68.2%/48.5% | 5.7 (interpolated) | pass | 0.264 (unverified) | 0.30 |
| 434 | `cfg_4dc9` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=55, direction=both, hold=overnight, stop=3.0, adx_filter=off | 961/0/164 | 1125 | 133.6% | 18.5% | 0.93 | -27.1% | 484 | 1.23 | 100.8% | 561.6 | 7/7 | 1.00 | 0.89 | 0.03 | 4 | 69.3% | 0.48 | 0.45 | 127.5% | 120.4% | 118.0% | 123.0%/88.2% | 11.5 (interpolated) | pass | 0.219 (unverified) | 0.69 |
| 435 | `cfg_fc95` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=233, direction=both, hold=session, stop=none, adx_filter=off | 1732/1172/0 | 2904 | 103.8% | 15.3% | 0.94 | -14.1% | 448 | 1.12 | 101.0% | 1466.1 | 5/5 | 1.00 | 0.97 | -0.03 | 4 | 26.5% | 0.74 | 0.24 | 78.5% | 70.1% | 110.6% | 108.4%/73.5% | 4.5 (interpolated) | pass | 0.223 (unverified) | 0.34 |
| 436 | `cfg_f7f7` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 638/0/362 | 1000 | 65.0% | 10.5% | 0.85 | -14.0% | 434 | 1.27 | 45.4% | 499.6 | 6/6 | 1.00 | 0.94 | -0.09 | 4 | 12.1% | 0.72 | 0.57 | 60.4% | 54.8% | 80.8% | 60.5%/44.1% | 8.5 (interpolated) | pass | 0.165 (unverified) | 0.95 |
| 437 | `cfg_4663` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=off | 773/0/326 | 1099 | 154.8% | 20.6% | 1.05 | -13.0% | 169 | 1.29 | 94.5% | 555.9 | 5/5 | 1.00 | 1.09 | -0.04 | 5 | 91.6% | 0.41 | 0.52 | 145.3% | 138.4% | 135.6% | 126.1%/94.9% | 12.8 (interpolated) | pass | 0.301 (unverified) | 0.65 |
| 438 | `cfg_2b66` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=30 | 703/0/0 | 703 | 122.1% | 17.3% | 0.95 | -16.4% | 449 | 1.31 | 86.5% | 351.3 | 6/6 | 1.00 | 0.95 | 0.00 | 4 | 58.7% | 0.52 | 0.50 | 116.8% | 115.8% | 120.9% | 110.8%/80.4% | 16.6 (interpolated) | pass | 0.228 (unverified) | 0.70 |
| 439 | `cfg_0c7e` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=55, direction=long, hold=session, stop=1.5, adx_filter=off | 56/346/342 | 744 | 57.3% | 9.5% | 1.19 | -9.2% | 410 | 1.30 | 25.5% | 379.1 | 6/6 | 1.00 | 0.79 | 0.39 | 5 | 34.1% | 0.41 | 0.33 | 53.3% | 47.5% | 32.1% | 51.1%/35.5% | 9.3 (interpolated) | pass | 0.410 (unverified) | 0.59 |
| 440 | `cfg_7014` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=55, direction=both, hold=session, stop=1.5, adx_filter=20 | 84/493/513 | 1090 | 63.0% | 10.3% | 1.00 | -14.9% | 551 | 1.21 | 37.9% | 551.0 | 7/7 | 1.00 | 0.78 | 0.22 | 4 | 16.0% | 0.75 | 0.30 | 57.8% | 53.1% | 51.6% | 58.6%/47.1% | 7.1 (interpolated) | pass | 0.262 (unverified) | 0.37 |
| 441 | `cfg_16a4` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=off | 622/0/504 | 1126 | 115.3% | 16.6% | 0.89 | -24.2% | 466 | 1.24 | 87.4% | 566.7 | 6/6 | 1.00 | 0.85 | 0.04 | 4 | 54.4% | 0.53 | 0.48 | 102.6% | 97.0% | 87.0% | 104.8%/67.4% | 10.0 (interpolated) | pass | 0.196 (unverified) | 0.61 |
| 442 | `cfg_16b9` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=55, direction=both, hold=overnight, stop=none, adx_filter=off | 1125/0/0 | 1125 | 141.1% | 19.3% | 0.96 | -24.3% | 294 | 1.23 | 103.0% | 565.3 | 6/6 | 1.00 | 0.86 | 0.10 | 4 | 47.7% | 0.47 | 0.47 | 128.8% | 123.9% | 121.0% | 121.3%/85.2% | 11.1 (interpolated) | pass | 0.238 (unverified) | 0.64 |
| 443 | `cfg_cb46` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=89, direction=both, hold=session, stop=1.5, adx_filter=off | 1516/787/1323 | 3626 | 99.0% | 14.8% | 1.08 | -24.6% | 780 | 1.14 | 64.3% | 1830.8 | 6/6 | 1.00 | 0.93 | 0.16 | 3 | 28.7% | 0.71 | 0.26 | 70.4% | 55.8% | 142.0% | 89.7%/60.1% | 3.6 (interpolated) | pass | 0.329 (unverified) | -0.06 |
| 444 | `cfg_b5d8` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=55, direction=both, hold=overnight, stop=none, adx_filter=off | 754/0/0 | 754 | 146.7% | 19.8% | 0.98 | -14.0% | 342 | 1.29 | 101.8% | 377.8 | 6/6 | 1.00 | 0.87 | 0.11 | 4 | 74.3% | 0.49 | 0.48 | 139.8% | 134.7% | 158.9% | 127.3%/94.4% | 17.4 (interpolated) | pass | 0.252 (unverified) | 0.65 |
| 445 | `cfg_e211` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 202/0/411 | 613 | 61.7% | 10.1% | 0.92 | -11.3% | 404 | 1.33 | 37.8% | 305.0 | 5/5 | 1.00 | 0.76 | 0.16 | 4 | 24.9% | 0.53 | 0.63 | 59.8% | 57.7% | 74.7% | 59.7%/40.4% | 12.5 (interpolated) | pass | 0.203 (unverified) | 0.95 |
| 446 | `cfg_d4e9` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 51/0/163 | 214 | 58.3% | 9.6% | 1.02 | -8.3% | 241 | 1.85 | 29.0% | 106.7 | 5/5 | 1.00 | 1.08 | -0.06 | 3 | 20.8% | 0.56 | 0.68 | 57.4% | 56.6% | 57.6% | 53.7%/40.1% | n/a (profitable_beyond_25.0x) | pass | 0.273 (unverified) | 0.83 |
| 447 | `cfg_3bc0` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=30 | 329/0/307 | 636 | 128.0% | 17.9% | 1.04 | -20.0% | 609 | 1.40 | 70.9% | 321.2 | 7/7 | 1.00 | 0.94 | 0.10 | 4 | 42.9% | 0.67 | 0.45 | 122.9% | 119.8% | 135.4% | 104.9%/73.2% | 17.6 (interpolated) | pass | 0.293 (unverified) | 0.65 |
| 448 | `cfg_a8a7` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=20 | 111/324/590 | 1025 | 47.0% | 8.0% | 1.04 | -10.0% | 208 | 1.22 | 24.1% | 519.0 | 7/7 | 1.00 | 0.82 | 0.22 | 5 | 26.4% | 0.39 | 0.39 | 40.5% | 34.3% | 28.8% | 41.9%/32.6% | 5.8 (interpolated) | pass | 0.284 (unverified) | 0.37 |
| 449 | `cfg_127e` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=34, direction=both, hold=overnight, stop=1.5, adx_filter=off | 493/0/538 | 1031 | 140.3% | 19.2% | 1.04 | -24.1% | 491 | 1.28 | 83.6% | 515.0 | 5/5 | 1.00 | 0.98 | 0.06 | 4 | 71.3% | 0.49 | 0.46 | 133.9% | 127.9% | 67.0% | 124.6%/85.5% | 12.4 (interpolated) | pass | 0.293 (unverified) | 1.04 |
| 450 | `cfg_7cb6` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=off | 24/195/364 | 583 | 36.4% | 6.4% | 1.07 | -8.8% | 230 | 1.36 | 14.3% | 292.3 | 6/6 | 1.00 | 0.84 | 0.24 | 4 | 20.3% | 0.44 | 0.43 | 33.1% | 29.8% | 22.4% | 31.3%/25.0% | 8.6 (interpolated) | pass | 0.311 (unverified) | 0.58 |
| 451 | `cfg_ae1c` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=off | 327/0/642 | 969 | 107.2% | 15.7% | 0.90 | -19.0% | 245 | 1.34 | 65.0% | 486.0 | 6/6 | 1.00 | 0.91 | -0.01 | 4 | 56.1% | 0.48 | 0.43 | 98.7% | 89.5% | 147.1% | 99.5%/72.7% | 11.4 (interpolated) | pass | 0.194 (unverified) | 0.54 |
| 452 | `cfg_d495` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=off | 760/0/694 | 1454 | 111.3% | 16.2% | 0.89 | -26.7% | 482 | 1.26 | 79.9% | 727.8 | 6/6 | 1.00 | 0.85 | 0.04 | 5 | 51.1% | 0.54 | 0.51 | 106.5% | 92.3% | 152.6% | 103.5%/71.7% | 7.6 (interpolated) | pass | 0.191 (unverified) | 0.83 |
| 453 | `cfg_4ed6` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 364/0/202 | 566 | 82.9% | 12.8% | 1.07 | -9.7% | 295 | 1.35 | 43.2% | 288.0 | 6/6 | 1.00 | 0.98 | 0.09 | 5 | 28.7% | 0.58 | 0.52 | 79.8% | 75.5% | 56.0% | 75.1%/58.0% | 15.8 (interpolated) | pass | 0.312 (unverified) | 0.92 |
| 454 | `cfg_f1ed` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 76/0/255 | 331 | 53.6% | 9.0% | 0.97 | -12.4% | 605 | 1.53 | 30.9% | 166.5 | 5/5 | 1.00 | 1.05 | -0.08 | 4 | 29.1% | 0.43 | 0.69 | 51.6% | 49.6% | 39.9% | 49.1%/34.8% | 18.2 (interpolated) | pass | 0.241 (unverified) | 0.68 |
| 455 | `cfg_3c1f` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=34, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 395/0/183 | 578 | 50.4% | 8.5% | 0.95 | -8.9% | 339 | 1.28 | 22.8% | 292.9 | 6/6 | 1.00 | 0.91 | 0.04 | 5 | 36.1% | 0.25 | 0.45 | 49.7% | 45.3% | 52.6% | 45.9%/37.4% | 11.2 (interpolated) | pass | 0.227 (unverified) | 0.50 |
| 456 | `cfg_628d` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 381/0/719 | 1100 | 74.0% | 11.7% | 1.02 | -13.7% | 365 | 1.24 | 36.1% | 560.1 | 6/6 | 0.83 | 0.84 | 0.18 | 4 | 47.4% | 0.36 | 0.44 | 67.5% | 60.8% | 46.3% | 65.6%/51.7% | 8.0 (interpolated) | pass | 0.276 (unverified) | 0.39 |
| 457 | `cfg_1f0d` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=30 | 24/154/229 | 407 | 28.9% | 5.2% | 1.15 | -4.4% | 237 | 1.44 | 11.1% | 204.0 | 5/5 | 1.00 | 0.99 | 0.16 | 5 | 18.3% | 0.37 | 0.44 | 27.2% | 25.5% | 20.5% | 25.3%/20.8% | 9.9 (interpolated) | pass | 0.369 (unverified) | 0.18 |
| 458 | `cfg_c49e` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=off | 336/354/667 | 1357 | 48.3% | 8.2% | 0.97 | -7.3% | 185 | 1.19 | 27.6% | 680.8 | 5/5 | 1.00 | 0.96 | 0.01 | 5 | 19.8% | 0.59 | 0.38 | 41.9% | 32.0% | 79.2% | 45.6%/34.1% | 4.9 (interpolated) | pass | 0.238 (unverified) | 0.68 |
| 459 | `cfg_7a55` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 349/496/446 | 1291 | 60.8% | 10.0% | 1.01 | -10.6% | 381 | 1.20 | 39.1% | 649.1 | 5/5 | 1.00 | 0.87 | 0.14 | 4 | 13.8% | 0.77 | 0.35 | 57.2% | 50.5% | 41.4% | 59.5%/41.7% | 6.4 (interpolated) | pass | 0.266 (unverified) | 0.48 |
| 460 | `cfg_678c` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 254/0/154 | 408 | 89.6% | 13.7% | 1.04 | -10.9% | 141 | 1.48 | 53.3% | 205.5 | 5/5 | 1.00 | 1.05 | -0.02 | 4 | 19.6% | 0.73 | 0.73 | 85.1% | 81.7% | 103.0% | 79.1%/58.8% | 22.2 (interpolated) | pass | 0.291 (unverified) | 0.94 |
| 461 | `cfg_5cac` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 111/0/330 | 441 | 117.9% | 16.9% | 1.15 | -12.2% | 326 | 1.79 | 51.1% | 222.8 | 5/5 | 1.00 | 0.99 | 0.16 | 5 | 48.4% | 0.59 | 0.46 | 116.9% | 111.1% | 74.7% | 103.7%/77.4% | 24.7 (interpolated) | pass | 0.383 (unverified) | 0.59 |
| 462 | `cfg_dddb` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 379/0/347 | 726 | 70.8% | 11.3% | 0.87 | -17.0% | 338 | 1.34 | 46.4% | 364.5 | 6/6 | 1.00 | 0.91 | -0.03 | 5 | 36.7% | 0.40 | 0.64 | 65.1% | 63.6% | 107.1% | 59.5%/41.1% | 10.9 (interpolated) | pass | 0.184 (unverified) | 0.78 |
| 463 | `cfg_92bb` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=144, direction=both, hold=session, stop=none, adx_filter=30 | 498/891/0 | 1389 | 78.0% | 12.2% | 0.91 | -15.8% | 758 | 1.16 | 64.6% | 705.3 | 6/6 | 1.00 | 0.94 | -0.03 | 3 | 23.9% | 0.69 | 0.29 | 69.8% | 62.0% | 111.3% | 87.0%/59.9% | 6.9 (interpolated) | pass | 0.205 (unverified) | 0.26 |
| 464 | `cfg_1f1a` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=89, direction=both, hold=overnight, stop=none, adx_filter=off | 898/0/0 | 898 | 197.1% | 24.4% | 1.15 | -14.8% | 299 | 1.33 | 102.3% | 460.4 | 6/6 | 1.00 | 1.01 | 0.14 | 5 | 73.7% | 0.42 | 0.48 | 187.8% | 178.8% | 153.6% | 160.1%/122.6% | 17.2 (interpolated) | pass | 0.385 (unverified) | 0.77 |
| 465 | `cfg_fe6a` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 360/0/438 | 798 | 107.0% | 15.7% | 1.17 | -14.0% | 114 | 1.37 | 47.0% | 401.6 | 6/6 | 1.00 | 0.76 | 0.41 | 5 | 55.1% | 0.40 | 0.45 | 98.9% | 92.7% | 84.4% | 99.1%/79.6% | 13.9 (interpolated) | pass | 0.402 (unverified) | 0.64 |
| 466 | `cfg_dee8` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=34, direction=long, hold=session, stop=3.0, adx_filter=30 | 319/210/202 | 731 | 42.7% | 7.4% | 1.05 | -8.0% | 353 | 1.26 | 20.7% | 370.9 | 6/6 | 1.00 | 0.88 | 0.17 | 5 | 27.0% | 0.31 | 0.40 | 39.8% | 35.5% | 46.2% | 37.9%/28.0% | 7.9 (interpolated) | pass | 0.295 (unverified) | 0.19 |
| 467 | `cfg_ba82` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 910/0/799 | 1709 | 108.8% | 15.9% | 0.91 | -20.3% | 491 | 1.21 | 74.7% | 857.6 | 7/7 | 0.86 | 0.95 | -0.04 | 4 | 32.0% | 0.54 | 0.50 | 103.1% | 84.9% | 108.0% | 101.0%/69.7% | 7.0 (interpolated) | pass | 0.199 (unverified) | 0.47 |
| 468 | `cfg_5c6a` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 536/0/312 | 848 | 131.0% | 18.2% | 1.03 | -17.3% | 423 | 1.35 | 82.2% | 427.9 | 6/6 | 1.00 | 1.06 | -0.03 | 4 | 61.9% | 0.53 | 0.52 | 125.3% | 104.3% | 95.5% | 104.7%/79.5% | 13.5 (interpolated) | pass | 0.286 (unverified) | 0.46 |
| 469 | `cfg_acf1` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=89, direction=long, hold=session, stop=3.0, adx_filter=off | 183/474/167 | 824 | 56.5% | 9.4% | 1.01 | -7.8% | 280 | 1.22 | 37.2% | 415.1 | 7/7 | 1.00 | 0.80 | 0.21 | 5 | 41.0% | 0.25 | 0.40 | 49.3% | 47.0% | 21.2% | 46.4%/30.8% | 8.5 (interpolated) | pass | 0.266 (unverified) | 0.51 |
| 470 | `cfg_91a2` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 298/0/228 | 526 | 69.2% | 11.1% | 0.92 | -10.7% | 202 | 1.45 | 43.1% | 267.4 | 5/5 | 1.00 | 0.93 | -0.01 | 4 | 14.6% | 0.76 | 0.86 | 66.9% | 64.8% | 78.2% | 60.3%/42.8% | 14.3 (interpolated) | pass | 0.208 (unverified) | 0.69 |
| 471 | `cfg_767b` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 192/0/532 | 724 | 110.2% | 16.0% | 0.96 | -13.0% | 473 | 1.45 | 56.4% | 362.2 | 7/7 | 1.00 | 0.90 | 0.06 | 4 | 55.6% | 0.50 | 0.49 | 108.4% | 97.3% | 71.2% | 93.6%/69.1% | 14.7 (interpolated) | pass | 0.230 (unverified) | 0.87 |
| 472 | `cfg_34fb` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=30 | 17/154/236 | 407 | 25.4% | 4.6% | 1.00 | -5.6% | 301 | 1.38 | 10.9% | 203.1 | 5/5 | 1.00 | 0.85 | 0.15 | 4 | 15.0% | 0.41 | 0.51 | 23.4% | 21.7% | 24.9% | 22.5%/16.1% | 8.9 (interpolated) | pass | 0.240 (unverified) | 0.67 |
| 473 | `cfg_01ab` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=144, direction=long, hold=overnight, stop=none, adx_filter=20 | 908/0/0 | 908 | 80.6% | 12.6% | 0.92 | -12.4% | 148 | 1.25 | 53.5% | 461.2 | 6/6 | 1.00 | 0.91 | 0.02 | 4 | 30.6% | 0.57 | 0.55 | 76.9% | 70.6% | 87.0% | 72.6%/55.2% | 10.4 (interpolated) | pass | 0.210 (unverified) | 0.82 |
| 474 | `cfg_422c` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 116/487/976 | 1579 | 82.5% | 12.8% | 1.21 | -11.5% | 288 | 1.23 | 36.2% | 802.0 | 6/6 | 1.00 | 1.03 | 0.18 | 4 | 41.0% | 0.50 | 0.32 | 69.5% | 59.6% | 69.1% | 78.3%/62.1% | 6.2 (interpolated) | pass | 0.438 (unverified) | 0.51 |
| 475 | `cfg_0875` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=377, direction=both, hold=session, stop=3.0, adx_filter=off | 823/560/377 | 1760 | 72.4% | 11.5% | 1.03 | -12.0% | 459 | 1.17 | 46.1% | 888.2 | 5/5 | 1.00 | 0.96 | 0.08 | 4 | 24.9% | 0.66 | 0.31 | 61.5% | 55.3% | 48.0% | 67.8%/52.0% | 5.3 (interpolated) | pass | 0.289 (unverified) | 0.17 |
| 476 | `cfg_db8b` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=377, direction=long, hold=session, stop=1.5, adx_filter=30 | 23/153/223 | 399 | 23.8% | 4.4% | 0.91 | -4.8% | 363 | 1.35 | 10.8% | 200.3 | 5/5 | 1.00 | 0.96 | -0.05 | 4 | 15.3% | 0.36 | 0.58 | 22.4% | 20.6% | 29.2% | 22.2%/16.3% | 8.5 (interpolated) | pass | 0.183 (unverified) | 0.44 |
| 477 | `cfg_0549` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=144, direction=both, hold=overnight, stop=3.0, adx_filter=20 | 603/0/394 | 997 | 106.6% | 15.6% | 0.86 | -24.0% | 570 | 1.23 | 83.8% | 496.6 | 8/8 | 1.00 | 1.00 | -0.14 | 4 | 34.4% | 0.46 | 0.54 | 100.7% | 86.6% | 103.3% | 89.4%/63.7% | 10.7 (interpolated) | pass | 0.171 (unverified) | 0.94 |
| 478 | `cfg_3553` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=34, direction=both, hold=session, stop=1.5, adx_filter=20 | 80/510/542 | 1132 | 59.4% | 9.8% | 0.96 | -11.2% | 643 | 1.19 | 38.8% | 573.3 | 6/6 | 1.00 | 0.78 | 0.18 | 4 | 21.2% | 0.64 | 0.32 | 55.8% | 52.5% | 36.3% | 58.4%/45.6% | 6.6 (interpolated) | pass | 0.228 (unverified) | 0.36 |
| 479 | `cfg_a846` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 106/0/175 | 281 | 99.3% | 14.8% | 1.13 | -12.4% | 115 | 1.60 | 44.7% | 144.3 | 6/6 | 1.00 | 0.94 | 0.20 | 4 | 39.9% | 0.50 | 0.66 | 98.1% | 90.7% | 65.5% | 84.3%/62.0% | n/a (profitable_beyond_25.0x) | pass | 0.372 (unverified) | 0.94 |
| 480 | `cfg_bbc6` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=89, direction=both, hold=session, stop=none, adx_filter=off | 864/1230/0 | 2094 | 128.7% | 18.0% | 1.05 | -13.9% | 254 | 1.14 | 102.1% | 1071.4 | 6/6 | 1.00 | 0.86 | 0.19 | 5 | 55.5% | 0.57 | 0.24 | 112.8% | 97.9% | 62.8% | 118.5%/85.0% | 6.5 (interpolated) | pass | 0.307 (unverified) | 0.18 |
| 481 | `cfg_cf31` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 249/0/433 | 682 | 74.2% | 11.8% | 1.00 | -11.3% | 280 | 1.32 | 41.9% | 346.6 | 6/6 | 1.00 | 0.95 | 0.05 | 5 | 34.6% | 0.47 | 0.60 | 72.9% | 59.7% | 72.9% | 63.2%/48.9% | 12.2 (interpolated) | pass | 0.264 (unverified) | 0.63 |
| 482 | `cfg_689a` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=off | 72/297/585 | 954 | 41.8% | 7.2% | 0.92 | -7.8% | 378 | 1.21 | 22.3% | 479.7 | 5/5 | 1.00 | 0.88 | 0.04 | 5 | 23.6% | 0.43 | 0.44 | 38.7% | 33.4% | 31.1% | 41.3%/30.6% | 6.1 (interpolated) | pass | 0.195 (unverified) | 1.07 |
| 483 | `cfg_e380` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=20 | 22/187/333 | 542 | 29.0% | 5.2% | 0.95 | -8.5% | 267 | 1.30 | 13.8% | 273.7 | 7/7 | 1.00 | 0.96 | -0.01 | 5 | 18.4% | 0.34 | 0.49 | 26.6% | 25.2% | 22.0% | 26.6%/20.6% | 8.2 (interpolated) | pass | 0.213 (unverified) | 0.82 |
| 484 | `cfg_d134` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 255/461/442 | 1158 | 53.6% | 9.0% | 0.95 | -10.5% | 387 | 1.19 | 35.9% | 580.3 | 6/6 | 1.00 | 0.83 | 0.11 | 4 | 9.3% | 0.83 | 0.37 | 48.7% | 43.0% | 44.7% | 48.6%/34.1% | 6.1 (interpolated) | pass | 0.219 (unverified) | 0.34 |
| 485 | `cfg_a916` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 207/0/520 | 727 | 76.2% | 12.0% | 0.77 | -14.6% | 339 | 1.32 | 64.0% | 369.2 | 6/6 | 1.00 | 0.88 | -0.11 | 4 | 28.8% | 0.62 | 0.73 | 71.0% | 68.2% | 107.8% | 63.0%/42.1% | 11.0 (interpolated) | pass | 0.125 (unverified) | 0.76 |
| 486 | `cfg_a0ff` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 281/0/637 | 918 | 94.9% | 14.3% | 1.06 | -10.6% | 387 | 1.31 | 45.8% | 465.6 | 6/6 | 1.00 | 0.96 | 0.10 | 4 | 53.9% | 0.43 | 0.46 | 90.8% | 78.6% | 71.4% | 82.3%/63.2% | 11.3 (interpolated) | pass | 0.303 (unverified) | 0.33 |
| 487 | `cfg_e03a` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=89, direction=both, hold=overnight, stop=3.0, adx_filter=30 | 414/0/429 | 843 | 132.0% | 18.4% | 1.10 | -13.7% | 294 | 1.27 | 61.1% | 435.6 | 6/6 | 1.00 | 0.94 | 0.16 | 4 | 70.5% | 0.47 | 0.44 | 116.6% | 112.3% | 144.0% | 109.7%/86.3% | 13.9 (interpolated) | pass | 0.343 (unverified) | 0.29 |
| 488 | `cfg_1ef7` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=55, direction=both, hold=session, stop=1.5, adx_filter=30 | 281/376/774 | 1431 | 63.6% | 10.4% | 1.06 | -14.5% | 645 | 1.20 | 32.2% | 729.4 | 6/6 | 1.00 | 0.89 | 0.17 | 4 | 26.5% | 0.58 | 0.33 | 53.6% | 46.9% | 57.4% | 55.9%/41.9% | 5.8 (interpolated) | pass | 0.303 (unverified) | 0.05 |
| 489 | `cfg_1286` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=55, direction=both, hold=session, stop=3.0, adx_filter=20 | 546/850/237 | 1633 | 79.6% | 12.4% | 0.95 | -24.6% | 814 | 1.15 | 68.3% | 834.2 | 8/8 | 1.00 | 0.86 | 0.09 | 3 | 8.2% | 0.90 | 0.27 | 69.8% | 63.5% | 39.1% | 77.1%/53.9% | 5.6 (interpolated) | pass | 0.228 (unverified) | 0.29 |
| 490 | `cfg_e1c4` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=20 | 383/351/625 | 1359 | 36.7% | 6.5% | 0.80 | -8.5% | 400 | 1.15 | 28.2% | 685.5 | 6/6 | 1.00 | 0.85 | -0.04 | 5 | 19.7% | 0.41 | 0.54 | 31.3% | 22.7% | 37.6% | 33.1%/23.3% | 4.3 (interpolated) | pass | 0.132 (unverified) | 0.43 |
| 491 | `cfg_c25e` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=89, direction=both, hold=session, stop=none, adx_filter=off | 1051/1224/0 | 2275 | 103.9% | 15.3% | 0.91 | -19.8% | 478 | 1.12 | 102.7% | 1164.3 | 5/5 | 1.00 | 0.99 | -0.08 | 4 | 45.1% | 0.57 | 0.27 | 92.8% | 73.3% | 59.1% | 97.8%/64.6% | 5.3 (interpolated) | pass | 0.204 (unverified) | 0.15 |
| 492 | `cfg_a3d5` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=55, direction=both, hold=overnight, stop=3.0, adx_filter=off | 1182/0/138 | 1320 | 152.6% | 20.4% | 1.02 | -24.3% | 260 | 1.23 | 101.4% | 669.0 | 6/6 | 1.00 | 0.85 | 0.18 | 4 | 79.6% | 0.48 | 0.47 | 142.5% | 119.9% | 129.4% | 133.6%/105.0% | 10.7 (interpolated) | pass | 0.284 (unverified) | 0.64 |
| 493 | `cfg_24d9` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=233, direction=both, hold=session, stop=none, adx_filter=off | 1585/1185/0 | 2770 | 115.7% | 16.6% | 0.98 | -14.7% | 396 | 1.12 | 100.9% | 1409.7 | 6/6 | 1.00 | 1.02 | -0.04 | 5 | 39.0% | 0.66 | 0.24 | 103.2% | 85.2% | 132.7% | 114.6%/81.2% | 5.0 (interpolated) | pass | 0.255 (unverified) | 0.02 |
| 494 | `cfg_1853` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=20 | 282/0/336 | 618 | 103.3% | 15.3% | 0.83 | -22.0% | 494 | 1.29 | 80.5% | 310.3 | 7/7 | 1.00 | 1.01 | -0.18 | 5 | 40.8% | 0.45 | 0.65 | 98.9% | 88.8% | 116.4% | 92.4%/59.2% | 15.5 (interpolated) | pass | 0.155 (unverified) | 0.62 |
| 495 | `cfg_8c1c` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=377, direction=long, hold=overnight, stop=none, adx_filter=20 | 645/0/0 | 645 | 72.4% | 11.5% | 0.86 | -17.4% | 191 | 1.30 | 57.6% | 330.1 | 5/5 | 1.00 | 0.93 | -0.07 | 4 | 7.7% | 0.94 | 0.85 | 69.9% | 68.3% | 85.6% | 62.6%/44.6% | 12.8 (interpolated) | pass | 0.173 (unverified) | 0.85 |
| 496 | `cfg_bfe1` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=144, direction=both, hold=session, stop=none, adx_filter=off | 1957/1144/0 | 3101 | 98.4% | 14.7% | 0.90 | -22.4% | 322 | 1.10 | 101.2% | 1573.3 | 6/6 | 1.00 | 0.93 | -0.02 | 3 | 31.9% | 0.68 | 0.35 | 73.3% | 60.6% | 165.4% | 100.2%/58.1% | 4.4 (interpolated) | pass | 0.200 (unverified) | 0.57 |
| 497 | `cfg_d9f0` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=30 | 801/0/0 | 801 | 119.5% | 17.0% | 0.95 | -19.1% | 484 | 1.31 | 85.8% | 401.8 | 6/6 | 1.00 | 0.95 | 0.00 | 4 | 53.4% | 0.55 | 0.45 | 114.5% | 99.6% | 106.4% | 99.7%/73.4% | 13.2 (interpolated) | pass | 0.231 (unverified) | 0.71 |
| 498 | `cfg_46c6` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 441/0/671 | 1112 | 57.8% | 9.6% | 0.77 | -14.1% | 396 | 1.18 | 43.3% | 568.2 | 5/5 | 1.00 | 0.90 | -0.13 | 4 | 36.6% | 0.37 | 0.75 | 51.5% | 48.0% | 52.8% | 52.1%/37.1% | 7.1 (interpolated) | pass | 0.121 (unverified) | 0.44 |
| 499 | `cfg_0e13` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=20 | 23/214/396 | 633 | 25.2% | 4.6% | 0.82 | -6.2% | 410 | 1.22 | 15.6% | 318.7 | 6/6 | 1.00 | 1.01 | -0.19 | 4 | 13.1% | 0.48 | 0.53 | 22.5% | 20.3% | 29.5% | 23.5%/16.8% | 6.4 (interpolated) | pass | 0.135 (unverified) | 0.48 |
| 500 | `cfg_87cd` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=off | 41/202/368 | 611 | 26.7% | 4.8% | 0.86 | -5.7% | 307 | 1.25 | 14.9% | 307.8 | 6/6 | 1.00 | 0.81 | 0.05 | 5 | 14.9% | 0.43 | 0.58 | 25.0% | 21.9% | 38.8% | 24.7%/16.7% | 6.6 (interpolated) | pass | 0.154 (unverified) | 0.80 |
| 501 | `cfg_b9b4` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=55, direction=both, hold=session, stop=1.5, adx_filter=off | 147/596/605 | 1348 | 82.9% | 12.8% | 1.13 | -11.5% | 447 | 1.21 | 45.0% | 684.6 | 6/6 | 1.00 | 0.98 | 0.15 | 4 | 29.2% | 0.65 | 0.25 | 72.2% | 68.3% | 46.2% | 78.2%/61.0% | 7.1 (interpolated) | pass | 0.369 (unverified) | 0.81 |
| 502 | `cfg_2720` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=20 | 247/339/642 | 1228 | 47.3% | 8.1% | 0.96 | -10.0% | 386 | 1.19 | 26.9% | 620.7 | 7/7 | 0.86 | 0.80 | 0.16 | 5 | 20.7% | 0.51 | 0.47 | 39.5% | 34.2% | 33.6% | 38.3%/30.2% | 5.2 (interpolated) | pass | 0.222 (unverified) | 0.30 |
| 503 | `cfg_6860` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=34, direction=both, hold=session, stop=none, adx_filter=off | 1736/1191/0 | 2927 | 116.0% | 16.7% | 0.98 | -15.4% | 277 | 1.10 | 104.7% | 1507.7 | 4/4 | 1.00 | 0.91 | 0.07 | 4 | 57.7% | 0.32 | 0.33 | 84.2% | 73.5% | 108.6% | 108.2%/66.6% | 4.5 (interpolated) | pass | 0.251 (unverified) | 0.45 |
| 504 | `cfg_e089` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=off | 106/320/626 | 1052 | 39.4% | 6.9% | 0.89 | -7.7% | 193 | 1.18 | 24.1% | 537.3 | 6/6 | 1.00 | 0.82 | 0.07 | 5 | 23.6% | 0.37 | 0.47 | 33.4% | 30.3% | 33.5% | 35.4%/29.1% | 5.2 (interpolated) | pass | 0.178 (unverified) | 0.71 |
| 505 | `cfg_f182` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 219/0/632 | 851 | 98.2% | 14.7% | 0.98 | -12.2% | 236 | 1.34 | 52.1% | 431.2 | 6/6 | 1.00 | 0.83 | 0.15 | 5 | 60.2% | 0.33 | 0.45 | 92.7% | 89.1% | 103.6% | 85.0%/63.0% | 12.2 (interpolated) | pass | 0.243 (unverified) | 0.57 |
| 506 | `cfg_64c5` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=377, direction=both, hold=overnight, stop=none, adx_filter=off | 810/0/0 | 810 | 157.2% | 20.8% | 1.00 | -16.3% | 244 | 1.30 | 99.3% | 411.0 | 5/5 | 1.00 | 0.94 | 0.06 | 5 | 47.1% | 0.57 | 0.60 | 149.7% | 143.2% | 162.1% | 140.2%/101.2% | 16.8 (interpolated) | pass | 0.262 (unverified) | 1.02 |
| 507 | `cfg_bcea` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=off | 211/0/568 | 779 | 105.9% | 15.5% | 0.90 | -20.5% | 473 | 1.41 | 60.5% | 390.8 | 6/6 | 1.00 | 0.88 | 0.02 | 4 | 46.9% | 0.56 | 0.47 | 102.2% | 96.7% | 92.6% | 97.3%/72.4% | 13.3 (interpolated) | pass | 0.197 (unverified) | 0.91 |
| 508 | `cfg_b2d7` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=off | 582/0/245 | 827 | 104.7% | 15.4% | 1.08 | -15.1% | 163 | 1.30 | 55.7% | 414.5 | 5/5 | 1.00 | 1.00 | 0.08 | 5 | 49.0% | 0.43 | 0.48 | 99.0% | 96.1% | 81.6% | 91.5%/68.3% | 13.1 (interpolated) | pass | 0.323 (unverified) | 0.81 |
| 509 | `cfg_8b28` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=20 | 38/299/581 | 918 | 51.4% | 8.7% | 1.09 | -9.4% | 322 | 1.27 | 22.4% | 468.1 | 6/6 | 1.00 | 0.96 | 0.12 | 5 | 25.1% | 0.51 | 0.33 | 47.2% | 41.6% | 59.9% | 46.3%/36.2% | 7.2 (interpolated) | pass | 0.321 (unverified) | 0.40 |
| 510 | `cfg_cfb4` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=34, direction=both, hold=overnight, stop=3.0, adx_filter=off | 849/0/182 | 1031 | 145.4% | 19.7% | 0.98 | -27.5% | 304 | 1.23 | 100.4% | 522.5 | 6/6 | 1.00 | 0.93 | 0.05 | 4 | 84.1% | 0.42 | 0.48 | 127.8% | 120.7% | 113.8% | 115.4%/82.5% | 12.4 (interpolated) | pass | 0.251 (unverified) | 0.96 |
| 511 | `cfg_a377` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=377, direction=long, hold=session, stop=1.5, adx_filter=30 | 43/122/80 | 245 | 16.2% | 3.1% | 0.77 | -3.2% | 282 | 1.33 | 8.6% | 120.7 | 4/4 | 1.00 | 0.68 | 0.08 | 4 | 10.5% | 0.34 | 0.66 | 15.3% | 14.5% | 15.4% | 13.8%/8.1% | 10.3 (interpolated) | pass | 0.116 (unverified) | 0.07 |
| 512 | `cfg_6f2e` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=89, direction=both, hold=session, stop=1.5, adx_filter=20 | 330/523/466 | 1319 | 49.6% | 8.4% | 0.81 | -20.1% | 949 | 1.16 | 41.1% | 673.6 | 6/6 | 1.00 | 0.88 | -0.07 | 4 | 7.8% | 0.84 | 0.41 | 41.1% | 35.4% | 36.6% | 51.8%/37.4% | 5.0 (interpolated) | pass | 0.142 (unverified) | 0.11 |
| 513 | `cfg_5594` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=233, direction=both, hold=session, stop=none, adx_filter=off | 1895/1165/0 | 3060 | 126.1% | 17.7% | 1.03 | -15.3% | 344 | 1.13 | 101.2% | 1556.9 | 5/5 | 1.00 | 0.98 | 0.05 | 5 | 39.6% | 0.69 | 0.23 | 107.7% | 88.8% | 134.6% | 125.5%/84.4% | 4.9 (interpolated) | pass | 0.295 (unverified) | 0.02 |
| 514 | `cfg_2ae7` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=89, direction=long, hold=session, stop=3.0, adx_filter=off | 798/535/316 | 1649 | 64.1% | 10.4% | 0.97 | -11.4% | 261 | 1.16 | 44.2% | 835.0 | 7/7 | 1.00 | 0.95 | 0.02 | 5 | 44.9% | 0.30 | 0.37 | 52.6% | 47.1% | 36.0% | 53.8%/41.5% | 5.1 (interpolated) | pass | 0.237 (unverified) | 0.15 |
| 515 | `cfg_fd03` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=377, direction=both, hold=overnight, stop=none, adx_filter=20 | 893/0/0 | 893 | 131.7% | 18.3% | 0.91 | -15.0% | 194 | 1.29 | 98.5% | 454.6 | 6/6 | 1.00 | 0.93 | -0.02 | 4 | 80.1% | 0.39 | 0.60 | 129.6% | 126.0% | 112.0% | 119.5%/82.0% | 13.9 (interpolated) | pass | 0.199 (unverified) | 0.62 |
| 516 | `cfg_5128` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=377, direction=both, hold=overnight, stop=none, adx_filter=20 | 726/0/0 | 726 | 151.3% | 20.3% | 0.97 | -18.3% | 245 | 1.30 | 97.5% | 369.3 | 6/6 | 1.00 | 0.88 | 0.09 | 4 | 37.6% | 0.61 | 0.60 | 148.8% | 142.5% | 133.6% | 131.8%/88.5% | 17.6 (interpolated) | pass | 0.239 (unverified) | 0.96 |
| 517 | `cfg_6b73` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=89, direction=long, hold=session, stop=3.0, adx_filter=off | 277/491/160 | 928 | 57.9% | 9.6% | 1.01 | -7.9% | 254 | 1.21 | 38.8% | 466.1 | 7/7 | 1.00 | 0.94 | 0.06 | 5 | 38.4% | 0.31 | 0.37 | 54.4% | 49.4% | 20.5% | 47.5%/33.6% | 8.2 (interpolated) | pass | 0.264 (unverified) | 0.39 |
| 518 | `cfg_ef81` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 59/0/159 | 218 | 114.7% | 16.5% | 0.94 | -10.8% | 141 | 1.79 | 63.4% | 111.9 | 6/6 | 1.00 | 0.86 | 0.08 | 5 | 50.0% | 0.46 | 0.65 | 113.8% | 112.7% | 133.0% | 101.9%/77.2% | n/a (profitable_beyond_25.0x) | pass | 0.221 (unverified) | 0.15 |
| 519 | `cfg_cf90` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=both, hold=overnight, stop=none, adx_filter=20 | 589/0/0 | 589 | 143.9% | 19.5% | 0.95 | -21.0% | 244 | 1.31 | 97.8% | 301.7 | 6/6 | 1.00 | 0.88 | 0.07 | 4 | 46.7% | 0.54 | 0.63 | 140.2% | 138.1% | 134.8% | 118.4%/78.0% | 21.6 (interpolated) | pass | 0.226 (unverified) | 0.95 |
| 520 | `cfg_c0d9` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=55, direction=both, hold=overnight, stop=none, adx_filter=off | 1320/0/0 | 1320 | 143.9% | 19.5% | 1.00 | -22.8% | 295 | 1.22 | 103.6% | 665.0 | 5/5 | 1.00 | 0.69 | 0.31 | 4 | 77.8% | 0.46 | 0.48 | 137.9% | 134.0% | 116.9% | 134.9%/94.5% | 10.3 (interpolated) | pass | 0.262 (unverified) | 0.59 |
| 521 | `cfg_772f` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=55, direction=long, hold=session, stop=1.5, adx_filter=off | 64/345/311 | 720 | 45.7% | 7.8% | 1.03 | -9.5% | 374 | 1.26 | 25.0% | 365.2 | 6/6 | 1.00 | 0.80 | 0.23 | 5 | 25.2% | 0.45 | 0.37 | 42.4% | 34.8% | 10.4% | 41.5%/29.7% | 8.2 (interpolated) | pass | 0.276 (unverified) | 0.86 |
| 522 | `cfg_468e` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=20 | 65/259/490 | 814 | 49.6% | 8.4% | 1.20 | -4.7% | 222 | 1.30 | 19.1% | 414.9 | 6/6 | 1.00 | 0.78 | 0.42 | 5 | 27.2% | 0.42 | 0.35 | 45.5% | 41.1% | 30.7% | 43.1%/34.2% | 7.9 (interpolated) | pass | 0.420 (unverified) | 0.80 |
| 523 | `cfg_7517` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 1239/0/765 | 2004 | 117.2% | 16.8% | 0.95 | -24.7% | 613 | 1.24 | 77.6% | 998.4 | 6/6 | 1.00 | 0.92 | 0.03 | 4 | 42.2% | 0.64 | 0.46 | 101.9% | 84.1% | 114.6% | 102.6%/65.9% | 6.6 (interpolated) | pass | 0.223 (unverified) | 0.64 |
| 524 | `cfg_df5b` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=34, direction=both, hold=session, stop=1.5, adx_filter=off | 195/711/805 | 1711 | 74.3% | 11.8% | 0.92 | -12.8% | 405 | 1.13 | 53.7% | 878.7 | 5/5 | 1.00 | 0.79 | 0.14 | 5 | 39.2% | 0.47 | 0.42 | 63.6% | 52.5% | 66.1% | 74.5%/49.4% | 5.2 (interpolated) | pass | 0.204 (unverified) | 0.41 |
| 525 | `cfg_3ef6` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=377, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 335/0/110 | 445 | 56.8% | 9.4% | 0.76 | -11.2% | 375 | 1.34 | 49.3% | 223.9 | 7/7 | 1.00 | 0.98 | -0.22 | 4 | 13.8% | 0.72 | 0.93 | 55.5% | 51.6% | 58.3% | 54.2%/34.6% | 15.7 (interpolated) | pass | 0.121 (unverified) | 0.72 |
| 526 | `cfg_08dd` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=233, direction=both, hold=session, stop=none, adx_filter=30 | 447/936/0 | 1383 | 92.6% | 14.0% | 1.03 | -16.5% | 696 | 1.18 | 66.3% | 708.4 | 6/6 | 1.00 | 0.81 | 0.22 | 4 | 32.6% | 0.65 | 0.28 | 74.6% | 67.6% | 96.8% | 86.3%/65.2% | 7.0 (interpolated) | pass | 0.290 (unverified) | 0.15 |
| 527 | `cfg_c2ae` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 197/0/156 | 353 | 77.5% | 12.2% | 0.95 | -12.5% | 225 | 1.46 | 50.6% | 179.4 | 6/6 | 1.00 | 1.01 | -0.06 | 4 | 16.7% | 0.72 | 0.77 | 76.9% | 74.0% | 72.7% | 66.8%/43.3% | 23.2 (interpolated) | pass | 0.224 (unverified) | 0.92 |
| 528 | `cfg_da6b` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=89, direction=both, hold=session, stop=3.0, adx_filter=off | 799/890/263 | 1952 | 96.1% | 14.4% | 0.99 | -19.6% | 680 | 1.14 | 74.3% | 1001.1 | 6/6 | 1.00 | 1.02 | -0.03 | 4 | 43.5% | 0.55 | 0.28 | 77.3% | 66.3% | 28.8% | 85.6%/62.8% | 5.5 (interpolated) | pass | 0.256 (unverified) | 0.21 |
| 529 | `cfg_f663` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=both, hold=overnight, stop=none, adx_filter=off | 660/0/0 | 660 | 141.3% | 19.3% | 0.94 | -19.9% | 244 | 1.29 | 99.2% | 337.9 | 5/5 | 1.00 | 0.95 | -0.01 | 4 | 47.3% | 0.55 | 0.63 | 138.1% | 135.6% | 139.0% | 125.1%/85.3% | 19.8 (interpolated) | pass | 0.218 (unverified) | 1.01 |
| 530 | `cfg_9f1b` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 310/0/370 | 680 | 39.1% | 6.8% | 0.94 | -8.8% | 269 | 1.28 | 18.1% | 340.0 | 5/5 | 0.80 | 0.77 | 0.18 | 4 | 14.0% | 0.59 | 0.52 | 35.0% | 32.7% | 39.4% | 34.1%/26.1% | 8.1 (interpolated) | pass | 0.216 (unverified) | -0.22 |
| 531 | `cfg_defb` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 550/0/541 | 1091 | 137.3% | 18.9% | 1.01 | -17.1% | 305 | 1.34 | 77.8% | 557.2 | 6/6 | 1.00 | 0.87 | 0.14 | 4 | 44.2% | 0.47 | 0.56 | 122.7% | 116.4% | 70.1% | 114.2%/87.9% | 11.5 (interpolated) | pass | 0.270 (unverified) | 0.75 |
| 532 | `cfg_3ff5` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=20 | 356/0/368 | 724 | 128.3% | 18.0% | 0.93 | -25.0% | 575 | 1.35 | 79.9% | 361.9 | 8/8 | 1.00 | 0.92 | 0.02 | 3 | 48.3% | 0.62 | 0.44 | 127.3% | 122.6% | 113.9% | 114.0%/82.7% | 17.0 (interpolated) | pass | 0.216 (unverified) | 0.82 |
| 533 | `cfg_8e75` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=long, hold=session, stop=none, adx_filter=off | 406/726/0 | 1132 | 69.7% | 11.2% | 0.99 | -10.1% | 296 | 1.19 | 58.8% | 573.5 | 6/6 | 1.00 | 0.78 | 0.20 | 5 | 38.3% | 0.45 | 0.33 | 63.1% | 58.4% | 65.1% | 55.7%/39.5% | 7.6 (interpolated) | pass | 0.254 (unverified) | 0.26 |
| 534 | `cfg_736d` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=20 | 52/206/368 | 626 | 32.0% | 5.7% | 0.96 | -7.8% | 339 | 1.27 | 15.7% | 317.8 | 7/7 | 1.00 | 0.86 | 0.10 | 5 | 21.2% | 0.34 | 0.50 | 29.1% | 27.4% | 35.1% | 28.3%/23.3% | 7.4 (interpolated) | pass | 0.220 (unverified) | 0.50 |
| 535 | `cfg_c3ad` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 99/0/384 | 483 | 75.9% | 12.0% | 0.89 | -15.3% | 319 | 1.49 | 51.2% | 241.2 | 5/5 | 1.00 | 0.97 | -0.08 | 4 | 26.3% | 0.65 | 0.66 | 75.2% | 62.6% | 76.9% | 67.8%/49.1% | 17.7 (interpolated) | pass | 0.189 (unverified) | 0.63 |
| 536 | `cfg_0bf6` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 43/0/103 | 146 | 66.3% | 10.7% | 1.00 | -8.1% | 157 | 1.84 | 38.7% | 74.4 | 6/6 | 1.00 | 0.72 | 0.29 | 4 | 32.3% | 0.45 | 0.67 | 65.0% | 64.5% | 52.8% | 60.8%/44.9% | n/a (profitable_beyond_25.0x) | pass | 0.268 (unverified) | 0.52 |
| 537 | `cfg_9d9d` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=144, direction=both, hold=session, stop=none, adx_filter=off | 2295/1139/0 | 3434 | 163.0% | 21.4% | 1.24 | -20.7% | 487 | 1.15 | 101.5% | 1754.1 | 5/5 | 1.00 | 0.90 | 0.34 | 4 | 49.7% | 0.70 | 0.25 | 135.4% | 100.6% | 161.6% | 161.1%/127.3% | 5.0 (interpolated) | pass | 0.464 (unverified) | 0.36 |
| 538 | `cfg_db83` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 164/0/456 | 620 | 85.1% | 13.1% | 0.88 | -12.3% | 549 | 1.45 | 60.6% | 310.2 | 6/6 | 1.00 | 0.85 | 0.02 | 4 | 20.9% | 0.75 | 0.62 | 79.2% | 74.0% | 68.1% | 71.2%/57.2% | 14.6 (interpolated) | pass | 0.179 (unverified) | 0.20 |
| 539 | `cfg_6861` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=20 | 97/301/588 | 986 | 34.1% | 6.1% | 0.81 | -7.6% | 407 | 1.16 | 22.7% | 494.2 | 7/7 | 1.00 | 0.70 | 0.11 | 4 | 10.9% | 0.66 | 0.53 | 29.8% | 25.4% | 11.1% | 33.3%/22.4% | 5.2 (interpolated) | pass | 0.133 (unverified) | 0.67 |
| 540 | `cfg_8123` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=377, direction=long, hold=overnight, stop=none, adx_filter=off | 780/0/0 | 780 | 62.2% | 10.2% | 0.75 | -17.6% | 191 | 1.24 | 59.4% | 396.3 | 4/4 | 1.00 | 0.85 | -0.10 | 4 | 11.0% | 0.86 | 0.99 | 60.4% | 55.0% | 78.2% | 56.2%/41.6% | 9.8 (interpolated) | pass | 0.118 (unverified) | 0.93 |
| 541 | `cfg_a64c` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=34, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 255/0/398 | 653 | 135.3% | 18.7% | 1.16 | -19.3% | 396 | 1.42 | 66.9% | 326.7 | 6/6 | 1.00 | 0.81 | 0.34 | 4 | 61.1% | 0.55 | 0.43 | 131.8% | 124.8% | 91.6% | 120.5%/87.1% | 18.1 (interpolated) | pass | 0.388 (unverified) | 0.75 |
| 542 | `cfg_c925` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=55, direction=long, hold=session, stop=1.5, adx_filter=off | 178/402/381 | 961 | 40.5% | 7.0% | 0.82 | -10.2% | 347 | 1.17 | 31.0% | 485.8 | 6/6 | 1.00 | 0.90 | -0.08 | 5 | 25.7% | 0.30 | 0.47 | 36.0% | 27.9% | 37.3% | 38.3%/28.0% | 5.8 (interpolated) | pass | 0.143 (unverified) | 0.47 |
| 543 | `cfg_5ad3` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=377, direction=long, hold=overnight, stop=3.0, adx_filter=20 | 232/0/123 | 355 | 71.3% | 11.4% | 0.90 | -11.3% | 193 | 1.44 | 49.1% | 180.5 | 7/7 | 1.00 | 0.93 | -0.03 | 5 | 22.4% | 0.62 | 0.80 | 68.4% | 59.3% | 59.0% | 59.1%/45.3% | 21.3 (interpolated) | pass | 0.192 (unverified) | 0.83 |
| 544 | `cfg_6b4d` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=off | 399/0/221 | 620 | 74.6% | 11.8% | 0.93 | -12.0% | 191 | 1.42 | 48.6% | 312.9 | 4/4 | 1.00 | 0.88 | 0.05 | 4 | 23.9% | 0.66 | 0.82 | 71.1% | 69.0% | 78.1% | 69.3%/54.4% | 13.9 (interpolated) | pass | 0.214 (unverified) | 0.75 |
| 545 | `cfg_9fbb` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=off | 144/0/261 | 405 | 64.3% | 10.4% | 0.90 | -11.7% | 191 | 1.49 | 42.2% | 205.3 | 5/5 | 1.00 | 0.94 | -0.04 | 3 | 34.5% | 0.47 | 0.86 | 57.6% | 56.4% | 56.9% | 56.3%/41.6% | 17.1 (interpolated) | pass | 0.196 (unverified) | 0.70 |
| 546 | `cfg_3908` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=34, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 482/0/458 | 940 | 84.2% | 13.0% | 0.82 | -17.7% | 611 | 1.21 | 71.4% | 475.7 | 6/6 | 0.83 | 0.83 | -0.01 | 4 | 36.5% | 0.57 | 0.59 | 71.0% | 69.2% | 61.4% | 69.7%/48.3% | 9.4 (interpolated) | pass | 0.151 (unverified) | 0.78 |
| 547 | `cfg_174a` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=377, direction=long, hold=session, stop=1.5, adx_filter=30 | 17/134/194 | 345 | 22.8% | 4.2% | 1.00 | -3.9% | 258 | 1.40 | 9.7% | 173.3 | 5/5 | 1.00 | 0.76 | 0.24 | 5 | 15.3% | 0.33 | 0.52 | 21.5% | 19.8% | 29.0% | 20.2%/14.8% | 9.4 (interpolated) | pass | 0.240 (unverified) | 0.48 |
| 548 | `cfg_409c` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 189/0/288 | 477 | 124.2% | 17.5% | 0.92 | -16.1% | 185 | 1.43 | 74.7% | 242.6 | 7/7 | 1.00 | 0.72 | 0.20 | 4 | 46.0% | 0.48 | 0.57 | 118.7% | 115.4% | 101.4% | 108.1%/81.8% | 23.0 (interpolated) | pass | 0.206 (unverified) | 0.95 |
| 549 | `cfg_7f92` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 49/0/94 | 143 | 64.2% | 10.4% | 0.90 | -11.4% | 289 | 1.80 | 44.9% | 72.0 | 7/7 | 1.00 | 0.86 | 0.04 | 4 | 20.3% | 0.68 | 0.71 | 64.0% | 63.5% | 64.9% | 61.7%/43.7% | n/a (profitable_beyond_25.0x) | pass | 0.200 (unverified) | 0.59 |
| 550 | `cfg_dfe1` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=144, direction=both, hold=session, stop=none, adx_filter=off | 855/1206/0 | 2061 | 100.0% | 14.9% | 0.91 | -17.7% | 682 | 1.13 | 100.2% | 1046.4 | 5/5 | 1.00 | 0.71 | 0.20 | 3 | 23.4% | 0.77 | 0.26 | 77.9% | 69.6% | 97.6% | 95.8%/57.3% | 5.5 (interpolated) | pass | 0.206 (unverified) | 0.66 |
| 551 | `cfg_4c91` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=233, direction=long, hold=session, stop=3.0, adx_filter=20 | 452/370/243 | 1065 | 38.2% | 6.7% | 0.82 | -8.3% | 471 | 1.17 | 29.3% | 532.2 | 7/7 | 1.00 | 0.97 | -0.15 | 4 | 19.1% | 0.50 | 0.46 | 32.9% | 28.2% | 15.1% | 36.8%/24.6% | 5.4 (interpolated) | pass | 0.142 (unverified) | 0.50 |
| 552 | `cfg_b765` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=20 | 1353/0/0 | 1353 | 140.4% | 19.2% | 0.97 | -20.1% | 446 | 1.25 | 97.0% | 679.2 | 7/7 | 1.00 | 0.84 | 0.13 | 4 | 75.5% | 0.46 | 0.48 | 118.7% | 114.1% | 136.2% | 115.5%/78.9% | 9.2 (interpolated) | pass | 0.245 (unverified) | 0.68 |
| 553 | `cfg_f1db` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 149/0/312 | 461 | 159.9% | 21.1% | 1.14 | -12.2% | 304 | 1.57 | 66.2% | 237.8 | 6/6 | 1.00 | 0.70 | 0.44 | 4 | 75.6% | 0.53 | 0.51 | 155.5% | 151.1% | 94.5% | 129.6%/103.4% | n/a (profitable_beyond_25.0x) | pass | 0.374 (unverified) | 0.40 |
| 554 | `cfg_b292` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=off | 18/174/312 | 504 | 22.8% | 4.2% | 0.84 | -6.8% | 501 | 1.27 | 12.2% | 251.1 | 5/5 | 1.00 | 0.75 | 0.10 | 4 | 10.1% | 0.54 | 0.59 | 21.7% | 17.7% | 21.2% | 22.5%/15.4% | 7.2 (interpolated) | pass | 0.145 (unverified) | 0.69 |
| 555 | `cfg_1fa0` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=34, direction=both, hold=session, stop=3.0, adx_filter=off | 1160/1116/310 | 2586 | 108.4% | 15.8% | 0.98 | -16.1% | 317 | 1.10 | 93.6% | 1334.5 | 6/6 | 1.00 | 0.91 | 0.07 | 4 | 56.3% | 0.31 | 0.34 | 83.3% | 71.5% | 69.3% | 102.4%/73.5% | 5.0 (interpolated) | pass | 0.253 (unverified) | 0.51 |
| 556 | `cfg_c53e` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=both, hold=session, stop=none, adx_filter=20 | 567/1042/0 | 1609 | 98.5% | 14.7% | 0.99 | -19.6% | 642 | 1.18 | 83.2% | 813.8 | 7/7 | 1.00 | 0.71 | 0.28 | 3 | 15.0% | 0.85 | 0.24 | 90.1% | 75.0% | 65.4% | 93.2%/68.5% | 6.6 (interpolated) | pass | 0.263 (unverified) | 0.16 |
| 557 | `cfg_ec06` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 44/0/158 | 202 | 58.9% | 9.7% | 1.08 | -7.6% | 195 | 1.89 | 28.0% | 101.7 | 4/4 | 1.00 | 0.93 | 0.14 | 3 | 25.6% | 0.49 | 0.65 | 58.2% | 57.6% | 37.5% | 54.4%/41.6% | n/a (profitable_beyond_25.0x) | pass | 0.323 (unverified) | 0.49 |
| 558 | `cfg_1758` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 193/0/323 | 516 | 127.4% | 17.9% | 0.98 | -15.3% | 188 | 1.43 | 72.1% | 262.7 | 7/7 | 1.00 | 0.88 | 0.10 | 5 | 65.3% | 0.49 | 0.55 | 119.1% | 108.9% | 114.7% | 99.4%/77.2% | 21.7 (interpolated) | pass | 0.248 (unverified) | 0.92 |
| 559 | `cfg_c9a4` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=off | 166/0/313 | 479 | 151.3% | 20.3% | 1.09 | -9.0% | 204 | 1.49 | 75.6% | 242.7 | 6/6 | 1.00 | 0.73 | 0.36 | 5 | 84.9% | 0.44 | 0.52 | 143.5% | 141.7% | 112.7% | 132.5%/96.7% | n/a (profitable_beyond_25.0x) | pass | 0.331 (unverified) | 0.83 |
| 560 | `cfg_c59a` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=233, direction=both, hold=session, stop=none, adx_filter=off | 1428/1183/0 | 2611 | 107.0% | 15.7% | 0.97 | -16.4% | 345 | 1.13 | 100.8% | 1321.1 | 6/6 | 1.00 | 0.88 | 0.09 | 4 | 27.0% | 0.75 | 0.24 | 83.9% | 67.5% | 121.1% | 107.6%/75.7% | 4.7 (interpolated) | pass | 0.243 (unverified) | 0.38 |
| 561 | `cfg_1934` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=89, direction=both, hold=overnight, stop=none, adx_filter=off | 586/0/0 | 586 | 118.6% | 16.9% | 0.84 | -13.5% | 196 | 1.26 | 101.3% | 298.1 | 6/6 | 1.00 | 0.85 | -0.01 | 5 | 56.2% | 0.43 | 0.63 | 109.8% | 102.2% | 115.4% | 98.7%/68.2% | 18.1 (interpolated) | pass | 0.163 (unverified) | 0.70 |
| 562 | `cfg_23cf` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 141/0/449 | 590 | 113.9% | 16.4% | 0.97 | -13.6% | 195 | 1.51 | 59.1% | 301.3 | 6/6 | 1.00 | 0.95 | 0.02 | 5 | 56.3% | 0.51 | 0.59 | 111.7% | 109.8% | 79.0% | 105.7%/79.1% | 18.6 (interpolated) | pass | 0.235 (unverified) | 0.79 |
| 563 | `cfg_6ff9` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=34, direction=long, hold=session, stop=3.0, adx_filter=off | 688/636/179 | 1503 | 63.9% | 10.4% | 0.91 | -10.2% | 207 | 1.14 | 53.0% | 759.3 | 5/5 | 1.00 | 0.89 | 0.02 | 5 | 36.6% | 0.36 | 0.41 | 58.3% | 54.1% | 67.4% | 60.9%/45.5% | 6.0 (interpolated) | pass | 0.198 (unverified) | 0.51 |
| 564 | `cfg_b5db` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 58/0/96 | 154 | 64.6% | 10.5% | 0.90 | -11.0% | 289 | 1.77 | 44.9% | 77.8 | 6/6 | 1.00 | 0.86 | 0.04 | 4 | 17.7% | 0.74 | 0.73 | 64.2% | 63.7% | 81.0% | 61.5%/46.8% | n/a (profitable_beyond_25.0x) | pass | 0.195 (unverified) | 0.42 |
| 565 | `cfg_910f` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=89, direction=both, hold=session, stop=3.0, adx_filter=30 | 478/630/377 | 1485 | 62.6% | 10.2% | 0.87 | -12.4% | 610 | 1.15 | 47.6% | 748.9 | 7/7 | 1.00 | 0.88 | -0.01 | 4 | 20.2% | 0.68 | 0.33 | 59.1% | 48.4% | 66.1% | 57.7%/43.1% | 5.7 (interpolated) | pass | 0.176 (unverified) | 0.19 |
| 566 | `cfg_8b8b` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=55, direction=both, hold=session, stop=none, adx_filter=off | 897/1217/0 | 2114 | 93.6% | 14.1% | 0.86 | -19.3% | 418 | 1.11 | 102.2% | 1075.4 | 6/6 | 1.00 | 0.78 | 0.09 | 3 | 35.5% | 0.62 | 0.32 | 75.6% | 63.5% | 84.8% | 96.0%/61.6% | 5.3 (interpolated) | pass | 0.180 (unverified) | 0.35 |
| 567 | `cfg_1766` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=off | 262/0/482 | 744 | 52.1% | 8.8% | 0.75 | -11.6% | 262 | 1.22 | 40.7% | 374.6 | 6/6 | 1.00 | 0.70 | 0.05 | 4 | 5.8% | 0.89 | 0.79 | 44.1% | 37.6% | 66.9% | 47.2%/29.7% | 8.1 (interpolated) | pass | 0.114 (unverified) | 0.76 |
| 568 | `cfg_4dba` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=off | 212/0/162 | 374 | 128.2% | 18.0% | 0.91 | -16.6% | 262 | 1.53 | 88.0% | 193.9 | 5/5 | 1.00 | 0.79 | 0.12 | 5 | 59.0% | 0.44 | 0.70 | 116.0% | 111.3% | 104.9% | 105.9%/78.6% | n/a (profitable_beyond_25.0x) | pass | 0.204 (unverified) | 0.56 |
| 569 | `cfg_75aa` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=off | 237/0/308 | 545 | 106.0% | 15.6% | 0.82 | -15.8% | 212 | 1.33 | 79.3% | 277.5 | 6/6 | 1.00 | 0.91 | -0.09 | 4 | 24.4% | 0.70 | 0.64 | 100.9% | 95.6% | 135.5% | 89.2%/66.3% | 19.7 (interpolated) | pass | 0.149 (unverified) | 0.83 |
| 570 | `cfg_6f53` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=144, direction=both, hold=overnight, stop=none, adx_filter=20 | 1821/0/0 | 1821 | 102.6% | 15.2% | 0.82 | -18.5% | 294 | 1.15 | 94.6% | 917.0 | 6/6 | 1.00 | 0.88 | -0.06 | 5 | 60.8% | 0.41 | 0.53 | 96.0% | 79.2% | 89.9% | 88.2%/59.4% | 6.6 (interpolated) | pass | 0.151 (unverified) | 0.45 |
| 571 | `cfg_ae57` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=20 | 259/333/611 | 1203 | 36.5% | 6.4% | 0.81 | -7.0% | 270 | 1.17 | 26.2% | 601.4 | 6/6 | 1.00 | 0.95 | -0.14 | 5 | 12.3% | 0.66 | 0.45 | 33.6% | 30.0% | 62.4% | 34.6%/25.1% | 4.8 (interpolated) | pass | 0.141 (unverified) | 0.71 |
| 572 | `cfg_6e27` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 198/0/357 | 555 | 78.7% | 12.3% | 0.80 | -17.3% | 618 | 1.32 | 67.1% | 276.6 | 7/7 | 1.00 | 1.06 | -0.26 | 5 | 27.9% | 0.65 | 0.57 | 75.8% | 74.3% | 89.9% | 71.4%/48.4% | 15.1 (interpolated) | pass | 0.139 (unverified) | 0.75 |
| 573 | `cfg_d0ff` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=89, direction=both, hold=session, stop=3.0, adx_filter=30 | 576/621/357 | 1554 | 63.8% | 10.4% | 0.88 | -12.6% | 746 | 1.15 | 47.7% | 781.4 | 6/6 | 1.00 | 0.79 | 0.09 | 4 | 19.3% | 0.70 | 0.33 | 55.5% | 48.0% | 63.5% | 59.6%/46.6% | 5.4 (interpolated) | pass | 0.184 (unverified) | 0.17 |
| 574 | `cfg_0142` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=20 | 401/365/606 | 1372 | 40.7% | 7.1% | 0.84 | -8.1% | 237 | 1.16 | 28.6% | 692.1 | 7/7 | 1.00 | 0.80 | 0.05 | 5 | 24.9% | 0.33 | 0.46 | 34.0% | 24.8% | 40.2% | 34.4%/24.0% | 4.4 (interpolated) | pass | 0.153 (unverified) | 0.19 |
| 575 | `cfg_e711` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=377, direction=long, hold=session, stop=1.5, adx_filter=off | 13/102/93 | 208 | 21.0% | 3.9% | 0.91 | -3.2% | 241 | 1.45 | 7.7% | 104.4 | 5/5 | 1.00 | 0.83 | 0.08 | 4 | 13.3% | 0.36 | 0.60 | 20.4% | 19.9% | 20.4% | 15.9%/10.5% | 13.3 (interpolated) | pass | 0.179 (unverified) | 0.01 |
| 576 | `cfg_9b50` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=34, direction=long, hold=session, stop=3.0, adx_filter=off | 531/632/198 | 1361 | 61.6% | 10.1% | 0.89 | -12.6% | 310 | 1.14 | 51.6% | 685.4 | 6/6 | 1.00 | 0.85 | 0.04 | 5 | 31.2% | 0.43 | 0.43 | 55.4% | 52.2% | 48.9% | 57.6%/41.3% | 6.2 (interpolated) | pass | 0.185 (unverified) | 0.47 |
| 577 | `cfg_cd2a` | timeframe=15min, ma_type=SMA, fast_length=21, slow_length=34, direction=long, hold=session, stop=1.5, adx_filter=off | 104/383/391 | 878 | 50.6% | 8.5% | 0.98 | -13.3% | 367 | 1.22 | 28.8% | 446.3 | 4/4 | 1.00 | 0.64 | 0.34 | 5 | 26.9% | 0.42 | 0.51 | 46.6% | 42.0% | 40.1% | 42.7%/30.2% | 7.7 (interpolated) | pass | 0.236 (unverified) | 0.58 |
| 578 | `cfg_8f75` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=20 | 6/128/103 | 237 | 22.4% | 4.1% | 1.01 | -3.4% | 239 | 1.47 | 9.2% | 118.4 | 6/6 | 1.00 | 0.78 | 0.23 | 4 | 13.8% | 0.39 | 0.48 | 21.6% | 21.0% | 29.9% | 20.9%/15.0% | 13.4 (interpolated) | pass | 0.257 (unverified) | 0.14 |
| 579 | `cfg_ac95` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=233, direction=long, hold=session, stop=none, adx_filter=off | 791/716/0 | 1507 | 67.0% | 10.8% | 0.94 | -8.5% | 293 | 1.16 | 59.3% | 765.2 | 6/6 | 1.00 | 0.85 | 0.09 | 5 | 38.4% | 0.43 | 0.33 | 57.8% | 44.9% | 60.3% | 50.5%/36.3% | 5.5 (interpolated) | pass | 0.223 (unverified) | -0.02 |
| 580 | `cfg_5f7c` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=377, direction=both, hold=overnight, stop=none, adx_filter=30 | 645/0/0 | 645 | 138.3% | 19.0% | 0.95 | -16.2% | 309 | 1.37 | 91.2% | 329.7 | 5/5 | 1.00 | 0.85 | 0.10 | 5 | 75.9% | 0.45 | 0.57 | 134.4% | 132.4% | 135.4% | 113.5%/80.2% | 18.9 (interpolated) | pass | 0.227 (unverified) | 0.59 |
| 581 | `cfg_5297` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=20 | 27/184/334 | 545 | 22.7% | 4.2% | 0.77 | -5.9% | 461 | 1.23 | 14.0% | 273.9 | 7/7 | 1.00 | 0.75 | 0.02 | 4 | 14.6% | 0.32 | 0.67 | 21.5% | 19.1% | 28.8% | 21.5%/14.7% | 6.1 (interpolated) | pass | 0.108 (unverified) | 0.77 |
| 582 | `cfg_d923` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=55, direction=both, hold=overnight, stop=3.0, adx_filter=30 | 591/0/430 | 1021 | 82.8% | 12.8% | 0.89 | -12.9% | 361 | 1.17 | 53.8% | 522.5 | 6/6 | 1.00 | 0.87 | 0.02 | 4 | 31.1% | 0.48 | 0.50 | 79.3% | 72.9% | 86.5% | 72.5%/56.0% | 9.3 (interpolated) | pass | 0.191 (unverified) | 0.48 |
| 583 | `cfg_295e` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=377, direction=both, hold=overnight, stop=none, adx_filter=20 | 715/0/0 | 715 | 132.6% | 18.4% | 0.90 | -14.4% | 215 | 1.30 | 98.6% | 360.6 | 6/6 | 1.00 | 0.84 | 0.06 | 5 | 75.7% | 0.43 | 0.61 | 129.1% | 123.4% | 103.0% | 114.2%/87.1% | 15.7 (interpolated) | pass | 0.197 (unverified) | 0.68 |
| 584 | `cfg_3836` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=34, direction=long, hold=session, stop=none, adx_filter=off | 614/700/0 | 1314 | 61.9% | 10.1% | 0.87 | -11.5% | 249 | 1.15 | 59.0% | 661.9 | 5/5 | 1.00 | 0.96 | -0.09 | 5 | 42.2% | 0.32 | 0.38 | 60.2% | 53.1% | 53.7% | 59.8%/35.0% | 6.3 (interpolated) | pass | 0.180 (unverified) | 0.56 |
| 585 | `cfg_dee1` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=377, direction=long, hold=session, stop=1.5, adx_filter=30 | 10/90/65 | 165 | 21.0% | 3.9% | 1.11 | -2.6% | 251 | 1.68 | 6.5% | 82.9 | 5/5 | 1.00 | 0.77 | 0.34 | 4 | 11.7% | 0.45 | 0.52 | 20.5% | 19.3% | 13.7% | 16.4%/11.1% | 16.8 (interpolated) | pass | 0.324 (unverified) | 0.06 |
| 586 | `cfg_dcf7` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=off | 212/0/351 | 563 | 127.0% | 17.8% | 0.97 | -13.8% | 343 | 1.38 | 73.7% | 287.8 | 6/6 | 1.00 | 0.70 | 0.26 | 5 | 78.8% | 0.38 | 0.65 | 124.5% | 106.6% | 81.5% | 107.0%/74.5% | 19.5 (interpolated) | pass | 0.237 (unverified) | 0.63 |
| 587 | `cfg_bca7` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=34, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 186/0/372 | 558 | 76.4% | 12.0% | 0.80 | -21.3% | 662 | 1.29 | 63.5% | 282.8 | 5/5 | 1.00 | 1.01 | -0.21 | 4 | 33.1% | 0.57 | 0.57 | 73.7% | 73.0% | 66.4% | 72.7%/46.0% | 14.6 (interpolated) | pass | 0.138 (unverified) | 0.73 |
| 588 | `cfg_4c7a` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 309/0/360 | 669 | 112.3% | 16.3% | 0.96 | -14.5% | 303 | 1.36 | 73.2% | 336.6 | 7/7 | 1.00 | 0.82 | 0.14 | 4 | 49.5% | 0.56 | 0.50 | 104.0% | 101.2% | 59.2% | 96.4%/65.1% | 16.5 (interpolated) | pass | 0.233 (unverified) | 0.58 |
| 589 | `cfg_48bc` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=89, direction=both, hold=overnight, stop=3.0, adx_filter=30 | 445/0/431 | 876 | 110.0% | 16.0% | 1.00 | -16.3% | 353 | 1.21 | 60.6% | 451.7 | 7/7 | 1.00 | 0.80 | 0.19 | 3 | 37.8% | 0.48 | 0.56 | 106.2% | 98.8% | 92.1% | 101.5%/71.3% | 13.0 (interpolated) | pass | 0.259 (unverified) | 0.30 |
| 590 | `cfg_6464` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=377, direction=both, hold=session, stop=3.0, adx_filter=off | 623/540/375 | 1538 | 61.8% | 10.1% | 0.96 | -10.9% | 472 | 1.16 | 44.2% | 780.5 | 6/6 | 1.00 | 0.89 | 0.07 | 4 | 18.5% | 0.70 | 0.33 | 51.1% | 44.4% | 25.5% | 59.9%/42.8% | 5.3 (interpolated) | pass | 0.230 (unverified) | 0.33 |
| 591 | `cfg_5793` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=off | 730/0/561 | 1291 | 117.7% | 16.9% | 0.90 | -17.3% | 305 | 1.28 | 83.7% | 660.4 | 5/5 | 1.00 | 0.75 | 0.15 | 4 | 44.0% | 0.43 | 0.59 | 113.1% | 99.3% | 121.2% | 105.5%/73.5% | 9.2 (interpolated) | pass | 0.196 (unverified) | 0.72 |
| 592 | `cfg_6127` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 230/0/111 | 341 | 67.8% | 10.9% | 0.84 | -9.0% | 208 | 1.50 | 54.2% | 173.1 | 5/5 | 1.00 | 0.81 | 0.03 | 4 | 16.8% | 0.68 | 0.70 | 66.8% | 60.5% | 65.6% | 57.6%/39.8% | 21.5 (interpolated) | pass | 0.159 (unverified) | 0.87 |
| 593 | `cfg_672b` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=off | 955/0/674 | 1629 | 96.2% | 14.4% | 0.80 | -23.9% | 344 | 1.21 | 85.0% | 820.5 | 6/6 | 1.00 | 0.89 | -0.10 | 4 | 43.0% | 0.55 | 0.58 | 82.1% | 72.0% | 115.9% | 87.2%/55.1% | 6.7 (interpolated) | pass | 0.140 (unverified) | 0.54 |
| 594 | `cfg_86fd` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=377, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 86/0/128 | 214 | 58.2% | 9.6% | 0.86 | -11.0% | 201 | 1.53 | 41.7% | 106.8 | 6/6 | 1.00 | 0.96 | -0.10 | 3 | 18.2% | 0.62 | 0.68 | 57.2% | 56.5% | 56.9% | 53.4%/38.1% | n/a (profitable_beyond_25.0x) | pass | 0.168 (unverified) | 0.76 |
| 595 | `cfg_9a95` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=377, direction=both, hold=overnight, stop=3.0, adx_filter=30 | 324/0/244 | 568 | 114.2% | 16.5% | 0.88 | -15.2% | 179 | 1.34 | 78.3% | 293.6 | 6/6 | 1.00 | 0.82 | 0.06 | 4 | 46.1% | 0.45 | 0.65 | 107.7% | 105.5% | 117.0% | 100.3%/65.4% | 19.2 (interpolated) | pass | 0.182 (unverified) | 0.90 |
| 596 | `cfg_e7b5` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=off | 26/221/444 | 691 | 37.1% | 6.5% | 0.98 | -6.2% | 329 | 1.28 | 16.7% | 346.4 | 4/4 | 1.00 | 0.67 | 0.31 | 4 | 10.6% | 0.71 | 0.42 | 33.0% | 29.9% | 60.2% | 33.6%/25.7% | 7.8 (interpolated) | pass | 0.231 (unverified) | 0.20 |
| 597 | `cfg_63e9` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 112/0/243 | 355 | 49.8% | 8.4% | 0.78 | -9.6% | 372 | 1.47 | 37.4% | 177.5 | 6/6 | 1.00 | 0.90 | -0.11 | 4 | 14.8% | 0.62 | 0.99 | 49.0% | 47.8% | 57.7% | 45.0%/30.4% | 16.0 (interpolated) | pass | 0.131 (unverified) | 0.68 |
| 598 | `cfg_0348` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=377, direction=both, hold=overnight, stop=none, adx_filter=30 | 730/0/0 | 730 | 109.1% | 15.9% | 0.84 | -17.6% | 309 | 1.31 | 90.3% | 370.1 | 4/4 | 1.00 | 0.91 | -0.07 | 5 | 53.2% | 0.51 | 0.61 | 103.1% | 101.2% | 108.5% | 89.6%/64.9% | 14.5 (interpolated) | pass | 0.159 (unverified) | 0.47 |
| 599 | `cfg_873d` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=off | 429/0/398 | 827 | 106.3% | 15.6% | 0.82 | -16.8% | 494 | 1.28 | 84.1% | 417.0 | 6/6 | 1.00 | 0.79 | 0.03 | 5 | 48.6% | 0.54 | 0.49 | 103.8% | 98.5% | 87.4% | 93.3%/65.4% | 12.9 (interpolated) | pass | 0.152 (unverified) | 0.57 |
| 600 | `cfg_e0f6` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=144, direction=both, hold=session, stop=3.0, adx_filter=off | 685/851/666 | 2202 | 72.7% | 11.6% | 0.87 | -17.6% | 378 | 1.11 | 67.1% | 1120.2 | 7/7 | 1.00 | 0.92 | -0.05 | 3 | 23.3% | 0.68 | 0.40 | 64.4% | 46.0% | 53.0% | 70.8%/51.5% | 4.6 (interpolated) | pass | 0.177 (unverified) | 0.36 |
| 601 | `cfg_e949` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=34, direction=long, hold=overnight, stop=3.0, adx_filter=off | 347/0/155 | 502 | 85.3% | 13.1% | 0.85 | -23.1% | 213 | 1.26 | 54.1% | 254.4 | 6/6 | 1.00 | 0.78 | 0.08 | 3 | 25.7% | 0.65 | 0.61 | 79.2% | 79.0% | 95.2% | 76.3%/55.7% | 17.4 (interpolated) | pass | 0.172 (unverified) | 0.64 |
| 602 | `cfg_111d` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=off | 131/0/169 | 300 | 89.9% | 13.7% | 0.77 | -17.7% | 262 | 1.45 | 80.6% | 156.1 | 5/5 | 1.00 | 0.77 | 0.00 | 5 | 36.9% | 0.55 | 0.89 | 86.9% | 86.4% | 61.6% | 79.7%/60.7% | n/a (profitable_beyond_25.0x) | pass | 0.129 (unverified) | 0.43 |
| 603 | `cfg_b852` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=89, direction=both, hold=session, stop=none, adx_filter=off | 1808/1134/0 | 2942 | 103.3% | 15.3% | 0.91 | -13.6% | 321 | 1.09 | 101.0% | 1496.6 | 6/6 | 1.00 | 0.75 | 0.16 | 4 | 59.3% | 0.43 | 0.34 | 86.8% | 58.2% | 126.7% | 92.6%/61.8% | 4.4 (interpolated) | pass | 0.205 (unverified) | 0.25 |
| 604 | `cfg_918a` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 43/295/617 | 955 | 32.3% | 5.8% | 0.78 | -11.0% | 543 | 1.18 | 22.1% | 475.8 | 5/5 | 1.00 | 1.09 | -0.31 | 4 | 8.2% | 0.74 | 0.47 | 29.7% | 25.8% | 48.8% | 31.1%/21.9% | 5.1 (interpolated) | pass | 0.118 (unverified) | 0.34 |
| 605 | `cfg_5589` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 216/0/499 | 715 | 74.4% | 11.8% | 0.78 | -17.4% | 648 | 1.34 | 65.8% | 355.6 | 6/6 | 1.00 | 0.85 | -0.07 | 3 | 21.6% | 0.71 | 0.71 | 71.4% | 67.7% | 81.0% | 70.3%/48.0% | 11.7 (interpolated) | pass | 0.130 (unverified) | 0.36 |
| 606 | `cfg_f34e` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=55, direction=long, hold=session, stop=none, adx_filter=30 | 315/372/0 | 687 | 40.4% | 7.0% | 0.88 | -6.3% | 278 | 1.22 | 29.8% | 346.1 | 6/6 | 1.00 | 0.89 | -0.01 | 5 | 23.1% | 0.43 | 0.43 | 38.8% | 33.2% | 48.1% | 36.8%/26.6% | 8.4 (interpolated) | pass | 0.184 (unverified) | 0.43 |
| 607 | `cfg_086f` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 139/0/395 | 534 | 63.2% | 10.3% | 0.83 | -13.9% | 305 | 1.38 | 46.4% | 268.1 | 5/5 | 1.00 | 1.04 | -0.20 | 5 | 26.2% | 0.58 | 0.60 | 59.2% | 57.5% | 48.5% | 55.1%/39.7% | 13.6 (interpolated) | pass | 0.156 (unverified) | 0.33 |
| 608 | `cfg_46cb` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=34, direction=both, hold=session, stop=1.5, adx_filter=20 | 149/584/599 | 1332 | 50.0% | 8.5% | 0.78 | -17.8% | 860 | 1.13 | 44.4% | 682.3 | 6/6 | 1.00 | 0.82 | -0.03 | 3 | 17.0% | 0.66 | 0.40 | 42.0% | 39.0% | 37.6% | 48.5%/36.4% | 5.4 (interpolated) | pass | 0.128 (unverified) | 0.30 |
| 609 | `cfg_5023` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=144, direction=both, hold=session, stop=3.0, adx_filter=off | 398/805/690 | 1893 | 84.9% | 13.1% | 0.98 | -15.7% | 784 | 1.14 | 61.9% | 968.2 | 7/7 | 1.00 | 0.82 | 0.16 | 3 | 23.8% | 0.72 | 0.32 | 69.2% | 55.5% | 39.4% | 78.8%/51.8% | 5.5 (interpolated) | pass | 0.251 (unverified) | 0.29 |
| 610 | `cfg_df29` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=off | 48/270/497 | 815 | 39.5% | 6.9% | 1.00 | -7.4% | 407 | 1.26 | 19.4% | 411.0 | 6/6 | 1.00 | 0.80 | 0.20 | 5 | 25.7% | 0.32 | 0.45 | 35.5% | 31.0% | 33.5% | 37.1%/29.7% | 6.8 (interpolated) | pass | 0.251 (unverified) | 0.50 |
| 611 | `cfg_9742` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 79/0/220 | 299 | 130.6% | 18.2% | 0.99 | -13.4% | 139 | 1.67 | 63.8% | 150.7 | 6/6 | 1.00 | 0.62 | 0.36 | 4 | 61.3% | 0.38 | 0.55 | 128.9% | 127.8% | 104.2% | 112.1%/86.5% | n/a (profitable_beyond_25.0x) | pass | 0.252 (unverified) | 0.46 |
| 612 | `cfg_a759` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=off | 186/0/335 | 521 | 159.7% | 21.1% | 1.11 | -16.0% | 491 | 1.50 | 71.5% | 268.5 | 5/5 | 1.00 | 0.72 | 0.39 | 5 | 72.2% | 0.55 | 0.53 | 158.0% | 155.9% | 117.4% | 136.6%/103.3% | n/a (profitable_beyond_25.0x) | pass | 0.350 (unverified) | 0.55 |
| 613 | `cfg_67e2` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 211/372/344 | 927 | 36.4% | 6.4% | 0.79 | -14.7% | 961 | 1.17 | 29.0% | 463.0 | 6/6 | 1.00 | 0.72 | 0.07 | 4 | 0.7% | 0.98 | 0.45 | 31.6% | 27.6% | 17.1% | 34.2%/25.5% | 5.2 (interpolated) | pass | 0.131 (unverified) | 0.81 |
| 614 | `cfg_9ccd` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=both, hold=overnight, stop=none, adx_filter=20 | 850/0/0 | 850 | 109.6% | 16.0% | 0.84 | -20.4% | 294 | 1.20 | 97.4% | 430.2 | 6/6 | 1.00 | 0.87 | -0.03 | 3 | 36.4% | 0.54 | 0.53 | 102.6% | 97.7% | 110.5% | 94.9%/63.8% | 13.3 (interpolated) | pass | 0.161 (unverified) | 0.57 |
| 615 | `cfg_1d0d` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=off | 113/0/404 | 517 | 85.2% | 13.1% | 0.91 | -13.6% | 319 | 1.50 | 54.2% | 257.9 | 4/4 | 1.00 | 0.95 | -0.03 | 4 | 31.8% | 0.63 | 0.64 | 78.9% | 77.8% | 75.5% | 72.1%/55.1% | 17.1 (interpolated) | pass | 0.204 (unverified) | 0.70 |
| 616 | `cfg_06cf` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 178/427/421 | 1026 | 41.5% | 7.2% | 0.83 | -7.4% | 527 | 1.16 | 33.6% | 511.2 | 6/6 | 1.00 | 0.80 | 0.02 | 3 | 13.5% | 0.67 | 0.41 | 39.1% | 36.5% | 10.6% | 43.5%/30.4% | 6.0 (interpolated) | pass | 0.148 (unverified) | 0.56 |
| 617 | `cfg_9067` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 409/0/349 | 758 | 105.8% | 15.5% | 0.91 | -19.6% | 313 | 1.32 | 75.3% | 381.4 | 6/6 | 1.00 | 0.76 | 0.15 | 4 | 41.6% | 0.61 | 0.49 | 101.5% | 96.6% | 65.5% | 95.4%/60.8% | 14.0 (interpolated) | pass | 0.201 (unverified) | 0.29 |
| 618 | `cfg_47b1` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=377, direction=long, hold=session, stop=1.5, adx_filter=30 | 17/150/215 | 382 | 27.7% | 5.0% | 1.10 | -4.8% | 305 | 1.43 | 10.6% | 190.7 | 5/5 | 1.00 | 0.91 | 0.19 | 4 | 17.4% | 0.37 | 0.47 | 26.0% | 25.0% | 29.7% | 25.3%/19.4% | 10.2 (interpolated) | pass | 0.323 (unverified) | 0.20 |
| 619 | `cfg_5f77` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=377, direction=both, hold=overnight, stop=3.0, adx_filter=30 | 419/0/227 | 646 | 104.8% | 15.4% | 0.83 | -15.9% | 169 | 1.28 | 79.6% | 331.7 | 6/6 | 1.00 | 0.91 | -0.07 | 4 | 28.5% | 0.62 | 0.73 | 97.8% | 93.3% | 100.2% | 92.2%/64.8% | 16.4 (interpolated) | pass | 0.154 (unverified) | 0.72 |
| 620 | `cfg_2a18` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=377, direction=both, hold=overnight, stop=none, adx_filter=off | 811/0/0 | 811 | 119.0% | 17.0% | 0.83 | -16.5% | 474 | 1.27 | 100.3% | 408.1 | 5/5 | 1.00 | 0.90 | -0.07 | 5 | 67.9% | 0.43 | 0.63 | 107.3% | 98.4% | 102.5% | 101.6%/71.0% | 14.1 (interpolated) | pass | 0.157 (unverified) | 0.61 |
| 621 | `cfg_54cd` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=off | 170/342/271 | 783 | 40.9% | 7.1% | 0.95 | -7.0% | 252 | 1.22 | 25.3% | 400.2 | 6/6 | 1.00 | 0.79 | 0.17 | 4 | 19.0% | 0.50 | 0.45 | 33.3% | 30.4% | 13.4% | 35.2%/22.4% | 6.6 (interpolated) | pass | 0.221 (unverified) | 0.22 |
| 622 | `cfg_4998` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 326/0/559 | 885 | 89.4% | 13.6% | 0.77 | -15.7% | 484 | 1.27 | 71.6% | 452.3 | 6/6 | 1.00 | 0.86 | -0.09 | 4 | 20.9% | 0.61 | 0.78 | 82.9% | 73.5% | 42.2% | 77.2%/53.0% | 10.8 (interpolated) | pass | 0.122 (unverified) | 0.73 |
| 623 | `cfg_87c1` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=34, direction=long, hold=session, stop=none, adx_filter=30 | 305/368/0 | 673 | 39.6% | 6.9% | 0.85 | -7.2% | 282 | 1.22 | 30.1% | 339.5 | 4/4 | 1.00 | 0.90 | -0.05 | 5 | 17.4% | 0.56 | 0.44 | 35.0% | 31.5% | 46.2% | 36.1%/25.6% | 7.7 (interpolated) | pass | 0.165 (unverified) | 0.48 |
| 624 | `cfg_e460` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=377, direction=both, hold=overnight, stop=3.0, adx_filter=20 | 471/0/256 | 727 | 103.7% | 15.3% | 0.80 | -18.9% | 300 | 1.28 | 85.8% | 367.5 | 7/7 | 1.00 | 0.88 | -0.08 | 3 | 27.6% | 0.58 | 0.69 | 102.0% | 95.9% | 92.8% | 90.0%/68.1% | 14.2 (interpolated) | pass | 0.137 (unverified) | 0.90 |
| 625 | `cfg_6313` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=20 | 275/0/348 | 623 | 145.8% | 19.7% | 1.02 | -20.1% | 491 | 1.42 | 76.6% | 313.3 | 7/7 | 1.00 | 0.90 | 0.12 | 5 | 48.2% | 0.67 | 0.43 | 144.7% | 143.1% | 111.5% | 132.3%/99.0% | 20.8 (interpolated) | pass | 0.275 (unverified) | 0.84 |
| 626 | `cfg_456f` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=55, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 107/0/75 | 182 | 56.8% | 9.4% | 0.92 | -16.8% | 208 | 1.48 | 35.2% | 92.0 | 7/7 | 1.00 | 0.82 | 0.10 | 4 | 11.7% | 0.75 | 0.80 | 56.6% | 56.0% | 67.1% | 50.6%/37.2% | n/a (profitable_beyond_25.0x) | pass | 0.208 (unverified) | 0.74 |
| 627 | `cfg_7930` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=377, direction=both, hold=overnight, stop=3.0, adx_filter=30 | 531/0/211 | 742 | 122.1% | 17.3% | 0.93 | -14.8% | 178 | 1.31 | 79.8% | 380.7 | 6/6 | 1.00 | 0.79 | 0.14 | 4 | 34.9% | 0.58 | 0.61 | 117.5% | 101.6% | 115.0% | 100.1%/64.1% | 15.7 (interpolated) | pass | 0.214 (unverified) | 0.74 |
| 628 | `cfg_5d66` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=89, direction=both, hold=session, stop=3.0, adx_filter=off | 1206/916/607 | 2729 | 86.1% | 13.2% | 0.91 | -23.5% | 572 | 1.10 | 75.4% | 1397.0 | 7/7 | 1.00 | 0.90 | 0.01 | 4 | 44.7% | 0.48 | 0.34 | 67.4% | 49.0% | 69.4% | 79.9%/50.7% | 4.2 (interpolated) | pass | 0.201 (unverified) | 0.10 |
| 629 | `cfg_9165` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=233, direction=both, hold=session, stop=none, adx_filter=30 | 482/925/0 | 1407 | 72.9% | 11.6% | 0.86 | -18.2% | 763 | 1.15 | 65.8% | 713.8 | 6/6 | 1.00 | 0.81 | 0.05 | 3 | 21.7% | 0.70 | 0.32 | 66.7% | 60.6% | 101.2% | 78.5%/58.5% | 6.8 (interpolated) | pass | 0.177 (unverified) | 0.17 |
| 630 | `cfg_4051` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=55, direction=both, hold=session, stop=3.0, adx_filter=off | 564/995/351 | 1910 | 75.4% | 11.9% | 0.83 | -23.9% | 812 | 1.11 | 80.8% | 969.3 | 7/7 | 1.00 | 0.86 | -0.04 | 4 | 26.8% | 0.64 | 0.35 | 64.2% | 53.2% | 54.0% | 77.7%/51.3% | 5.2 (interpolated) | pass | 0.160 (unverified) | 0.31 |
| 631 | `cfg_be16` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=377, direction=both, hold=overnight, stop=3.0, adx_filter=off | 577/0/234 | 811 | 127.5% | 17.9% | 0.90 | -15.7% | 195 | 1.29 | 90.3% | 412.1 | 6/6 | 1.00 | 0.78 | 0.12 | 4 | 45.2% | 0.49 | 0.61 | 116.6% | 108.5% | 110.6% | 111.4%/82.2% | 14.0 (interpolated) | pass | 0.194 (unverified) | 0.95 |
| 632 | `cfg_1119` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=233, direction=both, hold=session, stop=3.0, adx_filter=20 | 142/574/475 | 1191 | 55.1% | 9.2% | 0.88 | -13.6% | 569 | 1.15 | 43.7% | 604.8 | 7/7 | 0.86 | 0.91 | -0.03 | 4 | 27.9% | 0.49 | 0.35 | 49.5% | 43.5% | 34.1% | 54.1%/38.8% | 6.1 (interpolated) | pass | 0.180 (unverified) | 0.51 |
| 633 | `cfg_6e9d` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 160/0/367 | 527 | 45.9% | 7.9% | 0.76 | -12.4% | 478 | 1.28 | 31.9% | 266.0 | 6/6 | 1.00 | 0.77 | -0.01 | 4 | 12.2% | 0.72 | 0.79 | 42.1% | 40.1% | 35.5% | 39.9%/28.6% | 11.1 (interpolated) | pass | 0.114 (unverified) | 0.74 |
| 634 | `cfg_a440` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=377, direction=long, hold=session, stop=3.0, adx_filter=30 | 169/290/147 | 606 | 35.3% | 6.2% | 0.96 | -5.8% | 223 | 1.28 | 20.8% | 302.8 | 5/5 | 1.00 | 0.95 | 0.02 | 4 | 22.4% | 0.36 | 0.46 | 32.4% | 30.4% | 27.0% | 30.5%/23.3% | 8.1 (interpolated) | pass | 0.230 (unverified) | -0.24 |
| 635 | `cfg_fada` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=off | 1487/0/874 | 2361 | 125.0% | 17.6% | 0.95 | -22.4% | 451 | 1.20 | 86.2% | 1191.7 | 5/5 | 0.80 | 0.75 | 0.20 | 5 | 51.7% | 0.59 | 0.41 | 104.2% | 80.8% | 120.8% | 103.2%/72.0% | 5.5 (interpolated) | pass | 0.228 (unverified) | 0.49 |
| 636 | `cfg_f50f` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=off | 6/129/109 | 244 | 21.3% | 3.9% | 0.96 | -3.6% | 240 | 1.43 | 9.3% | 121.5 | 5/5 | 1.00 | 0.83 | 0.13 | 4 | 11.8% | 0.45 | 0.51 | 21.0% | 20.4% | 31.1% | 19.1%/13.6% | 12.5 (interpolated) | pass | 0.217 (unverified) | -0.26 |
| 637 | `cfg_dc80` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 121/411/423 | 955 | 42.2% | 7.3% | 0.83 | -9.7% | 799 | 1.18 | 31.6% | 480.8 | 6/6 | 1.00 | 0.71 | 0.12 | 3 | 7.4% | 0.83 | 0.44 | 39.2% | 30.6% | 45.3% | 37.1%/25.1% | 6.0 (interpolated) | pass | 0.150 (unverified) | 0.55 |
| 638 | `cfg_a928` | timeframe=5min, ma_type=EMA, fast_length=2, slow_length=233, direction=long, hold=session, stop=3.0, adx_filter=off | 704/403/247 | 1354 | 42.2% | 7.3% | 0.84 | -9.0% | 372 | 1.16 | 32.3% | 687.5 | 6/6 | 1.00 | 0.81 | 0.03 | 4 | 23.2% | 0.45 | 0.44 | 33.9% | 24.8% | 17.3% | 37.3%/23.8% | 4.6 (interpolated) | pass | 0.157 (unverified) | 0.25 |
| 639 | `cfg_eab4` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=55, direction=both, hold=session, stop=1.5, adx_filter=off | 89/575/609 | 1273 | 46.7% | 8.0% | 0.79 | -15.8% | 804 | 1.13 | 42.8% | 651.8 | 6/6 | 1.00 | 0.48 | 0.31 | 3 | 16.1% | 0.66 | 0.49 | 35.1% | 32.8% | 6.4% | 44.3%/28.7% | 4.8 (interpolated) | pass | 0.130 (unverified) | 0.21 |
| 640 | `cfg_c08f` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=34, direction=long, hold=session, stop=3.0, adx_filter=off | 226/579/265 | 1070 | 55.5% | 9.2% | 0.82 | -11.2% | 372 | 1.15 | 45.7% | 540.3 | 6/6 | 1.00 | 0.74 | 0.08 | 5 | 29.4% | 0.40 | 0.48 | 50.4% | 41.2% | 48.4% | 49.8%/31.9% | 6.5 (interpolated) | pass | 0.143 (unverified) | 0.33 |
| 641 | `cfg_51ff` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=both, hold=session, stop=3.0, adx_filter=20 | 216/605/492 | 1313 | 65.9% | 10.7% | 0.95 | -12.7% | 343 | 1.16 | 46.3% | 669.4 | 8/8 | 1.00 | 0.85 | 0.10 | 5 | 30.7% | 0.53 | 0.30 | 55.9% | 49.9% | 26.8% | 62.7%/44.7% | 6.1 (interpolated) | pass | 0.224 (unverified) | 0.32 |
| 642 | `cfg_27ab` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 250/0/658 | 908 | 84.2% | 13.0% | 1.03 | -8.8% | 260 | 1.27 | 41.1% | 460.8 | 6/6 | 0.83 | 0.81 | 0.22 | 4 | 49.6% | 0.32 | 0.57 | 78.9% | 76.0% | 39.3% | 74.4%/55.3% | 10.3 (interpolated) | pass | 0.283 (unverified) | 0.13 |
| 643 | `cfg_aaec` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=34, direction=both, hold=overnight, stop=1.5, adx_filter=off | 1132/0/523 | 1655 | 124.9% | 17.6% | 0.91 | -20.7% | 346 | 1.19 | 94.7% | 829.7 | 5/5 | 1.00 | 0.87 | 0.04 | 4 | 52.2% | 0.58 | 0.48 | 107.8% | 99.6% | 125.6% | 103.2%/71.8% | 7.2 (interpolated) | pass | 0.206 (unverified) | 0.69 |
| 644 | `cfg_1d18` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 68/0/153 | 221 | 46.3% | 7.9% | 0.81 | -10.2% | 465 | 1.44 | 33.0% | 111.7 | 7/7 | 1.00 | 0.56 | 0.24 | 4 | 24.9% | 0.38 | 0.91 | 45.3% | 43.8% | 31.0% | 44.5%/33.2% | n/a (profitable_beyond_25.0x) | pass | 0.139 (unverified) | 0.32 |
| 645 | `cfg_fde4` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=233, direction=long, hold=overnight, stop=1.5, adx_filter=off | 173/0/109 | 282 | 63.1% | 10.3% | 0.81 | -11.5% | 207 | 1.53 | 52.7% | 143.8 | 6/6 | 1.00 | 0.79 | 0.02 | 3 | 13.7% | 0.73 | 0.70 | 62.5% | 61.5% | 44.1% | 53.9%/41.6% | 24.0 (interpolated) | pass | 0.146 (unverified) | 1.00 |
| 646 | `cfg_361e` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=off | 386/0/841 | 1227 | 81.7% | 12.7% | 0.83 | -17.6% | 459 | 1.21 | 64.5% | 621.2 | 5/5 | 1.00 | 0.66 | 0.16 | 5 | 37.1% | 0.55 | 0.58 | 69.6% | 63.5% | 51.5% | 69.4%/43.1% | 7.4 (interpolated) | pass | 0.151 (unverified) | 0.82 |
| 647 | `cfg_79bf` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=34, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 485/0/753 | 1238 | 74.3% | 11.8% | 1.09 | -12.3% | 241 | 1.23 | 32.2% | 632.6 | 4/4 | 1.00 | 0.77 | 0.32 | 4 | 44.8% | 0.40 | 0.45 | 65.6% | 53.5% | 65.5% | 61.6%/44.9% | 6.9 (interpolated) | pass | 0.333 (unverified) | 0.20 |
| 648 | `cfg_0b97` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=55, direction=both, hold=overnight, stop=1.5, adx_filter=off | 253/0/446 | 699 | 87.2% | 13.4% | 0.80 | -22.8% | 411 | 1.24 | 72.8% | 353.9 | 6/6 | 1.00 | 0.49 | 0.31 | 5 | 45.8% | 0.47 | 0.53 | 78.6% | 77.0% | 70.9% | 78.9%/59.1% | 12.6 (interpolated) | pass | 0.139 (unverified) | 0.45 |
| 649 | `cfg_4dbc` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=off | 223/0/684 | 907 | 66.6% | 10.8% | 0.75 | -16.6% | 306 | 1.25 | 55.1% | 455.4 | 5/5 | 1.00 | 0.98 | -0.22 | 5 | 39.2% | 0.41 | 0.53 | 64.7% | 56.5% | 96.9% | 58.0%/43.4% | 9.2 (interpolated) | pass | 0.120 (unverified) | 0.46 |
| 650 | `cfg_4e95` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=377, direction=both, hold=overnight, stop=3.0, adx_filter=off | 230/0/70 | 300 | 127.5% | 17.9% | 0.87 | -21.9% | 266 | 1.49 | 97.8% | 155.3 | 6/6 | 1.00 | 0.78 | 0.09 | 4 | 57.8% | 0.45 | 0.77 | 125.4% | 115.0% | 84.5% | 106.9%/80.4% | n/a (profitable_beyond_25.0x) | pass | 0.179 (unverified) | 0.54 |
| 651 | `cfg_e88b` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=off | 211/0/144 | 355 | 62.4% | 10.2% | 0.82 | -11.5% | 267 | 1.42 | 48.5% | 180.3 | 5/5 | 1.00 | 0.82 | -0.00 | 3 | 22.0% | 0.54 | 0.90 | 57.1% | 56.8% | 52.0% | 55.1%/40.3% | 18.7 (interpolated) | pass | 0.151 (unverified) | 1.19 |
| 652 | `cfg_eff1` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=off | 176/0/485 | 661 | 125.2% | 17.6% | 1.00 | -11.4% | 195 | 1.50 | 62.8% | 338.9 | 5/5 | 1.00 | 0.91 | 0.09 | 5 | 62.2% | 0.50 | 0.57 | 124.0% | 116.7% | 79.4% | 112.6%/88.6% | 17.6 (interpolated) | pass | 0.260 (unverified) | 0.91 |
| 653 | `cfg_2382` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=89, direction=both, hold=overnight, stop=3.0, adx_filter=20 | 616/0/109 | 725 | 97.0% | 14.5% | 0.82 | -16.9% | 491 | 1.25 | 92.1% | 366.8 | 8/8 | 0.88 | 0.85 | -0.04 | 4 | 48.6% | 0.50 | 0.59 | 93.1% | 90.9% | 89.8% | 85.7%/59.4% | 13.3 (interpolated) | pass | 0.149 (unverified) | 0.52 |
| 654 | `cfg_bb99` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 269/460/433 | 1162 | 54.9% | 9.1% | 0.96 | -8.4% | 547 | 1.19 | 36.0% | 586.5 | 5/5 | 1.00 | 0.72 | 0.24 | 4 | 14.1% | 0.74 | 0.35 | 46.2% | 42.9% | 29.8% | 47.6%/32.3% | 5.8 (interpolated) | pass | 0.231 (unverified) | 0.66 |
| 655 | `cfg_4a9c` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=long, hold=session, stop=1.5, adx_filter=off | 19/232/432 | 683 | 28.4% | 5.1% | 0.85 | -7.8% | 379 | 1.23 | 16.5% | 343.9 | 5/5 | 1.00 | 0.82 | 0.03 | 4 | 16.9% | 0.39 | 0.52 | 26.2% | 23.4% | 23.6% | 26.1%/19.5% | 6.1 (interpolated) | pass | 0.150 (unverified) | 0.15 |
| 656 | `cfg_8f08` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=89, direction=both, hold=session, stop=3.0, adx_filter=off | 793/887/669 | 2349 | 80.0% | 12.5% | 0.90 | -19.3% | 775 | 1.11 | 70.8% | 1202.8 | 7/7 | 1.00 | 0.77 | 0.12 | 3 | 23.3% | 0.71 | 0.34 | 64.3% | 50.3% | 52.0% | 73.3%/49.5% | 4.5 (interpolated) | pass | 0.192 (unverified) | 0.47 |
| 657 | `cfg_fa49` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=20 | 61/273/285 | 619 | 33.4% | 5.9% | 0.83 | -12.6% | 644 | 1.22 | 21.2% | 310.5 | 7/7 | 1.00 | 0.75 | 0.08 | 3 | 2.8% | 0.91 | 0.42 | 32.4% | 31.3% | 24.8% | 30.5%/22.1% | 7.3 (interpolated) | pass | 0.147 (unverified) | 0.01 |
| 658 | `cfg_30a8` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 170/0/239 | 409 | 50.7% | 8.5% | 0.79 | -13.0% | 525 | 1.30 | 35.3% | 205.5 | 6/6 | 1.00 | 0.75 | 0.04 | 3 | 18.9% | 0.55 | 0.63 | 46.6% | 45.0% | 49.5% | 43.7%/31.6% | 15.6 (interpolated) | pass | 0.131 (unverified) | 0.80 |
| 659 | `cfg_a6ce` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=20 | 25/159/146 | 330 | 24.9% | 4.6% | 0.90 | -4.5% | 259 | 1.34 | 12.0% | 165.2 | 7/7 | 1.00 | 0.86 | 0.04 | 4 | 12.0% | 0.52 | 0.47 | 23.8% | 22.9% | 20.5% | 23.3%/17.7% | 10.5 (interpolated) | pass | 0.180 (unverified) | -0.14 |
| 660 | `cfg_30c9` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=55, direction=both, hold=overnight, stop=3.0, adx_filter=30 | 775/0/369 | 1144 | 86.6% | 13.3% | 0.95 | -15.2% | 172 | 1.18 | 50.1% | 586.6 | 7/7 | 0.86 | 0.66 | 0.29 | 5 | 43.3% | 0.35 | 0.46 | 79.2% | 66.4% | 76.9% | 71.4%/51.6% | 8.7 (interpolated) | pass | 0.228 (unverified) | 0.39 |
| 661 | `cfg_e61f` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=both, hold=overnight, stop=3.0, adx_filter=30 | 239/0/250 | 489 | 90.3% | 13.7% | 0.78 | -17.4% | 270 | 1.31 | 75.3% | 248.0 | 6/6 | 1.00 | 0.91 | -0.13 | 4 | 34.8% | 0.48 | 0.76 | 87.5% | 83.3% | 90.4% | 82.9%/53.5% | 18.9 (interpolated) | pass | 0.127 (unverified) | 0.89 |
| 662 | `cfg_8827` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=377, direction=both, hold=overnight, stop=3.0, adx_filter=off | 393/0/53 | 446 | 106.9% | 15.7% | 0.79 | -20.2% | 281 | 1.38 | 98.7% | 231.0 | 5/5 | 1.00 | 0.77 | 0.02 | 4 | 43.0% | 0.51 | 0.76 | 92.5% | 91.4% | 104.3% | 89.1%/57.7% | 23.6 (interpolated) | pass | 0.139 (unverified) | 0.56 |
| 663 | `cfg_dcb4` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=377, direction=long, hold=session, stop=1.5, adx_filter=off | 10/126/225 | 361 | 27.2% | 4.9% | 1.04 | -3.2% | 178 | 1.44 | 9.4% | 180.7 | 4/4 | 1.00 | 0.56 | 0.49 | 5 | 15.5% | 0.43 | 0.52 | 26.3% | 24.9% | 28.4% | 23.7%/16.5% | 10.2 (interpolated) | pass | 0.275 (unverified) | 0.55 |
| 664 | `cfg_98ed` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=20 | 42/268/534 | 844 | 31.1% | 5.6% | 0.78 | -7.3% | 363 | 1.19 | 21.0% | 422.7 | 6/6 | 1.00 | 0.83 | -0.05 | 5 | 13.5% | 0.57 | 0.49 | 27.5% | 23.9% | 25.8% | 29.7%/23.1% | 5.6 (interpolated) | pass | 0.119 (unverified) | 1.05 |
| 665 | `cfg_052f` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=34, direction=long, hold=overnight, stop=none, adx_filter=off | 502/0/0 | 502 | 87.0% | 13.3% | 0.85 | -20.4% | 334 | 1.25 | 57.3% | 254.4 | 5/5 | 1.00 | 0.72 | 0.13 | 4 | 19.6% | 0.75 | 0.60 | 80.5% | 78.8% | 79.2% | 74.7%/54.2% | 17.5 (interpolated) | pass | 0.169 (unverified) | 0.49 |
| 666 | `cfg_828e` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=377, direction=both, hold=overnight, stop=3.0, adx_filter=off | 412/0/271 | 683 | 115.7% | 16.6% | 0.87 | -17.4% | 490 | 1.31 | 87.5% | 342.3 | 6/6 | 1.00 | 0.79 | 0.08 | 4 | 68.3% | 0.41 | 0.63 | 105.0% | 102.6% | 150.6% | 94.5%/69.4% | 15.6 (interpolated) | pass | 0.175 (unverified) | 0.53 |
| 667 | `cfg_b7fa` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=233, direction=long, hold=session, stop=3.0, adx_filter=off | 172/326/113 | 611 | 33.1% | 5.9% | 0.79 | -7.8% | 200 | 1.20 | 26.8% | 309.5 | 6/6 | 1.00 | 0.71 | 0.08 | 5 | 21.8% | 0.31 | 0.53 | 30.9% | 28.9% | 14.0% | 25.3%/17.4% | 7.4 (interpolated) | pass | 0.129 (unverified) | -0.05 |
| 668 | `cfg_c7f2` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=377, direction=both, hold=overnight, stop=3.0, adx_filter=30 | 244/0/249 | 493 | 90.0% | 13.7% | 0.83 | -14.6% | 493 | 1.35 | 74.9% | 248.9 | 6/6 | 1.00 | 0.81 | 0.02 | 4 | 35.5% | 0.61 | 0.64 | 88.1% | 87.1% | 114.4% | 78.4%/49.9% | 18.1 (interpolated) | pass | 0.157 (unverified) | 0.24 |
| 669 | `cfg_986d` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=233, direction=long, hold=session, stop=3.0, adx_filter=off | 88/301/116 | 505 | 34.4% | 6.1% | 0.86 | -4.8% | 198 | 1.24 | 24.1% | 256.8 | 7/7 | 1.00 | 0.73 | 0.14 | 5 | 23.2% | 0.29 | 0.47 | 32.5% | 29.6% | 11.5% | 25.7%/16.2% | 8.8 (interpolated) | pass | 0.165 (unverified) | 0.05 |
| 670 | `cfg_c785` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=off | 46/244/514 | 804 | 35.1% | 6.2% | 0.88 | -6.1% | 307 | 1.21 | 19.4% | 402.1 | 5/5 | 1.00 | 0.72 | 0.16 | 4 | 20.4% | 0.40 | 0.43 | 30.6% | 27.7% | 42.9% | 31.1%/23.6% | 6.3 (interpolated) | pass | 0.174 (unverified) | 0.58 |
| 671 | `cfg_d31a` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 249/374/328 | 951 | 44.6% | 7.7% | 0.93 | -9.3% | 566 | 1.19 | 29.6% | 477.9 | 5/5 | 1.00 | 0.76 | 0.16 | 4 | 12.8% | 0.71 | 0.38 | 36.8% | 32.7% | 41.2% | 41.6%/28.5% | 6.3 (interpolated) | pass | 0.206 (unverified) | 0.11 |
| 672 | `cfg_ccf8` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=20 | 149/259/217 | 625 | 38.9% | 6.8% | 0.95 | -15.2% | 637 | 1.25 | 20.5% | 311.3 | 5/5 | 1.00 | 0.72 | 0.23 | 4 | 6.3% | 0.84 | 0.41 | 33.4% | 29.6% | 51.3% | 32.3%/23.2% | 8.2 (interpolated) | pass | 0.223 (unverified) | 0.77 |
| 673 | `cfg_4847` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=34, direction=long, hold=session, stop=1.5, adx_filter=off | 27/303/295 | 625 | 37.3% | 6.6% | 0.92 | -8.1% | 251 | 1.25 | 22.1% | 313.9 | 4/4 | 1.00 | 0.62 | 0.30 | 4 | 21.2% | 0.43 | 0.38 | 34.1% | 31.0% | 7.6% | 32.9%/23.7% | 7.9 (interpolated) | pass | 0.202 (unverified) | 0.42 |
| 674 | `cfg_1cab` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=34, direction=long, hold=session, stop=1.5, adx_filter=off | 99/437/455 | 991 | 38.4% | 6.7% | 0.77 | -11.9% | 326 | 1.15 | 32.6% | 498.6 | 5/5 | 1.00 | 1.02 | -0.25 | 5 | 25.3% | 0.34 | 0.50 | 33.0% | 28.1% | 31.5% | 33.4%/24.2% | 5.5 (interpolated) | pass | 0.120 (unverified) | 0.32 |
| 675 | `cfg_2e8a` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 37/0/115 | 152 | 79.9% | 12.5% | 0.85 | -11.5% | 218 | 1.84 | 63.7% | 76.5 | 5/5 | 1.00 | 0.73 | 0.12 | 5 | 45.5% | 0.35 | 0.69 | 79.2% | 78.5% | 74.9% | 71.8%/50.4% | n/a (profitable_beyond_25.0x) | pass | 0.168 (unverified) | 0.52 |
| 676 | `cfg_e2f6` | timeframe=5min, ma_type=SMA, fast_length=2, slow_length=89, direction=long, hold=session, stop=3.0, adx_filter=off | 1228/537/325 | 2090 | 52.8% | 8.9% | 0.82 | -10.6% | 287 | 1.11 | 47.4% | 1059.6 | 6/6 | 1.00 | 0.70 | 0.12 | 5 | 33.7% | 0.32 | 0.47 | 38.4% | 30.1% | 36.1% | 49.1%/31.4% | 3.8 (interpolated) | pass | 0.148 (unverified) | 0.01 |
| 677 | `cfg_773a` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=off | 44/180/162 | 386 | 31.8% | 5.7% | 1.03 | -4.8% | 129 | 1.38 | 13.5% | 194.1 | 6/6 | 1.00 | 0.88 | 0.15 | 4 | 15.5% | 0.51 | 0.38 | 28.6% | 27.3% | 14.9% | 26.8%/20.0% | 10.8 (interpolated) | pass | 0.272 (unverified) | -0.20 |
| 678 | `cfg_3f76` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=55, direction=long, hold=session, stop=3.0, adx_filter=20 | 215/468/364 | 1047 | 47.6% | 8.1% | 0.87 | -10.3% | 414 | 1.17 | 34.7% | 529.9 | 7/7 | 1.00 | 0.73 | 0.14 | 4 | 26.4% | 0.44 | 0.46 | 43.9% | 40.7% | 25.4% | 44.4%/33.5% | 6.6 (interpolated) | pass | 0.171 (unverified) | 0.61 |
| 679 | `cfg_6080` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=89, direction=both, hold=overnight, stop=3.0, adx_filter=off | 692/0/135 | 827 | 128.1% | 17.9% | 0.86 | -19.7% | 491 | 1.27 | 98.8% | 418.5 | 7/7 | 1.00 | 0.76 | 0.10 | 4 | 41.6% | 0.50 | 0.49 | 126.5% | 120.0% | 151.6% | 122.4%/92.0% | 14.5 (interpolated) | pass | 0.174 (unverified) | 0.51 |
| 680 | `cfg_939c` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=20 | 157/325/627 | 1109 | 34.5% | 6.1% | 0.77 | -8.7% | 407 | 1.16 | 24.9% | 559.0 | 7/7 | 1.00 | 0.81 | -0.04 | 4 | 7.3% | 0.75 | 0.59 | 27.5% | 24.9% | 28.3% | 30.8%/21.5% | 4.8 (interpolated) | pass | 0.114 (unverified) | 0.46 |
| 681 | `cfg_7220` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 311/0/766 | 1077 | 70.3% | 11.2% | 0.77 | -16.4% | 460 | 1.20 | 57.0% | 546.3 | 6/6 | 1.00 | 0.67 | 0.09 | 5 | 40.2% | 0.43 | 0.63 | 67.4% | 61.5% | 24.8% | 67.3%/45.6% | 8.5 (interpolated) | pass | 0.122 (unverified) | 0.53 |
| 682 | `cfg_8f99` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=89, direction=both, hold=session, stop=1.5, adx_filter=off | 862/720/1374 | 2956 | 73.9% | 11.7% | 0.91 | -12.0% | 365 | 1.12 | 56.8% | 1486.8 | 6/6 | 1.00 | 0.93 | -0.02 | 5 | 26.1% | 0.65 | 0.33 | 53.5% | 44.2% | 89.2% | 67.3%/45.8% | 3.6 (interpolated) | pass | 0.200 (unverified) | 0.25 |
| 683 | `cfg_b552` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=both, hold=overnight, stop=3.0, adx_filter=20 | 319/0/271 | 590 | 93.8% | 14.2% | 0.76 | -20.0% | 219 | 1.27 | 81.9% | 298.6 | 7/7 | 1.00 | 0.84 | -0.08 | 4 | 21.0% | 0.64 | 0.77 | 91.8% | 89.2% | 68.0% | 89.9%/60.9% | 17.5 (interpolated) | pass | 0.118 (unverified) | 0.99 |
| 684 | `cfg_53b9` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=off | 39/0/121 | 160 | 74.8% | 11.8% | 0.79 | -12.5% | 219 | 1.76 | 64.6% | 80.6 | 4/4 | 1.00 | 0.82 | -0.03 | 5 | 47.8% | 0.35 | 0.75 | 74.0% | 73.3% | 70.1% | 65.0%/43.5% | n/a (profitable_beyond_25.0x) | pass | 0.139 (unverified) | 0.50 |
| 685 | `cfg_5fd2` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=89, direction=both, hold=session, stop=1.5, adx_filter=off | 50/420/429 | 899 | 54.1% | 9.0% | 1.04 | -7.7% | 378 | 1.23 | 31.0% | 453.8 | 6/6 | 1.00 | 0.70 | 0.34 | 4 | 12.8% | 0.76 | 0.31 | 49.9% | 44.5% | 16.3% | 49.6%/35.7% | 7.8 (interpolated) | pass | 0.287 (unverified) | 0.35 |
| 686 | `cfg_0cb6` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=377, direction=long, hold=session, stop=3.0, adx_filter=off | 68/250/82 | 400 | 32.9% | 5.9% | 0.89 | -7.0% | 231 | 1.28 | 20.2% | 202.7 | 6/6 | 1.00 | 0.82 | 0.07 | 5 | 19.3% | 0.41 | 0.47 | 31.2% | 29.9% | 13.0% | 27.5%/17.7% | 10.6 (interpolated) | pass | 0.184 (unverified) | 0.23 |
| 687 | `cfg_3de8` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=off | 18/152/136 | 306 | 22.4% | 4.1% | 0.89 | -4.1% | 198 | 1.35 | 11.4% | 152.6 | 6/6 | 1.00 | 0.82 | 0.08 | 4 | 11.3% | 0.44 | 0.52 | 21.7% | 20.5% | 19.3% | 18.6%/13.7% | 10.5 (interpolated) | pass | 0.173 (unverified) | 0.23 |
| 688 | `cfg_8c1d` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=off | 165/358/720 | 1243 | 39.1% | 6.8% | 0.82 | -9.8% | 99 | 1.15 | 27.2% | 630.1 | 6/6 | 0.83 | 0.51 | 0.31 | 4 | 22.7% | 0.40 | 0.50 | 30.8% | 26.2% | 6.6% | 32.3%/22.9% | 4.7 (interpolated) | pass | 0.138 (unverified) | 0.51 |
| 689 | `cfg_7474` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 76/0/197 | 273 | 110.3% | 16.0% | 0.87 | -14.2% | 148 | 1.64 | 69.8% | 138.4 | 7/7 | 1.00 | 0.73 | 0.14 | 5 | 40.2% | 0.51 | 0.63 | 103.0% | 101.9% | 102.2% | 92.3%/66.4% | n/a (profitable_beyond_25.0x) | pass | 0.177 (unverified) | 0.43 |
| 690 | `cfg_7c0f` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=377, direction=long, hold=session, stop=3.0, adx_filter=off | 96/234/81 | 411 | 26.1% | 4.8% | 0.76 | -7.6% | 338 | 1.23 | 19.3% | 207.7 | 6/6 | 1.00 | 0.67 | 0.09 | 5 | 14.8% | 0.42 | 0.54 | 22.9% | 21.2% | 19.0% | 20.7%/12.2% | 8.5 (interpolated) | pass | 0.116 (unverified) | -0.09 |
| 691 | `cfg_835e` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=89, direction=long, hold=overnight, stop=none, adx_filter=30 | 172/0/0 | 172 | 58.6% | 9.7% | 0.84 | -14.5% | 257 | 1.46 | 42.8% | 86.3 | 6/6 | 1.00 | 0.71 | 0.12 | 4 | 11.1% | 0.78 | 0.83 | 54.8% | 51.7% | 54.4% | 48.2%/33.2% | n/a (profitable_beyond_25.0x) | pass | 0.158 (unverified) | 0.71 |
| 692 | `cfg_3433` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=off | 689/0/908 | 1597 | 135.3% | 18.7% | 1.02 | -16.5% | 200 | 1.23 | 78.3% | 812.8 | 6/6 | 0.83 | 0.72 | 0.29 | 5 | 76.2% | 0.44 | 0.43 | 119.3% | 109.5% | 133.6% | 111.7%/87.5% | 8.2 (interpolated) | pass | 0.278 (unverified) | 0.61 |
| 693 | `cfg_5a1a` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=377, direction=long, hold=session, stop=1.5, adx_filter=30 | 8/101/72 | 181 | 20.5% | 3.8% | 1.01 | -3.2% | 338 | 1.55 | 7.3% | 90.2 | 5/5 | 1.00 | 0.86 | 0.15 | 4 | 10.4% | 0.49 | 0.52 | 19.3% | 18.7% | 14.4% | 16.2%/12.8% | 16.0 (interpolated) | pass | 0.255 (unverified) | -0.33 |
| 694 | `cfg_40bd` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=89, direction=both, hold=session, stop=1.5, adx_filter=20 | 150/504/1074 | 1728 | 48.3% | 8.2% | 0.79 | -13.5% | 397 | 1.12 | 37.3% | 880.1 | 7/7 | 1.00 | 0.77 | 0.02 | 4 | 22.2% | 0.54 | 0.46 | 35.1% | 32.1% | 47.1% | 45.3%/27.4% | 4.2 (interpolated) | pass | 0.127 (unverified) | 0.47 |
| 695 | `cfg_563f` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=377, direction=long, hold=session, stop=1.5, adx_filter=off | 2/87/77 | 166 | 15.3% | 2.9% | 0.83 | -4.0% | 564 | 1.48 | 6.3% | 81.5 | 4/4 | 1.00 | 0.80 | 0.03 | 4 | 5.9% | 0.61 | 0.63 | 14.7% | 14.3% | 10.2% | 13.2%/9.2% | 15.1 (interpolated) | pass | 0.137 (unverified) | -0.24 |
| 696 | `cfg_50c8` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=377, direction=long, hold=session, stop=3.0, adx_filter=30 | 126/283/150 | 559 | 34.4% | 6.1% | 0.98 | -7.0% | 311 | 1.29 | 20.3% | 278.4 | 6/6 | 1.00 | 0.89 | 0.09 | 4 | 20.7% | 0.40 | 0.46 | 31.5% | 28.9% | 19.9% | 30.1%/24.0% | 8.5 (interpolated) | pass | 0.237 (unverified) | -0.20 |
| 697 | `cfg_9a2d` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=off | 86/0/204 | 290 | 114.1% | 16.5% | 0.88 | -14.3% | 179 | 1.60 | 71.8% | 147.1 | 6/6 | 1.00 | 0.63 | 0.25 | 4 | 37.2% | 0.56 | 0.61 | 113.2% | 112.3% | 112.3% | 100.1%/70.2% | n/a (profitable_beyond_25.0x) | pass | 0.184 (unverified) | 0.45 |
| 698 | `cfg_be6d` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=89, direction=both, hold=session, stop=none, adx_filter=30 | 547/868/0 | 1415 | 68.7% | 11.0% | 0.83 | -15.0% | 400 | 1.13 | 64.7% | 722.3 | 5/5 | 1.00 | 0.68 | 0.15 | 3 | 27.1% | 0.61 | 0.33 | 58.0% | 53.4% | 93.0% | 64.7%/46.8% | 6.5 (interpolated) | pass | 0.156 (unverified) | 0.14 |
| 699 | `cfg_2f24` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=144, direction=both, hold=session, stop=3.0, adx_filter=off | 453/719/236 | 1408 | 61.7% | 10.1% | 0.83 | -12.1% | 327 | 1.13 | 60.0% | 713.4 | 7/7 | 1.00 | 0.72 | 0.12 | 5 | 22.9% | 0.63 | 0.36 | 56.7% | 48.8% | 29.9% | 57.0%/34.9% | 5.4 (interpolated) | pass | 0.154 (unverified) | 0.39 |
| 700 | `cfg_3e36` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=34, direction=long, hold=session, stop=1.5, adx_filter=off | 164/469/474 | 1107 | 58.5% | 9.7% | 1.02 | -9.1% | 289 | 1.19 | 35.4% | 559.3 | 5/5 | 1.00 | 0.78 | 0.23 | 5 | 39.7% | 0.26 | 0.39 | 53.8% | 49.0% | 33.5% | 55.7%/40.2% | 7.0 (interpolated) | pass | 0.269 (unverified) | 0.66 |
| 701 | `cfg_0173` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=20 | 511/0/354 | 865 | 94.2% | 14.2% | 0.77 | -19.6% | 581 | 1.25 | 82.7% | 435.3 | 8/8 | 1.00 | 0.91 | -0.13 | 4 | 31.2% | 0.67 | 0.54 | 81.0% | 73.8% | 100.8% | 81.4%/52.6% | 11.0 (interpolated) | pass | 0.126 (unverified) | 0.71 |
| 702 | `cfg_8d7f` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=off | 86/0/178 | 264 | 93.8% | 14.2% | 0.76 | -21.4% | 276 | 1.50 | 79.3% | 132.8 | 5/5 | 1.00 | 0.67 | 0.09 | 5 | 26.4% | 0.67 | 0.87 | 93.0% | 92.0% | 73.6% | 87.1%/63.2% | n/a (profitable_beyond_25.0x) | pass | 0.121 (unverified) | 0.42 |
| 703 | `cfg_a0ba` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=377, direction=both, hold=overnight, stop=3.0, adx_filter=30 | 442/0/203 | 645 | 93.3% | 14.1% | 0.85 | -14.9% | 493 | 1.33 | 77.3% | 329.0 | 6/6 | 1.00 | 0.87 | -0.02 | 4 | 39.3% | 0.58 | 0.63 | 86.9% | 78.3% | 102.7% | 78.6%/52.2% | 14.3 (interpolated) | pass | 0.167 (unverified) | 0.29 |
| 704 | `cfg_2e08` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=34, direction=both, hold=overnight, stop=none, adx_filter=off | 1118/0/0 | 1118 | 113.8% | 16.4% | 0.83 | -20.4% | 296 | 1.15 | 102.9% | 568.8 | 5/5 | 1.00 | 0.72 | 0.10 | 4 | 41.4% | 0.51 | 0.60 | 95.7% | 92.3% | 92.4% | 93.7%/64.6% | 9.9 (interpolated) | pass | 0.157 (unverified) | 0.38 |
| 705 | `cfg_6181` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=233, direction=long, hold=session, stop=3.0, adx_filter=30 | 62/276/186 | 524 | 32.8% | 5.8% | 0.99 | -5.1% | 234 | 1.29 | 19.6% | 261.8 | 6/6 | 1.00 | 0.88 | 0.11 | 5 | 18.8% | 0.43 | 0.39 | 31.0% | 26.8% | 20.5% | 27.2%/19.7% | 8.7 (interpolated) | pass | 0.248 (unverified) | -0.18 |
| 706 | `cfg_37d2` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=89, direction=both, hold=session, stop=1.5, adx_filter=20 | 274/576/1152 | 2002 | 49.6% | 8.4% | 0.77 | -13.0% | 393 | 1.11 | 42.9% | 1016.6 | 7/7 | 1.00 | 0.79 | -0.02 | 4 | 25.8% | 0.48 | 0.44 | 39.2% | 29.0% | 61.6% | 49.2%/34.3% | 3.7 (interpolated) | pass | 0.120 (unverified) | 0.26 |
| 707 | `cfg_8ad3` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=off | 38/227/478 | 743 | 35.8% | 6.3% | 0.90 | -6.5% | 372 | 1.25 | 18.3% | 370.0 | 4/4 | 1.00 | 0.84 | 0.06 | 4 | 12.3% | 0.66 | 0.45 | 32.8% | 29.9% | 38.5% | 32.7%/24.5% | 7.1 (interpolated) | pass | 0.178 (unverified) | 0.57 |
| 708 | `cfg_2eef` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=89, direction=both, hold=session, stop=3.0, adx_filter=20 | 411/793/614 | 1818 | 59.4% | 9.8% | 0.77 | -20.7% | 745 | 1.11 | 60.5% | 928.1 | 7/7 | 1.00 | 0.68 | 0.08 | 4 | 28.3% | 0.52 | 0.37 | 46.9% | 41.9% | 49.9% | 58.6%/35.9% | 4.6 (interpolated) | pass | 0.124 (unverified) | 0.59 |
| 709 | `cfg_e3b0` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=89, direction=both, hold=overnight, stop=none, adx_filter=20 | 725/0/0 | 725 | 112.1% | 16.2% | 0.87 | -19.5% | 518 | 1.28 | 94.2% | 367.3 | 7/7 | 1.00 | 0.82 | 0.05 | 4 | 57.1% | 0.49 | 0.59 | 107.8% | 96.9% | 90.8% | 100.3%/63.0% | 14.9 (interpolated) | pass | 0.178 (unverified) | 0.50 |
| 710 | `cfg_3201` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=off | 96/0/212 | 308 | 87.6% | 13.4% | 0.77 | -14.5% | 383 | 1.47 | 69.1% | 155.5 | 6/6 | 1.00 | 0.67 | 0.10 | 4 | 20.0% | 0.71 | 0.70 | 87.1% | 83.8% | 124.8% | 81.1%/53.3% | n/a (profitable_beyond_25.0x) | pass | 0.124 (unverified) | 0.34 |
| 711 | `cfg_25d1` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=89, direction=both, hold=session, stop=1.5, adx_filter=20 | 101/438/448 | 987 | 39.6% | 6.9% | 0.79 | -10.3% | 555 | 1.16 | 33.0% | 495.8 | 7/7 | 1.00 | 0.66 | 0.13 | 4 | 9.3% | 0.77 | 0.45 | 35.7% | 29.9% | 22.6% | 36.7%/30.0% | 5.8 (interpolated) | pass | 0.128 (unverified) | 0.03 |
| 712 | `cfg_f056` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 160/0/130 | 290 | 57.4% | 9.5% | 0.83 | -11.6% | 264 | 1.48 | 43.6% | 146.6 | 6/6 | 1.00 | 0.76 | 0.07 | 3 | 17.3% | 0.59 | 0.90 | 57.0% | 55.7% | 47.0% | 52.6%/40.9% | 22.6 (interpolated) | pass | 0.153 (unverified) | 0.93 |
| 713 | `cfg_b3ce` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=both, hold=session, stop=3.0, adx_filter=20 | 245/716/591 | 1552 | 67.7% | 10.9% | 0.91 | -14.9% | 741 | 1.14 | 54.1% | 793.2 | 7/7 | 1.00 | 0.88 | 0.03 | 4 | 31.7% | 0.53 | 0.33 | 57.4% | 44.6% | 50.8% | 62.5%/46.2% | 5.5 (interpolated) | pass | 0.198 (unverified) | 0.33 |
| 714 | `cfg_725c` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 125/0/402 | 527 | 67.2% | 10.8% | 0.78 | -15.6% | 369 | 1.42 | 53.9% | 262.4 | 6/6 | 1.00 | 0.87 | -0.09 | 4 | 22.9% | 0.66 | 0.65 | 64.5% | 63.5% | 50.9% | 60.0%/46.9% | 14.7 (interpolated) | pass | 0.128 (unverified) | 0.68 |
| 715 | `cfg_1ce2` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=34, direction=both, hold=overnight, stop=3.0, adx_filter=off | 704/0/300 | 1004 | 119.1% | 17.0% | 0.86 | -19.8% | 260 | 1.18 | 96.4% | 509.7 | 6/6 | 1.00 | 0.61 | 0.25 | 5 | 39.9% | 0.52 | 0.57 | 113.0% | 98.9% | 110.8% | 104.0%/66.7% | 12.1 (interpolated) | pass | 0.171 (unverified) | 0.40 |
| 716 | `cfg_578d` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=both, hold=overnight, stop=none, adx_filter=off | 906/0/0 | 906 | 126.0% | 17.7% | 0.90 | -20.7% | 296 | 1.21 | 100.4% | 460.6 | 5/5 | 1.00 | 0.79 | 0.11 | 3 | 39.9% | 0.54 | 0.49 | 120.5% | 115.7% | 117.0% | 108.0%/79.2% | 13.2 (interpolated) | pass | 0.196 (unverified) | 0.53 |
| 717 | `cfg_9096` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=377, direction=both, hold=overnight, stop=3.0, adx_filter=20 | 345/0/275 | 620 | 102.7% | 15.2% | 0.81 | -14.9% | 294 | 1.32 | 83.3% | 310.5 | 7/7 | 1.00 | 0.83 | -0.03 | 4 | 47.4% | 0.54 | 0.66 | 94.0% | 91.5% | 99.1% | 86.7%/66.3% | 15.9 (interpolated) | pass | 0.141 (unverified) | 0.57 |
| 718 | `cfg_e109` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=20 | 14/142/128 | 284 | 21.7% | 4.0% | 0.87 | -3.9% | 235 | 1.36 | 10.7% | 142.0 | 7/7 | 1.00 | 0.76 | 0.11 | 4 | 12.0% | 0.40 | 0.53 | 20.6% | 20.2% | 20.0% | 19.7%/14.5% | 11.2 (interpolated) | pass | 0.162 (unverified) | 0.29 |
| 719 | `cfg_52a9` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=89, direction=long, hold=overnight, stop=none, adx_filter=30 | 181/0/0 | 181 | 48.6% | 8.2% | 0.76 | -13.4% | 256 | 1.41 | 41.5% | 90.3 | 6/6 | 1.00 | 0.75 | 0.01 | 4 | 8.6% | 0.80 | 0.77 | 48.7% | 47.7% | 50.5% | 43.6%/28.8% | n/a (profitable_beyond_25.0x) | pass | 0.121 (unverified) | 0.88 |
| 720 | `cfg_f53a` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=55, direction=long, hold=session, stop=1.5, adx_filter=off | 94/384/370 | 848 | 37.6% | 6.6% | 0.82 | -10.2% | 311 | 1.18 | 28.7% | 425.2 | 6/6 | 1.00 | 0.86 | -0.04 | 5 | 24.6% | 0.35 | 0.47 | 31.7% | 28.3% | 26.3% | 33.0%/23.9% | 6.1 (interpolated) | pass | 0.143 (unverified) | 0.38 |
| 721 | `cfg_bf9b` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=off | 85/0/235 | 320 | 93.8% | 14.2% | 0.82 | -15.2% | 479 | 1.51 | 63.1% | 160.7 | 5/5 | 1.00 | 0.55 | 0.27 | 5 | 36.4% | 0.46 | 0.66 | 93.3% | 89.8% | 89.9% | 78.3%/56.4% | n/a (profitable_beyond_25.0x) | pass | 0.146 (unverified) | 0.53 |
| 722 | `cfg_ab38` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=off | 253/366/281 | 900 | 37.8% | 6.6% | 0.86 | -8.5% | 377 | 1.19 | 27.6% | 454.5 | 5/5 | 1.00 | 0.91 | -0.05 | 4 | 19.2% | 0.45 | 0.44 | 32.2% | 25.5% | 23.5% | 31.3%/20.9% | 5.8 (interpolated) | pass | 0.164 (unverified) | 0.04 |
| 723 | `cfg_c95b` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=34, direction=both, hold=overnight, stop=3.0, adx_filter=30 | 818/0/420 | 1238 | 78.8% | 12.3% | 0.94 | -16.0% | 339 | 1.16 | 44.3% | 633.9 | 5/5 | 1.00 | 0.89 | 0.04 | 5 | 39.5% | 0.36 | 0.48 | 72.2% | 62.9% | 83.6% | 68.3%/49.7% | 7.9 (interpolated) | pass | 0.218 (unverified) | 0.52 |
| 724 | `cfg_ac68` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=off | 410/0/369 | 779 | 120.8% | 17.2% | 0.87 | -24.5% | 582 | 1.32 | 83.4% | 394.4 | 7/7 | 1.00 | 0.90 | -0.03 | 4 | 39.6% | 0.67 | 0.48 | 107.9% | 102.8% | 107.0% | 103.5%/71.9% | 14.3 (interpolated) | pass | 0.182 (unverified) | 0.73 |
| 725 | `cfg_55c0` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=233, direction=long, hold=session, stop=3.0, adx_filter=off | 547/405/248 | 1200 | 38.3% | 6.7% | 0.79 | -10.7% | 374 | 1.15 | 31.3% | 607.1 | 7/7 | 0.86 | 0.74 | 0.05 | 4 | 22.4% | 0.42 | 0.44 | 32.0% | 22.6% | 15.6% | 34.9%/20.0% | 4.7 (interpolated) | pass | 0.131 (unverified) | 0.12 |
| 726 | `cfg_2720` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=long, hold=session, stop=1.5, adx_filter=20 | 54/291/266 | 611 | 33.8% | 6.0% | 0.88 | -10.3% | 453 | 1.24 | 21.8% | 305.7 | 7/7 | 1.00 | 0.65 | 0.23 | 4 | 17.4% | 0.49 | 0.45 | 30.2% | 28.5% | 22.8% | 32.9%/23.1% | 7.6 (interpolated) | pass | 0.171 (unverified) | 0.34 |
| 727 | `cfg_44a7` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=long, hold=overnight, stop=3.0, adx_filter=30 | 127/0/69 | 196 | 51.9% | 8.7% | 0.89 | -12.4% | 264 | 1.47 | 34.2% | 97.8 | 7/7 | 1.00 | 0.76 | 0.12 | 3 | 9.9% | 0.74 | 0.83 | 51.1% | 49.5% | 54.3% | 48.4%/32.7% | n/a (profitable_beyond_25.0x) | pass | 0.186 (unverified) | 0.77 |
| 728 | `cfg_cc31` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=377, direction=long, hold=session, stop=3.0, adx_filter=off | 131/241/81 | 453 | 30.1% | 5.4% | 0.83 | -8.7% | 208 | 1.25 | 20.1% | 229.0 | 5/5 | 1.00 | 0.69 | 0.15 | 5 | 16.4% | 0.45 | 0.55 | 28.1% | 25.7% | 19.2% | 24.4%/15.5% | 8.6 (interpolated) | pass | 0.149 (unverified) | -0.07 |
| 729 | `cfg_f609` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 84/0/203 | 287 | 103.4% | 15.3% | 0.86 | -13.5% | 342 | 1.56 | 68.4% | 145.8 | 7/7 | 1.00 | 0.71 | 0.15 | 4 | 27.9% | 0.64 | 0.61 | 102.2% | 97.0% | 127.0% | 89.3%/63.8% | n/a (profitable_beyond_25.0x) | pass | 0.170 (unverified) | 0.57 |
| 730 | `cfg_a152` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=off | 191/0/492 | 683 | 108.8% | 15.9% | 0.93 | -16.2% | 524 | 1.47 | 65.7% | 342.8 | 5/5 | 1.00 | 0.87 | 0.07 | 4 | 39.0% | 0.64 | 0.56 | 106.7% | 101.4% | 110.1% | 97.1%/67.2% | 15.4 (interpolated) | pass | 0.214 (unverified) | 0.20 |
| 731 | `cfg_9ccb` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 71/0/219 | 290 | 45.6% | 7.8% | 0.78 | -10.2% | 255 | 1.52 | 33.2% | 146.1 | 6/6 | 1.00 | 0.80 | -0.03 | 4 | 13.3% | 0.63 | 0.99 | 44.1% | 43.4% | 35.1% | 41.3%/29.3% | 19.5 (interpolated) | pass | 0.126 (unverified) | 0.83 |
| 732 | `cfg_0843` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=off | 144/0/417 | 561 | 93.3% | 14.1% | 0.87 | -13.2% | 245 | 1.49 | 57.0% | 280.8 | 5/5 | 1.00 | 0.78 | 0.09 | 5 | 44.1% | 0.53 | 0.61 | 92.2% | 89.9% | 67.9% | 82.2%/55.7% | 16.7 (interpolated) | pass | 0.172 (unverified) | 0.88 |
| 733 | `cfg_30f7` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=off | 73/287/559 | 919 | 46.7% | 8.0% | 1.07 | -8.8% | 178 | 1.25 | 21.5% | 466.0 | 5/5 | 1.00 | 0.52 | 0.55 | 5 | 29.7% | 0.29 | 0.38 | 43.7% | 39.6% | 37.6% | 38.6%/29.1% | 7.0 (interpolated) | pass | 0.303 (unverified) | 0.58 |
| 734 | `cfg_d34f` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=55, direction=long, hold=session, stop=1.5, adx_filter=off | 86/321/650 | 1057 | 35.3% | 6.2% | 0.81 | -7.9% | 131 | 1.16 | 24.2% | 536.8 | 5/5 | 1.00 | 0.73 | 0.07 | 5 | 20.1% | 0.40 | 0.53 | 31.0% | 27.8% | 9.7% | 33.3%/25.2% | 5.0 (interpolated) | pass | 0.130 (unverified) | 0.16 |
| 735 | `cfg_9c87` | timeframe=5min, ma_type=SMA, fast_length=5, slow_length=55, direction=both, hold=overnight, stop=3.0, adx_filter=30 | 706/0/394 | 1100 | 77.9% | 12.2% | 0.88 | -13.5% | 222 | 1.16 | 51.4% | 563.7 | 7/7 | 1.00 | 0.74 | 0.14 | 5 | 34.1% | 0.42 | 0.50 | 70.0% | 57.2% | 57.7% | 65.4%/46.6% | 8.5 (interpolated) | pass | 0.184 (unverified) | 0.47 |
| 736 | `cfg_26e8` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=89, direction=both, hold=session, stop=1.5, adx_filter=off | 166/524/1098 | 1788 | 90.4% | 13.8% | 1.20 | -14.9% | 210 | 1.20 | 40.3% | 915.9 | 5/5 | 1.00 | 0.59 | 0.61 | 5 | 57.4% | 0.36 | 0.28 | 76.4% | 69.0% | 82.4% | 76.8%/60.6% | 6.1 (interpolated) | pass | 0.425 (unverified) | 0.50 |
| 737 | `cfg_da4c` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=30 | 88/0/312 | 400 | 81.8% | 12.7% | 0.99 | -11.5% | 202 | 1.59 | 46.7% | 203.3 | 4/4 | 1.00 | 0.77 | 0.22 | 5 | 44.8% | 0.45 | 0.56 | 80.0% | 75.6% | 46.2% | 72.1%/49.5% | 20.5 (interpolated) | pass | 0.255 (unverified) | 0.16 |
| 738 | `cfg_6fd1` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=20 | 14/164/292 | 470 | 25.0% | 4.6% | 0.91 | -5.1% | 280 | 1.31 | 12.0% | 236.8 | 6/6 | 1.00 | 0.70 | 0.21 | 5 | 16.5% | 0.32 | 0.50 | 22.8% | 21.2% | 11.9% | 22.8%/16.4% | 7.8 (interpolated) | pass | 0.184 (unverified) | 0.51 |
| 739 | `cfg_5e8e` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=89, direction=both, hold=session, stop=3.0, adx_filter=off | 287/798/291 | 1376 | 67.8% | 10.9% | 0.87 | -13.7% | 746 | 1.14 | 64.9% | 700.7 | 7/7 | 1.00 | 0.61 | 0.25 | 4 | 28.4% | 0.58 | 0.31 | 61.4% | 50.2% | 26.3% | 64.5%/42.3% | 5.9 (interpolated) | pass | 0.175 (unverified) | 0.33 |
| 740 | `cfg_1212` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=off | 255/0/304 | 559 | 87.8% | 13.4% | 1.02 | -13.1% | 349 | 1.33 | 45.9% | 284.0 | 5/5 | 1.00 | 0.82 | 0.19 | 5 | 47.6% | 0.37 | 0.52 | 85.5% | 79.7% | 76.0% | 72.6%/54.1% | 16.5 (interpolated) | pass | 0.274 (unverified) | 0.82 |
| 741 | `cfg_3534` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=144, direction=both, hold=session, stop=3.0, adx_filter=off | 556/748/230 | 1534 | 66.1% | 10.7% | 0.87 | -11.8% | 365 | 1.14 | 62.3% | 778.8 | 6/6 | 1.00 | 0.72 | 0.14 | 5 | 23.2% | 0.65 | 0.34 | 59.0% | 47.4% | 29.3% | 60.7%/32.0% | 5.7 (interpolated) | pass | 0.174 (unverified) | 0.34 |
| 742 | `cfg_9e7c` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=89, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 173/0/326 | 499 | 117.8% | 16.9% | 0.97 | -10.5% | 245 | 1.43 | 65.2% | 253.7 | 7/7 | 1.00 | 0.62 | 0.35 | 4 | 55.4% | 0.53 | 0.64 | 116.7% | 111.6% | 55.2% | 103.0%/76.9% | 21.9 (interpolated) | pass | 0.234 (unverified) | 0.48 |
| 743 | `cfg_ccc9` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=89, direction=both, hold=session, stop=1.5, adx_filter=off | 360/639/1411 | 2410 | 71.3% | 11.4% | 0.93 | -14.0% | 270 | 1.12 | 49.9% | 1229.7 | 6/6 | 0.83 | 0.39 | 0.54 | 5 | 38.3% | 0.33 | 0.38 | 60.8% | 48.8% | 16.1% | 66.1%/43.1% | 4.3 (interpolated) | pass | 0.210 (unverified) | 0.29 |
| 744 | `cfg_944c` | timeframe=15min, ma_type=EMA, fast_length=5, slow_length=55, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 71/0/125 | 196 | 36.9% | 6.5% | 0.76 | -8.8% | 276 | 1.45 | 25.9% | 99.5 | 6/6 | 1.00 | 0.64 | 0.13 | 3 | 14.3% | 0.55 | 1.05 | 33.3% | 31.3% | 26.5% | 28.4%/17.5% | 21.7 (interpolated) | pass | 0.118 (unverified) | 0.51 |
| 745 | `cfg_d133` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 175/345/327 | 847 | 36.2% | 6.4% | 0.82 | -11.5% | 581 | 1.18 | 27.7% | 421.1 | 6/6 | 1.00 | 0.79 | 0.03 | 4 | 6.8% | 0.81 | 0.42 | 33.1% | 31.1% | 27.2% | 32.4%/22.8% | 6.0 (interpolated) | pass | 0.145 (unverified) | 0.07 |
| 746 | `cfg_3848` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 188/0/245 | 433 | 59.5% | 9.8% | 0.87 | -14.6% | 432 | 1.32 | 37.1% | 217.0 | 6/6 | 1.00 | 0.87 | -0.00 | 4 | 26.9% | 0.46 | 0.65 | 56.0% | 54.5% | 35.2% | 48.6%/34.8% | 15.6 (interpolated) | pass | 0.173 (unverified) | 0.86 |
| 747 | `cfg_3733` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=377, direction=long, hold=session, stop=3.0, adx_filter=off | 48/241/82 | 371 | 29.1% | 5.2% | 0.83 | -7.2% | 231 | 1.27 | 19.3% | 188.1 | 6/6 | 1.00 | 0.83 | -0.00 | 5 | 17.1% | 0.41 | 0.48 | 27.5% | 26.7% | 13.0% | 23.8%/13.0% | 9.8 (interpolated) | pass | 0.150 (unverified) | 0.02 |
| 748 | `cfg_8646` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=20 | 97/241/212 | 550 | 30.7% | 5.5% | 0.82 | -17.5% | 668 | 1.22 | 18.7% | 275.6 | 6/6 | 1.00 | 0.67 | 0.14 | 4 | 1.9% | 0.94 | 0.51 | 27.7% | 23.9% | 43.2% | 28.7%/21.5% | 8.0 (interpolated) | pass | 0.143 (unverified) | 0.85 |
| 749 | `cfg_a342` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=89, direction=both, hold=session, stop=none, adx_filter=30 | 651/800/0 | 1451 | 74.6% | 11.8% | 0.88 | -14.3% | 660 | 1.15 | 60.8% | 737.0 | 6/6 | 1.00 | 0.75 | 0.13 | 4 | 28.6% | 0.62 | 0.32 | 63.7% | 59.5% | 91.4% | 68.1%/51.4% | 6.5 (interpolated) | pass | 0.186 (unverified) | 0.22 |
| 750 | `cfg_fc81` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=144, direction=long, hold=overnight, stop=none, adx_filter=30 | 175/0/0 | 175 | 62.2% | 10.2% | 0.88 | -19.3% | 226 | 1.46 | 47.3% | 88.8 | 6/6 | 1.00 | 0.78 | 0.10 | 4 | 14.3% | 0.76 | 0.85 | 61.6% | 58.1% | 66.3% | 54.0%/39.3% | n/a (profitable_beyond_25.0x) | pass | 0.182 (unverified) | 0.60 |
| 751 | `cfg_4455` | timeframe=15min, ma_type=SMA, fast_length=21, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=off | 219/0/278 | 497 | 69.7% | 11.2% | 0.84 | -18.7% | 295 | 1.31 | 42.9% | 253.1 | 4/4 | 1.00 | 0.66 | 0.18 | 4 | 31.9% | 0.46 | 0.56 | 64.2% | 56.6% | 56.2% | 59.4%/46.3% | 15.6 (interpolated) | pass | 0.165 (unverified) | 0.72 |
| 752 | `cfg_fd78` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=233, direction=long, hold=session, stop=3.0, adx_filter=off | 22/236/93 | 351 | 29.3% | 5.3% | 0.87 | -4.5% | 200 | 1.30 | 18.6% | 178.9 | 6/6 | 1.00 | 0.60 | 0.26 | 5 | 20.1% | 0.31 | 0.53 | 27.6% | 26.1% | 20.2% | 23.3%/16.4% | 10.7 (interpolated) | pass | 0.164 (unverified) | -0.02 |
| 753 | `cfg_7837` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 267/0/720 | 987 | 104.5% | 15.4% | 0.96 | -14.8% | 481 | 1.32 | 57.5% | 497.6 | 7/7 | 0.86 | 0.96 | 0.00 | 4 | 50.1% | 0.52 | 0.48 | 101.6% | 91.3% | 45.7% | 94.5%/65.9% | 10.8 (interpolated) | pass | 0.234 (unverified) | 0.60 |
| 754 | `cfg_3d20` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=233, direction=both, hold=overnight, stop=none, adx_filter=20 | 622/0/0 | 622 | 117.4% | 16.8% | 0.84 | -18.6% | 484 | 1.27 | 98.4% | 313.2 | 6/6 | 1.00 | 0.80 | 0.04 | 4 | 57.1% | 0.51 | 0.55 | 111.5% | 105.0% | 104.5% | 97.9%/71.0% | 16.8 (interpolated) | pass | 0.160 (unverified) | 0.69 |
| 755 | `cfg_8b6c` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=34, direction=both, hold=overnight, stop=1.5, adx_filter=off | 486/0/633 | 1119 | 133.7% | 18.5% | 0.98 | -18.8% | 256 | 1.23 | 78.7% | 569.8 | 5/5 | 1.00 | 0.76 | 0.22 | 5 | 82.0% | 0.39 | 0.47 | 125.1% | 104.8% | 94.2% | 111.4%/76.8% | 10.8 (interpolated) | pass | 0.249 (unverified) | 0.77 |
| 756 | `cfg_b507` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=55, direction=long, hold=session, stop=1.5, adx_filter=20 | 96/317/620 | 1033 | 39.3% | 6.9% | 0.88 | -9.2% | 407 | 1.18 | 23.9% | 520.0 | 7/7 | 1.00 | 0.66 | 0.22 | 4 | 12.4% | 0.65 | 0.49 | 33.4% | 30.0% | 29.7% | 36.4%/29.3% | 5.3 (interpolated) | pass | 0.170 (unverified) | 0.32 |
| 757 | `cfg_1426` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=off | 57/0/201 | 258 | 43.7% | 7.5% | 0.81 | -9.3% | 267 | 1.57 | 29.7% | 130.0 | 4/4 | 1.00 | 0.88 | -0.07 | 4 | 20.3% | 0.45 | 1.05 | 40.5% | 39.7% | 31.3% | 38.9%/26.6% | 20.4 (interpolated) | pass | 0.140 (unverified) | 0.79 |
| 758 | `cfg_bb1d` | timeframe=5min, ma_type=EMA, fast_length=5, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=20 | 193/355/663 | 1211 | 37.2% | 6.5% | 0.77 | -8.8% | 409 | 1.16 | 27.5% | 607.7 | 6/6 | 1.00 | 0.73 | 0.04 | 4 | 19.9% | 0.38 | 0.46 | 31.1% | 26.9% | 38.7% | 34.2%/24.8% | 4.7 (interpolated) | pass | 0.120 (unverified) | 0.66 |
| 759 | `cfg_1941` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=off | 91/0/239 | 330 | 60.6% | 9.9% | 0.91 | -9.4% | 255 | 1.59 | 36.3% | 167.0 | 5/5 | 1.00 | 0.78 | 0.13 | 5 | 23.6% | 0.52 | 0.81 | 58.5% | 56.2% | 41.3% | 55.3%/40.1% | 21.0 (interpolated) | pass | 0.198 (unverified) | 0.96 |
| 760 | `cfg_4364` | timeframe=15min, ma_type=EMA, fast_length=8, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=20 | 28/202/197 | 427 | 24.7% | 4.5% | 0.77 | -11.4% | 516 | 1.22 | 15.5% | 214.8 | 6/6 | 1.00 | 0.66 | 0.11 | 4 | 6.5% | 0.74 | 0.56 | 23.1% | 21.8% | 25.6% | 23.7%/17.1% | 9.1 (interpolated) | pass | 0.118 (unverified) | 0.60 |
| 761 | `cfg_62f0` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 49/357/376 | 782 | 39.5% | 6.9% | 0.88 | -13.1% | 582 | 1.19 | 27.1% | 391.6 | 6/6 | 1.00 | 0.75 | 0.12 | 4 | 8.6% | 0.78 | 0.43 | 35.2% | 30.2% | 24.8% | 35.3%/24.0% | 7.0 (interpolated) | pass | 0.175 (unverified) | 0.43 |
| 762 | `cfg_ae6b` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=55, direction=both, hold=overnight, stop=3.0, adx_filter=30 | 603/0/424 | 1027 | 70.1% | 11.2% | 0.80 | -11.2% | 328 | 1.15 | 53.1% | 523.3 | 7/7 | 0.86 | 0.74 | 0.07 | 4 | 28.8% | 0.46 | 0.56 | 59.4% | 52.7% | 67.6% | 56.7%/37.9% | 8.3 (interpolated) | pass | 0.140 (unverified) | 0.35 |
| 763 | `cfg_5604` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 45/0/181 | 226 | 42.6% | 7.4% | 0.85 | -8.7% | 229 | 1.61 | 27.9% | 113.3 | 5/5 | 1.00 | 0.91 | -0.05 | 3 | 14.8% | 0.59 | 0.83 | 41.8% | 41.1% | 26.8% | 37.6%/25.6% | 22.9 (interpolated) | pass | 0.168 (unverified) | 0.91 |
| 764 | `cfg_fc4e` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=144, direction=long, hold=overnight, stop=none, adx_filter=30 | 192/0/0 | 192 | 56.6% | 9.4% | 0.83 | -17.6% | 191 | 1.44 | 46.5% | 96.8 | 5/5 | 1.00 | 0.79 | 0.04 | 4 | 10.5% | 0.81 | 0.93 | 55.7% | 53.8% | 60.3% | 48.4%/34.0% | n/a (profitable_beyond_25.0x) | pass | 0.153 (unverified) | 0.67 |
| 765 | `cfg_86ae` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=off | 521/412/772 | 1705 | 45.2% | 7.8% | 0.83 | -9.3% | 301 | 1.13 | 33.9% | 864.8 | 6/6 | 0.83 | 0.78 | 0.05 | 5 | 25.4% | 0.40 | 0.48 | 34.1% | 30.0% | 33.9% | 38.8%/28.4% | 4.2 (interpolated) | pass | 0.147 (unverified) | 0.12 |
| 766 | `cfg_ba7e` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=34, direction=both, hold=session, stop=none, adx_filter=off | 1072/1216/0 | 2288 | 80.1% | 12.5% | 0.75 | -19.8% | 334 | 1.08 | 102.7% | 1164.7 | 5/5 | 1.00 | 0.75 | 0.00 | 4 | 49.4% | 0.38 | 0.41 | 64.3% | 52.9% | 97.3% | 76.9%/43.8% | 4.5 (interpolated) | pass | 0.118 (unverified) | 0.19 |
| 767 | `cfg_9ed3` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=55, direction=long, hold=session, stop=1.5, adx_filter=off | 35/314/314 | 663 | 36.4% | 6.4% | 0.90 | -7.9% | 538 | 1.24 | 23.1% | 330.7 | 6/6 | 1.00 | 0.63 | 0.27 | 4 | 16.1% | 0.56 | 0.40 | 33.0% | 28.6% | 14.3% | 31.7%/24.9% | 7.5 (interpolated) | pass | 0.185 (unverified) | 0.27 |
| 768 | `cfg_8942` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=30 | 8/111/80 | 199 | 19.0% | 3.5% | 0.97 | -3.1% | 239 | 1.51 | 7.7% | 100.2 | 5/5 | 1.00 | 0.72 | 0.24 | 4 | 11.7% | 0.36 | 0.56 | 17.4% | 16.9% | 15.9% | 16.0%/11.5% | 13.1 (interpolated) | pass | 0.216 (unverified) | -0.26 |
| 769 | `cfg_a45d` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=both, hold=session, stop=3.0, adx_filter=off | 236/751/667 | 1654 | 87.9% | 13.5% | 1.05 | -13.4% | 404 | 1.15 | 56.7% | 848.7 | 6/6 | 1.00 | 0.88 | 0.17 | 5 | 34.6% | 0.45 | 0.36 | 73.0% | 60.7% | 45.1% | 84.9%/67.8% | 6.3 (interpolated) | pass | 0.297 (unverified) | 0.13 |
| 770 | `cfg_5694` | timeframe=15min, ma_type=SMA, fast_length=21, slow_length=34, direction=long, hold=session, stop=3.0, adx_filter=off | 236/551/255 | 1042 | 47.9% | 8.2% | 0.77 | -15.4% | 368 | 1.15 | 44.2% | 526.7 | 5/5 | 1.00 | 0.52 | 0.25 | 5 | 20.8% | 0.49 | 0.55 | 38.9% | 32.8% | 38.6% | 35.7%/18.7% | 6.4 (interpolated) | pass | 0.120 (unverified) | 0.28 |
| 771 | `cfg_cfea` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=34, direction=both, hold=session, stop=3.0, adx_filter=off | 893/1113/364 | 2370 | 74.7% | 11.8% | 0.76 | -22.0% | 356 | 1.08 | 91.5% | 1217.7 | 6/6 | 1.00 | 0.79 | -0.03 | 4 | 31.8% | 0.44 | 0.43 | 55.5% | 41.8% | 56.5% | 71.2%/46.1% | 4.0 (interpolated) | pass | 0.123 (unverified) | 0.73 |
| 772 | `cfg_b8fe` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=34, direction=both, hold=session, stop=3.0, adx_filter=off | 279/901/351 | 1531 | 63.9% | 10.4% | 0.78 | -18.0% | 704 | 1.10 | 72.0% | 783.6 | 5/5 | 1.00 | 0.51 | 0.28 | 3 | 23.0% | 0.52 | 0.35 | 53.8% | 40.4% | 20.2% | 60.2%/36.9% | 5.1 (interpolated) | pass | 0.131 (unverified) | 0.26 |
| 773 | `cfg_0a85` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=55, direction=both, hold=session, stop=none, adx_filter=30 | 525/842/0 | 1367 | 78.4% | 12.3% | 0.90 | -12.5% | 384 | 1.14 | 63.5% | 708.7 | 5/5 | 1.00 | 0.71 | 0.20 | 4 | 28.8% | 0.49 | 0.32 | 61.4% | 57.1% | 99.4% | 68.1%/48.7% | 6.5 (interpolated) | pass | 0.199 (unverified) | 0.44 |
| 774 | `cfg_8cc3` | timeframe=5min, ma_type=SMA, fast_length=13, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=off | 316/0/779 | 1095 | 121.9% | 17.3% | 1.02 | -16.5% | 479 | 1.34 | 63.9% | 550.3 | 6/6 | 0.83 | 0.86 | 0.16 | 4 | 50.1% | 0.59 | 0.43 | 116.7% | 99.8% | 69.7% | 105.8%/74.0% | 11.3 (interpolated) | pass | 0.280 (unverified) | 0.68 |
| 775 | `cfg_fbae` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=34, direction=both, hold=session, stop=3.0, adx_filter=off | 680/1103/405 | 2188 | 73.5% | 11.7% | 0.75 | -19.5% | 427 | 1.09 | 88.8% | 1121.6 | 6/6 | 1.00 | 0.76 | -0.01 | 4 | 40.6% | 0.45 | 0.42 | 60.9% | 52.3% | 52.6% | 68.6%/39.6% | 4.4 (interpolated) | pass | 0.117 (unverified) | 0.22 |
| 776 | `cfg_1c55` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=377, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 185/0/155 | 340 | 97.5% | 14.6% | 0.77 | -22.7% | 334 | 1.49 | 80.5% | 175.1 | 5/5 | 1.00 | 0.62 | 0.15 | 4 | 41.4% | 0.49 | 0.79 | 87.1% | 86.1% | 75.7% | 82.0%/56.9% | n/a (profitable_beyond_25.0x) | pass | 0.127 (unverified) | 0.54 |
| 777 | `cfg_8b2d` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=34, direction=both, hold=session, stop=1.5, adx_filter=off | 395/823/888 | 2106 | 85.7% | 13.2% | 0.99 | -11.2% | 339 | 1.13 | 63.9% | 1075.7 | 5/5 | 1.00 | 0.76 | 0.22 | 5 | 50.3% | 0.41 | 0.33 | 74.0% | 58.3% | 62.8% | 83.9%/61.8% | 4.9 (interpolated) | pass | 0.251 (unverified) | 0.74 |
| 778 | `cfg_8824` | timeframe=15min, ma_type=SMA, fast_length=3, slow_length=89, direction=both, hold=session, stop=3.0, adx_filter=off | 502/872/303 | 1677 | 75.6% | 11.9% | 0.85 | -22.1% | 785 | 1.12 | 71.7% | 859.6 | 7/7 | 1.00 | 0.66 | 0.18 | 3 | 28.7% | 0.48 | 0.31 | 69.0% | 54.1% | 49.6% | 74.6%/48.6% | 5.6 (interpolated) | pass | 0.166 (unverified) | 0.06 |
| 779 | `cfg_79af` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=off | 475/0/890 | 1365 | 105.5% | 15.5% | 0.91 | -17.7% | 462 | 1.22 | 72.1% | 693.5 | 6/6 | 1.00 | 0.78 | 0.13 | 4 | 45.6% | 0.57 | 0.53 | 97.7% | 78.5% | 56.8% | 93.4%/63.8% | 8.3 (interpolated) | pass | 0.203 (unverified) | 0.43 |
| 780 | `cfg_a352` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=233, direction=both, hold=overnight, stop=3.0, adx_filter=off | 618/0/351 | 969 | 97.6% | 14.6% | 0.77 | -24.8% | 461 | 1.25 | 88.4% | 481.0 | 7/7 | 1.00 | 0.87 | -0.11 | 4 | 30.9% | 0.68 | 0.53 | 82.6% | 78.9% | 109.0% | 80.9%/54.3% | 10.0 (interpolated) | pass | 0.128 (unverified) | 0.65 |
| 781 | `cfg_32d9` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=off | 315/0/332 | 647 | 64.3% | 10.5% | 0.76 | -17.5% | 357 | 1.21 | 48.3% | 327.2 | 5/5 | 1.00 | 0.93 | -0.17 | 4 | 23.8% | 0.58 | 0.73 | 58.1% | 56.2% | 70.4% | 58.0%/43.9% | 11.7 (interpolated) | pass | 0.127 (unverified) | 0.48 |
| 782 | `cfg_854e` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=89, direction=both, hold=session, stop=1.5, adx_filter=20 | 34/362/385 | 781 | 39.8% | 6.9% | 0.87 | -7.6% | 948 | 1.21 | 27.1% | 391.5 | 7/7 | 1.00 | 0.45 | 0.42 | 3 | 2.9% | 0.93 | 0.40 | 32.3% | 28.5% | 24.0% | 33.4%/25.7% | 6.8 (interpolated) | pass | 0.167 (unverified) | -0.09 |
| 783 | `cfg_7c25` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=144, direction=both, hold=session, stop=none, adx_filter=off | 900/1207/0 | 2107 | 85.4% | 13.1% | 0.82 | -21.8% | 357 | 1.10 | 100.3% | 1074.3 | 5/5 | 1.00 | 0.57 | 0.26 | 3 | 36.3% | 0.57 | 0.36 | 69.6% | 55.9% | 100.7% | 80.9%/53.3% | 5.0 (interpolated) | pass | 0.150 (unverified) | 0.24 |
| 784 | `cfg_27d5` | timeframe=15min, ma_type=SMA, fast_length=2, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 322/0/266 | 588 | 84.3% | 13.0% | 0.79 | -18.2% | 428 | 1.34 | 76.1% | 298.1 | 6/6 | 1.00 | 0.67 | 0.12 | 4 | 34.6% | 0.59 | 0.70 | 82.8% | 76.9% | 57.7% | 70.6%/46.4% | 13.4 (interpolated) | pass | 0.135 (unverified) | 0.74 |
| 785 | `cfg_5e8e` | timeframe=5min, ma_type=SMA, fast_length=8, slow_length=89, direction=both, hold=session, stop=3.0, adx_filter=off | 1005/955/755 | 2715 | 68.0% | 10.9% | 0.76 | -13.8% | 341 | 1.07 | 77.2% | 1393.0 | 7/7 | 0.86 | 0.57 | 0.19 | 5 | 21.3% | 0.57 | 0.50 | 59.0% | 34.1% | 49.4% | 72.6%/42.4% | 3.9 (interpolated) | pass | 0.120 (unverified) | 0.06 |
| 786 | `cfg_fec8` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=off | 12/135/119 | 266 | 17.3% | 3.2% | 0.76 | -3.8% | 296 | 1.32 | 9.8% | 131.1 | 6/6 | 1.00 | 0.66 | 0.10 | 3 | 7.1% | 0.55 | 0.67 | 15.9% | 15.1% | 7.9% | 14.1%/9.9% | 9.9 (interpolated) | pass | 0.112 (unverified) | 0.55 |
| 787 | `cfg_673a` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=144, direction=long, hold=session, stop=3.0, adx_filter=off | 259/425/135 | 819 | 36.2% | 6.4% | 0.75 | -7.9% | 216 | 1.16 | 34.2% | 415.8 | 6/6 | 1.00 | 0.68 | 0.07 | 5 | 25.8% | 0.27 | 0.53 | 34.6% | 29.8% | 12.3% | 27.1%/14.1% | 6.4 (interpolated) | pass | 0.111 (unverified) | 0.60 |
| 788 | `cfg_aa92` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 37/270/272 | 579 | 30.0% | 5.4% | 0.81 | -9.9% | 524 | 1.21 | 20.5% | 289.2 | 6/6 | 1.00 | 0.68 | 0.13 | 3 | 6.7% | 0.78 | 0.46 | 27.5% | 26.3% | 20.5% | 26.4%/18.5% | 7.9 (interpolated) | pass | 0.139 (unverified) | 0.19 |
| 789 | `cfg_d960` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=377, direction=long, hold=session, stop=1.5, adx_filter=30 | 2/75/59 | 136 | 12.4% | 2.4% | 0.77 | -2.9% | 342 | 1.48 | 5.3% | 67.9 | 4/4 | 1.00 | 0.83 | -0.06 | 3 | 3.3% | 0.73 | 0.75 | 12.0% | 11.5% | 3.0% | 10.5%/6.9% | 14.0 (interpolated) | pass | 0.098 (unverified) | -0.09 |
| 790 | `cfg_c5c7` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=89, direction=both, hold=session, stop=3.0, adx_filter=off | 1979/978/592 | 3549 | 71.5% | 11.4% | 0.76 | -18.0% | 180 | 1.07 | 83.9% | 1808.8 | 7/7 | 0.86 | 0.60 | 0.16 | 4 | 34.9% | 0.38 | 0.43 | 48.1% | 32.8% | 54.0% | 65.6%/43.4% | 2.8 (interpolated) | pass | 0.123 (unverified) | -0.02 |
| 791 | `cfg_2e9e` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 222/0/260 | 482 | 69.3% | 11.1% | 0.93 | -11.9% | 362 | 1.30 | 38.4% | 248.3 | 6/6 | 1.00 | 0.75 | 0.18 | 4 | 28.7% | 0.52 | 0.65 | 67.5% | 61.2% | 30.3% | 55.2%/43.6% | 16.2 (interpolated) | pass | 0.212 (unverified) | 0.81 |
| 792 | `cfg_7ef0` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=377, direction=long, hold=overnight, stop=1.5, adx_filter=off | 50/0/185 | 235 | 51.3% | 8.6% | 0.91 | -9.0% | 137 | 1.66 | 30.6% | 117.7 | 4/4 | 1.00 | 0.76 | 0.15 | 4 | 22.8% | 0.48 | 0.71 | 49.9% | 48.5% | 30.7% | 46.1%/31.9% | 24.2 (interpolated) | pass | 0.199 (unverified) | 0.85 |
| 793 | `cfg_56f3` | timeframe=5min, ma_type=EMA, fast_length=3, slow_length=89, direction=both, hold=session, stop=none, adx_filter=off | 2815/1099/0 | 3914 | 82.5% | 12.8% | 0.79 | -18.4% | 752 | 1.08 | 102.0% | 1981.9 | 6/6 | 1.00 | 0.74 | 0.05 | 4 | 24.9% | 0.70 | 0.36 | 48.0% | 32.7% | 126.7% | 74.7%/51.8% | 2.9 (interpolated) | pass | 0.139 (unverified) | 0.03 |
| 794 | `cfg_81f2` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=233, direction=long, hold=session, stop=3.0, adx_filter=off | 36/276/107 | 419 | 29.8% | 5.4% | 0.82 | -6.9% | 241 | 1.25 | 21.9% | 213.1 | 7/7 | 1.00 | 0.67 | 0.15 | 5 | 16.4% | 0.42 | 0.54 | 28.7% | 27.5% | 14.1% | 24.4%/14.6% | 9.7 (interpolated) | pass | 0.141 (unverified) | 0.10 |
| 795 | `cfg_4947` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=34, direction=both, hold=session, stop=3.0, adx_filter=off | 561/1054/421 | 2036 | 76.3% | 12.0% | 0.79 | -16.5% | 336 | 1.09 | 84.7% | 1037.1 | 6/6 | 1.00 | 0.65 | 0.14 | 4 | 46.3% | 0.39 | 0.44 | 59.3% | 52.2% | 51.8% | 73.9%/46.8% | 4.8 (interpolated) | pass | 0.131 (unverified) | 0.08 |
| 796 | `cfg_1b3b` | timeframe=15min, ma_type=EMA, fast_length=2, slow_length=144, direction=long, hold=overnight, stop=1.5, adx_filter=30 | 88/0/104 | 192 | 48.1% | 8.2% | 0.82 | -12.3% | 229 | 1.53 | 34.4% | 97.4 | 5/5 | 1.00 | 0.63 | 0.19 | 4 | 12.4% | 0.72 | 0.88 | 47.4% | 42.0% | 30.7% | 37.2%/27.1% | n/a (profitable_beyond_25.0x) | pass | 0.149 (unverified) | 0.44 |
| 797 | `cfg_23f2` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=377, direction=long, hold=session, stop=1.5, adx_filter=30 | 6/100/72 | 178 | 17.0% | 3.2% | 0.92 | -3.1% | 238 | 1.50 | 7.2% | 88.3 | 5/5 | 1.00 | 0.76 | 0.16 | 4 | 9.9% | 0.38 | 0.59 | 16.0% | 15.6% | 9.6% | 14.6%/10.8% | 13.7 (interpolated) | pass | 0.189 (unverified) | -0.61 |
| 798 | `cfg_6af7` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=55, direction=both, hold=session, stop=1.5, adx_filter=30 | 166/341/761 | 1268 | 44.4% | 7.6% | 0.86 | -11.8% | 699 | 1.17 | 28.9% | 643.4 | 5/5 | 1.00 | 0.71 | 0.15 | 3 | 21.3% | 0.52 | 0.42 | 37.4% | 32.3% | 35.3% | 37.6%/27.5% | 5.3 (interpolated) | pass | 0.162 (unverified) | -0.10 |
| 799 | `cfg_c269` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=34, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 350/0/522 | 872 | 72.4% | 11.5% | 0.76 | -17.1% | 351 | 1.19 | 65.0% | 443.3 | 6/6 | 0.83 | 0.79 | -0.03 | 4 | 40.2% | 0.44 | 0.61 | 66.3% | 59.1% | 46.5% | 62.3%/42.4% | 9.4 (interpolated) | pass | 0.119 (unverified) | 0.64 |
| 800 | `cfg_742f` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=34, direction=both, hold=session, stop=none, adx_filter=20 | 505/1050/0 | 1555 | 67.8% | 10.9% | 0.78 | -26.1% | 785 | 1.13 | 83.3% | 787.9 | 6/6 | 1.00 | 0.48 | 0.30 | 3 | 7.3% | 0.89 | 0.30 | 66.4% | 47.6% | 61.1% | 69.1%/40.0% | 5.5 (interpolated) | pass | 0.132 (unverified) | 0.11 |
| 801 | `cfg_14c1` | timeframe=5min, ma_type=EMA, fast_length=8, slow_length=89, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 287/0/444 | 731 | 57.2% | 9.5% | 0.81 | -16.0% | 290 | 1.24 | 37.7% | 373.0 | 7/7 | 1.00 | 0.71 | 0.10 | 4 | 16.2% | 0.74 | 0.69 | 54.5% | 50.3% | 49.9% | 54.0%/40.9% | 9.7 (interpolated) | pass | 0.142 (unverified) | 0.49 |
| 802 | `cfg_8906` | timeframe=15min, ma_type=SMA, fast_length=21, slow_length=34, direction=long, hold=overnight, stop=1.5, adx_filter=20 | 191/0/231 | 422 | 46.3% | 7.9% | 0.78 | -14.9% | 255 | 1.27 | 34.1% | 214.3 | 5/5 | 1.00 | 0.67 | 0.11 | 4 | 23.1% | 0.47 | 0.66 | 44.9% | 42.3% | 34.6% | 41.1%/28.1% | 13.7 (interpolated) | pass | 0.127 (unverified) | 0.66 |
| 803 | `cfg_e31b` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=89, direction=long, hold=session, stop=1.5, adx_filter=off | 70/272/543 | 885 | 30.8% | 5.5% | 0.77 | -8.9% | 465 | 1.18 | 20.4% | 449.8 | 5/5 | 1.00 | 0.81 | -0.04 | 5 | 18.7% | 0.39 | 0.57 | 25.8% | 19.5% | 11.3% | 24.6%/16.0% | 5.0 (interpolated) | pass | 0.112 (unverified) | 0.85 |
| 804 | `cfg_bc90` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=20 | 13/244/253 | 510 | 26.0% | 4.7% | 0.76 | -7.4% | 624 | 1.21 | 18.0% | 252.7 | 7/7 | 1.00 | 0.51 | 0.25 | 3 | 4.1% | 0.84 | 0.52 | 23.7% | 22.6% | 27.5% | 24.5%/18.7% | 7.4 (interpolated) | pass | 0.112 (unverified) | 0.30 |
| 805 | `cfg_b2c3` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=377, direction=both, hold=overnight, stop=3.0, adx_filter=off | 70/0/90 | 160 | 105.2% | 15.5% | 0.80 | -16.6% | 278 | 1.64 | 85.4% | 80.1 | 5/5 | 1.00 | 0.72 | 0.08 | 4 | 45.0% | 0.44 | 0.91 | 105.5% | 96.4% | 82.9% | 94.0%/59.3% | n/a (profitable_beyond_25.0x) | pass | 0.139 (unverified) | 0.16 |
| 806 | `cfg_4db7` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=off | 21/252/268 | 541 | 27.4% | 5.0% | 0.77 | -7.7% | 594 | 1.21 | 18.9% | 268.8 | 6/6 | 1.00 | 0.56 | 0.21 | 3 | 3.6% | 0.87 | 0.51 | 25.5% | 24.2% | 26.5% | 26.0%/19.7% | 7.4 (interpolated) | pass | 0.116 (unverified) | 0.16 |
| 807 | `cfg_0eea` | timeframe=5min, ma_type=EMA, fast_length=13, slow_length=34, direction=long, hold=overnight, stop=none, adx_filter=20 | 893/0/0 | 893 | 64.2% | 10.4% | 0.78 | -16.5% | 174 | 1.17 | 47.4% | 455.9 | 6/6 | 1.00 | 0.49 | 0.29 | 4 | 33.7% | 0.51 | 0.51 | 54.8% | 47.7% | 46.6% | 54.8%/37.6% | 8.0 (interpolated) | pass | 0.132 (unverified) | 0.44 |
| 808 | `cfg_6410` | timeframe=5min, ma_type=SMA, fast_length=3, slow_length=89, direction=both, hold=session, stop=1.5, adx_filter=off | 1091/744/1494 | 3329 | 64.3% | 10.4% | 0.80 | -16.4% | 263 | 1.09 | 61.3% | 1699.3 | 6/6 | 0.83 | 0.53 | 0.27 | 5 | 35.7% | 0.44 | 0.40 | 42.9% | 28.5% | 40.4% | 58.7%/42.8% | 3.1 (interpolated) | pass | 0.140 (unverified) | -0.15 |
| 809 | `cfg_5a74` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=377, direction=both, hold=session, stop=3.0, adx_filter=off | 133/448/382 | 963 | 39.7% | 6.9% | 0.76 | -14.2% | 420 | 1.15 | 34.6% | 478.8 | 5/5 | 1.00 | 0.63 | 0.13 | 4 | 9.9% | 0.75 | 0.47 | 35.9% | 30.8% | 19.6% | 39.1%/26.7% | 6.0 (interpolated) | pass | 0.117 (unverified) | 0.48 |
| 810 | `cfg_0fcb` | timeframe=15min, ma_type=SMA, fast_length=21, slow_length=233, direction=long, hold=session, stop=1.5, adx_filter=30 | 12/104/79 | 195 | 14.3% | 2.7% | 0.81 | -3.1% | 368 | 1.41 | 7.2% | 97.7 | 5/5 | 0.80 | 0.61 | 0.20 | 3 | 6.6% | 0.52 | 0.65 | 13.7% | 12.8% | 11.7% | 11.8%/7.0% | 11.1 (interpolated) | pass | 0.125 (unverified) | -0.21 |
| 811 | `cfg_4e0a` | timeframe=15min, ma_type=EMA, fast_length=13, slow_length=144, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 92/0/270 | 362 | 84.3% | 13.0% | 0.77 | -13.6% | 153 | 1.37 | 66.5% | 184.4 | 7/7 | 1.00 | 0.66 | 0.10 | 4 | 42.8% | 0.41 | 0.68 | 82.0% | 80.4% | 100.1% | 74.1%/53.2% | n/a (profitable_beyond_25.0x) | pass | 0.121 (unverified) | 0.55 |
| 812 | `cfg_a79a` | timeframe=5min, ma_type=SMA, fast_length=21, slow_length=89, direction=both, hold=session, stop=1.5, adx_filter=20 | 137/480/972 | 1589 | 73.1% | 11.6% | 1.10 | -11.4% | 431 | 1.18 | 36.1% | 810.1 | 6/6 | 0.83 | 0.80 | 0.29 | 5 | 40.8% | 0.38 | 0.31 | 64.3% | 51.2% | 72.2% | 64.0%/53.7% | 5.7 (interpolated) | pass | 0.332 (unverified) | 0.59 |
| 813 | `cfg_4bcd` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=377, direction=both, hold=session, stop=1.5, adx_filter=20 | 25/189/181 | 395 | 23.5% | 4.3% | 0.81 | -5.7% | 529 | 1.26 | 14.6% | 195.2 | 6/6 | 1.00 | 0.59 | 0.22 | 3 | 6.7% | 0.72 | 0.49 | 22.2% | 19.6% | 27.1% | 19.6%/14.0% | 8.7 (interpolated) | pass | 0.135 (unverified) | 0.46 |
| 814 | `cfg_d34f` | timeframe=15min, ma_type=SMA, fast_length=5, slow_length=34, direction=both, hold=overnight, stop=1.5, adx_filter=20 | 431/0/543 | 974 | 93.9% | 14.2% | 0.88 | -14.2% | 291 | 1.19 | 67.3% | 499.3 | 6/6 | 0.83 | 0.62 | 0.26 | 4 | 45.0% | 0.36 | 0.56 | 81.0% | 78.9% | 41.3% | 81.8%/58.9% | 10.4 (interpolated) | pass | 0.185 (unverified) | 0.65 |
| 815 | `cfg_46d8` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=55, direction=both, hold=session, stop=1.5, adx_filter=off | 57/439/459 | 955 | 38.6% | 6.8% | 0.80 | -9.2% | 968 | 1.17 | 31.9% | 480.1 | 5/5 | 1.00 | 0.60 | 0.19 | 3 | 3.8% | 0.90 | 0.41 | 32.4% | 26.7% | 13.1% | 36.6%/25.7% | 6.0 (interpolated) | pass | 0.131 (unverified) | 0.38 |
| 816 | `cfg_2c8b` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=233, direction=both, hold=session, stop=1.5, adx_filter=20 | 28/248/254 | 530 | 28.3% | 5.1% | 0.79 | -9.7% | 542 | 1.22 | 18.8% | 265.1 | 7/7 | 1.00 | 0.70 | 0.09 | 3 | 5.0% | 0.82 | 0.46 | 26.8% | 25.9% | 23.6% | 26.3%/18.5% | 7.8 (interpolated) | pass | 0.125 (unverified) | 0.40 |
| 817 | `cfg_9d3f` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=34, direction=long, hold=session, stop=1.5, adx_filter=20 | 58/311/328 | 697 | 31.0% | 5.6% | 0.78 | -11.1% | 431 | 1.19 | 23.3% | 349.4 | 6/6 | 1.00 | 0.47 | 0.31 | 4 | 14.7% | 0.53 | 0.52 | 24.4% | 21.7% | 13.7% | 28.4%/19.8% | 6.2 (interpolated) | pass | 0.118 (unverified) | 0.02 |
| 818 | `cfg_4a65` | timeframe=5min, ma_type=EMA, fast_length=21, slow_length=377, direction=long, hold=session, stop=3.0, adx_filter=30 | 32/242/159 | 433 | 27.0% | 4.9% | 0.90 | -7.0% | 463 | 1.29 | 17.3% | 215.4 | 5/5 | 1.00 | 0.74 | 0.15 | 4 | 16.1% | 0.41 | 0.47 | 23.6% | 22.2% | 10.6% | 23.3%/15.4% | 8.7 (interpolated) | pass | 0.184 (unverified) | -0.10 |
| 819 | `cfg_ace2` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=55, direction=both, hold=session, stop=none, adx_filter=off | 771/1231/0 | 2002 | 94.5% | 14.2% | 0.88 | -21.4% | 444 | 1.11 | 101.8% | 1026.2 | 6/6 | 1.00 | 0.65 | 0.23 | 3 | 39.1% | 0.59 | 0.31 | 72.7% | 66.6% | 64.4% | 94.4%/65.6% | 5.3 (interpolated) | pass | 0.185 (unverified) | 0.29 |
| 820 | `cfg_18f2` | timeframe=15min, ma_type=SMA, fast_length=13, slow_length=144, direction=both, hold=session, stop=1.5, adx_filter=off | 37/331/343 | 711 | 32.2% | 5.7% | 0.79 | -11.8% | 500 | 1.18 | 24.3% | 356.5 | 6/6 | 0.83 | 0.51 | 0.28 | 4 | 7.6% | 0.76 | 0.51 | 30.4% | 26.0% | 11.8% | 28.3%/18.3% | 6.6 (interpolated) | pass | 0.126 (unverified) | -0.04 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 34.9% / 2.25 / 565 | 5.4% / 0.65 / 564 | 13.4% / 0.86 / 564 | -1.5% / -0.11 / 598 | 72.9% / 3.60 / 518 |
| 2 | 7.8% / 0.89 / 219 | 5.5% / 0.96 / 202 | 2.0% / 0.25 / 187 | 14.6% / 2.26 / 206 | 43.1% / 3.10 / 221 |
| 3 | 5.2% / 0.63 / 249 | 8.5% / 1.37 / 224 | 0.9% / 0.14 / 217 | 11.4% / 1.75 / 223 | 50.2% / 3.52 / 226 |
| 4 | 13.3% / 1.36 / 199 | 3.5% / 0.65 / 191 | 11.6% / 1.13 / 186 | 8.2% / 1.35 / 200 | 33.0% / 2.65 / 197 |
| 5 | 23.8% / 2.18 / 235 | 4.2% / 0.67 / 251 | 1.4% / 0.19 / 264 | 6.6% / 1.01 / 259 | 55.2% / 3.58 / 252 |
| 6 | 9.2% / 1.09 / 179 | 6.1% / 1.05 / 185 | 9.3% / 0.99 / 175 | 8.7% / 1.44 / 202 | 35.0% / 2.79 / 184 |
| 7 | 35.1% / 2.23 / 657 | 0.3% / 0.08 / 676 | 6.8% / 0.48 / 661 | 7.0% / 0.72 / 688 | 80.1% / 3.66 / 596 |
| 8 | 25.9% / 1.79 / 469 | 3.6% / 0.46 / 489 | 14.3% / 0.99 / 439 | 2.1% / 0.28 / 494 | 74.8% / 4.00 / 423 |
| 9 | 9.8% / 1.17 / 172 | 4.9% / 0.96 / 167 | 13.1% / 1.31 / 158 | 8.3% / 1.42 / 187 | 31.2% / 2.86 / 170 |
| 10 | 4.4% / 0.87 / 119 | 5.4% / 1.12 / 144 | 12.9% / 1.65 / 155 | 7.7% / 1.83 / 136 | 19.7% / 2.13 / 121 |
| 11 | 5.3% / 1.05 / 112 | 3.8% / 0.83 / 130 | 13.1% / 1.72 / 140 | 7.5% / 1.81 / 128 | 20.4% / 2.21 / 116 |
| 12 | 8.2% / 1.04 / 286 | 9.6% / 1.57 / 300 | 13.4% / 1.18 / 297 | 7.2% / 1.12 / 309 | 27.7% / 2.17 / 256 |
| 13 | 1.7% / 0.20 / 143 | -1.2% / -0.09 / 141 | 59.2% / 2.57 / 121 | 19.9% / 1.57 / 127 | 65.7% / 2.62 / 136 |
| 14 | 25.9% / 1.92 / 504 | 3.2% / 0.44 / 508 | 7.6% / 0.58 / 554 | 9.7% / 1.06 / 545 | 43.6% / 2.58 / 514 |
| 15 | 18.4% / 1.76 / 237 | 0.1% / 0.05 / 240 | 11.6% / 1.12 / 204 | 9.9% / 1.49 / 241 | 25.1% / 2.04 / 259 |
| 16 | 7.5% / 0.62 / 128 | 3.1% / 0.34 / 137 | 63.0% / 2.83 / 121 | 22.4% / 1.77 / 134 | 49.3% / 2.22 / 125 |
| 17 | 28.0% / 2.12 / 265 | 2.5% / 0.36 / 283 | 3.5% / 0.32 / 292 | 7.7% / 0.95 / 281 | 67.4% / 3.40 / 278 |
| 18 | 2.5% / 0.50 / 117 | 7.6% / 1.52 / 131 | 11.1% / 1.47 / 145 | 8.6% / 2.07 / 129 | 18.4% / 2.07 / 123 |
| 19 | 26.1% / 1.99 / 277 | -0.1% / 0.02 / 301 | 3.0% / 0.28 / 316 | 7.5% / 0.94 / 296 | 63.5% / 3.24 / 299 |
| 20 | 7.2% / 1.35 / 102 | 5.4% / 1.15 / 118 | 12.5% / 1.73 / 117 | 9.5% / 2.37 / 113 | 9.8% / 1.20 / 116 |
| 21 | 8.6% / 1.07 / 180 | -0.5% / -0.07 / 167 | 7.4% / 0.83 / 156 | 8.8% / 1.50 / 186 | 28.8% / 2.50 / 177 |
| 22 | 4.5% / 0.82 / 120 | 5.8% / 1.16 / 131 | 13.2% / 1.81 / 120 | 11.0% / 2.46 / 128 | 18.9% / 2.10 / 118 |
| 23 | 34.1% / 2.36 / 598 | 4.9% / 0.60 / 587 | 11.4% / 0.82 / 613 | 11.6% / 1.21 / 625 | 60.0% / 3.26 / 579 |
| 24 | -4.7% / -0.72 / 68 | 2.0% / 0.31 / 70 | 60.5% / 3.28 / 54 | 23.3% / 2.33 / 59 | 12.7% / 0.93 / 61 |
| 25 | 7.8% / 1.45 / 108 | 4.6% / 1.01 / 120 | 9.5% / 1.43 / 117 | 8.9% / 2.30 / 116 | 14.2% / 1.73 / 121 |
| 26 | 3.8% / 0.75 / 111 | 5.3% / 1.13 / 120 | 13.1% / 1.80 / 117 | 9.8% / 2.35 / 120 | 13.7% / 1.62 / 114 |
| 27 | 17.6% / 1.74 / 182 | 1.2% / 0.25 / 176 | 11.7% / 1.16 / 167 | 5.5% / 0.95 / 198 | 29.3% / 2.52 / 179 |
| 28 | 5.3% / 0.88 / 128 | 6.7% / 1.20 / 156 | 11.2% / 1.28 / 155 | 7.7% / 1.61 / 144 | 26.1% / 2.39 / 128 |
| 29 | 10.4% / 0.78 / 140 | -3.1% / -0.26 / 164 | 39.8% / 2.02 / 139 | 16.9% / 1.45 / 146 | 43.4% / 2.06 / 146 |
| 30 | 1.6% / 0.26 / 59 | -1.4% / -0.18 / 63 | 47.1% / 2.69 / 50 | 16.8% / 1.88 / 57 | 10.9% / 0.87 / 55 |
| 31 | 8.4% / 1.31 / 109 | 3.7% / 0.61 / 127 | 23.9% / 2.82 / 123 | 11.3% / 2.02 / 117 | 7.9% / 0.89 / 120 |
| 32 | 0.6% / 0.12 / 92 | 1.0% / 0.18 / 108 | 27.0% / 2.81 / 106 | 17.6% / 2.81 / 98 | 8.7% / 0.89 / 101 |
| 33 | 0.6% / 0.12 / 73 | -1.2% / -0.13 / 71 | 46.8% / 2.95 / 65 | 22.9% / 2.40 / 62 | 5.7% / 0.49 / 65 |
| 34 | -1.8% / -0.06 / 164 | -6.5% / -0.63 / 155 | 51.1% / 2.29 / 143 | 20.7% / 1.66 / 140 | 59.7% / 2.36 / 156 |
| 35 | 4.0% / 0.58 / 62 | -0.5% / -0.04 / 67 | 40.5% / 2.76 / 57 | 22.8% / 2.47 / 62 | 12.2% / 0.93 / 59 |
| 36 | 21.5% / 1.77 / 331 | 6.8% / 1.01 / 332 | 0.5% / 0.10 / 303 | 13.3% / 1.80 / 329 | 31.6% / 2.43 / 309 |
| 37 | 18.1% / 1.49 / 242 | 2.8% / 0.42 / 230 | 12.8% / 0.97 / 229 | 8.8% / 1.17 / 230 | 39.0% / 2.41 / 224 |
| 38 | 4.8% / 0.43 / 356 | 18.2% / 2.13 / 321 | -3.2% / -0.14 / 281 | 21.0% / 2.41 / 307 | 59.9% / 3.16 / 319 |
| 39 | -0.2% / -0.02 / 127 | 6.8% / 1.59 / 116 | 10.0% / 1.48 / 113 | 9.0% / 2.15 / 113 | 16.1% / 1.90 / 102 |
| 40 | 32.4% / 1.83 / 527 | 0.1% / 0.06 / 487 | 14.0% / 0.83 / 454 | 11.9% / 1.08 / 482 | 66.8% / 2.77 / 461 |
| 41 | 7.7% / 1.00 / 242 | 6.3% / 1.16 / 256 | 15.5% / 1.49 / 231 | 10.7% / 1.63 / 262 | 33.6% / 2.66 / 209 |
| 42 | 0.8% / 0.20 / 109 | 3.4% / 0.90 / 107 | 10.9% / 1.61 / 97 | 10.9% / 2.61 / 105 | 10.6% / 1.40 / 98 |
| 43 | 7.3% / 0.61 / 411 | 11.3% / 1.32 / 403 | -1.9% / -0.05 / 350 | 12.4% / 1.35 / 394 | 58.9% / 3.05 / 380 |
| 44 | 4.7% / 0.78 / 134 | 5.4% / 0.97 / 164 | 12.0% / 1.35 / 171 | 8.1% / 1.66 / 153 | 25.2% / 2.38 / 133 |
| 45 | 1.2% / 0.23 / 100 | 3.0% / 0.49 / 113 | 27.0% / 2.92 / 111 | 15.4% / 2.46 / 104 | 9.5% / 1.00 / 104 |
| 46 | 14.8% / 1.24 / 260 | 6.9% / 0.93 / 241 | 10.1% / 0.78 / 219 | 13.5% / 1.71 / 233 | 38.4% / 2.35 / 243 |
| 47 | 2.2% / 0.35 / 169 | 3.2% / 0.73 / 178 | 9.2% / 0.98 / 151 | 16.3% / 2.77 / 173 | 17.2% / 1.83 / 153 |
| 48 | 30.4% / 1.74 / 470 | 1.2% / 0.18 / 448 | 10.5% / 0.63 / 402 | 6.6% / 0.66 / 438 | 66.8% / 2.82 / 426 |
| 49 | 12.6% / 1.08 / 286 | 7.1% / 0.97 / 258 | 5.4% / 0.46 / 247 | 11.6% / 1.44 / 245 | 51.0% / 2.94 / 250 |
| 50 | 10.7% / 1.30 / 333 | 8.2% / 1.29 / 356 | 14.6% / 1.19 / 347 | 12.7% / 1.74 / 358 | 23.4% / 1.84 / 292 |
| 51 | 7.3% / 0.78 / 94 | 10.9% / 1.12 / 117 | 43.8% / 2.89 / 125 | 9.2% / 0.99 / 102 | 8.3% / 0.60 / 95 |
| 52 | 33.7% / 1.95 / 684 | 0.6% / 0.11 / 711 | -3.0% / -0.07 / 692 | -3.1% / -0.24 / 717 | 107.9% / 4.07 / 633 |
| 53 | 7.0% / 1.29 / 133 | 9.6% / 1.95 / 142 | 11.1% / 1.48 / 139 | 7.9% / 1.93 / 134 | 7.9% / 0.99 / 141 |
| 54 | 0.7% / 0.15 / 89 | 5.4% / 0.80 / 104 | 26.5% / 2.72 / 99 | 21.2% / 3.10 / 91 | 7.9% / 0.72 / 94 |
| 55 | 2.4% / 0.31 / 68 | 2.9% / 0.36 / 70 | 61.9% / 3.04 / 54 | 18.1% / 1.72 / 59 | 11.6% / 0.79 / 61 |
| 56 | 20.6% / 1.59 / 376 | -1.4% / -0.14 / 406 | 16.7% / 1.28 / 374 | 0.4% / 0.09 / 405 | 48.0% / 2.95 / 348 |
| 57 | 15.4% / 1.36 / 337 | 4.0% / 0.61 / 344 | -2.2% / -0.11 / 284 | 9.7% / 1.37 / 323 | 38.1% / 2.63 / 308 |
| 58 | 2.3% / 0.27 / 79 | 10.5% / 1.06 / 77 | 65.5% / 3.18 / 66 | 15.1% / 1.44 / 65 | 1.8% / 0.19 / 72 |
| 59 | 26.6% / 1.61 / 516 | -3.3% / -0.29 / 529 | 2.1% / 0.21 / 470 | 0.7% / 0.12 / 538 | 94.7% / 3.90 / 465 |
| 60 | 8.7% / 0.92 / 86 | 10.1% / 1.05 / 105 | 50.3% / 2.90 / 107 | 10.2% / 1.11 / 93 | 7.5% / 0.54 / 90 |
| 61 | 6.2% / 0.86 / 206 | 7.4% / 1.42 / 214 | 5.8% / 0.67 / 188 | 7.1% / 1.27 / 218 | 12.8% / 1.37 / 175 |
| 62 | 32.3% / 2.35 / 430 | 2.4% / 0.36 / 426 | 2.8% / 0.27 / 454 | 6.9% / 0.86 / 443 | 41.9% / 2.68 / 444 |
| 63 | 16.1% / 1.31 / 462 | 7.9% / 1.02 / 433 | -2.9% / -0.15 / 398 | 13.9% / 1.64 / 414 | 32.5% / 2.21 / 431 |
| 64 | 7.1% / 1.35 / 109 | 6.9% / 1.42 / 125 | 7.4% / 1.12 / 124 | 10.3% / 2.44 / 121 | 11.1% / 1.36 / 123 |
| 65 | 11.0% / 0.77 / 150 | -3.1% / -0.28 / 143 | 32.0% / 1.68 / 138 | 19.0% / 1.50 / 133 | 49.4% / 2.14 / 139 |
| 66 | 15.5% / 0.91 / 203 | 2.4% / 0.27 / 193 | 55.6% / 2.08 / 161 | 20.6% / 1.53 / 173 | 54.2% / 2.12 / 177 |
| 67 | 4.9% / 1.05 / 83 | 2.9% / 0.84 / 86 | 11.3% / 1.83 / 81 | 9.4% / 2.45 / 101 | 10.9% / 1.69 / 78 |
| 68 | 8.8% / 1.28 / 82 | 0.9% / 0.15 / 95 | 24.4% / 2.52 / 93 | 16.4% / 2.39 / 84 | 8.4% / 0.76 / 89 |
| 69 | -0.7% / -0.10 / 62 | 13.2% / 1.80 / 73 | 40.2% / 2.90 / 65 | 18.5% / 2.17 / 73 | 2.9% / 0.32 / 70 |
| 70 | 0.8% / 0.21 / 96 | 1.6% / 0.44 / 98 | 13.8% / 1.90 / 99 | 9.8% / 2.43 / 106 | 9.9% / 1.36 / 89 |
| 71 | 4.7% / 0.92 / 102 | 4.7% / 1.03 / 114 | 12.9% / 1.80 / 115 | 9.5% / 2.35 / 113 | 10.9% / 1.33 / 113 |
| 72 | 16.6% / 1.36 / 403 | 5.9% / 0.79 / 407 | 0.0% / 0.07 / 355 | 2.6% / 0.37 / 413 | 43.2% / 2.91 / 361 |
| 73 | 26.7% / 2.20 / 289 | 3.7% / 0.60 / 292 | 6.7% / 0.61 / 269 | 10.0% / 1.35 / 282 | 17.9% / 1.54 / 280 |
| 74 | 9.4% / 1.35 / 78 | 1.9% / 0.30 / 91 | 33.8% / 2.84 / 88 | 17.3% / 2.37 / 79 | 1.7% / 0.19 / 88 |
| 75 | 13.1% / 1.18 / 235 | 4.5% / 0.65 / 221 | 10.8% / 0.84 / 199 | 14.0% / 1.81 / 225 | 37.2% / 2.32 / 224 |
| 76 | 12.8% / 1.11 / 394 | 10.0% / 1.34 / 396 | 5.5% / 0.47 / 377 | 11.5% / 1.53 / 377 | 34.1% / 2.37 / 375 |
| 77 | 2.2% / 0.60 / 87 | 6.2% / 1.58 / 113 | 9.9% / 1.69 / 100 | 7.5% / 1.88 / 116 | 8.2% / 1.22 / 95 |
| 78 | 15.9% / 1.57 / 215 | -2.3% / -0.38 / 215 | 13.9% / 1.35 / 187 | 3.2% / 0.55 / 216 | 21.6% / 1.84 / 234 |
| 79 | 11.8% / 1.00 / 471 | 5.7% / 0.81 / 458 | 2.9% / 0.28 / 453 | 13.9% / 1.74 / 447 | 30.6% / 2.09 / 435 |
| 80 | 8.6% / 1.52 / 133 | 6.9% / 1.43 / 147 | 13.3% / 1.87 / 142 | 6.2% / 1.62 / 139 | 6.1% / 0.85 / 148 |
| 81 | 4.6% / 1.00 / 90 | -0.1% / -0.01 / 90 | 13.2% / 1.92 / 87 | 7.8% / 2.08 / 108 | 15.1% / 1.98 / 88 |
| 82 | 4.1% / 0.52 / 187 | 17.8% / 2.74 / 179 | 3.8% / 0.40 / 153 | 16.1% / 2.56 / 168 | 23.1% / 1.91 / 158 |
| 83 | 6.4% / 0.52 / 121 | -4.2% / -0.40 / 127 | 32.7% / 1.72 / 111 | 11.7% / 0.99 / 121 | 48.6% / 2.15 / 120 |
| 84 | 8.2% / 1.14 / 143 | 3.3% / 0.54 / 177 | 3.6% / 0.40 / 187 | 5.3% / 0.94 / 165 | 31.6% / 2.61 / 138 |
| 85 | 17.9% / 1.25 / 480 | 8.2% / 0.93 / 446 | 0.6% / 0.11 / 403 | 15.3% / 1.62 / 443 | 62.5% / 3.06 / 418 |
| 86 | 13.3% / 1.06 / 519 | 8.1% / 1.02 / 492 | 6.5% / 0.51 / 440 | 16.5% / 1.84 / 508 | 36.5% / 2.40 / 509 |
| 87 | 13.2% / 1.12 / 389 | 8.2% / 1.15 / 350 | 1.1% / 0.15 / 316 | 15.7% / 1.99 / 319 | 25.1% / 1.86 / 380 |
| 88 | 11.4% / 1.18 / 83 | 2.6% / 0.37 / 88 | 52.1% / 2.68 / 73 | 14.4% / 1.54 / 83 | 2.4% / 0.24 / 84 |
| 89 | 13.3% / 0.88 / 166 | -4.6% / -0.42 / 177 | 60.1% / 1.98 / 145 | 7.8% / 0.69 / 167 | 54.7% / 2.13 / 168 |
| 90 | 17.3% / 1.24 / 425 | 3.8% / 0.46 / 436 | 4.9% / 0.38 / 415 | 4.6% / 0.55 / 395 | 55.9% / 2.89 / 418 |
| 91 | 29.3% / 2.06 / 379 | 4.3% / 0.53 / 394 | 2.0% / 0.21 / 329 | 8.6% / 0.98 / 375 | 45.8% / 2.52 / 374 |
| 92 | 4.4% / 0.70 / 143 | 8.1% / 1.74 / 140 | 5.4% / 0.66 / 122 | 16.5% / 2.97 / 143 | 22.6% / 2.39 / 124 |
| 93 | 37.6% / 2.25 / 642 | 9.3% / 0.93 / 636 | -0.7% / 0.04 / 649 | 5.1% / 0.53 / 665 | 74.3% / 3.23 / 609 |
| 94 | 3.1% / 0.40 / 56 | 6.4% / 0.79 / 58 | 52.2% / 2.76 / 52 | 12.4% / 1.34 / 55 | 14.4% / 1.00 / 52 |
| 95 | 22.8% / 1.93 / 275 | 5.8% / 0.90 / 270 | -5.1% / -0.43 / 246 | 4.5% / 0.75 / 282 | 34.7% / 2.61 / 270 |
| 96 | 9.1% / 1.03 / 344 | 8.8% / 1.24 / 377 | 12.7% / 0.98 / 370 | 6.9% / 0.90 / 374 | 33.6% / 2.23 / 308 |
| 97 | 10.7% / 1.31 / 178 | 5.8% / 1.11 / 203 | 12.3% / 1.33 / 185 | 10.0% / 1.43 / 213 | 23.2% / 2.04 / 200 |
| 98 | 17.5% / 1.27 / 378 | 2.3% / 0.31 / 396 | 6.8% / 0.50 / 364 | 8.3% / 1.00 / 351 | 53.5% / 2.76 / 373 |
| 99 | 37.6% / 1.91 / 588 | -1.5% / -0.08 / 634 | 5.8% / 0.37 / 604 | 6.3% / 0.55 / 630 | 54.1% / 2.14 / 596 |
| 100 | -2.4% / -0.23 / 75 | 5.3% / 0.69 / 78 | 47.8% / 2.67 / 64 | 25.7% / 2.45 / 67 | 10.8% / 0.77 / 64 |
| 101 | 7.3% / 0.81 / 232 | 6.7% / 1.09 / 237 | 3.5% / 0.39 / 200 | 8.6% / 1.39 / 229 | 30.3% / 2.57 / 226 |
| 102 | 13.3% / 1.38 / 220 | 3.5% / 0.56 / 237 | -3.3% / -0.28 / 234 | 12.0% / 1.81 / 247 | 37.2% / 2.67 / 238 |
| 103 | 8.4% / 0.84 / 283 | 2.2% / 0.39 / 255 | 11.0% / 0.97 / 231 | 9.9% / 1.40 / 245 | 30.0% / 2.34 / 265 |
| 104 | 0.7% / 0.13 / 149 | 3.0% / 0.59 / 155 | 6.2% / 0.75 / 144 | 7.2% / 1.29 / 179 | 35.7% / 3.07 / 169 |
| 105 | 5.5% / 0.70 / 94 | 5.7% / 0.64 / 117 | 45.5% / 3.01 / 125 | 8.5% / 0.97 / 102 | 9.9% / 0.70 / 95 |
| 106 | 1.8% / 0.20 / 175 | 5.0% / 0.52 / 172 | 47.1% / 2.03 / 153 | 18.1% / 1.44 / 160 | 48.9% / 2.10 / 150 |
| 107 | 0.9% / 0.16 / 216 | 2.0% / 0.39 / 239 | 19.7% / 1.95 / 241 | 3.2% / 0.62 / 236 | 13.0% / 1.25 / 197 |
| 108 | 26.5% / 1.44 / 564 | -4.9% / -0.39 / 597 | 22.7% / 1.14 / 546 | -4.4% / -0.26 / 598 | 98.2% / 3.43 / 518 |
| 109 | 7.0% / 0.83 / 298 | 10.7% / 1.52 / 323 | 5.7% / 0.51 / 317 | 7.0% / 0.94 / 331 | 33.8% / 2.30 / 272 |
| 110 | -2.1% / -0.13 / 133 | 12.6% / 1.25 / 128 | 43.5% / 1.90 / 113 | 22.0% / 1.89 / 124 | 9.0% / 0.59 / 114 |
| 111 | 11.7% / 0.83 / 129 | -2.7% / -0.23 / 133 | 29.1% / 1.61 / 121 | 15.1% / 1.30 / 130 | 34.7% / 1.75 / 123 |
| 112 | 36.9% / 2.09 / 463 | -9.0% / -0.85 / 480 | 10.2% / 0.62 / 453 | 14.4% / 1.26 / 458 | 55.9% / 2.37 / 464 |
| 113 | 6.8% / 1.26 / 121 | 7.9% / 1.63 / 130 | 5.4% / 0.79 / 133 | 8.3% / 2.06 / 125 | 9.1% / 1.10 / 125 |
| 114 | 7.8% / 0.93 / 247 | 12.7% / 1.93 / 240 | 7.6% / 0.71 / 212 | 13.8% / 2.03 / 238 | 22.5% / 1.75 / 206 |
| 115 | 5.4% / 0.51 / 83 | 9.4% / 0.91 / 88 | 58.3% / 2.69 / 73 | 12.6% / 1.13 / 83 | 8.9% / 0.57 / 84 |
| 116 | 2.2% / 0.38 / 130 | 6.3% / 1.07 / 146 | 13.3% / 1.52 / 133 | 9.3% / 1.86 / 143 | 17.9% / 1.74 / 129 |
| 117 | 16.3% / 1.33 / 323 | 6.8% / 0.94 / 276 | -1.5% / -0.06 / 258 | 22.2% / 2.42 / 294 | 35.8% / 2.12 / 335 |
| 118 | 21.6% / 1.11 / 149 | -3.2% / -0.18 / 161 | 76.4% / 2.20 / 128 | 1.9% / 0.20 / 151 | 51.7% / 1.83 / 151 |
| 119 | 3.4% / 0.37 / 73 | 9.6% / 1.03 / 71 | 47.3% / 2.39 / 66 | 13.1% / 1.36 / 69 | -0.4% / 0.05 / 77 |
| 120 | 7.3% / 0.86 / 62 | 8.7% / 1.08 / 73 | 40.9% / 2.55 / 65 | 13.3% / 1.41 / 73 | 7.5% / 0.60 / 70 |
| 121 | 11.3% / 1.21 / 218 | 6.3% / 1.09 / 223 | 9.7% / 0.96 / 190 | 7.9% / 1.28 / 214 | 17.3% / 1.69 / 214 |
| 122 | 3.5% / 0.55 / 143 | 6.3% / 1.08 / 150 | 10.8% / 1.25 / 147 | 9.0% / 1.76 / 147 | 17.8% / 1.67 / 142 |
| 123 | 8.7% / 1.21 / 138 | 4.9% / 0.81 / 169 | 4.8% / 0.51 / 177 | 6.7% / 1.15 / 160 | 30.6% / 2.46 / 134 |
| 124 | 10.7% / 0.75 / 149 | -6.3% / -0.62 / 161 | 52.6% / 1.80 / 128 | 8.0% / 0.72 / 151 | 55.3% / 2.20 / 151 |
| 125 | 3.7% / 0.75 / 95 | 3.9% / 0.87 / 115 | 11.7% / 1.67 / 107 | 9.1% / 2.27 / 111 | 9.6% / 1.23 / 107 |
| 126 | 6.9% / 0.63 / 83 | 14.3% / 1.31 / 88 | 60.8% / 2.76 / 73 | 15.5% / 1.30 / 83 | 3.9% / 0.30 / 84 |
| 127 | 14.0% / 1.22 / 216 | 1.9% / 0.32 / 212 | 13.3% / 1.02 / 196 | 7.6% / 1.07 / 221 | 38.8% / 2.69 / 203 |
| 128 | 25.4% / 1.74 / 355 | -1.7% / -0.16 / 365 | 6.6% / 0.47 / 307 | 4.6% / 0.55 / 319 | 49.1% / 2.56 / 335 |
| 129 | 38.2% / 2.05 / 531 | -5.4% / -0.48 / 554 | 8.5% / 0.54 / 526 | 4.6% / 0.45 / 539 | 62.3% / 2.53 / 529 |
| 130 | 10.7% / 1.17 / 444 | 5.2% / 0.84 / 428 | 7.0% / 0.66 / 440 | 14.2% / 1.81 / 459 | 18.3% / 1.37 / 409 |
| 131 | 4.9% / 0.88 / 136 | 9.2% / 1.83 / 144 | 8.2% / 1.11 / 140 | 7.0% / 1.66 / 136 | 13.3% / 1.48 / 140 |
| 132 | -3.7% / -0.45 / 62 | 10.7% / 1.37 / 62 | 47.3% / 2.61 / 54 | 22.9% / 2.17 / 62 | -2.2% / -0.09 / 60 |
| 133 | -4.9% / -0.40 / 109 | 16.4% / 1.62 / 93 | 43.2% / 2.01 / 87 | 32.3% / 2.49 / 85 | 14.4% / 0.87 / 88 |
| 134 | 6.3% / 0.58 / 101 | 11.7% / 1.13 / 96 | 58.6% / 2.72 / 78 | 16.5% / 1.39 / 85 | -1.6% / 0.00 / 89 |
| 135 | 1.6% / 0.27 / 67 | 10.5% / 1.18 / 71 | 30.8% / 1.94 / 59 | 20.6% / 2.18 / 67 | 9.4% / 0.73 / 67 |
| 136 | 22.3% / 1.26 / 492 | -0.2% / 0.03 / 486 | 21.0% / 1.04 / 456 | 5.2% / 0.49 / 482 | 62.7% / 2.43 / 459 |
| 137 | 27.2% / 2.18 / 246 | 5.2% / 0.73 / 239 | -4.2% / -0.27 / 207 | 9.9% / 1.30 / 255 | 29.0% / 2.02 / 247 |
| 138 | 5.9% / 1.11 / 127 | 6.2% / 1.30 / 137 | 6.6% / 0.93 / 140 | 8.4% / 2.03 / 131 | 9.2% / 1.21 / 138 |
| 139 | 18.3% / 0.95 / 203 | -3.1% / -0.18 / 193 | 64.1% / 1.87 / 161 | 12.4% / 0.85 / 173 | 41.2% / 1.54 / 177 |
| 140 | 2.5% / 0.33 / 28 | 19.7% / 2.04 / 23 | 41.9% / 2.01 / 28 | 14.3% / 1.28 / 39 | -0.5% / 0.04 / 32 |
| 141 | 2.6% / 0.31 / 77 | 13.0% / 1.30 / 71 | 45.2% / 2.34 / 64 | 12.7% / 1.26 / 73 | 8.4% / 0.57 / 73 |
| 142 | 9.9% / 1.26 / 258 | 6.0% / 1.11 / 266 | 11.4% / 1.03 / 290 | 13.4% / 1.95 / 283 | 4.7% / 0.50 / 247 |
| 143 | 2.8% / 0.47 / 109 | 5.4% / 0.82 / 123 | 18.5% / 1.98 / 118 | 10.2% / 1.97 / 114 | 12.4% / 1.19 / 114 |
| 144 | 16.9% / 1.47 / 333 | -0.1% / 0.03 / 352 | 9.2% / 0.81 / 310 | 3.9% / 0.57 / 351 | 26.0% / 2.01 / 302 |
| 145 | 2.0% / 0.36 / 127 | 5.1% / 1.18 / 126 | 13.4% / 1.60 / 115 | 10.9% / 2.24 / 130 | 10.3% / 1.40 / 114 |
| 146 | 11.2% / 1.33 / 96 | 10.9% / 1.38 / 108 | 13.1% / 1.18 / 111 | 11.5% / 1.57 / 102 | 12.6% / 0.99 / 98 |
| 147 | 2.3% / 0.28 / 88 | 10.1% / 1.02 / 81 | 56.8% / 2.84 / 69 | 13.7% / 1.30 / 75 | 1.8% / 0.19 / 87 |
| 148 | 6.1% / 0.72 / 260 | 5.4% / 0.83 / 282 | 6.4% / 0.60 / 249 | 8.0% / 1.13 / 286 | 37.8% / 2.58 / 230 |
| 149 | 19.4% / 1.01 / 166 | -3.0% / -0.15 / 177 | 76.9% / 2.18 / 145 | 6.9% / 0.51 / 167 | 53.7% / 1.87 / 168 |
| 150 | -3.7% / -0.34 / 122 | 7.9% / 0.98 / 124 | 56.6% / 2.63 / 103 | 17.1% / 1.75 / 111 | 20.5% / 1.25 / 101 |
| 151 | 0.8% / 0.15 / 49 | 5.4% / 0.70 / 51 | 42.2% / 2.40 / 40 | 20.5% / 2.22 / 48 | 6.0% / 0.52 / 49 |
| 152 | 3.8% / 0.55 / 107 | 3.0% / 0.45 / 109 | 32.8% / 2.78 / 109 | 16.5% / 2.18 / 102 | 7.0% / 0.57 / 101 |
| 153 | 12.0% / 0.87 / 100 | 2.5% / 0.27 / 103 | 25.3% / 1.46 / 83 | 18.9% / 1.45 / 99 | 37.7% / 1.74 / 104 |
| 154 | 1.9% / 0.20 / 156 | -3.0% / -0.23 / 152 | 31.7% / 1.49 / 132 | 24.3% / 1.86 / 143 | 61.1% / 2.45 / 129 |
| 155 | 16.9% / 1.39 / 406 | 1.2% / 0.19 / 400 | 8.4% / 0.64 / 447 | 6.7% / 0.84 / 443 | 23.8% / 1.64 / 417 |
| 156 | 5.0% / 0.58 / 270 | 10.4% / 1.52 / 261 | -4.6% / -0.32 / 229 | 7.1% / 1.12 / 258 | 40.6% / 2.99 / 244 |
| 157 | 0.5% / 0.12 / 132 | 8.1% / 1.55 / 130 | 13.0% / 1.53 / 117 | 10.3% / 2.05 / 122 | 10.2% / 1.13 / 110 |
| 158 | 11.0% / 1.19 / 85 | -0.5% / -0.04 / 86 | 34.0% / 2.14 / 84 | 18.6% / 1.89 / 88 | 6.3% / 0.50 / 82 |
| 159 | 26.0% / 2.23 / 255 | 3.0% / 0.51 / 245 | 1.1% / 0.16 / 219 | 2.6% / 0.42 / 251 | 20.8% / 1.82 / 247 |
| 160 | 8.0% / 0.62 / 121 | 4.6% / 0.50 / 119 | 18.3% / 1.11 / 110 | 17.8% / 1.48 / 117 | 37.7% / 1.95 / 109 |
| 161 | -2.5% / -0.37 / 74 | 2.2% / 0.35 / 83 | 37.1% / 2.65 / 80 | 14.6% / 1.95 / 75 | 6.0% / 0.53 / 81 |
| 162 | 0.0% / 0.04 / 146 | 10.4% / 1.88 / 137 | 10.8% / 1.29 / 131 | 8.3% / 1.78 / 127 | 13.6% / 1.43 / 112 |
| 163 | 9.4% / 0.91 / 322 | 6.5% / 1.06 / 289 | 3.8% / 0.36 / 264 | 16.3% / 2.10 / 282 | 24.2% / 1.86 / 314 |
| 164 | 7.7% / 0.84 / 275 | 12.3% / 1.71 / 319 | 16.5% / 1.20 / 295 | 13.0% / 1.65 / 310 | 23.3% / 1.59 / 270 |
| 165 | 36.8% / 2.17 / 470 | -3.9% / -0.36 / 479 | 9.2% / 0.57 / 425 | 3.5% / 0.38 / 476 | 60.1% / 2.61 / 452 |
| 166 | 2.8% / 0.38 / 73 | -0.1% / 0.03 / 79 | 41.4% / 2.40 / 63 | 13.7% / 1.56 / 74 | 1.5% / 0.18 / 76 |
| 167 | 13.1% / 0.78 / 232 | 4.6% / 0.46 / 214 | 56.8% / 2.03 / 190 | 22.1% / 1.55 / 201 | 41.8% / 1.68 / 214 |
| 168 | 11.3% / 1.28 / 324 | 13.3% / 1.90 / 332 | 15.5% / 1.14 / 345 | 8.5% / 1.17 / 340 | 24.4% / 1.74 / 295 |
| 169 | 9.8% / 0.81 / 79 | 7.5% / 0.71 / 84 | 14.1% / 1.04 / 73 | 17.6% / 1.36 / 90 | 49.2% / 2.19 / 82 |
| 170 | 20.8% / 1.68 / 243 | 1.0% / 0.16 / 249 | 14.1% / 1.00 / 241 | 6.6% / 0.87 / 249 | 30.9% / 1.85 / 247 |
| 171 | 10.6% / 1.27 / 89 | 8.3% / 1.05 / 104 | 17.1% / 1.50 / 99 | 14.9% / 1.98 / 91 | 6.0% / 0.51 / 94 |
| 172 | 19.3% / 1.93 / 227 | 2.9% / 0.47 / 228 | -2.0% / -0.14 / 240 | 12.6% / 1.91 / 245 | 28.1% / 2.10 / 249 |
| 173 | 17.6% / 1.48 / 227 | 3.6% / 0.53 / 248 | 9.1% / 0.73 / 241 | 6.2% / 0.79 / 249 | 35.6% / 2.13 / 249 |
| 174 | 11.0% / 1.30 / 100 | 8.8% / 1.16 / 113 | 16.8% / 1.50 / 111 | 10.7% / 1.53 / 104 | 10.6% / 0.95 / 104 |
| 175 | -3.7% / -0.38 / 116 | 7.7% / 0.92 / 107 | 51.1% / 2.42 / 95 | 19.4% / 1.88 / 100 | -3.5% / -0.18 / 107 |
| 176 | 4.8% / 0.48 / 257 | 6.9% / 0.93 / 246 | -4.5% / -0.30 / 210 | 11.3% / 1.44 / 242 | 52.0% / 3.18 / 245 |
| 177 | 8.0% / 0.72 / 140 | 6.8% / 0.67 / 157 | 64.3% / 2.95 / 141 | 8.8% / 0.79 / 152 | 2.4% / 0.22 / 121 |
| 178 | 22.1% / 1.37 / 540 | 1.7% / 0.23 / 586 | 0.4% / 0.11 / 551 | 9.3% / 0.89 / 582 | 58.0% / 2.56 / 549 |
| 179 | 7.7% / 0.68 / 122 | 7.7% / 0.75 / 134 | 65.3% / 2.98 / 110 | 13.9% / 1.21 / 125 | 0.0% / 0.09 / 105 |
| 180 | 0.7% / 0.13 / 218 | 1.6% / 0.19 / 187 | 56.7% / 1.70 / 173 | 20.9% / 1.42 / 171 | 57.8% / 2.05 / 176 |
| 181 | 1.7% / 0.20 / 107 | 4.8% / 0.49 / 110 | 17.1% / 1.06 / 103 | 14.0% / 1.25 / 110 | 44.7% / 2.07 / 104 |
| 182 | 20.4% / 1.33 / 493 | 0.6% / 0.11 / 518 | -1.4% / -0.00 / 486 | 2.6% / 0.31 / 499 | 71.4% / 3.15 / 497 |
| 183 | 3.0% / 0.46 / 155 | 3.9% / 0.66 / 169 | 6.1% / 0.60 / 171 | 6.6% / 1.13 / 152 | 24.9% / 2.05 / 129 |
| 184 | 0.3% / 0.07 / 58 | 2.6% / 0.36 / 59 | 52.7% / 2.86 / 43 | 20.6% / 2.12 / 53 | 3.6% / 0.32 / 61 |
| 185 | 17.0% / 1.20 / 441 | 6.6% / 0.78 / 446 | -10.5% / -0.61 / 416 | 13.7% / 1.50 / 420 | 57.4% / 2.96 / 423 |
| 186 | 1.7% / 0.30 / 119 | 5.1% / 0.80 / 128 | 20.5% / 2.46 / 123 | 10.1% / 1.86 / 126 | 7.1% / 0.79 / 121 |
| 187 | 9.1% / 1.28 / 186 | 1.6% / 0.36 / 183 | 14.6% / 1.50 / 208 | 9.0% / 1.69 / 194 | 5.9% / 0.69 / 178 |
| 188 | 8.0% / 0.91 / 254 | 8.9% / 1.31 / 283 | 7.5% / 0.69 / 261 | 5.1% / 0.77 / 265 | 27.8% / 1.94 / 245 |
| 189 | 33.0% / 2.20 / 337 | 2.7% / 0.35 / 348 | 0.7% / 0.13 / 316 | 7.2% / 0.87 / 324 | 37.4% / 2.16 / 327 |
| 190 | 9.3% / 1.02 / 100 | 2.7% / 0.36 / 96 | 31.0% / 1.86 / 97 | 19.1% / 1.89 / 100 | 15.3% / 1.02 / 91 |
| 191 | 15.6% / 0.85 / 196 | 3.5% / 0.34 / 171 | 50.5% / 1.87 / 165 | 16.1% / 1.14 / 171 | 39.1% / 1.49 / 196 |
| 192 | -5.7% / -0.34 / 194 | 7.1% / 0.69 / 178 | 40.9% / 1.71 / 168 | 17.6% / 1.41 / 173 | 67.7% / 2.53 / 158 |
| 193 | 16.0% / 1.01 / 210 | -3.3% / -0.26 / 215 | 36.1% / 1.40 / 202 | 19.6% / 1.42 / 198 | 40.8% / 1.73 / 196 |
| 194 | 1.1% / 0.16 / 56 | 14.5% / 1.44 / 58 | 52.3% / 2.67 / 52 | 17.6% / 1.59 / 55 | 9.7% / 0.64 / 52 |
| 195 | -0.6% / 0.00 / 176 | 3.3% / 0.38 / 186 | 60.2% / 2.49 / 165 | 9.9% / 0.96 / 183 | 19.8% / 1.16 / 145 |
| 196 | 11.3% / 0.91 / 129 | 6.0% / 0.67 / 145 | 32.1% / 1.91 / 130 | 12.2% / 1.09 / 147 | 12.9% / 0.84 / 144 |
| 197 | -2.0% / -0.26 / 61 | 8.1% / 0.97 / 65 | 27.9% / 1.82 / 55 | 20.1% / 2.21 / 61 | 7.7% / 0.65 / 63 |
| 198 | 26.4% / 1.73 / 412 | 3.4% / 0.42 / 399 | -9.1% / -0.47 / 334 | 3.8% / 0.47 / 361 | 57.0% / 2.79 / 368 |
| 199 | 19.8% / 1.05 / 247 | -8.8% / -0.60 / 267 | 77.1% / 2.43 / 222 | 5.1% / 0.40 / 253 | 44.5% / 1.71 / 212 |
| 200 | 2.5% / 0.43 / 115 | 7.6% / 1.32 / 134 | 13.1% / 1.53 / 133 | 5.8% / 1.24 / 127 | 13.2% / 1.26 / 127 |
| 201 | 9.2% / 0.56 / 266 | -1.5% / -0.05 / 256 | 53.7% / 1.74 / 226 | 9.5% / 0.68 / 249 | 37.2% / 1.46 / 228 |
| 202 | 44.5% / 2.58 / 561 | -0.3% / 0.02 / 563 | -0.9% / 0.03 / 591 | 3.6% / 0.38 / 589 | 53.3% / 2.54 / 555 |
| 203 | -1.8% / -0.03 / 244 | 2.1% / 0.24 / 248 | 48.8% / 1.75 / 206 | 20.6% / 1.57 / 223 | 65.6% / 2.46 / 202 |
| 204 | -0.8% / -0.03 / 75 | 3.0% / 0.36 / 78 | 55.2% / 2.86 / 64 | 22.7% / 2.05 / 67 | 1.2% / 0.15 / 64 |
| 205 | 4.5% / 0.65 / 229 | 5.4% / 0.98 / 236 | 18.0% / 1.68 / 253 | 9.9% / 1.67 / 245 | 3.4% / 0.41 / 213 |
| 206 | 11.5% / 0.75 / 255 | 1.3% / 0.17 / 261 | 44.8% / 1.67 / 252 | 17.2% / 1.27 / 227 | 36.6% / 1.54 / 233 |
| 207 | 0.3% / 0.07 / 74 | 5.7% / 0.72 / 74 | 47.6% / 2.46 / 64 | 24.0% / 2.26 / 66 | -3.0% / -0.12 / 76 |
| 208 | 4.0% / 0.67 / 112 | 5.8% / 1.03 / 135 | 11.7% / 1.37 / 126 | 4.7% / 1.05 / 126 | 15.9% / 1.53 / 124 |
| 209 | 18.7% / 1.28 / 515 | 7.4% / 0.85 / 504 | -7.9% / -0.46 / 488 | 12.8% / 1.32 / 484 | 60.5% / 3.07 / 481 |
| 210 | 5.9% / 0.40 / 218 | 2.6% / 0.26 / 187 | 55.7% / 1.71 / 173 | 23.4% / 1.54 / 171 | 54.6% / 1.94 / 175 |
| 211 | 0.2% / 0.06 / 39 | 6.7% / 0.95 / 42 | 26.0% / 1.99 / 36 | 19.5% / 2.22 / 44 | 6.5% / 0.60 / 39 |
| 212 | 3.2% / 0.41 / 250 | 8.2% / 1.21 / 260 | 15.4% / 1.33 / 277 | 6.5% / 0.99 / 271 | 26.4% / 1.89 / 239 |
| 213 | 27.4% / 2.09 / 281 | 7.0% / 0.91 / 291 | 6.9% / 0.55 / 269 | 5.7% / 0.75 / 300 | 34.5% / 2.06 / 288 |
| 214 | 39.3% / 2.84 / 384 | 5.0% / 0.70 / 369 | -13.3% / -1.03 / 378 | -1.5% / -0.20 / 384 | 31.8% / 2.13 / 407 |
| 215 | 11.0% / 1.06 / 257 | 6.2% / 0.94 / 244 | 1.5% / 0.19 / 215 | 9.1% / 1.23 / 241 | 36.2% / 2.27 / 286 |
| 216 | 30.3% / 1.98 / 386 | 3.7% / 0.47 / 389 | -12.2% / -0.65 / 349 | 12.7% / 1.44 / 377 | 47.2% / 2.61 / 358 |
| 217 | -0.6% / -0.02 / 70 | 2.7% / 0.37 / 87 | 42.5% / 2.46 / 72 | 17.5% / 1.69 / 86 | 7.5% / 0.60 / 76 |
| 218 | -1.1% / -0.01 / 125 | 4.2% / 0.42 / 132 | 17.8% / 1.09 / 111 | 19.6% / 1.65 / 124 | 46.5% / 2.05 / 126 |
| 219 | 1.9% / 0.35 / 167 | 7.0% / 1.39 / 173 | 5.0% / 0.58 / 156 | 14.5% / 2.57 / 177 | 11.4% / 1.34 / 152 |
| 220 | 4.3% / 0.54 / 211 | 10.0% / 1.51 / 236 | 7.3% / 0.69 / 220 | 8.0% / 1.25 / 216 | 21.4% / 1.69 / 210 |
| 221 | -4.1% / -0.46 / 101 | 2.8% / 0.39 / 96 | 47.6% / 2.51 / 78 | 16.8% / 1.75 / 85 | 4.1% / 0.35 / 89 |
| 222 | 1.9% / 0.25 / 24 | 17.0% / 1.90 / 18 | 51.7% / 2.32 / 22 | 8.9% / 0.90 / 34 | 0.1% / 0.08 / 26 |
| 223 | 7.2% / 0.68 / 109 | 17.3% / 1.61 / 98 | 48.2% / 2.21 / 92 | 18.3% / 1.60 / 105 | -3.3% / -0.09 / 107 |
| 224 | 5.1% / 0.74 / 148 | 3.9% / 0.64 / 165 | 6.3% / 0.63 / 163 | 8.3% / 1.44 / 151 | 26.9% / 2.25 / 128 |
| 225 | -6.6% / -0.29 / 218 | 6.5% / 0.57 / 187 | 32.6% / 1.27 / 173 | 29.8% / 2.03 / 171 | 50.9% / 1.97 / 176 |
| 226 | 4.5% / 0.36 / 209 | -3.2% / -0.25 / 231 | 47.9% / 1.88 / 181 | 19.7% / 1.55 / 192 | 38.8% / 1.74 / 184 |
| 227 | 15.8% / 1.92 / 228 | 3.8% / 0.80 / 224 | 11.5% / 1.12 / 241 | 11.8% / 1.88 / 234 | 6.7% / 0.73 / 214 |
| 228 | 6.8% / 0.62 / 150 | -2.4% / -0.21 / 168 | 28.0% / 1.64 / 154 | 9.6% / 0.92 / 160 | 48.6% / 2.26 / 158 |
| 229 | -0.1% / 0.03 / 242 | 5.8% / 1.03 / 227 | -0.3% / 0.01 / 164 | 11.1% / 1.75 / 233 | 21.3% / 1.78 / 274 |
| 230 | -6.5% / -0.62 / 86 | 16.8% / 1.70 / 75 | 45.7% / 2.14 / 71 | 16.2% / 1.51 / 74 | -0.6% / 0.04 / 71 |
| 231 | 11.6% / 1.13 / 289 | -0.4% / -0.02 / 310 | 6.5% / 0.61 / 256 | 10.4% / 1.51 / 279 | 20.6% / 1.73 / 272 |
| 232 | 35.9% / 1.87 / 543 | -3.1% / -0.21 / 577 | 16.2% / 0.85 / 550 | 1.5% / 0.19 / 562 | 66.2% / 2.52 / 545 |
| 233 | 6.1% / 0.60 / 63 | 11.6% / 1.39 / 75 | 26.0% / 1.32 / 71 | 24.3% / 2.44 / 73 | 7.0% / 0.52 / 67 |
| 234 | 3.8% / 0.44 / 66 | 13.6% / 1.47 / 65 | 23.0% / 1.31 / 60 | 19.9% / 1.80 / 68 | 1.3% / 0.16 / 63 |
| 235 | 4.6% / 0.58 / 180 | 9.2% / 1.47 / 206 | -0.8% / -0.03 / 171 | 8.1% / 1.23 / 186 | 18.5% / 1.55 / 174 |
| 236 | 5.0% / 0.38 / 143 | -2.9% / -0.20 / 141 | 48.2% / 1.83 / 121 | 12.3% / 0.96 / 127 | 45.5% / 1.81 / 136 |
| 237 | 21.5% / 1.38 / 871 | -5.0% / -0.53 / 814 | -4.0% / -0.19 / 845 | 12.5% / 1.11 / 896 | 58.1% / 2.81 / 827 |
| 238 | 13.8% / 1.16 / 285 | 7.1% / 0.85 / 314 | 0.6% / 0.11 / 262 | 14.5% / 1.69 / 309 | 35.8% / 2.23 / 284 |
| 239 | 3.0% / 0.29 / 105 | -4.1% / -0.34 / 102 | 32.3% / 1.75 / 89 | 13.3% / 1.06 / 103 | 67.2% / 2.56 / 94 |
| 240 | -5.5% / -0.23 / 266 | 2.4% / 0.25 / 256 | 40.3% / 1.40 / 226 | 18.2% / 1.27 / 249 | 40.5% / 1.65 / 228 |
| 241 | 11.3% / 1.32 / 93 | 8.5% / 1.04 / 103 | 19.4% / 1.57 / 108 | 12.9% / 1.68 / 99 | 5.0% / 0.43 / 98 |
| 242 | 2.0% / 0.28 / 85 | 6.2% / 0.81 / 83 | 25.2% / 1.54 / 73 | 16.9% / 1.84 / 76 | 11.5% / 0.85 / 72 |
| 243 | 5.3% / 0.58 / 103 | 0.7% / 0.13 / 104 | 37.6% / 2.09 / 101 | 18.7% / 1.78 / 99 | -0.2% / 0.05 / 99 |
| 244 | -3.8% / -0.32 / 77 | 6.8% / 0.79 / 76 | 50.1% / 2.42 / 66 | 13.4% / 1.29 / 71 | 10.3% / 0.68 / 68 |
| 245 | -4.7% / -0.52 / 97 | 9.8% / 1.20 / 89 | 42.9% / 2.35 / 84 | 19.9% / 1.96 / 86 | 18.5% / 1.17 / 79 |
| 246 | 18.5% / 1.05 / 448 | 5.1% / 0.51 / 423 | 8.5% / 0.49 / 408 | 14.5% / 1.24 / 416 | 73.2% / 2.76 / 418 |
| 247 | 7.3% / 0.77 / 245 | 9.9% / 1.37 / 250 | 13.9% / 1.03 / 225 | 8.2% / 1.08 / 234 | 17.1% / 1.22 / 201 |
| 248 | 19.8% / 1.05 / 140 | 2.9% / 0.28 / 135 | 77.5% / 2.31 / 106 | 13.1% / 0.96 / 145 | 25.4% / 1.08 / 142 |
| 249 | 14.4% / 1.17 / 292 | 4.3% / 0.59 / 298 | 7.9% / 0.67 / 251 | 7.5% / 0.90 / 288 | 39.5% / 2.25 / 308 |
| 250 | 0.7% / 0.12 / 67 | 5.7% / 0.64 / 65 | 52.1% / 2.61 / 54 | 13.0% / 1.31 / 63 | 5.5% / 0.41 / 66 |
| 251 | 9.1% / 0.95 / 238 | 4.1% / 0.57 / 265 | 18.0% / 1.29 / 254 | 12.8% / 1.52 / 246 | 19.2% / 1.28 / 225 |
| 252 | 18.8% / 1.01 / 255 | -0.7% / 0.02 / 261 | 44.7% / 1.53 / 252 | 17.8% / 1.20 / 227 | 47.0% / 1.74 / 233 |
| 253 | 30.3% / 1.69 / 474 | -8.0% / -0.66 / 507 | 15.5% / 0.82 / 486 | 11.8% / 0.96 / 485 | 46.6% / 1.92 / 485 |
| 254 | 33.4% / 1.98 / 368 | -7.7% / -0.76 / 367 | 9.5% / 0.62 / 324 | 6.9% / 0.70 / 365 | 46.8% / 2.17 / 347 |
| 255 | 7.1% / 1.07 / 119 | 6.8% / 1.23 / 135 | 7.2% / 0.91 / 129 | 6.8% / 1.47 / 131 | 12.8% / 1.27 / 132 |
| 256 | 16.1% / 1.34 / 406 | 7.2% / 0.94 / 405 | 8.9% / 0.71 / 411 | 2.4% / 0.33 / 410 | 29.9% / 1.84 / 416 |
| 257 | 3.0% / 0.36 / 51 | 11.8% / 1.34 / 55 | 39.6% / 2.32 / 51 | 11.6% / 1.28 / 54 | 12.8% / 0.92 / 50 |
| 258 | 0.8% / 0.15 / 248 | 2.5% / 0.45 / 280 | 25.7% / 2.23 / 276 | 9.1% / 1.49 / 272 | 13.8% / 1.27 / 216 |
| 259 | -1.5% / -0.12 / 103 | 2.7% / 0.39 / 115 | 47.7% / 2.59 / 88 | 15.0% / 1.68 / 94 | 5.3% / 0.45 / 92 |
| 260 | 20.7% / 1.08 / 283 | -10.5% / -0.73 / 313 | 79.9% / 2.48 / 282 | -4.3% / -0.21 / 305 | 53.6% / 1.97 / 244 |
| 261 | 44.6% / 2.56 / 490 | -0.2% / 0.03 / 485 | 1.9% / 0.19 / 505 | 6.2% / 0.65 / 497 | 49.9% / 2.39 / 488 |
| 262 | 9.3% / 1.01 / 234 | 1.2% / 0.23 / 255 | 11.4% / 0.97 / 233 | 10.1% / 1.44 / 254 | 16.8% / 1.47 / 258 |
| 263 | 11.6% / 1.43 / 304 | 8.0% / 1.42 / 306 | 15.8% / 1.36 / 319 | 13.8% / 2.01 / 320 | 11.8% / 1.09 / 278 |
| 264 | 1.8% / 0.27 / 77 | 4.7% / 0.69 / 76 | 28.8% / 1.95 / 66 | 15.7% / 1.73 / 71 | 6.1% / 0.52 / 68 |
| 265 | 3.6% / 0.39 / 122 | -1.6% / -0.15 / 134 | 54.1% / 2.87 / 110 | 11.2% / 1.18 / 125 | 4.1% / 0.36 / 105 |
| 266 | 5.5% / 0.57 / 327 | 4.9% / 0.76 / 300 | 5.6% / 0.54 / 267 | 9.0% / 1.31 / 277 | 28.1% / 2.07 / 315 |
| 267 | 13.9% / 1.20 / 159 | 4.8% / 0.54 / 175 | 28.1% / 1.65 / 170 | 2.5% / 0.32 / 170 | 39.7% / 2.03 / 169 |
| 268 | 22.5% / 1.41 / 382 | 4.0% / 0.49 / 331 | 2.2% / 0.21 / 313 | 20.4% / 1.87 / 345 | 36.1% / 1.76 / 382 |
| 269 | 4.3% / 0.44 / 81 | 12.9% / 1.23 / 74 | 65.7% / 2.92 / 51 | 13.9% / 1.23 / 70 | -8.7% / -0.44 / 83 |
| 270 | -2.1% / -0.05 / 248 | -3.9% / -0.31 / 224 | 45.0% / 1.69 / 195 | 18.8% / 1.45 / 201 | 32.5% / 1.41 / 217 |
| 271 | 2.9% / 0.36 / 62 | 5.8% / 0.64 / 80 | 49.5% / 2.65 / 65 | 11.5% / 1.12 / 77 | 5.9% / 0.43 / 67 |
| 272 | 6.8% / 0.73 / 451 | 9.9% / 1.34 / 452 | 8.8% / 0.71 / 457 | 7.6% / 0.95 / 471 | 27.3% / 1.73 / 422 |
| 273 | 21.5% / 1.21 / 132 | 5.8% / 0.54 / 131 | 9.8% / 0.51 / 120 | 12.1% / 0.94 / 136 | 45.0% / 1.82 / 126 |
| 274 | 16.8% / 1.00 / 306 | -3.0% / -0.22 / 304 | 40.8% / 1.53 / 303 | 14.0% / 1.07 / 278 | 30.2% / 1.30 / 285 |
| 275 | 20.2% / 1.06 / 146 | 5.3% / 0.46 / 143 | 42.7% / 1.43 / 131 | 4.7% / 0.42 / 139 | 40.8% / 1.56 / 154 |
| 276 | 4.8% / 0.59 / 243 | 5.9% / 0.92 / 238 | 7.1% / 0.68 / 216 | 4.2% / 0.74 / 238 | 24.6% / 2.07 / 224 |
| 277 | 11.2% / 1.33 / 249 | 5.1% / 0.92 / 274 | 19.2% / 1.74 / 269 | 7.3% / 1.16 / 257 | 9.0% / 0.83 / 246 |
| 278 | -4.7% / -0.61 / 79 | 16.6% / 2.08 / 90 | 29.5% / 1.97 / 80 | 24.8% / 2.55 / 84 | -3.8% / -0.30 / 88 |
| 279 | 0.9% / 0.13 / 88 | 12.0% / 1.14 / 86 | 59.7% / 2.70 / 75 | 13.8% / 1.17 / 78 | -0.0% / 0.09 / 74 |
| 280 | 8.8% / 0.92 / 269 | 13.6% / 1.90 / 282 | 18.1% / 1.36 / 295 | 4.3% / 0.63 / 273 | 14.6% / 1.04 / 275 |
| 281 | 17.7% / 0.97 / 209 | -9.3% / -0.63 / 231 | 70.2% / 2.19 / 181 | 12.8% / 0.90 / 192 | 31.8% / 1.28 / 184 |
| 282 | 0.4% / 0.14 / 37 | 5.6% / 1.60 / 46 | 2.5% / 0.49 / 48 | 6.1% / 1.58 / 72 | 12.8% / 1.82 / 52 |
| 283 | 40.9% / 2.35 / 408 | -11.3% / -1.08 / 433 | 12.0% / 0.69 / 382 | 9.6% / 0.89 / 410 | 46.5% / 2.05 / 406 |
| 284 | 9.9% / 1.13 / 283 | 9.4% / 1.37 / 297 | 16.0% / 1.13 / 317 | 7.1% / 0.96 / 303 | 17.6% / 1.31 / 268 |
| 285 | 12.4% / 1.57 / 109 | 5.2% / 0.74 / 127 | 19.1% / 1.78 / 123 | 4.3% / 0.66 / 117 | 5.6% / 0.57 / 120 |
| 286 | 10.8% / 1.20 / 380 | 5.3% / 0.86 / 365 | 8.3% / 0.76 / 383 | 15.6% / 2.03 / 396 | 17.8% / 1.33 / 346 |
| 287 | 8.1% / 0.70 / 153 | -0.8% / -0.03 / 163 | 27.0% / 1.54 / 168 | 8.5% / 0.82 / 161 | 40.2% / 1.94 / 176 |
| 288 | 21.0% / 1.62 / 458 | 2.6% / 0.36 / 445 | 3.5% / 0.31 / 486 | 8.4% / 1.02 / 471 | 34.1% / 2.17 / 456 |
| 289 | 11.9% / 1.38 / 84 | 6.6% / 0.82 / 99 | 18.6% / 1.50 / 96 | 12.1% / 1.55 / 89 | -0.4% / 0.04 / 94 |
| 290 | 6.6% / 0.71 / 223 | 11.8% / 1.59 / 213 | 10.0% / 0.76 / 192 | 13.7% / 1.86 / 194 | 19.6% / 1.39 / 174 |
| 291 | 10.9% / 1.25 / 43 | 5.8% / 0.74 / 52 | 24.4% / 1.58 / 39 | 10.2% / 1.18 / 51 | 5.9% / 0.50 / 51 |
| 292 | 2.0% / 0.24 / 86 | 14.1% / 1.30 / 82 | 64.0% / 2.86 / 65 | 13.9% / 1.22 / 86 | -8.2% / -0.40 / 89 |
| 293 | 11.7% / 0.76 / 248 | -2.0% / -0.13 / 243 | 23.7% / 1.01 / 235 | 21.1% / 1.50 / 237 | 53.4% / 2.07 / 216 |
| 294 | 13.7% / 0.74 / 196 | 2.6% / 0.26 / 171 | 71.0% / 2.09 / 165 | 9.8% / 0.71 / 171 | 34.9% / 1.32 / 195 |
| 295 | 13.3% / 0.74 / 203 | -5.4% / -0.39 / 193 | 51.9% / 1.64 / 161 | 10.0% / 0.74 / 173 | 32.7% / 1.34 / 177 |
| 296 | 3.0% / 0.36 / 28 | 24.7% / 2.26 / 23 | 46.8% / 2.02 / 28 | 9.2% / 0.85 / 39 | -4.7% / -0.25 / 32 |
| 297 | -1.0% / -0.13 / 197 | 9.7% / 1.78 / 205 | 7.4% / 0.82 / 193 | 15.1% / 2.45 / 202 | 9.2% / 1.05 / 182 |
| 298 | 22.8% / 1.81 / 194 | -4.7% / -0.56 / 217 | 14.1% / 1.01 / 221 | 12.2% / 1.42 / 200 | 30.3% / 1.83 / 223 |
| 299 | 20.4% / 1.61 / 389 | 3.4% / 0.45 / 426 | 10.5% / 0.81 / 414 | -2.9% / -0.32 / 405 | 35.9% / 2.17 / 406 |
| 300 | 0.2% / 0.07 / 85 | 8.6% / 1.01 / 89 | 44.7% / 2.25 / 77 | 26.7% / 2.39 / 79 | -3.2% / -0.14 / 86 |
| 301 | 6.1% / 0.64 / 125 | 5.9% / 0.70 / 127 | 43.1% / 2.32 / 126 | 16.5% / 1.63 / 114 | -0.6% / 0.03 / 118 |
| 302 | 10.5% / 1.21 / 210 | 2.5% / 0.43 / 223 | 9.1% / 0.87 / 221 | 9.0% / 1.42 / 231 | 29.9% / 2.41 / 229 |
| 303 | 4.1% / 0.45 / 109 | 8.8% / 0.93 / 98 | 43.9% / 2.09 / 92 | 16.7% / 1.52 / 105 | 1.9% / 0.19 / 107 |
| 304 | 4.4% / 0.36 / 178 | -8.3% / -0.73 / 198 | 34.1% / 1.49 / 170 | 13.5% / 1.07 / 197 | 48.6% / 2.07 / 160 |
| 305 | 8.2% / 1.23 / 121 | 5.5% / 1.01 / 137 | 6.0% / 0.80 / 131 | 5.0% / 1.18 / 133 | 9.6% / 1.05 / 134 |
| 306 | 2.9% / 0.29 / 144 | 11.9% / 1.12 / 129 | 38.2% / 1.67 / 120 | 21.8% / 1.82 / 117 | -4.9% / -0.18 / 134 |
| 307 | 0.7% / 0.21 / 45 | 5.8% / 1.55 / 63 | 3.8% / 0.68 / 61 | 8.8% / 1.99 / 87 | 9.6% / 1.33 / 68 |
| 308 | 1.4% / 0.24 / 51 | 7.6% / 1.05 / 55 | 22.0% / 1.92 / 51 | 13.9% / 1.80 / 54 | 7.7% / 0.69 / 50 |
| 309 | 7.1% / 0.83 / 236 | 8.0% / 1.27 / 245 | 5.0% / 0.49 / 212 | 7.2% / 1.06 / 245 | 24.4% / 1.93 / 204 |
| 310 | 26.0% / 2.02 / 190 | -7.2% / -0.91 / 213 | 22.4% / 1.49 / 211 | 10.7% / 1.28 / 196 | 17.8% / 1.21 / 217 |
| 311 | -3.8% / -0.35 / 108 | 7.1% / 0.97 / 120 | 43.1% / 2.42 / 104 | 17.8% / 2.03 / 109 | 9.3% / 0.66 / 106 |
| 312 | 5.1% / 0.49 / 59 | 16.9% / 1.60 / 59 | 37.3% / 1.86 / 49 | 13.9% / 1.31 / 63 | -2.6% / -0.06 / 63 |
| 313 | 21.0% / 1.41 / 497 | 5.8% / 0.64 / 489 | -4.4% / -0.19 / 524 | 3.4% / 0.39 / 515 | 53.9% / 2.58 / 494 |
| 314 | 0.1% / 0.04 / 100 | 6.0% / 1.32 / 116 | 12.2% / 1.53 / 108 | 5.8% / 1.35 / 118 | 17.7% / 2.04 / 97 |
| 315 | 8.8% / 0.88 / 295 | 4.9% / 0.67 / 336 | 16.7% / 1.15 / 324 | 10.3% / 1.16 / 327 | 15.3% / 1.00 / 280 |
| 316 | 28.1% / 1.43 / 210 | -3.2% / -0.18 / 215 | 47.2% / 1.49 / 202 | 11.5% / 0.82 / 198 | 38.3% / 1.47 / 196 |
| 317 | 10.4% / 0.64 / 143 | -2.3% / -0.12 / 141 | 50.6% / 1.78 / 121 | 7.5% / 0.61 / 127 | 44.5% / 1.70 / 136 |
| 318 | 18.8% / 1.50 / 184 | -4.9% / -0.55 / 210 | 21.4% / 1.39 / 209 | 13.4% / 1.37 / 200 | 17.4% / 1.04 / 216 |
| 319 | 19.3% / 1.44 / 350 | 0.3% / 0.08 / 373 | -8.2% / -0.50 / 324 | 8.6% / 0.93 / 350 | 35.6% / 2.04 / 346 |
| 320 | 5.8% / 0.53 / 154 | 14.1% / 1.33 / 147 | 34.8% / 1.55 / 151 | 22.7% / 1.82 / 138 | 3.9% / 0.30 / 136 |
| 321 | 5.5% / 0.85 / 171 | 2.2% / 0.46 / 182 | 11.9% / 1.50 / 163 | 4.5% / 0.92 / 185 | 4.0% / 0.52 / 145 |
| 322 | 24.6% / 1.38 / 461 | 3.7% / 0.41 / 450 | 3.8% / 0.28 / 425 | 8.9% / 0.77 / 439 | 54.5% / 2.12 / 457 |
| 323 | 6.3% / 0.56 / 83 | 5.8% / 0.57 / 89 | 51.9% / 2.20 / 77 | 16.2% / 1.38 / 87 | 2.5% / 0.23 / 77 |
| 324 | 2.1% / 0.39 / 167 | 5.0% / 1.05 / 176 | 18.0% / 2.01 / 168 | 9.0% / 1.72 / 169 | 3.3% / 0.45 / 161 |
| 325 | 23.7% / 1.72 / 479 | -0.0% / 0.04 / 512 | 9.8% / 0.73 / 500 | 5.0% / 0.58 / 493 | 35.8% / 2.06 / 500 |
| 326 | 17.5% / 0.98 / 153 | -4.1% / -0.32 / 148 | 28.2% / 1.30 / 132 | 17.6% / 1.32 / 140 | 40.7% / 1.61 / 153 |
| 327 | 16.1% / 1.60 / 259 | 4.9% / 0.79 / 284 | 13.6% / 1.13 / 241 | 8.5% / 1.12 / 270 | 20.4% / 1.67 / 273 |
| 328 | 17.1% / 0.94 / 121 | -3.1% / -0.18 / 127 | 48.6% / 1.56 / 111 | 2.0% / 0.21 / 121 | 43.6% / 1.65 / 120 |
| 329 | 4.1% / 0.40 / 102 | 13.3% / 1.26 / 101 | 39.6% / 1.86 / 90 | 11.1% / 0.99 / 97 | -1.1% / 0.04 / 99 |
| 330 | 24.0% / 2.07 / 284 | 4.1% / 0.64 / 296 | -9.5% / -0.89 / 314 | 9.5% / 1.40 / 287 | 28.9% / 2.12 / 307 |
| 331 | 23.7% / 1.30 / 158 | 6.3% / 0.57 / 167 | 35.2% / 1.38 / 158 | 12.0% / 0.96 / 164 | 33.2% / 1.41 / 152 |
| 332 | 5.3% / 0.51 / 51 | 11.9% / 1.17 / 55 | 41.2% / 2.12 / 51 | 15.2% / 1.44 / 54 | 4.2% / 0.32 / 50 |
| 333 | -0.7% / -0.02 / 24 | 27.3% / 2.52 / 18 | 52.3% / 2.25 / 22 | 7.2% / 0.69 / 34 | -4.9% / -0.27 / 26 |
| 334 | 4.4% / 0.69 / 146 | 8.0% / 1.38 / 164 | -0.2% / 0.02 / 164 | 7.6% / 1.60 / 151 | 15.5% / 1.54 / 155 |
| 335 | 4.3% / 0.49 / 77 | 5.7% / 0.65 / 71 | 49.1% / 2.50 / 64 | 14.3% / 1.43 / 73 | 5.2% / 0.39 / 73 |
| 336 | 7.5% / 0.79 / 389 | 9.9% / 1.33 / 391 | 9.1% / 0.72 / 403 | 8.9% / 1.10 / 411 | 24.0% / 1.53 / 360 |
| 337 | 9.0% / 0.79 / 59 | 17.8% / 1.68 / 59 | 45.2% / 2.20 / 49 | 11.4% / 1.06 / 63 | -6.4% / -0.27 / 63 |
| 338 | 34.1% / 1.88 / 490 | -2.2% / -0.15 / 513 | 20.4% / 1.01 / 471 | 0.7% / 0.12 / 512 | 62.3% / 2.43 / 483 |
| 339 | -0.0% / 0.05 / 85 | 5.1% / 0.59 / 83 | 39.2% / 1.92 / 73 | 16.5% / 1.53 / 76 | 13.5% / 0.84 / 72 |
| 340 | 4.0% / 0.44 / 124 | 3.5% / 0.45 / 121 | 32.9% / 1.80 / 118 | 19.8% / 1.82 / 118 | 5.9% / 0.47 / 108 |
| 341 | -1.6% / -0.02 / 302 | -4.7% / -0.36 / 300 | 68.5% / 2.20 / 258 | 11.7% / 0.88 / 301 | 39.4% / 1.71 / 248 |
| 342 | 23.8% / 1.59 / 461 | 8.8% / 0.98 / 476 | 7.5% / 0.54 / 484 | 7.2% / 0.79 / 463 | 37.5% / 1.76 / 492 |
| 343 | 25.8% / 1.34 / 526 | -10.6% / -0.81 / 558 | 32.1% / 1.15 / 544 | 4.3% / 0.35 / 559 | 75.9% / 2.54 / 452 |
| 344 | 30.6% / 1.67 / 397 | -8.3% / -0.68 / 420 | 18.6% / 0.98 / 390 | 3.0% / 0.30 / 416 | 54.0% / 2.15 / 394 |
| 345 | 29.4% / 1.59 / 403 | 2.0% / 0.23 / 418 | 11.0% / 0.61 / 384 | 1.1% / 0.15 / 408 | 63.0% / 2.37 / 414 |
| 346 | 6.7% / 0.50 / 131 | 0.8% / 0.13 / 126 | 30.6% / 1.43 / 117 | 15.3% / 1.22 / 133 | 36.3% / 1.62 / 120 |
| 347 | 4.9% / 0.37 / 156 | -7.3% / -0.58 / 152 | 36.5% / 1.44 / 132 | 18.3% / 1.35 / 143 | 51.3% / 1.98 / 129 |
| 348 | 22.9% / 1.55 / 328 | -0.5% / -0.02 / 297 | 3.7% / 0.32 / 274 | 15.0% / 1.43 / 309 | 34.1% / 1.70 / 337 |
| 349 | 1.5% / 0.21 / 113 | 11.7% / 1.29 / 122 | 26.6% / 1.97 / 124 | 9.3% / 1.12 / 108 | 2.8% / 0.26 / 98 |
| 350 | 8.5% / 0.60 / 210 | -9.3% / -0.81 / 225 | 43.5% / 1.81 / 199 | 11.7% / 0.92 / 221 | 49.6% / 2.08 / 177 |
| 351 | 5.3% / 0.77 / 204 | 3.2% / 0.62 / 213 | 19.5% / 1.83 / 234 | 9.3% / 1.56 / 232 | -2.4% / -0.24 / 194 |
| 352 | 23.1% / 1.42 / 177 | -10.5% / -0.90 / 209 | 53.4% / 2.08 / 220 | -5.1% / -0.37 / 202 | 35.3% / 1.60 / 192 |
| 353 | 17.4% / 1.40 / 359 | 9.3% / 1.19 / 336 | -9.2% / -0.65 / 306 | 23.9% / 2.49 / 346 | 38.7% / 2.12 / 372 |
| 354 | 0.8% / 0.17 / 145 | 0.2% / 0.06 / 158 | 15.8% / 1.74 / 136 | 10.1% / 2.13 / 146 | 5.9% / 0.80 / 135 |
| 355 | 10.0% / 1.01 / 274 | 5.2% / 0.72 / 306 | 17.4% / 1.20 / 291 | 6.8% / 0.81 / 287 | 20.7% / 1.33 / 255 |
| 356 | 6.7% / 1.00 / 123 | 8.3% / 1.54 / 138 | 3.2% / 0.44 / 133 | 6.5% / 1.45 / 131 | 8.6% / 0.93 / 134 |
| 357 | 22.4% / 1.39 / 129 | -4.7% / -0.39 / 145 | 42.8% / 1.78 / 130 | 3.1% / 0.30 / 147 | 39.8% / 1.70 / 144 |
| 358 | 4.0% / 0.31 / 166 | -2.3% / -0.12 / 179 | 40.0% / 1.49 / 154 | 15.3% / 1.16 / 174 | 50.4% / 1.98 / 154 |
| 359 | -0.8% / -0.07 / 64 | 7.5% / 1.04 / 67 | 10.4% / 1.01 / 58 | 20.1% / 2.32 / 59 | 7.8% / 0.67 / 60 |
| 360 | 10.4% / 1.29 / 105 | 9.1% / 1.24 / 118 | 8.9% / 0.86 / 121 | 11.0% / 1.50 / 111 | 9.9% / 0.90 / 112 |
| 361 | 5.6% / 0.94 / 140 | 7.2% / 1.43 / 142 | -0.1% / 0.03 / 128 | 8.8% / 1.85 / 153 | 18.2% / 1.95 / 134 |
| 362 | 3.0% / 0.26 / 164 | -3.4% / -0.24 / 155 | 48.2% / 1.82 / 143 | 9.8% / 0.81 / 140 | 44.6% / 1.78 / 156 |
| 363 | 5.4% / 0.68 / 231 | 5.4% / 0.84 / 238 | 17.3% / 1.48 / 260 | 4.3% / 0.66 / 259 | 20.3% / 1.56 / 223 |
| 364 | 13.0% / 0.98 / 406 | 0.8% / 0.13 / 430 | -5.7% / -0.31 / 407 | 9.5% / 1.01 / 405 | 42.3% / 2.27 / 419 |
| 365 | 7.1% / 0.76 / 192 | 4.6% / 0.67 / 200 | 12.2% / 0.95 / 179 | 8.0% / 1.09 / 197 | 20.0% / 1.44 / 165 |
| 366 | 4.2% / 0.60 / 136 | 4.9% / 0.81 / 154 | 4.9% / 0.53 / 154 | 7.0% / 1.29 / 144 | 23.0% / 1.85 / 132 |
| 367 | 21.8% / 1.13 / 152 | -5.3% / -0.35 / 140 | 67.3% / 2.02 / 110 | 5.8% / 0.47 / 157 | 32.1% / 1.25 / 148 |
| 368 | 9.3% / 0.62 / 121 | -2.0% / -0.13 / 119 | 32.9% / 1.36 / 110 | 6.7% / 0.58 / 117 | 62.5% / 2.44 / 109 |
| 369 | -1.7% / -0.01 / 172 | 7.8% / 0.68 / 151 | 33.3% / 1.31 / 141 | 9.7% / 0.81 / 149 | 40.6% / 1.70 / 142 |
| 370 | 5.5% / 0.57 / 292 | 6.7% / 0.84 / 338 | 16.9% / 1.17 / 306 | 2.9% / 0.36 / 327 | 32.2% / 1.92 / 248 |
| 371 | 22.4% / 1.42 / 526 | 4.4% / 0.51 / 516 | 6.2% / 0.44 / 552 | 7.3% / 0.75 / 530 | 37.3% / 1.76 / 560 |
| 372 | 7.7% / 0.81 / 88 | 10.2% / 1.10 / 99 | 30.8% / 2.09 / 98 | 10.9% / 1.20 / 89 | 0.5% / 0.11 / 86 |
| 373 | 8.6% / 0.54 / 134 | 1.7% / 0.19 / 143 | 50.0% / 1.59 / 117 | 12.6% / 0.90 / 135 | 35.2% / 1.44 / 134 |
| 374 | -0.6% / -0.14 / 60 | 6.4% / 1.86 / 49 | 10.2% / 1.37 / 66 | 7.5% / 1.83 / 76 | 8.5% / 1.22 / 59 |
| 375 | 14.1% / 1.19 / 264 | -2.3% / -0.27 / 270 | 16.9% / 1.28 / 236 | 4.3% / 0.56 / 267 | 30.1% / 1.81 / 278 |
| 376 | 11.0% / 0.70 / 170 | -5.1% / -0.41 / 160 | 53.7% / 2.32 / 146 | 7.3% / 0.58 / 164 | 29.4% / 1.31 / 184 |
| 377 | 5.2% / 0.38 / 352 | -7.5% / -0.58 / 372 | 65.5% / 2.03 / 330 | 4.2% / 0.37 / 367 | 48.3% / 1.98 / 290 |
| 378 | 4.5% / 0.76 / 141 | 2.4% / 0.58 / 147 | 8.8% / 1.07 / 141 | 8.0% / 1.69 / 153 | 3.0% / 0.44 / 140 |
| 379 | 34.4% / 2.25 / 278 | -2.0% / -0.20 / 301 | -5.1% / -0.25 / 326 | 4.9% / 0.56 / 304 | 52.9% / 2.52 / 302 |
| 380 | 23.2% / 1.87 / 251 | 1.0% / 0.16 / 259 | 11.0% / 0.78 / 257 | 6.1% / 0.79 / 260 | 28.9% / 1.79 / 256 |
| 381 | 12.1% / 0.74 / 118 | 8.3% / 0.69 / 119 | 23.0% / 0.95 / 97 | 5.2% / 0.44 / 127 | 40.5% / 1.59 / 126 |
| 382 | 2.1% / 0.32 / 144 | 12.6% / 1.97 / 172 | 5.6% / 0.60 / 141 | 10.0% / 1.63 / 168 | 16.7% / 1.65 / 144 |
| 383 | -1.3% / -0.33 / 83 | 1.9% / 0.55 / 86 | 10.1% / 1.66 / 71 | 6.4% / 1.83 / 90 | 7.7% / 1.11 / 89 |
| 384 | 4.6% / 0.57 / 166 | 11.4% / 1.89 / 195 | 11.6% / 0.93 / 182 | 7.5% / 1.11 / 188 | 18.3% / 1.58 / 167 |
| 385 | 10.5% / 0.59 / 288 | -4.9% / -0.31 / 258 | 27.0% / 1.00 / 240 | 18.2% / 1.26 / 235 | 28.6% / 1.15 / 268 |
| 386 | 2.6% / 0.26 / 117 | -6.2% / -0.55 / 119 | 27.7% / 1.45 / 99 | 12.2% / 0.99 / 112 | 54.8% / 2.26 / 100 |
| 387 | 6.4% / 0.80 / 200 | 2.0% / 0.36 / 211 | 11.7% / 1.16 / 187 | 1.3% / 0.25 / 209 | 22.6% / 1.78 / 176 |
| 388 | -2.0% / -0.17 / 79 | 13.2% / 1.35 / 70 | 42.5% / 2.21 / 59 | 17.7% / 1.65 / 68 | -5.0% / -0.25 / 65 |
| 389 | 19.7% / 1.00 / 218 | 2.9% / 0.28 / 197 | 42.6% / 1.39 / 183 | 10.2% / 0.71 / 211 | 33.3% / 1.27 / 214 |
| 390 | 19.7% / 1.16 / 158 | -7.6% / -0.54 / 191 | 46.0% / 1.84 / 190 | -1.4% / -0.05 / 178 | 38.9% / 1.64 / 179 |
| 391 | 24.3% / 1.71 / 316 | 5.8% / 0.72 / 356 | 6.5% / 0.52 / 335 | 2.0% / 0.28 / 333 | 20.8% / 1.32 / 341 |
| 392 | 5.9% / 0.92 / 139 | 8.9% / 1.60 / 154 | 10.1% / 1.24 / 151 | 2.7% / 0.59 / 152 | 6.4% / 0.77 / 154 |
| 393 | 7.0% / 0.52 / 116 | -0.9% / -0.02 / 119 | 35.5% / 1.85 / 91 | 14.4% / 1.13 / 112 | 35.6% / 1.54 / 130 |
| 394 | -1.8% / -0.29 / 139 | 7.9% / 1.49 / 149 | 5.6% / 0.72 / 128 | 6.4% / 1.22 / 168 | 35.2% / 3.24 / 156 |
| 395 | 5.0% / 0.52 / 270 | 8.2% / 1.04 / 305 | 15.8% / 1.10 / 277 | 5.7% / 0.66 / 294 | 25.2% / 1.60 / 227 |
| 396 | 23.4% / 1.26 / 430 | -5.5% / -0.40 / 442 | 48.1% / 1.54 / 444 | -3.7% / -0.19 / 471 | 56.9% / 2.11 / 378 |
| 397 | 1.9% / 0.26 / 21 | 8.5% / 0.99 / 24 | 38.0% / 2.13 / 16 | 13.3% / 1.48 / 30 | -3.4% / -0.22 / 24 |
| 398 | 17.3% / 0.94 / 308 | -2.2% / -0.10 / 296 | 24.9% / 0.94 / 301 | 18.3% / 1.25 / 277 | 50.6% / 1.84 / 272 |
| 399 | -6.9% / -0.84 / 87 | 11.4% / 1.42 / 99 | 30.1% / 1.88 / 83 | 20.8% / 2.24 / 92 | 4.6% / 0.42 / 92 |
| 400 | 14.7% / 0.85 / 43 | 3.8% / 0.37 / 47 | 53.1% / 1.85 / 32 | 3.6% / 0.34 / 60 | 15.4% / 0.82 / 48 |
| 401 | 39.3% / 2.14 / 569 | -5.3% / -0.46 / 551 | 5.4% / 0.37 / 591 | 14.4% / 1.23 / 569 | 22.2% / 1.04 / 590 |
| 402 | 1.4% / 0.20 / 206 | -0.3% / -0.01 / 202 | -5.4% / -0.60 / 182 | 0.6% / 0.12 / 261 | 46.8% / 3.21 / 213 |
| 403 | -1.8% / -0.18 / 53 | 5.4% / 0.78 / 55 | 31.5% / 1.90 / 48 | 18.0% / 1.90 / 58 | 0.0% / 0.07 / 56 |
| 404 | 3.9% / 0.29 / 172 | -5.4% / -0.35 / 151 | 51.5% / 1.67 / 141 | 8.1% / 0.62 / 149 | 48.1% / 1.76 / 141 |
| 405 | 2.6% / 0.32 / 207 | 5.7% / 0.86 / 214 | -7.5% / -0.71 / 163 | 8.7% / 1.20 / 226 | 34.7% / 2.40 / 244 |
| 406 | 26.3% / 1.78 / 362 | -4.0% / -0.42 / 370 | -6.2% / -0.33 / 330 | 5.2% / 0.56 / 368 | 68.3% / 3.16 / 334 |
| 407 | 9.3% / 0.99 / 269 | 4.1% / 0.63 / 300 | 18.2% / 1.41 / 296 | 7.9% / 1.02 / 289 | 10.1% / 0.75 / 269 |
| 408 | -1.0% / -0.26 / 48 | 5.0% / 1.41 / 48 | 4.3% / 0.73 / 52 | 7.7% / 1.84 / 82 | 11.6% / 1.59 / 56 |
| 409 | 14.6% / 1.24 / 156 | -0.9% / -0.05 / 181 | 15.2% / 0.97 / 172 | 12.7% / 1.24 / 171 | 27.3% / 1.54 / 178 |
| 410 | 14.5% / 1.36 / 198 | 0.6% / 0.12 / 209 | 5.5% / 0.52 / 183 | 6.1% / 0.88 / 219 | 25.9% / 1.95 / 201 |
| 411 | -1.4% / -0.34 / 88 | 6.6% / 1.62 / 92 | 5.5% / 0.92 / 77 | 4.7% / 1.29 / 101 | 8.5% / 1.28 / 92 |
| 412 | 16.8% / 1.54 / 276 | -1.8% / -0.26 / 277 | 12.0% / 0.96 / 276 | 8.6% / 1.28 / 285 | 19.7% / 1.58 / 299 |
| 413 | 13.0% / 0.89 / 81 | 0.9% / 0.14 / 85 | 35.2% / 1.33 / 75 | 12.6% / 0.96 / 93 | 39.9% / 1.60 / 93 |
| 414 | 9.1% / 0.86 / 283 | 2.1% / 0.30 / 296 | -13.5% / -1.14 / 258 | 0.2% / 0.06 / 296 | 55.1% / 3.42 / 279 |
| 415 | 17.6% / 1.26 / 311 | -0.8% / -0.05 / 296 | -7.9% / -0.42 / 262 | 11.9% / 1.28 / 285 | 64.7% / 3.07 / 286 |
| 416 | 27.0% / 1.58 / 365 | -1.1% / -0.07 / 333 | 2.3% / 0.22 / 298 | 7.6% / 0.80 / 334 | 49.3% / 2.39 / 332 |
| 417 | 2.1% / 0.32 / 148 | 5.6% / 0.94 / 160 | 2.5% / 0.30 / 166 | 6.9% / 1.26 / 153 | 21.3% / 1.74 / 137 |
| 418 | -1.6% / -0.15 / 20 | 13.6% / 1.52 / 23 | 26.0% / 1.71 / 16 | 14.8% / 1.60 / 28 | -1.6% / -0.06 / 22 |
| 419 | 3.6% / 0.49 / 300 | 1.6% / 0.28 / 317 | 12.6% / 1.21 / 327 | 9.3% / 1.45 / 321 | 6.3% / 0.62 / 275 |
| 420 | 10.1% / 1.13 / 249 | 7.9% / 1.23 / 259 | 11.4% / 0.90 / 273 | 9.6% / 1.28 / 262 | 16.4% / 1.27 / 236 |
| 421 | -2.2% / -0.04 / 341 | -10.2% / -0.92 / 332 | 37.0% / 1.54 / 280 | 21.9% / 1.52 / 322 | 41.5% / 1.68 / 304 |
| 422 | 15.1% / 1.00 / 176 | -5.0% / -0.44 / 178 | 33.0% / 1.27 / 169 | 15.0% / 1.18 / 177 | 20.9% / 1.06 / 165 |
| 423 | 21.1% / 1.04 / 118 | 4.5% / 0.39 / 119 | 37.9% / 1.32 / 97 | 5.1% / 0.40 / 127 | 28.5% / 1.15 / 126 |
| 424 | 13.7% / 1.21 / 275 | 2.3% / 0.34 / 277 | -4.4% / -0.28 / 241 | 2.7% / 0.37 / 277 | 43.6% / 2.72 / 279 |
| 425 | 4.6% / 0.59 / 146 | 10.0% / 1.49 / 151 | -2.0% / -0.25 / 105 | -2.0% / -0.34 / 188 | 32.7% / 2.81 / 130 |
| 426 | 9.9% / 1.00 / 105 | 5.1% / 0.57 / 124 | 46.2% / 2.52 / 111 | 12.3% / 1.24 / 119 | -4.9% / -0.22 / 107 |
| 427 | 4.2% / 0.72 / 137 | -0.3% / -0.05 / 147 | 20.4% / 2.16 / 149 | 10.1% / 2.09 / 151 | 3.2% / 0.44 / 140 |
| 428 | -1.5% / -0.12 / 95 | 6.7% / 1.00 / 104 | 43.4% / 2.36 / 94 | 15.1% / 1.86 / 95 | 1.4% / 0.17 / 98 |
| 429 | 6.2% / 0.55 / 79 | 10.6% / 1.00 / 90 | 56.6% / 2.60 / 80 | 8.8% / 0.82 / 84 | -4.7% / -0.17 / 88 |
| 430 | 3.9% / 0.30 / 197 | -2.8% / -0.19 / 175 | 40.6% / 1.63 / 174 | 7.2% / 0.61 / 161 | 41.7% / 1.72 / 164 |
| 431 | 8.8% / 0.84 / 303 | 8.4% / 1.04 / 354 | 10.1% / 0.73 / 331 | 7.4% / 0.82 / 340 | 16.4% / 1.03 / 288 |
| 432 | 2.2% / 0.30 / 300 | 6.8% / 1.12 / 305 | 15.0% / 1.27 / 315 | 14.1% / 1.88 / 329 | 8.7% / 0.76 / 283 |
| 433 | 19.8% / 1.55 / 321 | -1.1% / -0.10 / 326 | -10.0% / -0.76 / 288 | 1.3% / 0.21 / 324 | 57.4% / 3.37 / 298 |
| 434 | 13.7% / 0.79 / 228 | -10.6% / -0.70 / 243 | 62.9% / 1.85 / 204 | 2.3% / 0.23 / 235 | 38.0% / 1.50 / 215 |
| 435 | 20.4% / 1.16 / 593 | 2.2% / 0.26 / 591 | -2.9% / -0.04 / 588 | 5.8% / 0.53 / 570 | 61.1% / 2.45 / 562 |
| 436 | 2.2% / 0.26 / 195 | -3.3% / -0.31 / 220 | 47.2% / 2.52 / 212 | 9.4% / 0.98 / 205 | 3.7% / 0.30 / 168 |
| 437 | 14.7% / 0.84 / 234 | 4.3% / 0.40 / 218 | 38.4% / 1.42 / 202 | 15.7% / 1.11 / 215 | 33.0% / 1.27 / 230 |
| 438 | 9.8% / 0.62 / 150 | -2.0% / -0.09 / 143 | 31.6% / 1.24 / 138 | 12.0% / 0.89 / 133 | 39.9% / 1.64 / 139 |
| 439 | 7.4% / 0.98 / 139 | 7.7% / 1.38 / 155 | 6.5% / 0.71 / 144 | 8.9% / 1.51 / 160 | 17.4% / 1.63 / 146 |
| 440 | 12.4% / 1.14 / 224 | 3.8% / 0.58 / 216 | -7.9% / -0.65 / 193 | 8.0% / 1.09 / 229 | 40.6% / 2.67 / 228 |
| 441 | 8.6% / 0.56 / 228 | -1.2% / -0.03 / 243 | 39.5% / 1.39 / 204 | 3.1% / 0.30 / 235 | 39.5% / 1.60 / 216 |
| 442 | 20.0% / 1.08 / 228 | -12.3% / -0.82 / 243 | 63.2% / 1.91 / 204 | 5.4% / 0.43 / 235 | 33.2% / 1.32 / 215 |
| 443 | 23.5% / 1.52 / 742 | -4.4% / -0.45 / 689 | -1.8% / -0.05 / 731 | 11.1% / 1.07 / 765 | 54.6% / 2.70 / 699 |
| 444 | 11.5% / 0.65 / 172 | -3.7% / -0.21 / 151 | 50.0% / 1.68 / 141 | 8.3% / 0.62 / 149 | 41.5% / 1.52 / 141 |
| 445 | -0.5% / -0.00 / 120 | 10.6% / 1.30 / 135 | 29.5% / 1.99 / 120 | 7.3% / 0.94 / 116 | 5.7% / 0.45 / 122 |
| 446 | -1.1% / -0.15 / 46 | 5.4% / 0.77 / 45 | 31.1% / 2.04 / 41 | 17.3% / 2.05 / 43 | -1.3% / -0.07 / 39 |
| 447 | 9.1% / 0.60 / 129 | -7.1% / -0.60 / 133 | 30.3% / 1.33 / 121 | 8.2% / 0.69 / 130 | 59.6% / 2.28 / 123 |
| 448 | 8.2% / 1.09 / 198 | 4.9% / 0.91 / 212 | 16.3% / 1.64 / 221 | 3.6% / 0.70 / 200 | 7.5% / 0.80 / 194 |
| 449 | 4.3% / 0.33 / 202 | -11.4% / -0.87 / 226 | 69.6% / 2.32 / 192 | 9.3% / 0.71 / 213 | 40.3% / 1.66 / 198 |
| 450 | -0.3% / -0.02 / 117 | 5.9% / 1.37 / 124 | 2.4% / 0.38 / 103 | 11.2% / 2.47 / 126 | 13.4% / 1.65 / 113 |
| 451 | 12.2% / 0.82 / 200 | -2.8% / -0.21 / 193 | 26.8% / 1.02 / 193 | 12.9% / 1.06 / 201 | 32.8% / 1.49 / 182 |
| 452 | 5.1% / 0.37 / 308 | 2.4% / 0.27 / 296 | 20.8% / 0.85 / 301 | 16.2% / 1.22 / 277 | 39.9% / 1.62 / 272 |
| 453 | 10.4% / 1.05 / 105 | 2.9% / 0.38 / 124 | 42.1% / 2.33 / 111 | 11.2% / 1.23 / 119 | 1.9% / 0.20 / 107 |
| 454 | -2.9% / -0.39 / 70 | 10.0% / 1.28 / 68 | 13.1% / 1.23 / 64 | 19.0% / 2.23 / 66 | 6.9% / 0.59 / 63 |
| 455 | 10.0% / 1.29 / 109 | 9.0% / 1.21 / 123 | 10.5% / 0.96 / 118 | 6.1% / 0.95 / 114 | 7.1% / 0.65 / 114 |
| 456 | 13.4% / 1.22 / 198 | -6.5% / -0.80 / 228 | 21.0% / 1.41 / 229 | 14.9% / 1.79 / 214 | 18.1% / 1.21 / 231 |
| 457 | 2.5% / 0.65 / 77 | 3.9% / 1.10 / 82 | 6.1% / 1.15 / 77 | 4.6% / 1.47 / 95 | 9.0% / 1.46 / 76 |
| 458 | 4.3% / 0.60 / 279 | 6.3% / 1.08 / 265 | 0.7% / 0.11 / 229 | 7.3% / 1.18 / 281 | 23.8% / 2.00 / 303 |
| 459 | -2.4% / -0.23 / 255 | 5.4% / 0.81 / 263 | 3.2% / 0.36 / 203 | 7.3% / 1.02 / 271 | 41.3% / 2.46 / 299 |
| 460 | 2.5% / 0.30 / 86 | 8.4% / 0.86 / 82 | 58.5% / 2.76 / 65 | 11.7% / 1.15 / 86 | -3.6% / -0.14 / 89 |
| 461 | 5.6% / 0.50 / 93 | 1.8% / 0.22 / 90 | 20.2% / 1.21 / 80 | 14.9% / 1.20 / 92 | 46.8% / 2.11 / 86 |
| 462 | 2.4% / 0.28 / 154 | 10.1% / 1.08 / 147 | 24.9% / 1.28 / 151 | 19.3% / 1.75 / 138 | 1.6% / 0.18 / 136 |
| 463 | 26.5% / 1.76 / 262 | -2.6% / -0.24 / 284 | -3.2% / -0.13 / 284 | 4.0% / 0.45 / 278 | 43.6% / 2.14 / 281 |
| 464 | 15.2% / 0.81 / 196 | 2.4% / 0.24 / 171 | 71.0% / 2.11 / 165 | 11.3% / 0.80 / 171 | 32.3% / 1.24 / 195 |
| 465 | 14.3% / 1.24 / 153 | 12.2% / 1.33 / 159 | 33.5% / 1.76 / 167 | 18.0% / 1.74 / 162 | 2.5% / 0.23 / 157 |
| 466 | 5.8% / 0.90 / 140 | 12.4% / 2.14 / 151 | 5.9% / 0.71 / 148 | 5.3% / 1.13 / 144 | 7.6% / 0.87 / 148 |
| 467 | 18.9% / 1.09 / 328 | -15.6% / -1.48 / 366 | 58.2% / 2.07 / 356 | 0.4% / 0.10 / 357 | 31.0% / 1.36 / 302 |
| 468 | 17.7% / 1.02 / 172 | -3.3% / -0.24 / 178 | 22.3% / 1.04 / 158 | 16.3% / 1.25 / 169 | 42.7% / 1.67 / 171 |
| 469 | 11.7% / 1.42 / 180 | 8.7% / 1.33 / 170 | 6.9% / 0.63 / 155 | 11.0% / 1.72 / 163 | 8.7% / 0.73 / 156 |
| 470 | 5.3% / 0.59 / 102 | 5.0% / 0.61 / 108 | 47.6% / 2.42 / 90 | 6.8% / 0.76 / 116 | -2.9% / -0.13 / 110 |
| 471 | -3.9% / -0.24 / 157 | 2.9% / 0.33 / 157 | 35.4% / 1.30 / 132 | 16.2% / 1.36 / 142 | 35.1% / 1.68 / 136 |
| 472 | -1.4% / -0.37 / 77 | 4.1% / 1.09 / 83 | 5.1% / 0.91 / 74 | 6.6% / 1.94 / 95 | 9.0% / 1.47 / 78 |
| 473 | 4.6% / 0.45 / 176 | 14.7% / 1.36 / 180 | 38.3% / 2.04 / 195 | 9.7% / 0.91 / 186 | -0.8% / 0.05 / 171 |
| 474 | 22.2% / 1.92 / 311 | -0.2% / 0.01 / 327 | 5.3% / 0.46 / 302 | 9.7% / 1.32 / 318 | 29.4% / 2.17 / 321 |
| 475 | 6.6% / 0.68 / 366 | 13.5% / 1.72 / 342 | -5.7% / -0.37 / 301 | 9.5% / 1.12 / 380 | 38.1% / 2.31 / 371 |
| 476 | -1.5% / -0.37 / 79 | 6.2% / 1.58 / 87 | 4.8% / 0.78 / 72 | 5.1% / 1.52 / 92 | 7.4% / 1.19 / 69 |
| 477 | 7.5% / 0.49 / 209 | -14.6% / -1.19 / 231 | 53.7% / 1.84 / 181 | 12.4% / 0.93 / 192 | 30.3% / 1.29 / 184 |
| 478 | 13.4% / 1.19 / 225 | 2.9% / 0.44 / 234 | -3.8% / -0.27 / 203 | 7.9% / 1.06 / 239 | 31.5% / 2.25 / 231 |
| 479 | 3.6% / 0.42 / 59 | 12.0% / 1.31 / 58 | 42.5% / 2.11 / 46 | 22.6% / 2.03 / 58 | -1.7% / -0.03 / 60 |
| 480 | 23.7% / 1.28 / 429 | 7.9% / 0.75 / 416 | 5.9% / 0.39 / 398 | 10.0% / 0.86 / 411 | 47.1% / 1.85 / 440 |
| 481 | 7.5% / 0.77 / 131 | 10.7% / 1.24 / 134 | 29.4% / 1.81 / 139 | 8.9% / 1.04 / 139 | 3.9% / 0.33 / 139 |
| 482 | 4.1% / 0.59 / 193 | 8.0% / 1.38 / 196 | 3.1% / 0.38 / 147 | 6.7% / 1.23 / 203 | 14.7% / 1.30 / 215 |
| 483 | 0.7% / 0.16 / 104 | 5.7% / 1.39 / 114 | 5.1% / 0.81 / 97 | 8.9% / 2.12 / 119 | 5.8% / 0.84 / 108 |
| 484 | -1.0% / -0.08 / 236 | 2.8% / 0.47 / 227 | 1.0% / 0.15 / 179 | 6.4% / 0.96 / 251 | 40.5% / 2.46 / 265 |
| 485 | 6.2% / 0.44 / 162 | -7.7% / -0.70 / 151 | 28.8% / 1.53 / 105 | 2.0% / 0.23 / 143 | 36.7% / 1.52 / 166 |
| 486 | 18.7% / 1.44 / 165 | -0.9% / -0.05 / 194 | 17.7% / 1.13 / 192 | 11.2% / 1.06 / 186 | 26.6% / 1.42 / 181 |
| 487 | 34.7% / 2.06 / 159 | -6.4% / -0.53 / 175 | 33.4% / 1.47 / 170 | 1.4% / 0.17 / 170 | 36.1% / 1.61 / 169 |
| 488 | 24.3% / 2.10 / 274 | 4.7% / 0.74 / 284 | -10.8% / -1.02 / 302 | 8.9% / 1.36 / 276 | 29.3% / 2.12 / 295 |
| 489 | 23.2% / 1.62 / 335 | -2.9% / -0.29 / 344 | -9.8% / -0.56 / 302 | 0.2% / 0.07 / 337 | 66.0% / 3.20 / 315 |
| 490 | 2.7% / 0.38 / 283 | 3.3% / 0.59 / 260 | 14.2% / 1.50 / 291 | 8.6% / 1.40 / 265 | 4.0% / 0.40 / 260 |
| 491 | 28.4% / 1.51 / 457 | 7.7% / 0.74 / 457 | -6.0% / -0.19 / 437 | 11.7% / 0.99 / 454 | 40.5% / 1.63 / 470 |
| 492 | 23.2% / 1.24 / 268 | -12.5% / -0.90 / 282 | 60.3% / 1.85 / 240 | 3.9% / 0.33 / 279 | 40.7% / 1.61 / 251 |
| 493 | 21.7% / 1.22 / 569 | 4.8% / 0.50 / 569 | 0.6% / 0.14 / 536 | 8.3% / 0.70 / 547 | 55.1% / 2.13 / 549 |
| 494 | 4.6% / 0.34 / 125 | 0.4% / 0.09 / 132 | 44.4% / 1.53 / 111 | 4.7% / 0.41 / 124 | 28.1% / 1.22 / 126 |
| 495 | 1.8% / 0.22 / 139 | 11.5% / 1.11 / 124 | 60.0% / 2.82 / 103 | 10.2% / 0.91 / 138 | -13.9% / -0.79 / 141 |
| 496 | 34.2% / 1.85 / 594 | -2.5% / -0.16 / 620 | 2.7% / 0.23 / 641 | -1.9% / -0.09 / 645 | 50.3% / 2.07 / 601 |
| 497 | 6.3% / 0.44 / 168 | -0.6% / 0.01 / 161 | 26.4% / 1.13 / 167 | 14.9% / 1.11 / 144 | 43.1% / 1.72 / 161 |
| 498 | 13.5% / 1.08 / 217 | -3.3% / -0.32 / 223 | 17.4% / 1.20 / 224 | 5.9% / 0.61 / 218 | 15.5% / 0.92 / 230 |
| 499 | -1.9% / -0.42 / 115 | 4.5% / 1.11 / 137 | 9.8% / 1.28 / 121 | 10.7% / 2.16 / 140 | 0.4% / 0.10 / 120 |
| 500 | 7.0% / 1.22 / 124 | 0.7% / 0.21 / 127 | 4.9% / 0.74 / 108 | 10.2% / 2.18 / 130 | 1.6% / 0.26 / 122 |
| 501 | 11.1% / 0.92 / 295 | 12.0% / 1.54 / 273 | -4.4% / -0.27 / 238 | 8.7% / 1.16 / 269 | 41.5% / 2.64 / 273 |
| 502 | 5.7% / 0.77 / 243 | 3.3% / 0.61 / 239 | 22.0% / 2.01 / 266 | 5.2% / 0.90 / 237 | 5.1% / 0.49 / 243 |
| 503 | 36.9% / 1.96 / 575 | -0.3% / 0.03 / 566 | 16.9% / 0.88 / 601 | 13.1% / 1.03 / 582 | 19.8% / 0.91 / 603 |
| 504 | 5.6% / 0.79 / 201 | 7.2% / 1.32 / 225 | 12.8% / 1.33 / 221 | 3.7% / 0.69 / 211 | 5.3% / 0.56 / 194 |
| 505 | 4.5% / 0.38 / 164 | 5.3% / 0.58 / 180 | 25.6% / 1.22 / 160 | 23.7% / 1.87 / 171 | 15.8% / 0.93 / 176 |
| 506 | 16.5% / 0.88 / 182 | 1.8% / 0.20 / 160 | 74.9% / 2.19 / 120 | 6.9% / 0.50 / 159 | 16.0% / 0.70 / 189 |
| 507 | -3.4% / -0.19 / 170 | 4.3% / 0.44 / 167 | 23.0% / 0.88 / 145 | 18.4% / 1.54 / 153 | 40.2% / 1.83 / 144 |
| 508 | 10.3% / 0.89 / 166 | 9.8% / 0.98 / 178 | 37.3% / 1.78 / 159 | 10.7% / 1.01 / 166 | 11.1% / 0.68 / 158 |
| 509 | 10.4% / 1.20 / 187 | 1.9% / 0.37 / 186 | 3.3% / 0.40 / 163 | 7.8% / 1.31 / 191 | 21.0% / 1.98 / 191 |
| 510 | 24.9% / 1.30 / 202 | -17.7% / -1.22 / 226 | 59.2% / 1.88 / 192 | 12.6% / 0.82 / 213 | 33.3% / 1.32 / 198 |
| 511 | -1.8% / -0.78 / 32 | 5.1% / 1.56 / 51 | 2.2% / 0.47 / 53 | 5.2% / 1.50 / 54 | 4.7% / 0.88 / 55 |
| 512 | 7.9% / 0.76 / 261 | 2.6% / 0.39 / 270 | -14.1% / -1.16 / 242 | 13.3% / 1.73 / 265 | 38.8% / 2.44 / 281 |
| 513 | 20.1% / 1.13 / 624 | 5.4% / 0.56 / 620 | 4.2% / 0.30 / 568 | 5.9% / 0.52 / 627 | 61.9% / 2.38 / 621 |
| 514 | 4.4% / 0.49 / 321 | 11.0% / 1.51 / 334 | 15.2% / 1.14 / 341 | 8.6% / 1.06 / 350 | 13.2% / 0.93 / 303 |
| 515 | 21.1% / 1.07 / 179 | -0.7% / 0.01 / 186 | 39.9% / 1.33 / 153 | 7.1% / 0.52 / 186 | 28.6% / 1.14 / 189 |
| 516 | 13.4% / 0.73 / 162 | -1.5% / -0.04 / 151 | 82.6% / 2.28 / 105 | 5.4% / 0.41 / 143 | 16.8% / 0.73 / 165 |
| 517 | 9.5% / 1.12 / 206 | 10.4% / 1.55 / 186 | 5.7% / 0.53 / 174 | 14.1% / 2.10 / 182 | 8.3% / 0.68 / 180 |
| 518 | 11.8% / 0.72 / 39 | 8.9% / 0.77 / 46 | 43.1% / 1.60 / 32 | 4.1% / 0.37 / 58 | 18.4% / 0.94 / 43 |
| 519 | 21.4% / 1.08 / 123 | -2.5% / -0.10 / 126 | 66.2% / 2.00 / 93 | 7.1% / 0.51 / 117 | 15.7% / 0.70 / 130 |
| 520 | 23.0% / 1.24 / 268 | -13.2% / -0.93 / 282 | 58.4% / 1.86 / 240 | 5.2% / 0.42 / 279 | 37.1% / 1.48 / 251 |
| 521 | 2.4% / 0.34 / 155 | 14.5% / 2.49 / 153 | 0.4% / 0.09 / 126 | 6.4% / 1.24 / 147 | 16.3% / 1.65 / 139 |
| 522 | 7.4% / 1.12 / 158 | 9.9% / 1.80 / 166 | 17.6% / 1.93 / 170 | 2.0% / 0.46 / 165 | 5.7% / 0.68 / 155 |
| 523 | 13.2% / 0.81 / 392 | -16.8% / -1.59 / 439 | 43.2% / 1.68 / 422 | 5.4% / 0.46 / 408 | 52.8% / 1.99 / 343 |
| 524 | 26.5% / 1.80 / 332 | 0.5% / 0.10 / 345 | 3.0% / 0.26 / 339 | 6.3% / 0.73 / 355 | 25.2% / 1.51 / 340 |
| 525 | 5.8% / 0.62 / 88 | 2.8% / 0.35 / 93 | 37.7% / 1.98 / 78 | 6.6% / 0.74 / 93 | -1.9% / -0.03 / 93 |
| 526 | 22.5% / 1.57 / 276 | -1.3% / -0.09 / 277 | 2.9% / 0.26 / 270 | 6.6% / 0.77 / 268 | 45.2% / 2.18 / 292 |
| 527 | 4.9% / 0.54 / 76 | 1.8% / 0.24 / 70 | 52.1% / 2.53 / 55 | 11.9% / 1.19 / 78 | -2.3% / -0.06 / 74 |
| 528 | 25.2% / 1.58 / 413 | 3.4% / 0.43 / 379 | -6.9% / -0.32 / 355 | 19.1% / 1.76 / 390 | 36.7% / 1.71 / 415 |
| 529 | 23.4% / 1.17 / 134 | -1.1% / -0.00 / 136 | 63.8% / 1.94 / 104 | 7.5% / 0.54 / 137 | 12.3% / 0.58 / 149 |
| 530 | -0.1% / 0.02 / 135 | 4.3% / 0.70 / 139 | 22.1% / 2.49 / 137 | 7.6% / 1.42 / 137 | 1.6% / 0.21 / 132 |
| 531 | 8.6% / 0.54 / 244 | -8.4% / -0.75 / 205 | 64.6% / 2.19 / 173 | 18.9% / 1.28 / 228 | 21.9% / 0.97 / 241 |
| 532 | -2.0% / -0.02 / 157 | -6.7% / -0.52 / 157 | 54.7% / 1.71 / 132 | 5.0% / 0.44 / 142 | 53.9% / 2.00 / 136 |
| 533 | 5.9% / 0.64 / 217 | 10.2% / 1.26 / 251 | 13.1% / 0.96 / 234 | 4.8% / 0.57 / 236 | 22.8% / 1.45 / 194 |
| 534 | 7.8% / 1.32 / 127 | 3.0% / 0.69 / 123 | 3.0% / 0.47 / 114 | 5.9% / 1.40 / 137 | 8.9% / 1.14 / 125 |
| 535 | -0.2% / 0.03 / 98 | 5.7% / 0.56 / 101 | 9.9% / 0.73 / 78 | 9.0% / 0.80 / 108 | 39.3% / 1.82 / 98 |
| 536 | 5.6% / 0.72 / 28 | 9.2% / 1.03 / 29 | 25.7% / 1.56 / 27 | 18.6% / 2.13 / 36 | -3.3% / -0.24 / 26 |
| 537 | 37.0% / 1.98 / 676 | 7.1% / 0.67 / 689 | -0.1% / 0.10 / 697 | 2.1% / 0.22 / 717 | 75.7% / 2.86 / 655 |
| 538 | 2.6% / 0.26 / 135 | -4.0% / -0.31 / 134 | 14.5% / 0.87 / 106 | 7.2% / 0.61 / 126 | 53.1% / 2.18 / 119 |
| 539 | 6.0% / 0.86 / 195 | 1.4% / 0.30 / 190 | 21.0% / 1.98 / 214 | 5.8% / 1.13 / 198 | -2.6% / -0.24 / 189 |
| 540 | 0.9% / 0.13 / 167 | 14.5% / 1.35 / 144 | 46.2% / 2.21 / 139 | 11.3% / 1.01 / 161 | -13.7% / -0.72 / 169 |
| 541 | 17.0% / 1.08 / 128 | -8.6% / -0.80 / 139 | 31.4% / 1.49 / 124 | 14.7% / 1.22 / 142 | 46.0% / 2.04 / 120 |
| 542 | 1.9% / 0.28 / 188 | 11.7% / 1.82 / 214 | 4.2% / 0.42 / 175 | 9.0% / 1.39 / 201 | 8.6% / 0.83 / 183 |
| 543 | 2.3% / 0.29 / 76 | 7.5% / 0.83 / 77 | 39.9% / 2.04 / 64 | 9.4% / 0.97 / 71 | 1.8% / 0.19 / 67 |
| 544 | 8.7% / 0.89 / 134 | 10.6% / 1.12 / 119 | 40.9% / 2.00 / 108 | 8.6% / 0.92 / 134 | -5.2% / -0.27 / 125 |
| 545 | -0.3% / 0.01 / 96 | 8.2% / 0.98 / 80 | 25.6% / 1.51 / 72 | 22.1% / 2.05 / 82 | -0.7% / 0.02 / 75 |
| 546 | 10.1% / 0.71 / 182 | -7.8% / -0.68 / 199 | 24.9% / 1.15 / 183 | 7.7% / 0.68 / 196 | 34.9% / 1.59 / 180 |
| 547 | 0.5% / 0.17 / 66 | 6.0% / 1.63 / 76 | 4.6% / 0.90 / 62 | 3.5% / 1.17 / 79 | 6.5% / 1.23 / 62 |
| 548 | 15.9% / 0.90 / 94 | -3.9% / -0.26 / 95 | 53.6% / 1.70 / 82 | 7.9% / 0.65 / 106 | 21.4% / 0.96 / 100 |
| 549 | 3.8% / 0.44 / 28 | 15.0% / 1.66 / 29 | 36.4% / 1.90 / 23 | 9.6% / 1.04 / 38 | -8.0% / -0.62 / 25 |
| 550 | 22.5% / 1.27 / 425 | -0.8% / -0.01 / 418 | 1.8% / 0.19 / 404 | -0.3% / 0.03 / 415 | 62.1% / 2.36 / 399 |
| 551 | -1.0% / -0.10 / 205 | 5.9% / 0.99 / 226 | 10.9% / 1.09 / 219 | 2.4% / 0.46 / 208 | 16.0% / 1.37 / 207 |
| 552 | 9.0% / 0.54 / 301 | -0.8% / 0.01 / 286 | 45.7% / 1.56 / 256 | 11.3% / 0.80 / 257 | 37.0% / 1.44 / 253 |
| 553 | 19.0% / 1.17 / 83 | -4.0% / -0.34 / 95 | 38.8% / 1.42 / 79 | 10.7% / 0.88 / 106 | 48.0% / 1.88 / 98 |
| 554 | -1.2% / -0.24 / 95 | 5.9% / 1.49 / 107 | 2.5% / 0.44 / 85 | 11.6% / 2.67 / 117 | 2.6% / 0.45 / 100 |
| 555 | 33.3% / 1.82 / 506 | -2.1% / -0.15 / 513 | 14.7% / 0.86 / 527 | 17.2% / 1.44 / 512 | 18.8% / 0.88 / 528 |
| 556 | 12.8% / 0.87 / 325 | -2.0% / -0.16 / 330 | -4.2% / -0.14 / 307 | 8.7% / 0.88 / 327 | 72.6% / 3.07 / 320 |
| 557 | -0.3% / -0.02 / 42 | 9.7% / 1.40 / 41 | 26.5% / 2.07 / 38 | 15.6% / 1.89 / 40 | -0.6% / 0.00 / 41 |
| 558 | 16.9% / 1.01 / 100 | 5.4% / 0.50 / 107 | 21.1% / 0.89 / 90 | 10.8% / 0.86 / 113 | 37.6% / 1.55 / 106 |
| 559 | 14.7% / 0.93 / 100 | 4.8% / 0.46 / 93 | 45.3% / 1.62 / 81 | 5.9% / 0.49 / 99 | 35.9% / 1.47 / 106 |
| 560 | 20.3% / 1.16 / 526 | 2.6% / 0.30 / 537 | -3.6% / -0.09 / 528 | 6.7% / 0.62 / 514 | 63.0% / 2.50 / 506 |
| 561 | 22.7% / 1.10 / 118 | 3.0% / 0.28 / 119 | 39.9% / 1.38 / 97 | 0.3% / 0.10 / 127 | 23.1% / 0.95 / 125 |
| 562 | 8.5% / 0.63 / 123 | 0.0% / 0.06 / 126 | 31.1% / 1.24 / 93 | 9.9% / 0.82 / 117 | 36.8% / 1.67 / 131 |
| 563 | 10.8% / 1.02 / 293 | 4.6% / 0.64 / 300 | 20.0% / 1.38 / 322 | 12.4% / 1.41 / 302 | 4.8% / 0.38 / 286 |
| 564 | 0.6% / 0.12 / 30 | 18.5% / 1.91 / 32 | 39.8% / 2.00 / 24 | 6.3% / 0.70 / 41 | -7.1% / -0.55 / 27 |
| 565 | 16.5% / 1.29 / 294 | 2.8% / 0.39 / 290 | -7.4% / -0.46 / 311 | 8.4% / 1.03 / 298 | 35.3% / 2.10 / 292 |
| 566 | 36.4% / 2.03 / 405 | -8.6% / -0.75 / 449 | 8.7% / 0.50 / 407 | -0.0% / 0.06 / 433 | 42.9% / 1.75 / 420 |
| 567 | 4.2% / 0.44 / 139 | 1.4% / 0.20 / 162 | 43.8% / 2.34 / 148 | 1.8% / 0.26 / 153 | -1.7% / -0.04 / 142 |
| 568 | 12.7% / 0.76 / 71 | 13.9% / 1.03 / 61 | 43.6% / 1.41 / 70 | 2.5% / 0.24 / 94 | 20.8% / 0.92 / 78 |
| 569 | 14.7% / 0.83 / 108 | -1.8% / -0.07 / 106 | 65.6% / 1.94 / 92 | 2.1% / 0.22 / 117 | 8.1% / 0.45 / 122 |
| 570 | 21.0% / 1.13 / 356 | 6.4% / 0.55 / 352 | 24.5% / 1.00 / 390 | 0.2% / 0.09 / 374 | 26.0% / 1.10 / 349 |
| 571 | 3.8% / 0.55 / 236 | 2.6% / 0.51 / 250 | 1.4% / 0.18 / 197 | 4.0% / 0.72 / 248 | 21.5% / 1.93 / 272 |
| 572 | 7.6% / 0.55 / 115 | 0.0% / 0.06 / 109 | 7.6% / 0.46 / 98 | 10.4% / 0.90 / 122 | 39.7% / 1.76 / 111 |
| 573 | 16.7% / 1.32 / 303 | 1.1% / 0.17 / 312 | -7.3% / -0.46 / 323 | 9.2% / 1.12 / 313 | 37.2% / 2.17 / 303 |
| 574 | 3.0% / 0.42 / 272 | 2.1% / 0.37 / 268 | 12.7% / 1.21 / 297 | 10.7% / 1.67 / 288 | 7.2% / 0.69 / 247 |
| 575 | -1.7% / -0.58 / 34 | 5.3% / 1.63 / 37 | 4.4% / 0.88 / 40 | 4.9% / 1.40 / 58 | 6.7% / 1.11 / 39 |
| 576 | 6.5% / 0.65 / 259 | 7.3% / 1.01 / 283 | 23.2% / 1.59 / 292 | 12.6% / 1.48 / 273 | 2.0% / 0.20 / 254 |
| 577 | 2.4% / 0.33 / 158 | 11.3% / 1.90 / 191 | 18.7% / 1.51 / 186 | 5.8% / 0.91 / 177 | 5.2% / 0.55 / 166 |
| 578 | -1.6% / -0.49 / 36 | 8.2% / 2.22 / 52 | 2.6% / 0.59 / 38 | 4.2% / 1.25 / 65 | 7.6% / 1.38 / 46 |
| 579 | 2.8% / 0.33 / 300 | 12.4% / 1.50 / 328 | 9.4% / 0.70 / 310 | 9.4% / 1.09 / 308 | 20.7% / 1.31 / 261 |
| 580 | 15.3% / 0.83 / 130 | 1.5% / 0.18 / 132 | 40.0% / 1.35 / 113 | 7.3% / 0.55 / 129 | 35.5% / 1.40 / 141 |
| 581 | 4.2% / 0.80 / 109 | -0.8% / -0.22 / 112 | 7.1% / 1.10 / 97 | 6.4% / 1.54 / 115 | 4.2% / 0.61 / 112 |
| 582 | 39.4% / 2.43 / 191 | -6.1% / -0.53 / 215 | 19.0% / 1.05 / 208 | 0.7% / 0.12 / 201 | 16.5% / 0.92 / 206 |
| 583 | 16.5% / 0.85 / 154 | 3.1% / 0.29 / 154 | 39.4% / 1.29 / 126 | 5.0% / 0.39 / 145 | 32.4% / 1.27 / 136 |
| 584 | 6.0% / 0.62 / 246 | 4.5% / 0.59 / 289 | 15.0% / 1.05 / 277 | 11.6% / 1.29 / 268 | 13.9% / 0.90 / 234 |
| 585 | -1.0% / -0.47 / 26 | 5.8% / 1.94 / 32 | 5.2% / 1.26 / 34 | 1.4% / 0.53 / 40 | 8.4% / 1.64 / 33 |
| 586 | 5.3% / 0.40 / 118 | 5.0% / 0.47 / 117 | 36.6% / 1.31 / 92 | 18.4% / 1.31 / 116 | 27.0% / 1.20 / 120 |
| 587 | 14.8% / 0.98 / 111 | -3.5% / -0.31 / 112 | 9.0% / 0.53 / 102 | 10.1% / 0.89 / 122 | 32.6% / 1.55 / 111 |
| 588 | 13.9% / 0.85 / 134 | -1.9% / -0.11 / 142 | 25.8% / 1.17 / 124 | 6.4% / 0.58 / 138 | 42.0% / 1.72 / 131 |
| 589 | 52.4% / 2.80 / 163 | -3.6% / -0.26 / 177 | 25.2% / 1.19 / 178 | -2.0% / -0.12 / 175 | 16.5% / 0.88 / 183 |
| 590 | 8.2% / 0.84 / 318 | 9.1% / 1.23 / 300 | -8.3% / -0.66 / 261 | 9.5% / 1.15 / 321 | 36.5% / 2.28 / 338 |
| 591 | 6.7% / 0.44 / 282 | -6.6% / -0.54 / 232 | 51.2% / 1.82 / 220 | 16.2% / 1.09 / 275 | 24.3% / 1.02 / 282 |
| 592 | -0.0% / 0.05 / 68 | 5.9% / 0.67 / 69 | 43.7% / 2.00 / 58 | 8.3% / 0.79 / 83 | 1.8% / 0.19 / 63 |
| 593 | 8.5% / 0.53 / 352 | -5.2% / -0.41 / 336 | 22.4% / 0.90 / 312 | 13.6% / 1.05 / 313 | 37.2% / 1.51 / 316 |
| 594 | -0.5% / -0.01 / 46 | 7.5% / 0.86 / 45 | 33.8% / 1.90 / 41 | 11.7% / 1.33 / 43 | -1.0% / -0.01 / 39 |
| 595 | 14.3% / 0.85 / 116 | -4.2% / -0.28 / 119 | 46.6% / 1.60 / 91 | 4.5% / 0.38 / 112 | 27.6% / 1.17 / 130 |
| 596 | 1.5% / 0.28 / 146 | 4.2% / 0.95 / 129 | -0.9% / -0.07 / 109 | 5.5% / 1.08 / 150 | 24.0% / 2.51 / 157 |
| 597 | -4.1% / -0.47 / 76 | 5.0% / 0.62 / 77 | 30.4% / 1.86 / 64 | 12.5% / 1.39 / 71 | 1.3% / 0.16 / 67 |
| 598 | 15.4% / 0.83 / 149 | 1.0% / 0.14 / 142 | 26.1% / 1.00 / 133 | 4.2% / 0.36 / 151 | 36.5% / 1.45 / 155 |
| 599 | 1.7% / 0.18 / 180 | 1.6% / 0.19 / 171 | 38.5% / 1.25 / 149 | 3.9% / 0.36 / 163 | 38.8% / 1.54 / 164 |
| 600 | 28.4% / 1.89 / 428 | 3.6% / 0.43 / 433 | -2.4% / -0.07 / 445 | -5.0% / -0.55 / 441 | 40.0% / 1.97 / 455 |
| 601 | -0.7% / 0.01 / 98 | 17.8% / 1.78 / 102 | 47.4% / 1.89 / 102 | 14.9% / 1.20 / 104 | -6.5% / -0.24 / 96 |
| 602 | 12.3% / 0.76 / 57 | 13.2% / 1.03 / 45 | 38.8% / 1.38 / 56 | 6.9% / 0.52 / 78 | 0.7% / 0.13 / 64 |
| 603 | 38.3% / 1.97 / 566 | -6.1% / -0.49 / 611 | 19.1% / 0.96 / 592 | 3.0% / 0.29 / 591 | 27.7% / 1.22 / 582 |
| 604 | 4.8% / 0.60 / 191 | 1.1% / 0.23 / 190 | -6.5% / -0.78 / 172 | 9.3% / 1.59 / 203 | 22.2% / 2.17 / 199 |
| 605 | -2.0% / -0.07 / 154 | -1.4% / -0.07 / 154 | 14.1% / 0.80 / 126 | 10.3% / 0.82 / 145 | 43.5% / 1.89 / 136 |
| 606 | 5.4% / 0.78 / 126 | 5.8% / 0.96 / 144 | 1.8% / 0.24 / 143 | 8.4% / 1.57 / 137 | 14.1% / 1.22 / 137 |
| 607 | 4.6% / 0.40 / 107 | 2.8% / 0.35 / 112 | 8.2% / 0.66 / 100 | 8.5% / 0.84 / 110 | 29.2% / 1.65 / 105 |
| 608 | 22.4% / 1.77 / 260 | -0.4% / -0.02 / 274 | -7.9% / -0.57 / 245 | 4.2% / 0.53 / 274 | 28.2% / 1.89 / 279 |
| 609 | 25.6% / 1.76 / 382 | -2.5% / -0.23 / 394 | 1.3% / 0.16 / 358 | -0.2% / 0.02 / 371 | 49.4% / 2.48 / 388 |
| 610 | 3.8% / 0.60 / 157 | 1.9% / 0.44 / 171 | 9.6% / 1.09 / 161 | 11.0% / 2.14 / 171 | 8.4% / 1.00 / 155 |
| 611 | 18.6% / 1.13 / 60 | -1.4% / -0.08 / 60 | 43.0% / 1.45 / 55 | 9.8% / 0.78 / 73 | 25.7% / 1.16 / 51 |
| 612 | 13.0% / 0.82 / 100 | 2.7% / 0.28 / 107 | 40.7% / 1.46 / 86 | 5.5% / 0.47 / 120 | 50.9% / 1.92 / 108 |
| 613 | 0.5% / 0.10 / 175 | 1.2% / 0.23 / 177 | -4.6% / -0.56 / 165 | 3.9% / 0.60 / 231 | 35.4% / 2.78 / 179 |
| 614 | 16.4% / 0.91 / 164 | -5.7% / -0.33 / 180 | 53.6% / 1.83 / 160 | -2.8% / -0.12 / 171 | 27.9% / 1.14 / 175 |
| 615 | -1.5% / -0.09 / 102 | 8.1% / 0.75 / 106 | 11.9% / 0.76 / 82 | 10.7% / 0.92 / 117 | 40.5% / 1.76 / 110 |
| 616 | -0.7% / -0.04 / 227 | 9.7% / 1.49 / 212 | -5.1% / -0.52 / 163 | 9.7% / 1.40 / 207 | 24.6% / 1.86 / 217 |
| 617 | 13.4% / 0.82 / 148 | -6.4% / -0.54 / 155 | 22.1% / 1.01 / 143 | 9.2% / 0.74 / 161 | 45.3% / 1.82 / 151 |
| 618 | -1.8% / -0.48 / 73 | 6.8% / 1.68 / 81 | 7.6% / 1.35 / 71 | 4.1% / 1.36 / 87 | 8.7% / 1.43 / 70 |
| 619 | 14.9% / 0.87 / 134 | -4.5% / -0.31 / 130 | 59.4% / 1.92 / 104 | 3.2% / 0.30 / 125 | 13.4% / 0.65 / 153 |
| 620 | 11.8% / 0.65 / 192 | 2.4% / 0.24 / 161 | 37.9% / 1.21 / 143 | 6.4% / 0.48 / 165 | 30.5% / 1.21 / 150 |
| 621 | 4.6% / 0.67 / 169 | 7.6% / 1.40 / 149 | -0.5% / -0.01 / 139 | 18.4% / 2.98 / 161 | 6.4% / 0.68 / 165 |
| 622 | 4.2% / 0.33 / 190 | -7.7% / -0.66 / 183 | 56.7% / 1.85 / 126 | 10.2% / 0.80 / 179 | 14.1% / 0.69 / 207 |
| 623 | 6.8% / 0.95 / 126 | 2.5% / 0.44 / 140 | 2.2% / 0.28 / 137 | 4.9% / 0.90 / 133 | 18.9% / 1.54 / 137 |
| 624 | 15.5% / 0.84 / 162 | -12.3% / -1.01 / 151 | 59.7% / 1.86 / 105 | -2.1% / -0.08 / 143 | 28.6% / 1.14 / 166 |
| 625 | 2.7% / 0.24 / 130 | 2.0% / 0.22 / 133 | 34.0% / 1.22 / 120 | 5.6% / 0.47 / 121 | 65.8% / 2.33 / 119 |
| 626 | 3.1% / 0.46 / 35 | 2.2% / 0.32 / 42 | 40.4% / 2.56 / 32 | 15.6% / 1.72 / 34 | -8.3% / -0.62 / 39 |
| 627 | 10.4% / 0.64 / 159 | -1.5% / -0.06 / 139 | 64.6% / 2.15 / 132 | 3.1% / 0.29 / 143 | 20.4% / 0.91 / 169 |
| 628 | 30.6% / 1.76 / 531 | -6.8% / -0.64 / 559 | 9.8% / 0.65 / 550 | 8.2% / 0.77 / 550 | 28.6% / 1.41 / 539 |
| 629 | 22.5% / 1.52 / 283 | -0.5% / -0.01 / 278 | -4.0% / -0.17 / 286 | 4.0% / 0.47 / 276 | 42.1% / 2.05 / 284 |
| 630 | 36.3% / 2.22 / 379 | -10.6% / -1.12 / 400 | 1.3% / 0.17 / 360 | 2.7% / 0.32 / 389 | 38.3% / 1.82 / 382 |
| 631 | 19.0% / 0.97 / 182 | -7.8% / -0.57 / 160 | 56.7% / 1.83 / 120 | 7.3% / 0.54 / 159 | 23.3% / 0.95 / 190 |
| 632 | 14.1% / 1.15 / 236 | 5.3% / 0.72 / 257 | -4.2% / -0.32 / 209 | 11.2% / 1.38 / 248 | 21.3% / 1.54 / 241 |
| 633 | 5.0% / 0.54 / 106 | 5.3% / 0.73 / 110 | 30.0% / 1.97 / 107 | 2.3% / 0.36 / 100 | -0.8% / 0.01 / 104 |
| 634 | -0.2% / 0.00 / 120 | 9.6% / 1.88 / 123 | 5.1% / 0.66 / 114 | 6.5% / 1.50 / 137 | 10.5% / 1.24 / 112 |
| 635 | 18.1% / 1.03 / 467 | 1.7% / 0.20 / 471 | 12.9% / 0.60 / 496 | 11.9% / 0.84 / 495 | 48.3% / 1.90 / 432 |
| 636 | -2.3% / -0.65 / 36 | 6.4% / 1.75 / 52 | 2.5% / 0.63 / 38 | 4.9% / 1.40 / 70 | 8.5% / 1.49 / 48 |
| 637 | -2.4% / -0.26 / 181 | 1.9% / 0.33 / 181 | -3.3% / -0.34 / 157 | 11.6% / 1.68 / 207 | 32.5% / 2.18 / 229 |
| 638 | 0.6% / 0.11 / 279 | 14.6% / 2.10 / 283 | -1.4% / -0.08 / 246 | 8.3% / 1.28 / 281 | 15.4% / 1.31 / 265 |
| 639 | 23.8% / 1.91 / 244 | -2.8% / -0.39 / 269 | -10.7% / -0.93 / 233 | 8.0% / 1.06 / 268 | 26.4% / 1.85 / 259 |
| 640 | 3.5% / 0.39 / 207 | 5.6% / 0.82 / 226 | 20.1% / 1.26 / 225 | 8.5% / 1.02 / 226 | 9.2% / 0.68 / 186 |
| 641 | 14.8% / 1.15 / 274 | 3.7% / 0.52 / 284 | 5.0% / 0.43 / 233 | 4.6% / 0.63 / 261 | 27.0% / 1.78 / 261 |
| 642 | 16.9% / 1.40 / 168 | -0.4% / -0.00 / 182 | 23.2% / 1.48 / 184 | 10.6% / 1.12 / 178 | 16.2% / 1.00 / 196 |
| 643 | 19.8% / 1.06 / 332 | -7.1% / -0.48 / 356 | 31.6% / 1.16 / 318 | 3.9% / 0.34 / 333 | 47.8% / 1.80 / 316 |
| 644 | 4.3% / 0.65 / 40 | -0.8% / -0.08 / 48 | 17.2% / 1.23 / 37 | 14.5% / 1.72 / 48 | 5.4% / 0.49 / 48 |
| 645 | -0.4% / 0.01 / 55 | 7.1% / 0.80 / 57 | 43.5% / 2.00 / 51 | 7.9% / 0.76 / 69 | -1.2% / -0.01 / 50 |
| 646 | 5.8% / 0.44 / 240 | 2.6% / 0.28 / 270 | 19.0% / 0.99 / 240 | 6.1% / 0.60 / 233 | 32.5% / 1.48 / 244 |
| 647 | 17.8% / 1.52 / 233 | -1.7% / -0.18 / 252 | 16.5% / 1.33 / 248 | 7.3% / 0.94 / 242 | 20.4% / 1.44 / 263 |
| 648 | 21.2% / 1.23 / 126 | 0.6% / 0.11 / 151 | 2.4% / 0.22 / 142 | 16.7% / 1.32 / 146 | 28.4% / 1.27 / 134 |
| 649 | 3.5% / 0.31 / 175 | 2.0% / 0.24 / 197 | 14.2% / 0.78 / 166 | 15.5% / 1.33 / 185 | 19.7% / 1.11 / 184 |
| 650 | 13.0% / 0.75 / 57 | 16.1% / 1.15 / 45 | 44.1% / 1.38 / 56 | -1.8% / -0.04 / 78 | 22.5% / 0.91 / 64 |
| 651 | -3.3% / -0.31 / 85 | 5.3% / 0.59 / 69 | 33.1% / 1.82 / 59 | 22.9% / 2.02 / 71 | -2.5% / -0.08 / 71 |
| 652 | 10.5% / 0.74 / 134 | 2.3% / 0.25 / 136 | 32.9% / 1.28 / 104 | 8.0% / 0.69 / 137 | 38.8% / 1.63 / 150 |
| 653 | 9.7% / 0.59 / 153 | -6.7% / -0.51 / 148 | 31.9% / 1.30 / 132 | 10.0% / 0.78 / 140 | 32.6% / 1.32 / 152 |
| 654 | 0.2% / 0.06 / 259 | 10.6% / 1.54 / 228 | -6.6% / -0.62 / 182 | 10.3% / 1.38 / 243 | 35.7% / 2.33 / 250 |
| 655 | -1.4% / -0.25 / 129 | 7.4% / 1.66 / 153 | 6.4% / 0.82 / 125 | 9.8% / 1.90 / 147 | 3.7% / 0.53 / 129 |
| 656 | 30.5% / 1.87 / 462 | -6.1% / -0.59 / 481 | 4.9% / 0.39 / 474 | -4.1% / -0.38 / 467 | 46.0% / 2.08 / 465 |
| 657 | 5.7% / 0.73 / 126 | 6.2% / 1.07 / 124 | -5.3% / -0.73 / 93 | -3.2% / -0.62 / 161 | 29.7% / 2.81 / 115 |
| 658 | -2.7% / -0.25 / 77 | 6.3% / 0.84 / 88 | 26.7% / 1.76 / 78 | 15.7% / 1.50 / 88 | -0.7% / 0.02 / 78 |
| 659 | -1.0% / -0.17 / 62 | 9.9% / 2.13 / 72 | 2.8% / 0.54 / 53 | 0.2% / 0.07 / 84 | 11.5% / 1.74 / 59 |
| 660 | 30.3% / 2.01 / 212 | 3.0% / 0.34 / 234 | 4.2% / 0.31 / 238 | 13.3% / 1.30 / 223 | 17.8% / 1.06 / 237 |
| 661 | 7.4% / 0.53 / 100 | -2.1% / -0.11 / 103 | 41.2% / 1.43 / 83 | 6.7% / 0.55 / 99 | 20.2% / 0.95 / 104 |
| 662 | 12.4% / 0.73 / 79 | 9.1% / 0.68 / 77 | 44.7% / 1.45 / 80 | -3.5% / -0.16 / 112 | 20.8% / 0.86 / 98 |
| 663 | 3.0% / 0.71 / 78 | 4.7% / 1.40 / 67 | 0.7% / 0.15 / 55 | 6.3% / 1.91 / 83 | 10.2% / 1.52 / 78 |
| 664 | 0.9% / 0.16 / 172 | 3.4% / 0.67 / 175 | 3.5% / 0.47 / 131 | 5.1% / 0.95 / 174 | 15.5% / 1.53 / 192 |
| 665 | 1.3% / 0.16 / 98 | 13.9% / 1.31 / 102 | 56.4% / 2.17 / 102 | 8.1% / 0.71 / 104 | -4.2% / -0.11 / 96 |
| 666 | 6.8% / 0.45 / 158 | -0.5% / 0.02 / 141 | 43.5% / 1.47 / 117 | 10.3% / 0.73 / 137 | 28.2% / 1.16 / 130 |
| 667 | 4.6% / 0.72 / 130 | 7.2% / 1.25 / 112 | 9.2% / 0.97 / 118 | 5.8% / 1.00 / 153 | 2.7% / 0.34 / 98 |
| 668 | 5.0% / 0.40 / 105 | -4.1% / -0.30 / 102 | 27.1% / 1.34 / 89 | 5.9% / 0.48 / 103 | 40.2% / 1.58 / 94 |
| 669 | 3.7% / 0.59 / 114 | 6.7% / 1.12 / 102 | 9.1% / 1.05 / 90 | 4.3% / 0.83 / 125 | 6.7% / 0.80 / 74 |
| 670 | 4.7% / 0.64 / 177 | 9.9% / 1.78 / 160 | -0.7% / -0.05 / 127 | 12.2% / 2.10 / 180 | 5.4% / 0.65 / 160 |
| 671 | 7.6% / 0.93 / 192 | 6.6% / 1.16 / 173 | -2.7% / -0.28 / 158 | 1.0% / 0.18 / 241 | 28.2% / 2.20 / 187 |
| 672 | 4.6% / 0.75 / 103 | 5.6% / 1.10 / 113 | -10.1% / -1.44 / 108 | 7.1% / 1.30 / 158 | 30.7% / 2.59 / 143 |
| 673 | 5.3% / 0.78 / 121 | 7.3% / 1.40 / 129 | -1.9% / -0.19 / 109 | 9.4% / 1.72 / 142 | 13.4% / 1.43 / 124 |
| 674 | 2.9% / 0.38 / 182 | 12.6% / 1.96 / 214 | 1.7% / 0.20 / 206 | 6.4% / 1.03 / 203 | 10.5% / 0.92 / 186 |
| 675 | 4.2% / 0.34 / 36 | 15.0% / 1.13 / 28 | 23.6% / 1.32 / 26 | 16.2% / 1.15 / 32 | 4.5% / 0.35 / 30 |
| 676 | 7.7% / 0.81 / 410 | 10.7% / 1.43 / 396 | 14.2% / 1.14 / 453 | 6.6% / 0.81 / 419 | 5.2% / 0.40 / 412 |
| 677 | -1.6% / -0.28 / 75 | 12.3% / 2.30 / 85 | 3.5% / 0.67 / 60 | 1.0% / 0.26 / 99 | 14.2% / 1.87 / 67 |
| 678 | 10.9% / 1.18 / 195 | 0.3% / 0.07 / 223 | 16.2% / 1.51 / 217 | -2.2% / -0.33 / 209 | 16.7% / 1.22 / 203 |
| 679 | 8.3% / 0.50 / 180 | -3.1% / -0.18 / 171 | 61.1% / 1.65 / 149 | 1.3% / 0.16 / 163 | 33.3% / 1.27 / 164 |
| 680 | -1.0% / -0.12 / 216 | 3.4% / 0.65 / 212 | 25.4% / 2.18 / 242 | 4.0% / 0.73 / 218 | 0.8% / 0.13 / 221 |
| 681 | 12.3% / 0.83 / 215 | 0.7% / 0.12 / 223 | 21.1% / 1.11 / 218 | 2.3% / 0.26 / 208 | 21.5% / 1.12 / 213 |
| 682 | 11.5% / 0.84 / 584 | 1.1% / 0.17 / 570 | 3.4% / 0.29 / 597 | 8.3% / 0.88 / 629 | 37.8% / 2.07 / 576 |
| 683 | 13.1% / 0.76 / 123 | -12.2% / -1.00 / 126 | 60.1% / 1.88 / 93 | 1.0% / 0.14 / 117 | 20.7% / 0.89 / 131 |
| 684 | 2.5% / 0.24 / 39 | 14.5% / 1.11 / 29 | 20.9% / 1.09 / 30 | 18.2% / 1.23 / 32 | 4.2% / 0.34 / 30 |
| 685 | 2.3% / 0.31 / 177 | 7.7% / 1.25 / 180 | -3.7% / -0.39 / 140 | 6.4% / 0.97 / 184 | 36.7% / 2.66 / 218 |
| 686 | 6.6% / 1.25 / 98 | 5.9% / 1.45 / 65 | 5.1% / 0.56 / 82 | 11.4% / 2.13 / 93 | 0.6% / 0.12 / 62 |
| 687 | -0.9% / -0.18 / 56 | 10.0% / 2.32 / 69 | 3.6% / 0.74 / 50 | 2.0% / 0.56 / 80 | 6.3% / 1.09 / 51 |
| 688 | 8.2% / 1.01 / 244 | 7.7% / 1.34 / 241 | 13.4% / 1.27 / 262 | 7.0% / 1.18 / 247 | -1.6% / -0.09 / 249 |
| 689 | 10.4% / 0.66 / 57 | 1.7% / 0.20 / 54 | 49.9% / 1.61 / 45 | 3.8% / 0.34 / 72 | 20.4% / 0.97 / 45 |
| 690 | 5.1% / 0.98 / 89 | 2.7% / 0.65 / 71 | 4.2% / 0.56 / 80 | 9.8% / 1.83 / 104 | 2.1% / 0.29 / 67 |
| 691 | 2.5% / 0.35 / 33 | 4.0% / 0.49 / 39 | 42.7% / 2.25 / 31 | 11.0% / 1.27 / 36 | -6.1% / -0.35 / 33 |
| 692 | 17.2% / 1.04 / 307 | 5.1% / 0.49 / 317 | 28.6% / 1.11 / 334 | 11.2% / 0.88 / 325 | 33.5% / 1.42 / 314 |
| 693 | -1.3% / -0.58 / 28 | 7.2% / 2.27 / 35 | 2.3% / 0.54 / 35 | 1.9% / 0.68 / 42 | 9.1% / 1.67 / 41 |
| 694 | 18.2% / 1.52 / 334 | 2.7% / 0.40 / 348 | 4.1% / 0.38 / 357 | -3.3% / -0.46 / 344 | 21.4% / 1.52 / 345 |
| 695 | -3.8% / -1.75 / 29 | 1.2% / 0.48 / 29 | 5.7% / 1.21 / 35 | 2.9% / 1.19 / 41 | 8.9% / 1.81 / 32 |
| 696 | -2.3% / -0.42 / 110 | 9.9% / 1.91 / 118 | 5.4% / 0.75 / 99 | 6.6% / 1.50 / 127 | 11.4% / 1.34 / 105 |
| 697 | 10.9% / 0.67 / 61 | 2.9% / 0.30 / 57 | 56.0% / 1.76 / 46 | -0.3% / 0.05 / 76 | 20.5% / 0.97 / 50 |
| 698 | 28.0% / 1.98 / 270 | -2.9% / -0.25 / 289 | 3.9% / 0.32 / 285 | -1.5% / -0.11 / 279 | 32.7% / 1.62 / 292 |
| 699 | 8.0% / 0.70 / 297 | 0.4% / 0.09 / 271 | 7.6% / 0.60 / 234 | 5.4% / 0.62 / 303 | 31.6% / 1.69 / 303 |
| 700 | 3.3% / 0.42 / 201 | 10.6% / 1.56 / 235 | 13.5% / 1.10 / 232 | 10.8% / 1.52 / 229 | 10.4% / 0.89 / 210 |
| 701 | 9.6% / 0.59 / 176 | -11.1% / -0.96 / 178 | 28.7% / 1.05 / 169 | 4.6% / 0.42 / 177 | 48.1% / 1.81 / 165 |
| 702 | 3.5% / 0.28 / 63 | 14.6% / 1.10 / 39 | 53.4% / 1.66 / 50 | 3.9% / 0.33 / 60 | 2.6% / 0.23 / 52 |
| 703 | 5.8% / 0.45 / 130 | -5.6% / -0.42 / 132 | 31.1% / 1.44 / 113 | 6.4% / 0.52 / 129 | 38.8% / 1.58 / 141 |
| 704 | 15.7% / 0.87 / 215 | -3.1% / -0.15 / 231 | 51.2% / 1.71 / 228 | 3.0% / 0.27 / 223 | 22.3% / 0.88 / 221 |
| 705 | 0.4% / 0.11 / 91 | 6.3% / 1.31 / 118 | 7.2% / 1.06 / 102 | 3.9% / 0.95 / 118 | 11.7% / 1.45 / 95 |
| 706 | 20.3% / 1.60 / 390 | 3.1% / 0.43 / 402 | 2.4% / 0.24 / 414 | -1.0% / -0.10 / 395 | 18.9% / 1.32 / 401 |
| 707 | -3.3% / -0.56 / 137 | 5.4% / 1.03 / 148 | 2.7% / 0.37 / 116 | 7.3% / 1.41 / 176 | 20.9% / 1.99 / 166 |
| 708 | 27.2% / 1.77 / 366 | -5.1% / -0.58 / 367 | 2.3% / 0.22 / 372 | 3.9% / 0.47 / 354 | 24.2% / 1.39 / 359 |
| 709 | 8.4% / 0.52 / 153 | -7.6% / -0.56 / 148 | 42.7% / 1.53 / 132 | 9.9% / 0.77 / 140 | 35.0% / 1.38 / 152 |
| 710 | 5.1% / 0.40 / 60 | 4.4% / 0.45 / 64 | 56.3% / 1.80 / 48 | -5.9% / -0.48 / 82 | 16.2% / 0.77 / 54 |
| 711 | 4.4% / 0.52 / 190 | 5.9% / 0.94 / 211 | -6.0% / -0.58 / 159 | 5.2% / 0.82 / 212 | 27.7% / 2.13 / 215 |
| 712 | -2.3% / -0.22 / 67 | 1.1% / 0.17 / 60 | 34.2% / 2.00 / 47 | 20.8% / 2.02 / 59 | -1.7% / -0.04 / 57 |
| 713 | 30.4% / 2.17 / 310 | 1.3% / 0.21 / 319 | -1.5% / -0.03 / 287 | 1.2% / 0.18 / 310 | 27.3% / 1.65 / 326 |
| 714 | 7.4% / 0.57 / 117 | -2.3% / -0.17 / 102 | 10.0% / 0.66 / 92 | 6.4% / 0.57 / 113 | 36.1% / 1.77 / 103 |
| 715 | 5.4% / 0.37 / 197 | 3.4% / 0.31 / 203 | 56.6% / 1.85 / 205 | 3.7% / 0.31 / 208 | 23.9% / 0.95 / 191 |
| 716 | 16.9% / 0.95 / 175 | -6.3% / -0.36 / 197 | 61.6% / 1.93 / 166 | -0.8% / 0.02 / 185 | 28.7% / 1.16 / 183 |
| 717 | 12.2% / 0.72 / 135 | -9.4% / -0.77 / 134 | 41.9% / 1.43 / 106 | 2.2% / 0.22 / 126 | 37.6% / 1.45 / 119 |
| 718 | -0.3% / -0.05 / 52 | 8.7% / 2.10 / 61 | 3.1% / 0.61 / 48 | 1.7% / 0.52 / 73 | 7.1% / 1.25 / 50 |
| 719 | 2.2% / 0.31 / 35 | 3.4% / 0.44 / 43 | 36.8% / 2.22 / 33 | 9.4% / 1.13 / 36 | -6.1% / -0.35 / 34 |
| 720 | 1.5% / 0.25 / 159 | 8.5% / 1.44 / 189 | 3.9% / 0.41 / 159 | 9.0% / 1.48 / 179 | 10.4% / 1.03 / 162 |
| 721 | 1.0% / 0.14 / 66 | 0.6% / 0.11 / 63 | 42.1% / 1.45 / 57 | 10.7% / 0.84 / 75 | 21.4% / 0.99 / 59 |
| 722 | 4.1% / 0.60 / 183 | 9.9% / 1.71 / 182 | -4.8% / -0.50 / 163 | 15.6% / 2.51 / 187 | 9.4% / 0.91 / 185 |
| 723 | 28.2% / 2.01 / 233 | 1.5% / 0.20 / 252 | 15.3% / 0.93 / 248 | 4.6% / 0.53 / 242 | 13.9% / 0.88 / 263 |
| 724 | 1.6% / 0.18 / 170 | -8.7% / -0.70 / 167 | 38.6% / 1.25 / 145 | 8.6% / 0.69 / 153 | 58.1% / 2.07 / 144 |
| 725 | 1.0% / 0.17 / 252 | 13.3% / 1.95 / 254 | -3.8% / -0.32 / 224 | 11.2% / 1.76 / 241 | 13.0% / 1.14 / 229 |
| 726 | -4.8% / -0.77 / 124 | 8.0% / 1.48 / 133 | 3.4% / 0.44 / 111 | 10.5% / 2.02 / 125 | 14.0% / 1.52 / 118 |
| 727 | -1.9% / -0.26 / 39 | 2.7% / 0.39 / 44 | 38.2% / 2.57 / 36 | 14.2% / 1.65 / 37 | -4.4% / -0.30 / 40 |
| 728 | 6.8% / 1.26 / 94 | 1.5% / 0.38 / 81 | 6.8% / 0.81 / 84 | 11.8% / 2.16 / 116 | 0.5% / 0.10 / 78 |
| 729 | 9.8% / 0.68 / 57 | 2.4% / 0.28 / 57 | 59.0% / 1.87 / 45 | -1.9% / -0.11 / 78 | 15.9% / 0.77 / 50 |
| 730 | -3.2% / -0.19 / 158 | 3.6% / 0.36 / 141 | 26.8% / 1.10 / 117 | 9.2% / 0.73 / 137 | 50.2% / 2.02 / 130 |
| 731 | -2.2% / -0.28 / 61 | 3.9% / 0.52 / 60 | 28.5% / 1.89 / 45 | 9.9% / 1.20 / 58 | 1.5% / 0.18 / 66 |
| 732 | 5.2% / 0.41 / 134 | 0.5% / 0.10 / 105 | 24.0% / 1.03 / 95 | 10.0% / 0.80 / 117 | 34.2% / 1.61 / 110 |
| 733 | 4.6% / 0.71 / 172 | 13.1% / 2.30 / 181 | 8.3% / 0.91 / 196 | 5.6% / 1.17 / 188 | 8.3% / 0.87 / 182 |
| 734 | 5.4% / 0.72 / 206 | 6.2% / 1.15 / 211 | 12.6% / 1.32 / 222 | 4.4% / 0.84 / 214 | 2.8% / 0.32 / 204 |
| 735 | 32.6% / 2.11 / 198 | 0.2% / 0.07 / 228 | 4.6% / 0.34 / 229 | 15.0% / 1.48 / 214 | 11.3% / 0.71 / 231 |
| 736 | 10.9% / 1.05 / 342 | 10.5% / 1.41 / 339 | 19.5% / 1.29 / 376 | 7.4% / 1.00 / 361 | 21.0% / 1.40 / 370 |
| 737 | 0.9% / 0.14 / 82 | 6.7% / 0.72 / 80 | 18.4% / 1.23 / 71 | 13.6% / 1.14 / 83 | 25.5% / 1.41 / 84 |
| 738 | 2.6% / 0.54 / 91 | 6.1% / 1.44 / 98 | 0.5% / 0.12 / 80 | 7.4% / 1.97 / 106 | 6.5% / 1.01 / 95 |
| 739 | 16.3% / 1.19 / 287 | -1.4% / -0.12 / 267 | 1.5% / 0.18 / 231 | 10.3% / 1.00 / 293 | 30.7% / 1.68 / 298 |
| 740 | 0.1% / 0.07 / 107 | 18.5% / 1.83 / 116 | 27.2% / 1.49 / 114 | 17.6% / 1.64 / 111 | 5.8% / 0.42 / 111 |
| 741 | 6.6% / 0.59 / 316 | 1.5% / 0.22 / 307 | 9.1% / 0.69 / 256 | 4.4% / 0.51 / 318 | 34.9% / 1.81 / 337 |
| 742 | 10.3% / 0.72 / 100 | -2.6% / -0.19 / 103 | 33.8% / 1.28 / 84 | 8.1% / 0.69 / 108 | 40.2% / 1.71 / 104 |
| 743 | 23.8% / 1.73 / 474 | 9.0% / 1.08 / 456 | 4.0% / 0.34 / 489 | 5.7% / 0.70 / 482 | 15.4% / 0.98 / 509 |
| 744 | -1.1% / -0.15 / 39 | 2.9% / 0.46 / 44 | 19.8% / 1.76 / 36 | 12.7% / 1.63 / 37 | -0.4% / 0.02 / 40 |
| 745 | 6.0% / 0.74 / 175 | 4.2% / 0.79 / 161 | -5.3% / -0.67 / 133 | 2.1% / 0.38 / 221 | 27.6% / 2.25 / 157 |
| 746 | -0.0% / 0.04 / 81 | 7.5% / 0.93 / 94 | 25.7% / 1.56 / 84 | 15.6% / 1.62 / 91 | 2.2% / 0.23 / 83 |
| 747 | 3.2% / 0.60 / 97 | 7.3% / 1.90 / 60 | 5.2% / 0.61 / 76 | 10.3% / 2.09 / 84 | 0.6% / 0.11 / 54 |
| 748 | 4.5% / 0.75 / 94 | 5.8% / 1.15 / 92 | -11.9% / -1.89 / 98 | 4.6% / 0.82 / 144 | 28.3% / 2.60 / 122 |
| 749 | 27.5% / 1.82 / 284 | 2.2% / 0.30 / 286 | -7.5% / -0.38 / 303 | 6.6% / 0.73 / 287 | 35.8% / 1.81 / 291 |
| 750 | 0.4% / 0.09 / 32 | 12.7% / 1.32 / 40 | 42.0% / 2.25 / 30 | 18.4% / 1.89 / 34 | -14.7% / -1.06 / 39 |
| 751 | -2.2% / -0.14 / 93 | 13.2% / 1.53 / 106 | 28.6% / 1.34 / 100 | 18.2% / 1.66 / 98 | 0.8% / 0.13 / 100 |
| 752 | 4.1% / 0.80 / 74 | 4.9% / 1.07 / 71 | 8.3% / 1.00 / 62 | 7.7% / 1.56 / 89 | 1.6% / 0.27 / 55 |
| 753 | -6.4% / -0.42 / 198 | 0.5% / 0.10 / 205 | 43.1% / 1.73 / 187 | 11.5% / 1.02 / 196 | 36.3% / 1.62 / 201 |
| 754 | 12.2% / 0.70 / 130 | -5.7% / -0.35 / 133 | 42.4% / 1.38 / 120 | 4.3% / 0.36 / 121 | 38.4% / 1.41 / 118 |
| 755 | 10.7% / 0.70 / 215 | 6.0% / 0.54 / 231 | 38.7% / 1.33 / 228 | 11.8% / 0.91 / 223 | 28.4% / 1.22 / 222 |
| 756 | 4.6% / 0.65 / 198 | 1.5% / 0.31 / 214 | 23.9% / 2.13 / 216 | 6.0% / 1.11 / 206 | -0.2% / 0.03 / 199 |
| 757 | -5.9% / -1.16 / 51 | 7.8% / 1.08 / 53 | 19.5% / 1.50 / 41 | 13.9% / 1.66 / 58 | 4.1% / 0.38 / 55 |
| 758 | -3.9% / -0.43 / 249 | 1.4% / 0.27 / 241 | 14.4% / 1.41 / 183 | 11.0% / 1.66 / 253 | 10.8% / 0.94 / 285 |
| 759 | 0.2% / 0.07 / 67 | 6.1% / 0.76 / 68 | 29.9% / 1.87 / 52 | 10.9% / 1.27 / 68 | 4.8% / 0.40 / 75 |
| 760 | 1.8% / 0.36 / 76 | 9.6% / 2.05 / 71 | -5.9% / -0.99 / 70 | 1.5% / 0.32 / 118 | 17.1% / 1.99 / 92 |
| 761 | 4.5% / 0.63 / 151 | 9.2% / 1.49 / 158 | -10.9% / -1.31 / 125 | 6.9% / 1.19 / 169 | 28.4% / 2.38 / 179 |
| 762 | 32.1% / 2.08 / 190 | -4.4% / -0.36 / 213 | 16.5% / 0.90 / 211 | 9.1% / 0.95 / 196 | 6.0% / 0.42 / 217 |
| 763 | -3.6% / -0.62 / 49 | 7.7% / 1.20 / 44 | 24.2% / 1.85 / 41 | 11.8% / 1.56 / 47 | -1.1% / -0.05 / 45 |
| 764 | 0.9% / 0.15 / 32 | 8.5% / 0.93 / 46 | 41.7% / 2.27 / 34 | 15.1% / 1.70 / 36 | -12.3% / -0.85 / 44 |
| 765 | 8.6% / 0.99 / 336 | 5.1% / 0.89 / 323 | 15.8% / 1.36 / 363 | 4.5% / 0.68 / 339 | 5.0% / 0.44 / 344 |
| 766 | 26.2% / 1.48 / 442 | -4.0% / -0.30 / 466 | 20.9% / 0.96 / 465 | 2.0% / 0.22 / 460 | 20.5% / 0.92 / 455 |
| 767 | 4.8% / 0.69 / 116 | 1.5% / 0.34 / 140 | -0.3% / 0.01 / 125 | 9.5% / 1.80 / 147 | 17.5% / 1.80 / 135 |
| 768 | -1.8% / -0.76 / 36 | 6.5% / 2.02 / 46 | 6.6% / 1.41 / 38 | 2.3% / 0.88 / 42 | 4.5% / 0.92 / 37 |
| 769 | 39.5% / 2.60 / 336 | 0.4% / 0.09 / 348 | 3.6% / 0.31 / 296 | 3.3% / 0.40 / 336 | 25.3% / 1.47 / 338 |
| 770 | 0.0% / 0.06 / 199 | 5.0% / 0.74 / 220 | 22.5% / 1.53 / 223 | 5.8% / 0.76 / 212 | 8.7% / 0.67 / 188 |
| 771 | 32.6% / 1.83 / 454 | -6.8% / -0.60 / 485 | 8.2% / 0.51 / 483 | 12.3% / 1.07 / 473 | 16.3% / 0.80 / 475 |
| 772 | 33.3% / 2.09 / 320 | -2.4% / -0.20 / 306 | -3.8% / -0.16 / 279 | 4.6% / 0.51 / 319 | 25.2% / 1.38 / 307 |
| 773 | 38.6% / 2.55 / 261 | -2.6% / -0.23 / 275 | 1.9% / 0.20 / 273 | 3.8% / 0.43 / 269 | 25.0% / 1.27 / 289 |
| 774 | -5.4% / -0.32 / 217 | 0.7% / 0.12 / 239 | 42.3% / 1.59 / 208 | 10.8% / 0.96 / 219 | 47.8% / 1.99 / 212 |
| 775 | 27.7% / 1.64 / 425 | -5.0% / -0.46 / 442 | 8.1% / 0.48 / 442 | 7.2% / 0.69 / 441 | 23.4% / 1.09 / 438 |
| 776 | 5.2% / 0.37 / 72 | 13.9% / 1.02 / 50 | 39.7% / 1.35 / 70 | -2.3% / -0.10 / 80 | 20.7% / 0.89 / 68 |
| 777 | 18.8% / 1.36 / 396 | 1.7% / 0.23 / 426 | 7.5% / 0.53 / 428 | 15.7% / 1.52 / 431 | 23.6% / 1.32 / 425 |
| 778 | 36.5% / 2.11 / 363 | -3.0% / -0.29 / 337 | -4.1% / -0.15 / 304 | 9.9% / 1.04 / 335 | 25.8% / 1.33 / 338 |
| 779 | 17.9% / 1.14 / 263 | 6.4% / 0.61 / 267 | 16.8% / 0.77 / 278 | -0.7% / 0.00 / 279 | 41.2% / 1.72 / 278 |
| 780 | 9.7% / 0.59 / 200 | -8.2% / -0.65 / 193 | 16.4% / 0.66 / 193 | 11.6% / 0.88 / 201 | 50.9% / 1.88 / 182 |
| 781 | 0.8% / 0.12 / 120 | 12.4% / 1.24 / 136 | 32.7% / 1.49 / 133 | 16.9% / 1.53 / 128 | -6.5% / -0.31 / 130 |
| 782 | -1.6% / -0.19 / 137 | 5.0% / 0.88 / 157 | -4.3% / -0.45 / 128 | 4.1% / 0.68 / 167 | 35.8% / 2.77 / 192 |
| 783 | 29.1% / 1.68 / 412 | -9.7% / -0.83 / 439 | 20.8% / 1.01 / 406 | -3.2% / -0.21 / 429 | 36.0% / 1.58 / 421 |
| 784 | 8.5% / 0.55 / 139 | -7.2% / -0.60 / 117 | 15.6% / 0.87 / 95 | 15.7% / 1.11 / 121 | 36.9% / 1.47 / 116 |
| 785 | 38.5% / 2.15 / 542 | 0.5% / 0.10 / 521 | 3.4% / 0.29 / 544 | 6.4% / 0.62 / 540 | 9.8% / 0.55 / 568 |
| 786 | -1.1% / -0.23 / 42 | 9.6% / 2.31 / 67 | -0.8% / -0.15 / 40 | 4.1% / 1.20 / 71 | 4.7% / 0.90 / 46 |
| 787 | 2.9% / 0.42 / 169 | 8.0% / 1.26 / 171 | 6.1% / 0.61 / 147 | 8.3% / 1.30 / 173 | 6.6% / 0.61 / 159 |
| 788 | 3.3% / 0.52 / 114 | 7.9% / 1.46 / 123 | -2.9% / -0.42 / 88 | -1.4% / -0.26 / 145 | 21.8% / 2.23 / 109 |
| 789 | -1.5% / -0.84 / 25 | 1.1% / 0.50 / 26 | 5.2% / 1.25 / 28 | -1.4% / -0.89 / 26 | 8.8% / 1.90 / 31 |
| 790 | 27.1% / 1.58 / 705 | 7.4% / 0.74 / 675 | -3.2% / -0.10 / 725 | 10.8% / 0.92 / 709 | 17.2% / 0.86 / 735 |
| 791 | 7.8% / 0.79 / 87 | 7.2% / 0.84 / 101 | 31.5% / 1.82 / 96 | 14.5% / 1.46 / 103 | -2.7% / -0.11 / 95 |
| 792 | -2.7% / -0.42 / 53 | 8.6% / 1.28 / 45 | 23.3% / 1.63 / 41 | 12.8% / 1.56 / 48 | 3.0% / 0.31 / 48 |
| 793 | 28.8% / 1.54 / 795 | 1.0% / 0.15 / 766 | -6.2% / -0.21 / 786 | 2.3% / 0.25 / 814 | 46.1% / 1.88 / 753 |
| 794 | 4.8% / 0.77 / 94 | 4.9% / 1.03 / 80 | 11.5% / 1.30 / 82 | 5.1% / 0.99 / 103 | 0.8% / 0.14 / 60 |
| 795 | 25.3% / 1.51 / 397 | -0.8% / -0.03 / 412 | 11.6% / 0.65 / 403 | 5.5% / 0.56 / 422 | 20.5% / 1.01 / 402 |
| 796 | 2.2% / 0.35 / 32 | 6.7% / 0.80 / 46 | 31.7% / 1.95 / 34 | 16.1% / 1.98 / 36 | -11.1% / -1.02 / 44 |
| 797 | -1.0% / -0.47 / 35 | 6.5% / 2.27 / 31 | 3.5% / 0.82 / 37 | 1.6% / 0.59 / 38 | 5.6% / 1.19 / 37 |
| 798 | 13.5% / 1.41 / 242 | -1.8% / -0.26 / 253 | -0.2% / 0.03 / 256 | 9.0% / 1.45 / 257 | 19.0% / 1.54 / 260 |
| 799 | 11.5% / 0.78 / 162 | -3.8% / -0.30 / 182 | 17.4% / 0.87 / 171 | 11.3% / 0.96 / 188 | 22.9% / 1.19 / 169 |
| 800 | 18.5% / 1.18 / 301 | -7.8% / -0.77 / 323 | -2.9% / -0.08 / 299 | 1.1% / 0.16 / 323 | 56.4% / 2.57 / 309 |
| 801 | 14.2% / 1.29 / 142 | 4.8% / 0.57 / 153 | 35.3% / 1.99 / 153 | 2.0% / 0.29 / 141 | -4.8% / -0.25 / 142 |
| 802 | 4.8% / 0.56 / 80 | 9.6% / 1.27 / 88 | 18.9% / 1.28 / 86 | 15.1% / 1.62 / 86 | -6.9% / -0.59 / 82 |
| 803 | 6.8% / 0.95 / 173 | 6.9% / 1.28 / 196 | 2.6% / 0.35 / 176 | 1.4% / 0.32 / 167 | 10.1% / 1.00 / 173 |
| 804 | -2.2% / -0.34 / 92 | 5.0% / 1.03 / 101 | -2.2% / -0.33 / 86 | 3.6% / 0.69 / 134 | 21.0% / 2.30 / 97 |
| 805 | -3.4% / -0.11 / 39 | 15.7% / 1.13 / 29 | 41.5% / 1.35 / 30 | 9.4% / 0.69 / 32 | 18.5% / 0.82 / 30 |
| 806 | -2.6% / -0.37 / 98 | 3.2% / 0.65 / 106 | -2.2% / -0.34 / 87 | 5.5% / 0.97 / 145 | 23.0% / 2.38 / 105 |
| 807 | 7.9% / 0.72 / 175 | 14.8% / 1.41 / 190 | 16.0% / 0.97 / 179 | 22.9% / 1.92 / 172 | -6.9% / -0.29 / 177 |
| 808 | 10.5% / 0.82 / 657 | 5.4% / 0.66 / 620 | 7.9% / 0.56 / 689 | 7.9% / 0.82 / 665 | 21.1% / 1.15 / 698 |
| 809 | 4.0% / 0.48 / 189 | 5.3% / 0.80 / 192 | -6.7% / -0.69 / 151 | 7.6% / 1.13 / 221 | 27.1% / 1.84 / 210 |
| 810 | -1.5% / -0.66 / 36 | 5.7% / 1.81 / 49 | 7.2% / 1.57 / 36 | -2.5% / -1.25 / 39 | 5.1% / 1.19 / 35 |
| 811 | 27.0% / 1.57 / 63 | -5.6% / -0.46 / 75 | 29.1% / 1.12 / 65 | 11.2% / 0.87 / 81 | 7.1% / 0.44 / 78 |
| 812 | 15.4% / 1.46 / 310 | 6.0% / 0.87 / 309 | 23.0% / 1.56 / 326 | 6.5% / 0.92 / 317 | 8.1% / 0.68 / 327 |
| 813 | -3.1% / -0.63 / 91 | 6.7% / 1.76 / 58 | -2.0% / -0.36 / 58 | 5.4% / 1.16 / 107 | 15.8% / 1.93 / 81 |
| 814 | 33.8% / 1.92 / 179 | -2.0% / -0.12 / 198 | 19.2% / 0.94 / 193 | 8.0% / 0.70 / 211 | 15.0% / 0.79 / 193 |
| 815 | -1.9% / -0.20 / 174 | 3.6% / 0.61 / 200 | -0.4% / 0.00 / 148 | 2.6% / 0.43 / 215 | 33.5% / 2.44 / 218 |
| 816 | 3.7% / 0.59 / 105 | 6.1% / 1.16 / 106 | -3.0% / -0.40 / 83 | -1.5% / -0.32 / 132 | 22.2% / 2.32 / 104 |
| 817 | -4.3% / -0.67 / 127 | 7.5% / 1.43 / 148 | 4.5% / 0.53 / 135 | 6.7% / 1.10 / 150 | 14.2% / 1.51 / 137 |
| 818 | -2.4% / -0.55 / 75 | 4.7% / 1.10 / 95 | 8.6% / 1.34 / 83 | 4.6% / 1.18 / 107 | 9.4% / 1.22 / 73 |
| 819 | 30.4% / 1.66 / 389 | -1.9% / -0.11 / 411 | 9.6% / 0.57 / 393 | -0.8% / -0.00 / 412 | 39.8% / 1.69 / 397 |
| 820 | 3.0% / 0.46 / 135 | 6.5% / 1.17 / 143 | -6.9% / -0.83 / 112 | 5.4% / 0.99 / 158 | 22.9% / 2.13 / 163 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_2484` | 6 | 0.81 | 0.83/0.86 | 0.70/0.87 |
| 1 | `cfg_c496` | 22 | 0.83 | 0.88/0.95 | 0.79/0.93 |
| 2 | `cfg_002c` | 2 | 0.89 | 0.95/0.95 | 0.89/0.89 |
| 3 | `cfg_0824` | 6 | 0.84 | 0.91/0.92 | 0.76/0.87 |
| 4 | `cfg_30c9` | 9 | 0.82 | 0.86/0.91 | 0.77/0.85 |
| 5 | `cfg_980a` | 12 | 0.83 | 0.69/0.81 | 0.67/0.78 |
| 6 | `cfg_6fbe` | 5 | 0.83 | 0.82/0.88 | 0.71/0.82 |
| 7 | `cfg_991a` | 6 | 0.83 | 0.84/0.91 | 0.70/0.86 |
| 8 | `cfg_b56f` | 3 | 0.83 | 0.89/0.93 | 0.81/0.87 |
| 9 | `cfg_3e30` | 11 | 0.89 | 0.86/0.92 | 0.82/0.88 |
| 10 | `cfg_774f` | 25 | 0.83 | 0.80/0.86 | 0.69/0.79 |
| 11 | `cfg_9161` | 47 | 0.82 | 0.81/0.89 | 0.71/0.82 |
| 12 | `cfg_4b7f` | 2 | 0.90 | 0.89/0.89 | 0.80/0.80 |
| 13 | `cfg_0173` | 2 | 0.88 | 0.96/0.96 | 0.92/0.92 |
| 14 | `cfg_d6a5` | 4 | 0.85 | 0.76/0.82 | 0.55/0.66 |
| 15 | `cfg_3a41` | 7 | 0.87 | 0.85/0.90 | 0.78/0.86 |
| 16 | `cfg_6af4` | 3 | 0.91 | 0.89/0.91 | 0.83/0.88 |
| 17 | `cfg_0bc1` | 3 | 0.85 | 0.82/0.85 | 0.73/0.79 |
| 18 | `cfg_01cd` | 2 | 0.86 | 0.89/0.89 | 0.84/0.84 |
| 19 | `cfg_01ed` | 10 | 0.85 | 0.85/0.88 | 0.82/0.87 |
| 20 | `cfg_4ab9` | 22 | 0.84 | 0.91/0.95 | 0.82/0.93 |
| 21 | `cfg_81d7` | 21 | 0.84 | 0.85/0.90 | 0.78/0.84 |
| 22 | `cfg_835e` | 6 | 0.93 | 0.93/0.95 | 0.89/0.96 |
| 23 | `cfg_340d` | 2 | 0.91 | 0.84/0.84 | 0.75/0.75 |
| 24 | `cfg_852f` | 13 | 0.82 | 0.80/0.90 | 0.74/0.87 |
| 25 | `cfg_80e2` | 3 | 0.83 | 0.82/0.87 | 0.81/0.88 |
| 26 | `cfg_438b` | 6 | 0.88 | 0.87/0.94 | 0.87/0.93 |
| 27 | `cfg_031e` | 2 | 0.90 | 0.87/0.87 | 0.79/0.79 |
| 28 | `cfg_ccad` | 12 | 0.84 | 0.84/0.91 | 0.89/0.99 |
| 29 | `cfg_5f7c` | 3 | 0.94 | 0.96/0.97 | 0.99/0.99 |
| 30 | `cfg_0368` | 13 | 0.87 | 0.84/0.90 | 0.77/0.85 |
| 31 | `cfg_de5f` | 9 | 0.86 | 0.82/0.89 | 0.69/0.78 |
| 32 | `cfg_0388` | 2 | 0.93 | 0.91/0.91 | 0.84/0.84 |
| 33 | `cfg_b369` | 3 | 0.83 | 0.79/0.84 | 0.75/0.79 |
| 34 | `cfg_a97f` | 27 | 0.83 | 0.89/0.91 | 0.74/0.85 |
| 35 | `cfg_056b` | 37 | 0.82 | 0.90/0.94 | 0.84/0.90 |
| 36 | `cfg_dafb` | 15 | 0.88 | 0.73/0.82 | 0.61/0.67 |
| 37 | `cfg_d923` | 3 | 0.81 | 0.88/0.91 | 0.85/0.87 |
| 38 | `cfg_04d2` | 2 | 0.92 | 0.92/0.92 | 0.87/0.87 |
| 39 | `cfg_6274` | 13 | 0.81 | 0.84/0.91 | 0.73/0.83 |
| 40 | `cfg_e949` | 2 | 0.95 | 0.97/0.97 | 0.96/0.96 |
| 41 | `cfg_127e` | 2 | 0.86 | 0.86/0.86 | 0.81/0.81 |
| 42 | `cfg_9b92` | 2 | 0.81 | 0.88/0.88 | 0.78/0.78 |
| 43 | `cfg_de6a` | 4 | 0.81 | 0.86/0.89 | 0.73/0.79 |
| 44 | `cfg_064c` | 1 | n/a | n/a/n/a | n/a/n/a |
| 45 | `cfg_5f11` | 4 | 0.80 | 0.82/0.85 | 0.72/0.75 |
| 46 | `cfg_2116` | 4 | 0.83 | 0.89/0.93 | 0.97/0.97 |
| 47 | `cfg_06c8` | 16 | 0.86 | 0.90/0.93 | 0.83/0.90 |
| 48 | `cfg_06cf` | 4 | 0.82 | 0.81/0.86 | 0.70/0.83 |
| 49 | `cfg_08dd` | 10 | 0.83 | 0.91/0.92 | 0.95/0.95 |
| 50 | `cfg_73b5` | 8 | 0.84 | 0.94/0.95 | 0.87/0.97 |
| 51 | `cfg_355d` | 9 | 0.81 | 0.75/0.84 | 0.63/0.69 |
| 52 | `cfg_b425` | 29 | 0.84 | 0.79/0.87 | 0.75/0.84 |
| 53 | `cfg_3209` | 13 | 0.84 | 0.87/0.95 | 0.75/0.91 |
| 54 | `cfg_f804` | 13 | 0.81 | 0.81/0.89 | 0.72/0.82 |
| 55 | `cfg_7b41` | 15 | 0.85 | 0.90/0.94 | 0.78/0.89 |
| 56 | `cfg_e0a5` | 14 | 0.83 | 0.88/0.92 | 0.83/0.88 |
| 57 | `cfg_acaf` | 2 | 0.94 | 0.93/0.93 | 0.91/0.91 |
| 58 | `cfg_079b` | 8 | 0.85 | 0.78/0.86 | 0.82/0.95 |
| 59 | `cfg_dc80` | 7 | 0.88 | 0.88/0.95 | 0.93/0.96 |
| 60 | `cfg_cf90` | 8 | 0.82 | 0.93/0.95 | 0.94/0.99 |
| 61 | `cfg_4d9a` | 11 | 0.81 | 0.82/0.87 | 0.66/0.71 |
| 62 | `cfg_4dc9` | 9 | 0.81 | 0.83/0.88 | 0.79/0.94 |
| 63 | `cfg_7e23` | 10 | 0.86 | 0.82/0.86 | 0.70/0.75 |
| 64 | `cfg_cef8` | 9 | 0.80 | 0.78/0.84 | 0.73/0.77 |
| 65 | `cfg_aa9e` | 11 | 0.88 | 0.91/0.96 | 0.86/0.93 |
| 66 | `cfg_725c` | 2 | 0.86 | 0.88/0.88 | 0.91/0.91 |
| 67 | `cfg_956f` | 3 | 0.90 | 0.89/0.90 | 0.73/0.76 |
| 68 | `cfg_086f` | 1 | n/a | n/a/n/a | n/a/n/a |
| 69 | `cfg_0875` | 3 | 0.91 | 0.89/0.92 | 0.89/0.92 |
| 70 | `cfg_403c` | 8 | 0.88 | 0.88/0.96 | 0.83/0.93 |
| 71 | `cfg_7bc7` | 10 | 0.81 | 0.75/0.80 | 0.68/0.73 |
| 72 | `cfg_5478` | 2 | 0.87 | 0.93/0.93 | 0.89/0.89 |
| 73 | `cfg_097c` | 1 | n/a | n/a/n/a | n/a/n/a |
| 74 | `cfg_fe6a` | 4 | 0.81 | 0.84/0.89 | 0.82/0.87 |
| 75 | `cfg_a669` | 9 | 0.84 | 0.74/0.82 | 0.66/0.75 |
| 76 | `cfg_e803` | 4 | 0.86 | 0.86/0.91 | 0.80/0.83 |
| 77 | `cfg_3fd6` | 6 | 0.85 | 0.81/0.85 | 0.72/0.75 |
| 78 | `cfg_8af8` | 2 | 0.86 | 0.83/0.83 | 0.77/0.77 |
| 79 | `cfg_a1af` | 4 | 0.80 | 0.80/0.86 | 0.78/0.85 |
| 80 | `cfg_a342` | 5 | 0.89 | 0.92/0.94 | 0.91/0.93 |
| 81 | `cfg_6d5c` | 8 | 0.88 | 0.94/0.95 | 0.88/0.90 |
| 82 | `cfg_8cc6` | 6 | 0.80 | 0.90/0.90 | 0.94/0.97 |
| 83 | `cfg_0b81` | 2 | 0.97 | 0.96/0.96 | 0.86/0.86 |
| 84 | `cfg_0b97` | 1 | n/a | n/a/n/a | n/a/n/a |
| 85 | `cfg_4bea` | 12 | 0.86 | 0.87/0.91 | 0.83/0.87 |
| 86 | `cfg_3a81` | 8 | 0.81 | 0.92/0.95 | 0.87/0.91 |
| 87 | `cfg_bbef` | 2 | 0.85 | 0.78/0.78 | 0.68/0.68 |
| 88 | `cfg_0bf6` | 5 | 0.82 | 0.74/0.81 | 0.68/0.79 |
| 89 | `cfg_9c0a` | 4 | 0.83 | 0.81/0.86 | 0.71/0.77 |
| 90 | `cfg_456f` | 8 | 0.84 | 0.82/0.94 | 0.65/0.90 |
| 91 | `cfg_dbdf` | 7 | 0.82 | 0.84/0.86 | 0.70/0.71 |
| 92 | `cfg_0c7e` | 1 | n/a | n/a/n/a | n/a/n/a |
| 93 | `cfg_0cb6` | 4 | 0.89 | 0.83/0.96 | 0.82/0.94 |
| 94 | `cfg_0d08` | 2 | 0.85 | 0.86/0.86 | 0.79/0.79 |
| 95 | `cfg_b765` | 8 | 0.85 | 0.86/0.93 | 0.81/0.93 |
| 96 | `cfg_0e13` | 2 | 0.88 | 0.86/0.86 | 0.75/0.75 |
| 97 | `cfg_0e38` | 2 | 0.92 | 0.91/0.91 | 0.83/0.83 |
| 98 | `cfg_32d9` | 2 | 0.90 | 0.69/0.69 | 0.62/0.62 |
| 99 | `cfg_121f` | 5 | 0.80 | 0.86/0.90 | 0.75/0.85 |
| 100 | `cfg_828e` | 3 | 0.85 | 0.94/0.95 | 0.93/0.94 |
| 101 | `cfg_c149` | 7 | 0.88 | 0.84/0.90 | 0.78/0.84 |
| 102 | `cfg_0fcb` | 1 | n/a | n/a/n/a | n/a/n/a |
| 103 | `cfg_d344` | 10 | 0.84 | 0.81/0.91 | 0.77/0.87 |
| 104 | `cfg_8e75` | 12 | 0.80 | 0.92/0.93 | 0.88/0.91 |
| 105 | `cfg_73a1` | 11 | 0.82 | 0.89/0.93 | 0.85/0.89 |
| 106 | `cfg_ad90` | 7 | 0.83 | 0.80/0.92 | 0.73/0.90 |
| 107 | `cfg_5646` | 3 | 0.87 | 0.91/0.92 | 0.85/0.87 |
| 108 | `cfg_c350` | 6 | 0.88 | 0.89/0.91 | 0.78/0.84 |
| 109 | `cfg_1119` | 5 | 0.80 | 0.68/0.83 | 0.61/0.78 |
| 110 | `cfg_4dba` | 8 | 0.82 | 0.88/0.93 | 0.81/0.89 |
| 111 | `cfg_f2e5` | 20 | 0.88 | 0.91/0.92 | 0.82/0.86 |
| 112 | `cfg_7847` | 2 | 0.91 | 0.92/0.92 | 0.86/0.86 |
| 113 | `cfg_1193` | 2 | 0.81 | 0.83/0.83 | 0.69/0.69 |
| 114 | `cfg_11e4` | 3 | 0.85 | 0.79/0.83 | 0.83/0.84 |
| 115 | `cfg_bbaa` | 9 | 0.84 | 0.83/0.88 | 0.70/0.75 |
| 116 | `cfg_ddc4` | 2 | 0.86 | 0.92/0.92 | 0.84/0.84 |
| 117 | `cfg_b2d7` | 4 | 0.84 | 0.81/0.88 | 0.73/0.84 |
| 118 | `cfg_d55f` | 4 | 0.91 | 0.86/0.90 | 0.83/0.84 |
| 119 | `cfg_2a78` | 7 | 0.82 | 0.78/0.86 | 0.67/0.81 |
| 120 | `cfg_1364` | 6 | 0.81 | 0.83/0.84 | 0.69/0.70 |
| 121 | `cfg_8102` | 16 | 0.85 | 0.85/0.88 | 0.79/0.83 |
| 122 | `cfg_4e95` | 7 | 0.91 | 0.97/0.97 | 0.99/0.99 |
| 123 | `cfg_1426` | 1 | n/a | n/a/n/a | n/a/n/a |
| 124 | `cfg_e782` | 5 | 0.87 | 0.84/0.86 | 0.73/0.75 |
| 125 | `cfg_ad3e` | 7 | 0.85 | 0.93/0.97 | 0.88/0.96 |
| 126 | `cfg_de7e` | 13 | 0.82 | 0.84/0.91 | 0.76/0.87 |
| 127 | `cfg_14c1` | 1 | n/a | n/a/n/a | n/a/n/a |
| 128 | `cfg_d374` | 3 | 0.84 | 0.86/0.91 | 0.78/0.88 |
| 129 | `cfg_bc46` | 2 | 0.94 | 0.96/0.96 | 0.94/0.94 |
| 130 | `cfg_8d9f` | 8 | 0.85 | 0.80/0.90 | 0.76/0.89 |
| 131 | `cfg_15c2` | 2 | 0.90 | 0.90/0.90 | 0.94/0.94 |
| 132 | `cfg_bfa3` | 13 | 0.85 | 0.87/0.95 | 0.81/0.91 |
| 133 | `cfg_c45b` | 4 | 0.84 | 0.88/0.93 | 0.83/0.86 |
| 134 | `cfg_c3b5` | 6 | 0.87 | 0.66/0.73 | 0.54/0.66 |
| 135 | `cfg_174a` | 4 | 0.81 | 0.70/0.81 | 0.70/0.76 |
| 136 | `cfg_20d6` | 2 | 0.88 | 0.94/0.94 | 0.84/0.84 |
| 137 | `cfg_2206` | 16 | 0.81 | 0.75/0.90 | 0.66/0.86 |
| 138 | `cfg_1766` | 1 | n/a | n/a/n/a | n/a/n/a |
| 139 | `cfg_780c` | 4 | 0.82 | 0.76/0.77 | 0.60/0.64 |
| 140 | `cfg_b07f` | 12 | 0.83 | 0.82/0.90 | 0.72/0.79 |
| 141 | `cfg_7014` | 5 | 0.85 | 0.83/0.86 | 0.76/0.80 |
| 142 | `cfg_4083` | 8 | 0.83 | 0.82/0.90 | 0.73/0.81 |
| 143 | `cfg_2ba8` | 2 | 0.85 | 0.92/0.92 | 0.92/0.92 |
| 144 | `cfg_1807` | 2 | 0.84 | 0.87/0.87 | 0.72/0.72 |
| 145 | `cfg_850b` | 8 | 0.83 | 0.81/0.84 | 0.74/0.81 |
| 146 | `cfg_184d` | 6 | 0.84 | 0.91/0.94 | 0.93/0.94 |
| 147 | `cfg_f132` | 3 | 0.87 | 0.91/0.94 | 0.79/0.86 |
| 148 | `cfg_5bad` | 11 | 0.81 | 0.85/0.91 | 0.79/0.87 |
| 149 | `cfg_b7fa` | 3 | 0.94 | 0.93/0.95 | 0.87/0.91 |
| 150 | `cfg_2d65` | 10 | 0.82 | 0.90/0.93 | 0.81/0.89 |
| 151 | `cfg_62f0` | 2 | 0.83 | 0.78/0.78 | 0.70/0.70 |
| 152 | `cfg_8fc3` | 4 | 0.82 | 0.92/0.93 | 0.94/0.96 |
| 153 | `cfg_9ccb` | 2 | 0.94 | 0.93/0.93 | 0.89/0.89 |
| 154 | `cfg_1953` | 10 | 0.85 | 0.60/0.68 | 0.50/0.59 |
| 155 | `cfg_19c0` | 2 | 0.86 | 0.80/0.80 | 0.75/0.75 |
| 156 | `cfg_69ad` | 4 | 0.84 | 0.81/0.86 | 0.77/0.83 |
| 157 | `cfg_dfa7` | 2 | 0.84 | 0.89/0.89 | 0.80/0.80 |
| 158 | `cfg_c631` | 11 | 0.83 | 0.77/0.86 | 0.71/0.92 |
| 159 | `cfg_a8e4` | 6 | 0.82 | 0.84/0.94 | 0.75/0.93 |
| 160 | `cfg_d31a` | 4 | 0.82 | 0.85/0.90 | 0.71/0.78 |
| 161 | `cfg_1ab0` | 5 | 0.91 | 0.86/0.91 | 0.79/0.83 |
| 162 | `cfg_1b3b` | 1 | n/a | n/a/n/a | n/a/n/a |
| 163 | `cfg_2e08` | 3 | 0.81 | 0.85/0.91 | 0.96/0.96 |
| 164 | `cfg_8d7f` | 2 | 0.88 | 0.91/0.91 | 0.87/0.87 |
| 165 | `cfg_5c57` | 3 | 0.87 | 0.94/0.95 | 0.92/0.94 |
| 166 | `cfg_1cab` | 1 | n/a | n/a/n/a | n/a/n/a |
| 167 | `cfg_295e` | 5 | 0.90 | 0.95/0.97 | 0.94/0.98 |
| 168 | `cfg_ecb9` | 11 | 0.80 | 0.86/0.95 | 0.81/0.92 |
| 169 | `cfg_6f53` | 4 | 0.85 | 0.86/0.93 | 0.80/0.91 |
| 170 | `cfg_c3ad` | 2 | 0.96 | 0.94/0.94 | 0.93/0.93 |
| 171 | `cfg_bba2` | 2 | 0.95 | 0.94/0.94 | 0.81/0.81 |
| 172 | `cfg_feee` | 9 | 0.82 | 0.80/0.86 | 0.71/0.77 |
| 173 | `cfg_2e94` | 9 | 0.87 | 0.82/0.93 | 0.79/0.90 |
| 174 | `cfg_c21f` | 2 | 0.86 | 0.84/0.84 | 0.79/0.79 |
| 175 | `cfg_8565` | 4 | 0.91 | 0.96/0.97 | 0.98/0.98 |
| 176 | `cfg_6860` | 4 | 0.88 | 0.85/0.86 | 0.89/0.97 |
| 177 | `cfg_f34e` | 3 | 0.89 | 0.95/0.96 | 0.95/0.95 |
| 178 | `cfg_2382` | 4 | 0.82 | 0.90/0.97 | 0.92/0.98 |
| 179 | `cfg_23cf` | 2 | 0.96 | 0.95/0.95 | 0.92/0.92 |
| 180 | `cfg_23df` | 2 | 0.84 | 0.74/0.74 | 0.56/0.56 |
| 181 | `cfg_8942` | 3 | 0.87 | 0.78/0.82 | 0.70/0.71 |
| 182 | `cfg_34d4` | 9 | 0.81 | 0.82/0.86 | 0.66/0.76 |
| 183 | `cfg_a0ff` | 5 | 0.84 | 0.82/0.87 | 0.76/0.79 |
| 184 | `cfg_a377` | 6 | 0.90 | 0.86/0.91 | 0.71/0.82 |
| 185 | `cfg_f809` | 12 | 0.82 | 0.91/0.93 | 0.85/0.88 |
| 186 | `cfg_24d4` | 3 | 0.88 | 0.88/0.89 | 0.83/0.85 |
| 187 | `cfg_24d9` | 4 | 0.87 | 0.93/0.94 | 0.92/0.92 |
| 188 | `cfg_a3d5` | 5 | 0.87 | 0.76/0.89 | 0.70/0.87 |
| 189 | `cfg_25d1` | 1 | n/a | n/a/n/a | n/a/n/a |
| 190 | `cfg_9ccd` | 4 | 0.88 | 0.89/0.90 | 0.92/0.97 |
| 191 | `cfg_26e8` | 2 | 0.83 | 0.84/0.84 | 0.76/0.76 |
| 192 | `cfg_2720` | 2 | 0.89 | 0.92/0.92 | 0.84/0.84 |
| 193 | `cfg_2720` | 2 | 0.83 | 0.78/0.78 | 0.65/0.65 |
| 194 | `cfg_547f` | 6 | 0.82 | 0.80/0.87 | 0.69/0.77 |
| 195 | `cfg_6db8` | 6 | 0.84 | 0.91/0.95 | 0.90/0.91 |
| 196 | `cfg_6d7b` | 3 | 0.88 | 0.91/0.94 | 0.86/0.88 |
| 197 | `cfg_93fc` | 3 | 0.85 | 0.87/0.89 | 0.84/0.85 |
| 198 | `cfg_27d5` | 1 | n/a | n/a/n/a | n/a/n/a |
| 199 | `cfg_2845` | 2 | 0.93 | 0.91/0.91 | 0.88/0.88 |
| 200 | `cfg_53bb` | 5 | 0.83 | 0.82/0.88 | 0.72/0.80 |
| 201 | `cfg_9313` | 3 | 0.91 | 0.86/0.87 | 0.76/0.80 |
| 202 | `cfg_298a` | 2 | 0.88 | 0.93/0.93 | 0.94/0.94 |
| 203 | `cfg_2ae4` | 5 | 0.87 | 0.90/0.95 | 0.89/0.94 |
| 204 | `cfg_2ae7` | 4 | 0.84 | 0.90/0.91 | 0.81/0.81 |
| 205 | `cfg_e711` | 3 | 0.86 | 0.74/0.83 | 0.58/0.70 |
| 206 | `cfg_a71b` | 5 | 0.83 | 0.89/0.92 | 0.91/0.92 |
| 207 | `cfg_2bac` | 10 | 0.80 | 0.63/0.68 | 0.53/0.58 |
| 208 | `cfg_fc95` | 4 | 0.86 | 0.91/0.94 | 0.93/1.00 |
| 209 | `cfg_2be4` | 1 | n/a | n/a/n/a | n/a/n/a |
| 210 | `cfg_61ad` | 7 | 0.83 | 0.90/0.91 | 0.81/0.84 |
| 211 | `cfg_aa92` | 2 | 0.93 | 0.96/0.96 | 0.82/0.82 |
| 212 | `cfg_3374` | 26 | 0.84 | 0.89/0.95 | 0.86/0.96 |
| 213 | `cfg_adcf` | 3 | 0.86 | 0.89/0.91 | 0.88/0.88 |
| 214 | `cfg_2e8a` | 2 | 0.97 | 0.97/0.97 | 0.97/0.97 |
| 215 | `cfg_3848` | 2 | 0.87 | 0.87/0.87 | 0.83/0.83 |
| 216 | `cfg_2ea5` | 2 | 0.86 | 0.86/0.86 | 0.83/0.83 |
| 217 | `cfg_2eef` | 2 | 0.84 | 0.77/0.77 | 0.76/0.76 |
| 218 | `cfg_2f24` | 2 | 0.91 | 0.97/0.97 | 0.96/0.96 |
| 219 | `cfg_5d66` | 4 | 0.80 | 0.85/0.89 | 0.90/0.92 |
| 220 | `cfg_2f51` | 2 | 0.92 | 0.92/0.92 | 0.92/0.92 |
| 221 | `cfg_3ee8` | 4 | 0.80 | 0.86/0.93 | 0.67/0.89 |
| 222 | `cfg_3f8a` | 12 | 0.88 | 0.92/0.96 | 0.89/0.92 |
| 223 | `cfg_7c0f` | 3 | 0.83 | 0.89/0.93 | 0.76/0.85 |
| 224 | `cfg_2ff5` | 2 | 0.93 | 0.94/0.94 | 0.85/0.85 |
| 225 | `cfg_79bf` | 3 | 0.85 | 0.73/0.77 | 0.61/0.64 |
| 226 | `cfg_30a8` | 2 | 0.85 | 0.82/0.82 | 0.73/0.73 |
| 227 | `cfg_30f7` | 1 | n/a | n/a/n/a | n/a/n/a |
| 228 | `cfg_7b1c` | 5 | 0.82 | 0.74/0.76 | 0.70/0.70 |
| 229 | `cfg_3175` | 2 | 0.92 | 0.95/0.95 | 0.87/0.87 |
| 230 | `cfg_f417` | 3 | 0.87 | 0.90/0.93 | 0.93/0.95 |
| 231 | `cfg_3201` | 4 | 0.83 | 0.85/0.86 | 0.69/0.75 |
| 232 | `cfg_8c1c` | 7 | 0.89 | 0.91/0.97 | 0.80/0.94 |
| 233 | `cfg_32c8` | 5 | 0.81 | 0.86/0.91 | 0.73/0.85 |
| 234 | `cfg_6c62` | 6 | 0.85 | 0.83/0.88 | 0.77/0.84 |
| 235 | `cfg_3433` | 2 | 0.90 | 0.85/0.85 | 0.82/0.82 |
| 236 | `cfg_5484` | 7 | 0.85 | 0.84/0.89 | 0.71/0.79 |
| 237 | `cfg_ae7c` | 8 | 0.80 | 0.85/0.90 | 0.91/0.97 |
| 238 | `cfg_e484` | 4 | 0.86 | 0.81/0.91 | 0.66/0.87 |
| 239 | `cfg_3f39` | 4 | 0.82 | 0.77/0.82 | 0.68/0.71 |
| 240 | `cfg_9b33` | 13 | 0.82 | 0.76/0.86 | 0.76/0.85 |
| 241 | `cfg_361e` | 2 | 0.91 | 0.91/0.91 | 0.82/0.82 |
| 242 | `cfg_cd4f` | 8 | 0.90 | 0.89/0.94 | 0.85/0.91 |
| 243 | `cfg_e261` | 3 | 0.93 | 0.95/0.96 | 0.94/0.95 |
| 244 | `cfg_de85` | 4 | 0.90 | 0.92/0.92 | 0.89/0.89 |
| 245 | `cfg_40bd` | 2 | 0.86 | 0.86/0.86 | 0.77/0.77 |
| 246 | `cfg_63d6` | 4 | 0.83 | 0.84/0.92 | 0.97/1.00 |
| 247 | `cfg_3826` | 1 | n/a | n/a/n/a | n/a/n/a |
| 248 | `cfg_68a8` | 6 | 0.80 | 0.78/0.91 | 0.69/0.90 |
| 249 | `cfg_3908` | 5 | 0.80 | 0.74/0.82 | 0.70/0.82 |
| 250 | `cfg_910f` | 5 | 0.86 | 0.89/0.91 | 0.88/0.91 |
| 251 | `cfg_acf1` | 5 | 0.81 | 0.90/0.95 | 0.82/0.91 |
| 252 | `cfg_3bc0` | 2 | 0.82 | 0.82/0.82 | 0.74/0.74 |
| 253 | `cfg_8e00` | 2 | 0.91 | 0.95/0.95 | 0.93/0.93 |
| 254 | `cfg_7ebb` | 2 | 0.85 | 0.84/0.84 | 0.65/0.65 |
| 255 | `cfg_d824` | 4 | 0.84 | 0.82/0.85 | 0.70/0.76 |
| 256 | `cfg_3c74` | 4 | 0.84 | 0.80/0.81 | 0.83/0.84 |
| 257 | `cfg_3cb9` | 2 | 0.89 | 0.95/0.95 | 0.92/0.92 |
| 258 | `cfg_6080` | 4 | 0.81 | 0.85/0.88 | 0.95/0.97 |
| 259 | `cfg_3de8` | 2 | 0.92 | 0.93/0.93 | 0.79/0.79 |
| 260 | `cfg_3e36` | 1 | n/a | n/a/n/a | n/a/n/a |
| 261 | `cfg_3e63` | 2 | 0.87 | 0.86/0.86 | 0.76/0.76 |
| 262 | `cfg_3ef6` | 4 | 0.90 | 0.91/0.97 | 0.90/0.96 |
| 263 | `cfg_db83` | 3 | 0.86 | 0.85/0.86 | 0.74/0.77 |
| 264 | `cfg_3ff5` | 2 | 0.90 | 0.97/0.97 | 0.95/0.95 |
| 265 | `cfg_4051` | 1 | n/a | n/a/n/a | n/a/n/a |
| 266 | `cfg_4088` | 1 | n/a | n/a/n/a | n/a/n/a |
| 267 | `cfg_409c` | 2 | 0.88 | 0.94/0.94 | 0.85/0.85 |
| 268 | `cfg_a84c` | 3 | 0.89 | 0.88/0.90 | 0.78/0.82 |
| 269 | `cfg_42c4` | 1 | n/a | n/a/n/a | n/a/n/a |
| 270 | `cfg_4364` | 1 | n/a | n/a/n/a | n/a/n/a |
| 271 | `cfg_4455` | 1 | n/a | n/a/n/a | n/a/n/a |
| 272 | `cfg_defb` | 3 | 0.91 | 0.95/0.97 | 0.92/0.93 |
| 273 | `cfg_fc81` | 5 | 0.86 | 0.94/0.96 | 0.91/0.95 |
| 274 | `cfg_45aa` | 3 | 0.87 | 0.86/0.86 | 0.73/0.75 |
| 275 | `cfg_45da` | 2 | 0.84 | 0.87/0.87 | 0.83/0.83 |
| 276 | `cfg_fa9c` | 2 | 0.92 | 0.95/0.95 | 0.95/0.95 |
| 277 | `cfg_468e` | 1 | n/a | n/a/n/a | n/a/n/a |
| 278 | `cfg_698f` | 3 | 0.82 | 0.74/0.81 | 0.69/0.77 |
| 279 | `cfg_46d8` | 1 | n/a | n/a/n/a | n/a/n/a |
| 280 | `cfg_4847` | 2 | 0.89 | 0.84/0.84 | 0.71/0.71 |
| 281 | `cfg_e03a` | 5 | 0.82 | 0.85/0.90 | 0.83/0.86 |
| 282 | `cfg_ba7e` | 2 | 0.88 | 0.79/0.79 | 0.82/0.82 |
| 283 | `cfg_a6ce` | 6 | 0.85 | 0.79/0.87 | 0.60/0.76 |
| 284 | `cfg_4998` | 3 | 0.85 | 0.84/0.84 | 0.76/0.77 |
| 285 | `cfg_49e2` | 2 | 0.92 | 0.94/0.94 | 0.87/0.87 |
| 286 | `cfg_4a11` | 9 | 0.81 | 0.73/0.83 | 0.61/0.65 |
| 287 | `cfg_4a65` | 1 | n/a | n/a/n/a | n/a/n/a |
| 288 | `cfg_4af9` | 4 | 0.81 | 0.79/0.80 | 0.73/0.76 |
| 289 | `cfg_e1a8` | 3 | 0.91 | 0.90/0.91 | 0.79/0.79 |
| 290 | `cfg_4bcd` | 1 | n/a | n/a/n/a | n/a/n/a |
| 291 | `cfg_4c7a` | 2 | 0.85 | 0.79/0.79 | 0.79/0.79 |
| 292 | `cfg_9f45` | 4 | 0.83 | 0.89/0.94 | 0.83/0.90 |
| 293 | `cfg_bc90` | 2 | 0.94 | 0.95/0.95 | 0.86/0.86 |
| 294 | `cfg_f182` | 2 | 0.91 | 0.88/0.88 | 0.85/0.85 |
| 295 | `cfg_9ba2` | 4 | 0.83 | 0.72/0.76 | 0.63/0.72 |
| 296 | `cfg_4e0a` | 1 | n/a | n/a/n/a | n/a/n/a |
| 297 | `cfg_5e51` | 4 | 0.85 | 0.76/0.77 | 0.80/0.81 |
| 298 | `cfg_bc67` | 3 | 0.90 | 0.95/0.95 | 0.90/0.90 |
| 299 | `cfg_a4b4` | 2 | 0.91 | 0.89/0.89 | 0.82/0.82 |
| 300 | `cfg_c7ce` | 4 | 0.83 | 0.83/0.84 | 0.78/0.84 |
| 301 | `cfg_e0f6` | 3 | 0.85 | 0.84/0.85 | 0.75/0.81 |
| 302 | `cfg_c49e` | 5 | 0.80 | 0.84/0.88 | 0.72/0.80 |
| 303 | `cfg_a440` | 3 | 0.93 | 0.94/0.95 | 0.92/0.94 |
| 304 | `cfg_50f5` | 2 | 0.88 | 0.85/0.85 | 0.77/0.77 |
| 305 | `cfg_64c5` | 4 | 0.93 | 0.97/0.98 | 0.98/0.98 |
| 306 | `cfg_5174` | 1 | n/a | n/a/n/a | n/a/n/a |
| 307 | `cfg_c7f2` | 4 | 0.87 | 0.91/0.94 | 0.90/0.92 |
| 308 | `cfg_e380` | 2 | 0.87 | 0.75/0.75 | 0.58/0.58 |
| 309 | `cfg_5306` | 2 | 0.87 | 0.83/0.83 | 0.76/0.76 |
| 310 | `cfg_543f` | 2 | 0.87 | 0.87/0.87 | 0.86/0.86 |
| 311 | `cfg_54cd` | 2 | 0.88 | 0.93/0.93 | 0.91/0.91 |
| 312 | `cfg_780c` | 2 | 0.93 | 0.89/0.89 | 0.87/0.87 |
| 313 | `cfg_a928` | 3 | 0.88 | 0.89/0.93 | 0.81/0.88 |
| 314 | `cfg_5604` | 2 | 0.94 | 0.93/0.93 | 0.92/0.92 |
| 315 | `cfg_563f` | 2 | 0.86 | 0.73/0.73 | 0.55/0.55 |
| 316 | `cfg_5667` | 2 | 0.93 | 0.97/0.97 | 0.93/0.93 |
| 317 | `cfg_c08f` | 2 | 0.91 | 0.90/0.90 | 0.80/0.80 |
| 318 | `cfg_56c8` | 2 | 0.87 | 0.79/0.79 | 0.73/0.73 |
| 319 | `cfg_56f3` | 1 | n/a | n/a/n/a | n/a/n/a |
| 320 | `cfg_ccf8` | 3 | 0.89 | 0.92/0.92 | 0.81/0.86 |
| 321 | `cfg_5829` | 2 | 0.85 | 0.92/0.92 | 0.89/0.89 |
| 322 | `cfg_b878` | 8 | 0.81 | 0.79/0.86 | 0.79/0.83 |
| 323 | `cfg_5981` | 2 | 0.92 | 0.89/0.89 | 0.78/0.78 |
| 324 | `cfg_5a74` | 1 | n/a | n/a/n/a | n/a/n/a |
| 325 | `cfg_5b6a` | 5 | 0.80 | 0.74/0.80 | 0.70/0.76 |
| 326 | `cfg_5ba8` | 7 | 0.83 | 0.79/0.86 | 0.74/0.85 |
| 327 | `cfg_5c5c` | 3 | 0.82 | 0.81/0.85 | 0.77/0.77 |
| 328 | `cfg_5cac` | 2 | 0.82 | 0.80/0.80 | 0.78/0.78 |
| 329 | `cfg_9a95` | 3 | 0.83 | 0.89/0.91 | 0.84/0.88 |
| 330 | `cfg_e2c3` | 4 | 0.88 | 0.85/0.88 | 0.80/0.85 |
| 331 | `cfg_5e8e` | 2 | 0.82 | 0.85/0.85 | 0.91/0.91 |
| 332 | `cfg_5f77` | 3 | 0.88 | 0.93/0.94 | 0.87/0.92 |
| 333 | `cfg_5fd2` | 2 | 0.90 | 0.91/0.91 | 0.77/0.77 |
| 334 | `cfg_600c` | 2 | 0.94 | 0.93/0.93 | 0.85/0.85 |
| 335 | `cfg_6127` | 2 | 0.93 | 0.97/0.97 | 0.97/0.97 |
| 336 | `cfg_ffb0` | 4 | 0.80 | 0.82/0.87 | 0.77/0.79 |
| 337 | `cfg_6274` | 1 | n/a | n/a/n/a | n/a/n/a |
| 338 | `cfg_8f75` | 5 | 0.86 | 0.81/0.88 | 0.67/0.78 |
| 339 | `cfg_9fbb` | 4 | 0.89 | 0.84/0.85 | 0.73/0.79 |
| 340 | `cfg_6410` | 1 | n/a | n/a/n/a | n/a/n/a |
| 341 | `cfg_c366` | 4 | 0.86 | 0.71/0.80 | 0.63/0.70 |
| 342 | `cfg_66fc` | 6 | 0.86 | 0.87/0.91 | 0.86/0.95 |
| 343 | `cfg_673a` | 1 | n/a | n/a/n/a | n/a/n/a |
| 344 | `cfg_678c` | 6 | 0.83 | 0.86/0.93 | 0.73/0.89 |
| 345 | `cfg_f996` | 2 | 0.92 | 0.93/0.93 | 0.93/0.93 |
| 346 | `cfg_6861` | 2 | 0.89 | 0.90/0.90 | 0.80/0.80 |
| 347 | `cfg_689a` | 2 | 0.90 | 0.86/0.86 | 0.80/0.80 |
| 348 | `cfg_6af7` | 1 | n/a | n/a/n/a | n/a/n/a |
| 349 | `cfg_91a2` | 2 | 0.93 | 0.96/0.96 | 0.89/0.89 |
| 350 | `cfg_6bbc` | 2 | 0.88 | 0.83/0.83 | 0.80/0.80 |
| 351 | `cfg_e211` | 2 | 0.90 | 0.88/0.88 | 0.76/0.76 |
| 352 | `cfg_6fab` | 2 | 0.86 | 0.69/0.69 | 0.69/0.69 |
| 353 | `cfg_bfe1` | 4 | 0.80 | 0.71/0.77 | 0.69/0.78 |
| 354 | `cfg_6fd1` | 1 | n/a | n/a/n/a | n/a/n/a |
| 355 | `cfg_6ff9` | 5 | 0.86 | 0.89/0.94 | 0.81/0.88 |
| 356 | `cfg_708a` | 2 | 0.83 | 0.88/0.88 | 0.92/0.92 |
| 357 | `cfg_7278` | 2 | 0.88 | 0.90/0.90 | 0.81/0.81 |
| 358 | `cfg_7304` | 1 | n/a | n/a/n/a | n/a/n/a |
| 359 | `cfg_8b8b` | 2 | 0.85 | 0.82/0.82 | 0.82/0.82 |
| 360 | `cfg_7474` | 2 | 0.98 | 0.99/0.99 | 0.94/0.94 |
| 361 | `cfg_ba82` | 4 | 0.87 | 0.88/0.89 | 0.82/0.84 |
| 362 | `cfg_dd30` | 2 | 0.92 | 0.96/0.96 | 0.94/0.94 |
| 363 | `cfg_767b` | 1 | n/a | n/a/n/a | n/a/n/a |
| 364 | `cfg_7c38` | 2 | 0.89 | 0.85/0.85 | 0.77/0.77 |
| 365 | `cfg_7837` | 2 | 0.90 | 0.90/0.90 | 0.84/0.84 |
| 366 | `cfg_885e` | 6 | 0.80 | 0.85/0.90 | 0.76/0.80 |
| 367 | `cfg_79da` | 2 | 0.93 | 0.93/0.93 | 0.78/0.78 |
| 368 | `cfg_7a55` | 3 | 0.84 | 0.84/0.89 | 0.77/0.84 |
| 369 | `cfg_7c25` | 2 | 0.93 | 0.87/0.87 | 0.97/0.97 |
| 370 | `cfg_7cb6` | 1 | n/a | n/a/n/a | n/a/n/a |
| 371 | `cfg_7d9d` | 2 | 0.83 | 0.77/0.77 | 0.66/0.66 |
| 372 | `cfg_7f92` | 4 | 0.91 | 0.93/0.96 | 0.85/0.89 |
| 373 | `cfg_fd78` | 2 | 0.92 | 0.92/0.92 | 0.83/0.83 |
| 374 | `cfg_822d` | 5 | 0.87 | 0.88/0.92 | 0.77/0.88 |
| 375 | `cfg_8399` | 2 | 0.86 | 0.78/0.78 | 0.67/0.67 |
| 376 | `cfg_a434` | 7 | 0.84 | 0.92/0.94 | 0.87/0.89 |
| 377 | `cfg_849a` | 1 | n/a | n/a/n/a | n/a/n/a |
| 378 | `cfg_86ae` | 1 | n/a | n/a/n/a | n/a/n/a |
| 379 | `cfg_87cd` | 2 | 0.89 | 0.80/0.80 | 0.68/0.68 |
| 380 | `cfg_8824` | 1 | n/a | n/a/n/a | n/a/n/a |
| 381 | `cfg_ec39` | 5 | 0.80 | 0.82/0.85 | 0.80/0.82 |
| 382 | `cfg_b750` | 3 | 0.86 | 0.85/0.86 | 0.74/0.76 |
| 383 | `cfg_90e0` | 4 | 0.87 | 0.90/0.92 | 0.80/0.82 |
| 384 | `cfg_8ad3` | 1 | n/a | n/a/n/a | n/a/n/a |
| 385 | `cfg_8b28` | 2 | 0.89 | 0.90/0.90 | 0.81/0.81 |
| 386 | `cfg_8b2d` | 1 | n/a | n/a/n/a | n/a/n/a |
| 387 | `cfg_8b6c` | 2 | 0.86 | 0.80/0.80 | 0.74/0.74 |
| 388 | `cfg_8c1d` | 1 | n/a | n/a/n/a | n/a/n/a |
| 389 | `cfg_8f99` | 1 | n/a | n/a/n/a | n/a/n/a |
| 390 | `cfg_944c` | 1 | n/a | n/a/n/a | n/a/n/a |
| 391 | `cfg_9742` | 2 | 0.95 | 0.96/0.96 | 0.89/0.89 |
| 392 | `cfg_bbc6` | 3 | 0.85 | 0.96/0.96 | 1.00/1.00 |
| 393 | `cfg_9d66` | 2 | 0.96 | 0.98/0.98 | 0.93/0.93 |
| 394 | `cfg_dcf7` | 2 | 0.87 | 0.91/0.91 | 0.83/0.83 |
| 395 | `cfg_a152` | 1 | n/a | n/a/n/a | n/a/n/a |
| 396 | `cfg_d947` | 2 | 0.96 | 0.98/0.98 | 0.96/0.96 |
| 397 | `cfg_d984` | 4 | 0.84 | 0.87/0.89 | 0.82/0.84 |
| 398 | `cfg_a45d` | 1 | n/a | n/a/n/a | n/a/n/a |
| 399 | `cfg_a6c5` | 2 | 0.81 | 0.82/0.82 | 0.69/0.69 |
| 400 | `cfg_f1db` | 3 | 0.84 | 0.88/0.91 | 0.80/0.83 |
| 401 | `cfg_a8a7` | 1 | n/a | n/a/n/a | n/a/n/a |
| 402 | `cfg_a916` | 1 | n/a | n/a/n/a | n/a/n/a |
| 403 | `cfg_b12d` | 1 | n/a | n/a/n/a | n/a/n/a |
| 404 | `cfg_e460` | 4 | 0.81 | 0.89/0.90 | 0.81/0.82 |
| 405 | `cfg_b2c3` | 1 | n/a | n/a/n/a | n/a/n/a |
| 406 | `cfg_b57d` | 1 | n/a | n/a/n/a | n/a/n/a |
| 407 | `cfg_b852` | 1 | n/a | n/a/n/a | n/a/n/a |
| 408 | `cfg_ba1f` | 1 | n/a | n/a/n/a | n/a/n/a |
| 409 | `cfg_bb1d` | 1 | n/a | n/a/n/a | n/a/n/a |
| 410 | `cfg_d4f3` | 4 | 0.89 | 0.92/0.92 | 0.84/0.87 |
| 411 | `cfg_f870` | 4 | 0.84 | 0.77/0.83 | 0.74/0.84 |
| 412 | `cfg_bffb` | 1 | n/a | n/a/n/a | n/a/n/a |
| 413 | `cfg_c33c` | 2 | 0.88 | 0.86/0.86 | 0.80/0.80 |
| 414 | `cfg_c4d5` | 2 | 0.94 | 0.95/0.95 | 0.89/0.89 |
| 415 | `cfg_c516` | 2 | 0.91 | 0.92/0.92 | 0.95/0.95 |
| 416 | `cfg_c785` | 1 | n/a | n/a/n/a | n/a/n/a |
| 417 | `cfg_c85d` | 1 | n/a | n/a/n/a | n/a/n/a |
| 418 | `cfg_c925` | 2 | 0.93 | 0.89/0.89 | 0.80/0.80 |
| 419 | `cfg_f1a7` | 2 | 0.91 | 0.96/0.96 | 0.88/0.88 |
| 420 | `cfg_c9ec` | 1 | n/a | n/a/n/a | n/a/n/a |
| 421 | `cfg_ccc9` | 1 | n/a | n/a/n/a | n/a/n/a |
| 422 | `cfg_cd2a` | 1 | n/a | n/a/n/a | n/a/n/a |
| 423 | `cfg_df55` | 3 | 0.89 | 0.84/0.88 | 0.67/0.75 |
| 424 | `cfg_d5de` | 2 | 0.85 | 0.88/0.88 | 0.79/0.79 |
| 425 | `cfg_cfea` | 2 | 0.87 | 0.90/0.90 | 0.96/0.96 |
| 426 | `cfg_d1d6` | 3 | 0.81 | 0.84/0.86 | 0.75/0.84 |
| 427 | `cfg_d24f` | 1 | n/a | n/a/n/a | n/a/n/a |
| 428 | `cfg_d294` | 1 | n/a | n/a/n/a | n/a/n/a |
| 429 | `cfg_d34f` | 1 | n/a | n/a/n/a | n/a/n/a |
| 430 | `cfg_d34f` | 1 | n/a | n/a/n/a | n/a/n/a |
| 431 | `cfg_d3c3` | 2 | 0.87 | 0.87/0.87 | 0.76/0.76 |
| 432 | `cfg_d4e4` | 1 | n/a | n/a/n/a | n/a/n/a |
| 433 | `cfg_d4e9` | 2 | 0.90 | 0.85/0.85 | 0.84/0.84 |
| 434 | `cfg_d5b3` | 2 | 0.93 | 0.91/0.91 | 0.88/0.88 |
| 435 | `cfg_dc80` | 1 | n/a | n/a/n/a | n/a/n/a |
| 436 | `cfg_dcb4` | 1 | n/a | n/a/n/a | n/a/n/a |
| 437 | `cfg_df29` | 1 | n/a | n/a/n/a | n/a/n/a |
| 438 | `cfg_df5b` | 1 | n/a | n/a/n/a | n/a/n/a |
| 439 | `cfg_e089` | 1 | n/a | n/a/n/a | n/a/n/a |
| 440 | `cfg_e1c4` | 1 | n/a | n/a/n/a | n/a/n/a |
| 441 | `cfg_e31b` | 1 | n/a | n/a/n/a | n/a/n/a |
| 442 | `cfg_e7b5` | 1 | n/a | n/a/n/a | n/a/n/a |
| 443 | `cfg_e88b` | 2 | 0.94 | 0.92/0.92 | 0.87/0.87 |
| 444 | `cfg_eab4` | 1 | n/a | n/a/n/a | n/a/n/a |
| 445 | `cfg_ec9a` | 1 | n/a | n/a/n/a | n/a/n/a |
| 446 | `cfg_edc4` | 1 | n/a | n/a/n/a | n/a/n/a |
| 447 | `cfg_f2e0` | 3 | 0.81 | 0.87/0.92 | 0.71/0.81 |
| 448 | `cfg_f8ba` | 1 | n/a | n/a/n/a | n/a/n/a |
| 449 | `cfg_fec8` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 6.906e-04 over 5184 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 531.0, participation ratio 7.5, 95%-variance components 180 (rank bound T = 1259); raw grid 5184; raw + known prior 420144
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

- MAs (EMA alpha 2/(n+1) seeded with the first close, or SMA) of closes run over the RTH bar series across sessions; regime_k = sign(fast_k - slow_k); a run is a stretch of bars with one regime and is armed only if it began with a real cross (the bar before had both MAs defined).
- Entry decision at bar k's close while flat: first bar of an armed run whose side the direction allows, ADX(14)[k] >= threshold if on; session mode also skips bars within 30 minutes of the session's last close except the last bar itself (which fills at the next session open). Fills at the NEXT bar's open with market slippage.
- Exits: cross back (first bar j >= entry with a different regime) exits at bar j+1's open; optional stop = entry open -/+ k x ATR(14)[e-1], live intrabar, fills at the worse of open and stop; session mode closes at the session's last bar close and re-enters next session if the run is still armed. A stop-out disarms the run. With direction = both, a cross back reverses at the same open.
- Overnight mode holds across sessions and is marked to market at each session close; stops can only trigger on RTH bars, so an overnight gap through the stop fills at the next open.
- Long and short: P&L = side x (exit fill - entry fill) x quantity - commissions; sizing is the mean-reversion funnel's (as many whole contracts as equity covers at full contract value, unlevered, compounding).
- Development backtests run on data physically truncated at the development end; the final trade is closed at the last development bar and flagged forced (not counted as completed).
- Sharpe: daily session-close mark-to-market returns over every trading day (flat days = 0), sqrt(252) annualization, rf = 0, idle cash earns 0.
- Look-ahead truncation test: 40 sampled configs x 3 cut points, failures: 0

## Futures data and execution

- Data: Databento GLBX.MDP3 ohlcv-1m continuous front month by volume (<ROOT>.v.0), built by scripts/build_futures_data.py.
- Rolls: difference back-adjusted at each instrument change (Databento rolls at 00:00 UTC; the 1-minute step there is taken as the roll spread). Point moves are preserved; pre-roll price levels are not real traded prices.
- Session: each root's day session only (src/data/futures.py SESSIONS: NYSE 09:30-16:00 NY for equity indexes, 09:00-14:30 NY for crude, 08:20-13:30 NY for gold, 08:20-15:00 NY for FX; sessions under 5% of normal volume are skipped), on NYSE trading days; overnight Globex bars are not traded or used in indicators.
- Sizing: whole contracts, as many as equity covers at full contract value (unadjusted price x multiplier) -- unlevered, compounding. Quantities in the trade log are contracts x multiplier.
- Costs: slippage in ticks per side (stops too) plus commission per contract per side, from the execution YAML; cost stress scales both.
- Rolls happen outside the day session (Databento rolls at 00:00 UTC). Session-mode trades never straddle a roll; overnight-mode trades can, and earn the back-adjusted (continuous) move with no extra roll cost charged. MAs that reach back across a roll use back-adjusted prices.

## Unresolved assumptions

- Drawdown limit -30% is reused from the SPY funnels; it was not separately approved for unlevered futures sizing.
- Drawdown is measured on daily session-close mark-to-market; intraday drawdown is deeper.
- rf = 0 and idle cash earns 0. Unlevered futures sit mostly in cash (T-bill interest in reality), so returns vs. a real account are understated in high-rate years while Sharpe vs. cash is unaffected by that choice.
- Variable cost stress scales per-contract commission and slippage ticks together.
- Trades are attributed to the year/window of their entry session; a position open at the development end is force-closed and excluded from completed-trade counts.
- Whole-contract granularity: at ~$1M equity the position is a handful of ES contracts, so position size steps with price; results are sensitive to starting equity at small sizes.
- All lengths (MAs, ATR(14), ADX(14)) count bars of the config's timeframe and run across sessions over RTH bars only; the overnight gap enters the first bars of each session.
- Overnight Globex bars are not in the data: an overnight-mode position's overnight move is taken at the next RTH open, and no stop can trigger overnight (a real account would be stopped earlier, at a better or worse price).
- Sizing ignores the stop distance (full equity per trade, as in the other families), so the stops change the exit, not the position size.
