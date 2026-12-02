"""MA crossover v1 on YM and RTY: pick the 2 best configs per market by a holistic review, then read the holdout once.

User request 2026-12-01: "pick the 2 best strategies for rty, and ym, and test them on holdout, use a holistic
review, so how they beat luck, how good of a sharpe, how good are their neighbours, etc."

pick (development + validation data only, through 2024-12-31; nothing from 2025+):
  pool    = every frozen representative that passed validation (runs/funnel/ma_{ym,rty}_v1);
  floors  = beats >= 90% of random entries on validation (user rule, 2026-11-30) and every stage-4 local move
            profitable on dev;
  score   = mean percentile rank, within the market, of 12 criteria:
            dev Sharpe, val Sharpe, val profit factor, val luck (share of random runs beaten), local-move median
            Sharpe, local-move share profitable, grid-neighbour median Sharpe, break-even cost multiple, worst dev
            calendar-year return, transfer-market (ES) dev Sharpe, and the Topstep-hours execution's dev and val
            Sharpe (src/strategies/ma_futures/topstep.py: flat 16:00, re-enter 18:00, stop live overnight);
  picks   = the best 2 by score per market from different stage-6 families (dedup clusters).
  Writes picks.json and manifest_<m>.json (with the acceptance rules below) BEFORE any holdout access.

holdout (explicit --confirm-holdout-access; manifest hash authorizes it):
  Both executions on 2025-01-01..last session. Acceptance, fixed in the manifest, on the Topstep execution
  (the one the bot could trade): Sharpe >= 0.30, profit factor >= 1.10, max drawdown >= -30%, net return > 0 at
  1.5x costs. Reported too: researched execution, calendar years, top-5 trade share, share of random overnight
  entries beaten (researched execution), and buy-and-hold over the same window.

Usage:
  PYTHONPATH=. python scripts/run_ma_ym_rty_picks.py pick
  PYTHONPATH=. python scripts/run_ma_ym_rty_picks.py holdout --confirm-holdout-access
Outputs: runs/funnel/ma_ym_rty_picks/
"""

from __future__ import annotations

import hashlib
import json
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
OUT = ROOT / "runs" / "funnel" / "ma_ym_rty_picks"
KEYS = ("symbol", "timeframe", "ma_type", "fast_length", "slow_length", "direction", "hold", "stop", "adx_filter")
MARKETS = ("ym", "rty")
CRITERIA = ["dev_sharpe", "val_sharpe", "val_pf", "val_luck", "local_median_sharpe", "local_frac_profitable",
            "neighbor_median_sharpe", "breakeven_cost_x", "worst_dev_year", "transfer_es_sharpe",
            "topstep_dev_sharpe", "topstep_val_sharpe"]
ACCEPT = {"execution": "topstep", "min_sharpe": 0.30, "min_profit_factor": 1.10, "max_drawdown": -0.30,
          "positive_at_1.5x_costs": True}
KEEP = ("net_return", "sharpe", "max_drawdown", "profit_factor", "n_completed_trades", "exposure", "win_rate")
app = typer.Typer(add_completion=False)


def _sha(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, default=str).encode()).hexdigest()


def _cfg(m: str):
    return load_funnel_config(ROOT / f"configs/funnel/ma_funnel_{m}_v1.yaml")


def _load(fcfg, phase, command, auth=None):
    m1, info = load_phase_bars(fcfg, fcfg.symbol, phase, command=command, experiment_id="ma_ym_rty_picks",
                               authorization=auth)
    return {tf: MAData(aggregate_bars(m1, timeframe=tf)) for tf in fcfg.data.timeframes}, GlobexBars(m1), m1, info


def _sim(d, gx, c, ec, eq0, execution):
    if execution == "topstep":
        return simulate_ma_topstep(d, gx, c, exec_config=ec, starting_equity=eq0)
    return simulate_ma(d, c, exec_config=ec, starting_equity=eq0)


def _m(sim, d, eq0, s, e, mk, extra=False):
    m, _ = window_metrics(sim, d, daily_equity(sim, d, eq0), start=s, end=e, starting_equity=eq0, **mk)
    out = {k: m.get(k) for k in KEEP}
    if extra:
        out["year_return"] = m.get("year_return")
    return out


