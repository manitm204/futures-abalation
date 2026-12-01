"""Holistic review of every validated MA crossover pick (ES + NQ) that was NOT already holdout-tested; top 3.

User request 2026-11-30: rank by a holistic review (neighbour strength, stability, overall return, holdout return,
Sharpe, cost stress, ...) rather than one number, because the holdout may just be a drawdown. The holdout for this
family was already read (16 picks), so scoring ~870 more configs on it is logged as `ma_top3_review`.

Each config is scored in its DEPLOYABLE execution: session configs as researched (already flat by the close),
overnight configs with Topstep hours (src/strategies/ma_futures/topstep.py). Score = mean percentile rank (ES and NQ
pooled) of: dev Sharpe, validation Sharpe, holdout Sharpe, holdout return, full 2018-2026 return, worst calendar
year return, stage-4 local-move median Sharpe (stability), grid-neighbour median Sharpe, break-even cost multiple,
validation luck (share of random entries beaten), transfer-market dev Sharpe. Top 3 = best score, one per family.
Output: runs/funnel/ma_top3_review/{scores.parquet, top3.json}
"""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

import numpy as np
import polars as pl

from scripts.run_ma_overnight_picks import OUT as PICKS, _cfg, _load, _sha
from src.analysis.daily_performance import daily_equity, window_metrics
from src.experiments.data_access import authorize_holdout_access
from src.experiments.funnel_config import load_execution_config
from src.experiments.funnel_prep import _metric_kwargs
from src.strategies.ma_futures.backtest import simulate_ma
from src.strategies.ma_futures.config import MAFuturesV1Config
from src.strategies.ma_futures.topstep import simulate_ma_topstep
from src.utils.serialization import atomic_write_json

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "runs" / "funnel" / "ma_top3_review"
KEYS = ("symbol", "timeframe", "ma_type", "fast_length", "slow_length", "direction", "hold", "stop", "adx_filter")
TESTED = set()
for m in ("es", "nq"):
    TESTED |= {c["config_id"] for c in json.loads((ROOT / f"runs/funnel/ma_{m}_v1/selection_manifest_picks.json").read_text())["candidates"]}
    TESTED |= {c["config_id"] for c in json.loads((PICKS / f"manifest_{m}.json").read_text())["candidates"]}

OUT.mkdir(parents=True, exist_ok=True)
rows, sims = [], {}
for m in ("es", "nq"):
    e = ROOT / f"runs/funnel/ma_{m}_v1"
    st = {r["config_id"]: r for r in pl.read_parquet(e / "config_status.parquet").to_dicts()}
    val = {r["config_id"]: r for r in json.loads((e / "validation_results.json").read_text())["results"]}
    luck = {f["config_id"]: f["luck_pct_sharpe"] for f in json.loads((e / "random_benchmark.json").read_text())["finalists"]}
    ids = [cid for cid, v in val.items() if v["status"] == "pass" and cid not in TESTED]
    man = {"experiment_id": f"ma_top3_review_{m}", "config_ids": sorted(ids)}
    atomic_write_json(OUT / f"manifest_{m}.json", man)
    auth = authorize_holdout_access(manifest_sha256=_sha(man), confirm=True, command="ma_top3_review")
    fcfg = _cfg(m)
    ec = load_execution_config(fcfg)
    eq0, mk = ec.starting_equity, _metric_kwargs(fcfg)
    datas, gx, info = _load(fcfg, fcfg.symbol, "holdout", "ma_top3_review", auth)
    end = date.fromisoformat(info["actual_last_session"])
    dev, vw, h0 = fcfg.data.development, fcfg.data.validation, fcfg.data.holdout.start
    for i, cid in enumerate(ids):
        r = st[cid]
        c = MAFuturesV1Config(**{k: r[k] for k in KEYS})
        d = datas[c.timeframe]
        sim = (simulate_ma_topstep(d, gx, c, exec_config=ec, starting_equity=eq0) if c.hold == "overnight"
               else simulate_ma(d, c, exec_config=ec, starting_equity=eq0))
        eq = daily_equity(sim, d, eq0)
        w = lambda s, t: window_metrics(sim, d, eq, start=s, end=t, starting_equity=eq0, **mk)[0]  # noqa: E731
        full, mdev, mval, mho = w(date(2018, 1, 1), end), w(dev.start, dev.end), w(vw.start, vw.end), w(h0, end)
        yr = full.get("year_return") or {}
        rows.append({"market": m.upper(), "config_id": cid, "cluster": f"{m}-{r['dedup_cluster']}", **{k: r[k] for k in KEYS},
                     "execution": "topstep" if c.hold == "overnight" else "session",
                     "dev_sharpe": mdev["sharpe"], "val_sharpe": mval["sharpe"], "hold_sharpe": mho["sharpe"],
                     "hold_return": mho["net_return"], "hold_pf": mho.get("profit_factor"),
                     "full_return": full["net_return"], "full_sharpe": full["sharpe"], "full_pf": full.get("profit_factor"),
                     "full_maxdd": full["max_drawdown"], "worst_year": min(yr.values()) if yr else None,
                     "stability": r["local_median_sharpe"], "neighbors": r["neighbor_median_sharpe"],
                     "breakeven_cost_x": r.get("breakeven_cost_multiplier"), "val_luck": luck.get(cid),
                     "transfer_sharpe": r["qqq_dev_sharpe"]})
        if (i + 1) % 100 == 0:
            print(m, i + 1, "/", len(ids), flush=True)

df = pl.DataFrame(rows)
crit = ["dev_sharpe", "val_sharpe", "hold_sharpe", "hold_return", "full_return", "worst_year", "stability",
        "neighbors", "breakeven_cost_x", "val_luck", "transfer_sharpe"]
df = df.with_columns([(pl.col(c).fill_null(-1e9).rank("average") / pl.len()).alias(f"pct_{c}") for c in crit])
df = df.with_columns(pl.mean_horizontal([f"pct_{c}" for c in crit]).alias("score")).sort("score", descending=True)
df.write_parquet(OUT / "scores.parquet")
top = df.group_by("cluster", maintain_order=True).first().head(3)
atomic_write_json(OUT / "top3.json", {"criteria": crit, "top3": top.to_dicts()})
pl.Config.set_tbl_rows(15); pl.Config.set_tbl_cols(30); pl.Config.set_tbl_width_chars(300)
show = ["market", "timeframe", "ma_type", "fast_length", "slow_length", "direction", "hold", "stop", "adx_filter", "score",
        "dev_sharpe", "val_sharpe", "hold_sharpe", "hold_return", "full_return", "full_pf", "worst_year", "stability",
        "neighbors", "breakeven_cost_x", "val_luck", "transfer_sharpe"]
print(df.group_by("cluster", maintain_order=True).first().head(10).select(show)
      .with_columns(pl.col(pl.Float64).round(2)))
