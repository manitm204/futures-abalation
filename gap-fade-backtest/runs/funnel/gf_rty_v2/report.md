# Screening funnel -- gf_rty_v2 (development stages only)

- Code: `a8678d3211a9` (dirty working tree: True, diff sha256 `2ea3898df538`)
- Config: `configs/funnel/gf_funnel_rty_v2.yaml` sha256 `dfaff5507ac3185c`; seed 2026121306
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'RTY': '2026-10-16', 'ES': '2026-10-16'}
- Frozen manifest sha256: `070f6d09b3367311` (13 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- Gap-fade v1 (11,664 configs) was scored on RTY 2023-2024 and its validation passers chose this v2 grid, so a v2 validation pass is weak evidence: 2023-2024 is selection data for this run. RTY 2023-2024 also gated many other families and the researcher has read those results. Only the holdout can confirm a v2 result.
- Holdout 2025+ previously inspected: **False** -- No metrics of this gap-fade engine have been computed on RTY 2025+. Other families were scored there, so the researcher has seen how that period treated intraday trading.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 4608 | 4608 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 4608 | 4608 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 4608 | 924 | 3684 | 0 |  | 0 | 20.05 | 20.05 |  |
| 3 performance & risk | hard_gate | 924 | 25 | 899 | 0 |  | 0 | 0.54 | 2.71 |  |
| 4 parameter stability | hard_gate | 25 | 24 | 1 | 0 |  | 0 | 0.52 | 96.00 |  |
| 5 time stability | hard_gate | 24 | 24 | 0 | 0 |  | 20 | 0.52 | 100.00 |  |
| 6 deduplication | dedup | 24 | 13 |  |  | 11 |  | 0.28 | 54.17 | best 2 per cluster |
| 7 execution stress | hard_gate | 13 | 13 | 0 | 0 |  | 0 | 0.28 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 13 |  |  |  |  |  |  |  | diagnostic only: unverified: 13 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 3684 |
| s2:hard_reject:years_with_>=10_trades | 1848 |
| s3:hard_reject:net_return | 432 |
| s3:hard_reject:sharpe | 899 |
| s4:hard_reject:local_median_sharpe | 1 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | target/time/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_43eb` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=any, entry=conf15, stop=ext, side=long, filter=vol_lo, plan=none, exit=eod | 0/0/50/51 | 101 | 26.0% | 4.7% | 1.06 | -4.7% | 176 | 2.04 | 4.4% | 46.3 | 6/6 | 1.00 | 0.91 | 0.15 | 4 | 13.2% | 0.47 | 0.68 | 25.1% | 24.0% | 23.2% | 22.8%/17.4% | 14.6 (interpolated) | pass | 0.403 (unverified) | 0.41 |
| 2 | `cfg_4663` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=any, entry=conf10, stop=ext, side=long, filter=vol_lo, plan=none, exit=eod | 0/0/44/57 | 101 | 21.5% | 4.0% | 0.94 | -6.0% | 214 | 1.90 | 4.0% | 46.0 | 5/5 | 1.00 | 0.78 | 0.17 | 4 | 9.9% | 0.51 | 0.78 | 20.6% | 19.4% | 22.2% | 19.5%/15.3% | 12.8 (interpolated) | pass | 0.275 (unverified) | 0.30 |
| 3 | `cfg_e763` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=any, entry=conf15, stop=ext, side=long, filter=vol_lo, plan=trail, exit=eod | 0/0/4/110 | 114 | 13.8% | 2.6% | 0.96 | -4.5% | 176 | 1.67 | 1.9% | 52.0 | 5/5 | 1.00 | 0.81 | 0.16 | 4 | 7.1% | 0.49 | 0.59 | 12.6% | 11.7% | 10.5% | 12.7%/9.0% | 7.7 (interpolated) | pass | 0.330 (unverified) | 0.36 |
| 4 | `cfg_af53` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=any, entry=conf15, stop=gap1, side=long, filter=vol_lo, plan=none, exit=eod | 0/0/71/30 | 101 | 24.5% | 4.5% | 0.94 | -6.6% | 190 | 1.74 | 6.1% | 46.3 | 6/6 | 1.00 | 0.82 | 0.12 | 4 | 9.0% | 0.63 | 0.73 | 23.5% | 22.8% | 22.6% | 22.3%/17.1% | 14.2 (interpolated) | pass | 0.295 (unverified) | 0.16 |
| 5 | `cfg_c46e` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=any, entry=conf15, stop=ext, side=long, filter=vol_lo, plan=trail, exit=eod | 0/0/4/97 | 101 | 12.3% | 2.3% | 0.90 | -4.1% | 189 | 1.67 | 1.7% | 46.1 | 6/6 | 1.00 | 0.74 | 0.16 | 4 | 6.4% | 0.48 | 0.65 | 11.4% | 10.4% | 8.9% | 11.0%/7.6% | 7.8 (interpolated) | pass | 0.275 (unverified) | 0.51 |
| 6 | `cfg_4b89` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=any, entry=conf15, stop=atr0.25, side=long, filter=vol_lo, plan=trail, exit=60m | 0/54/0/60 | 114 | 9.5% | 1.8% | 0.82 | -3.6% | 312 | 1.49 | 0.8% | 51.7 | 6/6 | 1.00 | 0.74 | 0.08 | 4 | 5.1% | 0.47 | 0.64 | 8.4% | 7.4% | 10.9% | 8.4%/5.9% | 5.8 (interpolated) | pass | 0.232 (unverified) | -0.68 |
| 7 | `cfg_7814` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=any, entry=conf10, stop=atr0.25, side=long, filter=vol_lo, plan=none, exit=eod | 0/0/44/57 | 101 | 17.7% | 3.3% | 0.78 | -6.5% | 223 | 1.65 | 3.9% | 45.8 | 6/6 | 1.00 | 0.83 | -0.06 | 4 | 8.3% | 0.53 | 0.94 | 17.0% | 15.5% | 17.4% | 15.8%/11.0% | 10.6 (interpolated) | pass | 0.150 (unverified) | 0.10 |
| 8 | `cfg_dd7c` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=any, entry=conf15, stop=atr0.25, side=long, filter=vol_lo, plan=trail, exit=60m | 0/48/0/53 | 101 | 8.2% | 1.6% | 0.75 | -2.9% | 312 | 1.49 | 0.7% | 45.8 | 7/7 | 1.00 | 0.72 | 0.03 | 4 | 4.2% | 0.49 | 0.72 | 7.2% | 6.2% | 9.6% | 7.6%/6.1% | 5.7 (interpolated) | pass | 0.192 (unverified) | -0.59 |
| 9 | `cfg_1f81` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=any, entry=brk15, stop=atr0.25, side=long, filter=on_in, plan=trail, exit=60m | 0/67/0/42 | 109 | 7.5% | 1.5% | 0.79 | -2.5% | 445 | 1.58 | 0.6% | 49.5 | 5/5 | 1.00 | 0.64 | 0.15 | 3 | 0.8% | 0.89 | 0.77 | 6.4% | 5.4% | 4.9% | 6.9%/5.2% | 4.7 (interpolated) | pass | 0.184 (unverified) | -0.22 |
| 10 | `cfg_cb6c` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=inside, entry=brk15, stop=ext, side=long, filter=none, plan=trail, exit=60m | 0/90/0/34 | 124 | 8.4% | 1.6% | 0.84 | -1.7% | 388 | 1.58 | 0.8% | 55.7 | 4/4 | 1.00 | 0.47 | 0.37 | 4 | 2.2% | 0.72 | 0.72 | 7.2% | 6.0% | 5.9% | 7.9%/6.0% | 4.7 (interpolated) | pass | 0.224 (unverified) | 0.10 |
| 11 | `cfg_a28a` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=inside, entry=brk15, stop=gap1, side=long, filter=no_mon, plan=trail, exit=60m | 0/76/0/25 | 101 | 7.8% | 1.5% | 0.84 | -1.9% | 410 | 1.67 | 0.7% | 45.3 | 4/4 | 1.00 | 0.39 | 0.45 | 4 | 2.3% | 0.70 | 0.76 | 6.8% | 6.0% | 5.5% | 7.1%/5.4% | 5.4 (interpolated) | pass | 0.214 (unverified) | -0.06 |
| 12 | `cfg_ef43` | timeframe=1min, anchor=pc, gap_min=0.05, gap_loc=any, entry=brk15, stop=ext, side=long, filter=on_in, plan=trail, exit=60m | 0/75/0/34 | 109 | 7.6% | 1.5% | 0.79 | -2.7% | 445 | 1.59 | 0.7% | 49.4 | 4/4 | 1.00 | 0.64 | 0.15 | 3 | 0.8% | 0.89 | 0.76 | 6.8% | 5.6% | 5.5% | 7.0%/5.6% | 4.8 (interpolated) | pass | 0.192 (unverified) | -0.15 |
| 13 | `cfg_8d9e` | timeframe=1min, anchor=pc, gap_min=0.1, gap_loc=inside, entry=conf15, stop=ext, side=long, filter=none, plan=none, exit=eod | 0/0/47/53 | 100 | 16.9% | 3.2% | 0.90 | -4.7% | 157 | 1.69 | 4.1% | 45.4 | 6/6 | 1.00 | 0.67 | 0.23 | 4 | 11.4% | 0.30 | 0.67 | 16.1% | 14.9% | 15.9% | 15.5%/11.6% | 10.0 (interpolated) | pass | 0.274 (unverified) | -0.30 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 1.8% / 1.06 / 14 | 5.3% / 1.84 / 20 | 11.3% / 1.82 / 20 | -1.5% / -0.52 / 17 | 7.2% / 1.07 / 30 |
| 2 | 1.3% / 0.85 / 13 | 2.8% / 1.10 / 25 | 10.6% / 1.74 / 20 | -2.4% / -0.77 / 18 | 8.2% / 1.32 / 25 |
| 3 | 2.7% / 1.58 / 15 | 4.7% / 1.90 / 25 | 6.2% / 1.91 / 21 | -0.4% / -0.15 / 20 | 0.0% / 0.03 / 33 |
| 4 | 1.5% / 0.83 / 14 | 7.1% / 2.44 / 20 | 14.3% / 2.22 / 20 | -4.5% / -1.29 / 17 | 5.0% / 0.70 / 30 |
| 5 | 2.6% / 1.55 / 14 | 3.7% / 1.57 / 20 | 5.6% / 1.76 / 20 | -1.0% / -0.44 / 17 | 0.9% / 0.29 / 30 |
| 6 | 2.3% / 2.05 / 15 | 4.0% / 2.44 / 25 | 4.2% / 1.54 / 21 | -1.4% / -0.70 / 20 | 0.2% / 0.07 / 33 |
| 7 | 0.8% / 0.50 / 13 | 2.7% / 1.03 / 25 | 9.0% / 1.47 / 20 | -4.1% / -1.48 / 18 | 8.7% / 1.34 / 25 |
| 8 | 2.1% / 1.92 / 14 | 2.4% / 1.87 / 20 | 3.8% / 1.43 / 20 | -1.7% / -1.01 / 17 | 1.3% / 0.44 / 30 |
| 9 | -0.4% / -0.25 / 24 | 0.6% / 0.50 / 19 | 6.7% / 2.28 / 29 | -1.7% / -1.32 / 18 | 2.3% / 1.20 / 19 |
| 10 | -1.4% / -0.92 / 27 | 1.6% / 0.97 / 34 | 6.0% / 2.23 / 21 | 0.0% / 0.03 / 17 | 2.0% / 1.07 / 25 |
| 11 | -1.7% / -1.14 / 24 | 2.2% / 1.42 / 27 | 5.4% / 2.07 / 18 | 0.6% / 0.38 / 14 | 1.2% / 0.69 / 18 |
| 12 | -0.3% / -0.20 / 24 | 0.7% / 0.51 / 19 | 6.8% / 2.30 / 29 | -2.0% / -1.36 / 18 | 2.5% / 1.33 / 19 |
| 13 | 2.3% / 0.75 / 23 | 4.9% / 1.77 / 22 | 4.5% / 1.16 / 18 | -0.0% / -0.01 / 17 | 4.3% / 0.89 / 20 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_1f81` | 2 | 0.99 | 0.98/0.98 | 0.92/0.92 |
| 1 | `cfg_43eb` | 6 | 0.86 | 0.90/0.93 | 0.66/0.72 |
| 2 | `cfg_e763` | 5 | 0.81 | 0.86/0.89 | 0.61/0.70 |
| 3 | `cfg_4663` | 3 | 0.89 | 0.91/0.93 | 0.69/0.74 |
| 4 | `cfg_4b89` | 3 | 0.95 | 0.94/0.95 | 0.88/0.89 |
| 5 | `cfg_8d9e` | 1 | n/a | n/a/n/a | n/a/n/a |
| 6 | `cfg_cb6c` | 4 | 0.94 | 0.94/0.94 | 0.79/0.81 |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 6.244e-04 over 4608 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 289.0, participation ratio 16.9, 95%-variance components 88 (rank bound T = 1259); raw grid 4608; raw + known prior 187524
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
