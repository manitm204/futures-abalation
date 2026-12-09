"""Loss-based sizing for the 8-strategy bot book: size each strategy so a chosen loss = a $ amount.

Per strategy, every LOSING trade's loss is measured as a % of the contract's notional at entry
(loss on 1 micro / (raw entry price x $ per point)), so it does not drift with the price level.
The loss level L (max, 75th percentile or median of those losses) comes from 2018-2024 trades
only; 2025-Oct 2026 is out of sample for the sizes.
Size of a trade = target $ / (L x notional of 1 micro at that trade's entry): fractional micros.
At today's price this is the "micros" column in the size table.

Trades: the bot's book rules (one trade per market, ES/NQ never opposite), 1-micro trade lists in
runs/portfolio/review_v1/trades (each micro's P&L already includes $1 commission per round trip,
so costs scale with size). Daily stats on daily closes (an intraday dip is not seen).
  .venv/bin/python scripts/loss_sizing_study.py
"""
import glob
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import polars as pl

sys.path.insert(0, str(Path(__file__).resolve().parent))
import portfolio_review as R
from portfolio_review import CANDS, calendar, combine_sim, load_trades, stats
from sizing_study import CORE

ROOT = Path(__file__).resolve().parents[2]
CANDS["ES mean-rev #8 (re-entry)"] = ("mr_es_8_reentry", "ES", "mean reversion", "S11")
BOOK = CORE + ["ES mean-rev #8 (re-entry)"]
BOT_ID = {"NQ open-sweep #64": "S2", "NQ noise-band #1": "S6", "NQ month-end #77": "S8", "ES BB-KC #271": "S7",
          "ES BB-KC #14": "S9", "RTY month-end #51": "S4", "GC open-sweep #7": "S10", "ES mean-rev #8 (re-entry)": "S11"}
PV = {"NQ": 2.0, "ES": 5.0, "RTY": 5.0, "GC": 10.0}         # $ per point per micro
SYM = {"NQ": "NQ", "ES": "ES", "RTY": "RTY", "GC": "GC"}
CAL_END = "2024-12-31"

T = load_trades()
D = calendar(T)


def bot_book(names):
    allt = pd.concat([T[n] for n in names], ignore_index=True).sort_values(["entry_ts", "strategy"]).reset_index(drop=True)
    keep = np.zeros(len(allt), bool)
    open_ = []
    for i, r in enumerate(allt.itertuples(index=False)):
        open_ = [o for o in open_ if o[0] > r.entry_ts]
        if any(m == r.market for _, m, _ in open_) or any({m, r.market} == {"ES", "NQ"} and s != r.side for _, m, s in open_):
            continue
        keep[i] = True
        open_.append((r.exit_end, r.market, r.side))
    return allt[keep].reset_index(drop=True)


def raw_prices(market: str) -> pd.Series:
    fs = sorted(glob.glob(str(ROOT / f"mean-reversion-backtest/data/clean/symbol={SYM[market]}/timeframe=1min/year=*/month=*/part-0.parquet")))
    df = pl.concat([pl.read_parquet(f, columns=["bar_open_ts", "open", "price_adjustment"]) for f in fs])
    df = df.with_columns((pl.col("open") - pl.col("price_adjustment")).alias("raw")).sort("bar_open_ts")
    return pd.Series(df["raw"].to_numpy(), index=pd.DatetimeIndex(df["bar_open_ts"].dt.replace_time_zone(None).to_numpy()))


book = bot_book(BOOK)
px = {m: raw_prices(m) for m in book.market.unique()}
book["entry_px"] = [px[m].asof(t) for m, t in zip(book.market, book.entry_ts)]
book["notional"] = book.entry_px * book.market.map(PV)          # $ value of 1 micro
book["loss_pct"] = (-book.pnl_micro / book.notional).where(book.pnl_micro < 0)
today_px = {m: float(s.iloc[-1]) for m, s in px.items()}
today_date = max(s.index[-1] for s in px.values()).date()

