#!/usr/bin/env python3
"""Compare a replication's summary.json with ours.   python3 replication/compare.py replication/work/google"""
import json
import math
import sys

ours = json.load(open("results/summary.json"))
theirs = json.load(open(sys.argv[1] + "/summary.json"))
notes = []


def close(a, b, abs_tol=0.0, rel_tol=0.0):
    if a is None or b is None:
        return a is None and b is None
    if isinstance(a, (bool, str)) or isinstance(b, (bool, str)):
        return a == b
    return math.isclose(float(a), float(b), rel_tol=rel_tol, abs_tol=abs_tol)


def cmp(label, a, b, **tol):
    if not close(a, b, **tol):
        notes.append(f"{label}: ours {a} / theirs {b}")


# Part A
oa, ta = ours["partA"], theirs["partA"]
for k in ("n", "mean_us", "sd_us", "min_us", "max_us"):
    cmp(f"A1 {k}", oa["A1"][k], ta["A1"].get(k), abs_tol=0.05)
key2 = lambda x: (x["point"], float(x["height_km"]), x["time_utc"])
t2 = {key2(x): x for x in ta["A2"]}
for x in oa["A2"]:
    cmp(f"A2 {key2(x)} residual", x["residual_us"], t2.get(key2(x), {}).get("residual_us"), abs_tol=0.5)
t3 = {(x["time_utc"], float(x["height_km"])): x for x in ta["A3"]}
for x in oa["A3"]:
    cmp(f"A3 {x['time_utc']} h={x['height_km']}", x["min_km"], t3.get((x["time_utc"], float(x["height_km"])), {}).get("min_km"), abs_tol=1.0)
t4 = {(x["from_utc"], x["arrive_utc"]): x for x in ta["A4"]}
for x in oa["A4"]:
    y = t4.get((x["from_utc"], x["arrive_utc"]), {})
    cmp(f"A4 {x['from_utc']} -> {x['arrive_utc']}", x["min_abs_residual_us"], y.get("min_abs_residual_us"), abs_tol=1.0)
    cmp(f"A4 {x['from_utc']} -> {x['arrive_utc']} end point", x["end_point"], y.get("end_point"))
cmp("A verdict", oa["verdict"], ta["verdict"])
nA = len(notes)

# Part B
ob, tb = ours["partB"], theirs["partB"]
ndiff = {}
for v in ("main", "a", "b"):
    od, td_ = ob["days"][v], tb.get("days", {}).get(v, {})
    before = len(notes)
    for d, x in od.items():
        y = td_.get(d)
        if y is None:
            notes.append(f"{v} {d}: missing from theirs")
            continue
        for k in ("S_D", "S_K"):
            cmp(f"{v} {d} {k}", x[k], y.get(k), rel_tol=1e-3)
        for k in ("t_D", "t_K"):
            cmp(f"{v} {d} {k}", x[k], y.get(k), abs_tol=0.1)
    extra = sorted(set(td_) - set(od))
    if extra:
        notes.append(f"{v}: days only in theirs: {extra}")
    ndiff[v] = len(notes) - before
for d, x in ob["L"].items():
    cmp(f"L {d}", x, tb.get("L", {}).get(d), abs_tol=1e-6)
for v in ("main", "a", "b"):
    for k, x in ob["target"][v].items():
        tol = {"rel_tol": 1e-3} if k.startswith("S_") else {"abs_tol": 1e-9}
        cmp(f"target {v} {k}", x, tb.get("target", {}).get(v, {}).get(k), **tol)
cmp("L_target", ob["L_target"], tb.get("L_target"), abs_tol=1e-6)
for st, x in ob["b4"].items():
    y = tb.get("b4", {}).get(st, {})
    for i in (0, 1):
        cmp(f"b4 {st} window[{i}]", x["window"][i], (y.get("window") or [None, None])[i], abs_tol=0.5)
    cmp(f"b4 {st} target", x["target"], y.get("target"), rel_tol=1e-3)
    cmp(f"b4 {st} p", x["p"], y.get("p"), abs_tol=1e-9)
bd = 0
for d, x in ob["b4_days"].items():
    for st in ("KAAM", "MNC"):
        before = len(notes)
        cmp(f"b4 {d} {st}", x.get(st), tb.get("b4_days", {}).get(d, {}).get(st), rel_tol=1e-3)
        bd += len(notes) > before
t5 = {(x["origin"], float(x["v_water"]), float(x["v_crust"])): x for x in tb.get("b5", [])}
for x in ob["b5"]:
    k = (x["origin"], float(x["v_water"]), float(x["v_crust"]))
    cmp(f"b5 {k}", x["interval_s"], t5.get(k, {}).get("interval_s"), abs_tol=0.5)
t6 = {(float(x["v_water"]), float(x["v_crust"])): x for x in tb.get("b5_latitudes", [])}
for x in ob["b5_latitudes"]:
    k = (float(x["v_water"]), float(x["v_crust"]))
    cmp(f"b5 latitude {k}", x["lat_for_756s"], t6.get(k, {}).get("lat_for_756s"), abs_tol=0.0015)
for k, x in ob["verdicts"].items():
    cmp(f"verdict {k}", x, tb.get("verdicts", {}).get(k))

print(f"Part A differences: {nA}; Part B differences: {len(notes) - nA} "
      f"(day-level: main {ndiff['main']}, a {ndiff['a']}, b {ndiff['b']}; B4 day values {bd})")
for n in notes[:100]:
    print("  " + n)
print("ALL AGREE" if not notes else f"{len(notes)} differences")
