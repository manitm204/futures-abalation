# Moving-Average Crossover on Futures

The MA crossover was only ever tested on SPY/QQQ ETF bars (`../ma-crossover-backtest/`: ma_v1 60,000 and
ma_v2 248,832 configs, long only, held overnight). This project re-runs the idea on CME futures (ES and NQ)
with a deliberately wide grid, because the SPY optimum need not carry over. It was cloned from
`../donchian-breakout-backtest/` on 2026-11-30 and uses the same funnel, thresholds, data splits and costs.
What is new:
- the base strategy (`src/strategies/ma_futures/`) and the ADX feature (`src/features/adx.py`)
- its grid (`src/experiments/ma_grid.py`), integrity checks (`src/experiments/ma_integrity.py`)
- its stage-4 local moves and perturbations (`local_perturbations_ma`, `perturbations_ma`)
- a random-entry null model for overnight holds (`src/experiments/ma_random_entry.py`)
- `scripts/run_ma_funnel.py`, `scripts/run_ma_random_benchmark.py`, `scripts/export_results_json.py`

Results go to `../futures-results/ma crossover/index.html`.

**This is a research tool.** Nothing here establishes or implies that any strategy is profitable.

## Rules (v1)

See `src/strategies/ma_futures/config.py` and `backtest.py` for the full statement.

1. **Regime**: sign(fast MA − slow MA) of closes, both EMA or both SMA, over day-session bars across days.
   A run of bars with one regime is tradable only if it began with a real cross.
2. **Entry**: the first bar of a tradable run where the filters hold (direction, optional ADX(14) ≥ 20/30),
   decided on the close and filled at the next open.
3. **Holding style** (an axis):
   - `session`: flat at every session close and re-entered at the next open while the run lasts
     (Topstep-compatible); no new decision in the last 30 minutes except the last bar;
   - `overnight`: held until the cross back (the classic version).
4. **Exits**: cross back at the next open (long + short reverse there); optional ATR stop (1.5 / 3), live
   intrabar; a stop-out ends the run.

## v1 grid (5,184 configs per market)

| axis | values |
|---|---|
| bar size | 5m, 15m |
| MA type | EMA, SMA |
| fast | 2, 3, 5, 8, 13, 21 bars |
| slow | 34, 55, 89, 144, 233, 377 bars |
| direction | long, both |
| hold | session, overnight |
| stop | none, 1.5, 3 ATR |
| ADX filter | off, 20, 30 |

Notes: overnight Globex bars aren't in the data, so overnight positions take the gap at the next RTH open
and stops can't fire overnight; positions held across a roll earn the back-adjusted move with no roll cost.
A stop-and-reverse puts the exit and the next entry on the same bar, which the shared metrics count as an
"overlap" warning (not a gate) and as one extra bar of exposure.

## Running

`data` and `.venv` are symlinks to `../mean-reversion-backtest/`. Large runs go through
`systemd-run --user` (see `runs/funnel/run_ma_v1.sh`).

```bash
PYTHONPATH=. .venv/bin/python scripts/run_ma_funnel.py develop  --experiment-id ma_es_v1 --config configs/funnel/ma_funnel_es_v1.yaml --n-workers 8
PYTHONPATH=. .venv/bin/python scripts/run_ma_funnel.py validate --experiment-id ma_es_v1 --config configs/funnel/ma_funnel_es_v1.yaml
PYTHONPATH=. .venv/bin/python scripts/run_ma_random_benchmark.py --experiment-id ma_es_v1 --config configs/funnel/ma_funnel_es_v1.yaml
PYTHONPATH=. .venv/bin/python scripts/export_results_json.py --experiment-id ma_es_v1 --config configs/funnel/ma_funnel_es_v1.yaml
python ../futures-results/build.py        # writes ../futures-results/ma crossover/index.html
PYTHONPATH=. .venv/bin/python scripts/run_ma_funnel.py final-test --manifest runs/funnel/ma_es_v1/selection_manifest.json \
    --config configs/funnel/ma_funnel_es_v1.yaml --confirm-holdout-access
```

- `develop` reads 2018–2022 only and freezes the representatives.
- `validate` scores the frozen set on 2023–2024.
- The luck test places random intraday trades of the same lengths and checks whether the
  crossover signal beats them.
- `final-test` touches 2025+ only with explicit confirmation. Every data access is recorded in
  `runs/funnel/data_access_ledger.jsonl`.

## Tests

The shared tests from the Donchian clone still live in `tests/`; the MA family was checked with a smoke test (60 random configs, delay / missed-entry stress, look-ahead truncation) and a tamper test (dropped trade, late exits, better fills, early entry, flipped side all caught).
