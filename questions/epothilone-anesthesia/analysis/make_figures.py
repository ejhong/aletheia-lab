#!/usr/bin/env python3
"""Generate self-contained HTML/SVG figures for site/figures/epothilone-anesthesia/."""
from __future__ import annotations
import html, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT.parent.parent
RESULTS = ROOT / "results"
OUT = REPO / "site" / "figures" / "epothilone-anesthesia"
OUT.mkdir(parents=True, exist_ok=True)
esc = lambda s: html.escape(str(s), quote=True)


def build_tiles(s: dict) -> str:
    prim = s["meta_analysis"]["meta_brain_penetrant_primary_N16"]
    epod = next(x for x in s["li2025_arms"] if x["drug"] == "Epothilone D")
    vinb = next(x for x in s["li2025_arms"] if x["drug"] == "Vinblastine")
    items = [
        ("+69 s vs −22.7%", "brain-penetrant epothilones move isoflurane in opposite directions: EpoB delayed induction in rats, while EpoD lowered steady-state EC50 in mice", False),
        ("4.5 vs 4.5 s/d", "Khan 2024 post-EpoB latency slope (2.0 d interval) matches their drug-free tolerance group post-pause slope (2.65 d interval) identically", False),
        (f"I² = {prim['I2_pct']:.0f}%", f"extreme heterogeneity across brain-penetrant rodent epothilone arms; random-effects pooled Hedges' g = {prim['pooled_g_RE']:+.2f} (95% CI {prim['ci95_RE'][0]:+.2f} to {prim['ci95_RE'][1]:+.2f}, p = {prim['p_RE']:.2f})", False),
        ("Not consistent", f"in mice, MT stabilizer EpoD (EC50 {epod['ec50_drug']}%) matched MT destabilizer vinblastine ({vinb['ec50_drug']}%) rather than causing resistance", True),
    ]
    return '<div class="tiles">\n' + "\n".join(
        f'<div class="tile"><p class="tile-value{" is-word" if w else ""}">{esc(v)}</p><p class="tile-label">{esc(l)}</p></div>'
        for v, l, w in items
    ) + "\n</div>\n"


def build_verdict(s: dict) -> str:
    prim = s["meta_analysis"]["meta_brain_penetrant_primary_N16"]
    tol = s["khan2024_tolerance_audit"]
    epod = next(x for x in s["li2025_arms"] if x["drug"] == "Epothilone D")
    pac = next(x for x in s["li2025_arms"] if x["drug"] == "Paclitaxel")
    vinb = next(x for x in s["li2025_arms"] if x["drug"] == "Vinblastine")
    rows = [
        ("Sign consistency across brain-penetrant epothilones",
         "Do brain-penetrant microtubule stabilizers reliably shift rodents toward anaesthetic resistance?",
         f"No. Wiest's lab reported slower induction under isoflurane after EpoB in rats (Khan 2024, +69 s, d = 1.9) and mice (Huang 2026, +29 s, d = 0.8), whereas MGH (Li 2025) measured steady-state isoflurane EC50 in mice and found brain-penetrant Epothilone D shifted mice in the opposite direction — 22.7% MORE sensitive (0.75% vs 0.97%, p < 0.01) while altering arterial pH and pCO2.",
         "Opposite directions", "is-no"),
        ("Random-effects pooled rodent effect",
         "When all three brain-penetrant rodent epothilone arms are pooled, is there a reliable net shift toward resistance?",
         f"No. Random-effects meta-analysis gives pooled Hedges' g = {prim['pooled_g_RE']:+.2f} (95% CI {prim['ci95_RE'][0]:+.2f} to {prim['ci95_RE'][1]:+.2f}, p = {prim['p_RE']:.2f}) with extreme heterogeneity (Q = {prim['cochran_Q']:.1f}, I² = {prim['I2_pct']:.1f}%). Results remain null across N = 8..24 sensitivity for Huang 2026 and when including Paclitaxel.",
         "Null / extreme heterogeneity", "is-no"),
        ("Tolerance confound in Khan et al. (2024)",
         "Is the +69 s rat delay cleanly separated from repeated-isoflurane tolerance?",
         "No. All 8 rats received vehicle first (3.1 d intervals) and EpoB second (2.0 d intervals) with no concurrent control arm. Their drug-free tolerance group showed a +69 s early-vs-late shift (p = 0.009) and a post-hiatus slope of +4.5 ± 1.0 s/d (2.65 d intervals) — identical to the +4.5 s/d post-EpoB slope. Even the authors' own conservative 40 s tolerance estimate cuts the residual shift to +29 s (p = 0.059).",
         "Confounded", "is-no"),
        ("Stabilizer vs. destabilizer dissociation (Li 2025)",
         "Do microtubule stabilizers and destabilizers push steady-state isoflurane potency in opposite directions?",
         f"No. In Li 2025, brain-penetrant stabilizer Epothilone D (EC50 {epod['ec50_drug']}%) and destabilizer vinblastine (EC50 {vinb['ec50_drug']}%) produced nearly identical leftward sensitization (−22.7% vs −24.5%), while poorly brain-penetrant paclitaxel shifted marginally rightward ({pac['ec50_drug']}% vs {pac['ec50_sal']}%, +7.1%) alongside weight loss.",
         "Same direction", "is-no"),
    ]
    out = ['<div class="verdict">']
    for k, t, n, st, cls in rows:
        out.append(f'<div class="verdict-row"><div><p class="verdict-kicker">{esc(k)}</p><p class="verdict-text">{esc(t)}</p><p class="verdict-note">{esc(n)}</p></div><p class="verdict-status {cls}"><span class="dot" aria-hidden="true"></span>{esc(st)}</p></div>')
    out.append("</div>\n")
    return "\n".join(out)


