#!/usr/bin/env python3
"""Generate self-contained HTML/SVG figures for site/figures/chiral-anesthetics-tubulin/."""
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
    "gabaa_6x3v": "GABA-A (6X3V, etomidate)",
    "gabaa_9ynn": "GABA-A (9YNN, S-nidradine)",
    "gabaa_6x3t": "GABA-A (6X3T, propofol)",
    "tubulin_1jff": "Tubulin (1JFF, 8 sites)",
    "tubulin_4i4t": "Tubulin (4I4T, 1.80 Å)",
    "albumin_1e7b": "Human Serum Albumin (1E7B)",
    "lysozyme_1dpx": "Egg-White Lysozyme (1DPX)",
}


def build_tiles(s: dict) -> str:
    v = s["verdict"]
    sv = s["summary_by_scorer_target"]["vina"]
    sn = s["summary_by_scorer_target"]["vinardo"]
    t_et_v = sv["tubulin_1jff"]["pairs"]["etomidate"]["delta_B"]
    t_ni_v = sv["tubulin_1jff"]["pairs"]["nidradine"]["delta_B"]
    g_et_v = sv["gabaa_6x3v"]["pairs"]["etomidate"]["delta_B"]
    g_ni_v = sv["gabaa_9ynn"]["pairs"]["nidradine"]["delta_B"]
    vword = "Chirality gate failed" if not v["stage1_gabaa_chirality_gate_passed"] else ("No tubulin selectivity" if v["verdict_code"] != "stereoselective_tubulin_binding_detected" else "Tubulin selective")
    items = [
        (f"{g_et_v:+.2f} / {g_ni_v:+.2f}", "kcal/mol active-minus-inactive gap on GABA-A cryo-EM co-crystals (Vina): (R)/(S)-etomidate in 6X3V and (S)/(R)-nidradine in 9YNN", False),
        (f"{t_et_v:+.2f} / {t_ni_v:+.2f}", "kcal/mol active-minus-inactive gap on tubulin (1JFF, Vina) for the same two enantiomer pairs", False),
        (f"{v['vina_tubulin_1jff_wins_of_6']}/6 · {v['vinardo_tubulin_1jff_wins_of_6']}/6", f"chiral/analog pairs where the active drug scores tighter on tubulin (1JFF) under Vina / Vinardo (mean ΔB = {v['vina_tubulin_1jff_mean_deltaB']:+.2f} / {v['vinardo_tubulin_1jff_mean_deltaB']:+.2f} kcal/mol)", False),
        (vword, "rigid empirical docking struggles to separate enantiomers cleanly even on GABA-A co-crystals; wet-lab or alchemical FEP is required", True),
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
         f"Centroid errors under Vina: 6X3V (R)-etomidate {rd['vina']['6X3V_R_etomidate_centroid_err_A']} Å, 9YNN (S)-nidradine {rd['vina']['9YNN_S_nidradine_centroid_err_A']} Å, 6X3T propofol {rd['vina']['6X3T_propofol_centroid_err_A']} Å (Vinardo: {rd['vinardo']['6X3V_R_etomidate_centroid_err_A']}, {rd['vinardo']['9YNN_S_nidradine_centroid_err_A']}, {rd['vinardo']['6X3T_propofol_centroid_err_A']} Å).",
         "Poses located", "is-yes"),
        ("Stage 1b · Positive-control chirality gate on GABA-A",
         "Can rigid docking detect the known ≥0.5 kcal/mol preference for (R)-etomidate in 6X3V and (S)-nidradine in 9YNN?",
         f"Vina gives {v['vina_6x3v_etomidate_deltaB']:+.2f} kcal/mol for (R)−(S) etomidate (experimental ~+1.4 to +1.8 kcal/mol) and {v['vina_9ynn_nidradine_deltaB']:+.2f} kcal/mol for (S)−(R) nidradine; Vinardo gives {v['vinardo_6x3v_etomidate_deltaB']:+.2f} and {v['vinardo_9ynn_nidradine_deltaB']:+.2f} kcal/mol. Gate status: {'PASSED' if v['stage1_gabaa_chirality_gate_passed'] else 'FAILED'}.",
         "Passed" if v["stage1_gabaa_chirality_gate_passed"] else "Could not resolve",
         "is-yes" if v["stage1_gabaa_chirality_gate_passed"] else "is-open"),
        ("Stage 2 · Tubulin stereoselectivity across 6 chiral/analog pairs",
         "Do active IV anaesthetics systematically outscore their matched inactive isomers on tubulin (1JFF / 4I4T)?",
         f"Tubulin 1JFF: {v['vina_tubulin_1jff_wins_of_6']}/6 active wins under Vina (mean ΔB = {v['vina_tubulin_1jff_mean_deltaB']:+.2f} kcal/mol) and {v['vinardo_tubulin_1jff_wins_of_6']}/6 under Vinardo ({v['vinardo_tubulin_1jff_mean_deltaB']:+.2f} kcal/mol). High-res tubulin 4I4T: {sv['tubulin_4i4t']['active_wins_of_6']}/6 Vina ({sv['tubulin_4i4t']['mean_delta_B_kcal']:+.2f}), {sn['tubulin_4i4t']['active_wins_of_6']}/6 Vinardo ({sn['tubulin_4i4t']['mean_delta_B_kcal']:+.2f}).",
         "No clear preference", "is-open" if not v["stage1_gabaa_chirality_gate_passed"] else "is-no"),
        ("Bulky decoys & size bias across 16 IV compounds",
         "Does tubulin reject bulky inactive propofol analogs (2,6-di-tert-butylphenol) and convulsant picrotoxinin?",
         f"On tubulin 1JFF (Vina), propofol minus inactive 2,6-DTBP is {sv['tubulin_1jff']['propofol_minus_26dtbp']:+.2f} kcal/mol (negative = bulky inactive decoy binds tighter!), picrotoxinin binds at {sv['tubulin_1jff']['picrotoxinin_B']:.2f} kcal/mol (tighter than (R)-etomidate at {sv['tubulin_1jff']['pairs']['etomidate']['B_active']:.2f} kcal/mol), and affinity tracks heavy-atom count at ρ = {sv['tubulin_1jff']['size_bias_rho']:+.2f} (p = {sv['tubulin_1jff']['size_bias_p']:.4f}) — matching egg-white lysozyme (ρ = {sv['lysozyme_1dpx']['size_bias_rho']:+.2f}).",
         "Size-dominated", "is-no"),
    ]
    out = ['<div class="verdict">']
    for k, t, n, st, cls in rows:
        out.append(f'<div class="verdict-row"><div><p class="verdict-kicker">{esc(k)}</p><p class="verdict-text">{esc(t)}</p><p class="verdict-note">{esc(n)}</p></div><p class="verdict-status {cls}"><span class="dot" aria-hidden="true"></span>{esc(st)}</p></div>')
    out.append("</div>\n")
    return "\n".join(out)


