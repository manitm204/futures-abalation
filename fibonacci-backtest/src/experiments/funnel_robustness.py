"""Helpers for the funnel's diagnostics: reproducible parameter perturbations,
break-even execution cost, and trade-interval overlap between configs."""

from __future__ import annotations

import math
from dataclasses import replace
from datetime import datetime

import numpy as np

from src.experiments.funnel_config import PerturbationCfg
from src.strategies.compression_breakout.backtest import CBParams
from src.strategies.donchian_futures.backtest import DNParams
from src.strategies.ma_futures.backtest import MAParams
from src.strategies.mean_reversion.backtest import MRParams
from src.strategies.noise_band.backtest import NBParams
from src.strategies.trendline_hedge.backtest import THParams
from src.strategies.linreg_trendlines.backtest import LTParams
from src.strategies.fibonacci.backtest import FBParams
from src.utils.seeds import derive_seed


def perturbations(p: MRParams, *, config_id: str, base_seed: int, pcfg: PerturbationCfg) -> list[MRParams]:
    """`pcfg.n_per_config` jointly perturbed copies of `p`. Integer lookbacks and
    the holding cap move by a non-zero integer of up to `integer_rel_step` (at
    least 1 bar); entry/exit z thresholds move by uniform +/- `z_abs`.
    Categorical parameters (mean_type, trend_filter, symbol) are never
    perturbed. Seeded per config so results are reproducible and independent
    of which other configs are in the run."""
    rng = np.random.default_rng(derive_seed(base_seed, "perturb", config_id))

    def step_int(v: int, lo: int) -> int:
        k = max(1, round(pcfg.integer_rel_step * v))
        d = 0
        while d == 0:
            d = int(rng.integers(-k, k + 1))
        return max(lo, v + d)

    def step_z(v: float) -> float:
        return v + float(rng.uniform(-pcfg.z_abs, pcfg.z_abs))

    return [MRParams(
        symbol=p.symbol, timeframe=p.timeframe, mean_type=p.mean_type,
        mean_lookback=step_int(p.mean_lookback, 2), std_lookback=step_int(p.std_lookback, 2),
        entry_z=step_z(p.entry_z), exit_z=step_z(p.exit_z), max_hold=step_int(p.max_hold, 1),
        trend_filter=p.trend_filter,
    ) for _ in range(pcfg.n_per_config)]


def perturbations_v2(p: MRParams, *, config_id: str, base_seed: int, pcfg: PerturbationCfg) -> list[MRParams]:
    """v2 counterpart of `perturbations`: mean lookback (the std window follows it),
    holding cap and cooldown move by a non-zero integer of up to
    `integer_rel_step` (at least 1 bar; cooldown never below 0); z thresholds by
    +/- `z_abs`; an ATR stop by up to +/- `integer_rel_step` RELATIVE (never below
    0.5 ATR); "no stop" stays no stop. Categoricals (mean_type, trend_filter,
    entry_confirmation, timeframe, symbol) are never perturbed."""
    rng = np.random.default_rng(derive_seed(base_seed, "perturb", config_id))

    def step_int(v: int, lo: int) -> int:
        k = max(1, round(pcfg.integer_rel_step * v))
        d = 0
        while d == 0:
            d = int(rng.integers(-k, k + 1))
        return max(lo, v + d)

    out = []
    for _ in range(pcfg.n_per_config):
        lb = step_int(p.mean_lookback, 2)
        stop = p.stop_atr
        if stop is not None:
            stop = max(0.5, stop * (1 + float(rng.uniform(-pcfg.integer_rel_step, pcfg.integer_rel_step))))
        out.append(MRParams(
            symbol=p.symbol, timeframe=p.timeframe, mean_type=p.mean_type, mean_lookback=lb, std_lookback=lb,
            entry_z=p.entry_z + float(rng.uniform(-pcfg.z_abs, pcfg.z_abs)),
            exit_z=p.exit_z + float(rng.uniform(-pcfg.z_abs, pcfg.z_abs)),
            max_hold=step_int(p.max_hold, 1), trend_filter=p.trend_filter,
            entry_confirmation=p.entry_confirmation, cooldown_bars=step_int(p.cooldown_bars, 0),
            stop_atr=stop,
        ))
    return out