@app.command()
def pick() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    allpicks = {}
    for m in MARKETS:
        e = ROOT / f"runs/funnel/ma_{m}_v1"
        fcfg = _cfg(m)
        ec = load_execution_config(fcfg)
        eq0, mk = ec.starting_equity, _metric_kwargs(fcfg)
        dev, vw = fcfg.data.development, fcfg.data.validation
        st = {r["config_id"]: r for r in pl.read_parquet(e / "config_status.parquet").to_dicts()}
        val = {r["config_id"]: r for r in json.loads((e / "validation_results.json").read_text())["results"]}
        luck = {f["config_id"]: f["luck_pct_sharpe"] for f in json.loads((e / "random_benchmark.json").read_text())["finalists"]}
        datas, gx, _, info = _load(fcfg, "validation", "ma_ym_rty_pick")
        assert info["phase_end"] == "2024-12-31", info["phase_end"]
        rows = []
        for cid, v in val.items():
            if v["status"] != "pass":
                continue
            r = st[cid]
            c = MAFuturesV1Config(**{k: r[k] for k in KEYS})
            d = datas[c.timeframe]
            row = {"market": m.upper(), "config_id": cid, "dev_order": v["dev_order"], "cluster": r["dedup_cluster"],
                   **{k: r[k] for k in KEYS},
                   "dev_sharpe": r["dev_sharpe"], "val_sharpe": v["metrics"]["sharpe"],
                   "val_pf": v["metrics"].get("profit_factor"), "val_return": v["metrics"]["net_return"],
                   "val_luck": luck.get(cid), "local_median_sharpe": r["local_median_sharpe"],
                   "local_frac_profitable": r["local_frac_profitable"],
                   "neighbor_median_sharpe": r["neighbor_median_sharpe"],
                   "breakeven_cost_x": r.get("breakeven_cost_multiplier"),
                   "worst_dev_year": min(r[f"dev_year_return_{y}"] for y in range(2018, 2023)),
                   "transfer_es_sharpe": r["qqq_dev_sharpe"]}
            if c.hold == "overnight":
                ts = simulate_ma_topstep(d, gx, c, exec_config=ec, starting_equity=eq0)
                row["topstep_dev_sharpe"] = _m(ts, d, eq0, dev.start, dev.end, mk)["sharpe"]
                row["topstep_val_sharpe"] = _m(ts, d, eq0, vw.start, vw.end, mk)["sharpe"]
            else:  # session configs are already flat by the close
                row["topstep_dev_sharpe"], row["topstep_val_sharpe"] = r["dev_sharpe"], v["metrics"]["sharpe"]
            rows.append(row)
        df = pl.DataFrame(rows)
        df = df.with_columns([(pl.col(c).fill_null(-1e9).rank("average") / pl.len()).alias(f"pct_{c}") for c in CRITERIA])
        df = df.with_columns(pl.mean_horizontal([f"pct_{c}" for c in CRITERIA]).alias("score"))
        df = df.with_columns(((pl.col("val_luck") >= 0.90) & (pl.col("local_frac_profitable") >= 1.0)).alias("floors_ok"))
        df = df.sort(["floors_ok", "score"], descending=True)
        df.write_parquet(OUT / f"scores_{m}.parquet")
        picks, seen = [], set()
        for r in df.filter("floors_ok").iter_rows(named=True):
            if r["cluster"] in seen:
                continue
            seen.add(r["cluster"])
            picks.append(r)
            if len(picks) == 2:
                break
        man = {"experiment_id": f"ma_{m}_v1", "market": m.upper(), "created_at": datetime.now(timezone.utc).isoformat(),
               "rule": __doc__.split("pick (")[1].split("holdout (")[0].strip(), "criteria": CRITERIA,
               "acceptance": ACCEPT, "pool_size": df.height, "n_meeting_floors": int(df["floors_ok"].sum()),
               "candidates": [{"rank": i + 1, "config_id": p["config_id"], "dev_order": p["dev_order"],
                               "params": {k: p[k] for k in KEYS}, "score": p["score"]} for i, p in enumerate(picks)]}
        atomic_write_json(OUT / f"manifest_{m}.json", man)
        allpicks[m] = picks
        pl.Config.set_tbl_cols(30); pl.Config.set_tbl_width_chars(320); pl.Config.set_tbl_rows(12)
        show = ["dev_order", "cluster", "timeframe", "ma_type", "fast_length", "slow_length", "direction", "stop",
                "adx_filter", "score", "floors_ok", *CRITERIA]
        print(f"\n== {m.upper()}: {df.height} validation passers, {int(df['floors_ok'].sum())} meet the floors")
        print(df.head(10).select(show).with_columns(pl.col(pl.Float64).round(2)))
    atomic_write_json(OUT / "picks.json", allpicks)


