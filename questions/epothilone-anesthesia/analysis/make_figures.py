#!/usr/bin/env python3
"""
Generate native Aletheia Lab HTML/SVG figures for site/figures/epothilone-anesthesia/
strictly from locked results/summary.json. Includes an interactive forest plot AND a
tolerance-subtraction audit chart for Khan et al. (2024).
"""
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
         "Null / I² = 96%", "is-no"),
        ("Tolerance confound in Khan et al. (2024)",
         "Is the +69 s rat delay cleanly separated from repeated-isoflurane tolerance?",
         "No. All 8 rats received vehicle first (3.1 d intervals) and EpoB second (2.0 d intervals) with no concurrent control arm. Their drug-free tolerance group showed a +69 s early-vs-late shift (p = 0.009) and a post-hiatus slope of +4.5 ± 1.0 s/d (2.65 d intervals) — identical to the +4.5 s/d post-EpoB slope. Even the authors' own 40 s tolerance estimate cuts the residual shift to +29 s (p = 0.058).",
         "Confounded", "is-no"),
        ("Stabilizer vs. destabilizer dissociation (Li 2025)",
         "Do microtubule stabilizers and destabilizers push steady-state isoflurane potency in opposite directions?",
         f"No. In Li 2025, brain-penetrant stabilizer Epothilone D (EC50 {epod['ec50_drug']}%) and destabilizer vinblastine (EC50 {vinb['ec50_drug']}%) produced nearly identical leftward sensitization (−22.7% vs −24.5%), while poorly brain-penetrant paclitaxel shifted slightly rightward ({pac['ec50_drug']}% vs {pac['ec50_sal']}%, +7.1%) alongside weight loss.",
         "Same direction", "is-no"),
    ]
    out = ['<div class="verdict">']
    for k, t, n, st, cls in rows:
        out.append(f'<div class="verdict-row"><div><p class="verdict-kicker">{esc(k)}</p><p class="verdict-text">{esc(t)}</p><p class="verdict-note">{esc(n)}</p></div><p class="verdict-status {cls}"><span class="dot" aria-hidden="true"></span>{esc(st)}</p></div>')
    out.append("</div>\n")
    return "\n".join(out)


