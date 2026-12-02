"""Export a finished Trendline Hedge funnel run to the JSON format the shared results site renders
(../futures-results/), the same shape as ../ma-crossover-futures-backtest/scripts/export_results_json.py writes.

One file per (market, version): futures-results/data/<MARKET>/trendline_hedge_v1.json.
Re-running overwrites that file only. Then rebuild the pages:  python ../futures-results/build.py
(the page is "futures-results/trendline hedge/index.html").

Works after `develop` alone (validation columns are then empty and stage 8 shows "not run") and
again after `validate` and the luck benchmark. Reads only development and validation outputs;
holdout data is never touched.

Usage:
  PYTHONPATH=. python scripts/export_results_json.py --experiment-id th_nq_v1 \
      --config configs/funnel/th_funnel_nq_v1.yaml
"""

from __future__ import annotations

import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import polars as pl
import typer

from src.data.futures import session_spec
from src.experiments.th_grid import AXES_TH_V1, AXES_TH_V2
from src.experiments.funnel_config import load_execution_config, load_funnel_config

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SITE_ROOT = PROJECT_ROOT.parent / "futures-results"
app = typer.Typer(add_completion=False)

# strategy -> (axes, file-key prefix, tab label prefix, heat-map axes (rows, cols))
SPACES = {
    "trendline_hedge_v1": (AXES_TH_V1, "trendline_hedge", "Trendline hedge", ("ce_mult", "tw_cutoff")),
    "trendline_hedge_v2": (AXES_TH_V2, "trendline_hedge", "Trendline hedge", ("dn_length", "tw_cutoff")),
}
HEAT_DONCHIAN = ("dn_length", "stop")
TW_AXES = ("tw_direction", "rsi_filter", "ce_mult", "tw_cutoff", "sat_pivot")
DN_AXES = ("dn_length", "dn_trend", "dn_exit")


def _uses(ax: str) -> pl.Expr:
    """Rows whose setups actually use setting `ax` (unused settings are pinned, not varied)."""
    if ax in TW_AXES:
        return pl.col("legs") != "donchian"
    if ax in DN_AXES:
        return pl.col("legs") != "twoway"
    return pl.lit(True)


def _shown(ax: str, rec: dict) -> str:
    unused = (ax in TW_AXES and rec["legs"] == "donchian") or (ax in DN_AXES and rec["legs"] == "twoway")
    return "—" if unused else _val(ax, rec[ax])   # heat-map pair when the top version trades the Donchian setup only
MARKET_NAMES = {"ES": "E-mini S&P 500", "NQ": "E-mini Nasdaq-100", "YM": "E-mini Dow", "RTY": "E-mini Russell 2000",
                "CL": "Crude oil", "GC": "Gold", "6E": "Euro FX", "6J": "Japanese yen", "ZN": "10-year T-note",
                "ZB": "30-year T-bond"}
LABELS = {
    "timeframe": "Bar size", "legs": "Setups", "tw_direction": "Two-Way sides", "rsi_filter": "1h RSI filter",
    "ce_mult": "Chandelier multiple (ATR)", "tw_cutoff": "Two-Way window (min)", "dn_length": "Donchian length (bars)",
    "dn_trend": "15m EMA trend filter", "dn_exit": "Donchian exit", "stop": "Stop",
    "sat_pivot": "Trendline pivot strength",
}
SHORT = {"timeframe": "Bar", "legs": "Setups", "tw_direction": "TW sides", "rsi_filter": "RSI", "ce_mult": "CE",
         "tw_cutoff": "TW win", "dn_length": "DN len", "dn_trend": "Trend", "dn_exit": "DN exit", "stop": "Stop",
         "sat_pivot": "Pivot"}
MOVES = {"dn_length": "DN len", "dn_slope": "DN slope", "ce_mult": "CE", "tw_cutoff": "TW win",
         "sat_pivot": "Pivot", "stop_atr": "Stop"}


