# Screening funnel -- lt_ym_v1 (development stages only)

- Code: `b787b43e4447` (dirty working tree: True, diff sha256 `7077d5e06d4f`)
- Config: `configs/funnel/lt_funnel_ym_v1.yaml` sha256 `260c75e85dd85361`; seed 2026120215
- Data loaded: 2018-01-02 .. 2022-12-30 (phase end 2022-12-31); available endpoint per manifest: {'YM': '2026-10-16', 'ES': '2026-10-16'}
- Frozen manifest sha256: `16a19cc347550df0` (7 candidates)

## Data history (not untouched)

- Validation 2023-2024 previously used for selection: **True** -- No Linreg & Trendlines config has been scored on YM futures. YM 2023-2024 gated other families (Trendline Hedge v2, MA crossover v1, Donchian v2, mean reversion and more), and the researcher has read those results; the GC/NQ/ES Linreg & Trendlines results (incl. the ES and NQ 2025+ holdout) were read before this run. Treated as used for selection.
- Holdout 2025+ previously inspected: **False** -- No Linreg & Trendlines metrics have been computed on YM futures 2025+. The ES and NQ Linreg & Trendlines holdouts were read on 2026-12-03, and other families were scored on YM 2025+, so the researcher has seen how that period treated intraday trend following.

## Survivor counts

| Stage | Kind | Evaluated | Passed | Hard reject | Insufficient evidence | Deduplicated | With warnings | % of universe | % of previous | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 universe | universe | 2808 | 2808 |  |  |  |  | 100.00 | 100.00 |  |
| 1 backtest integrity | hard_gate | 2808 | 2808 | 0 | 0 |  | 0 | 100.00 | 100.00 |  |
| 2 trade count & coverage | hard_gate | 2808 | 2802 | 6 | 0 |  | 2784 | 99.79 | 99.79 |  |
| 3 performance & risk | hard_gate | 2802 | 12 | 2790 | 0 |  | 0 | 0.43 | 0.43 |  |
| 4 parameter stability | hard_gate | 12 | 9 | 3 | 0 |  | 0 | 0.32 | 75.00 |  |
| 5 time stability | hard_gate | 9 | 9 | 0 | 0 |  | 5 | 0.32 | 100.00 |  |
| 6 deduplication | dedup | 9 | 7 |  |  | 2 |  | 0.25 | 77.78 | best 2 per cluster |
| 7 execution stress | hard_gate | 7 | 7 | 0 | 0 |  | 0 | 0.25 | 100.00 |  |
| 8 frozen validation | hard_gate |  |  |  |  |  |  |  |  | not run in `develop`; run the `validate` command on the frozen manifest |
| 9 DSR / transfer | diagnostic_only | 7 |  |  |  |  |  |  |  | diagnostic only: unverified: 7 |
| 10 final holdout | explicit_command |  |  |  |  |  |  |  |  | not run; `final-test` command only |

## Rejection reasons

| Stage:status:reason | Count |
|---|---:|
| s2:hard_reject:completed_trades | 6 |
| s3:hard_reject:max_drawdown | 4 |
| s3:hard_reject:net_return | 1101 |
| s3:hard_reject:sharpe | 2790 |
| s4:hard_reject:local_median_sharpe | 3 |

## Representatives (development ordering)

Annual figures are **in-sample diagnostics**, not out-of-sample tests.

