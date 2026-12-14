#!/usr/bin/env python3
"""Part B of protocol.md: is the 8 March 2014 Kaadedhdhoo / Diego Garcia pair out of the ordinary?

    .venv/bin/python -I analysis/seismic.py                       # the locked run: all days -> results/
    .venv/bin/python -I analysis/seismic.py --days 2014-01-22,2014-01-23 --out explore/plumbing [--injection]

Reads the standard tables made by preprocess.py. Writes <out>/seismic_days.tsv and <out>/seismic_summary.json.
With --days, only those days are processed; the 8 March summary and verdicts exist only if 2014-03-08 is among them.
"""
import concurrent.futures
import datetime as dt
import json
import math
import pathlib
import sys
import xml.etree.ElementTree as ET

import numpy as np
from scipy.signal import butter, sosfiltfilt
from scipy.stats import spearmanr

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lib  # noqa: E402

Q = lib.Q
TARGET = "2014-03-08"
FIRST, LAST = dt.date(2014, 1, 22), dt.date(2014, 4, 22)
D_HIS, K_HIS = 7164.0, 6402.0              # 01:59:24 and 01:46:42 UTC, seconds after 00:00
DG_ONSETS = (7148.0, 7158.0)               # his DGAR onsets 01:59:08 and 01:59:18
KA_ONSETS = (6390.0, 6402.0)               # his KAAM onsets 01:46:30 and 01:46:42
V_WATER = (1.48, 1.49, 1.50)
V_CRUST = (6.0, 8.0)
LAG_LO, LAG_HI = 680.0, 792.0
NWIN, WLEN = 128, 112.0
WIN = lib.WIN
DG = ("II.DGAR.10.BH1", "II.DGAR.10.BH2", "II.DGAR.10.BHZ")
KA = ("GE.KAAM..BHE", "GE.KAAM..BHN", "GE.KAAM..BHZ")
MNC = "IN.MNC..HHZ"
SRI = {"PALK": "II.PALK.10.BHZ", "HALK": "GE.HALK..BHZ", "MALK": "GE.MALK..BHZ"}
VARIANTS = ("main", "a", "b", "c", "e", "f")      # (d) and (g) are baseline restrictions of main
NS = {"q": "http://quakeml.org/xmlns/bed/1.2"}


def all_days():
    d, out = FIRST, []
    while d <= LAST:
        out.append(d.isoformat())
        d += dt.timedelta(days=1)
    return out


def hms(sec):
    if sec is None or (isinstance(sec, float) and math.isnan(sec)):
        return None
    sec = int(round(sec))
    sign = "-" if sec < 0 else ""
    sec = abs(sec)
    return f"{sign}{sec // 3600:02d}:{sec % 3600 // 60:02d}:{sec % 60:02d}"


# ------------------------------------------------------------------ windows from geometry (no data)

def dist(origin, st):
    return float(lib.gc_dist(*lib.TRIAL[origin], *lib.STATIONS[st]))


def water_windows(stations, before, after):
    out = {}
    for st in stations:
        p = [o - (dist(n, "DGAR") - dist(n, st)) / v for n in lib.TRIAL for o in DG_ONSETS for v in V_WATER]
        out[st] = (min(p) - before, max(p) + after)
    return out


def crust_windows(stations):
    out = {}
    for st in stations:
        p = [o + (dist(n, st) - dist(n, "KAAM")) / v for n in lib.TRIAL for o in KA_ONSETS for v in V_CRUST]
        out[st] = (min(p) - 30.0, max(p) + 60.0)
    return out


B4_WIN = water_windows(("KAAM", "MNC"), 60.0, 90.0)
SRI_WIN = water_windows(tuple(SRI), 120.0, 90.0)
CRUST_WIN = crust_windows(("MNC",) + tuple(SRI))


