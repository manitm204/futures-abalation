# Screening funnel -- ma_gc_v2 (development stages only)

- Code: `da230f9080e6` (dirty working tree: True, diff sha256 `5cdc00675822`)
- Config: `configs/funnel/ma_funnel_gc_v2.yaml` sha256 `090976b73177c342`; seed 2026120101
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'GC': '2026-10-16', 'CL': '2026-10-16'}
- Frozen manifest sha256: `ffef991bc43d4f09` (1 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No MA crossover has been scored on GC futures. GC 2023-2024 gated other families (Donchian v2, mean reversion, squeeze and more), and the researcher has read those results; the ES/NQ MA v1 results (which covered 2023-2024 and the 2025+ holdout) shaped this grid. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No MA crossover metrics have been computed on GC futures 2025+. The ES/NQ MA holdout was read on 2026-11-30, and other families were scored on GC 2025+, so the researcher has seen how that period treated trend following.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 2916 | 2916 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 2916 | 2916 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 2916 | 2487 | 429 | 0 |  | 2335 | 85.29 | 85.29 |  |
| 3 performance & risk | hard_gate | 2487 | 1 | 2486 | 0 |  | 0 | 0.03 | 0.04 |  |
| 4 parameter stability | hard_gate | 1 | 1 | 0 | 0 |  | 0 | 0.03 | 100.00 |  |
| 5 time stability | hard_gate | 1 | 1 | 0 | 0 |  | 1 | 0.03 | 100.00 |  |
| 6 deduplication | dedup | 1 | 1 |  |  | 0 |  | 0.03 | 100.00 | best 2 per cluster |
| 7 execution stress | hard_gate | 1 | 1 | 0 | 0 |  | 0 | 0.03 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 1 |  |  |  |  |  |  |  | diagnostic only: unverified: 1 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 429 |
| s2:hard_reject:years_with_>=10_trades | 230 |
| s3:hard_reject:max_drawdown | 385 |
| s3:hard_reject:net_return | 2039 |
| s3:hard_reject:sharpe | 2486 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | cross/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | CL dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_2bc5` | timeframe=15min, ma_type=EMA, fast_length=3, slow_length=610, direction=both, hold=session, stop=1.5, filter=adx25 | 55/198/152 | 405 | 16.8% | 3.2% | 0.75 | -4.8% | 362 | 1.28 | 15.6% | 218.4 | 3/3 | 1.00 | 0.27 | 0.48 | 4 | 9.0% | 0.47 | 0.81 | 13.0% | 10.2% | 7.0% | 13.8%/7.4% | 3.7 (interpolated) | pass | 0.189 (unverified) | 0.10 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 1.1% / 0.41 / 57 | -0.4% / -0.16 / 72 | 4.7% / 0.73 / 116 | 3.3% / 0.80 / 94 | 7.2% / 1.71 / 66 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_2bc5` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 5.470e-04 over 2916 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 392.0, participation ratio 10.8, 95%-variance components 168 (rank bound T = 1239); raw grid 2916; raw + known prior 428244
- Primary method: li_ji; serial dependence: lag1_effective_n (AR(1) effective n); kurtosis passed as excess
- Calibration verified: **False** -> labels are `unverified` until reviewed

Unresolved:
- Effective-trial count is estimated from the eigen-spectrum of the full-grid development return correlation matrix; the estimate is bounded by the number of days (rank) and the choice of estimator (Li-Ji vs participation ratio) moves DSR materially.
- The earlier ICT Silver Bullet search has no recorded trial count, so it is not included in any trial total.
- Threshold changes across funnel_v1..v3 are additional researcher degrees of freedom not captured by a config count.
- Trial-Sharpe dispersion includes configs with very few trades, whose noisy Sharpe inflates the variance (and so the benchmark).

A candidate can be a research survivor (passes stages 1-7) without passing DSR; the two are reported separately.
CL results are unchanged rules on the development period: supporting evidence, not an independent replication.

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
