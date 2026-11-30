"""Trade lists (1 micro) for the kept RSI divergence picks, all years. Ledgered as portfolio_review_trades."""
import json, sys
from pathlib import Path
import numpy as np, polars as pl
import scripts.run_rsi_quick as q
from scripts.run_rsi_holdout import load_all, cfg_from, OUT
from src.experiments.data_access import DEFAULT_LEDGER, append_ledger

PICKS = {"ES": "cfg_928cdc9e92a71241b76a", "RTY": "cfg_e97ce702fe0543ca98bf"}
import os; dest = Path(os.environ["DEST"])
for m, cid in PICKS.items():
    bars, raw = load_all(m)
    append_ledger({"symbol": m, "phase": "holdout", "command": "portfolio_review_trades", "experiment_id": f"rsi_quick_v1 {cid}",
                   "actual_last_session": str(raw["session_date_ny"].max()), "rows": raw.height,
                   "note": "1-micro trade list of a kept pick, all years, for portfolio review"}, DEFAULT_LEDGER)
    q.SYMBOL = m; q.MULT, q.TICK, _ = q.SPECS[m]
    data = q.RSIData(bars)
    L = np.empty(data.n, dtype=np.int64); p = 0
    for e in data.day_end_idx: L[p:e + 1] = e; p = e + 1
    r = next(r for r in pl.read_csv(OUT / f"{m}_quick_results.csv").iter_rows(named=True) if r["config_id"] == cid)
    tr = q.simulate(data, cfg_from(r, m), L)
    ts = np.asarray(data.ts if hasattr(data, "ts") else bars["bar_open_ts"].to_numpy()).astype("datetime64[ns]")
    sd = np.asarray(data.session_date).astype("datetime64[D]")
    full = np.array([t[1] for t in tr])
    df = pl.DataFrame({"session": sd[[t[2] for t in tr]], "entry_ts": ts[[t[2] for t in tr]], "exit_ts": ts[[t[3] for t in tr]],
                       "side": np.ones(len(tr), int), "contracts_research": np.ones(len(tr), int), "pnl_full_net": full,
                       "pnl_micro": (full + 2 * q.COMM) / 10 - 1.0, "exit_reason": [t[4] for t in tr]})
    out = dest / f"rsi_{m.lower()}.parquet"
    df.write_parquet(out)
    out.with_suffix(".json").write_text(json.dumps({"kind": "rsi", "run_id": "rsi_quick_v1", "order": cid, "symbol": m, "timeframe": "15min",
        "params": {k: r[k] for k in r if not k.startswith(("dev_", "val_", "spy_"))}, "n_trades": len(df),
        "last_session": str(raw["session_date_ny"].max()), "sessions": [str(x) for x in np.unique(sd)]}, default=str))
    print(m, len(df), round(df["pnl_full_net"].sum()), round(df["pnl_micro"].sum()))
