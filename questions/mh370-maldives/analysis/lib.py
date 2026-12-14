"""Shared functions for the MH370 Maldives question: reading the standard tables, the signal processing of the
protocol (steps 2-6), and geometry. Imported by seismic.py, inmarsat.py and the tests."""
import datetime as dt
import math
import pathlib

import numpy as np
from scipy.ndimage import median_filter
from scipy.signal import butter, sosfiltfilt
from scipy.signal.windows import tukey

Q = pathlib.Path(__file__).resolve().parent.parent
STD = Q / "data" / "standard"
R_SPHERE = 6371.0
C_KM_PER_US = 299792.458e-6  # km per microsecond

# ---------------------------------------------------------------- standard tables


def read_index():
    rows = {}
    for line in (STD / "index.tsv").read_text().splitlines()[1:]:
        f = line.split("\t")
        rows[(f[0], f[1])] = {"fs": float(f[2]) if f[2] else None, "start": f[3], "n": int(f[4]), "complete": f[5] == "1"}
    return rows


def parse_utc(s):
    """ISO time from the index (may carry a trailing 'Z' or microseconds) -> naive UTC datetime."""
    s = s.rstrip("Z")
    return dt.datetime.fromisoformat(s)


class Channel:
    """One channel-day: samples (float64), sampling rate, and the UTC time of the first sample."""

    def __init__(self, cid, date, index=None):
        index = index or read_index()
        row = index.get((cid, date))
        self.ok = bool(row and row["complete"])
        if not self.ok:
            return
        self.fs = row["fs"]
        self.start = parse_utc(row["start"])
        self.x = np.load(STD / cid / f"{date}.npy").astype(np.float64)
        self.day0 = dt.datetime.fromisoformat(date)  # 00:00 UTC of the analysis day

    def t(self):
        """Seconds after 00:00 UTC of the analysis day, for every sample."""
        off = (self.start - self.day0).total_seconds()
        return off + np.arange(len(self.x)) / self.fs


# ---------------------------------------------------------------- signal processing (protocol steps 2-6)


def bandpass(x, fs, f1, f2):
    """Steps 2-3: demean, Tukey window (alpha 0.02), 4th-order Butterworth band-pass applied forward and backward."""
    y = (x - x.mean()) * tukey(len(x), alpha=0.02)
    sos = butter(4, [f1, f2], btype="bandpass", fs=fs, output="sos")
    return sosfiltfilt(sos, y)


def odd_window(sec, fs):
    n = int(round(sec * fs))
    return n + 1 if n % 2 == 0 else n


def energy_mean(y2, fs, sec=5.0):
    """Step 4: centred running mean of y^2 over `sec` seconds; the window is cut short at the ends."""
    n = odd_window(sec, fs)
    h = n // 2
    cs = np.concatenate([[0.0], np.cumsum(y2)])
    i = np.arange(len(y2))
    lo = np.maximum(i - h, 0)
    hi = np.minimum(i + h, len(y2) - 1)
    return (cs[hi + 1] - cs[lo]) / (hi - lo + 1)


def energy_median(y2, fs, sec=10.0):
    """Variant (a): centred running median of y^2 over `sec` seconds (scipy mode 'nearest' at the ends)."""
    return median_filter(y2, size=odd_window(sec, fs), mode="nearest")


def snr(t, e):
    """Steps 5-6: energy divided by its median over [00:00, 04:00)."""
    m = (t >= 0.0) & (t < 4 * 3600.0)
    return e / np.median(e[m])


def peak(t, s, lo, hi, hi_inclusive=False):
    """Largest value of s for lo <= t < hi (or <= hi); returns (value, time) of the first maximum, or (nan, nan)."""
    m = (t >= lo) & ((t <= hi) if hi_inclusive else (t < hi))
    if not m.any():
        return float("nan"), float("nan")
    idx = np.flatnonzero(m)
    k = idx[np.argmax(s[idx])]
    return float(s[k]), float(t[k])


# ---------------------------------------------------------------- geometry

WGS84_A = 6378.137
WGS84_F = 1 / 298.257223563
WGS84_E2 = WGS84_F * (2 - WGS84_F)


def ecef(lat, lon, h=0.0):
    """Geodetic latitude/longitude (degrees, arrays allowed) and height (km) on WGS84 -> ECEF km (x, y, z)."""
    la, lo = np.radians(lat), np.radians(lon)
    n = WGS84_A / np.sqrt(1 - WGS84_E2 * np.sin(la) ** 2)
    return np.stack([(n + h) * np.cos(la) * np.cos(lo), (n + h) * np.cos(la) * np.sin(lo),
                     (n * (1 - WGS84_E2) + h) * np.sin(la)], axis=-1)


