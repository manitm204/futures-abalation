# Screening funnel -- gf_es_v1 (development stages only)

- Code: `a8678d3211a9` (dirty working tree: True, diff sha256 `2ea3898df538`)
- Config: `configs/funnel/gf_funnel_es_v1.yaml` sha256 `7b192098ab78f9a5`; seed 2026121301
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'ES': '2026-10-16', 'NQ': '2026-10-16'}
- Frozen manifest sha256: `f3b389f857a6badd` (11 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No config of this gap-fade engine has been scored on ES futures. ES 2023-2024 gated many other families (mean reversion, Bollinger fades and breakouts, the BB-inside-KC squeeze, noise band, Donchian, MA crossover, Fibonacci, value area and more) and the researcher has read those results. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No metrics of this gap-fade engine have been computed on ES 2025+. Other families were scored there, so the researcher has seen how that period treated intraday trading.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 11664 | 11664 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 11664 | 11664 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 11664 | 8037 | 3627 | 0 |  | 0 | 68.90 | 68.90 |  |
| 3 performance & risk | hard_gate | 8037 | 15 | 8022 | 0 |  | 0 | 0.13 | 0.19 |  |
| 4 parameter stability | hard_gate | 15 | 15 | 0 | 0 |  | 0 | 0.13 | 100.00 |  |
| 5 time stability | hard_gate | 15 | 15 | 0 | 0 |  | 7 | 0.13 | 100.00 |  |
| 6 deduplication | dedup | 15 | 11 |  |  | 4 |  | 0.09 | 73.33 | best 2 per cluster |
| 7 execution stress | hard_gate | 11 | 11 | 0 | 0 |  | 0 | 0.09 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 11 |  |  |  |  |  |  |  | diagnostic only: unverified: 11 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 3627 |
| s2:hard_reject:years_with_>=10_trades | 1827 |
| s3:hard_reject:max_drawdown | 63 |
| s3:hard_reject:net_return | 6549 |
| s3:hard_reject:sharpe | 8022 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | target/time/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | NQ dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_04ec` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=conf5, target=half, stop=ext, exit=120m, side=both | 64/5/0/61 | 130 | 7.3% | 1.4% | 0.99 | -1.3% | 430 | 1.71 | 0.6% | 60.6 | 5/5 | 1.00 | 0.52 | 0.47 | 5 | 3.6% | 0.51 | 0.61 | 6.1% | 4.9% | 7.1% | 6.6%/5.3% | 4.0 (interpolated) | pass | 0.109 (unverified) | 0.84 |
| 2 | `cfg_0b40` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=conf5, target=full, stop=ext, exit=120m, side=both | 24/34/0/75 | 133 | 9.9% | 1.9% | 0.92 | -1.6% | 326 | 1.67 | 1.4% | 62.4 | 5/5 | 1.00 | 0.74 | 0.19 | 5 | 5.5% | 0.45 | 0.72 | 8.4% | 7.4% | 9.2% | 9.2%/7.7% | 5.2 (interpolated) | pass | 0.074 (unverified) | 1.19 |
| 3 | `cfg_acec` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=conf5, target=none, stop=ext, exit=120m, side=both | 0/58/0/75 | 133 | 11.8% | 2.3% | 0.94 | -1.6% | 178 | 1.80 | 1.7% | 62.4 | 5/5 | 1.00 | 0.70 | 0.24 | 5 | 6.2% | 0.48 | 0.72 | 10.1% | 9.0% | 11.5% | 11.2%/8.3% | 5.9 (interpolated) | pass | 0.064 (unverified) | 0.72 |
| 4 | `cfg_815a` | timeframe=1min, anchor=pc, gap_min=0.25, gap_max=1.0, gap_loc=any, entry=conf15, target=none, stop=atr0.25, exit=120m, side=long | 0/86/0/45 | 131 | 9.1% | 1.8% | 0.83 | -2.6% | 374 | 1.50 | 2.2% | 60.6 | 6/6 | 1.00 | 0.44 | 0.38 | 4 | 5.0% | 0.44 | 0.62 | 7.7% | 6.7% | 9.0% | 8.0%/6.1% | 4.9 (interpolated) | pass | 0.063 (unverified) | 0.30 |
| 5 | `cfg_0527` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=1.0, gap_loc=inside, entry=conf15, target=full, stop=atr0.25, exit=eod, side=short | 77/0/4/34 | 115 | 5.9% | 1.2% | 0.85 | -1.5% | 281 | 1.56 | 1.6% | 52.4 | 4/4 | 0.75 | 0.18 | 0.67 | 4 | 3.3% | 0.44 | 0.55 | 5.0% | 4.0% | 6.9% | 5.3%/4.0% | 4.1 (interpolated) | pass | 0.082 (unverified) | 0.23 |
| 6 | `cfg_42ba` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=none, gap_loc=outside, entry=conf5, target=none, stop=ext, exit=120m, side=both | 0/69/0/89 | 158 | 10.4% | 2.0% | 0.80 | -2.1% | 335 | 1.53 | 2.1% | 74.0 | 5/5 | 1.00 | 0.50 | 0.30 | 4 | 4.4% | 0.58 | 0.77 | 9.1% | 7.6% | 10.2% | 9.4%/6.6% | 4.7 (interpolated) | pass | 0.044 (unverified) | 0.55 |
| 7 | `cfg_dddc` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=none, gap_loc=outside, entry=conf5, target=full, stop=ext, exit=120m, side=both | 26/43/0/89 | 158 | 9.4% | 1.8% | 0.80 | -2.4% | 416 | 1.48 | 1.7% | 73.9 | 5/5 | 1.00 | 0.51 | 0.29 | 4 | 4.4% | 0.53 | 0.75 | 8.0% | 6.6% | 9.2% | 8.3%/6.2% | 4.4 (interpolated) | pass | 0.050 (unverified) | 1.02 |
| 8 | `cfg_d323` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=none, gap_loc=outside, entry=conf5, target=half, stop=ext, exit=120m, side=both | 72/9/0/74 | 155 | 7.3% | 1.4% | 0.86 | -2.6% | 498 | 1.51 | 0.9% | 72.2 | 5/5 | 1.00 | 0.59 | 0.27 | 4 | 3.1% | 0.57 | 0.65 | 6.0% | 4.8% | 7.5% | 6.7%/4.9% | 3.6 (interpolated) | pass | 0.068 (unverified) | 0.37 |
| 9 | `cfg_d6cd` | timeframe=1min, anchor=mid, gap_min=0.1, gap_max=none, gap_loc=inside, entry=conf15, target=full, stop=atr0.25, exit=eod, side=short | 77/0/4/34 | 115 | 5.9% | 1.2% | 0.85 | -1.5% | 281 | 1.56 | 1.6% | 52.4 | 4/4 | 0.75 | 0.18 | 0.67 | 4 | 3.3% | 0.44 | 0.55 | 5.0% | 4.0% | 6.9% | 5.4%/4.1% | 4.1 (interpolated) | pass | 0.082 (unverified) | 0.22 |
| 10 | `cfg_6274` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=conf5, target=none, stop=ext, exit=60m, side=both | 0/70/0/63 | 133 | 6.4% | 1.3% | 0.78 | -1.5% | 392 | 1.52 | 1.0% | 61.9 | 4/4 | 1.00 | 0.43 | 0.35 | 5 | 3.5% | 0.46 | 0.78 | 5.3% | 4.2% | 6.1% | 5.8%/4.4% | 3.7 (interpolated) | pass | 0.042 (unverified) | 0.80 |
| 11 | `cfg_415e` | timeframe=1min, anchor=pc, gap_min=0.4, gap_max=1.0, gap_loc=outside, entry=conf5, target=half, stop=ext, exit=eod, side=both | 66/0/0/64 | 130 | 5.5% | 1.1% | 0.76 | -1.4% | 430 | 1.50 | 0.8% | 60.5 | 4/4 | 1.00 | 0.27 | 0.49 | 4 | 1.8% | 0.67 | 0.80 | 4.2% | 2.9% | 5.2% | 4.7%/3.5% | 3.3 (interpolated) | pass | 0.039 (unverified) | 0.89 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 0.2% / 0.16 / 21 | 1.3% / 1.20 / 33 | 1.9% / 0.85 / 35 | 0.2% / 0.33 / 20 | 3.6% / 2.16 / 21 |
| 2 | 0.4% / 0.27 / 21 | 2.5% / 1.27 / 34 | 2.1% / 0.90 / 35 | 0.4% / 0.46 / 22 | 4.2% / 1.37 / 21 |
| 3 | 0.2% / 0.16 / 21 | 2.9% / 1.36 / 34 | 1.7% / 0.74 / 35 | 1.3% / 0.79 / 22 | 5.3% / 1.36 / 21 |
| 4 | 1.0% / 0.43 / 32 | 2.4% / 1.21 / 22 | 3.9% / 1.83 / 24 | -0.1% / -0.09 / 25 | 1.8% / 0.67 / 28 |
| 5 | 0.6% / 0.38 / 27 | -0.2% / -0.28 / 18 | 2.0% / 1.52 / 19 | 0.8% / 0.72 / 30 | 2.5% / 1.49 / 21 |
| 6 | 0.8% / 0.55 / 24 | 3.5% / 1.59 / 35 | -0.2% / -0.08 / 45 | 0.3% / 0.21 / 27 | 5.8% / 1.46 / 27 |
| 7 | 1.5% / 0.89 / 24 | 3.1% / 1.52 / 35 | 0.2% / 0.09 / 45 | -0.4% / -0.38 / 27 | 4.8% / 1.43 / 27 |
| 8 | 0.7% / 0.55 / 24 | 1.6% / 1.43 / 34 | 1.4% / 0.61 / 45 | -0.6% / -0.76 / 25 | 4.0% / 1.87 / 27 |
| 9 | 0.6% / 0.38 / 27 | -0.2% / -0.28 / 18 | 2.0% / 1.52 / 19 | 0.8% / 0.72 / 30 | 2.5% / 1.49 / 21 |
| 10 | 0.2% / 0.22 / 21 | 0.9% / 0.78 / 34 | 1.6% / 0.74 / 35 | 0.6% / 0.66 / 22 | 2.8% / 1.33 / 21 |
| 11 | 0.2% / 0.16 / 21 | 1.5% / 1.35 / 33 | -0.1% / -0.03 / 35 | 0.3% / 0.44 / 20 | 3.6% / 2.17 / 21 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_04ec` | 3 | 0.85 | 0.87/0.92 | 0.74/0.79 |
| 1 | `cfg_0527` | 2 | 1.00 | 1.00/1.00 | 1.00/1.00 |
| 2 | `cfg_0b40` | 4 | 0.83 | 0.82/0.93 | 0.61/0.79 |
| 3 | `cfg_415e` | 1 | n/a | n/a/n/a | n/a/n/a |
| 4 | `cfg_42ba` | 3 | 0.89 | 0.79/0.86 | 0.40/0.61 |
| 5 | `cfg_6274` | 1 | n/a | n/a/n/a | n/a/n/a |
| 6 | `cfg_815a` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 8.541e-04 over 11664 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 672.0, participation ratio 26.8, 95%-variance components 186 (rank bound T = 1259); raw grid 11664; raw + known prior 193284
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

- Entry bars are 1-minute ALL-HOURS bars anchored at 18:00 NY (a bar is a day-session bar only if its minute is); the gap, prior-session levels, ATR, entries, stops, targets and the time exit use the day-session bars only, and trading happens in the day session only.
- Gap: O = the session's first day-session open; anchor = the previous session's last day-session close (pc) or the midpoint of its day-session range (mid, the control); G = O - anchor; size = |G| / ATR, ATR = the mean true range of the 14 previous day sessions. Fade side = -sign(G).
- No session trades until 15 day sessions exist (the ATR); the first session after a contract roll (price_adjustment changed) is skipped.
- Setup filters: gap_min <= size <= gap_max, gap location (open inside / outside the previous day-session range), side. Entry: decision at the first 1-minute bar (open), at the close of the first 5 / 15-minute bracket only if it is back toward the anchor (conf), or at the first 1-minute close beyond the 15-minute opening range in the fade direction by 45 minutes after the open (brk); fill at the next bar's open. At most one trade per session.
- Exits: stop (one tick beyond the session extreme up to the decision, or the fill -/+ 0.25 / 0.5 ATR) live inside every bar, fills at the worse of open and stop with stop slippage; target (half the gap or the anchor) as a resting limit needing a 1-tick trade-through, fills at the better of open and target, a bar touching both is a stop; time exit at the open of the first bar at / after 60 or 120 minutes after the open; otherwise the session's last day-session bar close.
- Long and short: P&L = side x (exit fill - entry fill) x quantity - commissions; 1 tick of slippage on every fill; sizing is the mean-reversion funnel's (as many whole contracts as equity covers at full contract value, unlevered, compounding).
- Every config's trades are re-derived by an independent bar-by-bar reference loop (src/experiments/gf_integrity.py, with its own ATR and prior-session levels from raw bars) and must match exactly; the look-ahead truncation test covers the ATR and the levels.
- Sharpe: daily session-close mark-to-market returns over every trading day (flat days = 0), sqrt(252) annualization, rf = 0, idle cash earns 0.
- Look-ahead truncation test: 40 sampled configs x 3 cut points, failures: 0

## Futures data and execution

- Data: Databento GLBX.MDP3 ohlcv-1m continuous front month by volume (<ROOT>.v.0), built by scripts/build_futures_data.py.
- Rolls: difference back-adjusted at each instrument change (Databento rolls at 00:00 UTC; the 1-minute step there is taken as the roll spread). Point moves are preserved; pre-roll price levels are not real traded prices.
- Session: trades only in each root's day session (src/data/futures.py SESSIONS: NYSE 09:30-16:00 NY for equity indexes, 09:00-14:30 NY for crude, 08:20-13:30 NY for gold, 08:20-15:00 NY for FX and Treasuries; sessions under 5% of normal volume are skipped), on NYSE trading days. The gap, the prior-session levels and the ATR use the day-session bars only.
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
- Gaps are measured on back-adjusted prices; the roll session itself is skipped, so no gap spans a contract change. The day-session close (16:00 NY for the indexes) is not the exchange settlement price.
- Sizing ignores the stop distance (full equity per trade, as in the other families), so the stops change the exit, not the position size.