def b5():
    rows = []
    for name in lib.TRIAL:
        d_dgar, d_kaam = dist(name, "DGAR"), dist(name, "KAAM")
        for vw in (1.48, 1.50):
            for vc in V_CRUST:
                origins = [o - d_dgar / vw for o in DG_ONSETS]
                rows.append({"origin": name, "lat": round(lib.TRIAL[name][0], 4), "lon": round(lib.TRIAL[name][1], 4),
                             "d_dgar_km": round(d_dgar, 1), "d_kaam_km": round(d_kaam, 1), "v_water": vw, "v_crust": vc,
                             "interval_s": d_dgar / vw - d_kaam / vc,
                             "origin_utc": [hms(min(origins)), hms(max(origins))],
                             "kaam_fast_arrival_utc": [hms(min(origins) + d_kaam / vc), hms(max(origins) + d_kaam / vc)]})
    fits = []
    lats = np.round(np.arange(0.6, 12.0 + 1e-9, 0.001), 3)
    for vw in (1.48, 1.50):
        for vc in V_CRUST:
            iv = lib.gc_dist(lats, lib.K[1], *lib.STATIONS["DGAR"]) / vw - lib.gc_dist(lats, lib.K[1], *lib.STATIONS["KAAM"]) / vc
            k = int(np.argmin(np.abs(iv - 756.0)))
            fits.append({"v_water": vw, "v_crust": vc, "lat_for_756s": float(lats[k]), "interval_there_s": float(iv[k]),
                         "km_north_of_K": float((lats[k] - lib.K[0]) * math.pi / 180 * lib.R_SPHERE)})
    return {"rows": rows, "latitude_fits": fits, "his_measured_interval_s": [750, 762]}


# ------------------------------------------------------------------ per-day statistics

def pk(t, s, lo, hi, inclusive=True):
    return lib.peak(t, s, lo, hi, hi_inclusive=inclusive)


def within_day_rate(t, s, S):
    m = [lib.peak(t, s, WLEN * i, WLEN * (i + 1))[0] for i in range(NWIN)]
    return float(np.mean(np.array(m) >= S))


def pair(td, sd, tk, sk, search=(0.0, WIN)):
    """S_D, t_D in the search window; S_K, t_K in the lag window; the fallback values relative to 01:59:24."""
    r = {}
    r["S_D"], r["t_D"] = lib.peak(td, sd, *search)
    r["S_D_his"], r["t_D_his"] = pk(td, sd, D_HIS - 15, D_HIS + 15)
    if tk is not None:
        r["S_K"], r["t_K"] = pk(tk, sk, r["t_D"] - LAG_HI, r["t_D"] - LAG_LO)
        r["S_K_his"], r["t_K_his"] = pk(tk, sk, D_HIS - LAG_HI, D_HIS - LAG_LO)
    return r


