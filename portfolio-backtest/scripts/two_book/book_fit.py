"""Does a candidate strategy ADD to the live two-account book, or is it leverage / blocked / noise?  (2026-12-12)

Four lenses, each run for the candidates AND (leave-one-out) for every strategy already in the book, so the
candidates are judged against what the current members contribute:

1. Exposure map   minute by minute, where is the rest of the book (same account, and both accounts) when the
                  strategy holds a position? Equity index risk is netted across ES/NQ/YM/RTY with rough
                  per-micro risk weights. Buckets: NEW (book flat in that risk group), STACK (book same side),
                  OPPOSE (book opposite). Time share and the P&L of trades by their majority bucket.
2. Execution      run the bot's rules (one trade per market, ES/NQ/YM never opposite in an account, Topstep
                  cross-account hedging ban, -$850 daily stop, +$2,100 day lock, $1k DLL). Trades of the
                  strategy blocked, book trades it displaces, and the net realized change.
3. Information    Sharpe is leverage-free: if adding a strategy only re-levers bets the book already makes,
                  the account Sharpe does not move. Delta Sharpe (realized, after the rules), the marginal hurdle
                  SR_x > corr(x, account) * SR_account, the residual Sharpe after regressing on every member, and
                  a monthly block bootstrap P(delta Sharpe > 0).
4. Objective      eval pass rate (Topstep Labs 50K rules, engine.evals) for the account with the strategy vs the
                  account WITHOUT it but scaled up to the same daily $ volatility (the "just add contracts" book).

Placebo: each candidate with its average trade P&L removed (same timing, zero edge).
Run: python3 book_fit.py   (system python, from this folder; needs book_local.json and cands.py, both local only)
"""
import sys, json, numpy as np, pandas as pd
from pathlib import Path
from cands import C, R, _one, calendar
from engine import joint, evals

OUT = R / "portfolio-backtest/runs/portfolio/book_fit_v1"; OUT.mkdir(parents=True, exist_ok=True)
# The live book (strategy ids from cands.py -> micros) is private: it lives in the git-ignored book_local.json
# next to this file, {"B1": {"<id>": <micros>, ...}, "B2": {...}}. See book_local.example.json.
_BOOK = json.loads((Path(__file__).with_name("book_local.json")).read_text())
B1, B2 = _BOOK["B1"], _BOOK["B2"]
RISK_W = {"ES": 1.0, "NQ": 2.0, "YM": 0.75, "RTY": 0.6, "GC": 1.0}   # ~ daily $ range per micro, ES = 1
GROUP = {"ES": "EQ", "NQ": "EQ", "YM": "EQ", "RTY": "EQ", "GC": "GC"}
PER = {"2018-24": ("2018-01-01", "2024-12-31"), "2025-26": ("2025-01-01", "2026-12-31"), "all": ("2018-01-01", "2026-12-31")}
# candidate id -> (trades parquet written by a family's extract_*_pick_trades.py, pick name, market)
CANDS = {
    "VA_ES2": ("value-area-backtest/runs/funnel/va_es_v2_picks/trades_es.parquet", "ES #2", "ES"),
    "VA_YM178": ("value-area-backtest/runs/funnel/va_ym_v2_picks/trades_ym.parquet", "YM #178", "YM"),
    "GF_NQ180": ("gap-fade-backtest/runs/funnel/gf_nq_v2_picks/trades_nq.parquet", "NQ #180", "NQ"),
}
VA = {}   # the candidates of this run (set in main from --cands)


def load_va(cid):
    path, pick, mkt = CANDS[cid]
    d = pd.read_parquet(R / path); d = d[d.pick == pick]
    out = pd.DataFrame({"entry_ts": pd.to_datetime(d.entry_time).astype("datetime64[ns]"),
                        "exit_end": pd.to_datetime(d.exit_time).astype("datetime64[ns]") + pd.Timedelta(minutes=1),
                        "side": d.side.values, "pnl_micro": (d.pnl_per_contract.values + 5.0) / 10.0 - 1.0,
                        "session": pd.to_datetime(d.session).dt.normalize()})
    out["sid"], out["market"] = cid, mkt
    return out.sort_values("entry_ts").reset_index(drop=True)


def day_table(k, D, stop=850, lock=2100, dll=1000):
    """Per day: P&L after the bot's -$850 stop / +$2,100 lock (no new entries after either) and the DLL cap,
    plus the lowest realized intraday cumulative."""
    pnl = np.zeros(len(D)); lo = np.zeros(len(D)); pos = {d: i for i, d in enumerate(D)}
    for s, g in k.groupby("session"):
        if s not in pos: continue
        g = g.sort_values("exit_end"); cum = mn = 0.0; stop_t = None
        for e, x, p in zip(g.entry_ts.values, g.exit_end.values, g.pnl.values):
            if stop_t is not None and e >= stop_t: continue
            cum += p; mn = min(mn, cum)
            if stop_t is None and (cum <= -stop or cum >= lock): stop_t = x
        pnl[pos[s]] = max(cum, -dll); lo[pos[s]] = max(mn, -dll)
    return pnl, lo


