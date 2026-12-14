"""Exploratory, written after the locked result was seen. Not evidence for the verdict.

Minicoy's record (IN.MNC..HHZ) is broken on many days of the period: stuck values with spikes of tens of millions of
counts. The day's largest deviation from its median, in raw counts, falls in two groups with nothing between:
at most about 330,000 (13 days, 8 March among them) or 25-33 million (24 days). Any cut in that gap gives the same
split; 1 million is used. The B4 and crustal Minicoy comparisons are then repeated on the first group only.

    .venv/bin/python -I explore/minicoy-health/health.py explore/minicoy-health/health.json   # raw-record health, all channels
    .venv/bin/python -I explore/minicoy-health/minicoy_sound_days.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
Q = HERE.parent.parent
sys.path.insert(0, str(Q / "analysis"))
import lib  # noqa: E402
import seismic  # noqa: E402

H = {d: (rep, med, mx) for d, rep, med, mx in json.load(open(HERE / "health.json"))["IN.MNC..HHZ"]}
CUT = 1.0e6
sound = sorted(d for d, (rep, med, mx) in H.items() if mx <= CUT)
broken = sorted(d for d, (rep, med, mx) in H.items() if mx > CUT)
gap = (max(H[d][2] for d in sound), min(H[d][2] for d in broken))

idx = lib.read_index()
b4, crust = {}, {}
for d in sorted(H):
    ch = lib.Channel("IN.MNC..HHZ", d, idx)
    t, s, _ = lib.snr_single(ch, 2, 8)
    b4[d] = seismic.pk(t, s, *seismic.B4_WIN["MNC"])[0]
    t, s, _ = lib.snr_single(ch, 5, 8)
    crust[d] = seismic.pk(t, s, *seismic.CRUST_WIN["MNC"])[0]


def p_of(values, days):
    target = values["2014-03-08"]
    base = {d: values[d] for d in days if d != "2014-03-08"}
    k = sum(v >= target for v in base.values())
    return {"target": target, "n": len(base), "k": k, "p": (k + 1) / (len(base) + 1),
            "smallest_possible_p": 1 / (len(base) + 1),
            "days_at_least_as_large": {d: v for d, v in sorted(base.items()) if v >= target}}


out = {"cut_counts": CUT, "largest_sound_and_smallest_broken": gap, "sound_days": sound, "broken_days": broken,
       "b4_all": p_of(b4, sorted(H)), "b4_sound": p_of(b4, sound), "crust_all": p_of(crust, sorted(H)),
       "crust_sound": p_of(crust, sound), "b4_values_broken_days": {d: b4[d] for d in broken}}
(HERE / "minicoy_sound_days.json").write_text(json.dumps(out, indent=1) + "\n")
for k in ("b4_all", "b4_sound", "crust_all", "crust_sound"):
    v = out[k]
    print(f"{k:12s} 8 March {v['target']:.4f}  n {v['n']:2d}  k {v['k']:2d}  p {v['p']:.3f}  (smallest possible {v['smallest_possible_p']:.3f})  "
          f"larger: {', '.join(f'{d} {x:.3g}' for d, x in v['days_at_least_as_large'].items())}")
print("gap in raw size (counts):", gap, "| sound:", len(sound), "broken:", len(broken))