def day_stats(date):
    idx = lib.read_index()
    ch = {c: lib.Channel(c, date, idx) for c in DG + KA + (MNC,) + tuple(SRI.values())}
    out = {"date": date, "ok": {c: ch[c].ok for c in ch}}
    dgar, kaam = ch[DG[0]].ok, ch[KA[0]].ok
    dg3, ka3 = all(ch[c].ok for c in DG), all(ch[c].ok for c in KA)
    v = {}
    if dgar:
        td, sd, ed = lib.snr_single(ch[DG[0]], 2, 5)
        tk = sk = ek = None
        if kaam:
            tk, sk, ek = lib.snr_single(ch[KA[0]], 5, 8)
        v["main"] = pair(td, sd, tk, sk)
        v["e"] = pair(td, sd, tk, sk, search=(3600.0, 10800.0))
        m = v["main"]
        if kaam:
            m["L"] = within_day_rate(tk, sk, m["S_K"])
            m["L_his"] = within_day_rate(tk, sk, m["S_K_his"])
            m["S_K_after"] = pk(tk, sk, m["t_D"] + LAG_LO, m["t_D"] + LAG_HI)[0] if m["t_D"] + LAG_HI <= WIN else None
            m["S_K_after_his"] = pk(tk, sk, D_HIS + LAG_LO, D_HIS + LAG_HI)[0]
            m["kaam_dur_at_t_K"] = lib.half_peak_duration(tk, sk, m["t_K"])
            m["kaam_acf_at_t_K"] = lib.max_autocorr(tk, ek, m["t_K"])
            m["kaam_dur_at_t_K_his"] = lib.half_peak_duration(tk, sk, m["t_K_his"])
            m["kaam_acf_at_t_K_his"] = lib.max_autocorr(tk, ek, m["t_K_his"])
        m["dgar_dur_at_t_D"] = lib.half_peak_duration(td, sd, m["t_D"])
        m["dgar_acf_at_t_D"] = lib.max_autocorr(td, ed, m["t_D"])
        m["dgar_dur_at_t_D_his"] = lib.half_peak_duration(td, sd, m["t_D_his"])
        m["dgar_acf_at_t_D_his"] = lib.max_autocorr(td, ed, m["t_D_his"])
        # (a) spike-resistant
        ta, sa, _ = lib.snr_single(ch[DG[0]], 2, 5, "median")
        tka, ska = (lib.snr_single(ch[KA[0]], 5, 8, "median")[:2] if kaam else (None, None))
        v["a"] = pair(ta, sa, tka, ska)
        # (c) 2-8 Hz
        tc, sc, _ = lib.snr_single(ch[DG[0]], 2, 8)
        tkc, skc = (lib.snr_single(ch[KA[0]], 2, 8)[:2] if kaam else (None, None))
        v["c"] = pair(tc, sc, tkc, skc)
        # (f) local background, whole seconds
        tf, sf = lib.local_snr(td, ed, -800, WIN)
        tkf, skf = (lib.local_snr(tk, ek, -800, WIN) if kaam else (None, None))
        v["f"] = pair(tf, sf, tkf, skf)
    if dg3:
        r = lib.snr_three([ch[c] for c in DG], 2, 5)
        rk = lib.snr_three([ch[c] for c in KA], 5, 8) if ka3 else None
        if r is not None:
            v["b"] = pair(r[0], r[1], rk[0] if rk else None, rk[1] if rk else None)
    out["v"] = v
    # B4 and the stations reported alongside
    b4 = {}
    if ka3:
        r = lib.snr_three([ch[c] for c in KA], 2, 8)
        b4["KAAM"] = pk(r[0], r[1], *B4_WIN["KAAM"])[0] if r is not None else None
    else:
        b4["KAAM"] = None
    if ch[MNC].ok:
        t, s, _ = lib.snr_single(ch[MNC], 2, 8)
        b4["MNC"] = pk(t, s, *B4_WIN["MNC"])[0]
    else:
        b4["MNC"] = None
    out["b4"] = b4
    sri, crust = {}, {}
    for st, c in SRI.items():
        if ch[c].ok:
            t, s, _ = lib.snr_single(ch[c], 2, 8)
            sri[st] = pk(t, s, *SRI_WIN[st])[0]
            t, s, _ = lib.snr_single(ch[c], 5, 8)
            crust[st] = pk(t, s, *CRUST_WIN[st])[0]
        else:
            sri[st] = crust[st] = None
    if ch[MNC].ok:
        t, s, _ = lib.snr_single(ch[MNC], 5, 8)
        crust["MNC"] = pk(t, s, *CRUST_WIN["MNC"])[0]
    else:
        crust["MNC"] = None
    out["sri"], out["crust"] = sri, crust
    return out


# ------------------------------------------------------------------ sensitivity (injection) and catalogues

def injection(date, ks=(4, 16, 64, 256)):
    ch = lib.Channel(DG[0], date)
    if not ch.ok:
        return None
    t = ch.t()
    y = lib.bandpass(ch.x, ch.fs, 2, 5)
    m = (t >= 0) & (t < WIN)
    b = float(np.median(lib.energy_mean(y ** 2, ch.fs, 5.0)[m]))
    rng = np.random.default_rng(int(date.replace("-", "")))
    u = float(rng.uniform(1800.0, 12600.0))
    w = rng.standard_normal(int(round(60 * ch.fs)))
    wf = sosfiltfilt(butter(4, [2, 5], btype="bandpass", fs=ch.fs, output="sos"), w)
    n20 = int(round(20 * ch.fs))
    i0 = (len(wf) - n20) // 2
    burst = wf[i0:i0 + n20] * np.hanning(n20)
    c0 = n20 // 2 - int(round(5 * ch.fs))
    burst = burst / math.sqrt(float(np.mean(burst[c0:c0 + int(round(10 * ch.fs))] ** 2)))
    a = int(np.argmin(np.abs(t - u))) - n20 // 2
    res = {"u": u}
    for k in ks:
        yy = y.copy()
        yy[a:a + n20] += burst * math.sqrt(k * b)
        S, tD = lib.peak(t, lib.snr(t, lib.energy_mean(yy ** 2, ch.fs, 5.0)), 0.0, WIN)
        res[k] = {"S_D": S, "found": abs(tD - u) <= 10.0}
    return res


