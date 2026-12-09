"""ES 1h #8 mean reversion, Topstep re-entry version (sell 16:09, buy back 18:00, overnight stop live),
as a 1-micro trade list for portfolio_review. Run from mean-reversion-backtest:
  PYTHONPATH=. .venv/bin/python ../portfolio-backtest/scripts/extract_mr_es8_reentry.py
Micro P&L = (full-contract P&L + $5 per round trip) / 10 - $1 per round trip (each 16:09/18:00 re-entry is a round trip).
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import topstep_24h as T
from src.data.aggregation import aggregate_bars
from src.data.futures import CONTRACT_SPECS
from src.experiments.funnel_config import load_execution_config, load_funnel_config
from src.strategies.mean_reversion.backtest import MRData, MRParams, simulate_mean_reversion

OUT = Path(__file__).resolve().parents[1] / "runs/portfolio/review_v1/trades/mr_es_8_reentry.parquet"
fcfg = load_funnel_config(Path("configs/funnel/mr_funnel_es_v6_1h.yaml"))
ec = load_execution_config(fcfg)
spec = CONTRACT_SPECS["ES"]; mult, tick, comm = spec.multiplier, spec.tick_size, ec.commission_per_contract
bars, eth = T.load_all(fcfg, "ES", Path("runs/funnel/mr_es_v6_1h/selection_manifest.sha256").read_text().strip())
leg = next(l for l in json.load(open("../futures-results/data/ES/portfolio_v6_1h_holdout.json"))["legs"] if l["order"] == 8)
s = leg["settings"]; sl = s["stop_atr_multiple"]
p = MRParams("ES", s["timeframe"], s["mean_type"], int(s["mean_lookback"]), int(s["std_lookback"]), float(s["entry_z"]),
             float(s["exit_z"]), int(s["max_holding_bars"]), "none", s["entry_confirmation"], 0, None if sl in ("none", None) else float(sl))
d = MRData(aggregate_bars(bars, timeframe="1h"))
sim = simulate_mean_reversion(d, p, exec_config=ec, starting_equity=ec.starting_equity)
tr = T.reentry_adjust(T.trades_of(sim, d, mult, comm), d, sim, eth, mult, tick, comm, True)
ts = np.asarray(d.bar_open).astype("datetime64[ns]")
reason = np.asarray(sim.exit_reason).astype(str)
exit_ts = ts[tr.xi.values] + np.where(reason == "stop_exit", np.timedelta64(59, "m"), np.timedelta64(0, "m"))
st = pd.to_datetime(tr.stop_ts_ny).dt.tz_localize("America/New_York", ambiguous="NaT", nonexistent="NaT").dt.tz_convert("UTC").dt.tz_localize(None)
exit_ts = np.where(tr.stop_night.values, st.values, exit_ts)
micro = (tr.pnl.values + tr.nrt.values * 2 * comm) / 10 - tr.nrt.values * 1.00
df = pd.DataFrame({"session": pd.to_datetime(tr.eday).values.astype("datetime64[D]"), "entry_ts": ts[tr.ei.values], "exit_ts": exit_ts,
                   "side": 1, "contracts_research": 1, "pnl_full_net": tr.pnl.values, "pnl_micro": micro,
                   "exit_reason": np.where(tr.stop_night.values, "overnight_stop", reason), "round_trips": tr.nrt.values})
df.to_parquet(OUT)
sess = [str(pd.Timestamp(x).date()) for x in d.days]
OUT.with_suffix(".json").write_text(json.dumps({"kind": "mr_reentry", "run_id": "mr_es_v6_1h", "order": 8, "symbol": "ES", "timeframe": "1min",
                                                "params": s, "last_session": sess[-1], "n_trades": len(df), "sessions": sess}))
print(len(df), "trades; micro total", round(df.pnl_micro.sum()), "; overnight", int((df.round_trips > 1).sum()), "; overnight stops", int(df.exit_reason.eq("overnight_stop").sum()))
