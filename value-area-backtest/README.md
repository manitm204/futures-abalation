# Value Area "80% Rule" on Futures (intraday, long and short)

The Market Profile value-area rule (James Dalton, *Mind Over Markets*, *Markets in Profile*): when the market
opens outside the previous session's value area and is then accepted back inside it, it tends to traverse the
whole value area. Picked on 2026-12-11 from five ideas meant to be **uncorrelated with the live breakout / trend
book**: it only trades sessions that rotate back into value, the balanced days the trend-day strategies cannot
use. The folder was cloned from `../bollinger-backtest/` on 2026-12-11 and uses the same funnel, thresholds,
data splits and costs.

What is new:
- the base strategy (`src/strategies/value_area/`):
  - `config.py`: rules and axes
  - `backtest.py`: the profiles (volume / TPO / range control), value areas, setups, acceptance, exits and the
    simulator (bars and sessions are the Trendline Hedge's `THData`, here on **1-minute** bars)
- its grid (`src/experiments/va_grid.py`) and integrity checks (`src/experiments/va_integrity.py`)
- its stage-4 local moves and perturbations (`local_perturbations_va`, `perturbations_va` in
  `src/experiments/funnel_robustness.py`), its lattice (`LATTICE_VA_V1`) and three local-move fields in
  `LocalPerturbationCfg` (`va_pct_abs`, `window_abs`, `stop_f_abs`); `"1min"` added to `AGG_INTERVAL_MINUTES`
- `scripts/run_va_funnel.py`, `scripts/run_va_random_benchmark.py` and `scripts/export_results_json.py`
- `configs/funnel/va_funnel_{es,nq,rty}_v1.yaml` and `runs/funnel/run_va_v1.sh`

Results go to `../futures-results/value area/index.html`.

**This is a research tool.** Nothing here establishes or implies that any strategy is profitable.

## Rules (v1)

The full statement is in `src/strategies/value_area/config.py` and `backtest.py`. Long shown; shorts mirror
every rule. At most one trade per session.

1. **Profile** of the PREVIOUS day session (09:30-16:00 NY for the indexes), one-tick bins, from 1-minute bars:
   - **vol**: each bar's volume spread evenly over the ticks from its low to its high (a bar-level approximation
     of a trade-by-trade volume profile);
   - **tpo**: time at price, one mark per tick per 30-minute bracket (Market Profile's letters; no volume);
   - **range** (control): a band around the previous range's midpoint, width = the median (vol value-area width /
     range) over the last 60 sessions × the range. Same median width as the volume value area, placed by price only.

   POC = the heaviest bin (ties: nearest the range middle, then lower). Value area = grow from the POC one bin at
   a time toward the heavier neighbour (both on a tie) until it holds 60 or 70% of the total.
2. **Setup**: the session's first open is below VAL (long) or above VAH (short). Filters: `open_loc` = any /
   in_range (still inside the previous high-low range) / gap (outside it); `prior_close` = any / inside (the
   previous session closed inside its own value area).
3. **Acceptance**: the FIRST 1-, 5- or 30-minute bracket (from the open) whose close is inside [VAL, VAH], or two
   consecutive 30-minute closes inside (Dalton's "two time periods"). It must come by 11:30 or 14:00 NY (`window` =
   120 / 270 minutes after the open). Buy at the next 1-minute open.
4. **Exits**: target = POC / the far edge (VAH for a long) / none (a resting limit needing a 1-tick trade-through);
   stop = one tick beyond the session's extreme so far, or 0.25 / 0.5 × the value-area width from the entry (live
   inside every bar; a bar touching stop and target is a stop); optional invalidation = a 30-minute bracket closes
   back outside value on the entry side → exit at the next open; flat at the session close.
5. **Shared**: no session trades until the control's 60-session calibration exists (all profile types share the
   warm-up); the first session after a contract roll is skipped.

**Sizing and costs** are the same as the other futures families: unlevered whole contracts, $2.50 per contract
per side, 1 tick of slippage per side.

## v1 grid (5,184 configs per market)

| axis | values |
|---|---|
| profile | **volume**, **TPO**, range band (control) |
| value-area share | 60%, 70% |
| acceptance | 1-min, 5-min, 30-min close inside; two 30-min closes inside |
| latest acceptance | 11:30, 14:00 NY |
| open location | any, inside prior range, gap outside prior range |
| prior close | any, inside its value area |
| target | POC, far edge, none |
| stop | beyond session extreme, 0.25 × VA width, 0.5 × VA width |
| invalidation exit | off, on |

The key read-outs are the **profile** ablation rows (does volume / time location beat the price-only band?)
and the **acceptance** rows.

**Stage-4 local test.** Nudges the value-area share ±5 points, the window ±30 minutes, the acceptance bracket
±20% (1-minute → 2-minute only) and the stop ±0.1 × the value-area width (the extreme stop only outward).

## v2 grid (built 2026-12-11 from the v1 read-outs)

v1 on ES / NQ / RTY (development + validation only): the POC target lost on every market, 1-minute acceptance lost
on ES / NQ, the gap / prior-close filters mostly failed the trade-count gate, and NQ / ES profits came almost
entirely from **shorts** (open above value, accepted back inside within ~30 minutes, held to the close).

