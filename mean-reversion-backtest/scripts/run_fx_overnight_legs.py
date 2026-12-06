"""FX fix overnight legs (Krohn, Mueller, Whelan 2024): raw 1-min futures moves around the Tokyo
fix (09:55 Tokyo) and the ECB fix (14:15 Frankfurt), 6E and 6J, 2018-2024 only (no holdout).
Long the future = short the dollar (both quoted USD per unit). Paper: the dollar rises into a fix
and falls after it -> expected sign of the future: pre < 0, post > 0.
  PYTHONPATH=. .venv/bin/python scripts/run_fx_overnight_legs.py OUT.json
"""
import glob, json, sys
from pathlib import Path
import numpy as np, pandas as pd, polars as pl

ROOT = Path(__file__).resolve().parents[1]
LEGS = {  # name: (anchor fix, start offset min, end offset min, expected sign of the future)
    "pre-Tokyo 2h":  ("tokyo", -120, 0, -1), "pre-Tokyo 1h": ("tokyo", -60, 0, -1),
    "post-Tokyo 1h": ("tokyo", 0, 60, +1), "post-Tokyo 2h": ("tokyo", 0, 120, +1),
    "post-Tokyo to pre-ECB": ("tokyo", 0, None, +1),
    "pre-ECB 2h": ("ecb", -120, 0, -1), "pre-ECB 1h": ("ecb", -60, 0, -1),
}
WIN = {"dev 2018-22": ("2018-01-01", "2022-12-31"), "val 2023-24": ("2023-01-01", "2024-12-31")}
out = {}
for sym in ("6E", "6J"):
    fs = [f for f in sorted(glob.glob(str(ROOT / f"data/clean/symbol={sym}/timeframe=1min/year=*/month=*/part-0.parquet")))
          if int(f.split("year=")[1][:4]) <= 2024]
    df = pl.concat([pl.read_parquet(f, columns=["bar_open_ts", "open", "instrument_id"]) for f in fs]).sort("bar_open_ts")
    ts = df["bar_open_ts"].dt.replace_time_zone(None).to_numpy()   # UTC
    o, iid = df["open"].to_numpy(), df["instrument_id"].to_numpy()
    days = pd.bdate_range("2018-01-03", "2024-12-31")
    fix = {"tokyo": [pd.Timestamp(d.date()).tz_localize("Asia/Tokyo") + pd.Timedelta(hours=9, minutes=55) for d in days],
           "ecb": [pd.Timestamp(d.date()).tz_localize("Europe/Berlin") + pd.Timedelta(hours=14, minutes=15) for d in days]}
    fix = {k: np.array([x.tz_convert("UTC").tz_localize(None).to_datetime64() for x in v]) for k, v in fix.items()}
    res = {}
    for leg, (anc, a, b, sgn) in LEGS.items():
        t0 = fix[anc] + np.timedelta64(a, "m")
        t1 = fix["ecb"] - np.timedelta64(120, "m") if b is None else fix[anc] + np.timedelta64(b, "m")
        i0, i1 = np.searchsorted(ts, t0), np.searchsorted(ts, t1)
        ok = (i1 < len(ts)) & (i0 < len(ts))
        i0, i1 = i0[ok], i1[ok]
        good = (np.abs(ts[i0] - t0[ok]) <= np.timedelta64(5, "m")) & (np.abs(ts[i1] - t1[ok]) <= np.timedelta64(5, "m")) & (iid[i0] == iid[i1])
        r = pd.Series(1e4 * (o[i1[good]] - o[i0[good]]) / o[i0[good]], index=pd.DatetimeIndex(days[ok][good]))
        res[leg] = {}
        for w, (s, e) in WIN.items():
            x = r[s:e]
            res[leg][w] = {"n": int(len(x)), "mean_bp": round(float(x.mean()), 2), "t": round(float(x.mean() / x.std() * np.sqrt(len(x))), 2),
                           "right_sign": bool(np.sign(x.mean()) == sgn)}
        print(sym, f"{leg:22s}", "  ".join(f"{w}: {v['mean_bp']:+.2f}bp t {v['t']:+.2f} n {v['n']}{'' if v['right_sign'] else ' (wrong sign)'}" for w, v in res[leg].items()), flush=True)
    out[sym] = res
Path(sys.argv[1]).write_text(json.dumps(out, indent=1))
