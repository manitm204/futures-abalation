# Screening funnel -- ma_6e_v2 (development stages only)

- Code: `da230f9080e6` (dirty working tree: True, diff sha256 `d1fcb9164cfe`)
- Config: `configs/funnel/ma_funnel_6e_v2.yaml` sha256 `11a8c2670b51b1e7`; seed 2026120103
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'6J': '2026-10-16', '6E': '2026-10-16'}
- Frozen manifest sha256: `095bc5682a5ea18d` (9 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No MA crossover has been scored on 6E futures. 6E 2023-2024 gated other families (Donchian v2, mean reversion, squeeze and more), and the researcher has read those results; the ES/NQ MA v1 results (which covered 2023-2024 and the 2025+ holdout) shaped this grid. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No MA crossover metrics have been computed on 6E futures 2025+. The ES/NQ MA holdout was read on 2026-11-30, and other families were scored on 6E 2025+, so the researcher has seen how that period treated trend following.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 2916 | 2916 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 2916 | 2916 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 2916 | 2518 | 398 | 0 |  | 2423 | 86.35 | 86.35 |  |
| 3 performance & risk | hard_gate | 2518 | 31 | 2487 | 0 |  | 0 | 1.06 | 1.23 |  |
| 4 parameter stability | hard_gate | 31 | 31 | 0 | 0 |  | 0 | 1.06 | 100.00 |  |
| 5 time stability | hard_gate | 31 | 31 | 0 | 0 |  | 31 | 1.06 | 100.00 |  |
| 6 deduplication | dedup | 31 | 9 |  |  | 22 |  | 0.31 | 29.03 | best 2 per cluster |
| 7 execution stress | hard_gate | 9 | 9 | 0 | 0 |  | 0 | 0.31 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 9 |  |  |  |  |  |  |  | diagnostic only: unverified: 9 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 396 |
| s2:hard_reject:years_with_>=10_trades | 224 |
| s3:hard_reject:max_drawdown | 160 |
| s3:hard_reject:net_return | 2175 |
| s3:hard_reject:sharpe | 2487 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | cross/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | 6J dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_f2b6` | timeframe=15min, ma_type=SMA, fast_length=21, slow_length=144, direction=short, hold=overnight, stop=1.5, filter=adx25 | 43/0/102 | 145 | 20.9% | 3.9% | 1.05 | -4.3% | 348 | 1.93 | 29.4% | 60.0 | 4/4 | 0.75 | 0.46 | 0.59 | 5 | 14.7% | 0.29 | 0.82 | 19.9% | 18.9% | 21.4% | 18.9%/14.7% | 12.8 (interpolated) | pass | 0.035 (unverified) | 0.49 |
| 2 | `cfg_e4c5` | timeframe=15min, ma_type=SMA, fast_length=21, slow_length=144, direction=short, hold=overnight, stop=3.0, filter=adx25 | 63/0/82 | 145 | 26.1% | 4.7% | 1.07 | -5.0% | 491 | 1.82 | 40.3% | 59.4 | 5/5 | 1.00 | 0.79 | 0.28 | 5 | 14.4% | 0.45 | 0.71 | 24.3% | 23.5% | 23.4% | 23.9%/18.4% | 15.4 (interpolated) | pass | 0.039 (unverified) | 0.66 |
| 3 | `cfg_801d` | timeframe=15min, ma_type=SMA, fast_length=21, slow_length=144, direction=short, hold=overnight, stop=1.5, filter=sep0.5 | 44/0/103 | 147 | 24.0% | 4.4% | 1.11 | -5.2% | 407 | 2.01 | 30.6% | 60.9 | 4/4 | 1.00 | 0.39 | 0.73 | 5 | 14.6% | 0.39 | 0.74 | 22.9% | 22.0% | 19.4% | 21.8%/15.6% | 14.1 (interpolated) | pass | 0.047 (unverified) | 0.60 |
| 4 | `cfg_c580` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=34, direction=short, hold=overnight, stop=none, filter=adx25 | 249/0/0 | 249 | 24.9% | 4.5% | 1.02 | -3.9% | 260 | 1.51 | 45.4% | 102.0 | 3/3 | 1.00 | 0.52 | 0.49 | 5 | 16.2% | 0.35 | 0.60 | 22.6% | 20.7% | 25.5% | 21.6%/16.8% | 8.7 (interpolated) | pass | 0.025 (unverified) | 0.75 |
| 5 | `cfg_61aa` | timeframe=15min, ma_type=EMA, fast_length=21, slow_length=34, direction=short, hold=overnight, stop=3.0, filter=sep0.5 | 105/0/107 | 212 | 17.0% | 3.2% | 0.82 | -7.0% | 576 | 1.40 | 35.1% | 87.7 | 4/4 | 1.00 | 0.62 | 0.20 | 4 | 10.0% | 0.41 | 0.77 | 15.3% | 14.1% | 11.1% | 14.8%/11.1% | 7.3 (interpolated) | pass | 0.010 (unverified) | 0.82 |
| 6 | `cfg_a2cd` | timeframe=15min, ma_type=SMA, fast_length=21, slow_length=144, direction=short, hold=overnight, stop=1.5, filter=off | 47/0/117 | 164 | 18.6% | 3.5% | 0.90 | -5.6% | 417 | 1.73 | 31.0% | 67.8 | 4/4 | 0.50 | 0.18 | 0.72 | 5 | 9.8% | 0.47 | 0.94 | 17.7% | 16.5% | 19.3% | 17.5%/12.9% | 10.1 (interpolated) | pass | 0.018 (unverified) | 0.58 |
| 7 | `cfg_dc72` | timeframe=1h, ma_type=SMA, fast_length=8, slow_length=34, direction=both, hold=overnight, stop=1.5, filter=off | 136/0/170 | 306 | 28.1% | 5.1% | 0.85 | -5.0% | 174 | 1.43 | 79.9% | 126.5 | 4/4 | 0.50 | 0.15 | 0.70 | 5 | 17.4% | 0.38 | 0.74 | 25.9% | 24.0% | 21.5% | 26.2%/19.8% | 8.0 (interpolated) | pass | 0.010 (unverified) | -0.18 |
| 8 | `cfg_6ff7` | timeframe=15min, ma_type=SMA, fast_length=21, slow_length=144, direction=both, hold=overnight, stop=1.5, filter=sep0.5 | 76/0/217 | 293 | 26.5% | 4.8% | 0.92 | -5.8% | 362 | 1.55 | 53.1% | 120.0 | 4/4 | 0.50 | -0.00 | 0.93 | 5 | 17.3% | 0.35 | 0.79 | 24.5% | 22.8% | 23.8% | 24.4%/17.0% | 8.1 (interpolated) | pass | 0.018 (unverified) | 0.03 |
| 9 | `cfg_8e7c` | timeframe=15min, ma_type=SMA, fast_length=8, slow_length=144, direction=short, hold=overnight, stop=1.5, filter=adx25 | 57/0/119 | 176 | 14.8% | 2.8% | 0.80 | -5.0% | 510 | 1.61 | 29.9% | 72.3 | 5/5 | 0.80 | 0.39 | 0.41 | 4 | 5.0% | 0.66 | 0.98 | 13.5% | 12.6% | 6.1% | 13.2%/9.7% | 7.7 (interpolated) | pass | 0.008 (unverified) | 0.49 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 5.0% / 1.42 / 29 | 1.9% / 0.76 / 27 | 2.7% / 0.74 / 27 | 4.4% / 1.31 / 32 | 5.3% / 1.07 / 30 |
| 2 | 6.4% / 1.49 / 29 | 3.3% / 1.10 / 27 | 2.6% / 0.64 / 27 | 1.4% / 0.42 / 32 | 10.2% / 1.55 / 30 |
| 3 | 5.8% / 1.50 / 28 | 2.9% / 1.01 / 27 | 2.0% / 0.55 / 27 | 3.1% / 0.95 / 34 | 8.2% / 1.47 / 31 |
| 4 | 6.2% / 1.34 / 54 | 4.0% / 1.28 / 49 | 4.8% / 1.06 / 41 | 0.4% / 0.12 / 57 | 7.4% / 1.20 / 48 |
| 5 | 3.5% / 0.87 / 45 | 5.6% / 2.02 / 38 | 1.8% / 0.49 / 36 | -1.1% / -0.33 / 48 | 6.3% / 1.18 / 45 |
| 6 | 2.3% / 0.69 / 31 | 0.9% / 0.36 / 30 | 1.9% / 0.49 / 33 | 4.4% / 1.31 / 36 | 8.0% / 1.42 / 34 |
| 7 | 6.5% / 1.11 / 59 | 1.3% / 0.33 / 56 | 8.7% / 1.34 / 54 | 0.2% / 0.06 / 74 | 9.1% / 1.07 / 63 |
| 8 | 8.1% / 1.51 / 59 | 1.6% / 0.48 / 52 | 3.7% / 0.72 / 56 | 3.0% / 0.74 / 66 | 7.8% / 1.06 / 60 |
| 9 | 2.0% / 0.65 / 33 | 3.4% / 1.19 / 36 | -2.3% / -1.08 / 34 | 2.0% / 0.62 / 40 | 9.3% / 1.67 / 33 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_e4c5` | 22 | 0.83 | 0.81/0.89 | 0.63/0.79 |
| 1 | `cfg_c580` | 3 | 0.88 | 0.86/0.89 | 0.77/0.82 |
| 2 | `cfg_dc72` | 3 | 0.83 | 0.80/0.85 | 0.65/0.74 |
| 3 | `cfg_8e7c` | 1 | n/a | n/a/n/a | n/a/n/a |
| 4 | `cfg_f2b6` | 2 | 0.93 | 0.88/0.88 | 0.78/0.78 |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 1.638e-03 over 2916 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 407.0, participation ratio 11.3, 95%-variance components 181 (rank bound T = 1259); raw grid 2916; raw + known prior 428244
- Primary method: li_ji; serial dependence: lag1_effective_n (AR(1) effective n); kurtosis passed as excess
- Calibration verified: **False** -> labels are `unverified` until reviewed

Unresolved:
- Effective-trial count is estimated from the eigen-spectrum of the full-grid development return correlation matrix; the estimate is bounded by the number of days (rank) and the choice of estimator (Li-Ji vs participation ratio) moves DSR materially.
- The earlier ICT Silver Bullet search has no recorded trial count, so it is not included in any trial total.
- Threshold changes across funnel_v1..v3 are additional researcher degrees of freedom not captured by a config count.
- Trial-Sharpe dispersion includes configs with very few trades, whose noisy Sharpe inflates the variance (and so the benchmark).

A candidate can be a research survivor (passes stages 1-7) without passing DSR; the two are reported separately.
6J results are unchanged rules on the development period: supporting evidence, not an independent replication.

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
