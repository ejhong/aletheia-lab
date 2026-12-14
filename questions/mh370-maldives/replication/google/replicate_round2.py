"""Independent replication of protocol.md for questions/mh370-maldives/.

Ambiguities in the protocol and choices made:
1. A2/A3 flight-row filtering: If analysis/inmarsat_tables.tsv includes flight
   rows before 2014-03-07T18:25:27 or the ignored rows (18:25:34-18:28:15 on
   2014-03-07 and 00:19:37 on 2014-03-08), only rows at/after 18:25:27 excluding
   those ignored times (and any row whose note contains "ignore") are used.
2. A4 distance grid at exact multiples of 5 km: Distances are generated as
   0, 5, ... strictly below D (within 1e-12 km), plus D itself, preventing
   duplicate entries if D were a multiple of 5 km.
3. Variant (b) and B4 three-component alignment: If three components of a
   station on the same day have slightly different start_utc or sample counts,
   they are aligned on their overlapping integer-sample indices (or via linear
   interpolation onto the first component's time grid if sub-sample offset or
   differing fs occurs). When start_utc, fs, and n match, this is exact
   elementwise addition.
4. B2 within-day rate L: The 128 consecutive 112-s windows partitioning
   [00:00, 04:00) are half-open intervals [112*k, 112*(k+1)) for k = 0..127
   (leaving [14336, 14400) unused) so boundary samples are not double-counted.
   The "L" mapping includes every day where both II.DGAR.10.BH1 and
   GE.KAAM..BHE are complete.
5. 8 March fallback vs "days"/"L": On 2014-03-08, days[det]["2014-03-08"] and
   L["2014-03-08"] store the day's own 4-hour maximum (t_D, S_D) and the
   resulting (t_K, S_K, L). If |t_D - 01:59:24| > 30 s, target[det] sets
   used_his_marked_times=true and computes S_D_target on closed
   [01:59:09, 01:59:39], S_K_target on closed [01:59:24-792, 01:59:24-680], and
   (for main) L_target from S_K_target; p-values and verdicts use target values.
6. B4 window endpoints and b4_days keys: The B4 window [earliest-60, latest+90]
   is treated as a closed interval [lo, hi]. b4_days contains every date in the
   period on which at least one of KAAM (all 3 components) or MNC (HHZ) is
   complete, with null for the other station when incomplete.
7. Variant (a) rolling median: Computed with scipy.ndimage.median_filter
   (mode="nearest") on a slice padded by win // 2 samples on both sides of the
   needed analysis range so every evaluated sample uses its exact centred window
   of n real samples.
8. B5 latitude search: Evaluated on 0.600, 0.601, ..., 12.000 deg (11,401
   points); ties are broken toward the southernmost latitude (np.argmin).
"""

from __future__ import annotations

import csv
import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
from scipy import ndimage, signal

# Geometry and physical constants
R_EARTH_KM = 6371.0
WGS84_A_KM = 6378.137
WGS84_F = 1.0 / 298.257223563
WGS84_E2 = WGS84_F * (2.0 - WGS84_F)
C_KM_PER_US = 0.299792458
PAPER_BIAS_US = -495679.0

EPOCH_UTC = datetime(2014, 3, 7, 0, 0, 0, tzinfo=timezone.utc)

# Coordinates (degrees)
K_LAT = 2.6711
K_LON = 72.89345

STATIONS = {
    "DGAR": (-7.4121, 72.4525),
    "KAAM": (0.49264, 72.99486),
    "MNC": (8.281517, 73.059799),
}

# Analysis period and marked times
DATE_START = "2014-01-22"
DATE_END = "2014-04-22"
TARGET_DATE = "2014-03-08"
DGAR_MARKED_S = 1 * 3600.0 + 59 * 60.0 + 24.0  # 01:59:24 UTC = 7164.0 s
DGAR_ONSETS_S = (1 * 3600.0 + 59 * 60.0 + 8.0, 1 * 3600.0 + 59 * 60.0 + 18.0)

DGAR_CHANNELS = ("II.DGAR.10.BH1", "II.DGAR.10.BH2", "II.DGAR.10.BHZ")
KAAM_CHANNELS = ("GE.KAAM..BHE", "GE.KAAM..BHN", "GE.KAAM..BHZ")
MNC_CHANNEL = "IN.MNC..HHZ"


def parse_utc(text: str) -> datetime:
    s = text.strip()
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    dt = datetime.fromisoformat(s)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt


def to_epoch_seconds(dt: datetime) -> float:
    return (dt - EPOCH_UTC).total_seconds()


def haversine_km(lat1_deg: Any, lon1_deg: Any, lat2_deg: Any, lon2_deg: Any) -> Any:
    phi1 = np.radians(lat1_deg)
    lam1 = np.radians(lon1_deg)
    phi2 = np.radians(lat2_deg)
    lam2 = np.radians(lon2_deg)
    dphi = phi2 - phi1
    dlam = lam2 - lam1
    a = np.sin(dphi / 2.0) ** 2 + np.cos(phi1) * np.cos(phi2) * np.sin(dlam / 2.0) ** 2
    return 2.0 * R_EARTH_KM * np.arcsin(np.sqrt(np.clip(a, 0.0, 1.0)))


def destination_point(
    lat1_deg: float, lon1_deg: float, dist_km: Any, bearing_deg: Any
) -> tuple[Any, Any]:
    phi1 = np.radians(lat1_deg)
    lam1 = np.radians(lon1_deg)
    theta = np.radians(bearing_deg)
    delta = np.asarray(dist_km, dtype=np.float64) / R_EARTH_KM
    sin_phi1 = np.sin(phi1)
    cos_phi1 = np.cos(phi1)
    sin_d = np.sin(delta)
    cos_d = np.cos(delta)
    sin_phi2 = np.clip(sin_phi1 * cos_d + cos_phi1 * sin_d * np.cos(theta), -1.0, 1.0)
    phi2 = np.arcsin(sin_phi2)
    lam2 = lam1 + np.arctan2(
        np.sin(theta) * sin_d * cos_phi1, cos_d - sin_phi1 * sin_phi2
    )
    return np.degrees(phi2), np.degrees(lam2)