def perturbations_v3(p: MRParams, *, config_id: str, base_seed: int, pcfg: PerturbationCfg) -> list[MRParams]:
    """v3 counterpart: mean and std lookbacks move independently (as in v1), the
    holding cap by a non-zero integer of up to `integer_rel_step` (>= 1 bar), z
    thresholds by +/- `z_abs`, an ATR stop by up to +/- `integer_rel_step`
    relative (never below 0.5 ATR); "no stop" stays no stop. Categoricals
    (timeframe, mean_type, entry_confirmation, symbol) are never perturbed."""
    rng = np.random.default_rng(derive_seed(base_seed, "perturb", config_id))

    def step_int(v: int, lo: int) -> int:
        k = max(1, round(pcfg.integer_rel_step * v))
        d = 0
        while d == 0:
            d = int(rng.integers(-k, k + 1))
        return max(lo, v + d)

    out = []
    for _ in range(pcfg.n_per_config):
        stop = p.stop_atr
        if stop is not None:
            stop = max(0.5, stop * (1 + float(rng.uniform(-pcfg.integer_rel_step, pcfg.integer_rel_step))))
        out.append(MRParams(
            symbol=p.symbol, timeframe=p.timeframe, mean_type=p.mean_type,
            mean_lookback=step_int(p.mean_lookback, 2), std_lookback=step_int(p.std_lookback, 2),
            entry_z=p.entry_z + float(rng.uniform(-pcfg.z_abs, pcfg.z_abs)),
            exit_z=p.exit_z + float(rng.uniform(-pcfg.z_abs, pcfg.z_abs)),
            max_hold=step_int(p.max_hold, 1), trend_filter=p.trend_filter,
            entry_confirmation=p.entry_confirmation, cooldown_bars=0, stop_atr=stop,
        ))
    return out


def local_perturbations(p: MRParams, lcfg) -> list[tuple[str, MRParams]]:
    """Stage-4 local test: move ONE setting at a time, down and up, everything else
    held. Mean / std lookbacks and the holding cap go to round(v x (1 -/+ int_rel))
    (half rounds up), at least one bar away from v (lookbacks never below 2, hold
    never below 1); entry / exit z by -/+ their absolute steps; a numeric ATR stop by
    -/+ stop_atr_abs (never below 0.25). "No stop" has no numeric neighbor and is
    left alone, so those configs get two fewer moves. Categoricals (timeframe,
    mean_type, entry_confirmation) are never moved. Returns (label, params)."""
    def ints(v: int, lo: int) -> tuple[int, int]:
        down = min(math.floor(v * (1 - lcfg.int_rel) + 0.5), v - 1)
        up = max(math.floor(v * (1 + lcfg.int_rel) + 0.5), v + 1)
        return max(lo, down), up

    out: list[tuple[str, MRParams]] = []

    def add(name: str, values, field: str) -> None:
        for v in values:
            if v != getattr(p, field):
                out.append((f"{name}={v:g}", replace(p, **{field: v})))

    add("mean_lookback", ints(p.mean_lookback, 2), "mean_lookback")
    add("std_lookback", ints(p.std_lookback, 2), "std_lookback")
    add("entry_z", (round(p.entry_z - lcfg.entry_z_abs, 6), round(p.entry_z + lcfg.entry_z_abs, 6)), "entry_z")
    add("exit_z", (round(p.exit_z - lcfg.exit_z_abs, 6), round(p.exit_z + lcfg.exit_z_abs, 6)), "exit_z")
    add("max_hold", ints(p.max_hold, 1), "max_hold")
    if p.stop_atr is not None:
        add("stop_atr", (max(0.25, round(p.stop_atr - lcfg.stop_atr_abs, 6)),
                         round(p.stop_atr + lcfg.stop_atr_abs, 6)), "stop_atr")
    return out


def breakeven_multiplier(mults: list[float], net_returns: list[float | None]) -> tuple[float | None, str]:
    """Cost multiplier at which development net return crosses zero, by linear
    interpolation between the bracketing grid points. Returns (value, status)."""
    pts = [(m, r) for m, r in sorted(zip(mults, net_returns)) if r is not None]
    if not pts:
        return None, "undefined"
    if pts[0][1] <= 0:
        return None, f"not_profitable_at_{pts[0][0]}x"
    for (m0, r0), (m1, r1) in zip(pts, pts[1:]):
        if r1 <= 0 < r0:
            return m0 + (m1 - m0) * r0 / (r0 - r1), "interpolated"
    return None, f"profitable_beyond_{pts[-1][0]}x"


def interval_overlap(a: list[tuple[datetime, datetime]], b: list[tuple[datetime, datetime]]) -> float | None:
    """Jaccard overlap of time-in-market: |A ∩ B| / |A ∪ B| over holding intervals.
    Each list must be sorted and non-overlapping (single-position engine)."""
    def total(xs):
        return sum((y - x).total_seconds() for x, y in xs)
    ta, tb = total(a), total(b)
    if ta + tb <= 0:
        return None
    i = j = 0
    inter = 0.0
    while i < len(a) and j < len(b):
        lo = max(a[i][0], b[j][0])
        hi = min(a[i][1], b[j][1])
        if hi > lo:
            inter += (hi - lo).total_seconds()
        if a[i][1] < b[j][1]:
            i += 1
        else:
            j += 1
    union = ta + tb - inter
    return inter / union if union > 0 else None


def quantile(xs: list[float], q: float) -> float | None:
    v = [x for x in xs if x is not None and math.isfinite(x)]
    return float(np.quantile(v, q)) if v else None


