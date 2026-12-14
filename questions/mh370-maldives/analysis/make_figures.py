#!/usr/bin/env python3
"""Draw the figures for the site page from the results files.

    .venv/bin/python -I analysis/make_figures.py      # writes site/figures/mh370-maldives/*.html

Each output is an HTML fragment (inline SVG plus a caption) that scripts/build_site.py drops into the page where the
content file says {{figure: mh370-maldives/<name>}}. Colours come from the site's CSS variables.
"""
import csv
import html
import json
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lib  # noqa: E402

Q = lib.Q
ROOT = Q.parent.parent
OUT = ROOT / "site" / "figures" / "mh370-maldives"
R = Q / "results"
esc = lambda s: html.escape(str(s), quote=True)
num = lambda x, d=0: f"{x:,.{d}f}".replace("-", "−")
MONTHS = ["", "Jan", "Feb", "Mar", "Apr"]


def figure(name, title, svg, caption, legend=""):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{name}.html").write_text(f'<figure class="fig" aria-label="{esc(title)}">\n{legend}<div class="fig-scroll">\n{svg}\n</div>\n'
                                      f'<figcaption>{caption}</figcaption>\n</figure>\n')


def hms(sec):
    sec = int(round(sec))
    return f"{sec // 3600:02d}:{sec % 3600 // 60:02d}:{sec % 60:02d}"


def day_label(d):
    y, m, dd = d.split("-")
    return f"{int(dd)} {MONTHS[int(m)]}"


# ------------------------------------------------------------------ map of the timing rings