def build_matrix_html(s: dict) -> str:
    pairs = ["etomidate", "nidradine", "alphaxalone", "allopregnanolone", "ketamine", "thiopental"]
    plabels = ["Etomidate (R−S)", "Nidradine (S−R)", "Alphaxalone (−Δ16)", "Allopreg. (3α−3β)", "Ketamine (S−R)", "Thiopental (S−R)"]
    targets = ["gabaa_6x3v", "gabaa_9ynn", "gabaa_6x3t", "tubulin_1jff", "tubulin_4i4t", "albumin_1e7b", "lysozyme_1dpx"]
    sv = s["summary_by_scorer_target"]["vina"]
    sn = s["summary_by_scorer_target"]["vinardo"]
    def cell(v):
        col = "#059669" if v >= 0.4 else ("#b91c1c" if v <= -0.4 else "#374151")
        return f'<td style="padding:6px 7px;text-align:right;font-variant-numeric:tabular-nums;color:{col};">{v:+.2f}</td>'
    rows = []
    for t in targets:
        d = sv[t]
        tds = "".join(cell(d["pairs"][p]["delta_B"]) for p in pairs)
        rho_s = "—" if d["size_bias_rho"] is None else f"{d['size_bias_rho']:+.2f}"
        rows.append(
            f'<tr><td style="padding:6px 8px;font-weight:{"600" if t.startswith(("tubulin","gabaa_6x3v","gabaa_9ynn")) else "400"};">{esc(TARGET_LABELS[t])}</td>'
            f'{tds}<td style="padding:6px 7px;text-align:right;font-weight:600;">{d["mean_delta_B_kcal"]:+.2f}</td>'
            f'<td style="padding:6px 7px;text-align:right;">{rho_s}</td></tr>'
        )
    hdr = "".join(f'<th style="padding:6px 7px;text-align:right;">{esc(pl)}</th>' for pl in plabels)
    return (
        '<div style="margin:1.5rem 0;overflow-x:auto;">'
        '<table style="width:100%;border-collapse:collapse;font-size:0.86rem;">'
        f'<thead><tr style="border-bottom:2px solid #e5e7eb;"><th style="padding:6px 8px;text-align:left;">Target (AutoDock Vina ΔB, kcal/mol)</th>{hdr}'
        '<th style="padding:6px 7px;text-align:right;">Mean ΔB</th><th style="padding:6px 7px;text-align:right;">Size ρ</th></tr></thead>'
        '<tbody>' + "\n".join(rows) + '</tbody></table></div>\n'
    )


def main():
    s = json.loads((RESULTS / "summary.json").read_text())
    (OUT / "tiles.html").write_text(build_tiles(s))
    (OUT / "verdict.html").write_text(build_verdict(s))
    (OUT / "matrix.html").write_text(build_matrix_html(s))
    print("Wrote figures to", OUT)


if __name__ == "__main__":
    main()