def _val(axis: str, v) -> str:
    if axis == "stop":
        return "none" if v == "none" else f"{float(v):g} ATR"
    if axis == "legs":
        return {"both": "both setups", "twoway": "Two-Way only", "donchian": "Donchian only"}.get(v, str(v))
    if axis == "tw_direction":
        return {"both": "long + short", "long": "long only"}.get(v, str(v))
    if axis == "rsi_filter":
        return {"tl": "RSI trendline", "off": "off"}.get(v, str(v))
    if axis == "dn_trend":
        return {"on": "EMA 38 > 62", "off": "off"}.get(v, str(v))
    if axis == "dn_exit":
        return {"orig": "mid or lower line", "mid": "midpoint only"}.get(v, str(v))
    if axis == "tw_cutoff":
        return f"{int(v)} min"
    if axis == "ce_mult":
        return f"{float(v):g}×"
    if isinstance(v, float):
        return f"{v:g}"
    return str(v)


def _num(x):
    if x is None:
        return None
    x = float(x)
    return x if np.isfinite(x) else None


def _metrics(get) -> dict:
    return {k: _num(get(k)) for k in ("net_return", "cagr", "sharpe", "max_drawdown", "exposure",
                                         "win_rate", "profit_factor", "n_completed_trades", "turnover_annual")}


def _buy_and_hold(fcfg, symbol: str) -> dict:
    """Unlevered, continuously rolled long position: daily return = change in the
    back-adjusted close / previous raw (unadjusted) close. RTH session closes."""
    base = PROJECT_ROOT / fcfg.data.clean_root / f"symbol={symbol}" / "timeframe=1min"
    last_year = fcfg.data.validation.end.year
    files = [p for p in base.rglob("*.parquet") if int(p.parts[-3].split("=")[1]) <= last_year]
    df = (pl.concat([pl.read_parquet(p, columns=["session_date_ny", "bar_open_ts", "close", "price_adjustment",
                                                   "is_regular_session"]) for p in files])
          .filter("is_regular_session").sort("bar_open_ts")
          .group_by("session_date_ny", maintain_order=True).last())
    adj, raw = df["close"].to_numpy(), (df["close"] - df["price_adjustment"]).to_numpy()
    days = df["session_date_ny"].to_numpy().astype("datetime64[D]")
    r = np.diff(adj) / raw[:-1]
    out = {}
    for name, w in (("dev", fcfg.data.development), ("val", fcfg.data.validation)):
        m = (days[1:] >= np.datetime64(w.start)) & (days[1:] <= np.datetime64(w.end))
        x = r[m]
        eq = np.cumprod(1 + x)
        out[name] = {"net_return": float(eq[-1] - 1), "sharpe": float(x.mean() / x.std(ddof=1) * np.sqrt(252)),
                     "max_drawdown": float((eq / np.maximum.accumulate(eq) - 1).min())}
    return out


