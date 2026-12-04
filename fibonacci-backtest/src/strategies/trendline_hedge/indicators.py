"""The four TradingView indicators, ported from their public Pine source (fetched 2026-12-01,
see pine/SOURCES.md). Each function documents which Pine lines it reproduces and where it had to
choose. Everything is causal: outputs at bar t use bars <= t only.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

from src.strategies.trendline_hedge import pine


# ----------------------------------------------------------------------------------------------
# Chandelier Exit [everget]  (v6, updated 2025-07-27)
# ----------------------------------------------------------------------------------------------

def chandelier(h, l, c, *, atr_len: int = 22, lookback: int = 22, mult: float = 3.0,
               use_close: bool = True) -> dict[str, np.ndarray]:
    """atr = mult * ta.atr(length)
    longStop  = highest(close, length) - atr ; ratchets up while close[1] > longStopPrev
    shortStop = lowest(close, length)  + atr ; ratchets down while close[1] < shortStopPrev
    dir := close > shortStopPrev ? 1 : close < longStopPrev ? -1 : dir   (var, starts at 1)
    buy = dir flips -1 -> 1, sell = dir flips 1 -> -1; alerts await bar confirmation.
    The original uses one `length` for both the ATR and the extremum window; `lookback` splits
    them only for the lookback-sensitivity ablation (baseline: both 22)."""
    a = mult * pine.atr(h, l, c, atr_len)
    hi = pine.highest(c if use_close else h, lookback)
    lo = pine.lowest(c if use_close else l, lookback)
    n = len(c)
    ls = np.full(n, np.nan)
    ss = np.full(n, np.nan)
    d = np.ones(n, dtype=np.int8)
    prev_ls = prev_ss = np.nan
    dprev = 1
    for t in range(n):
        raw_l = hi[t] - a[t]
        raw_s = lo[t] + a[t]
        lsp = prev_ls if not math.isnan(prev_ls) else raw_l      # nz(longStop[1], longStop)
        ssp = prev_ss if not math.isnan(prev_ss) else raw_s
        c1 = c[t - 1] if t > 0 else np.nan
        cur_l = max(raw_l, lsp) if (c1 > lsp) else raw_l          # na comparisons are false
        cur_s = min(raw_s, ssp) if (c1 < ssp) else raw_s
        if c[t] > ssp:
            dprev = 1
        elif c[t] < lsp:
            dprev = -1
        d[t] = dprev
        ls[t], ss[t] = cur_l, cur_s
        prev_ls, prev_ss = cur_l, cur_s
    d1 = np.concatenate([[1], d[:-1]])
    return {"long_stop": ls, "short_stop": ss, "dir": d,
            "buy": (d == 1) & (d1 == -1), "sell": (d == -1) & (d1 == 1)}


# ----------------------------------------------------------------------------------------------
# Donchian Trendline - Support Resistance Slope [UhoKang] by zard96  (v5 strategy, 2022-11-17)
# ----------------------------------------------------------------------------------------------

def donchian_trendline(h, l, c, *, length: int = 60, atr_len: int = 14, atr_mult_up: float = 1.0,
                       atr_mult_dn: float = 1.0, slope_mult: float = 0.03) -> dict[str, np.ndarray]:
    """Non-mirror mode (default). Per bar:
      top/bot = highest(high,60)/lowest(low,60) incl. current bar; mid = (top+bot)/2
      longTr  = high > top[1]  -> atrLongHeight  := (close+atr)[1] - (close-atr)[1]   (var)
      shortTr = low  < bot[1]  -> atrShortHeight := same
      ph_M = longTr[1] and high < top[1] ? high[1] : na     (pl_M mirrored)
      ph_M_Line: new ph_M starts it; else if line (truthy) it falls by atrLongHeight*0.03 per bar
      pl_M_Line: new pl_M starts it; else it rises by atrShortHeight*0.03 per bar
      delete: bot[1] > ph_M_Line -> na ; top[1] < pl_M_Line -> na
      long entry   = crossover(close, ph_M_Line)
      long exit    = (not long entry) and (crossunder(close, pl_M_Line) or crossunder(close, mid[1]))
    Pine v5 casts floats to bool in `if x`: na and 0.0 are false. `var` lines start at 0.0."""
    n = len(c)
    a = pine.atr(h, l, c, atr_len)
    bb_up, bb_dn = c + a * atr_mult_up, c - a * atr_mult_dn
    top, bot = pine.highest(h, length), pine.lowest(l, length)
    mid = (top + bot) / 2
    up = np.full(n, np.nan)
    dn = np.full(n, np.nan)
    long_tr = np.zeros(n, bool)
    short_tr = np.zeros(n, bool)
    atr_lh = atr_sh = 0.0
    ph_line = pl_line = 0.0

    def truthy(x: float) -> bool:
        return not math.isnan(x) and x != 0.0

    for t in range(n):
        if t > 0:
            if h[t] > top[t - 1]:
                long_tr[t] = True
                atr_lh = bb_up[t - 1] - bb_dn[t - 1]
            if l[t] < bot[t - 1]:
                short_tr[t] = True
                atr_sh = bb_up[t - 1] - bb_dn[t - 1]
            ph_m = h[t - 1] if (long_tr[t - 1] and h[t] < top[t - 1]) else np.nan
            pl_m = l[t - 1] if (short_tr[t - 1] and l[t] > bot[t - 1]) else np.nan
        else:
            ph_m = pl_m = np.nan
        ph_avg, pl_avg = atr_lh * slope_mult, atr_sh * slope_mult
        if truthy(ph_m):
            ph_line = ph_m
        elif truthy(ph_line):
            ph_line = ph_line - ph_avg
        if truthy(pl_m):
            pl_line = pl_m
        elif truthy(pl_line):
            pl_line = pl_line + pl_avg
        if t > 0 and bot[t - 1] > ph_line:
            ph_line = np.nan
        if t > 0 and top[t - 1] < pl_line:
            pl_line = np.nan
        up[t], dn[t] = ph_line, pl_line

    c1 = np.concatenate([[np.nan], c[:-1]])
    up1 = np.concatenate([[np.nan], up[:-1]])
    dn1 = np.concatenate([[np.nan], dn[:-1]])
    mid1 = np.concatenate([[np.nan], mid[:-1]])          # donchian_mid[1]
    mid2 = np.concatenate([[np.nan], mid1[:-1]])         # its previous value
    with np.errstate(invalid="ignore"):
        long_entry = (c > up) & (c1 <= up1)
        x_lower = (c < dn) & (c1 >= dn1)
        x_mid = (c < mid1) & (c1 >= mid2)
        below_lower = c < dn
        below_mid = c < mid1
    return {"upper_line": up, "lower_line": dn, "mid": mid, "mid_prev": mid1, "top": top, "bot": bot,
            "long_entry": long_entry, "x_lower": x_lower & ~long_entry, "x_mid": x_mid & ~long_entry,
            "below_lower": below_lower, "below_mid": below_mid}


# ----------------------------------------------------------------------------------------------
# RSI with Trend Lines by OskarGallard (v6, 2025-03-16)
# ----------------------------------------------------------------------------------------------

def rsi_trendline_signal(src: np.ndarray, *, prd: int = 10, ppnum: int = 10,
                         tie: str = "left_strict") -> dict[str, np.ndarray]:
    """The script draws trendlines through the last `ppnum` RSI pivots (period `prd`) and has NO
    alerts or signal output. Its description: 'Buy when the RSI breaks an upward downtrend line.
    Sell when the RSI breaks a downward uptrend line.'  APPROXIMATION (config name
    `rsi_tl_approx`): a buy fires on the bar where a falling line that was drawn as VALID on the
    previous bar is broken (RSI > line); a sell is the mirror with rising lines. Drawn valid lines
    follow the script's loop exactly: for each newer pivot p1 the OLDEST older pivot p2 (p2 runs
    ppnum..p1+1) giving a valid line is kept, then `break`. A line through confirmation bars
    pos1, pos2 starts at the pivot bar pos2-prd and is checked on every bar from pos2-prd+1 to now.
    State = last signal, held until the opposite one; if both fire on one bar the state is kept."""
    n = len(src)
    ph = pine.pivots(src, prd, prd, high=True, tie=tie)
    pl = pine.pivots(src, prd, prd, high=False, tie=tie)
    his: list[tuple[int, float]] = []   # newest first: (confirmation bar, value)
    los: list[tuple[int, float]] = []
    cache: dict[tuple, list] = {}       # (kind, pos1, pos2) -> [checked_through, valid]
    buy = np.zeros(n, bool)
    sell = np.zeros(n, bool)
    state = np.zeros(n, np.int8)
    prev_drawn: list[tuple] = []
    cur = 0
    s = np.nan_to_num(src)              # nz(src[...])

    def line_at(kind, pos1, v1, pos2, v2, x):
        diff = (v1 - v2) / (pos1 - pos2)          # per-bar change from pivot2 towards pivot1
        return v2 + diff * (x - (pos2 - prd))

    def valid_through(kind, pos1, v1, pos2, v2, t):
        key = (kind, pos1, pos2)
        st = cache.get(key)
        if st is None:
            st = [pos2 - prd, True]
            cache[key] = st
        if st[1] and st[0] == t - 1 and t >= 0:
            lv = line_at(kind, pos1, v1, pos2, v2, t)
            if (s[t] > lv) if kind == "hi" else (s[t] < lv):
                st[1] = False
            st[0] = t
        elif st[1] and st[0] < t:
            xs = np.arange(st[0] + 1, t + 1)
            xs_ok = xs >= 0
            vals = np.where(xs_ok, s[np.clip(xs, 0, None)], 0.0)
            lv = line_at(kind, pos1, v1, pos2, v2, xs)
            bad = (vals > lv) if kind == "hi" else (vals < lv)
            if bad.any():
                st[1] = False
            st[0] = t
        return st[1]

    for t in range(n):
        if not math.isnan(ph[t]):
            his.insert(0, (t, ph[t]))
            del his[ppnum:]
        if not math.isnan(pl[t]):
            los.insert(0, (t, pl[t]))
            del los[ppnum:]
        # breaks of lines drawn valid on the previous bar
        b = sl = False
        for kind, pos1, v1, pos2, v2 in prev_drawn:
            lv = line_at(kind, pos1, v1, pos2, v2, t)
            if kind == "hi" and s[t] > lv:
                b = True
            elif kind == "lo" and s[t] < lv:
                sl = True
        buy[t], sell[t] = b, sl
        if b and not sl:
            cur = 1
        elif sl and not b:
            cur = -1
        state[t] = cur
        drawn = []
        for kind, piv in (("lo", los), ("hi", his)):
            if len(piv) < 2:
                continue
            for p1 in range(1, ppnum):
                if p1 - 1 >= len(piv):
                    break
                pos1, v1 = piv[p1 - 1]
                for p2 in range(ppnum, p1, -1):
                    if p2 - 1 >= len(piv):
                        continue
                    pos2, v2 = piv[p2 - 1]
                    if (kind == "lo" and v1 > v2) or (kind == "hi" and v1 < v2):
                        if valid_through(kind, pos1, v1, pos2, v2, t):
                            drawn.append((kind, pos1, v1, pos2, v2))
                            break
        prev_drawn = drawn
        if t % 2000 == 0 and len(cache) > 5000:
            live = {(k, a, b2) for k, a, _, b2, _ in drawn}
            oldest = min([p for p, _ in his + los], default=t)
            for key in [k for k in cache if k[2] < oldest and k not in live]:
                del cache[key]
    return {"buy": buy, "sell": sell, "state": state}


# ----------------------------------------------------------------------------------------------
# Simple Auto Trend Lines by ire0n (v6, updated 2026-05-05)
# ----------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class SATParams:
    pivot_strength: int = 5
    candles_for_cross: int = 3
    max_drawing_distance: int = 500
    max_lines_per_pivot_a: int = 1
    max_lines_per_pivot_b: int = 1
    max_resistance_lines: int = 2
    max_support_lines: int = 2
    line_preference: str = "Newest"
    recent_pivot_lookback: int = 1000
    tie: str = "left_strict"


def _pivot_table(x, p: SATParams, high: bool):
    """Pivots in confirmation order with the script's structure flags (vs the previous pivot
    still in its array; pivots older than 1000 bars are trimmed)."""
    k = p.pivot_strength
    piv = pine.pivots(x, k, k, high=high, tie=p.tie)
    conf = np.flatnonzero(~np.isnan(piv))
    bars = conf - k
    vals = piv[conf]
    f1 = np.zeros(len(conf), bool)     # higher-high / lower-low
    f2 = np.zeros(len(conf), bool)     # lower-high / higher-low
    for q in range(1, len(conf)):
        if conf[q] - 1 - bars[q - 1] > p.recent_pivot_lookback:   # previous one trimmed already
            continue
        if high:
            f1[q], f2[q] = vals[q] > vals[q - 1], vals[q] < vals[q - 1]
        else:
            f1[q], f2[q] = vals[q] < vals[q - 1], vals[q] > vals[q - 1]
    return conf, bars, vals, f1 | f2


def _sat_pairs(o, h, l, c, p: SATParams, resistance: bool):
    """All pivot pairs (i older, j newer) that the script could ever draw: structure flags on
    both, falling (resistance) / rising (support), <= max_drawing_distance apart, and no high
    above / low below the line strictly between the pivots. Per pair, the bars at which the
    script would consider it 'crossed' (>= candles_for_cross consecutive open/close beyond it
    within the last max_drawing_distance+1 bars) are precomputed as a cumulative count."""
    x = h if resistance else l
    conf, bars, vals, ok = _pivot_table(x, p, high=resistance)
    n = len(c)
    W = p.max_drawing_distance
    pairs = []
    sgn = 1.0 if resistance else -1.0
    for j in range(len(conf)):
        if not ok[j]:
            continue
        b2, v2 = bars[j], vals[j]
        lo_bar = b2 - W
        i = j - 1
        cand = []
        while i >= 0 and bars[i] >= lo_bar:
            if ok[i] and ((vals[i] > v2) if resistance else (vals[i] < v2)) and bars[i] < b2:
                cand.append(i)
            i -= 1
        if not cand:
            continue
        # Visibility prune (exact check below): seen from pivot j, a line to pivot i clears every
        # bar k strictly between iff its slope-back (v_i - v2)/(b2 - b_i) >= max over those k of
        # (x_k - v2)/(b2 - k)  (signs flipped for support).
        k0 = max(0, bars[cand[-1]])
        ks = np.arange(k0, b2)
        sk = sgn * (x[ks] - v2) / (b2 - ks)
        rmax = np.maximum.accumulate(sk[::-1])[::-1]            # rmax[q] = max sk[q..]
        nxt = np.concatenate([rmax[1:], [-np.inf]])            # max over k > ks[q]
        keep = []
        for i in cand:
            s_line = sgn * (vals[i] - v2) / (b2 - bars[i])
            if s_line >= nxt[bars[i] - k0] - 1e-9:
                keep.append(i)
        for i in keep:
            b1, v1 = bars[i], vals[i]
            if b2 - b1 >= 2:
                slope = (v2 - v1) / (b2 - b1)
                icpt = v1 - slope * b1
                ks = np.arange(b1 + 1, b2)
                lv = slope * ks + icpt
                if (resistance and (x[ks] > lv).any()) or (not resistance and (x[ks] < lv).any()):
                    continue
            pairs.append((i, j))
    # crossing bookkeeping
    out = []
    for i, j in pairs:
        b1, v1, b2, v2 = bars[i], vals[i], bars[j], vals[j]
        slope = (v2 - v1) / (b2 - b1)
        icpt = v1 - slope * b1
        t0 = conf[j]
        t1 = min(n - 1, b1 + p.recent_pivot_lookback)        # alive while both pivots are kept
        if t1 < t0:
            continue
        lo_x = max(0, t0 - W)
        xs = np.arange(lo_x, t1 + 1)
        lv = slope * xs + icpt
        if resistance:
            fl = (c[xs] > lv) | (o[xs] > lv)
        else:
            fl = (c[xs] < lv) | (o[xs] < lv)
        m = p.candles_for_cross
        run = fl.copy()
        for s_ in range(1, m):
            run[s_:] &= fl[:-s_]
            run[:s_] = False
        cum = np.concatenate([[0], np.cumsum(run)]).astype(np.int32)
        out.append((i, j, b1, v1, b2, v2, slope, icpt, t0, t1, lo_x, cum))
    return out, conf, bars


def _crossed(pr, t, p: SATParams) -> bool:
    """Run of >= m flags fully inside the window [t-W, t] (support: [max(1,t-W), t])."""
    *_, lo_x, cum = pr
    W, m = p.max_drawing_distance, p.candles_for_cross
    x_hi = t
    x_lo = max(t - W + (m - 1), lo_x + (m - 1))   # run ending at x needs x-(m-1) >= window start
    if x_lo > x_hi:
        return False
    return cum[x_hi - lo_x + 1] - cum[x_lo - lo_x] > 0


def _select(cands, p: SATParams, max_lines: int):
    """The script's per-type selection: candidates ordered by newest second pivot, then nearest
    first pivot; caps per pivot A / B; an intersecting pair keeps the OLDER line; at most
    `max_lines` lines."""
    order = cands if p.line_preference == "Newest" else cands[::-1]
    a_cnt: dict[int, int] = {}
    b_cnt: dict[int, int] = {}
    sel: list = []
    for pr in order:
        i, j, b1, v1, b2, v2 = pr[:6]
        if a_cnt.get(i, 0) >= p.max_lines_per_pivot_a or b_cnt.get(j, 0) >= p.max_lines_per_pivot_b:
            continue
        exists = skip = False
        for si in range(len(sel) - 1, -1, -1):
            e = sel[si]
            ei, ej, eb1, ev1, eb2, ev2 = e[:6]
            if eb1 == b1 and ev1 == v1 and eb2 == b2 and ev2 == v2:
                exists = True
                break
            if _intersect(b1, v1, b2, v2, eb1, ev1, eb2, ev2):
                if b1 < eb1 or (b1 == eb1 and b2 < eb2):
                    a_cnt[ei] = max(0, a_cnt.get(ei, 0) - 1)
                    b_cnt[ej] = max(0, b_cnt.get(ej, 0) - 1)
                    sel.pop(si)
                else:
                    skip = True
                break
        if not exists and not skip and len(sel) < max_lines:
            a_cnt[i] = a_cnt.get(i, 0) + 1
            b_cnt[j] = b_cnt.get(j, 0) + 1
            sel.append(pr)
    return sel


def _intersect(b1, v1, b2, v2, eb1, ev1, eb2, ev2) -> bool:
    if b2 <= b1 or eb2 <= eb1:
        return False
    s1 = (v2 - v1) / (b2 - b1)
    s2 = (ev2 - ev1) / (eb2 - eb1)
    if abs(s1 - s2) < 1e-7:
        return False
    i1, i2 = v1 - s1 * b1, ev1 - s2 * eb1
    return (i2 - i1) / (s1 - s2) >= max(b2, eb2)


def sat_alerts(o, h, l, c, eval_mask: np.ndarray, p: SATParams = SATParams()) -> dict[str, np.ndarray]:
    """The script rebuilds its lines only on `barstate.islast`, so on a historical chart it has
    no lines and fires no alerts; its alerts only work live, where every new bar is the last bar.
    We reproduce the live behaviour: at the close of bar t the line set is rebuilt from the
    pivots confirmed by t exactly as the islast block does, then the alert conditions run
    (they are gated on barstate.isconfirmed):
      resistance crossed            : high > L(t) and high[1] <= L(t-1)
      resistance crossed and closed : ... and close > L(t)
      support crossed (and closed)  : low < L(t) and low[1] >= L(t-1) (and close < L(t))
    Only bars in `eval_mask` are evaluated (the rebuild is stateless, so skipping bars changes
    nothing). Returns per-bar booleans for the four alerts."""
    n = len(c)
    res = {k: np.zeros(n, bool) for k in ("res_cross", "res_cross_close", "sup_cross", "sup_cross_close")}
    for resistance in (True, False):
        prs, conf, _ = _sat_pairs(o, h, l, c, p, resistance)
        if not prs:
            continue
        t0s = np.array([pr[8] for pr in prs])
        order = np.argsort(t0s, kind="stable")
        prs = [prs[q] for q in order]
        t0s = t0s[order]
        x = h if resistance else l
        max_lines = p.max_resistance_lines if resistance else p.max_support_lines
        # Bars where at least one pair is alive and satisfies the cross condition: only there can
        # an alert fire, so only there is the full selection run.
        hits: dict[int, list[int]] = {}
        for q, pr in enumerate(prs):
            slope, icpt, t0, t1 = pr[6], pr[7], pr[8], pr[9]
            ts = np.arange(max(t0, 1), t1 + 1)
            ts = ts[eval_mask[ts]]
            if not len(ts):
                continue
            cur = slope * ts + icpt
            prv = slope * (ts - 1) + icpt
            cond = (x[ts] > cur) & (x[ts - 1] <= prv) if resistance else (x[ts] < cur) & (x[ts - 1] >= prv)
            for t in ts[cond]:
                hits.setdefault(int(t), []).append(q)
        for t in sorted(hits):
            lo_q = np.searchsorted(t0s, t - p.recent_pivot_lookback, side="left")
            hi_q = np.searchsorted(t0s, t, side="right")
            alive = []
            for q in range(lo_q, hi_q):
                pr = prs[q]
                if pr[9] < t or t - pr[4] > p.recent_pivot_lookback:
                    continue
                if not _crossed(pr, t, p):
                    alive.append(pr)
            # newest second pivot first, then nearest first pivot
            alive.sort(key=lambda r: (-r[1], -r[0]))
            sel = _select(alive, p, max_lines)
            for pr in sel:
                slope, icpt = pr[6], pr[7]
                cur, prv = slope * t + icpt, slope * (t - 1) + icpt
                if resistance and h[t] > cur and h[t - 1] <= prv:
                    res["res_cross"][t] = True
                    if c[t] > cur:
                        res["res_cross_close"][t] = True
                if not resistance and l[t] < cur and l[t - 1] >= prv:
                    res["sup_cross"][t] = True
                    if c[t] < cur:
                        res["sup_cross_close"][t] = True
    return res
