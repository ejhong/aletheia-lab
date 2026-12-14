#!/usr/bin/env python3
"""Download the seismic windows and earthquake-catalogue queries the protocol uses, from public FDSN services.

    .venv/bin/python -I analysis/download.py            # run from questions/mh370-maldives/

Writes data/raw/<NET>.<STA>/<YYYY-MM-DD>.mseed (one file per station and day, covering 23:30 UTC the day before
to 04:10 UTC on the day), data/catalogs/*, and analysis/data_files.tsv: one line per request with the URL, HTTP
status, size and SHA-256 of what was saved, and the retrieval time. Standard library only. Files already present
are kept and re-hashed, so the script can be re-run to resume.
"""
import concurrent.futures as cf
import datetime as dt
import hashlib
import pathlib
import time
import urllib.error
import urllib.request

Q = pathlib.Path(__file__).resolve().parent.parent
RAW = Q / "data" / "raw"
CAT = Q / "data" / "catalogs"
TSV = Q / "analysis" / "data_files.tsv"

SERVICES = {"earthscope": "https://service.earthscope.org/fdsnws/dataselect/1/query",
            "geofon": "https://geofon.gfz-potsdam.de/fdsnws/dataselect/1/query"}
# network, station, location ("--" = empty), channels, data centre
STATIONS = [("II", "DGAR", "10", "BH1,BH2,BHZ", "earthscope"),
            ("GE", "KAAM", "--", "BHE,BHN,BHZ", "geofon"),
            ("IN", "MNC", "--", "HHZ", "earthscope"),
            ("II", "PALK", "10", "BHZ", "earthscope"),
            ("GE", "HALK", "--", "BHZ", "geofon"),
            ("GE", "MALK", "--", "BHZ", "geofon"),
            ("GE", "HMDM", "--", "BHZ", "geofon")]
FIRST, LAST = dt.date(2014, 1, 22), dt.date(2014, 4, 22)

# Earthquake catalogues: the region 30S-30N, 40-110E, for the target morning and for the whole period.
CATALOGS = {
    "isc_target.xml": "https://www.isc.ac.uk/fdsnws/event/1/query?starttime=2014-03-08T00:00:00&endtime=2014-03-08T04:00:00"
                      "&minlatitude=-30&maxlatitude=30&minlongitude=40&maxlongitude=110",
    "usgs_target.txt": "https://earthquake.usgs.gov/fdsnws/event/1/query?format=text&starttime=2014-03-08T00:00:00"
                       "&endtime=2014-03-08T04:00:00&minlatitude=-30&maxlatitude=30&minlongitude=40&maxlongitude=110",
    "emsc_target.txt": "https://www.seismicportal.eu/fdsnws/event/1/query?format=text&start=2014-03-08T00:00:00"
                       "&end=2014-03-08T04:00:00&minlat=-30&maxlat=30&minlon=40&maxlon=110",
    "isc_period.xml": "https://www.isc.ac.uk/fdsnws/event/1/query?starttime=2014-01-21T00:00:00&endtime=2014-04-23T00:00:00"
                      "&minlatitude=-30&maxlatitude=30&minlongitude=40&maxlongitude=110&minmagnitude=3.5",
}


def fetch(url, path):
    """Save url to path. Returns (status, bytes). 204 means no data; nothing is written then."""
    req = urllib.request.Request(url, headers={"User-Agent": "aletheia-lab-research-script"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                body = r.read()
                if r.status == 204 or not body:
                    return 204, 0
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(body)
                return r.status, len(body)
        except urllib.error.HTTPError as e:
            if e.code == 204:
                return 204, 0
            if e.code in (429, 500, 502, 503, 504) and attempt < 3:
                time.sleep(10 * (attempt + 1))
                continue
            return e.code, 0
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            if attempt < 3:
                time.sleep(10 * (attempt + 1))
                continue
            return -1, 0
    return -1, 0


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else ""


def job(item):
    name, url, path = item
    utc = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if path.exists():
        status, size = 200, path.stat().st_size
    else:
        status, size = fetch(url, path)
    return name, url, status, size, sha256(path), utc


def main():
    items = []
    day = FIRST
    while day <= LAST:
        start = dt.datetime.combine(day, dt.time(0, 0)) - dt.timedelta(minutes=30)
        end = dt.datetime.combine(day, dt.time(4, 10))
        for net, sta, loc, cha, dc in STATIONS:
            url = (f"{SERVICES[dc]}?net={net}&sta={sta}&loc={loc}&cha={cha}"
                   f"&starttime={start:%Y-%m-%dT%H:%M:%S}&endtime={end:%Y-%m-%dT%H:%M:%S}&format=miniseed")
            items.append((f"raw/{net}.{sta}/{day.isoformat()}.mseed", url, RAW / f"{net}.{sta}" / f"{day.isoformat()}.mseed"))
        day += dt.timedelta(days=1)
    for fname, url in CATALOGS.items():
        items.append((f"catalogs/{fname}", url, CAT / fname))
    rows = []
    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        for i, row in enumerate(ex.map(job, items), 1):
            rows.append(row)
            if i % 50 == 0:
                print(f"{i}/{len(items)}", flush=True)
    rows.sort()
    with open(TSV, "w") as f:
        f.write("file\turl\thttp_status\tbytes\tsha256\tretrieved_utc\n")
        for r in rows:
            f.write("\t".join(str(x) for x in r) + "\n")
    got = sum(1 for r in rows if r[2] == 200)
    print(f"done: {got} files saved, {sum(1 for r in rows if r[2] == 204)} empty (no data), "
          f"{sum(1 for r in rows if r[2] not in (200, 204))} failed")


if __name__ == "__main__":
    main()
