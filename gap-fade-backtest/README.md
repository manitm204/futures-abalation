# Gap Fade on Futures (intraday, long and short)

Fade the opening gap: when the day session opens away from the previous session's close, trade back toward that
close. Built on 2026-12-13 as idea #2 of the five ideas meant to be **uncorrelated with the live breakout / trend
book**. The book-fit study of 2026-12-12 showed the live book is essentially one long-equity morning bet; a fade
of the opening move loses on the days a gap keeps going, the days that book earns most. The folder was cloned from
`../value-area-backtest/` on 2026-12-13 and uses the same funnel, thresholds, data splits and costs.

What is new:
- the base strategy (`src/strategies/gap_fade/`):
  - `config.py`: rules and axes
  - `backtest.py`: the gap, the 14-session ATR, setups, entries, exits and the simulator (bars and sessions are
    the Trendline Hedge's `THData`, on **1-minute** bars)
- its grid (`src/experiments/gf_grid.py`) and integrity checks (`src/experiments/gf_integrity.py`)
- its stage-4 local moves and perturbations (`local_perturbations_gf`, `perturbations_gf` in
  `src/experiments/funnel_robustness.py`), its lattice (`LATTICE_GF_V1`), three local-move fields in
  `LocalPerturbationCfg` (`gap_atr_abs`, `exit_abs`, `fill_f_abs`) and the `gap_fade` family in `funnel_prep.FAMILIES`
- `scripts/run_gf_funnel.py`, `scripts/run_gf_random_benchmark.py` and `scripts/export_results_json.py`
- `configs/funnel/gf_funnel_{es,nq,rty,ym}_v1.yaml` and `runs/funnel/run_gf_v1.sh`

Results go to `../futures-results/gap fade/index.html`.

**This is a research tool.** Nothing here establishes or implies that any strategy is profitable.

## Rules (v1)

The full statement is in `src/strategies/gap_fade/config.py` and `backtest.py`. At most one trade per session.

1. **Gap.** O = the session's first day-session open (09:30 NY for the indexes). The anchor is:
   - **pc**: the previous day session's last close (the real gap);
   - **mid** (control): the midpoint of the previous day session's high-low range.

   G = O − anchor; size = |G| / ATR, ATR = the mean true range of the 14 previous day sessions. The trade is
   against the gap: short a gap up, buy a gap down.
2. **Filters:** minimum and maximum gap size; open location (inside / outside the previous day-session range);
   side (both / fade gap-downs only / fade gap-ups only).
3. **Entry.** Every decision is a 1-minute close, filled at the next 1-minute open:
   - **open**: the first bar (fill 09:31);
   - **conf5 / conf15**: the close of the first 5- / 15-minute bracket, only if it is already back toward the anchor;
   - **brk15**: the first 1-minute close beyond the 15-minute opening range in the fade direction, by 10:15.
4. **Exits** (whichever comes first; a bar touching both stop and target is a stop):
   - target = half the gap filled / the anchor (full fill) / none, as a resting limit needing a 1-tick trade-through;
   - stop = one tick beyond the session's extreme up to the decision, or the fill ∓ 0.25 / 0.5 ATR, live inside every bar;
   - time exit at the open of the first bar at or after 10:30 / 11:30 NY, or the session close.
5. **Shared:** no session trades until the ATR exists; the first session after a contract roll is skipped.

**Sizing and costs** are the same as the other futures families: unlevered whole contracts, $2.50 per contract
per side, 1 tick of slippage per side.

## v1 grid (11,664 configs per market)

| axis | values |
|---|---|
| anchor | **prior close** (the gap), prior range midpoint (control) |
| minimum gap | 0.1, 0.25, 0.4 ATR |
| maximum gap | 1 ATR, no cap |
| open location | any, inside prior range, outside prior range |
| entry | open, 5-min confirmation, 15-min confirmation, 15-min range break |
| target | half fill, full fill, none |
| stop | beyond session extreme, 0.25 ATR, 0.5 ATR |
| time exit | 10:30, 11:30, session close |
| side | both, long only (fade gap-downs), short only (fade gap-ups) |

The key read-outs are:
- the **anchor** rows: is the prior close a magnet, or is this just opening mean reversion?
- the **open location** rows: the folk rule says fade only gaps that open inside the prior range;
- the **side** rows: down-gap longs will overlap with the book's dip-buying strategies.

On ES 2018–2022 the gap size has a median of 0.28 ATR (10th–90th percentile 0.05–0.74), so the size limits sit
inside the real range.

**Stage-4 local test.** Nudges, one at a time:
- the minimum gap by ±0.05 ATR, and a 1-ATR cap by ±0.2 ATR;
- the confirmation / opening-range minutes by ±20%;
- an ATR stop by ±0.1 ATR (the extreme stop only 0.1 ATR outward);
- the time exit by ±30 minutes;
- the target's share of the gap by ±0.1.

The luck benchmark groups finalists by entry rule and side mode.

## Running

`data` and `.venv` are symlinks to `../mean-reversion-backtest/`. Large runs go through `systemd-run --user`:

```bash
systemd-run --user --unit=gf-v1-funnel --working-directory=$PWD --setenv=PYTHONPATH=. --setenv=SYMS="es nq rty ym" \
    -p StandardOutput=file:$PWD/runs/funnel/gf_v1.log -p StandardError=file:$PWD/runs/funnel/gf_v1.log \
    bash runs/funnel/run_gf_v1.sh
```

or step by step:

```bash
PYTHONPATH=. .venv/bin/python scripts/run_gf_funnel.py develop  --experiment-id gf_es_v1 --config configs/funnel/gf_funnel_es_v1.yaml --n-workers 6
PYTHONPATH=. .venv/bin/python scripts/run_gf_funnel.py validate --experiment-id gf_es_v1 --config configs/funnel/gf_funnel_es_v1.yaml
PYTHONPATH=. .venv/bin/python scripts/run_gf_random_benchmark.py --experiment-id gf_es_v1 --config configs/funnel/gf_funnel_es_v1.yaml
PYTHONPATH=. .venv/bin/python scripts/export_results_json.py --experiment-id gf_es_v1 --config configs/funnel/gf_funnel_es_v1.yaml
python ../futures-results/build.py        # writes ../futures-results/gap fade/index.html
```

- `develop` reads 2018–2022 only and freezes the representatives; `validate` scores them on 2023–2024.
- The luck test places random intraday trades of the same lengths and checks whether the signals beat them.
- `final-test` touches 2025+ only with `--confirm-holdout-access`. Every data access is recorded in
  `runs/funnel/data_access_ledger.jsonl`.

The YAMLs cover ES, NQ, RTY and YM (seeds 2026121301–04; transfer: ES → NQ, the others → ES).

## Tests

```bash
PYTHONPATH=. .venv/bin/python -m pytest -q tests/unit/test_gap_fade.py
```

They check:
- the grid size;
- the ATR, gap and setups against literal loops;
- the simulator against the bar-by-bar reference loop on 200 random grid configs and on every entry × anchor ×
  stop type;
- hand-checked entry, stop, target and time-exit rules;
- tampered trades being caught;
- look-ahead truncation, the roll skip and the stress knobs;
- the stage-4 local moves.

The simulator is also checked on every config of a run by the reference loop in `src/experiments/gf_integrity.py`.

## v2 (NQ, 6,912 configs, built 2026-12-13 from the v1 NQ validation passers)

v1 NQ's 60 validation passers fell into four setups, which v2 fixes:
- **A:** fade at the open, gap outside the prior range, extreme stop;
- **B:** 15-minute confirmation, 0.25 ATR stop;
- **C:** 15-minute range break, 0.5 ATR stop;
- **D:** the range-midpoint control with a 15-minute confirmation.

v2 adds one filter at a time:
- skip Mondays;
- the gap continues / reverses the prior day's move;
- the open at / not at the overnight extreme;
- high / low volatility regime.

It also adds six trade-management plans:
- full or half target, or none;
- half off at 50% of the way plus breakeven;
- breakeven at 50%;
- a 0.25 ATR trail after 50%.

Plus a stop one gap-width beyond the open. Full / half / half-off / breakeven plans aim at the prior close: their
levels are fractions of R, the distance from the fill to the anchor, and the anchor must still be ahead at the fill.
No-target and trailing plans trade every qualifying session; the trail starts after a half-gap move. (The first
v2 runs required the gap open for every plan, which dropped RTY's best no-target trades; those runs were discarded
and rerun on 2026-12-13.) Every v2 config waits 61 sessions (the ATR(60) of the regime filter).

RTY and YM v2 use explicit axes around their own v1 passers, 4,608 configs each:
- **RTY:** long-only, 10 / 15 / 20-minute confirmation or 15-minute break, extreme / 0.25 ATR / gap-width stop,
  minimum gaps 0.05–0.2 ATR, no target / full / breakeven / trail, 10:30 or close.
- **YM:** outside the prior range, 10–30-minute confirmation, 0.15–0.35 ATR or gap-width stop, both / long,
  full / none / breakeven, 11:30 or close.

Run with `SYMS="nq rty ym" bash runs/funnel/run_gf_v2.sh`. **2023–2024 chose these setups, so a v2 validation pass is weak evidence; only the
holdout can confirm it.**
