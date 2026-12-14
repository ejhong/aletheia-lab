"""Exploratory, after the result: raw-record health per channel-day (share of repeated consecutive samples, size)."""
import json, sys
sys.path.insert(0, "analysis")
import numpy as np, lib
idx = lib.read_index()
dates = sorted({d for (c, d) in idx})
out = {}
for cid in ("II.DGAR.10.BH1", "II.DGAR.10.BH2", "II.DGAR.10.BHZ", "GE.KAAM..BHE", "GE.KAAM..BHN", "GE.KAAM..BHZ",
            "IN.MNC..HHZ", "II.PALK.10.BHZ", "GE.HALK..BHZ", "GE.MALK..BHZ"):
    rows = []
    for d in dates:
        ch = lib.Channel(cid, d, idx)
        if not ch.ok:
            continue
        t = ch.t(); m = (t >= 0) & (t < 14400); x = ch.x[m]
        dev = np.abs(x - np.median(x))
        rows.append((d, float(np.mean(np.diff(x) == 0)), float(np.median(dev)), float(dev.max())))
    out[cid] = rows
    rep = np.array([r[1] for r in rows]); med = np.array([r[2] for r in rows]); mx = np.array([r[3] for r in rows])
    ratio = mx / np.maximum(med, 1)
    bad = [r[0] for r, rr, q in zip(rows, rep, ratio) if rr > 0.05 or q > 1e4]
    print(f"{cid:16s} days {len(rows):3d}  repeat share median {np.median(rep):.4f} max {rep.max():.3f}  "
          f"max/median ratio median {np.median(ratio):.0f} max {ratio.max():.0f}  suspect days {len(bad)} {bad[:12]}")
json.dump(out, open(sys.argv[1], "w"))