# --- noise-band breakout ----------------------------------------------------------------------

def perturbations_nb(p: NBParams, *, config_id: str, base_seed: int, pcfg: PerturbationCfg) -> list[NBParams]:
    """Noise-band counterpart of `perturbations` (diagnostic only): the band lookback
    moves by a non-zero integer of up to `integer_rel_step` (at least 1 session, never
    below 2); the band multiple and an ATR stop that is on by up to +/- `float_rel_step`
    RELATIVE (band >= 0.1, stop >= 0.25 ATR); "no stop" stays no stop. Timeframe, check
    interval, anchor, trail, direction and symbol are never perturbed."""
    rng = np.random.default_rng(derive_seed(base_seed, "perturb", config_id))
    rel = pcfg.float_rel_step if pcfg.float_rel_step is not None else pcfg.integer_rel_step

    def step_int(v: int, lo: int) -> int:
        k = max(1, round(pcfg.integer_rel_step * v))
        d = 0
        while d == 0:
            d = int(rng.integers(-k, k + 1))
        return max(lo, v + d)

    def step_rel(v: float, lo: float) -> float:
        return max(lo, v * (1 + float(rng.uniform(-rel, rel))))

    return [replace(p, band_lookback=step_int(p.band_lookback, 2), band_mult=step_rel(p.band_mult, 0.1),
                    stop_atr=None if p.stop_atr is None else step_rel(p.stop_atr, 0.25))
            for _ in range(pcfg.n_per_config)]


def local_perturbations_nb(p: NBParams, lcfg) -> list[tuple[str, NBParams]]:
    """Stage-4 local test for the noise band: move ONE setting at a time, down and up,
    everything else held. The band lookback goes to round(v x (1 -/+ int_rel)) (half
    rounds up), at least one session away (never below 1); the band multiple by -/+
    band_mult_abs (never below 0.1); a numeric ATR stop by -/+ stop_atr_abs (never below
    0.25). "No stop" has no numeric neighbor, so those configs get two fewer moves. The
    check interval, timeframe and the categoricals are never moved. Returns (label, params)."""
    down = max(1, min(math.floor(p.band_lookback * (1 - lcfg.int_rel) + 0.5), p.band_lookback - 1))
    up = max(math.floor(p.band_lookback * (1 + lcfg.int_rel) + 0.5), p.band_lookback + 1)
    out: list[tuple[str, NBParams]] = []

    def add(name: str, values, field: str) -> None:
        for v in dict.fromkeys(values):  # lookback 1 has no move down
            if v != getattr(p, field):
                out.append((f"{name}={v:g}", replace(p, **{field: v})))

    add("band_lookback", (down, up), "band_lookback")
    add("band_mult", (max(0.1, round(p.band_mult - lcfg.band_mult_abs, 6)),
                      round(p.band_mult + lcfg.band_mult_abs, 6)), "band_mult")
    if p.stop_atr is not None:
        add("stop_atr", (max(0.25, round(p.stop_atr - lcfg.stop_atr_abs, 6)),
                         round(p.stop_atr + lcfg.stop_atr_abs, 6)), "stop_atr")
    return out


# --- compression breakout ---------------------------------------------------------------------

def perturbations_cb(p: CBParams, *, config_id: str, base_seed: int, pcfg: PerturbationCfg) -> list[CBParams]:
    """Compression-breakout counterpart of `perturbations` (diagnostic only), jointly moving the
    settings the config's compression type uses: the squeeze length (never below 5) or NR-N
    (never below 2) and the setup expiry (never below 1) by a non-zero integer of up to
    `integer_rel_step` (at least 1 bar); the Keltner multiple (>= 0.25), an ATR stop (>= 0.25),
    a profit target (>= 0.25R) and a non-zero minimum box width by up to +/- `float_rel_step`
    RELATIVE. The box stop, "no target", no minimum box width, min_squeeze_bars, min_nr_bars, inside_bar,
    timeframe, entry type, direction, trend filter and symbol are never perturbed."""
    rng = np.random.default_rng(derive_seed(base_seed, "perturb", config_id))
    rel = pcfg.float_rel_step if pcfg.float_rel_step is not None else pcfg.integer_rel_step

    def step_int(v: int, lo: int) -> int:
        k = max(1, round(pcfg.integer_rel_step * v))
        d = 0
        while d == 0:
            d = int(rng.integers(-k, k + 1))
        return max(lo, v + d)

    def step_rel(v: float, lo: float) -> float:
        return max(lo, v * (1 + float(rng.uniform(-rel, rel))))

    out = []
    for _ in range(pcfg.n_per_config):
        kw: dict = {}
        if p.compression == "bbkc":
            kw["squeeze_length"] = step_int(p.squeeze_length, 5)
            kw["kc_mult"] = step_rel(p.kc_mult, 0.25)
        else:
            kw["nr_lookback"] = step_int(p.nr_lookback, 2)
        kw["setup_expiry_bars"] = step_int(p.setup_expiry_bars, 1)
        if p.stop_atr is not None:
            kw["stop_atr"] = step_rel(p.stop_atr, 0.25)
        if p.target_r is not None:
            kw["target_r"] = step_rel(p.target_r, 0.25)
        if p.min_box_atr > 0:
            kw["min_box_atr"] = step_rel(p.min_box_atr, 0.0)
        out.append(replace(p, **kw))
    return out


