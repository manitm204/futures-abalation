"""The book's ES sleeve with Trendline Hedge ES #3 added: sizing first, then the book with all four ES strategies
and with each one left out.

ES strategies: S7 BB-KC #271, S9 BB-KC #14, S11 mean-rev #8 (re-entry), TH = Trendline Hedge ES v2 #3.
Other book legs (S2, S4, S6, S8, S10) keep their config.yaml sizes in every variant.

Sizing (2018-2024 trades only; prices = the 25 Nov 2026 closes in config.yaml, ES 7,249):
  trade  rule B as the bot uses it: round($400 / p90 losing TRADE per micro), min 1
  day    rule B on days: round($400 / p90 losing DAY per micro, the strategy alone), min 1. Same as `trade`
         for a strategy with about one trade a day or fewer; smaller for one that can lose several times a day.
Book rules as the bot: one trade per market at a time, first come first served; ES and NQ never opposite.
  PYTHONPATH=scripts python3 scripts/book_es_sleeve.py
"""
import glob
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import polars as pl

sys.path.insert(0, str(Path(__file__).resolve().parent))
from portfolio_review import CANDS, PERIODS, calendar, load_trades, stats  # noqa: E402

CANDS["ES mean-rev #8 (re-entry)"] = ("mr_es_8_reentry", "ES", "mean reversion", "S11")
CANDS["ES trendline #3"] = ("th_es_3", "ES", "trendline hedge", "new")
ID = {"NQ open-sweep #64": "S2", "RTY month-end #51": "S4", "NQ noise-band #1": "S6", "ES BB-KC #271": "S7",
      "NQ month-end #77": "S8", "ES BB-KC #14": "S9", "GC open-sweep #7": "S10", "ES mean-rev #8 (re-entry)": "S11",
      "ES trendline #3": "TH"}
NAME = {v: k for k, v in ID.items()}
CONFIG = {"S2": 3, "S4": 5, "S6": 1, "S7": 2, "S8": 1, "S9": 2, "S10": 6, "S11": 1}
ES4 = ["S7", "S9", "S11", "TH"]
ES_PX, MES = 7249.0, 5.0
CAL_END = "2024-12-31"
ROOT = Path(__file__).resolve().parents[2]

T = load_trades()
D = calendar(T)
P = {k: v for k, v in PERIODS.items() if k != "all"}

# ---- sizing
fs = sorted(glob.glob(str(ROOT / "mean-reversion-backtest/data/clean/symbol=ES/timeframe=1min/year=*/month=*/part-0.parquet")))
df = pl.concat([pl.read_parquet(f, columns=["bar_open_ts", "open", "price_adjustment"]) for f in fs]).sort("bar_open_ts")
px = pd.Series((df["open"] - df["price_adjustment"]).to_numpy(),
               index=pd.DatetimeIndex(df["bar_open_ts"].dt.replace_time_zone(None).to_numpy()))
rows = []
for sid in ES4:
    t = T[NAME[sid]]
    t = t[t.entry_ts <= CAL_END]
    notional = np.array([px.asof(x) for x in t.entry_ts]) * MES
    pct = t.pnl_micro / notional
    p90_trade = float((-pct[pct < 0]).quantile(0.9))
    dpct = pd.Series(pct.values, index=t.session.values).groupby(level=0).sum()
    p90_day = float((-dpct[dpct < 0]).quantile(0.9))
    rows.append({"id": sid, "trades/yr": round(len(t) / 7), "trade days/yr": round(dpct.size / 7),
                 "p90 losing trade $/micro": round(p90_trade * ES_PX * MES), "p90 losing day $/micro": round(p90_day * ES_PX * MES),
                 "worst day $/micro": round(-dpct.min() * ES_PX * MES),
                 "size trade-rule": int(max(1, round(400 / (p90_trade * ES_PX * MES)))),
                 "size day-rule": int(max(1, round(400 / (p90_day * ES_PX * MES)))),
                 "config.yaml": CONFIG.get(sid, "-")})
SZ = pd.DataFrame(rows).set_index("id")
print("Sizing (2018-2024 trades, ES 7,249, $400 target)")
print(SZ.T.to_string(), "\n")


def bot_book(ids):
    allt = pd.concat([T[NAME[i]] for i in ids], ignore_index=True).sort_values(["entry_ts", "strategy"]).reset_index(drop=True)
    keep, open_ = np.zeros(len(allt), bool), []
    for i, r in enumerate(allt.itertuples(index=False)):
        open_ = [o for o in open_ if o[0] > r.entry_ts]
        if any(m == r.market for _, m, _ in open_):
            continue
        if any({m, r.market} == {"ES", "NQ"} and sd != r.side for _, m, sd in open_):
            continue
        keep[i] = True
        open_.append((r.exit_end, r.market, r.side))
    return allt[keep]


def run(ids, sizes):
    k = bot_book(ids)
    pnl = k.pnl_micro * k.strategy.map(lambda n: sizes[ID[n]])
    d = pnl.groupby(k.session).sum().reindex(D, fill_value=0.0)
    out = {}
    for p, (a, b) in P.items():
        s = stats(d[a:b])
        out[f"{p} $/yr"] = round(s["per_year"])
        out[f"{p} Sharpe"] = round(s["sharpe"], 2)
    s = stats(d)
    out["all Sharpe"], out["max DD"], out["worst day"] = round(s["sharpe"], 2), round(s["max_dd"]), round(s["worst_day"])
    out["days < -$1k"] = int((d < -1000).sum())
    out["trade PF"] = round(pnl[pnl > 0].sum() / -pnl[pnl < 0].sum(), 2)
    return out


OTHERS = [i for i in CONFIG if i not in ES4]
for label, rule in (("A  config.yaml sizes, TH by the trade rule", "trade"),
                    ("B  every ES strategy by the day rule", "day")):
    sizes = dict(CONFIG)
    if rule == "trade":
        sizes["TH"] = int(SZ.loc["TH", "size trade-rule"])
    else:
        sizes.update({i: int(SZ.loc[i, "size day-rule"]) for i in ES4})
    print(f"=== {label}: " + ", ".join(f"{i} x{sizes[i]}" for i in ES4))
    res = {"current book (no TH)": run(OTHERS + ["S7", "S9", "S11"], sizes),
           "all 4 ES": run(OTHERS + ES4, sizes)}
    for drop in ES4:
        res[f"all 4 minus {drop}"] = run(OTHERS + [i for i in ES4 if i != drop], sizes)
    res["no ES at all"] = run(OTHERS, sizes)
    print(pd.DataFrame(res).to_string(), "\n")

    # ES sleeve alone (bot rules among the four only), for the leave-one-out effect without the other markets
    res = {"ES sleeve: all 4": run(ES4, sizes)}
    for drop in ES4:
        res[f"sleeve minus {drop}"] = run([i for i in ES4 if i != drop], sizes)
    print(pd.DataFrame(res).to_string(), "\n")
