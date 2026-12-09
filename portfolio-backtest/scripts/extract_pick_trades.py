"""Re-simulate a frozen pick over 2018 to the data end and save its trades on ONE MICRO contract.

Run from inside the pick's own project folder (it imports that project's funnel script and
simulator). Nothing is re-chosen: the settings come from the run's frozen_representatives.json.
Reads holdout bars, so access goes through authorize_holdout_access and is ledgered
(command: portfolio_review_trades).

Micro P&L per trade = (full-contract P&L before commission) / 10 - $1.00 round-trip commission.
Slippage stays at 1 tick per side (the tick value is 1/10 on the micro too), so only the
commission differs from the research engine ($2.50/side full-size -> $0.50/side micro,
the bot replay's $1 per micro round trip).

  cd ny-open-sweep-backtest && PYTHONPATH=. .venv/bin/python ../portfolio-backtest/scripts/extract_pick_trades.py \
      os os_nq_v1 64 OUT.parquet [--minutes] [--min-ext 0.10] [--config PATH]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import polars as pl


def main() -> None:
    kind, run_id, order, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), Path(sys.argv[4])
    args = sys.argv[5:]
    minutes = "--minutes" in args
    min_ext = float(args[args.index("--min-ext") + 1]) if "--min-ext" in args else None
    cfg_override = Path(args[args.index("--config") + 1]) if "--config" in args else None
    runs_root = Path(args[args.index("--runs-root") + 1]) if "--runs-root" in args else Path("runs/funnel")

    from src.experiments.data_access import authorize_holdout_access, load_phase_bars
    from src.experiments.funnel_config import load_execution_config, load_funnel_config

    if kind == "os":
        import scripts.run_os_funnel as F
        from src.strategies.open_sweep.backtest import OSData, os_day_bars, simulate_open_sweep
        prefix = "os"
    elif kind == "nb":
        import scripts.run_nb_funnel as F
        import src.strategies.noise_band.backtest as bt
        from src.data.aggregation import aggregate_bars
        prefix = "nb"
    elif kind == "cb":
        import scripts.run_cb_funnel as F
        from src.data.aggregation import aggregate_bars
        from src.strategies.compression_breakout.backtest import CBData, simulate_compression_breakout
        prefix = "cb"
    elif kind == "me":
        import scripts.run_me_funnel as F
        from src.strategies.month_end.backtest import MEData, me_day_bars, simulate_month_end
        prefix = "me"
    elif kind == "pc":
        import scripts.run_pc_funnel as F
        from src.data.aggregation import aggregate_bars
        from src.strategies.path_convexity.backtest import PCData, simulate_path_convexity
        prefix = "pc"
    else:
        raise SystemExit(f"unknown kind {kind}")

    line, rest = run_id.split("_", 1)
    cfg_path = cfg_override or Path("configs/funnel") / f"{line}_funnel_{rest}.yaml"
    fcfg = load_funnel_config(cfg_path)
    F._select_space(fcfg)
    ec = load_execution_config(fcfg)
    cands = {c["dev_order"]: c for c in json.loads((runs_root / run_id / "frozen_representatives.json").read_text())["candidates"]}
    cand = cands[order]
    p = F._params(cand["params"])
    sel = json.loads((runs_root / run_id / "selection_manifest.json").read_text())
    auth = authorize_holdout_access(manifest_sha256=F._sha(sel), confirm=True, command="portfolio_review_trades")
    exp = f"{run_id}#{order} portfolio review (1-micro trade list, all years)"
    bars, info = load_phase_bars(fcfg, fcfg.symbol, "holdout", command="portfolio_review_trades",
                                 experiment_id=exp, authorization=auth)
    tf = cand["params"].get("timeframe", "1min")

    if kind == "os":
        data = OSData(os_day_bars(bars, timeframe=tf))
        sim = simulate_open_sweep(data, p, exec_config=ec, starting_equity=ec.starting_equity)
    elif kind == "nb":
        data = bt.NBData(aggregate_bars(bars, timeframe=tf))
        if min_ext is not None:
            orig = bt.signal_arrays

            def sa(d, pp):
                s = orig(d, pp)
                half = pp.band_mult * d.sigma(pp.band_lookback) * d.raw_sess_open
                s["entry_l"] = s["entry_l"] & ((d.close - s["upper"]) >= min_ext * half)
                s["entry_s"] = s["entry_s"] & ((s["lower"] - d.close) >= min_ext * half)
                return s
            bt.signal_arrays = sa
        sim = bt.simulate_noise_band(data, p, exec_config=ec, starting_equity=ec.starting_equity)
    elif kind == "cb":
        data = CBData(aggregate_bars(bars, timeframe=tf))
        if minutes:
            data.attach_minutes(bars)
        sim = simulate_compression_breakout(data, p, exec_config=ec, starting_equity=ec.starting_equity)
    elif kind == "me":
        data = MEData(me_day_bars(bars, timeframe=tf))
        sim = simulate_month_end(data, p, exec_config=ec, starting_equity=ec.starting_equity)
    elif kind == "pc":
        data = PCData(aggregate_bars(bars, timeframe=tf))
        sim = simulate_path_convexity(data, p, exec_config=ec, starting_equity=ec.starting_equity)

    from src.data.futures import CONTRACT_SPECS
    mult = CONTRACT_SPECS[fcfg.symbol].multiplier
    q = np.asarray(sim.quantity, float)
    n_ct = np.rint(q / mult)
    side = np.asarray(sim.side, float)
    gross_full = side * (np.asarray(sim.exit_px) - np.asarray(sim.entry_px)) * mult  # per 1 full contract, after slippage
    micro = gross_full / 10.0 - 1.00
    ei, xi = np.asarray(sim.entry_idx, int), np.asarray(sim.exit_idx, int)
    ts = np.asarray(data.ts).astype("datetime64[ns]")
    sd = np.asarray(data.session_date).astype("datetime64[D]")
    # sanity: research realized P&L per contract (net of $5 RT) vs our gross - $5
    rp = np.asarray(sim.realized_pnl, float)
    chk = np.nanmax(np.abs(rp / np.maximum(n_ct, 1) - (gross_full - 2 * ec.commission_per_contract))) if len(rp) else 0.0
    df = pl.DataFrame({
        "session": sd[ei].astype("datetime64[D]"),
        "entry_ts": ts[ei], "exit_ts": ts[xi],
        "side": side.astype(int), "contracts_research": n_ct.astype(int),
        "pnl_full_net": gross_full - 2 * ec.commission_per_contract,
        "pnl_micro": micro,
        "exit_reason": [str(x) for x in sim.exit_reason],
    })
    out.parent.mkdir(parents=True, exist_ok=True)
    df.write_parquet(out)
    meta = {"kind": kind, "run_id": run_id, "order": order, "symbol": fcfg.symbol, "timeframe": tf,
            "params": cand["params"], "minutes": minutes, "min_ext": min_ext,
            "last_session": info["actual_last_session"], "n_trades": len(df), "max_abs_check": float(chk),
            "sessions": [str(x) for x in np.unique(sd.astype("datetime64[D]"))]}
    out.with_suffix(".json").write_text(json.dumps(meta))
    print(f"{run_id}#{order} {fcfg.symbol} trades {len(df)} micro total ${df['pnl_micro'].sum():,.0f} check {chk:.3g}")


if __name__ == "__main__":
    main()
