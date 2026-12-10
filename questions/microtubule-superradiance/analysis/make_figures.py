#!/usr/bin/env python3
"""
Generate self-contained, zero-dependency HTML/SVG figures for
site/figures/microtubule-superradiance/ strictly from locked results/summary.json.
"""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT.parent.parent
RESULTS = ROOT / "results"
OUT_DIR = REPO / "site" / "figures" / "microtubule-superradiance"
OUT_DIR.mkdir(parents=True, exist_ok=True)

esc = lambda s: html.escape(str(s), quote=True)

LABELS = {
    "MT_1JFF": "Microtubule (1JFF, Celardo/Babcock build)",
    "MT_6DPU": "Microtubule (6DPU, cryo-EM GMPCPP)",
    "F_actin_6BNO": "F-actin filament (6BNO, cytoskeleton)",
    "TMV_4UDV": "Tobacco Mosaic Virus capsid (4UDV)",
    "PulG_5WDA": "Bacterial PulG pseudopilus (5WDA)",
    "MT_rand_orient": "MT positions, random dipole angles",
    "MT_rand_cyl": "Random positions & angles on MT cylinder",
    "HIV1_3J34": "HIV-1 capsid patch (3J34, 210 Trp)",
    "ComplexI_6G72": "Mitochondrial Complex I (6G72, 168 Trp)",
    "RuBisCO_8RUC": "Spinach RuBisCO (8RUC, 96 Trp)",
    "GABAA_6X3V": "GABA-A receptor (6X3V, 45 Trp)",
    "Proteasome_4R3O": "20S Proteasome barrel (4R3O, 36 Trp)",
    "TuD_1JFF": "Single tubulin dimer (1JFF, 8 Trp)",
}

COLORS = {
    "MT_1JFF": "#1d4ed8",
    "MT_6DPU": "#0284c7",
    "TMV_4UDV": "#b91c1c",
    "F_actin_6BNO": "#d97706",
    "PulG_5WDA": "#059669",
    "MT_rand_orient": "#6b7280",
    "MT_rand_cyl": "#9ca3af",
}


def get_matched(summary: dict, asm: str, W: float) -> dict:
    rows = [r for r in summary["matched_disorder"] if r["assembly"] == asm and abs(r["W_cm"] - W) < 1e-6]
    rows.sort(key=lambda r: abs(r["N"] - 1040))
    return rows[0]


def build_tiles(summary: dict) -> str:
    mt1_0 = get_matched(summary, "MT_1JFF", 0.0)
    mt1_200 = get_matched(summary, "MT_1JFF", 200.0)
    mt2_200 = get_matched(summary, "MT_6DPU", 200.0)
    ctrls = ["TMV_4UDV", "F_actin_6BNO", "PulG_5WDA"]
    best_c0 = max((get_matched(summary, c, 0.0) for c in ctrls), key=lambda r: r["S_max_mean"])
    best_c200 = max((get_matched(summary, c, 200.0) for c in ctrls), key=lambda r: r["S_max_mean"])
    best_cdqy = max((get_matched(summary, c, 200.0) for c in ctrls), key=lambda r: r["dQY_rel_mean"])
    ro_200 = get_matched(summary, "MT_rand_orient", 200.0)
    v = summary["verdict"]
    verdict_word = "Unique to MTs" if v["mt_unique"] else "Not unique to MTs"
    items = [
        (
            f"{mt1_0['S_max_mean']:.1f}× vs {best_c0['S_max_mean']:.1f}×",
            f"ordered (W = 0) superradiance enhancement at ~1,040 Trp: microtubule (1JFF) against {LABELS[best_c0['assembly']].split(' (')[0]}",
            False,
        ),
        (
            f"{mt1_200['S_max_mean']:.1f}× vs {best_c200['S_max_mean']:.1f}×",
            f"under room-temperature disorder (W = 200 cm⁻¹): microtubule (1JFF) against {LABELS[best_c200['assembly']].split(' (')[0]} (cryo-EM 6DPU: {mt2_200['S_max_mean']:.1f}×)",
            False,
        ),
        (
            f"{mt1_200['dQY_rel_mean']*100:+.1f}% vs {best_cdqy['dQY_rel_mean']*100:+.1f}%",
            f"relative room-temperature quantum-yield shift at W = 200 cm⁻¹: microtubule (1JFF) against {LABELS[best_cdqy['assembly']].split(' (')[0]} (random MT dipole angles: {ro_200['dQY_rel_mean']*100:+.1f}%)",
            False,
        ),
        (
            verdict_word,
            "under the exact Celardo (2019) / Babcock & Kurian (2024) non-Hermitian radiative Hamiltonian",
            True,
        ),
    ]
    return '<div class="tiles">\n' + "\n".join(
        f'<div class="tile"><p class="tile-value{" is-word" if w else ""}">{esc(val)}</p><p class="tile-label">{esc(lbl)}</p></div>'
        for val, lbl, w in items
    ) + "\n</div>\n"