def realize(T, D, books):
    """books: [ {sid: size}, {sid: size} ] -> kept trades per account, blocked trades, daily P&L per account."""
    ks, blocked = joint(T, [list(b) for b in books], books)
    days = [day_table(k, D) for k in ks]
    return ks, blocked, days


def sharpe(x):
    x = np.asarray(x, float); return x.mean() / x.std() * np.sqrt(252) if x.std() > 0 else np.nan


def per_mask(D, p):
    a, b = PER[p]; return (D >= a) & (D <= b)


def boot_dsr(base, new, D, n=2000, seed=7):
    """Monthly block bootstrap of the paired daily series: P(Sharpe(new) > Sharpe(base))."""
    rng = np.random.default_rng(seed); mon = pd.PeriodIndex(D, freq="M"); u = mon.unique()
    blocks = [np.flatnonzero(mon == m) for m in u]; wins = 0; ds = []
    for _ in range(n):
        idx = np.concatenate([blocks[i] for i in rng.integers(0, len(blocks), len(blocks))])
        d = sharpe(new[idx]) - sharpe(base[idx]); ds.append(d); wins += d > 0
    return wins / n, np.percentile(ds, [5, 95])


# ---------- lens 1: exposure map ----------
def minute_grid(D):
    t0 = np.datetime64(str(D[0].date()), "m") - np.timedelta64(2, "D"); t1 = np.datetime64(str(D[-1].date()), "m") + np.timedelta64(3, "D")
    return t0, int((t1 - t0) / np.timedelta64(1, "m"))


def net_exposure(trades, sizes, t0, n):
    """Signed risk-weighted net exposure per risk group on a 1-minute grid."""
    out = {}
    for g in ("EQ", "GC"):
        diff = np.zeros(n + 1)
        tt = trades[trades.market.map(GROUP) == g]
        if len(tt):
            a = ((tt.entry_ts.values.astype("datetime64[m]") - t0) / np.timedelta64(1, "m")).astype(int)
            b = ((tt.exit_end.values.astype("datetime64[m]") - t0) / np.timedelta64(1, "m")).astype(int)
            v = tt.side.values * tt.sid.map(sizes).values * tt.market.map(RISK_W).values
            ok = (a >= 0) & (b <= n)
            np.add.at(diff, a[ok], v[ok]); np.add.at(diff, b[ok], -v[ok])
        out[g] = np.cumsum(diff)[:n]
    return out


def exposure_map(x, ref_exp, t0, n):
    """x: one strategy's trades (paper, unfiltered). Share of its in-market minutes in each bucket and the
    P&L / count of its trades by their majority bucket."""
    tm = {"NEW": 0, "STACK": 0, "OPPOSE": 0}; tr = {k: [0, 0.0] for k in tm}
    for e, xe, sd, mk, p in zip(x.entry_ts.values, x.exit_end.values, x.side.values, x.market.values, x.pnl_micro.values):
        a = int((e.astype("datetime64[m]") - t0) / np.timedelta64(1, "m")); b = int((xe.astype("datetime64[m]") - t0) / np.timedelta64(1, "m"))
        if a < 0 or b > n or b <= a: continue
        seg = ref_exp[GROUP[mk]][a:b] * sd
        c = {"NEW": int((np.abs(seg) < 1e-9).sum()), "STACK": int((seg > 1e-9).sum()), "OPPOSE": int((seg < -1e-9).sum())}
        for k in tm: tm[k] += c[k]
        maj = max(c, key=c.get); tr[maj][0] += 1; tr[maj][1] += p
    tot = sum(tm.values()) or 1; ntr = sum(v[0] for v in tr.values()) or 1
    return {**{f"time {k}%": round(100 * v / tot) for k, v in tm.items()},
            **{f"trades {k}%": round(100 * tr[k][0] / ntr) for k in tr},
            **{f"$/tr {k}": round(tr[k][1] / tr[k][0], 1) if tr[k][0] else None for k in tr}}


