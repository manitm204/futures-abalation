"""Per-market FVG picks, each on its own market, dev + validation + holdout; yearly metrics."""
from __future__ import annotations
import json
from datetime import date
from pathlib import Path
import typer
from scripts.run_fv_funnel import _frames, _params, _select_space, _sha
from src.experiments.data_access import authorize_holdout_access
from src.experiments.funnel_config import load_execution_config, load_funnel_config
from src.experiments.funnel_prep import Job, run_jobs
app = typer.Typer(add_completion=False)

@app.command()
def main(manifest: Path = typer.Option(...), config: Path = typer.Option(...), out: Path = typer.Option(...)):
    sel = json.loads(manifest.read_text()); sha = _sha(sel)
    fcfg = load_funnel_config(config); _select_space(fcfg); ec = load_execution_config(fcfg)
    picks = dict(zip(["NQ", "ES", "YM", "RTY"], sel["candidates"]))
    auth = authorize_holdout_access(manifest_sha256=sha, confirm=True, command="yearly_breakdown")
    res = {}
    for sym, c in picks.items():
        res[sym] = {"dev_order": c["dev_order"], "years": {}}
        for phase, w in (("development", fcfg.data.development), ("validation", fcfg.data.validation), ("holdout", fcfg.data.holdout)):
            frames, info = _frames(fcfg, sym, phase, command="yearly_breakdown", experiment_id=f"yearly {sym}",
                                   authorization=auth if phase == "holdout" else None)
            end = date.fromisoformat(info["actual_last_session"]) if phase == "holdout" else w.end
            r = run_jobs([Job("x", _params(c["params"], sym), w.start, end)], frames, fcfg=fcfg, exec_config=ec, n_workers=1)["x"]
            m = r["metrics"]
            for y in m["year_return"]:
                res[sym]["years"][y] = {"phase": phase, "ret": m["year_return"][y], "sharpe": m["year_sharpe"].get(y),
                                        "trades": m["year_trades"].get(y), "issues": r["integrity_issues"]}
    out.write_text(json.dumps(res, indent=1))
if __name__ == "__main__": app()