def geodetic_to_ecef(
    lat_deg: Any, lon_deg: Any, h_km: float
) -> tuple[Any, Any, Any]:
    phi = np.radians(lat_deg)
    lam = np.radians(lon_deg)
    sin_phi = np.sin(phi)
    cos_phi = np.cos(phi)
    n_rad = WGS84_A_KM / np.sqrt(1.0 - WGS84_E2 * sin_phi * sin_phi)
    x = (n_rad + h_km) * cos_phi * np.cos(lam)
    y = (n_rad + h_km) * cos_phi * np.sin(lam)
    z = (n_rad * (1.0 - WGS84_E2) + h_km) * sin_phi
    return x, y, z


def build_trial_points() -> dict[str, tuple[float, float]]:
    p1 = destination_point(K_LAT, K_LON, 22.0, 285.0)
    p2 = destination_point(K_LAT, K_LON, 40.0, 285.0)
    p3 = destination_point(K_LAT, K_LON, 40.0, 290.0)
    return {
        "K": (K_LAT, K_LON),
        "P1": (float(p1[0]), float(p1[1])),
        "P2": (float(p2[0]), float(p2[1])),
        "P3": (float(p3[0]), float(p3[1])),
    }


def round_output(obj: Any) -> Any:
    if isinstance(obj, bool):
        return obj
    if isinstance(obj, (int, np.integer)):
        return int(obj)
    if isinstance(obj, (float, np.floating)):
        val = float(obj)
        if math.isnan(val) or math.isinf(val):
            return None
        r = round(val, 4)
        return 0.0 if r == 0.0 else r
    if isinstance(obj, dict):
        return {k: round_output(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [round_output(v) for v in obj]
    return obj


# ---------------------------------------------------------------------------
# Part A: Satellite timing
# ---------------------------------------------------------------------------


def load_inmarsat_tables(path: Path) -> dict[str, Any]:
    terminals: dict[str, np.ndarray] = {}
    sat_t2: list[tuple[float, np.ndarray]] = []
    sat_t4: list[tuple[float, np.ndarray, np.ndarray]] = []
    ground: list[tuple[float, float]] = []
    flight: list[dict[str, Any]] = []

    t_flight_start = to_epoch_seconds(datetime(2014, 3, 7, 18, 25, 27, tzinfo=timezone.utc))
    t_ign_lo = to_epoch_seconds(datetime(2014, 3, 7, 18, 25, 34, tzinfo=timezone.utc))
    t_ign_hi = to_epoch_seconds(datetime(2014, 3, 7, 18, 28, 15, tzinfo=timezone.utc))
    t_ign_last = to_epoch_seconds(datetime(2014, 3, 8, 0, 19, 37, tzinfo=timezone.utc))

    fieldnames = ["kind", "time_utc", "x", "y", "z", "vx", "vy", "vz", "bto_us", "note"]
    with path.open("r", encoding="utf-8") as fh:
        lines = [ln for ln in fh if ln.strip() and not ln.lstrip().startswith("#")]
    if lines and lines[0].split("\t")[0].strip() == "kind":
        lines = lines[1:]
    reader = csv.DictReader(lines, fieldnames=fieldnames, delimiter="\t", restval="")
    for row in reader:
        kind = row["kind"].strip()
        if kind == "terminal":
            name = row["time_utc"].strip()
            pos = np.array([float(row["x"]), float(row["y"]), float(row["z"])], dtype=np.float64)
            terminals[name] = pos
        elif kind == "sat_t2":
            t_s = to_epoch_seconds(parse_utc(row["time_utc"]))
            pos = np.array([float(row["x"]), float(row["y"]), float(row["z"])], dtype=np.float64)
            sat_t2.append((t_s, pos))
        elif kind == "sat_t4":
            t_s = to_epoch_seconds(parse_utc(row["time_utc"]))
            pos = np.array([float(row["x"]), float(row["y"]), float(row["z"])], dtype=np.float64)
            vel = np.array([float(row["vx"]), float(row["vy"]), float(row["vz"])], dtype=np.float64)
            sat_t4.append((t_s, pos, vel))
        elif kind == "ground":
            t_s = to_epoch_seconds(parse_utc(row["time_utc"]))
            bto = float(row["bto_us"])
            ground.append((t_s, bto))
        elif kind == "flight":
            t_str = row["time_utc"].strip()
            t_s = to_epoch_seconds(parse_utc(t_str))
            note = (row.get("note") or "").strip()
            if "ignore" in note.lower():
                continue
            if t_s < t_flight_start - 0.5:
                continue
            if t_ign_lo - 0.5 <= t_s <= t_ign_hi + 0.5:
                continue
            if abs(t_s - t_ign_last) <= 0.5:
                continue
            flight.append(
                {
                    "time_utc": t_str,
                    "t_s": t_s,
                    "bto_us": float(row["bto_us"]),
                    "note": note,
                }
            )

    sat_t2.sort(key=lambda item: item[0])
    sat_t4.sort(key=lambda item: item[0])
    flight.sort(key=lambda item: item["t_s"])
    return {
        "terminals": terminals,
        "sat_t2": sat_t2,
        "sat_t4": sat_t4,
        "ground": ground,
        "flight": flight,
    }


def sat_pos_t4(t_s: float, sat_t4: list[tuple[float, np.ndarray, np.ndarray]]) -> np.ndarray:
    best_t4, best_pos, best_vel = min(sat_t4, key=lambda item: abs(t_s - item[0]))
    return best_pos + best_vel * (t_s - best_t4)


def run_part_a(points: dict[str, tuple[float, float]]) -> dict[str, Any]:
    tables = load_inmarsat_tables(Path("analysis/inmarsat_tables.tsv"))
    ges = tables["terminals"]["GES_Perth"]
    aes_gate = tables["terminals"]["AES_KLIA"]
    sat_t2 = tables["sat_t2"]
    sat_t4 = tables["sat_t4"]
    ground = tables["ground"]
    flights = tables["flight"]

    # A1: Calibration check
    t2_times = np.array([item[0] for item in sat_t2], dtype=np.float64)
    t2_xyz = np.array([item[1] for item in sat_t2], dtype=np.float64)
    biases = []
    for t_s, bto in ground:
        sat = np.array(
            [np.interp(t_s, t2_times, t2_xyz[:, axis]) for axis in range(3)],
            dtype=np.float64,
        )
        d_sat_aes = float(np.linalg.norm(sat - aes_gate))
        d_sat_ges = float(np.linalg.norm(sat - ges))
        biases.append(bto - 2.0 * (d_sat_aes + d_sat_ges) / C_KM_PER_US)
    biases_arr = np.array(biases, dtype=np.float64)
    a1 = {
        "n": len(biases),
        "mean_us": float(np.mean(biases_arr)),
        "sd_us": float(np.std(biases_arr, ddof=1)),
        "min_us": float(np.min(biases_arr)),
        "max_us": float(np.max(biases_arr)),
    }

    # Precompute satellite positions and ground-station ranges for each flight handshake
    flight_sat: list[tuple[dict[str, Any], np.ndarray, float]] = []
    for fl in flights:
        s_pos = sat_pos_t4(fl["t_s"], sat_t4)
        d_ges = float(np.linalg.norm(s_pos - ges))
        flight_sat.append((fl, s_pos, d_ges))

    heights: list[int | float] = [0, 10.668]
    point_names = ["K", "P1", "P2", "P3"]

    # A2: Residuals at K and P1-P3
    a2: list[dict[str, Any]] = []
    for pname in point_names:
        lat, lon = points[pname]
        for h in heights:
            px, py, pz = geodetic_to_ecef(lat, lon, float(h))
            p_vec = np.array([px, py, pz], dtype=np.float64)
            for fl, s_pos, d_ges in flight_sat:
                d_ac = float(np.linalg.norm(s_pos - p_vec))
                pred = PAPER_BIAS_US + 2.0 * (d_ac + d_ges) / C_KM_PER_US
                resid = fl["bto_us"] - pred
                a2.append(
                    {
                        "point": pname,
                        "height_km": h,
                        "time_utc": fl["time_utc"],
                        "predicted_us": pred,
                        "residual_us": resid,
                    }
                )

    # A3: Distance to each ring (bearings 0..359.5 step 0.5, distances 0..8000 step 1 km)
    bearings = np.arange(0.0, 360.0, 0.5)
    dists_a3 = np.arange(0.0, 8001.0, 1.0)
    min_cross: dict[tuple[int, int], float] = {}

    chunk_size = 36
    for b_start in range(0, len(bearings), chunk_size):
        b_chunk = bearings[b_start : b_start + chunk_size, np.newaxis]
        lat_grid, lon_grid = destination_point(K_LAT, K_LON, dists_a3[np.newaxis, :], b_chunk)
        for h_idx, h in enumerate(heights):
            gx, gy, gz = geodetic_to_ecef(lat_grid, lon_grid, float(h))
            for f_idx, (fl, s_pos, d_ges) in enumerate(flight_sat):
                d_ac = np.sqrt(
                    (gx - s_pos[0]) ** 2 + (gy - s_pos[1]) ** 2 + (gz - s_pos[2]) ** 2
                )
                diff = PAPER_BIAS_US + 2.0 * (d_ac + d_ges) / C_KM_PER_US - fl["bto_us"]
                s0 = np.sign(diff[:, 0:1])
                crossed = (diff == 0.0) | (np.sign(diff) != s0)
                has_cross = np.any(crossed, axis=1)
                if np.any(has_cross):
                    first_d = float(np.min(np.argmax(crossed[has_cross], axis=1)))
                    key = (f_idx, h_idx)
                    if key not in min_cross or first_d < min_cross[key]:
                        min_cross[key] = first_d

    a3: list[dict[str, Any]] = []
    for f_idx, (fl, _, _) in enumerate(flight_sat):
        for h_idx, h in enumerate(heights):
            a3.append(
                {
                    "time_utc": fl["time_utc"],
                    "height_km": h,
                    "min_km": min_cross.get((f_idx, h_idx), None),
                }
            )

    # A4: Reach test
    from_targets = [
        ("2014-03-08T00:11:00", to_epoch_seconds(datetime(2014, 3, 8, 0, 11, 0, tzinfo=timezone.utc))),
        ("2014-03-08T00:19:29", to_epoch_seconds(datetime(2014, 3, 8, 0, 19, 29, tzinfo=timezone.utc))),
    ]
    arrive_targets = [
        ("01:15:00", to_epoch_seconds(datetime(2014, 3, 8, 1, 15, 0, tzinfo=timezone.utc))),
        ("01:46:30", to_epoch_seconds(datetime(2014, 3, 8, 1, 46, 30, tzinfo=timezone.utc))),
    ]

    a4: list[dict[str, Any]] = []
    verdict_resid_us: float | None = None
    bearings_col = bearings[:, np.newaxis]

    for from_label, from_t_s in from_targets:
        fl_match = min(flight_sat, key=lambda item: abs(item[0]["t_s"] - from_t_s))
        fl, s_pos, d_ges = fl_match
        for arrive_label, arrive_t_s in arrive_targets:
            d_max_km = 1000.0 * (arrive_t_s - fl["t_s"]) / 3600.0
            dists_a4 = np.arange(0.0, d_max_km - 1e-12, 5.0)
            dists_a4 = np.append(dists_a4, d_max_km)

            best_abs_r = math.inf
            best_end = "K"
            for pname in point_names:
                elat, elon = points[pname]
                lat_g, lon_g = destination_point(elat, elon, dists_a4[np.newaxis, :], bearings_col)
                for h in heights:
                    gx, gy, gz = geodetic_to_ecef(lat_g, lon_g, float(h))
                    d_ac = np.sqrt(
                        (gx - s_pos[0]) ** 2 + (gy - s_pos[1]) ** 2 + (gz - s_pos[2]) ** 2
                    )
                    pred = PAPER_BIAS_US + 2.0 * (d_ac + d_ges) / C_KM_PER_US
                    cand = float(np.min(np.abs(fl["bto_us"] - pred)))
                    if cand < best_abs_r:
                        best_abs_r = cand
                        best_end = pname

            a4.append(
                {
                    "from_utc": fl["time_utc"],
                    "arrive_utc": arrive_label,
                    "min_abs_residual_us": best_abs_r,
                    "end_point": best_end,
                }
            )
            if from_label == "2014-03-08T00:11:00" and arrive_label == "01:46:30":
                verdict_resid_us = best_abs_r

    assert verdict_resid_us is not None
    if verdict_resid_us > 290.0:
        verdict_a = "incompatible"
    elif verdict_resid_us <= 87.0:
        verdict_a = "compatible"
    else:
        verdict_a = "strained"

    return {
        "A1": a1,
        "A2": a2,
        "A3": a3,
        "A4": a4,
        "verdict": verdict_a,
    }


# ---------------------------------------------------------------------------
# Part B: Seismic signal
# ---------------------------------------------------------------------------


def odd_window_len(seconds: float, fs: float) -> int:
    n = int(round(seconds * fs))
    return n + 1 if n % 2 == 0 else n


def moving_mean_exact(a: np.ndarray, win: int) -> np.ndarray:
    """Centred moving mean with cut-short ends, using subtraction-free blocks."""
    n = len(a)
    h = win // 2
    if n <= win:
        out = np.empty(n, dtype=np.float64)
        for i in range(n):
            out[i] = float(np.mean(a[max(0, i - h) : min(n, i + h + 1)]))
        return out

    n_blocks = (n + win - 1) // win
    padded = np.zeros(n_blocks * win, dtype=np.float64)
    padded[:n] = a
    blocks = padded.reshape(n_blocks, win)
    prefix = np.cumsum(blocks, axis=1).ravel()
    suffix = np.cumsum(blocks[:, ::-1], axis=1)[:, ::-1].ravel()

    out = np.empty(n, dtype=np.float64)
    idx = np.arange(h, n - h)
    lo = idx - h
    hi_m1 = idx + h
    same_block = (lo % win) == 0
    sums = np.where(same_block, suffix[lo], suffix[lo] + prefix[hi_m1])
    out[h : n - h] = sums / float(win)

    out[:h] = prefix[h : 2 * h] / np.arange(h + 1, 2 * h + 1, dtype=np.float64)
    for i in range(n - h, n):
        out[i] = float(np.mean(a[i - h : n]))
    return out


class SignalCache:
    def __init__(self) -> None:
        self._tukey: dict[int, np.ndarray] = {}
        self._sos: dict[tuple[float, float, float], np.ndarray] = {}

    def tukey(self, n: int) -> np.ndarray:
        w = self._tukey.get(n)
        if w is None:
            w = signal.windows.tukey(n, alpha=0.02)
            self._tukey[n] = w
        return w

    def sos(self, f1: float, f2: float, fs: float) -> np.ndarray:
        key = (f1, f2, fs)
        s = self._sos.get(key)
        if s is None:
            s = signal.butter(4, [f1, f2], btype="bandpass", fs=fs, output="sos")
            self._sos[key] = s
        return s


def load_index(path: Path) -> tuple[list[str], dict[tuple[str, str], dict[str, Any]]]:
    entries: dict[tuple[str, str], dict[str, Any]] = {}
    dates_set: set[str] = set()
    with path.open("r", encoding="utf-8") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        for row in reader:
            date = row["date"].strip()
            if not (DATE_START <= date <= DATE_END):
                continue
            dates_set.add(date)
            if row["complete"].strip() != "1":
                continue
            cid = row["id"].strip()
            fs = float(row["fs"])
            n = int(row["n"])
            start_dt = parse_utc(row["start_utc"])
            midnight = datetime.strptime(date, "%Y-%m-%d").replace(tzinfo=timezone.utc)
            t0 = (start_dt - midnight).total_seconds()
            entries[(cid, date)] = {"fs": fs, "n": n, "t0": t0}
    return sorted(dates_set), entries


def load_channel_raw(
    cid: str, date: str, meta: dict[str, Any]
) -> tuple[np.ndarray, np.ndarray]:
    arr = np.load(Path("data/standard") / cid / f"{date}.npy")
    x = arr.astype(np.float64, copy=False)
    t = meta["t0"] + np.arange(len(x), dtype=np.float64) / meta["fs"]
    return t, x


def filter_y2(
    x: np.ndarray, f1: float, f2: float, fs: float, cache: SignalCache
) -> np.ndarray:
    n = len(x)
    xw = (x - np.mean(x)) * cache.tukey(n)
    y = signal.sosfiltfilt(cache.sos(f1, f2, fs), xw)
    return y * y


def compute_main_energy_and_bg(
    t: np.ndarray, y2: np.ndarray, fs: float
) -> tuple[np.ndarray, float]:
    win = odd_window_len(5.0, fs)
    e = moving_mean_exact(y2, win)
    i0 = int(np.searchsorted(t, 0.0, side="left"))
    i1 = int(np.searchsorted(t, 14400.0, side="left"))
    b = float(np.median(e[i0:i1]))
    return e, b


def compute_median_energy_slice(
    t: np.ndarray,
    y2: np.ndarray,
    fs: float,
    req_intervals: list[tuple[float, float, bool]],
) -> tuple[np.ndarray, np.ndarray, float]:
    """Compute variant (a) rolling median E and background over required span."""
    win = odd_window_len(10.0, fs)
    h = win // 2
    n = len(y2)

    req_lo = n
    req_hi = 0
    for lo, hi, closed in req_intervals:
        i0 = int(np.searchsorted(t, lo, side="left"))
        i1 = int(np.searchsorted(t, hi, side="right" if closed else "left"))
        if i0 < req_lo:
            req_lo = i0
        if i1 > req_hi:
            req_hi = i1

    pad_lo = max(0, req_lo - h)
    pad_hi = min(n, req_hi + h)
    med_padded = ndimage.median_filter(y2[pad_lo:pad_hi], size=win, mode="nearest")
    off_lo = req_lo - pad_lo
    off_hi = req_hi - pad_lo
    t_sub = t[req_lo:req_hi]
    e_sub = med_padded[off_lo:off_hi]

    bg0 = int(np.searchsorted(t_sub, 0.0, side="left"))
    bg1 = int(np.searchsorted(t_sub, 14400.0, side="left"))
    b = float(np.median(e_sub[bg0:bg1]))
    return t_sub, e_sub / b, b


def combine_three_components(
    times_list: list[np.ndarray],
    e_list: list[np.ndarray],
    b_list: list[float],
    fs_list: list[float],
) -> tuple[np.ndarray, np.ndarray]:
    t0 = times_list[0]
    fs0 = fs_list[0]
    n0 = len(t0)

    if all(
        len(tc) == n0
        and abs(tc[0] - t0[0]) * fs0 < 0.01
        and abs(fc - fs0) < 1e-6
        for tc, fc in zip(times_list[1:], fs_list[1:])
    ):
        t_common = t0
        e_sum = (e_list[0] / b_list[0]) + (e_list[1] / b_list[1]) + (e_list[2] / b_list[2])
    else:
        shifts: list[int] = []
        can_shift = True
        for tc, fc in zip(times_list, fs_list):
            if abs(fc - fs0) >= 1e-6:
                can_shift = False
                break
            sh_f = (t0[0] - tc[0]) * fs0
            sh = int(round(sh_f))
            if abs(sh_f - sh) > 0.25:
                can_shift = False
                break
            shifts.append(sh)
        if can_shift:
            lo = max(0, max(-sh for sh in shifts))
            hi = min(n0, min(len(tc) - sh for tc, sh in zip(times_list, shifts)))
            t_common = t0[lo:hi]
            e_sum = np.zeros(hi - lo, dtype=np.float64)
            for ec, bc, sh in zip(e_list, b_list, shifts):
                e_sum += ec[lo + sh : hi + sh] / bc
        else:
            t_lo = max(tc[0] for tc in times_list)
            t_hi = min(tc[-1] for tc in times_list)
            mask = (t0 >= t_lo) & (t0 <= t_hi)
            t_common = t0[mask]
            e_sum = e_list[0][mask] / b_list[0]
            for tc, ec, bc in zip(times_list[1:], e_list[1:], b_list[1:]):
                e_sum = e_sum + np.interp(t_common, tc, ec) / bc

    i0 = int(np.searchsorted(t_common, 0.0, side="left"))
    i1 = int(np.searchsorted(t_common, 14400.0, side="left"))
    b_comb = float(np.median(e_sum[i0:i1]))
    return t_common, e_sum / b_comb


def max_in_window(
    t: np.ndarray, snr: np.ndarray, lo: float, hi: float, closed: bool
) -> tuple[float, float]:
    i0 = int(np.searchsorted(t, lo, side="left"))
    i1 = int(np.searchsorted(t, hi, side="right" if closed else "left"))
    if i1 <= i0:
        raise ValueError(f"Empty window [{lo}, {hi}]")
    rel = int(np.argmax(snr[i0:i1]))
    idx = i0 + rel
    return float(snr[idx]), float(t[idx])


def compute_within_day_rate(
    t: np.ndarray, snr: np.ndarray, threshold: float
) -> float:
    edges = np.arange(0, 129, dtype=np.float64) * 112.0
    bounds = np.searchsorted(t, edges, side="left")
    exceed = 0
    for k in range(128):
        if float(np.max(snr[bounds[k] : bounds[k + 1]])) >= threshold:
            exceed += 1
    return exceed / 128.0


def compute_b4_windows(points: dict[str, tuple[float, float]]) -> dict[str, tuple[float, float]]:
    dgar_lat, dgar_lon = STATIONS["DGAR"]
    windows: dict[str, tuple[float, float]] = {}
    for sta in ("KAAM", "MNC"):
        s_lat, s_lon = STATIONS[sta]
        preds: list[float] = []
        for pname in ("K", "P1", "P2", "P3"):
            olat, olon = points[pname]
            d_dgar = float(haversine_km(olat, olon, dgar_lat, dgar_lon))
            d_s = float(haversine_km(olat, olon, s_lat, s_lon))
            for onset in DGAR_ONSETS_S:
                for v in (1.48, 1.49, 1.50):
                    preds.append(onset - (d_dgar - d_s) / v)
        windows[sta] = (min(preds) - 60.0, max(preds) + 90.0)
    return windows


def compute_b5(
    points: dict[str, tuple[float, float]]
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    dgar_lat, dgar_lon = STATIONS["DGAR"]
    kaam_lat, kaam_lon = STATIONS["KAAM"]

    b5_rows: list[dict[str, Any]] = []
    for pname in ("K", "P1", "P2", "P3"):
        olat, olon = points[pname]
        d_dgar = float(haversine_km(olat, olon, dgar_lat, dgar_lon))
        d_kaam = float(haversine_km(olat, olon, kaam_lat, kaam_lon))
        for v_w in (1.48, 1.50):
            for v_c in (6.0, 8.0):
                b5_rows.append(
                    {
                        "origin": pname,
                        "v_water": v_w,
                        "v_crust": v_c,
                        "interval_s": d_dgar / v_w - d_kaam / v_c,
                    }
                )

    lats = 0.6 + np.arange(11401, dtype=np.float64) * 0.001
    d_dgar_lat = haversine_km(lats, K_LON, dgar_lat, dgar_lon)
    d_kaam_lat = haversine_km(lats, K_LON, kaam_lat, kaam_lon)
    b5_lats: list[dict[str, Any]] = []
    for v_w in (1.48, 1.50):
        for v_c in (6.0, 8.0):
            intervals = d_dgar_lat / v_w - d_kaam_lat / v_c
            best_idx = int(np.argmin(np.abs(intervals - 756.0)))
            b5_lats.append(
                {
                    "v_water": v_w,
                    "v_crust": v_c,
                    "lat_for_756s": float(lats[best_idx]),
                }
            )
    return b5_rows, b5_lats


def run_part_b(points: dict[str, tuple[float, float]]) -> dict[str, Any]:
    dates, index = load_index(Path("data/standard/index.tsv"))
    cache = SignalCache()
    b4_windows = compute_b4_windows(points)

    days_out: dict[str, dict[str, dict[str, Any]]] = {"main": {}, "a": {}, "b": {}}
    l_out: dict[str, float] = {}
    b4_days: dict[str, dict[str, float | None]] = {}

    target_override: dict[str, dict[str, Any]] = {}
    l_target: float | None = None

    for date in dates:
        is_target = date == TARGET_DATE

        has_dgar_bh1 = (DGAR_CHANNELS[0], date) in index
        has_dgar_all3 = all((ch, date) in index for ch in DGAR_CHANNELS)
        has_kaam_bhe = (KAAM_CHANNELS[0], date) in index
        has_kaam_all3 = all((ch, date) in index for ch in KAAM_CHANNELS)
        has_mnc = (MNC_CHANNEL, date) in index

        # --- DGAR (2-5 Hz) ---
        t_d_main: float | None = None
        t_d_a: float | None = None
        t_d_b: float | None = None

        if has_dgar_bh1:
            meta_bh1 = index[(DGAR_CHANNELS[0], date)]
            t_bh1, x_bh1 = load_channel_raw(DGAR_CHANNELS[0], date, meta_bh1)
            y2_bh1 = filter_y2(x_bh1, 2.0, 5.0, meta_bh1["fs"], cache)
            del x_bh1

            # Main detector on DGAR BH1
            e_bh1, b_bh1 = compute_main_energy_and_bg(t_bh1, y2_bh1, meta_bh1["fs"])
            snr_bh1 = e_bh1 / b_bh1
            s_d_main, t_d_main = max_in_window(t_bh1, snr_bh1, 0.0, 14400.0, closed=False)
            days_out["main"][date] = {
                "S_D": s_d_main,
                "t_D": t_d_main,
                "S_K": None,
                "t_K": None,
            }
            if is_target:
                use_marked = abs(t_d_main - DGAR_MARKED_S) > 30.0
                if use_marked:
                    s_d_tgt, _ = max_in_window(
                        t_bh1, snr_bh1, DGAR_MARKED_S - 15.0, DGAR_MARKED_S + 15.0, closed=True
                    )
                else:
                    s_d_tgt = s_d_main
                target_override["main"] = {
                    "used_his_marked_times": use_marked,
                    "S_D_target": s_d_tgt,
                }
            del snr_bh1

            # Variant (a) on DGAR BH1
            t_a, snr_a, _ = compute_median_energy_slice(
                t_bh1, y2_bh1, meta_bh1["fs"], [(0.0, 14400.0, False)]
            )
            s_d_a, t_d_a = max_in_window(t_a, snr_a, 0.0, 14400.0, closed=False)
            days_out["a"][date] = {
                "S_D": s_d_a,
                "t_D": t_d_a,
                "S_K": None,
                "t_K": None,
            }
            if is_target:
                use_marked_a = abs(t_d_a - DGAR_MARKED_S) > 30.0
                if use_marked_a:
                    s_d_tgt_a, _ = max_in_window(
                        t_a, snr_a, DGAR_MARKED_S - 15.0, DGAR_MARKED_S + 15.0, closed=True
                    )
                else:
                    s_d_tgt_a = s_d_a
                target_override["a"] = {
                    "used_his_marked_times": use_marked_a,
                    "S_D_target": s_d_tgt_a,
                }
            del y2_bh1, t_a, snr_a

            # Variant (b) on DGAR BH1, BH2, BHZ
            if has_dgar_all3:
                d_times = [t_bh1]
                d_es = [e_bh1]
                d_bs = [b_bh1]
                d_fs = [meta_bh1["fs"]]
                for ch in DGAR_CHANNELS[1:]:
                    meta_c = index[(ch, date)]
                    tc, xc = load_channel_raw(ch, date, meta_c)
                    y2c = filter_y2(xc, 2.0, 5.0, meta_c["fs"], cache)
                    ec, bc = compute_main_energy_and_bg(tc, y2c, meta_c["fs"])
                    d_times.append(tc)
                    d_es.append(ec)
                    d_bs.append(bc)
                    d_fs.append(meta_c["fs"])
                t_db, snr_db = combine_three_components(d_times, d_es, d_bs, d_fs)
                s_d_b, t_d_b = max_in_window(t_db, snr_db, 0.0, 14400.0, closed=False)
                days_out["b"][date] = {
                    "S_D": s_d_b,
                    "t_D": t_d_b,
                    "S_K": None,
                    "t_K": None,
                }
                if is_target:
                    use_marked_b = abs(t_d_b - DGAR_MARKED_S) > 30.0
                    if use_marked_b:
                        s_d_tgt_b, _ = max_in_window(
                            t_db,
                            snr_db,
                            DGAR_MARKED_S - 15.0,
                            DGAR_MARKED_S + 15.0,
                            closed=True,
                        )
                    else:
                        s_d_tgt_b = s_d_b
                    target_override["b"] = {
                        "used_his_marked_times": use_marked_b,
                        "S_D_target": s_d_tgt_b,
                    }
                del d_times, d_es, t_db, snr_db
            del t_bh1, e_bh1

        # --- KAAM (5-8 Hz for B2 and 2-8 Hz for B4) ---
        kaam_raw: dict[str, tuple[np.ndarray, np.ndarray, float]] = {}
        need_kaam_58 = has_dgar_bh1 and has_kaam_bhe
        if need_kaam_58 or has_kaam_all3:
            chs_to_load = KAAM_CHANNELS if has_kaam_all3 else (KAAM_CHANNELS[0],)
            for ch in chs_to_load:
                meta_c = index[(ch, date)]
                tc, xc = load_channel_raw(ch, date, meta_c)
                kaam_raw[ch] = (tc, xc, meta_c["fs"])

        if need_kaam_58:
            t_bhe, x_bhe, fs_bhe = kaam_raw[KAAM_CHANNELS[0]]
            y2_bhe = filter_y2(x_bhe, 5.0, 8.0, fs_bhe, cache)
            e_bhe, b_bhe = compute_main_energy_and_bg(t_bhe, y2_bhe, fs_bhe)
            snr_bhe = e_bhe / b_bhe

            assert t_d_main is not None
            s_k_main, t_k_main = max_in_window(
                t_bhe, snr_bhe, t_d_main - 792.0, t_d_main - 680.0, closed=True
            )
            days_out["main"][date]["S_K"] = s_k_main
            days_out["main"][date]["t_K"] = t_k_main
            l_val = compute_within_day_rate(t_bhe, snr_bhe, s_k_main)
            l_out[date] = l_val

            if is_target:
                if target_override["main"]["used_his_marked_times"]:
                    s_k_tgt, _ = max_in_window(
                        t_bhe,
                        snr_bhe,
                        DGAR_MARKED_S - 792.0,
                        DGAR_MARKED_S - 680.0,
                        closed=True,
                    )
                    l_target = compute_within_day_rate(t_bhe, snr_bhe, s_k_tgt)
                else:
                    s_k_tgt = s_k_main
                    l_target = l_val
                target_override["main"]["S_K_target"] = s_k_tgt
            del snr_bhe

            # Variant (a) on KAAM BHE
            assert t_d_a is not None
            req_ka = [(0.0, 14400.0, False), (t_d_a - 792.0, t_d_a - 680.0, True)]
            if is_target and target_override["a"]["used_his_marked_times"]:
                req_ka.append((DGAR_MARKED_S - 792.0, DGAR_MARKED_S - 680.0, True))
            t_ka, snr_ka, _ = compute_median_energy_slice(t_bhe, y2_bhe, fs_bhe, req_ka)
            s_k_a, t_k_a = max_in_window(
                t_ka, snr_ka, t_d_a - 792.0, t_d_a - 680.0, closed=True
            )
            days_out["a"][date]["S_K"] = s_k_a
            days_out["a"][date]["t_K"] = t_k_a
            if is_target:
                if target_override["a"]["used_his_marked_times"]:
                    s_k_tgt_a, _ = max_in_window(
                        t_ka,
                        snr_ka,
                        DGAR_MARKED_S - 792.0,
                        DGAR_MARKED_S - 680.0,
                        closed=True,
                    )
                else:
                    s_k_tgt_a = s_k_a
                target_override["a"]["S_K_target"] = s_k_tgt_a
            del y2_bhe, t_ka, snr_ka

            # Variant (b) on KAAM BHE, BHN, BHZ (5-8 Hz)
            if has_dgar_all3 and has_kaam_all3:
                k_times = [t_bhe]
                k_es = [e_bhe]
                k_bs = [b_bhe]
                k_fs = [fs_bhe]
                for ch in KAAM_CHANNELS[1:]:
                    tc, xc, fc = kaam_raw[ch]
                    y2c = filter_y2(xc, 5.0, 8.0, fc, cache)
                    ec, bc = compute_main_energy_and_bg(tc, y2c, fc)
                    k_times.append(tc)
                    k_es.append(ec)
                    k_bs.append(bc)
                    k_fs.append(fc)
                t_kb, snr_kb = combine_three_components(k_times, k_es, k_bs, k_fs)
                assert t_d_b is not None
                s_k_b, t_k_b = max_in_window(
                    t_kb, snr_kb, t_d_b - 792.0, t_d_b - 680.0, closed=True
                )
                days_out["b"][date]["S_K"] = s_k_b
                days_out["b"][date]["t_K"] = t_k_b
                if is_target:
                    if target_override["b"]["used_his_marked_times"]:
                        s_k_tgt_b, _ = max_in_window(
                            t_kb,
                            snr_kb,
                            DGAR_MARKED_S - 792.0,
                            DGAR_MARKED_S - 680.0,
                            closed=True,
                        )
                    else:
                        s_k_tgt_b = s_k_b
                    target_override["b"]["S_K_target"] = s_k_tgt_b
                del k_times, k_es, t_kb, snr_kb
            del e_bhe

        # --- B4: KAAM (all 3, 2-8 Hz) and MNC (HHZ, 2-8 Hz) ---
        b4_kaam_val: float | None = None
        if has_kaam_all3:
            k_times = []
            k_es = []
            k_bs = []
            k_fs = []
            for ch in KAAM_CHANNELS:
                tc, xc, fc = kaam_raw[ch]
                y2c = filter_y2(xc, 2.0, 8.0, fc, cache)
                ec, bc = compute_main_energy_and_bg(tc, y2c, fc)
                k_times.append(tc)
                k_es.append(ec)
                k_bs.append(bc)
                k_fs.append(fc)
            t_k28, snr_k28 = combine_three_components(k_times, k_es, k_bs, k_fs)
            w_lo, w_hi = b4_windows["KAAM"]
            b4_kaam_val, _ = max_in_window(t_k28, snr_k28, w_lo, w_hi, closed=True)
            del k_times, k_es, t_k28, snr_k28
        kaam_raw.clear()

        b4_mnc_val: float | None = None
        if has_mnc:
            meta_m = index[(MNC_CHANNEL, date)]
            tm, xm = load_channel_raw(MNC_CHANNEL, date, meta_m)
            y2m = filter_y2(xm, 2.0, 8.0, meta_m["fs"], cache)
            del xm
            em, bm = compute_main_energy_and_bg(tm, y2m, meta_m["fs"])
            del y2m
            snr_m = em / bm
            w_lo, w_hi = b4_windows["MNC"]
            b4_mnc_val, _ = max_in_window(tm, snr_m, w_lo, w_hi, closed=True)
            del tm, em, snr_m

        if b4_kaam_val is not None or b4_mnc_val is not None:
            b4_days[date] = {"KAAM": b4_kaam_val, "MNC": b4_mnc_val}

    # --- p-values for main, a, b ---
    target_out: dict[str, dict[str, Any]] = {}
    for det in ("main", "a", "b"):
        info = target_override[det]
        s_d_tgt = info["S_D_target"]
        s_k_tgt = info["S_K_target"]

        base_d = [v for dt, v in days_out[det].items() if dt != TARGET_DATE]
        base_k = [v for v in base_d if v["S_K"] is not None]

        n_d = len(base_d)
        k_d = sum(1 for v in base_d if v["S_D"] >= s_d_tgt)
        p_d = (k_d + 1) / (n_d + 1)

        n_k = len(base_k)
        k_k = sum(1 for v in base_k if v["S_K"] >= s_k_tgt)
        p_k = (k_k + 1) / (n_k + 1)

        n_j = n_k
        k_j = sum(1 for v in base_k if v["S_D"] >= s_d_tgt and v["S_K"] >= s_k_tgt)
        p_j = (k_j + 1) / (n_j + 1)

        target_out[det] = {
            "used_his_marked_times": info["used_his_marked_times"],
            "S_D_target": s_d_tgt,
            "S_K_target": s_k_tgt,
            "p_D": p_d,
            "n_D": n_d,
            "p_K": p_k,
            "n_K": n_k,
            "p_J": p_j,
            "n_J": n_j,
        }

    # --- B4 p-values ---
    b4_out: dict[str, dict[str, Any]] = {}
    for sta in ("KAAM", "MNC"):
        tgt_val = b4_days[TARGET_DATE][sta]
        assert tgt_val is not None
        base_vals = [
            v[sta]
            for dt, v in b4_days.items()
            if dt != TARGET_DATE and v[sta] is not None
        ]
        n_s = len(base_vals)
        k_s = sum(1 for val in base_vals if val >= tgt_val)
        p_s = (k_s + 1) / (n_s + 1)
        w_lo, w_hi = b4_windows[sta]
        b4_out[sta] = {
            "window": [w_lo, w_hi],
            "target": tgt_val,
            "p": p_s,
            "n": n_s,
        }

    # --- B5 ---
    b5_rows, b5_lats = compute_b5(points)

    # --- Verdicts for Part B ---
    assert l_target is not None
    if (
        target_out["main"]["p_D"] <= 0.02
        and target_out["a"]["p_D"] <= 0.02
        and target_out["b"]["p_D"] <= 0.02
    ):
        v1 = "unusual"
    elif target_out["main"]["p_D"] > 0.10:
        v1 = "ordinary"
    else:
        v1 = "somewhat unusual"

    if (
        target_out["main"]["p_K"] <= 0.05
        and target_out["a"]["p_K"] <= 0.05
        and target_out["b"]["p_K"] <= 0.05
        and l_target <= 0.05
    ):
        v2 = "better than chance"
    else:
        v2 = "no better than chance"

    if b4_out["KAAM"]["p"] <= 0.05 or b4_out["MNC"]["p"] <= 0.05:
        v3 = "corroborated"
    else:
        v3 = "not corroborated"

    if v1 != "ordinary" and v2 == "better than chance" and v3 == "corroborated":
        overall = "supports"
    elif v2 == "no better than chance" and v3 == "not corroborated":
        overall = "no support"
    else:
        overall = "mixed"

    return {
        "days": days_out,
        "L": l_out,
        "target": target_out,
        "L_target": l_target,
        "b4": b4_out,
        "b4_days": b4_days,
        "b5": b5_rows,
        "b5_latitudes": b5_lats,
        "verdicts": {
            "V1": v1,
            "V2": v2,
            "V3": v3,
            "overall": overall,
        },
    }


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python replicate.py OUTDIR")
    outdir = Path(sys.argv[1])
    outdir.mkdir(parents=True, exist_ok=True)

    points = build_trial_points()
    part_a = run_part_a(points)
    part_b = run_part_b(points)

    summary = round_output({"partA": part_a, "partB": part_b})
    with (outdir / "summary.json").open("w", encoding="utf-8") as fh:
        json.dump(summary, fh, indent=2, allow_nan=False)
        fh.write("\n")

    print(f"Part A: {part_a['verdict']}")
    vb = part_b["verdicts"]
    print(f"Part B: V1={vb['V1']}, V2={vb['V2']}, V3={vb['V3']}, overall={vb['overall']}")


if __name__ == "__main__":
    main()
