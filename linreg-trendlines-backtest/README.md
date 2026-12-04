# Linreg & Trendlines on Futures (intraday, long only)

ParkF's "[_ParkF]Linreg & Trendlines" TradingView indicator turned into a long-only breakout strategy
(the user's brief, 2026-12-02: NQ, 5-minute bars). This project ports the indicator from its public
Pine source and screens a grid of settings around the brief's baseline on CME futures. It was cloned
from `../trendline-hedge-backtest/` on 2026-12-02 and uses the same funnel, thresholds, data splits and
costs.

What is new:
- the base strategy (`src/strategies/linreg_trendlines/`):
  - `indicators.py`: the regression channel, ParkF's trendlines, the session VWAP and the Donchian
    trendline state (the Chandelier and zard96's Donchian trendline are the Trendline Hedge ports)
  - `config.py`: rules and axes
  - `backtest.py`: signals and the simulator (bars and sessions are the Trendline Hedge's `THData`)
- its grid (`src/experiments/lt_grid.py`) and integrity checks (`src/experiments/lt_integrity.py`)
- its stage-4 local moves and perturbations (`local_perturbations_lt`, `perturbations_lt` in
  `src/experiments/funnel_robustness.py`) and its lattice (`LATTICE_LT_V1`)
- `scripts/run_lt_funnel.py`, `scripts/run_lt_random_benchmark.py` and `scripts/export_results_json.py`
- `pine/SOURCES.md`: which scripts were ported, their versions, and what had to be assumed

Results go to `../futures-results/linreg trendlines/index.html`.

**This is a research tool.** Nothing here establishes or implies that any strategy is profitable.

## Rules (v1 baseline)

The full statement is in `src/strategies/linreg_trendlines/config.py` and `backtest.py`. One position at
a time, long only.

1. **Entries** (either one):
   - **Regression break:** the close crosses above the upper 2σ band of the 100-bar linear regression
     channel on the close. The script draws the channel on the last bar only, so it is refitted at every
     bar close, as on a live chart.
   - **Trendline break:** the close crosses above a falling line through two consecutive swing highs
     of the script's primary (25-bar pivots) or secondary (10-bar pivots) trendlines.
2. **Filters:**
   - the close is above the session VWAP (hlc3, reset at the 18:00 ET Globex open);
   - the last closed 15m bar's Donchian-trendline signal (zard96, length 60) is bullish: its last event
     was a long entry, not an exit.
3. **Exit:** the close falls below the Chandelier long stop (highest close of 22 bars − 3 × ATR(22),
   everget), at the next bar's open.
4. **Shared:**
   - Decisions are made at a bar's close and filled at the next bar's open.
   - Entries fill from the day-session open until 30 minutes before the close.
   - Optional ATR(14) stop, live inside each bar.
   - Flat at the day session's last close.

**Bars.** Indicators run on all-hours bars (the full CME session, anchored at 18:00 NY as on
TradingView). Trading is day-session only, like every other family.

**Sizing and costs** are the same as the other futures families: unlevered whole contracts, $2.50 per
contract per side, 1 tick of slippage per side.

## v1 grid (2,808 configs per market)

| axis | values |
|---|---|
| bar size | **5m**, 15m |
| entries | **both**, regression only, trendline only |
| regression length | 50, **100**, 200 bars |
| regression band broken | 1, **2**, 3 σ |
| trendlines | **primary + secondary**, primary, secondary |
| session VWAP filter | **on**, off |
| 15m Donchian-trendline filter | **on**, off |
| Chandelier multiple | 2, **3**, 4 × ATR |
| stop | **none**, 1.5, 3 × ATR(14) |

Bold is the baseline. Settings an entry doesn't use are pinned, so the grid has no duplicate backtests:
- both entries: 1,944
- regression only: 648
- trendline only: 216

**Stage-4 local test.** It nudges the grid's numeric settings (regression length ±20%, band ±0.5σ,
Chandelier ±0.5, ATR stop ±0.5) and the script's fixed trendline pivot lengths (25 → 20 / 30,
10 → 8 / 12).

## Running

`data` and `.venv` are symlinks to `../mean-reversion-backtest/`. Large runs go through
`systemd-run --user` (see `runs/funnel/run_lt_v1.sh`).

```bash
PYTHONPATH=. .venv/bin/python scripts/run_lt_funnel.py develop  --experiment-id lt_nq_v1 --config configs/funnel/lt_funnel_nq_v1.yaml --n-workers 6
PYTHONPATH=. .venv/bin/python scripts/run_lt_funnel.py validate --experiment-id lt_nq_v1 --config configs/funnel/lt_funnel_nq_v1.yaml
PYTHONPATH=. .venv/bin/python scripts/run_lt_random_benchmark.py --experiment-id lt_nq_v1 --config configs/funnel/lt_funnel_nq_v1.yaml
PYTHONPATH=. .venv/bin/python scripts/export_results_json.py --experiment-id lt_nq_v1 --config configs/funnel/lt_funnel_nq_v1.yaml
python ../futures-results/build.py        # writes ../futures-results/linreg trendlines/index.html
PYTHONPATH=. .venv/bin/python scripts/run_lt_funnel.py final-test --manifest runs/funnel/lt_nq_v1/selection_manifest.json \
    --config configs/funnel/lt_funnel_nq_v1.yaml --confirm-holdout-access
```

- `develop` reads 2018–2022 only and freezes the representatives.
- `validate` scores the frozen set on 2023–2024.
- The luck test places random intraday trades of the same lengths and checks whether the signals beat them.
- `final-test` touches 2025+ only with explicit confirmation. Every data access is recorded in
  `runs/funnel/data_access_ledger.jsonl`.

**Another market** needs a copy of `configs/funnel/lt_funnel_nq_v1.yaml` with `symbol`, `seed`,
`transfer_symbol` and the `data_history` notes changed. Then run
`SYMS="es" bash runs/funnel/run_lt_v1.sh` through `systemd-run --user`.

## Tests

```bash
PYTHONPATH=. .venv/bin/python -m pytest -q tests/unit/test_linreg_trendlines.py
```

They check the ports against literal, bar-by-bar translations of the Pine source:
- the regression channel (`calcSlope` + `calcDev`)
- the trendline construction (`a_f_trendline`) and the line-break signal
- the session VWAP reset and the Donchian-trendline state
- the fast regression channel (running totals) against a direct per-window fit, and the long-stop-only
  Chandelier against the full Trendline Hedge port (bit-identical)

**Speed (2026-12-03).** The channel uses running totals instead of refitting every window (O(n) at
any length; near-perfect fits are refitted directly), and the Chandelier caches ATR(22) and the
22-bar highest close so only the stop ratchet reruns when the multiple changes. A jittered NQ 5m
backtest went from ~2.3 s to ~0.5 s; 90 sampled NQ backtests gave identical trades before and after.

The simulator is checked on every config of a run by the bar-by-bar reference loop in
`src/experiments/lt_integrity.py`, and on a sample by the look-ahead truncation test. The Trendline
Hedge and other shared tests from the clone still live in `tests/`.
