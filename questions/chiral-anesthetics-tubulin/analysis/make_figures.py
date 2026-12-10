#!/usr/bin/env python3
"""
Generate native Aletheia Lab HTML/SVG figures for site/figures/chiral-anesthetics-tubulin/
strictly from locked results/summary.json. Uses site.css design tokens (light + dark mode),
site.js data-tip tooltips, and native .matrix table styling.
"""
from __future__ import annotations
import html, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT.parent.parent
RESULTS = ROOT / "results"
OUT = REPO / "site" / "figures" / "chiral-anesthetics-tubulin"
OUT.mkdir(parents=True, exist_ok=True)
esc = lambda s: html.escape(str(s), quote=True)

TARGET_LABELS = {
    "gabaa_6x3v": "GABA-A (6X3V · etomidate)",
    "gabaa_9ynn": "GABA-A (9YNN · S-nidradine)",
    "gabaa_6x3t": "GABA-A (6X3T · propofol)",
    "tubulin_1jff": "Tubulin (1JFF · 8 Craddock sites)",
    "lysozyme_1dpx": "Egg-White Lysozyme (1DPX)",
}


def build_tiles(s: dict) -> str:
    v = s["verdict"]
    sv = s["summary_by_scorer_target"]["vina"]
    sn = s["summary_by_scorer_target"]["vinardo"]
    g_et_v, g_ni_v = sv["gabaa_6x3v"]["pairs"]["etomidate"]["delta_B"], sv["gabaa_9ynn"]["pairs"]["nidradine"]["delta_B"]
    g_et_n, g_ni_n = sn["gabaa_6x3v"]["pairs"]["etomidate"]["delta_B"], sn["gabaa_9ynn"]["pairs"]["nidradine"]["delta_B"]
    l_et_v, l_et_n = sv["lysozyme_1dpx"]["pairs"]["etomidate"]["delta_B"], sn["lysozyme_1dpx"]["pairs"]["etomidate"]["delta_B"]
    items = [
        ("0.24–1.01 Å", "cryo-EM redocking accuracy on GABA-A: Vina & Vinardo put native (R)-etomidate, (S)-nidradine, and propofol right back into their experimental pockets", False),
        (f"{g_et_v:+.2f} / {g_ni_v:+.2f}", f"kcal/mol active−inactive gap on GABA-A co-crystals (Vina) for (R)/(S)-etomidate & (S)/(R)-nidradine (Vinardo: {g_et_n:+.2f} / {g_ni_n:+.2f}; gate ≥ +0.50)", False),
        (f"{v['vina_tubulin_1jff_wins_of_6']}/6 · {v['vinardo_tubulin_1jff_wins_of_6']}/6", f"chiral/analog pairs favoring the active drug on tubulin (1JFF) under Vina / Vinardo (mean ΔB = {v['vina_tubulin_1jff_mean_deltaB']:+.2f} / {v['vinardo_tubulin_1jff_mean_deltaB']:+.2f} kcal/mol)", False),
        ("Gate failed", f"egg-white lysozyme scored a larger (R)−(S) etomidate preference ({l_et_v:+.2f} / {l_et_n:+.2f}) than GABA-A 6X3V; wet-lab chiral assays or FEP are required", True),
    ]
    return '<div class="tiles">\n' + "\n".join(
        f'<div class="tile"><p class="tile-value{" is-word" if w else ""}">{esc(val)}</p><p class="tile-label">{esc(lbl)}</p></div>'
        for val, lbl, w in items
    ) + "\n</div>\n"


