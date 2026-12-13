"""Every trade of the frozen value-area picks, 2018-01-01 to the last session, per contract (no compounding).

For the book-fit study only: the picks were frozen and scored on the holdout before this runs
(runs/funnel/va_<mkt>_v2_picks/holdout_*.json); nothing here re-picks. Loads the holdout phase through
authorize_holdout_access (ledgered as command `trade_anatomy`). Writes trades_<mkt>.parquet next to each picks.json.

  PYTHONPATH=. python scripts/extract_va_pick_trades.py --markets es,ym --confirm-holdout-access
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import polars as pl
import typer

from src.experiments.data_access import authorize_holdout_access
from src.experiments.funnel_config import load_execution_config, load_funnel_config
from src.strategies.value_area.backtest import VAData, CostModel, simulate_va

ROOT = Path(__file__).resolve().parents[1]


def main(markets: str = typer.Option("es,ym"),
         confirm_holdout_access: bool = typer.Option(False, "--confirm-holdout-access")) -> None:
    from scripts.run_va_funnel import _frames, _params, _select_space, _sha
    for mkt in markets.split(","):
        picks_path = ROOT / "runs" / "funnel" / f"va_{mkt}_v2_picks" / "picks.json"
        man = json.loads(picks_path.read_text())
        fcfg = load_funnel_config(ROOT / "configs" / "funnel" / f"va_funnel_{mkt}_v2.yaml")
        _select_space(fcfg)
        ec = load_execution_config(fcfg)
        sym = fcfg.symbol
        sel = json.loads((ROOT / "runs" / "funnel" / man["experiment_id"] / "selection_manifest.json").read_text())
        if fcfg.config_sha256() != sel["config_sha256"] or _sha(sel) != man["selection_manifest_sha256"]:
            raise typer.BadParameter(f"{mkt}: config or selection changed since the picks were frozen.")
        auth = authorize_holdout_access(manifest_sha256=hashlib.sha256((_sha(sel) + _sha(man)).encode()).hexdigest(),
                                        confirm=confirm_holdout_access, command="trade_anatomy")
        frames, info = _frames(fcfg, sym, "holdout", command="trade_anatomy", experiment_id=man["experiment_id"],
                               authorization=auth)
        mult = CostModel.for_symbol(ec, sym).multiplier
        rows = []
        for p in man["picks"]:
            d = VAData(frames[f"{sym}|{p['params']['timeframe']}"])
            sim = simulate_va(d, _params(p["params"]), exec_config=ec, starting_equity=ec.starting_equity)
            n_ct = sim.quantity / mult
            rows.append(pl.DataFrame({
                "pick": f"{mkt.upper()} #{p['dev_order']}", "session": d.session_date[sim.entry_idx],
                "entry_time": np.asarray(d.bar_open)[sim.entry_idx], "exit_time": np.asarray(d.bar_open)[sim.exit_idx],
                "side": sim.side, "pnl_per_contract": sim.realized_pnl / n_ct, "exit_reason": sim.exit_reason.astype(str)}))
            typer.echo(f"{mkt.upper()} #{p['dev_order']}: {len(sim.side)} trades, "
                       f"total ${float((sim.realized_pnl / n_ct).sum()):,.0f}/contract")
        pl.concat(rows).write_parquet(picks_path.parent / f"trades_{mkt}.parquet")
        typer.echo(f"data: {info.get('actual_last_session')}")


if __name__ == "__main__":
    typer.run(main)