def isc_events(path):
    root = ET.parse(path).getroot()
    out = []
    for ev in root.iter("{http://quakeml.org/xmlns/bed/1.2}event"):
        pref = ev.findtext("q:preferredOriginID", default="", namespaces=NS)
        origins = ev.findall("q:origin", NS)
        o = next((x for x in origins if x.get("publicID") == pref), origins[0] if origins else None)
        if o is None:
            continue
        mags = [float(x.findtext("q:mag/q:value", namespaces=NS)) for x in ev.findall("q:magnitude", NS)
                if x.findtext("q:mag/q:value", namespaces=NS)]
        if not mags:
            continue
        out.append((dt.datetime.fromisoformat(o.findtext("q:time/q:value", namespaces=NS).rstrip("Z")),
                    float(o.findtext("q:latitude/q:value", namespaces=NS)), float(o.findtext("q:longitude/q:value", namespaces=NS)),
                    max(mags)))
    return out


def quake_days(events):
    """Variant (g): days with a predicted P (d/8.0) or waterborne (d/1.48) arrival at DGAR in [00:00, 04:00) from an
    event of magnitude 4.0 or more within 3,000 km of DGAR."""
    days = set()
    for tt, la, lo, mag in events:
        d = float(lib.gc_dist(la, lo, *lib.STATIONS["DGAR"]))
        if mag < 4.0 or d > 3000.0:
            continue
        for v in (8.0, 1.48):
            arr = tt + dt.timedelta(seconds=d / v)
            if (arr - dt.datetime.combine(arr.date(), dt.time(0))).total_seconds() < WIN:
                days.add(arr.date().isoformat())
    return days


def real_quakes(events, tbl):
    base_sd = sorted([r["v"]["main"]["S_D"] for d, r in tbl.items() if d != TARGET and "main" in r["v"]], reverse=True)
    out = []
    for tt, la, lo, mag in events:
        d = float(lib.gc_dist(la, lo, *lib.STATIONS["DGAR"]))
        if mag < 3.5 or d > 3000.0:
            continue
        arr = tt + dt.timedelta(seconds=d / 1.48)
        day = arr.date().isoformat()
        sec = (arr - dt.datetime.combine(arr.date(), dt.time(0))).total_seconds()
        if day not in tbl or not (0 <= sec < WIN) or "main" not in tbl[day]["v"]:
            continue
        ch = lib.Channel(DG[0], day)
        t, s, _ = lib.snr_single(ch, 2, 5)
        sd = tbl[day]["v"]["main"]["S_D"]
        out.append({"origin_utc": tt.isoformat(), "lat": la, "lon": lo, "mag": mag, "dist_km": round(d),
                    "pred_arrival_utc": arr.isoformat(timespec="seconds"), "snr_near_arrival": pk(t, s, sec - 60, sec + 60)[0],
                    "day_S_D": sd, "day_S_D_rank": 1 + sum(1 for x in base_sd if x > sd), "n_days": len(base_sd)})
    return out


# ------------------------------------------------------------------ summaries and verdicts

def pval(vals, x):
    vals = [v for v in vals if v is not None and not (isinstance(v, float) and math.isnan(v))]
    k = sum(1 for v in vals if v >= x)
    return (k + 1) / (len(vals) + 1), len(vals), k


def summarise_variant(tbl, name, keep=None):
    tv = tbl[TARGET]["v"].get(name)
    if not tv:
        return None
    base = [r["v"][name] for d, r in tbl.items() if d != TARGET and name in r["v"] and (keep is None or keep(d))]
    use_his = abs(tv["t_D"] - D_HIS) > 30.0
    sd_t = tv["S_D_his"] if use_his else tv["S_D"]
    sk_t = (tv["S_K_his"] if use_his else tv["S_K"]) if "S_K" in tv else None
    p_D, n_D, k_D = pval([r["S_D"] for r in base], sd_t)
    rec = {"t_D": tv["t_D"], "t_D_utc": hms(tv["t_D"]), "used_his_marked_times": use_his, "S_D_target": sd_t,
           "p_D": p_D, "n_D": n_D, "k_D": k_D}
    if sk_t is not None:
        both = [r for r in base if "S_K" in r]
        p_K, n_K, k_K = pval([r["S_K"] for r in both], sk_t)
        k_J = sum(1 for r in both if r["S_D"] >= sd_t and r["S_K"] >= sk_t)
        t_K = tv["t_K_his"] if use_his else tv["t_K"]
        rec.update({"t_K": t_K, "t_K_utc": hms(t_K), "S_K_target": sk_t, "p_K": p_K, "n_K": n_K, "k_K": k_K,
                    "p_J": (k_J + 1) / (len(both) + 1), "n_J": len(both), "k_J": k_J})
    if name == "main":
        rec["L_target"] = tv["L_his"] if use_his else tv["L"]
    return rec


