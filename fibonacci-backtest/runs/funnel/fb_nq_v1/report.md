# Screening funnel -- fb_nq_v1 (development stages only)

- Code: `b787b43e4447` (dirty working tree: True, diff sha256 `eec855afe3fd`)
- Config: `configs/funnel/fb_funnel_nq_v1.yaml` sha256 `7d00f3ff85c0b8b6`; seed 2026120301
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'NQ': '2026-10-16', 'ES': '2026-10-16'}
- Frozen manifest sha256: `d54fc1da30826734` (34 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No Fibonacci config has been scored on NQ futures. NQ 2023-2024 gated many other families (mean reversion, noise band, squeeze, NR-N, Donchian, MA crossover, Trendline Hedge, Linreg & Trendlines and more) and the researcher has read those results. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No Fibonacci metrics have been computed on NQ 2025+. Other families were scored there (the Trendline Hedge and Linreg & Trendlines NQ picks among them), so the researcher has seen how that period treated intraday trading.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 5184 | 5184 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 5184 | 5184 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 5184 | 3800 | 1384 | 0 |  | 2404 | 73.30 | 73.30 |  |
| 3 performance & risk | hard_gate | 3800 | 46 | 3754 | 0 |  | 0 | 0.89 | 1.21 |  |
| 4 parameter stability | hard_gate | 46 | 45 | 1 | 0 |  | 0 | 0.87 | 97.83 |  |
| 5 time stability | hard_gate | 45 | 45 | 0 | 0 |  | 31 | 0.87 | 100.00 |  |
| 6 deduplication | dedup | 45 | 34 |  |  | 11 |  | 0.66 | 75.56 | best 2 per cluster |
| 7 execution stress | hard_gate | 34 | 34 | 0 | 0 |  | 0 | 0.66 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 34 |  |  |  |  |  |  |  | diagnostic only: unverified: 34 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 1384 |
| s2:hard_reject:years_with_>=10_trades | 1272 |
| s3:hard_reject:max_drawdown | 43 |
| s3:hard_reject:net_return | 2586 |
| s3:hard_reject:sharpe | 3754 |
| s4:hard_reject:local_median_sharpe | 1 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | target/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_31ba` | timeframe=15min, anchor=pivot10, level=0.66, trigger=limit, trend=vwap, stop=atr1.5, target=ext1.618 | 26/49/96 | 171 | 24.6% | 4.5% | 1.15 | -3.0% | 324 | 1.75 | 4.2% | 85.0 | 2/2 | 1.00 | 0.96 | 0.19 | 4 | 14.0% | 0.43 | 0.53 | 24.0% | 23.1% | 17.9% | 22.8%/18.1% | 19.8 (interpolated) | pass | 0.255 (unverified) | 0.60 |
| 2 | `cfg_333a` | timeframe=15min, anchor=pivot10, level=0.66, trigger=limit, trend=vwap, stop=atr1.5, target=ext1.272 | 39/38/94 | 171 | 24.9% | 4.6% | 1.10 | -3.1% | 324 | 1.80 | 3.4% | 85.3 | 2/2 | 1.00 | 0.95 | 0.15 | 4 | 13.1% | 0.47 | 0.52 | 24.7% | 24.0% | 17.4% | 23.0%/18.5% | 20.5 (interpolated) | pass | 0.192 (unverified) | 0.53 |
| 3 | `cfg_bae4` | timeframe=5min, anchor=pivot5, level=0.382, trigger=limit, trend=vwap, stop=atr1.5, target=ext1.618 | 44/129/297 | 470 | 23.3% | 4.3% | 1.00 | -4.8% | 440 | 1.33 | 8.7% | 237.8 | 1/1 | 1.00 | 0.28 | 0.72 | 4 | 11.0% | 0.53 | 0.45 | 21.9% | 19.3% | 24.4% | 22.1%/18.1% | 7.2 (interpolated) | pass | 0.170 (unverified) | -0.38 |
| 4 | `cfg_f470` | timeframe=5min, anchor=pivot5, level=0.382, trigger=limit, trend=none, stop=leg0.25, target=ext1.618 | 51/150/323 | 524 | 29.7% | 5.3% | 1.00 | -6.0% | 299 | 1.34 | 9.9% | 264.2 | 1/1 | 1.00 | 0.48 | 0.51 | 4 | 14.9% | 0.50 | 0.56 | 27.4% | 23.6% | 29.6% | 26.9%/19.2% | 7.5 (interpolated) | pass | 0.150 (unverified) | -0.18 |
| 5 | `cfg_56de` | timeframe=5min, anchor=pivot5, level=0.382, trigger=close, trend=none, stop=atr1.5, target=ext1.618 | 54/126/263 | 443 | 28.9% | 5.2% | 1.20 | -3.1% | 279 | 1.42 | 7.9% | 224.1 | 1/1 | 1.00 | 0.53 | 0.67 | 4 | 13.6% | 0.53 | 0.41 | 26.0% | 22.5% | 21.5% | 25.2%/19.8% | 8.3 (interpolated) | pass | 0.317 (unverified) | -0.50 |
| 6 | `cfg_17ca` | timeframe=5min, anchor=pivot5, level=0.382, trigger=limit, trend=none, stop=atr1.5, target=ext1.618 | 52/147/340 | 539 | 24.3% | 4.4% | 1.00 | -6.3% | 751 | 1.30 | 9.6% | 271.6 | 1/1 | 1.00 | 0.31 | 0.69 | 4 | 10.0% | 0.59 | 0.47 | 22.2% | 19.9% | 25.0% | 22.3%/17.1% | 6.7 (interpolated) | pass | 0.167 (unverified) | -0.43 |
| 7 | `cfg_ba28` | timeframe=15min, anchor=pivot10, level=0.705, trigger=limit, trend=vwap, stop=atr1.5, target=ext1.272 | 38/32/100 | 170 | 15.8% | 3.0% | 0.95 | -4.8% | 805 | 1.55 | 3.2% | 85.2 | 2/2 | 1.00 | 1.07 | -0.11 | 3 | 6.2% | 0.61 | 0.51 | 15.3% | 14.6% | 8.3% | 14.2%/11.3% | 13.0 (interpolated) | pass | 0.140 (unverified) | 0.74 |
| 8 | `cfg_9b20` | timeframe=5min, anchor=pivot5, level=0.382, trigger=limit, trend=none, stop=origin, target=r2 | 43/294/173 | 510 | 38.6% | 6.7% | 0.97 | -10.5% | 310 | 1.31 | 15.7% | 257.4 | 1/1 | 1.00 | 0.48 | 0.49 | 4 | 20.9% | 0.46 | 0.46 | 37.5% | 35.3% | 41.9% | 34.6%/25.9% | 10.3 (interpolated) | pass | 0.183 (unverified) | 0.59 |
| 9 | `cfg_b1a9` | timeframe=15min, anchor=pivot10, level=0.705, trigger=limit, trend=vwap, stop=atr1.5, target=ext1.618 | 28/40/102 | 170 | 17.4% | 3.3% | 0.93 | -4.6% | 428 | 1.55 | 4.1% | 85.5 | 2/2 | 1.00 | 1.08 | -0.15 | 3 | 9.3% | 0.46 | 0.60 | 16.6% | 15.9% | 9.7% | 16.1%/12.0% | 14.7 (interpolated) | pass | 0.127 (unverified) | 0.79 |
| 10 | `cfg_7756` | timeframe=15min, anchor=pivot10, level=0.618, trigger=limit, trend=vwap, stop=atr1.5, target=ext1.618 | 23/44/101 | 168 | 18.8% | 3.5% | 0.99 | -2.8% | 324 | 1.65 | 4.1% | 83.0 | 2/2 | 1.00 | 0.87 | 0.12 | 3 | 8.0% | 0.57 | 0.62 | 18.2% | 17.7% | 15.4% | 17.6%/12.5% | 15.7 (interpolated) | pass | 0.143 (unverified) | -0.00 |
| 11 | `cfg_3e8b` | timeframe=5min, anchor=pivot5, level=0.382, trigger=close, trend=vwap, stop=atr1.5, target=ext1.618 | 51/112/235 | 398 | 27.0% | 4.9% | 1.20 | -2.8% | 198 | 1.45 | 7.3% | 200.9 | 1/1 | 1.00 | 0.29 | 0.90 | 4 | 13.7% | 0.49 | 0.37 | 24.9% | 22.3% | 18.7% | 24.7%/19.2% | 9.0 (interpolated) | pass | 0.309 (unverified) | -0.59 |
| 12 | `cfg_95d7` | timeframe=5min, anchor=pivot5, level=0.382, trigger=limit, trend=none, stop=origin, target=ext1.618 | 70/270/172 | 512 | 35.6% | 6.3% | 0.93 | -10.5% | 282 | 1.29 | 15.2% | 258.4 | 1/1 | 1.00 | 0.47 | 0.46 | 4 | 20.6% | 0.42 | 0.49 | 33.5% | 31.8% | 38.0% | 33.3%/26.0% | 9.3 (interpolated) | pass | 0.159 (unverified) | 0.40 |
| 13 | `cfg_724e` | timeframe=5min, anchor=pivot5, level=0.382, trigger=limit, trend=ema200, stop=leg0.25, target=ext1.618 | 45/122/269 | 436 | 24.0% | 4.4% | 0.88 | -4.9% | 344 | 1.32 | 8.6% | 220.6 | 1/1 | 1.00 | 0.46 | 0.41 | 4 | 13.1% | 0.40 | 0.62 | 22.2% | 19.9% | 24.6% | 21.7%/17.6% | 7.8 (interpolated) | pass | 0.089 (unverified) | -0.31 |
| 14 | `cfg_c97b` | timeframe=15min, anchor=pivot10, level=0.55, trigger=close, trend=vwap, stop=leg0.25, target=ext1.618 | 31/52/65 | 148 | 16.6% | 3.1% | 0.88 | -4.1% | 417 | 1.50 | 4.8% | 74.4 | 2/2 | 1.00 | 0.46 | 0.42 | 5 | 11.3% | 0.32 | 0.58 | 15.8% | 15.3% | 10.3% | 15.5%/12.2% | 15.8 (interpolated) | pass | 0.110 (unverified) | 0.19 |
| 15 | `cfg_7b7c` | timeframe=15min, anchor=pivot10, level=0.55, trigger=close, trend=vwap, stop=leg0.25, target=ext1.272 | 48/38/61 | 147 | 15.8% | 3.0% | 0.91 | -4.2% | 349 | 1.56 | 3.7% | 73.9 | 2/2 | 1.00 | 0.61 | 0.30 | 5 | 8.4% | 0.47 | 0.57 | 15.3% | 14.7% | 7.7% | 13.9%/11.4% | 14.7 (interpolated) | pass | 0.119 (unverified) | 0.08 |
| 16 | `cfg_810b` | timeframe=15min, anchor=pivot10, level=0.73, trigger=limit, trend=vwap, stop=atr1.5, target=ext1.272 | 43/32/102 | 177 | 17.4% | 3.3% | 1.03 | -5.4% | 411 | 1.58 | 3.5% | 88.1 | 2/2 | 1.00 | 0.72 | 0.31 | 4 | 8.1% | 0.54 | 0.44 | 16.6% | 15.6% | 9.1% | 15.4%/11.7% | 13.5 (interpolated) | pass | 0.185 (unverified) | 0.78 |
| 17 | `cfg_04e2` | timeframe=15min, anchor=pivot10, level=0.73, trigger=limit, trend=vwap, stop=atr1.5, target=ext1.618 | 34/38/105 | 177 | 20.1% | 3.7% | 1.02 | -5.3% | 381 | 1.60 | 4.3% | 89.4 | 2/2 | 1.00 | 0.61 | 0.41 | 4 | 11.5% | 0.43 | 0.53 | 19.6% | 19.0% | 11.7% | 18.5%/14.5% | 15.1 (interpolated) | pass | 0.176 (unverified) | 0.75 |
| 18 | `cfg_0c8d` | timeframe=15min, anchor=pivot10, level=0.66, trigger=limit, trend=vwap, stop=leg0.25, target=ext1.618 | 17/32/107 | 156 | 15.1% | 2.9% | 0.84 | -2.9% | 324 | 1.62 | 3.1% | 77.3 | 2/2 | 1.00 | 0.64 | 0.21 | 3 | 7.1% | 0.53 | 0.77 | 14.6% | 13.9% | 13.4% | 13.3%/9.2% | 13.9 (interpolated) | pass | 0.071 (unverified) | 0.38 |
| 19 | `cfg_0d5a` | timeframe=15min, anchor=pivot10, level=0.55, trigger=close, trend=ema200, stop=atr1.5, target=r2 | 46/25/67 | 138 | 14.8% | 2.8% | 0.93 | -2.5% | 319 | 1.63 | 2.4% | 69.0 | 2/2 | 1.00 | 0.74 | 0.19 | 4 | 8.2% | 0.42 | 0.61 | 14.3% | 13.7% | 1.0% | 13.4%/10.6% | 14.7 (interpolated) | pass | 0.118 (unverified) | 0.05 |
| 20 | `cfg_7e9b` | timeframe=15min, anchor=pivot10, level=0.618, trigger=limit, trend=vwap, stop=atr1.5, target=ext1.272 | 35/34/99 | 168 | 19.3% | 3.6% | 0.95 | -3.1% | 491 | 1.69 | 3.2% | 83.0 | 2/2 | 1.00 | 0.79 | 0.16 | 3 | 7.8% | 0.60 | 0.62 | 18.7% | 18.1% | 13.0% | 17.7%/13.6% | 16.0 (interpolated) | pass | 0.090 (unverified) | -0.00 |
| 21 | `cfg_c1b5` | timeframe=15min, anchor=pivot10, level=0.55, trigger=close, trend=vwap, stop=origin, target=ext1.618 | 35/66/47 | 148 | 16.5% | 3.1% | 0.79 | -6.1% | 510 | 1.44 | 5.5% | 74.4 | 2/2 | 1.00 | 0.38 | 0.41 | 4 | 9.7% | 0.41 | 0.58 | 15.7% | 14.8% | 9.6% | 14.8%/10.1% | 15.4 (interpolated) | pass | 0.086 (unverified) | 0.28 |
| 22 | `cfg_a4e9` | timeframe=15min, anchor=pivot10, level=0.55, trigger=close, trend=vwap, stop=leg0.25, target=swing | 75/17/49 | 141 | 11.3% | 2.2% | 0.85 | -4.1% | 541 | 1.50 | 2.4% | 71.4 | 2/2 | 1.00 | 0.59 | 0.25 | 4 | 4.8% | 0.58 | 0.51 | 10.8% | 10.3% | 4.2% | 10.3%/7.6% | 11.6 (interpolated) | pass | 0.110 (unverified) | 0.01 |
| 23 | `cfg_ccae` | timeframe=15min, anchor=pivot10, level=0.66, trigger=limit, trend=vwap, stop=origin, target=ext1.618 | 23/42/96 | 161 | 15.4% | 2.9% | 0.79 | -2.8% | 369 | 1.51 | 3.9% | 80.0 | 2/2 | 1.00 | 0.56 | 0.23 | 5 | 7.0% | 0.55 | 0.76 | 14.8% | 14.1% | 12.6% | 13.6%/10.4% | 14.5 (interpolated) | pass | 0.067 (unverified) | 0.77 |
| 24 | `cfg_bb3f` | timeframe=5min, anchor=pivot5, level=0.382, trigger=close, trend=none, stop=origin, target=r2 | 30/275/122 | 427 | 29.8% | 5.4% | 0.89 | -10.0% | 302 | 1.28 | 13.9% | 215.9 | 1/1 | 1.00 | 0.36 | 0.53 | 4 | 15.5% | 0.48 | 0.43 | 27.0% | 24.8% | 28.7% | 25.9%/18.6% | 9.4 (interpolated) | pass | 0.140 (unverified) | 0.45 |
| 25 | `cfg_48cf` | timeframe=15min, anchor=pivot10, level=0.618, trigger=close, trend=ema200, stop=atr1.5, target=r2 | 48/27/80 | 155 | 13.0% | 2.5% | 0.82 | -3.7% | 443 | 1.48 | 2.8% | 77.7 | 2/2 | 1.00 | 0.51 | 0.31 | 4 | 2.5% | 0.81 | 0.67 | 12.4% | 11.9% | 7.6% | 11.6%/8.0% | 12.0 (interpolated) | pass | 0.075 (unverified) | -0.44 |
| 26 | `cfg_c7e7` | timeframe=15min, anchor=pivot10, level=0.73, trigger=limit, trend=vwap, stop=leg0.25, target=ext1.618 | 26/21/112 | 159 | 11.7% | 2.2% | 0.80 | -3.3% | 439 | 1.52 | 2.9% | 79.1 | 2/2 | 1.00 | 0.36 | 0.43 | 4 | 6.1% | 0.48 | 0.74 | 11.1% | 10.6% | 9.2% | 10.9%/8.0% | 11.5 (interpolated) | pass | 0.071 (unverified) | 0.19 |
| 27 | `cfg_08ad` | timeframe=5min, anchor=pivot5, level=0.382, trigger=close, trend=none, stop=origin, target=ext1.618 | 76/239/114 | 429 | 28.4% | 5.1% | 0.91 | -10.1% | 302 | 1.29 | 12.6% | 216.8 | 1/1 | 1.00 | 0.54 | 0.37 | 4 | 15.0% | 0.47 | 0.42 | 26.0% | 23.3% | 27.4% | 24.3%/18.2% | 8.8 (interpolated) | pass | 0.154 (unverified) | 0.26 |
| 28 | `cfg_9304` | timeframe=15min, anchor=pivot10, level=0.618, trigger=close, trend=ema200, stop=atr1.5, target=ext1.618 | 28/44/83 | 155 | 11.7% | 2.2% | 0.76 | -3.6% | 491 | 1.42 | 3.7% | 77.6 | 2/2 | 1.00 | 0.47 | 0.29 | 3 | 0.3% | 0.98 | 0.63 | 11.3% | 10.7% | 2.0% | 11.4%/8.5% | 11.7 (interpolated) | pass | 0.065 (unverified) | -0.53 |
| 29 | `cfg_6c38` | timeframe=15min, anchor=pivot10, level=0.66, trigger=limit, trend=vwap, stop=atr1.5, target=swing | 52/27/92 | 171 | 16.0% | 3.0% | 0.91 | -3.7% | 335 | 1.55 | 2.7% | 85.0 | 2/2 | 1.00 | 0.72 | 0.19 | 3 | 8.5% | 0.47 | 0.59 | 15.5% | 14.7% | 8.4% | 14.8%/11.5% | 13.3 (interpolated) | pass | 0.098 (unverified) | 0.37 |
| 30 | `cfg_e34d` | timeframe=15min, anchor=pivot10, level=0.73, trigger=limit, trend=none, stop=atr1.5, target=ext1.618 | 46/94/274 | 414 | 26.5% | 4.8% | 0.85 | -8.7% | 440 | 1.33 | 8.4% | 207.7 | 2/2 | 1.00 | 0.31 | 0.54 | 4 | 9.3% | 0.65 | 0.56 | 24.5% | 23.4% | 10.7% | 23.7%/17.3% | 9.1 (interpolated) | pass | 0.093 (unverified) | 0.01 |
| 31 | `cfg_72a6` | timeframe=15min, anchor=pivot10, level=0.5, trigger=close, trend=vwap, stop=atr1.5, target=r2 | 42/20/65 | 127 | 11.5% | 2.2% | 0.76 | -3.4% | 238 | 1.48 | 2.3% | 63.9 | 2/2 | 0.50 | 0.25 | 0.52 | 4 | 3.8% | 0.67 | 0.78 | 11.0% | 10.7% | 3.4% | 10.9%/7.9% | 12.6 (interpolated) | pass | 0.052 (unverified) | -0.53 |
| 32 | `cfg_74c8` | timeframe=15min, anchor=pivot10, level=0.618, trigger=limit, trend=vwap, stop=atr1.5, target=r2 | 52/24/92 | 168 | 14.6% | 2.8% | 0.98 | -2.9% | 414 | 1.58 | 2.4% | 83.6 | 2/2 | 1.00 | 0.57 | 0.41 | 3 | 6.7% | 0.54 | 0.58 | 13.8% | 13.3% | 13.4% | 13.0%/10.3% | 12.2 (interpolated) | pass | 0.174 (unverified) | -0.17 |
| 33 | `cfg_9c78` | timeframe=15min, anchor=pivot10, level=0.5, trigger=close, trend=vwap, stop=atr1.5, target=swing | 57/12/49 | 118 | 8.3% | 1.6% | 0.78 | -2.5% | 239 | 1.49 | 1.5% | 60.0 | 2/2 | 0.50 | 0.26 | 0.51 | 5 | 5.4% | 0.34 | 0.72 | 7.8% | 7.4% | 3.5% | 7.5%/5.3% | 9.4 (interpolated) | pass | 0.072 (unverified) | -0.38 |
| 34 | `cfg_a3be` | timeframe=5min, anchor=pivot10, level=0.45, trigger=close, trend=none, stop=atr1.5, target=ext1.618 | 31/107/233 | 371 | 18.6% | 3.5% | 0.80 | -4.0% | 389 | 1.36 | 5.7% | 184.3 | 2/2 | 0.50 | -0.02 | 0.82 | 4 | 7.9% | 0.58 | 0.74 | 16.3% | 15.0% | 21.2% | 16.6%/10.4% | 6.8 (interpolated) | pass | 0.064 (unverified) | 0.07 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 7.9% / 1.81 / 35 | 0.9% / 0.55 / 30 | 5.8% / 1.18 / 36 | -1.0% / -0.48 / 41 | 9.3% / 1.72 / 29 |
| 2 | 6.4% / 1.63 / 35 | 0.4% / 0.26 / 30 | 6.7% / 1.03 / 36 | -0.7% / -0.38 / 41 | 10.4% / 2.16 / 29 |
| 3 | 10.3% / 2.24 / 110 | -3.0% / -1.18 / 95 | 2.0% / 0.44 / 88 | 1.7% / 0.68 / 77 | 11.1% / 1.77 / 100 |
| 4 | 11.1% / 2.31 / 118 | -3.7% / -1.37 / 110 | 5.8% / 0.77 / 96 | 1.5% / 0.52 / 93 | 12.9% / 1.81 / 107 |
| 5 | 10.1% / 2.34 / 98 | -0.8% / -0.31 / 90 | 2.2% / 0.46 / 86 | 1.8% / 0.62 / 78 | 13.5% / 2.16 / 91 |
| 6 | 11.2% / 2.39 / 121 | -3.1% / -1.18 / 113 | 1.3% / 0.29 / 98 | 0.8% / 0.29 / 96 | 13.0% / 1.95 / 111 |
| 7 | 6.4% / 1.60 / 41 | -1.0% / -0.66 / 31 | 1.2% / 0.42 / 33 | -0.4% / -0.22 / 38 | 9.1% / 2.02 / 27 |
| 8 | 10.8% / 1.86 / 113 | -3.0% / -0.86 / 106 | 9.9% / 0.99 / 94 | 2.4% / 0.57 / 90 | 14.6% / 1.58 / 107 |
| 9 | 7.9% / 1.76 / 41 | -0.6% / -0.36 / 31 | 2.6% / 0.75 / 33 | -0.6% / -0.27 / 38 | 7.4% / 1.51 / 27 |
| 10 | 5.8% / 1.43 / 35 | -0.2% / -0.14 / 30 | 3.2% / 0.77 / 33 | -0.8% / -0.41 / 42 | 10.0% / 2.01 / 28 |
| 11 | 8.8% / 2.17 / 92 | -0.6% / -0.21 / 74 | 2.2% / 0.49 / 79 | 2.9% / 1.00 / 67 | 11.7% / 2.02 / 86 |
| 12 | 10.5% / 1.86 / 114 | -3.0% / -0.89 / 106 | 9.6% / 0.99 / 94 | 2.7% / 0.65 / 91 | 12.4% / 1.40 / 107 |
| 13 | 9.7% / 2.11 / 101 | -3.3% / -1.45 / 88 | 5.8% / 0.78 / 80 | 2.0% / 0.72 / 71 | 8.3% / 1.33 / 96 |
| 14 | 4.5% / 1.00 / 32 | 0.9% / 0.49 / 31 | 1.7% / 0.48 / 33 | 3.9% / 1.34 / 24 | 4.7% / 1.07 / 28 |
| 15 | 1.4% / 0.40 / 32 | 0.6% / 0.36 / 31 | 3.7% / 0.88 / 33 | 2.4% / 0.95 / 24 | 6.8% / 1.91 / 27 |
| 16 | 6.2% / 1.62 / 41 | -1.1% / -0.74 / 31 | 1.8% / 0.54 / 37 | 1.0% / 0.48 / 40 | 8.6% / 2.02 / 28 |
| 17 | 7.7% / 1.84 / 41 | -0.6% / -0.36 / 31 | 2.4% / 0.62 / 37 | 1.6% / 0.64 / 40 | 7.8% / 1.52 / 28 |
| 18 | 2.9% / 0.90 / 28 | -0.1% / -0.03 / 29 | 4.6% / 0.93 / 35 | -0.4% / -0.22 / 39 | 7.4% / 1.73 / 25 |
| 19 | 1.1% / 0.42 / 29 | -0.1% / -0.05 / 31 | 6.1% / 1.30 / 34 | 1.6% / 0.86 / 22 | 5.4% / 1.66 / 22 |
| 20 | 4.2% / 1.19 / 35 | -0.4% / -0.33 / 30 | 4.6% / 0.78 / 33 | -0.7% / -0.38 / 42 | 10.7% / 2.42 / 28 |
| 21 | 2.0% / 0.40 / 32 | -0.1% / -0.06 / 31 | 4.5% / 1.09 / 33 | 3.1% / 1.03 / 24 | 6.2% / 1.29 / 28 |
| 22 | -0.9% / -0.29 / 31 | 0.8% / 0.50 / 30 | 3.0% / 0.94 / 30 | 1.9% / 0.93 / 24 | 6.2% / 2.47 / 26 |
| 23 | 2.2% / 0.65 / 30 | 0.7% / 0.41 / 29 | 3.6% / 0.68 / 35 | 0.3% / 0.17 / 40 | 7.8% / 1.73 / 27 |
| 24 | 9.9% / 1.85 / 95 | -2.1% / -0.61 / 86 | 4.1% / 0.61 / 81 | 3.1% / 0.77 / 75 | 12.4% / 1.36 / 90 |
| 25 | -0.5% / -0.16 / 35 | 1.0% / 0.77 / 26 | 1.2% / 0.30 / 32 | 0.8% / 0.36 / 34 | 10.2% / 2.76 / 28 |
| 26 | 1.0% / 0.38 / 33 | -0.8% / -0.60 / 28 | 3.1% / 0.94 / 35 | 2.7% / 1.20 / 37 | 5.3% / 1.35 / 26 |
| 27 | 9.9% / 1.97 / 95 | -2.8% / -0.86 / 86 | 3.4% / 0.52 / 83 | 4.1% / 1.02 / 75 | 11.7% / 1.40 / 90 |
| 28 | -0.3% / -0.08 / 35 | 1.3% / 0.84 / 26 | -1.8% / -0.54 / 32 | 1.1% / 0.49 / 34 | 11.3% / 2.73 / 28 |
| 29 | 4.6% / 1.34 / 35 | -0.1% / -0.06 / 30 | 5.4% / 1.07 / 36 | -1.5% / -0.89 / 41 | 6.9% / 1.83 / 29 |
| 30 | 3.3% / 0.63 / 88 | -2.2% / -1.01 / 74 | 4.3% / 0.61 / 89 | 3.8% / 0.84 / 88 | 15.7% / 1.99 / 75 |
| 31 | 0.3% / 0.11 / 34 | 2.9% / 1.84 / 23 | 7.4% / 1.60 / 27 | 2.3% / 1.18 / 17 | -1.7% / -0.60 / 26 |
| 32 | 1.2% / 0.46 / 35 | -0.5% / -0.36 / 30 | 6.3% / 1.52 / 33 | -0.4% / -0.20 / 42 | 7.4% / 2.14 / 28 |
| 33 | 0.2% / 0.11 / 32 | 2.0% / 1.51 / 23 | 2.7% / 0.92 / 25 | 1.7% / 1.09 / 17 | 1.4% / 0.74 / 21 |
| 34 | -2.7% / -1.31 / 67 | 0.7% / 0.29 / 90 | 7.7% / 1.04 / 75 | 2.2% / 0.95 / 68 | 10.0% / 1.92 / 71 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_b1a9` | 2 | 0.89 | 0.87/0.87 | 0.77/0.77 |
| 1 | `cfg_bb3f` | 4 | 0.88 | 0.88/0.94 | 0.84/0.90 |
| 2 | `cfg_0c8d` | 2 | 0.92 | 0.94/0.94 | 0.78/0.78 |
| 3 | `cfg_0d5a` | 1 | n/a | n/a/n/a | n/a/n/a |
| 4 | `cfg_f470` | 5 | 0.82 | 0.67/0.72 | 0.68/0.77 |
| 5 | `cfg_bae4` | 4 | 0.93 | 0.92/0.95 | 0.86/0.90 |
| 6 | `cfg_31ba` | 2 | 0.89 | 0.89/0.89 | 0.71/0.71 |
| 7 | `cfg_333a` | 2 | 0.97 | 0.98/0.98 | 0.78/0.78 |
| 8 | `cfg_56de` | 3 | 0.88 | 0.89/0.91 | 0.85/0.89 |
| 9 | `cfg_9b20` | 5 | 0.81 | 0.84/0.89 | 0.87/0.90 |
| 10 | `cfg_48cf` | 2 | 0.81 | 0.80/0.80 | 0.72/0.72 |
| 11 | `cfg_72a6` | 1 | n/a | n/a/n/a | n/a/n/a |
| 12 | `cfg_7e9b` | 2 | 0.91 | 0.81/0.81 | 0.64/0.64 |
| 13 | `cfg_7b7c` | 2 | 0.84 | 0.82/0.82 | 0.60/0.60 |
| 14 | `cfg_ba28` | 2 | 0.87 | 0.88/0.88 | 0.78/0.78 |
| 15 | `cfg_9c78` | 1 | n/a | n/a/n/a | n/a/n/a |
| 16 | `cfg_a3be` | 1 | n/a | n/a/n/a | n/a/n/a |
| 17 | `cfg_c97b` | 2 | 0.91 | 0.90/0.90 | 0.86/0.86 |
| 18 | `cfg_c7e7` | 1 | n/a | n/a/n/a | n/a/n/a |
| 19 | `cfg_e34d` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 7.971e-04 over 5100 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 602.0, participation ratio 43.4, 95%-variance components 233 (rank bound T = 1259); raw grid 5184; raw + known prior 25050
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
