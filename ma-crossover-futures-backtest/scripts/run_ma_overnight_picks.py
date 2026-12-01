"""Overnight MA crossover picks (ES + NQ): pick by family stability, then holdout under two executions.

Pick rule (user, 2026-11-30: "pick something from the family that beats 90% of random, and then choose the one
that's been the most stable, and the neighbor settings look good"), fixed before any holdout read:
  1. family = a stage-6 dedup cluster (configs whose monthly dev returns correlate >= 0.8);
  2. a family qualifies when one of its frozen representatives is an OVERNIGHT config that passed validation and
     beat >= 90% of random entries (random_benchmark.json);
  3. in each qualifying family take the member (stages 1-5 passed) with every stage-4 local move profitable and
     the highest local-move median Sharpe (ties: grid-neighbour median Sharpe), requiring every grid neighbour
     profitable;
  4. rank families by that member's local-move median Sharpe and take the first 4 per market, skipping a repeat
     of an already-taken (bar size, slow length, direction);
  5. a member that was not a frozen representative must still pass the validation gate and stay profitable at
     1.5x costs on dev (the stage-7 gate). Picks that fail are reported and dropped (no replacement).
Validation results are never used to rank.

Executions:
  rth      the researched backtest (src/strategies/ma_futures/backtest.py, hold = overnight, day-session bars only)
  topstep  src/strategies/ma_futures/topstep.py: flat at 16:00, re-enter at 18:00 unless the stop was hit, stop
           live overnight on 1-minute Globex bars

Usage:
  PYTHONPATH=. python scripts/run_ma_overnight_picks.py pick
  PYTHONPATH=. python scripts/run_ma_overnight_picks.py holdout --confirm-holdout-access
Outputs: runs/funnel/ma_overnight_picks/{picks.json, manifest_<m>.json, holdout_<stamp>.json}
"""

from __future__ import annotations

import hashlib
import json
import zlib
from datetime import date, datetime, timezone
from pathlib import Path

import numpy as np
import polars as pl
import typer

from src.analysis.daily_performance import daily_equity, window_metrics
from src.data.aggregation import aggregate_bars
from src.experiments.data_access import authorize_holdout_access, load_phase_bars
from src.experiments.funnel_config import load_execution_config, load_funnel_config
from src.experiments.funnel_prep import _metric_kwargs
from src.experiments.ma_integrity import check_sim_integrity
from src.experiments.ma_random_entry import simulate_random_span
from src.strategies.ma_futures.backtest import MAData, scale_variable_costs, simulate_ma
from src.strategies.ma_futures.config import MAFuturesV1Config
from src.strategies.ma_futures.topstep import GlobexBars, simulate_ma_topstep
from src.utils.serialization import atomic_write_json

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "runs" / "funnel" / "ma_overnight_picks"
KEYS = ("symbol", "timeframe", "ma_type", "fast_length", "slow_length", "direction", "hold", "stop", "adx_filter")
app = typer.Typer(add_completion=False)


def _sha(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, default=str).encode()).hexdigest()


def _cfg(m: str):
    return load_funnel_config(ROOT / f"configs/funnel/ma_funnel_{m}_v1.yaml")


def _load(fcfg, sym, phase, command, auth=None):
    m1, info = load_phase_bars(fcfg, sym, phase, command=command, experiment_id="ma_overnight_picks", authorization=auth)
    datas = {tf: MAData(aggregate_bars(m1, timeframe=tf)) for tf in fcfg.data.timeframes}
    return datas, GlobexBars(m1), info


def _m(sim, data, eq0, start, end, mk):
    m, _ = window_metrics(sim, data, daily_equity(sim, data, eq0), start=start, end=end, starting_equity=eq0, **mk)
    keep = ("net_return", "cagr", "sharpe", "max_drawdown", "profit_factor", "n_completed_trades", "exposure", "win_rate")
    return {k: m.get(k) for k in keep}


def _years(sim, data, eq0, start, end, mk):
    m, _ = window_metrics(sim, data, daily_equity(sim, data, eq0), start=start, end=end, starting_equity=eq0, **mk)
    return {"return": m.get("year_return"), "sharpe": m.get("year_sharpe")}


