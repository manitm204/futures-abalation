"""Transfer check: one frozen gap-fade pick, rules unchanged, on other markets (development + validation only).

No search and no re-fitting: the pick's exact settings run on each market's 2018-2022 and 2023-2024 data and are
scored with the funnel's own metrics. Reads development + validation bars only (ledgered as `transfer_check`).

  PYTHONPATH=. python scripts/transfer_gf_pick.py --experiment-id gf_nq_v2 --pick 180 --markets NQ,ES,YM,RTY
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import typer

from scripts.run_gf_funnel import _frames
from src.analysis.daily_performance import daily_equity, window_metrics
from src.experiments.funnel_config import load_execution_config, load_funnel_config
from src.experiments.funnel_prep import _metric_kwargs
from src.strategies.gap_fade.backtest import GFData, GFParams, simulate_gf
from src.strategies.gap_fade.config import GapFadeV2Config
from src.utils.serialization import atomic_write_json

ROOT = Path(__file__).resolve().parents[1]


def main(experiment_id: str = typer.Option("gf_nq_v2"), pick: int = typer.Option(180),
         markets: str = typer.Option("NQ,ES,YM,RTY")) -> None:
    man = json.loads((ROOT / "runs" / "funnel" / f"{experiment_id}_picks" / "picks.json").read_text())
    p = next(x for x in man["picks"] if x["dev_order"] == pick)
    out = {"experiment_id": experiment_id, "pick": pick, "params": p["params"], "created_at":
           datetime.now(timezone.utc).isoformat(timespec="seconds"), "markets": {}}
    for sym in markets.split(","):
        fcfg = load_funnel_config(ROOT / "configs" / "funnel" / f"gf_funnel_{sym.lower()}_v1.yaml")
        ec, mk = load_execution_config(fcfg), _metric_kwargs(fcfg)
        frames, info = _frames(fcfg, sym, "validation", command="transfer_check", experiment_id=f"{experiment_id}_transfer")
        data = GFData(frames[f"{sym}|1min"])
        prm = GFParams.from_config(GapFadeV2Config(**{**{k: v for k, v in p["params"].items() if k != "symbol"},
                                                      "symbol": sym}))
        sim = simulate_gf(data, prm, exec_config=ec, starting_equity=ec.starting_equity)
        eq = daily_equity(sim, data, ec.starting_equity)
        res = {}
        for name, w in (("dev", fcfg.data.development), ("val", fcfg.data.validation)):
            m, _ = window_metrics(sim, data, eq, start=w.start, end=w.end, starting_equity=ec.starting_equity, **mk)
            res[name] = {k: m.get(k) for k in ("sharpe", "net_return", "profit_factor", "max_drawdown",
                                               "n_completed_trades", "win_rate", "n_profitable_years")}
        yrs = data.session_date[sim.entry_idx].astype("datetime64[Y]").astype(int) + 1970
        res["by_year_pnl"] = {int(y): float(sim.realized_pnl[yrs == y].sum()) for y in np.unique(yrs)}
        res["long_share"] = float((sim.side > 0).mean()) if len(sim.side) else None
        out["markets"][sym] = res
        d, v = res["dev"], res["val"]
        typer.echo(f"{sym}: dev SR {d['sharpe']:.2f} PF {d['profit_factor']:.2f} ret {d['net_return']:.1%} n {d['n_completed_trades']}"
                   f" | val SR {v['sharpe']:.2f} PF {v['profit_factor']:.2f} ret {v['net_return']:.1%} n {v['n_completed_trades']}"
                   f" | years {', '.join(f'{y}: {x / 1e3:+.0f}k' for y, x in res['by_year_pnl'].items())}")
    atomic_write_json(ROOT / "runs" / "funnel" / f"{experiment_id}_picks" / f"transfer_{pick}.json", out)


if __name__ == "__main__":
    typer.run(main)