def gc_dist(lat1, lon1, lat2, lon2):
    """Great-circle distance in km on a sphere of radius 6371.0 km (haversine)."""
    p1, p2 = np.radians(lat1), np.radians(lat2)
    dp, dl = p2 - p1, np.radians(lon2) - np.radians(lon1)
    a = np.sin(dp / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(dl / 2) ** 2
    return 2 * R_SPHERE * np.arcsin(np.sqrt(np.clip(a, 0, 1)))


def destination(lat, lon, bearing_deg, dist_km):
    """Point reached from (lat, lon) along a great circle with the given initial bearing and distance (sphere)."""
    p1, l1 = math.radians(lat), math.radians(lon)
    b = np.radians(bearing_deg)
    d = np.asarray(dist_km, dtype=float) / R_SPHERE
    p2 = np.arcsin(np.sin(p1) * np.cos(d) + np.cos(p1) * np.sin(d) * np.cos(b))
    l2 = l1 + np.arctan2(np.sin(b) * np.sin(d) * np.cos(p1), np.cos(d) - np.sin(p1) * np.sin(p2))
    return np.degrees(p2), (np.degrees(l2) + 540.0) % 360.0 - 180.0


K = (2.6711, 72.89345)  # Kudahuvadhoo (English Wikipedia, retrieved 2026-12-14)
TRIAL = {"K": K}
for _name, (_b, _d) in {"P1": (285.0, 22.0), "P2": (285.0, 40.0), "P3": (290.0, 40.0)}.items():
    _la, _lo = destination(K[0], K[1], _b, _d)
    TRIAL[_name] = (float(_la), float(_lo))

# Station coordinates from the FDSN station services (retrieved 2026-12-14).
STATIONS = {"DGAR": (-7.4121, 72.4525), "KAAM": (0.49264, 72.99486), "MNC": (8.281517, 73.059799),
            "HMDM": (6.77314, 73.182159), "PALK": (7.2728, 80.7022), "HALK": (6.0877, 80.6806), "MALK": (8.39682, 80.54254)}


# ---------------------------------------------------------------- detector variants

WIN = 4 * 3600.0


def snr_single(ch, f1, f2, mode="mean"):
    """Main detector (mode 'mean': 5-s mean of y^2) or variant (a) (mode 'median': 10-s median of y^2).
    Returns (t, snr, e)."""
    y2 = bandpass(ch.x, ch.fs, f1, f2) ** 2
    e = energy_mean(y2, ch.fs, 5.0) if mode == "mean" else energy_median(y2, ch.fs, 10.0)
    t = ch.t()
    return t, snr(t, e), e


def snr_three(chs, f1, f2):
    """Variant (b): sum over components of E_c / b_c, divided by the median of that sum over [00:00, 04:00).
    Returns (t, snr) or None if the components' sample times do not line up."""
    first = chs[0]
    total = None
    for ch in chs:
        if ch.fs != first.fs or abs((ch.start - first.start).total_seconds()) >= 0.5 / first.fs or len(ch.x) != len(first.x):
            return None
        e = energy_mean(bandpass(ch.x, ch.fs, f1, f2) ** 2, ch.fs, 5.0)
        t = ch.t()
        m = (t >= 0.0) & (t < WIN)
        e = e / np.median(e[m])
        total = e if total is None else total + e
    t = first.t()
    return t, snr(t, total)


def per_second(t, e):
    """E at the sample nearest each whole second within the span. Returns (seconds, values)."""
    fs = 1.0 / (t[1] - t[0])
    ks = np.arange(math.ceil(t[0]), math.floor(t[-1]) + 1)
    idx = np.clip(np.rint((ks - t[0]) * fs).astype(int), 0, len(t) - 1)
    return ks.astype(float), e[idx]


UNTAPERED = (-1320.0, 14520.0)   # 23:38:00 to 04:02:00: the span less its tapered ends


def local_snr(t, e, k_lo, k_hi, chunk=2000):
    """Variant (f): at whole seconds k in [k_lo, k_hi), E(k) divided by the median of E over seconds k-900..k-61 and
    k+61..k+900 that lie within 23:38:00-04:02:00. Returns (seconds, snr)."""
    ks, e_all = per_second(t, e)
    e1 = np.where((ks >= UNTAPERED[0]) & (ks <= UNTAPERED[1]), e_all, np.nan)
    pad = np.full(900, np.nan)
    ep = np.concatenate([pad, e1, pad])
    sel = np.flatnonzero((ks >= k_lo) & (ks < k_hi))
    out = np.empty(len(sel))
    for a in range(0, len(sel), chunk):
        rows = sel[a:a + chunk]
        offs = np.concatenate([np.arange(-900, -60), np.arange(61, 901)])
        side = ep[rows[:, None] + 900 + offs[None, :]]
        if np.isnan(side).any():
            med = np.nanmedian(side, axis=1)
        else:
            med = np.median(side, axis=1)
        out[a:a + chunk] = e_all[rows] / med
    return ks[sel], out


def half_peak_duration(t, s, tp):
    """Length (s) of the unbroken stretch around the sample at time tp where s >= half its value there."""
    i = int(np.argmin(np.abs(t - tp)))
    half = s[i] / 2.0
    lo = i
    while lo > 0 and s[lo - 1] >= half:
        lo -= 1
    hi = i
    while hi < len(s) - 1 and s[hi + 1] >= half:
        hi += 1
    return (hi - lo + 1) * (t[1] - t[0])


def max_autocorr(t, e, tp, half_width=900, min_lag=5, max_lag=120):
    """Largest autocorrelation of E (at whole seconds, mean removed) at lags from the first lag where it falls below
    zero (but at least min_lag s) up to max_lag s, over tp +/- half_width s cut to 23:38:00-04:02:00. A high value
    marks regularly repeated pulses. NaN if the autocorrelation does not fall below zero by max_lag."""
    ks, e1 = per_second(t, e)
    x = e1[(ks >= max(tp - half_width, UNTAPERED[0])) & (ks <= min(tp + half_width, UNTAPERED[1]))]
    x = x - x.mean()
    den = float(np.sum(x * x))
    acf = np.array([1.0] + [float(np.sum(x[:-L] * x[L:])) / den for L in range(1, max_lag + 1)])
    neg = np.flatnonzero(acf < 0)
    if len(neg) == 0:
        return float("nan")
    start = max(min_lag, int(neg[0]))
    return float(acf[start:].max())
