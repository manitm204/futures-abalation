"""Freeze a holistic pick of value-area v2 configs, then (separately, explicitly) score them on the holdout.

Two commands, run in order:

  freeze   writes runs/funnel/<experiment>_picks/picks.json from the chosen dev_order numbers, with the
           development + validation evidence and the acceptance rule. Reads 2018-2024 outputs only.
  holdout  re-checks the frozen picks (selection manifest and config unchanged), then reads the holdout
           (2025-01-01..last session) through authorize_holdout_access (ledgered as `picks_holdout`) and
           scores every pick alone at 1x and 1.5x costs. Writes holdout_<stamp>.json next to picks.json.

The picks themselves were chosen by hand (holistic review, 2026-12-12) from the validation passers;
the reasoning is stored in picks.json. The acceptance rule is the one used for every other family's picks
(Trendline Hedge, MA, Linreg, Fibonacci, Bollinger), fixed before the holdout read.

  PYTHONPATH=. python scripts/run_va_picks_holdout.py freeze --experiment-id va_nq_v2 --picks 2,18 --why "..."
  PYTHONPATH=. python scripts/run_va_picks_holdout.py holdout --experiment-id va_nq_v2 --confirm-holdout-access
"""
from __future__ import annotations

import hashlib
import json
from datetime import date, datetime, timezone
from pathlib import Path

import polars as pl
import typer

from scripts.run_va_funnel import _frames, _params, _select_space, _sha
from src.experiments.data_access import DEFAULT_LEDGER, authorize_holdout_access, read_ledger
from src.experiments.funnel_config import load_execution_config, load_funnel_config
from src.experiments.funnel_prep import Job, run_jobs
from src.utils.serialization import atomic_write_json

ROOT = Path(__file__).resolve().parents[1]
ACCEPT = {"applies_to": "each pick alone, holdout 2025-01-01..last session", "min_sharpe": 0.3,
          "min_profit_factor": 1.1, "max_drawdown": -0.3, "net_return_positive_at_cost_multiplier": 1.5,
          "note": "Same rule as the Trendline Hedge, MA, Linreg, Fibonacci and Bollinger picks, fixed before the holdout read."}
app = typer.Typer(add_completion=False)


def _paths(experiment_id: str):
    exp = ROOT / "runs" / "funnel" / experiment_id
    cfg = ROOT / "configs" / "funnel" / f"va_funnel_{experiment_id.removeprefix('va_')}.yaml"
    return exp, cfg, exp.parent / f"{experiment_id}_picks"


@app.command()
def freeze(experiment_id: str = typer.Option(...), picks: str = typer.Option(..., help="dev_order numbers, comma separated"),
           why: str = typer.Option(""), request: str = typer.Option("")) -> None:
    exp, cfg_path, out = _paths(experiment_id)
    fcfg = load_funnel_config(cfg_path)
    df = {r["config_id"]: r for r in pl.read_parquet(exp / "config_status.parquet").to_dicts()}
    val = {r["dev_order"]: r for r in json.loads((exp / "validation_results.json").read_text())["results"]}
    luck = {f["config_id"]: f for f in json.loads((exp / "random_benchmark.json").read_text())["finalists"]}
    frozen = {c["config_id"]: c for c in json.loads((exp / "frozen_representatives.json").read_text())["candidates"]}
    sel = json.loads((exp / "selection_manifest.json").read_text())
    rows = []
    for i, o in enumerate(int(x) for x in picks.split(",")):
        r = val[o]
        if r["status"] != "pass":
            raise typer.BadParameter(f"#{o} did not pass validation")
        c, m = df[r["config_id"]], r["metrics"]
        rows.append({"rank": i + 1, "dev_order": o, "group": c["dedup_cluster"], "config_id": r["config_id"],
                     "params": frozen[r["config_id"]]["params"],
                     "evidence": {"dev_sharpe": c["dev_sharpe"], "dev_net_return": c["dev_net_return"],
                                  "dev_profit_factor": c["dev_profit_factor"], "dev_trades": c["dev_n_completed_trades"],
                                  "dev_profitable_years": c["dev_n_profitable_years"],
                                  "val_sharpe": m["sharpe"], "val_net_return": m["net_return"],
                                  "val_profit_factor": m["profit_factor"], "val_trades": m["n_completed_trades"],
                                  "val_max_drawdown": m["max_drawdown"],
                                  "val_luck_pct_sharpe": luck[r["config_id"]]["luck_pct_sharpe"],
                                  "local_median_sharpe": c["local_median_sharpe"],
                                  "neighbor_median_sharpe": c["neighbor_median_sharpe"],
                                  "neighbor_frac_profitable": c["neighbor_frac_profitable"],
                                  "perturb_median_sharpe": c["perturb_median_sharpe"],
                                  "breakeven_cost_multiplier": c["breakeven_cost_multiplier"],
                                  "transfer_dev_sharpe": c["qqq_dev_sharpe"]}})
    out.mkdir(exist_ok=True)
    atomic_write_json(out / "picks.json", {
        "experiment_id": experiment_id, "symbol": fcfg.symbol,
        "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "request": request,
        "data_used_for_pick": "2018-01-01..2024-12-31 only (development + validation); nothing from 2025+.",
        "rule": "Holistic review of the validation passers (dev and validation Sharpe / return / PF, beats-random, "
                "stage-4 local moves, neighbourhood, perturbations, cost cushion, transfer), two per market, "
                "the second from a different family with low development daily-return correlation.",
        "why": why, "acceptance": ACCEPT, "selection_manifest_sha256": _sha(sel), "config_sha256": fcfg.config_sha256(),
        "picks": rows})
    typer.echo(f"froze {out / 'picks.json'}: " + ", ".join(f"#{r['dev_order']}" for r in rows))