def build_verdict(s: dict) -> str:
    v = s["verdict"]
    rd = s["redocking_validation"]
    sv = s["summary_by_scorer_target"]["vina"]
    sn = s["summary_by_scorer_target"]["vinardo"]
    rows = [
        ("Stage 1a · Co-crystal redocking on GABA-A",
         "Do Vina and Vinardo put native (R)-etomidate, (S)-nidradine, and propofol back into their cryo-EM GABA-A pockets?",
         f"Yes. Centroid errors under Vina: 6X3V (R)-etomidate {rd['vina']['6X3V_R_etomidate_centroid_err_A']} Å, 9YNN (S)-nidradine {rd['vina']['9YNN_S_nidradine_centroid_err_A']} Å, 6X3T propofol {rd['vina']['6X3T_propofol_centroid_err_A']} Å (Vinardo: {rd['vinardo']['6X3V_R_etomidate_centroid_err_A']}, {rd['vinardo']['9YNN_S_nidradine_centroid_err_A']}, {rd['vinardo']['6X3T_propofol_centroid_err_A']} Å).",
         "Poses located", "is-yes"),
        ("Stage 1b · Positive-control chirality gate on GABA-A",
         "Can rigid docking resolve the known ≥0.5 kcal/mol preference for (R)-etomidate in 6X3V and (S)-nidradine in 9YNN?",
         f"No. Vina gives {v['vina_6x3v_etomidate_deltaB']:+.2f} kcal/mol for (R)−(S) etomidate (experimental ~+1.4 to +1.8 kcal/mol) and {v['vina_9ynn_nidradine_deltaB']:+.2f} kcal/mol (wrong sign) for (S)−(R) nidradine; Vinardo gives {v['vinardo_6x3v_etomidate_deltaB']:+.2f} and {v['vinardo_9ynn_nidradine_deltaB']:+.2f} kcal/mol. Meanwhile chicken egg-white lysozyme (1DPX) gives {sv['lysozyme_1dpx']['pairs']['etomidate']['delta_B']:+.2f} (Vina) and {sn['lysozyme_1dpx']['pairs']['etomidate']['delta_B']:+.2f} (Vinardo) — beating GABA-A.",
         "Could not resolve", "is-open"),
        ("Stage 2 · Tubulin stereoselectivity across 6 chiral/analog pairs",
         "Do active IV anaesthetics systematically outscore their matched inactive isomers on tubulin (1JFF, 8 Craddock sites)?",
         f"No. Tubulin 1JFF favors the active isomer in only {v['vina_tubulin_1jff_wins_of_6']}/6 pairs under Vina (mean ΔB = {v['vina_tubulin_1jff_mean_deltaB']:+.2f} kcal/mol; etomidate {sv['tubulin_1jff']['pairs']['etomidate']['delta_B']:+.2f}) and {v['vinardo_tubulin_1jff_wins_of_6']}/6 under Vinardo (mean ΔB = {v['vinardo_tubulin_1jff_mean_deltaB']:+.2f} kcal/mol).",
         "No clear preference", "is-open"),
        ("Bulky decoys & size bias across 16 IV compounds",
         "Does tubulin reject bulky inactive propofol analogs (2,6- and 2,4-DTBP) and convulsant picrotoxinin?",
         f"No. On tubulin 1JFF (Vina), bulky inactive 2,6- and 2,4-di-tert-butylphenol bind tighter than propofol (ΔB = {sv['tubulin_1jff']['propofol_minus_26dtbp']:+.2f} and {sv['tubulin_1jff']['propofol_minus_24dtbp']:+.2f} kcal/mol), convulsant picrotoxinin binds tighter than (R)-etomidate ({sv['tubulin_1jff']['picrotoxinin_B']:.2f} vs {sv['tubulin_1jff']['pairs']['etomidate']['B_active']:.2f} kcal/mol), and affinity still tracks heavy-atom count at ρ = {sv['tubulin_1jff']['size_bias_rho']:+.2f} (p = {sv['tubulin_1jff']['size_bias_p']:.4f}), matching lysozyme (ρ = {sv['lysozyme_1dpx']['size_bias_rho']:+.2f}).",
         "Size-dominated", "is-no"),
    ]
    out = ['<div class="verdict">']
    for k, t, n, st, cls in rows:
        out.append(f'<div class="verdict-row"><div><p class="verdict-kicker">{esc(k)}</p><p class="verdict-text">{esc(t)}</p><p class="verdict-note">{esc(n)}</p></div><p class="verdict-status {cls}"><span class="dot" aria-hidden="true"></span>{esc(st)}</p></div>')
    out.append("</div>\n")
    return "\n".join(out)