def build_verdict(summary: dict) -> str:
    mt1_0, mt1_200 = get_matched(summary, "MT_1JFF", 0.0), get_matched(summary, "MT_1JFF", 200.0)
    mt2_0, mt2_200 = get_matched(summary, "MT_6DPU", 0.0), get_matched(summary, "MT_6DPU", 200.0)
    tmv_0, tmv_200 = get_matched(summary, "TMV_4UDV", 0.0), get_matched(summary, "TMV_4UDV", 200.0)
    act_0, act_200 = get_matched(summary, "F_actin_6BNO", 0.0), get_matched(summary, "F_actin_6BNO", 200.0)
    pul_0, pul_200 = get_matched(summary, "PulG_5WDA", 0.0), get_matched(summary, "PulG_5WDA", 200.0)
    ro_0, ro_200 = get_matched(summary, "MT_rand_orient", 0.0), get_matched(summary, "MT_rand_orient", 200.0)
    v = summary["verdict"]

    rows = [
        (
            "Model replication (T1–T3)",
            "Does our non-Hermitian Hamiltonian reproduce Dicke physics and strong superradiance in 1JFF microtubules?",
            f"Yes. Exact trace conservation (< 10⁻⁸) and analytic H/J-dimer limits pass. At N = 1,040 Trp (10 spirals, W = 0), MT_1JFF gives S_max = {mt1_0['S_max_mean']:.1f}× and thermal QY = {mt1_0['QY_mean']*100:.2f}% ({mt1_0['dQY_rel_mean']*100:+.1f}% over isolated Trp 12.4%). Cryo-EM MT_6DPU gives S_max = {mt2_0['S_max_mean']:.1f}× and QY = {mt2_0['QY_mean']*100:.2f}%.",
            "Yes" if summary["T3_MT_1JFF_replicated"] else "Partly",
            "is-yes" if summary["T3_MT_1JFF_replicated"] else "is-open",
        ),
        (
            "Non-neural helical filaments (W = 0)",
            "Do microtubules beat non-neural helical protein polymers at matched Trp count (~1,040 Trp)?",
            f"TMV plant virus capsid (N = {tmv_0['N']}): S_max = {tmv_0['S_max_mean']:.1f}× (ΔQY = {tmv_0['dQY_rel_mean']*100:+.1f}%). F-actin (N = 1,040): {act_0['S_max_mean']:.1f}× ({act_0['dQY_rel_mean']*100:+.1f}%). Bacterial PulG pseudopilus (N = 1,040): {pul_0['S_max_mean']:.1f}× ({pul_0['dQY_rel_mean']*100:+.1f}%). Compare MT_1JFF {mt1_0['S_max_mean']:.1f}× ({mt1_0['dQY_rel_mean']*100:+.1f}%) and cryo-EM MT_6DPU {mt2_0['S_max_mean']:.1f}× ({mt2_0['dQY_rel_mean']*100:+.1f}%).",
            "Unique" if v["mt_unique"] else "Shared across polymers",
            "is-yes" if v["mt_unique"] else "is-no",
        ),
        (
            "Room-temperature disorder (W = 200 cm⁻¹ ≈ kBT)",
            "Do microtubules keep a distinctive lead once physiological static energy disorder is added?",
            f"Under W = 200 cm⁻¹ (20 realizations), MT_1JFF drops to S_max = {mt1_200['S_max_mean']:.1f}× (ΔQY = {mt1_200['dQY_rel_mean']*100:+.1f}%) and MT_6DPU to {mt2_200['S_max_mean']:.1f}× ({mt2_200['dQY_rel_mean']*100:+.1f}%). Non-neural controls give TMV {tmv_200['S_max_mean']:.1f}× ({tmv_200['dQY_rel_mean']*100:+.1f}%), F-actin {act_200['S_max_mean']:.1f}× ({act_200['dQY_rel_mean']*100:+.1f}%), PulG {pul_200['S_max_mean']:.1f}× ({pul_200['dQY_rel_mean']*100:+.1f}%).",
            "Distinctive lead" if v["mt_unique"] else "Not unique",
            "is-yes" if v["mt_unique"] else "is-no",
        ),
        (
            "Orientation null control",
            "Does tubulin's biological Trp dipole orientation beat isotropic random dipole angles on the exact same MT coordinates?",
            f"At N = 1,040, MT_rand_orient gives S_max = {ro_0['S_max_mean']:.1f}× (W = 0) and {ro_200['S_max_mean']:.1f}× (W = 200 cm⁻¹), with ΔQY = {ro_200['dQY_rel_mean']*100:+.1f}% vs MT_1JFF {mt1_200['dQY_rel_mean']*100:+.1f}% and MT_6DPU {mt2_200['dQY_rel_mean']*100:+.1f}%.",
            "Geometry dominates" if v["geometry_not_orientation_flag"] else "Orientation helps",
            "is-no" if v["geometry_not_orientation_flag"] else "is-open",
        ),
    ]
    out = ['<div class="verdict">']
    for kicker, text, note, status, cls in rows:
        out.append(
            f'<div class="verdict-row"><div>'
            f'<p class="verdict-kicker">{esc(kicker)}</p>'
            f'<p class="verdict-text">{esc(text)}</p>'
            f'<p class="verdict-note">{esc(note)}</p>'
            f'</div><p class="verdict-status {cls}"><span class="dot" aria-hidden="true"></span>{esc(status)}</p></div>'
        )
    out.append("</div>\n")
    return "\n".join(out)