def _choose(m: str) -> list[dict]:
    e = ROOT / f"runs/funnel/ma_{m}_v1"
    st = pl.read_parquet(e / "config_status.parquet")
    fr = json.loads((e / "frozen_representatives.json").read_text())["candidates"]
    val = {r["config_id"]: r for r in json.loads((e / "validation_results.json").read_text())["results"]}
    luck = {f["config_id"]: f for f in json.loads((e / "random_benchmark.json").read_text())["finalists"]}
    rep_ids = {c["config_id"] for c in fr}
    cl_of = dict(zip(st["config_id"].to_list(), st["dedup_cluster"].to_list()))
    qual: dict[int, list[str]] = {}
    for c in fr:
        cid = c["config_id"]
        if c["params"]["hold"] == "overnight" and val[cid]["status"] == "pass" and (luck[cid]["luck_pct_sharpe"] or 0) >= 0.90:
            qual.setdefault(cl_of[cid], []).append(cid)
    mem = st.filter(pl.col("dedup_cluster").is_in(list(qual)) & (pl.col("s5_status") == "pass")
                    & (pl.col("local_frac_profitable") >= 1.0) & (pl.col("neighbor_frac_profitable") >= 1.0))
    best = (mem.sort(["dedup_cluster", "local_median_sharpe", "neighbor_median_sharpe", "config_id"],
                     descending=[False, True, True, False])
            .group_by("dedup_cluster", maintain_order=True).first()
            .sort(["local_median_sharpe", "neighbor_median_sharpe"], descending=True))
    out, seen = [], set()
    for r in best.iter_rows(named=True):
        fam = (r["timeframe"], r["slow_length"], r["direction"])
        if fam in seen:
            continue
        seen.add(fam)
        out.append({"market": m.upper(), "config_id": r["config_id"], "cluster": r["dedup_cluster"],
                    "is_frozen_rep": r["config_id"] in rep_ids, "family_reps": qual[r["dedup_cluster"]],
                    "family_rep_luck": max(luck[c]["luck_pct_sharpe"] for c in qual[r["dedup_cluster"]]),
                    "params": {k: r[k] for k in KEYS},
                    "dev_sharpe": r["dev_sharpe"], "dev_profit_factor": r["dev_profit_factor"],
                    "local_median_sharpe": r["local_median_sharpe"], "neighbor_median_sharpe": r["neighbor_median_sharpe"],
                    "transfer_dev_sharpe": r["qqq_dev_sharpe"]})
        if len(out) == 4:
            break
    return out


@app.command()
def pick() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    allp = []
    for m in ("es", "nq"):
        fcfg = _cfg(m)
        ec = load_execution_config(fcfg)
        eq0, mk = ec.starting_equity, _metric_kwargs(fcfg)
        dev, val, vr = fcfg.data.development, fcfg.data.validation, fcfg.validation
        datas, gx, _ = _load(fcfg, fcfg.symbol, "validation", "overnight_picks_pick")
        ec15 = scale_variable_costs(ec, fcfg.execution_stress.gate_cost_multiplier)
        for pk in _choose(m):
            c = MAFuturesV1Config(**pk["params"])
            d = datas[c.timeframe]
            sim = simulate_ma(d, c, exec_config=ec, starting_equity=eq0)
            ts = simulate_ma_topstep(d, gx, c, exec_config=ec, starting_equity=eq0)
            st15 = simulate_ma(d, c, exec_config=ec15, starting_equity=eq0)
            pk["integrity"] = check_sim_integrity(sim, d, ec, c)
            pk["rth"] = {"dev": _m(sim, d, eq0, dev.start, dev.end, mk), "val": _m(sim, d, eq0, val.start, val.end, mk)}
            pk["topstep"] = {"dev": _m(ts, d, eq0, dev.start, dev.end, mk), "val": _m(ts, d, eq0, val.start, val.end, mk),
                             "exit_mix": {k: int(v) for k, v in zip(*np.unique(ts.exit_reason, return_counts=True))}}
            v = pk["rth"]["val"]
            pk["val_gate"] = bool(v["net_return"] > vr.min_net_return and (v["sharpe"] or -9) >= vr.min_sharpe
                                  and v["max_drawdown"] >= vr.max_drawdown and v["n_completed_trades"] >= vr.min_completed_trades)
            pk["stress_1_5x_dev_return"] = _m(st15, d, eq0, dev.start, dev.end, mk)["net_return"]
            pk["keep"] = bool(pk["val_gate"] and pk["stress_1_5x_dev_return"] > 0 and not pk["integrity"])
            allp.append(pk)
            typer.echo(f"{pk['market']} {pk['config_id'][:12]} {c.timeframe} {c.ma_type} {c.fast_length}/{c.slow_length} "
                       f"{c.direction} stop {c.stop} adx {c.adx_filter} | rep {pk['is_frozen_rep']} | val SR "
                       f"{v['sharpe']:.2f} PF {v['profit_factor']:.2f} | topstep val SR {pk['topstep']['val']['sharpe']:.2f} | keep {pk['keep']}")
    atomic_write_json(OUT / "picks.json", {"frozen_at": datetime.now(timezone.utc).isoformat(), "rule": __doc__,
                                          "picks": allp})
    for m in ("es", "nq"):
        fcfg = _cfg(m)
        kept = [p for p in allp if p["market"] == m.upper() and p["keep"]]
        man = {"experiment_id": "ma_overnight_picks", "symbol": m.upper(), "config_sha256": fcfg.config_sha256(),
               "candidates": [{"config_id": p["config_id"], "params": p["params"], "cluster": p["cluster"]} for p in kept],
               "frozen_at": datetime.now(timezone.utc).isoformat()}
        atomic_write_json(OUT / f"manifest_{m}.json", man)
        typer.echo(f"manifest_{m}.json: {len(kept)} picks, sha {_sha(man)[:16]}")


