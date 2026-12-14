#!/usr/bin/env python3
"""B0 of protocol.md: earthquakes listed for the hours around 8 March 2014, 01:40-02:00 UTC.

    .venv/bin/python -I analysis/b0_catalogs.py        # downloads the two wider catalogues if absent; writes results/b0.json

Catalogues: the three target-window files fetched by download.py (30S-30N, 40-110E, 00:00-04:00), plus, fetched
here after the lock, USGS M>=5.0 worldwide and ISC (any magnitude) 50S-30N, 30-120E, both 22:00 on 7 March to
04:00 on 8 March. For each event: predicted first P arrival (IASP91, obspy.taup) and a waterborne arrival
(distance / 1.48 km/s) at DGAR and KAAM, flagged if within 5 minutes of 01:59:24 (DGAR) or 01:46:42 (KAAM).
"""
import datetime as dt
import hashlib
import json
import pathlib
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET

from obspy.taup import TauPyModel

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lib  # noqa: E402

Q = lib.Q
CAT = Q / "data" / "catalogs"
UA = {"User-Agent": "aletheia-lab-research-script"}
WIDE = {
    "usgs_global_m5.txt": "https://earthquake.usgs.gov/fdsnws/event/1/query?format=text&starttime=2014-03-07T22:00:00"
                          "&endtime=2014-03-08T04:00:00&minmagnitude=5.0",
    "isc_wide.xml": "https://www.isc.ac.uk/fdsnws/event/1/query?starttime=2014-03-07T22:00:00&endtime=2014-03-08T04:00:00"
                    "&minlatitude=-50&maxlatitude=30&minlongitude=30&maxlongitude=120",
}
NS = {"q": "http://quakeml.org/xmlns/bed/1.2"}
MARK = {"DGAR": dt.datetime(2014, 3, 8, 1, 59, 24), "KAAM": dt.datetime(2014, 3, 8, 1, 46, 42)}


def fetch(name, url):
    path = CAT / name
    if path.exists() or (CAT / (name + ".nodata")).exists():
        return
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            status, body = r.status, r.read()
    except urllib.error.HTTPError as e:
        status, body = e.code, b""
    if status == 200 and body:
        path.write_bytes(body)
    else:
        (CAT / (name + ".nodata")).write_text(f"HTTP {status}\n")
    with open(Q / "analysis" / "data_files_b0.tsv", "a") as f:
        f.write(f"catalogs/{name}\t{url}\t{status}\t{len(body)}\t{hashlib.sha256(body).hexdigest() if body else ''}\t"
                f"{dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}\n")


def usgs(path):
    out = []
    for line in path.read_text().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        f = line.split("|")
        out.append({"time": dt.datetime.fromisoformat(f[1].rstrip("Z")), "lat": float(f[2]), "lon": float(f[3]),
                    "depth_km": float(f[4] or 10), "mag": float(f[10]) if f[10] else None, "where": f[12], "source": path.name})
    return out


def quakeml(path):
    out = []
    for ev in ET.parse(path).getroot().iter("{http://quakeml.org/xmlns/bed/1.2}event"):
        pref = ev.findtext("q:preferredOriginID", default="", namespaces=NS)
        origins = ev.findall("q:origin", NS)
        o = next((x for x in origins if x.get("publicID") == pref), origins[0] if origins else None)
        if o is None:
            continue
        mags = [float(x.findtext("q:mag/q:value", namespaces=NS)) for x in ev.findall("q:magnitude", NS)
                if x.findtext("q:mag/q:value", namespaces=NS)]
        dep = o.findtext("q:depth/q:value", namespaces=NS)
        out.append({"time": dt.datetime.fromisoformat(o.findtext("q:time/q:value", namespaces=NS).rstrip("Z")),
                    "lat": float(o.findtext("q:latitude/q:value", namespaces=NS)),
                    "lon": float(o.findtext("q:longitude/q:value", namespaces=NS)),
                    "depth_km": float(dep) / 1000.0 if dep else 10.0, "mag": max(mags) if mags else None,
                    "where": ev.findtext("q:description/q:text", default="", namespaces=NS), "source": path.name})
    return out


def main():
    for name, url in WIDE.items():
        fetch(name, url)
    events = []
    for name in ("usgs_target.txt", "emsc_target.txt", "usgs_global_m5.txt"):
        if (CAT / name).exists():
            events += usgs(CAT / name)
    for name in ("isc_target.xml", "isc_wide.xml"):
        if (CAT / name).exists():
            events += quakeml(CAT / name)
    model = TauPyModel(model="iasp91")
    rows = []
    for e in events:
        rec = {k: (v.isoformat() if isinstance(v, dt.datetime) else v) for k, v in e.items()}
        for st in ("DGAR", "KAAM"):
            la, lo = lib.STATIONS[st]
            d_km = float(lib.gc_dist(e["lat"], e["lon"], la, lo))
            arr = model.get_travel_times(source_depth_in_km=max(e["depth_km"], 0.0), distance_in_degree=d_km / 111.195,
                                         phase_list=["ttp"])
            p = e["time"] + dt.timedelta(seconds=min(a.time for a in arr)) if arr else None
            w = e["time"] + dt.timedelta(seconds=d_km / 1.48)
            rec[st] = {"distance_km": round(d_km), "P_arrival": p.isoformat(timespec="seconds") if p else None,
                       "water_arrival": w.isoformat(timespec="seconds"),
                       "flag": any(x is not None and abs((x - MARK[st]).total_seconds()) <= 300 for x in (p, w))}
        rows.append(rec)
    counts = {name: (len(usgs(CAT / name)) if name.endswith(".txt") else len(quakeml(CAT / name))) if (CAT / name).exists()
              else "no events (no data returned)" for name in ("usgs_target.txt", "isc_target.xml", "emsc_target.txt",
                                                                 "usgs_global_m5.txt", "isc_wide.xml")}
    res = {"counts": counts, "events": rows, "flagged": [r for r in rows if r["DGAR"]["flag"] or r["KAAM"]["flag"]]}
    (Q / "results").mkdir(exist_ok=True)
    (Q / "results" / "b0.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(counts), "| flagged:", len(res["flagged"]))


if __name__ == "__main__":
    main()