def local_perturbations_cb(p: CBParams, lcfg) -> list[tuple[str, CBParams]]:
    """Stage-4 local test for the compression breakout: move ONE setting at a time, down and
    up, everything else held. Bar counts the config's compression type uses (squeeze length
    and min squeeze bars, or NR-N and min NR bars when set) and the setup expiry go to round(v x (1 -/+ int_rel)) (half
    rounds up), at least one bar away (squeeze length >= 2, NR-N >= 2, the others >= 1); the
    Keltner multiple by -/+ kc_mult_abs (>= 0.25); an ATR stop by -/+ stop_atr_abs (>= 0.25);
    a profit target by -/+ target_r_abs (>= 0.25R); the minimum box width by -/+
    min_box_atr_abs (>= 0, so a width of 0 only moves up). The box stop and "no target" have
    no numeric neighbor, so those configs get fewer moves. Timeframe and the categoricals
    (entry type, direction, trend filter, inside bar) are never moved. Returns (label, params)."""
    out: list[tuple[str, CBParams]] = []

    def add(name: str, values, field: str) -> None:
        for v in dict.fromkeys(values):
            if v != getattr(p, field):
                out.append((f"{name}={v:g}", replace(p, **{field: v})))

    def ints(v: int, lo: int) -> tuple[int, int]:
        down = max(lo, min(math.floor(v * (1 - lcfg.int_rel) + 0.5), v - 1))
        return down, max(math.floor(v * (1 + lcfg.int_rel) + 0.5), v + 1)

    if p.compression == "bbkc":
        add("squeeze_length", ints(p.squeeze_length, 2), "squeeze_length")
        add("kc_mult", (max(0.25, round(p.kc_mult - lcfg.kc_mult_abs, 6)),
                        round(p.kc_mult + lcfg.kc_mult_abs, 6)), "kc_mult")
        add("min_squeeze_bars", ints(p.min_squeeze_bars, 1), "min_squeeze_bars")
    else:
        add("nr_lookback", ints(p.nr_lookback, 2), "nr_lookback")
        if p.min_nr_bars is not None:  # an axis only in NR rounds that set it (v2 on)
            add("min_nr_bars", ints(p.min_nr_bars, 1), "min_nr_bars")
        if p.max_range_atr is not None:  # NR v3 range cap; "off" has no numeric neighbor
            step = lcfg.max_range_atr_abs if lcfg.max_range_atr_abs is not None else 0.1
            add("max_range_atr", (max(0.1, round(p.max_range_atr - step, 6)),
                                  round(p.max_range_atr + step, 6)), "max_range_atr")
    if p.max_hold_bars:  # time stop (NR v3); "none" has no numeric neighbor
        add("max_hold_bars", ints(p.max_hold_bars, 1), "max_hold_bars")
    add("setup_expiry_bars", ints(p.setup_expiry_bars, 1), "setup_expiry_bars")
    if p.stop_atr is not None:
        add("stop_atr", (max(0.25, round(p.stop_atr - lcfg.stop_atr_abs, 6)),
                         round(p.stop_atr + lcfg.stop_atr_abs, 6)), "stop_atr")
    if p.target_r is not None:
        add("target_r", (max(0.25, round(p.target_r - lcfg.target_r_abs, 6)),
                         round(p.target_r + lcfg.target_r_abs, 6)), "target_r")
    add("min_box_atr", (max(0.0, round(p.min_box_atr - lcfg.min_box_atr_abs, 6)),
                        round(p.min_box_atr + lcfg.min_box_atr_abs, 6)), "min_box_atr")
    return out


