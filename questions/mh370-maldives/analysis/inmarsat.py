#!/usr/bin/env python3
"""Part A of protocol.md: could MH370 have reached Kudahuvadhoo, given Inmarsat's published timing (BTO) values?

    .venv/bin/python -I analysis/inmarsat.py [OUTDIR]       # default results/; writes inmarsat.json, inmarsat_rings.tsv

Reads analysis/inmarsat_tables.tsv, transcribed from Ashton et al. (2015), Tables 2, 3, 4 and 6.
BTO = bias + 2 (|S - X| + |S - G|) / c, with S the satellite, X the aircraft, G the Perth ground station.
"""
import datetime as dt
import json
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lib  # noqa: E402

Q = lib.Q
BIAS_PAPER = -495679.0
H_CRUISE = 10.668              # km (35,000 ft)
HEIGHTS = (0.0, H_CRUISE)
SPEED_KMH = 1000.0
EPOCH = dt.datetime(2014, 3, 7)
ARRIVALS = {"01:15:00": "2014-03-08T01:15:00", "01:46:30": "2014-03-08T01:46:30"}
REACH_FROM = ("2014-03-08T00:11:00", "2014-03-08T00:19:29")
BEARINGS = np.arange(0.0, 360.0, 0.5)


def secs(s):
    return (dt.datetime.fromisoformat(s) - EPOCH).total_seconds()


def load(path=None):
    path = path or Q / "analysis" / "inmarsat_tables.tsv"
    T = {"terminal": {}, "t2": [], "t4": [], "ground": [], "flight": []}
    for line in pathlib.Path(path).read_text().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        f = line.split("\t")
        if f[0] == "terminal":
            T["terminal"][f[1]] = np.array([float(v) for v in f[2:5]])
        elif f[0] == "sat_t2":
            T["t2"].append((secs(f[1]), np.array([float(v) for v in f[2:5]])))
        elif f[0] == "sat_t4":
            T["t4"].append((secs(f[1]), np.array([float(v) for v in f[2:5]]), np.array([float(v) for v in f[5:8]])))
        elif f[0] == "ground":
            T["ground"].append((f[1], secs(f[1]), float(f[8])))
        elif f[0] == "flight":
            T["flight"].append((f[1], secs(f[1]), float(f[8]), 63.0 if "R600" in f[9] else 29.0))
    return T


def sat_t2(T, t):
    """Satellite position by linear interpolation in time between the rows of Table 2."""
    ts = np.array([r[0] for r in T["t2"]])
    P = np.array([r[1] for r in T["t2"]])
    return np.array([np.interp(t, ts, P[:, i]) for i in range(3)])


def sat_t4(T, t):
    """Satellite position from the nearest row of Table 4, moved on by its velocity."""
    t4, p, v = min(T["t4"], key=lambda r: abs(r[0] - t))
    return p + v * (t - t4)


def bto(S, G, X, bias):
    """Predicted BTO (us) for aircraft position(s) X (..., 3) in ECEF km."""
    return bias + 2.0 * (np.linalg.norm(np.asarray(X) - S, axis=-1) + np.linalg.norm(S - G)) / lib.C_KM_PER_US


def ring_distance(T, t, meas, h, bias=BIAS_PAPER, origin=lib.K, dmax=8000.0):
    """A3: smallest great-circle distance from `origin` to the set of positions whose predicted BTO equals `meas`.
    Along each bearing, the first 1-km step at which predicted - measured has changed sign from its value at 0 km."""
    G = T["terminal"]["GES_Perth"]
    S = sat_t4(T, t)
    d = np.arange(0.0, dmax + 0.5, 1.0)
    lat, lon = lib.destination(origin[0], origin[1], BEARINGS[:, None], d[None, :])
    f = bto(S, G, lib.ecef(lat, lon, h), bias) - meas
    s0 = np.sign(f[:, :1])
    crossed = (np.sign(f) != s0) | (f == 0)
    crossed[:, 0] = f[:, 0] == 0
    has = crossed.any(axis=1)
    j = np.argmax(crossed, axis=1)
    dist = np.where(has, d[j], np.nan)
    k = int(np.nanargmin(dist))
    ring = [(float(BEARINGS[i]), float(dist[i]), float(lat[i, j[i]]), float(lon[i, j[i]])) for i in range(len(BEARINGS)) if has[i]]
    return {"min_km": float(dist[k]), "bearing_deg": float(BEARINGS[k]), "lat": float(lat[k, j[k]]), "lon": float(lon[k, j[k]]),
            "bearings_without_crossing": int((~has).sum())}, ring


