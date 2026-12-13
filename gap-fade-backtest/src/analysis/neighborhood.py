"""Parameter-neighborhood stability.

A robust configuration should be surrounded by configurations that also work: a
lone profitable island in a sea of losers is almost always overfit. For each
config we look at its IMMEDIATE neighbors on the grid lattice -- one step along a
single ordered axis (optionally also joint one-step moves on two axes) --
holding the categorical axes (mean_type, trend_filter, symbol) fixed, and measure the
fraction of profitable neighbors and the median neighbor Sharpe.

Neighbors are drawn from the FULL configuration universe, including configs
rejected by earlier gates. A neighbor is "valid" when it exists in the grid and
was backtested; neighbors whose Sharpe is undefined (e.g. zero variance) still
count toward the profitable fraction (they are not profitable) but are excluded
from the median Sharpe, and are counted separately. A config at a grid boundary
has fewer possible neighbors; that limited coverage is reported, not hidden.
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass, field

import numpy as np

# Ordered axes (value order matters for "adjacent"); categorical axes are held fixed.
# entry_z runs from the shallowest to the deepest dip (-1.0 .. -2.0).
ORDERED_AXES: dict[str, list] = {
    "timeframe": ["5min", "15min", "1h"],
    "mean_lookback": [5, 10, 15, 20, 40],
    "std_lookback": [10, 15, 20, 40, 60],
    "entry_z": [-1.0, -1.25, -1.5, -1.75, -2.0],
    "exit_z": [-0.5, -0.25, 0.0, 0.25, 0.5],
    "max_hold": [2, 3, 5, 7, 10],
}
FIXED_AXES = ["symbol", "mean_type", "trend_filter"]
MAX_SINGLE_AXIS_NEIGHBORS = 2 * len(ORDERED_AXES)

# v2 lattice. stop_atr_multiple: "none" means no stop, i.e. an infinitely wide
# one, so it sits AFTER the widest stop (3 ATR), not before the tightest.
ORDERED_AXES_V2: dict[str, list] = {
    "timeframe": ["5min", "15min", "1h"],
    "mean_lookback": [8, 12, 20, 32, 48],
    "entry_z": [-1.0, -1.25, -1.5, -1.75, -2.0],
    "exit_z": [-0.25, 0.0, 0.25, 0.5],
    "max_holding_bars": [2, 4, 8, 16],
    "cooldown_bars": [0, 1, 2, 4, 8],
    "stop_atr_multiple": ["1.0", "1.5", "2.0", "3.0", "none"],
}
FIXED_AXES_V2 = ["symbol", "mean_type", "trend_filter", "entry_confirmation"]


@dataclass(frozen=True)
class Lattice:
    ordered: dict[str, list]
    fixed: list[str]

    @property
    def index(self) -> dict[str, dict]:
        return {ax: {v: i for i, v in enumerate(vals)} for ax, vals in self.ordered.items()}


# v3 lattice (futures grid). Same "none = widest stop" ordering as v2.
ORDERED_AXES_V3: dict[str, list] = {
    "timeframe": ["5min", "15min", "1h"],
    "mean_lookback": [5, 12, 40],
    "std_lookback": [10, 20, 40, 80],
    "entry_z": [-1.5, -2.0, -2.5, -3.0],
    "exit_z": [-1.0, -0.5, 0.0, 0.5],
    "max_holding_bars": [5, 10, 16, 30],
    "stop_atr_multiple": ["1.0", "1.5", "2.0", "2.5", "none"],
}
FIXED_AXES_V3 = ["symbol", "mean_type", "entry_confirmation"]

LATTICE_V1 = Lattice(ORDERED_AXES, FIXED_AXES)
LATTICE_V2 = Lattice(ORDERED_AXES_V2, FIXED_AXES_V2)
LATTICE_V3 = Lattice(ORDERED_AXES_V3, FIXED_AXES_V3)
LATTICE_V5 = Lattice({
    "timeframe": ["5min", "15min", "1h"],
    "mean_lookback": [20, 30, 40, 50, 60, 80],
    "std_lookback": [10, 15, 20, 25, 30, 40, 60, 80],
    "entry_z": [-2.0, -2.5, -3.0],
    "exit_z": [-1.0, -0.5, 0.0, 0.5],
    "max_holding_bars": [5, 10],
    "stop_atr_multiple": ["1.0", "2.0", "none"],
}, FIXED_AXES_V3)
LATTICE_V7 = Lattice({
    "timeframe": ["15min", "1h"],
    "mean_lookback": [20, 30, 40, 50, 80, 100],
    "std_lookback": [10, 15, 20, 25],
    "entry_z": [-1.75, -2.0, -2.5, -3.0, -3.5],
    "exit_z": [-1.0, -0.5, 0.0, 0.5, 1.0],
    "max_holding_bars": [5, 10, 15],
    "stop_atr_multiple": ["0.75", "1.0", "1.5", "2.0", "none"],
}, FIXED_AXES_V3)
LATTICE_V8 = Lattice({
    "timeframe": ["15min", "1h"],
    "mean_lookback": [20, 30, 40, 50, 60, 80, 100],
    "std_lookback": [10, 15, 20, 60, 80, 100, 120],
    "entry_z": [-2.5, -3.0, -3.5, -4.0],
    "exit_z": [-1.25, -1.0, -0.5, 0.0, 0.5, 1.0],
    "max_holding_bars": [3, 5, 8],
    "stop_atr_multiple": ["1.0", "2.0", "none"],
}, FIXED_AXES_V3)
LATTICE_V9 = Lattice({
    "timeframe": ["15min"],
    "mean_lookback": [30, 40, 50, 60, 80, 100],
    "std_lookback": [10, 15, 20, 25, 30],
    "entry_z": [-2.0, -2.5, -3.0, -3.5],
    "exit_z": [-1.0, -0.5, 0.0, 0.5],
    "max_holding_bars": [3, 5, 8],
    "stop_atr_multiple": ["1.0", "2.0", "none"],
}, FIXED_AXES_V3)
LATTICE_V10 = Lattice({
    "timeframe": ["15min"],
    "mean_lookback": [32, 37, 42, 47, 52, 57],
    "std_lookback": [12, 15, 18, 21, 24, 27],
    "entry_z": [-2.5, -3.0],
    "exit_z": [-1.0, 0.0],
    "max_holding_bars": [3, 5, 7],
    "stop_atr_multiple": ["none"],
}, FIXED_AXES_V3)
LATTICE_V11 = Lattice({
    "timeframe": ["1h"],
    "mean_lookback": [28, 34, 40, 46, 80, 90, 100],
    "std_lookback": [12, 17, 22, 80, 90, 100],
    "entry_z": [-1.5, -2.0, -2.5],
    "exit_z": [-1.0, -0.5, 0.0],
    "max_holding_bars": [3, 5, 8],
    "stop_atr_multiple": ["1.0", "2.0", "none"],
}, FIXED_AXES_V3)
LATTICE_V12 = Lattice({
    "timeframe": ["15min"],
    "mean_lookback": [40, 50, 60, 70, 80, 90],
    "std_lookback": [18, 23, 28, 33, 38, 43, 60, 80],
    "entry_z": [-2.5, -3.0, -3.5],
    "exit_z": [-1.0, -0.5],
    "max_holding_bars": [3, 5],
    "stop_atr_multiple": ["none"],
}, FIXED_AXES_V3)
LATTICE_V13 = Lattice({
    "timeframe": ["1h"],
    "mean_lookback": [23, 28, 32, 37],
    "std_lookback": [6, 9, 12, 15, 20, 30, 50, 70],
    "entry_z": [-2.0, -2.5, -3.0],
    "exit_z": [-1.0, 0.0],
    "max_holding_bars": [5, 8, 12],
    "stop_atr_multiple": ["1.5", "2.0", "none"],
}, FIXED_AXES_V3)
LATTICE_V14 = Lattice({
    "timeframe": ["15min"],
    "mean_lookback": [32, 37, 42, 47, 52],
    "std_lookback": [12, 17, 22, 27, 50, 75],
    "entry_z": [-2.5, -3.0, -3.5, -4.0],
    "exit_z": [-1.5, -1.0, 0.0],
    "max_holding_bars": [3, 5, 8, 12],
    "stop_atr_multiple": ["1.3", "1.8", "none"],
}, FIXED_AXES_V3)
LATTICE_V15 = Lattice({
    "timeframe": ["1h"],
    "mean_lookback": [15, 25, 35, 45, 75, 85, 95, 105, 115],
    "std_lookback": [12, 17, 22, 50, 60, 80],
    "entry_z": [-1.5, -2.0, -2.5],
    "exit_z": [-1.0, -0.5, 0.0],
    "max_holding_bars": [3, 5, 8, 12],
    "stop_atr_multiple": ["0.75", "1.5", "none"],
}, FIXED_AXES_V3)
LATTICE_V16 = Lattice({
    "timeframe": ["15min"],
    "mean_lookback": [35, 45, 55, 65, 75, 85, 95, 105, 115],
    "std_lookback": [15, 55, 65, 75, 85, 95, 105],
    "entry_z": [-2.0, -2.5, -3.0],
    "exit_z": [-1.0, 0.0, 1.0],
    "max_holding_bars": [3, 5, 8],
    "stop_atr_multiple": ["1.5", "none"],
}, FIXED_AXES_V3)
LATTICE_V17 = Lattice({
    "timeframe": ["1h"],
    "mean_lookback": [70, 80, 90, 100, 110, 120],
    "std_lookback": [10, 12, 15, 18, 20],
    "entry_z": [-2.5, -3.0],
    "exit_z": [-1.0, 0.0, 1.0],
    "max_holding_bars": [5, 8, 12],
    "stop_atr_multiple": ["1.5", "2.0", "2.5", "none"],
}, FIXED_AXES_V3)
LATTICE_V18 = Lattice({
    "timeframe": ["15min"],
    "mean_lookback": [30, 40, 45, 50, 55, 60, 70, 80],
    "std_lookback": [15, 18, 20, 22, 25, 30, 75],
    "entry_z": [-2.0, -2.5, -3.0, -3.5],
    "exit_z": [-1.0, 0.0, 0.5],
    "max_holding_bars": [3, 5, 8],
    "stop_atr_multiple": ["1.0", "1.5", "2.0", "none"],
}, FIXED_AXES_V3)
LATTICE_V19 = Lattice({
    "timeframe": ["15min"],
    "mean_lookback": [12, 16, 20, 25, 30, 40, 50],
    "std_lookback": [6, 8, 10, 12, 15, 18],
    "entry_z": [-2.0, -2.5, -3.0, -3.5],
    "exit_z": [-1.0, -0.5, 0.0, 0.5],
    "max_holding_bars": [5, 8, 10, 14],
    "stop_atr_multiple": ["1.0", "1.5", "2.0", "none"],
}, FIXED_AXES_V3)
LATTICE_V20 = Lattice({
    "timeframe": ["1h"],
    "mean_lookback": [30, 40, 50, 60, 80],
    "std_lookback": [12, 15, 18, 20, 22, 25],
    "entry_z": [-2.0, -2.5, -3.0],
    "exit_z": [-0.5, 0.0, 0.5],
    "max_holding_bars": [5, 8, 10, 14],
    "stop_atr_multiple": ["1.0", "1.5", "2.0", "none"],
}, FIXED_AXES_V3)
LATTICE_V21 = Lattice({
    "timeframe": ["1h"],
    "mean_lookback": [60, 70, 80, 90, 100, 120],
    "std_lookback": [6, 8, 10, 12, 15],
    "entry_z": [-2.5, -2.25, -2.0, -1.75, -1.5],
    "exit_z": [-1.0, -0.5, 0.0, 0.5],
    "max_holding_bars": [3, 4, 5, 6, 8],
    "stop_atr_multiple": ["1.5", "2.0", "2.5", "none"],
}, FIXED_AXES_V3)
LATTICE_V6 = Lattice({
    "timeframe": ["5min", "15min", "1h"],
    "mean_lookback": [20, 25, 30, 40, 50],
    "std_lookback": [5, 8, 10, 15, 20, 25],
    "entry_z": [-2.0, -2.5, -3.0, -3.5],
    "exit_z": [-1.25, -1.0, -0.5, 0.0, 0.5],
    "max_holding_bars": [3, 5, 10],
    "stop_atr_multiple": ["1.5", "none"],
}, FIXED_AXES_V3)


@dataclass(frozen=True)
class NeighborhoodStats:
    n_neighbors: int                 # valid neighbors found in the universe
    n_possible: int                  # lattice positions inside the grid bounds
    frac_profitable: float | None    # None when n_neighbors == 0
    median_sharpe: float | None      # None when no neighbor has a defined Sharpe
    n_sharpe_undefined: int = 0
    boundary_axes: list[str] = field(default_factory=list)

    @property
    def limited_coverage(self) -> bool:
        return bool(self.boundary_axes)


def _key(cfg: dict, lat: Lattice, idx: dict) -> tuple:
    return tuple(cfg[a] for a in lat.fixed) + tuple(idx[ax][cfg[ax]] for ax in lat.ordered)


def _neighbor_keys(cfg: dict, *, include_joint: bool, lat: Lattice, idx: dict) -> tuple[list[tuple], list[str]]:
    fixed = tuple(cfg[a] for a in lat.fixed)
    base = [idx[ax][cfg[ax]] for ax in lat.ordered]
    axes = list(lat.ordered)
    sizes = [len(lat.ordered[a]) for a in axes]
    out: list[tuple] = []
    boundary = [a for a, b, s in zip(axes, base, sizes) if b == 0 or b == s - 1]

    def shifted(moves: dict[int, int]) -> tuple | None:
        pos = list(base)
        for ai, delta in moves.items():
            pos[ai] += delta
            if pos[ai] < 0 or pos[ai] >= sizes[ai]:
                return None
        return fixed + tuple(pos)

    for ai in range(len(axes)):
        for delta in (-1, 1):
            k = shifted({ai: delta})
            if k is not None:
                out.append(k)
    if include_joint:
        for ai, aj in itertools.combinations(range(len(axes)), 2):
            for da, db in itertools.product((-1, 1), (-1, 1)):
                k = shifted({ai: da, aj: db})
                if k is not None:
                    out.append(k)
    return out, boundary


def neighbor_ids(configs: list[dict], *, include_joint: bool = False,
                 lattice: Lattice = LATTICE_V1) -> dict[str, list[str]]:
    """config_id -> ids of its valid immediate neighbors in `configs`."""
    idx = lattice.index
    by_key = {_key(c, lattice, idx): c["config_id"] for c in configs}
    out = {}
    for c in configs:
        keys, _ = _neighbor_keys(c, include_joint=include_joint, lat=lattice, idx=idx)
        out[c["config_id"]] = [by_key[k] for k in keys if k in by_key]
    return out


def neighborhood_stats(
    configs: list[dict],
    *,
    net_return_key: str,
    sharpe_key: str,
    include_joint: bool = False,
    only_ids: set[str] | None = None,
    lattice: Lattice = LATTICE_V1,
) -> dict[str, NeighborhoodStats]:
    """Map config_id -> NeighborhoodStats. Each input dict needs the axis fields,
    `config_id`, and the chosen development net-return / Sharpe metric values.
    `configs` should be the full universe; `only_ids` restricts which centers
    are evaluated (neighbors are still looked up in the full universe)."""
    idx = lattice.index
    by_key: dict[tuple, dict] = {_key(c, lattice, idx): c for c in configs}
    out: dict[str, NeighborhoodStats] = {}
    for c in configs:
        if only_ids is not None and c["config_id"] not in only_ids:
            continue
        keys, boundary = _neighbor_keys(c, include_joint=include_joint, lat=lattice, idx=idx)
        neigh = [by_key[k] for k in keys if k in by_key]
        if not neigh:
            out[c["config_id"]] = NeighborhoodStats(0, len(keys), None, None, 0, boundary)
            continue
        profitable = sum(1 for d in neigh if (d.get(net_return_key) or 0) > 0)
        sharpes = [d.get(sharpe_key) for d in neigh if d.get(sharpe_key) is not None]
        out[c["config_id"]] = NeighborhoodStats(
            n_neighbors=len(neigh),
            n_possible=len(keys),
            frac_profitable=profitable / len(neigh),
            median_sharpe=float(np.median(sharpes)) if sharpes else None,
            n_sharpe_undefined=len(neigh) - len(sharpes),
            boundary_axes=boundary,
        )
    return out


# Noise-band breakout v1 lattice. stop_atr_multiple: "none" = no stop (widest), after 2 ATR.
# check_minutes and first_entry_minutes are ordered (15 < 30 < 60); anchor, trail and
# direction are categorical. v1 has no stop, so its stop axis has a single value.
FIXED_AXES_NB = ["symbol", "anchor", "trail", "direction"]
LATTICE_NB_V1 = Lattice({
    "timeframe": ["5min", "15min"],
    "band_lookback": [7, 10, 14, 20, 30],
    "band_mult": [0.75, 1.0, 1.25, 1.5, 2.0],
    "check_minutes": [15, 30, 60],
    "first_entry_minutes": [15, 30, 60],
    "stop_atr_multiple": ["none"],
}, FIXED_AXES_NB)
LATTICE_NB_V2 = Lattice({
    "timeframe": ["5min"],
    "band_lookback": [3, 5, 7, 10, 15, 25, 35, 45, 60, 80],
    "band_mult": [0.25, 0.5, 0.75, 1.0, 1.25],
    "check_minutes": [15, 30, 60],
    "first_entry_minutes": [15, 30, 60],
    "stop_atr_multiple": ["none"],
}, FIXED_AXES_NB)
LATTICE_NB_V3 = Lattice({**LATTICE_NB_V2.ordered, "timeframe": ["5min", "15min"]}, FIXED_AXES_NB)
# v4: entries per session is ordered (1 < 2 < no cap).
LATTICE_NB_V4 = Lattice({
    "timeframe": ["5min", "15min"],
    "band_lookback": [1, 8, 12, 16, 20, 24, 28, 32],
    "band_mult": [0.75, 1.0, 1.25, 1.5, 1.75, 2.0],
    "check_minutes": [15, 30, 60],
    "first_entry_minutes": [30, 60],
    "max_entries_per_session": [1, 2, "none"],
    "stop_atr_multiple": ["none"],
}, FIXED_AXES_NB)
# v5: last-entry cutoff is ordered (0 < 60 < 120 minutes before the close).
LATTICE_NB_V5 = Lattice({
    "timeframe": ["5min", "15min"],
    "band_lookback": [1, 5, 7, 10, 15, 20, 25, 30, 35, 50, 75],
    "band_mult": [0.5, 0.75, 1.0, 1.25, 1.5, 1.75],
    "check_minutes": [15, 30, 60],
    "first_entry_minutes": [15, 30, 60],
    "max_entries_per_session": [1, 2, "none"],
    "last_entry_cutoff_minutes": [0, 60, 120],
    "stop_atr_multiple": ["none"],
}, FIXED_AXES_NB)
# v6: momentum filter is ordered (off < 30 < 60 minutes).
LATTICE_NB_V6 = Lattice({
    "timeframe": ["15min"],
    "band_lookback": [1, 3, 5, 10, 20, 30, 45, 80],
    "band_mult": [0.5, 0.75, 1.0, 1.5],
    "check_minutes": [15],
    "first_entry_minutes": [60],
    "max_entries_per_session": [1, 2, "none"],
    "last_entry_cutoff_minutes": [0, 60, 120],
    "momentum_minutes": [0, 30, 60],
    "stop_atr_multiple": ["none"],
}, FIXED_AXES_NB)
# v7: extension cap ordered tight -> off; relative volume ordered off -> strict.
LATTICE_NB_V7 = Lattice({
    "timeframe": ["15min"],
    "band_lookback": [1, 5, 15, 25, 40, 60],
    "band_mult": [0.5, 0.75, 1.0, 1.5],
    "check_minutes": [15],
    "first_entry_minutes": [60],
    "max_entries_per_session": ["none"],
    "last_entry_cutoff_minutes": [60],
    "momentum_minutes": [0, 45],
    "max_extension": [0.25, 0.5, "off"],
    "rel_volume": ["off", 1.0, 1.25],
    "stop_atr_multiple": ["none"],
}, FIXED_AXES_NB)
LATTICE_NB_V8 = Lattice({
    "timeframe": ["15min"],
    "band_lookback": [1, 3, 5, 10, 20, 30, 45, 80],
    "band_mult": [0.5, 0.75, 1.0, 1.5, 2.0],
    "check_minutes": [15],
    "first_entry_minutes": [60],
    "max_entries_per_session": [1, "none"],
    "last_entry_cutoff_minutes": [0, 60],
    "momentum_minutes": [0, 30, 60],
    "max_extension": [0.25, "off"],
    "rel_volume": ["off", 1.5],
    "stop_atr_multiple": ["none"],
}, FIXED_AXES_NB)


# Compression-breakout lattices, one per line. target_r "none" = no target (widest), after
# 3R. The stop (box / ATR), entry type, direction, trend filter and NR inside-bar flag are
# categorical; the compression field is constant within a line.
FIXED_AXES_CB = ["symbol", "compression", "entry_type", "stop", "direction", "trend_filter"]
_SHARED_CB_V1 = {
    "timeframe": ["5min", "15min"],
    "setup_expiry_bars": [3, 6],
    "target_r": ["1.0", "2.0", "3.0", "none"],
    "min_box_atr": [0.0, 0.5],
}
LATTICE_CB_BBKC_V1 = Lattice({
    "squeeze_length": [10, 20, 30],
    "kc_mult": [1.0, 1.5, 2.0],
    "min_squeeze_bars": [1, 4],
    **_SHARED_CB_V1,
}, FIXED_AXES_CB)
LATTICE_CB_NR_V1 = Lattice({"nr_lookback": [3, 4, 5, 7, 10, 14, 20], **_SHARED_CB_V1},
                           [*FIXED_AXES_CB, "inside_bar"])
# Squeeze v2 (ES round 2), one lattice per bar size. "none" target / box stop orderings as above.
LATTICE_CB_BBKC_V2_5M = Lattice({
    "squeeze_length": [3, 8, 12, 20, 40, 60, 80],
    "kc_mult": [0.5, 1.0, 1.3, 1.7, 2.0, 2.5],
    "min_squeeze_bars": [1, 4, 10],
    "setup_expiry_bars": [1, 3, 8],
    "target_r": ["2.0", "3.0", "4.0", "none"],
    "min_box_atr": [0.0, 0.3, 0.8],
}, FIXED_AXES_CB)
LATTICE_CB_BBKC_V2_15M = Lattice({
    "squeeze_length": [5, 10, 15, 20, 25, 30, 40, 50],
    "kc_mult": [1.0, 1.5, 2.0, 2.5, 3.0],
    "min_squeeze_bars": [1, 3, 5],
    "setup_expiry_bars": [1, 3, 6, 9],
    "target_r": ["2.0", "3.0", "4.0", "none"],
    "min_box_atr": [0.0, 0.5, 1.0],
}, FIXED_AXES_CB)
# Squeeze v3 (NQ), one lattice per bar size.
LATTICE_CB_BBKC_V3_5M = Lattice({
    "squeeze_length": [1, 3, 5, 10, 15, 30],
    "kc_mult": [0.5, 1.0, 1.5, 2.0, 2.5, 3.0],
    "min_squeeze_bars": [1, 4],
    "setup_expiry_bars": [1, 3, 10],
    "target_r": ["2.0", "3.0", "4.0", "none"],
    "min_box_atr": [0.0, 0.5],
}, FIXED_AXES_CB)
LATTICE_CB_BBKC_V3_15M = Lattice({
    "squeeze_length": [5, 15, 30, 50, 70],
    "kc_mult": [1.0, 1.5, 2.0, 2.5, 3.0],
    "min_squeeze_bars": [1, 3],
    "setup_expiry_bars": [1, 3, 7],
    "target_r": ["1.5", "2.5", "3.0", "none"],
    "min_box_atr": [0.0, 0.5],
}, FIXED_AXES_CB)
# Squeeze v4 (YM), 15-minute bars.
LATTICE_CB_BBKC_V4_15M = Lattice({
    "squeeze_length": [15, 25, 35, 45],
    "kc_mult": [1.5, 2.0, 2.5, 3.0, 3.5],
    "min_squeeze_bars": [1, 4],
    "setup_expiry_bars": [1, 4],
    "target_r": ["1.0", "2.5", "none"],
    "min_box_atr": [0.0],
}, FIXED_AXES_CB)
# NR-N v2, 15-minute bars. min_nr_bars is ordered (1 < 2); inside_bar stays categorical, and so
# does the trend filter (none / EMA 20 / 50 / 200).
LATTICE_CB_NR_V2_15M = Lattice({
    "nr_lookback": [2, 3, 4, 5, 6, 7, 8, 10, 12, 15, 20, 30],
    "min_nr_bars": [1, 2],
    "setup_expiry_bars": [1, 3, 6],
    "target_r": ["1.0", "2.0", "3.0", "5.0", "none"],
    "min_box_atr": [0.0, 0.3, 0.75],
}, [*FIXED_AXES_CB, "inside_bar"])
# NR-N v3, 15-minute bars. The range cap orders off (widest) after 0.8; the time stop orders
# 4 < 8 < none (0). inside_bar and the trend filter stay categorical.
LATTICE_CB_NR_V3_15M = Lattice({
    "nr_lookback": [2, 3, 5, 10, 25, 50, 80],
    "min_nr_bars": [1, 2, 4],
    "setup_expiry_bars": [1, 3],
    "target_r": ["1.0", "2.5", "4.0", "none"],
    "min_box_atr": [0.0, 0.3, 0.5],
    "max_range_atr": ["0.5", "0.8", "off"],
    "max_hold_bars": [4, 8, 0],
}, [*FIXED_AXES_CB, "inside_bar"])
# NR-N v4, 15-minute bars (NQ, YM): single-value axes kept so every grid key is on the lattice.
LATTICE_CB_NR_V4_15M = Lattice({
    "nr_lookback": [2, 3, 4, 8, 16, 50],
    "min_nr_bars": [1],
    "setup_expiry_bars": [1],
    "target_r": ["1.0", "2.0", "3.5", "none"],
    "min_box_atr": [0.0, 0.3],
    "max_range_atr": ["0.5", "off"],
    "max_hold_bars": [0],
}, [*FIXED_AXES_CB, "inside_bar"])

# NR-N v5, close entry (15m / 5m small ablation grids)
LATTICE_CB_NR_V5_15M = Lattice({
    "nr_lookback": [2, 3, 5, 8, 16], "min_nr_bars": [1], "setup_expiry_bars": [3],
    "target_r": ["1.0", "2.0", "3.0", "4.0", "none"], "min_box_atr": [0.3],
    "max_range_atr": ["off"], "max_hold_bars": [0],
}, [*FIXED_AXES_CB, "inside_bar"])
LATTICE_CB_NR_V5_5M = Lattice({
    "nr_lookback": [3, 5, 10, 16, 25], "min_nr_bars": [1], "setup_expiry_bars": [3],
    "target_r": ["1.0", "2.5", "none"], "min_box_atr": [0.3],
    "max_range_atr": ["off"], "max_hold_bars": [0],
}, [*FIXED_AXES_CB, "inside_bar"])


# Donchian futures v1 (one lattice per bar size). exit_ratio: 0.5 < 1.0 < none (none = no trailing
# exit, the loosest); stop: 1.5 < 3.0 ATR < mid (the channel midpoint is usually the widest); target:
# 2R < none. The on/off filters and the categoricals are fixed axes.
FIXED_AXES_DN = ["symbol", "timeframe", "direction", "trend_filter", "day_bias", "entry_window",
                 "vol_filter", "max_trades_day"]
_DN_V1_SHARED = {"exit_ratio": ["0.5", "1.0", "none"], "buffer_atr": [0.0, 0.25],
                 "stop": ["1.5", "3.0", "mid"], "target_r": ["2.0", "none"]}
LATTICE_DN_V1_15M = Lattice({"channel_lookback": [10, 20, 40, 80], **_DN_V1_SHARED}, FIXED_AXES_DN)
LATTICE_DN_V1_5M = Lattice({"channel_lookback": [20, 40, 80, 160], **_DN_V1_SHARED}, FIXED_AXES_DN)


# MA crossover futures v1. stop: 1.5 < 3.0 ATR < none (none = the widest); adx_filter: 30 < 20 < off.
# Bar size, MA type, direction and holding style are fixed axes.
FIXED_AXES_MA = ["symbol", "timeframe", "ma_type", "direction", "hold"]
LATTICE_MA_V1 = Lattice({"fast_length": [2, 3, 5, 8, 13, 21], "slow_length": [34, 55, 89, 144, 233, 377],
                         "stop": ["1.5", "3.0", "none"], "adx_filter": ["30", "20", "off"]}, FIXED_AXES_MA)


# MA crossover futures v2 (GC / CL / 6E). The filter (off / ADX / MA separation) is a fixed axis: the two
# filters are different features, not points on one scale.
FIXED_AXES_MA_V2 = ["symbol", "timeframe", "ma_type", "direction", "hold", "filter"]
LATTICE_MA_V2 = Lattice({"fast_length": [3, 8, 21], "slow_length": [34, 144, 610],
                         "stop": ["1.5", "3.0", "none"]}, FIXED_AXES_MA_V2)


# Trendline Hedge v1. stop: 1.5 < 2.5 ATR < none (none = the widest). Bar size, setups, Two-Way sides,
# the RSI filter, the EMA trend filter and the Donchian exit lines are fixed axes.
FIXED_AXES_TH = ["symbol", "timeframe", "legs", "tw_direction", "rsi_filter", "dn_trend", "dn_exit"]
LATTICE_TH_V1 = Lattice({"ce_mult": [2.0, 3.0, 4.0], "tw_cutoff": [60, 120, 180], "dn_length": [40, 60, 80],
                         "stop": ["1.5", "2.5", "none"]}, FIXED_AXES_TH)


# Trendline Hedge v2: the v1 winners are fixed, five numeric axes. stop: 0.75 < 1.5 < 3 ATR < none.
LATTICE_TH_V2 = Lattice({"ce_mult": [1.0, 2.0, 3.0, 5.0], "tw_cutoff": [30, 60, 120, 360],
                         "dn_length": [5, 20, 50, 80, 150], "stop": ["0.75", "1.5", "3.0", "none"],
                         "sat_pivot": [3, 5, 10]}, FIXED_AXES_TH)


# Linreg & Trendlines v1. stop: 1.5 < 3 ATR < none (none = the widest). Bar size, the entries, the trendline
# set and both filters are fixed axes.
FIXED_AXES_LT = ["symbol", "timeframe", "setups", "tl_set", "vwap_filter", "dn_filter"]
LATTICE_LT_V1 = Lattice({"lr_length": [50, 100, 200], "lr_band": [1.0, 2.0, 3.0], "ce_mult": [2.0, 3.0, 4.0],
                         "stop": ["1.5", "3.0", "none"]}, FIXED_AXES_LT)


# Fibonacci v1. The level is the one ordered axis (0.382 < 0.45 < ... < 0.786, Fibonacci and placebo levels
# interleaved); bar size, anchor, trigger, trend filter, stop and target are fixed axes.
FIXED_AXES_FB = ["symbol", "timeframe", "anchor", "trigger", "trend", "stop", "target"]
LATTICE_FB_V1 = Lattice({"level": [0.382, 0.45, 0.5, 0.55, 0.618, 0.66, 0.705, 0.73, 0.786]}, FIXED_AXES_FB)
# Fibonacci v2 (RTY, 15m): pivot length and level are ordered; the rest are fixed axes.
LATTICE_FB_V2 = Lattice({"anchor": ["pivot3", "pivot5", "pivot7", "pivot10", "pivot13", "pivot16", "pivot20"],
                         "level": [0.5, 0.55, 0.6, 0.618, 0.64, 0.66, 0.7, 0.75]},
                        ["symbol", "timeframe", "trigger", "trend", "stop", "target"])
# Fibonacci v3 (ES / NQ / YM / GC, 15m, close trigger).
LATTICE_FB_V3 = Lattice({"anchor": ["pivot5", "pivot7", "pivot10", "pivot13", "pivot16"],
                         "level": [0.5, 0.55, 0.6, 0.618, 0.64, 0.66, 0.7, 0.75]},
                        ["symbol", "timeframe", "trigger", "trend", "stop", "target"])


# Bollinger v1. Band length and band multiple are ordered; stop: 1.5 < 2 < 3 ATR. Bar size, setup, band type,
# filter and exit are fixed axes.
FIXED_AXES_BB = ["symbol", "timeframe", "setup", "band", "filter", "exit"]
LATTICE_BB_V1 = Lattice({"length": [10, 20, 30, 50], "mult": [1.0, 1.5, 2.0, 2.5],
                         "stop": ["atr1.5", "atr2.0", "atr3.0"]},
                        FIXED_AXES_BB)
# Bollinger v2 (breakouts + regime filters). ADX filter: none < 25 < 20 (stricter); stop 1.5 < 2.5 ATR.
LATTICE_BB_V2 = Lattice({"length": [10, 20, 30, 50], "mult": [0.75, 1.0, 1.5, 2.0], "adx": ["none", "lt25", "lt20"],
                         "stop": ["atr1.5", "atr2.5"]},
                        ["symbol", "timeframe", "setup", "band", "slope", "atr", "exit"])


# Value area v1. The value-area share, the acceptance rule (1m < 5m < 30m < 2x30m, slower = stricter) and the
# window are ordered; profile type, open filters, target, stop and invalidation are fixed axes.
FIXED_AXES_VA = ["symbol", "timeframe", "profile", "open_loc", "prior_close", "target", "stop", "invalidate"]
LATTICE_VA_V1 = Lattice({"va": [0.6, 0.7], "accept": ["1m", "5m", "30m", "2x30m"], "window": [120, 270]},
                        FIXED_AXES_VA)
# Value area v2: share 50 < 60 < 70 < 80%; acceptance 15m < 30m < 2x30m < 60m (RTY: 1m < 5m < 30m < 2x30m);
# open_loc / prior_close are gone, side and open_dist are fixed (categorical) axes.
FIXED_AXES_VA2 = ["symbol", "timeframe", "profile", "side", "open_dist", "target", "stop", "invalidate"]
LATTICE_VA_V2 = Lattice({"va": [0.5, 0.6, 0.7, 0.8], "accept": ["15m", "30m", "2x30m", "60m"], "window": [120, 270]},
                        FIXED_AXES_VA2)
LATTICE_VA_V2_RTY = Lattice({"va": [0.5, 0.6, 0.7, 0.8], "accept": ["1m", "5m", "30m", "2x30m"],
                             "window": [120, 270]}, FIXED_AXES_VA2)
# v3 (ZN / 6E): share 60 < 70%; acceptance 15m < 30m < 60m.
LATTICE_VA_V3 = Lattice({"va": [0.6, 0.7], "accept": ["15m", "30m", "60m"], "window": [120, 270]}, FIXED_AXES_VA2)

# Gap fade v1: minimum gap 0.1 < 0.25 < 0.4 ATR; entry open < conf5 < conf15 < brk15 (ordered by how late the
# decision comes); exit 60m < 120m < eod. Anchor, gap cap, location, target, stop and side are held fixed.
FIXED_AXES_GF = ["symbol", "timeframe", "anchor", "gap_max", "gap_loc", "target", "stop", "side"]
LATTICE_GF_V1 = Lattice({"gap_min": [0.1, 0.25, 0.4], "entry": ["open", "conf5", "conf15", "brk15"],
                         "exit": ["60m", "120m", "eod"]}, FIXED_AXES_GF)
# Gap fade v2 (NQ): minimum gap 0.1 < 0.25 < 0.4 ATR; exit 120m < eod. Setup, side, filter, plan and stop held fixed.
FIXED_AXES_GF2 = ["symbol", "timeframe", "setup", "side", "filter", "plan", "stop"]
LATTICE_GF_V2 = Lattice({"gap_min": [0.1, 0.25, 0.4], "exit": ["120m", "eod"]}, FIXED_AXES_GF2)
# Gap fade v2 RTY / YM (explicit axes): gap_min, confirmation windows, stop sizes and exits are ordered.
FIXED_AXES_GF2X = ["symbol", "timeframe", "anchor", "gap_loc", "side", "filter", "plan"]
LATTICE_GF_V2_RTY = Lattice({"gap_min": [0.05, 0.1, 0.2], "entry": ["conf10", "conf15", "conf20", "brk15"],
                             "stop": ["ext", "atr0.25", "gap1"], "exit": ["60m", "eod"]}, FIXED_AXES_GF2X)
LATTICE_GF_V2_YM = Lattice({"gap_min": [0.05, 0.1, 0.25], "entry": ["conf10", "conf15", "conf20", "conf30"],
                            "stop": ["atr0.15", "atr0.25", "atr0.35", "gap1"], "exit": ["120m", "eod"]},
                           FIXED_AXES_GF2X)