# ---- the loss levels per strategy (2018-2024 losing trades)
cal = book[book.entry_ts <= CAL_END]
rows = []
L = {}
for n in BOOK:
    lp = cal.loc[(cal.strategy == n), "loss_pct"].dropna()
    m = book.loc[book.strategy == n, "market"].iloc[0]
    notional_now = today_px[m] * PV[m]
    L[n] = {"max": lp.max(), "p90": lp.quantile(0.90), "p75": lp.quantile(0.75), "median": lp.median()}
    rows.append({"strategy": f"{BOT_ID[n]} {n}", "market": m, "losing trades 2018-24": len(lp),
                 "1 micro now ($)": round(notional_now),
                 "median loss $/micro now": round(L[n]["median"] * notional_now),
                 "p75 loss $/micro now": round(L[n]["p75"] * notional_now),
                 "p90 loss $/micro now": round(L[n]["p90"] * notional_now),
                 "max loss $/micro now": round(L[n]["max"] * notional_now),
                 **{f"micros: {k}=$1k": round(1000 / (L[n][k] * notional_now), 2) for k in ("max", "p90", "p75", "median")}})
size_tab = pd.DataFrame(rows).set_index("strategy")
print(f"Prices as of {today_date}:", {m: round(v, 1) for m, v in today_px.items()})
print("\nPer-strategy loss levels (measured 2018-24 as % of notional, shown in $ at today's price) and micros for $1,000"
      " (halve them for $500):")
print(size_tab.to_string())


def run(rule: str | None, target: float):
    b = book.copy()
    if rule is None:
        b["size"] = 1.0
    else:
        b["size"] = [target / (L[n][rule] * nt) for n, nt in zip(b.strategy, b.notional)]
    b["pnl"] = b.pnl_micro * b["size"]
    d = b.groupby("session").pnl.sum().reindex(D, fill_value=0.0)
    s, h, v = stats(d), stats(d["2025":]), stats(d[:CAL_END])
    g, l = b.pnl[b.pnl > 0].sum(), -b.pnl[b.pnl < 0].sum()
    a = combine_sim(d["2024":], 3000, 2000, True, 250)
    st = combine_sim(d["2024":], 4000, 2000, False, 250)
    trade_worst = b.pnl.min()
    return {"$ per year": round(s["per_year"]), "Sharpe": round(s["sharpe"], 2), "PF (trades)": round(g / l, 2),
            "max DD": round(s["max_dd"]), "Calmar": round(s["calmar"], 2), "worst day": round(s["worst_day"]),
            "worst trade": round(trade_worst), "days < -$850": int((d < -850).sum()), "days < -$1,000": int((d < -1000).sum()),
            "2025-26 $/yr": round(h["per_year"]), "2025-26 Sharpe": round(h["sharpe"], 2), "2025-26 max DD": round(h["max_dd"]),
            "std 50K pass (2024+ starts)": f"{a['pass_rate']:.0%} ({a['median_days_to_pass']:.0f}d)",
            "static $4k/$2k pass": f"{st['pass_rate']:.0%} ({st['median_days_to_pass']:.0f}d)" if st["pass_rate"] == st["pass_rate"] else "n/a",
            "avg micros per trade (2026)": round(b.loc[b.entry_ts >= "2026-01-01", "size"].mean(), 2)}, b


res = {"1 micro each": run(None, 0)[0]}
detail = {}
for target in (1000, 500, 400):
    for rule in ("max", "p90", "p75", "median"):
        r, b = run(rule, target)
        res[f"{rule} loss = ${target:,}"] = r
        detail[(rule, target)] = b
out = pd.DataFrame(res)
print("\nBook results, 8 strategies, bot book rules, 2018 - Oct 2026 (fractional micros):")
print(out.to_string())
size_tab.to_csv(R.ROOT / "loss_sizing_sizes.csv")
out.to_csv(R.ROOT / "loss_sizing_results.csv")

# per strategy contribution under each rule ($/yr) to see who dominates
contrib = {}
for k, b in detail.items():
    yrs = len(D) / 252
    contrib[f"{k[0]}=${k[1]}"] = (b.groupby("strategy").pnl.sum() / yrs).round()
c = pd.DataFrame(contrib)
c.index = [f"{BOT_ID[n]} {n}" for n in c.index]
c["1 micro"] = (book.groupby("strategy").pnl_micro.sum() / (len(D) / 252)).round().values
print("\n$ per year by strategy:")
print(c.to_string())
