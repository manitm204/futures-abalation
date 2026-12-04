# Screening funnel -- lt_es_v1 (development stages only)

- Code: `b787b43e4447` (dirty working tree: True, diff sha256 `7077d5e06d4f`)
- Config: `configs/funnel/lt_funnel_es_v1.yaml` sha256 `118056e1e0e8dc33`; seed 2026120212
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'ES': '2026-10-16', 'NQ': '2026-10-16'}
- Frozen manifest sha256: `1263fd4da85e13f8` (82 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No Linreg & Trendlines config has been scored on ES futures. ES 2023-2024 gated many other families (Trendline Hedge v2, MA crossover v1, Donchian v1, mean reversion, squeeze and more), and the researcher has read those results. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No Linreg & Trendlines metrics have been computed on ES futures 2025+. The ES Trendline Hedge holdout (picks passed) was read on 2026-12-02, and other families were scored on ES 2025+, so the researcher has seen how that period treated intraday trend following.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 2808 | 2808 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 2808 | 2808 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 2808 | 2800 | 8 | 0 |  | 2795 | 99.72 | 99.72 |  |
| 3 performance & risk | hard_gate | 2800 | 239 | 2561 | 0 |  | 0 | 8.51 | 8.54 |  |
| 4 parameter stability | hard_gate | 239 | 239 | 0 | 0 |  | 0 | 8.51 | 100.00 |  |
| 5 time stability | hard_gate | 239 | 239 | 0 | 0 |  | 140 | 8.51 | 100.00 |  |
| 6 deduplication | dedup | 239 | 82 |  |  | 157 |  | 2.92 | 34.31 | best 2 per cluster |
| 7 execution stress | hard_gate | 82 | 82 | 0 | 0 |  | 0 | 2.92 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 82 |  |  |  |  |  |  |  | diagnostic only: unverified: 82 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 8 |
| s3:hard_reject:max_drawdown | 26 |
| s3:hard_reject:net_return | 591 |
| s3:hard_reject:sharpe | 2561 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | signal/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | NQ dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_c3d1` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=3.0 | 297/165/119 | 581 | 26.3% | 4.8% | 1.08 | -3.4% | 205 | 1.33 | 18.2% | 270.3 | 8/8 | 1.00 | 0.83 | 0.25 | 5 | 16.5% | 0.37 | 0.46 | 19.8% | 14.0% | 26.5% | 24.0%/19.4% | 3.3 (interpolated) | pass | 0.558 (unverified) | 1.34 |
| 2 | `cfg_9640` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 305/165/119 | 589 | 25.6% | 4.7% | 1.05 | -3.5% | 205 | 1.32 | 18.2% | 274.2 | 8/8 | 1.00 | 0.79 | 0.26 | 5 | 16.4% | 0.36 | 0.47 | 19.1% | 13.4% | 26.1% | 23.4%/17.8% | 3.2 (interpolated) | pass | 0.529 (unverified) | 1.36 |
| 3 | `cfg_d196` | timeframe=15min, setups=both, lr_length=50, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=1.5 | 30/278/309 | 617 | 30.9% | 5.5% | 1.06 | -5.9% | 391 | 1.34 | 21.2% | 285.9 | 6/6 | 1.00 | 0.74 | 0.32 | 5 | 13.9% | 0.55 | 0.40 | 23.2% | 16.2% | 20.2% | 27.2%/22.0% | 3.5 (interpolated) | pass | 0.535 (unverified) | 0.76 |
| 4 | `cfg_1353` | timeframe=5min, setups=linreg, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=3.0 | 160/57/50 | 267 | 18.8% | 3.5% | 1.04 | -6.2% | 452 | 1.62 | 9.0% | 123.2 | 7/7 | 0.86 | 0.96 | 0.08 | 4 | 11.2% | 0.37 | 0.65 | 15.4% | 12.3% | 16.3% | 16.3%/13.5% | 4.8 (interpolated) | pass | 0.524 (unverified) | 1.45 |
| 5 | `cfg_a161` | timeframe=5min, setups=linreg, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 160/57/50 | 267 | 18.8% | 3.5% | 1.04 | -6.2% | 452 | 1.62 | 9.0% | 123.2 | 7/7 | 0.86 | 0.96 | 0.08 | 4 | 11.2% | 0.37 | 0.65 | 15.4% | 12.3% | 16.3% | 16.6%/13.3% | 4.8 (interpolated) | pass | 0.524 (unverified) | 1.50 |
| 6 | `cfg_d659` | timeframe=15min, setups=both, lr_length=50, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=1.5 | 30/278/309 | 617 | 30.9% | 5.5% | 1.06 | -5.9% | 398 | 1.34 | 21.2% | 285.7 | 6/6 | 1.00 | 0.72 | 0.34 | 5 | 13.8% | 0.55 | 0.40 | 23.1% | 16.2% | 20.0% | 27.1%/21.0% | 3.5 (interpolated) | pass | 0.536 (unverified) | 0.75 |
| 7 | `cfg_705e` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=3.0 | 365/218/144 | 727 | 28.1% | 5.1% | 1.05 | -4.3% | 264 | 1.30 | 21.1% | 336.6 | 8/8 | 1.00 | 0.81 | 0.24 | 5 | 14.7% | 0.48 | 0.44 | 20.5% | 12.8% | 25.8% | 25.9%/21.9% | 3.0 (interpolated) | pass | 0.529 (unverified) | 1.42 |
| 8 | `cfg_b053` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=3.0 | 523/79/44 | 646 | 19.9% | 3.7% | 1.01 | -2.7% | 271 | 1.30 | 13.5% | 297.7 | 7/7 | 1.00 | 0.86 | 0.16 | 4 | 10.4% | 0.48 | 0.48 | 12.6% | 6.6% | 21.3% | 17.9%/13.8% | 2.6 (interpolated) | pass | 0.494 (unverified) | 1.08 |
| 9 | `cfg_899c` | timeframe=5min, setups=linreg, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=3.0 | 482/64/36 | 582 | 19.1% | 3.6% | 1.03 | -2.9% | 486 | 1.32 | 12.6% | 267.4 | 7/7 | 1.00 | 0.82 | 0.20 | 4 | 9.1% | 0.52 | 0.47 | 12.4% | 7.2% | 23.1% | 16.5%/13.3% | 2.8 (interpolated) | pass | 0.506 (unverified) | 1.01 |
| 10 | `cfg_5cfe` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=none | 491/223/0 | 714 | 28.0% | 5.1% | 1.03 | -4.3% | 244 | 1.30 | 21.4% | 330.3 | 7/7 | 1.00 | 0.69 | 0.35 | 5 | 14.2% | 0.49 | 0.44 | 19.8% | 12.4% | 26.3% | 25.5%/21.2% | 3.0 (interpolated) | pass | 0.509 (unverified) | 1.40 |
| 11 | `cfg_3781` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=1.5 | 44/92/87 | 223 | 14.1% | 2.7% | 0.84 | -4.1% | 251 | 1.47 | 6.7% | 102.6 | 4/4 | 1.00 | 0.73 | 0.12 | 4 | 7.5% | 0.43 | 0.73 | 11.9% | 9.9% | 17.9% | 12.9%/10.4% | 4.7 (interpolated) | pass | 0.337 (unverified) | 0.72 |
| 12 | `cfg_cb0f` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=1.5 | 44/92/87 | 223 | 14.1% | 2.7% | 0.84 | -4.1% | 251 | 1.47 | 6.7% | 102.6 | 4/4 | 1.00 | 0.73 | 0.12 | 4 | 7.5% | 0.43 | 0.73 | 11.9% | 9.9% | 17.9% | 12.8%/10.4% | 4.7 (interpolated) | pass | 0.337 (unverified) | 0.72 |
| 13 | `cfg_2f08` | timeframe=15min, setups=both, lr_length=200, lr_band=2.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=3.0 | 46/405/156 | 607 | 31.1% | 5.6% | 0.93 | -7.0% | 287 | 1.25 | 25.3% | 282.7 | 6/6 | 1.00 | 0.68 | 0.25 | 5 | 19.4% | 0.31 | 0.44 | 24.4% | 17.7% | 20.0% | 26.8%/22.5% | 3.7 (interpolated) | pass | 0.416 (unverified) | 0.30 |
| 14 | `cfg_3dce` | timeframe=15min, setups=both, lr_length=200, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=off, ce_mult=4.0, stop=1.5 | 42/431/471 | 944 | 37.6% | 6.6% | 0.96 | -7.0% | 290 | 1.22 | 30.1% | 437.4 | 5/5 | 1.00 | 0.74 | 0.23 | 4 | 24.8% | 0.34 | 0.50 | 26.1% | 16.0% | 23.2% | 32.0%/24.3% | 2.9 (interpolated) | pass | 0.447 (unverified) | 0.28 |
| 15 | `cfg_6ad2` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=3.0 | 91/105/19 | 215 | 16.7% | 3.1% | 0.92 | -3.3% | 242 | 1.53 | 7.3% | 99.4 | 5/5 | 1.00 | 0.84 | 0.08 | 5 | 11.1% | 0.34 | 0.65 | 14.5% | 12.9% | 16.7% | 16.0%/13.3% | 5.5 (interpolated) | pass | 0.404 (unverified) | 0.76 |
| 16 | `cfg_94da` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=3.0 | 91/105/19 | 215 | 16.7% | 3.1% | 0.92 | -3.3% | 242 | 1.53 | 7.3% | 99.4 | 5/5 | 1.00 | 0.84 | 0.08 | 5 | 11.1% | 0.34 | 0.65 | 14.5% | 12.9% | 16.7% | 15.3%/13.0% | 5.5 (interpolated) | pass | 0.404 (unverified) | 0.76 |
| 17 | `cfg_0776` | timeframe=15min, setups=both, lr_length=200, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=2.0, stop=1.5 | 201/257/253 | 711 | 30.0% | 5.4% | 0.99 | -7.0% | 136 | 1.28 | 19.8% | 332.1 | 5/5 | 1.00 | 0.77 | 0.21 | 5 | 19.1% | 0.36 | 0.49 | 24.0% | 17.9% | 24.8% | 26.8%/21.7% | 3.3 (interpolated) | pass | 0.471 (unverified) | 0.83 |
| 18 | `cfg_be1b` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=2.0, stop=none | 297/190/0 | 487 | 23.4% | 4.3% | 0.87 | -5.9% | 325 | 1.30 | 14.5% | 225.5 | 4/4 | 1.00 | 0.80 | 0.06 | 4 | 13.3% | 0.43 | 0.66 | 19.0% | 14.2% | 25.3% | 22.9%/19.1% | 3.6 (interpolated) | pass | 0.365 (unverified) | 0.96 |
| 19 | `cfg_1bc8` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=1.5 | 184/121/360 | 665 | 20.9% | 3.9% | 0.95 | -4.1% | 262 | 1.29 | 15.7% | 306.1 | 7/7 | 1.00 | 0.80 | 0.14 | 5 | 10.1% | 0.52 | 0.54 | 13.6% | 7.5% | 26.8% | 18.2%/13.2% | 2.7 (interpolated) | pass | 0.430 (unverified) | 1.17 |
| 20 | `cfg_c7c9` | timeframe=15min, setups=both, lr_length=200, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 15/392/427 | 834 | 35.3% | 6.2% | 0.99 | -6.4% | 171 | 1.24 | 27.2% | 387.2 | 5/5 | 1.00 | 0.75 | 0.24 | 5 | 23.2% | 0.34 | 0.45 | 26.9% | 19.5% | 32.9% | 29.9%/24.4% | 3.1 (interpolated) | pass | 0.470 (unverified) | 0.59 |
| 21 | `cfg_6a43` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 5/222/232 | 459 | 21.6% | 4.0% | 0.89 | -5.2% | 194 | 1.29 | 14.7% | 214.3 | 4/4 | 1.00 | 0.75 | 0.14 | 5 | 15.1% | 0.27 | 0.57 | 17.8% | 12.9% | 20.1% | 19.8%/15.4% | 3.5 (interpolated) | pass | 0.377 (unverified) | 1.02 |
| 22 | `cfg_0f40` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=1.5 | 20/159/174 | 353 | 20.4% | 3.8% | 0.99 | -4.7% | 409 | 1.41 | 12.5% | 163.3 | 5/5 | 1.00 | 0.78 | 0.21 | 4 | 12.1% | 0.41 | 0.53 | 15.2% | 12.4% | 17.1% | 17.8%/13.3% | 4.1 (interpolated) | pass | 0.468 (unverified) | 0.71 |
| 23 | `cfg_c4d3` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=3.0 | 287/158/104 | 549 | 21.6% | 4.0% | 0.91 | -6.2% | 382 | 1.33 | 15.4% | 253.4 | 7/7 | 1.00 | 0.87 | 0.04 | 4 | 14.0% | 0.35 | 0.63 | 15.1% | 9.3% | 16.2% | 19.4%/15.6% | 3.1 (interpolated) | pass | 0.392 (unverified) | 1.56 |
| 24 | `cfg_0181` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=1.5 | 20/159/174 | 353 | 20.4% | 3.8% | 0.99 | -4.7% | 409 | 1.41 | 12.5% | 163.3 | 5/5 | 1.00 | 0.78 | 0.21 | 4 | 12.1% | 0.41 | 0.53 | 15.2% | 12.4% | 17.1% | 18.0%/13.7% | 4.1 (interpolated) | pass | 0.468 (unverified) | 0.70 |
| 25 | `cfg_e548` | timeframe=15min, setups=both, lr_length=200, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=1.5 | 112/406/435 | 953 | 32.1% | 5.7% | 0.88 | -7.9% | 456 | 1.20 | 29.2% | 444.7 | 6/6 | 1.00 | 0.68 | 0.20 | 4 | 19.3% | 0.40 | 0.56 | 21.1% | 10.3% | 15.9% | 27.8%/21.9% | 2.8 (interpolated) | pass | 0.371 (unverified) | 0.28 |
| 26 | `cfg_ff24` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=4.0, stop=none | 137/281/0 | 418 | 26.5% | 4.8% | 0.87 | -8.0% | 538 | 1.29 | 18.1% | 195.5 | 4/4 | 1.00 | 0.76 | 0.11 | 5 | 14.6% | 0.41 | 0.64 | 21.3% | 17.7% | 23.1% | 24.0%/19.1% | 4.4 (interpolated) | pass | 0.364 (unverified) | 0.93 |
| 27 | `cfg_0381` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=none | 198/250/0 | 448 | 24.3% | 4.5% | 0.84 | -5.7% | 301 | 1.28 | 16.7% | 209.2 | 5/5 | 1.00 | 0.75 | 0.09 | 4 | 16.3% | 0.33 | 0.67 | 19.1% | 14.9% | 20.6% | 23.0%/17.4% | 3.7 (interpolated) | pass | 0.341 (unverified) | 0.74 |
| 28 | `cfg_797f` | timeframe=15min, setups=both, lr_length=50, lr_band=2.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 18/426/504 | 948 | 33.1% | 5.9% | 0.93 | -8.6% | 338 | 1.20 | 31.5% | 441.4 | 5/5 | 1.00 | 0.69 | 0.24 | 5 | 21.8% | 0.34 | 0.42 | 22.5% | 12.5% | 33.7% | 28.6%/22.3% | 2.8 (interpolated) | pass | 0.418 (unverified) | 0.80 |
| 29 | `cfg_fb16` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=3.0 | 311/43/26 | 380 | 14.3% | 2.7% | 0.96 | -3.8% | 540 | 1.41 | 7.7% | 173.5 | 6/6 | 1.00 | 0.93 | 0.03 | 4 | 8.0% | 0.41 | 0.61 | 10.9% | 6.7% | 10.8% | 12.9%/11.1% | 3.1 (interpolated) | pass | 0.441 (unverified) | 1.69 |
| 30 | `cfg_79e0` | timeframe=5min, setups=linreg, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=3.0 | 134/44/50 | 228 | 11.1% | 2.1% | 0.85 | -2.7% | 307 | 1.45 | 7.3% | 104.4 | 6/6 | 1.00 | 0.72 | 0.13 | 3 | 5.0% | 0.53 | 0.72 | 8.8% | 6.9% | 11.5% | 10.0%/7.7% | 3.8 (interpolated) | pass | 0.335 (unverified) | 1.03 |
| 31 | `cfg_170e` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=1.5 | 190/121/363 | 674 | 20.0% | 3.7% | 0.91 | -4.2% | 262 | 1.28 | 15.7% | 310.1 | 7/7 | 1.00 | 0.77 | 0.14 | 5 | 10.1% | 0.49 | 0.56 | 12.9% | 6.5% | 26.3% | 17.2%/14.0% | 2.6 (interpolated) | pass | 0.392 (unverified) | 1.18 |
| 32 | `cfg_f5f8` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=none | 379/165/0 | 544 | 21.2% | 3.9% | 0.90 | -5.7% | 344 | 1.32 | 15.7% | 251.3 | 6/6 | 1.00 | 0.79 | 0.10 | 4 | 14.1% | 0.34 | 0.63 | 14.7% | 9.0% | 16.3% | 20.4%/14.9% | 3.1 (interpolated) | pass | 0.378 (unverified) | 1.48 |
| 33 | `cfg_e945` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=secondary, vwap_filter=off, dn_filter=off, ce_mult=4.0, stop=3.0 | 59/305/110 | 474 | 24.0% | 4.4% | 0.81 | -5.3% | 224 | 1.25 | 18.7% | 222.2 | 5/5 | 1.00 | 0.73 | 0.08 | 5 | 12.9% | 0.44 | 0.61 | 18.7% | 15.1% | 18.3% | 20.6%/15.9% | 3.7 (interpolated) | pass | 0.312 (unverified) | 0.48 |
| 34 | `cfg_7786` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=3.0 | 36/283/103 | 422 | 22.8% | 4.2% | 0.84 | -4.9% | 194 | 1.27 | 17.2% | 197.5 | 5/5 | 1.00 | 0.80 | 0.04 | 5 | 15.0% | 0.32 | 0.56 | 19.2% | 15.8% | 16.9% | 20.8%/17.2% | 3.9 (interpolated) | pass | 0.333 (unverified) | 0.68 |
| 35 | `cfg_5e28` | timeframe=15min, setups=both, lr_length=200, lr_band=1.0, tl_set=secondary, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=3.0 | 79/292/91 | 462 | 19.1% | 3.6% | 0.78 | -6.1% | 510 | 1.25 | 19.1% | 212.0 | 6/6 | 1.00 | 0.65 | 0.13 | 4 | 8.2% | 0.57 | 0.55 | 14.6% | 10.7% | 12.1% | 17.7%/13.6% | 3.5 (interpolated) | pass | 0.288 (unverified) | 1.01 |
| 36 | `cfg_74f5` | timeframe=15min, setups=linreg, lr_length=50, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=1.5 | 36/272/283 | 591 | 23.2% | 4.3% | 0.90 | -5.1% | 531 | 1.28 | 18.9% | 274.2 | 5/5 | 1.00 | 0.78 | 0.13 | 5 | 8.1% | 0.65 | 0.44 | 16.8% | 12.5% | 14.2% | 19.8%/15.0% | 3.2 (interpolated) | pass | 0.395 (unverified) | 0.80 |
| 37 | `cfg_2eda` | timeframe=5min, setups=linreg, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=3.0 | 239/23/14 | 276 | 13.5% | 2.6% | 1.07 | -3.9% | 540 | 1.57 | 6.1% | 126.5 | 6/6 | 1.00 | 0.95 | 0.12 | 4 | 8.3% | 0.38 | 0.58 | 10.8% | 8.1% | 12.0% | 12.1%/10.1% | 3.8 (interpolated) | pass | 0.550 (unverified) | 1.59 |
| 38 | `cfg_919e` | timeframe=5min, setups=linreg, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=3.0 | 239/23/14 | 276 | 13.5% | 2.6% | 1.07 | -3.9% | 540 | 1.57 | 6.1% | 126.5 | 6/6 | 1.00 | 0.95 | 0.12 | 4 | 8.3% | 0.38 | 0.58 | 10.8% | 8.1% | 12.0% | 12.5%/10.8% | 3.8 (interpolated) | pass | 0.550 (unverified) | 1.62 |
| 39 | `cfg_98df` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=none | 333/46/0 | 379 | 14.4% | 2.7% | 0.96 | -3.4% | 448 | 1.41 | 7.7% | 173.1 | 5/5 | 1.00 | 0.92 | 0.04 | 4 | 8.0% | 0.41 | 0.60 | 11.1% | 7.5% | 11.0% | 13.7%/11.2% | 3.1 (interpolated) | pass | 0.445 (unverified) | 1.68 |
| 40 | `cfg_239a` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=2.0, stop=1.5 | 167/174/168 | 509 | 19.0% | 3.5% | 0.77 | -5.0% | 349 | 1.25 | 13.4% | 235.1 | 4/4 | 1.00 | 0.73 | 0.05 | 5 | 12.1% | 0.36 | 0.74 | 14.0% | 9.7% | 21.1% | 18.1%/12.6% | 3.1 (interpolated) | pass | 0.294 (unverified) | 0.96 |
| 41 | `cfg_cbe2` | timeframe=15min, setups=both, lr_length=200, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=3.0 | 66/476/203 | 745 | 31.4% | 5.6% | 0.83 | -6.6% | 393 | 1.19 | 31.5% | 344.7 | 6/6 | 1.00 | 0.62 | 0.21 | 4 | 16.4% | 0.44 | 0.56 | 22.5% | 15.7% | 24.0% | 28.3%/23.4% | 3.2 (interpolated) | pass | 0.330 (unverified) | 0.51 |
| 42 | `cfg_4c92` | timeframe=15min, setups=linreg, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=3.0 | 42/53/8 | 103 | 10.0% | 1.9% | 0.81 | -2.5% | 856 | 1.74 | 3.6% | 47.4 | 5/5 | 0.80 | 0.76 | 0.05 | 4 | 5.2% | 0.48 | 0.89 | 9.1% | 8.2% | 9.4% | 9.5%/7.8% | 6.5 (interpolated) | pass | 0.276 (unverified) | 0.92 |
| 43 | `cfg_c7bd` | timeframe=15min, setups=linreg, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=3.0 | 42/53/8 | 103 | 10.0% | 1.9% | 0.81 | -2.5% | 856 | 1.74 | 3.6% | 47.4 | 5/5 | 0.80 | 0.76 | 0.05 | 4 | 5.2% | 0.48 | 0.89 | 9.1% | 8.2% | 9.4% | 9.8%/8.1% | 6.5 (interpolated) | pass | 0.276 (unverified) | 0.92 |
| 44 | `cfg_69be` | timeframe=15min, setups=both, lr_length=50, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=1.5 | 129/229/270 | 628 | 21.3% | 3.9% | 0.82 | -6.1% | 361 | 1.25 | 20.0% | 289.5 | 5/5 | 1.00 | 0.59 | 0.22 | 4 | 9.1% | 0.57 | 0.49 | 13.9% | 8.6% | 14.4% | 18.5%/13.2% | 2.8 (interpolated) | pass | 0.319 (unverified) | 0.79 |
| 45 | `cfg_bbbd` | timeframe=15min, setups=both, lr_length=100, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=3.0 | 35/301/116 | 452 | 22.1% | 4.1% | 0.80 | -6.9% | 506 | 1.25 | 18.9% | 210.8 | 6/6 | 1.00 | 0.70 | 0.10 | 4 | 13.8% | 0.38 | 0.57 | 17.2% | 12.4% | 13.8% | 19.7%/15.1% | 3.6 (interpolated) | pass | 0.306 (unverified) | 0.49 |
| 46 | `cfg_a595` | timeframe=15min, setups=both, lr_length=200, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 147/246/249 | 642 | 26.3% | 4.8% | 0.90 | -7.2% | 136 | 1.26 | 18.8% | 299.4 | 5/5 | 1.00 | 0.60 | 0.31 | 5 | 18.6% | 0.29 | 0.56 | 21.3% | 16.2% | 25.7% | 24.6%/18.3% | 3.3 (interpolated) | pass | 0.399 (unverified) | 0.81 |
| 47 | `cfg_73e8` | timeframe=15min, setups=linreg, lr_length=50, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=3.0 | 254/265/49 | 568 | 24.1% | 4.4% | 0.93 | -6.3% | 499 | 1.29 | 19.7% | 263.0 | 5/5 | 1.00 | 0.74 | 0.19 | 5 | 12.7% | 0.47 | 0.47 | 17.2% | 12.0% | 13.3% | 19.9%/14.6% | 3.2 (interpolated) | pass | 0.414 (unverified) | 0.95 |
| 48 | `cfg_82eb` | timeframe=15min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=3.0 | 30/217/77 | 324 | 19.0% | 3.5% | 0.83 | -5.8% | 427 | 1.30 | 13.1% | 151.6 | 3/7 | 1.00 | 0.72 | 0.11 | 4 | 9.6% | 0.47 | 0.55 | 16.5% | 13.5% | 12.5% | 17.2%/12.8% | 4.2 (interpolated) | pass | 0.339 (unverified) | 0.51 |
| 49 | `cfg_fbe9` | timeframe=15min, setups=both, lr_length=50, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 23/473/570 | 1066 | 33.3% | 5.9% | 0.84 | -8.8% | 338 | 1.17 | 35.1% | 494.8 | 5/5 | 1.00 | 0.66 | 0.18 | 4 | 20.2% | 0.33 | 0.49 | 23.3% | 11.1% | 36.2% | 31.1%/24.4% | 2.7 (interpolated) | pass | 0.345 (unverified) | 0.75 |
| 50 | `cfg_c74c` | timeframe=15min, setups=both, lr_length=100, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 7/238/247 | 492 | 20.5% | 3.8% | 0.84 | -6.4% | 387 | 1.27 | 15.9% | 228.7 | 5/5 | 1.00 | 0.69 | 0.16 | 4 | 12.6% | 0.38 | 0.57 | 15.2% | 10.6% | 21.3% | 18.9%/13.9% | 3.2 (interpolated) | pass | 0.341 (unverified) | 0.83 |
| 51 | `cfg_cc61` | timeframe=15min, setups=both, lr_length=50, lr_band=1.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=1.5 | 38/285/302 | 625 | 21.9% | 4.0% | 0.82 | -6.0% | 547 | 1.25 | 20.1% | 289.0 | 5/5 | 1.00 | 0.67 | 0.16 | 4 | 8.0% | 0.63 | 0.47 | 15.4% | 11.4% | 14.3% | 19.6%/14.0% | 3.0 (interpolated) | pass | 0.330 (unverified) | 0.89 |
| 52 | `cfg_ab7c` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=1.5 | 13/161/164 | 338 | 15.3% | 2.9% | 0.77 | -5.5% | 474 | 1.32 | 10.7% | 155.8 | 5/5 | 1.00 | 0.71 | 0.07 | 4 | 6.9% | 0.55 | 0.65 | 12.2% | 9.3% | 19.5% | 14.3%/10.8% | 3.7 (interpolated) | pass | 0.284 (unverified) | 0.82 |
| 53 | `cfg_3304` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=1.5 | 1/166/171 | 338 | 15.2% | 2.9% | 0.76 | -5.8% | 475 | 1.31 | 10.8% | 155.6 | 4/4 | 1.00 | 0.67 | 0.10 | 4 | 6.3% | 0.58 | 0.66 | 12.1% | 9.2% | 19.5% | 14.4%/12.2% | 3.7 (interpolated) | pass | 0.277 (unverified) | 0.90 |
| 54 | `cfg_5f4f` | timeframe=15min, setups=both, lr_length=50, lr_band=1.0, tl_set=secondary, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=3.0 | 262/285/54 | 601 | 22.7% | 4.2% | 0.86 | -6.0% | 499 | 1.26 | 20.7% | 278.5 | 5/5 | 1.00 | 0.76 | 0.11 | 4 | 13.5% | 0.40 | 0.48 | 15.3% | 9.7% | 12.0% | 18.1%/14.2% | 2.9 (interpolated) | pass | 0.358 (unverified) | 0.98 |
| 55 | `cfg_27f1` | timeframe=15min, setups=both, lr_length=50, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=1.5 | 129/229/270 | 628 | 21.3% | 3.9% | 0.82 | -6.1% | 361 | 1.25 | 20.0% | 289.4 | 5/5 | 1.00 | 0.53 | 0.29 | 4 | 9.1% | 0.57 | 0.49 | 13.9% | 8.6% | 14.3% | 18.6%/13.7% | 2.8 (interpolated) | pass | 0.319 (unverified) | 0.79 |
| 56 | `cfg_5e5b` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=1.5 | 94/170/396 | 660 | 18.5% | 3.5% | 0.80 | -4.9% | 481 | 1.24 | 17.4% | 303.2 | 6/6 | 1.00 | 0.66 | 0.14 | 4 | 6.6% | 0.65 | 0.62 | 12.4% | 6.6% | 26.9% | 16.4%/12.2% | 2.6 (interpolated) | pass | 0.302 (unverified) | 1.29 |
| 57 | `cfg_b75d` | timeframe=15min, setups=both, lr_length=200, lr_band=1.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 81/294/91 | 466 | 18.3% | 3.4% | 0.75 | -6.0% | 510 | 1.24 | 19.2% | 213.6 | 6/6 | 1.00 | 0.63 | 0.13 | 4 | 7.9% | 0.57 | 0.58 | 14.1% | 10.3% | 11.8% | 17.5%/13.6% | 3.4 (interpolated) | pass | 0.268 (unverified) | 1.01 |
| 58 | `cfg_948a` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=secondary, vwap_filter=off, dn_filter=off, ce_mult=4.0, stop=1.5 | 15/242/265 | 522 | 21.0% | 3.9% | 0.79 | -5.6% | 259 | 1.24 | 16.2% | 243.3 | 4/4 | 1.00 | 0.65 | 0.15 | 5 | 12.6% | 0.38 | 0.66 | 16.8% | 11.3% | 16.2% | 18.8%/14.0% | 3.1 (interpolated) | pass | 0.293 (unverified) | 0.73 |
| 59 | `cfg_473b` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=3.0 | 59/201/77 | 337 | 17.0% | 3.2% | 0.78 | -4.4% | 369 | 1.31 | 15.0% | 153.7 | 6/6 | 1.00 | 0.69 | 0.09 | 3 | 7.1% | 0.58 | 0.59 | 14.1% | 10.9% | 15.3% | 16.1%/13.2% | 3.9 (interpolated) | pass | 0.290 (unverified) | 0.83 |
| 60 | `cfg_a48e` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 59/201/77 | 337 | 17.0% | 3.2% | 0.78 | -4.4% | 369 | 1.31 | 15.0% | 153.7 | 6/6 | 1.00 | 0.68 | 0.10 | 3 | 7.1% | 0.58 | 0.59 | 14.1% | 10.9% | 15.3% | 15.4%/11.8% | 3.9 (interpolated) | pass | 0.290 (unverified) | 0.85 |
| 61 | `cfg_7875` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=none | 178/409/0 | 587 | 26.6% | 4.8% | 0.76 | -8.2% | 291 | 1.19 | 26.5% | 271.2 | 4/4 | 1.00 | 0.62 | 0.14 | 4 | 11.5% | 0.55 | 0.63 | 19.0% | 13.6% | 23.3% | 24.5%/18.8% | 3.4 (interpolated) | pass | 0.276 (unverified) | 1.03 |
| 62 | `cfg_5c1b` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=3.0 | 176/78/70 | 324 | 11.8% | 2.3% | 0.77 | -3.1% | 356 | 1.32 | 9.6% | 148.8 | 6/6 | 1.00 | 0.71 | 0.06 | 4 | 6.8% | 0.41 | 0.73 | 9.2% | 6.3% | 11.7% | 11.2%/9.2% | 3.1 (interpolated) | pass | 0.274 (unverified) | 1.15 |
| 63 | `cfg_f11c` | timeframe=15min, setups=both, lr_length=50, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 21/427/527 | 975 | 30.8% | 5.5% | 0.81 | -8.1% | 213 | 1.18 | 32.3% | 454.3 | 5/5 | 1.00 | 0.63 | 0.18 | 4 | 20.0% | 0.35 | 0.52 | 21.7% | 9.7% | 31.7% | 29.3%/22.5% | 2.6 (interpolated) | pass | 0.318 (unverified) | 0.72 |
| 64 | `cfg_77ba` | timeframe=5min, setups=linreg, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=none | 181/45/0 | 226 | 10.6% | 2.0% | 0.80 | -2.7% | 322 | 1.42 | 7.5% | 103.7 | 5/5 | 1.00 | 0.70 | 0.10 | 3 | 4.6% | 0.54 | 0.75 | 8.5% | 6.6% | 11.0% | 9.3%/7.3% | 3.7 (interpolated) | pass | 0.296 (unverified) | 1.07 |
| 65 | `cfg_5c69` | timeframe=15min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=2.0, stop=none | 246/151/0 | 397 | 20.3% | 3.8% | 0.86 | -4.9% | 356 | 1.34 | 11.2% | 181.9 | 2/6 | 1.00 | 0.71 | 0.16 | 5 | 9.7% | 0.52 | 0.67 | 15.7% | 12.7% | 17.6% | 18.3%/14.2% | 3.6 (interpolated) | pass | 0.363 (unverified) | 0.65 |
| 66 | `cfg_ba97` | timeframe=15min, setups=both, lr_length=200, lr_band=2.0, tl_set=secondary, vwap_filter=off, dn_filter=off, ce_mult=4.0, stop=3.0 | 69/424/164 | 657 | 27.3% | 5.0% | 0.79 | -8.0% | 409 | 1.20 | 26.7% | 306.4 | 6/6 | 1.00 | 0.58 | 0.21 | 4 | 18.0% | 0.34 | 0.56 | 18.9% | 14.0% | 18.0% | 25.9%/20.1% | 3.3 (interpolated) | pass | 0.299 (unverified) | 0.11 |
| 67 | `cfg_1b2f` | timeframe=15min, setups=both, lr_length=50, lr_band=2.0, tl_set=secondary, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=3.0 | 95/325/115 | 535 | 24.5% | 4.5% | 0.83 | -5.1% | 407 | 1.26 | 23.2% | 247.1 | 7/7 | 1.00 | 0.69 | 0.14 | 4 | 9.4% | 0.62 | 0.50 | 17.4% | 12.2% | 8.9% | 21.1%/15.5% | 3.4 (interpolated) | pass | 0.330 (unverified) | 0.70 |
| 68 | `cfg_be54` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=1.5 | 97/170/400 | 667 | 17.6% | 3.3% | 0.77 | -4.9% | 481 | 1.23 | 17.4% | 306.5 | 6/6 | 1.00 | 0.62 | 0.15 | 4 | 6.6% | 0.63 | 0.65 | 11.6% | 5.7% | 25.9% | 15.7%/11.8% | 2.5 (interpolated) | pass | 0.272 (unverified) | 1.36 |
| 69 | `cfg_9c28` | timeframe=15min, setups=both, lr_length=100, lr_band=1.0, tl_set=secondary, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=3.0 | 80/347/105 | 532 | 21.8% | 4.0% | 0.79 | -6.5% | 417 | 1.24 | 22.0% | 245.9 | 7/7 | 1.00 | 0.74 | 0.05 | 4 | 12.7% | 0.42 | 0.63 | 16.4% | 10.8% | 8.6% | 19.1%/13.3% | 3.2 (interpolated) | pass | 0.290 (unverified) | 0.11 |
| 70 | `cfg_d130` | timeframe=15min, setups=both, lr_length=50, lr_band=2.0, tl_set=secondary, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=3.0 | 251/247/52 | 550 | 19.9% | 3.7% | 0.77 | -5.3% | 338 | 1.24 | 20.7% | 253.2 | 6/6 | 1.00 | 0.71 | 0.06 | 3 | 7.1% | 0.64 | 0.54 | 12.9% | 9.0% | 8.6% | 17.0%/12.6% | 3.0 (interpolated) | pass | 0.281 (unverified) | 0.76 |
| 71 | `cfg_38c9` | timeframe=15min, setups=both, lr_length=50, lr_band=2.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 96/325/115 | 536 | 23.6% | 4.3% | 0.81 | -5.2% | 407 | 1.25 | 23.2% | 247.6 | 7/7 | 1.00 | 0.66 | 0.15 | 4 | 8.9% | 0.62 | 0.50 | 17.1% | 11.7% | 8.6% | 19.5%/14.4% | 3.4 (interpolated) | pass | 0.311 (unverified) | 0.70 |
| 72 | `cfg_e74e` | timeframe=15min, setups=both, lr_length=50, lr_band=2.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 63/405/482 | 950 | 27.3% | 5.0% | 0.82 | -9.9% | 341 | 1.18 | 31.0% | 442.1 | 6/6 | 1.00 | 0.54 | 0.28 | 4 | 16.0% | 0.42 | 0.49 | 17.3% | 6.3% | 25.3% | 24.9%/18.4% | 2.5 (interpolated) | pass | 0.319 (unverified) | 0.78 |
| 73 | `cfg_9252` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=off, ce_mult=4.0, stop=1.5 | 38/359/395 | 792 | 25.9% | 4.7% | 0.75 | -5.7% | 208 | 1.18 | 24.6% | 370.9 | 4/4 | 1.00 | 0.72 | 0.04 | 5 | 14.4% | 0.42 | 0.67 | 19.3% | 11.5% | 19.2% | 24.1%/17.8% | 2.8 (interpolated) | pass | 0.272 (unverified) | 0.51 |
| 74 | `cfg_0474` | timeframe=15min, setups=both, lr_length=100, lr_band=1.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 81/347/105 | 533 | 21.4% | 4.0% | 0.78 | -6.9% | 418 | 1.24 | 22.0% | 246.2 | 7/7 | 1.00 | 0.68 | 0.10 | 4 | 12.3% | 0.43 | 0.64 | 15.6% | 10.3% | 8.6% | 18.2%/13.2% | 3.2 (interpolated) | pass | 0.280 (unverified) | 0.11 |
| 75 | `cfg_d726` | timeframe=15min, setups=both, lr_length=50, lr_band=2.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=3.0 | 71/532/243 | 846 | 30.0% | 5.4% | 0.77 | -9.9% | 346 | 1.17 | 37.7% | 391.9 | 6/6 | 1.00 | 0.68 | 0.09 | 4 | 16.4% | 0.45 | 0.48 | 19.7% | 10.7% | 24.0% | 27.5%/19.6% | 2.8 (interpolated) | pass | 0.285 (unverified) | 0.34 |
| 76 | `cfg_58e7` | timeframe=15min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 5/170/180 | 355 | 16.5% | 3.1% | 0.79 | -5.7% | 381 | 1.29 | 11.1% | 165.0 | 2/6 | 1.00 | 0.63 | 0.16 | 4 | 9.2% | 0.42 | 0.64 | 13.5% | 8.1% | 14.0% | 15.5%/9.5% | 3.3 (interpolated) | pass | 0.299 (unverified) | 0.62 |
| 77 | `cfg_b734` | timeframe=15min, setups=linreg, lr_length=50, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=3.0 | 238/213/44 | 495 | 18.5% | 3.5% | 0.75 | -4.8% | 430 | 1.25 | 19.0% | 227.0 | 6/6 | 0.83 | 0.78 | -0.03 | 4 | 6.3% | 0.66 | 0.58 | 13.4% | 9.3% | 8.0% | 16.2%/12.8% | 3.1 (interpolated) | pass | 0.266 (unverified) | 0.75 |
| 78 | `cfg_343e` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=1.5 | 413/98/390 | 901 | 17.4% | 3.3% | 0.88 | -6.2% | 889 | 1.22 | 15.0% | 411.8 | 6/6 | 1.00 | 0.73 | 0.14 | 3 | 5.5% | 0.69 | 0.51 | 9.2% | 1.2% | 19.5% | 16.5%/13.6% | 2.1 (interpolated) | pass | 0.366 (unverified) | 1.27 |
| 79 | `cfg_0a5e` | timeframe=15min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=4.0, stop=none | 118/220/0 | 338 | 20.0% | 3.7% | 0.76 | -6.9% | 474 | 1.28 | 14.2% | 157.2 | 2/6 | 1.00 | 0.67 | 0.09 | 4 | 8.2% | 0.55 | 0.74 | 16.4% | 13.7% | 15.3% | 18.9%/14.5% | 4.5 (interpolated) | pass | 0.272 (unverified) | 0.67 |
| 80 | `cfg_39f5` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=3.0 | 47/378/157 | 582 | 23.3% | 4.3% | 0.76 | -6.5% | 288 | 1.21 | 26.1% | 270.5 | 5/5 | 1.00 | 0.69 | 0.08 | 3 | 10.1% | 0.57 | 0.52 | 17.1% | 11.1% | 12.8% | 20.5%/14.7% | 3.2 (interpolated) | pass | 0.276 (unverified) | 0.98 |
| 81 | `cfg_599d` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=1.5 | 164/36/162 | 362 | 10.4% | 2.0% | 0.78 | -1.7% | 344 | 1.34 | 5.6% | 165.9 | 4/4 | 1.00 | 0.70 | 0.07 | 4 | 5.3% | 0.49 | 0.80 | 7.1% | 4.0% | 9.1% | 9.4%/7.5% | 2.6 (interpolated) | pass | 0.273 (unverified) | 1.29 |
| 82 | `cfg_3390` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=1.5 | 332/62/299 | 693 | 15.3% | 2.9% | 0.86 | -4.3% | 788 | 1.24 | 12.4% | 317.6 | 6/6 | 1.00 | 0.73 | 0.13 | 3 | 6.0% | 0.61 | 0.55 | 8.8% | 3.4% | 20.0% | 13.6%/10.7% | 2.3 (interpolated) | pass | 0.352 (unverified) | 1.03 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 2.5% / 0.57 / 131 | 2.2% / 0.73 / 116 | 5.4% / 1.06 / 108 | 5.5% / 1.71 / 117 | 8.5% / 1.46 / 109 |
| 2 | 2.4% / 0.55 / 132 | 2.2% / 0.73 / 116 | 5.5% / 1.06 / 112 | 5.5% / 1.72 / 118 | 7.9% / 1.35 / 111 |
| 3 | 1.8% / 0.38 / 140 | 4.0% / 1.13 / 125 | 1.0% / 0.18 / 114 | 6.5% / 2.04 / 123 | 14.9% / 2.18 / 115 |
| 4 | -4.0% / -1.17 / 66 | 4.6% / 2.03 / 55 | 6.9% / 1.50 / 39 | 5.1% / 2.67 / 60 | 5.3% / 1.31 / 47 |
| 5 | -4.0% / -1.17 / 66 | 4.6% / 2.03 / 55 | 6.9% / 1.50 / 39 | 5.1% / 2.67 / 60 | 5.3% / 1.31 / 47 |
| 6 | 1.8% / 0.38 / 140 | 4.0% / 1.13 / 125 | 1.0% / 0.18 / 114 | 6.4% / 2.02 / 123 | 15.0% / 2.19 / 115 |
| 7 | 2.6% / 0.57 / 156 | 0.8% / 0.24 / 147 | 4.0% / 0.74 / 151 | 6.6% / 1.98 / 137 | 11.6% / 1.76 / 136 |
| 8 | -0.0% / 0.01 / 150 | 0.7% / 0.26 / 131 | 2.5% / 0.62 / 123 | 6.9% / 2.42 / 127 | 8.7% / 1.68 / 115 |
| 9 | -0.7% / -0.24 / 135 | 1.0% / 0.37 / 119 | 1.1% / 0.31 / 104 | 7.6% / 2.75 / 117 | 9.2% / 1.80 / 107 |
| 10 | 1.8% / 0.38 / 153 | 0.5% / 0.16 / 145 | 4.3% / 0.78 / 148 | 7.0% / 2.11 / 134 | 12.1% / 1.80 / 134 |
| 11 | 6.1% / 1.75 / 39 | 0.5% / 0.27 / 49 | -0.3% / -0.04 / 41 | 4.1% / 2.04 / 48 | 3.0% / 0.91 / 46 |
| 12 | 6.1% / 1.75 / 39 | 0.5% / 0.27 / 49 | -0.3% / -0.04 / 41 | 4.1% / 2.04 / 48 | 3.0% / 0.91 / 46 |
| 13 | 0.0% / 0.03 / 140 | 9.7% / 2.19 / 115 | 6.5% / 0.97 / 115 | 4.1% / 1.08 / 117 | 7.7% / 0.98 / 120 |
| 14 | -0.6% / -0.06 / 212 | 7.7% / 1.67 / 183 | 11.0% / 1.21 / 180 | 5.0% / 1.26 / 174 | 10.3% / 1.13 / 195 |
| 15 | 5.2% / 1.47 / 39 | 0.8% / 0.39 / 47 | 1.2% / 0.28 / 38 | 3.5% / 1.66 / 47 | 5.1% / 1.17 / 44 |
| 16 | 5.2% / 1.47 / 39 | 0.8% / 0.39 / 47 | 1.2% / 0.28 / 38 | 3.5% / 1.66 / 47 | 5.1% / 1.17 / 44 |
| 17 | 4.6% / 0.88 / 161 | 3.7% / 1.06 / 146 | 3.0% / 0.44 / 130 | 6.6% / 1.98 / 127 | 9.1% / 1.34 / 147 |
| 18 | 7.3% / 1.48 / 102 | -0.2% / -0.06 / 103 | 3.8% / 0.63 / 93 | 1.9% / 0.74 / 87 | 8.9% / 1.29 / 102 |
| 19 | 0.8% / 0.19 / 152 | 0.1% / 0.04 / 134 | 2.5% / 0.54 / 125 | 6.6% / 2.35 / 135 | 9.8% / 1.80 / 119 |
| 20 | 2.0% / 0.35 / 187 | 8.1% / 1.82 / 162 | 5.4% / 0.66 / 161 | 6.1% / 1.58 / 158 | 9.8% / 1.25 / 166 |
| 21 | 4.3% / 0.89 / 98 | 5.6% / 1.67 / 90 | 5.0% / 0.90 / 89 | 0.8% / 0.33 / 86 | 4.3% / 0.80 / 96 |
| 22 | 1.8% / 0.56 / 73 | 6.1% / 1.98 / 71 | -1.4% / -0.28 / 60 | 5.2% / 2.15 / 80 | 7.4% / 1.46 / 69 |
| 23 | -1.8% / -0.40 / 122 | 4.1% / 1.39 / 112 | 6.5% / 1.11 / 115 | 4.7% / 1.94 / 102 | 6.7% / 1.22 / 98 |
| 24 | 1.8% / 0.56 / 73 | 6.1% / 1.98 / 71 | -1.4% / -0.28 / 60 | 5.2% / 2.15 / 80 | 7.4% / 1.46 / 69 |
| 25 | -0.4% / -0.04 / 213 | 5.7% / 1.32 / 183 | 7.1% / 0.85 / 184 | 5.7% / 1.43 / 175 | 10.8% / 1.23 / 198 |
| 26 | 5.0% / 0.90 / 90 | 0.9% / 0.31 / 87 | 10.4% / 1.58 / 80 | 2.3% / 0.74 / 73 | 5.8% / 0.74 / 88 |
| 27 | 5.9% / 1.14 / 94 | -0.5% / -0.14 / 93 | 7.5% / 1.21 / 86 | 2.7% / 0.89 / 78 | 6.9% / 0.89 / 97 |
| 28 | 0.2% / 0.06 / 228 | 9.2% / 2.03 / 179 | 2.8% / 0.39 / 179 | 8.3% / 1.97 / 178 | 9.2% / 1.13 / 184 |
| 29 | -3.1% / -1.51 / 93 | 3.2% / 1.41 / 77 | 5.9% / 1.62 / 69 | 3.9% / 2.05 / 77 | 4.0% / 1.03 / 64 |
| 30 | -2.0% / -1.09 / 46 | 3.9% / 1.85 / 47 | -0.1% / -0.02 / 39 | 5.8% / 2.72 / 56 | 3.2% / 0.92 / 40 |
| 31 | 0.7% / 0.18 / 153 | 0.1% / 0.04 / 134 | 2.5% / 0.55 / 129 | 6.6% / 2.36 / 136 | 9.0% / 1.64 / 122 |
| 32 | -1.6% / -0.34 / 120 | 3.7% / 1.22 / 112 | 6.8% / 1.16 / 112 | 4.7% / 1.94 / 102 | 6.3% / 1.14 / 98 |
| 33 | 1.8% / 0.34 / 95 | 4.8% / 1.24 / 88 | 9.8% / 1.72 / 94 | 0.4% / 0.15 / 91 | 5.4% / 0.70 / 106 |
| 34 | 4.1% / 0.76 / 87 | 5.5% / 1.51 / 81 | 6.7% / 1.26 / 84 | 2.1% / 0.67 / 81 | 2.7% / 0.42 / 89 |
| 35 | -3.3% / -0.85 / 97 | 3.6% / 1.24 / 85 | 4.0% / 0.71 / 97 | 3.9% / 1.34 / 94 | 10.0% / 1.51 / 89 |
| 36 | 2.2% / 0.49 / 134 | 1.5% / 0.51 / 107 | 0.3% / 0.08 / 119 | 4.0% / 1.21 / 120 | 14.0% / 2.20 / 111 |
| 37 | -3.3% / -2.06 / 68 | 3.5% / 1.60 / 57 | 3.4% / 1.40 / 39 | 4.8% / 2.71 / 64 | 4.8% / 1.33 / 48 |
| 38 | -3.3% / -2.06 / 68 | 3.5% / 1.60 / 57 | 3.4% / 1.40 / 39 | 4.8% / 2.71 / 64 | 4.8% / 1.33 / 48 |
| 39 | -2.5% / -1.29 / 92 | 3.1% / 1.41 / 77 | 5.9% / 1.64 / 69 | 4.0% / 2.10 / 77 | 3.4% / 0.85 / 64 |
| 40 | 6.5% / 1.39 / 106 | 0.2% / 0.10 / 105 | 2.1% / 0.35 / 101 | 2.8% / 1.14 / 90 | 6.2% / 1.15 / 107 |
| 41 | -0.3% / -0.01 / 163 | 8.3% / 1.73 / 146 | 12.9% / 1.50 / 143 | 4.6% / 1.09 / 144 | 3.0% / 0.38 / 149 |
| 42 | 4.6% / 1.34 / 23 | 0.7% / 0.48 / 27 | -0.3% / -0.36 / 8 | 0.2% / 0.19 / 23 | 4.6% / 1.27 / 22 |
| 43 | 4.6% / 1.34 / 23 | 0.7% / 0.48 / 27 | -0.3% / -0.36 / 8 | 0.2% / 0.19 / 23 | 4.6% / 1.27 / 22 |
| 44 | 0.6% / 0.15 / 147 | 3.1% / 0.91 / 127 | -1.2% / -0.16 / 114 | 6.3% / 2.10 / 124 | 11.2% / 1.82 / 116 |
| 45 | -1.4% / -0.26 / 104 | 5.3% / 1.46 / 81 | 5.3% / 0.97 / 88 | 4.0% / 1.36 / 88 | 7.3% / 0.98 / 91 |
| 46 | 5.6% / 1.05 / 142 | 3.6% / 1.03 / 130 | 1.5% / 0.25 / 116 | 6.9% / 2.13 / 120 | 6.5% / 1.02 / 134 |
| 47 | 0.3% / 0.08 / 132 | 1.7% / 0.55 / 107 | 7.2% / 1.38 / 106 | 3.2% / 0.94 / 116 | 10.1% / 1.53 / 107 |
| 48 | -1.0% / -0.22 / 68 | 6.3% / 1.89 / 57 | 8.6% / 1.59 / 77 | 3.0% / 1.12 / 58 | 1.2% / 0.26 / 64 |
| 49 | -0.2% / 0.01 / 251 | 10.9% / 2.18 / 197 | 4.2% / 0.47 / 210 | 7.9% / 1.78 / 199 | 7.1% / 0.83 / 209 |
| 50 | -0.3% / -0.05 / 117 | 5.5% / 1.63 / 91 | 4.5% / 0.82 / 94 | 2.4% / 0.96 / 94 | 7.0% / 1.12 / 96 |
| 51 | 2.7% / 0.59 / 137 | 1.1% / 0.38 / 113 | -0.2% / -0.00 / 128 | 4.4% / 1.32 / 130 | 12.8% / 2.01 / 117 |
| 52 | 4.7% / 1.20 / 67 | 0.7% / 0.27 / 71 | -3.2% / -0.64 / 61 | 4.8% / 1.89 / 72 | 7.9% / 1.73 / 67 |
| 53 | 4.5% / 1.14 / 67 | 1.3% / 0.49 / 71 | -3.4% / -0.70 / 61 | 4.1% / 1.66 / 72 | 8.4% / 1.81 / 67 |
| 54 | -0.2% / -0.01 / 137 | 2.9% / 0.88 / 114 | 6.9% / 1.33 / 112 | 3.4% / 0.96 / 124 | 8.0% / 1.20 / 114 |
| 55 | 0.6% / 0.15 / 147 | 3.1% / 0.91 / 127 | -1.2% / -0.16 / 114 | 6.3% / 2.10 / 124 | 11.2% / 1.82 / 116 |
| 56 | 1.6% / 0.36 / 150 | 0.2% / 0.08 / 134 | -0.4% / -0.06 / 124 | 5.0% / 1.80 / 135 | 11.2% / 1.94 / 117 |
| 57 | -3.3% / -0.84 / 98 | 3.6% / 1.23 / 87 | 4.0% / 0.71 / 97 | 3.7% / 1.25 / 95 | 9.6% / 1.46 / 89 |
| 58 | 1.4% / 0.30 / 109 | 5.0% / 1.44 / 97 | 7.5% / 1.28 / 101 | 0.3% / 0.13 / 99 | 5.3% / 0.81 / 116 |
| 59 | -0.7% / -0.16 / 68 | 4.8% / 1.60 / 69 | -2.4% / -0.46 / 56 | 5.4% / 1.95 / 78 | 9.2% / 1.60 / 66 |
| 60 | -0.7% / -0.16 / 68 | 4.8% / 1.60 / 69 | -2.4% / -0.46 / 56 | 5.4% / 1.95 / 78 | 9.2% / 1.60 / 66 |
| 61 | 4.1% / 0.67 / 121 | 4.9% / 1.13 / 115 | 13.5% / 1.69 / 117 | 3.6% / 0.98 / 109 | -1.4% / -0.11 / 125 |
| 62 | -2.1% / -0.92 / 69 | 3.5% / 1.51 / 67 | 3.1% / 0.82 / 65 | 4.7% / 2.10 / 68 | 2.2% / 0.60 / 55 |
| 63 | -0.4% / -0.03 / 231 | 10.1% / 2.07 / 183 | 0.9% / 0.14 / 189 | 8.5% / 1.95 / 187 | 9.0% / 1.06 / 185 |
| 64 | -2.3% / -1.25 / 46 | 3.9% / 1.83 / 46 | -0.2% / -0.04 / 39 | 5.7% / 2.61 / 55 | 3.2% / 0.90 / 40 |
| 65 | 2.4% / 0.66 / 83 | 0.9% / 0.35 / 77 | 4.6% / 0.77 / 88 | 1.6% / 0.70 / 64 | 9.6% / 1.60 / 85 |
| 66 | -2.0% / -0.28 / 148 | 8.3% / 1.83 / 122 | 8.8% / 1.24 / 124 | 2.2% / 0.59 / 127 | 7.9% / 0.92 / 136 |
| 67 | -0.5% / -0.07 / 121 | 5.1% / 1.43 / 104 | 1.4% / 0.26 / 96 | 3.2% / 0.92 / 109 | 13.8% / 1.73 / 105 |
| 68 | 1.6% / 0.35 / 151 | 0.2% / 0.09 / 134 | -0.3% / -0.03 / 126 | 4.9% / 1.76 / 136 | 10.4% / 1.78 / 120 |
| 69 | -0.5% / -0.10 / 116 | 5.2% / 1.45 / 107 | 3.0% / 0.45 / 105 | 4.5% / 1.34 / 108 | 8.1% / 1.22 / 96 |
| 70 | -0.0% / 0.02 / 129 | 4.7% / 1.36 / 108 | -0.6% / -0.10 / 96 | 3.0% / 0.96 / 111 | 12.0% / 1.74 / 106 |
| 71 | -0.5% / -0.07 / 121 | 5.1% / 1.43 / 104 | 1.4% / 0.26 / 96 | 2.8% / 0.80 / 110 | 13.4% / 1.70 / 105 |
| 72 | 0.8% / 0.16 / 228 | 7.7% / 1.81 / 180 | -1.1% / -0.12 / 179 | 8.0% / 1.99 / 178 | 9.8% / 1.21 / 185 |
| 73 | 1.5% / 0.29 / 168 | 5.5% / 1.30 / 150 | 10.1% / 1.16 / 157 | 1.8% / 0.53 / 145 | 4.9% / 0.63 / 172 |
| 74 | -0.4% / -0.08 / 116 | 5.2% / 1.45 / 107 | 3.0% / 0.45 / 105 | 4.1% / 1.21 / 109 | 8.1% / 1.21 / 96 |
| 75 | 0.2% / 0.07 / 190 | 9.8% / 1.94 / 161 | -0.8% / -0.04 / 164 | 6.5% / 1.34 / 166 | 11.7% / 1.25 / 165 |
| 76 | -1.5% / -0.40 / 79 | 6.4% / 2.00 / 64 | 6.6% / 1.19 / 82 | 1.3% / 0.62 / 61 | 2.9% / 0.65 / 69 |
| 77 | -0.2% / -0.01 / 120 | 4.2% / 1.27 / 99 | 0.0% / 0.03 / 81 | 2.2% / 0.78 / 102 | 11.4% / 1.79 / 93 |
| 78 | -1.1% / -0.36 / 201 | -0.9% / -0.33 / 185 | 1.5% / 0.38 / 182 | 6.0% / 2.06 / 177 | 11.3% / 2.05 / 156 |
| 79 | -0.3% / -0.04 / 72 | 1.2% / 0.46 / 65 | 10.9% / 1.71 / 75 | 1.5% / 0.62 / 53 | 5.6% / 0.80 / 73 |
| 80 | -2.2% / -0.34 / 133 | 9.9% / 2.32 / 115 | -1.4% / -0.19 / 110 | 3.8% / 1.13 / 114 | 12.1% / 1.52 / 110 |
| 81 | -0.7% / -0.35 / 79 | 2.1% / 1.05 / 73 | 1.3% / 0.39 / 73 | 2.6% / 1.33 / 79 | 4.8% / 1.49 / 58 |
| 82 | -1.1% / -0.39 / 162 | -0.5% / -0.19 / 141 | 1.6% / 0.43 / 129 | 6.0% / 2.36 / 141 | 8.7% / 1.86 / 120 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_2eda` | 9 | 0.84 | 0.75/0.93 | 0.57/0.86 |
| 1 | `cfg_0f40` | 8 | 0.86 | 0.77/0.77 | 0.76/0.77 |
| 2 | `cfg_1bc8` | 7 | 0.88 | 0.91/0.95 | 0.82/0.89 |
| 3 | `cfg_b053` | 15 | 0.81 | 0.88/0.93 | 0.79/0.88 |
| 4 | `cfg_ff24` | 3 | 0.91 | 0.93/0.95 | 0.91/0.93 |
| 5 | `cfg_9c28` | 7 | 0.81 | 0.88/0.92 | 0.90/0.90 |
| 6 | `cfg_73e8` | 6 | 0.88 | 0.91/0.98 | 0.85/0.95 |
| 7 | `cfg_343e` | 7 | 0.83 | 0.88/0.91 | 0.78/0.83 |
| 8 | `cfg_1353` | 20 | 0.81 | 0.85/0.93 | 0.61/0.79 |
| 9 | `cfg_0776` | 8 | 0.86 | 0.93/0.95 | 0.89/0.90 |
| 10 | `cfg_cbe2` | 4 | 0.81 | 0.84/0.86 | 0.69/0.71 |
| 11 | `cfg_d196` | 16 | 0.86 | 0.90/0.95 | 0.86/0.93 |
| 12 | `cfg_5c69` | 2 | 0.82 | 0.80/0.80 | 0.76/0.76 |
| 13 | `cfg_fb16` | 9 | 0.88 | 0.82/0.94 | 0.65/0.87 |
| 14 | `cfg_6ad2` | 12 | 0.84 | 0.88/0.93 | 0.79/0.87 |
| 15 | `cfg_c3d1` | 8 | 0.90 | 0.96/0.97 | 0.93/0.94 |
| 16 | `cfg_1b2f` | 4 | 0.96 | 0.96/0.97 | 0.92/0.92 |
| 17 | `cfg_4c92` | 6 | 0.82 | 0.85/0.99 | 0.91/0.99 |
| 18 | `cfg_473b` | 6 | 0.80 | 0.89/0.95 | 0.85/0.96 |
| 19 | `cfg_be1b` | 3 | 0.90 | 0.91/0.94 | 0.91/0.95 |
| 20 | `cfg_79e0` | 3 | 0.97 | 0.99/0.99 | 0.97/0.98 |
| 21 | `cfg_69be` | 6 | 0.84 | 0.90/0.98 | 0.86/0.94 |
| 22 | `cfg_c4d3` | 7 | 0.88 | 0.89/0.95 | 0.70/0.86 |
| 23 | `cfg_2f08` | 2 | 0.91 | 0.95/0.95 | 0.95/0.95 |
| 24 | `cfg_ab7c` | 6 | 0.84 | 0.87/0.99 | 0.83/0.99 |
| 25 | `cfg_797f` | 3 | 0.83 | 0.93/0.95 | 0.88/0.93 |
| 26 | `cfg_3781` | 4 | 0.98 | 0.99/0.99 | 0.93/0.93 |
| 27 | `cfg_39f5` | 1 | n/a | n/a/n/a | n/a/n/a |
| 28 | `cfg_5e5b` | 5 | 0.90 | 0.95/0.97 | 0.87/0.94 |
| 29 | `cfg_3dce` | 2 | 0.94 | 0.94/0.94 | 0.78/0.78 |
| 30 | `cfg_c7c9` | 5 | 0.88 | 0.86/0.91 | 0.87/0.91 |
| 31 | `cfg_82eb` | 2 | 0.90 | 0.87/0.87 | 0.83/0.83 |
| 32 | `cfg_599d` | 1 | n/a | n/a/n/a | n/a/n/a |
| 33 | `cfg_5c1b` | 1 | n/a | n/a/n/a | n/a/n/a |
| 34 | `cfg_705e` | 8 | 0.94 | 0.96/0.98 | 0.94/0.96 |
| 35 | `cfg_5e28` | 2 | 1.00 | 1.00/1.00 | 1.00/1.00 |
| 36 | `cfg_74f5` | 6 | 0.94 | 0.96/0.99 | 0.94/0.95 |
| 37 | `cfg_6a43` | 3 | 0.81 | 0.85/0.86 | 0.79/0.81 |
| 38 | `cfg_e945` | 2 | 0.85 | 0.88/0.88 | 0.84/0.84 |
| 39 | `cfg_fbe9` | 4 | 0.92 | 0.94/0.97 | 0.91/0.92 |
| 40 | `cfg_d130` | 3 | 0.90 | 0.91/0.93 | 0.91/0.91 |
| 41 | `cfg_bbbd` | 2 | 0.90 | 0.85/0.85 | 0.83/0.83 |
| 42 | `cfg_d726` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 5.250e-04 over 2808 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 227.0, participation ratio 5.3, 95%-variance components 65 (rank bound T = 1259); raw grid 2808; raw + known prior 100836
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

- Indicators run on ALL-HOURS bars of the entry size (CME Globex, anchored at 18:00 NY, as TradingView draws them); the 15m Donchian-trendline filter runs on all-hours 15m bars built from the entry bars, and its value is used only once its bar has closed (nominal close <= the entry bar's close). A bar is a day-session bar only if every minute in it is.
- Linreg entry: the close crosses above the upper band (lr_band standard deviations) of ParkF's lr_length-bar regression channel, rebuilt at every bar close from the last lr_length closes (the script draws it on the last bar only, so this is its live behaviour).
- Trendline entry: the close crosses above a falling line through two consecutive pivot highs of ParkF's primary (25-bar) or secondary (10-bar) trendlines (pivot source: high if close > open[1], else low), drawn when the second pivot is confirmed and live until its segment ends (50 / 25 bars of the confirmation bar's spacing after the pivot), log-price interpolation in time.
- Filters: the decision bar closes above the session VWAP (hlc3, from 18:00 NY) and the last closed 15m bar's Donchian-trendline signal (zard96, length 60) is a long entry not yet followed by its exit. Fill window from the session open until 30 minutes before the close. Long only.
- Decision at bar k's close while flat, fill at bar k+1's open (a day-session bar of the same session) with market slippage. Flat only at a bar close: an exit signal at bar j fills at j+1's open and the next decision can be j+1; after a stop at bar s the next decision can be s.
- Exit: the close falls below the Chandelier long stop of the previous bar (highest close of 22 bars - ce_mult x ATR(22), everget), at the next open; optional stop = fill-bar open - k x ATR(14) at the decision bar, live intrabar, fills at the worse of open and stop; everything is closed at the session's last day-session bar close.
- Long only: P&L = (exit fill - entry fill) x quantity - commissions; sizing is the mean-reversion funnel's (as many whole contracts as equity covers at full contract value, unlevered, compounding).
- Every config's trades are re-derived by an independent bar-by-bar reference loop (src/experiments/lt_integrity.py) and must match exactly; the indicator ports are checked against literal Pine-loop translations by unit tests and the look-ahead truncation test.
- Sharpe: daily session-close mark-to-market returns over every trading day (flat days = 0), sqrt(252) annualization, rf = 0, idle cash earns 0.
- Look-ahead truncation test: 40 sampled configs x 3 cut points, failures: 0

## Futures data and execution

- Data: Databento GLBX.MDP3 ohlcv-1m continuous front month by volume (<ROOT>.v.0), built by scripts/build_futures_data.py.
- Rolls: difference back-adjusted at each instrument change (Databento rolls at 00:00 UTC; the 1-minute step there is taken as the roll spread). Point moves are preserved; pre-roll price levels are not real traded prices.
- Session: trades only in each root's day session (src/data/futures.py SESSIONS: NYSE 09:30-16:00 NY for equity indexes, 09:00-14:30 NY for crude, 08:20-13:30 NY for gold, 08:20-15:00 NY for FX and Treasuries; sessions under 5% of normal volume are skipped), on NYSE trading days. Unlike the other families, the indicators also see the overnight Globex bars (the strategy is read off a full-session TradingView chart).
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
- All lengths count bars of the config's timeframe over ALL-HOURS bars across sessions; the script's and the brief's fixed settings (trendline pivots 25 / 10, Donchian 60 on 15m, Chandelier 22) are reused unchanged on every market and on 15m bars.
- ParkF's trendlines live in time (xloc.bar_time): a line's value is interpolated in log price over wall-clock time, while TradingView draws it across bar slots, so across the daily break or a weekend the drawn line and this one can differ.
- The regression channel and the trendlines are rebuilt as live (the script draws the channel on the last bar only); a break is judged against the channel / line as it stood at each bar's close.
- Sizing ignores the stop distance (full equity per trade, as in the other families), so the stops change the exit, not the position size.