def verdicts(s):
    m, a, b = s["main"], s["a"], s["b"]
    v1 = ("unusual" if all(x["p_D"] <= 0.02 for x in (m, a, b)) else "ordinary" if m["p_D"] > 0.10 else "somewhat unusual")
    v2 = ("better than chance" if all(x["p_K"] <= 0.05 for x in (m, a, b)) and m["L_target"] <= 0.05 else "no better than chance")
    b4 = s["b4"]
    hits = [st for st in ("KAAM", "MNC") if b4[st].get("p") is not None and b4[st]["p"] <= 0.05]
    v3 = "corroborated" if hits else "not corroborated"
    overall = ("supports" if v1 != "ordinary" and v2 == "better than chance" and v3 == "corroborated" else
               "no support" if v2 == "no better than chance" and v3 == "not corroborated" else "mixed")
    return {"V1": v1, "V2": v2, "V3": v3, "V3_stations_p_le_0.05": hits, "overall": overall}


def station_summary(tbl, key, windows):
    out = {}
    for st, (lo, hi) in windows.items():
        tval = tbl[TARGET][key].get(st)
        rec = {"window": [lo, hi], "window_utc": [hms(lo), hms(hi)], "target": tval}
        if tval is not None:
            rec["p"], rec["n"], rec["k"] = pval([r[key].get(st) for d, r in tbl.items() if d != TARGET], tval)
        else:
            rec["note"] = "no complete data on 8 March"
        out[st] = rec
    return out


def summarise(tbl, quake_free):
    s = {name: summarise_variant(tbl, name) for name in VARIANTS}
    s["d"] = summarise_variant(tbl, "main", keep=lambda d: "2014-02-06" <= d <= "2014-04-07")
    s["g"] = summarise_variant(tbl, "main", keep=lambda d: d in quake_free)
    s["b4"] = station_summary(tbl, "b4", B4_WIN)
    s["sri"] = station_summary(tbl, "sri", SRI_WIN)
    s["crust"] = station_summary(tbl, "crust", CRUST_WIN)
    s["verdicts"] = verdicts(s)
    # controls
    tv = tbl[TARGET]["v"]["main"]
    use_his = s["main"]["used_his_marked_times"]
    after_t = tv["S_K_after_his"] if use_his else tv["S_K_after"]
    base = [r["v"]["main"] for d, r in tbl.items() if d != TARGET and "main" in r["v"]]
    ctl = {}
    if after_t is not None:
        ctl["kaam_after_dgar"] = dict(zip(("p", "n", "k"), pval([r.get("S_K_after") for r in base], after_t)), target=after_t)
    both = [r for r in base if "S_K" in r]
    rho, pr = spearmanr([r["S_D"] for r in both], [r["S_K"] for r in both])
    ctl["spearman_S_D_S_K"] = {"rho": float(rho), "p": float(pr), "n": len(both)}
    ctl["t_D_by_hour"] = [sum(1 for r in base if h * 3600 <= r["t_D"] < (h + 1) * 3600) for h in range(4)]
    s["controls"] = ctl
    # shape of the bursts
    dur = "dgar_dur_at_t_D_his" if use_his else "dgar_dur_at_t_D"
    acf = "dgar_acf_at_t_D_his" if use_his else "dgar_acf_at_t_D"
    kd = "kaam_dur_at_t_K_his" if use_his else "kaam_dur_at_t_K"
    ka = "kaam_acf_at_t_K_his" if use_his else "kaam_acf_at_t_K"
    bd = [r["dgar_dur_at_t_D"] for r in base]
    ba = [r["dgar_acf_at_t_D"] for r in base]
    s["shape"] = {"dgar_duration_s": tv[dur], "dgar_max_autocorr": tv[acf], "kaam_duration_s": tv.get(kd),
                  "kaam_max_autocorr": tv.get(ka),
                  "baseline_dgar_duration_s_quartiles": [float(np.percentile(bd, q)) for q in (25, 50, 75)],
                  "baseline_dgar_max_autocorr_quartiles": [float(np.nanpercentile(ba, q)) for q in (25, 50, 75)],
                  "baseline_dgar_autocorr_no_value": int(np.isnan(ba).sum()),
                  "baseline_share_dgar_duration_ge_target": float(np.mean(np.array(bd) >= tv[dur])),
                  "baseline_share_dgar_autocorr_ge_target": (float(np.mean(np.array(ba)[~np.isnan(ba)] >= tv[acf]))
                                                             if not math.isnan(tv[acf]) else None)}
    return s


