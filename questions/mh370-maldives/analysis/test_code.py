#!/usr/bin/env python3
"""Checks of the code on synthetic inputs only (no 8 March data, no in-flight timing values).

    .venv/bin/python -I analysis/test_code.py
"""
import math
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import inmarsat  # noqa: E402
import lib  # noqa: E402

fails = 0


def check(name, ok, detail=""):
    global fails
    fails += not ok
    print(("ok   " if ok else "FAIL ") + name + (f"  ({detail})" if detail else ""))


# Geometry: destination and great-circle distance agree; WGS84 conversion.
rng = np.random.default_rng(1)
for _ in range(5):
    b, d = rng.uniform(0, 360), rng.uniform(1, 5000)
    la, lo = lib.destination(lib.K[0], lib.K[1], b, d)
    check(f"distance round trip {d:.0f} km at {b:.0f} deg", abs(float(lib.gc_dist(lib.K[0], lib.K[1], la, lo)) - d) < 1e-6)
p = lib.ecef(0.0, 90.0, 0.0)
check("ecef on the equator at 90E", np.allclose(p, [0, 6378.137, 0], atol=1e-6))
p = lib.ecef(90.0, 0.0, 0.0)
check("ecef at the north pole", abs(p[2] - 6356.752314) < 1e-3, f"{p[2]:.4f}")
check("trial points", all(abs(float(lib.gc_dist(*lib.K, *lib.TRIAL[k])) - d) < 1e-6 for k, d in (("P1", 22), ("P2", 40), ("P3", 40))))

# Energy: running mean matches a direct calculation, ends cut short.
y2 = rng.random(1001)
e = lib.energy_mean(y2, fs=20.0, sec=5.0)   # 101-sample window
direct = np.array([y2[max(0, i - 50):i + 51].mean() for i in range(len(y2))])
check("running mean", np.allclose(e, direct))
check("odd windows", lib.odd_window(5, 20) == 101 and lib.odd_window(5, 40) == 201 and lib.odd_window(10, 100) == 1001)
m = lib.energy_median(y2, fs=20.0, sec=10.0)
check("running median (interior)", np.allclose(m[200:800], [np.median(y2[i - 100:i + 101]) for i in range(200, 800)]))

# Detector: a synthetic 2-5 Hz burst in noise is found at its time.
fs = 40.0
t = -1500.0 + np.arange(int(16200 * fs) + 1) / fs
x = rng.standard_normal(len(t))
burst_t = 5000.0
w = np.exp(-0.5 * ((t - burst_t) / 4.0) ** 2) * np.sin(2 * math.pi * 3.0 * t)
s = lib.snr(t, lib.energy_mean(lib.bandpass(x + 6 * w, fs, 2, 5) ** 2, fs))
val, tt = lib.peak(t, s, 0.0, 14400.0)
check("burst found", abs(tt - burst_t) < 3.0, f"peak {val:.1f} at {tt:.1f} s")
s0 = lib.snr(t, lib.energy_mean(lib.bandpass(x, fs, 2, 5) ** 2, fs))
check("noise background near 1", abs(float(np.median(s0[(t >= 0) & (t < 14400)])) - 1.0) < 1e-12)
check("peak window ends", lib.peak(t, s, 10.0, 10.0)[0] != lib.peak(t, s, 10.0, 10.0)[0]
      and not math.isnan(lib.peak(t, s, 10.0, 10.0, hi_inclusive=True)[0]))

# Timing: a synthetic satellite and ground station (not the published ones).
lon_sat = 64.5
sat = np.array([42164.0 * math.cos(math.radians(lon_sat)), 42164.0 * math.sin(math.radians(lon_sat)), 500.0])
T = {"terminal": {"GES_Perth": lib.ecef(-31.8, 115.9, 0.0)}, "t4": [(0.0, sat, np.zeros(3))], "t2": [], "ground": [], "flight": []}
G = T["terminal"]["GES_Perth"]
la, lo = lib.destination(lib.K[0], lib.K[1], 180.0, 3000.0)   # far from the synthetic sub-satellite point
meas = float(inmarsat.bto(sat, G, lib.ecef(la, lo, 0.0), -495679.0))
rd, ring = inmarsat.ring_distance(T, 0.0, meas, 0.0)
on_180 = [r for r in ring if r[0] == 180.0][0]
check("ring crossing on the synthetic bearing", abs(on_180[1] - 3000.0) <= 1.0, f"{on_180[1]} km")
check("ring minimum no larger, and beyond 1500 km", 1500.0 < rd["min_km"] <= 3000.0, f"{rd['min_km']} km at {rd['bearing_deg']} deg")
r = inmarsat.reach(T, 0.0, meas, 29.0, "2014-03-07T03:30:00")  # reach 3500 km: the synthetic point is inside
check("reach finds the synthetic point", r["min_abs_residual_us"] < 40.0, f"{r['min_abs_residual_us']:.1f} us")
r = inmarsat.reach(T, 0.0, meas, 29.0, "2014-03-07T01:30:00")  # reach 1500 km: the ring is out of reach
check("reach excludes a far ring", r["min_abs_residual_us"] > 290.0, f"{r['min_abs_residual_us']:.1f} us")
r = inmarsat.reach(T, 0.0, meas, 29.0, "2014-03-07T01:30:09")  # reach 1502.5 km: the best point is on the edge, at D
check("reach grid ends at D itself", abs(r["distance_km"] - 1502.5) < 1e-9 and abs(r["reach_km"] - 1502.5) < 1e-9, f"{r['distance_km']} km")
check("verdict rule", inmarsat.verdict(87.0) == "compatible" and inmarsat.verdict(88.0) == "strained"
      and inmarsat.verdict(290.0) == "strained" and inmarsat.verdict(290.1) == "incompatible")

print("ALL PASS" if not fails else f"{fails} FAILED")
sys.exit(1 if fails else 0)