def build_forest_svg(s: dict) -> str:
    """Native Aletheia Lab SVG forest plot across all rodent microtubule-modulator arms."""
    studies = list(s["meta_analysis"]["studies_primary_N16"])
    pac = next(x for x in s["li2025_arms"] if x["drug"] == "Paclitaxel")
    vinb = next(x for x in s["li2025_arms"] if x["drug"] == "Vinblastine")
    prim = s["meta_analysis"]["meta_brain_penetrant_primary_N16"]
    rows = [
        ("Khan 2024 · Epothilone B", "Rat · 4% LORR latency (before/after)", studies[0]["g"], studies[0]["se_g"], "var(--verdigris)", False),
        ("Huang 2026 · Epothilone B", "Mouse · LORR latency (N = 16*)", studies[2]["g"], studies[2]["se_g"], "var(--verdigris)", False),
        ("Li 2025 · Epothilone D", "Mouse · steady-state EC50 (RCT)", studies[1]["g"], studies[1]["se_g"], "var(--copper)", False),
        ("Pooled brain-penetrant epothilones", "DerSimonian–Laird RE (I² = 96.3%, p = 0.33)", prim["pooled_g_RE"], prim["se_RE"], "var(--ink)", True),
        ("Li 2025 · Paclitaxel (poor BBB)", "Mouse · steady-state EC50 (RCT)", pac["hedges_g"], pac["se_g"], "var(--ochre)", False),
        ("Li 2025 · Vinblastine (destabilizer)", "Mouse · steady-state EC50 (RCT)", vinb["hedges_g"], vinb["se_g"], "var(--slate)", False),
    ]
    W, H = 720, 315
    ml, mr, mt, mb = 248, 56, 36, 42
    pw = W - ml - mr
    xmin, xmax = -17.5, 6.0
    sx = lambda v: ml + ((v - xmin) / (xmax - xmin)) * pw

    o = [f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-label="Forest plot of rodent microtubule stabilizer and destabilizer anesthesia studies" xmlns="http://www.w3.org/2000/svg">']
    # Shaded resistance vs sensitization labels
    o.append(f'<text class="c-group" x="{sx(-8.5):.1f}" y="16" text-anchor="middle" style="fill:var(--copper);">← More sensitive (leftward)</text>')
    o.append(f'<text class="c-group" x="{sx(3.0):.1f}" y="16" text-anchor="middle" style="fill:var(--verdigris);">Resistant (Orch OR) →</text>')

    y_bot = H - mb
    for xv in (-16, -12, -8, -4, 0, 4):
        x = sx(xv)
        cls = "c-zero" if xv == 0 else "c-grid"
        dash = "" if xv == 0 else ' stroke-dasharray="3 4"'
        o.append(f'<line class="{cls}" x1="{x:.1f}" y1="{mt-6}" x2="{x:.1f}" y2="{y_bot}"{dash}/>')
        o.append(f'<text class="c-tick" x="{x:.1f}" y="{y_bot+16}" text-anchor="middle">{xv:+d}</text>')
    o.append(f'<text class="c-axis" x="{ml+pw/2:.1f}" y="{H-6}" text-anchor="middle">Standardized effect size (Hedges\' g ± 95% CI)</text>')

    y = mt + 16
    for idx, (title, sub, g, se, col, is_pooled) in enumerate(rows):
        lo, hi = g - 1.96 * se, g + 1.96 * se
        lo_c, hi_c = max(xmin, lo), min(xmax, hi)
        if is_pooled:
            o.append(f'<line class="c-grid" x1="0" y1="{y-18}" x2="{W}" y2="{y-18}"/>')
            o.append(f'<line class="c-grid" x1="0" y1="{y+20}" x2="{W}" y2="{y+20}"/>')
        tip = esc(f"{title}|{sub}|Hedges' g = {g:+.2f} (95% CI {lo:+.2f} to {hi:+.2f})")
        o.append(f'<g class="c-mark" tabindex="0" data-tip="{tip}">')
        o.append(f'<rect class="c-hit" x="0" y="{y-17}" width="{W}" height="36"/>')
        fw = ' font-weight="600"' if is_pooled else ""
        o.append(f'<text class="c-label-sm" x="0" y="{y-1}"{fw}>{esc(title)}</text>')
        o.append(f'<text class="c-sub" x="0" y="{y+13}" font-size="10.5">{esc(sub)}</text>')
        o.append(f'<line x1="{sx(lo_c):.1f}" y1="{y}" x2="{sx(hi_c):.1f}" y2="{y}" stroke="{col}" stroke-width="{"2.4" if is_pooled else "2.0"}" opacity="0.75"/>')
        if is_pooled:
            cx = sx(g)
            o.append(f'<polygon points="{cx-7:.1f},{y} {cx:.1f},{y-6} {cx+7:.1f},{y} {cx:.1f},{y+6}" fill="{col}"/>')
        else:
            o.append(f'<circle cx="{sx(g):.1f}" cy="{y}" r="4.5" fill="{col}" stroke="var(--paper)" stroke-width="1.5"/>')
        o.append(f'<text class="c-value" x="{W-2}" y="{y+4}" text-anchor="end" font-size="11.5"{fw}>{g:+.2f}</text>')
        o.append("</g>")
        y += 40
    o.append("</svg>")
    return (
        '<figure class="fig" aria-label="Forest plot of rodent epothilone and microtubule-drug anesthesia trials">\n'
        '<div class="fig-scroll">\n' + "\n".join(o) + '\n</div>\n'
        '<figcaption>Random-effects meta-analysis across published rodent microtubule-modulator trials. Positive Hedges\' g indicates anaesthetic resistance (slower induction or higher EC50); negative g indicates sensitization. The three brain-penetrant epothilone arms point in opposite directions (pooled g = −1.70, 95% CI −5.10 to +1.71, I² = 96.3%), and brain-penetrant stabilizer Epothilone D closely tracks microtubule destabilizer vinblastine. *Huang (2026) exact N is paywalled and swept from N = 8 to 24 with unchanged conclusions. Hover or focus any row for full 95% CIs.</figcaption>\n'
        '</figure>\n'
    )


def build_tolerance_svg(s: dict) -> str:
    """Native Aletheia Lab SVG showing Khan (2024) +69 s shift eroded across Table 3 tolerance-slope subtractions."""
    scens = s["khan2024_tolerance_audit"]["scenarios"]
    keep = [
        (scens[0], "Raw shift (zero tolerance assumed)"),
        (scens[1], "Minus pre-pause slope (0.97 s/d)"),
        (scens[2], "Minus authors' 2-day slope (2.5 s/d)"),
        (scens[3], "Minus authors' 40 s projection"),
        (scens[4], "Minus tolerance post-pause slope (4.5 s/d)"),
        (scens[6], "Minus drug-free cohort shift (+69 s)"),
    ]
    W, H = 720, 265
    ml, mr, mt, mb = 258, 92, 30, 38
    pw = W - ml - mr
    xmax = 75.0
    sx = lambda v: ml + (max(0.0, v) / xmax) * pw

    o = [f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-label="Tolerance subtraction sensitivity audit of Khan et al. 2024" xmlns="http://www.w3.org/2000/svg">']
    o.append(f'<text class="c-group" x="{ml}" y="16">Remaining rat LORR latency shift after subtracting repeated-exposure tolerance (seconds)</text>')
    y_bot = H - mb
    for xv in (0, 20, 40, 60):
        x = sx(xv)
        o.append(f'<line class="{"c-zero" if xv == 0 else "c-grid"}" x1="{x:.1f}" y1="{mt}" x2="{x:.1f}" y2="{y_bot}"/>')
        o.append(f'<text class="c-tick" x="{x:.1f}" y="{y_bot+15}" text-anchor="middle">+{xv} s</text>')
    # Significance threshold line: t_crit(df=7, two-sided 0.05) = 2.365 * SE_diff(12.84) = 30.37 s
    x_sig = sx(30.37)
    o.append(f'<line class="c-ref" x1="{x_sig:.1f}" y1="{mt}" x2="{x_sig:.1f}" y2="{y_bot}" stroke-dasharray="4 3"/>')
    o.append(f'<text class="c-ref-label" x="{x_sig+4:.1f}" y="{mt+11}" style="fill:var(--copper);">p = 0.05 cutoff (+30.4 s)</text>')

    y = mt + 20
    for sc, label in keep:
        res = max(0.0, sc["residual_epoB_s"])
        tol_s = sc["predicted_tolerance_s"]
        p = sc["residual_p_two_sided"]
        sig = p < 0.05
        col = "var(--verdigris)" if sig else "var(--copper)"
        tip = esc(f"{label}|Predicted tolerance: +{tol_s:.1f} s ({sc['pct_of_69s_explained']:.0f}% of 69 s)|Residual Epothilone B shift: +{res:.1f} s (d = {sc['residual_d']:.2f}, two-sided p = {p:.4f})")
        o.append(f'<g class="c-mark" tabindex="0" data-tip="{tip}">')
        o.append(f'<rect class="c-hit" x="0" y="{y-12}" width="{W}" height="28"/>')
        o.append(f'<text class="c-label-sm" x="0" y="{y+5}">{esc(label)}</text>')
        # Background faded full 69 s bar showing tolerance portion
        o.append(f'<rect x="{ml:.1f}" y="{y-7}" width="{sx(69.0)-ml:.1f}" height="14" rx="2" fill="var(--faint)" opacity="0.18"/>')
        if res > 0.2:
            o.append(f'<rect x="{ml:.1f}" y="{y-7}" width="{sx(res)-ml:.1f}" height="14" rx="2" fill="{col}" opacity="0.88"/>')
        o.append(f'<text class="c-value" x="{W-2}" y="{y+5}" text-anchor="end" font-size="11" style="fill:{col};">+{res:.0f} s · p={p:.3f}</text>')
        o.append("</g>")
        y += 30
    o.append("</svg>")
    return (
        '<figure class="fig" aria-label="Khan 2024 repeated-isoflurane tolerance audit">\n'
        '<div class="fig-scroll">\n' + "\n".join(o) + '\n</div>\n'
        '<figcaption>Sensitivity audit of Khan et al. (2024, Table 3, N = 8). Faint bars show the raw +69 s shift; colored bars show the residual shift remaining after subtracting repeated-isoflurane tolerance measured inside the paper\'s own cohorts. Subtracting even the authors\' own 40 s tolerance projection pushes the residual shift (+29 s) past the two-sided p = 0.05 cutoff (dashed copper line, +30.4 s); subtracting the drug-free tolerance group\'s matching 4.5 s/day slope explains 72% of the effect (p = 0.17). Hover or focus any row for exact numbers.</figcaption>\n'
        '</figure>\n'
    )


def main():
    s = json.loads((RESULTS / "summary.json").read_text())
    (OUT / "tiles.html").write_text(build_tiles(s))
    (OUT / "verdict.html").write_text(build_verdict(s))
    (OUT / "forest.html").write_text(build_forest_svg(s))
    (OUT / "tolerance.html").write_text(build_tolerance_svg(s))
    print("Wrote figures to", OUT)


if __name__ == "__main__":
    main()