@app.command()
def holdout(experiment_id: str = typer.Option(...),
            confirm_holdout_access: bool = typer.Option(False, "--confirm-holdout-access"),
            n_workers: int = typer.Option(4)) -> None:
    exp, cfg_path, out = _paths(experiment_id)
    man = json.loads((out / "picks.json").read_text())
    fcfg = load_funnel_config(cfg_path)
    _select_space(fcfg)
    sel = json.loads((exp / "selection_manifest.json").read_text())
    if fcfg.config_sha256() != man["config_sha256"] or _sha(sel) != man["selection_manifest_sha256"]:
        raise typer.BadParameter(f"{experiment_id}: config or selection changed since the picks were frozen.")
    ec = load_execution_config(fcfg)
    prior = sum(e.get("phase") == "holdout" and e.get("symbol") == fcfg.symbol for e in read_ledger(DEFAULT_LEDGER))
    auth = authorize_holdout_access(manifest_sha256=hashlib.sha256((_sha(sel) + _sha(man)).encode()).hexdigest(),
                                    confirm=confirm_holdout_access, command="picks_holdout")
    frames, info = _frames(fcfg, fcfg.symbol, "holdout", command="picks_holdout", experiment_id=experiment_id,
                           authorization=auth)
    start, end = fcfg.data.holdout.start, date.fromisoformat(info["actual_last_session"])
    jobs = [Job(f"{p['config_id']}|{cm}", _params(p["params"]), start, end, cost_multiplier=cm)
            for p in man["picks"] for cm in (1.0, 1.5)]
    res = run_jobs(jobs, frames, fcfg=fcfg, exec_config=ec, n_workers=n_workers)
    results = []
    for p in man["picks"]:   # frozen order; holdout never re-ranks
        m, m15 = res[f"{p['config_id']}|1.0"]["metrics"], res[f"{p['config_id']}|1.5"]["metrics"]
        checks = {"Sharpe ≥ 0.30": m["sharpe"] is not None and m["sharpe"] >= ACCEPT["min_sharpe"],
                  "PF ≥ 1.10": m["profit_factor"] is not None and m["profit_factor"] >= ACCEPT["min_profit_factor"],
                  "drawdown ≥ −30%": m["max_drawdown"] >= ACCEPT["max_drawdown"],
                  "profitable at 1.5× costs": m15["net_return"] > 0}
        results.append({"order": p["rank"], "name": f"#{p['dev_order']}", "config_id": p["config_id"],
                        "accepted": all(checks.values()), "checks": checks,
                        "failed": [k for k, v in checks.items() if not v],
                        "net_return_1_5x_costs": m15["net_return"], "stats": m})
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    atomic_write_json(out / f"holdout_{stamp}.json", {
        "picks": str((out / "picks.json").relative_to(ROOT)), "picks_sha256": _sha(man),
        "holdout_window": [str(start), str(end)], "data_access": info,
        "prior_holdout_accesses_this_symbol": prior,
        "note": "Picks in frozen order; holdout results are not used to re-rank or re-pick.", "results": results})
    for r in results:
        s = r["stats"]
        typer.echo(f"{experiment_id} {r['name']}: {'PASS' if r['accepted'] else 'FAIL'} SR {s['sharpe']} PF {s['profit_factor']} "
                   f"ret {s['net_return']:.4f} dd {s['max_drawdown']:.4f} n {s['n_completed_trades']} "
                   f"ret@1.5x {r['net_return_1_5x_costs']:.4f} {r['failed']}")