@app.command()
def holdout(confirm_holdout_access: bool = typer.Option(False, "--confirm-holdout-access"),
            n_sims: int = typer.Option(200)) -> None:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out = {}
    for m in MARKETS:
        man = json.loads((OUT / f"manifest_{m}.json").read_text())
        auth = authorize_holdout_access(manifest_sha256=_sha(man), confirm=confirm_holdout_access,
                                        command="ma_ym_rty_holdout")
        fcfg = _cfg(m)
        ec = load_execution_config(fcfg)
        eq0, mk = ec.starting_equity, _metric_kwargs(fcfg)
        datas, gx, m1, info = _load(fcfg, "holdout", "ma_ym_rty_holdout", auth)
        h0, end = fcfg.data.holdout.start, date.fromisoformat(info["actual_last_session"])
        # buy and hold (unlevered, rolled): RTH session closes, back-adjusted change / previous raw close
        dc = (m1.filter("is_regular_session").sort("bar_open_ts").group_by("session_date_ny", maintain_order=True).last())
        adj, raw = dc["close"].to_numpy(), (dc["close"] - dc["price_adjustment"]).to_numpy()
        days = dc["session_date_ny"].to_numpy().astype("datetime64[D]")
        rr = (np.diff(adj) / raw[:-1])[days[1:] >= np.datetime64(h0)]
        beq = np.cumprod(1 + rr)
        bh = {"net_return": float(beq[-1] - 1), "sharpe": float(rr.mean() / rr.std(ddof=1) * np.sqrt(252)),
              "max_drawdown": float((beq / np.maximum.accumulate(beq) - 1).min())}
        res = []
        for cand in man["candidates"]:
            c = MAFuturesV1Config(**cand["params"])
            d = datas[c.timeframe]
            r = {"rank": cand["rank"], "config_id": cand["config_id"], "dev_order": cand["dev_order"],
                 "params": cand["params"]}
            for ex in ("rth", "topstep"):
                sim = _sim(d, gx, c, ec, eq0, ex)
                if ex == "rth":
                    assert not check_sim_integrity(sim, d, ec, c)
                hm = _m(sim, d, eq0, h0, end, mk, extra=True)
                hm["cost_1.5x"] = _m(_sim(d, gx, c, scale_variable_costs(ec, 1.5), eq0, ex), d, eq0, h0, end, mk)
                sd = d.session_date[sim.entry_idx]
                w = sd >= np.datetime64(h0)
                x = np.sort(sim.realized_pnl[w])[::-1]
                hm["top5_share_of_profit"] = float(x[:5].sum() / x.sum()) if x.sum() > 0 else None
                hm["long_pnl"] = float(sim.realized_pnl[w & (sim.side > 0)].sum())
                hm["short_pnl"] = float(sim.realized_pnl[w & (sim.side < 0)].sum())
                hm["full_2018_on"] = _m(sim, d, eq0, date(2018, 1, 1), end, mk)
                if ex == "rth" and w.any():
                    lens = sim.exit_idx[w] - sim.entry_idx[w] + 1
                    rng = np.random.default_rng([fcfg.seed, cand["rank"], 2025])
                    sh = []
                    for _ in range(n_sims):
                        rs = simulate_random_span(d, fcfg.symbol, exec_config=ec, starting_equity=eq0, window_start=h0,
                                                  window_end=end, exposure=hm["exposure"], length_pool=lens,
                                                  p_long=float(np.mean(sim.side[w] > 0)), rng=rng)
                        v = _m(rs, d, eq0, h0, end, mk)["sharpe"]
                        sh.append(np.nan if v is None else v)
                    sh = np.array(sh)
                    hm["luck_pct_sharpe"] = float(np.mean(np.nan_to_num(sh, nan=-9) < (hm["sharpe"] or -9)))
                    hm["random_median_sharpe"] = float(np.nanmedian(sh))
                r[ex] = hm
            t, a = r[ACCEPT["execution"]], ACCEPT
            r["accepted"] = bool(t["sharpe"] is not None and t["sharpe"] >= a["min_sharpe"]
                                 and (t["profit_factor"] or 0) >= a["min_profit_factor"]
                                 and t["max_drawdown"] >= a["max_drawdown"] and t["cost_1.5x"]["net_return"] > 0)
            res.append(r)
        out[m] = {"window": [str(h0), str(end)], "manifest_sha256": _sha(man), "buy_and_hold": bh, "results": res,
                  "data_access": info}
        for r in res:
            p, t, rt = r["params"], r["topstep"], r["rth"]
            typer.echo(f"{m.upper()} pick {r['rank']} (#{r['dev_order']} {p['timeframe']} {p['ma_type']} "
                       f"{p['fast_length']}/{p['slow_length']} {p['direction']} stop {p['stop']} adx {p['adx_filter']}): "
                       f"{'ACCEPTED' if r['accepted'] else 'REJECTED'} | topstep ret {t['net_return']:+.3f} SR "
                       f"{t['sharpe']:.2f} PF {t['profit_factor']:.2f} DD {t['max_drawdown']:.3f} n {t['n_completed_trades']} "
                       f"1.5x {t['cost_1.5x']['net_return']:+.3f} | rth ret {rt['net_return']:+.3f} SR {rt['sharpe']:.2f} "
                       f"PF {rt['profit_factor']:.2f} luck {rt.get('luck_pct_sharpe')}")
        typer.echo(f"{m.upper()} buy and hold: ret {bh['net_return']:+.3f} SR {bh['sharpe']:.2f} DD {bh['max_drawdown']:.3f}")
    atomic_write_json(OUT / f"holdout_{stamp}.json", out)


if __name__ == "__main__":
    app()