| axis | ES / NQ / YM (`value_area_v2`, 15,552) | RTY (`value_area_v2_rty`, 5,184) |
|---|---|---|
| profile | volume, TPO, range control | same |
| value-area share | 50, 60, 70, 80% | same |
| acceptance | 15-min, 30-min, two 30-min, 60-min | 1-min, 5-min, 30-min, two 30-min |
| latest acceptance | 11:30, 14:00 | same |
| side (new) | both, long only, short only | same |
| open distance (new) | any, ≤ 0.5 × VA width outside, > 0.5 × width | same |
| target | far edge, none (close), **beyond** = far edge + 0.5 × width | same |
| stop | session extreme, 0.5 × width, 1.0 × width | extreme, 0.5 × width |
| invalidation | off, on | off |

Dropped: the POC target and the open-location / prior-close filters (fixed at "any"). The stage-4 local test also
nudges the open-distance threshold and the beyond-target distance ±0.1 × width when a config uses them. The luck
benchmark groups finalists by acceptance **and side mode**. Run with `runs/funnel/run_va_v2.sh`
(`SYMS="nq es ym rty"`); about 25–30 minutes per index market and 10 for RTY at 6 workers.

## v2 results and holdout (2026-12-12)

Validation passers: ES 11, NQ 71, YM 27, RTY 1 (RTY's stage-3 passers were mostly the range control; YM and RTY
finalists lost money on validation overall). Two picks per market (ES / NQ / YM) were chosen by a holistic review
and frozen with `scripts/run_va_picks_holdout.py freeze` (reasoning in `runs/funnel/va_<m>_v2_picks/picks.json`),
then scored on 2025-01-01..2026-10-19 (`holdout`, `luck`) and drawn on the results site with
`scripts/build_va_portfolio.py --holdout`. Acceptance (each pick alone): Sharpe ≥ 0.3, PF ≥ 1.1, drawdown ≥ −30%,
profitable at 1.5× costs.

| pick | holdout Sharpe | PF | verdict | beats random (1,000 runs) |
|---|---|---|---|---|
| ES #45 range 50%, 60m, hold to close | −1.35 | 0.59 | fail | 7% |
| ES #2 TPO 80%, 30m, short only, far edge | 0.55 | 1.30 | pass | 83% |
| NQ #2 volume 60%, 30m, open far, far edge | −1.22 | 0.51 | fail | 6% |
| NQ #18 volume 70%, 15m, hold to close | −0.92 | 0.70 | fail | 13% |
| YM #423 TPO 70%, 30m, beyond target | −0.05 | 0.98 | fail | 54% |
| YM #178 range 50%, 30m, far edge | 0.46 | 1.15 | pass | 81% |

None beats random entries at 90%; the strong NQ validation did not hold. No usable edge was found.

## Running

`data` and `.venv` are symlinks to `../mean-reversion-backtest/`. Large runs go through `systemd-run --user`:

```bash
systemd-run --user --unit=va-v1-funnel --working-directory=$PWD --setenv=PYTHONPATH=. --setenv=SYMS="es nq rty" \
    -p StandardOutput=file:$PWD/runs/funnel/va_v1.log -p StandardError=file:$PWD/runs/funnel/va_v1.log \
    bash runs/funnel/run_va_v1.sh
```

or step by step:

```bash
PYTHONPATH=. .venv/bin/python scripts/run_va_funnel.py develop  --experiment-id va_es_v1 --config configs/funnel/va_funnel_es_v1.yaml --n-workers 6
PYTHONPATH=. .venv/bin/python scripts/run_va_funnel.py validate --experiment-id va_es_v1 --config configs/funnel/va_funnel_es_v1.yaml
PYTHONPATH=. .venv/bin/python scripts/run_va_random_benchmark.py --experiment-id va_es_v1 --config configs/funnel/va_funnel_es_v1.yaml
PYTHONPATH=. .venv/bin/python scripts/export_results_json.py --experiment-id va_es_v1 --config configs/funnel/va_funnel_es_v1.yaml
python ../futures-results/build.py        # writes ../futures-results/value area/index.html
```

- `develop` reads 2018–2022 only and freezes the representatives; `validate` scores them on 2023–2024.
- The luck test places random intraday trades of the same lengths and checks whether the signals beat them.
- `final-test` touches 2025+ only with `--confirm-holdout-access`. Every data access is recorded in
  `runs/funnel/data_access_ledger.jsonl`.

YAMLs exist for ES, NQ and RTY (seeds 2026121101–03; transfer: ES → NQ, the others → ES).

## Tests

```bash
PYTHONPATH=. .venv/bin/python -m pytest -q tests/unit/test_value_area.py
```

They check the grid size; the volume and TPO profiles, POC and value area against literal loops; the
width-matched range control and the shared warm-up; the simulator against the bar-by-bar reference loop on 150
random grid configs and on every acceptance × profile; hand-checked entry / stop / target rules; tampered trades
being caught; look-ahead truncation; the roll skip; the stress knobs; and the stage-4 local moves. The simulator
is also checked on every config of a run by the reference loop in `src/experiments/va_integrity.py`.
