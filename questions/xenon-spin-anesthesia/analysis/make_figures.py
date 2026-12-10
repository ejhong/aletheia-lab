#!/usr/bin/env python3
"""Generate self-contained HTML/SVG figures for site/figures/xenon-spin-anesthesia/."""
from __future__ import annotations
import html, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT.parent.parent
RESULTS = ROOT / "results"
OUT = REPO / "site" / "figures" / "xenon-spin-anesthesia"
OUT.mkdir(parents=True, exist_ok=True)
esc = lambda s: html.escape(str(s), quote=True)


def build_tiles(s: dict) -> str:
    li = s["li2018_audit"]
    sm = s["smith2021_audit"]
    bf_sm = li["bayes_factors"]["BF_spin_vs_mass"]
    sw_N = sm["sweeps"]["TrpN_smith_window"]
    sw_H = sm["sweeps"]["TrpH_beta_smith_window"]
    drift = li["isoflurane_confound"]["c_iso_drift_pct_explaining_full_gap"]
    items = [
        ("4.55×", "understatement of pure-xenon SDs in Li 2018: dividing ED50 by the 0.22 xenon fraction without scaling the ±4–7% SDs turns true ±18–32% SDs into ±4–7%", False),
        (f"BF = {bf_sm:.1f}", "BIC Bayes factor favoring nuclear spin over linear atomic mass on Li 2018's 4 isotopes — real separation in-sample, but all spin isotopes are the two lightest and 78% of potency came from isoflurane", False),
        (f"{sw_N['matching_fraction_pct']:.1f}% / {sw_H['matching_fraction_pct']:.1f}%", f"of the (a1', k, r) parameter grid reproduces Li 2018 for Trp-N vs Trp-βH, and 0% works at free-superoxide relaxation rates (T₂ ≤ 1 ns; requires T₂ ≥ {sw_N['min_T2_ns_required']:.1f} ns)", False),
        ("Unreplicated", f"a {drift:.3f}% isoflurane chamber drift alone equals the full 7% xenon gap; an isoflurane-free hyperbaric 130Xe test is needed", True),
    ]
    return '<div class="tiles">\n' + "\n".join(
        f'<div class="tile"><p class="tile-value{" is-word" if w else ""}">{esc(v)}</p><p class="tile-label">{esc(l)}</p></div>'
        for v, l, w in items
    ) + "\n</div>\n"