def reach(T, t, meas, sd, arrive, bias=BIAS_PAPER, origin=lib.K):
    """A4: smallest |measured - predicted| over positions within SPEED_KMH x (arrive - t) of origin."""
    G = T["terminal"]["GES_Perth"]
    S = sat_t4(T, t)
    D = SPEED_KMH * (secs(arrive) - t) / 3600.0
    d = np.arange(0.0, D, 5.0)
    d = np.append(d[d < D], D)   # multiples of 5 km below D, plus D itself
    lat, lon = lib.destination(origin[0], origin[1], BEARINGS[:, None], d[None, :])
    best = None
    for h in HEIGHTS:
        r = np.abs(meas - bto(S, G, lib.ecef(lat, lon, h), bias))
        i, j = np.unravel_index(int(np.argmin(r)), r.shape)
        if best is None or r[i, j] < best["min_abs_residual_us"]:
            best = {"min_abs_residual_us": float(r[i, j]), "in_sd": float(r[i, j] / sd), "bearing_deg": float(BEARINGS[i]),
                    "distance_km": float(d[j]), "height_km": h, "lat": float(lat[i, j]), "lon": float(lon[i, j])}
    best["reach_km"] = D
    return best


def verdict(r_us):
    return "incompatible" if r_us > 290.0 else "compatible" if r_us <= 87.0 else "strained"


def main():
    out = Q / (sys.argv[1] if len(sys.argv) > 1 else "results")
    out.mkdir(parents=True, exist_ok=True)
    T = load()
    G, X0 = T["terminal"]["GES_Perth"], T["terminal"]["AES_KLIA"]
    res = {"bias_paper_us": BIAS_PAPER}

    # A1
    b = np.array([m - bto(sat_t2(T, t), G, X0, 0.0) for _, t, m in T["ground"]])
    res["A1"] = {"n": len(b), "mean_us": float(b.mean()), "sd_us": float(b.std(ddof=1)), "min_us": float(b.min()),
                 "max_us": float(b.max()), "mean_minus_paper_us": float(b.mean() - BIAS_PAPER)}
    bias_ours = float(b.mean())

    # A2
    res["A2"] = []
    for name, (la, lo) in lib.TRIAL.items():
        for h in HEIGHTS:
            X = lib.ecef(la, lo, h)
            for when, t, m, sd in T["flight"]:
                p = float(bto(sat_t4(T, t), G, X, BIAS_PAPER))
                res["A2"].append({"point": name, "height_km": h, "time_utc": when, "measured_us": m, "predicted_us": round(p, 1),
                                  "residual_us": round(m - p, 1), "residual_sd": round((m - p) / sd, 1), "sd_us": sd})

    # A3
    res["A3"] = []
    rings = []
    for when, t, m, sd in T["flight"]:
        for h in HEIGHTS:
            rd, ring = ring_distance(T, t, m, h)
            rec = {"time_utc": when, "height_km": h, **rd}
            rec["speed_needed_kmh"] = {a: round(rd["min_km"] / ((secs(at) - t) / 3600.0), 1) for a, at in ARRIVALS.items()}
            res["A3"].append(rec)
            if h == 0.0:
                rings += [(when, *p) for p in ring]

    # A4
    res["A4"] = []
    for when, t, m, sd in T["flight"]:
        if when not in REACH_FROM:
            continue
        for a, at in ARRIVALS.items():
            per = {e: reach(T, t, m, sd, at, origin=lib.TRIAL[e]) for e in lib.TRIAL}
            e_best = min(per, key=lambda e: per[e]["min_abs_residual_us"])
            r = per[e_best]
            r_ours = min(reach(T, t, m, sd, at, bias=bias_ours, origin=lib.TRIAL[e])["min_abs_residual_us"] for e in lib.TRIAL)
            res["A4"].append({"from_utc": when, "arrive_utc": a, "end_point": e_best, **r,
                              "by_end_point_us": {e: per[e]["min_abs_residual_us"] for e in per},
                              "with_our_bias_us": r_ours, "change_with_our_bias_us": r_ours - r["min_abs_residual_us"],
                              "verdict_rule": verdict(r["min_abs_residual_us"])})
    main_case = next(x for x in res["A4"] if x["from_utc"] == "2014-03-08T00:11:00" and x["arrive_utc"] == "01:46:30")
    res["verdict"] = verdict(main_case["min_abs_residual_us"])
    res["verdict_basis"] = {"from_utc": "2014-03-08T00:11:00", "arrive_utc": "01:46:30",
                            "min_abs_residual_us": main_case["min_abs_residual_us"], "in_sd": main_case["in_sd"]}
    (out / "inmarsat.json").write_text(json.dumps(res, indent=1) + "\n")
    with open(out / "inmarsat_rings.tsv", "w") as f:
        f.write("time_utc\tbearing_from_K_deg\tdistance_km\tlat\tlon\n")
        for r in rings:
            f.write(f"{r[0]}\t{r[1]}\t{r[2]:.0f}\t{r[3]:.4f}\t{r[4]:.4f}\n")
    print(json.dumps({"A1": res["A1"], "verdict": res["verdict"], "basis": res["verdict_basis"]}, indent=1))


if __name__ == "__main__":
    main()