def perturbations_dn(p: DNParams, *, config_id: str, base_seed: int, pcfg: PerturbationCfg) -> list[DNParams]:
    """Donchian counterpart of `perturbations` (diagnostic only), jointly moving the channel
    length (never below 2) and the trailing exit length (never below 1) by a non-zero integer of
    up to `integer_rel_step` (at least 1 bar); a non-zero buffer, an ATR stop (>= 0.25), a profit
    target (>= 0.25R) and a volume multiple (>= 1.0) by up to +/- `float_rel_step` RELATIVE. The
    midpoint stop, "no target", no buffer, no volume filter and every categorical are never moved."""
    rng = np.random.default_rng(derive_seed(base_seed, "perturb", config_id))
    rel = pcfg.float_rel_step if pcfg.float_rel_step is not None else pcfg.integer_rel_step

    def step_int(v: int, lo: int) -> int:
        k = max(1, round(pcfg.integer_rel_step * v))
        d = 0
        while d == 0:
            d = int(rng.integers(-k, k + 1))
        return max(lo, v + d)

    def step_rel(v: float, lo: float) -> float:
        return max(lo, v * (1 + float(rng.uniform(-rel, rel))))

    out = []
    for _ in range(pcfg.n_per_config):
        kw: dict = {"channel_lookback": step_int(p.channel_lookback, 2)}
        if p.exit_lookback:
            kw["exit_lookback"] = step_int(p.exit_lookback, 1)
        if p.buffer_atr > 0:
            kw["buffer_atr"] = step_rel(p.buffer_atr, 0.0)
        if p.stop_atr is not None:
            kw["stop_atr"] = step_rel(p.stop_atr, 0.25)
        if p.target_r is not None:
            kw["target_r"] = step_rel(p.target_r, 0.25)
        if p.vol_mult is not None:
            kw["vol_mult"] = step_rel(p.vol_mult, 1.0)
        out.append(replace(p, **kw))
    return out


def local_perturbations_dn(p: DNParams, lcfg) -> list[tuple[str, DNParams]]:
    """Stage-4 local test for the Donchian breakout: move ONE setting at a time, down and up,
    everything else held. The channel length and the trailing exit length go to
    round(v x (1 -/+ int_rel)) (half rounds up), at least one bar away (channel >= 2, exit >= 1);
    the buffer by -/+ buffer_atr_abs (>= 0, so 0 only moves up); an ATR stop by -/+ stop_atr_abs
    (>= 0.25); a target by -/+ target_r_abs (>= 0.25R); a volume multiple by -/+ vol_mult_abs
    (>= 1.0). The midpoint stop, "no target", "no trailing exit" and "no volume filter" have no
    numeric neighbor, so those configs get fewer moves. Returns (label, params)."""
    out: list[tuple[str, DNParams]] = []

    def add(name: str, values, field: str) -> None:
        for v in dict.fromkeys(values):
            if v != getattr(p, field):
                out.append((f"{name}={v:g}", replace(p, **{field: v})))

    def ints(v: int, lo: int) -> tuple[int, int]:
        down = max(lo, min(math.floor(v * (1 - lcfg.int_rel) + 0.5), v - 1))
        return down, max(math.floor(v * (1 + lcfg.int_rel) + 0.5), v + 1)

    add("channel_lookback", ints(p.channel_lookback, 2), "channel_lookback")
    if p.exit_lookback:
        add("exit_lookback", ints(p.exit_lookback, 1), "exit_lookback")
    b = lcfg.buffer_atr_abs if lcfg.buffer_atr_abs is not None else 0.1
    add("buffer_atr", (max(0.0, round(p.buffer_atr - b, 6)), round(p.buffer_atr + b, 6)), "buffer_atr")
    if p.stop_atr is not None:
        add("stop_atr", (max(0.25, round(p.stop_atr - lcfg.stop_atr_abs, 6)),
                         round(p.stop_atr + lcfg.stop_atr_abs, 6)), "stop_atr")
    if p.target_r is not None:
        add("target_r", (max(0.25, round(p.target_r - lcfg.target_r_abs, 6)),
                         round(p.target_r + lcfg.target_r_abs, 6)), "target_r")
    if p.vol_mult is not None:
        v = lcfg.vol_mult_abs if lcfg.vol_mult_abs is not None else 0.25
        add("vol_mult", (max(1.0, round(p.vol_mult - v, 6)), round(p.vol_mult + v, 6)), "vol_mult")
    return out


def perturbations_ma(p: MAParams, *, config_id: str, base_seed: int, pcfg: PerturbationCfg) -> list[MAParams]:
    """MA crossover counterpart of `perturbations` (diagnostic only): jointly move the fast length
    (>= 2) and the slow length (> fast) by a non-zero integer of up to `integer_rel_step` (at least 1
    bar), an ATR stop (>= 0.25) and an ADX threshold (>= 5) by up to +/- `float_rel_step` RELATIVE.
    "No stop", "no ADX filter" and every categorical are never moved."""
    rng = np.random.default_rng(derive_seed(base_seed, "perturb", config_id))
    rel = pcfg.float_rel_step if pcfg.float_rel_step is not None else pcfg.integer_rel_step

    def step_int(v: int, lo: int) -> int:
        k = max(1, round(pcfg.integer_rel_step * v))
        d = 0
        while d == 0:
            d = int(rng.integers(-k, k + 1))
        return max(lo, v + d)

    out = []
    for _ in range(pcfg.n_per_config):
        f = step_int(p.fast_length, 2)
        s = max(f + 1, step_int(p.slow_length, 3))
        kw: dict = {"fast_length": f, "slow_length": s}
        if p.stop_atr is not None:
            kw["stop_atr"] = max(0.25, p.stop_atr * (1 + float(rng.uniform(-rel, rel))))
        if p.min_adx is not None:
            kw["min_adx"] = max(5.0, p.min_adx * (1 + float(rng.uniform(-rel, rel))))
        if getattr(p, "min_sep_atr", None) is not None:
            kw["min_sep_atr"] = max(0.05, p.min_sep_atr * (1 + float(rng.uniform(-rel, rel))))
        out.append(replace(p, **kw))
    return out