def main():
    args = sys.argv[1:]
    out = Q / (args[args.index("--out") + 1] if "--out" in args else "results")
    days = args[args.index("--days") + 1].split(",") if "--days" in args else all_days()
    out.mkdir(parents=True, exist_ok=True)
    with concurrent.futures.ProcessPoolExecutor(max_workers=6) as ex:
        tbl = {r["date"]: r for r in ex.map(day_stats, days)}
    for d in days:
        r = tbl[d]
        print(d, "DGAR" if "main" in r["v"] else "----", "KAAM" if "S_K" in r["v"].get("main", {}) else "----", flush=True)
    cols = [("main", "S_D"), ("main", "t_D"), ("main", "S_K"), ("main", "t_K"), ("main", "L"), ("a", "S_D"), ("a", "S_K"),
            ("b", "S_D"), ("b", "S_K"), ("c", "S_D"), ("c", "S_K"), ("e", "S_D"), ("e", "S_K"), ("f", "S_D"), ("f", "S_K")]
    with open(out / "seismic_days.tsv", "w") as f:
        f.write("date\t" + "\t".join(f"{k}_{v}" for v, k in cols) + "\tB4_KAAM\tB4_MNC\n")
        for d, r in tbl.items():
            cells = []
            for v, k in cols:
                x = r["v"].get(v, {}).get(k)
                cells.append("" if x is None else (hms(x) if k.startswith("t_") else f"{x:.4f}"))
            cells += ["" if r["b4"][st] is None else f"{r['b4'][st]:.4f}" for st in ("KAAM", "MNC")]
            f.write(d + "\t" + "\t".join(cells) + "\n")
    events = isc_events(Q / "data" / "catalogs" / "isc_period.xml")
    qdays = quake_days(events)
    result = {"windows": {"b4": B4_WIN, "sri": SRI_WIN, "crust": CRUST_WIN},
              "windows_utc": {"b4": {s: [hms(a), hms(b)] for s, (a, b) in B4_WIN.items()},
                              "sri": {s: [hms(a), hms(b)] for s, (a, b) in SRI_WIN.items()},
                              "crust": {s: [hms(a), hms(b)] for s, (a, b) in CRUST_WIN.items()}},
              "b5": b5(),
              "days": {d: r["v"] for d, r in tbl.items()},
              "b4_days": {d: r["b4"] for d, r in tbl.items()},
              "incomplete": {c: [d for d, r in tbl.items() if not r["ok"][c]] for c in tbl[days[0]]["ok"]},
              "quake_days_excluded_in_g": sorted(qdays)}
    if TARGET in tbl:
        quake_free = {d for d in tbl if d not in qdays}
        result["summary"] = summarise(tbl, quake_free)
        base = sorted(((r["v"]["main"]["S_D"], d, hms(r["v"]["main"]["t_D"])) for d, r in tbl.items()
                       if d != TARGET and "main" in r["v"]), reverse=True)
        result["top10_baseline_S_D"] = base[:10]
        result["real_earthquakes"] = real_quakes(events, tbl)
    if "--days" not in args or "--injection" in args:
        base_sd = sorted(r["v"]["main"]["S_D"] for d, r in tbl.items() if d != TARGET and "main" in r["v"])
        with concurrent.futures.ProcessPoolExecutor(max_workers=6) as ex:
            res = [r for r in ex.map(injection, [d for d in days if d != TARGET]) if r is not None]
        result["injection"] = {str(k): {"share_found": float(np.mean([r[k]["found"] for r in res])),
                                        "median_rank": float(np.median([1 + sum(1 for v in base_sd if v > r[k]["S_D"]) for r in res])),
                                        "days": len(res)} for k in (4, 16, 64, 256)} if res else None
    (out / "seismic_summary.json").write_text(json.dumps(result, indent=1, default=float) + "\n")
    print(json.dumps(result.get("summary", {}).get("verdicts", {}), indent=1))


if __name__ == "__main__":
    main()
