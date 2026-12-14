#!/usr/bin/env python3
"""Convert the downloaded miniSEED files into the standard tables the analysis (and the replication) read.

    .venv/bin/python -I analysis/preprocess.py        # run from questions/mh370-maldives/

For each station, channel and day: merge the segments, find the longest gap inside 23:35:00 (day before) to
04:05:00, fill gaps of 1.0 s or less by straight-line interpolation, trim to that span and write
data/standard/<NET.STA.LOC.CHA>/<YYYY-MM-DD>.npy (float32 counts). data/standard/index.tsv lists every channel-day
with its sampling rate, the UTC time of its first sample, the number of samples, whether it is complete (protocol,
step 1) and the longest gap. Incomplete channel-days get an index line but no array.
"""
import datetime as dt
import pathlib
import warnings

import numpy as np
from obspy import UTCDateTime, read

warnings.filterwarnings("ignore")
Q = pathlib.Path(__file__).resolve().parent.parent
RAW = Q / "data" / "raw"
STD = Q / "data" / "standard"
CHANNELS = {"II.DGAR": ["10.BH1", "10.BH2", "10.BHZ"], "GE.KAAM": [".BHE", ".BHN", ".BHZ"], "IN.MNC": [".HHZ"],
            "II.PALK": ["10.BHZ"], "GE.HALK": [".BHZ"], "GE.MALK": [".BHZ"], "GE.HMDM": [".BHZ"]}
FIRST, LAST = dt.date(2014, 1, 22), dt.date(2014, 4, 22)
MAX_GAP = 1.0


def one(path, netsta, loccha, day):
    """Return (row, array or None)."""
    net, sta = netsta.split(".")
    loc, cha = loccha.split(".")
    t0 = UTCDateTime(dt.datetime.combine(day, dt.time(0, 0))) - 25 * 60
    t1 = UTCDateTime(dt.datetime.combine(day, dt.time(4, 5)))
    row = {"id": f"{netsta}.{loccha}", "date": day.isoformat(), "fs": "", "start": "", "n": 0, "complete": 0,
           "max_gap_s": ""}
    if not path.exists():
        row["note"] = "no file"
        return row, None
    try:
        st = read(str(path)).select(network=net, station=sta, location=loc, channel=cha)
    except Exception as e:  # a corrupt record makes the whole file unreadable; count the channel-day as incomplete
        row["note"] = "unreadable file: " + str(e).replace("\n", " ")[:120]
        return row, None
    if len(st) == 0:
        row["note"] = "channel absent"
        return row, None
    st.sort()
    fs = st[0].stats.sampling_rate
    if any(abs(tr.stats.sampling_rate - fs) > 1e-6 for tr in st):
        row["note"] = "mixed sampling rates"
        return row, None
    row["fs"] = fs
    # Longest gap within [t0, t1], including any shortfall at either end.
    segs = sorted((tr.stats.starttime, tr.stats.endtime) for tr in st)
    gap = max(0.0, segs[0][0] - t0)
    reach = segs[0][1]
    for s, e in segs[1:]:
        if s > reach + 1.0 / fs:
            lo, hi = max(reach, t0), min(s, t1)
            if hi > lo:
                gap = max(gap, hi - lo - 1.0 / fs)
        reach = max(reach, e)
    gap = max(gap, t1 - reach - 1.0 / fs if t1 > reach else 0.0)
    row["max_gap_s"] = round(float(gap), 3)
    if gap > MAX_GAP:
        row["note"] = "gap longer than 1 s"
        return row, None
    st.merge(method=1, fill_value="interpolate")
    tr = st[0]
    tr.trim(t0, t1, nearest_sample=True)
    if tr.stats.starttime > t0 + 0.5 / fs or tr.stats.endtime < t1 - 1.5 / fs:
        row["note"] = "does not cover the span"
        return row, None
    row.update(start=tr.stats.starttime.isoformat(), n=tr.stats.npts, complete=1, note="")
    return row, np.asarray(tr.data, dtype=np.float32)


def main():
    rows = []
    for netsta, chans in CHANNELS.items():
        for loccha in chans:
            out = STD / f"{netsta}.{loccha}"
            out.mkdir(parents=True, exist_ok=True)
            day = FIRST
            while day <= LAST:
                row, arr = one(RAW / netsta / f"{day.isoformat()}.mseed", netsta, loccha, day)
                if arr is not None:
                    np.save(out / f"{day.isoformat()}.npy", arr)
                rows.append(row)
                day += dt.timedelta(days=1)
            done = [r for r in rows if r["id"] == f"{netsta}.{loccha}"]
            print(f"{netsta}.{loccha}: {sum(r['complete'] for r in done)} complete of {len(done)}", flush=True)
    with open(STD / "index.tsv", "w") as f:
        f.write("id\tdate\tfs\tstart_utc\tn\tcomplete\tmax_gap_s\tnote\n")
        for r in rows:
            f.write(f"{r['id']}\t{r['date']}\t{r['fs']}\t{r['start']}\t{r['n']}\t{r['complete']}\t{r['max_gap_s']}\t{r.get('note', '')}\n")


if __name__ == "__main__":
    main()
