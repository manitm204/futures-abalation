"""Export a finished gap-fade funnel run to the JSON format the shared results site renders
(../futures-results/), the same shape as ../value-area-backtest/scripts/export_results_json.py writes.

One file per (market, version): futures-results/data/<MARKET>/gap_fade_v1.json.
Re-running overwrites that file only. Then rebuild the pages:  python ../futures-results/build.py
(the page is "futures-results/gap fade/index.html").

Works after `develop` alone (validation columns are then empty and stage 8 shows "not run") and
again after `validate` and the luck benchmark. Reads only development and validation outputs;
holdout data is never touched.

Usage:
  PYTHONPATH=. python scripts/export_results_json.py --experiment-id gf_es_v1 \
      --config configs/funnel/gf_funnel_es_v1.yaml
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
from src.experiments.gf_grid import AXES_GF_V1, AXES_GF_V2, AXES_GF_V2_RTY, AXES_GF_V2_YM
from src.experiments.funnel_config import load_execution_config, load_funnel_config

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SITE_ROOT = PROJECT_ROOT.parent / "futures-results"
app = typer.Typer(add_completion=False)

# strategy -> (axes, file-key prefix, tab label prefix, heat-map axes (rows, cols))
SPACES = {
    "gap_fade_v1": (AXES_GF_V1, "gap_fade", "Gap fade", ("entry", "exit")),
    "gap_fade_v2": (AXES_GF_V2, "gap_fade", "Gap fade", ("plan", "filter")),
    "gap_fade_v2_rty": (AXES_GF_V2_RTY, "gap_fade", "Gap fade", ("entry", "filter")),
    "gap_fade_v2_ym": (AXES_GF_V2_YM, "gap_fade", "Gap fade", ("entry", "filter")),
}
SETUP_TEXT = {"A": "A · fade at the open, outside the prior range, extreme stop",
              "B": "B · 15-min confirmation, outside, 0.25 ATR stop",
              "C": "C · 15-min range break, outside, 0.5 ATR stop",
              "D": "D · control: gap to the range midpoint, 15-min confirmation"}


def _uses(ax: str) -> pl.Expr:
    """Every setting is used by every version (the grid has nothing pinned)."""
    return pl.lit(True)


def _shown(ax: str, rec: dict) -> str:
    return _val(ax, rec[ax])


MARKET_NAMES = {"ES": "E-mini S&P 500", "NQ": "E-mini Nasdaq-100", "YM": "E-mini Dow", "RTY": "E-mini Russell 2000",
                "CL": "Crude oil", "GC": "Gold", "6E": "Euro FX", "6J": "Japanese yen", "ZN": "10-year T-note",
                "ZB": "30-year T-bond"}
LABELS = {
    "timeframe": "Bar size", "anchor": "Gap measured to", "gap_min": "Minimum gap", "gap_max": "Maximum gap",
    "gap_loc": "Open location", "entry": "Entry", "target": "Target", "stop": "Stop", "exit": "Time exit",
    "side": "Side", "setup": "Setup (v1 NQ winners)", "filter": "Filter", "plan": "Trade management",
}
SHORT = {"timeframe": "Bar", "anchor": "Anchor", "gap_min": "Min gap", "gap_max": "Max gap", "gap_loc": "Open",
         "entry": "Entry", "target": "Target", "stop": "Stop", "exit": "Exit", "side": "Side",
         "setup": "Setup", "filter": "Filter", "plan": "Plan"}
MOVES = {"gap_min": "Min gap", "gap_max": "Max gap", "entry_m": "Entry minutes", "stop_f": "Stop",
         "exit_min": "Time exit", "fill_f": "Target share", "act_f": "Activation", "trail_atr": "Trail",
         "on_f": "Overnight share", "vol_ratio": "Vol ratio"}


def _val(axis: str, v) -> str:
    if axis == "anchor":
        return {"pc": "prior close (the gap)", "mid": "prior range midpoint (control)"}.get(v, str(v))
    if axis == "gap_min":
        return f"≥ {float(v):g} ATR"
    if axis == "gap_max":
        return {"1.0": "≤ 1 ATR", "none": "no cap"}.get(str(v), str(v))
    if axis == "gap_loc":
        return {"any": "any", "inside": "inside prior range", "outside": "outside prior range"}.get(v, str(v))
    if axis == "setup" or (axis == "entry" and v in SETUP_TEXT):
        return SETUP_TEXT.get(v, str(v))
    if axis == "filter":
        return {"none": "none", "no_mon": "skip Mondays", "with": "gap continues prior day's move",
                "against": "gap reverses prior day's move", "on_ext": "open at the overnight extreme",
                "on_in": "open inside the overnight range", "vol_hi": "high-vol regime (ATR14 > ATR60)",
                "vol_lo": "low-vol regime (ATR14 ≤ ATR60)"}.get(v, str(v))
    if axis == "plan":
        return {"full": "target: gap filled", "half": "target: half the remaining gap", "none": "no target",
                "p50": "half off at 50%, rest to the fill, stop to entry",
                "be50": "stop to entry after 50%, target the fill",
                "trail": "trail 0.25 ATR after 50%, no target"}.get(v, str(v))
    if axis == "stop" and v in ("base", "gap1"):
        return {"base": "the setup's own", "gap1": "one gap-width beyond the open"}[v]
    if axis == "entry":
        return {"open": "at the open (09:31 fill)", "conf5": "first 5 min back toward the gap",
                "conf10": "first 10 min back toward the gap", "conf15": "first 15 min back toward the gap",
                "conf20": "first 20 min back toward the gap", "conf30": "first 30 min back toward the gap",
                "brk10": "break of the 10-min range", "brk15": "break of the 15-min range",
                "brk30": "break of the 30-min range"}.get(v, str(v))
    if axis == "target":
        return {"half": "half the gap", "full": "gap filled", "none": "none"}.get(v, str(v))
    if axis == "stop":
        return {"ext": "beyond the session extreme", "atr0.15": "0.15 ATR", "atr0.25": "0.25 ATR", "atr0.35": "0.35 ATR",
                "atr0.5": "0.5 ATR", "gap0.5": "half a gap-width beyond the open",
                "gap1": "one gap-width beyond the open"}.get(v, str(v))
    if axis == "gap_min":
        return f"≥ {float(v):g} ATR"
    if axis == "exit":
        return {"60m": "open + 1 h (10:30 indexes)", "120m": "open + 2 h (11:30 indexes)",
                "eod": "session close"}.get(v, str(v))
    if axis == "side":
        return {"both": "long and short", "long": "long only (fade gap-downs)",
                "short": "short only (fade gap-ups)"}.get(v, str(v))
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
    key: str = typer.Option("", help="File name / tab id under data/<MARKET>/ (default: gap_fade_<version>)"),
    label: str = typer.Option("", help="Strategy tab label (default: Gap fade - <version>)"),
    variant: str = typer.Option("", help="Optional variant id (e.g. 15m) when one strategy tab holds several runs"),
    variant_label: str = typer.Option("", help="Button text for the variant (default: the variant id)"),
    out_root: Path = typer.Option(SITE_ROOT / "data"),
) -> None:
    fcfg = load_funnel_config(config)
    ec = load_execution_config(fcfg)
    if fcfg.strategy not in SPACES:
        raise typer.BadParameter(f"exporter knows the gap-fade spaces {sorted(SPACES)} only")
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
    nudges = (f"the minimum gap by ±{lo.gap_atr_abs:g} ATR (a 1-ATR cap by ±{4 * lo.gap_atr_abs:g}), the confirmation / "
              f"opening-range minutes by ±{lo.int_rel:.0%}, an ATR stop by ±{lo.stop_f_abs:g} ATR (the extreme stop only "
              f"outward), the time exit by ±{lo.exit_abs} minutes and the target's share of the gap by ±{lo.fill_f_abs:g}. "
              "A setting that only works at one exact level fails here")
    funnel = [
        {"name": "Start", "sub": "every combination", "n": n,
         "why": f"All {n:,} versions backtested once on {dev_w.start.year}–{dev_w.end.year} data."},
        {"name": "1 · Integrity", "sub": "no cheating", "n": st["1"]["passed"],
         "why": f"Per-trade checks on every version, with every trade re-derived by a separate bar-by-bar "
                f"reference loop (with its own ATR and prior-session levels): each entry followed a qualifying gap and "
                f"its entry trigger, filled at the next open before the time exit, at most one trade a session; exits "
                f"came at the first stop touch, the target trade-through, the time exit or the "
                f"session close, fills were never "
                f"better than the rule, and nothing was held overnight. Plus "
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
                         "pct_profitable": _num((g["dev_net_return"] > 0).mean()),
                         "median_sharpe": _num(g["dev_sharpe"].median()),
                         "p90_sharpe": _num(g["dev_sharpe"].quantile(0.9)),
                         "n_stage3": int((g["s3_status"] == "pass").sum()),
                         "n_survivors": int((g["s7_status"] == "pass").sum())})
        ablation.append({"axis": ax, "label": LABELS[ax], "values": rows})

    # ---- random-entry ("luck") benchmark, if run (scripts/run_fb_random_benchmark.py) ----
    luck_path = exp / "random_benchmark.json"
    luck_raw = json.loads(luck_path.read_text()) if luck_path.exists() and val else None
    luck_by_id = {f["config_id"]: f for f in luck_raw["finalists"]} if luck_raw else {}
    luck = None
    if luck_raw:
        def _match(g):  # the finalists this curve is for (only axes the settings show)
            meta = luck_raw["groups"][g]
            out = {ax: _val(ax, meta[ax]) for ax in ("timeframe", "entry", "side")
                   if ax in axes and len(axes[ax]) > 1 and ax in meta}
            if "setup" in axes:
                out["setup"] = _val("setup", meta["entry"])
            return out

        def _glabel(g):
            meta = luck_raw["groups"][g]
            side = ("long only" if meta["p_long"] >= 0.999 else "short only" if meta["p_long"] <= 0.001
                    else f"{meta['p_long']:.0%} long")
            return f"{_val('entry', meta['entry'])} · {side}"
        luck = {
            "n_sims": luck_raw["n_sims"], "levels": luck_raw["levels"], "method": luck_raw["method"],
            "curves": [{"timeframe": _glabel(g), "match": _match(g), "rows": rows,
                        "trade_bars": [luck_raw["groups"][g]["median_trade_bars"], luck_raw["groups"][g]["mean_trade_bars"]],
                        "p_long": luck_raw["groups"][g]["p_long"]}
                       for g, rows in luck_raw["curves"].items()],
            "text": (f"For every whole-percent time in market in each group's {val_w.start.year}–{val_w.end.year} "
                     f"range, {luck_raw['n_sims']} random runs trade {sym} at random times on random days. Each "
                     "group is one entry rule and side mode. The random trades never overlap and stay inside "
                     "one session, closing by its last bar. Their lengths "
                     "are drawn from that group's own finalist trades, so trade counts and costs match. Each is long with the "
                     "group's actual long share of trades, otherwise short. "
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
            "exits": {"target": d["full_n_target_exits"], "time": d["full_n_time_exits"], "eod": d["full_n_eod_exits"],
                      "stop": d["full_n_stop_exits"]},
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
            **({"summary": (f"Gap fade v2 ({sym}): the core of the v1 {sym} validation passers, with new values around "
                            "it (confirmation windows, stop sizes, smaller gaps), one extra filter at a time and several "
                            "ways to manage the trade. Built from v1's 2023–2024 validation results, so that period is "
                            "selection data here: only the holdout can confirm a v2 result."),
                "formula": "v1 winning core → new values around it → one filter → managed exit",
                "rules": [
                    {"label": "Core", "text": "Gap to the prior close; open location "
                     f"{_words([_val('gap_loc', x) for x in axes['gap_loc']])}; entry "
                     f"{_words([_val('entry', x) for x in axes['entry']])}; side "
                     f"{_words([_val('side', x) for x in axes['side']])}; minimum gap "
                     f"{_words([_val('gap_min', x) for x in axes['gap_min']])}, no maximum."},
                    {"label": "Filters", "text": "One at a time: " + _words([_val('filter', x) for x in axes['filter']])
                     + ". Every version waits 61 sessions (the ATR60)."},
                    {"label": "Exits", "text": "R = the distance from the fill to the prior close (the gap must still be "
                     "open at the fill). Management: " + _words([_val('plan', x) for x in axes['plan']]) + ". Stop: "
                     + _words([_val('stop', x) for x in axes['stop']]) + ". Time exit: "
                     + _words([_val('exit', x) for x in axes['exit']]) + f". As many whole {sym} contracts as the "
                     f"account covers (no leverage), from ${ec.starting_equity:,.0f}."},
                ]} if "plan" in axes and "setup" not in axes else
               {"summary": ("Gap fade v2 (NQ): the four setups that passed v1 validation on NQ (A–C fade the gap to "
                            "the prior close when the open is outside the prior range; D is the midpoint control), "
                            "with one extra filter at a time and six ways to manage the trade. Built from v1's "
                            "2023–2024 validation results, so that period is selection data here: only the holdout "
                            "can confirm a v2 result."),
                "formula": "v1 winning setup → one filter (weekday, prior day, overnight position, regime) → "
                           "managed exit (target, half off + breakeven, breakeven, trail)",
                "rules": [
                    {"label": "Setups", "text": " · ".join(SETUP_TEXT.values()) + ". Minimum gap "
                     f"{_words([_val('gap_min', x) for x in axes['gap_min']])}, no maximum; side "
                     f"{_words([_val('side', x) for x in axes['side']])}."},
                    {"label": "Filters", "text": "One at a time: " + _words([_val('filter', x) for x in axes['filter']])
                     + ". 'At the overnight extreme' = the open sits in the 25% of the overnight range nearest the gap "
                       "side (a gap up opening at the overnight high). Every version waits 61 sessions (the ATR60)."},
                    {"label": "Exits", "text": "R = the distance from the fill to the gap's anchor (the gap must "
                     "still be open at the fill). Management: " + _words([_val('plan', x) for x in axes['plan']])
                     + ". Stop: " + _words([_val('stop', x) for x in axes['stop']]) + ". Time exit: "
                     + _words([_val('exit', x) for x in axes['exit']]) + ". Half off needs ≥2 contracts. "
                     f"As many whole {sym} contracts as the account covers (no leverage), from "
                     f"${ec.starting_equity:,.0f}."},
                ]} if "plan" in axes else {
            "summary": ("Fading the opening gap: when the day session opens away from the previous session's close, "
                        "trade back toward that close. Gap-fill statistics are among the most shared day-trading edges. "
                        "Picked to counter the long-equity morning book: it loses on the days a gap keeps going, the days "
                        "the breakout / trend strategies earn most. The anchor axis puts the real gap (to the prior close) "
                        "next to a control that measures the same open to the prior range's midpoint, so the page answers "
                        "whether the prior close is a magnet or this is just opening mean reversion."),
            "formula": "open away from yesterday's close → fade it → exit at half / full fill, a stop or a time exit",
            "rules": [
                {"label": "Gap", "text": "Gap = the day-session open − the previous day session's close (or, for the control, "
                                         "the midpoint of its high-low range), measured in ATR (the mean true range of the "
                                         f"previous 14 day sessions). Minimum gap {_words([_val('gap_min', x) for x in axes['gap_min']])}; "
                                         f"maximum {_words([_val('gap_max', x) for x in axes['gap_max']])}; open location "
                                         f"{_words([_val('gap_loc', x) for x in axes['gap_loc']])}; side "
                                         f"{_words([_val('side', x) for x in axes['side']])}."},
                {"label": "Entry", "text": "Against the gap: short a gap up, buy a gap down. Entry "
                                           f"{_words([_val('entry', x) for x in axes['entry']])} (the break must close by "
                                           "45 minutes after the open); every decision is a 1-minute close, filled at the next "
                                           "1-minute open. One trade per session."},
                {"label": "Exit", "text": f"Target: {_words([_val('target', x) for x in axes['target']])} (a resting limit that "
                                          "needs a one-tick trade-through). Stop: "
                                          f"{_words([_val('stop', x) for x in axes['stop']])}, live inside each bar. Time exit: "
                                          f"{_words([_val('exit', x) for x in axes['exit']])}, at that bar's open. As many whole "
                                          f"{sym} contracts as the account covers at full contract value (no leverage), "
                                          f"starting from ${ec.starting_equity:,.0f}."},
            ]}),
            "axes": [{"label": LABELS[ax], "values": [_val(ax, v) for v in vals]} for ax, vals in axes.items()],
            "grid_size": n,
            "length_note": (f"Times are minutes from the day-session open ({ss.label}). The first session after a contract "
                            "roll is skipped, and no session trades until the 14-session ATR exists. Every setting "
                            "applies to every version."),
        },
        "funnel": funnel,
        "stable": {"n": s4.height, "axes": stable, "by_timeframe": stable_by_tf},
        "ablation": ablation,
        "length_map": length_map,
        "luck": luck,
        "finalists": finalists,
        "short_labels": SHORT,
        "exit_labels": [["target", "target", "target"], ["time", "time", "time exit"], ["eod", "close", "session close"],
                        ["stop", "stop", "stop"]],
        "local_moves": [[k, v] for k, v in MOVES.items()],
        "benchmark": {"label": f"Holding {sym} (rolled, unlevered)", **_buy_and_hold(fcfg, sym)},
        "transfer_symbol": fcfg.confidence.transfer_symbol,
        "dsr": {"effective_trials": dsr["effective_trials"]["li_ji"], "raw_trials": dsr["trial_count_options"]["raw"]},
        "assumptions": [
            f"Data: Databento CME continuous front month by volume ({sym}.v.0), 1-minute bars with volume. Rolls are "
            "back-adjusted so the roll gap is not treated as a price move; the first session after a roll is skipped.",
            "The gap is measured from the previous day session's last 1-minute close (16:00 NY for the indexes), not "
            "the exchange settlement price, to the first day-session 1-minute open. Trades happen only "
            f"in the day session ({ss.label}) on NYSE trading days, and nothing is held overnight.",
            "Even the 'at the open' entry is decided at the first 1-minute close and filled at the next 1-minute open "
            "(09:31 for the indexes). Targets need a one-tick trade-through; a bar touching stop and target is a stop.",
            f"Costs: {ec.slippage_ticks_market:g} tick slippage per side (stops too) and "
            f"${ec.commission_per_contract:.2f} commission per contract per side, including the session-close exit.",
            "Stops are live inside each bar and fill at the worse of the bar's open and the stop.",
            "Each trade uses the whole account in whole contracts with no leverage, the same as the other futures "
            "runs; the stop changes where the trade exits, not how big it is.",
            "Sharpe uses daily mark-to-market returns (√252), with idle cash earning 0%. Time in market is the share "
            "of day-session bars with an open position.",
("The grid was specified before any gap-fade result was seen on any market; "
             f"{sym} 2018–2022 has been read for many other families."),
            "Holdout (2025 onward) has not been run. It is a one-time final test and needs an explicit go-ahead.",
        ],
        "source": f"gap-fade-backtest/runs/funnel/{experiment_id}/ · {config.as_posix()}",
    }
    path = out_root / sym / (f"{key}__{variant}.json" if variant else f"{key}.json")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, indent=1))
    typer.echo(f"wrote {path}")


if __name__ == "__main__":
    app()
