# Trendline Hedge on Futures (intraday)

A two-setup trendline strategy from a video, built for NQ on 5-minute bars. This project reproduces it
from the indicators' public Pine source and screens a grid of its settings on CME futures. It was cloned
from `../ma-crossover-futures-backtest/` on 2026-12-01 and uses the same funnel, thresholds, data splits
and costs.

What is new:
- the base strategy (`src/strategies/trendline_hedge/`):
  - `pine.py`: TradingView built-ins (rma, ema, rsi, atr, pivots)
  - `indicators.py`: the four indicator ports
  - `config.py`: rules and axes
  - `backtest.py`: bars, signals and the simulator
- its grid (`src/experiments/th_grid.py`) and integrity checks (`src/experiments/th_integrity.py`)
- its stage-4 local moves and perturbations (`local_perturbations_th`, `perturbations_th` in
  `src/experiments/funnel_robustness.py`)
- `scripts/run_th_funnel.py`, `scripts/run_th_random_benchmark.py` and `scripts/export_results_json.py`
- `pine/SOURCES.md`: which scripts were ported, their versions, and what had to be assumed

Results go to `../futures-results/trendline hedge/index.html`.

**This is a research tool.** Nothing here establishes or implies that any strategy is profitable.

## Rules (v1)

The full statement is in `src/strategies/trendline_hedge/config.py` and `backtest.py`. The two setups
share one account and hold one position at a time.

1. **Two-Way Trendline** (long or short):
   - **Entry:** a "Crossed & Closed" alert of Simple Auto Trend Lines (ire0n). A close through a falling
     resistance line goes long; a close through a rising support line goes short.
   - **Filters:** the last closed 1h RSI-trendline signal (OskarGallard) agrees, and the Chandelier Exit
     (everget, ATR 22) direction agrees.
   - **Window:** fills in the first `tw_cutoff` minutes of the day session.
   - **Exit:** the Chandelier flips, at the next open.
2. **Donchian Trendline** (long only):
   - **Entry:** the close crosses the falling upper line of zard96's Donchian trendlines.
   - **Filters:** the last closed 15m EMA(38) > EMA(62) (`dn_trend`), and the close is above the
     EMA(200).
   - **Window:** fills until 30 minutes before the session close.
   - **Exit:** the close crosses under the midpoint or the rising lower line (or the midpoint only),
     at the next open.
3. **Shared:**
   - Decisions are made at a bar's close and filled at the next bar's open.
   - Donchian wins a same-bar tie.
   - Optional ATR(14) stop, live inside each bar.
   - Flat at the day session's last close.

**Bars.** Indicators run on all-hours bars (the full CME session, anchored at 18:00 NY as on
TradingView), because the video read its indicators off such a chart. Trading is day-session only, like
every other family.

**Windows on other markets.** The video's NQ clock windows (09:30–11:30, 09:30–15:30) are restated as
minutes from each market's day-session open and to its close.

**Sizing and costs** are the same as the other futures families: unlevered whole contracts, $2.50 per
contract per side, 1 tick of slippage per side.

## v1 grid (2,880 configs per market)

| axis | values |
|---|---|
| bar size | 5m, 15m |
| setups | both, Two-Way only, Donchian only |
| Two-Way sides | long + short, long only |
| 1h RSI filter | RSI trendline, off |
| Chandelier multiple | 2, 3, 4 × ATR |
| Two-Way window | 60, 120, 180 minutes after the open |
| Donchian length | 40, 60, 80 bars |
| 15m EMA trend filter | on, off |
| Donchian exit | midpoint or lower line, midpoint only |
| stop | none, 1.5, 2.5 × ATR(14) |

Settings a setup doesn't use are pinned, so the grid has no duplicate backtests:
- both setups: 2,592
- Two-Way only: 216
- Donchian only: 72

The axes come from an earlier single-change study of the video rules on NQ 2018–2022. That study is
listed in the YAML's `research_history`, so NQ's development years are not fresh for this grid.

**Stage-4 local test.** It nudges the grid settings and also two of the video's fixed settings:
the trendline pivot strength (5 → 4 / 6) and the Donchian slope (0.03 → 0.02 / 0.04).

## Running

`data` and `.venv` are symlinks to `../mean-reversion-backtest/`. Large runs go through
`systemd-run --user` (see `runs/funnel/run_th_v1.sh`).

```bash
PYTHONPATH=. .venv/bin/python scripts/run_th_funnel.py develop  --experiment-id th_nq_v1 --config configs/funnel/th_funnel_nq_v1.yaml --n-workers 8
PYTHONPATH=. .venv/bin/python scripts/run_th_funnel.py validate --experiment-id th_nq_v1 --config configs/funnel/th_funnel_nq_v1.yaml
PYTHONPATH=. .venv/bin/python scripts/run_th_random_benchmark.py --experiment-id th_nq_v1 --config configs/funnel/th_funnel_nq_v1.yaml
PYTHONPATH=. .venv/bin/python scripts/export_results_json.py --experiment-id th_nq_v1 --config configs/funnel/th_funnel_nq_v1.yaml
python ../futures-results/build.py        # writes ../futures-results/trendline hedge/index.html
PYTHONPATH=. .venv/bin/python scripts/run_th_funnel.py final-test --manifest runs/funnel/th_nq_v1/selection_manifest.json \
    --config configs/funnel/th_funnel_nq_v1.yaml --confirm-holdout-access
```

- `develop` reads 2018–2022 only and freezes the representatives.
- `validate` scores the frozen set on 2023–2024.
- The luck test places random intraday trades of the same lengths and checks whether the trendline
  signals beat them.
- `final-test` touches 2025+ only with explicit confirmation. Every data access is recorded in
  `runs/funnel/data_access_ledger.jsonl`.

**Another market** needs a copy of `configs/funnel/th_funnel_nq_v1.yaml` with these fields changed:
- `symbol`, `seed` and `transfer_symbol`
- the `data_history` notes

Then run `SYMS="es rty" bash runs/funnel/run_th_v1.sh` through `systemd-run --user`.

## Tests

```bash
PYTHONPATH=. .venv/bin/python -m pytest -q tests/unit/test_trendline_hedge.py
```

They cover:
- the grid size and pinning
- the local moves
- next-bar fills, the pre-open fill, the windows, the session close, the same-bar tie, exit-bar
  blocking and stops
- the simulator against the bar-by-bar reference loop on random signals
- the integrity checks on tampered trades
- look-ahead truncation
- hand-worked examples of the Pine ports

The shared tests from the clone still live in `tests/`. Ten Donchian tests
(`tests/unit/test_donchian_futures.py`) already erred in `../ma-crossover-futures-backtest/` and are
unchanged here.