def local_perturbations_ma(p: MAParams, lcfg) -> list[tuple[str, MAParams]]:
    """Stage-4 local test for the MA crossover: move ONE setting at a time, down and up, everything
    else held. Fast and slow lengths go to round(v x (1 -/+ int_rel)) (half rounds up), at least one
    bar away, keeping fast >= 2 and fast < slow; an ATR stop by -/+ stop_atr_abs (>= 0.25); an ADX
    threshold by -/+ adx_abs (>= 5). "No stop" and "no ADX filter" have no numeric neighbor."""
    out: list[tuple[str, MAParams]] = []

    def add(name: str, values, field: str) -> None:
        for v in dict.fromkeys(values):
            if v != getattr(p, field):
                q = replace(p, **{field: v})
                if 2 <= q.fast_length < q.slow_length:
                    out.append((f"{name}={v:g}", q))

    def ints(v: int, lo: int) -> tuple[int, int]:
        down = max(lo, min(math.floor(v * (1 - lcfg.int_rel) + 0.5), v - 1))
        return down, max(math.floor(v * (1 + lcfg.int_rel) + 0.5), v + 1)

    add("fast_length", ints(p.fast_length, 2), "fast_length")
    add("slow_length", ints(p.slow_length, 3), "slow_length")
    if p.stop_atr is not None:
        add("stop_atr", (max(0.25, round(p.stop_atr - lcfg.stop_atr_abs, 6)),
                         round(p.stop_atr + lcfg.stop_atr_abs, 6)), "stop_atr")
    if p.min_adx is not None:
        a = lcfg.adx_abs if lcfg.adx_abs is not None else 5.0
        add("min_adx", (max(5.0, round(p.min_adx - a, 6)), round(p.min_adx + a, 6)), "min_adx")
    if getattr(p, "min_sep_atr", None) is not None:
        a = lcfg.sep_atr_abs if lcfg.sep_atr_abs is not None else 0.25
        add("min_sep_atr", (max(0.05, round(p.min_sep_atr - a, 6)), round(p.min_sep_atr + a, 6)), "min_sep_atr")
    return out


def perturbations_th(p: THParams, *, config_id: str, base_seed: int, pcfg: PerturbationCfg) -> list[THParams]:
    """Trendline Hedge counterpart of `perturbations` (diagnostic only): jointly move every numeric
    setting the config's setups use -- Donchian length (integer, up to `integer_rel_step`, at least 1
    bar), Chandelier multiple, Two-Way window, Donchian slope and an ATR stop (relative, up to
    +/- `float_rel_step`). Categorical settings, "no stop" and the pivot strength are never moved."""
    rng = np.random.default_rng(derive_seed(base_seed, "perturb", config_id))
    rel = pcfg.float_rel_step if pcfg.float_rel_step is not None else pcfg.integer_rel_step

    def jit(v: float, lo: float) -> float:
        return max(lo, v * (1 + float(rng.uniform(-rel, rel))))

    out = []
    for _ in range(pcfg.n_per_config):
        kw: dict = {}
        if p.uses_donchian:
            k = max(1, round(pcfg.integer_rel_step * p.dn_length))
            dlt = 0
            while dlt == 0:
                dlt = int(rng.integers(-k, k + 1))
            kw["dn_length"] = max(5, p.dn_length + dlt)
            kw["dn_slope"] = jit(p.dn_slope, 0.001)
        if p.uses_twoway:
            kw["ce_mult"] = jit(p.ce_mult, 0.5)
            kw["tw_cutoff"] = int(round(jit(p.tw_cutoff, 15)))
        if p.stop_atr is not None:
            kw["stop_atr"] = jit(p.stop_atr, 0.25)
        out.append(replace(p, **kw))
    return out


