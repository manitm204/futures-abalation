# Screening funnel -- fb_rty_v2 (development stages only)

- Code: `b787b43e4447` (dirty working tree: True, diff sha256 `eec855afe3fd`)
- Config: `configs/funnel/fb_funnel_rty_v2.yaml` sha256 `f52aa9c43c1d2f3c`; seed 2026120303
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'ES': '2026-10-16', 'RTY': '2026-10-16'}
- Frozen manifest sha256: `0b91af17f306e85e` (80 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- RTY 2023-2024 was used to score the Fibonacci v1 grid (17 finalists, 10 passed) and the v2 grid was designed around those validation passers. Validation is NOT independent for v2.
- Holdout 2025+ previously inspected: **False** -- No Fibonacci metrics have been computed on RTY futures 2025+ (v1 or v2). Other families were scored on RTY 2025+ (the month-end #7 live pick among them).

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 8400 | 8400 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 8400 | 8400 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 8400 | 7651 | 749 | 0 |  | 5418 | 91.08 | 91.08 |  |
| 3 performance & risk | hard_gate | 7651 | 126 | 7525 | 0 |  | 0 | 1.50 | 1.65 |  |
| 4 parameter stability | hard_gate | 126 | 122 | 4 | 0 |  | 0 | 1.45 | 96.83 |  |
| 5 time stability | hard_gate | 122 | 121 | 1 | 0 |  | 106 | 1.44 | 99.18 |  |
| 6 deduplication | dedup | 121 | 80 |  |  | 41 |  | 0.95 | 66.12 | best 2 per cluster |
| 7 execution stress | hard_gate | 80 | 80 | 0 | 0 |  | 2 | 0.95 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 80 |  |  |  |  |  |  |  | diagnostic only: unverified: 80 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 749 |
| s2:hard_reject:years_with_>=10_trades | 5 |
| s3:hard_reject:max_drawdown | 41 |
| s3:hard_reject:net_return | 4845 |
| s3:hard_reject:sharpe | 7525 |
| s4:hard_reject:local_median_sharpe | 4 |
| s5:hard_reject:profitable_years | 1 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | target/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_4518` | timeframe=15min, anchor=pivot13, level=0.618, trigger=close, trend=vwap, stop=atr1.5, target=ext1.618 | 41/17/60 | 118 | 20.7% | 3.8% | 1.18 | -5.0% | 463 | 1.88 | 2.5% | 52.9 | 4/4 | 1.00 | 0.97 | 0.21 | 5 | 12.9% | 0.33 | 0.47 | 19.4% | 18.1% | 10.5% | 18.8%/14.9% | 10.4 (interpolated) | pass | 0.353 (unverified) | -0.33 |
| 2 | `cfg_c3e1` | timeframe=15min, anchor=pivot10, level=0.618, trigger=close, trend=vwap, stop=atr2.0, target=ext1.618 | 55/33/67 | 155 | 22.2% | 4.1% | 0.99 | -2.9% | 312 | 1.61 | 3.4% | 70.2 | 4/4 | 1.00 | 0.91 | 0.08 | 4 | 13.4% | 0.40 | 0.57 | 20.3% | 19.1% | 8.6% | 19.4%/14.2% | 8.6 (interpolated) | pass | 0.182 (unverified) | -0.19 |
| 3 | `cfg_ee6e` | timeframe=15min, anchor=pivot13, level=0.618, trigger=close, trend=vwap, stop=atr2.0, target=ext1.618 | 43/28/47 | 118 | 20.0% | 3.7% | 1.07 | -6.3% | 519 | 1.76 | 3.0% | 52.8 | 4/4 | 1.00 | 0.85 | 0.22 | 5 | 12.4% | 0.38 | 0.48 | 18.9% | 17.9% | 10.0% | 18.5%/14.9% | 10.2 (interpolated) | pass | 0.281 (unverified) | -0.12 |
| 4 | `cfg_465e` | timeframe=15min, anchor=pivot10, level=0.618, trigger=close, trend=vwap, stop=atr1.5, target=ext1.618 | 50/23/82 | 155 | 23.1% | 4.3% | 1.07 | -2.3% | 312 | 1.72 | 2.9% | 70.2 | 4/4 | 1.00 | 1.06 | 0.01 | 4 | 13.5% | 0.42 | 0.55 | 21.5% | 20.0% | 6.7% | 21.1%/16.4% | 8.9 (interpolated) | pass | 0.233 (unverified) | -0.04 |
| 5 | `cfg_d363` | timeframe=15min, anchor=pivot13, level=0.6, trigger=close, trend=vwap, stop=atr1.5, target=ext1.618 | 38/19/60 | 117 | 17.8% | 3.3% | 1.01 | -4.1% | 306 | 1.73 | 2.6% | 52.6 | 4/4 | 1.00 | 0.73 | 0.28 | 4 | 9.3% | 0.48 | 0.55 | 16.5% | 15.5% | 5.5% | 16.0%/13.3% | 9.4 (interpolated) | pass | 0.217 (unverified) | -0.44 |
| 6 | `cfg_4353` | timeframe=15min, anchor=pivot10, level=0.64, trigger=close, trend=vwap, stop=atr2.0, target=ext1.618 | 57/31/72 | 160 | 21.6% | 4.0% | 0.93 | -4.1% | 329 | 1.56 | 3.3% | 72.3 | 4/4 | 1.00 | 0.64 | 0.29 | 4 | 11.4% | 0.47 | 0.64 | 19.7% | 18.4% | 2.1% | 19.6%/13.5% | 8.2 (interpolated) | pass | 0.148 (unverified) | -0.15 |
| 7 | `cfg_53be` | timeframe=15min, anchor=pivot10, level=0.64, trigger=close, trend=vwap, stop=atr1.5, target=ext1.618 | 52/21/87 | 160 | 24.0% | 4.4% | 1.07 | -2.8% | 323 | 1.72 | 2.8% | 72.3 | 4/4 | 1.00 | 0.82 | 0.24 | 4 | 12.4% | 0.48 | 0.58 | 22.1% | 20.7% | 2.8% | 21.6%/16.9% | 9.1 (interpolated) | pass | 0.231 (unverified) | -0.11 |
| 8 | `cfg_ac8a` | timeframe=15min, anchor=pivot5, level=0.6, trigger=close, trend=vwap, stop=atr1.5, target=ext2.0 | 50/53/109 | 212 | 28.8% | 5.2% | 0.98 | -4.8% | 228 | 1.56 | 4.5% | 95.7 | 4/4 | 0.75 | 0.52 | 0.46 | 5 | 18.7% | 0.29 | 0.65 | 26.3% | 24.4% | 14.8% | 26.1%/20.0% | 7.9 (interpolated) | pass | 0.163 (unverified) | -0.83 |
| 9 | `cfg_4323` | timeframe=15min, anchor=pivot13, level=0.618, trigger=close, trend=none, stop=atr1.5, target=ext1.618 | 40/45/111 | 196 | 28.2% | 5.1% | 1.09 | -10.8% | 571 | 1.67 | 4.4% | 87.8 | 4/4 | 1.00 | 0.77 | 0.32 | 3 | 11.2% | 0.60 | 0.51 | 26.5% | 24.8% | 8.3% | 26.0%/21.2% | 8.7 (interpolated) | pass | 0.271 (unverified) | -0.06 |
| 10 | `cfg_dd5c` | timeframe=15min, anchor=pivot13, level=0.618, trigger=close, trend=vwap, stop=atr1.0, target=ext1.618 | 32/14/72 | 118 | 15.2% | 2.9% | 1.09 | -3.4% | 569 | 1.78 | 2.0% | 53.0 | 4/4 | 1.00 | 0.83 | 0.26 | 4 | 7.9% | 0.45 | 0.50 | 13.8% | 12.6% | 11.6% | 13.6%/10.0% | 8.1 (interpolated) | pass | 0.268 (unverified) | -0.68 |
| 11 | `cfg_bbb5` | timeframe=15min, anchor=pivot5, level=0.6, trigger=close, trend=vwap, stop=atr1.0, target=ext2.0 | 43/38/132 | 213 | 28.2% | 5.1% | 1.06 | -3.7% | 202 | 1.68 | 3.5% | 96.1 | 4/4 | 0.75 | 0.58 | 0.48 | 5 | 19.8% | 0.29 | 0.61 | 25.8% | 23.9% | 15.2% | 25.9%/19.2% | 7.9 (interpolated) | pass | 0.205 (unverified) | -0.91 |
| 12 | `cfg_f06a` | timeframe=15min, anchor=pivot13, level=0.66, trigger=close, trend=vwap, stop=atr1.0, target=ext1.272 | 47/10/74 | 131 | 16.6% | 3.1% | 1.10 | -2.5% | 313 | 1.82 | 1.8% | 59.3 | 4/4 | 1.00 | 0.64 | 0.46 | 5 | 8.8% | 0.47 | 0.55 | 15.5% | 14.2% | 9.1% | 14.8%/11.9% | 7.9 (interpolated) | pass | 0.273 (unverified) | -0.34 |
| 13 | `cfg_ba91` | timeframe=15min, anchor=pivot13, level=0.618, trigger=close, trend=none, stop=atr1.0, target=ext1.618 | 30/35/131 | 196 | 23.3% | 4.3% | 1.04 | -7.8% | 531 | 1.68 | 3.5% | 88.2 | 4/4 | 1.00 | 0.69 | 0.35 | 3 | 11.5% | 0.51 | 0.59 | 21.6% | 19.5% | 9.0% | 21.6%/17.0% | 7.4 (interpolated) | pass | 0.216 (unverified) | -0.04 |
| 14 | `cfg_0841` | timeframe=15min, anchor=pivot13, level=0.64, trigger=close, trend=vwap, stop=atr1.0, target=ext1.618 | 32/14/82 | 128 | 12.7% | 2.4% | 0.90 | -3.4% | 571 | 1.58 | 2.1% | 57.5 | 4/4 | 1.00 | 0.91 | -0.01 | 4 | 6.0% | 0.50 | 0.59 | 11.4% | 10.2% | 10.0% | 11.8%/9.1% | 6.6 (interpolated) | pass | 0.146 (unverified) | -0.68 |
| 15 | `cfg_2eb7` | timeframe=15min, anchor=pivot10, level=0.6, trigger=close, trend=vwap, stop=leg0.25, target=ext1.618 | 52/35/72 | 159 | 22.1% | 4.1% | 0.93 | -5.0% | 480 | 1.58 | 3.8% | 72.5 | 4/4 | 1.00 | 0.70 | 0.23 | 5 | 11.7% | 0.47 | 0.56 | 20.9% | 18.9% | 13.8% | 20.2%/14.3% | 8.4 (interpolated) | pass | 0.161 (unverified) | -0.20 |
| 16 | `cfg_6558` | timeframe=15min, anchor=pivot10, level=0.618, trigger=close, trend=vwap, stop=leg0.25, target=ext1.618 | 55/30/70 | 155 | 22.0% | 4.1% | 0.94 | -5.2% | 661 | 1.60 | 3.7% | 70.6 | 4/4 | 1.00 | 0.84 | 0.10 | 4 | 11.2% | 0.49 | 0.55 | 20.8% | 19.3% | 12.9% | 20.3%/15.6% | 8.5 (interpolated) | pass | 0.166 (unverified) | -0.29 |
| 17 | `cfg_86bd` | timeframe=15min, anchor=pivot10, level=0.618, trigger=close, trend=vwap, stop=atr2.0, target=ext2.0 | 36/46/73 | 155 | 22.9% | 4.2% | 0.85 | -4.2% | 312 | 1.54 | 4.4% | 70.5 | 4/4 | 1.00 | 0.67 | 0.17 | 4 | 11.9% | 0.43 | 0.72 | 21.5% | 19.9% | 8.9% | 20.1%/14.7% | 8.9 (interpolated) | pass | 0.089 (unverified) | -0.13 |
| 18 | `cfg_b51d` | timeframe=15min, anchor=pivot5, level=0.6, trigger=close, trend=vwap, stop=leg0.25, target=ext2.0 | 56/65/90 | 211 | 31.7% | 5.7% | 0.99 | -6.9% | 250 | 1.54 | 5.3% | 95.1 | 4/4 | 0.75 | 0.46 | 0.53 | 5 | 18.2% | 0.41 | 0.59 | 28.7% | 26.2% | 22.1% | 28.9%/22.3% | 8.6 (interpolated) | pass | 0.186 (unverified) | -0.75 |
| 19 | `cfg_5ef8` | timeframe=15min, anchor=pivot13, level=0.66, trigger=close, trend=vwap, stop=atr1.0, target=ext1.618 | 33/15/85 | 133 | 17.2% | 3.2% | 0.93 | -2.4% | 232 | 1.71 | 2.3% | 60.2 | 4/4 | 1.00 | 0.59 | 0.35 | 5 | 10.8% | 0.34 | 0.68 | 16.0% | 14.7% | 5.7% | 15.9%/11.0% | 8.0 (interpolated) | pass | 0.124 (unverified) | -0.44 |
| 20 | `cfg_ec66` | timeframe=15min, anchor=pivot13, level=0.75, trigger=close, trend=vwap, stop=atr2.0, target=ext1.272 | 73/17/69 | 159 | 21.7% | 4.0% | 1.04 | -4.8% | 390 | 1.60 | 3.0% | 72.3 | 3/3 | 1.00 | 0.65 | 0.39 | 4 | 9.9% | 0.51 | 0.46 | 19.9% | 17.9% | 7.2% | 19.2%/15.7% | 8.2 (interpolated) | pass | 0.241 (unverified) | 0.56 |
| 21 | `cfg_a423` | timeframe=15min, anchor=pivot13, level=0.75, trigger=close, trend=vwap, stop=atr1.0, target=ext1.272 | 52/6/101 | 159 | 15.8% | 3.0% | 0.95 | -4.7% | 417 | 1.61 | 1.9% | 71.6 | 3/3 | 1.00 | 0.59 | 0.35 | 4 | 6.6% | 0.58 | 0.61 | 14.2% | 12.5% | 6.8% | 14.1%/10.8% | 6.4 (interpolated) | pass | 0.157 (unverified) | 0.25 |
| 22 | `cfg_1282` | timeframe=15min, anchor=pivot13, level=0.6, trigger=close, trend=vwap, stop=atr1.0, target=ext1.618 | 30/15/72 | 117 | 13.2% | 2.5% | 0.94 | -3.4% | 370 | 1.66 | 2.0% | 52.5 | 4/4 | 1.00 | 0.48 | 0.46 | 4 | 6.7% | 0.46 | 0.62 | 12.2% | 11.1% | 8.7% | 12.0%/9.1% | 7.4 (interpolated) | pass | 0.168 (unverified) | -0.76 |
| 23 | `cfg_da4b` | timeframe=15min, anchor=pivot13, level=0.66, trigger=close, trend=vwap, stop=atr1.0, target=r2 | 61/1/72 | 134 | 15.3% | 2.9% | 1.09 | -1.8% | 309 | 1.79 | 1.1% | 60.4 | 4/4 | 1.00 | 0.82 | 0.27 | 5 | 10.0% | 0.32 | 0.57 | 13.8% | 12.6% | 7.8% | 13.5%/11.5% | 7.3 (interpolated) | pass | 0.257 (unverified) | -0.47 |
| 24 | `cfg_bc6a` | timeframe=15min, anchor=pivot13, level=0.618, trigger=close, trend=vwap, stop=atr1.5, target=ext2.0 | 22/30/67 | 119 | 16.0% | 3.0% | 0.87 | -7.7% | 680 | 1.58 | 3.4% | 53.5 | 4/4 | 1.00 | 0.69 | 0.18 | 3 | 5.7% | 0.61 | 0.67 | 14.8% | 13.8% | 6.2% | 14.5%/11.1% | 8.4 (interpolated) | pass | 0.130 (unverified) | -0.21 |
| 25 | `cfg_90ef` | timeframe=15min, anchor=pivot13, level=0.618, trigger=close, trend=vwap, stop=atr1.0, target=ext1.272 | 42/11/62 | 115 | 11.7% | 2.2% | 1.00 | -4.0% | 580 | 1.70 | 1.6% | 52.0 | 4/4 | 1.00 | 0.66 | 0.33 | 4 | 6.8% | 0.42 | 0.56 | 10.5% | 9.5% | 7.5% | 10.6%/8.2% | 6.7 (interpolated) | pass | 0.214 (unverified) | -0.51 |
| 26 | `cfg_2b4e` | timeframe=15min, anchor=pivot13, level=0.6, trigger=close, trend=vwap, stop=atr2.0, target=ext1.618 | 40/29/47 | 116 | 17.6% | 3.3% | 0.94 | -5.5% | 506 | 1.65 | 3.1% | 51.9 | 4/4 | 0.75 | 0.54 | 0.41 | 4 | 8.2% | 0.53 | 0.55 | 16.6% | 15.3% | 5.0% | 16.3%/13.2% | 9.4 (interpolated) | pass | 0.183 (unverified) | -0.35 |
| 27 | `cfg_4cc4` | timeframe=15min, anchor=pivot13, level=0.618, trigger=close, trend=vwap, stop=atr1.0, target=r2 | 56/2/61 | 119 | 11.3% | 2.2% | 1.00 | -2.1% | 309 | 1.69 | 1.0% | 53.8 | 4/4 | 1.00 | 0.77 | 0.24 | 4 | 6.6% | 0.41 | 0.54 | 10.0% | 9.0% | 9.2% | 10.4%/8.7% | 6.4 (interpolated) | pass | 0.204 (unverified) | -0.55 |
| 28 | `cfg_9df7` | timeframe=15min, anchor=pivot10, level=0.64, trigger=close, trend=vwap, stop=atr1.0, target=ext1.618 | 42/15/103 | 160 | 17.2% | 3.2% | 0.89 | -4.6% | 483 | 1.61 | 2.2% | 72.2 | 4/4 | 1.00 | 0.67 | 0.22 | 4 | 9.6% | 0.44 | 0.71 | 15.4% | 13.8% | 2.8% | 15.4%/12.2% | 6.9 (interpolated) | pass | 0.110 (unverified) | -0.16 |
| 29 | `cfg_10f0` | timeframe=15min, anchor=pivot5, level=0.618, trigger=close, trend=vwap, stop=atr1.0, target=ext2.0 | 40/35/138 | 213 | 20.9% | 3.9% | 0.83 | -3.4% | 203 | 1.52 | 3.3% | 96.3 | 4/4 | 0.75 | 0.64 | 0.19 | 5 | 15.2% | 0.26 | 0.79 | 18.6% | 16.6% | 12.0% | 18.9%/14.0% | 6.3 (interpolated) | pass | 0.070 (unverified) | -1.61 |
| 30 | `cfg_0bf7` | timeframe=15min, anchor=pivot5, level=0.6, trigger=close, trend=ema200, stop=atr2.0, target=ext2.0 | 42/103/82 | 227 | 22.3% | 4.1% | 0.91 | -4.7% | 397 | 1.39 | 5.5% | 102.2 | 4/4 | 0.50 | 0.15 | 0.77 | 4 | 9.6% | 0.56 | 0.58 | 19.5% | 16.6% | 27.3% | 19.1%/14.5% | 6.1 (interpolated) | pass | 0.171 (unverified) | -1.39 |
| 31 | `cfg_d5c3` | timeframe=15min, anchor=pivot5, level=0.6, trigger=close, trend=vwap, stop=atr2.0, target=ext2.0 | 54/65/93 | 212 | 26.1% | 4.7% | 0.86 | -6.4% | 269 | 1.44 | 5.2% | 95.6 | 4/4 | 0.75 | 0.40 | 0.46 | 5 | 13.1% | 0.49 | 0.69 | 23.7% | 22.1% | 12.3% | 24.0%/16.7% | 7.3 (interpolated) | pass | 0.110 (unverified) | -0.69 |
| 32 | `cfg_6a95` | timeframe=15min, anchor=pivot13, level=0.6, trigger=close, trend=none, stop=atr1.0, target=ext1.618 | 28/34/129 | 191 | 16.1% | 3.0% | 0.82 | -6.9% | 739 | 1.48 | 3.4% | 85.9 | 4/4 | 0.75 | 0.43 | 0.40 | 4 | 4.7% | 0.71 | 0.64 | 14.2% | 12.6% | 5.0% | 14.5%/10.7% | 5.7 (interpolated) | pass | 0.100 (unverified) | -0.65 |
| 33 | `cfg_88c3` | timeframe=15min, anchor=pivot13, level=0.66, trigger=close, trend=vwap, stop=atr1.5, target=ext1.272 | 57/11/63 | 131 | 17.5% | 3.3% | 1.01 | -2.9% | 350 | 1.69 | 2.1% | 59.0 | 4/4 | 1.00 | 0.68 | 0.33 | 5 | 8.3% | 0.53 | 0.54 | 16.2% | 15.1% | 7.2% | 16.0%/12.7% | 8.3 (interpolated) | pass | 0.227 (unverified) | -0.17 |
| 34 | `cfg_72c0` | timeframe=15min, anchor=pivot10, level=0.6, trigger=close, trend=vwap, stop=atr1.0, target=ext1.618 | 38/18/103 | 159 | 13.6% | 2.6% | 0.76 | -4.3% | 480 | 1.49 | 2.2% | 72.2 | 4/4 | 1.00 | 0.77 | -0.01 | 4 | 5.7% | 0.58 | 0.80 | 12.1% | 10.5% | 7.1% | 12.4%/9.0% | 5.8 (interpolated) | pass | 0.059 (unverified) | 0.05 |
| 35 | `cfg_2ca8` | timeframe=15min, anchor=pivot13, level=0.66, trigger=close, trend=vwap, stop=atr1.5, target=ext1.618 | 41/17/75 | 133 | 18.9% | 3.5% | 0.90 | -2.6% | 313 | 1.61 | 2.8% | 60.1 | 4/4 | 1.00 | 0.66 | 0.24 | 5 | 12.4% | 0.31 | 0.70 | 17.7% | 16.3% | 2.3% | 16.7%/12.7% | 8.7 (interpolated) | pass | 0.126 (unverified) | -0.09 |
| 36 | `cfg_4fa9` | timeframe=15min, anchor=pivot7, level=0.6, trigger=close, trend=vwap, stop=atr1.5, target=ext1.618 | 55/29/95 | 179 | 19.6% | 3.6% | 0.81 | -5.3% | 435 | 1.49 | 3.2% | 81.1 | 4/4 | 1.00 | 0.87 | -0.06 | 5 | 8.6% | 0.54 | 0.80 | 17.4% | 15.7% | 6.1% | 18.2%/12.1% | 6.9 (interpolated) | pass | 0.090 (unverified) | -0.46 |
| 37 | `cfg_1d1b` | timeframe=15min, anchor=pivot5, level=0.6, trigger=close, trend=ema200, stop=leg0.25, target=ext2.0 | 44/99/85 | 228 | 29.3% | 5.3% | 1.16 | -4.1% | 355 | 1.52 | 5.5% | 102.6 | 4/4 | 1.00 | 0.34 | 0.82 | 5 | 15.1% | 0.48 | 0.45 | 26.7% | 24.7% | 25.9% | 26.4%/21.4% | 7.7 (interpolated) | pass | 0.346 (unverified) | -1.22 |
| 38 | `cfg_3958` | timeframe=15min, anchor=pivot10, level=0.64, trigger=close, trend=vwap, stop=leg0.25, target=ext1.618 | 57/29/74 | 160 | 21.6% | 4.0% | 0.89 | -4.5% | 472 | 1.55 | 3.7% | 72.8 | 4/4 | 1.00 | 0.59 | 0.31 | 4 | 9.9% | 0.54 | 0.61 | 19.8% | 18.4% | 7.4% | 19.4%/14.6% | 8.3 (interpolated) | pass | 0.141 (unverified) | -0.08 |
| 39 | `cfg_cbf1` | timeframe=15min, anchor=pivot5, level=0.6, trigger=close, trend=vwap, stop=atr1.5, target=ext1.618 | 68/39/103 | 210 | 22.0% | 4.1% | 0.89 | -4.8% | 237 | 1.47 | 3.5% | 95.2 | 4/4 | 0.75 | 0.53 | 0.36 | 4 | 13.4% | 0.35 | 0.68 | 20.4% | 17.9% | 13.7% | 20.7%/15.5% | 6.6 (interpolated) | pass | 0.130 (unverified) | -0.84 |
| 40 | `cfg_50c3` | timeframe=15min, anchor=pivot13, level=0.75, trigger=close, trend=vwap, stop=atr2.0, target=ext1.618 | 50/30/81 | 161 | 19.8% | 3.7% | 0.81 | -4.9% | 489 | 1.44 | 4.1% | 73.2 | 3/3 | 1.00 | 0.43 | 0.38 | 5 | 7.9% | 0.58 | 0.73 | 18.1% | 16.9% | 0.3% | 18.0%/14.1% | 7.7 (interpolated) | pass | 0.095 (unverified) | 0.55 |
| 41 | `cfg_0f6c` | timeframe=15min, anchor=pivot5, level=0.6, trigger=close, trend=vwap, stop=leg0.25, target=ext1.618 | 75/52/82 | 209 | 25.5% | 4.6% | 0.94 | -6.8% | 269 | 1.50 | 4.3% | 94.6 | 4/4 | 0.75 | 0.53 | 0.41 | 4 | 13.8% | 0.44 | 0.61 | 23.2% | 20.9% | 13.5% | 23.1%/17.3% | 7.2 (interpolated) | pass | 0.170 (unverified) | -0.84 |
| 42 | `cfg_8dc7` | timeframe=15min, anchor=pivot5, level=0.6, trigger=close, trend=ema200, stop=atr1.0, target=ext2.0 | 29/62/139 | 230 | 17.3% | 3.2% | 0.88 | -3.7% | 366 | 1.40 | 3.9% | 103.8 | 4/4 | 0.50 | 0.10 | 0.77 | 4 | 8.1% | 0.49 | 0.67 | 15.0% | 12.9% | 25.3% | 16.0%/11.9% | 5.1 (interpolated) | pass | 0.127 (unverified) | -1.03 |
| 43 | `cfg_81b3` | timeframe=15min, anchor=pivot10, level=0.618, trigger=close, trend=vwap, stop=atr1.5, target=ext2.0 | 31/35/89 | 155 | 23.1% | 4.3% | 0.89 | -3.9% | 312 | 1.62 | 3.9% | 70.2 | 4/4 | 1.00 | 0.78 | 0.11 | 4 | 12.3% | 0.42 | 0.71 | 21.6% | 19.8% | 5.2% | 20.4%/16.2% | 8.9 (interpolated) | pass | 0.097 (unverified) | 0.06 |
| 44 | `cfg_52ec` | timeframe=15min, anchor=pivot10, level=0.6, trigger=close, trend=vwap, stop=atr1.5, target=ext1.272 | 61/19/74 | 154 | 13.2% | 2.5% | 0.83 | -3.5% | 455 | 1.48 | 2.3% | 70.0 | 4/4 | 1.00 | 0.70 | 0.13 | 5 | 3.7% | 0.72 | 0.67 | 11.8% | 10.4% | 5.4% | 11.6%/8.4% | 5.7 (interpolated) | pass | 0.108 (unverified) | -0.08 |
| 45 | `cfg_7ec2` | timeframe=15min, anchor=pivot5, level=0.618, trigger=close, trend=ema200, stop=leg0.25, target=ext2.0 | 39/97/95 | 231 | 19.5% | 3.6% | 0.84 | -5.7% | 453 | 1.36 | 5.5% | 104.0 | 4/4 | 0.75 | 0.45 | 0.39 | 3 | 7.4% | 0.61 | 0.63 | 17.2% | 15.2% | 17.1% | 17.2%/13.9% | 5.6 (interpolated) | pass | 0.135 (unverified) | -1.38 |
| 46 | `cfg_a227` | timeframe=15min, anchor=pivot13, level=0.618, trigger=close, trend=vwap, stop=atr2.0, target=ext2.0 | 25/42/52 | 119 | 15.9% | 3.0% | 0.81 | -8.4% | 771 | 1.51 | 3.9% | 53.8 | 4/4 | 1.00 | 0.60 | 0.21 | 3 | 5.0% | 0.65 | 0.67 | 14.8% | 13.6% | 6.5% | 14.9%/11.6% | 8.4 (interpolated) | pass | 0.117 (unverified) | 0.04 |
| 47 | `cfg_0d04` | timeframe=15min, anchor=pivot10, level=0.6, trigger=close, trend=none, stop=atr1.5, target=ext1.618 | 51/50/125 | 226 | 21.6% | 4.0% | 0.81 | -7.1% | 775 | 1.43 | 4.0% | 102.1 | 4/4 | 1.00 | 0.68 | 0.13 | 3 | 5.8% | 0.73 | 0.69 | 19.3% | 16.7% | 5.7% | 19.7%/15.3% | 6.2 (interpolated) | pass | 0.096 (unverified) | -0.27 |
| 48 | `cfg_31bb` | timeframe=15min, anchor=pivot5, level=0.6, trigger=close, trend=ema200, stop=atr1.5, target=ext2.0 | 38/84/106 | 228 | 21.4% | 4.0% | 0.93 | -4.1% | 449 | 1.41 | 4.9% | 102.9 | 4/4 | 1.00 | 0.16 | 0.78 | 4 | 9.8% | 0.49 | 0.61 | 18.6% | 16.3% | 28.8% | 19.2%/14.8% | 6.0 (interpolated) | pass | 0.176 (unverified) | -1.41 |
| 49 | `cfg_ea4b` | timeframe=15min, anchor=pivot13, level=0.7, trigger=close, trend=vwap, stop=atr1.0, target=ext1.272 | 49/7/88 | 144 | 13.1% | 2.5% | 0.87 | -3.8% | 319 | 1.57 | 1.7% | 65.1 | 4/4 | 1.00 | 0.76 | 0.11 | 5 | 6.0% | 0.54 | 0.68 | 11.7% | 10.3% | 0.8% | 11.9%/9.1% | 6.0 (interpolated) | pass | 0.117 (unverified) | 0.33 |
| 50 | `cfg_81f5` | timeframe=15min, anchor=pivot10, level=0.618, trigger=close, trend=none, stop=atr1.5, target=ext1.618 | 53/50/125 | 228 | 25.0% | 4.6% | 0.90 | -9.0% | 775 | 1.47 | 4.3% | 103.8 | 4/4 | 1.00 | 0.82 | 0.07 | 3 | 8.4% | 0.66 | 0.62 | 22.8% | 20.6% | 0.2% | 22.3%/16.4% | 6.7 (interpolated) | pass | 0.137 (unverified) | 0.04 |
| 51 | `cfg_0f9e` | timeframe=15min, anchor=pivot13, level=0.618, trigger=close, trend=ema200, stop=atr1.5, target=ext1.618 | 21/31/58 | 110 | 16.0% | 3.0% | 0.85 | -7.9% | 533 | 1.68 | 2.7% | 49.9 | 4/4 | 1.00 | 0.60 | 0.25 | 3 | 6.7% | 0.56 | 0.75 | 15.2% | 14.4% | 7.2% | 15.0%/11.0% | 9.1 (interpolated) | pass | 0.105 (unverified) | 0.17 |
| 52 | `cfg_ba94` | timeframe=15min, anchor=pivot10, level=0.618, trigger=close, trend=vwap, stop=atr1.5, target=ext1.272 | 64/15/71 | 150 | 13.3% | 2.5% | 0.85 | -2.7% | 455 | 1.49 | 2.1% | 68.2 | 4/4 | 1.00 | 0.82 | 0.03 | 5 | 5.3% | 0.61 | 0.64 | 11.9% | 10.4% | 7.0% | 11.9%/9.1% | 6.0 (interpolated) | pass | 0.120 (unverified) | -0.12 |
| 53 | `cfg_c006` | timeframe=15min, anchor=pivot7, level=0.618, trigger=close, trend=vwap, stop=atr1.5, target=ext1.618 | 55/31/97 | 183 | 20.7% | 3.8% | 0.84 | -5.6% | 269 | 1.52 | 3.1% | 82.9 | 4/4 | 1.00 | 0.75 | 0.09 | 5 | 12.1% | 0.42 | 0.77 | 18.6% | 16.8% | 7.2% | 18.4%/12.3% | 7.0 (interpolated) | pass | 0.102 (unverified) | -0.38 |
| 54 | `cfg_d8c6` | timeframe=15min, anchor=pivot10, level=0.618, trigger=close, trend=vwap, stop=leg0.25, target=ext2.0 | 35/44/76 | 155 | 21.3% | 3.9% | 0.78 | -5.9% | 312 | 1.50 | 4.8% | 70.3 | 4/4 | 1.00 | 0.60 | 0.18 | 4 | 15.0% | 0.30 | 0.71 | 19.7% | 18.4% | 14.7% | 19.7%/15.2% | 8.5 (interpolated) | pass | 0.075 (unverified) | -0.23 |
| 55 | `cfg_7751` | timeframe=15min, anchor=pivot13, level=0.6, trigger=close, trend=none, stop=atr1.5, target=ext1.618 | 37/43/111 | 191 | 18.2% | 3.4% | 0.80 | -9.3% | 782 | 1.43 | 4.2% | 85.5 | 4/4 | 1.00 | 0.62 | 0.19 | 3 | 4.1% | 0.78 | 0.63 | 16.1% | 14.5% | 7.2% | 16.4%/12.3% | 6.0 (interpolated) | pass | 0.099 (unverified) | -0.44 |
| 56 | `cfg_6d79` | timeframe=15min, anchor=pivot5, level=0.618, trigger=close, trend=ema200, stop=leg0.25, target=ext1.618 | 52/86/91 | 229 | 16.8% | 3.2% | 0.79 | -6.9% | 438 | 1.34 | 4.9% | 103.5 | 4/4 | 1.00 | 0.37 | 0.41 | 3 | 6.7% | 0.59 | 0.71 | 14.7% | 12.2% | 11.3% | 15.1%/10.7% | 5.0 (interpolated) | pass | 0.100 (unverified) | -1.29 |
| 57 | `cfg_cadd` | timeframe=15min, anchor=pivot5, level=0.618, trigger=close, trend=vwap, stop=leg0.25, target=ext2.0 | 52/62/97 | 211 | 23.3% | 4.3% | 0.78 | -6.7% | 341 | 1.42 | 5.1% | 95.5 | 4/4 | 0.75 | 0.56 | 0.22 | 5 | 12.3% | 0.45 | 0.74 | 20.3% | 18.2% | 16.0% | 21.2%/15.5% | 6.7 (interpolated) | pass | 0.081 (unverified) | -1.30 |
| 58 | `cfg_2749` | timeframe=15min, anchor=pivot5, level=0.6, trigger=close, trend=ema200, stop=leg0.25, target=ext1.618 | 56/89/81 | 226 | 24.8% | 4.5% | 1.07 | -5.5% | 438 | 1.49 | 4.9% | 101.7 | 4/4 | 1.00 | 0.30 | 0.77 | 4 | 12.6% | 0.48 | 0.52 | 22.1% | 19.6% | 17.9% | 21.8%/17.4% | 6.7 (interpolated) | pass | 0.260 (unverified) | -1.15 |
| 59 | `cfg_4fbd` | timeframe=15min, anchor=pivot7, level=0.6, trigger=close, trend=vwap, stop=atr1.0, target=ext1.618 | 47/20/112 | 179 | 16.1% | 3.0% | 0.77 | -7.0% | 481 | 1.51 | 2.5% | 81.0 | 4/4 | 1.00 | 0.73 | 0.05 | 4 | 4.7% | 0.68 | 0.89 | 14.1% | 12.1% | 8.8% | 14.3%/9.9% | 5.9 (interpolated) | pass | 0.065 (unverified) | -0.63 |
| 60 | `cfg_c35a` | timeframe=15min, anchor=pivot10, level=0.618, trigger=close, trend=none, stop=leg0.25, target=ext1.618 | 56/63/108 | 227 | 22.6% | 4.2% | 0.76 | -13.1% | 781 | 1.38 | 5.4% | 102.9 | 4/4 | 1.00 | 0.69 | 0.07 | 3 | 5.3% | 0.77 | 0.67 | 20.4% | 18.0% | 14.4% | 20.4%/14.8% | 6.3 (interpolated) | pass | 0.090 (unverified) | -0.11 |
| 61 | `cfg_5a42` | timeframe=15min, anchor=pivot10, level=0.6, trigger=close, trend=none, stop=leg0.25, target=ext1.618 | 54/67/106 | 227 | 26.7% | 4.9% | 0.89 | -9.9% | 773 | 1.49 | 5.2% | 103.0 | 4/4 | 1.00 | 0.49 | 0.40 | 3 | 8.5% | 0.68 | 0.57 | 24.0% | 22.2% | 19.2% | 23.4%/19.4% | 7.3 (interpolated) | pass | 0.149 (unverified) | -0.16 |
| 62 | `cfg_5ea4` | timeframe=15min, anchor=pivot10, level=0.64, trigger=close, trend=none, stop=atr1.5, target=ext1.618 | 54/50/133 | 237 | 23.1% | 4.3% | 0.84 | -7.2% | 800 | 1.42 | 4.2% | 107.9 | 4/4 | 1.00 | 0.64 | 0.20 | 3 | 7.2% | 0.69 | 0.68 | 21.5% | 18.6% | -4.0% | 21.1%/15.7% | 6.3 (interpolated) | pass | 0.110 (unverified) | 0.21 |
| 63 | `cfg_efd8` | timeframe=15min, anchor=pivot3, level=0.5, trigger=close, trend=ema200, stop=leg0.25, target=ext2.0 | 25/136/101 | 262 | 18.4% | 3.4% | 0.78 | -6.8% | 228 | 1.34 | 6.8% | 118.2 | 2/2 | 1.00 | 0.53 | 0.24 | 4 | 10.7% | 0.41 | 0.77 | 15.3% | 13.0% | 15.2% | 16.0%/11.9% | 4.9 (interpolated) | pass | 0.089 (unverified) | -0.28 |
| 64 | `cfg_52d6` | timeframe=15min, anchor=pivot13, level=0.618, trigger=close, trend=ema200, stop=atr1.5, target=ext1.272 | 32/25/51 | 108 | 14.3% | 2.7% | 0.84 | -7.6% | 568 | 1.67 | 2.3% | 48.9 | 4/4 | 1.00 | 0.46 | 0.38 | 3 | 5.4% | 0.59 | 0.74 | 13.0% | 12.0% | 4.5% | 12.9%/9.1% | 8.0 (interpolated) | pass | 0.112 (unverified) | 0.00 |
| 65 | `cfg_4d27` | timeframe=15min, anchor=pivot10, level=0.6, trigger=close, trend=vwap, stop=leg0.25, target=ext2.0 | 31/50/78 | 159 | 21.0% | 3.9% | 0.76 | -5.3% | 344 | 1.48 | 4.9% | 72.1 | 4/4 | 1.00 | 0.52 | 0.25 | 4 | 14.4% | 0.30 | 0.75 | 19.3% | 17.8% | 14.2% | 19.1%/14.9% | 8.2 (interpolated) | pass | 0.070 (unverified) | -0.25 |
| 66 | `cfg_2385` | timeframe=15min, anchor=pivot5, level=0.6, trigger=close, trend=vwap, stop=atr2.0, target=ext1.618 | 73/50/87 | 210 | 19.7% | 3.7% | 0.76 | -6.3% | 322 | 1.37 | 4.2% | 94.7 | 4/4 | 0.75 | 0.43 | 0.33 | 4 | 8.8% | 0.53 | 0.76 | 17.3% | 14.9% | 10.7% | 16.8%/12.0% | 5.9 (interpolated) | pass | 0.081 (unverified) | -0.69 |
| 67 | `cfg_d604` | timeframe=15min, anchor=pivot10, level=0.64, trigger=close, trend=none, stop=leg0.25, target=ext1.618 | 56/64/116 | 236 | 21.9% | 4.0% | 0.76 | -10.3% | 775 | 1.36 | 5.4% | 106.7 | 4/4 | 1.00 | 0.48 | 0.27 | 3 | 6.5% | 0.71 | 0.71 | 19.4% | 17.4% | 11.3% | 19.6%/15.4% | 6.0 (interpolated) | pass | 0.086 (unverified) | 0.10 |
| 68 | `cfg_d997` | timeframe=15min, anchor=pivot13, level=0.7, trigger=close, trend=vwap, stop=atr1.0, target=r2 | 59/2/86 | 147 | 11.1% | 2.1% | 0.81 | -2.6% | 405 | 1.51 | 1.1% | 66.1 | 4/4 | 1.00 | 0.78 | 0.03 | 4 | 5.2% | 0.50 | 0.76 | 9.9% | 8.7% | -1.0% | 10.4%/7.4% | 5.3 (interpolated) | pass | 0.084 (unverified) | 0.04 |
| 69 | `cfg_5416` | timeframe=15min, anchor=pivot3, level=0.5, trigger=close, trend=ema200, stop=atr1.5, target=ext2.0 | 23/126/114 | 263 | 18.6% | 3.5% | 0.80 | -6.9% | 236 | 1.36 | 6.3% | 118.6 | 2/2 | 1.00 | 0.51 | 0.29 | 4 | 11.0% | 0.37 | 0.74 | 16.4% | 13.7% | 11.7% | 17.3%/12.7% | 4.9 (interpolated) | pass | 0.097 (unverified) | -0.08 |
| 70 | `cfg_c3de` | timeframe=15min, anchor=pivot13, level=0.6, trigger=close, trend=ema200, stop=atr1.5, target=ext1.618 | 21/30/59 | 110 | 12.7% | 2.4% | 0.75 | -7.4% | 530 | 1.55 | 2.6% | 49.6 | 4/4 | 1.00 | 0.66 | 0.09 | 4 | 5.6% | 0.56 | 0.75 | 11.2% | 10.2% | 4.7% | 11.6%/7.0% | 7.2 (interpolated) | pass | 0.079 (unverified) | -0.13 |
| 71 | `cfg_939c` | timeframe=15min, anchor=pivot10, level=0.6, trigger=close, trend=vwap, stop=leg0.25, target=ext1.272 | 69/22/63 | 154 | 14.2% | 2.7% | 0.77 | -6.3% | 889 | 1.45 | 2.9% | 70.2 | 4/4 | 1.00 | 0.52 | 0.25 | 4 | 4.8% | 0.66 | 0.62 | 12.7% | 11.4% | 7.8% | 12.8%/9.3% | 6.0 (interpolated) | pass | 0.105 (unverified) | -0.07 |
| 72 | `cfg_8c6d` | timeframe=15min, anchor=pivot13, level=0.64, trigger=close, trend=vwap, stop=atr1.0, target=r2 | 58/1/70 | 129 | 9.9% | 1.9% | 0.86 | -2.1% | 309 | 1.54 | 1.0% | 58.2 | 4/4 | 1.00 | 0.84 | 0.02 | 4 | 5.8% | 0.41 | 0.64 | 8.8% | 7.7% | 7.8% | 9.0%/7.0% | 5.5 (interpolated) | pass | 0.119 (unverified) | -0.52 |
| 73 | `cfg_eead` | timeframe=15min, anchor=pivot16, level=0.66, trigger=close, trend=vwap, stop=atr1.0, target=r2 | 52/3/72 | 127 | 10.8% | 2.1% | 0.84 | -3.4% | 313 | 1.60 | 1.0% | 57.2 | 4/4 | 1.00 | 0.74 | 0.09 | 4 | 3.8% | 0.63 | 0.80 | 9.5% | 8.4% | 5.2% | 9.6%/7.5% | 5.7 (interpolated) | pass | 0.086 (unverified) | -0.68 |
| 74 | `cfg_a1c5` | timeframe=15min, anchor=pivot5, level=0.6, trigger=close, trend=ema200, stop=atr1.0, target=ext1.618 | 39/54/135 | 228 | 14.5% | 2.8% | 0.77 | -4.4% | 449 | 1.35 | 3.5% | 102.7 | 4/4 | 0.50 | 0.10 | 0.67 | 4 | 5.7% | 0.58 | 0.81 | 12.3% | 10.5% | 23.9% | 13.5%/9.6% | 4.5 (interpolated) | pass | 0.077 (unverified) | -0.88 |
| 75 | `cfg_0a27` | timeframe=15min, anchor=pivot5, level=0.618, trigger=close, trend=vwap, stop=origin, target=swing | 108/30/54 | 192 | 12.5% | 2.4% | 0.77 | -4.4% | 335 | 1.38 | 2.6% | 87.2 | 4/4 | 0.75 | 0.70 | 0.07 | 3 | 4.1% | 0.64 | 0.70 | 10.9% | 9.1% | 6.8% | 11.3%/7.8% | 4.6 (interpolated) | pass | 0.096 (unverified) | -1.46 |
| 76 | `cfg_578e` | timeframe=15min, anchor=pivot5, level=0.64, trigger=close, trend=vwap, stop=origin, target=swing | 112/29/57 | 198 | 12.6% | 2.4% | 0.75 | -4.4% | 331 | 1.37 | 2.7% | 89.4 | 4/4 | 0.75 | 0.44 | 0.31 | 3 | 2.5% | 0.78 | 0.76 | 10.8% | 9.1% | 6.7% | 11.2%/8.5% | 4.5 (interpolated) | pass | 0.097 (unverified) | -1.54 |
| 77 | `cfg_e0fb` | timeframe=15min, anchor=pivot10, level=0.618, trigger=close, trend=vwap, stop=leg0.25, target=ext1.272 | 73/17/60 | 150 | 13.8% | 2.6% | 0.77 | -7.2% | 957 | 1.46 | 2.7% | 68.3 | 4/4 | 1.00 | 0.64 | 0.13 | 4 | 4.3% | 0.69 | 0.61 | 12.5% | 10.8% | 7.6% | 12.6%/9.6% | 6.1 (interpolated) | pass | 0.104 (unverified) | -0.21 |
| 78 | `cfg_2583` | timeframe=15min, anchor=pivot16, level=0.7, trigger=close, trend=vwap, stop=atr1.0, target=r2 | 55/5/72 | 132 | 10.7% | 2.1% | 0.81 | -3.4% | 317 | 1.58 | 1.1% | 59.2 | 4/4 | 1.00 | 0.59 | 0.22 | 3 | 3.5% | 0.65 | 0.81 | 9.5% | 8.3% | 1.0% | 9.7%/6.9% | 5.6 (interpolated) | pass | 0.081 (unverified) | -0.49 |
| 79 | `cfg_15c8` | timeframe=15min, anchor=pivot16, level=0.618, trigger=close, trend=vwap, stop=atr1.0, target=r2 | 46/2/58 | 106 | 8.6% | 1.7% | 0.79 | -3.3% | 350 | 1.57 | 0.8% | 47.9 | 4/4 | 1.00 | 0.67 | 0.12 | 4 | 4.8% | 0.43 | 0.78 | 7.6% | 6.7% | 8.1% | 7.7%/6.2% | 5.6 (interpolated) | pass | 0.084 (unverified) | -0.88 |
| 80 | `cfg_ec98` | timeframe=15min, anchor=pivot13, level=0.66, trigger=close, trend=vwap, stop=atr2.0, target=ext1.272 | 61/17/53 | 131 | 14.2% | 2.7% | 0.77 | -3.5% | 429 | 1.47 | 2.6% | 59.4 | 4/4 | 1.00 | 0.45 | 0.32 | 4 | 6.3% | 0.56 | 0.67 | 12.8% | 11.4% | 5.3% | 12.4%/8.4% | 7.0 (interpolated) | pass | 0.105 (unverified) | -0.04 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 6.9% / 1.99 / 31 | 0.1% / 0.11 / 21 | 1.3% / 0.32 / 19 | 5.2% / 1.54 / 28 | 5.8% / 1.81 / 19 |
| 2 | 6.2% / 1.78 / 41 | -0.2% / -0.11 / 23 | 4.8% / 0.75 / 27 | 2.0% / 0.66 / 27 | 7.8% / 1.68 / 37 |
| 3 | 7.3% / 2.07 / 31 | 0.7% / 0.47 / 21 | 0.5% / 0.13 / 19 | 3.6% / 1.04 / 28 | 6.7% / 2.00 / 19 |
| 4 | 6.3% / 1.84 / 41 | -0.1% / -0.08 / 23 | 4.5% / 0.73 / 27 | 2.3% / 0.83 / 27 | 8.5% / 1.93 / 37 |
| 5 | 5.7% / 1.69 / 29 | 1.5% / 0.98 / 19 | -1.6% / -0.37 / 20 | 3.5% / 1.11 / 28 | 7.7% / 2.08 / 21 |
| 6 | 6.1% / 1.71 / 44 | -0.3% / -0.27 / 21 | 3.9% / 0.59 / 27 | 1.5% / 0.48 / 31 | 9.1% / 1.85 / 37 |
| 7 | 6.0% / 1.76 / 44 | -0.4% / -0.31 / 21 | 5.0% / 0.78 / 27 | 1.3% / 0.46 / 31 | 10.4% / 2.19 / 37 |
| 8 | 8.5% / 2.29 / 52 | 3.3% / 1.37 / 39 | 3.3% / 0.42 / 43 | 6.6% / 1.41 / 40 | 4.4% / 0.86 / 38 |
| 9 | 6.2% / 1.58 / 49 | -1.9% / -1.14 / 31 | -2.9% / -0.53 / 35 | 9.9% / 1.75 / 47 | 15.3% / 2.56 / 34 |
| 10 | 6.8% / 2.12 / 31 | 0.2% / 0.16 / 21 | -0.8% / -0.29 / 19 | 5.5% / 1.79 / 28 | 2.9% / 1.03 / 19 |
| 11 | 7.0% / 2.16 / 52 | 3.4% / 1.55 / 39 | 4.4% / 0.57 / 44 | 7.0% / 1.62 / 40 | 3.7% / 0.88 / 38 |
| 12 | 4.0% / 1.43 / 32 | 0.8% / 0.72 / 21 | 0.9% / 0.24 / 25 | 2.9% / 1.30 / 30 | 7.2% / 2.11 / 23 |
| 13 | 4.1% / 1.22 / 49 | -1.2% / -0.80 / 31 | -2.2% / -0.56 / 35 | 10.8% / 1.99 / 47 | 10.5% / 1.91 / 34 |
| 14 | 6.3% / 1.96 / 34 | 0.6% / 0.45 / 22 | -1.7% / -0.59 / 22 | 4.6% / 1.54 / 29 | 2.5% / 0.91 / 21 |
| 15 | 0.7% / 0.21 / 42 | 1.0% / 0.63 / 23 | 5.0% / 0.75 / 27 | 4.5% / 1.41 / 29 | 9.3% / 1.92 / 38 |
| 16 | 3.0% / 0.79 / 41 | -0.3% / -0.23 / 23 | 3.5% / 0.54 / 27 | 4.6% / 1.42 / 27 | 9.7% / 2.17 / 37 |
| 17 | 9.8% / 2.19 / 41 | -1.3% / -0.88 / 23 | 5.8% / 0.72 / 27 | 2.7% / 0.75 / 27 | 4.4% / 0.90 / 37 |
| 18 | 8.9% / 2.05 / 52 | 3.7% / 1.46 / 38 | 1.2% / 0.17 / 43 | 11.4% / 2.11 / 40 | 3.4% / 0.63 / 38 |
| 19 | 5.8% / 1.84 / 32 | 1.5% / 1.04 / 22 | 2.2% / 0.43 / 25 | 4.6% / 1.48 / 30 | 2.1% / 0.70 / 24 |
| 20 | 1.5% / 0.48 / 38 | 0.7% / 0.51 / 24 | 10.8% / 1.86 / 32 | -0.9% / -0.24 / 34 | 8.5% / 1.85 / 31 |
| 21 | 1.1% / 0.43 / 38 | 0.2% / 0.21 / 24 | 6.9% / 1.48 / 32 | -1.6% / -0.66 / 34 | 8.6% / 2.16 / 31 |
| 22 | 6.1% / 1.94 / 29 | 1.4% / 0.94 / 19 | -3.4% / -1.48 / 20 | 4.0% / 1.38 / 28 | 4.7% / 1.44 / 21 |
| 23 | 2.1% / 1.24 / 32 | 0.3% / 0.26 / 23 | 4.8% / 1.08 / 25 | 3.8% / 1.73 / 30 | 3.5% / 1.37 / 24 |
| 24 | 9.7% / 2.25 / 31 | -0.9% / -0.56 / 22 | -1.5% / -0.35 / 19 | 5.1% / 1.46 / 28 | 3.1% / 0.90 / 19 |
| 25 | 4.8% / 1.71 / 31 | 0.1% / 0.09 / 19 | -1.9% / -0.87 / 19 | 3.8% / 1.66 / 28 | 4.6% / 1.78 / 18 |
| 26 | 6.2% / 1.78 / 29 | 2.2% / 1.44 / 19 | -2.6% / -0.54 / 20 | 2.3% / 0.70 / 27 | 8.7% / 2.24 / 21 |
| 27 | 3.1% / 1.77 / 31 | -0.5% / -0.51 / 22 | 2.3% / 0.73 / 19 | 4.4% / 2.04 / 28 | 1.6% / 0.76 / 19 |
| 28 | 5.8% / 1.81 / 44 | -0.3% / -0.31 / 21 | 1.6% / 0.31 / 27 | 2.2% / 0.90 / 31 | 7.0% / 1.62 / 37 |
| 29 | 3.7% / 1.30 / 52 | 1.3% / 0.69 / 40 | 5.1% / 0.65 / 45 | 4.9% / 1.16 / 39 | 4.4% / 1.07 / 37 |
| 30 | 9.1% / 2.24 / 56 | -0.6% / -0.22 / 39 | 0.3% / 0.08 / 45 | 11.6% / 2.15 / 46 | 0.8% / 0.17 / 41 |
| 31 | 7.8% / 2.02 / 52 | 2.5% / 0.99 / 39 | 0.6% / 0.11 / 43 | 11.5% / 2.12 / 40 | 1.8% / 0.35 / 38 |
| 32 | 4.0% / 1.11 / 51 | 0.3% / 0.20 / 30 | -1.7% / -0.40 / 36 | 2.1% / 0.71 / 44 | 10.9% / 2.03 / 30 |
| 33 | 3.5% / 1.17 / 32 | 0.4% / 0.37 / 21 | 1.5% / 0.32 / 25 | 2.7% / 1.07 / 30 | 8.5% / 2.35 / 23 |
| 34 | 2.7% / 0.98 / 42 | 0.4% / 0.27 / 23 | -0.2% / -0.02 / 27 | 2.7% / 1.09 / 29 | 7.5% / 1.74 / 38 |
| 35 | 5.8% / 1.68 / 32 | 1.2% / 0.77 / 22 | 2.7% / 0.45 / 25 | 3.9% / 1.17 / 30 | 4.1% / 1.18 / 24 |
| 36 | 1.1% / 0.51 / 37 | 2.3% / 1.11 / 32 | 1.5% / 0.24 / 40 | 10.1% / 2.00 / 33 | 3.5% / 0.87 / 37 |
| 37 | 12.1% / 2.74 / 56 | 1.2% / 0.49 / 40 | 1.2% / 0.28 / 45 | 12.4% / 2.29 / 46 | 0.3% / 0.08 / 41 |
| 38 | 4.1% / 1.01 / 44 | -0.4% / -0.30 / 21 | 2.1% / 0.33 / 27 | 3.8% / 1.16 / 31 | 10.6% / 2.21 / 37 |
| 39 | 7.6% / 2.22 / 51 | 1.6% / 0.86 / 39 | -0.2% / 0.00 / 42 | 6.2% / 1.27 / 40 | 5.2% / 1.10 / 38 |
| 40 | 2.9% / 0.86 / 38 | 1.3% / 0.76 / 25 | 11.0% / 1.48 / 32 | 0.0% / 0.02 / 34 | 3.6% / 0.77 / 32 |
| 41 | 8.1% / 2.07 / 51 | 2.0% / 0.98 / 38 | -2.1% / -0.25 / 42 | 10.3% / 1.96 / 40 | 5.4% / 1.05 / 38 |
| 42 | 8.5% / 2.42 / 57 | -1.0% / -0.48 / 41 | 1.5% / 0.37 / 45 | 6.9% / 1.57 / 46 | 0.7% / 0.19 / 41 |
| 43 | 9.7% / 2.22 / 41 | -1.2% / -0.86 / 23 | 4.7% / 0.61 / 27 | 3.0% / 0.88 / 27 | 5.4% / 1.17 / 37 |
| 44 | 0.3% / 0.13 / 42 | 0.8% / 0.61 / 20 | 1.0% / 0.25 / 27 | 1.6% / 0.67 / 29 | 9.2% / 2.20 / 36 |
| 45 | 7.8% / 1.91 / 55 | -1.2% / -0.53 / 42 | -0.5% / -0.09 / 44 | 11.2% / 2.13 / 48 | 1.4% / 0.28 / 42 |
| 46 | 10.4% / 2.35 / 31 | -0.1% / -0.05 / 22 | -2.1% / -0.44 / 19 | 3.7% / 0.99 / 28 | 3.6% / 0.99 / 19 |
| 47 | 2.4% / 0.73 / 53 | -0.8% / -0.42 / 34 | -0.3% / -0.01 / 46 | 4.4% / 0.98 / 44 | 15.0% / 2.39 / 49 |
| 48 | 10.5% / 2.66 / 56 | -1.3% / -0.57 / 40 | 1.8% / 0.42 / 45 | 7.7% / 1.56 / 46 | 1.5% / 0.31 / 41 |
| 49 | 2.4% / 0.92 / 37 | 0.4% / 0.34 / 23 | 2.6% / 0.63 / 26 | 0.5% / 0.26 / 30 | 6.7% / 1.88 / 28 |
| 50 | 6.3% / 1.67 / 54 | -2.6% / -1.72 / 33 | -2.7% / -0.34 / 45 | 7.5% / 1.57 / 43 | 15.3% / 2.32 / 53 |
| 51 | 2.8% / 1.14 / 26 | -0.5% / -0.37 / 16 | -0.5% / -0.08 / 23 | 8.8% / 1.82 / 24 | 4.7% / 1.33 / 21 |
| 52 | 2.7% / 1.06 / 41 | 0.1% / 0.14 / 20 | 0.6% / 0.18 / 27 | 1.6% / 0.71 / 27 | 7.7% / 2.00 / 35 |
| 53 | 2.9% / 1.17 / 38 | 0.9% / 0.50 / 32 | 1.3% / 0.21 / 40 | 6.7% / 1.48 / 32 | 7.7% / 1.55 / 41 |
| 54 | 6.2% / 1.32 / 41 | -1.8% / -1.08 / 23 | 4.7% / 0.58 / 27 | 5.4% / 1.44 / 27 | 5.5% / 1.17 / 37 |
| 55 | 6.1% / 1.44 / 51 | -0.2% / -0.12 / 30 | -1.8% / -0.30 / 36 | 0.1% / 0.06 / 44 | 13.6% / 2.39 / 30 |
| 56 | 7.4% / 1.92 / 54 | -2.3% / -1.16 / 42 | -1.2% / -0.27 / 43 | 9.5% / 1.82 / 48 | 2.9% / 0.63 / 42 |
| 57 | 4.4% / 1.20 / 52 | 0.6% / 0.28 / 39 | 2.2% / 0.28 / 44 | 9.8% / 1.86 / 39 | 4.6% / 0.87 / 37 |
| 58 | 10.9% / 2.74 / 55 | -0.8% / -0.39 / 40 | 0.4% / 0.11 / 44 | 10.9% / 2.00 / 46 | 1.9% / 0.42 / 41 |
| 59 | 1.7% / 0.88 / 37 | 1.6% / 0.92 / 32 | -2.6% / -0.42 / 40 | 10.9% / 2.21 / 33 | 4.1% / 1.06 / 37 |
| 60 | 6.1% / 1.39 / 53 | -2.4% / -1.55 / 33 | -5.6% / -0.63 / 45 | 7.7% / 1.54 / 43 | 16.4% / 2.50 / 53 |
| 61 | 3.3% / 0.82 / 53 | -0.1% / -0.04 / 34 | -1.7% / -0.17 / 46 | 6.9% / 1.44 / 45 | 16.8% / 2.54 / 49 |
| 62 | 6.3% / 1.70 / 56 | -3.1% / -2.10 / 34 | -2.2% / -0.27 / 47 | 6.5% / 1.40 / 45 | 14.8% / 2.18 / 55 |
| 63 | 5.7% / 1.85 / 52 | -1.4% / -0.57 / 53 | 3.8% / 0.65 / 59 | 7.0% / 1.56 / 49 | 2.4% / 0.44 / 49 |
| 64 | 2.0% / 0.81 / 26 | -0.2% / -0.18 / 15 | -1.7% / -0.37 / 23 | 8.5% / 2.03 / 24 | 5.3% / 1.57 / 20 |
| 65 | 3.5% / 0.78 / 42 | -0.1% / -0.02 / 23 | 6.0% / 0.73 / 27 | 5.8% / 1.55 / 29 | 4.3% / 0.89 / 38 |
| 66 | 7.0% / 1.95 / 51 | 1.1% / 0.52 / 39 | -2.3% / -0.28 / 42 | 9.9% / 1.90 / 40 | 3.0% / 0.62 / 38 |
| 67 | 7.8% / 1.83 / 55 | -3.0% / -2.03 / 34 | -4.6% / -0.54 / 47 | 6.7% / 1.41 / 45 | 14.5% / 2.15 / 55 |
| 68 | 0.3% / 0.17 / 37 | -0.3% / -0.30 / 25 | 5.6% / 1.24 / 26 | 2.6% / 1.23 / 30 | 2.6% / 1.02 / 29 |
| 69 | 6.8% / 1.98 / 52 | -1.9% / -0.89 / 54 | 2.9% / 0.52 / 59 | 5.8% / 1.36 / 49 | 4.0% / 0.77 / 49 |
| 70 | 3.4% / 1.19 / 29 | 0.5% / 0.38 / 16 | -0.6% / -0.10 / 26 | 2.2% / 0.84 / 21 | 6.7% / 1.91 / 18 |
| 71 | -1.7% / -0.50 / 42 | 1.3% / 1.02 / 20 | 2.0% / 0.42 / 27 | 3.2% / 1.27 / 29 | 8.9% / 2.03 / 36 |
| 72 | 2.7% / 1.51 / 34 | -0.3% / -0.25 / 23 | 1.3% / 0.41 / 22 | 3.9% / 1.79 / 29 | 1.9% / 0.93 / 21 |
| 73 | 1.7% / 1.01 / 34 | -1.3% / -1.35 / 22 | 6.8% / 1.47 / 25 | 2.5% / 1.26 / 29 | 0.8% / 0.48 / 17 |
| 74 | 8.4% / 2.46 / 56 | -2.2% / -1.27 / 41 | 1.0% / 0.25 / 44 | 6.3% / 1.38 / 46 | 0.7% / 0.21 / 41 |
| 75 | 1.7% / 0.77 / 47 | -1.9% / -1.36 / 37 | 8.0% / 1.64 / 41 | -0.4% / -0.12 / 34 | 4.7% / 1.46 / 33 |
| 76 | 1.4% / 0.62 / 48 | -0.8% / -0.60 / 39 | 9.8% / 1.78 / 46 | -2.6% / -1.08 / 33 | 4.7% / 1.43 / 32 |
| 77 | -0.2% / -0.04 / 41 | 0.6% / 0.51 / 20 | 0.8% / 0.18 / 27 | 3.1% / 1.25 / 27 | 9.0% / 2.31 / 35 |
| 78 | -0.5% / -0.30 / 36 | -0.5% / -0.56 / 23 | 7.0% / 1.50 / 24 | 4.0% / 1.82 / 29 | 0.6% / 0.32 / 20 |
| 79 | 2.4% / 1.39 / 28 | -1.4% / -1.65 / 19 | 3.6% / 1.03 / 22 | 2.4% / 1.24 / 24 | 1.4% / 0.86 / 13 |
| 80 | 4.1% / 1.32 / 32 | 1.0% / 0.79 / 21 | -0.2% / -0.01 / 25 | 1.3% / 0.47 / 30 | 7.4% / 1.93 / 23 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_dd5c` | 3 | 0.88 | 0.88/0.93 | 0.69/0.82 |
| 1 | `cfg_0a27` | 4 | 0.86 | 0.82/0.88 | 0.70/0.81 |
| 2 | `cfg_4518` | 7 | 0.83 | 0.76/0.91 | 0.52/0.73 |
| 3 | `cfg_0bf7` | 5 | 0.82 | 0.87/0.92 | 0.70/0.80 |
| 4 | `cfg_0d04` | 3 | 0.83 | 0.87/0.90 | 0.60/0.68 |
| 5 | `cfg_b51d` | 3 | 0.89 | 0.94/0.96 | 0.79/0.82 |
| 6 | `cfg_0f9e` | 5 | 0.85 | 0.81/0.84 | 0.63/0.71 |
| 7 | `cfg_4323` | 7 | 0.85 | 0.82/0.91 | 0.64/0.79 |
| 8 | `cfg_bbb5` | 3 | 0.89 | 0.95/0.96 | 0.74/0.79 |
| 9 | `cfg_1282` | 4 | 0.81 | 0.78/0.81 | 0.64/0.67 |
| 10 | `cfg_15c8` | 1 | n/a | n/a/n/a | n/a/n/a |
| 11 | `cfg_1d1b` | 6 | 0.84 | 0.86/0.90 | 0.67/0.75 |
| 12 | `cfg_efd8` | 3 | 0.90 | 0.93/0.94 | 0.86/0.87 |
| 13 | `cfg_cbf1` | 2 | 0.93 | 0.96/0.96 | 0.81/0.81 |
| 14 | `cfg_eead` | 2 | 0.90 | 0.89/0.89 | 0.42/0.42 |
| 15 | `cfg_d363` | 3 | 0.91 | 0.92/0.94 | 0.75/0.77 |
| 16 | `cfg_2ca8` | 1 | n/a | n/a/n/a | n/a/n/a |
| 17 | `cfg_2eb7` | 2 | 0.90 | 0.95/0.95 | 0.84/0.84 |
| 18 | `cfg_c3e1` | 4 | 0.87 | 0.92/0.94 | 0.72/0.82 |
| 19 | `cfg_3958` | 1 | n/a | n/a/n/a | n/a/n/a |
| 20 | `cfg_4353` | 2 | 0.96 | 0.97/0.97 | 0.82/0.82 |
| 21 | `cfg_7ec2` | 4 | 0.89 | 0.89/0.94 | 0.72/0.82 |
| 22 | `cfg_4cc4` | 2 | 0.97 | 0.97/0.97 | 0.88/0.88 |
| 23 | `cfg_d8c6` | 2 | 0.93 | 0.96/0.96 | 0.83/0.83 |
| 24 | `cfg_4fa9` | 2 | 0.87 | 0.92/0.92 | 0.87/0.87 |
| 25 | `cfg_4fbd` | 1 | n/a | n/a/n/a | n/a/n/a |
| 26 | `cfg_50c3` | 1 | n/a | n/a/n/a | n/a/n/a |
| 27 | `cfg_52ec` | 4 | 0.84 | 0.86/0.89 | 0.69/0.77 |
| 28 | `cfg_c35a` | 2 | 0.93 | 0.96/0.96 | 0.81/0.81 |
| 29 | `cfg_5ea4` | 2 | 0.88 | 0.92/0.92 | 0.69/0.69 |
| 30 | `cfg_5ef8` | 1 | n/a | n/a/n/a | n/a/n/a |
| 31 | `cfg_6a95` | 3 | 0.88 | 0.86/0.91 | 0.78/0.81 |
| 32 | `cfg_9df7` | 3 | 0.87 | 0.86/0.90 | 0.78/0.85 |
| 33 | `cfg_86bd` | 3 | 0.90 | 0.92/0.94 | 0.74/0.80 |
| 34 | `cfg_88c3` | 2 | 0.95 | 0.97/0.97 | 0.79/0.79 |
| 35 | `cfg_8dc7` | 2 | 0.95 | 0.95/0.95 | 0.87/0.87 |
| 36 | `cfg_939c` | 2 | 0.92 | 0.94/0.94 | 0.81/0.81 |
| 37 | `cfg_bc6a` | 3 | 0.81 | 0.76/0.86 | 0.54/0.69 |
| 38 | `cfg_a423` | 1 | n/a | n/a/n/a | n/a/n/a |
| 39 | `cfg_ac8a` | 3 | 0.87 | 0.96/0.96 | 0.83/0.85 |
| 40 | `cfg_c3de` | 1 | n/a | n/a/n/a | n/a/n/a |
| 41 | `cfg_cadd` | 1 | n/a | n/a/n/a | n/a/n/a |
| 42 | `cfg_da4b` | 2 | 0.95 | 0.92/0.92 | 0.64/0.64 |
| 43 | `cfg_f06a` | 2 | 0.91 | 0.92/0.92 | 0.66/0.66 |
| 44 | `cfg_ec66` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 7.052e-04 over 8400 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 686.0, participation ratio 27.3, 95%-variance components 220 (rank bound T = 1259); raw grid 8400; raw + known prior 38634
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

- Legs, ATR(14), the EMA(200) and the session VWAP run on ALL-HOURS bars of the entry size (CME Globex, anchored at 18:00 NY). A bar is a day-session bar only if every minute in it is; trading happens in the day session only.
- Legs: pivotN = the last confirmed N-bar pivot low -> the highest high since it, built when an N-bar pivot high confirms (N bars after the pivot bar; down-legs mirror it), kept only if the origin was not undercut and the leg is >= 2 x ATR(14); overnight = the session's Globex bars before its first day-session bar; prior_rth = the previous session's day-session bars (up-leg if the high printed after the low). A newer leg replaces the old one; session legs expire at the session close.
- Level P = extreme - level x leg. First touch only: the price must not have reached P between the leg's extreme and the moment the order goes live. The order is cancelled once a bar trades beyond the extreme (that bar itself still counts, the worse case).
- Limit trigger: filled in bar j when the bar trades 1 tick through P, at the better of P and the bar's open; the trend filter is judged at bar j-1's close. Close trigger: bar k touches P and closes back on the leg's side, trend judged at k, fill at bar k+1's open. Entries only from the session open until 30 minutes before the close; one trade per leg, one position at a time.
- Stop (origin / P - 0.25 leg / entry - 1.5 ATR(14)) live from the fill bar, fills at the worse of open and stop with stop slippage. Target (swing / 1.272 / 1.618 extension / 2R) is a limit that needs a 1-tick trade-through, never on a limit order's own fill bar; a bar that hits both is a stop. Everything is closed at the session's last day-session bar close.
- Long and short (the leg's direction): P&L = side x (exit fill - entry fill) x quantity - commissions; 1 tick of slippage on every fill including the limit entry and target; sizing is the mean-reversion funnel's (as many whole contracts as equity covers at full contract value, unlevered, compounding).
- Every config's trades are re-derived by an independent bar-by-bar reference loop (src/experiments/fb_integrity.py) and must match exactly; the leg tables are checked against literal loops by unit tests and the look-ahead truncation test.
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