def build_scaling_chart(summary: dict) -> str:
    """Clean interactive SVG chart of S_max and QY scaling vs Trp count N across assemblies."""
    order = ["MT_1JFF", "MT_6DPU", "TMV_4UDV", "F_actin_6BNO", "PulG_5WDA", "MT_rand_orient", "MT_rand_cyl"]
    series = {}
    for asm in order:
        pts = [r for r in summary["scaling"] if r["assembly"] == asm]
        pts.sort(key=lambda r: r["N"])
        series[asm] = [
            {"N": r["N"], "S": round(r["S_max_mean"], 2), "QY": round(r["QY_mean"] * 100, 2), "dQY": round(r["dQY_rel_mean"] * 100, 2)}
            for r in pts
        ]
    data_json = json.dumps({"order": order, "labels": LABELS, "colors": COLORS, "series": series})
    return f"""<div class="chart-box" id="sr-scaling-box" style="margin:1.5rem 0;padding:1rem;border:1px solid #e5e7eb;border-radius:8px;background:#fff;">
  <div style="display:flex;flex-wrap:wrap;gap:0.5rem;align-items:center;justify-content:space-between;margin-bottom:0.75rem;">
    <strong style="font-size:0.95rem;">Ordered (W = 0) superradiance scaling vs. tryptophan count N</strong>
    <div>
      <button type="button" data-mode="S" class="sr-btn" style="padding:0.25rem 0.6rem;border:1px solid #1d4ed8;background:#1d4ed8;color:#fff;border-radius:4px;cursor:pointer;font-size:0.82rem;">Superradiance S_max</button>
      <button type="button" data-mode="QY" class="sr-btn" style="padding:0.25rem 0.6rem;border:1px solid #d1d5db;background:#fff;color:#111;border-radius:4px;cursor:pointer;font-size:0.82rem;">Thermal QY (%)</button>
    </div>
  </div>
  <svg id="sr-scaling-svg" viewBox="0 0 720 340" style="width:100%;height:auto;display:block;"></svg>
  <div id="sr-scaling-legend" style="display:flex;flex-wrap:wrap;gap:0.6rem 1.1rem;margin-top:0.6rem;font-size:0.8rem;color:#374151;"></div>
</div>
<script>
(function(){{
  const D = {data_json};
  const svg = document.getElementById("sr-scaling-svg");
  const leg = document.getElementById("sr-scaling-legend");
  const btns = document.querySelectorAll("#sr-scaling-box .sr-btn");
  function render(mode){{
    const W=720, H=340, ml=58, mr=20, mt=18, mb=42;
    const pw=W-ml-mr, ph=H-mt-mb;
    let maxN=0, minY=(mode==="S"?0:10), maxY=(mode==="S"?10:15);
    D.order.forEach(k => D.series[k].forEach(p => {{
      if(p.N>maxN) maxN=p.N;
      const v = mode==="S"?p.S:p.QY;
      if(v>maxY) maxY=v;
      if(v<minY) minY=v;
    }}));
    maxY = mode==="S" ? Math.ceil(maxY*1.12) : Math.ceil(maxY+1.5);
    minY = mode==="S" ? 0 : Math.floor(Math.min(minY, 11.5));
    const sx = n => ml + (n/maxN)*pw;
    const sy = v => mt + ph - ((v-minY)/(maxY-minY))*ph;
    let out = "";
    for(let i=0;i<=4;i++){{
      const yv = minY + (maxY-minY)*i/4;
      const y = sy(yv);
      out += `<line x1="${{ml}}" y1="${{y}}" x2="${{W-mr}}" y2="${{y}}" stroke="#e5e7eb" stroke-width="1"/>`;
      out += `<text x="${{ml-8}}" y="${{y+4}}" text-anchor="end" font-size="11" fill="#6b7280">${{mode==="S"?yv.toFixed(0)+"×":yv.toFixed(1)+"%"}}</text>`;
    }}
    if(mode==="QY"){{
      const y0 = sy(12.4);
      out += `<line x1="${{ml}}" y1="${{y0}}" x2="${{W-mr}}" y2="${{y0}}" stroke="#6b7280" stroke-dasharray="4,4" stroke-width="1.2"/>`;
      out += `<text x="${{W-mr-4}}" y="${{y0-5}}" text-anchor="end" font-size="10.5" fill="#4b5563">Isolated Trp QY (12.4%)</text>`;
    }}
    for(const n of [0, 300, 600, 900, 1200]){{
      if(n>maxN+50) continue;
      const x = sx(n);
      out += `<line x1="${{x}}" y1="${{mt}}" x2="${{x}}" y2="${{mt+ph}}" stroke="#f3f4f6" stroke-width="1"/>`;
      out += `<text x="${{x}}" y="${{H-mb+16}}" text-anchor="middle" font-size="11" fill="#6b7280">${{n}}</text>`;
    }}
    out += `<text x="${{ml+pw/2}}" y="${{H-8}}" text-anchor="middle" font-size="12" fill="#374151">Number of tryptophan residues (N)</text>`;
    D.order.forEach(k => {{
      const pts = D.series[k];
      const col = D.colors[k];
      const dash = k.startsWith("MT_rand") ? ' stroke-dasharray="5,4"' : "";
      const sw = k.startsWith("MT_") && !k.startsWith("MT_rand") ? 2.6 : 2.0;
      const d = pts.map((p,i)=>(i===0?"M":"L")+sx(p.N).toFixed(1)+","+sy(mode==="S"?p.S:p.QY).toFixed(1)).join(" ");
      out += `<path d="${{d}}" fill="none" stroke="${{col}}" stroke-width="${{sw}}"${{dash}}/>`;
      pts.forEach(p => {{
        const cx=sx(p.N).toFixed(1), cy=sy(mode==="S"?p.S:p.QY).toFixed(1);
        out += `<circle cx="${{cx}}" cy="${{cy}}" r="3.2" fill="${{col}}"><title>${{D.labels[k]}}: N=${{p.N}}, S_max=${{p.S}}×, QY=${{p.QY}}% (${{p.dQY>=0?"+":""}}${{p.dQY}}%)</title></circle>`;
      }});
    }});
    svg.innerHTML = out;
    leg.innerHTML = D.order.map(k => `<span style="display:inline-flex;align-items:center;gap:5px;"><span style="width:12px;height:3px;background:${{D.colors[k]}};display:inline-block;"></span>${{D.labels[k]}}</span>`).join("");
  }}
  btns.forEach(b => b.addEventListener("click", () => {{
    btns.forEach(x => {{ x.style.background="#fff"; x.style.color="#111"; x.style.borderColor="#d1d5db"; }});
    b.style.background="#1d4ed8"; b.style.color="#fff"; b.style.borderColor="#1d4ed8";
    render(b.dataset.mode);
  }}));
  render("S");
}})();
</script>
"""