def ring_map(A):
    lon0, lon1, lat0, lat1 = 30.0, 120.0, 32.0, -48.0
    W = 700
    k = W / (lon1 - lon0)
    H = round((lat0 - lat1) * k)
    px = lambda lon: (lon - lon0) * k
    py = lambda lat: (lat0 - lat) * k
    inside = lambda lon, lat: lon0 <= lon <= lon1 and lat1 <= lat <= lat0
    o = [f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-label="Map of the Indian Ocean with the satellite timing rings, '
         f'Kudahuvadhoo and the distance an aircraft could cover" xmlns="http://www.w3.org/2000/svg">']

    def polyline(points, close=False):
        d, seg = [], []
        for lon, lat in points + (points[:1] if close else []):
            if inside(lon, lat):
                seg.append(f"{px(lon):.1f},{py(lat):.1f}")
            else:
                if len(seg) > 1:
                    d.append("M" + "L".join(seg))
                seg = []
        if len(seg) > 1:
            d.append("M" + "L".join(seg))
        return " ".join(d)

    coast = json.load(open(Q / "data" / "naturalearth" / "ne_50m_coastline.geojson"))
    d = []
    for feat in coast["features"]:
        g = feat["geometry"]
        for line in (g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]):
            p = polyline([(pt[0], pt[1]) for pt in line])
            if p:
                d.append(p)
    o.append(f'<path class="c-coast" d="{" ".join(d)}"/>')

    rings = {}
    for row in csv.DictReader(open(R / "inmarsat_rings.tsv"), delimiter="\t"):
        rings.setdefault(row["time_utc"], []).append((float(row["bearing_from_K_deg"]), float(row["lon"]), float(row["lat"])))
    a3 = {(x["time_utc"], x["height_km"]): x for x in A["A3"]}
    meas = {x["time_utc"]: x["measured_us"] for x in A["A2"] if x["point"] == "K" and x["height_km"] == 0.0}
    for when, pts in rings.items():
        pts.sort()
        path = polyline([(lon, lat) for _, lon, lat in pts], close=True)
        if not path:
            continue
        late = when >= "2014-03-08"
        hh = when[11:19]
        near = a3[(when, 0.0)]["min_km"]
        tip = f"{hh} UTC handshake|timing value {num(meas[when])} µs|ring passes {num(near)} km from Kudahuvadhoo at its nearest"
        o.append(f'<g class="c-mark" tabindex="0" data-tip="{esc(tip)}"><path d="{path}" fill="none" stroke="transparent" '
                 f'stroke-width="12" pointer-events="stroke"/><path class="{"c-line" if late else "c-line-ctx"}" d="{path}"/></g>')
        # label where the ring crosses 75 E in the south, if visible
        lab = [(lon, lat) for _, lon, lat in pts if lat < -5 and inside(lon, lat)]
        if lab:
            lon, lat = min(lab, key=lambda p: abs(p[0] - (78.0 if late else 70.0)))
            text = hh[:5] + (" (7th arc)" if when.endswith("00:19:29") else "")
            o.append(f'<text class="c-label-sm" x="{px(lon) + 5:.1f}" y="{py(lat) + 14:.1f}">{esc(text)}</text>')

    # the reach disc from Kudahuvadhoo, 00:11 -> 01:46:30
    reach = next(x for x in A["A4"] if x["from_utc"] == "2014-03-08T00:11:00" and x["arrive_utc"] == "01:46:30")
    D = reach["reach_km"]
    la, lo = lib.destination(lib.K[0], lib.K[1], [b for b in range(0, 361, 2)], D)
    pts = [(float(x), float(y)) for x, y in zip(lo, la)]
    tip = (f"Within {num(D)} km of Kudahuvadhoo|where the aircraft would have had to be at 00:11 to reach the island by "
           f"01:46:30 at 1,000 km/h|closest timing fit inside: {num(reach['min_abs_residual_us'])} µs off "
           f"({num(reach['in_sd'])} standard deviations)")
    o.append(f'<g class="c-mark" tabindex="0" data-tip="{esc(tip)}"><path d="{polyline(pts, close=True)}" fill="transparent" '
             f'stroke="transparent" stroke-width="10"/><path class="c-path-open" d="{polyline(pts, close=True)}"/></g>')
    # places
    for name, (lat, lon) in (("Diego Garcia", lib.STATIONS["DGAR"]), ("Kaadedhdhoo", lib.STATIONS["KAAM"])):
        o.append(f'<circle class="c-station" cx="{px(lon):.1f}" cy="{py(lat):.1f}" r="3"/>'
                 f'<text class="c-label-sm" x="{px(lon) + 7:.1f}" y="{py(lat) + 4:.1f}">{esc(name)}</text>')
    kx, ky = px(lib.K[1]), py(lib.K[0])
    o.append(f'<g class="c-mark" tabindex="0" data-tip="Kudahuvadhoo, Maldives|2.67 N, 72.89 E|the claimed end is about 40 km off its coast">'
             f'<circle class="c-reached" cx="{kx:.1f}" cy="{ky:.1f}" r="6"/></g>'
             f'<text class="c-label" x="{kx + 10:.1f}" y="{ky - 8:.1f}">Kudahuvadhoo</text>')
    o.append(f'<text class="c-sub" x="{W - 8}" y="{H - 8}" text-anchor="end">Equirectangular map, 30–120 E, 48 S–32 N. Coast: Natural Earth.</text>')
    o.append("</svg>")
    legend = ('<p class="fig-legend"><span class="key"><svg width="22" height="10"><line x1="0" x2="22" y1="5" y2="5" class="k-line5" '
              'style="stroke:var(--copper);stroke-width:2"/></svg>last two handshakes, 00:11 and 00:19</span>'
              '<span class="key"><svg width="22" height="10"><line x1="0" x2="22" y1="5" y2="5" style="stroke:var(--faint);stroke-width:2"/></svg>'
              'earlier hourly handshakes</span><span class="key"><svg width="22" height="10"><line x1="0" x2="22" y1="5" y2="5" '
              'style="stroke:var(--faint);stroke-width:2;stroke-dasharray:2 5"/></svg>reachable from Kudahuvadhoo</span></p>')
    cap = ("Each ring is the set of places on the sea surface where the aircraft could have been at one satellite handshake, "
           "given the published timing value. The dashed circle is everywhere the aircraft could have been at 00:11 and still "
           "reached Kudahuvadhoo by 01:46:30, flying at 1,000 km/h. It does not meet the 00:11 ring. Calculated from Ashton et "
           "al. (2015), Tables 2–4 and 6.")
    figure("map", "Satellite timing rings and Kudahuvadhoo", "\n".join(o), cap, legend)


# ------------------------------------------------------------------ the daily maxima at Diego Garcia and Kaadedhdhoo