def local_perturbations_th(p: THParams, lcfg) -> list[tuple[str, THParams]]:
    """Stage-4 local test for the Trendline Hedge: move ONE setting at a time, down and up, everything
    else held. Only settings of the setups the config trades move: Donchian length x(1 -/+ int_rel)
    (at least 1 bar) and slope x(1 -/+ slope_rel); Chandelier multiple -/+ ce_mult_abs (>= 0.5); the
    Two-Way window -/+ cutoff_abs minutes (>= 15); the trendline pivot strength -/+ pivot_abs (>= 2);
    an ATR stop -/+ stop_atr_abs (>= 0.25). "No stop" has no numeric neighbor."""
    out: list[tuple[str, THParams]] = []

    def add(name: str, values, field: str) -> None:
        for v in dict.fromkeys(values):
            if v != getattr(p, field):
                out.append((f"{name}={v:g}", replace(p, **{field: v})))

    if p.uses_donchian:
        v = p.dn_length
        add("dn_length", (max(5, min(math.floor(v * (1 - lcfg.int_rel) + 0.5), v - 1)),
                          max(math.floor(v * (1 + lcfg.int_rel) + 0.5), v + 1)), "dn_length")
        r = lcfg.slope_rel if lcfg.slope_rel is not None else 0.33
        add("dn_slope", (round(p.dn_slope * (1 - r), 6), round(p.dn_slope * (1 + r), 6)), "dn_slope")
    if p.uses_twoway:
        a = lcfg.ce_mult_abs if lcfg.ce_mult_abs is not None else 0.5
        add("ce_mult", (max(0.5, round(p.ce_mult - a, 6)), round(p.ce_mult + a, 6)), "ce_mult")
        c = lcfg.cutoff_abs if lcfg.cutoff_abs is not None else 30
        add("tw_cutoff", (max(15, p.tw_cutoff - c), p.tw_cutoff + c), "tw_cutoff")
        k = lcfg.pivot_abs if lcfg.pivot_abs is not None else 1
        add("sat_pivot", (max(2, p.sat_pivot - k), p.sat_pivot + k), "sat_pivot")
    if p.stop_atr is not None:
        add("stop_atr", (max(0.25, round(p.stop_atr - lcfg.stop_atr_abs, 6)),
                         round(p.stop_atr + lcfg.stop_atr_abs, 6)), "stop_atr")
    return out


def perturbations_lt(p: LTParams, *, config_id: str, base_seed: int, pcfg: PerturbationCfg) -> list[LTParams]:
    """Linreg & Trendlines counterpart of `perturbations` (diagnostic only): jointly move every numeric
    setting the config uses -- regression length and trendline pivot lengths (integer, up to
    `integer_rel_step`, at least 1 bar), regression band, Chandelier multiple and an ATR stop (relative,
    up to +/- `float_rel_step`). Categorical settings and "no stop" are never moved."""
    rng = np.random.default_rng(derive_seed(base_seed, "perturb", config_id))
    rel = pcfg.float_rel_step if pcfg.float_rel_step is not None else pcfg.integer_rel_step

    def jit(v: float, lo: float) -> float:
        return max(lo, v * (1 + float(rng.uniform(-rel, rel))))

    def step(v: int, lo: int) -> int:
        k = max(1, round(pcfg.integer_rel_step * v))
        dlt = 0
        while dlt == 0:
            dlt = int(rng.integers(-k, k + 1))
        return max(lo, v + dlt)

    out = []
    for _ in range(pcfg.n_per_config):
        kw: dict = {"ce_mult": jit(p.ce_mult, 0.5)}
        if p.uses_linreg:
            kw["lr_length"] = step(p.lr_length, 10)
            kw["lr_band"] = jit(p.lr_band, 0.25)
        if p.uses_trendline:
            if p.tl_set in ("both", "primary"):
                kw["tl_primary_len"] = step(p.tl_primary_len, 4)
            if p.tl_set in ("both", "secondary"):
                kw["tl_secondary_len"] = step(p.tl_secondary_len, 4)
        if p.stop_atr is not None:
            kw["stop_atr"] = jit(p.stop_atr, 0.25)
        out.append(replace(p, **kw))
    return out


def local_perturbations_lt(p: LTParams, lcfg) -> list[tuple[str, LTParams]]:
    """Stage-4 local test for Linreg & Trendlines: move ONE setting at a time, down and up, everything
    else held. Only settings of the entries the config trades move: regression length x(1 -/+ int_rel)
    (at least 1 bar) and band -/+ lr_band_abs (>= 0.25); the trendline pivot lengths the config uses
    x(1 -/+ int_rel) (>= 4, at least 1 bar); the Chandelier multiple -/+ ce_mult_abs (>= 0.5); an ATR
    stop -/+ stop_atr_abs (>= 0.25). "No stop" has no numeric neighbor."""
    out: list[tuple[str, LTParams]] = []

    def add(name: str, values, field: str) -> None:
        for v in dict.fromkeys(values):
            if v != getattr(p, field):
                out.append((f"{name}={v:g}", replace(p, **{field: v})))

    def ints(v: int, lo: int):
        return (max(lo, min(math.floor(v * (1 - lcfg.int_rel) + 0.5), v - 1)),
                max(math.floor(v * (1 + lcfg.int_rel) + 0.5), v + 1))

    if p.uses_linreg:
        add("lr_length", ints(p.lr_length, 10), "lr_length")
        b = lcfg.lr_band_abs if lcfg.lr_band_abs is not None else 0.5
        add("lr_band", (max(0.25, round(p.lr_band - b, 6)), round(p.lr_band + b, 6)), "lr_band")
    if p.uses_trendline:
        if p.tl_set in ("both", "primary"):
            add("tl_primary_len", ints(p.tl_primary_len, 4), "tl_primary_len")
        if p.tl_set in ("both", "secondary"):
            add("tl_secondary_len", ints(p.tl_secondary_len, 4), "tl_secondary_len")
    a = lcfg.ce_mult_abs if lcfg.ce_mult_abs is not None else 0.5
    add("ce_mult", (max(0.5, round(p.ce_mult - a, 6)), round(p.ce_mult + a, 6)), "ce_mult")
    if p.stop_atr is not None:
        add("stop_atr", (max(0.25, round(p.stop_atr - lcfg.stop_atr_abs, 6)),
                         round(p.stop_atr + lcfg.stop_atr_abs, 6)), "stop_atr")
    return out