@app.command()
def luck(experiment_id: str = typer.Option(...),
         confirm_holdout_access: bool = typer.Option(False, "--confirm-holdout-access"),
         n_sims: int = typer.Option(1000)) -> None:
    """Beats-random on the holdout: each frozen pick vs `n_sims` random intraday traders at its own holdout time in
    market, with trade lengths drawn from its own holdout trades and its own long share (same costs and sizing).
    Re-runs the pick and checks it reproduces the latest holdout_*.json exactly. Ledgered as `picks_holdout_luck`."""
    import zlib

    import numpy as np

    from src.analysis.daily_performance import daily_equity, window_metrics
    from src.experiments.funnel_prep import _metric_kwargs
    from src.experiments.nb_random_entry import simulate_random_intraday
    from src.strategies.value_area.backtest import VAData, simulate_va

    exp, cfg_path, out = _paths(experiment_id)
    man = json.loads((out / "picks.json").read_text())
    hold = json.loads(sorted(out.glob("holdout_2*.json"))[-1].read_text())
    fcfg = load_funnel_config(cfg_path)
    _select_space(fcfg)
    sel = json.loads((exp / "selection_manifest.json").read_text())
    if fcfg.config_sha256() != man["config_sha256"] or _sha(sel) != man["selection_manifest_sha256"] \
            or _sha(man) != hold["picks_sha256"]:
        raise typer.BadParameter(f"{experiment_id}: config, selection or picks changed since the holdout run.")
    ec, mk, eq0 = load_execution_config(fcfg), _metric_kwargs(fcfg), load_execution_config(fcfg).starting_equity
    auth = authorize_holdout_access(manifest_sha256=hashlib.sha256((_sha(sel) + _sha(man)).encode()).hexdigest(),
                                    confirm=confirm_holdout_access, command="picks_holdout_luck")
    frames, info = _frames(fcfg, fcfg.symbol, "holdout", command="picks_holdout_luck", experiment_id=experiment_id,
                           authorization=auth)
    start, end = (date.fromisoformat(x) for x in hold["holdout_window"])
    data = VAData(frames[f"{fcfg.symbol}|1min"])
    s64, e64 = np.datetime64(start, "D"), np.datetime64(end, "D")
    score = lambda sim: window_metrics(sim, data, daily_equity(sim, data, eq0), start=start, end=end,  # noqa: E731
                                       starting_equity=eq0, **mk)[0]
    rows = []
    for p, h in zip(man["picks"], hold["results"]):
        sim = simulate_va(data, _params(p["params"]), exec_config=ec, starting_equity=eq0)
        m = score(sim)
        for k in ("sharpe", "net_return", "exposure", "n_completed_trades"):
            if m[k] != h["stats"][k]:
                raise RuntimeError(f"#{p['dev_order']}: re-run {k} {m[k]} != holdout {h['stats'][k]}")
        inwin = (data.session_date[sim.entry_idx] >= s64) & (data.session_date[sim.entry_idx] <= e64)
        lens = (sim.exit_idx[inwin] - sim.entry_idx[inwin] + 1).astype(np.int64)
        p_long = float(np.mean(sim.side[inwin] > 0))
        rng = np.random.default_rng([fcfg.seed, zlib.crc32(p["config_id"].encode()), 2025])
        sh, ret, pf = [], [], []
        for _ in range(n_sims):
            r = score(simulate_random_intraday(data, fcfg.symbol, exec_config=ec, starting_equity=eq0, window_start=start,
                                               window_end=end, exposure=m["exposure"], length_pool=lens, p_long=p_long,
                                               rng=rng))
            sh.append(np.nan if r["sharpe"] is None else r["sharpe"]); ret.append(r["net_return"])
            pf.append(np.nan if r["profit_factor"] is None else r["profit_factor"])
        sh, ret, pf = np.array(sh), np.array(ret), np.array(pf)
        q = lambda a, x: float(np.nanquantile(a, x))  # noqa: E731
        rows.append({"name": f"#{p['dev_order']}", "config_id": p["config_id"], "exposure": m["exposure"],
                     "p_long": p_long, "n_trades": int(inwin.sum()), "median_trade_min": float(np.median(lens)),
                     "sharpe": m["sharpe"], "net_return": m["net_return"], "profit_factor": m["profit_factor"],
                     "luck_pct_sharpe": float(np.mean(np.nan_to_num(sh, nan=-np.inf) < m["sharpe"])),
                     "luck_pct_return": float(np.mean(ret < m["net_return"])),
                     "random": {"median_sharpe": q(sh, .5), "p10_sharpe": q(sh, .1), "p90_sharpe": q(sh, .9),
                                "p95_sharpe": q(sh, .95), "median_return": q(ret, .5), "median_pf": q(pf, .5),
                                "frac_profitable": float(np.mean(ret > 0))}})
        r = rows[-1]
        typer.echo(f"{experiment_id} {r['name']}: SR {r['sharpe']:.2f} beats {100 * r['luck_pct_sharpe']:.1f}% of {n_sims} random "
                   f"(random median SR {r['random']['median_sharpe']:.2f}, p90 {r['random']['p90_sharpe']:.2f}, "
                   f"p95 {r['random']['p95_sharpe']:.2f}; return beats {100 * r['luck_pct_return']:.1f}%)")
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    atomic_write_json(out / f"holdout_luck_{stamp}.json", {
        "picks_sha256": _sha(man), "holdout_window": hold["holdout_window"], "n_sims": n_sims, "data_access": info,
        "method": "Per pick: random intraday trades at random times, never overlapping, covering the pick's own holdout "
                  "time in market; lengths drawn from its own holdout trades; long with its holdout long share. Same "
                  "fills, slippage, commission, sizing and daily-Sharpe code.", "results": rows})


if __name__ == "__main__":
    app()