def day_bars(S, key, name, title, ylab, cap, target_note):
    days = S["days_main"]
    dates = [d for d in sorted(days) if days[d] and days[d].get(key) is not None]
    vals = [days[d][key] for d in dates]
    W, H, L, B, T = 720, 250, 46, 206, 22
    vmax = max(vals)
    top = 10 ** math.ceil(math.log10(vmax))
    ly = lambda v: B - (math.log10(max(v, 1.0)) / math.log10(top)) * (B - T)
    bw = (W - L - 10) / len(dates)
    o = [f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(title)}" xmlns="http://www.w3.org/2000/svg">']
    t = 1
    while t <= top:
        o.append(f'<line class="c-tickmark" x1="{L}" x2="{W - 10}" y1="{ly(t):.1f}" y2="{ly(t):.1f}"/>'
                 f'<text class="c-tick" x="{L - 6}" y="{ly(t) + 4:.1f}" text-anchor="end">{t:g}</text>')
        t *= 10
    o.append(f'<line class="c-zero" x1="{L}" x2="{W - 10}" y1="{B}" y2="{B}"/>')
    rank = 1 + sum(1 for d, v in zip(dates, vals) if d != "2014-03-08" and v > days["2014-03-08"][key])
    for i, (d, v) in enumerate(zip(dates, vals)):
        x = L + i * bw
        on = d == "2014-03-08"
        tm = days[d]["t_D" if key == "S_D" else "t_K"]
        tip = f"{day_label(d)} 2014|{ylab} {v:.1f} at {hms(tm)} UTC" + (f"|{target_note}, rank {rank} of {len(dates)}" if on else "")
        o.append(f'<g class="c-mark" tabindex="0" data-tip="{esc(tip)}"><rect class="c-hit" x="{x:.1f}" y="{T}" width="{bw:.1f}" height="{B - T}"/>'
                 f'<rect class="c-bar{" is-on" if on else ""}" x="{x + 0.5:.1f}" y="{ly(v):.1f}" width="{max(bw - 1, 1):.1f}" '
                 f'height="{B - ly(v):.1f}" rx="1"/></g>')
        if d.endswith("-01") or d == dates[0]:
            o.append(f'<text class="c-tick" x="{x:.1f}" y="{B + 16}">{esc(day_label(d))}</text>')
    xi = dates.index("2014-03-08")
    o.append(f'<text class="c-label-sm" x="{L + xi * bw + bw / 2:.1f}" y="{ly(days["2014-03-08"][key]) - 6:.1f}" text-anchor="middle">8 March</text>')
    o.append(f'<text class="c-axis" x="{L}" y="12">{esc(ylab)} (log scale)</text>')
    o.append("</svg>")
    figure(name, title, "\n".join(o), cap)


def tiles(A, S):
    m = S["summary"]["main"]
    a4 = A["verdict_basis"]
    near = next(x for x in A["A3"] if x["time_utc"] == "2014-03-08T00:11:00" and x["height_km"] == 0.0)["min_km"]
    b4 = S["summary"]["b4"]
    with_data = [v for v in b4.values() if v.get("target") is not None]
    hits = sum(1 for v in with_data if v["p"] <= 0.05)
    items = [
        (f"{num(near)} km", "from Kudahuvadhoo to the nearest point of the 00:11 timing ring", False),
        (f"{num(a4['in_sd'])}×", "the timing's measurement noise: the smallest error that would let the aircraft reach Kudahuvadhoo by 01:46", False),
        (f"{m['p_D'] * m['n_D']:.0f} of {m['n_D']}", "other days whose loudest Diego Garcia burst (00:00–04:00) was at least as strong as 8 March's", False),
        (f"{hits} of {len(with_data)}", "other stations with anything unusual when the sound should have reached them", False),
    ]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "tiles.html").write_text('<div class="tiles">\n' + "\n".join(
        f'<div class="tile"><p class="tile-value{" is-word" if w else ""}">{esc(v)}</p><p class="tile-label">{esc(lbl)}</p></div>'
        for v, lbl, w in items) + "\n</div>\n")


def main():
    A = json.loads((R / "inmarsat.json").read_text())
    S = json.loads((R / "seismic_summary.json").read_text())
    ring_map(A)
    m = S["summary"]["main"]
    day_bars(S, "S_D", "dgar", "Loudest burst at Diego Garcia on each day", "largest SNR, Diego Garcia 2–5 Hz",
             f"The loudest burst in the Diego Garcia record (channel BH1, 2–5 Hz) between 00:00 and 04:00 UTC on each day "
             f"from 22 January to 22 April 2014, measured as the short-term energy over the day's typical level. "
             f"8 March is in colour. Days with gaps are left out.", "8 March")
    day_bars(S, "S_K", "kaam", "Kaadedhdhoo in the window before each day's Diego Garcia burst",
             "largest SNR, Kaadedhdhoo 5–8 Hz",
             "For each day, the loudest moment at Kaadedhdhoo (channel BHE, 5–8 Hz) between 680 and 772 seconds before that "
             "day's loudest Diego Garcia burst: the pairing the claim relies on, repeated on every day. 8 March is in colour.",
             "8 March")
    tiles(A, S)
    print("figures written to", OUT)


if __name__ == "__main__":
    main()