def perturbations_fb(p: FBParams, *, config_id: str, base_seed: int, pcfg: PerturbationCfg) -> list[FBParams]:
    """Fibonacci counterpart of `perturbations` (diagnostic only): jointly move every numeric setting the
    config uses -- the pivot length (integer, up to `integer_rel_step`, at least 1 bar; pivot anchors only),
    the retracement level, a leg / ATR stop and an extension / R target (relative, up to +/- `float_rel_step`).
    The bar size, anchor kind, trigger, trend filter, "origin" stop and "swing" target are never moved."""
    rng = np.random.default_rng(derive_seed(base_seed, "perturb", config_id))
    rel = pcfg.float_rel_step if pcfg.float_rel_step is not None else pcfg.integer_rel_step

    def jit(v: float, lo: float, hi: float = math.inf) -> float:
        return min(hi, max(lo, v * (1 + float(rng.uniform(-rel, rel)))))

    def step(v: int, lo: int) -> int:
        k = max(1, round(pcfg.integer_rel_step * v))
        dlt = 0
        while dlt == 0:
            dlt = int(rng.integers(-k, k + 1))
        return max(lo, v + dlt)

    out = []
    for _ in range(pcfg.n_per_config):
        kw: dict = {"level": jit(p.level, 0.1, 0.95)}
        if p.anchor_kind == "pivot":
            kw["pivot_len"] = step(p.pivot_len, 2)
        if p.stop_kind in ("leg", "atr"):
            kw["stop_val"] = jit(p.stop_val, 0.05)
        if p.target_kind in ("ext", "r"):
            kw["target_val"] = jit(p.target_val, 0.05)
        out.append(replace(p, **kw))
    return out


def local_perturbations_fb(p: FBParams, lcfg) -> list[tuple[str, FBParams]]:
    """Stage-4 local test for the Fibonacci pullback: move ONE setting at a time, down and up, everything
    else held: the level -/+ fib_level_abs (kept in [0.1, 0.95]); the pivot length x(1 -/+ int_rel) (>= 2,
    at least 1 bar; pivot anchors only); a leg stop -/+ stop_leg_abs (>= 0.05) or an ATR stop -/+
    stop_atr_abs (>= 0.25); an extension target -/+ target_ext_abs (>= 0.05) or an R target -/+ target_r_abs
    (>= 0.5). The "origin" stop and the "swing" target have no numeric neighbor."""
    out: list[tuple[str, FBParams]] = []

    def add(name: str, values, field: str) -> None:
        for v in dict.fromkeys(values):
            if v != getattr(p, field):
                out.append((f"{name}={v:g}", replace(p, **{field: v})))

    a = lcfg.fib_level_abs if lcfg.fib_level_abs is not None else 0.03
    add("level", (max(0.1, round(p.level - a, 6)), min(0.95, round(p.level + a, 6))), "level")
    if p.anchor_kind == "pivot":
        v = p.pivot_len
        add("pivot_len", (max(2, min(math.floor(v * (1 - lcfg.int_rel) + 0.5), v - 1)),
                          max(math.floor(v * (1 + lcfg.int_rel) + 0.5), v + 1)), "pivot_len")
    if p.stop_kind == "leg":
        b = lcfg.stop_leg_abs if lcfg.stop_leg_abs is not None else 0.1
        add("stop_leg", (max(0.05, round(p.stop_val - b, 6)), round(p.stop_val + b, 6)), "stop_val")
    elif p.stop_kind == "atr":
        add("stop_atr", (max(0.25, round(p.stop_val - lcfg.stop_atr_abs, 6)),
                         round(p.stop_val + lcfg.stop_atr_abs, 6)), "stop_val")
    if p.target_kind == "ext":
        b = lcfg.target_ext_abs if lcfg.target_ext_abs is not None else 0.1
        add("target_ext", (max(0.05, round(p.target_val - b, 6)), round(p.target_val + b, 6)), "target_val")
    elif p.target_kind == "r":
        b = lcfg.target_r_abs if lcfg.target_r_abs is not None else 0.5
        add("target_r", (max(0.5, round(p.target_val - b, 6)), round(p.target_val + b, 6)), "target_val")
    return out
