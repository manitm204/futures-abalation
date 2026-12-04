# Screening funnel -- lt_nq_v1 (development stages only)

- Code: `b787b43e4447` (dirty working tree: True, diff sha256 `7077d5e06d4f`)
- Config: `configs/funnel/lt_funnel_nq_v1.yaml` sha256 `30de6132a407f2a6`; seed 2026120210
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'NQ': '2026-10-16', 'ES': '2026-10-16'}
- Frozen manifest sha256: `d3bd6d4610f5a841` (354 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- Linreg & Trendlines itself has not been scored on NQ 2023-2024. NQ 2023-2024 gated many other families (mean reversion, noise band, squeeze, NR-N, Donchian, MA crossover, Trendline Hedge and more) and the researcher has read those results. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No Linreg & Trendlines metrics have been computed on NQ 2025+. Other families were scored there (the Trendline Hedge NQ picks among them), so the researcher has seen how that period treated intraday trend following.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 2808 | 2808 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 2808 | 2808 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 2808 | 2808 | 0 | 0 |  | 2784 | 100.00 | 100.00 |  |
| 3 performance & risk | hard_gate | 2808 | 1338 | 1470 | 0 |  | 0 | 47.65 | 47.65 |  |
| 4 parameter stability | hard_gate | 1338 | 1338 | 0 | 0 |  | 0 | 47.65 | 100.00 |  |
| 5 time stability | hard_gate | 1338 | 1338 | 0 | 0 |  | 850 | 47.65 | 100.00 |  |
| 6 deduplication | dedup | 1338 | 354 |  |  | 984 |  | 12.61 | 26.46 | best 2 per cluster |
| 7 execution stress | hard_gate | 354 | 354 | 0 | 0 |  | 1 | 12.61 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 354 |  |  |  |  |  |  |  | diagnostic only: unverified: 354 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s3:hard_reject:net_return | 93 |
| s3:hard_reject:sharpe | 1470 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | signal/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_2f73` | timeframe=5min, setups=both, lr_length=50, lr_band=2.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 312/221/131 | 664 | 64.4% | 10.5% | 1.66 | -4.2% | 140 | 1.52 | 18.6% | 332.3 | 7/7 | 1.00 | 1.49 | 0.18 | 5 | 41.5% | 0.33 | 0.27 | 61.1% | 58.1% | 65.8% | 59.9%/53.4% | 11.4 (interpolated) | pass | 0.910 (unverified) | 0.40 |
| 2 | `cfg_ddc0` | timeframe=5min, setups=both, lr_length=50, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 329/225/138 | 692 | 68.6% | 11.0% | 1.70 | -4.9% | 140 | 1.52 | 19.1% | 347.7 | 7/7 | 1.00 | 1.47 | 0.23 | 5 | 44.8% | 0.33 | 0.28 | 64.2% | 58.1% | 68.8% | 59.7%/53.8% | 11.4 (interpolated) | pass | 0.925 (unverified) | 0.51 |
| 3 | `cfg_4738` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=3.0 | 339/44/28 | 411 | 37.8% | 6.6% | 1.69 | -2.9% | 190 | 1.71 | 8.6% | 207.0 | 6/6 | 1.00 | 1.40 | 0.30 | 5 | 23.1% | 0.38 | 0.26 | 36.0% | 34.5% | 32.0% | 34.3%/31.0% | 11.7 (interpolated) | pass | 0.925 (unverified) | 0.96 |
| 4 | `cfg_5d3a` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=1.5 | 336/90/273 | 699 | 45.7% | 7.8% | 1.74 | -3.1% | 207 | 1.56 | 11.4% | 350.2 | 5/5 | 1.00 | 1.41 | 0.33 | 5 | 27.9% | 0.33 | 0.27 | 43.7% | 37.9% | 39.0% | 42.7%/37.6% | 8.7 (interpolated) | pass | 0.943 (unverified) | 0.75 |
| 5 | `cfg_4459` | timeframe=5min, setups=both, lr_length=50, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=3.0 | 175/282/195 | 652 | 68.7% | 11.0% | 1.66 | -5.0% | 140 | 1.51 | 21.5% | 326.1 | 6/6 | 1.00 | 1.54 | 0.12 | 5 | 44.6% | 0.32 | 0.25 | 66.3% | 62.2% | 71.1% | 62.0%/53.1% | 12.2 (interpolated) | pass | 0.909 (unverified) | 0.27 |
| 6 | `cfg_ed37` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=3.0 | 344/44/29 | 417 | 38.7% | 6.8% | 1.70 | -2.8% | 190 | 1.72 | 8.6% | 210.3 | 6/6 | 1.00 | 1.35 | 0.36 | 5 | 24.2% | 0.37 | 0.27 | 36.7% | 35.0% | 33.8% | 35.4%/31.2% | 11.7 (interpolated) | pass | 0.929 (unverified) | 0.90 |
| 7 | `cfg_6af6` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=1.5 | 323/88/270 | 681 | 45.7% | 7.8% | 1.75 | -3.1% | 207 | 1.57 | 11.2% | 341.2 | 5/5 | 1.00 | 1.47 | 0.29 | 5 | 27.2% | 0.34 | 0.27 | 43.3% | 38.4% | 35.3% | 42.8%/36.3% | 8.9 (interpolated) | pass | 0.948 (unverified) | 0.89 |
| 8 | `cfg_ec74` | timeframe=5min, setups=both, lr_length=50, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=3.0 | 154/234/177 | 565 | 65.5% | 10.6% | 1.65 | -3.9% | 142 | 1.58 | 19.3% | 281.4 | 6/6 | 1.00 | 1.48 | 0.17 | 5 | 41.6% | 0.33 | 0.25 | 61.7% | 59.1% | 63.1% | 59.8%/50.6% | 13.3 (interpolated) | pass | 0.908 (unverified) | 0.46 |
| 9 | `cfg_3d85` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=1.5 | 175/165/320 | 660 | 49.8% | 8.4% | 1.60 | -3.6% | 207 | 1.54 | 14.6% | 330.1 | 6/6 | 1.00 | 1.52 | 0.08 | 5 | 30.4% | 0.33 | 0.33 | 47.1% | 45.1% | 53.5% | 47.1%/42.4% | 9.7 (interpolated) | pass | 0.904 (unverified) | 0.74 |
| 10 | `cfg_f34b` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=1.5 | 167/161/319 | 647 | 49.9% | 8.4% | 1.61 | -3.6% | 201 | 1.56 | 14.5% | 323.5 | 6/6 | 1.00 | 1.50 | 0.11 | 5 | 29.6% | 0.35 | 0.33 | 47.5% | 45.3% | 48.8% | 46.2%/42.9% | 9.8 (interpolated) | pass | 0.907 (unverified) | 0.87 |
| 11 | `cfg_55bd` | timeframe=5min, setups=linreg, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=3.0 | 284/27/19 | 330 | 33.0% | 5.9% | 1.62 | -3.0% | 244 | 1.80 | 7.5% | 166.5 | 6/6 | 1.00 | 1.29 | 0.32 | 5 | 21.9% | 0.32 | 0.29 | 31.5% | 29.4% | 28.3% | 29.9%/25.3% | 12.7 (interpolated) | pass | 0.897 (unverified) | 1.07 |
| 12 | `cfg_ef6c` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=1.5 | 87/270/488 | 845 | 55.9% | 9.3% | 1.55 | -3.2% | 105 | 1.43 | 20.6% | 425.0 | 6/6 | 1.00 | 1.50 | 0.05 | 5 | 38.7% | 0.31 | 0.29 | 53.4% | 47.5% | 63.9% | 52.9%/46.2% | 8.1 (interpolated) | pass | 0.864 (unverified) | 0.64 |
| 13 | `cfg_c225` | timeframe=5min, setups=both, lr_length=50, lr_band=2.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=3.0 | 165/277/190 | 632 | 64.1% | 10.4% | 1.59 | -4.8% | 166 | 1.51 | 20.9% | 314.6 | 6/6 | 1.00 | 1.44 | 0.15 | 5 | 40.6% | 0.33 | 0.27 | 60.1% | 56.5% | 68.0% | 59.7%/50.1% | 11.9 (interpolated) | pass | 0.879 (unverified) | 0.30 |
| 14 | `cfg_7f6b` | timeframe=5min, setups=both, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=1.5 | 71/232/393 | 696 | 50.3% | 8.5% | 1.54 | -3.5% | 109 | 1.47 | 17.7% | 351.1 | 4/4 | 1.00 | 1.51 | 0.03 | 5 | 32.2% | 0.33 | 0.30 | 47.7% | 43.5% | 53.4% | 46.1%/40.0% | 8.9 (interpolated) | pass | 0.861 (unverified) | 0.33 |
| 15 | `cfg_a66a` | timeframe=5min, setups=linreg, lr_length=50, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=3.0 | 144/215/165 | 524 | 61.9% | 10.1% | 1.60 | -4.4% | 144 | 1.60 | 18.3% | 262.4 | 6/6 | 1.00 | 1.43 | 0.18 | 5 | 39.0% | 0.33 | 0.27 | 57.8% | 53.5% | 59.2% | 54.2%/48.5% | 13.5 (interpolated) | pass | 0.884 (unverified) | 0.56 |
| 16 | `cfg_327f` | timeframe=5min, setups=linreg, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=3.0 | 283/27/19 | 329 | 32.0% | 5.7% | 1.59 | -3.0% | 244 | 1.79 | 7.4% | 164.8 | 6/6 | 1.00 | 1.33 | 0.26 | 5 | 20.8% | 0.33 | 0.30 | 30.0% | 28.3% | 25.9% | 28.8%/24.6% | 12.5 (interpolated) | pass | 0.884 (unverified) | 1.07 |
| 17 | `cfg_cfe6` | timeframe=5min, setups=both, lr_length=50, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=1.5 | 82/179/382 | 643 | 49.6% | 8.4% | 1.50 | -4.6% | 123 | 1.50 | 15.9% | 322.0 | 5/5 | 1.00 | 1.45 | 0.05 | 5 | 32.3% | 0.33 | 0.32 | 47.4% | 45.6% | 41.7% | 46.8%/41.2% | 9.9 (interpolated) | pass | 0.841 (unverified) | 0.62 |
| 18 | `cfg_4128` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=1.5 | 126/93/220 | 439 | 40.9% | 7.1% | 1.57 | -2.6% | 157 | 1.69 | 10.5% | 219.8 | 6/6 | 1.00 | 1.39 | 0.17 | 5 | 25.0% | 0.35 | 0.36 | 39.0% | 37.1% | 33.9% | 37.7%/34.3% | 12.0 (interpolated) | pass | 0.897 (unverified) | 0.93 |
| 19 | `cfg_1b7f` | timeframe=5min, setups=both, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=1.5 | 174/188/358 | 720 | 48.4% | 8.2% | 1.53 | -3.5% | 128 | 1.46 | 16.3% | 363.6 | 5/5 | 1.00 | 1.51 | 0.02 | 5 | 32.7% | 0.30 | 0.31 | 45.0% | 41.0% | 49.2% | 42.8%/37.1% | 8.5 (interpolated) | pass | 0.853 (unverified) | 0.42 |
| 20 | `cfg_b667` | timeframe=5min, setups=both, lr_length=50, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=3.0 | 484/87/51 | 622 | 43.6% | 7.5% | 1.49 | -4.1% | 204 | 1.51 | 11.8% | 312.0 | 6/6 | 1.00 | 1.33 | 0.17 | 5 | 26.2% | 0.37 | 0.29 | 38.4% | 35.4% | 38.8% | 38.1%/32.8% | 8.9 (interpolated) | pass | 0.822 (unverified) | 0.74 |
| 21 | `cfg_3b12` | timeframe=5min, setups=both, lr_length=50, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=1.5 | 90/234/446 | 770 | 59.2% | 9.8% | 1.61 | -4.3% | 107 | 1.48 | 18.6% | 386.5 | 5/5 | 1.00 | 1.55 | 0.06 | 5 | 39.2% | 0.31 | 0.29 | 52.0% | 50.0% | 51.3% | 51.6%/47.9% | 9.6 (interpolated) | pass | 0.899 (unverified) | 0.42 |
| 22 | `cfg_b16f` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 361/254/142 | 757 | 53.8% | 9.0% | 1.47 | -4.2% | 102 | 1.40 | 21.4% | 383.0 | 8/8 | 1.00 | 1.44 | 0.03 | 5 | 36.1% | 0.30 | 0.30 | 50.9% | 49.0% | 60.8% | 51.6%/47.6% | 9.0 (interpolated) | pass | 0.804 (unverified) | 0.95 |
| 23 | `cfg_5a28` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=1.5 | 129/94/223 | 446 | 40.0% | 7.0% | 1.53 | -2.6% | 157 | 1.66 | 10.6% | 223.9 | 6/6 | 1.00 | 1.40 | 0.13 | 5 | 24.8% | 0.34 | 0.36 | 37.9% | 36.0% | 36.0% | 37.0%/33.8% | 11.4 (interpolated) | pass | 0.878 (unverified) | 0.87 |
| 24 | `cfg_a73b` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 246/176/113 | 535 | 40.8% | 7.1% | 1.45 | -4.7% | 147 | 1.48 | 14.0% | 268.2 | 6/6 | 1.00 | 1.41 | 0.03 | 5 | 26.9% | 0.29 | 0.34 | 38.5% | 36.5% | 45.4% | 38.8%/32.7% | 10.1 (interpolated) | pass | 0.800 (unverified) | 0.50 |
| 25 | `cfg_422a` | timeframe=15min, setups=linreg, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 12/180/248 | 440 | 52.6% | 8.8% | 1.52 | -5.7% | 182 | 1.57 | 15.4% | 222.4 | 4/4 | 1.00 | 1.06 | 0.45 | 5 | 26.0% | 0.51 | 0.35 | 49.5% | 47.6% | 23.8% | 46.6%/38.5% | 14.5 (interpolated) | pass | 0.855 (unverified) | 0.33 |
| 26 | `cfg_ab37` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=1.5 | 190/214/426 | 830 | 51.9% | 8.7% | 1.53 | -3.8% | 129 | 1.43 | 18.5% | 417.7 | 7/7 | 1.00 | 1.48 | 0.05 | 5 | 36.8% | 0.27 | 0.31 | 48.5% | 43.6% | 55.3% | 48.7%/40.9% | 7.8 (interpolated) | pass | 0.849 (unverified) | 0.69 |
| 27 | `cfg_258f` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=secondary, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=3.0 | 339/248/133 | 720 | 52.4% | 8.8% | 1.45 | -4.2% | 123 | 1.40 | 20.8% | 364.8 | 8/8 | 1.00 | 1.39 | 0.06 | 5 | 33.7% | 0.33 | 0.31 | 49.8% | 47.7% | 62.6% | 50.0%/44.4% | 9.2 (interpolated) | pass | 0.792 (unverified) | 0.97 |
| 28 | `cfg_37ac` | timeframe=15min, setups=linreg, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=off, ce_mult=4.0, stop=1.5 | 12/181/251 | 444 | 51.8% | 8.7% | 1.49 | -5.7% | 182 | 1.56 | 15.5% | 224.3 | 4/4 | 1.00 | 1.11 | 0.38 | 5 | 25.1% | 0.52 | 0.36 | 49.3% | 47.6% | 24.4% | 46.1%/37.8% | 14.4 (interpolated) | pass | 0.841 (unverified) | 0.33 |
| 29 | `cfg_e184` | timeframe=5min, setups=both, lr_length=50, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=1.5 | 388/108/351 | 847 | 46.2% | 7.9% | 1.54 | -3.6% | 137 | 1.44 | 13.2% | 425.4 | 5/5 | 1.00 | 1.41 | 0.14 | 5 | 30.2% | 0.30 | 0.30 | 43.2% | 38.0% | 32.0% | 42.6%/35.9% | 7.2 (interpolated) | pass | 0.855 (unverified) | 0.37 |
| 30 | `cfg_a107` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 221/165/96 | 482 | 38.4% | 6.7% | 1.44 | -3.9% | 142 | 1.52 | 12.9% | 240.6 | 6/6 | 1.00 | 1.36 | 0.09 | 5 | 26.6% | 0.28 | 0.36 | 36.3% | 33.5% | 40.5% | 35.6%/29.1% | 10.5 (interpolated) | pass | 0.804 (unverified) | 0.43 |
| 31 | `cfg_7997` | timeframe=5min, setups=both, lr_length=50, lr_band=1.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=1.5 | 212/250/495 | 957 | 52.9% | 8.9% | 1.54 | -4.2% | 130 | 1.39 | 19.6% | 479.8 | 5/5 | 1.00 | 1.30 | 0.24 | 5 | 34.5% | 0.35 | 0.30 | 48.3% | 43.4% | 39.0% | 49.2%/42.7% | 7.2 (interpolated) | pass | 0.853 (unverified) | 0.34 |
| 32 | `cfg_1078` | timeframe=5min, setups=both, lr_length=200, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=1.5 | 205/241/467 | 913 | 52.4% | 8.8% | 1.51 | -3.2% | 96 | 1.39 | 19.7% | 462.0 | 6/6 | 1.00 | 1.42 | 0.09 | 5 | 35.1% | 0.33 | 0.28 | 48.4% | 44.1% | 48.0% | 47.4%/42.3% | 7.5 (interpolated) | pass | 0.837 (unverified) | 0.50 |
| 33 | `cfg_1061` | timeframe=5min, setups=both, lr_length=50, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=1.5 | 202/245/494 | 941 | 52.2% | 8.8% | 1.52 | -4.0% | 129 | 1.39 | 19.3% | 471.8 | 5/5 | 1.00 | 1.26 | 0.26 | 5 | 34.7% | 0.34 | 0.30 | 47.3% | 43.1% | 38.5% | 48.0%/41.8% | 7.2 (interpolated) | pass | 0.843 (unverified) | 0.52 |
| 34 | `cfg_a28b` | timeframe=5min, setups=both, lr_length=200, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=1.5 | 83/287/511 | 881 | 54.6% | 9.1% | 1.50 | -2.9% | 73 | 1.40 | 21.1% | 445.0 | 5/5 | 1.00 | 1.51 | -0.01 | 5 | 33.0% | 0.39 | 0.26 | 50.5% | 46.8% | 54.4% | 49.5%/44.1% | 7.8 (interpolated) | pass | 0.832 (unverified) | 0.46 |
| 35 | `cfg_3c57` | timeframe=5min, setups=both, lr_length=50, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=3.0 | 491/89/52 | 632 | 44.6% | 7.7% | 1.48 | -3.9% | 204 | 1.51 | 11.9% | 317.8 | 6/6 | 1.00 | 1.28 | 0.20 | 5 | 27.2% | 0.36 | 0.29 | 41.6% | 37.6% | 38.9% | 38.7%/33.8% | 8.9 (interpolated) | pass | 0.816 (unverified) | 0.71 |
| 36 | `cfg_5f6b` | timeframe=5min, setups=both, lr_length=50, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=1.5 | 374/105/353 | 832 | 43.8% | 7.5% | 1.51 | -3.8% | 137 | 1.43 | 13.1% | 416.1 | 5/5 | 1.00 | 1.44 | 0.06 | 5 | 26.0% | 0.35 | 0.31 | 38.5% | 34.0% | 31.2% | 38.7%/34.4% | 7.0 (interpolated) | pass | 0.833 (unverified) | 0.48 |
| 37 | `cfg_baf6` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=3.0 | 186/318/207 | 711 | 58.6% | 9.7% | 1.47 | -4.3% | 105 | 1.41 | 24.0% | 359.4 | 7/7 | 1.00 | 1.47 | -0.00 | 5 | 40.9% | 0.30 | 0.28 | 55.4% | 52.2% | 67.2% | 54.8%/49.9% | 9.9 (interpolated) | pass | 0.803 (unverified) | 0.66 |
| 38 | `cfg_77e5` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=3.0 | 128/230/149 | 507 | 45.1% | 7.7% | 1.48 | -5.4% | 147 | 1.49 | 16.0% | 254.3 | 5/5 | 1.00 | 1.45 | 0.03 | 5 | 31.7% | 0.27 | 0.32 | 42.8% | 39.5% | 48.8% | 41.7%/34.6% | 11.2 (interpolated) | pass | 0.819 (unverified) | 0.31 |
| 39 | `cfg_254d` | timeframe=5min, setups=linreg, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 174/84/60 | 318 | 39.0% | 6.8% | 1.50 | -2.6% | 149 | 1.75 | 10.8% | 159.5 | 7/7 | 1.00 | 1.39 | 0.11 | 5 | 25.0% | 0.34 | 0.37 | 37.4% | 35.3% | 34.5% | 36.4%/32.6% | 15.5 (interpolated) | pass | 0.861 (unverified) | 1.04 |
| 40 | `cfg_895b` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=3.0 | 184/316/205 | 705 | 56.8% | 9.4% | 1.43 | -4.3% | 145 | 1.40 | 23.8% | 357.0 | 7/7 | 1.00 | 1.42 | 0.01 | 5 | 36.6% | 0.32 | 0.29 | 54.0% | 49.7% | 67.5% | 53.6%/49.0% | 9.7 (interpolated) | pass | 0.777 (unverified) | 0.75 |
| 41 | `cfg_2745` | timeframe=5min, setups=both, lr_length=200, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=1.5 | 60/157/288 | 505 | 41.3% | 7.2% | 1.46 | -3.2% | 120 | 1.53 | 13.8% | 255.1 | 4/4 | 1.00 | 1.33 | 0.13 | 5 | 29.8% | 0.28 | 0.32 | 39.0% | 35.7% | 34.4% | 37.6%/31.7% | 10.4 (interpolated) | pass | 0.809 (unverified) | 0.31 |
| 42 | `cfg_ea91` | timeframe=5min, setups=linreg, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=3.0 | 174/84/60 | 318 | 37.4% | 6.6% | 1.45 | -2.8% | 149 | 1.72 | 10.8% | 159.6 | 7/7 | 1.00 | 1.35 | 0.11 | 5 | 23.8% | 0.35 | 0.39 | 35.5% | 34.1% | 33.2% | 34.3%/30.6% | 15.1 (interpolated) | pass | 0.827 (unverified) | 1.04 |
| 43 | `cfg_97f9` | timeframe=15min, setups=both, lr_length=200, lr_band=1.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=3.0 | 461/365/64 | 890 | 75.4% | 11.9% | 1.42 | -6.4% | 172 | 1.33 | 28.2% | 451.4 | 5/5 | 1.00 | 1.16 | 0.26 | 5 | 53.3% | 0.29 | 0.36 | 69.8% | 62.6% | 37.3% | 65.9%/56.0% | 9.7 (interpolated) | pass | 0.768 (unverified) | 0.44 |
| 44 | `cfg_3448` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=3.0 | 157/258/176 | 591 | 53.3% | 8.9% | 1.43 | -4.2% | 105 | 1.45 | 21.2% | 299.5 | 7/7 | 1.00 | 1.29 | 0.14 | 5 | 33.8% | 0.36 | 0.28 | 49.5% | 46.3% | 46.1% | 49.8%/41.9% | 10.8 (interpolated) | pass | 0.781 (unverified) | 0.71 |
| 45 | `cfg_783d` | timeframe=5min, setups=both, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 302/220/118 | 640 | 44.3% | 7.6% | 1.32 | -5.2% | 96 | 1.38 | 18.5% | 324.4 | 6/6 | 1.00 | 1.31 | 0.01 | 5 | 26.2% | 0.39 | 0.34 | 40.1% | 37.6% | 47.5% | 41.0%/35.2% | 8.8 (interpolated) | pass | 0.692 (unverified) | 0.26 |
| 46 | `cfg_ad3b` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=3.0 | 158/258/178 | 594 | 53.9% | 9.0% | 1.44 | -4.3% | 105 | 1.46 | 21.3% | 300.8 | 7/7 | 1.00 | 1.36 | 0.08 | 5 | 33.9% | 0.37 | 0.28 | 50.2% | 46.4% | 45.3% | 50.8%/43.1% | 10.8 (interpolated) | pass | 0.791 (unverified) | 0.68 |
| 47 | `cfg_50ce` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 303/190/123 | 616 | 45.2% | 7.7% | 1.36 | -4.6% | 103 | 1.42 | 18.5% | 313.6 | 8/8 | 1.00 | 1.25 | 0.11 | 5 | 30.0% | 0.31 | 0.33 | 40.7% | 36.9% | 36.2% | 41.7%/35.8% | 9.0 (interpolated) | pass | 0.728 (unverified) | 1.05 |
| 48 | `cfg_b79c` | timeframe=15min, setups=linreg, lr_length=200, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=1.5 | 94/176/170 | 440 | 39.8% | 6.9% | 1.38 | -2.9% | 103 | 1.51 | 13.4% | 221.6 | 4/4 | 1.00 | 0.79 | 0.58 | 5 | 23.4% | 0.37 | 0.35 | 38.2% | 36.0% | 29.9% | 36.9%/32.3% | 11.7 (interpolated) | pass | 0.753 (unverified) | 0.33 |
| 49 | `cfg_c23f` | timeframe=15min, setups=linreg, lr_length=200, lr_band=1.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=1.5 | 94/176/170 | 440 | 39.8% | 6.9% | 1.38 | -2.9% | 103 | 1.51 | 13.4% | 221.6 | 4/4 | 1.00 | 0.79 | 0.58 | 5 | 23.4% | 0.37 | 0.35 | 38.2% | 36.0% | 29.9% | 37.0%/30.7% | 11.7 (interpolated) | pass | 0.753 (unverified) | 0.33 |
| 50 | `cfg_a30c` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=3.0 | 301/190/121 | 612 | 44.5% | 7.7% | 1.34 | -4.8% | 102 | 1.41 | 18.4% | 311.7 | 8/8 | 1.00 | 1.24 | 0.10 | 5 | 29.0% | 0.32 | 0.34 | 39.8% | 36.7% | 37.1% | 41.8%/35.3% | 8.9 (interpolated) | pass | 0.708 (unverified) | 1.08 |
| 51 | `cfg_6ab0` | timeframe=5min, setups=both, lr_length=200, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 369/272/145 | 786 | 49.7% | 8.4% | 1.34 | -3.8% | 127 | 1.34 | 21.8% | 399.7 | 7/7 | 1.00 | 1.32 | 0.02 | 5 | 35.8% | 0.28 | 0.30 | 46.9% | 42.8% | 50.1% | 46.0%/40.6% | 7.9 (interpolated) | pass | 0.709 (unverified) | 0.59 |
| 52 | `cfg_4141` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=3.0 | 400/82/32 | 514 | 30.5% | 5.5% | 1.35 | -3.5% | 130 | 1.47 | 9.2% | 256.2 | 5/5 | 1.00 | 1.43 | -0.08 | 5 | 21.0% | 0.28 | 0.42 | 28.2% | 25.5% | 29.6% | 27.7%/24.1% | 7.9 (interpolated) | pass | 0.731 (unverified) | 0.59 |
| 53 | `cfg_50ab` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=3.0 | 446/91/41 | 578 | 34.1% | 6.1% | 1.40 | -3.8% | 147 | 1.46 | 10.1% | 290.4 | 5/5 | 1.00 | 1.44 | -0.05 | 5 | 22.4% | 0.31 | 0.37 | 30.1% | 28.6% | 32.8% | 31.2%/27.1% | 7.8 (interpolated) | pass | 0.764 (unverified) | 0.69 |
| 54 | `cfg_9226` | timeframe=5min, setups=both, lr_length=200, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=3.0 | 182/333/217 | 732 | 53.4% | 8.9% | 1.32 | -4.2% | 105 | 1.35 | 24.0% | 370.5 | 6/6 | 1.00 | 1.31 | 0.02 | 5 | 35.7% | 0.33 | 0.27 | 49.5% | 46.4% | 56.1% | 49.7%/43.2% | 8.9 (interpolated) | pass | 0.693 (unverified) | 0.40 |
| 55 | `cfg_6b00` | timeframe=15min, setups=linreg, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 88/139/213 | 440 | 41.6% | 7.2% | 1.36 | -4.7% | 150 | 1.51 | 14.0% | 222.5 | 4/4 | 1.00 | 1.15 | 0.21 | 4 | 23.7% | 0.43 | 0.41 | 39.5% | 38.4% | 26.7% | 38.0%/33.3% | 12.0 (interpolated) | pass | 0.741 (unverified) | 0.08 |
| 56 | `cfg_9949` | timeframe=15min, setups=linreg, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=off, ce_mult=2.0, stop=1.5 | 89/140/215 | 444 | 41.6% | 7.2% | 1.36 | -4.7% | 150 | 1.51 | 14.1% | 224.2 | 4/4 | 1.00 | 1.18 | 0.18 | 4 | 23.0% | 0.45 | 0.41 | 39.7% | 38.6% | 27.0% | 37.8%/31.7% | 12.0 (interpolated) | pass | 0.741 (unverified) | 0.07 |
| 57 | `cfg_b83f` | timeframe=15min, setups=linreg, lr_length=200, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=3.0 | 369/327/49 | 745 | 65.5% | 10.6% | 1.40 | -7.9% | 212 | 1.35 | 24.5% | 378.8 | 5/5 | 1.00 | 1.27 | 0.13 | 5 | 41.8% | 0.31 | 0.33 | 62.1% | 59.5% | 35.9% | 60.5%/51.9% | 10.6 (interpolated) | pass | 0.751 (unverified) | 0.47 |
| 58 | `cfg_d87f` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=1.5 | 282/79/253 | 614 | 33.9% | 6.0% | 1.47 | -3.2% | 147 | 1.50 | 9.2% | 307.6 | 4/4 | 1.00 | 1.45 | 0.01 | 5 | 21.4% | 0.33 | 0.38 | 31.6% | 28.9% | 32.5% | 32.0%/26.3% | 7.6 (interpolated) | pass | 0.824 (unverified) | 0.69 |
| 59 | `cfg_afc1` | timeframe=5min, setups=both, lr_length=200, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=3.0 | 122/197/124 | 443 | 41.3% | 7.2% | 1.33 | -3.8% | 159 | 1.47 | 16.5% | 224.0 | 5/5 | 1.00 | 1.19 | 0.14 | 5 | 26.3% | 0.33 | 0.31 | 39.5% | 37.8% | 35.3% | 37.1%/30.2% | 11.9 (interpolated) | pass | 0.706 (unverified) | -0.17 |
| 60 | `cfg_eb82` | timeframe=5min, setups=both, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=3.0 | 297/216/117 | 630 | 42.7% | 7.4% | 1.27 | -5.2% | 96 | 1.37 | 18.3% | 319.2 | 6/6 | 1.00 | 1.27 | 0.00 | 5 | 24.7% | 0.41 | 0.35 | 38.6% | 36.0% | 47.0% | 38.1%/30.1% | 8.6 (interpolated) | pass | 0.649 (unverified) | 0.36 |
| 61 | `cfg_71c8` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=3.0 | 291/38/31 | 360 | 27.0% | 4.9% | 1.33 | -5.3% | 207 | 1.59 | 6.7% | 181.3 | 5/5 | 1.00 | 1.29 | 0.04 | 5 | 20.1% | 0.25 | 0.41 | 26.0% | 24.7% | 23.8% | 25.5%/22.4% | 10.4 (interpolated) | pass | 0.714 (unverified) | 0.72 |
| 62 | `cfg_480d` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=3.0 | 91/140/112 | 343 | 36.4% | 6.4% | 1.39 | -6.0% | 255 | 1.58 | 12.1% | 173.4 | 5/5 | 1.00 | 1.22 | 0.17 | 5 | 26.2% | 0.28 | 0.36 | 34.6% | 32.3% | 36.1% | 33.8%/28.7% | 13.6 (interpolated) | pass | 0.753 (unverified) | 0.41 |
| 63 | `cfg_22f0` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=1.5 | 143/140/304 | 587 | 33.1% | 5.9% | 1.30 | -3.8% | 147 | 1.45 | 11.8% | 292.5 | 5/5 | 1.00 | 1.46 | -0.16 | 5 | 22.0% | 0.29 | 0.41 | 28.4% | 26.5% | 36.9% | 28.9%/25.1% | 7.6 (interpolated) | pass | 0.691 (unverified) | 0.54 |
| 64 | `cfg_6471` | timeframe=5min, setups=both, lr_length=200, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=1.5 | 134/118/266 | 518 | 35.2% | 6.2% | 1.34 | -3.2% | 99 | 1.47 | 12.5% | 262.9 | 5/5 | 1.00 | 1.26 | 0.08 | 5 | 24.9% | 0.28 | 0.37 | 31.3% | 29.3% | 27.6% | 31.3%/27.0% | 8.9 (interpolated) | pass | 0.712 (unverified) | 0.34 |
| 65 | `cfg_495b` | timeframe=5min, setups=both, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=1.5 | 366/104/307 | 777 | 36.3% | 6.4% | 1.37 | -3.1% | 190 | 1.39 | 12.8% | 388.5 | 4/4 | 1.00 | 1.40 | -0.03 | 5 | 25.6% | 0.28 | 0.32 | 31.9% | 27.6% | 32.3% | 32.4%/28.1% | 6.4 (interpolated) | pass | 0.734 (unverified) | 0.28 |
| 66 | `cfg_2130` | timeframe=5min, setups=both, lr_length=200, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=1.5 | 131/117/266 | 514 | 35.1% | 6.2% | 1.33 | -3.2% | 99 | 1.47 | 12.4% | 261.1 | 5/5 | 1.00 | 1.24 | 0.09 | 5 | 24.6% | 0.29 | 0.37 | 31.2% | 29.2% | 28.1% | 31.0%/25.8% | 9.0 (interpolated) | pass | 0.707 (unverified) | 0.38 |
| 67 | `cfg_dd4d` | timeframe=15min, setups=both, lr_length=200, lr_band=1.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 268/334/339 | 941 | 68.3% | 11.0% | 1.41 | -4.4% | 172 | 1.34 | 26.0% | 478.7 | 4/4 | 1.00 | 0.90 | 0.51 | 5 | 42.3% | 0.38 | 0.39 | 62.4% | 54.9% | 39.1% | 61.2%/50.3% | 8.7 (interpolated) | pass | 0.768 (unverified) | 0.49 |
| 68 | `cfg_6751` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 172/93/86 | 351 | 28.5% | 5.2% | 1.22 | -5.5% | 250 | 1.50 | 10.0% | 177.2 | 6/6 | 1.00 | 1.30 | -0.09 | 5 | 18.3% | 0.30 | 0.44 | 26.6% | 25.5% | 29.3% | 26.7%/23.9% | 11.2 (interpolated) | pass | 0.604 (unverified) | 0.67 |
| 69 | `cfg_9b78` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=1.5 | 10/177/214 | 401 | 37.0% | 6.5% | 1.30 | -5.2% | 216 | 1.52 | 13.7% | 200.4 | 4/4 | 1.00 | 1.05 | 0.24 | 5 | 20.0% | 0.46 | 0.38 | 34.7% | 32.1% | 19.8% | 33.4%/25.0% | 11.2 (interpolated) | pass | 0.682 (unverified) | 0.49 |
| 70 | `cfg_bac5` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=1.5 | 10/177/213 | 400 | 37.2% | 6.5% | 1.30 | -5.2% | 216 | 1.53 | 13.7% | 199.9 | 4/4 | 1.00 | 1.06 | 0.24 | 5 | 20.2% | 0.46 | 0.38 | 34.9% | 32.4% | 20.0% | 32.0%/24.0% | 11.3 (interpolated) | pass | 0.688 (unverified) | 0.50 |
| 71 | `cfg_c24d` | timeframe=5min, setups=both, lr_length=100, lr_band=1.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=1.5 | 208/228/486 | 922 | 43.2% | 7.5% | 1.30 | -3.7% | 148 | 1.33 | 18.8% | 462.3 | 6/6 | 1.00 | 1.20 | 0.10 | 5 | 26.9% | 0.38 | 0.32 | 39.2% | 33.0% | 45.3% | 40.8%/36.7% | 6.1 (interpolated) | pass | 0.681 (unverified) | 0.22 |
| 72 | `cfg_e5f0` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=3.0 | 335/263/66 | 664 | 58.4% | 9.6% | 1.31 | -6.4% | 193 | 1.35 | 23.1% | 337.6 | 5/5 | 1.00 | 1.11 | 0.20 | 4 | 38.3% | 0.34 | 0.44 | 55.1% | 47.9% | 37.2% | 50.2%/40.3% | 10.3 (interpolated) | pass | 0.682 (unverified) | 0.15 |
| 73 | `cfg_8e79` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=3.0 | 126/224/148 | 498 | 39.4% | 6.9% | 1.34 | -5.0% | 252 | 1.44 | 15.7% | 248.9 | 5/5 | 1.00 | 1.35 | -0.01 | 5 | 26.9% | 0.29 | 0.35 | 36.4% | 33.6% | 41.7% | 36.0%/28.9% | 10.6 (interpolated) | pass | 0.712 (unverified) | 0.47 |
| 74 | `cfg_1fdd` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=1.5 | 60/179/332 | 571 | 35.3% | 6.2% | 1.33 | -4.1% | 248 | 1.45 | 13.0% | 286.3 | 4/4 | 1.00 | 1.40 | -0.07 | 5 | 24.2% | 0.30 | 0.39 | 32.3% | 29.1% | 41.9% | 31.7%/26.3% | 8.4 (interpolated) | pass | 0.714 (unverified) | 0.46 |
| 75 | `cfg_490b` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=2.0, stop=3.0 | 386/270/69 | 725 | 58.4% | 9.6% | 1.29 | -6.8% | 209 | 1.33 | 23.8% | 368.9 | 5/5 | 1.00 | 0.99 | 0.30 | 4 | 38.7% | 0.34 | 0.44 | 52.5% | 47.5% | 36.0% | 51.6%/39.8% | 9.5 (interpolated) | pass | 0.670 (unverified) | 0.26 |
| 76 | `cfg_3a8c` | timeframe=15min, setups=linreg, lr_length=200, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=3.0 | 184/384/102 | 670 | 64.7% | 10.5% | 1.27 | -9.8% | 240 | 1.32 | 26.9% | 341.1 | 6/6 | 0.83 | 1.13 | 0.14 | 5 | 35.3% | 0.39 | 0.39 | 61.6% | 59.2% | 39.2% | 61.2%/52.8% | 11.7 (interpolated) | pass | 0.646 (unverified) | 0.51 |
| 77 | `cfg_02c4` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 18/300/377 | 695 | 50.6% | 8.5% | 1.26 | -9.4% | 254 | 1.36 | 22.7% | 345.8 | 4/4 | 1.00 | 0.91 | 0.35 | 4 | 23.9% | 0.53 | 0.36 | 46.4% | 41.8% | 16.5% | 45.8%/37.5% | 8.7 (interpolated) | pass | 0.642 (unverified) | 0.69 |
| 78 | `cfg_2ef7` | timeframe=15min, setups=linreg, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=3.0 | 136/129/38 | 303 | 31.2% | 5.6% | 1.23 | -5.4% | 156 | 1.54 | 12.2% | 152.0 | 5/5 | 1.00 | 1.08 | 0.15 | 5 | 18.3% | 0.39 | 0.44 | 28.9% | 27.3% | 25.1% | 26.8%/21.8% | 12.9 (interpolated) | pass | 0.625 (unverified) | 0.47 |
| 79 | `cfg_6567` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=3.0 | 411/84/32 | 527 | 29.5% | 5.3% | 1.28 | -3.5% | 130 | 1.44 | 9.4% | 261.7 | 5/5 | 1.00 | 1.44 | -0.16 | 5 | 21.7% | 0.26 | 0.43 | 26.5% | 24.5% | 30.6% | 26.2%/23.1% | 7.6 (interpolated) | pass | 0.668 (unverified) | 0.42 |
| 80 | `cfg_f3f6` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=3.0 | 595/353/203 | 1151 | 74.5% | 11.8% | 1.33 | -7.8% | 199 | 1.28 | 31.4% | 581.1 | 7/7 | 1.00 | 1.03 | 0.30 | 5 | 51.0% | 0.32 | 0.40 | 69.3% | 63.8% | 70.6% | 65.6%/59.0% | 7.8 (interpolated) | pass | 0.701 (unverified) | 0.41 |
| 81 | `cfg_1a3f` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=3.0 | 680/378/224 | 1282 | 74.9% | 11.8% | 1.29 | -6.4% | 177 | 1.26 | 34.2% | 645.6 | 7/7 | 1.00 | 1.08 | 0.20 | 5 | 49.7% | 0.34 | 0.40 | 67.7% | 65.1% | 71.7% | 67.4%/57.7% | 7.2 (interpolated) | pass | 0.666 (unverified) | 0.52 |
| 82 | `cfg_9b84` | timeframe=5min, setups=both, lr_length=50, lr_band=1.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 386/283/148 | 817 | 45.7% | 7.8% | 1.26 | -5.0% | 148 | 1.31 | 21.5% | 410.5 | 6/6 | 1.00 | 1.22 | 0.05 | 5 | 27.3% | 0.34 | 0.34 | 41.4% | 37.8% | 48.7% | 43.1%/36.9% | 7.2 (interpolated) | pass | 0.643 (unverified) | -0.01 |
| 83 | `cfg_b596` | timeframe=5min, setups=both, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=1.5 | 353/102/307 | 762 | 34.8% | 6.2% | 1.32 | -3.2% | 190 | 1.38 | 12.7% | 378.7 | 4/4 | 1.00 | 1.36 | -0.04 | 5 | 24.2% | 0.29 | 0.33 | 30.7% | 26.1% | 31.7% | 30.9%/25.5% | 6.2 (interpolated) | pass | 0.692 (unverified) | 0.41 |
| 84 | `cfg_6332` | timeframe=5min, setups=both, lr_length=50, lr_band=1.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 402/285/157 | 844 | 44.0% | 7.6% | 1.21 | -4.8% | 150 | 1.29 | 21.9% | 424.2 | 6/6 | 1.00 | 1.21 | 0.01 | 5 | 26.3% | 0.34 | 0.34 | 40.1% | 34.0% | 49.1% | 42.7%/35.9% | 7.0 (interpolated) | pass | 0.596 (unverified) | 0.06 |
| 85 | `cfg_c041` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 362/325/785 | 1472 | 68.2% | 11.0% | 1.31 | -6.7% | 191 | 1.26 | 30.5% | 747.2 | 6/6 | 1.00 | 1.13 | 0.18 | 5 | 42.7% | 0.37 | 0.40 | 62.3% | 51.5% | 53.5% | 60.5%/49.9% | 5.8 (interpolated) | pass | 0.687 (unverified) | 0.22 |
| 86 | `cfg_7432` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=1.5 | 79/206/409 | 694 | 44.5% | 7.6% | 1.36 | -4.7% | 137 | 1.42 | 17.6% | 348.8 | 6/6 | 1.00 | 1.37 | -0.01 | 5 | 25.7% | 0.42 | 0.33 | 40.5% | 37.0% | 39.5% | 40.5%/35.6% | 8.2 (interpolated) | pass | 0.731 (unverified) | 0.77 |
| 87 | `cfg_954e` | timeframe=15min, setups=both, lr_length=200, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 320/384/415 | 1119 | 62.2% | 10.2% | 1.26 | -7.2% | 316 | 1.27 | 30.4% | 565.9 | 4/4 | 1.00 | 0.83 | 0.43 | 5 | 33.2% | 0.47 | 0.41 | 52.7% | 47.9% | 35.9% | 53.6%/44.9% | 7.0 (interpolated) | pass | 0.637 (unverified) | 0.45 |
| 88 | `cfg_48be` | timeframe=15min, setups=linreg, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=3.0 | 136/128/38 | 302 | 30.6% | 5.5% | 1.21 | -5.5% | 156 | 1.53 | 12.1% | 151.6 | 5/5 | 1.00 | 1.07 | 0.14 | 5 | 18.3% | 0.38 | 0.45 | 28.5% | 26.9% | 24.6% | 26.7%/19.4% | 12.8 (interpolated) | pass | 0.604 (unverified) | 0.47 |
| 89 | `cfg_7d9e` | timeframe=5min, setups=both, lr_length=100, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=1.5 | 200/223/486 | 909 | 41.5% | 7.2% | 1.26 | -3.6% | 148 | 1.32 | 18.5% | 455.3 | 6/6 | 1.00 | 1.12 | 0.14 | 5 | 26.0% | 0.37 | 0.33 | 36.3% | 30.7% | 43.0% | 39.0%/32.9% | 5.9 (interpolated) | pass | 0.642 (unverified) | 0.36 |
| 90 | `cfg_c3da` | timeframe=15min, setups=linreg, lr_length=200, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 208/296/280 | 784 | 58.4% | 9.6% | 1.34 | -5.2% | 234 | 1.34 | 22.3% | 398.0 | 4/4 | 1.00 | 0.75 | 0.59 | 5 | 36.4% | 0.32 | 0.37 | 53.8% | 49.9% | 33.1% | 53.1%/44.0% | 9.1 (interpolated) | pass | 0.715 (unverified) | 0.41 |
| 91 | `cfg_b9f2` | timeframe=15min, setups=both, lr_length=200, lr_band=1.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=none | 524/366/0 | 890 | 68.6% | 11.0% | 1.30 | -8.0% | 175 | 1.30 | 28.4% | 452.9 | 4/4 | 1.00 | 0.88 | 0.42 | 5 | 50.0% | 0.27 | 0.40 | 63.5% | 56.5% | 39.4% | 60.1%/46.4% | 9.2 (interpolated) | pass | 0.672 (unverified) | 0.45 |
| 92 | `cfg_884f` | timeframe=15min, setups=linreg, lr_length=200, lr_band=1.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=3.0 | 187/196/35 | 418 | 39.1% | 6.8% | 1.27 | -4.1% | 145 | 1.46 | 14.7% | 211.0 | 5/5 | 1.00 | 1.08 | 0.19 | 5 | 22.0% | 0.39 | 0.36 | 38.0% | 36.3% | 31.0% | 34.3%/27.5% | 12.1 (interpolated) | pass | 0.650 (unverified) | 0.60 |
| 93 | `cfg_dc8c` | timeframe=15min, setups=linreg, lr_length=200, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=3.0 | 187/196/35 | 418 | 39.1% | 6.8% | 1.27 | -4.1% | 145 | 1.46 | 14.7% | 211.0 | 5/5 | 1.00 | 1.08 | 0.19 | 5 | 22.0% | 0.39 | 0.36 | 38.0% | 36.3% | 31.0% | 35.8%/28.0% | 12.1 (interpolated) | pass | 0.650 (unverified) | 0.60 |
| 94 | `cfg_f906` | timeframe=15min, setups=both, lr_length=200, lr_band=1.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 21/417/489 | 927 | 70.9% | 11.3% | 1.29 | -8.2% | 392 | 1.31 | 29.7% | 465.6 | 4/4 | 1.00 | 0.72 | 0.57 | 5 | 26.1% | 0.54 | 0.39 | 63.9% | 57.8% | 28.5% | 63.7%/51.8% | 8.8 (interpolated) | pass | 0.672 (unverified) | 0.58 |
| 95 | `cfg_c5a3` | timeframe=15min, setups=linreg, lr_length=200, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 14/339/377 | 730 | 63.2% | 10.3% | 1.25 | -6.4% | 245 | 1.32 | 23.7% | 369.6 | 4/4 | 0.75 | 0.66 | 0.60 | 5 | 26.6% | 0.53 | 0.45 | 61.5% | 56.5% | 32.1% | 60.6%/50.4% | 10.7 (interpolated) | pass | 0.643 (unverified) | 0.45 |
| 96 | `cfg_02b7` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=3.0 | 677/139/60 | 876 | 37.1% | 6.5% | 1.23 | -4.5% | 143 | 1.31 | 16.3% | 441.1 | 7/7 | 1.00 | 1.31 | -0.08 | 5 | 24.8% | 0.29 | 0.34 | 32.6% | 27.8% | 50.0% | 34.4%/28.7% | 5.9 (interpolated) | pass | 0.608 (unverified) | 0.85 |
| 97 | `cfg_3274` | timeframe=15min, setups=linreg, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=3.0 | 96/223/101 | 420 | 47.5% | 8.1% | 1.25 | -6.7% | 319 | 1.43 | 19.1% | 212.8 | 6/6 | 1.00 | 1.23 | 0.02 | 4 | 24.1% | 0.49 | 0.39 | 45.8% | 43.3% | 35.2% | 40.9%/33.4% | 14.0 (interpolated) | pass | 0.636 (unverified) | 0.17 |
| 98 | `cfg_dd5b` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=none | 321/38/0 | 359 | 26.3% | 4.8% | 1.29 | -5.5% | 207 | 1.57 | 6.8% | 180.9 | 4/4 | 1.00 | 1.33 | -0.03 | 5 | 19.6% | 0.25 | 0.42 | 25.3% | 24.1% | 23.1% | 25.2%/21.6% | 10.1 (interpolated) | pass | 0.678 (unverified) | 0.74 |
| 99 | `cfg_2899` | timeframe=5min, setups=linreg, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 138/59/64 | 261 | 24.2% | 4.4% | 1.16 | -3.8% | 164 | 1.57 | 8.0% | 130.3 | 6/6 | 1.00 | 1.21 | -0.06 | 5 | 16.5% | 0.30 | 0.50 | 23.2% | 22.0% | 24.2% | 22.6%/18.4% | 12.7 (interpolated) | pass | 0.546 (unverified) | 0.75 |
| 100 | `cfg_5a8b` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=1.5 | 77/204/410 | 691 | 41.8% | 7.2% | 1.29 | -5.1% | 106 | 1.39 | 17.5% | 347.2 | 6/6 | 1.00 | 1.33 | -0.04 | 5 | 25.6% | 0.39 | 0.34 | 38.9% | 34.6% | 38.4% | 38.2%/31.8% | 7.9 (interpolated) | pass | 0.669 (unverified) | 0.80 |
| 101 | `cfg_cfc3` | timeframe=15min, setups=linreg, lr_length=200, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=3.0 | 62/418/159 | 639 | 70.9% | 11.3% | 1.26 | -8.8% | 335 | 1.33 | 27.8% | 324.6 | 5/5 | 0.80 | 1.10 | 0.15 | 5 | 30.7% | 0.49 | 0.42 | 66.2% | 59.7% | 39.8% | 60.1%/53.7% | 12.6 (interpolated) | pass | 0.636 (unverified) | 0.45 |
| 102 | `cfg_d77c` | timeframe=15min, setups=linreg, lr_length=200, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 71/325/347 | 743 | 48.5% | 8.2% | 1.11 | -7.0% | 237 | 1.27 | 23.5% | 378.5 | 5/5 | 1.00 | 1.25 | -0.14 | 5 | 29.3% | 0.35 | 0.47 | 46.3% | 41.3% | 30.7% | 46.6%/35.7% | 8.7 (interpolated) | pass | 0.501 (unverified) | 0.50 |
| 103 | `cfg_4f84` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=1.5 | 101/73/204 | 378 | 24.2% | 4.4% | 1.20 | -5.4% | 224 | 1.50 | 8.0% | 190.4 | 5/5 | 1.00 | 1.29 | -0.09 | 5 | 16.8% | 0.30 | 0.48 | 23.1% | 21.1% | 22.5% | 21.6%/17.8% | 9.1 (interpolated) | pass | 0.593 (unverified) | 0.69 |
| 104 | `cfg_78b5` | timeframe=5min, setups=linreg, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=3.0 | 227/17/21 | 265 | 21.1% | 3.9% | 1.21 | -3.4% | 130 | 1.64 | 5.3% | 132.1 | 5/5 | 1.00 | 1.14 | 0.07 | 5 | 15.0% | 0.26 | 0.47 | 20.1% | 19.1% | 17.5% | 19.6%/17.3% | 11.0 (interpolated) | pass | 0.606 (unverified) | 0.70 |
| 105 | `cfg_3e61` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=none | 254/94/0 | 348 | 28.4% | 5.1% | 1.21 | -5.7% | 177 | 1.49 | 10.3% | 175.8 | 5/5 | 1.00 | 1.22 | -0.01 | 5 | 18.6% | 0.29 | 0.44 | 26.0% | 25.2% | 26.6% | 26.7%/23.2% | 11.2 (interpolated) | pass | 0.594 (unverified) | 0.64 |
| 106 | `cfg_6e26` | timeframe=5min, setups=both, lr_length=200, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=1.5 | 75/225/435 | 735 | 43.3% | 7.5% | 1.30 | -6.0% | 160 | 1.39 | 18.1% | 369.5 | 5/5 | 1.00 | 1.26 | 0.04 | 5 | 20.9% | 0.52 | 0.31 | 36.9% | 31.9% | 33.3% | 37.5%/30.3% | 7.4 (interpolated) | pass | 0.678 (unverified) | 0.43 |
| 107 | `cfg_66fa` | timeframe=15min, setups=linreg, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=3.0 | 95/221/101 | 417 | 46.7% | 8.0% | 1.24 | -6.7% | 331 | 1.42 | 19.0% | 211.6 | 6/6 | 1.00 | 1.20 | 0.04 | 4 | 23.1% | 0.50 | 0.40 | 44.0% | 42.3% | 34.7% | 41.0%/33.2% | 13.7 (interpolated) | pass | 0.623 (unverified) | 0.19 |
| 108 | `cfg_808d` | timeframe=5min, setups=both, lr_length=200, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=1.5 | 171/186/404 | 761 | 39.2% | 6.8% | 1.26 | -4.7% | 117 | 1.36 | 16.8% | 382.8 | 6/6 | 1.00 | 1.09 | 0.17 | 5 | 22.8% | 0.42 | 0.34 | 33.7% | 28.5% | 26.1% | 34.5%/28.4% | 6.5 (interpolated) | pass | 0.640 (unverified) | 0.48 |
| 109 | `cfg_012b` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=3.0 | 90/138/111 | 339 | 31.8% | 5.7% | 1.25 | -6.6% | 255 | 1.52 | 11.9% | 170.2 | 5/5 | 1.00 | 1.25 | -0.00 | 5 | 21.6% | 0.30 | 0.39 | 30.7% | 29.4% | 31.4% | 29.8%/26.0% | 12.8 (interpolated) | pass | 0.633 (unverified) | 0.55 |
| 110 | `cfg_b12e` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=3.0 | 58/385/178 | 621 | 63.5% | 10.3% | 1.21 | -7.9% | 246 | 1.33 | 27.8% | 317.6 | 5/5 | 1.00 | 1.09 | 0.12 | 4 | 35.3% | 0.44 | 0.40 | 56.8% | 51.6% | 47.6% | 54.2%/43.6% | 11.6 (interpolated) | pass | 0.597 (unverified) | 0.34 |
| 111 | `cfg_095c` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=1.5 | 49/101/222 | 372 | 27.8% | 5.0% | 1.25 | -5.8% | 248 | 1.53 | 9.3% | 187.2 | 4/4 | 1.00 | 1.37 | -0.12 | 5 | 19.7% | 0.28 | 0.44 | 26.3% | 24.8% | 30.9% | 25.5%/21.1% | 10.4 (interpolated) | pass | 0.646 (unverified) | 0.56 |
| 112 | `cfg_af53` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=3.0 | 665/138/58 | 861 | 36.0% | 6.4% | 1.20 | -4.3% | 177 | 1.30 | 16.2% | 431.3 | 7/7 | 1.00 | 1.27 | -0.07 | 5 | 24.0% | 0.29 | 0.35 | 31.9% | 27.3% | 47.7% | 34.2%/28.2% | 5.8 (interpolated) | pass | 0.582 (unverified) | 0.97 |
| 113 | `cfg_a013` | timeframe=15min, setups=both, lr_length=200, lr_band=1.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=3.0 | 482/388/70 | 940 | 59.9% | 9.9% | 1.22 | -10.1% | 443 | 1.28 | 30.4% | 472.7 | 5/5 | 1.00 | 1.11 | 0.11 | 5 | 41.3% | 0.31 | 0.34 | 55.1% | 50.3% | 29.3% | 51.5%/42.3% | 8.1 (interpolated) | pass | 0.601 (unverified) | 0.54 |
| 114 | `cfg_0e3c` | timeframe=15min, setups=both, lr_length=200, lr_band=1.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 270/356/370 | 996 | 53.2% | 8.9% | 1.19 | -6.7% | 342 | 1.27 | 27.7% | 503.3 | 4/4 | 1.00 | 0.73 | 0.46 | 5 | 32.0% | 0.40 | 0.36 | 49.7% | 46.9% | 30.1% | 51.4%/41.0% | 7.3 (interpolated) | pass | 0.578 (unverified) | 0.43 |
| 115 | `cfg_8e70` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 314/296/698 | 1308 | 58.1% | 9.6% | 1.22 | -6.0% | 199 | 1.25 | 27.5% | 662.0 | 6/6 | 1.00 | 1.09 | 0.13 | 4 | 36.9% | 0.37 | 0.42 | 54.0% | 44.4% | 52.2% | 50.6%/43.2% | 5.9 (interpolated) | pass | 0.607 (unverified) | 0.22 |
| 116 | `cfg_c3ae` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 54/281/363 | 698 | 44.0% | 7.6% | 1.13 | -11.4% | 270 | 1.32 | 22.2% | 348.8 | 5/5 | 1.00 | 0.94 | 0.19 | 4 | 18.0% | 0.59 | 0.39 | 39.9% | 36.5% | 15.9% | 39.6%/33.4% | 8.2 (interpolated) | pass | 0.519 (unverified) | 0.40 |
| 117 | `cfg_c4f2` | timeframe=15min, setups=both, lr_length=200, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=3.0 | 556/415/82 | 1053 | 60.6% | 9.9% | 1.16 | -10.2% | 383 | 1.25 | 33.0% | 530.1 | 5/5 | 1.00 | 0.91 | 0.24 | 5 | 37.6% | 0.38 | 0.40 | 55.2% | 48.9% | 30.9% | 57.0%/47.1% | 7.6 (interpolated) | pass | 0.545 (unverified) | 0.47 |
| 118 | `cfg_baf9` | timeframe=5min, setups=both, lr_length=200, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=1.5 | 255/55/227 | 537 | 25.3% | 4.6% | 1.15 | -3.3% | 138 | 1.38 | 9.5% | 268.4 | 4/4 | 1.00 | 1.18 | -0.03 | 5 | 16.9% | 0.32 | 0.37 | 23.4% | 21.2% | 21.1% | 23.0%/19.7% | 6.7 (interpolated) | pass | 0.538 (unverified) | 0.19 |
| 119 | `cfg_6363` | timeframe=15min, setups=both, lr_length=200, lr_band=1.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 20/386/466 | 872 | 60.0% | 9.9% | 1.16 | -5.7% | 254 | 1.26 | 27.8% | 441.4 | 4/4 | 0.75 | 0.74 | 0.42 | 5 | 27.5% | 0.47 | 0.45 | 56.1% | 52.8% | 26.2% | 58.6%/47.1% | 8.7 (interpolated) | pass | 0.544 (unverified) | 0.53 |
| 120 | `cfg_0beb` | timeframe=5min, setups=both, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 367/330/801 | 1498 | 59.5% | 9.8% | 1.20 | -8.3% | 238 | 1.22 | 31.5% | 763.0 | 5/5 | 1.00 | 1.00 | 0.19 | 4 | 38.7% | 0.35 | 0.40 | 50.3% | 41.6% | 42.2% | 52.2%/46.1% | 5.3 (interpolated) | pass | 0.581 (unverified) | 0.11 |
| 121 | `cfg_a92e` | timeframe=5min, setups=both, lr_length=200, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=1.5 | 251/55/227 | 533 | 25.0% | 4.6% | 1.13 | -3.3% | 138 | 1.38 | 9.5% | 265.9 | 4/4 | 1.00 | 1.18 | -0.04 | 5 | 16.6% | 0.32 | 0.38 | 23.0% | 20.9% | 21.5% | 23.0%/19.9% | 6.7 (interpolated) | pass | 0.522 (unverified) | 0.24 |
| 122 | `cfg_dd9e` | timeframe=5min, setups=linreg, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=3.0 | 138/58/64 | 260 | 20.5% | 3.8% | 1.03 | -3.9% | 164 | 1.49 | 8.0% | 129.6 | 6/6 | 1.00 | 1.18 | -0.14 | 4 | 13.2% | 0.34 | 0.54 | 19.8% | 18.6% | 18.9% | 19.5%/15.5% | 11.3 (interpolated) | pass | 0.428 (unverified) | 0.85 |
| 123 | `cfg_48b7` | timeframe=5min, setups=linreg, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=none | 248/17/0 | 265 | 19.9% | 3.7% | 1.14 | -3.6% | 206 | 1.59 | 5.3% | 131.8 | 4/4 | 1.00 | 1.24 | -0.10 | 5 | 14.0% | 0.27 | 0.50 | 18.9% | 18.2% | 17.1% | 18.7%/16.7% | 10.6 (interpolated) | pass | 0.533 (unverified) | 0.70 |
| 124 | `cfg_fdc7` | timeframe=5min, setups=both, lr_length=200, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=1.5 | 478/143/403 | 1024 | 38.5% | 6.7% | 1.27 | -3.4% | 293 | 1.30 | 16.3% | 513.2 | 5/5 | 1.00 | 1.31 | -0.04 | 5 | 23.9% | 0.38 | 0.34 | 32.6% | 26.6% | 36.0% | 33.5%/28.0% | 5.4 (interpolated) | pass | 0.651 (unverified) | 0.48 |
| 125 | `cfg_4464` | timeframe=5min, setups=both, lr_length=200, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=3.0 | 153/279/189 | 621 | 42.1% | 7.3% | 1.10 | -10.4% | 327 | 1.33 | 21.4% | 313.9 | 6/6 | 1.00 | 1.15 | -0.04 | 5 | 20.3% | 0.52 | 0.33 | 35.5% | 33.2% | 45.6% | 38.9%/31.4% | 8.6 (interpolated) | pass | 0.495 (unverified) | 0.37 |
| 126 | `cfg_69ee` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 120/249/592 | 961 | 51.9% | 8.7% | 1.16 | -8.0% | 149 | 1.28 | 23.1% | 484.6 | 5/5 | 1.00 | 0.99 | 0.17 | 5 | 33.7% | 0.33 | 0.45 | 42.7% | 36.6% | 33.7% | 43.8%/32.5% | 6.6 (interpolated) | pass | 0.547 (unverified) | 0.47 |
| 127 | `cfg_e4c5` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=3.0 | 169/337/126 | 632 | 53.5% | 8.9% | 1.11 | -7.3% | 234 | 1.29 | 26.3% | 322.3 | 6/6 | 1.00 | 1.05 | 0.06 | 4 | 30.7% | 0.43 | 0.45 | 50.8% | 48.0% | 34.9% | 50.6%/41.3% | 10.7 (interpolated) | pass | 0.501 (unverified) | 0.35 |
| 128 | `cfg_1f88` | timeframe=15min, setups=both, lr_length=100, lr_band=2.0, tl_set=secondary, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=1.5 | 7/255/252 | 514 | 36.2% | 6.4% | 1.11 | -5.0% | 255 | 1.37 | 16.3% | 258.0 | 6/6 | 1.00 | 0.80 | 0.31 | 5 | 19.2% | 0.47 | 0.44 | 33.0% | 29.2% | 25.8% | 31.2%/24.8% | 9.2 (interpolated) | pass | 0.500 (unverified) | 0.41 |
| 129 | `cfg_f347` | timeframe=15min, setups=both, lr_length=100, lr_band=2.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=1.5 | 7/255/252 | 514 | 36.2% | 6.4% | 1.11 | -5.0% | 255 | 1.37 | 16.3% | 258.0 | 6/6 | 1.00 | 0.80 | 0.31 | 5 | 19.2% | 0.47 | 0.44 | 33.0% | 29.2% | 25.8% | 31.5%/25.1% | 9.2 (interpolated) | pass | 0.500 (unverified) | 0.41 |
| 130 | `cfg_9e1a` | timeframe=15min, setups=both, lr_length=200, lr_band=1.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=3.0 | 89/471/190 | 750 | 64.3% | 10.5% | 1.11 | -9.1% | 352 | 1.26 | 32.3% | 380.9 | 5/5 | 0.80 | 1.04 | 0.07 | 5 | 34.4% | 0.38 | 0.42 | 61.1% | 59.2% | 36.1% | 61.3%/51.3% | 10.2 (interpolated) | pass | 0.504 (unverified) | 0.41 |
| 131 | `cfg_494c` | timeframe=5min, setups=both, lr_length=50, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=1.5 | 444/157/435 | 1036 | 38.1% | 6.7% | 1.25 | -5.2% | 131 | 1.30 | 16.0% | 516.3 | 4/4 | 1.00 | 1.32 | -0.07 | 5 | 25.0% | 0.34 | 0.37 | 33.5% | 26.7% | 25.5% | 36.2%/28.7% | 5.4 (interpolated) | pass | 0.627 (unverified) | 0.44 |
| 132 | `cfg_6a79` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=3.0 | 28/237/110 | 375 | 36.1% | 6.4% | 1.14 | -6.2% | 219 | 1.43 | 17.5% | 187.0 | 5/5 | 1.00 | 1.07 | 0.07 | 4 | 19.5% | 0.41 | 0.39 | 34.6% | 31.6% | 24.8% | 30.8%/23.5% | 12.5 (interpolated) | pass | 0.528 (unverified) | 0.44 |
| 133 | `cfg_0063` | timeframe=15min, setups=both, lr_length=200, lr_band=1.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 90/397/457 | 944 | 50.8% | 8.6% | 1.08 | -8.9% | 394 | 1.24 | 29.3% | 477.4 | 5/5 | 1.00 | 1.11 | -0.02 | 5 | 26.2% | 0.41 | 0.43 | 46.3% | 42.3% | 30.4% | 47.8%/38.5% | 7.1 (interpolated) | pass | 0.477 (unverified) | 0.57 |
| 134 | `cfg_265e` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 219/299/382 | 900 | 43.8% | 7.5% | 1.05 | -10.5% | 368 | 1.26 | 25.2% | 449.0 | 4/4 | 1.00 | 0.92 | 0.14 | 4 | 21.4% | 0.51 | 0.48 | 39.0% | 35.3% | 28.2% | 40.4%/31.2% | 6.8 (interpolated) | pass | 0.449 (unverified) | 0.27 |
| 135 | `cfg_109b` | timeframe=5min, setups=both, lr_length=200, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 316/215/127 | 658 | 33.0% | 5.9% | 0.99 | -8.0% | 478 | 1.28 | 19.1% | 333.5 | 7/7 | 1.00 | 1.10 | -0.11 | 5 | 20.0% | 0.39 | 0.39 | 28.7% | 26.6% | 33.0% | 30.0%/25.1% | 7.2 (interpolated) | pass | 0.395 (unverified) | 0.63 |
| 136 | `cfg_48bd` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=3.0 | 28/237/110 | 375 | 35.9% | 6.3% | 1.13 | -6.2% | 219 | 1.43 | 17.5% | 187.1 | 5/5 | 1.00 | 1.06 | 0.07 | 4 | 19.5% | 0.41 | 0.39 | 34.5% | 31.5% | 24.6% | 31.2%/22.7% | 12.5 (interpolated) | pass | 0.524 (unverified) | 0.45 |
| 137 | `cfg_613e` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 18/292/377 | 687 | 47.3% | 8.1% | 1.09 | -7.4% | 412 | 1.30 | 22.3% | 345.9 | 4/4 | 1.00 | 0.87 | 0.23 | 4 | 20.9% | 0.56 | 0.43 | 43.6% | 39.1% | 23.2% | 42.9%/35.2% | 8.6 (interpolated) | pass | 0.486 (unverified) | 0.50 |
| 138 | `cfg_c63d` | timeframe=5min, setups=both, lr_length=200, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=1.5 | 465/141/403 | 1009 | 36.8% | 6.5% | 1.22 | -3.4% | 293 | 1.29 | 16.2% | 506.0 | 5/5 | 1.00 | 1.27 | -0.05 | 5 | 23.1% | 0.37 | 0.35 | 29.8% | 25.7% | 32.4% | 31.3%/25.5% | 5.3 (interpolated) | pass | 0.602 (unverified) | 0.59 |
| 139 | `cfg_4d57` | timeframe=5min, setups=both, lr_length=50, lr_band=1.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=1.5 | 464/160/436 | 1060 | 38.5% | 6.7% | 1.27 | -5.1% | 135 | 1.30 | 16.2% | 526.8 | 4/4 | 1.00 | 1.36 | -0.10 | 5 | 24.0% | 0.38 | 0.36 | 32.5% | 26.9% | 26.0% | 36.1%/30.3% | 5.3 (interpolated) | pass | 0.644 (unverified) | 0.26 |
| 140 | `cfg_02f2` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=3.0 | 667/359/234 | 1260 | 56.8% | 9.4% | 1.09 | -7.3% | 318 | 1.22 | 32.8% | 637.2 | 6/6 | 1.00 | 0.93 | 0.16 | 5 | 32.0% | 0.44 | 0.44 | 52.2% | 43.1% | 50.3% | 52.6%/40.3% | 6.1 (interpolated) | pass | 0.482 (unverified) | 0.21 |
| 141 | `cfg_7c8d` | timeframe=5min, setups=both, lr_length=200, lr_band=3.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=1.5 | 330/97/275 | 702 | 27.9% | 5.1% | 1.14 | -3.5% | 203 | 1.33 | 12.0% | 350.0 | 4/4 | 1.00 | 1.22 | -0.07 | 5 | 18.1% | 0.30 | 0.41 | 24.9% | 23.1% | 26.2% | 25.5%/22.0% | 5.8 (interpolated) | pass | 0.534 (unverified) | 0.16 |
| 142 | `cfg_c074` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 22/374/477 | 873 | 49.4% | 8.4% | 1.07 | -10.2% | 251 | 1.26 | 27.8% | 436.1 | 4/4 | 1.00 | 0.83 | 0.24 | 4 | 20.0% | 0.59 | 0.41 | 42.0% | 37.2% | 18.2% | 43.7%/32.1% | 7.0 (interpolated) | pass | 0.460 (unverified) | 0.59 |
| 143 | `cfg_610c` | timeframe=5min, setups=both, lr_length=100, lr_band=1.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 367/263/150 | 780 | 34.7% | 6.1% | 1.02 | -5.8% | 183 | 1.25 | 20.5% | 388.3 | 7/7 | 1.00 | 1.03 | -0.01 | 5 | 23.2% | 0.30 | 0.38 | 29.1% | 25.2% | 47.0% | 33.0%/26.0% | 6.0 (interpolated) | pass | 0.420 (unverified) | 0.25 |
| 144 | `cfg_8f36` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=1.5 | 5/132/123 | 260 | 27.4% | 5.0% | 1.15 | -6.7% | 200 | 1.60 | 8.4% | 130.9 | 4/4 | 1.00 | 0.81 | 0.34 | 5 | 16.1% | 0.41 | 0.50 | 25.3% | 24.4% | 18.3% | 24.9%/20.2% | 13.1 (interpolated) | pass | 0.541 (unverified) | 0.51 |
| 145 | `cfg_c6e9` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=1.5 | 5/132/123 | 260 | 27.4% | 5.0% | 1.15 | -6.7% | 200 | 1.60 | 8.4% | 130.9 | 4/4 | 1.00 | 0.81 | 0.34 | 5 | 16.1% | 0.41 | 0.50 | 25.3% | 24.4% | 18.3% | 24.6%/19.8% | 13.1 (interpolated) | pass | 0.541 (unverified) | 0.51 |
| 146 | `cfg_d87e` | timeframe=5min, setups=both, lr_length=200, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 312/310/713 | 1335 | 52.1% | 8.8% | 1.13 | -13.3% | 463 | 1.22 | 28.7% | 675.5 | 5/5 | 1.00 | 0.92 | 0.21 | 4 | 31.0% | 0.40 | 0.43 | 45.7% | 35.6% | 44.6% | 46.5%/36.6% | 5.6 (interpolated) | pass | 0.521 (unverified) | 0.17 |
| 147 | `cfg_0937` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=none | 53/184/0 | 237 | 29.5% | 5.3% | 1.08 | -7.4% | 214 | 1.57 | 11.3% | 119.0 | 4/4 | 1.00 | 0.60 | 0.48 | 4 | 17.8% | 0.40 | 0.47 | 28.7% | 27.8% | 28.7% | 27.2%/20.7% | 16.2 (interpolated) | pass | 0.472 (unverified) | 0.56 |
| 148 | `cfg_a7a1` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=none | 53/184/0 | 237 | 29.5% | 5.3% | 1.08 | -7.4% | 214 | 1.57 | 11.3% | 119.0 | 4/4 | 1.00 | 0.60 | 0.48 | 4 | 17.8% | 0.40 | 0.47 | 28.7% | 27.8% | 28.7% | 27.0%/22.6% | 16.2 (interpolated) | pass | 0.472 (unverified) | 0.55 |
| 149 | `cfg_ff76` | timeframe=15min, setups=both, lr_length=200, lr_band=1.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=3.0 | 37/293/116 | 446 | 38.8% | 6.8% | 1.10 | -5.5% | 176 | 1.36 | 19.8% | 223.9 | 5/5 | 1.00 | 1.00 | 0.10 | 4 | 23.1% | 0.39 | 0.34 | 36.8% | 33.7% | 30.9% | 35.5%/29.3% | 11.7 (interpolated) | pass | 0.496 (unverified) | 0.58 |
| 150 | `cfg_a53b` | timeframe=5min, setups=both, lr_length=200, lr_band=1.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=1.5 | 222/236/430 | 888 | 28.5% | 5.2% | 1.01 | -6.0% | 481 | 1.26 | 17.0% | 440.2 | 5/5 | 1.00 | 1.03 | -0.02 | 4 | 14.9% | 0.44 | 0.43 | 24.7% | 20.8% | 31.8% | 27.5%/23.6% | 5.1 (interpolated) | pass | 0.403 (unverified) | 0.22 |
| 151 | `cfg_c38f` | timeframe=5min, setups=both, lr_length=200, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=1.5 | 321/95/275 | 691 | 26.4% | 4.8% | 1.10 | -3.5% | 203 | 1.32 | 11.9% | 345.1 | 4/4 | 1.00 | 1.18 | -0.08 | 5 | 17.9% | 0.31 | 0.44 | 24.2% | 21.9% | 25.6% | 25.4%/22.3% | 5.8 (interpolated) | pass | 0.489 (unverified) | 0.30 |
| 152 | `cfg_2263` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 245/189/537 | 971 | 43.9% | 7.6% | 1.09 | -8.5% | 148 | 1.26 | 20.7% | 489.9 | 6/6 | 1.00 | 0.93 | 0.16 | 5 | 27.3% | 0.36 | 0.50 | 37.6% | 32.8% | 28.4% | 38.6%/31.5% | 6.3 (interpolated) | pass | 0.485 (unverified) | 0.33 |
| 153 | `cfg_1e99` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=none | 246/197/0 | 443 | 29.5% | 5.3% | 0.95 | -7.8% | 342 | 1.33 | 16.5% | 221.8 | 4/4 | 1.00 | 0.73 | 0.22 | 4 | 17.1% | 0.40 | 0.50 | 27.0% | 24.7% | 23.0% | 25.4%/19.8% | 9.3 (interpolated) | pass | 0.358 (unverified) | 0.56 |
| 154 | `cfg_5895` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=1.5 | 11/207/250 | 468 | 32.0% | 5.7% | 1.05 | -6.4% | 305 | 1.36 | 15.5% | 234.3 | 4/4 | 1.00 | 0.85 | 0.21 | 4 | 19.2% | 0.40 | 0.46 | 29.5% | 27.1% | 15.2% | 27.7%/19.2% | 9.1 (interpolated) | pass | 0.443 (unverified) | 0.69 |
| 155 | `cfg_9879` | timeframe=15min, setups=both, lr_length=200, lr_band=1.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=1.5 | 125/212/230 | 567 | 34.2% | 6.1% | 1.10 | -5.3% | 134 | 1.34 | 16.6% | 284.3 | 4/4 | 1.00 | 0.71 | 0.39 | 5 | 25.1% | 0.27 | 0.40 | 31.2% | 29.2% | 23.9% | 31.8%/23.9% | 8.3 (interpolated) | pass | 0.487 (unverified) | 0.51 |
| 156 | `cfg_669e` | timeframe=5min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=1.5 | 92/123/191 | 406 | 20.5% | 3.8% | 1.09 | -2.9% | 215 | 1.45 | 7.8% | 202.0 | 3/7 | 1.00 | 1.05 | 0.03 | 5 | 11.4% | 0.41 | 0.55 | 19.3% | 17.9% | 24.1% | 19.0%/16.2% | 7.8 (interpolated) | pass | 0.479 (unverified) | 0.20 |
| 157 | `cfg_56f3` | timeframe=15min, setups=both, lr_length=200, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=1.5 | 125/212/230 | 567 | 34.2% | 6.1% | 1.10 | -5.3% | 134 | 1.34 | 16.6% | 284.3 | 4/4 | 1.00 | 0.71 | 0.38 | 5 | 25.1% | 0.27 | 0.40 | 31.2% | 29.2% | 23.9% | 31.6%/24.6% | 8.3 (interpolated) | pass | 0.487 (unverified) | 0.56 |
| 158 | `cfg_12d9` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=1.5 | 11/207/251 | 469 | 31.4% | 5.6% | 1.04 | -6.4% | 305 | 1.36 | 15.5% | 234.8 | 4/4 | 1.00 | 0.83 | 0.21 | 4 | 19.0% | 0.39 | 0.47 | 29.3% | 26.9% | 15.2% | 28.3%/20.0% | 9.0 (interpolated) | pass | 0.429 (unverified) | 0.69 |
| 159 | `cfg_2fb9` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=none | 246/197/0 | 443 | 29.4% | 5.3% | 0.95 | -7.8% | 342 | 1.33 | 16.5% | 221.9 | 4/4 | 1.00 | 0.73 | 0.22 | 4 | 17.1% | 0.39 | 0.50 | 26.9% | 24.4% | 23.2% | 25.6%/18.5% | 9.3 (interpolated) | pass | 0.355 (unverified) | 0.59 |
| 160 | `cfg_77ab` | timeframe=15min, setups=both, lr_length=200, lr_band=1.0, tl_set=secondary, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=3.0 | 37/293/116 | 446 | 38.8% | 6.8% | 1.10 | -5.5% | 176 | 1.36 | 19.8% | 223.9 | 5/5 | 1.00 | 1.00 | 0.10 | 4 | 23.1% | 0.39 | 0.34 | 36.8% | 33.7% | 30.9% | 34.8%/29.2% | 11.7 (interpolated) | pass | 0.496 (unverified) | 0.61 |
| 161 | `cfg_3c88` | timeframe=5min, setups=both, lr_length=100, lr_band=1.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=1.5 | 488/138/408 | 1034 | 34.7% | 6.1% | 1.19 | -4.1% | 265 | 1.28 | 15.7% | 516.1 | 5/5 | 1.00 | 1.27 | -0.08 | 5 | 21.8% | 0.37 | 0.40 | 26.9% | 22.9% | 28.1% | 31.9%/25.8% | 4.9 (interpolated) | pass | 0.573 (unverified) | 0.14 |
| 162 | `cfg_28fb` | timeframe=15min, setups=both, lr_length=200, lr_band=1.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 92/372/425 | 889 | 46.7% | 8.0% | 0.99 | -8.6% | 245 | 1.22 | 27.5% | 451.8 | 5/5 | 0.80 | 1.16 | -0.17 | 5 | 29.0% | 0.38 | 0.47 | 43.2% | 36.6% | 26.3% | 45.0%/34.6% | 7.1 (interpolated) | pass | 0.389 (unverified) | 0.63 |
| 163 | `cfg_9329` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=none | 718/245/0 | 963 | 52.4% | 8.8% | 1.06 | -10.0% | 160 | 1.24 | 25.6% | 487.4 | 5/5 | 1.00 | 0.87 | 0.19 | 5 | 30.8% | 0.35 | 0.49 | 45.1% | 41.3% | 42.6% | 47.6%/38.6% | 7.0 (interpolated) | pass | 0.456 (unverified) | 0.05 |
| 164 | `cfg_c789` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=3.0 | 575/327/213 | 1115 | 53.1% | 8.9% | 1.10 | -7.9% | 196 | 1.23 | 29.2% | 565.3 | 6/6 | 1.00 | 0.86 | 0.24 | 5 | 31.0% | 0.42 | 0.48 | 47.9% | 42.2% | 49.2% | 48.1%/38.2% | 6.5 (interpolated) | pass | 0.487 (unverified) | 0.16 |
| 165 | `cfg_8d27` | timeframe=5min, setups=both, lr_length=100, lr_band=1.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 384/263/156 | 803 | 35.4% | 6.3% | 1.03 | -5.6% | 183 | 1.25 | 20.9% | 399.7 | 7/7 | 1.00 | 1.01 | 0.02 | 5 | 24.1% | 0.32 | 0.38 | 29.7% | 24.8% | 46.9% | 33.9%/27.5% | 5.8 (interpolated) | pass | 0.425 (unverified) | 0.37 |
| 166 | `cfg_0323` | timeframe=5min, setups=both, lr_length=200, lr_band=1.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 408/268/110 | 786 | 31.6% | 5.7% | 1.03 | -5.6% | 220 | 1.26 | 18.6% | 390.6 | 6/6 | 1.00 | 0.94 | 0.09 | 5 | 17.8% | 0.41 | 0.41 | 25.0% | 23.8% | 34.8% | 31.1%/25.1% | 5.8 (interpolated) | pass | 0.426 (unverified) | 0.26 |
| 167 | `cfg_c6df` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=none | 513/333/0 | 846 | 44.4% | 7.6% | 0.99 | -12.3% | 420 | 1.23 | 28.5% | 428.1 | 4/4 | 1.00 | 0.81 | 0.17 | 4 | 28.0% | 0.37 | 0.48 | 41.9% | 36.2% | 31.1% | 40.3%/30.1% | 7.1 (interpolated) | pass | 0.389 (unverified) | 0.26 |
| 168 | `cfg_51d4` | timeframe=15min, setups=linreg, lr_length=50, lr_band=1.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=3.0 | 257/282/67 | 606 | 36.9% | 6.5% | 1.01 | -6.4% | 94 | 1.28 | 20.3% | 308.0 | 5/5 | 1.00 | 0.78 | 0.23 | 5 | 26.6% | 0.27 | 0.40 | 31.8% | 29.7% | 37.0% | 32.7%/25.7% | 7.8 (interpolated) | pass | 0.411 (unverified) | 0.84 |
| 169 | `cfg_11e7` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 349/305/781 | 1435 | 46.9% | 8.0% | 1.05 | -7.5% | 104 | 1.20 | 28.6% | 729.1 | 5/5 | 1.00 | 1.02 | 0.03 | 5 | 29.4% | 0.37 | 0.44 | 38.7% | 33.4% | 38.8% | 41.2%/32.6% | 4.7 (interpolated) | pass | 0.446 (unverified) | -0.01 |
| 170 | `cfg_5e96` | timeframe=5min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=1.5 | 84/119/191 | 394 | 20.3% | 3.8% | 1.09 | -2.9% | 215 | 1.46 | 7.6% | 196.0 | 3/7 | 1.00 | 1.00 | 0.09 | 5 | 11.4% | 0.40 | 0.55 | 19.2% | 17.8% | 23.6% | 19.0%/15.5% | 8.0 (interpolated) | pass | 0.478 (unverified) | 0.37 |
| 171 | `cfg_dada` | timeframe=5min, setups=both, lr_length=200, lr_band=1.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 417/270/118 | 805 | 31.7% | 5.7% | 1.01 | -6.3% | 220 | 1.25 | 19.0% | 400.6 | 6/6 | 1.00 | 0.93 | 0.08 | 5 | 17.8% | 0.42 | 0.41 | 25.3% | 23.4% | 36.0% | 31.4%/25.1% | 5.7 (interpolated) | pass | 0.410 (unverified) | 0.27 |
| 172 | `cfg_28ae` | timeframe=5min, setups=both, lr_length=200, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=3.0 | 801/433/266 | 1500 | 63.2% | 10.3% | 1.08 | -7.6% | 144 | 1.19 | 40.2% | 758.2 | 7/7 | 1.00 | 0.94 | 0.15 | 5 | 41.1% | 0.35 | 0.40 | 52.8% | 42.7% | 59.9% | 57.0%/41.3% | 5.6 (interpolated) | pass | 0.476 (unverified) | 0.26 |
| 173 | `cfg_5e69` | timeframe=15min, setups=linreg, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=1.5 | 4/67/49 | 120 | 16.8% | 3.2% | 1.02 | -2.5% | 184 | 1.86 | 4.1% | 60.2 | 5/5 | 1.00 | 0.72 | 0.30 | 5 | 9.3% | 0.41 | 0.67 | 16.3% | 15.2% | 11.0% | 15.6%/12.8% | 19.0 (interpolated) | pass | 0.409 (unverified) | 0.71 |
| 174 | `cfg_ddf8` | timeframe=15min, setups=linreg, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=1.5 | 4/67/49 | 120 | 16.8% | 3.2% | 1.02 | -2.5% | 184 | 1.86 | 4.1% | 60.2 | 5/5 | 1.00 | 0.72 | 0.30 | 5 | 9.3% | 0.41 | 0.67 | 16.3% | 15.2% | 11.0% | 14.8%/12.4% | 19.0 (interpolated) | pass | 0.409 (unverified) | 0.71 |
| 175 | `cfg_a0cf` | timeframe=5min, setups=both, lr_length=200, lr_band=1.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=1.5 | 89/277/486 | 852 | 30.6% | 5.5% | 1.02 | -5.5% | 340 | 1.26 | 18.6% | 421.0 | 4/4 | 1.00 | 1.09 | -0.06 | 4 | 17.2% | 0.40 | 0.41 | 26.6% | 23.8% | 31.1% | 28.5%/25.2% | 5.6 (interpolated) | pass | 0.421 (unverified) | 0.15 |
| 176 | `cfg_196f` | timeframe=15min, setups=linreg, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=1.5 | 2/216/202 | 420 | 31.6% | 5.6% | 1.07 | -4.4% | 261 | 1.40 | 13.4% | 211.0 | 6/6 | 1.00 | 0.62 | 0.44 | 5 | 17.8% | 0.44 | 0.52 | 29.9% | 27.9% | 24.1% | 28.4%/23.7% | 10.1 (interpolated) | pass | 0.458 (unverified) | 0.32 |
| 177 | `cfg_90c3` | timeframe=15min, setups=linreg, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=1.5 | 2/216/202 | 420 | 31.6% | 5.6% | 1.07 | -4.4% | 261 | 1.40 | 13.4% | 211.0 | 6/6 | 1.00 | 0.62 | 0.44 | 5 | 17.8% | 0.44 | 0.52 | 29.9% | 27.9% | 24.1% | 28.0%/23.2% | 10.1 (interpolated) | pass | 0.458 (unverified) | 0.32 |
| 178 | `cfg_2340` | timeframe=15min, setups=both, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 235/354/393 | 982 | 44.8% | 7.7% | 0.96 | -9.7% | 119 | 1.22 | 27.7% | 498.1 | 6/6 | 1.00 | 0.78 | 0.18 | 5 | 25.8% | 0.43 | 0.53 | 41.8% | 35.7% | 33.8% | 42.5%/35.8% | 6.5 (interpolated) | pass | 0.365 (unverified) | 0.57 |
| 179 | `cfg_73b6` | timeframe=15min, setups=linreg, lr_length=50, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=1.5 | 9/248/314 | 571 | 35.7% | 6.3% | 1.06 | -5.2% | 324 | 1.32 | 18.4% | 286.9 | 5/5 | 1.00 | 0.96 | 0.10 | 5 | 19.7% | 0.45 | 0.40 | 31.3% | 29.6% | 28.7% | 31.4%/24.6% | 8.2 (interpolated) | pass | 0.453 (unverified) | 1.07 |
| 180 | `cfg_2642` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=3.0 | 207/195/25 | 427 | 33.6% | 6.0% | 1.02 | -6.6% | 293 | 1.34 | 13.9% | 217.0 | 5/5 | 1.00 | 0.90 | 0.12 | 5 | 23.2% | 0.27 | 0.61 | 31.7% | 30.6% | 23.4% | 31.3%/25.0% | 10.9 (interpolated) | pass | 0.420 (unverified) | 0.63 |
| 181 | `cfg_899c` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=3.0 | 77/481/217 | 775 | 53.9% | 9.0% | 1.01 | -12.8% | 440 | 1.24 | 33.9% | 391.3 | 5/5 | 1.00 | 0.95 | 0.06 | 4 | 27.3% | 0.49 | 0.43 | 49.4% | 45.8% | 38.0% | 48.5%/40.7% | 8.7 (interpolated) | pass | 0.412 (unverified) | 0.55 |
| 182 | `cfg_329f` | timeframe=5min, setups=both, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=3.0 | 701/385/221 | 1307 | 55.0% | 9.2% | 1.01 | -9.3% | 201 | 1.19 | 35.2% | 664.2 | 6/6 | 1.00 | 1.00 | 0.01 | 5 | 33.8% | 0.35 | 0.49 | 48.9% | 40.0% | 51.8% | 48.6%/38.4% | 5.7 (interpolated) | pass | 0.409 (unverified) | 0.15 |
| 183 | `cfg_f83c` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=3.0 | 811/437/278 | 1526 | 63.6% | 10.4% | 1.08 | -7.7% | 246 | 1.19 | 40.7% | 767.5 | 8/8 | 1.00 | 0.91 | 0.17 | 5 | 43.7% | 0.31 | 0.41 | 53.5% | 46.9% | 58.2% | 59.4%/49.2% | 5.6 (interpolated) | pass | 0.478 (unverified) | 0.40 |
| 184 | `cfg_4d8b` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=none | 700/260/0 | 960 | 50.5% | 8.5% | 1.03 | -10.5% | 215 | 1.23 | 26.1% | 481.1 | 6/6 | 1.00 | 0.87 | 0.16 | 4 | 29.6% | 0.35 | 0.51 | 44.2% | 39.7% | 46.7% | 46.6%/38.0% | 6.9 (interpolated) | pass | 0.426 (unverified) | 0.45 |
| 185 | `cfg_94ee` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=3.0 | 538/241/193 | 972 | 47.7% | 8.1% | 1.02 | -9.8% | 153 | 1.23 | 25.1% | 491.8 | 6/6 | 1.00 | 0.96 | 0.06 | 5 | 32.8% | 0.31 | 0.49 | 42.1% | 37.0% | 39.0% | 42.6%/34.9% | 6.4 (interpolated) | pass | 0.415 (unverified) | 0.07 |
| 186 | `cfg_204a` | timeframe=5min, setups=both, lr_length=100, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=1.5 | 470/135/406 | 1011 | 33.0% | 5.9% | 1.13 | -4.1% | 267 | 1.26 | 15.5% | 505.4 | 5/5 | 1.00 | 1.25 | -0.11 | 5 | 21.6% | 0.34 | 0.42 | 26.0% | 22.1% | 26.0% | 30.2%/25.3% | 4.9 (interpolated) | pass | 0.521 (unverified) | 0.29 |
| 187 | `cfg_2a20` | timeframe=15min, setups=both, lr_length=200, lr_band=1.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=3.0 | 88/514/206 | 808 | 63.3% | 10.3% | 1.09 | -12.7% | 410 | 1.26 | 35.0% | 406.9 | 5/5 | 0.80 | 0.99 | 0.10 | 4 | 24.4% | 0.51 | 0.41 | 55.4% | 48.7% | 31.0% | 58.4%/43.5% | 9.0 (interpolated) | pass | 0.485 (unverified) | 0.56 |
| 188 | `cfg_63a0` | timeframe=5min, setups=both, lr_length=50, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 180/385/950 | 1515 | 67.4% | 10.9% | 1.17 | -8.2% | 121 | 1.22 | 34.6% | 764.0 | 5/5 | 1.00 | 0.86 | 0.31 | 5 | 39.5% | 0.39 | 0.40 | 57.4% | 51.2% | 38.3% | 58.5%/49.4% | 5.8 (interpolated) | pass | 0.555 (unverified) | 0.16 |
| 189 | `cfg_e9ec` | timeframe=15min, setups=both, lr_length=50, lr_band=1.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=3.0 | 269/291/69 | 629 | 39.9% | 7.0% | 1.05 | -6.4% | 179 | 1.28 | 21.0% | 319.4 | 5/5 | 1.00 | 0.76 | 0.28 | 5 | 28.2% | 0.29 | 0.41 | 35.1% | 31.1% | 37.2% | 34.3%/26.9% | 8.1 (interpolated) | pass | 0.442 (unverified) | 0.76 |
| 190 | `cfg_63b5` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=3.0 | 540/90/51 | 681 | 28.3% | 5.1% | 1.08 | -4.9% | 181 | 1.30 | 13.4% | 342.0 | 7/7 | 1.00 | 1.02 | 0.05 | 5 | 19.4% | 0.30 | 0.39 | 25.3% | 22.6% | 32.9% | 26.2%/22.5% | 5.9 (interpolated) | pass | 0.470 (unverified) | 0.98 |
| 191 | `cfg_5524` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=3.0 | 536/90/49 | 675 | 28.5% | 5.1% | 1.08 | -4.7% | 182 | 1.31 | 13.4% | 338.3 | 7/7 | 1.00 | 1.03 | 0.05 | 5 | 19.2% | 0.31 | 0.39 | 25.2% | 22.8% | 32.3% | 26.5%/23.2% | 6.2 (interpolated) | pass | 0.470 (unverified) | 1.01 |
| 192 | `cfg_a6b7` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 436/379/985 | 1800 | 56.6% | 9.4% | 1.08 | -7.5% | 177 | 1.18 | 36.5% | 912.3 | 7/7 | 1.00 | 1.00 | 0.08 | 5 | 36.5% | 0.35 | 0.39 | 47.2% | 37.4% | 45.4% | 52.6%/43.7% | 4.5 (interpolated) | pass | 0.473 (unverified) | 0.19 |
| 193 | `cfg_f62d` | timeframe=15min, setups=both, lr_length=50, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=1.5 | 11/270/339 | 620 | 29.9% | 5.4% | 0.86 | -4.8% | 252 | 1.24 | 19.7% | 312.4 | 5/5 | 1.00 | 0.89 | -0.03 | 5 | 16.6% | 0.45 | 0.49 | 27.7% | 25.0% | 21.5% | 27.6%/20.4% | 6.8 (interpolated) | pass | 0.280 (unverified) | 0.98 |
| 194 | `cfg_04a2` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=2.0, stop=3.0 | 257/201/28 | 486 | 34.0% | 6.0% | 1.02 | -5.9% | 329 | 1.31 | 14.6% | 245.9 | 5/5 | 1.00 | 0.81 | 0.21 | 5 | 22.2% | 0.31 | 0.60 | 32.0% | 30.4% | 22.6% | 33.1%/26.7% | 9.9 (interpolated) | pass | 0.417 (unverified) | 0.77 |
| 195 | `cfg_2949` | timeframe=15min, setups=both, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=2.0, stop=1.5 | 228/302/317 | 847 | 43.1% | 7.4% | 0.99 | -7.3% | 216 | 1.24 | 23.5% | 433.3 | 6/6 | 1.00 | 0.75 | 0.23 | 4 | 29.2% | 0.32 | 0.59 | 39.0% | 37.3% | 28.8% | 39.5%/32.7% | 7.0 (interpolated) | pass | 0.384 (unverified) | 0.44 |
| 196 | `cfg_b48e` | timeframe=15min, setups=both, lr_length=50, lr_band=2.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=1.5 | 11/267/332 | 610 | 35.0% | 6.2% | 1.00 | -5.6% | 323 | 1.29 | 19.5% | 307.8 | 5/5 | 1.00 | 0.90 | 0.10 | 5 | 17.9% | 0.49 | 0.41 | 30.5% | 27.3% | 24.9% | 30.8%/24.3% | 7.7 (interpolated) | pass | 0.398 (unverified) | 0.90 |
| 197 | `cfg_caa3` | timeframe=15min, setups=linreg, lr_length=50, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=1.5 | 9/248/313 | 570 | 35.8% | 6.3% | 1.06 | -5.2% | 323 | 1.32 | 18.4% | 286.5 | 5/5 | 1.00 | 0.96 | 0.11 | 5 | 19.9% | 0.44 | 0.40 | 31.6% | 29.8% | 28.9% | 31.2%/24.8% | 8.2 (interpolated) | pass | 0.455 (unverified) | 1.08 |
| 198 | `cfg_7ba5` | timeframe=15min, setups=both, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=1.5 | 34/263/264 | 561 | 31.7% | 5.7% | 0.93 | -8.6% | 255 | 1.29 | 17.7% | 281.4 | 7/7 | 1.00 | 0.68 | 0.25 | 5 | 15.9% | 0.50 | 0.52 | 29.5% | 27.2% | 24.8% | 28.5%/23.1% | 7.8 (interpolated) | pass | 0.336 (unverified) | 0.53 |
| 199 | `cfg_0644` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 8/234/236 | 478 | 31.1% | 5.6% | 1.02 | -10.7% | 229 | 1.33 | 15.2% | 240.1 | 4/4 | 1.00 | 0.76 | 0.27 | 5 | 19.1% | 0.39 | 0.44 | 28.9% | 26.6% | 16.2% | 27.5%/23.5% | 9.0 (interpolated) | pass | 0.421 (unverified) | 0.89 |
| 200 | `cfg_c088` | timeframe=5min, setups=both, lr_length=200, lr_band=3.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=3.0 | 143/264/154 | 561 | 32.6% | 5.8% | 1.00 | -4.4% | 272 | 1.30 | 19.3% | 279.3 | 5/5 | 1.00 | 1.28 | -0.28 | 5 | 16.1% | 0.48 | 0.42 | 29.0% | 26.5% | 34.9% | 29.4%/22.1% | 8.2 (interpolated) | pass | 0.400 (unverified) | 0.02 |
| 201 | `cfg_66b4` | timeframe=15min, setups=both, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=1.5 | 34/263/264 | 561 | 31.7% | 5.7% | 0.93 | -8.6% | 255 | 1.29 | 17.7% | 281.4 | 7/7 | 1.00 | 0.68 | 0.25 | 5 | 15.9% | 0.50 | 0.52 | 29.5% | 27.2% | 24.8% | 30.1%/24.0% | 7.8 (interpolated) | pass | 0.336 (unverified) | 0.53 |
| 202 | `cfg_3137` | timeframe=5min, setups=linreg, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=1.5 | 46/126/236 | 408 | 25.3% | 4.6% | 1.04 | -4.8% | 441 | 1.40 | 11.6% | 203.4 | 4/4 | 1.00 | 0.98 | 0.05 | 4 | 16.9% | 0.33 | 0.45 | 23.3% | 21.9% | 24.7% | 23.4%/20.3% | 8.7 (interpolated) | pass | 0.433 (unverified) | 0.25 |
| 203 | `cfg_8316` | timeframe=5min, setups=linreg, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=1.5 | 46/126/236 | 408 | 25.3% | 4.6% | 1.04 | -4.8% | 441 | 1.40 | 11.6% | 203.4 | 4/4 | 1.00 | 0.98 | 0.06 | 4 | 16.9% | 0.33 | 0.45 | 23.3% | 21.9% | 24.7% | 23.8%/21.4% | 8.7 (interpolated) | pass | 0.433 (unverified) | 0.25 |
| 204 | `cfg_4e14` | timeframe=15min, setups=both, lr_length=100, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 9/258/284 | 551 | 27.6% | 5.0% | 0.83 | -9.5% | 274 | 1.26 | 17.7% | 274.3 | 5/5 | 1.00 | 0.87 | -0.03 | 4 | 13.8% | 0.50 | 0.60 | 24.9% | 22.5% | 15.4% | 25.3%/17.5% | 7.0 (interpolated) | pass | 0.253 (unverified) | 0.84 |
| 205 | `cfg_1c46` | timeframe=5min, setups=both, lr_length=200, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 248/198/553 | 999 | 35.8% | 6.3% | 0.94 | -8.3% | 303 | 1.20 | 21.6% | 509.6 | 5/5 | 1.00 | 0.82 | 0.11 | 5 | 19.4% | 0.45 | 0.52 | 30.9% | 26.4% | 19.1% | 33.4%/28.9% | 5.2 (interpolated) | pass | 0.343 (unverified) | 0.11 |
| 206 | `cfg_cd83` | timeframe=5min, setups=both, lr_length=200, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 120/260/604 | 984 | 41.2% | 7.1% | 0.99 | -8.1% | 318 | 1.22 | 23.7% | 503.7 | 4/4 | 1.00 | 0.84 | 0.15 | 5 | 22.5% | 0.43 | 0.48 | 34.0% | 30.4% | 27.1% | 35.9%/29.5% | 5.8 (interpolated) | pass | 0.389 (unverified) | 0.23 |
| 207 | `cfg_62fc` | timeframe=15min, setups=linreg, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 17/68/53 | 138 | 15.7% | 3.0% | 0.96 | -3.7% | 542 | 1.67 | 4.5% | 69.2 | 4/4 | 1.00 | 0.73 | 0.23 | 4 | 8.9% | 0.40 | 0.69 | 15.0% | 14.5% | 13.6% | 15.0%/12.4% | 15.8 (interpolated) | pass | 0.356 (unverified) | 0.47 |
| 208 | `cfg_d7ff` | timeframe=15min, setups=linreg, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=off, ce_mult=2.0, stop=1.5 | 17/68/53 | 138 | 15.7% | 3.0% | 0.96 | -3.7% | 542 | 1.67 | 4.5% | 69.2 | 4/4 | 1.00 | 0.73 | 0.23 | 4 | 8.9% | 0.40 | 0.69 | 15.0% | 14.5% | 13.6% | 14.7%/12.3% | 15.8 (interpolated) | pass | 0.356 (unverified) | 0.47 |
| 209 | `cfg_a4d7` | timeframe=5min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=3.0 | 503/323/141 | 967 | 43.1% | 7.4% | 1.02 | -8.8% | 491 | 1.23 | 24.8% | 487.2 | 4/8 | 1.00 | 0.84 | 0.18 | 4 | 24.1% | 0.36 | 0.47 | 40.3% | 35.0% | 40.3% | 38.8%/30.8% | 6.3 (interpolated) | pass | 0.417 (unverified) | 0.24 |
| 210 | `cfg_d673` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 644/173/561 | 1378 | 39.2% | 6.8% | 1.06 | -5.6% | 242 | 1.20 | 21.5% | 691.1 | 5/5 | 1.00 | 0.95 | 0.11 | 5 | 25.8% | 0.31 | 0.43 | 34.0% | 26.5% | 21.3% | 35.7%/30.4% | 4.5 (interpolated) | pass | 0.453 (unverified) | 0.17 |
| 211 | `cfg_dff0` | timeframe=15min, setups=linreg, lr_length=50, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=none | 287/242/0 | 529 | 28.3% | 5.1% | 0.81 | -5.7% | 248 | 1.25 | 19.9% | 266.7 | 5/5 | 1.00 | 0.76 | 0.05 | 5 | 20.0% | 0.29 | 0.50 | 27.1% | 23.9% | 28.9% | 25.1%/19.6% | 7.7 (interpolated) | pass | 0.249 (unverified) | 0.74 |
| 212 | `cfg_3d82` | timeframe=5min, setups=linreg, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=3.0 | 330/117/145 | 592 | 35.4% | 6.3% | 0.95 | -5.9% | 134 | 1.28 | 16.7% | 301.5 | 6/6 | 1.00 | 0.87 | 0.08 | 5 | 20.8% | 0.41 | 0.55 | 32.6% | 29.9% | 27.8% | 33.4%/28.0% | 8.0 (interpolated) | pass | 0.346 (unverified) | -0.16 |
| 213 | `cfg_ddab` | timeframe=15min, setups=both, lr_length=100, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 38/241/274 | 553 | 26.5% | 4.8% | 0.81 | -9.6% | 284 | 1.25 | 17.3% | 275.7 | 6/6 | 1.00 | 0.83 | -0.02 | 4 | 12.4% | 0.53 | 0.63 | 23.3% | 21.2% | 17.9% | 24.1%/17.2% | 6.8 (interpolated) | pass | 0.233 (unverified) | 0.58 |
| 214 | `cfg_d69c` | timeframe=15min, setups=both, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=none | 239/515/0 | 754 | 58.7% | 9.7% | 1.02 | -12.4% | 311 | 1.25 | 36.4% | 384.0 | 4/4 | 1.00 | 0.80 | 0.22 | 4 | 34.1% | 0.42 | 0.42 | 51.5% | 47.3% | 40.0% | 53.0%/41.9% | 9.4 (interpolated) | pass | 0.419 (unverified) | 0.45 |
| 215 | `cfg_d581` | timeframe=15min, setups=both, lr_length=100, lr_band=3.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=1.5 | 6/149/158 | 313 | 21.7% | 4.0% | 0.91 | -5.4% | 152 | 1.38 | 10.2% | 156.9 | 5/5 | 1.00 | 1.11 | -0.20 | 5 | 13.9% | 0.36 | 0.61 | 17.7% | 16.8% | 15.1% | 18.5%/13.2% | 9.2 (interpolated) | pass | 0.314 (unverified) | 0.15 |
| 216 | `cfg_f11e` | timeframe=15min, setups=both, lr_length=100, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=1.5 | 6/149/158 | 313 | 21.7% | 4.0% | 0.91 | -5.4% | 152 | 1.38 | 10.2% | 156.9 | 5/5 | 1.00 | 1.11 | -0.20 | 5 | 13.9% | 0.36 | 0.61 | 17.7% | 16.8% | 15.1% | 17.3%/13.6% | 9.2 (interpolated) | pass | 0.314 (unverified) | 0.15 |
| 217 | `cfg_b7f9` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 742/191/644 | 1577 | 42.0% | 7.3% | 1.04 | -6.1% | 279 | 1.19 | 23.9% | 791.0 | 5/5 | 1.00 | 0.98 | 0.07 | 4 | 24.9% | 0.37 | 0.40 | 35.4% | 28.2% | 21.8% | 38.6%/33.1% | 4.3 (interpolated) | pass | 0.440 (unverified) | 0.14 |
| 218 | `cfg_c979` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=none | 615/230/0 | 845 | 44.0% | 7.6% | 0.95 | -10.3% | 215 | 1.23 | 24.3% | 424.3 | 6/6 | 1.00 | 0.83 | 0.12 | 5 | 26.5% | 0.39 | 0.57 | 41.2% | 38.0% | 41.2% | 41.8%/34.0% | 7.1 (interpolated) | pass | 0.351 (unverified) | 0.53 |
| 219 | `cfg_babc` | timeframe=5min, setups=both, lr_length=200, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=3.0 | 142/260/154 | 556 | 31.0% | 5.6% | 0.96 | -4.3% | 189 | 1.29 | 19.2% | 276.6 | 5/5 | 1.00 | 1.23 | -0.27 | 5 | 14.9% | 0.49 | 0.44 | 27.9% | 23.3% | 32.9% | 26.8%/22.4% | 7.8 (interpolated) | pass | 0.369 (unverified) | 0.13 |
| 220 | `cfg_39f3` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=3.0 | 536/253/178 | 967 | 44.1% | 7.6% | 0.95 | -9.4% | 209 | 1.21 | 25.7% | 488.4 | 7/7 | 1.00 | 0.89 | 0.07 | 5 | 24.8% | 0.42 | 0.53 | 39.3% | 33.9% | 38.1% | 39.7%/33.7% | 6.2 (interpolated) | pass | 0.357 (unverified) | 0.51 |
| 221 | `cfg_00db` | timeframe=5min, setups=both, lr_length=200, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 434/380/969 | 1783 | 50.1% | 8.5% | 1.00 | -6.6% | 240 | 1.16 | 36.5% | 908.2 | 6/6 | 1.00 | 0.92 | 0.08 | 5 | 34.9% | 0.30 | 0.42 | 38.7% | 32.9% | 48.1% | 46.5%/36.2% | 3.9 (interpolated) | pass | 0.402 (unverified) | 0.03 |
| 222 | `cfg_dc51` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=none | 170/422/0 | 592 | 50.0% | 8.5% | 1.03 | -9.7% | 138 | 1.28 | 27.0% | 300.1 | 4/4 | 1.00 | 0.78 | 0.25 | 5 | 34.0% | 0.32 | 0.45 | 47.1% | 43.5% | 39.3% | 47.6%/41.2% | 11.0 (interpolated) | pass | 0.426 (unverified) | 0.76 |
| 223 | `cfg_d283` | timeframe=5min, setups=both, lr_length=200, lr_band=2.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=3.0 | 742/419/261 | 1422 | 51.9% | 8.7% | 0.95 | -6.6% | 158 | 1.17 | 38.8% | 718.9 | 7/7 | 1.00 | 0.79 | 0.16 | 5 | 34.4% | 0.34 | 0.47 | 42.8% | 37.0% | 58.5% | 47.0%/36.0% | 5.1 (interpolated) | pass | 0.358 (unverified) | 0.06 |
| 224 | `cfg_1b93` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 408/369/939 | 1716 | 57.7% | 9.5% | 1.09 | -7.9% | 259 | 1.19 | 35.3% | 869.1 | 7/7 | 1.00 | 0.88 | 0.21 | 5 | 37.9% | 0.34 | 0.40 | 48.4% | 37.0% | 42.8% | 51.4%/42.9% | 4.6 (interpolated) | pass | 0.485 (unverified) | 0.18 |
| 225 | `cfg_5c94` | timeframe=15min, setups=both, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 180/297/314 | 791 | 39.0% | 6.8% | 0.92 | -7.6% | 378 | 1.23 | 22.9% | 403.5 | 6/6 | 1.00 | 0.75 | 0.17 | 4 | 26.2% | 0.33 | 0.65 | 37.8% | 34.6% | 29.3% | 36.9%/29.5% | 7.1 (interpolated) | pass | 0.322 (unverified) | 0.38 |
| 226 | `cfg_340b` | timeframe=15min, setups=both, lr_length=50, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=2.0, stop=1.5 | 314/357/480 | 1151 | 51.0% | 8.6% | 1.03 | -6.9% | 292 | 1.21 | 31.1% | 581.9 | 5/5 | 1.00 | 0.87 | 0.17 | 5 | 26.2% | 0.49 | 0.50 | 42.5% | 35.0% | 38.2% | 45.5%/34.1% | 5.8 (interpolated) | pass | 0.427 (unverified) | 0.63 |
| 227 | `cfg_6a08` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=none | 99/279/0 | 378 | 41.4% | 7.2% | 1.02 | -7.8% | 403 | 1.35 | 17.2% | 192.9 | 4/4 | 1.00 | 0.74 | 0.28 | 5 | 25.9% | 0.30 | 0.53 | 37.4% | 36.7% | 34.7% | 37.7%/33.0% | 14.0 (interpolated) | pass | 0.420 (unverified) | 0.71 |
| 228 | `cfg_44e7` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 234/169/526 | 929 | 37.8% | 6.6% | 1.07 | -8.0% | 156 | 1.24 | 18.9% | 471.2 | 5/5 | 1.00 | 1.00 | 0.06 | 5 | 24.7% | 0.29 | 0.42 | 33.0% | 28.9% | 21.9% | 33.7%/28.7% | 5.7 (interpolated) | pass | 0.459 (unverified) | 0.06 |
| 229 | `cfg_f14b` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=secondary, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=3.0 | 903/482/230 | 1615 | 60.1% | 9.9% | 1.00 | -9.6% | 297 | 1.17 | 38.7% | 815.0 | 7/7 | 1.00 | 0.73 | 0.27 | 5 | 38.0% | 0.33 | 0.47 | 52.6% | 37.5% | 63.2% | 53.7%/40.8% | 5.0 (interpolated) | pass | 0.402 (unverified) | -0.02 |
| 230 | `cfg_cc31` | timeframe=5min, setups=both, lr_length=50, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 201/462/1112 | 1775 | 59.1% | 9.7% | 0.99 | -8.5% | 148 | 1.17 | 39.8% | 899.0 | 5/5 | 1.00 | 0.80 | 0.20 | 5 | 34.5% | 0.38 | 0.46 | 54.7% | 41.5% | 45.6% | 56.7%/46.9% | 4.8 (interpolated) | pass | 0.391 (unverified) | 0.17 |
| 231 | `cfg_3085` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=3.0 | 764/426/276 | 1466 | 58.7% | 9.7% | 1.03 | -7.7% | 288 | 1.18 | 39.6% | 739.6 | 8/8 | 1.00 | 0.85 | 0.18 | 5 | 41.8% | 0.29 | 0.44 | 50.5% | 44.3% | 60.5% | 53.3%/43.4% | 5.5 (interpolated) | pass | 0.425 (unverified) | 0.16 |
| 232 | `cfg_c0c4` | timeframe=15min, setups=linreg, lr_length=50, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=off, ce_mult=4.0, stop=1.5 | 21/378/528 | 927 | 47.7% | 8.1% | 0.99 | -8.6% | 325 | 1.22 | 29.5% | 468.5 | 5/5 | 1.00 | 0.81 | 0.18 | 5 | 26.5% | 0.44 | 0.46 | 42.6% | 36.4% | 39.7% | 40.3%/31.9% | 6.6 (interpolated) | pass | 0.388 (unverified) | 0.71 |
| 233 | `cfg_eeaa` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 29/223/229 | 481 | 29.5% | 5.3% | 0.99 | -10.5% | 229 | 1.32 | 15.0% | 242.0 | 5/5 | 1.00 | 0.81 | 0.18 | 5 | 16.9% | 0.43 | 0.46 | 27.9% | 24.9% | 17.2% | 26.5%/18.3% | 8.7 (interpolated) | pass | 0.386 (unverified) | 0.67 |
| 234 | `cfg_dca0` | timeframe=5min, setups=linreg, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=3.0 | 339/143/129 | 611 | 40.1% | 7.0% | 1.01 | -6.4% | 280 | 1.29 | 18.5% | 309.1 | 7/7 | 1.00 | 0.86 | 0.15 | 5 | 27.4% | 0.29 | 0.54 | 37.5% | 33.7% | 36.0% | 36.4%/30.7% | 8.9 (interpolated) | pass | 0.408 (unverified) | 0.32 |
| 235 | `cfg_3aca` | timeframe=5min, setups=linreg, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=none | 468/119/0 | 587 | 31.3% | 5.6% | 0.84 | -5.3% | 186 | 1.25 | 17.1% | 297.9 | 5/5 | 1.00 | 0.64 | 0.20 | 5 | 16.5% | 0.47 | 0.62 | 29.9% | 27.2% | 26.2% | 31.1%/24.5% | 7.6 (interpolated) | pass | 0.256 (unverified) | -0.17 |
| 236 | `cfg_fc57` | timeframe=15min, setups=both, lr_length=50, lr_band=1.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=1.5 | 9/298/337 | 644 | 33.5% | 5.9% | 0.92 | -6.0% | 401 | 1.26 | 19.7% | 323.6 | 4/4 | 1.00 | 0.83 | 0.09 | 4 | 20.8% | 0.34 | 0.51 | 30.6% | 28.1% | 31.4% | 30.6%/24.9% | 7.4 (interpolated) | pass | 0.326 (unverified) | 0.71 |
| 237 | `cfg_32a6` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 173/261/278 | 712 | 31.8% | 5.7% | 0.91 | -8.2% | 267 | 1.23 | 19.5% | 355.8 | 4/4 | 1.00 | 0.83 | 0.08 | 5 | 19.1% | 0.40 | 0.60 | 28.2% | 24.6% | 23.3% | 31.3%/22.9% | 6.6 (interpolated) | pass | 0.323 (unverified) | 0.53 |
| 238 | `cfg_5798` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=4.0, stop=3.0 | 303/342/292 | 937 | 47.9% | 8.1% | 0.97 | -9.9% | 274 | 1.21 | 29.8% | 474.8 | 5/5 | 1.00 | 0.87 | 0.10 | 5 | 34.1% | 0.29 | 0.47 | 43.1% | 38.2% | 43.4% | 44.0%/37.0% | 6.9 (interpolated) | pass | 0.371 (unverified) | -0.05 |
| 239 | `cfg_741b` | timeframe=15min, setups=both, lr_length=50, lr_band=1.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=1.5 | 125/265/287 | 677 | 34.1% | 6.0% | 0.96 | -8.7% | 444 | 1.26 | 18.9% | 340.4 | 4/4 | 1.00 | 0.87 | 0.09 | 4 | 21.6% | 0.33 | 0.47 | 30.9% | 25.8% | 36.7% | 29.9%/22.9% | 7.1 (interpolated) | pass | 0.366 (unverified) | 0.59 |
| 240 | `cfg_3143` | timeframe=5min, setups=linreg, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=3.0 | 191/117/68 | 376 | 20.5% | 3.8% | 0.84 | -7.3% | 415 | 1.30 | 12.5% | 187.9 | 6/6 | 1.00 | 0.89 | -0.06 | 4 | 11.3% | 0.44 | 0.55 | 19.0% | 16.1% | 20.8% | 18.4%/14.4% | 7.7 (interpolated) | pass | 0.272 (unverified) | 0.01 |
| 241 | `cfg_58e4` | timeframe=5min, setups=linreg, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=3.0 | 191/117/68 | 376 | 20.5% | 3.8% | 0.84 | -7.3% | 415 | 1.30 | 12.5% | 187.9 | 6/6 | 1.00 | 0.91 | -0.07 | 4 | 11.3% | 0.44 | 0.55 | 19.0% | 16.1% | 20.8% | 18.2%/13.5% | 7.7 (interpolated) | pass | 0.272 (unverified) | 0.01 |
| 242 | `cfg_fb58` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=3.0 | 320/444/322 | 1086 | 52.4% | 8.8% | 0.97 | -9.9% | 279 | 1.19 | 35.3% | 553.0 | 6/6 | 1.00 | 0.85 | 0.12 | 4 | 29.5% | 0.39 | 0.46 | 47.0% | 38.7% | 68.6% | 48.2%/35.7% | 6.3 (interpolated) | pass | 0.371 (unverified) | 0.29 |
| 243 | `cfg_6c55` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=1.5 | 287/199/598 | 1084 | 41.7% | 7.2% | 1.04 | -8.4% | 177 | 1.22 | 21.2% | 550.0 | 5/5 | 1.00 | 0.94 | 0.10 | 5 | 27.4% | 0.29 | 0.50 | 36.4% | 31.8% | 32.6% | 36.6%/30.7% | 5.6 (interpolated) | pass | 0.430 (unverified) | -0.07 |
| 244 | `cfg_f28e` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 595/160/541 | 1296 | 33.8% | 6.0% | 0.97 | -6.8% | 179 | 1.19 | 19.3% | 653.2 | 4/4 | 1.00 | 0.86 | 0.11 | 4 | 18.2% | 0.46 | 0.46 | 27.7% | 19.8% | 22.4% | 30.0%/25.2% | 4.1 (interpolated) | pass | 0.370 (unverified) | 0.17 |
| 245 | `cfg_6119` | timeframe=5min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=3.0, stop=1.5 | 62/101/148 | 311 | 15.8% | 3.0% | 0.99 | -3.1% | 358 | 1.48 | 6.0% | 153.5 | 3/7 | 1.00 | 0.87 | 0.12 | 4 | 9.2% | 0.38 | 0.70 | 14.3% | 13.3% | 20.5% | 13.9%/10.7% | 7.5 (interpolated) | pass | 0.376 (unverified) | 0.13 |
| 246 | `cfg_c114` | timeframe=15min, setups=both, lr_length=200, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 107/430/520 | 1057 | 42.5% | 7.3% | 0.88 | -11.4% | 394 | 1.18 | 32.2% | 531.1 | 5/5 | 1.00 | 0.91 | -0.03 | 5 | 23.6% | 0.44 | 0.47 | 38.6% | 34.7% | 25.7% | 41.0%/32.7% | 5.7 (interpolated) | pass | 0.303 (unverified) | 0.64 |
| 247 | `cfg_1dc7` | timeframe=5min, setups=both, lr_length=50, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 372/298/876 | 1546 | 54.5% | 9.1% | 1.07 | -7.6% | 104 | 1.19 | 31.0% | 785.0 | 6/6 | 1.00 | 0.80 | 0.27 | 5 | 30.9% | 0.41 | 0.42 | 46.7% | 36.6% | 24.4% | 48.9%/37.0% | 4.8 (interpolated) | pass | 0.464 (unverified) | 0.06 |
| 248 | `cfg_4a92` | timeframe=5min, setups=both, lr_length=200, lr_band=1.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=1.5 | 550/152/341 | 1043 | 25.4% | 4.6% | 0.98 | -5.3% | 305 | 1.24 | 14.3% | 517.7 | 4/4 | 1.00 | 1.05 | -0.07 | 4 | 14.8% | 0.42 | 0.48 | 20.3% | 15.8% | 17.9% | 23.4%/19.4% | 4.0 (interpolated) | pass | 0.380 (unverified) | 0.04 |
| 249 | `cfg_add7` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=3.0 | 458/223/171 | 852 | 40.2% | 7.0% | 0.91 | -9.0% | 173 | 1.22 | 23.9% | 430.4 | 7/7 | 1.00 | 0.78 | 0.14 | 5 | 21.2% | 0.45 | 0.56 | 34.1% | 29.6% | 33.0% | 36.6%/29.6% | 6.5 (interpolated) | pass | 0.320 (unverified) | 0.60 |
| 250 | `cfg_56d3` | timeframe=5min, setups=both, lr_length=100, lr_band=1.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=3.0 | 174/272/205 | 651 | 26.8% | 4.9% | 0.81 | -5.5% | 215 | 1.21 | 21.1% | 322.5 | 6/6 | 1.00 | 1.08 | -0.27 | 5 | 17.0% | 0.37 | 0.47 | 25.2% | 22.3% | 40.9% | 25.5%/21.2% | 6.2 (interpolated) | pass | 0.248 (unverified) | 0.26 |
| 251 | `cfg_8adc` | timeframe=15min, setups=both, lr_length=200, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=3.0 | 285/498/154 | 937 | 48.5% | 8.2% | 0.91 | -12.0% | 402 | 1.19 | 36.6% | 472.6 | 6/6 | 0.83 | 0.84 | 0.07 | 5 | 31.6% | 0.35 | 0.48 | 44.7% | 41.2% | 21.8% | 48.1%/37.9% | 7.0 (interpolated) | pass | 0.327 (unverified) | 0.46 |
| 252 | `cfg_30d8` | timeframe=5min, setups=both, lr_length=200, lr_band=1.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=1.5 | 569/153/355 | 1077 | 25.7% | 4.7% | 0.98 | -4.9% | 241 | 1.23 | 14.6% | 534.8 | 4/4 | 1.00 | 1.07 | -0.10 | 4 | 15.4% | 0.40 | 0.47 | 20.6% | 16.1% | 18.5% | 24.5%/20.6% | 4.0 (interpolated) | pass | 0.377 (unverified) | 0.00 |
| 253 | `cfg_2f5b` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 294/270/679 | 1243 | 36.3% | 6.4% | 0.92 | -7.4% | 199 | 1.18 | 24.8% | 630.4 | 5/5 | 1.00 | 0.97 | -0.05 | 4 | 22.6% | 0.38 | 0.48 | 33.4% | 28.2% | 35.8% | 35.0%/27.3% | 4.7 (interpolated) | pass | 0.330 (unverified) | -0.01 |
| 254 | `cfg_1a06` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=3.0 | 370/475/350 | 1195 | 51.7% | 8.7% | 0.92 | -8.0% | 179 | 1.17 | 38.5% | 608.1 | 6/6 | 1.00 | 0.80 | 0.12 | 5 | 28.0% | 0.40 | 0.46 | 40.4% | 35.7% | 59.9% | 43.7%/35.4% | 5.7 (interpolated) | pass | 0.332 (unverified) | 0.37 |
| 255 | `cfg_37c2` | timeframe=15min, setups=linreg, lr_length=50, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=off, ce_mult=2.0, stop=1.5 | 204/311/429 | 944 | 43.3% | 7.5% | 0.99 | -7.0% | 272 | 1.22 | 27.2% | 478.3 | 5/5 | 1.00 | 0.80 | 0.19 | 5 | 23.9% | 0.45 | 0.43 | 39.3% | 34.2% | 37.0% | 39.3%/30.6% | 6.2 (interpolated) | pass | 0.388 (unverified) | 0.48 |
| 256 | `cfg_08f8` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 710/183/626 | 1519 | 37.6% | 6.6% | 0.98 | -7.1% | 228 | 1.18 | 22.3% | 761.2 | 4/4 | 1.00 | 0.97 | 0.01 | 5 | 22.3% | 0.41 | 0.41 | 32.4% | 24.9% | 22.7% | 35.2%/28.5% | 4.1 (interpolated) | pass | 0.379 (unverified) | 0.15 |
| 257 | `cfg_abc2` | timeframe=5min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 261/272/563 | 1096 | 38.2% | 6.7% | 1.02 | -4.8% | 183 | 1.23 | 22.0% | 547.7 | 3/7 | 1.00 | 1.01 | 0.00 | 5 | 22.5% | 0.41 | 0.46 | 34.3% | 28.5% | 26.3% | 35.7%/27.2% | 5.3 (interpolated) | pass | 0.412 (unverified) | -0.02 |
| 258 | `cfg_f2df` | timeframe=15min, setups=linreg, lr_length=50, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 17/362/517 | 896 | 41.9% | 7.3% | 0.92 | -7.9% | 342 | 1.20 | 28.9% | 453.6 | 5/5 | 1.00 | 0.79 | 0.13 | 5 | 25.9% | 0.38 | 0.45 | 36.2% | 32.8% | 32.7% | 37.9%/26.8% | 6.3 (interpolated) | pass | 0.331 (unverified) | 0.83 |
| 259 | `cfg_f0de` | timeframe=15min, setups=both, lr_length=50, lr_band=2.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=none | 310/259/0 | 569 | 28.4% | 5.1% | 0.79 | -6.1% | 226 | 1.23 | 21.0% | 287.5 | 5/5 | 1.00 | 0.76 | 0.03 | 5 | 19.7% | 0.31 | 0.52 | 25.0% | 23.2% | 26.1% | 25.2%/20.0% | 6.5 (interpolated) | pass | 0.234 (unverified) | 0.70 |
| 260 | `cfg_0590` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=none | 109/317/0 | 426 | 38.3% | 6.7% | 1.03 | -12.7% | 139 | 1.36 | 19.7% | 214.9 | 4/4 | 1.00 | 0.63 | 0.40 | 5 | 25.9% | 0.32 | 0.39 | 34.5% | 32.4% | 37.9% | 33.9%/27.3% | 11.7 (interpolated) | pass | 0.432 (unverified) | 0.76 |
| 261 | `cfg_53ce` | timeframe=15min, setups=both, lr_length=50, lr_band=2.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=1.5 | 96/229/288 | 613 | 29.0% | 5.2% | 0.92 | -5.3% | 243 | 1.27 | 18.4% | 309.0 | 5/5 | 1.00 | 0.90 | 0.02 | 5 | 16.0% | 0.45 | 0.44 | 27.0% | 24.7% | 22.5% | 26.2%/19.4% | 6.6 (interpolated) | pass | 0.328 (unverified) | 0.71 |
| 262 | `cfg_3945` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=3.0 | 1129/200/99 | 1428 | 36.1% | 6.4% | 0.90 | -6.3% | 233 | 1.17 | 24.1% | 714.1 | 5/5 | 1.00 | 0.88 | 0.02 | 4 | 20.8% | 0.42 | 0.43 | 26.9% | 22.0% | 25.2% | 32.3%/24.3% | 4.0 (interpolated) | pass | 0.312 (unverified) | 0.02 |
| 263 | `cfg_39a3` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=4.0, stop=none | 129/294/0 | 423 | 38.4% | 6.7% | 0.93 | -12.0% | 591 | 1.29 | 18.3% | 215.6 | 4/4 | 1.00 | 0.63 | 0.30 | 5 | 21.6% | 0.36 | 0.58 | 37.5% | 34.8% | 29.1% | 35.4%/28.4% | 12.0 (interpolated) | pass | 0.337 (unverified) | 0.87 |
| 264 | `cfg_6675` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=3.0 | 342/286/49 | 677 | 34.6% | 6.1% | 0.89 | -8.9% | 397 | 1.23 | 21.6% | 340.8 | 5/5 | 1.00 | 0.85 | 0.04 | 5 | 20.5% | 0.41 | 0.56 | 29.5% | 26.4% | 24.0% | 31.1%/21.4% | 7.0 (interpolated) | pass | 0.308 (unverified) | 0.48 |
| 265 | `cfg_821d` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=2.0, stop=1.5 | 154/181/172 | 507 | 29.3% | 5.3% | 0.96 | -4.8% | 411 | 1.29 | 13.2% | 256.1 | 4/4 | 1.00 | 0.76 | 0.20 | 5 | 18.4% | 0.34 | 0.68 | 26.7% | 24.5% | 17.6% | 27.2%/21.1% | 7.9 (interpolated) | pass | 0.360 (unverified) | 0.77 |
| 266 | `cfg_5775` | timeframe=15min, setups=both, lr_length=50, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=1.5 | 98/233/292 | 623 | 27.0% | 4.9% | 0.83 | -7.7% | 213 | 1.24 | 18.7% | 313.5 | 5/5 | 1.00 | 0.83 | -0.01 | 5 | 14.8% | 0.45 | 0.51 | 25.2% | 21.9% | 18.0% | 25.3%/20.0% | 6.3 (interpolated) | pass | 0.256 (unverified) | 0.80 |
| 267 | `cfg_d05f` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 446/80/422 | 948 | 29.1% | 5.2% | 0.95 | -7.8% | 225 | 1.22 | 13.9% | 477.1 | 4/4 | 1.00 | 0.89 | 0.06 | 4 | 16.5% | 0.36 | 0.48 | 25.2% | 19.7% | 12.6% | 27.2%/21.0% | 4.7 (interpolated) | pass | 0.351 (unverified) | 0.27 |
| 268 | `cfg_4fe6` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=secondary, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=3.0 | 893/474/243 | 1610 | 48.3% | 8.2% | 0.87 | -8.9% | 195 | 1.15 | 37.4% | 809.2 | 6/6 | 1.00 | 0.66 | 0.21 | 5 | 29.4% | 0.39 | 0.53 | 39.7% | 32.3% | 61.0% | 43.1%/32.8% | 4.4 (interpolated) | pass | 0.285 (unverified) | -0.07 |
| 269 | `cfg_9a17` | timeframe=5min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=secondary, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=1.5 | 147/62/116 | 325 | 13.4% | 2.5% | 1.00 | -1.8% | 241 | 1.44 | 4.7% | 160.5 | 2/6 | 1.00 | 0.89 | 0.10 | 4 | 8.9% | 0.32 | 0.70 | 12.2% | 10.8% | 13.1% | 12.4%/9.1% | 6.4 (interpolated) | pass | 0.381 (unverified) | 0.08 |
| 270 | `cfg_7c98` | timeframe=5min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=3.0 | 363/277/109 | 749 | 31.4% | 5.6% | 0.91 | -6.2% | 259 | 1.23 | 18.7% | 373.3 | 4/8 | 1.00 | 0.69 | 0.22 | 4 | 18.9% | 0.40 | 0.62 | 29.3% | 26.3% | 33.2% | 28.4%/19.6% | 6.3 (interpolated) | pass | 0.314 (unverified) | 0.21 |
| 271 | `cfg_9cb1` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=3.0 | 1034/508/250 | 1792 | 54.8% | 9.1% | 0.92 | -9.1% | 259 | 1.15 | 42.0% | 905.6 | 7/7 | 1.00 | 0.76 | 0.16 | 4 | 32.9% | 0.36 | 0.49 | 41.2% | 32.4% | 60.7% | 49.6%/33.5% | 4.3 (interpolated) | pass | 0.329 (unverified) | 0.03 |
| 272 | `cfg_94e8` | timeframe=5min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=3.0, stop=1.5 | 35/37/67 | 139 | 9.4% | 1.8% | 0.85 | -2.2% | 221 | 1.62 | 2.7% | 70.5 | 3/7 | 1.00 | 0.83 | 0.02 | 3 | 3.8% | 0.59 | 0.77 | 8.8% | 8.3% | 8.9% | 8.6%/5.8% | 10.2 (interpolated) | pass | 0.244 (unverified) | 0.30 |
| 273 | `cfg_f037` | timeframe=5min, setups=linreg, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=none | 462/147/0 | 609 | 36.8% | 6.5% | 0.94 | -6.9% | 280 | 1.26 | 18.7% | 307.5 | 6/6 | 1.00 | 0.74 | 0.20 | 5 | 25.2% | 0.29 | 0.57 | 33.6% | 30.7% | 33.1% | 33.0%/27.2% | 8.5 (interpolated) | pass | 0.341 (unverified) | 0.34 |
| 274 | `cfg_d8b7` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=3.0 | 63/396/148 | 607 | 39.1% | 6.8% | 0.86 | -11.4% | 154 | 1.22 | 25.6% | 307.5 | 5/5 | 1.00 | 0.85 | 0.01 | 5 | 24.0% | 0.38 | 0.51 | 35.5% | 33.5% | 36.2% | 36.0%/28.5% | 8.6 (interpolated) | pass | 0.289 (unverified) | 0.71 |
| 275 | `cfg_0a40` | timeframe=5min, setups=linreg, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 91/156/415 | 662 | 32.7% | 5.8% | 0.90 | -6.0% | 253 | 1.26 | 16.7% | 332.8 | 5/5 | 1.00 | 0.79 | 0.11 | 5 | 21.0% | 0.31 | 0.62 | 30.4% | 28.5% | 27.2% | 30.8%/24.0% | 7.0 (interpolated) | pass | 0.303 (unverified) | 0.24 |
| 276 | `cfg_b585` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 118/227/576 | 921 | 37.9% | 6.6% | 1.00 | -8.4% | 214 | 1.23 | 21.2% | 466.3 | 4/4 | 1.00 | 1.11 | -0.11 | 5 | 24.5% | 0.35 | 0.43 | 33.6% | 28.5% | 24.6% | 34.6%/27.6% | 5.8 (interpolated) | pass | 0.401 (unverified) | 0.18 |
| 277 | `cfg_6f56` | timeframe=15min, setups=both, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=off, ce_mult=2.0, stop=1.5 | 329/363/413 | 1105 | 43.0% | 7.4% | 0.93 | -8.9% | 122 | 1.21 | 29.1% | 554.5 | 6/6 | 1.00 | 0.61 | 0.32 | 4 | 25.5% | 0.41 | 0.56 | 37.4% | 33.1% | 31.5% | 39.8%/32.6% | 5.7 (interpolated) | pass | 0.339 (unverified) | 0.58 |
| 278 | `cfg_7d7a` | timeframe=5min, setups=both, lr_length=200, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=none | 820/341/0 | 1161 | 50.0% | 8.5% | 0.97 | -9.3% | 241 | 1.19 | 33.3% | 590.7 | 6/6 | 1.00 | 0.76 | 0.21 | 5 | 33.5% | 0.33 | 0.43 | 43.5% | 36.5% | 42.4% | 45.1%/36.0% | 5.6 (interpolated) | pass | 0.373 (unverified) | 0.05 |
| 279 | `cfg_97ef` | timeframe=5min, setups=both, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 762/200/664 | 1626 | 39.8% | 6.9% | 0.98 | -7.2% | 235 | 1.17 | 25.2% | 814.3 | 4/4 | 1.00 | 0.87 | 0.11 | 5 | 23.7% | 0.37 | 0.40 | 31.0% | 25.2% | 22.6% | 36.3%/29.2% | 3.9 (interpolated) | pass | 0.378 (unverified) | 0.13 |
| 280 | `cfg_faf7` | timeframe=5min, setups=linreg, lr_length=100, lr_band=1.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=3.0 | 161/267/198 | 626 | 25.9% | 4.7% | 0.80 | -5.8% | 364 | 1.21 | 20.4% | 310.1 | 6/6 | 1.00 | 0.99 | -0.19 | 5 | 16.0% | 0.38 | 0.48 | 24.1% | 21.2% | 38.1% | 25.4%/21.1% | 6.4 (interpolated) | pass | 0.240 (unverified) | 0.28 |
| 281 | `cfg_4cb8` | timeframe=5min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=3.0 | 33/56/30 | 119 | 11.0% | 2.1% | 0.89 | -2.8% | 216 | 1.65 | 3.7% | 59.8 | 3/7 | 1.00 | 0.77 | 0.12 | 4 | 5.6% | 0.47 | 0.69 | 10.5% | 10.0% | 11.9% | 9.9%/7.9% | 13.6 (interpolated) | pass | 0.285 (unverified) | -0.11 |
| 282 | `cfg_dc1a` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 470/90/440 | 1000 | 29.8% | 5.4% | 0.92 | -10.0% | 443 | 1.21 | 15.6% | 501.2 | 5/5 | 1.00 | 0.78 | 0.15 | 4 | 16.4% | 0.43 | 0.49 | 25.5% | 20.1% | 12.6% | 26.4%/18.4% | 4.5 (interpolated) | pass | 0.330 (unverified) | 0.26 |
| 283 | `cfg_1369` | timeframe=15min, setups=both, lr_length=100, lr_band=2.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 16/381/419 | 816 | 36.9% | 6.5% | 0.87 | -10.4% | 290 | 1.22 | 26.2% | 406.1 | 6/6 | 1.00 | 0.66 | 0.21 | 4 | 17.7% | 0.52 | 0.53 | 33.6% | 28.6% | 18.4% | 34.1%/26.4% | 6.6 (interpolated) | pass | 0.282 (unverified) | 0.57 |
| 284 | `cfg_967c` | timeframe=15min, setups=both, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 193/270/310 | 773 | 29.9% | 5.4% | 0.80 | -7.7% | 397 | 1.20 | 21.3% | 387.7 | 5/5 | 1.00 | 0.91 | -0.11 | 4 | 16.1% | 0.46 | 0.73 | 24.5% | 22.3% | 26.4% | 28.0%/19.8% | 5.9 (interpolated) | pass | 0.232 (unverified) | 0.44 |
| 285 | `cfg_e7e8` | timeframe=5min, setups=both, lr_length=200, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=none | 901/365/0 | 1266 | 53.4% | 8.9% | 0.97 | -9.7% | 185 | 1.19 | 34.6% | 644.0 | 6/6 | 1.00 | 0.72 | 0.25 | 5 | 36.6% | 0.32 | 0.49 | 47.4% | 38.6% | 46.0% | 48.8%/40.4% | 5.6 (interpolated) | pass | 0.372 (unverified) | 0.05 |
| 286 | `cfg_f81c` | timeframe=5min, setups=linreg, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=off, ce_mult=4.0, stop=1.5 | 92/161/430 | 683 | 32.6% | 5.8% | 0.87 | -6.1% | 246 | 1.25 | 17.0% | 344.0 | 5/5 | 1.00 | 0.86 | 0.00 | 4 | 21.5% | 0.34 | 0.62 | 29.2% | 27.4% | 33.8% | 30.5%/24.2% | 6.7 (interpolated) | pass | 0.281 (unverified) | 0.08 |
| 287 | `cfg_a040` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=none | 388/287/0 | 675 | 35.9% | 6.3% | 0.91 | -8.9% | 364 | 1.24 | 21.8% | 339.6 | 4/4 | 1.00 | 0.75 | 0.16 | 5 | 20.2% | 0.44 | 0.54 | 30.3% | 26.8% | 25.3% | 31.8%/24.8% | 7.5 (interpolated) | pass | 0.327 (unverified) | 0.57 |
| 288 | `cfg_14a1` | timeframe=5min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=1.5 | 61/21/60 | 142 | 8.4% | 1.6% | 0.87 | -2.1% | 221 | 1.59 | 2.1% | 72.4 | 2/6 | 1.00 | 0.83 | 0.04 | 3 | 3.1% | 0.62 | 0.65 | 7.7% | 7.2% | 8.0% | 7.2%/5.4% | 9.0 (interpolated) | pass | 0.282 (unverified) | 0.43 |
| 289 | `cfg_f65d` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=3.0 | 732/88/76 | 896 | 27.7% | 5.0% | 0.86 | -7.3% | 217 | 1.20 | 15.4% | 452.0 | 5/5 | 1.00 | 0.81 | 0.05 | 4 | 14.7% | 0.40 | 0.51 | 24.4% | 17.1% | 13.8% | 25.8%/19.6% | 4.8 (interpolated) | pass | 0.282 (unverified) | 0.11 |
| 290 | `cfg_bf6d` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 106/174/167 | 447 | 26.7% | 4.9% | 0.90 | -3.9% | 226 | 1.30 | 12.5% | 224.2 | 4/4 | 1.00 | 0.75 | 0.15 | 5 | 16.8% | 0.34 | 0.75 | 24.1% | 22.1% | 17.9% | 24.3%/16.4% | 7.9 (interpolated) | pass | 0.308 (unverified) | 0.60 |
| 291 | `cfg_2568` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=none | 160/158/0 | 318 | 23.2% | 4.3% | 0.83 | -11.0% | 551 | 1.36 | 11.3% | 160.2 | 4/4 | 1.00 | 0.57 | 0.26 | 4 | 11.8% | 0.49 | 0.63 | 21.4% | 19.5% | 22.0% | 22.4%/17.3% | 10.4 (interpolated) | pass | 0.260 (unverified) | 0.65 |
| 292 | `cfg_51ce` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=2.0, stop=none | 160/158/0 | 318 | 23.2% | 4.3% | 0.83 | -11.0% | 551 | 1.36 | 11.3% | 160.2 | 4/4 | 1.00 | 0.57 | 0.26 | 4 | 11.8% | 0.49 | 0.63 | 21.4% | 19.5% | 22.0% | 22.6%/16.5% | 10.4 (interpolated) | pass | 0.260 (unverified) | 0.66 |
| 293 | `cfg_9db2` | timeframe=5min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 547/171/448 | 1166 | 33.8% | 6.0% | 1.01 | -4.8% | 341 | 1.23 | 17.3% | 580.0 | 2/6 | 1.00 | 0.86 | 0.15 | 5 | 19.8% | 0.41 | 0.45 | 28.2% | 23.3% | 15.1% | 29.5%/22.3% | 4.4 (interpolated) | pass | 0.407 (unverified) | 0.21 |
| 294 | `cfg_fcdd` | timeframe=5min, setups=linreg, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=off, ce_mult=4.0, stop=1.5 | 94/130/398 | 622 | 34.8% | 6.2% | 0.98 | -8.7% | 361 | 1.31 | 14.7% | 315.0 | 4/4 | 1.00 | 0.88 | 0.10 | 4 | 19.5% | 0.44 | 0.56 | 32.4% | 29.3% | 24.1% | 32.5%/27.4% | 7.7 (interpolated) | pass | 0.373 (unverified) | -0.13 |
| 295 | `cfg_3d37` | timeframe=15min, setups=both, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 20/424/495 | 939 | 41.3% | 7.2% | 0.86 | -10.8% | 154 | 1.19 | 30.0% | 473.3 | 6/6 | 1.00 | 0.69 | 0.16 | 5 | 25.0% | 0.40 | 0.52 | 36.8% | 31.3% | 25.7% | 38.9%/28.8% | 6.2 (interpolated) | pass | 0.280 (unverified) | 0.74 |
| 296 | `cfg_1539` | timeframe=5min, setups=linreg, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=1.5 | 166/90/369 | 625 | 32.7% | 5.8% | 0.98 | -7.8% | 390 | 1.32 | 12.9% | 316.4 | 5/5 | 1.00 | 0.86 | 0.12 | 4 | 16.7% | 0.49 | 0.59 | 30.5% | 27.5% | 22.8% | 29.4%/22.5% | 7.2 (interpolated) | pass | 0.373 (unverified) | -0.25 |
| 297 | `cfg_5095` | timeframe=5min, setups=both, lr_length=200, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 336/293/785 | 1414 | 35.1% | 6.2% | 0.82 | -8.9% | 218 | 1.15 | 29.3% | 711.8 | 6/6 | 1.00 | 0.75 | 0.07 | 5 | 22.6% | 0.36 | 0.48 | 26.1% | 20.0% | 24.9% | 29.1%/23.4% | 3.8 (interpolated) | pass | 0.256 (unverified) | 0.05 |
| 298 | `cfg_6f6b` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=3.0 | 1030/505/263 | 1798 | 46.9% | 8.0% | 0.82 | -9.0% | 447 | 1.13 | 41.3% | 903.0 | 6/6 | 1.00 | 0.66 | 0.17 | 4 | 28.4% | 0.40 | 0.55 | 36.3% | 30.1% | 55.3% | 44.2%/33.0% | 4.2 (interpolated) | pass | 0.253 (unverified) | -0.05 |
| 299 | `cfg_3299` | timeframe=15min, setups=both, lr_length=100, lr_band=2.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 170/321/346 | 837 | 35.4% | 6.2% | 0.87 | -11.2% | 258 | 1.23 | 24.3% | 415.7 | 6/6 | 1.00 | 0.65 | 0.22 | 4 | 14.2% | 0.60 | 0.54 | 31.5% | 25.5% | 23.8% | 30.8%/24.6% | 6.0 (interpolated) | pass | 0.284 (unverified) | 0.29 |
| 300 | `cfg_48c6` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=none | 620/208/0 | 828 | 38.5% | 6.7% | 0.91 | -9.7% | 270 | 1.21 | 23.2% | 416.2 | 5/5 | 1.00 | 0.81 | 0.10 | 5 | 24.1% | 0.33 | 0.54 | 35.4% | 32.7% | 29.8% | 36.7%/30.4% | 6.5 (interpolated) | pass | 0.316 (unverified) | 0.11 |
| 301 | `cfg_8d12` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=3.0 | 165/353/107 | 625 | 36.6% | 6.4% | 0.85 | -11.4% | 154 | 1.21 | 24.3% | 316.8 | 6/6 | 1.00 | 0.85 | 0.00 | 5 | 23.6% | 0.35 | 0.55 | 35.2% | 31.2% | 25.1% | 35.2%/24.9% | 8.3 (interpolated) | pass | 0.279 (unverified) | 0.43 |
| 302 | `cfg_8a97` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=3.0 | 963/177/86 | 1226 | 28.1% | 5.1% | 0.79 | -6.1% | 158 | 1.15 | 21.0% | 611.7 | 5/5 | 1.00 | 0.95 | -0.15 | 4 | 16.5% | 0.41 | 0.55 | 23.5% | 15.5% | 20.7% | 24.3%/19.6% | 3.9 (interpolated) | pass | 0.232 (unverified) | 0.10 |
| 303 | `cfg_0258` | timeframe=5min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=on, ce_mult=2.0, stop=1.5 | 65/21/61 | 147 | 8.3% | 1.6% | 0.86 | -2.1% | 221 | 1.57 | 2.1% | 74.8 | 2/6 | 1.00 | 0.80 | 0.06 | 4 | 3.0% | 0.63 | 0.66 | 7.6% | 7.0% | 7.7% | 7.1%/5.4% | 8.6 (interpolated) | pass | 0.270 (unverified) | 0.34 |
| 304 | `cfg_ddb2` | timeframe=15min, setups=linreg, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=off, ce_mult=4.0, stop=none | 21/108/0 | 129 | 18.1% | 3.4% | 0.86 | -4.1% | 218 | 1.60 | 6.2% | 64.8 | 4/4 | 1.00 | 0.47 | 0.39 | 5 | 11.0% | 0.35 | 0.69 | 17.5% | 17.5% | 18.4% | 17.3%/14.6% | 19.2 (interpolated) | pass | 0.273 (unverified) | 0.40 |
| 305 | `cfg_fee7` | timeframe=15min, setups=linreg, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=none | 21/108/0 | 129 | 18.1% | 3.4% | 0.86 | -4.1% | 218 | 1.60 | 6.2% | 64.8 | 4/4 | 1.00 | 0.47 | 0.39 | 5 | 11.0% | 0.35 | 0.69 | 17.5% | 17.5% | 18.4% | 17.3%/13.6% | 19.2 (interpolated) | pass | 0.273 (unverified) | 0.40 |
| 306 | `cfg_13a8` | timeframe=15min, setups=both, lr_length=200, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 167/266/274 | 707 | 31.1% | 5.6% | 0.81 | -7.3% | 392 | 1.21 | 19.5% | 357.1 | 5/5 | 1.00 | 0.90 | -0.09 | 5 | 18.9% | 0.35 | 0.74 | 29.4% | 25.4% | 8.2% | 28.9%/19.9% | 6.1 (interpolated) | pass | 0.243 (unverified) | 0.90 |
| 307 | `cfg_7c34` | timeframe=15min, setups=both, lr_length=50, lr_band=2.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 20/410/576 | 1006 | 37.8% | 6.6% | 0.80 | -10.9% | 267 | 1.16 | 31.7% | 507.4 | 5/5 | 1.00 | 0.78 | 0.03 | 5 | 21.2% | 0.44 | 0.49 | 29.5% | 26.4% | 26.5% | 35.4%/24.3% | 5.4 (interpolated) | pass | 0.239 (unverified) | 0.93 |
| 308 | `cfg_4790` | timeframe=15min, setups=both, lr_length=50, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=2.0, stop=3.0 | 570/390/116 | 1076 | 44.5% | 7.6% | 0.87 | -8.9% | 287 | 1.17 | 34.5% | 547.8 | 6/6 | 1.00 | 0.83 | 0.04 | 5 | 27.7% | 0.38 | 0.57 | 36.1% | 33.4% | 28.7% | 37.0%/29.6% | 5.5 (interpolated) | pass | 0.287 (unverified) | 0.56 |
| 309 | `cfg_dc0a` | timeframe=5min, setups=linreg, lr_length=50, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 454/380/1013 | 1847 | 48.4% | 8.2% | 0.96 | -8.5% | 175 | 1.14 | 37.0% | 932.5 | 5/5 | 1.00 | 0.80 | 0.15 | 4 | 31.8% | 0.31 | 0.41 | 35.6% | 26.3% | 39.8% | 42.8%/32.0% | 3.8 (interpolated) | pass | 0.362 (unverified) | 0.04 |
| 310 | `cfg_05b0` | timeframe=5min, setups=both, lr_length=50, lr_band=1.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 511/418/1114 | 2043 | 46.8% | 8.0% | 0.89 | -6.6% | 221 | 1.13 | 40.5% | 1034.5 | 5/5 | 1.00 | 0.73 | 0.16 | 5 | 34.6% | 0.24 | 0.48 | 35.3% | 28.2% | 35.0% | 44.1%/31.9% | 3.7 (interpolated) | pass | 0.311 (unverified) | -0.03 |
| 311 | `cfg_9fee` | timeframe=15min, setups=both, lr_length=50, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=2.0, stop=none | 679/392/0 | 1071 | 44.3% | 7.6% | 0.84 | -8.6% | 287 | 1.17 | 34.9% | 544.1 | 5/5 | 1.00 | 0.78 | 0.07 | 4 | 27.1% | 0.39 | 0.58 | 35.9% | 31.4% | 31.2% | 38.1%/28.6% | 5.5 (interpolated) | pass | 0.271 (unverified) | 0.59 |
| 312 | `cfg_cbb2` | timeframe=5min, setups=both, lr_length=200, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=3.0 | 690/359/236 | 1285 | 44.4% | 7.6% | 0.87 | -9.4% | 157 | 1.17 | 34.2% | 652.0 | 7/7 | 1.00 | 0.69 | 0.18 | 5 | 26.2% | 0.41 | 0.48 | 37.7% | 31.2% | 37.5% | 40.5%/32.8% | 5.0 (interpolated) | pass | 0.289 (unverified) | 0.11 |
| 313 | `cfg_fbc3` | timeframe=5min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=none | 458/284/0 | 742 | 30.6% | 5.5% | 0.88 | -6.0% | 241 | 1.23 | 19.0% | 369.2 | 3/7 | 1.00 | 0.69 | 0.19 | 4 | 18.2% | 0.41 | 0.63 | 28.8% | 26.4% | 31.5% | 27.7%/22.4% | 6.2 (interpolated) | pass | 0.294 (unverified) | 0.24 |
| 314 | `cfg_0fed` | timeframe=15min, setups=both, lr_length=200, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=2.0, stop=1.5 | 215/270/279 | 764 | 32.1% | 5.7% | 0.83 | -6.6% | 396 | 1.21 | 20.1% | 385.2 | 5/5 | 1.00 | 0.96 | -0.13 | 5 | 19.4% | 0.34 | 0.72 | 29.9% | 26.1% | 8.1% | 30.2%/23.6% | 6.1 (interpolated) | pass | 0.254 (unverified) | 0.99 |
| 315 | `cfg_bb2e` | timeframe=15min, setups=both, lr_length=200, lr_band=1.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=1.5 | 156/388/443 | 987 | 34.7% | 6.1% | 0.76 | -9.2% | 249 | 1.15 | 29.0% | 500.4 | 5/5 | 0.80 | 0.86 | -0.11 | 5 | 21.9% | 0.34 | 0.61 | 29.0% | 24.4% | 26.9% | 34.6%/26.1% | 5.1 (interpolated) | pass | 0.211 (unverified) | 0.66 |
| 316 | `cfg_9676` | timeframe=5min, setups=both, lr_length=50, lr_band=2.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 185/440/1060 | 1685 | 50.0% | 8.5% | 0.89 | -10.1% | 148 | 1.15 | 37.6% | 859.9 | 5/5 | 1.00 | 0.80 | 0.09 | 5 | 27.3% | 0.42 | 0.55 | 37.6% | 28.0% | 44.1% | 45.5%/31.6% | 4.2 (interpolated) | pass | 0.302 (unverified) | 0.13 |
| 317 | `cfg_c5bc` | timeframe=15min, setups=both, lr_length=50, lr_band=2.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 224/337/467 | 1028 | 37.0% | 6.5% | 0.84 | -9.9% | 246 | 1.18 | 29.2% | 517.4 | 5/5 | 1.00 | 0.78 | 0.06 | 5 | 17.2% | 0.54 | 0.49 | 29.4% | 24.5% | 25.8% | 30.7%/25.1% | 5.4 (interpolated) | pass | 0.264 (unverified) | 0.68 |
| 318 | `cfg_a3d4` | timeframe=5min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=none | 270/138/0 | 408 | 28.8% | 5.2% | 0.98 | -8.9% | 378 | 1.38 | 11.2% | 206.0 | 3/7 | 1.00 | 0.78 | 0.20 | 3 | 6.4% | 0.74 | 0.54 | 27.1% | 23.9% | 21.7% | 26.4%/21.7% | 9.0 (interpolated) | pass | 0.372 (unverified) | 0.14 |
| 319 | `cfg_3a6c` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=3.0 | 305/421/325 | 1051 | 35.8% | 6.3% | 0.75 | -10.6% | 290 | 1.15 | 33.2% | 528.4 | 5/5 | 1.00 | 0.80 | -0.05 | 4 | 20.3% | 0.43 | 0.55 | 30.5% | 27.9% | 46.1% | 33.1%/25.6% | 5.4 (interpolated) | pass | 0.206 (unverified) | 0.16 |
| 320 | `cfg_e712` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=none | 830/97/0 | 927 | 25.8% | 4.7% | 0.77 | -9.6% | 448 | 1.17 | 16.8% | 467.5 | 5/5 | 1.00 | 0.78 | -0.00 | 4 | 10.5% | 0.59 | 0.57 | 19.9% | 14.6% | 15.8% | 23.5%/14.6% | 4.3 (interpolated) | pass | 0.220 (unverified) | 0.37 |
| 321 | `cfg_a6a8` | timeframe=5min, setups=both, lr_length=50, lr_band=1.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=none | 1173/470/0 | 1643 | 48.3% | 8.2% | 0.84 | -13.5% | 332 | 1.13 | 43.1% | 826.7 | 5/5 | 1.00 | 0.69 | 0.15 | 4 | 21.1% | 0.50 | 0.50 | 37.8% | 29.3% | 41.1% | 42.9%/33.4% | 4.1 (interpolated) | pass | 0.268 (unverified) | -0.12 |
| 322 | `cfg_28d6` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 155/377/867 | 1399 | 34.8% | 6.2% | 0.80 | -8.5% | 159 | 1.14 | 31.0% | 705.7 | 4/4 | 1.00 | 1.02 | -0.23 | 5 | 20.2% | 0.39 | 0.50 | 31.2% | 23.3% | 30.7% | 34.6%/28.1% | 4.3 (interpolated) | pass | 0.233 (unverified) | 0.10 |
| 323 | `cfg_92f0` | timeframe=5min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=3.0 | 213/132/67 | 412 | 20.5% | 3.8% | 0.80 | -8.9% | 378 | 1.28 | 11.1% | 208.9 | 4/8 | 1.00 | 0.75 | 0.05 | 3 | 7.1% | 0.62 | 0.55 | 18.2% | 16.7% | 12.6% | 19.3%/14.1% | 7.1 (interpolated) | pass | 0.241 (unverified) | 0.20 |
| 324 | `cfg_a7ad` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 131/334/752 | 1217 | 32.8% | 5.8% | 0.80 | -9.0% | 390 | 1.16 | 26.9% | 614.5 | 4/4 | 1.00 | 0.91 | -0.11 | 4 | 19.1% | 0.38 | 0.53 | 28.1% | 22.9% | 29.4% | 31.3%/25.6% | 4.4 (interpolated) | pass | 0.235 (unverified) | 0.11 |
| 325 | `cfg_acd0` | timeframe=15min, setups=both, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 80/400/468 | 948 | 36.9% | 6.5% | 0.79 | -13.9% | 192 | 1.18 | 29.5% | 475.4 | 7/7 | 1.00 | 0.67 | 0.12 | 5 | 19.4% | 0.48 | 0.58 | 31.4% | 27.8% | 24.2% | 35.3%/26.5% | 5.4 (interpolated) | pass | 0.227 (unverified) | 0.58 |
| 326 | `cfg_7d2c` | timeframe=15min, setups=both, lr_length=50, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=3.0 | 673/470/106 | 1249 | 40.9% | 7.1% | 0.80 | -10.8% | 341 | 1.14 | 38.1% | 631.2 | 5/5 | 1.00 | 0.75 | 0.05 | 5 | 30.3% | 0.26 | 0.59 | 36.5% | 31.1% | 27.8% | 36.8%/29.3% | 4.9 (interpolated) | pass | 0.235 (unverified) | 0.30 |
| 327 | `cfg_1002` | timeframe=5min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=none | 916/187/0 | 1103 | 25.8% | 4.7% | 0.76 | -6.4% | 407 | 1.17 | 18.6% | 550.7 | 2/6 | 1.00 | 0.84 | -0.07 | 4 | 16.0% | 0.38 | 0.56 | 21.5% | 17.0% | 17.7% | 23.2%/17.6% | 3.9 (interpolated) | pass | 0.212 (unverified) | -0.04 |
| 328 | `cfg_2406` | timeframe=5min, setups=both, lr_length=200, lr_band=2.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 398/367/917 | 1682 | 40.7% | 7.1% | 0.86 | -7.5% | 413 | 1.14 | 35.0% | 847.8 | 6/6 | 1.00 | 0.80 | 0.06 | 4 | 24.3% | 0.40 | 0.49 | 32.3% | 24.6% | 47.9% | 33.5%/27.1% | 3.8 (interpolated) | pass | 0.282 (unverified) | -0.12 |
| 329 | `cfg_e392` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=3.0 | 247/297/275 | 819 | 35.2% | 6.2% | 0.81 | -11.0% | 317 | 1.18 | 27.1% | 414.3 | 5/5 | 1.00 | 0.74 | 0.07 | 5 | 22.8% | 0.33 | 0.51 | 33.1% | 29.8% | 30.9% | 33.6%/27.3% | 5.9 (interpolated) | pass | 0.245 (unverified) | 0.10 |
| 330 | `cfg_4ede` | timeframe=15min, setups=both, lr_length=50, lr_band=1.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=3.0 | 633/449/102 | 1184 | 42.2% | 7.3% | 0.82 | -7.9% | 172 | 1.15 | 36.3% | 601.2 | 5/5 | 1.00 | 0.75 | 0.07 | 5 | 30.4% | 0.27 | 0.61 | 35.7% | 28.3% | 27.4% | 37.6%/28.8% | 5.1 (interpolated) | pass | 0.252 (unverified) | 0.35 |
| 331 | `cfg_1a60` | timeframe=5min, setups=both, lr_length=100, lr_band=1.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=3.0 | 422/500/395 | 1317 | 51.7% | 8.7% | 0.89 | -11.7% | 358 | 1.16 | 43.9% | 665.5 | 6/6 | 1.00 | 0.63 | 0.26 | 5 | 31.2% | 0.40 | 0.44 | 40.5% | 38.2% | 40.7% | 46.9%/36.6% | 5.2 (interpolated) | pass | 0.308 (unverified) | 0.15 |
| 332 | `cfg_74f5` | timeframe=5min, setups=both, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=3.0 | 359/460/353 | 1172 | 37.5% | 6.6% | 0.75 | -9.7% | 374 | 1.14 | 37.1% | 587.4 | 5/5 | 1.00 | 0.80 | -0.04 | 4 | 17.8% | 0.52 | 0.52 | 31.8% | 26.3% | 40.3% | 35.5%/27.7% | 4.8 (interpolated) | pass | 0.206 (unverified) | 0.16 |
| 333 | `cfg_d7f3` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=3.0 | 753/385/273 | 1411 | 48.3% | 8.2% | 0.89 | -9.6% | 246 | 1.15 | 36.8% | 720.6 | 8/8 | 1.00 | 0.70 | 0.19 | 5 | 31.4% | 0.32 | 0.51 | 37.5% | 32.8% | 31.5% | 41.5%/33.6% | 4.7 (interpolated) | pass | 0.304 (unverified) | 0.44 |
| 334 | `cfg_a76e` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=none | 995/395/0 | 1390 | 58.0% | 9.6% | 0.98 | -9.9% | 292 | 1.18 | 37.4% | 706.3 | 7/7 | 1.00 | 0.76 | 0.23 | 5 | 41.2% | 0.29 | 0.45 | 47.7% | 39.5% | 40.9% | 51.8%/40.9% | 5.3 (interpolated) | pass | 0.385 (unverified) | 0.35 |
| 335 | `cfg_0da9` | timeframe=15min, setups=linreg, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=off, ce_mult=4.0, stop=1.5 | 9/286/304 | 599 | 30.6% | 5.5% | 0.81 | -7.9% | 265 | 1.23 | 19.4% | 303.3 | 6/6 | 0.83 | 0.49 | 0.32 | 4 | 18.3% | 0.40 | 0.68 | 26.1% | 24.6% | 13.6% | 26.5%/19.4% | 6.8 (interpolated) | pass | 0.237 (unverified) | 0.09 |
| 336 | `cfg_d850` | timeframe=5min, setups=linreg, lr_length=50, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 161/329/858 | 1348 | 48.7% | 8.3% | 0.94 | -8.0% | 179 | 1.18 | 30.9% | 685.4 | 5/5 | 1.00 | 0.81 | 0.13 | 5 | 26.8% | 0.43 | 0.53 | 43.6% | 31.2% | 29.7% | 44.7%/33.4% | 5.0 (interpolated) | pass | 0.338 (unverified) | 0.12 |
| 337 | `cfg_720c` | timeframe=15min, setups=linreg, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 9/285/303 | 597 | 29.5% | 5.3% | 0.79 | -7.4% | 342 | 1.22 | 19.4% | 302.4 | 6/6 | 0.83 | 0.50 | 0.29 | 5 | 17.1% | 0.42 | 0.70 | 25.7% | 23.6% | 13.1% | 26.1%/19.4% | 6.7 (interpolated) | pass | 0.221 (unverified) | 0.11 |
| 338 | `cfg_b0eb` | timeframe=5min, setups=linreg, lr_length=50, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=3.0 | 873/452/280 | 1605 | 42.8% | 7.4% | 0.80 | -10.6% | 216 | 1.12 | 41.5% | 807.5 | 6/6 | 1.00 | 0.63 | 0.17 | 4 | 23.0% | 0.42 | 0.49 | 35.1% | 26.5% | 43.4% | 41.0%/31.8% | 4.1 (interpolated) | pass | 0.245 (unverified) | -0.14 |
| 339 | `cfg_6e0c` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=off, ce_mult=2.0, stop=1.5 | 268/271/303 | 842 | 27.1% | 4.9% | 0.77 | -8.6% | 263 | 1.18 | 21.0% | 421.0 | 4/4 | 1.00 | 0.61 | 0.16 | 4 | 15.2% | 0.38 | 0.70 | 20.5% | 17.6% | 19.2% | 24.6%/17.3% | 4.9 (interpolated) | pass | 0.219 (unverified) | 0.73 |
| 340 | `cfg_ca5b` | timeframe=5min, setups=linreg, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 282/25/280 | 587 | 17.5% | 3.3% | 0.76 | -4.9% | 362 | 1.23 | 8.5% | 291.9 | 4/4 | 1.00 | 0.73 | 0.04 | 4 | 6.0% | 0.63 | 0.70 | 15.3% | 12.0% | 7.6% | 16.6%/12.7% | 5.1 (interpolated) | pass | 0.205 (unverified) | -0.02 |
| 341 | `cfg_68d0` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=3.0 | 1172/563/309 | 2044 | 46.4% | 7.9% | 0.76 | -11.6% | 309 | 1.11 | 48.2% | 1029.7 | 8/8 | 1.00 | 0.63 | 0.14 | 4 | 30.2% | 0.29 | 0.57 | 32.7% | 28.3% | 50.7% | 43.6%/31.5% | 3.6 (interpolated) | pass | 0.213 (unverified) | 0.11 |
| 342 | `cfg_09a4` | timeframe=5min, setups=linreg, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 156/81/347 | 584 | 25.5% | 4.7% | 0.89 | -5.2% | 205 | 1.27 | 12.1% | 295.9 | 5/5 | 1.00 | 0.81 | 0.08 | 4 | 15.0% | 0.38 | 0.61 | 22.7% | 18.3% | 12.9% | 24.3%/17.8% | 6.3 (interpolated) | pass | 0.294 (unverified) | -0.05 |
| 343 | `cfg_a3e3` | timeframe=5min, setups=linreg, lr_length=50, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=1.5 | 84/121/377 | 582 | 27.3% | 5.0% | 0.88 | -6.2% | 195 | 1.27 | 13.8% | 295.4 | 4/4 | 1.00 | 0.89 | -0.01 | 5 | 17.8% | 0.32 | 0.58 | 25.2% | 22.3% | 15.0% | 25.2%/18.0% | 6.7 (interpolated) | pass | 0.290 (unverified) | 0.05 |
| 344 | `cfg_3c1c` | timeframe=5min, setups=both, lr_length=100, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=3.0 | 929/462/270 | 1661 | 43.8% | 7.5% | 0.77 | -9.4% | 343 | 1.12 | 43.2% | 838.0 | 7/7 | 1.00 | 0.71 | 0.07 | 5 | 26.1% | 0.40 | 0.55 | 37.8% | 31.5% | 45.7% | 43.0%/35.4% | 3.9 (interpolated) | pass | 0.221 (unverified) | 0.31 |
| 345 | `cfg_e0c5` | timeframe=15min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=none | 154/361/0 | 515 | 33.4% | 5.9% | 0.81 | -8.8% | 442 | 1.24 | 23.1% | 257.8 | 2/6 | 1.00 | 0.67 | 0.14 | 4 | 19.2% | 0.43 | 0.54 | 31.8% | 29.1% | 23.5% | 30.4%/22.4% | 8.9 (interpolated) | pass | 0.249 (unverified) | 0.74 |
| 346 | `cfg_714b` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 899/228/837 | 1964 | 35.4% | 6.3% | 0.83 | -6.0% | 134 | 1.13 | 29.4% | 981.3 | 6/6 | 1.00 | 0.73 | 0.10 | 4 | 20.3% | 0.43 | 0.43 | 27.6% | 16.2% | 20.5% | 31.9%/25.5% | 3.0 (interpolated) | pass | 0.260 (unverified) | 0.19 |
| 347 | `cfg_9801` | timeframe=5min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=1.5 | 116/109/241 | 466 | 18.7% | 3.5% | 0.82 | -7.6% | 378 | 1.27 | 9.6% | 235.2 | 3/7 | 1.00 | 0.77 | 0.05 | 3 | 6.7% | 0.61 | 0.59 | 16.1% | 13.8% | 11.4% | 16.5%/12.5% | 5.8 (interpolated) | pass | 0.255 (unverified) | 0.10 |
| 348 | `cfg_ed18` | timeframe=5min, setups=linreg, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 325/41/302 | 668 | 21.8% | 4.0% | 0.80 | -6.0% | 285 | 1.23 | 11.1% | 332.9 | 5/5 | 1.00 | 0.73 | 0.07 | 4 | 11.1% | 0.43 | 0.63 | 18.2% | 14.9% | 10.1% | 17.4%/12.9% | 5.0 (interpolated) | pass | 0.229 (unverified) | -0.09 |
| 349 | `cfg_ca52` | timeframe=5min, setups=both, lr_length=50, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 914/230/842 | 1986 | 32.3% | 5.8% | 0.77 | -7.7% | 359 | 1.12 | 29.0% | 991.3 | 5/5 | 1.00 | 0.83 | -0.06 | 4 | 16.9% | 0.44 | 0.49 | 22.7% | 15.4% | 3.3% | 29.5%/23.2% | 3.1 (interpolated) | pass | 0.220 (unverified) | -0.28 |
| 350 | `cfg_f047` | timeframe=5min, setups=both, lr_length=50, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=4.0, stop=1.5 | 249/484/1185 | 1918 | 46.8% | 8.0% | 0.80 | -10.1% | 210 | 1.12 | 41.3% | 966.4 | 5/5 | 1.00 | 0.73 | 0.07 | 5 | 25.2% | 0.38 | 0.63 | 38.2% | 30.8% | 19.8% | 43.8%/33.6% | 3.9 (interpolated) | pass | 0.233 (unverified) | -0.38 |
| 351 | `cfg_1df6` | timeframe=5min, setups=both, lr_length=50, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 733/162/723 | 1618 | 29.8% | 5.4% | 0.77 | -7.9% | 362 | 1.13 | 23.8% | 808.0 | 5/5 | 1.00 | 0.69 | 0.09 | 4 | 12.8% | 0.55 | 0.50 | 24.3% | 14.7% | -1.1% | 26.6%/20.5% | 3.2 (interpolated) | pass | 0.220 (unverified) | -0.25 |
| 352 | `cfg_1c7a` | timeframe=5min, setups=both, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=3.0, stop=3.0 | 648/330/248 | 1226 | 35.0% | 6.2% | 0.75 | -8.7% | 272 | 1.13 | 34.0% | 623.1 | 8/8 | 1.00 | 0.80 | -0.04 | 5 | 20.1% | 0.41 | 0.52 | 29.9% | 22.6% | 12.5% | 32.0%/25.6% | 4.3 (interpolated) | pass | 0.208 (unverified) | 0.29 |
| 353 | `cfg_cea9` | timeframe=5min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=primary, vwap_filter=off, dn_filter=off, ce_mult=3.0, stop=none | 356/164/0 | 520 | 26.5% | 4.8% | 0.87 | -8.2% | 361 | 1.27 | 13.0% | 262.5 | 3/7 | 1.00 | 0.66 | 0.21 | 3 | 4.8% | 0.81 | 0.59 | 24.5% | 22.0% | 20.2% | 24.3%/16.7% | 6.8 (interpolated) | pass | 0.285 (unverified) | 0.07 |
| 354 | `cfg_f5e5` | timeframe=15min, setups=trendline, lr_length=100, lr_band=2.0, tl_set=secondary, vwap_filter=on, dn_filter=off, ce_mult=4.0, stop=none | 89/237/0 | 326 | 21.0% | 3.9% | 0.77 | -11.7% | 507 | 1.29 | 14.8% | 162.3 | 2/6 | 1.00 | 0.50 | 0.27 | 4 | 13.1% | 0.38 | 0.46 | 18.1% | 16.8% | 19.4% | 18.5%/14.6% | 9.3 (interpolated) | pass | 0.233 (unverified) | 0.72 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 7.4% / 1.27 / 123 | 4.6% / 1.01 / 149 | 16.2% / 1.92 / 140 | 16.2% / 3.39 / 139 | 8.3% / 1.19 / 113 |
| 2 | 9.7% / 1.62 / 131 | 5.3% / 1.14 / 155 | 17.7% / 2.00 / 149 | 16.4% / 3.28 / 140 | 6.5% / 0.93 / 117 |
| 3 | 3.4% / 1.05 / 81 | 4.9% / 1.44 / 90 | 11.2% / 2.52 / 82 | 12.0% / 3.41 / 86 | 2.0% / 0.45 / 72 |
| 4 | 1.9% / 0.58 / 128 | 6.8% / 1.67 / 159 | 13.9% / 2.60 / 142 | 11.1% / 3.10 / 151 | 5.7% / 1.02 / 119 |
| 5 | 8.0% / 1.30 / 123 | 4.4% / 0.90 / 142 | 16.1% / 1.86 / 144 | 16.7% / 3.36 / 134 | 10.4% / 1.34 / 109 |
| 6 | 3.2% / 0.97 / 82 | 5.0% / 1.45 / 93 | 12.1% / 2.64 / 82 | 11.6% / 3.32 / 87 | 2.3% / 0.49 / 73 |
| 7 | 2.0% / 0.62 / 127 | 5.8% / 1.46 / 148 | 14.5% / 2.71 / 141 | 11.3% / 3.17 / 147 | 5.9% / 1.06 / 118 |
| 8 | 7.7% / 1.27 / 108 | 3.5% / 0.74 / 125 | 13.8% / 1.71 / 125 | 16.8% / 3.63 / 114 | 11.6% / 1.51 / 93 |
| 9 | 6.1% / 1.23 / 121 | 5.3% / 1.31 / 149 | 14.9% / 2.14 / 138 | 12.6% / 3.26 / 138 | 3.7% / 0.64 / 114 |
| 10 | 6.3% / 1.27 / 120 | 4.0% / 1.01 / 143 | 15.7% / 2.25 / 137 | 12.7% / 3.32 / 134 | 4.0% / 0.69 / 113 |
| 11 | 1.9% / 0.60 / 67 | 6.0% / 2.01 / 67 | 7.5% / 1.88 / 64 | 9.1% / 2.87 / 74 | 5.0% / 1.11 / 58 |
| 12 | 6.9% / 1.28 / 175 | 4.9% / 1.08 / 185 | 10.0% / 1.48 / 187 | 12.5% / 2.66 / 166 | 12.4% / 1.57 / 132 |
| 13 | 5.4% / 0.91 / 117 | 3.8% / 0.78 / 139 | 15.3% / 1.80 / 137 | 16.7% / 3.48 / 133 | 11.5% / 1.47 / 106 |
| 14 | 7.8% / 1.43 / 139 | 5.9% / 1.32 / 151 | 6.9% / 1.25 / 146 | 13.7% / 2.99 / 140 | 8.4% / 1.19 / 120 |
| 15 | 5.9% / 1.01 / 98 | 3.8% / 0.81 / 118 | 11.2% / 1.43 / 113 | 16.5% / 3.51 / 110 | 13.7% / 1.78 / 85 |
| 16 | 1.9% / 0.60 / 67 | 6.0% / 2.01 / 67 | 6.5% / 1.69 / 64 | 9.3% / 2.94 / 73 | 5.0% / 1.10 / 58 |
| 17 | 6.5% / 1.28 / 117 | 3.9% / 0.88 / 143 | 13.1% / 1.85 / 136 | 13.1% / 3.13 / 140 | 5.7% / 0.87 / 107 |
| 18 | 7.2% / 1.48 / 86 | 3.7% / 1.12 / 100 | 12.7% / 2.13 / 85 | 10.4% / 3.02 / 92 | 1.9% / 0.42 / 76 |
| 19 | 8.6% / 1.59 / 145 | 6.5% / 1.52 / 155 | 8.0% / 1.41 / 152 | 11.8% / 2.77 / 143 | 6.2% / 0.93 / 125 |
| 20 | 0.9% / 0.27 / 118 | 6.7% / 1.48 / 133 | 9.6% / 1.69 / 133 | 13.7% / 3.19 / 130 | 7.0% / 1.07 / 108 |
| 21 | 8.9% / 1.54 / 140 | 4.7% / 1.05 / 171 | 13.3% / 1.74 / 165 | 14.4% / 3.23 / 167 | 7.7% / 1.08 / 127 |
| 22 | 6.9% / 1.22 / 158 | 5.5% / 1.15 / 166 | 11.0% / 1.60 / 167 | 13.0% / 2.55 / 141 | 8.7% / 1.14 / 125 |
| 23 | 7.0% / 1.45 / 87 | 3.6% / 1.11 / 103 | 12.2% / 2.02 / 86 | 10.3% / 2.98 / 93 | 2.0% / 0.44 / 77 |
| 24 | 6.8% / 1.71 / 92 | 2.2% / 0.55 / 121 | 10.9% / 1.74 / 118 | 8.8% / 2.26 / 114 | 6.8% / 1.18 / 90 |
| 25 | 5.1% / 0.92 / 100 | 10.1% / 2.28 / 81 | 0.6% / 0.16 / 77 | 8.1% / 2.06 / 94 | 21.1% / 2.25 / 88 |
| 26 | 7.1% / 1.36 / 175 | 5.9% / 1.33 / 176 | 10.7% / 1.64 / 182 | 11.0% / 2.53 / 163 | 8.9% / 1.21 / 134 |
| 27 | 7.5% / 1.33 / 151 | 4.4% / 0.94 / 153 | 10.9% / 1.60 / 160 | 14.0% / 2.78 / 135 | 7.4% / 0.98 / 121 |
| 28 | 5.1% / 0.92 / 100 | 10.1% / 2.28 / 81 | 0.6% / 0.16 / 77 | 7.3% / 1.91 / 97 | 21.4% / 2.25 / 89 |
| 29 | 4.0% / 0.95 / 157 | 7.3% / 1.65 / 188 | 12.3% / 1.95 / 174 | 10.2% / 2.66 / 187 | 5.9% / 0.95 / 141 |
| 30 | 4.3% / 1.18 / 80 | 1.8% / 0.50 / 108 | 10.1% / 1.67 / 103 | 9.3% / 2.42 / 109 | 8.3% / 1.48 / 82 |
| 31 | 2.3% / 0.53 / 192 | 6.1% / 1.37 / 206 | 11.1% / 1.58 / 207 | 11.5% / 2.14 / 192 | 13.6% / 1.92 / 160 |
| 32 | 8.9% / 1.59 / 182 | 5.1% / 1.13 / 193 | 7.9% / 1.17 / 200 | 9.4% / 1.96 / 188 | 12.9% / 1.82 / 150 |
| 33 | 2.8% / 0.65 / 190 | 6.1% / 1.35 / 195 | 10.8% / 1.55 / 206 | 11.4% / 2.11 / 189 | 13.0% / 1.83 / 161 |
| 34 | 8.1% / 1.43 / 175 | 4.8% / 1.04 / 187 | 7.1% / 1.02 / 192 | 9.6% / 1.94 / 187 | 16.2% / 2.12 / 140 |
| 35 | 3.2% / 0.76 / 120 | 6.5% / 1.41 / 140 | 7.6% / 1.31 / 134 | 13.7% / 3.19 / 130 | 7.6% / 1.17 / 108 |
| 36 | 1.6% / 0.49 / 155 | 6.5% / 1.48 / 178 | 14.1% / 2.26 / 173 | 10.1% / 2.56 / 185 | 5.7% / 0.91 / 141 |
| 37 | 6.7% / 1.06 / 148 | 4.7% / 0.96 / 152 | 10.4% / 1.41 / 158 | 14.2% / 2.63 / 136 | 12.5% / 1.50 / 117 |
| 38 | 6.1% / 1.45 / 87 | 2.2% / 0.53 / 109 | 11.3% / 1.76 / 114 | 10.2% / 2.44 / 109 | 9.2% / 1.38 / 88 |
| 39 | 7.2% / 1.54 / 62 | 4.3% / 1.38 / 66 | 6.6% / 1.12 / 64 | 11.2% / 3.00 / 69 | 4.8% / 1.05 / 57 |
| 40 | 7.0% / 1.11 / 147 | 3.8% / 0.78 / 149 | 10.2% / 1.37 / 158 | 14.8% / 2.74 / 134 | 11.6% / 1.40 / 117 |
| 41 | 8.4% / 1.57 / 110 | 4.5% / 1.21 / 110 | 4.7% / 1.01 / 103 | 9.5% / 2.59 / 93 | 8.8% / 1.35 / 89 |
| 42 | 7.2% / 1.54 / 62 | 4.3% / 1.38 / 66 | 5.5% / 0.94 / 64 | 11.0% / 2.95 / 69 | 4.9% / 1.07 / 57 |
| 43 | 10.7% / 1.44 / 172 | 7.1% / 1.33 / 163 | 15.9% / 1.57 / 196 | 11.6% / 2.10 / 166 | 14.5% / 1.24 / 193 |
| 44 | 7.0% / 1.10 / 130 | 4.1% / 0.90 / 123 | 5.4% / 0.85 / 138 | 14.0% / 2.78 / 105 | 14.5% / 1.76 / 95 |
| 45 | 8.5% / 1.50 / 127 | 5.2% / 1.16 / 138 | 6.5% / 1.03 / 136 | 14.4% / 2.97 / 123 | 3.8% / 0.56 / 116 |
| 46 | 6.7% / 1.07 / 131 | 4.2% / 0.92 / 124 | 5.9% / 0.92 / 138 | 13.6% / 2.71 / 106 | 15.0% / 1.82 / 95 |
| 47 | 6.8% / 1.21 / 138 | 4.9% / 1.11 / 128 | 7.1% / 1.17 / 143 | 11.7% / 2.48 / 107 | 8.4% / 1.16 / 100 |
| 48 | 5.7% / 1.36 / 80 | 3.8% / 1.05 / 85 | 13.3% / 1.88 / 108 | 5.1% / 1.48 / 95 | 6.9% / 1.16 / 72 |
| 49 | 5.7% / 1.36 / 80 | 3.8% / 1.05 / 85 | 13.3% / 1.88 / 108 | 5.1% / 1.48 / 95 | 6.9% / 1.16 / 72 |
| 50 | 7.0% / 1.25 / 137 | 4.8% / 1.11 / 126 | 6.7% / 1.12 / 143 | 12.0% / 2.55 / 106 | 7.7% / 1.06 / 100 |
| 51 | 9.7% / 1.62 / 155 | 3.2% / 0.69 / 168 | 8.6% / 1.19 / 174 | 10.4% / 1.92 / 156 | 10.2% / 1.36 / 133 |
| 52 | 3.1% / 0.94 / 87 | 4.6% / 1.30 / 106 | 7.9% / 1.69 / 110 | 5.6% / 1.79 / 123 | 6.3% / 1.20 / 88 |
| 53 | 4.9% / 1.42 / 99 | 4.6% / 1.14 / 124 | 9.5% / 1.88 / 127 | 5.4% / 1.71 / 132 | 5.8% / 1.07 / 96 |
| 54 | 8.8% / 1.31 / 143 | 3.5% / 0.71 / 152 | 9.0% / 1.19 / 162 | 10.4% / 1.90 / 150 | 13.1% / 1.54 / 125 |
| 55 | 5.0% / 0.95 / 100 | 10.0% / 2.44 / 81 | -0.8% / -0.19 / 77 | 7.9% / 2.12 / 94 | 14.5% / 1.73 / 88 |
| 56 | 5.0% / 0.95 / 100 | 10.0% / 2.44 / 81 | -0.8% / -0.19 / 77 | 7.4% / 2.04 / 97 | 15.1% / 1.79 / 89 |
| 57 | 12.9% / 1.85 / 146 | 6.3% / 1.28 / 134 | 16.7% / 1.83 / 160 | 11.7% / 2.25 / 145 | 5.9% / 0.61 / 160 |
| 58 | 4.1% / 1.31 / 105 | 3.5% / 0.94 / 134 | 10.3% / 2.17 / 132 | 4.6% / 1.59 / 141 | 7.6% / 1.40 / 102 |
| 59 | 8.7% / 1.54 / 95 | 3.2% / 0.81 / 95 | 3.7% / 0.74 / 90 | 11.8% / 2.81 / 82 | 8.5% / 1.18 / 81 |
| 60 | 8.8% / 1.56 / 126 | 4.1% / 0.92 / 131 | 6.7% / 1.05 / 136 | 14.4% / 2.97 / 121 | 3.3% / 0.48 / 116 |
| 61 | 5.9% / 1.91 / 62 | 4.4% / 1.16 / 82 | 5.3% / 1.33 / 78 | 5.8% / 2.02 / 79 | 3.1% / 0.72 / 59 |
| 62 | 8.4% / 2.07 / 59 | 0.7% / 0.19 / 78 | 6.4% / 1.17 / 77 | 8.7% / 2.47 / 72 | 8.0% / 1.41 / 57 |
| 63 | 4.7% / 1.35 / 101 | 1.9% / 0.53 / 129 | 9.1% / 1.65 / 128 | 7.3% / 2.18 / 131 | 6.5% / 1.11 / 98 |
| 64 | 9.4% / 1.76 / 114 | 4.9% / 1.37 / 112 | 4.8% / 1.05 / 107 | 8.2% / 2.44 / 93 | 3.8% / 0.66 / 92 |
| 65 | 2.8% / 0.73 / 158 | 6.5% / 1.57 / 169 | 8.1% / 1.68 / 157 | 8.5% / 2.26 / 161 | 6.1% / 0.98 / 132 |
| 66 | 9.6% / 1.79 / 113 | 4.9% / 1.36 / 109 | 4.7% / 1.04 / 107 | 8.4% / 2.47 / 93 | 3.5% / 0.61 / 92 |
| 67 | 8.8% / 1.28 / 181 | 6.0% / 1.16 / 173 | 16.8% / 1.74 / 209 | 5.6% / 1.09 / 178 | 18.3% / 1.69 / 200 |
| 68 | 8.6% / 2.21 / 61 | 1.3% / 0.35 / 81 | 5.3% / 0.99 / 77 | 7.2% / 2.17 / 73 | 3.5% / 0.78 / 59 |
| 69 | 1.2% / 0.27 / 86 | 7.2% / 1.60 / 85 | 2.6% / 0.54 / 80 | 7.8% / 2.38 / 85 | 14.2% / 2.03 / 65 |
| 70 | 1.2% / 0.27 / 86 | 7.2% / 1.60 / 85 | 2.6% / 0.54 / 80 | 8.0% / 2.42 / 84 | 14.1% / 2.03 / 65 |
| 71 | 2.6% / 0.54 / 190 | 4.7% / 1.12 / 179 | 11.6% / 1.60 / 214 | 5.9% / 1.34 / 187 | 12.9% / 1.76 / 152 |
| 72 | 5.5% / 0.82 / 138 | 16.7% / 3.07 / 121 | -1.3% / -0.14 / 131 | 13.8% / 2.80 / 128 | 14.5% / 1.31 / 146 |
| 73 | 6.3% / 1.52 / 86 | 1.3% / 0.31 / 105 | 8.5% / 1.39 / 113 | 9.8% / 2.40 / 107 | 8.7% / 1.32 / 87 |
| 74 | 5.3% / 1.45 / 97 | 2.0% / 0.52 / 126 | 8.8% / 1.59 / 125 | 9.0% / 2.50 / 127 | 6.3% / 1.02 / 96 |
| 75 | 5.5% / 0.80 / 150 | 16.5% / 3.01 / 125 | -2.0% / -0.24 / 138 | 15.2% / 3.03 / 148 | 14.2% / 1.28 / 164 |
| 76 | 9.2% / 1.26 / 133 | 6.6% / 1.23 / 121 | 21.8% / 1.98 / 139 | 10.4% / 1.96 / 135 | 5.2% / 0.52 / 142 |
| 77 | -3.9% / -0.58 / 157 | 11.5% / 2.13 / 137 | 4.6% / 0.70 / 141 | 10.6% / 2.25 / 142 | 21.5% / 2.12 / 118 |
| 78 | 3.1% / 0.67 / 63 | 6.6% / 1.81 / 65 | 1.8% / 0.52 / 57 | 11.0% / 3.28 / 61 | 5.7% / 0.88 / 57 |
| 79 | 3.1% / 0.94 / 87 | 5.4% / 1.49 / 114 | 6.1% / 1.27 / 111 | 5.6% / 1.76 / 127 | 6.4% / 1.20 / 88 |
| 80 | 12.7% / 1.55 / 228 | 6.1% / 1.07 / 228 | 8.1% / 0.81 / 236 | 16.8% / 2.86 / 229 | 15.6% / 1.26 / 230 |
| 81 | 6.0% / 0.75 / 259 | 5.4% / 0.89 / 258 | 13.3% / 1.23 / 262 | 18.2% / 2.93 / 251 | 16.8% / 1.32 / 252 |
| 82 | 1.7% / 0.34 / 157 | 5.8% / 1.23 / 178 | 14.5% / 1.92 / 180 | 11.7% / 2.05 / 158 | 5.8% / 0.80 / 144 |
| 83 | 3.0% / 0.76 / 157 | 5.7% / 1.40 / 158 | 7.9% / 1.64 / 157 | 8.5% / 2.29 / 158 | 5.7% / 0.92 / 132 |
| 84 | 1.2% / 0.25 / 168 | 5.7% / 1.22 / 182 | 14.1% / 1.85 / 186 | 12.0% / 2.04 / 162 | 5.4% / 0.73 / 146 |
| 85 | 6.8% / 0.86 / 296 | 9.5% / 1.65 / 292 | 6.1% / 0.72 / 297 | 15.0% / 2.69 / 291 | 17.9% / 1.47 / 296 |
| 86 | 7.9% / 1.49 / 149 | 2.9% / 0.77 / 148 | 3.8% / 0.62 / 162 | 9.0% / 2.25 / 128 | 15.0% / 1.91 / 107 |
| 87 | 2.1% / 0.33 / 229 | 6.6% / 1.19 / 211 | 17.1% / 1.65 / 246 | 4.5% / 0.83 / 213 | 21.8% / 1.94 / 220 |
| 88 | 3.1% / 0.67 / 63 | 6.6% / 1.81 / 65 | 1.8% / 0.52 / 57 | 10.5% / 3.16 / 60 | 5.7% / 0.88 / 57 |
| 89 | 2.6% / 0.55 / 189 | 4.5% / 1.07 / 171 | 11.0% / 1.53 / 213 | 5.8% / 1.33 / 183 | 12.4% / 1.68 / 153 |
| 90 | 11.3% / 1.75 / 152 | 4.8% / 1.02 / 142 | 16.2% / 1.84 / 168 | 5.2% / 1.06 / 156 | 11.2% / 1.15 / 166 |
| 91 | 10.7% / 1.43 / 172 | 6.4% / 1.18 / 163 | 14.1% / 1.40 / 196 | 11.6% / 2.06 / 166 | 12.4% / 1.06 / 193 |
| 92 | 5.2% / 1.20 / 75 | 4.2% / 1.11 / 80 | 14.1% / 1.89 / 103 | 8.7% / 2.24 / 90 | 2.4% / 0.39 / 70 |
| 93 | 5.2% / 1.20 / 75 | 4.2% / 1.11 / 80 | 14.1% / 1.89 / 103 | 8.7% / 2.24 / 90 | 2.4% / 0.39 / 70 |
| 94 | 1.6% / 0.25 / 192 | 5.2% / 0.95 / 181 | 35.6% / 2.58 / 193 | 3.4% / 0.66 / 185 | 14.1% / 1.29 / 176 |
| 95 | 8.2% / 1.22 / 143 | 6.1% / 1.20 / 135 | 29.0% / 2.29 / 151 | 2.2% / 0.47 / 149 | 7.8% / 0.80 / 152 |
| 96 | 2.7% / 0.65 / 183 | 6.2% / 1.34 / 192 | 9.9% / 1.60 / 186 | 7.6% / 1.77 / 173 | 6.3% / 0.94 / 142 |
| 97 | 3.8% / 0.62 / 92 | 11.2% / 2.47 / 78 | -4.6% / -0.81 / 75 | 12.7% / 2.87 / 89 | 18.9% / 1.84 / 86 |
| 98 | 5.7% / 1.85 / 62 | 4.6% / 1.21 / 82 | 5.0% / 1.25 / 77 | 5.6% / 1.95 / 79 | 3.0% / 0.68 / 59 |
| 99 | 6.2% / 1.76 / 45 | 2.4% / 0.78 / 57 | 1.6% / 0.36 / 54 | 6.6% / 2.04 / 60 | 5.3% / 1.26 / 45 |
| 100 | 8.0% / 1.51 / 148 | 3.0% / 0.80 / 146 | 3.4% / 0.56 / 162 | 9.2% / 2.30 / 127 | 12.8% / 1.65 / 108 |
| 101 | 5.3% / 0.72 / 129 | 7.0% / 1.24 / 119 | 30.7% / 2.39 / 129 | 8.4% / 1.49 / 129 | 7.0% / 0.63 / 133 |
| 102 | 10.4% / 1.55 / 144 | 4.6% / 0.94 / 136 | 14.9% / 1.63 / 156 | 3.9% / 0.79 / 151 | 7.7% / 0.78 / 156 |
| 103 | 6.9% / 2.06 / 65 | 2.0% / 0.58 / 89 | 4.9% / 1.16 / 80 | 6.4% / 2.16 / 81 | 2.1% / 0.51 / 63 |
| 104 | 4.3% / 1.51 / 46 | 5.3% / 1.67 / 57 | 0.8% / 0.26 / 53 | 4.8% / 1.71 / 63 | 4.3% / 1.12 / 46 |
| 105 | 8.3% / 2.10 / 61 | 1.8% / 0.51 / 80 | 5.8% / 1.14 / 76 | 6.7% / 1.97 / 73 | 3.2% / 0.65 / 58 |
| 106 | 9.5% / 1.69 / 152 | 2.7% / 0.68 / 154 | 1.8% / 0.31 / 158 | 5.6% / 1.33 / 155 | 18.5% / 2.39 / 116 |
| 107 | 3.8% / 0.62 / 92 | 11.2% / 2.47 / 78 | -4.6% / -0.81 / 75 | 11.8% / 2.73 / 87 | 19.2% / 1.87 / 85 |
| 108 | 10.5% / 1.90 / 157 | 2.3% / 0.61 / 158 | 2.0% / 0.35 / 165 | 6.4% / 1.53 / 155 | 13.3% / 1.94 / 126 |
| 109 | 8.7% / 2.15 / 58 | 0.8% / 0.23 / 77 | 4.3% / 0.81 / 76 | 8.4% / 2.41 / 72 | 6.3% / 1.16 / 56 |
| 110 | 2.7% / 0.38 / 128 | 17.3% / 2.95 / 116 | -1.0% / -0.06 / 123 | 13.4% / 2.35 / 120 | 20.8% / 1.62 / 134 |
| 111 | 7.4% / 2.14 / 63 | 2.1% / 0.60 / 88 | 5.9% / 1.27 / 80 | 6.8% / 2.23 / 80 | 3.1% / 0.63 / 61 |
| 112 | 3.0% / 0.72 / 182 | 5.0% / 1.12 / 182 | 9.7% / 1.59 / 185 | 7.8% / 1.83 / 170 | 6.3% / 0.92 / 142 |
| 113 | 4.1% / 0.57 / 190 | 4.7% / 0.87 / 177 | 15.9% / 1.62 / 205 | 11.9% / 2.06 / 183 | 13.2% / 1.21 / 185 |
| 114 | 4.2% / 0.65 / 204 | 4.6% / 0.90 / 190 | 15.7% / 1.69 / 215 | 4.7% / 0.91 / 195 | 16.0% / 1.56 / 192 |
| 115 | 11.2% / 1.42 / 260 | 9.5% / 1.80 / 255 | -0.6% / -0.03 / 262 | 13.1% / 2.42 / 265 | 15.5% / 1.36 / 266 |
| 116 | -3.0% / -0.44 / 157 | 10.4% / 1.98 / 138 | 0.9% / 0.17 / 141 | 9.2% / 2.09 / 143 | 22.1% / 2.15 / 119 |
| 117 | 2.2% / 0.31 / 213 | 6.4% / 1.12 / 197 | 13.9% / 1.34 / 231 | 11.2% / 1.86 / 199 | 16.7% / 1.40 / 213 |
| 118 | 3.1% / 0.83 / 122 | 4.7% / 1.42 / 115 | 4.8% / 1.31 / 107 | 7.2% / 2.13 / 99 | 3.3% / 0.61 / 94 |
| 119 | 5.0% / 0.70 / 170 | 5.5% / 1.00 / 164 | 25.4% / 2.09 / 187 | 1.7% / 0.34 / 170 | 13.3% / 1.19 / 181 |
| 120 | 9.2% / 1.15 / 307 | 11.0% / 1.87 / 294 | -1.7% / -0.17 / 299 | 16.4% / 2.77 / 300 | 15.0% / 1.27 / 298 |
| 121 | 3.3% / 0.86 / 121 | 4.6% / 1.40 / 112 | 4.8% / 1.31 / 107 | 7.2% / 2.13 / 99 | 2.9% / 0.55 / 94 |
| 122 | 6.2% / 1.76 / 45 | 2.4% / 0.78 / 57 | -0.5% / -0.08 / 53 | 6.5% / 2.02 / 60 | 4.5% / 1.14 / 45 |
| 123 | 4.2% / 1.47 / 46 | 5.2% / 1.64 / 57 | 0.4% / 0.13 / 53 | 4.7% / 1.65 / 63 | 4.1% / 1.05 / 46 |
| 124 | 8.2% / 1.59 / 202 | 5.6% / 1.27 / 216 | 5.0% / 0.85 / 220 | 3.3% / 0.82 / 219 | 11.7% / 1.77 / 167 |
| 125 | 10.5% / 1.58 / 128 | 1.6% / 0.38 / 127 | 0.8% / 0.14 / 135 | 6.3% / 1.31 / 126 | 18.1% / 2.10 / 105 |
| 126 | 1.9% / 0.29 / 208 | 12.2% / 2.22 / 189 | 8.4% / 1.02 / 185 | 13.6% / 2.52 / 186 | 7.8% / 0.80 / 193 |
| 127 | 4.4% / 0.60 / 129 | 15.2% / 2.69 / 118 | -4.0% / -0.43 / 124 | 13.3% / 2.54 / 122 | 17.4% / 1.44 / 139 |
| 128 | 1.7% / 0.40 / 112 | 6.1% / 1.35 / 102 | 6.3% / 0.88 / 96 | 4.0% / 1.09 / 105 | 14.3% / 1.78 / 99 |
| 129 | 1.7% / 0.40 / 112 | 6.1% / 1.35 / 102 | 6.3% / 0.88 / 96 | 4.0% / 1.09 / 105 | 14.3% / 1.78 / 99 |
| 130 | 2.8% / 0.38 / 148 | 7.9% / 1.33 / 141 | 22.3% / 1.76 / 159 | 6.4% / 1.04 / 145 | 13.8% / 1.10 / 157 |
| 131 | 1.1% / 0.30 / 205 | 6.5% / 1.48 / 210 | 9.0% / 1.34 / 226 | 6.6% / 1.44 / 216 | 10.5% / 1.55 / 179 |
| 132 | 0.2% / 0.07 / 77 | 6.9% / 1.52 / 81 | -0.2% / -0.00 / 76 | 13.9% / 3.59 / 77 | 11.8% / 1.53 / 64 |
| 133 | 3.8% / 0.57 / 193 | 3.6% / 0.70 / 183 | 19.5% / 1.89 / 198 | 3.6% / 0.69 / 189 | 13.2% / 1.23 / 181 |
| 134 | -4.9% / -0.70 / 199 | 14.6% / 2.65 / 170 | 1.1% / 0.18 / 185 | 10.1% / 2.10 / 174 | 18.5% / 1.77 / 172 |
| 135 | 10.8% / 1.81 / 137 | 1.3% / 0.31 / 134 | 0.1% / 0.05 / 146 | 6.8% / 1.49 / 129 | 10.9% / 1.49 / 112 |
| 136 | 0.2% / 0.07 / 77 | 6.9% / 1.52 / 81 | -0.2% / -0.00 / 76 | 13.7% / 3.57 / 77 | 11.8% / 1.53 / 64 |
| 137 | 2.2% / 0.35 / 144 | 13.7% / 2.47 / 126 | -3.4% / -0.43 / 134 | 7.6% / 1.67 / 137 | 21.9% / 1.88 / 146 |
| 138 | 8.0% / 1.59 / 201 | 4.8% / 1.10 / 205 | 5.5% / 0.93 / 219 | 3.1% / 0.77 / 216 | 11.1% / 1.63 / 168 |
| 139 | 0.3% / 0.08 / 208 | 6.2% / 1.46 / 226 | 9.0% / 1.34 / 228 | 6.9% / 1.52 / 220 | 11.7% / 1.73 / 178 |
| 140 | 3.4% / 0.44 / 251 | 4.1% / 0.71 / 259 | 11.2% / 1.09 / 258 | 10.3% / 1.75 / 253 | 18.8% / 1.56 / 239 |
| 141 | 0.9% / 0.26 / 144 | 8.3% / 2.09 / 142 | 3.3% / 0.75 / 141 | 7.2% / 1.99 / 153 | 5.6% / 0.97 / 122 |
| 142 | -4.6% / -0.61 / 193 | 13.4% / 2.30 / 168 | 2.0% / 0.28 / 177 | 8.7% / 1.72 / 170 | 24.5% / 2.03 / 165 |
| 143 | 2.5% / 0.50 / 161 | 2.8% / 0.65 / 156 | 7.9% / 1.09 / 179 | 9.3% / 1.93 / 154 | 8.4% / 1.08 / 130 |
| 144 | 4.0% / 0.91 / 55 | 7.6% / 1.90 / 58 | 0.8% / 0.19 / 46 | 2.9% / 1.26 / 55 | 9.7% / 1.73 / 46 |
| 145 | 4.0% / 0.91 / 55 | 7.6% / 1.90 / 58 | 0.8% / 0.19 / 46 | 2.9% / 1.26 / 55 | 9.7% / 1.73 / 46 |
| 146 | 13.9% / 1.72 / 270 | 12.6% / 2.25 / 253 | -10.5% / -1.41 / 268 | 14.1% / 2.50 / 277 | 16.1% / 1.43 / 267 |
| 147 | 1.2% / 0.26 / 49 | 7.4% / 1.82 / 52 | -0.2% / -0.02 / 44 | 8.6% / 2.81 / 50 | 9.9% / 1.49 / 42 |
| 148 | 1.2% / 0.26 / 49 | 7.4% / 1.82 / 52 | -0.2% / -0.02 / 44 | 8.6% / 2.81 / 50 | 9.9% / 1.49 / 42 |
| 149 | -0.2% / -0.01 / 87 | 6.0% / 1.49 / 88 | 13.2% / 1.56 / 104 | 12.8% / 2.90 / 94 | 2.8% / 0.39 / 73 |
| 150 | -2.4% / -0.51 / 182 | 4.4% / 1.08 / 180 | 4.2% / 0.72 / 198 | 11.9% / 2.93 / 181 | 8.2% / 1.22 / 147 |
| 151 | 0.9% / 0.26 / 144 | 7.4% / 1.91 / 134 | 3.2% / 0.73 / 141 | 7.3% / 2.00 / 150 | 5.3% / 0.92 / 122 |
| 152 | 0.3% / 0.08 / 213 | 11.5% / 2.25 / 190 | 7.9% / 1.02 / 186 | 13.1% / 2.62 / 187 | 5.4% / 0.62 / 195 |
| 153 | 2.6% / 0.50 / 91 | 8.5% / 1.84 / 95 | -1.2% / -0.18 / 92 | 10.7% / 2.63 / 89 | 6.4% / 0.85 / 76 |
| 154 | 2.4% / 0.48 / 97 | 8.3% / 1.78 / 99 | -0.7% / -0.09 / 98 | 8.2% / 2.39 / 94 | 10.7% / 1.38 / 80 |
| 155 | 4.1% / 0.90 / 108 | 4.8% / 1.14 / 112 | 8.3% / 1.12 / 140 | 5.9% / 1.64 / 113 | 7.3% / 1.06 / 94 |
| 156 | 0.7% / 0.32 / 69 | 2.3% / 0.71 / 95 | 8.1% / 1.77 / 92 | 5.4% / 2.12 / 86 | 2.6% / 0.62 / 64 |
| 157 | 4.1% / 0.90 / 108 | 4.8% / 1.14 / 112 | 8.3% / 1.12 / 140 | 5.9% / 1.64 / 113 | 7.3% / 1.06 / 94 |
| 158 | 2.4% / 0.48 / 97 | 8.3% / 1.78 / 99 | -0.7% / -0.09 / 98 | 8.1% / 2.35 / 95 | 10.4% / 1.35 / 80 |
| 159 | 2.6% / 0.50 / 91 | 8.5% / 1.84 / 95 | -1.2% / -0.18 / 92 | 10.5% / 2.61 / 89 | 6.4% / 0.85 / 76 |
| 160 | -0.2% / -0.01 / 87 | 6.0% / 1.49 / 88 | 13.2% / 1.56 / 104 | 12.8% / 2.90 / 94 | 2.8% / 0.39 / 73 |
| 161 | 1.3% / 0.30 / 209 | 7.4% / 1.71 / 205 | 8.2% / 1.35 / 238 | 3.5% / 0.92 / 212 | 10.6% / 1.56 / 170 |
| 162 | 7.4% / 1.03 / 171 | 4.4% / 0.83 / 166 | 12.6% / 1.19 / 193 | 2.3% / 0.45 / 173 | 13.8% / 1.26 / 186 |
| 163 | 3.3% / 0.47 / 197 | 8.5% / 1.41 / 208 | 16.6% / 1.63 / 184 | 5.7% / 1.03 / 193 | 10.3% / 0.94 / 181 |
| 164 | 8.8% / 1.13 / 219 | 3.4% / 0.64 / 225 | 6.1% / 0.69 / 222 | 9.8% / 1.73 / 231 | 16.9% / 1.46 / 218 |
| 165 | 2.3% / 0.46 / 165 | 3.5% / 0.81 / 162 | 7.5% / 1.02 / 187 | 9.0% / 1.85 / 156 | 9.2% / 1.14 / 133 |
| 166 | 1.0% / 0.25 / 153 | 4.2% / 0.96 / 164 | 6.0% / 1.01 / 177 | 11.7% / 2.45 / 162 | 5.6% / 0.77 / 130 |
| 167 | -4.0% / -0.48 / 185 | 15.4% / 2.63 / 162 | 1.4% / 0.20 / 170 | 14.0% / 2.49 / 163 | 12.8% / 1.19 / 166 |
| 168 | 6.6% / 0.98 / 135 | 8.0% / 1.74 / 114 | 8.7% / 1.28 / 129 | 8.1% / 1.89 / 124 | 1.3% / 0.19 / 104 |
| 169 | 5.4% / 0.75 / 277 | 7.2% / 1.28 / 292 | 4.4% / 0.56 / 289 | 9.8% / 1.87 / 296 | 13.5% / 1.26 / 281 |
| 170 | 0.8% / 0.38 / 68 | 1.4% / 0.45 / 88 | 8.0% / 1.75 / 92 | 5.6% / 2.19 / 83 | 3.2% / 0.76 / 63 |
| 171 | 1.0% / 0.25 / 155 | 5.0% / 1.09 / 170 | 6.1% / 1.01 / 185 | 11.8% / 2.45 / 163 | 4.6% / 0.64 / 132 |
| 172 | 4.6% / 0.50 / 315 | 4.4% / 0.70 / 305 | 15.2% / 1.41 / 296 | 12.0% / 1.76 / 302 | 15.7% / 1.24 / 282 |
| 173 | 6.9% / 1.69 / 25 | 3.0% / 1.58 / 29 | 0.0% / 0.03 / 14 | 1.4% / 0.98 / 24 | 4.6% / 1.10 / 28 |
| 174 | 6.9% / 1.69 / 25 | 3.0% / 1.58 / 29 | 0.0% / 0.03 / 14 | 1.4% / 0.98 / 24 | 4.6% / 1.10 / 28 |
| 175 | -1.8% / -0.36 / 168 | 5.2% / 1.18 / 179 | 3.6% / 0.62 / 193 | 11.4% / 2.81 / 177 | 9.5% / 1.30 / 135 |
| 176 | 3.1% / 0.75 / 93 | 4.5% / 1.37 / 80 | 5.8% / 0.90 / 72 | 3.2% / 0.94 / 86 | 11.7% / 1.51 / 89 |
| 177 | 3.1% / 0.75 / 93 | 4.5% / 1.37 / 80 | 5.8% / 0.90 / 72 | 3.2% / 0.94 / 86 | 11.7% / 1.51 / 89 |
| 178 | 1.5% / 0.23 / 212 | 9.7% / 1.74 / 186 | 3.6% / 0.42 / 197 | 9.0% / 1.75 / 191 | 15.1% / 1.36 / 196 |
| 179 | 3.5% / 0.61 / 131 | 4.4% / 1.07 / 115 | 8.2% / 1.19 / 120 | 2.5% / 0.71 / 108 | 13.4% / 1.59 / 97 |
| 180 | 8.7% / 1.55 / 87 | 8.5% / 2.05 / 80 | 0.9% / 0.16 / 82 | 4.8% / 1.42 / 78 | 7.2% / 0.89 / 100 |
| 181 | -5.6% / -0.65 / 164 | 15.6% / 2.50 / 151 | 3.5% / 0.38 / 156 | 12.8% / 2.08 / 151 | 20.9% / 1.61 / 153 |
| 182 | 5.3% / 0.66 / 272 | 7.4% / 1.18 / 258 | 6.4% / 0.65 / 263 | 15.8% / 2.40 / 258 | 11.2% / 0.91 / 256 |
| 183 | 1.5% / 0.21 / 328 | 7.7% / 1.14 / 314 | 16.7% / 1.52 / 306 | 12.6% / 1.76 / 296 | 13.9% / 1.07 / 282 |
| 184 | -0.1% / 0.02 / 201 | 9.4% / 1.67 / 197 | 16.1% / 1.56 / 183 | 13.4% / 2.35 / 186 | 4.7% / 0.46 / 193 |
| 185 | 4.7% / 0.66 / 198 | 9.5% / 1.58 / 211 | 8.7% / 0.98 / 186 | 6.5% / 1.21 / 193 | 11.2% / 1.03 / 184 |
| 186 | 1.5% / 0.35 / 207 | 7.4% / 1.69 / 192 | 8.1% / 1.34 / 235 | 3.3% / 0.87 / 206 | 9.4% / 1.37 / 171 |
| 187 | -1.9% / -0.19 / 165 | 5.4% / 0.92 / 154 | 31.3% / 2.23 / 169 | 10.8% / 1.74 / 163 | 8.5% / 0.74 / 157 |
| 188 | 9.8% / 1.11 / 318 | 7.9% / 1.30 / 300 | 10.5% / 0.96 / 302 | 20.0% / 2.91 / 304 | 6.5% / 0.58 / 291 |
| 189 | 6.7% / 0.98 / 138 | 7.3% / 1.53 / 119 | 9.9% / 1.44 / 134 | 9.1% / 1.88 / 130 | 1.9% / 0.25 / 108 |
| 190 | 3.1% / 0.77 / 151 | 4.2% / 1.02 / 144 | 5.9% / 1.15 / 154 | 7.5% / 1.86 / 123 | 4.9% / 0.81 / 109 |
| 191 | 3.4% / 0.85 / 150 | 4.1% / 0.98 / 141 | 6.0% / 1.17 / 153 | 7.8% / 1.95 / 122 | 4.5% / 0.74 / 109 |
| 192 | 6.0% / 0.74 / 379 | 9.1% / 1.43 / 365 | 7.2% / 0.79 / 358 | 10.2% / 1.67 / 359 | 14.7% / 1.20 / 339 |
| 193 | 2.9% / 0.51 / 139 | 5.9% / 1.26 / 123 | 3.5% / 0.51 / 132 | 3.3% / 0.88 / 118 | 11.5% / 1.31 / 108 |
| 194 | 8.8% / 1.52 / 99 | 9.6% / 2.19 / 84 | 0.1% / 0.05 / 89 | 4.9% / 1.48 / 96 | 6.9% / 0.86 / 118 |
| 195 | 9.8% / 1.34 / 177 | 8.2% / 1.67 / 148 | -1.4% / -0.11 / 164 | 10.2% / 2.24 / 171 | 10.7% / 1.02 / 187 |
| 196 | 3.1% / 0.54 / 140 | 5.1% / 1.10 / 124 | 5.8% / 0.82 / 130 | 2.7% / 0.74 / 116 | 14.5% / 1.71 / 100 |
| 197 | 3.5% / 0.61 / 131 | 4.4% / 1.07 / 115 | 8.2% / 1.19 / 120 | 2.6% / 0.75 / 107 | 13.3% / 1.58 / 97 |
| 198 | 3.6% / 0.76 / 119 | 6.8% / 1.50 / 107 | 0.9% / 0.15 / 111 | 3.9% / 1.00 / 114 | 13.6% / 1.57 / 110 |
| 199 | 0.0% / 0.03 / 101 | 8.9% / 1.97 / 102 | 4.2% / 0.66 / 94 | 5.0% / 1.47 / 97 | 10.1% / 1.45 / 84 |
| 200 | 3.3% / 0.60 / 113 | 5.1% / 1.12 / 117 | 1.1% / 0.19 / 117 | 14.2% / 2.93 / 113 | 5.9% / 0.81 / 101 |
| 201 | 3.6% / 0.76 / 119 | 6.8% / 1.50 / 107 | 0.9% / 0.15 / 111 | 3.9% / 1.00 / 114 | 13.6% / 1.57 / 110 |
| 202 | 5.7% / 1.12 / 96 | 5.4% / 1.58 / 76 | -2.0% / -0.55 / 77 | 7.1% / 2.03 / 82 | 7.1% / 1.16 / 77 |
| 203 | 5.7% / 1.12 / 96 | 5.4% / 1.58 / 76 | -2.0% / -0.55 / 77 | 7.1% / 2.03 / 82 | 7.1% / 1.16 / 77 |
| 204 | -3.2% / -0.59 / 126 | 7.5% / 1.67 / 108 | 2.9% / 0.44 / 108 | 6.2% / 1.63 / 117 | 12.2% / 1.39 / 92 |
| 205 | 3.0% / 0.45 / 227 | 12.5% / 2.37 / 190 | 0.7% / 0.14 / 196 | 13.8% / 2.73 / 186 | 2.2% / 0.29 / 200 |
| 206 | 3.8% / 0.53 / 220 | 12.2% / 2.18 / 189 | 0.4% / 0.09 / 192 | 15.3% / 2.81 / 186 | 4.8% / 0.52 / 197 |
| 207 | 6.3% / 1.68 / 31 | 4.3% / 1.91 / 33 | -1.5% / -0.48 / 16 | 1.4% / 0.88 / 28 | 4.5% / 1.08 / 30 |
| 208 | 6.3% / 1.68 / 31 | 4.3% / 1.91 / 33 | -1.5% / -0.48 / 16 | 1.4% / 0.88 / 28 | 4.5% / 1.08 / 30 |
| 209 | -0.1% / 0.01 / 189 | 1.5% / 0.34 / 199 | 15.3% / 1.61 / 202 | 9.2% / 1.80 / 191 | 12.0% / 1.22 / 186 |
| 210 | 2.7% / 0.47 / 278 | 10.0% / 1.96 / 268 | 1.7% / 0.28 / 271 | 10.7% / 2.22 / 284 | 9.5% / 1.04 / 277 |
| 211 | 4.4% / 0.73 / 121 | 3.7% / 0.85 / 111 | 5.5% / 0.80 / 107 | 5.1% / 1.17 / 101 | 6.9% / 0.78 / 89 |
| 212 | 7.0% / 1.12 / 125 | 7.0% / 1.44 / 122 | 1.5% / 0.25 / 97 | 4.1% / 0.86 / 128 | 12.0% / 1.24 / 120 |
| 213 | -2.6% / -0.47 / 126 | 6.3% / 1.43 / 109 | 2.3% / 0.35 / 108 | 6.1% / 1.66 / 118 | 12.5% / 1.43 / 92 |
| 214 | -2.5% / -0.23 / 159 | 14.4% / 2.23 / 146 | 3.4% / 0.36 / 152 | 16.3% / 2.40 / 147 | 18.3% / 1.35 / 150 |
| 215 | 1.6% / 0.46 / 77 | 5.6% / 1.48 / 63 | 1.6% / 0.31 / 56 | 4.4% / 1.59 / 67 | 6.9% / 1.20 / 50 |
| 216 | 1.6% / 0.46 / 77 | 5.6% / 1.48 / 63 | 1.6% / 0.31 / 56 | 4.4% / 1.59 / 67 | 6.9% / 1.20 / 50 |
| 217 | -2.1% / -0.31 / 323 | 8.7% / 1.65 / 314 | 6.5% / 0.83 / 310 | 13.7% / 2.59 / 320 | 10.2% / 1.07 / 310 |
| 218 | 0.1% / 0.04 / 186 | 9.1% / 1.72 / 165 | 13.2% / 1.30 / 164 | 13.8% / 2.53 / 163 | 2.4% / 0.28 / 167 |
| 219 | 3.3% / 0.60 / 113 | 3.8% / 0.86 / 114 | 1.2% / 0.22 / 117 | 14.0% / 2.94 / 111 | 5.9% / 0.82 / 101 |
| 220 | 0.3% / 0.07 / 201 | 10.0% / 1.73 / 199 | 8.3% / 0.93 / 186 | 15.4% / 2.66 / 187 | 4.4% / 0.45 / 194 |
| 221 | 7.7% / 0.86 / 371 | 7.3% / 1.22 / 352 | 4.4% / 0.54 / 347 | 11.8% / 1.81 / 365 | 11.3% / 1.01 / 348 |
| 222 | 5.6% / 0.74 / 119 | 9.8% / 1.72 / 120 | 5.8% / 0.62 / 116 | 9.1% / 1.67 / 117 | 12.0% / 1.10 / 120 |
| 223 | 5.3% / 0.57 / 298 | 4.7% / 0.78 / 283 | 7.1% / 0.71 / 279 | 13.9% / 1.96 / 288 | 13.0% / 1.10 / 274 |
| 224 | 8.3% / 1.01 / 359 | 9.3% / 1.48 / 344 | 6.8% / 0.76 / 340 | 9.2% / 1.52 / 346 | 14.3% / 1.14 / 327 |
| 225 | 10.4% / 1.43 / 165 | 8.3% / 1.73 / 144 | -1.4% / -0.11 / 156 | 7.1% / 1.58 / 154 | 10.1% / 0.98 / 172 |
| 226 | 7.3% / 0.88 / 252 | 10.2% / 1.62 / 213 | 1.7% / 0.23 / 220 | 4.9% / 0.99 / 230 | 19.7% / 1.62 / 236 |
| 227 | 12.3% / 1.69 / 76 | 8.5% / 1.90 / 74 | 5.7% / 0.73 / 71 | 3.6% / 0.82 / 71 | 6.0% / 0.65 / 86 |
| 228 | 4.2% / 0.67 / 192 | 10.5% / 1.96 / 196 | 7.5% / 1.08 / 177 | 7.1% / 1.62 / 186 | 3.9% / 0.54 / 178 |
| 229 | 5.6% / 0.68 / 316 | 6.3% / 0.99 / 317 | 10.0% / 0.85 / 308 | 16.0% / 2.40 / 325 | 11.8% / 0.88 / 349 |
| 230 | 6.1% / 0.69 / 361 | 5.7% / 0.94 / 350 | 9.9% / 0.83 / 359 | 18.3% / 2.61 / 356 | 9.2% / 0.73 / 349 |
| 231 | 2.6% / 0.33 / 312 | 8.1% / 1.20 / 297 | 14.7% / 1.38 / 293 | 11.4% / 1.60 / 289 | 11.9% / 0.94 / 275 |
| 232 | 8.3% / 1.02 / 208 | 9.1% / 1.56 / 181 | 5.9% / 0.72 / 173 | 1.1% / 0.24 / 186 | 16.7% / 1.35 / 179 |
| 233 | 0.3% / 0.08 / 101 | 8.4% / 1.87 / 103 | 3.1% / 0.51 / 94 | 4.3% / 1.32 / 99 | 10.8% / 1.54 / 84 |
| 234 | 7.3% / 1.14 / 128 | 8.8% / 1.81 / 117 | 0.5% / 0.11 / 111 | 10.0% / 2.03 / 126 | 8.6% / 0.87 / 129 |
| 235 | 6.2% / 0.98 / 124 | 5.3% / 1.06 / 121 | 1.2% / 0.22 / 97 | 3.0% / 0.63 / 128 | 12.7% / 1.25 / 117 |
| 236 | 7.3% / 1.22 / 135 | 10.5% / 2.19 / 113 | -1.1% / -0.10 / 147 | 4.6% / 1.26 / 134 | 8.7% / 0.98 / 115 |
| 237 | 0.4% / 0.09 / 154 | 10.6% / 2.15 / 139 | 2.1% / 0.32 / 145 | 5.1% / 1.33 / 134 | 10.7% / 1.29 / 140 |
| 238 | 2.2% / 0.32 / 189 | 10.0% / 1.58 / 201 | 7.8% / 0.86 / 181 | 10.6% / 1.64 / 189 | 10.3% / 0.91 / 177 |
| 239 | 10.6% / 1.65 / 144 | 10.3% / 2.25 / 121 | -3.6% / -0.48 / 156 | 5.1% / 1.33 / 140 | 8.5% / 0.99 / 116 |
| 240 | 6.9% / 1.30 / 87 | 5.9% / 1.76 / 71 | -4.4% / -0.96 / 71 | 8.3% / 2.27 / 74 | 2.9% / 0.52 / 73 |
| 241 | 6.9% / 1.30 / 87 | 5.9% / 1.76 / 71 | -4.4% / -0.96 / 71 | 8.3% / 2.27 / 74 | 2.9% / 0.52 / 73 |
| 242 | 10.0% / 1.17 / 212 | 6.7% / 1.07 / 213 | -2.0% / -0.15 / 225 | 17.7% / 2.53 / 216 | 12.7% / 1.01 / 220 |
| 243 | 6.5% / 0.97 / 218 | 11.2% / 2.00 / 234 | 5.0% / 0.68 / 205 | 5.9% / 1.31 / 214 | 7.5% / 0.81 / 213 |
| 244 | 4.2% / 0.76 / 248 | 8.7% / 1.77 / 259 | -0.8% / -0.10 / 251 | 5.2% / 1.22 / 282 | 13.1% / 1.41 / 256 |
| 245 | -1.5% / -0.96 / 50 | 1.8% / 0.69 / 69 | 6.0% / 1.38 / 71 | 4.3% / 1.80 / 72 | 4.5% / 1.26 / 49 |
| 246 | 1.5% / 0.23 / 216 | 3.6% / 0.67 / 203 | 13.7% / 1.21 / 226 | 3.4% / 0.63 / 206 | 15.3% / 1.38 / 206 |
| 247 | 8.9% / 1.06 / 328 | 7.2% / 1.24 / 307 | 6.0% / 0.67 / 306 | 18.0% / 2.79 / 307 | 5.8% / 0.55 / 298 |
| 248 | -2.9% / -0.73 / 212 | 7.4% / 1.81 / 204 | 2.7% / 0.52 / 235 | 7.2% / 2.03 / 220 | 9.2% / 1.44 / 172 |
| 249 | 0.4% / 0.09 / 186 | 9.5% / 1.74 / 167 | 5.2% / 0.61 / 167 | 15.7% / 2.72 / 164 | 4.8% / 0.49 / 168 |
| 250 | 0.9% / 0.20 / 139 | 4.4% / 0.96 / 121 | 3.1% / 0.46 / 159 | 7.8% / 1.68 / 126 | 8.4% / 1.04 / 106 |
| 251 | 0.8% / 0.14 / 185 | 4.1% / 0.71 / 176 | 13.0% / 1.13 / 203 | 10.9% / 1.76 / 183 | 12.8% / 1.05 / 190 |
| 252 | -2.6% / -0.63 / 216 | 7.5% / 1.78 / 218 | 3.2% / 0.60 / 245 | 6.7% / 1.89 / 224 | 9.0% / 1.38 / 174 |
| 253 | 10.3% / 1.46 / 238 | 6.4% / 1.28 / 249 | -2.7% / -0.33 / 243 | 7.4% / 1.54 / 267 | 11.1% / 1.12 / 246 |
| 254 | 4.0% / 0.49 / 235 | 6.0% / 0.88 / 238 | 2.7% / 0.30 / 246 | 18.5% / 2.53 / 236 | 13.2% / 1.03 / 240 |
| 255 | 9.4% / 1.22 / 212 | 8.5% / 1.55 / 185 | 2.4% / 0.34 / 176 | 2.0% / 0.46 / 187 | 15.7% / 1.38 / 184 |
| 256 | 0.2% / 0.07 / 296 | 8.1% / 1.52 / 310 | 5.0% / 0.68 / 301 | 7.6% / 1.64 / 319 | 12.5% / 1.30 / 293 |
| 257 | 3.0% / 0.53 / 208 | 2.9% / 0.66 / 227 | 6.9% / 0.95 / 225 | 8.2% / 1.89 / 221 | 12.8% / 1.30 / 215 |
| 258 | 6.5% / 0.84 / 200 | 9.8% / 1.65 / 177 | 6.7% / 0.81 / 171 | 0.9% / 0.22 / 178 | 12.7% / 1.13 / 170 |
| 259 | 4.9% / 0.79 / 130 | 4.3% / 0.89 / 119 | 4.4% / 0.64 / 117 | 4.8% / 1.03 / 110 | 7.3% / 0.82 / 93 |
| 260 | 1.9% / 0.30 / 82 | 7.0% / 1.39 / 91 | 4.7% / 0.67 / 86 | 10.2% / 2.38 / 89 | 9.9% / 1.21 / 78 |
| 261 | 4.6% / 0.78 / 141 | 5.2% / 1.14 / 124 | 2.4% / 0.42 / 131 | 2.9% / 0.80 / 117 | 11.3% / 1.46 / 100 |
| 262 | -0.5% / -0.04 / 281 | 8.3% / 1.48 / 291 | 3.3% / 0.43 / 288 | 8.5% / 1.70 / 298 | 12.7% / 1.28 / 270 |
| 263 | 13.8% / 1.81 / 85 | 9.7% / 2.04 / 78 | 5.3% / 0.66 / 77 | 2.0% / 0.46 / 83 | 3.2% / 0.37 / 100 |
| 264 | 0.1% / 0.04 / 145 | 9.7% / 1.90 / 133 | 1.9% / 0.27 / 135 | 7.8% / 1.69 / 128 | 11.7% / 1.25 / 136 |
| 265 | 7.5% / 1.36 / 102 | 9.2% / 2.14 / 88 | 0.5% / 0.10 / 96 | 2.7% / 0.99 / 100 | 6.7% / 0.91 / 121 |
| 266 | 4.6% / 0.78 / 140 | 5.8% / 1.27 / 123 | 0.1% / 0.05 / 133 | 3.6% / 0.99 / 119 | 10.7% / 1.32 / 108 |
| 267 | -1.9% / -0.33 / 196 | 10.7% / 2.17 / 201 | 7.5% / 1.22 / 177 | 5.0% / 1.29 / 194 | 5.3% / 0.75 / 180 |
| 268 | 1.7% / 0.24 / 314 | 4.4% / 0.72 / 316 | 9.8% / 0.85 / 304 | 11.0% / 1.67 / 331 | 14.6% / 1.10 / 345 |
| 269 | -0.2% / -0.15 / 50 | 2.6% / 0.98 / 72 | 4.1% / 1.28 / 73 | 2.5% / 1.26 / 78 | 3.8% / 1.25 / 52 |
| 270 | 5.4% / 1.02 / 141 | -1.7% / -0.43 / 155 | 7.9% / 0.99 / 158 | 6.4% / 1.49 / 152 | 10.5% / 1.23 / 143 |
| 271 | -1.3% / -0.11 / 355 | 7.5% / 1.13 / 358 | 12.3% / 1.02 / 341 | 16.4% / 2.33 / 355 | 11.6% / 0.85 / 383 |
| 272 | 2.3% / 1.25 / 24 | -0.1% / -0.03 / 39 | 5.4% / 1.72 / 34 | 2.6% / 1.88 / 22 | -1.0% / -0.49 / 20 |
| 273 | 6.9% / 1.07 / 128 | 8.1% / 1.66 / 117 | 0.5% / 0.11 / 110 | 9.2% / 1.87 / 125 | 7.8% / 0.80 / 129 |
| 274 | 0.6% / 0.11 / 124 | 10.4% / 1.89 / 122 | 4.7% / 0.49 / 120 | 6.7% / 1.29 / 118 | 12.1% / 1.15 / 123 |
| 275 | 4.4% / 0.71 / 144 | 9.7% / 2.09 / 120 | 1.1% / 0.19 / 117 | 7.4% / 1.62 / 141 | 6.8% / 0.76 / 140 |
| 276 | 3.7% / 0.57 / 188 | 10.3% / 1.82 / 195 | 7.9% / 1.06 / 177 | 10.8% / 2.06 / 185 | 0.9% / 0.15 / 176 |
| 277 | -0.2% / 0.02 / 237 | 7.8% / 1.40 / 204 | 3.9% / 0.46 / 216 | 12.3% / 2.40 / 220 | 14.0% / 1.26 / 228 |
| 278 | 4.7% / 0.54 / 256 | 6.2% / 1.05 / 228 | 9.2% / 0.93 / 232 | 9.9% / 1.53 / 227 | 12.4% / 1.09 / 218 |
| 279 | 1.4% / 0.24 / 344 | 10.9% / 1.93 / 317 | 0.3% / 0.07 / 315 | 13.0% / 2.43 / 333 | 9.8% / 0.99 / 317 |
| 280 | 0.1% / 0.04 / 135 | 3.5% / 0.81 / 116 | 4.0% / 0.61 / 149 | 7.7% / 1.71 / 123 | 8.5% / 1.05 / 103 |
| 281 | 2.8% / 1.38 / 21 | 0.2% / 0.10 / 29 | 5.0% / 1.52 / 31 | 2.6% / 1.63 / 20 | -0.1% / -0.01 / 18 |
| 282 | -6.9% / -1.34 / 220 | 10.7% / 2.25 / 198 | 8.4% / 1.35 / 186 | 11.5% / 2.64 / 198 | 4.2% / 0.55 / 198 |
| 283 | -0.9% / -0.10 / 178 | 6.7% / 1.27 / 161 | 6.2% / 0.72 / 160 | 4.9% / 1.03 / 166 | 16.3% / 1.50 / 151 |
| 284 | -3.2% / -0.51 / 176 | 9.5% / 1.98 / 142 | 2.5% / 0.35 / 155 | 6.8% / 1.56 / 153 | 11.9% / 1.22 / 147 |
| 285 | 4.8% / 0.55 / 270 | 8.3% / 1.29 / 254 | 11.2% / 1.11 / 249 | 8.2% / 1.25 / 251 | 12.3% / 0.98 / 242 |
| 286 | 4.4% / 0.72 / 145 | 9.2% / 1.98 / 125 | -0.4% / -0.02 / 122 | 6.9% / 1.52 / 146 | 9.1% / 0.95 / 145 |
| 287 | 0.6% / 0.12 / 145 | 10.1% / 1.91 / 133 | 0.7% / 0.13 / 134 | 7.7% / 1.66 / 128 | 13.1% / 1.39 / 135 |
| 288 | 1.0% / 0.74 / 25 | -0.1% / -0.02 / 40 | 5.2% / 2.28 / 34 | 2.6% / 1.93 / 23 | -0.5% / -0.21 / 20 |
| 289 | -1.4% / -0.23 / 184 | 11.3% / 2.19 / 190 | 5.8% / 0.89 / 169 | 5.1% / 1.16 / 184 | 4.7% / 0.64 / 169 |
| 290 | 5.7% / 1.05 / 90 | 8.5% / 2.09 / 84 | 1.6% / 0.28 / 88 | 2.6% / 0.97 / 82 | 5.9% / 0.82 / 103 |
| 291 | 6.2% / 1.29 / 64 | 6.3% / 1.60 / 69 | -5.5% / -0.89 / 66 | 4.8% / 1.41 / 62 | 10.2% / 1.43 / 57 |
| 292 | 6.2% / 1.29 / 64 | 6.3% / 1.60 / 69 | -5.5% / -0.89 / 66 | 4.8% / 1.41 / 62 | 10.2% / 1.43 / 57 |
| 293 | 1.0% / 0.24 / 223 | 4.3% / 0.93 / 244 | 6.8% / 1.01 / 235 | 6.5% / 1.71 / 240 | 11.6% / 1.34 / 224 |
| 294 | 8.9% / 1.51 / 130 | 6.8% / 1.49 / 127 | -1.8% / -0.27 / 102 | 4.5% / 1.05 / 136 | 12.8% / 1.32 / 127 |
| 295 | 0.7% / 0.13 / 202 | 8.1% / 1.38 / 181 | 6.5% / 0.68 / 188 | 7.7% / 1.45 / 184 | 13.1% / 1.12 / 184 |
| 296 | 8.8% / 1.56 / 130 | 8.0% / 1.80 / 127 | -2.2% / -0.38 / 102 | 1.6% / 0.44 / 137 | 13.8% / 1.45 / 129 |
| 297 | 4.4% / 0.55 / 311 | 5.8% / 1.08 / 273 | 2.2% / 0.31 / 274 | 8.5% / 1.56 / 280 | 10.2% / 1.03 / 276 |
| 298 | -2.5% / -0.24 / 354 | 6.8% / 1.04 / 361 | 12.3% / 1.01 / 343 | 9.7% / 1.44 / 362 | 14.4% / 1.06 / 378 |
| 299 | -1.3% / -0.15 / 184 | 7.7% / 1.55 / 164 | 1.1% / 0.18 / 164 | 6.2% / 1.33 / 169 | 18.6% / 1.76 / 156 |
| 300 | 2.6% / 0.39 / 175 | 8.0% / 1.40 / 174 | 11.5% / 1.26 / 161 | 5.6% / 1.10 / 167 | 6.0% / 0.67 / 151 |
| 301 | 4.2% / 0.64 / 125 | 7.9% / 1.42 / 126 | 2.9% / 0.34 / 124 | 6.8% / 1.42 / 122 | 10.5% / 1.04 / 128 |
| 302 | 2.8% / 0.48 / 240 | 7.6% / 1.51 / 245 | -1.3% / -0.17 / 241 | 6.8% / 1.43 / 263 | 9.9% / 1.08 / 237 |
| 303 | 0.9% / 0.64 / 26 | 0.0% / 0.01 / 43 | 5.2% / 2.28 / 34 | 2.6% / 1.93 / 23 | -0.5% / -0.24 / 21 |
| 304 | 6.4% / 1.20 / 29 | 4.1% / 1.47 / 32 | 1.5% / 0.55 / 15 | 3.8% / 1.91 / 25 | 1.2% / 0.25 / 28 |
| 305 | 6.4% / 1.20 / 29 | 4.1% / 1.47 / 32 | 1.5% / 0.55 / 15 | 3.8% / 1.91 / 25 | 1.2% / 0.25 / 28 |
| 306 | 5.3% / 0.72 / 158 | 10.2% / 2.03 / 123 | 0.0% / 0.04 / 137 | 4.4% / 1.15 / 135 | 8.2% / 0.91 / 154 |
| 307 | 0.6% / 0.11 / 226 | 10.2% / 1.57 / 201 | 8.1% / 0.87 / 196 | 1.1% / 0.25 / 198 | 13.7% / 1.18 / 185 |
| 308 | 6.2% / 0.72 / 237 | 8.4% / 1.27 / 200 | 0.2% / 0.07 / 203 | 10.6% / 1.76 / 212 | 13.2% / 1.08 / 224 |
| 309 | 8.3% / 0.94 / 386 | 11.2% / 1.90 / 367 | 12.6% / 1.23 / 375 | 9.8% / 1.47 / 369 | -0.3% / 0.02 / 350 |
| 310 | 7.4% / 0.82 / 416 | 7.8% / 1.28 / 418 | 7.7% / 0.78 / 405 | 9.1% / 1.34 / 417 | 8.0% / 0.71 / 387 |
| 311 | 6.6% / 0.76 / 236 | 8.1% / 1.22 / 199 | -0.6% / -0.01 / 202 | 10.9% / 1.83 / 212 | 13.5% / 1.06 / 222 |
| 312 | 4.6% / 0.52 / 275 | 8.3% / 1.30 / 258 | 2.5% / 0.30 / 251 | 8.8% / 1.36 / 255 | 14.5% / 1.19 / 246 |
| 313 | 4.2% / 0.77 / 140 | -0.9% / -0.21 / 152 | 8.6% / 1.09 / 156 | 5.3% / 1.26 / 151 | 10.5% / 1.22 / 143 |
| 314 | 4.0% / 0.55 / 172 | 10.6% / 2.02 / 127 | 0.7% / 0.13 / 144 | 5.5% / 1.46 / 152 | 8.1% / 0.89 / 169 |
| 315 | 7.4% / 1.00 / 195 | 5.5% / 1.00 / 176 | 10.5% / 0.99 / 202 | 1.4% / 0.29 / 192 | 6.1% / 0.59 / 222 |
| 316 | 7.4% / 0.83 / 347 | 4.6% / 0.79 / 326 | 4.0% / 0.39 / 337 | 17.8% / 2.49 / 341 | 9.1% / 0.74 / 334 |
| 317 | 0.5% / 0.10 / 235 | 10.8% / 1.77 / 204 | 2.9% / 0.38 / 201 | 2.3% / 0.51 / 201 | 16.9% / 1.50 / 187 |
| 318 | -3.0% / -0.58 / 85 | 5.0% / 1.42 / 88 | 21.1% / 2.44 / 89 | 6.4% / 1.86 / 75 | -1.8% / -0.31 / 71 |
| 319 | 4.4% / 0.55 / 206 | 6.1% / 1.04 / 208 | -2.7% / -0.25 / 212 | 11.6% / 1.80 / 215 | 12.9% / 1.07 / 210 |
| 320 | -6.4% / -1.21 / 202 | 9.7% / 1.93 / 184 | 6.5% / 1.02 / 175 | 13.8% / 2.86 / 182 | 1.1% / 0.17 / 184 |
| 321 | -2.1% / -0.17 / 354 | 9.1% / 1.41 / 331 | 22.5% / 1.78 / 338 | 9.6% / 1.25 / 312 | 3.5% / 0.33 / 308 |
| 322 | 3.2% / 0.46 / 270 | 6.5% / 1.11 / 284 | 1.5% / 0.21 / 284 | 12.1% / 2.15 / 286 | 7.7% / 0.74 / 275 |
| 323 | -3.0% / -0.60 / 85 | 4.2% / 1.14 / 90 | 12.6% / 1.88 / 90 | 6.1% / 1.85 / 75 | -0.2% / -0.00 / 72 |
| 324 | 8.7% / 1.23 / 235 | 5.3% / 1.01 / 242 | -5.0% / -0.62 / 241 | 11.4% / 2.07 / 258 | 9.6% / 0.93 / 241 |
| 325 | 3.1% / 0.42 / 202 | 7.5% / 1.31 / 182 | 2.0% / 0.24 / 189 | 5.7% / 1.15 / 187 | 14.7% / 1.27 / 188 |
| 326 | 2.0% / 0.25 / 274 | 7.4% / 1.19 / 235 | 9.3% / 0.94 / 254 | 8.9% / 1.44 / 244 | 8.2% / 0.69 / 242 |
| 327 | -1.2% / -0.19 / 214 | 5.4% / 1.12 / 226 | 4.0% / 0.58 / 230 | 7.1% / 1.74 / 224 | 8.4% / 0.97 / 209 |
| 328 | 9.1% / 1.02 / 349 | 6.0% / 1.08 / 325 | -3.0% / -0.32 / 325 | 10.9% / 1.79 / 350 | 13.2% / 1.14 / 333 |
| 329 | 2.0% / 0.30 / 168 | 9.8% / 1.61 / 174 | 1.7% / 0.23 / 161 | 10.1% / 1.72 / 165 | 7.8% / 0.79 / 151 |
| 330 | 6.0% / 0.66 / 260 | 8.1% / 1.33 / 218 | 9.0% / 0.91 / 240 | 9.0% / 1.49 / 233 | 4.4% / 0.41 / 233 |
| 331 | 2.5% / 0.29 / 286 | 7.0% / 1.04 / 259 | 12.2% / 1.06 / 274 | 6.7% / 0.92 / 261 | 15.6% / 1.21 / 237 |
| 332 | -0.6% / -0.03 / 230 | 5.3% / 0.85 / 235 | 1.2% / 0.17 / 243 | 11.3% / 1.72 / 236 | 16.7% / 1.31 / 228 |
| 333 | 3.5% / 0.42 / 313 | 13.1% / 1.82 / 279 | 2.7% / 0.32 / 282 | 12.8% / 1.83 / 266 | 9.4% / 0.74 / 271 |
| 334 | 2.0% / 0.26 / 309 | 12.6% / 1.74 / 275 | 12.2% / 1.13 / 275 | 9.5% / 1.34 / 264 | 11.9% / 0.90 / 267 |
| 335 | 8.1% / 1.24 / 131 | 6.1% / 1.43 / 111 | -0.1% / 0.03 / 109 | 3.2% / 0.74 / 125 | 10.4% / 1.05 / 123 |
| 336 | 10.5% / 1.20 / 292 | 6.3% / 1.13 / 257 | 2.4% / 0.28 / 261 | 17.3% / 2.61 / 273 | 5.4% / 0.50 / 265 |
| 337 | 8.1% / 1.24 / 131 | 6.1% / 1.43 / 111 | 0.2% / 0.07 / 108 | 1.9% / 0.45 / 124 | 10.6% / 1.07 / 123 |
| 338 | 1.4% / 0.19 / 341 | 10.4% / 1.59 / 319 | 16.1% / 1.43 / 331 | 11.4% / 1.54 / 309 | -1.4% / -0.06 / 305 |
| 339 | -0.8% / -0.09 / 179 | 10.3% / 1.95 / 157 | 0.5% / 0.10 / 167 | 6.4% / 1.59 / 165 | 8.6% / 1.05 / 174 |
| 340 | 1.7% / 0.43 / 123 | 10.8% / 2.50 / 118 | -1.0% / -0.24 / 94 | 1.7% / 0.53 / 133 | 3.5% / 0.63 / 119 |
| 341 | -3.1% / -0.26 / 425 | 11.2% / 1.50 / 401 | 12.4% / 0.99 / 387 | 10.9% / 1.39 / 406 | 9.0% / 0.66 / 425 |
| 342 | 6.7% / 1.25 / 123 | 9.1% / 2.06 / 118 | -0.4% / -0.06 / 94 | 2.4% / 0.66 / 131 | 5.8% / 0.80 / 118 |
| 343 | 7.2% / 1.28 / 123 | 8.1% / 1.77 / 118 | 0.2% / 0.06 / 94 | 5.2% / 1.21 / 130 | 4.3% / 0.58 / 117 |
| 344 | 1.5% / 0.19 / 356 | 4.4% / 0.72 / 327 | 11.6% / 0.97 / 337 | 6.7% / 0.97 / 331 | 14.1% / 1.08 / 310 |
| 345 | -0.7% / -0.08 / 102 | 8.0% / 1.63 / 101 | 5.5% / 0.60 / 108 | 5.4% / 1.12 / 100 | 11.9% / 1.17 / 104 |
| 346 | -0.7% / -0.06 / 423 | 8.0% / 1.38 / 396 | 5.3% / 0.64 / 385 | 6.5% / 1.19 / 397 | 12.6% / 1.17 / 363 |
| 347 | -1.1% / -0.24 / 95 | 3.1% / 0.93 / 105 | 11.3% / 1.94 / 99 | 6.0% / 2.13 / 82 | -1.3% / -0.23 / 85 |
| 348 | -2.0% / -0.44 / 146 | 9.6% / 2.45 / 120 | 2.1% / 0.45 / 117 | 7.0% / 1.90 / 143 | 3.8% / 0.52 / 142 |
| 349 | -2.8% / -0.38 / 410 | 8.2% / 1.46 / 385 | 3.5% / 0.45 / 395 | 13.2% / 2.24 / 410 | 7.4% / 0.73 / 386 |
| 350 | 4.2% / 0.46 / 392 | 17.3% / 2.29 / 364 | 7.5% / 0.66 / 370 | 10.4% / 1.42 / 393 | 1.3% / 0.16 / 399 |
| 351 | -3.6% / -0.56 / 348 | 8.6% / 1.54 / 316 | 4.4% / 0.61 / 318 | 15.1% / 2.67 / 324 | 3.2% / 0.37 / 312 |
| 352 | 2.1% / 0.29 / 280 | 8.4% / 1.30 / 246 | 3.7% / 0.45 / 251 | 12.4% / 1.88 / 226 | 4.6% / 0.46 / 223 |
| 353 | -2.0% / -0.37 / 101 | 6.0% / 1.55 / 116 | 20.7% / 2.36 / 109 | 6.3% / 1.70 / 96 | -5.1% / -0.86 / 98 |
| 354 | -3.0% / -0.61 / 61 | 4.9% / 1.18 / 68 | 3.5% / 0.53 / 75 | 7.4% / 1.96 / 69 | 7.0% / 1.21 / 53 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_ff76` | 28 | 0.82 | 0.80/0.88 | 0.71/0.88 |
| 1 | `cfg_6119` | 10 | 0.84 | 0.82/0.91 | 0.72/0.87 |
| 2 | `cfg_4128` | 12 | 0.82 | 0.86/0.93 | 0.66/0.83 |
| 3 | `cfg_0e3c` | 4 | 0.89 | 0.93/0.95 | 0.88/0.93 |
| 4 | `cfg_00db` | 3 | 0.90 | 0.95/0.96 | 0.93/0.95 |
| 5 | `cfg_480d` | 8 | 0.84 | 0.88/0.92 | 0.77/0.81 |
| 6 | `cfg_1f88` | 14 | 0.80 | 0.85/0.96 | 0.74/0.91 |
| 7 | `cfg_0644` | 5 | 0.88 | 0.83/0.89 | 0.80/0.86 |
| 8 | `cfg_5095` | 5 | 0.84 | 0.88/0.91 | 0.85/0.88 |
| 9 | `cfg_62fc` | 14 | 0.83 | 0.85/0.91 | 0.77/0.86 |
| 10 | `cfg_c24d` | 16 | 0.85 | 0.91/0.95 | 0.81/0.88 |
| 11 | `cfg_3274` | 8 | 0.92 | 0.93/0.97 | 0.86/0.95 |
| 12 | `cfg_14a1` | 6 | 0.95 | 0.97/0.97 | 0.91/0.92 |
| 13 | `cfg_5d3a` | 12 | 0.86 | 0.90/0.95 | 0.87/0.92 |
| 14 | `cfg_02b7` | 12 | 0.86 | 0.93/0.98 | 0.90/0.97 |
| 15 | `cfg_02c4` | 16 | 0.82 | 0.81/0.85 | 0.68/0.78 |
| 16 | `cfg_02f2` | 4 | 0.89 | 0.93/0.94 | 0.88/0.89 |
| 17 | `cfg_39f3` | 5 | 0.80 | 0.74/0.85 | 0.71/0.80 |
| 18 | `cfg_0323` | 12 | 0.90 | 0.93/0.97 | 0.88/0.97 |
| 19 | `cfg_3143` | 8 | 0.87 | 0.90/0.93 | 0.83/0.87 |
| 20 | `cfg_b667` | 12 | 0.86 | 0.89/0.95 | 0.84/0.93 |
| 21 | `cfg_4141` | 10 | 0.84 | 0.81/0.92 | 0.64/0.88 |
| 22 | `cfg_884f` | 20 | 0.85 | 0.84/0.94 | 0.73/0.86 |
| 23 | `cfg_fdc7` | 12 | 0.82 | 0.92/0.94 | 0.91/0.93 |
| 24 | `cfg_cfe6` | 8 | 0.84 | 0.90/0.93 | 0.82/0.86 |
| 25 | `cfg_7432` | 8 | 0.91 | 0.94/0.95 | 0.86/0.90 |
| 26 | `cfg_2642` | 9 | 0.81 | 0.86/0.92 | 0.78/0.87 |
| 27 | `cfg_a6b7` | 6 | 0.81 | 0.87/0.94 | 0.77/0.90 |
| 28 | `cfg_2f73` | 24 | 0.81 | 0.84/0.90 | 0.72/0.85 |
| 29 | `cfg_6ab0` | 16 | 0.82 | 0.91/0.95 | 0.85/0.90 |
| 30 | `cfg_0590` | 2 | 0.90 | 0.81/0.81 | 0.75/0.75 |
| 31 | `cfg_dc0a` | 8 | 0.84 | 0.85/0.92 | 0.83/0.90 |
| 32 | `cfg_b79c` | 20 | 0.88 | 0.89/0.93 | 0.75/0.86 |
| 33 | `cfg_4738` | 6 | 0.95 | 0.96/0.99 | 0.92/0.99 |
| 34 | `cfg_50ab` | 6 | 0.86 | 0.93/0.97 | 0.89/0.98 |
| 35 | `cfg_6471` | 6 | 0.93 | 0.93/0.94 | 0.84/0.86 |
| 36 | `cfg_a013` | 10 | 0.81 | 0.88/0.93 | 0.87/0.92 |
| 37 | `cfg_1a60` | 5 | 0.83 | 0.91/0.93 | 0.85/0.89 |
| 38 | `cfg_7f6b` | 12 | 0.86 | 0.85/0.92 | 0.78/0.86 |
| 39 | `cfg_08f8` | 3 | 0.92 | 0.95/0.95 | 0.91/0.92 |
| 40 | `cfg_0937` | 10 | 0.86 | 0.87/0.91 | 0.78/0.87 |
| 41 | `cfg_5895` | 10 | 0.86 | 0.90/0.95 | 0.80/0.92 |
| 42 | `cfg_196f` | 6 | 0.96 | 0.96/0.97 | 0.96/0.99 |
| 43 | `cfg_4f84` | 8 | 0.85 | 0.84/0.90 | 0.69/0.78 |
| 44 | `cfg_09a4` | 2 | 0.93 | 0.95/0.95 | 0.87/0.87 |
| 45 | `cfg_f62d` | 8 | 0.89 | 0.93/0.95 | 0.89/0.90 |
| 46 | `cfg_0a40` | 5 | 0.80 | 0.84/0.88 | 0.70/0.76 |
| 47 | `cfg_55bd` | 10 | 0.84 | 0.77/0.96 | 0.63/0.92 |
| 48 | `cfg_3c88` | 14 | 0.89 | 0.91/0.96 | 0.82/0.91 |
| 49 | `cfg_0beb` | 7 | 0.81 | 0.82/0.86 | 0.71/0.85 |
| 50 | `cfg_340b` | 7 | 0.85 | 0.86/0.93 | 0.83/0.90 |
| 51 | `cfg_d05f` | 6 | 0.86 | 0.88/0.92 | 0.81/0.89 |
| 52 | `cfg_4464` | 16 | 0.84 | 0.87/0.93 | 0.83/0.88 |
| 53 | `cfg_a53b` | 28 | 0.82 | 0.84/0.90 | 0.73/0.81 |
| 54 | `cfg_c041` | 4 | 0.80 | 0.89/0.93 | 0.84/0.90 |
| 55 | `cfg_0da9` | 4 | 0.94 | 0.95/0.96 | 0.93/0.93 |
| 56 | `cfg_9b84` | 32 | 0.84 | 0.90/0.95 | 0.81/0.89 |
| 57 | `cfg_baf6` | 8 | 0.90 | 0.95/0.97 | 0.93/0.96 |
| 58 | `cfg_494c` | 24 | 0.83 | 0.91/0.94 | 0.83/0.90 |
| 59 | `cfg_7997` | 16 | 0.87 | 0.93/0.96 | 0.85/0.92 |
| 60 | `cfg_1e99` | 23 | 0.86 | 0.85/0.91 | 0.70/0.83 |
| 61 | `cfg_d8b7` | 5 | 0.88 | 0.77/0.88 | 0.79/0.86 |
| 62 | `cfg_13a8` | 2 | 0.97 | 0.98/0.98 | 0.97/0.97 |
| 63 | `cfg_9db2` | 2 | 0.95 | 0.96/0.96 | 0.92/0.92 |
| 64 | `cfg_1078` | 8 | 0.85 | 0.92/0.96 | 0.90/0.93 |
| 65 | `cfg_2ef7` | 16 | 0.85 | 0.87/0.91 | 0.75/0.84 |
| 66 | `cfg_783d` | 8 | 0.81 | 0.92/0.95 | 0.86/0.89 |
| 67 | `cfg_11e7` | 2 | 0.92 | 0.96/0.96 | 0.92/0.92 |
| 68 | `cfg_610c` | 16 | 0.88 | 0.93/0.95 | 0.87/0.89 |
| 69 | `cfg_97ef` | 3 | 0.86 | 0.88/0.89 | 0.79/0.81 |
| 70 | `cfg_1369` | 5 | 0.93 | 0.94/0.96 | 0.90/0.94 |
| 71 | `cfg_c0c4` | 4 | 0.94 | 0.96/0.97 | 0.96/0.98 |
| 72 | `cfg_3d85` | 24 | 0.82 | 0.84/0.91 | 0.71/0.85 |
| 73 | `cfg_fcdd` | 4 | 0.81 | 0.85/0.86 | 0.66/0.71 |
| 74 | `cfg_6675` | 3 | 0.83 | 0.82/0.91 | 0.70/0.85 |
| 75 | `cfg_ef6c` | 8 | 0.91 | 0.95/0.96 | 0.89/0.92 |
| 76 | `cfg_f3f6` | 6 | 0.83 | 0.89/0.94 | 0.78/0.90 |
| 77 | `cfg_c5a3` | 6 | 0.91 | 0.86/0.88 | 0.77/0.80 |
| 78 | `cfg_fb58` | 2 | 0.93 | 0.96/0.96 | 0.92/0.92 |
| 79 | `cfg_9b78` | 12 | 0.82 | 0.85/0.90 | 0.75/0.81 |
| 80 | `cfg_e184` | 12 | 0.86 | 0.90/0.94 | 0.89/0.91 |
| 81 | `cfg_329f` | 6 | 0.83 | 0.78/0.81 | 0.70/0.74 |
| 82 | `cfg_1c46` | 4 | 0.90 | 0.92/0.95 | 0.86/0.91 |
| 83 | `cfg_d7f3` | 3 | 0.86 | 0.88/0.91 | 0.83/0.88 |
| 84 | `cfg_a4d7` | 3 | 0.89 | 0.86/0.92 | 0.88/0.93 |
| 85 | `cfg_63a0` | 4 | 0.85 | 0.80/0.85 | 0.75/0.80 |
| 86 | `cfg_51d4` | 32 | 0.82 | 0.83/0.93 | 0.74/0.86 |
| 87 | `cfg_ca52` | 2 | 0.90 | 0.92/0.92 | 0.82/0.82 |
| 88 | `cfg_63b5` | 12 | 0.87 | 0.92/0.98 | 0.87/0.95 |
| 89 | `cfg_d673` | 6 | 0.83 | 0.88/0.93 | 0.84/0.90 |
| 90 | `cfg_254d` | 8 | 0.89 | 0.89/0.94 | 0.80/0.85 |
| 91 | `cfg_baf9` | 6 | 0.92 | 0.96/0.96 | 0.92/0.93 |
| 92 | `cfg_22f0` | 4 | 0.89 | 0.94/0.95 | 0.88/0.90 |
| 93 | `cfg_9879` | 4 | 0.97 | 0.98/0.98 | 0.94/0.94 |
| 94 | `cfg_5e69` | 10 | 0.89 | 0.92/0.99 | 0.85/0.98 |
| 95 | `cfg_669e` | 17 | 0.83 | 0.85/0.90 | 0.70/0.79 |
| 96 | `cfg_613e` | 6 | 0.85 | 0.90/0.96 | 0.79/0.95 |
| 97 | `cfg_f14b` | 5 | 0.89 | 0.86/0.95 | 0.84/0.92 |
| 98 | `cfg_6e26` | 14 | 0.80 | 0.83/0.92 | 0.69/0.87 |
| 99 | `cfg_3137` | 6 | 0.89 | 0.86/0.96 | 0.69/0.91 |
| 100 | `cfg_69ee` | 4 | 0.84 | 0.90/0.95 | 0.83/0.89 |
| 101 | `cfg_2340` | 3 | 0.89 | 0.95/0.96 | 0.90/0.93 |
| 102 | `cfg_dca0` | 6 | 0.81 | 0.87/0.97 | 0.79/0.97 |
| 103 | `cfg_b83f` | 8 | 0.89 | 0.86/0.89 | 0.86/0.89 |
| 104 | `cfg_f906` | 6 | 0.81 | 0.83/0.88 | 0.72/0.79 |
| 105 | `cfg_2568` | 10 | 0.80 | 0.80/0.90 | 0.57/0.79 |
| 106 | `cfg_b16f` | 8 | 0.93 | 0.97/0.98 | 0.96/0.98 |
| 107 | `cfg_a73b` | 8 | 0.86 | 0.90/0.95 | 0.89/0.92 |
| 108 | `cfg_265e` | 6 | 0.88 | 0.90/0.92 | 0.83/0.86 |
| 109 | `cfg_78b5` | 6 | 0.90 | 0.91/0.97 | 0.86/0.99 |
| 110 | `cfg_7d2c` | 6 | 0.82 | 0.93/0.97 | 0.86/0.94 |
| 111 | `cfg_2745` | 6 | 0.85 | 0.89/0.92 | 0.79/0.82 |
| 112 | `cfg_fc57` | 18 | 0.83 | 0.90/0.95 | 0.88/0.94 |
| 113 | `cfg_2899` | 4 | 0.88 | 0.94/0.96 | 0.96/0.97 |
| 114 | `cfg_28ae` | 4 | 0.90 | 0.96/0.97 | 0.96/0.97 |
| 115 | `cfg_28fb` | 2 | 0.93 | 0.96/0.96 | 0.95/0.95 |
| 116 | `cfg_53ce` | 10 | 0.91 | 0.89/0.94 | 0.87/0.91 |
| 117 | `cfg_2949` | 6 | 0.89 | 0.92/0.94 | 0.88/0.89 |
| 118 | `cfg_b12e` | 8 | 0.86 | 0.94/0.95 | 0.89/0.92 |
| 119 | `cfg_77e5` | 8 | 0.87 | 0.91/0.95 | 0.87/0.92 |
| 120 | `cfg_3448` | 8 | 0.90 | 0.95/0.96 | 0.91/0.95 |
| 121 | `cfg_c114` | 3 | 0.86 | 0.85/0.86 | 0.84/0.85 |
| 122 | `cfg_dff0` | 8 | 0.88 | 0.94/0.97 | 0.93/0.95 |
| 123 | `cfg_2f5b` | 2 | 0.95 | 0.96/0.96 | 0.92/0.92 |
| 124 | `cfg_f83c` | 5 | 0.89 | 0.92/0.98 | 0.83/0.97 |
| 125 | `cfg_4a92` | 8 | 0.94 | 0.95/0.96 | 0.91/0.94 |
| 126 | `cfg_32a6` | 2 | 0.96 | 0.97/0.97 | 0.94/0.94 |
| 127 | `cfg_7ba5` | 6 | 0.83 | 0.91/0.97 | 0.85/0.96 |
| 128 | `cfg_ddb2` | 4 | 0.91 | 0.94/0.94 | 0.85/0.85 |
| 129 | `cfg_d581` | 6 | 0.90 | 0.94/0.99 | 0.93/0.98 |
| 130 | `cfg_a6a8` | 4 | 0.88 | 0.94/0.95 | 0.96/0.97 |
| 131 | `cfg_422a` | 4 | 0.96 | 0.97/0.97 | 0.97/0.98 |
| 132 | `cfg_7c8d` | 6 | 0.92 | 0.94/0.94 | 0.91/0.92 |
| 133 | `cfg_6a08` | 2 | 0.95 | 0.97/0.97 | 0.94/0.94 |
| 134 | `cfg_3a6c` | 2 | 0.90 | 0.94/0.94 | 0.90/0.90 |
| 135 | `cfg_3d82` | 2 | 0.96 | 0.98/0.98 | 0.97/0.97 |
| 136 | `cfg_50ce` | 8 | 0.94 | 0.97/0.99 | 0.94/0.96 |
| 137 | `cfg_3d37` | 3 | 0.84 | 0.94/0.96 | 0.82/0.90 |
| 138 | `cfg_e5f0` | 6 | 0.86 | 0.91/0.98 | 0.84/0.97 |
| 139 | `cfg_6751` | 4 | 0.88 | 0.94/0.97 | 0.96/0.97 |
| 140 | `cfg_ec74` | 8 | 0.85 | 0.90/0.94 | 0.89/0.93 |
| 141 | `cfg_8f36` | 12 | 0.84 | 0.83/0.91 | 0.76/0.80 |
| 142 | `cfg_56d3` | 5 | 0.93 | 0.95/0.99 | 0.90/0.97 |
| 143 | `cfg_4459` | 8 | 0.89 | 0.92/0.95 | 0.92/0.94 |
| 144 | `cfg_44e7` | 2 | 0.92 | 0.95/0.95 | 0.89/0.89 |
| 145 | `cfg_6363` | 7 | 0.83 | 0.85/0.88 | 0.76/0.82 |
| 146 | `cfg_94e8` | 7 | 0.89 | 0.90/0.95 | 0.68/0.84 |
| 147 | `cfg_4790` | 2 | 0.99 | 0.99/0.99 | 0.99/0.99 |
| 148 | `cfg_c088` | 4 | 0.94 | 0.96/0.97 | 0.96/0.96 |
| 149 | `cfg_6a79` | 8 | 0.91 | 0.95/0.95 | 0.91/0.91 |
| 150 | `cfg_9329` | 3 | 0.81 | 0.92/0.92 | 0.81/0.86 |
| 151 | `cfg_495b` | 6 | 0.89 | 0.95/0.96 | 0.92/0.92 |
| 152 | `cfg_73b6` | 6 | 0.86 | 0.93/0.97 | 0.94/0.99 |
| 153 | `cfg_4d8b` | 2 | 0.96 | 0.96/0.96 | 0.93/0.93 |
| 154 | `cfg_4e14` | 2 | 0.99 | 0.99/0.99 | 0.98/0.98 |
| 155 | `cfg_4fe6` | 2 | 0.94 | 0.95/0.95 | 0.91/0.91 |
| 156 | `cfg_97f9` | 7 | 0.87 | 0.91/0.95 | 0.86/0.93 |
| 157 | `cfg_94ee` | 4 | 0.80 | 0.83/0.88 | 0.76/0.83 |
| 158 | `cfg_5798` | 2 | 0.92 | 0.92/0.92 | 0.91/0.91 |
| 159 | `cfg_71c8` | 6 | 0.87 | 0.93/0.98 | 0.87/0.99 |
| 160 | `cfg_dc1a` | 4 | 0.91 | 0.95/0.95 | 0.92/0.92 |
| 161 | `cfg_6b00` | 6 | 0.92 | 0.92/0.92 | 0.82/0.83 |
| 162 | `cfg_dc51` | 3 | 0.82 | 0.91/0.94 | 0.85/0.89 |
| 163 | `cfg_a76e` | 2 | 0.89 | 0.89/0.89 | 0.76/0.76 |
| 164 | `cfg_899c` | 5 | 0.90 | 0.95/0.96 | 0.91/0.93 |
| 165 | `cfg_7c34` | 3 | 0.93 | 0.94/0.96 | 0.91/0.94 |
| 166 | `cfg_7c98` | 3 | 0.86 | 0.82/0.90 | 0.87/0.93 |
| 167 | `cfg_7d7a` | 2 | 0.92 | 0.95/0.95 | 0.96/0.96 |
| 168 | `cfg_821d` | 2 | 0.89 | 0.95/0.95 | 0.95/0.95 |
| 169 | `cfg_f28e` | 2 | 0.92 | 0.95/0.95 | 0.91/0.91 |
| 170 | `cfg_92f0` | 2 | 0.93 | 0.91/0.91 | 0.86/0.86 |
| 171 | `cfg_dd4d` | 4 | 0.87 | 0.91/0.94 | 0.82/0.86 |
| 172 | `cfg_9676` | 2 | 0.94 | 0.93/0.93 | 0.82/0.82 |
| 173 | `cfg_967c` | 1 | n/a | n/a/n/a | n/a/n/a |
| 174 | `cfg_a3d4` | 4 | 0.84 | 0.68/0.68 | 0.63/0.69 |
| 175 | `cfg_c3da` | 4 | 0.88 | 0.93/0.96 | 0.91/0.94 |
| 176 | `cfg_ca5b` | 1 | n/a | n/a/n/a | n/a/n/a |
| 177 | `cfg_ed18` | 1 | n/a | n/a/n/a | n/a/n/a |
| 178 | `cfg_f047` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 6.154e-04 over 2808 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 234.0, participation ratio 4.5, 95%-variance components 67 (rank bound T = 1259); raw grid 2808; raw + known prior 100836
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