def build_verdict(s: dict) -> str:
    li = s["li2018_audit"]
    sm = s["smith2021_audit"]
    mix = li["mixed_gas_spin_vs_nospin"]
    bf = li["bayes_factors"]
    sw_N = sm["sweeps"]["TrpN_smith_window"]
    sw_H = sm["sweeps"]["TrpH_beta_smith_window"]
    sw_o2 = sm["sweeps"]["TrpN_realistic_O2_T2_lt_1ns"]
    rows = [
        ("Measured mixed-gas shift (Li 2018)",
         "On the raw measured mixed-gas data (with 0.50% isoflurane), is the difference between spin-0 and spin-bearing xenon statistically real?",
         f"Yes in-sample: 132Xe/134Xe (15.5% mean, n=40) vs 129Xe/131Xe (22.5% mean, n=40) gives +7.0% atm (Cohen's d = {mix['cohens_d']:.2f}, Welch t = {mix['t_welch']:.2f}, p = {mix['p_two_sided']:.2e}). Because the two spin-bearing isotopes are also the two lightest (129, 131 vs 132, 134), nuclear spin beats linear atomic mass with BIC Bayes factor BF = {bf['BF_spin_vs_mass']:.1f} — strong in-sample, but still confounded with mass and a single unreplicated protocol.",
         "Real in-sample, confounded", "is-open"),
        ("Pure-xenon error-bar audit (Li 2018)",
         "Are the published pure-xenon uncertainties (70±4%, 72±5%, 99±5%, 105±7%) properly propagated?",
         f"No. Isoflurane (0.50% / 0.64% = 78.1%) supplied nearly four-fifths of the anaesthetic effect, leaving a xenon fraction of 0.22. Li 2018 divided the mixed-gas means (15, 16, 22, 23%) by 0.22 to get 70–105% but copied the unscaled ±4–7% SDs verbatim. Properly propagated, the individual-mouse SDs are ±18.2% to ±31.8% (4.55× larger), and an unrecorded {li['isoflurane_confound']['c_iso_drift_pct_explaining_full_gap']:.3f}% chamber drift in isoflurane accounts for the entire 7% xenon gap.",
         "4.55× understated SDs", "is-no"),
        ("Radical-pair spin model rebuild (Smith 2021)",
         "Does our exact quantum spin-dynamics rebuild reproduce Smith et al. (2021), and how finely tuned is it?",
         f"Exact match at their optimal point (a1' = 1896 µT, k = 8.6×10⁷ s⁻¹, r = 1.0×10⁶ s⁻¹): SR_129 = {sm['reproduction_at_smith_opt']['SR_129_rebuilt']:.3f} (paper 0.70), SR_131 = {sm['reproduction_at_smith_opt']['SR_131_rebuilt']:.3f} (paper 0.71). Across the DFT hyperfine and (k, r) search grid, {sw_N['matching_fraction_pct']:.1f}% of points match Li 2018 for Trp indole-N and {sw_H['matching_fraction_pct']:.1f}% for Trp β-hydrogen.",
         "Reproduced", "is-open"),
        ("Superoxide relaxation constraint (T₂ ≤ 1 ns)",
         "Does the proposed [O₂•⁻ TrpH•+] radical-pair model work at realistic free-superoxide spin-relaxation rates (r ≥ 10⁹ s⁻¹)?",
         f"No: {sw_o2['matching_points']} of {sw_o2['total_grid_points']} parameter points match when r ≥ 10⁹ s⁻¹ (T₂ ≤ 1 ns, Player & Hore 2019). The model requires spin coherence T₂ ≥ {sw_N['min_T2_ns_required']:.1f} ns for Trp-N (and ≥ {sw_H['min_T2_ns_required']:.1f} ns for Trp β-H) — at least an order of magnitude slower than free superoxide in solution — and note it operates in NMDA receptors with no microtubules needed.",
         "Fails at T₂ ≤ 1 ns", "is-no"),
    ]
    out = ['<div class="verdict">']
    for k, t, n, st, cls in rows:
        out.append(f'<div class="verdict-row"><div><p class="verdict-kicker">{esc(k)}</p><p class="verdict-text">{esc(t)}</p><p class="verdict-note">{esc(n)}</p></div><p class="verdict-status {cls}"><span class="dot" aria-hidden="true"></span>{esc(st)}</p></div>')
    out.append("</div>\n")
    return "\n".join(out)


