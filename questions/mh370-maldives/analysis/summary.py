#!/usr/bin/env python3
"""Gather results/inmarsat.json and results/seismic_summary.json into results/summary.json, in the format the
replication writes (replication/FORMAT.md), so the two can be compared.

    .venv/bin/python -I analysis/summary.py
"""
import json
import pathlib

Q = pathlib.Path(__file__).resolve().parent.parent
R = Q / "results"
A = json.loads((R / "inmarsat.json").read_text())
S = json.loads((R / "seismic_summary.json").read_text())


def r4(x):
    if isinstance(x, float):
        return round(x, 4)
    if isinstance(x, dict):
        return {k: r4(v) for k, v in x.items()}
    if isinstance(x, list):
        return [r4(v) for v in x]
    return x


s = S["summary"]
days = {v: {d: {k: r[v].get(k) for k in ("S_D", "t_D", "S_K", "t_K")} for d, r in S["days"].items() if v in r}
        for v in ("main", "a", "b")}
target = {v: {k: s[v].get(k) for k in ("used_his_marked_times", "S_D_target", "S_K_target", "p_D", "n_D", "p_K", "n_K", "p_J", "n_J")}
          for v in ("main", "a", "b")}
out = {
    "partA": {
        "A1": {k: A["A1"][k] for k in ("n", "mean_us", "sd_us", "min_us", "max_us")},
        "A2": [{k: x[k] for k in ("point", "height_km", "time_utc", "predicted_us", "residual_us")} for x in A["A2"]],
        "A3": [{k: x[k] for k in ("time_utc", "height_km", "min_km")} for x in A["A3"]],
        "A4": [{k: x[k] for k in ("from_utc", "arrive_utc", "min_abs_residual_us", "end_point")} for x in A["A4"]],
        "verdict": A["verdict"],
    },
    "partB": {
        "days": days,
        "L": {d: r["main"].get("L") for d, r in S["days"].items() if "main" in r},
        "target": target,
        "L_target": s["main"]["L_target"],
        "b4": {st: {"window": v["window"], "target": v.get("target"), "p": v.get("p"), "n": v.get("n")} for st, v in s["b4"].items()},
        "b4_days": S["b4_days"],
        "b5": [{k: x[k] for k in ("origin", "v_water", "v_crust", "interval_s")} for x in S["b5"]["rows"]],
        "b5_latitudes": [{k: x[k] for k in ("v_water", "v_crust", "lat_for_756s")} for x in S["b5"]["latitude_fits"]],
        "verdicts": {k: s["verdicts"][k] for k in ("V1", "V2", "V3", "overall")},
    },
}
(R / "summary.json").write_text(json.dumps(r4(out), indent=1) + "\n")
print("Part A:", out["partA"]["verdict"], "| Part B:", out["partB"]["verdicts"])