# ---------- lens 2-4 for one "add strategy c to account a" move ----------
def evaluate_add(T, D, base_books, c, a, size, label, t0, n, regress_on=None):
    with_books = [dict(b) for b in base_books]; with_books[a][c] = size
    kb, blk_b, db = realize(T, D, base_books)
    kw, blk_w, dw = realize(T, D, with_books)
    A0, A1 = db[a][0], dw[a][0]
    tot0, tot1 = db[0][0] + db[1][0], dw[0][0] + dw[1][0]
    xk = kw[a][kw[a].sid == c]
    x_paper = T[c]
    x_blocked = blk_w[blk_w.sid == c]
    # book trades displaced by c (kept in base, not kept with c)
    key = lambda k: set(zip(k.sid, k.entry_ts))
    kept0 = key(pd.concat(kb)); kept1 = key(pd.concat(kw))
    disp = pd.concat(kb); disp = disp[[(s, e) not in kept1 for s, e in zip(disp.sid, disp.entry_ts)] & (disp.sid != c)]
    xd = xk.groupby("session").pnl.sum().reindex(D, fill_value=0.0).values
    rows = {}
    for p in PER:
        m = per_mask(D, p)
        r = {"move": label, "strategy": c, "account": f"B{a+1}", "size": size, "period": p}
        r["x trades/yr"] = round(len(xk[(xk.session >= PER[p][0]) & (xk.session <= PER[p][1])]) / (m.sum() / 252), 1)
        pb = x_blocked[(x_blocked.session >= PER[p][0]) & (x_blocked.session <= PER[p][1])]
        pp = x_paper[(x_paper.session >= PER[p][0]) & (x_paper.session <= PER[p][1])]
        r["x blocked%"] = round(100 * len(pb) / max(len(pp), 1))
        r["blocked $/tr (paper)"] = round(pb.pnl_micro.mean() * size, 1) if len(pb) else None
        pd_ = disp[(disp.session >= PER[p][0]) & (disp.session <= PER[p][1])]
        r["book trades displaced/yr"] = round(len(pd_) / (m.sum() / 252), 1)
        r["displaced $/yr"] = round(pd_.pnl.sum() / (m.sum() / 252))
        r["x realized $/yr"] = round(xd[m].sum() / (m.sum() / 252))
        r["acct d$/yr"] = round((A1[m].sum() - A0[m].sum()) / (m.sum() / 252))
        r["SR x"] = round(sharpe(xd[m]), 2)
        r["corr(x, rest of acct)"] = round(np.corrcoef(xd[m], A1[m] - xd[m])[0, 1], 2)
        r["SR acct before"] = round(sharpe(A0[m]), 2); r["SR acct after"] = round(sharpe(A1[m]), 2)
        r["dSR acct"] = round(sharpe(A1[m]) - sharpe(A0[m]), 3)
        r["hurdle"] = round(r["corr(x, rest of acct)"] * sharpe(A1[m] - xd[m]), 2)
        r["dSR both accts"] = round(sharpe(tot1[m]) - sharpe(tot0[m]), 3)
        if regress_on is not None:
            Xm = np.column_stack([regress_on[s][m] for s in regress_on if s != c] + [np.ones(m.sum())])
            beta, *_ = np.linalg.lstsq(Xm, xd[m], rcond=None); res = xd[m] - Xm[:, :-1] @ beta[:-1]
            ss = ((xd[m] - xd[m].mean()) ** 2).sum()
            r["R2 on members"] = round(1 - ((xd[m] - Xm @ beta) ** 2).sum() / ss, 3) if ss > 0 else None
            r["residual SR"] = round(sharpe(res), 2)
        pw, ci = boot_dsr(A0[m], A1[m], D[m])
        r["P(dSR>0)"] = round(pw, 2); r["dSR 90% CI"] = f"{ci[0]:+.2f}..{ci[1]:+.2f}"
        # objective: eval with c vs without c scaled to the same daily $ vol
        k = A1[m].std() / A0[m].std() if A0[m].std() > 0 else 1.0
        r["vol x"] = round(k, 3)
        rows[p] = r
    # evals on the whole calendar (start-date windows), reported by period of the start day
    scaled = [dict(b) for b in base_books]; kfull = dw[a][0].std() / db[a][0].std()
    scaled[a] = {s: v * kfull for s, v in scaled[a].items()}
    ks_, _, dsc = realize(T, D, scaled)
    o_base, o_with, o_scaled = (evals(d[a][0], d[a][1], D) for d in (db, dw, dsc))
    for p in PER:
        idx = [i for i in range(len(D)) if o_base[i][0] is not None and PER[p][0] <= str(D[i].date()) <= PER[p][1]]
        for nm, o in (("base", o_base), ("with", o_with), ("scaled", o_scaled)):
            res = np.array([o[i][0] for i in idx]); dd = np.array([o[i][1] for i in idx])
            rows[p][f"pass {nm}%"] = round(100 * (res == 1).mean(), 1)
            rows[p][f"pass30 {nm}%"] = round(100 * ((res == 1) & (dd <= 30)).mean(), 1)
            rows[p][f"bust {nm}%"] = round(100 * (res == -1).mean(), 1)
    return list(rows.values())


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--cands", default="VA_ES2,VA_YM178")
    ap.add_argument("--no-loo", action="store_true", help="skip the leave-one-out of the members (book unchanged)")
    ap.add_argument("--tag", default="")
    a_ = ap.parse_args()
    global OUT
    VA.update({c: CANDS[c] for c in a_.cands.split(",")})
    if a_.tag:
        OUT = OUT.parent / f"{OUT.name}_{a_.tag}"; OUT.mkdir(parents=True, exist_ok=True)
    ids = list(B1) + list(B2)
    T = {c: _one(c) for c in ids}
    for c in VA: T[c] = load_va(c)
    for c in VA:   # placebo: same timing, average trade P&L removed
        t = T[c].copy(); t["pnl_micro"] = t.pnl_micro - t.pnl_micro.mean(); t["sid"] = c + "_PLACEBO"; T[c + "_PLACEBO"] = t
    D = calendar({c: T[c] for c in ids}); t0, n = minute_grid(D)
    books = [B1, B2]
    # member daily P&L at live sizes (realized in the live book) for the regression lens
    kb, _, db = realize(T, D, books)
    allk = pd.concat(kb)
    members = {s: allk[allk.sid == s].groupby("session").pnl.sum().reindex(D, fill_value=0.0).values for s in ids}

    # candidate sizing: match the median member's daily $ vol (2018-24, realized at live size)
    m18 = per_mask(D, "2018-24")
    med_vol = np.median([members[s][m18].std() for s in ids])
    sizes = {}
    for c in VA:
        d1 = T[c].groupby("session").pnl_micro.sum().reindex(D, fill_value=0.0).values
        sizes[c] = max(1, int(round(med_vol / d1[m18].std())))
    print("median member daily $ vol (2018-24):", round(med_vol), " candidate sizes:", sizes)

    # standalone stats
    rows = []
    for c in list(VA) + ids:
        t = T[c]
        for p in PER:
            tt = t[(t.session >= PER[p][0]) & (t.session <= PER[p][1])]; m = per_mask(D, p)
            d1 = tt.groupby("session").pnl_micro.sum().reindex(D[m], fill_value=0.0).values
            w, l = tt.pnl_micro[tt.pnl_micro > 0].sum(), -tt.pnl_micro[tt.pnl_micro < 0].sum()
            rows.append({"strategy": c, "period": p, "trades/yr": round(len(tt) / (m.sum() / 252), 1),
                         "$/yr per micro": round(tt.pnl_micro.sum() / (m.sum() / 252)), "SR (paper)": round(sharpe(d1), 2),
                         "PF": round(w / l, 2) if l > 0 else None})
    S = pd.DataFrame(rows); S.to_csv(OUT / "standalone.csv", index=False)

    # lens 1: exposure maps against (a) the rest of the same account, (b) both accounts, realized live book
    exp_rows = []
    for c in list(VA) + ([] if a_.no_loo else ids):
        sz = sizes.get(c) or B1.get(c) or B2.get(c)
        for a in (0, 1):
            if c in ids and c not in books[a]: continue
            rest_acct = kb[a][kb[a].sid != c]; rest_all = allk[allk.sid != c]
            sz_map = {**B1, **B2}
            e_acct = net_exposure(rest_acct, sz_map, t0, n); e_all = net_exposure(rest_all, sz_map, t0, n)
            for lab, e in (("same account", e_acct), ("both accounts", e_all)):
                exp_rows.append({"strategy": c, "account": f"B{a+1}", "vs": lab, **exposure_map(T[c], e, t0, n)})
    E = pd.DataFrame(exp_rows); E.to_csv(OUT / "exposure_map.csv", index=False)
    print(E.to_string())

    # lens 2-4: candidates (each account) + placebos + leave-one-out members
    res = []
    for c in VA:
        for a in (0, 1):
            res += evaluate_add(T, D, books, c, a, sizes[c], f"add {c}", t0, n, members)
            res += evaluate_add(T, D, books, c + "_PLACEBO", a, sizes[c], f"add {c} placebo", t0, n, members)
        print("done", c, flush=True)
    for c in ([] if a_.no_loo else ids):
        a = 0 if c in B1 else 1
        base = [dict(b) for b in books]; sz = base[a].pop(c)
        res += evaluate_add(T, D, base, c, a, sz, f"LOO {c}", t0, n, members)
        print("done LOO", c, flush=True)
    Rz = pd.DataFrame(res); Rz.to_csv(OUT / "add_moves.csv", index=False)
    pd.set_option("display.width", 250)
    for p in PER:
        print("=====", p); print(Rz[Rz.period == p].drop(columns=["period"]).to_string())


if __name__ == "__main__":
    main()