@app.command()
def main(
    experiment_id: str = typer.Option(...),
    config: Path = typer.Option(...),
    market_name: str = typer.Option("", help="Default: the market's usual name"),
    key: str = typer.Option("", help="File name / tab id under data/<MARKET>/ (default: trendline_hedge_<version>)"),
    label: str = typer.Option("", help="Strategy tab label (default: Trendline hedge - <version>)"),
    variant: str = typer.Option("", help="Optional variant id (e.g. 15m) when one strategy tab holds several runs"),
    variant_label: str = typer.Option("", help="Button text for the variant (default: the variant id)"),
    out_root: Path = typer.Option(SITE_ROOT / "data"),
) -> None:
    fcfg = load_funnel_config(config)
    ec = load_execution_config(fcfg)
    if fcfg.strategy not in SPACES:
        raise typer.BadParameter(f"exporter knows the Trendline Hedge spaces {sorted(SPACES)} only")
    axes, key_prefix, label_prefix, (heat_r, heat_c) = SPACES[fcfg.strategy]
    axes = {"timeframe": axes["timeframe"], **axes}  # bar size first, as on the other families' pages
    sym = fcfg.symbol
    version = next(t for t in experiment_id.split("_") if t.startswith("v") and t[1:].isdigit())
    key = key or f"{key_prefix}_{version}"
    label = label or f"{label_prefix} · {version}"
    exp = PROJECT_ROOT / "runs" / "funnel" / experiment_id
    summary = json.loads((exp / "summary.json").read_text())
    frozen = json.loads((exp / "frozen_representatives.json").read_text())
    val_path = exp / "validation_results.json"
    val = json.loads(val_path.read_text()) if val_path.exists() else None
    val_by_id = {r["config_id"]: r for r in val["results"]} if val else {}
    df = pl.read_parquet(exp / "config_status.parquet")
    # Text axes (stop, target) may spell a number differently ("1" vs "1.0"): use the axis spelling.
    for ax, vals in axes.items():
        if df.schema.get(ax) == pl.Utf8:
            def _canon(x):
                try:
                    return repr(float(x))
                except ValueError:
                    return x
            spell = {_canon(v): v for v in vals}
            df = df.with_columns(pl.col(ax).map_elements(lambda x, sp=spell: sp.get(_canon(x), x),
                                                         return_dtype=pl.Utf8))
    by_id = {r["config_id"]: r for r in df.filter(pl.col("s7_status") == "pass").to_dicts()}
    n = df.height
    dev_w, val_w = fcfg.data.development, fcfg.data.validation

    # ---- funnel ----
    def removed_by_tf(stage: int) -> str:
        c = Counter(df.filter(pl.col(f"s{stage}_status").is_in(["hard_reject", "insufficient_evidence"]))["timeframe"])
        return ", ".join(f"{c[t]:,} on {t}" for t in fcfg.data.timeframes if c[t]) or "none"
    rej = summary["rejection_reason_counts"]
    tc, pf, ps = fcfg.trade_count, fcfg.performance, fcfg.parameter_stability
    st = {r["stage"].split(" ")[0]: r for r in summary["survivor_table"]}
    n_val_pass = sum(r["status"] == "pass" for r in val["results"]) if val else None
    distinct = len({(r["dev_n_completed_trades"], round(r["dev_net_return"], 10), round(r["dev_sharpe"], 10))
                    for r in by_id.values()})
    lo = ps.local
    nudges = (f"for the setups a version trades, the Donchian length by ±{lo.int_rel:.0%} (at least one bar) and its "
              f"line slope by ±{lo.slope_rel:.0%}, the Chandelier multiple by ±{lo.ce_mult_abs:g}, the Two-Way window "
              f"by ±{lo.cutoff_abs} minutes, the trendline pivot strength by ±{lo.pivot_abs}, and an ATR stop by "
              f"±{lo.stop_atr_abs:g} (\"no stop\" has nothing to nudge). "
              + ("The slope and pivot strength are the video's fixed settings, nudged to check the result does not "
                 "hang on them" if "sat_pivot" not in axes else
                 "The slope is the video's fixed setting, nudged to check the result does not hang on it"))
    funnel = [
        {"name": "Start", "sub": "every combination", "n": n,
         "why": f"All {n:,} versions backtested once on {dev_w.start.year}–{dev_w.end.year} data."},
        {"name": "1 · Integrity", "sub": "no cheating", "n": st["1"]["passed"],
         "why": f"Per-trade checks on every version, with every trade re-derived by a separate bar-by-bar "
                f"reference loop: each entry was a qualifying signal of its setup inside its window, Donchian won "
                f"same-bar ties, no signal was skipped while flat, exits came at the first stop touch, exit signal or "
                f"session close, fills were never better than the market, and nothing was held overnight. Plus "
                f"{summary['integrity']['truncation_sample']} random versions re-run on cut-off data. "
                f"{n - st['1']['passed']:,} failed."},
        {"name": "2 · Enough trades", "sub": f"≥{tc.min_completed_trades} trades, spread out", "n": st["2"]["passed"],
         "why": f"Needs ≥{tc.min_completed_trades} completed trades and ≥{tc.min_trades_per_year} a year in "
                f"≥{tc.min_years_meeting_floor} of the 5 years. Removed {st['1']['passed'] - st['2']['passed']:,} "
                f"({removed_by_tf(2)})."},
        {"name": "3 · Profit", "sub": f"net > 0, Sharpe ≥ {pf.min_sharpe}", "n": st["3"]["passed"],
         "why": f"Needs a net profit, Sharpe ≥ {pf.min_sharpe} and drawdown no worse than {abs(pf.max_drawdown):.0%}. "
                f"Removed {st['2']['passed'] - st['3']['passed']:,} ({removed_by_tf(3)}); "
                f"{rej.get('s3:hard_reject:net_return', 0):,} of them lost money."},
        *([{"name": "Prescreen", "sub": f"best {ps.prescreen.per_cluster} per group", "n": st["4a"]["passed"],
            "why": f"More than {ps.prescreen.max_configs:,} versions passed the profit test, so they were grouped first "
                   f"(monthly returns correlating ≥ {fcfg.dedup.corr_threshold}) and only the best "
                   f"{ps.prescreen.per_cluster} of each of the {st['4a']['n_clusters']:,} groups by 2018–2022 Sharpe "
                   "went on to the stable-settings test. This rule was set before the run."}] if "4a" in st else []),
        {"name": "4 · Stable settings", "sub": "nudged settings also work", "n": st["4"]["passed"],
         "why": f"Each setting is nudged one at a time, down and up: {nudges}. At least {ps.min_frac_profitable:.0%} "
                f"of the nudged versions must be profitable, with median Sharpe ≥ {ps.min_median_sharpe}. "
                f"Removed {st['4a' if '4a' in st else '3']['passed'] - st['4']['passed']}."},
        {"name": "5 · Time stability", "sub": f"≥{fcfg.time_stability.min_profitable_years} profitable years",
         "n": st["5"]["passed"], "why": f"Removed {st['4']['passed'] - st['5']['passed']}."},
        {"name": "6 · Remove duplicates", "sub": f"best {fcfg.dedup.reps_per_cluster} per group", "n": st["6"]["passed"],
         "why": f"Versions whose monthly returns correlate ≥ {fcfg.dedup.corr_threshold} form a group; the best "
                f"{fcfg.dedup.reps_per_cluster} of each go on (a group of one keeps its one). "
                f"{st['5']['passed']:,} versions formed {st['6']['n_clusters']} groups; {distinct} of the "
                f"{st['6']['passed']} picks are distinct backtests."},
        {"name": "7 · Cost stress", "sub": f"profitable at {fcfg.execution_stress.gate_cost_multiplier}× costs",
         "n": st["7"]["passed"], "why": f"Removed {st['6']['passed'] - st['7']['passed']}."},
        {"name": "8 · Validation", "sub": f"{val_w.start.year}–{val_w.end.year}, new data", "n": n_val_pass,
         "why": (f"Frozen finalists run once on unseen data: needs net > 0, Sharpe ≥ {fcfg.validation.min_sharpe}, "
                 f"drawdown no worse than {abs(fcfg.validation.max_drawdown):.0%} and ≥{fcfg.validation.min_completed_trades} trades.")
                + ("" if val else " Not run yet: the finalists are frozen and waiting for this step.")},
    ]

    # ---- settings of the versions that passed the stable-settings test ----
    s4 = df.filter(pl.col("s4_status") == "pass")

    def _breakdown(sub: pl.DataFrame, skip: tuple[str, ...] = ()) -> list[dict]:
        out = []
        for ax, vals in axes.items():
            if ax in skip or len(vals) < 2:
                continue
            used = sub.filter(_uses(ax))
            c = Counter(used[ax].to_list())
            med = {v: used.filter(pl.col(ax) == v)["dev_sharpe"].median() for v in vals if c.get(v)}
            out.append({"axis": ax, "label": LABELS[ax],
                        "values": [{"v": _val(ax, v), "n": c.get(v, 0), "median_sharpe": med.get(v)} for v in vals]})
        return out

    stable = _breakdown(s4)
    stable_by_tf = [{"timeframe": _val("timeframe", tf), "n": sub.height, "axes": _breakdown(sub, skip=("timeframe",))}
                    for tf in axes["timeframe"] if (sub := s4.filter(pl.col("timeframe") == tf)).height]

    # ---- ablation (development only): every value of every setting across the full grid ----
    ablation = []
    for ax, vals in axes.items():
        if len(vals) < 2:
            continue
        rows = []
        for v in vals:
            g = df.filter(_uses(ax) & (pl.col(ax) == v))
            rows.append({"v": _val(ax, v), "n": g.height,
                         "pct_profitable": float((g["dev_net_return"] > 0).mean()),
                         "median_sharpe": _num(g["dev_sharpe"].median()),
                         "p90_sharpe": _num(g["dev_sharpe"].quantile(0.9)),
                         "n_stage3": int((g["s3_status"] == "pass").sum()),
                         "n_survivors": int((g["s7_status"] == "pass").sum())})
        ablation.append({"axis": ax, "label": LABELS[ax], "values": rows})

    # ---- random-entry ("luck") benchmark, if run (scripts/run_th_random_benchmark.py) ----
    luck_path = exp / "random_benchmark.json"
    luck_raw = json.loads(luck_path.read_text()) if luck_path.exists() and val else None
    luck_by_id = {f["config_id"]: f for f in luck_raw["finalists"]} if luck_raw else {}
    luck = None
    if luck_raw:
        def _match(g):  # the finalists this curve is for (only axes the settings show)
            return {ax: _val(ax, luck_raw["groups"][g][ax]) for ax in ("timeframe", "legs") if len(axes[ax]) > 1}

        def _glabel(g):
            meta = luck_raw["groups"][g]
            side = "long only" if meta["p_long"] >= 0.999 else f"{meta['p_long']:.0%} long"
            return f"{_val('timeframe', meta['timeframe'])} · {_val('legs', meta['legs'])} · {side}"
        luck = {
            "n_sims": luck_raw["n_sims"], "levels": luck_raw["levels"], "method": luck_raw["method"],
            "curves": [{"timeframe": _glabel(g), "match": _match(g), "rows": rows,
                        "trade_bars": [luck_raw["groups"][g]["median_trade_bars"], luck_raw["groups"][g]["mean_trade_bars"]],
                        "p_long": luck_raw["groups"][g]["p_long"]}
                       for g, rows in luck_raw["curves"].items()],
            "text": (f"For every whole-percent time in market in each group's {val_w.start.year}–{val_w.end.year} "
                     f"range, {luck_raw['n_sims']} random runs trade {sym} at random times on random days. Each "
                     "group is one bar size and choice of setups. The random trades never overlap and stay inside "
                     "one session, closing by its last bar. Their lengths "
                     "are drawn from that group's own finalist trades, so trade counts and costs match. They go long "
                     "with the same share of trades the group's finalists did (the Donchian setup is long only). "
                     "They pay the same costs and use the same sizing and Sharpe math as the strategy."),
        }

    # ---- finalists: frozen development order; validation filled in once it has run ----
    finalists = []
    for c in frozen["candidates"]:
        d = by_id[c["config_id"]]
        v = val_by_id.get(c["config_id"])
        finalists.append({
            "order": c["dev_order"], "group": d["dedup_cluster"], "config_id": c["config_id"][:8],
            "settings": {ax: _shown(ax, d) for ax in axes if len(axes[ax]) > 1},
            "dev": _metrics(lambda k: d.get(f"dev_{k}")),
            "val": _metrics(lambda k: v["metrics"].get(k)) if v else None,
            "status": v["status"] if v else "pending", "reasons": v["reasons"] if v else [],
            "exits": {"signal": d["full_n_signal_exits"], "eod": d["full_n_eod_exits"], "stop": d["full_n_stop_exits"]},
            "stress_1_5x": _num(d.get("stress_cost_1.5x_net_return")),
            "breakeven_cost_x": _num(d.get("breakeven_cost_multiplier")),
            "transfer_sharpe": _num(d.get("qqq_dev_sharpe")),
            "neighbor_median_sharpe": _num(d.get("neighbor_median_sharpe")),
            "local_frac_profitable": _num(d.get("local_frac_profitable")),
            "local_median_sharpe": _num(d.get("local_median_sharpe")),
            "local_detail": json.loads(d["local_detail"]) if d.get("local_detail") else None,
            "dsr": _num(d.get("dsr_li_ji")),
            "luck": None if c["config_id"] not in luck_by_id else {
                k: luck_by_id[c["config_id"]][k] for k in ("exposure_level", "luck_pct_sharpe", "luck_pct_return")},
        })

    # ---- heat map of the line's two main settings around the top finalist (validation passer if any) ----
    top = next((f for f in finalists if f["status"] == "pass"), finalists[0] if finalists else None)
    if top is not None:
        cfg_top = by_id[next(c["config_id"] for c in frozen["candidates"] if c["dev_order"] == top["order"])]
        top_order = top["order"]
    else:
        cfg_top, top_order = df.sort("dev_sharpe", descending=True, nulls_last=True).row(0, named=True), None
    if cfg_top["legs"] == "donchian":
        heat_r, heat_c = HEAT_DONCHIAN
    others = [a for a in axes if a not in (heat_r, heat_c)]
    sub = df.filter(pl.all_horizontal([pl.col(a) == cfg_top[a] for a in others]))
    cell = {(r[heat_r], r[heat_c]): r for r in sub.iter_rows(named=True)}
    rows_, cols_ = list(axes[heat_r]), list(axes[heat_c])
    length_map = {
        "title": f"{LABELS[heat_r]} × {LABELS[heat_c]}",
        "pair_text": f"{LABELS[heat_r].split(' (')[0].lower()} and {LABELS[heat_c].split(' (')[0].lower()}",
        "corner": f"{SHORT[heat_r]} ↓ · {SHORT[heat_c]} →", "row_short": SHORT[heat_r].lower(),
        "col_short": SHORT[heat_c].lower(),
        "order": top_order, "fixed": {LABELS[a]: _val(a, cfg_top[a]) for a in others if len(axes[a]) > 1},
        "center": [_val(heat_r, cfg_top[heat_r]), _val(heat_c, cfg_top[heat_c])],
        "rows": [_val(heat_r, x) for x in rows_], "cols": [_val(heat_c, x) for x in cols_],
        "sharpe": [[_num(cell[(m, b)]["dev_sharpe"]) if (m, b) in cell else None for b in cols_] for m in rows_],
        "trades": [[cell[(m, b)]["dev_n_completed_trades"] if (m, b) in cell else None for b in cols_] for m in rows_],
    }

    def _words(xs: list[str], last: str = "or") -> str:
        return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + f" {last} " + xs[-1]
    atr_stops = [f"{float(x):g}" for x in axes["stop"] if x != "none"]
    ss = session_spec(sym)
    dsr = summary["dsr"]
    out = {
        "market": sym, "market_name": market_name or MARKET_NAMES.get(sym, sym),
        "strategy_key": key, "strategy_name": label,
        "variant": variant or None, "variant_label": (variant_label or variant) or None,
        "stability_mode": ps.mode,
        "validation_rules": fcfg.validation.model_dump(),
        "run_id": experiment_id, "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "periods": {"dev": [str(dev_w.start), str(dev_w.end)], "val": [str(val_w.start), str(val_w.end)]},
        "strategy": {
            "summary": ("A two-setup trendline strategy from a video (built for NQ on 5-minute bars), with one account "
                        "and one position at a time. Two-Way Trendline trades breaks of automatic trendlines in the "
                        "morning, long or short, when the hourly RSI trendline signal and the Chandelier Exit trend "
                        "agree. Donchian Trendline buys breaks of a falling Donchian trendline all day when the 15-minute "
                        "and 200-bar EMAs point up. "
                        + ("The grid tests each setup alone and together, on 5- and 15-minute bars, with and without "
                           "its filters, and with an optional ATR stop." if len(axes["legs"]) > 1 else
                           "v2 fixes v1's best choices on NQ (5-minute bars, both setups, long + short, both filters on, "
                           "midpoint exit) and tests much wider values of the Donchian length, the Two-Way window, the "
                           "Chandelier multiple, the stop and the trendline pivot strength.")),
            "formula": "Two-Way: trendline break ∧ RSI-trendline signal ∧ Chandelier trend · Donchian: close > falling upper line ∧ EMA trend",
            "rules": [
                {"label": "Two-Way", "text": "Enter on a \"Crossed & Closed\" alert of Simple Auto Trend Lines "
                                             f"(pivot strength {_words([str(x) for x in axes.get('sat_pivot', (5,))])}; a line dies after 3 bars "
                                             "beyond it; 2 lines a side): "
                                             "a close through a falling resistance line goes long, through a rising "
                                             "support line goes short. Filters: the last closed 1-hour RSI-trendline "
                                             "signal agrees (when on) and the Chandelier Exit (ATR 22, "
                                             f"{_words([_val('ce_mult', x) for x in axes['ce_mult']])}) points the same "
                                             "way. Fills only in the first "
                                             f"{_words([str(int(x)) for x in axes['tw_cutoff']])} minutes of the day "
                                             "session. Exit when the Chandelier flips, at the next open."},
                {"label": "Donchian", "text": "Long only. Enter when the close crosses the falling upper trendline of "
                                              f"a {_words([str(x) for x in axes['dn_length']])}-bar Donchian channel, "
                                              "the close is above the 200-bar EMA and (when on) the last closed "
                                              "15-minute EMA(38) is above EMA(62). Fills until 30 minutes before the "
                                              "session close. Exit when the close crosses under the channel midpoint or "
                                              "the rising lower line (or the midpoint only), at the next open."},
                {"label": "Shared", "text": "Decided on a bar's close, filled at the next bar's open; Donchian wins a "
                                            "same-bar tie. Optional stop at "
                                            f"{_words(atr_stops)} × ATR(14) from the entry, live inside each bar. "
                                            "Everything is closed at the day session's last close. As many whole "
                                            f"{sym} contracts as the account covers at full contract value (no "
                                            f"leverage), starting from ${ec.starting_equity:,.0f}."},
            ],
            "axes": [{"label": LABELS[ax], "values": [_val(ax, v) for v in vals]} for ax, vals in axes.items()],
            "grid_size": n,
            "length_note": ("Lengths are in bars of the chosen bar size; windows are minutes from the day-session open "
                            f"({ss.label}). Settings a setup doesn't use are not varied, so the grid has no duplicates."),
        },
        "funnel": funnel,
        "stable": {"n": s4.height, "axes": stable, "by_timeframe": stable_by_tf},
        "ablation": ablation,
        "length_map": length_map,
        "luck": luck,
        "finalists": finalists,
        "short_labels": SHORT,
        "exit_labels": [["signal", "signal", "exit signal"], ["eod", "close", "session close"], ["stop", "stop", "stop"]],
        "local_moves": [[k, v] for k, v in MOVES.items()],
        "benchmark": {"label": f"Holding {sym} (rolled, unlevered)", **_buy_and_hold(fcfg, sym)},
        "transfer_symbol": fcfg.confidence.transfer_symbol,
        "dsr": {"effective_trials": dsr["effective_trials"]["li_ji"], "raw_trials": dsr["trial_count_options"]["raw"]},
        "assumptions": [
            f"Data: Databento CME continuous front month ({sym}.v.0), 1-minute bars aggregated to "
            f"{_words([t.replace('min', ' minutes') for t in fcfg.data.timeframes], 'and')}. "
            "Rolls are back-adjusted so the roll gap is not treated as a price move.",
            "Indicators see ALL-HOURS bars (the full CME session, drawn the way TradingView draws it), because the video's "
            "indicators were read off such a chart. Trades happen only in the day session "
            f"({ss.label}) on NYSE trading days, and nothing is held overnight.",
            "The trendline indicators are ports of public TradingView scripts. Simple Auto Trend Lines only draws lines "
            "on the last bar, so its alerts are replayed as they would have fired live. The hourly RSI-trendline filter "
            "is an approximation of its script. Sources and versions are in pine/SOURCES.md.",
            "The video's clock windows for NQ (09:30–11:30 Two-Way, 09:30–15:30 Donchian) are restated as minutes from "
            "each market's day-session open and to its close. The video's other settings (pivot strength 5, Chandelier "
            "22, EMA 38/62 on 15 minutes, RSI on 1 hour) are reused unchanged on every market and both bar sizes.",
            f"Costs: {ec.slippage_ticks_market:g} tick slippage per side (stops too) and "
            f"${ec.commission_per_contract:.2f} commission per contract per side, including the session-close exit.",
            "Signals are decided on a bar's close and filled at the next bar's open. Stops are live inside each bar and "
            "fill at the worse of the bar's open and the stop.",
            "Each trade uses the whole account in whole contracts with no leverage, the same as the other futures "
            "runs; the stop changes where the trade exits, not how big it is.",
            "Sharpe uses daily mark-to-market returns (√252), with idle cash earning 0%. Time in market is the share "
            "of day-session bars with an open position.",
            ("The grid's axes were chosen from an earlier single-change study of the video rules on NQ 2018–2022, so "
             "NQ's development years are not fresh for this grid." if sym == "NQ" else
             f"The grid and its fixed values were chosen from NQ results only; nothing from {sym} shaped them."),
            "Holdout (2025 onward) has not been run. It is a one-time final test and needs an explicit go-ahead.",
        ],
        "source": f"trendline-hedge-backtest/runs/funnel/{experiment_id}/ · {config.as_posix()}",
    }
    path = out_root / sym / (f"{key}__{variant}.json" if variant else f"{key}.json")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, indent=1))
    typer.echo(f"wrote {path}")


if __name__ == "__main__":
    app()