@app.command()
def holdout(confirm_holdout_access: bool = typer.Option(False, "--confirm-holdout-access"),
            n_sims: int = typer.Option(300)) -> None:
    res = []
    for m in ("es", "nq"):
        man = json.loads((OUT / f"manifest_{m}.json").read_text())
        auth = authorize_holdout_access(manifest_sha256=_sha(man), confirm=confirm_holdout_access, command="overnight_picks_holdout")
        fcfg = _cfg(m)
        if fcfg.config_sha256() != man["config_sha256"]:
            raise typer.BadParameter("config changed since the manifest was frozen")
        ec = load_execution_config(fcfg)
        eq0, mk = ec.starting_equity, _metric_kwargs(fcfg)
        datas, gx, info = _load(fcfg, fcfg.symbol, "holdout", "overnight_picks_holdout", auth)
        h0, h1 = fcfg.data.holdout.start, date.fromisoformat(info["actual_last_session"])
        s64, e64 = np.datetime64(h0, "D"), np.datetime64(h1, "D")
        for c_ in man["candidates"]:
            c = MAFuturesV1Config(**c_["params"])
            d = datas[c.timeframe]
            sim = simulate_ma(d, c, exec_config=ec, starting_equity=eq0)
            ts = simulate_ma_topstep(d, gx, c, exec_config=ec, starting_equity=eq0)
            rth, top = _m(sim, d, eq0, h0, h1, mk), _m(ts, d, eq0, h0, h1, mk)
            inwin = (d.session_date[sim.entry_idx] >= s64) & (d.session_date[sim.entry_idx] <= e64)
            lens = (sim.exit_idx[inwin] - sim.entry_idx[inwin] + 1).astype(np.int64)
            p_long = float(np.mean(sim.side[inwin] > 0)) if inwin.any() else 1.0
            rng = np.random.default_rng([fcfg.seed, zlib.crc32(c_["config_id"].encode()), 2025])
            sh = []
            for _ in range(n_sims):
                rs = simulate_random_span(d, fcfg.symbol, exec_config=ec, starting_equity=eq0, window_start=h0,
                                          window_end=h1, exposure=rth["exposure"] or 0, length_pool=lens,
                                          p_long=p_long, rng=rng)
                x = _m(rs, d, eq0, h0, h1, mk)["sharpe"]
                sh.append(np.nan if x is None else x)
            sh = np.array(sh)
            yr = lambda s: _years(s, d, eq0, h0, h1, mk)  # noqa: E731
            res.append({"market": m.upper(), "config_id": c_["config_id"], "params": c_["params"],
                        "rth": rth, "topstep": top, "rth_years": yr(sim), "topstep_years": yr(ts),
                        "topstep_exit_mix": {k: int(v) for k, v in zip(*np.unique(ts.exit_reason[(d.session_date[ts.entry_idx] >= s64)], return_counts=True))},
                        "random": {"median_sharpe": float(np.nanmedian(sh)), "p90_sharpe": float(np.nanquantile(sh, 0.9)),
                                   "luck_pct_sharpe": float(np.mean(np.nan_to_num(sh, nan=-np.inf) < (rth["sharpe"] or -9)))},
                        "p_long": p_long, "data_access": info})
            typer.echo(f"{m.upper()} {c.timeframe} {c.ma_type} {c.fast_length}/{c.slow_length} {c.direction} stop {c.stop} "
                       f"adx {c.adx_filter}: RTH ret {rth['net_return']:+.3f} SR {rth['sharpe']:.2f} PF {rth['profit_factor']:.2f} | "
                       f"TOPSTEP ret {top['net_return']:+.3f} SR {top['sharpe']:.2f} PF {top['profit_factor']:.2f} | "
                       f"beats {100 * res[-1]['random']['luck_pct_sharpe']:.0f}% random (median {res[-1]['random']['median_sharpe']:.2f})")
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    atomic_write_json(OUT / f"holdout_{stamp}.json", {"results": res})


if __name__ == "__main__":
    app()
