"""Random-entry ("luck") test on the HOLDOUT window for picks that already went through final-test.

Same null model as scripts/run_dn_random_benchmark.py (random intraday trades from
src/experiments/nb_random_entry.py, same fills, costs and sizing), but run per pick rather than
per group. Each pick is matched by its own holdout time in market, its own holdout trade lengths
and its own long share. The pick is re-run on the holdout first, and the script checks that it
reproduces the latest holdout_results_*.json for that manifest exactly. This reads the holdout,
so it needs --confirm-holdout-access, and every access is logged to the data-access ledger as
`holdout_luck`. Output: runs/funnel/<experiment>/holdout_luck_<stamp>.json

Usage:
  PYTHONPATH=. python scripts/run_dn_holdout_luck.py --manifest runs/funnel/dn_nq_v1_15m/selection_manifest_picks.json \
      --config configs/funnel/dn_funnel_nq_v1_15m.yaml --confirm-holdout-access
"""

from __future__ import annotations

import json
import zlib
from datetime import date, datetime, timezone
from pathlib import Path

import numpy as np
import typer

from scripts.run_dn_funnel import _frames, _params, _select_space, _sha
from src.analysis.daily_performance import daily_equity, window_metrics
from src.experiments.data_access import authorize_holdout_access
from src.experiments.funnel_config import load_execution_config, load_funnel_config
from src.experiments.funnel_prep import _metric_kwargs
from src.experiments.nb_random_entry import simulate_random_intraday
from src.strategies.donchian_futures.backtest import DNData, simulate_donchian
from src.utils.serialization import atomic_write_json

app = typer.Typer(add_completion=False)


def _q(a: np.ndarray, q: float) -> float | None:
    a = a[np.isfinite(a)]
    return float(np.quantile(a, q)) if len(a) else None


@app.command()
def main(
    manifest: Path = typer.Option(..., exists=True),
    config: Path = typer.Option(...),
    confirm_holdout_access: bool = typer.Option(False, "--confirm-holdout-access"),
    n_sims: int = typer.Option(500),
) -> None:
    sel = json.loads(manifest.read_text())
    auth = authorize_holdout_access(manifest_sha256=_sha(sel), confirm=confirm_holdout_access, command="holdout_luck")
    fcfg = load_funnel_config(config)
    _select_space(fcfg)
    if fcfg.config_sha256() != sel["config_sha256"]:
        raise typer.BadParameter("Config changed since the manifest was frozen.")
    ec = load_execution_config(fcfg)
    eq0, mk = ec.starting_equity, _metric_kwargs(fcfg)
    prev = sorted(manifest.parent.glob("holdout_results_*.json"))
    prev = [json.loads(p.read_text()) for p in prev]
    prev = [p for p in prev if p["manifest_sha256"] == _sha(sel)]
    if not prev:
        raise typer.BadParameter("Run final-test on this manifest first.")
    ho = {r["config_id"]: r["metrics"] for r in prev[-1]["results"]}
    start, end = (date.fromisoformat(x) for x in prev[-1]["holdout_window"])
    frames, info = _frames(fcfg, fcfg.symbol, "holdout", command="holdout_luck",
                           experiment_id=sel["experiment_id"], authorization=auth)
    datas: dict[str, DNData] = {}
    s64, e64 = np.datetime64(start, "D"), np.datetime64(end, "D")
    out = []
    for c in sel["candidates"]:
        prm = c["params"]
        tf = prm["timeframe"]
        data = datas.setdefault(tf, DNData(frames[f"{fcfg.symbol}|{tf}"]))
        sim = simulate_donchian(data, _params(prm), exec_config=ec, starting_equity=eq0)
        m, _ = window_metrics(sim, data, daily_equity(sim, data, eq0), start=start, end=end,
                              starting_equity=eq0, **mk)
        for k in ("sharpe", "net_return", "exposure", "n_completed_trades"):
            if m[k] != ho[c["config_id"]][k]:
                raise RuntimeError(f"{c['config_id']}: re-run {k} {m[k]} != holdout {ho[c['config_id']][k]}")
        inwin = (data.session_date[sim.entry_idx] >= s64) & (data.session_date[sim.entry_idx] <= e64)
        lens = (sim.exit_idx[inwin] - sim.entry_idx[inwin] + 1).astype(np.int64)
        p_long = float(np.mean(sim.side[inwin] > 0))
        rng = np.random.default_rng([fcfg.seed, zlib.crc32(c["config_id"].encode()), 2025])
        sh, ret, ex = [], [], []
        for _ in range(n_sims):
            r = simulate_random_intraday(data, fcfg.symbol, exec_config=ec, starting_equity=eq0,
                                         window_start=start, window_end=end, exposure=m["exposure"],
                                         length_pool=lens, p_long=p_long, rng=rng)
            rm, _ = window_metrics(r, data, daily_equity(r, data, eq0), start=start, end=end,
                                   starting_equity=eq0, **mk)
            sh.append(np.nan if rm["sharpe"] is None else rm["sharpe"])
            ret.append(rm["net_return"]); ex.append(rm["exposure"] or 0.0)
        sh, ret = np.array(sh), np.array(ret)
        row = {"dev_order": c["dev_order"], "config_id": c["config_id"], "timeframe": tf,
               "direction": prm["direction"], "p_long": p_long, "n_trades": int(inwin.sum()),
               "sharpe": m["sharpe"], "net_return": m["net_return"], "exposure": m["exposure"],
               "profit_factor": m.get("profit_factor"),
               "random": {"mean_exposure": float(np.mean(ex)), "median_sharpe": _q(sh, 0.5),
                          "p10_sharpe": _q(sh, 0.1), "p90_sharpe": _q(sh, 0.9),
                          "median_return": _q(ret, 0.5), "p90_return": _q(ret, 0.9),
                          "frac_profitable": float(np.mean(ret > 0))},
               "luck_pct_sharpe": float(np.mean(np.nan_to_num(sh, nan=-np.inf) < m["sharpe"])),
               "luck_pct_return": float(np.mean(ret < m["net_return"]))}
        out.append(row)
        typer.echo(f"#{c['dev_order']} {tf} {prm['direction']}: SR {m['sharpe']:.2f} vs random median "
                   f"{row['random']['median_sharpe']:.2f} (p90 {row['random']['p90_sharpe']:.2f}) -> beats "
                   f"{100 * row['luck_pct_sharpe']:.0f}% (return {100 * row['luck_pct_return']:.0f}%)")
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    atomic_write_json(manifest.parent / f"holdout_luck_{stamp}.json", {
        "manifest": str(manifest), "manifest_sha256": _sha(sel), "window": [str(start), str(end)],
        "n_sims": n_sims, "data_access": info, "results": out,
        "method": "Per pick: random intraday trades at the pick's own holdout time in market, lengths drawn "
                  "from its own holdout trades, long with its own long share; same fills, costs and sizing."})


if __name__ == "__main__":
    app()