def build_heatmap_svg(s: dict) -> str:
    """2D (k, r) combined-error heatmap for Smith 2021 showing the forbidden T2 <= 1 ns superoxide wall."""
    hm = s["smith2021_audit"]["kr_heatmap"]
    k_vals, r_vals, ce = hm["k_vals"], hm["r_vals"], hm["combined_error"]
    nk, nr = len(k_vals), len(r_vals)
    W, H = 680, 340
    ml, mr, mt, mb = 78, 120, 28, 48
    pw, ph = W - ml - mr, H - mt - mb
    cw, ch = pw / nk, ph / nr

    def color(v):
        if v <= 0.08: return "#1d4ed8"
        if v <= 0.16: return "#3b82f6"
        if v <= 0.25: return "#93c5fd"
        if v <= 0.40: return "#fde68a"
        return "#f3f4f6"

    out = [f'<svg viewBox="0 0 {W} {H}" style="width:100%;height:auto;display:block;border:1px solid #e5e7eb;border-radius:8px;background:#fff;">']
    out.append(f'<text x="{ml+pw/2:.1f}" y="18" text-anchor="middle" font-size="12" font-weight="600" fill="#111827">Smith 2021 Radical-Pair Fit Error |Pot−SR| across Reaction Rate k and Relaxation Rate r</text>')
    for j in range(nr):
        y = mt + ph - (j + 1) * ch
        for i in range(nk):
            x = ml + i * cw
            v = ce[j][i]
            out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw+0.4:.1f}" height="{ch+0.4:.1f}" fill="{color(v)}"><title>k={k_vals[i]:.2e} s⁻¹, r={r_vals[j]:.2e} s⁻¹ (T₂={1e9/r_vals[j]:.1f} ns): combined error={v:.3f}</title></rect>')
    # Horizontal dashed line at r = 1e9 s^-1 (T2 = 1 ns free superoxide wall)
    import math
    log_r0, log_r1 = math.log10(r_vals[0]), math.log10(r_vals[-1])
    y_1ns = mt + ph - ((9.0 - log_r0) / (log_r1 - log_r0)) * ph
    out.append(f'<line x1="{ml}" y1="{y_1ns:.1f}" x2="{ml+pw}" y2="{y_1ns:.1f}" stroke="#b91c1c" stroke-width="2" stroke-dasharray="6,4"/>')
    out.append(f'<text x="{ml+6}" y="{y_1ns-6:.1f}" font-size="11" font-weight="600" fill="#b91c1c">↑ Free O₂•⁻ wall (r ≥ 10⁹ s⁻¹, T₂ ≤ 1 ns): 0% match</text>')
    # Axes labels
    for tick_exp in [6, 7, 8, 9]:
        log_k0, log_k1 = math.log10(k_vals[0]), math.log10(k_vals[-1])
        xk = ml + ((tick_exp - log_k0) / (log_k1 - log_k0)) * pw
        out.append(f'<text x="{xk:.1f}" y="{H-mb+16}" text-anchor="middle" font-size="11" fill="#4b5563">10^{tick_exp}</text>')
    for tick_exp in [6, 7, 8, 9, 10]:
        yr = mt + ph - ((tick_exp - log_r0) / (log_r1 - log_r0)) * ph
        out.append(f'<text x="{ml-8}" y="{yr+4:.1f}" text-anchor="end" font-size="11" fill="#4b5563">10^{tick_exp}</text>')
    out.append(f'<text x="{ml+pw/2:.1f}" y="{H-10}" text-anchor="middle" font-size="11.5" fill="#374151">Radical-pair reaction rate k (s⁻¹)</text>')
    out.append(f'<text x="18" y="{mt+ph/2:.1f}" text-anchor="middle" font-size="11.5" fill="#374151" transform="rotate(-90 18 {mt+ph/2:.1f})">Spin relaxation rate r = 1/T₂ (s⁻¹)</text>')
    # Legend
    lx = ml + pw + 14
    for idx, (col, txt) in enumerate([("#1d4ed8","≤ 0.08 (fit)"), ("#3b82f6","0.08–0.16"), ("#93c5fd","0.16–0.25"), ("#fde68a","0.25–0.40"), ("#f3f4f6","> 0.40 (fail)")]):
        ly = mt + 20 + idx * 22
        out.append(f'<rect x="{lx}" y="{ly}" width="14" height="14" fill="{col}" stroke="#d1d5db"/>')
        out.append(f'<text x="{lx+20}" y="{ly+11}" font-size="10.5" fill="#374151">{txt}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main():
    s = json.loads((RESULTS / "summary.json").read_text())
    (OUT / "tiles.html").write_text(build_tiles(s))
    (OUT / "verdict.html").write_text(build_verdict(s))
    (OUT / "heatmap.html").write_text(build_heatmap_svg(s))
    print("Wrote figures to", OUT)


if __name__ == "__main__":
    main()
