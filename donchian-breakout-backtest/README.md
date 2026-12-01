# Donchian Channel Breakout on Futures (intraday)

The Donchian channel breakout was the first family tested in this repo, but only on SPY/QQQ ETF
bars, before the futures data existed (`../channel-breakout-backtest/`: the `donchian_v1` ablation,
3,888 configs, and the `channel_v1` / `funnel_v1-v4` grid, 24,576 configs). This project re-runs
the idea on CME futures (ES and NQ). It uses a new grid built from those results, plus some new
filters. Everything happens in the day session only and is flat by the close.

It uses the same funnel, thresholds, data splits and costs as the NR-N squeeze, noise-band and
mean-reversion futures studies. It was cloned from `../nr-squeeze-backtest/` on 2026-11-28. What is
new:
- the base strategy (`src/strategies/donchian_futures/`)
- its grid (`src/experiments/dn_grid.py`)
- its integrity checks (`src/experiments/dn_integrity.py`)
- its stage-4 local moves and perturbations (`local_perturbations_dn`, `perturbations_dn` in
  `src/experiments/funnel_robustness.py`)
- the runner `scripts/run_dn_funnel.py`, the luck test `scripts/run_dn_random_benchmark.py` and
  the exporter `scripts/export_results_json.py`

Results go to `../futures-results/donchian breakout/index.html`.

**This is a research tool.** Nothing here establishes or implies that any strategy is profitable.
Its purpose is to find out what does and does not survive rigorous, causal, out-of-sample testing.

## Rules (v1)

1. **Channel** at bar k: the highest high and lowest low of the previous N bars (bar k excluded).
   It runs over day-session bars across days, so a long channel reaches into earlier sessions.
2. **Breakout**: close_k > upper + buffer × ATR(14) goes long, and close_k < lower − buffer × ATR
   goes short. The bar before must not already have been beyond its own threshold. Only the first
   close beyond the channel counts. The trade fills at the next bar's open (close entries only, so
   the wick-entry both-edges bias does not apply).
3. **Filters**, decided at bar k's close:
   - direction (long or both)
   - EMA(200) trend
   - with the day: longs only above the session's first open, shorts only below
   - skip the open: no decision before the 10:00 ET bar close
   - volume: the breakout bar's volume ≥ 1.5 × the mean of the previous 20 bars
   - one trade per session
   - no new trade in the last 30 minutes
4. **Exits**:
   - stop at 1.5 or 3 × ATR(14) (the ATR known before the fill), or at the channel midpoint
   - an optional trailing exit channel: the lowest low (long) or highest high (short) of the
     last ⌊N × ratio⌋ bars, used when it is tighter than the stop
   - an optional 2R target
   - everything left open is closed at the session's last close

   Exits are live intrabar. A bar that touches both the protective level and the target counts
   as the protective exit.

Sizing, fills and costs are the same as the other futures families: unlevered whole contracts,
$2.50 per contract per side, and 1 tick of slippage per side.

## v1 grid: what came from the SPY results

| SPY finding | v1 axis |
|---|---|
| long-only ≫ both (ETF drift) | direction: long, both |
| longer channels better (55–120), 10–20 worst | channel: 15m 10/20/40/80, 5m 20/40/80/160 |
| exit channel = full length best, 0.25× worst | trailing exit: 0.5×, 1.0×, none |
| small buffer (0–0.1 ATR) best on dev | buffer: 0, 0.25 ATR |
| EMA(200) carried the funnel_v4 survivors | trend: none, EMA(200) |
| 1 confirming close > 2 | fixed at 1 |
| EOD exit > 120-minute time exit | always flat at the close |
| 1.5R target + ATR stop led the Donchian ablation | stop 1.5 / 3 ATR / channel mid; target 2R / none |
| **new** | day bias, skip-the-open, volume ≥ 1.5×, max 1 trade/day |

That gives 4 × 3 × 2 × 3 × 2 × 2 × 2 × 2 × 2 × 2 × 2 = **9,216 configs per bar size**. The 5m and
15m grids are separate runs, so each market gets **18,432 configs**. ES and NQ are each other's
stage-9 transfer symbol.

## Running

`data` and `.venv` are symlinks to `../mean-reversion-backtest/`. Large runs go through
`systemd-run --user` (see `runs/funnel/run_dn_v1.sh`).

```bash
PYTHONPATH=. .venv/bin/python scripts/run_dn_funnel.py develop  --experiment-id dn_es_v1_15m --config configs/funnel/dn_funnel_es_v1_15m.yaml --n-workers 8
PYTHONPATH=. .venv/bin/python scripts/run_dn_funnel.py validate --experiment-id dn_es_v1_15m --config configs/funnel/dn_funnel_es_v1_15m.yaml
PYTHONPATH=. .venv/bin/python scripts/run_dn_random_benchmark.py --experiment-id dn_es_v1_15m --config configs/funnel/dn_funnel_es_v1_15m.yaml
PYTHONPATH=. .venv/bin/python scripts/export_results_json.py --experiment-id dn_es_v1_15m --config configs/funnel/dn_funnel_es_v1_15m.yaml --variant 15m
python ../futures-results/build.py        # writes ../futures-results/donchian breakout/index.html
PYTHONPATH=. .venv/bin/python scripts/run_dn_funnel.py final-test --manifest runs/funnel/dn_es_v1_15m/selection_manifest.json \
    --config configs/funnel/dn_funnel_es_v1_15m.yaml --confirm-holdout-access
```

- `develop` reads 2018–2022 only and freezes the representatives.
- `validate` scores the frozen set on 2023–2024.
- The luck test places random intraday trades of the same lengths and checks whether the
  breakout trigger beats them.
- `final-test` touches 2025+ only with explicit confirmation. Every data access is recorded in
  `runs/funnel/data_access_ledger.jsonl`.

## Tests

```bash
PYTHONPATH=. .venv/bin/python -m pytest -q tests
```

`tests/unit/test_donchian_futures.py` covers:
- the grid sizes
- the first-close-only rule
- every filter
- the integrity checks on clean runs and on tampered trades
- look-ahead truncation
- the local moves and perturbations