| # | config | settings | signal/eod/stop exits | trades | net ret | CAGR | Sharpe | maxDD | DD days | PF | expo | turn/yr | nbr n/possible | nbr prof | nbr med SR | ctr-med | prof yrs | ex-best ret | best-yr contrib | top-k contrib | stress 1.5x | 2x | delay | miss med/p10 | BE mult | s7 | DSR (label) | ES dev SR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| 1 | `cfg_7a02` | timeframe=5min, setups=both, lr_length=100, lr_band=1.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=3.0 | 221/271/222 | 714 | 22.8% | 4.2% | 0.81 | -4.7% | 463 | 1.21 | 22.9% | 313.5 | 6/6 | 1.00 | 0.50 | 0.31 | 5 | 14.7% | 0.34 | 0.54 | 17.8% | 13.4% | 15.2% | 21.1%/16.2% | 3.8 (interpolated) | pass | 0.537 (unverified) | 0.34 |
| 2 | `cfg_a6c3` | timeframe=15min, setups=both, lr_length=200, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 215/294/341 | 850 | 25.2% | 4.6% | 0.80 | -5.0% | 213 | 1.19 | 23.3% | 377.1 | 5/5 | 1.00 | 0.64 | 0.15 | 5 | 12.0% | 0.51 | 0.76 | 19.4% | 15.0% | 23.0% | 22.9%/15.0% | 3.6 (interpolated) | pass | 0.525 (unverified) | 0.86 |
| 3 | `cfg_755b` | timeframe=15min, setups=both, lr_length=200, lr_band=3.0, tl_set=both, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=1.5 | 177/222/259 | 658 | 20.0% | 3.7% | 0.75 | -4.8% | 172 | 1.19 | 17.8% | 290.0 | 4/4 | 1.00 | 0.66 | 0.09 | 4 | 10.3% | 0.44 | 0.80 | 16.7% | 12.3% | 20.4% | 18.6%/13.1% | 3.9 (interpolated) | pass | 0.482 (unverified) | 0.53 |
| 4 | `cfg_f52f` | timeframe=15min, setups=both, lr_length=200, lr_band=2.0, tl_set=primary, vwap_filter=on, dn_filter=off, ce_mult=2.0, stop=3.0 | 298/255/45 | 598 | 22.3% | 4.1% | 0.77 | -4.2% | 185 | 1.22 | 19.2% | 263.7 | 6/6 | 1.00 | 0.49 | 0.28 | 5 | 12.9% | 0.38 | 0.79 | 18.5% | 15.8% | 28.5% | 20.9%/15.5% | 4.5 (interpolated) | pass | 0.500 (unverified) | 0.72 |
| 5 | `cfg_6e22` | timeframe=5min, setups=linreg, lr_length=50, lr_band=2.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=1.5 | 89/136/397 | 622 | 20.8% | 3.8% | 0.89 | -3.1% | 306 | 1.30 | 14.2% | 274.1 | 5/5 | 1.00 | 0.37 | 0.52 | 5 | 12.9% | 0.35 | 0.67 | 17.3% | 13.9% | 15.7% | 20.3%/16.0% | 4.1 (interpolated) | pass | 0.619 (unverified) | 0.66 |
| 6 | `cfg_fc0d` | timeframe=5min, setups=linreg, lr_length=50, lr_band=2.0, tl_set=both, vwap_filter=on, dn_filter=on, ce_mult=4.0, stop=1.5 | 87/135/393 | 615 | 19.6% | 3.7% | 0.83 | -3.1% | 306 | 1.28 | 14.0% | 270.9 | 5/5 | 1.00 | 0.38 | 0.46 | 5 | 13.5% | 0.29 | 0.71 | 15.8% | 12.8% | 15.7% | 19.1%/14.2% | 3.9 (interpolated) | pass | 0.564 (unverified) | 0.68 |
| 7 | `cfg_9344` | timeframe=5min, setups=both, lr_length=100, lr_band=3.0, tl_set=both, vwap_filter=off, dn_filter=on, ce_mult=4.0, stop=1.5 | 84/162/406 | 652 | 18.2% | 3.4% | 0.75 | -3.9% | 431 | 1.24 | 15.0% | 288.3 | 5/5 | 1.00 | 0.58 | 0.18 | 5 | 11.8% | 0.31 | 0.81 | 14.8% | 10.6% | 16.5% | 17.0%/12.4% | 3.6 (interpolated) | pass | 0.485 (unverified) | 0.58 |

### Per-year development slices (in-sample diagnostics)

| # | 2018 ret / SR / trades | 2019 ret / SR / trades | 2020 ret / SR / trades | 2021 ret / SR / trades | 2022 ret / SR / trades |
|---|---|---|---|---|---|
| 1 | 3.3% / 0.63 / 142 | 0.8% / 0.24 / 144 | 5.3% / 0.80 / 142 | 7.1% / 2.00 / 148 | 4.6% / 0.75 / 138 |
| 2 | 9.1% / 1.41 / 195 | 0.2% / 0.07 / 157 | 11.8% / 1.37 / 147 | 0.5% / 0.17 / 170 | 1.9% / 0.33 / 181 |
| 3 | 8.7% / 1.72 / 149 | 1.7% / 0.57 / 116 | 6.8% / 0.92 / 116 | -0.1% / -0.04 / 129 | 1.7% / 0.33 / 148 |
| 4 | 8.4% / 1.33 / 128 | 1.3% / 0.40 / 118 | 3.6% / 0.54 / 101 | 1.2% / 0.43 / 122 | 6.2% / 0.99 / 129 |
| 5 | 5.4% / 1.08 / 130 | 0.4% / 0.16 / 129 | 6.9% / 1.26 / 115 | 2.6% / 1.01 / 135 | 4.0% / 0.80 / 113 |
| 6 | 5.4% / 1.09 / 128 | 0.6% / 0.21 / 127 | 5.4% / 0.96 / 115 | 3.0% / 1.13 / 133 | 4.0% / 0.78 / 112 |
| 7 | 5.7% / 1.13 / 126 | 2.5% / 0.81 / 125 | 4.2% / 0.70 / 131 | 2.6% / 0.99 / 145 | 2.0% / 0.42 / 125 |

### Clusters

| cluster | rep | size | min pairwise monthly corr | rep daily corr (min/med) | rep trade overlap (min/med) |
|---:|---|---:|---:|---|---|
| 0 | `cfg_6e22` | 4 | 0.92 | 0.94/0.97 | 0.84/0.93 |
| 1 | `cfg_755b` | 1 | n/a | n/a/n/a | n/a/n/a |
| 2 | `cfg_7a02` | 1 | n/a | n/a/n/a | n/a/n/a |
| 3 | `cfg_9344` | 1 | n/a | n/a/n/a | n/a/n/a |
| 4 | `cfg_a6c3` | 1 | n/a | n/a/n/a | n/a/n/a |
| 5 | `cfg_f52f` | 1 | n/a | n/a/n/a | n/a/n/a |

Deduplication removes redundant candidates; it does not erase the search or make clusters independent trials.

## Stage 9 -- DSR audit (diagnostic, not a gate)

- Return frequency: daily (all Sharpe, SR*, variance in per-period daily units; annualized x sqrt(252) for display)
- Trial-Sharpe variance (per period): 2.970e-04 over 2808 configs (every development backtest in the full grid (not survivors))
- Effective trials: Li-Ji 231.0, participation ratio 5.4, 95%-variance components 66 (rank bound T = 1259); raw grid 2808; raw + known prior 109260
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
