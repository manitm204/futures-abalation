# Fibonacci Retracement Pullback on Futures (intraday, long and short)

A Fibonacci retracement pullback, built from the research report `../reports/Fibonacci trading strategies.md`
(2026-12-03) as the report's "core pullback engine": after a price leg, wait for the first pullback to a
retracement level and trade back in the leg's direction. The grid runs every Fibonacci level next to placebo
(non-Fibonacci) levels through identical code, so the results answer whether the ratio itself matters. The
folder was cloned from `../linreg-trendlines-backtest/` on 2026-12-03 and uses the same funnel, thresholds,
data splits and costs.

What is new:
- the base strategy (`src/strategies/fibonacci/`):
  - `config.py`: rules and axes
  - `backtest.py`: the leg tables (pivot / overnight / prior day session), filters and the simulator
    (bars and sessions are the Trendline Hedge's `THData`; the VWAP is the Linreg & Trendlines port)
- its grid (`src/experiments/fb_grid.py`) and integrity checks (`src/experiments/fb_integrity.py`)
- its stage-4 local moves and perturbations (`local_perturbations_fb`, `perturbations_fb` in
  `src/experiments/funnel_robustness.py`) and its lattice (`LATTICE_FB_V1`)
- `scripts/run_fb_funnel.py`, `scripts/run_fb_random_benchmark.py` and `scripts/export_results_json.py`
- `pine/SOURCES.md`: where the rules come from (no TradingView script is ported)

Results go to `../futures-results/fibonacci/index.html`.

**This is a research tool.** Nothing here establishes or implies that any strategy is profitable.

## Rules (v1)

The full statement is in `src/strategies/fibonacci/config.py` and `backtest.py`. Long shown; shorts mirror
every rule. One position at a time, one trade per leg.

1. **Leg** (anchor axis), known causally:
   - **5- / 10-bar pivots:** the last confirmed pivot low → the highest high since it, built when a pivot
     high confirms (5 or 10 bars after the pivot bar). The low must not have been undercut and the leg
     must be ≥ 2 × ATR(14).
   - **Overnight:** the Globex range from 18:00 ET to the day-session open, live from the open.
   - **Prior day session:** the previous day session's range (dropped if the overnight already broke it).
   - Up-leg if the high came after the low, otherwise a down-leg. A newer leg replaces the old one.
2. **Level** P = H − level × (H − L). First touch only: price must not have reached P since the leg's high.
   The order is cancelled once price trades above H.
3. **Entry trigger:**
   - **limit:** fill when a bar trades 1 tick through P, at P or a better open;
   - **close:** a bar touches P and closes back above it; buy at the next bar's open.
4. **Trend filter:** none, close above EMA(200), or close above the session VWAP (judged at the bar before
   the fill).
5. **Stop:** the leg origin L, P − 0.25 leg, or entry − 1.5 × ATR(14); live inside each bar.
6. **Target:** H, the 1.272 or 1.618 extension, or 2R. A limit that needs a 1-tick trade-through, never on
   a limit entry's own fill bar.
7. **Shared:** entries from the day-session open until 30 minutes before the close; flat at the day
   session's last close; a bar that hits both the stop and the target counts as a stop.

**Bars.** Legs, ATR, EMA and VWAP run on all-hours bars (the overnight anchor needs the Globex bars).
Trading is day-session only, like every other family.

**Sizing and costs** are the same as the other futures families: unlevered whole contracts, $2.50 per
contract per side, 1 tick of slippage per side (also on the limit entry and the target).

## v1 grid (5,184 configs per market)

| axis | values |
|---|---|
| bar size | 5m, 15m |
| leg (anchor) | 5-bar pivots, 10-bar pivots, overnight range, prior day session |
| level | **0.382**, 0.45, **0.5**, 0.55, **0.618**, 0.66, **0.705**, 0.73, **0.786** |
| entry trigger | limit at level, close back over level |
| trend filter | none, EMA 200 side, session VWAP side |
| stop | leg origin, 0.25 leg past level, 1.5 ATR |
| target | swing extreme, 1.272 ext, 1.618 ext, 2R |

Bold levels are Fibonacci (0.705 is ICT's OTE; 0.5 is Dow Theory, usually drawn with them); the others are
placebos. Every axis applies to every config.

**Stage-4 local test.** Nudges the level ±0.03, the pivot length ±20%, a leg stop ±0.1 leg or an ATR stop
±0.5, and an extension target ±0.1 leg or an R target ±0.5R. A level that only works at its exact ratio
fails here.

## Running

`data` and `.venv` are symlinks to `../mean-reversion-backtest/`. Large runs go through
`systemd-run --user` (see `runs/funnel/run_fb_v1.sh`).

```bash
PYTHONPATH=. .venv/bin/python scripts/run_fb_funnel.py develop  --experiment-id fb_nq_v1 --config configs/funnel/fb_funnel_nq_v1.yaml --n-workers 6
PYTHONPATH=. .venv/bin/python scripts/run_fb_funnel.py validate --experiment-id fb_nq_v1 --config configs/funnel/fb_funnel_nq_v1.yaml
PYTHONPATH=. .venv/bin/python scripts/run_fb_random_benchmark.py --experiment-id fb_nq_v1 --config configs/funnel/fb_funnel_nq_v1.yaml
PYTHONPATH=. .venv/bin/python scripts/export_results_json.py --experiment-id fb_nq_v1 --config configs/funnel/fb_funnel_nq_v1.yaml
python ../futures-results/build.py        # writes ../futures-results/fibonacci/index.html
PYTHONPATH=. .venv/bin/python scripts/run_fb_funnel.py final-test --manifest runs/funnel/fb_nq_v1/selection_manifest.json \
    --config configs/funnel/fb_funnel_nq_v1.yaml --confirm-holdout-access
```

- `develop` reads 2018–2022 only and freezes the representatives.
- `validate` scores the frozen set on 2023–2024.
- The luck test places random intraday trades of the same lengths and checks whether the signals beat them.
- `final-test` touches 2025+ only with explicit confirmation. Every data access is recorded in
  `runs/funnel/data_access_ledger.jsonl`.

**Another market** needs a copy of `configs/funnel/fb_funnel_nq_v1.yaml` with `symbol`, `seed`,
`transfer_symbol` and the `data_history` notes changed. Then run
`SYMS="es" bash runs/funnel/run_fb_v1.sh` through `systemd-run --user`.

## Tests

```bash
PYTHONPATH=. .venv/bin/python -m pytest -q tests/unit/test_fibonacci.py
```

They check:
- the grid size;
- the pivot legs against a literal bar-by-bar loop, and the overnight / prior-day legs against their ranges;
- the simulator against the reference loop for every anchor, trigger, trend filter, stop and target;
- the limit and close fill rules, tampered trades being caught, look-ahead truncation and the stress knobs;
- the stage-4 local moves.

The simulator is checked on every config of a run by the bar-by-bar reference loop in
`src/experiments/fb_integrity.py`, and on a sample by the look-ahead truncation test. The Linreg &
Trendlines, Trendline Hedge and other shared tests from the clone still live in `tests/`
(`tests/unit/test_donchian_futures.py` needs a Donchian YAML this folder doesn't carry, as in the source folder).