def build_matched_bars(summary: dict) -> str:
    """Clean horizontal comparison at matched scale (N≈1,040 Trp) under W=0 and W=200 cm^-1."""
    order = ["MT_1JFF", "MT_6DPU", "TMV_4UDV", "F_actin_6BNO", "PulG_5WDA", "MT_rand_orient", "MT_rand_cyl"]
    items = []
    for asm in order:
        r0 = get_matched(summary, asm, 0.0)
        r200 = get_matched(summary, asm, 200.0)
        items.append((asm, r0["N"], r0["S_max_mean"], r200["S_max_mean"], r200["dQY_rel_mean"] * 100.0))

    max_s200 = max(x[3] for x in items) * 1.15
    max_dqy = max(abs(x[4]) for x in items) * 1.25 + 1.0
    rows_html = []
    for asm, n_trp, s0, s200, dqy in items:
        col = COLORS[asm]
        w_s = min(100.0, max(1.0, (s200 / max_s200) * 100.0))
        dqy_str = f"{dqy:+.1f}%"
        rows_html.append(
            f'<tr>'
            f'<td style="padding:6px 8px;font-weight:{"600" if asm in ("MT_1JFF","MT_6DPU") else "400"};">{esc(LABELS[asm])} <span style="color:#6b7280;font-size:0.8em;">(N={n_trp})</span></td>'
            f'<td style="padding:6px 8px;text-align:right;font-variant-numeric:tabular-nums;">{s0:.1f}×</td>'
            f'<td style="padding:6px 8px;width:28%;"><div style="display:flex;align-items:center;gap:6px;"><div style="height:10px;border-radius:3px;background:{col};width:{w_s:.1f}%;"></div><span style="font-variant-numeric:tabular-nums;font-size:0.86rem;">{s200:.1f}×</span></div></td>'
            f'<td style="padding:6px 8px;text-align:right;font-variant-numeric:tabular-nums;color:{"#059669" if dqy>1 else ("#b91c1c" if dqy<-1 else "#374151")};">{dqy_str}</td>'
            f'</tr>'
        )
    return (
        '<div style="margin:1.5rem 0;overflow-x:auto;">\n'
        '<table style="width:100%;border-collapse:collapse;font-size:0.9rem;">\n'
        '<thead><tr style="border-bottom:2px solid #e5e7eb;text-align:left;">'
        '<th style="padding:6px 8px;">Protein assembly (matched ~1,040 Trp)</th>'
        '<th style="padding:6px 8px;text-align:right;">Ordered S_max (W=0)</th>'
        '<th style="padding:6px 8px;">Disordered S_max (W=200 cm⁻¹)</th>'
        '<th style="padding:6px 8px;text-align:right;">Thermal ΔQY (W=200)</th>'
        '</tr></thead>\n<tbody>\n'
        + "\n".join(rows_html)
        + "\n</tbody></table></div>\n"
    )


def main():
    summary = json.loads((RESULTS / "summary.json").read_text())
    (OUT_DIR / "tiles.html").write_text(build_tiles(summary))
    (OUT_DIR / "verdict.html").write_text(build_verdict(summary))
    (OUT_DIR / "scaling.html").write_text(build_scaling_chart(summary))
    (OUT_DIR / "comparison.html").write_text(build_matched_bars(summary))
    print("Wrote figures to", OUT_DIR)


if __name__ == "__main__":
    main()
