"""Holistic pick of the best validation passers of a Fibonacci run, frozen BEFORE any holdout read.

Copied unchanged in substance from ../linreg-trendlines-backtest/scripts/pick_lt_holistic.py:

Same rule as the Trendline Hedge NQ / YM / ES v2 picks (../trendline-hedge-backtest/runs/funnel/th_*_v2_picks/),
plus one criterion (validation trade count), added 2026-12-03 because several top configs trade rarely:
  pool   = validation passers
  floors = beats >= 90% of random entries on validation (Sharpe; --min-luck), and every stage-4 local move profitable on dev
  score  = mean percentile rank (within the floored pool) of
           dev_sr, val_sr, val_pf, val_luck, loc_med, loc_min, nb, be, xfer, dsr, worst_yr, val_n
  picks  = best `n` by score from different stage-6 duplicate groups
Reads development + validation outputs only (2018-01-01..2024-12-31).

  PYTHONPATH=. python scripts/pick_fb_holistic.py --experiment-id fb_rty_v2 --n 2
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import polars as pl
import typer

from scripts.run_fb_funnel import _sha
from src.experiments.funnel_config import load_funnel_config
from src.utils.serialization import atomic_write_json

ROOT = Path(__file__).resolve().parents[1]
CRIT = ("dev_sr", "val_sr", "val_pf", "val_luck", "loc_med", "loc_min", "nb", "be", "xfer", "dsr", "worst_yr", "val_n")
ACCEPT = {"applies_to": "each pick alone, holdout 2025-01-01..last session", "min_sharpe": 0.3,
          "min_profit_factor": 1.1, "max_drawdown": -0.3, "net_return_positive_at_cost_multiplier": 1.5,
          "note": "Same rule as the Trendline Hedge, MA and Linreg & Trendlines picks, fixed before the holdout read."}


def main(experiment_id: str = typer.Option(...), n: int = typer.Option(2), request: str = typer.Option(""),
         min_luck: float = typer.Option(0.90, help="Floor on beats-random (validation Sharpe); lower it only when asked")) -> None:
    exp = ROOT / "runs" / "funnel" / experiment_id
    cfg_path = ROOT / "configs" / "funnel" / f"fb_funnel_{experiment_id.removeprefix('fb_')}.yaml"
    fcfg = load_funnel_config(cfg_path)
    df = {r["config_id"]: r for r in pl.read_parquet(exp / "config_status.parquet").to_dicts()}
    val = json.loads((exp / "validation_results.json").read_text())["results"]
    luck = {f["config_id"]: f for f in json.loads((exp / "random_benchmark.json").read_text())["finalists"]}
    frozen = {c["config_id"]: c for c in json.loads((exp / "frozen_representatives.json").read_text())["candidates"]}
    sel = json.loads((exp / "selection_manifest.json").read_text())
    years = sorted(k for k in next(iter(df.values())) if k.startswith("dev_year_return_"))
    rows = []
    for r in val:
        if r["status"] != "pass":
            continue
        c, m = df[r["config_id"]], r["metrics"]
        loc = json.loads(c["local_detail"]) if c.get("local_detail") else []
        rows.append({"config_id": r["config_id"], "dev_order": r["dev_order"], "group": c["dedup_cluster"],
                     "params": frozen[r["config_id"]]["params"],
                     "dev_sr": c["dev_sharpe"], "val_sr": m["sharpe"], "val_pf": m["profit_factor"],
                     "val_luck": luck[r["config_id"]]["luck_pct_sharpe"], "val_ret": m["net_return"],
                     "val_dd": m["max_drawdown"], "val_n": m["n_completed_trades"],
                     "loc_med": c["local_median_sharpe"], "loc_min": min((x["sharpe"] for x in loc if x["sharpe"] is not None), default=None),
                     "loc_all_profitable": c["local_frac_profitable"] == 1.0,
                     "nb": c["neighbor_median_sharpe"], "be": c["breakeven_cost_multiplier"],
                     "xfer": c["qqq_dev_sharpe"], "dsr": c["dsr_li_ji"],
                     "worst_yr": min(c[y] for y in years)})
    pool = [r for r in rows if (r["val_luck"] or 0) >= min_luck and r["loc_all_profitable"]]
    for k in CRIT:   # percentile rank within the floored pool; missing values rank last
        xs = np.array([np.nan if r[k] is None else float(r[k]) for r in pool])
        order = np.argsort(np.argsort(np.where(np.isnan(xs), -np.inf, xs), kind="stable"), kind="stable")
        for r, o in zip(pool, order):
            r[f"rank_{k}"] = float(o / max(1, len(pool) - 1))
    for r in pool:
        r["score"] = float(np.mean([r[f"rank_{k}"] for k in CRIT]))
    pool.sort(key=lambda r: (-r["score"], r["dev_order"]))
    picks, used = [], set()
    for r in pool:
        if r["group"] in used:
            continue
        used.add(r["group"])
        picks.append(r)
        if len(picks) == n:
            break
    out = exp.parent / f"{experiment_id}_picks"
    out.mkdir(exist_ok=True)
    atomic_write_json(out / "scores.json", {"experiment_id": experiment_id, "n_passers": len(rows),
                                            "n_after_floors": len(pool), "criteria": CRIT, "pool": pool})
    man = {
        "experiment_id": experiment_id, "symbol": fcfg.symbol,
        "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "request": request, "data_used_for_pick": "2018-01-01..2024-12-31 only (development + validation); nothing from 2025+.",
        "rule": (f"Pool = the {len(rows)} validation passers; floors = beats >= {100 * min_luck:.0f}% of random entries on validation and "
                 f"every stage-4 local move profitable on dev ({len(pool)} left); score = mean percentile rank of "
                 f"{', '.join(CRIT)} (xfer = transfer Sharpe on {fcfg.confidence.transfer_symbol}, dev period); "
                 f"picks = best {n} by score from different stage-6 duplicate groups."),
        "acceptance": ACCEPT, "selection_manifest_sha256": _sha(sel), "config_sha256": fcfg.config_sha256(),
        "picks": [{"rank": i + 1, "dev_order": r["dev_order"], "group": r["group"], "config_id": r["config_id"],
                   "params": r["params"], "score": r["score"],
                   "evidence": {k: r[k] for k in (*CRIT, "val_ret", "val_dd")}} for i, r in enumerate(picks)],
    }
    atomic_write_json(out / "picks.json", man)
    typer.echo(f"{experiment_id}: {len(rows)} passers, {len(pool)} after floors; picks "
               + ", ".join(f"#{r['dev_order']} (group {r['group']}, score {r['score']:.3f})" for r in picks))
    for r in pool[:10]:
        p = r["params"]
        typer.echo(f"  #{r['dev_order']:>3} g{r['group']:<3} score {r['score']:.3f} | {p['timeframe']} {p['anchor']} "
                   f"L{p['level']} {p['trigger']} {p['trend']} {p['stop']} {p['target']} | dev {r['dev_sr']:.2f} "
                   f"val {r['val_sr']:.2f} PF {r['val_pf']:.2f} luck {r['val_luck']:.2f} n {r['val_n']} "
                   f"loc {r['loc_med']:.2f}/{r['loc_min']:.2f} nb {r['nb'] or 0:.2f} be {r['be'] or 0:.1f} "
                   f"xfer {r['xfer'] or 0:.2f} worst {r['worst_yr']:.3f}")


if __name__ == "__main__":
    typer.run(main)