def build_forest_svg(s: dict) -> str:
    """Clean forest-plot SVG of all rodent microtubule-modulator arms + pooled RE estimate."""
    studies = list(s["meta_analysis"]["studies_primary_N16"])
    pac = next(x for x in s["li2025_arms"] if x["drug"] == "Paclitaxel")
    vinb = next(x for x in s["li2025_arms"] if x["drug"] == "Vinblastine")
    prim = s["meta_analysis"]["meta_brain_penetrant_primary_N16"]
    rows = [
        ("Khan 2024 · EpoB (Rat, 4% latency)", studies[0]["g"], studies[0]["se_g"], "#1d4ed8"),
        ("Huang 2026 · EpoB (Mouse, latency, N=16*)", studies[2]["g"], studies[2]["se_g"], "#0284c7"),
        ("Li 2025 · EpoD (Mouse, steady-state EC50)", studies[1]["g"], studies[1]["se_g"], "#b91c1c"),
        ("Pooled Brain-Penetrant Epothilones (RE)", prim["pooled_g_RE"], prim["se_RE"], "#111827"),
        ("Li 2025 · Paclitaxel (poor BBB, EC50)", pac["hedges_g"], pac["se_g"], "#d97706"),
        ("Li 2025 · Vinblastine (MT destabilizer, EC50)", vinb["hedges_g"], vinb["se_g"], "#6b7280"),
    ]
    W, H = 720, 275
    ml, mr, mt, mb = 275, 40, 24, 42
    pw = W - ml - mr
    xmin, xmax = -14.0, 6.0
    sx = lambda v: ml + ((v - xmin) / (xmax - xmin)) * pw
    lines = [f'<svg viewBox="0 0 {W} {H}" style="width:100%;height:auto;display:block;border:1px solid #e5e7eb;border-radius:8px;background:#fff;">']
    # Grid
    for xv in [-12, -8, -4, 0, 4]:
        x = sx(xv)
        dash = ' stroke-dasharray="4,4"' if xv != 0 else ""
        col = "#374151" if xv == 0 else "#e5e7eb"
        sw = 1.4 if xv == 0 else 1.0
        lines.append(f'<line x1="{x:.1f}" y1="{mt}" x2="{x:.1f}" y2="{H-mb}" stroke="{col}" stroke-width="{sw}"{dash}/>')
        lines.append(f'<text x="{x:.1f}" y="{H-mb+16}" text-anchor="middle" font-size="11" fill="#6b7280">{xv:+d}</text>')
    lines.append(f'<text x="{sx(-6):.1f}" y="15" text-anchor="middle" font-size="11" fill="#b91c1c">← More sensitive (leftward)</text>')
    lines.append(f'<text x="{sx(3):.1f}" y="15" text-anchor="middle" font-size="11" fill="#1d4ed8">More resistant (rightward) →</text>')
    lines.append(f'<text x="{ml+pw/2:.1f}" y="{H-8}" text-anchor="middle" font-size="11.5" fill="#374151">Standardized effect size (Hedges\' g ± 95% CI)</text>')

    for idx, (lbl, g, se, col) in enumerate(rows):
        y = mt + 24 + idx * 34
        lo, hi = max(xmin, g - 1.96 * se), min(xmax, g + 1.96 * se)
        fw = "700" if idx == 3 else "400"
        if idx == 3:
            lines.append(f'<line x1="12" y1="{y-16}" x2="{W-12}" y2="{y-16}" stroke="#e5e7eb" stroke-width="1"/>')
            lines.append(f'<line x1="12" y1="{y+16}" x2="{W-12}" y2="{y+16}" stroke="#e5e7eb" stroke-width="1"/>')
        lines.append(f'<text x="{ml-10}" y="{y+4}" text-anchor="end" font-size="11.5" font-weight="{fw}" fill="#111827">{esc(lbl)}</text>')
        lines.append(f'<line x1="{sx(lo):.1f}" y1="{y}" x2="{sx(hi):.1f}" y2="{y}" stroke="{col}" stroke-width="2.2"/>')
        if idx == 3:
            cx = sx(g)
            lines.append(f'<polygon points="{cx-6:.1f},{y} {cx:.1f},{y-6} {cx+6:.1f},{y} {cx:.1f},{y+6}" fill="{col}"/>')
        else:
            lines.append(f'<circle cx="{sx(g):.1f}" cy="{y}" r="4.5" fill="{col}"/>')
        lines.append(f'<text x="{W-8}" y="{y+4}" text-anchor="end" font-size="10.5" fill="#374151">{g:+.2f}</text>')
    lines.append("</svg>")
    return "\n".join(lines) + "\n"


def main():
    s = json.loads((RESULTS / "summary.json").read_text())
    (OUT / "tiles.html").write_text(build_tiles(s))
    (OUT / "verdict.html").write_text(build_verdict(s))
    (OUT / "forest.html").write_text(build_forest_svg(s))
    print("Wrote figures to", OUT)


if __name__ == "__main__":
    main()