def build_matrix_figure(s: dict) -> str:
    """Interactive Aletheia Lab SVG dot-plot (Vina & Vinardo on key pairs + 6-pair mean) + native .matrix table."""
    sv = s["summary_by_scorer_target"]["vina"]
    sn = s["summary_by_scorer_target"]["vinardo"]
    targets = ["gabaa_6x3v", "gabaa_9ynn", "gabaa_6x3t", "tubulin_1jff", "lysozyme_1dpx"]

    # Part 1: Native SVG comparing Vina vs Vinardo on (R)-(S) etomidate, (S)-(R) nidradine, and 6-pair mean
    W, H = 720, 310
    ml, mr, mt, mb = 220, 26, 38, 42
    pw = W - ml - mr
    xmin, xmax = -1.2, 1.8
    sx = lambda v: ml + ((max(xmin, min(xmax, v)) - xmin) / (xmax - xmin)) * pw

    o = [f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-label="Chiral docking preference on GABA-A, tubulin, and lysozyme under Vina and Vinardo" xmlns="http://www.w3.org/2000/svg">']
    y_bot = H - mb
    # Shaded experimental (R)-(S) etomidate band (+1.4 to +1.8 kcal/mol)
    o.append(f'<rect x="{sx(1.4):.1f}" y="{mt-6}" width="{sx(1.8)-sx(1.4):.1f}" height="{y_bot-(mt-6):.1f}" fill="var(--verdigris)" opacity="0.12"/>')
    o.append(f'<text class="c-sub" x="{sx(1.6):.1f}" y="{mt-11}" text-anchor="middle" style="fill:var(--verdigris);">Exp. etomidate</text>')
    # Gate threshold at +0.50 kcal/mol
    o.append(f'<line class="c-ref" x1="{sx(0.5):.1f}" y1="{mt-6}" x2="{sx(0.5):.1f}" y2="{y_bot}" stroke-dasharray="4 3"/>')
    o.append(f'<text class="c-ref-label" x="{sx(0.5):.1f}" y="{mt-11}" text-anchor="middle" style="fill:var(--copper);">+0.50 gate</text>')

    for xv in (-1.0, -0.5, 0.0, 0.5, 1.0, 1.5):
        x = sx(xv)
        cls = "c-zero" if xv == 0.0 else "c-grid"
        o.append(f'<line class="{cls}" x1="{x:.1f}" y1="{mt-6}" x2="{x:.1f}" y2="{y_bot}"/>')
        o.append(f'<text class="c-tick" x="{x:.1f}" y="{y_bot+16}" text-anchor="middle">{xv:+.1f}</text>')
    o.append(f'<text class="c-axis" x="{ml+pw/2:.1f}" y="{H-6}" text-anchor="middle">Active minus inactive docking score ΔB (kcal/mol; positive = active isomer tighter)</text>')

    y = mt + 20
    for tgt in targets:
        is_tub = tgt == "tubulin_1jff"
        fw = ' font-weight="600"' if is_tub or tgt in ("gabaa_6x3v", "gabaa_9ynn") else ""
        o.append(f'<text class="c-label-sm" x="0" y="{y+4}"{fw}>{esc(TARGET_LABELS[tgt])}</text>')
        o.append(f'<line class="c-grid" x1="{ml}" y1="{y}" x2="{W-mr}" y2="{y}" opacity="0.45"/>')

        pts = [
            ("Etomidate (R−S) · Vina", sv[tgt]["pairs"]["etomidate"]["delta_B"], "var(--copper)", True, -6),
            ("Etomidate (R−S) · Vinardo", sn[tgt]["pairs"]["etomidate"]["delta_B"], "var(--copper)", False, -6),
            ("Nidradine (S−R) · Vina", sv[tgt]["pairs"]["nidradine"]["delta_B"], "var(--verdigris)", True, 0),
            ("Nidradine (S−R) · Vinardo", sn[tgt]["pairs"]["nidradine"]["delta_B"], "var(--verdigris)", False, 0),
            ("6-pair mean · Vina", sv[tgt]["mean_delta_B_kcal"], "var(--slate)", True, 6),
            ("6-pair mean · Vinardo", sn[tgt]["mean_delta_B_kcal"], "var(--slate)", False, 6),
        ]
        for plbl, val, col, filled, dy in pts:
            cx = sx(val)
            cy = y + dy
            tip = esc(f"{TARGET_LABELS[tgt]}|{plbl}: ΔB = {val:+.3f} kcal/mol")
            fill = col if filled else "var(--paper)"
            stroke = "var(--paper)" if filled else col
            o.append(f'<g class="c-mark" tabindex="0" data-tip="{tip}">')
            o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="9" class="c-hit"/>')
            o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4.5" fill="{fill}" stroke="{stroke}" stroke-width="1.8"/>')
            o.append("</g>")
        y += 46
    o.append("</svg>")

    legend = (
        '<p class="fig-legend">'
        '<span class="key"><svg viewBox="0 0 12 12" width="12" height="12" aria-hidden="true"><circle cx="6" cy="6" r="4.5" fill="var(--copper)"/></svg> (R)−(S) Etomidate</span>'
        '<span class="key"><svg viewBox="0 0 12 12" width="12" height="12" aria-hidden="true"><circle cx="6" cy="6" r="4.5" fill="var(--verdigris)"/></svg> (S)−(R) Nidradine</span>'
        '<span class="key"><svg viewBox="0 0 12 12" width="12" height="12" aria-hidden="true"><circle cx="6" cy="6" r="4.5" fill="var(--slate)"/></svg> 6-pair mean ΔB</span>'
        '<span class="key"><svg viewBox="0 0 28 12" width="28" height="12" aria-hidden="true"><circle cx="6" cy="6" r="4" fill="var(--ink)"/><circle cx="20" cy="6" r="4" fill="var(--paper)" stroke="var(--ink)" stroke-width="1.8"/></svg> Filled = Vina · Hollow = Vinardo</span>'
        '</p>\n'
    )

    # Part 2: Native .matrix table showing all 6 pairs (Vina / Vinardo) cleanly
    pairs = ["etomidate", "nidradine", "alphaxalone", "allopregnanolone", "ketamine", "thiopental"]
    plabels = ["Etomidate<br>(R−S)", "Nidradine<br>(S−R)", "Alphax.<br>(−Δ16)", "Allopreg.<br>(3α−3β)", "Ketamine<br>(S−R)", "Thiopental<br>(S−R)"]
    trows = []
    for tgt in targets:
        for sf_name, dmap in (("Vina", sv[tgt]), ("Vinardo", sn[tgt])):
            tds = []
            for p in pairs:
                val = dmap["pairs"][p]["delta_B"]
                col = "var(--verdigris)" if val >= 0.4 else ("var(--copper)" if val <= -0.4 else "var(--ink-soft)")
                tds.append(f'<td style="font-variant-numeric:tabular-nums;color:{col};">{val:+.2f}</td>')
            rho_s = "—" if dmap["size_bias_rho"] is None else f"{dmap['size_bias_rho']:+.2f}"
            cls_row = ' class="m-machine"' if tgt == "tubulin_1jff" else ""
            trows.append(
                f'<tr><td{cls_row}>{esc(TARGET_LABELS[tgt])}<span class="m-sub">{sf_name} · {dmap["active_wins_of_6"]}/6 active wins</span></td>'
                + "".join(tds)
                + f'<td style="font-variant-numeric:tabular-nums;font-weight:600;">{dmap["mean_delta_B_kcal"]:+.2f}</td>'
                + f'<td style="font-variant-numeric:tabular-nums;">{rho_s}</td></tr>'
            )
    hdr = "".join(f"<th>{pl}</th>" for pl in plabels)
    table_html = (
        '<div class="fig-scroll" style="margin-top:1.5rem;">'
        '<table class="matrix">'
        f'<thead><tr><th>Target &amp; Scorer (ΔB, kcal/mol)</th>{hdr}<th>Mean ΔB</th><th>Size ρ</th></tr></thead>'
        '<tbody>' + "\n".join(trows) + '</tbody></table></div>'
    )

    return (
        '<figure class="fig" aria-label="Chiral anaesthetic docking gaps across GABA-A, tubulin, and lysozyme">\n'
        f'{legend}<div class="fig-scroll">\n' + "\n".join(o) + '\n</div>\n'
        + table_html +
        '\n<figcaption>Active-minus-inactive binding score ΔB (kcal/mol) across all five deep-cavity targets under both AutoDock Vina (filled) and Vinardo (hollow). Even inside the cryo-EM GABA-A pockets where (R)-etomidate (6X3V) and (S)-nidradine (9YNN) were experimentally solved, rigid docking falls far short of experimental stereoselectivity (~+1.4 to +1.8 kcal/mol, teal band) and fails the +0.50 kcal/mol chirality gate — while egg-white lysozyme (1DPX) produces a larger etomidate preference than GABA-A. Secondary structures whose approximate boxes missed open cavities (4I4T, 1E7B) are omitted here and reported in full in RESULTS.md. Hover or focus any dot for exact values.</figcaption>\n'
        '</figure>\n'
    )


def main():
    s = json.loads((RESULTS / "summary.json").read_text())
    (OUT / "tiles.html").write_text(build_tiles(s))
    (OUT / "verdict.html").write_text(build_verdict(s))
    (OUT / "matrix.html").write_text(build_matrix_figure(s))
    print("Wrote figures to", OUT)


if __name__ == "__main__":
    main()
