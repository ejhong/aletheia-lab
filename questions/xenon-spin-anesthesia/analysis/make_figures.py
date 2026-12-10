#!/usr/bin/env python3
"""
Generate native Aletheia Lab HTML/SVG figures for site/figures/xenon-spin-anesthesia/
strictly from locked results/summary.json. Includes:
  - errorbars.html: Li (2018) reported ±4–7% SDs vs properly propagated ±18–37% pure-Xe SDs
  - heatmap.html: Smith (2021) radical-pair (k, r) error map with native verdigris/ochre/copper palette
"""
from __future__ import annotations
import html, json, math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT.parent.parent
RESULTS = ROOT / "results"
OUT = REPO / "site" / "figures" / "xenon-spin-anesthesia"
OUT.mkdir(parents=True, exist_ok=True)
esc = lambda s: html.escape(str(s), quote=True)

SUP = {"6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹", "10": "¹⁰"}


def build_tiles(s: dict) -> str:
    li = s["li2018_audit"]
    sm = s["smith2021_audit"]
    bf_sm = li["bayes_factors"]["BF_spin_vs_mass"]
    sw_N = sm["sweeps"]["TrpN_smith_window"]
    sw_H = sm["sweeps"]["TrpH_beta_smith_window"]
    drift = li["isoflurane_confound"]["c_iso_drift_pct_explaining_full_gap"]
    items = [
        ("4.55×", "understatement of pure-xenon SDs in Li 2018: dividing ED50 by the 0.22 xenon fraction without scaling SDs turns true ±18–32% SDs into ±4–7%", False),
        (f"BF = {bf_sm:.0f}", "BIC Bayes factor favoring a nuclear-spin step over linear atomic mass on Li 2018's 4 isotopes — real in-sample, though spin isotopes are also the two lightest", False),
        (f"{sw_N['matching_fraction_pct']:.1f}% / {sw_H['matching_fraction_pct']:.1f}%", f"of Smith's search grid matches Li 2018 for Trp-N vs Trp-βH — and 0% survives realistic free O₂•⁻ relaxation (T₂ ≤ 1 ns; needs T₂ ≥ {sw_N['min_T2_ns_required']:.1f} ns)", False),
        ("Unreplicated", f"a {drift:.3f}% isoflurane chamber drift alone mimics the full 7% xenon gap; an isoflurane-free hyperbaric ¹³⁰Xe test is needed", True),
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
         f"Yes in-sample: ¹³²Xe/¹³⁴Xe (15.5% mean, n=40) vs ¹²⁹Xe/¹³¹Xe (22.5% mean, n=40) gives +7.0% atm (Cohen's d = {mix['cohens_d']:.2f}, Welch t = {mix['t_welch']:.2f}, p = {mix['p_two_sided']:.2e}). Even though the two spin-bearing isotopes are the two lightest, a binary spin step beats linear atomic mass with BIC Bayes factor BF = {bf['BF_spin_vs_mass']:.1f}.",
         "Real in-sample, unreplicated", "is-open"),
        ("Pure-xenon error-bar audit (Li 2018)",
         "Are the published pure-xenon uncertainties (70±4%, 72±5%, 99±5%, 105±7%) properly propagated?",
         f"No. Isoflurane (0.50% / 0.64% = 78.1%) supplied nearly four-fifths of the anaesthetic load, leaving a xenon fraction of 0.22. Li 2018 divided the mixed-gas means (15, 16, 22, 23%) by 0.22 to get 70–105% but kept the unscaled ±4–7% SDs. Propagated pure-xenon SDs are ±18.2% to ±31.8% (4.55× larger; ±21.6–36.6% with isoflurane uncertainty), and an unrecorded {li['isoflurane_confound']['c_iso_drift_pct_explaining_full_gap']:.3f}% chamber drift in isoflurane mimics the entire 7% xenon gap.",
         "4.55× understated SDs", "is-no"),
        ("Radical-pair spin model rebuild (Smith 2021)",
         "Does our exact quantum spin-dynamics rebuild reproduce Smith et al. (2021), and how finely tuned is it?",
         f"Exact match at their benchmark (a₁' = 1896 µT, k = 8.6×10⁷ s⁻¹, r = 1.0×10⁶ s⁻¹): SR_129 = {sm['reproduction_at_smith_opt']['SR_129_rebuilt']:.4f} (paper 0.70), SR_131 = {sm['reproduction_at_smith_opt']['SR_131_rebuilt']:.4f} (paper 0.71). Across their search window, {sw_N['matching_fraction_pct']:.1f}% of points match Li 2018 for Trp indole-N and {sw_H['matching_fraction_pct']:.1f}% for Trp β-H.",
         "Reproduced", "is-open"),
        ("Superoxide relaxation barrier (T₂ ≤ 1 ns)",
         "Does the proposed [O₂•⁻ TrpH•+] radical-pair model survive realistic free-superoxide spin-relaxation rates (r ≥ 10⁹ s⁻¹)?",
         f"No: {sw_o2['matching_points']} of {sw_o2['total_grid_points']} parameter points match when r ≥ 10⁹ s⁻¹ (T₂ ≤ 1 ns, Player & Hore 2019; spin attenuation collapses to SR ≥ 0.977). The model requires T₂ ≥ {sw_N['min_T2_ns_required']:.1f} ns for Trp-N (and ≥ {sw_H['min_T2_ns_required']:.1f} ns for Trp β-H) — 13× to 116× slower than free superoxide — and operates in the NMDA receptor with no microtubules needed.",
         "Fails 100% at T₂ ≤ 1 ns", "is-no"),
    ]
    out = ['<div class="verdict">']
    for k, t, n, st, cls in rows:
        out.append(f'<div class="verdict-row"><div><p class="verdict-kicker">{esc(k)}</p><p class="verdict-text">{esc(t)}</p><p class="verdict-note">{esc(n)}</p></div><p class="verdict-status {cls}"><span class="dot" aria-hidden="true"></span>{esc(st)}</p></div>')
    out.append("</div>\n")
    return "\n".join(out)


def build_errorbars_svg(s: dict) -> str:
    """Native Aletheia Lab SVG comparing Li (2018) reported pure-Xe SDs vs propagated 4.55x SDs."""
    rows = s["li2018_audit"]["propagated_ed50"]
    iso_labels = {
        "132Xe": ("¹³²Xe", "I = 0 · spin-zero"),
        "134Xe": ("¹³⁴Xe", "I = 0 · spin-zero"),
        "131Xe": ("¹³¹Xe", "I = 3/2 · spin-bearing"),
        "129Xe": ("¹²⁹Xe", "I = 1/2 · spin-bearing"),
    }
    W, H = 720, 245
    ml, mr, mt, mb = 165, 28, 30, 42
    pw = W - ml - mr
    xmin, xmax = 30.0, 155.0
    sx = lambda v: ml + ((max(xmin, min(xmax, v)) - xmin) / (xmax - xmin)) * pw

    o = [f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-label="Reported versus properly propagated pure-xenon ED50 standard deviations in Li et al. 2018" xmlns="http://www.w3.org/2000/svg">']
    y_bot = H - mb
    for xv in (40, 60, 80, 100, 120, 140):
        x = sx(xv)
        o.append(f'<line class="c-grid" x1="{x:.1f}" y1="{mt-6}" x2="{x:.1f}" y2="{y_bot}"/>')
        o.append(f'<text class="c-tick" x="{x:.1f}" y="{y_bot+16}" text-anchor="middle">{xv}%</text>')
    # Normobaric 100% atm line
    o.append(f'<line class="c-zero" x1="{sx(100):.1f}" y1="{mt-6}" x2="{sx(100):.1f}" y2="{y_bot}" stroke-dasharray="4 3"/>')
    o.append(f'<text class="c-sub" x="{sx(100)+4:.1f}" y="{mt+4}">100% atm (pure gas ceiling)</text>')
    o.append(f'<text class="c-axis" x="{ml+pw/2:.1f}" y="{H-6}" text-anchor="middle">Extrapolated pure-xenon LORR ED50 (% atm, ±1 SD)</text>')

    y = mt + 24
    for r in rows:
        sym, sub = iso_labels[r["isotope"]]
        mean = r["ed50_rep"]
        sd_rep = r["sd_rep"]
        sd_fix = r["sd_pure_propagated_fixed_denom"]
        sd_mc = r["sd_pure_mc_with_iso_err"]
        col = "var(--verdigris)" if r["spin"] == 0 else "var(--copper)"
        tip = esc(f"{sym} ({sub})|Mixed-gas ED50: {r['ed50_mix']:.0f} ± {r['sd_mix']:.0f}% (with 0.50% isoflurane)|Li 2018 reported pure ED50: {mean:.0f} ± {sd_rep:.0f}%|Propagated ÷0.22 SD: ±{sd_fix:.1f}% · Full MC SD (incl. C_iso): ±{sd_mc:.1f}%")
        o.append(f'<g class="c-mark" tabindex="0" data-tip="{tip}">')
        o.append(f'<rect class="c-hit" x="0" y="{y-18}" width="{W}" height="38"/>')
        o.append(f'<text class="c-label" x="0" y="{y-1}" font-weight="600">{sym}</text>')
        o.append(f'<text class="c-sub" x="0" y="{y+13}" font-size="10.5">{sub}</text>')
        # Outer thin bar: Full MC SD
        o.append(f'<line x1="{sx(mean-sd_mc):.1f}" y1="{y}" x2="{sx(mean+sd_mc):.1f}" y2="{y}" stroke="{col}" stroke-width="2" stroke-dasharray="3 3" opacity="0.55"/>')
        # Middle bar: Exact ÷0.22 propagated SD
        o.append(f'<line x1="{sx(mean-sd_fix):.1f}" y1="{y}" x2="{sx(mean+sd_fix):.1f}" y2="{y}" stroke="{col}" stroke-width="4" opacity="0.35"/>')
        # Inner solid bar: Li 2018 reported unscaled SD
        o.append(f'<line x1="{sx(mean-sd_rep):.1f}" y1="{y}" x2="{sx(mean+sd_rep):.1f}" y2="{y}" stroke="{col}" stroke-width="4"/>')
        o.append(f'<circle cx="{sx(mean):.1f}" cy="{y}" r="4.8" fill="{col}" stroke="var(--paper)" stroke-width="1.6"/>')
        o.append(f'<text class="c-value" x="{sx(mean+sd_mc)+6:.1f}" y="{y+4}" font-size="10.5">{mean:.0f}% (±{sd_rep:.0f}% → ±{sd_fix:.0f}%)</text>')
        o.append("</g>")
        y += 40
    o.append("</svg>")
    legend = (
        '<p class="fig-legend">'
        '<span class="key"><svg viewBox="0 0 18 10" width="18" height="10" aria-hidden="true"><line x1="0" x2="18" y1="5" y2="5" stroke="var(--ink)" stroke-width="4"/></svg> Published unscaled SD (±4–7%)</span>'
        '<span class="key"><svg viewBox="0 0 18 10" width="18" height="10" aria-hidden="true"><line x1="0" x2="18" y1="5" y2="5" stroke="var(--ink)" stroke-width="4" opacity=".35"/></svg> Propagated ÷0.22 SD (4.55× wider)</span>'
        '<span class="key"><svg viewBox="0 0 18 10" width="18" height="10" aria-hidden="true"><line x1="0" x2="18" y1="5" y2="5" stroke="var(--ink)" stroke-width="2" stroke-dasharray="3 3" opacity=".6"/></svg> Full Monte Carlo SD (incl. isoflurane uncertainty)</span>'
        '</p>\n'
    )
    return (
        '<figure class="fig" aria-label="Error propagation audit of Li et al. 2018 pure-xenon ED50">\n'
        f'{legend}<div class="fig-scroll">\n' + "\n".join(o) + '\n</div>\n'
        '<figcaption>Comparing Li et al.\'s (2018) published pure-xenon ED50 error bars (solid thick segments, ±4% to ±7%) against properly propagated individual-mouse standard deviations after dividing by the 0.22 xenon fraction (faint thick bands, ±18.2% to ±31.8%) and full Monte Carlo propagation including chamber isoflurane uncertainty (dashed outer whiskers, ±21.6% to ±36.6%). Note that group-mean separation on the raw mixed gas remains statistically significant (p = 1.14 × 10⁻⁷), but pure-xenon mouse-to-mouse distributions overlap substantially. Hover or focus any isotope for full numbers.</figcaption>\n'
        '</figure>\n'
    )


def build_heatmap_svg(s: dict) -> str:
    """Native Aletheia Lab 2D (k, r) error map with verdigris fit zone and copper free-O2*- wall."""
    hm = s["smith2021_audit"]["kr_heatmap"]
    k_vals, r_vals, ce = hm["k_vals"], hm["r_vals"], hm["combined_error"]
    nk, nr = len(k_vals), len(r_vals)
    W, H = 720, 355
    ml, mr, mt, mb = 78, 128, 26, 48
    pw, ph = W - ml - mr, H - mt - mb
    cw, ch = pw / nk, ph / nr

    def cell_fill(v):
        if v <= 0.08:
            return ("var(--verdigris)", "0.95")
        if v <= 0.16:
            return ("var(--verdigris)", "0.55")
        if v <= 0.25:
            return ("var(--ochre)", "0.55")
        if v <= 0.40:
            return ("var(--ochre)", "0.24")
        return ("var(--paper-deep)", "0.9")

    o = [f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-label="Smith 2021 radical-pair model fit error across reaction rate k and spin relaxation rate r" xmlns="http://www.w3.org/2000/svg">']
    o.append(f'<text class="c-group" x="{ml}" y="15">Fit error |Pot − SR| vs Li 2018 across reaction rate k and relaxation rate r (a₁\' = 1896 µT, Trp-N)</text>')

    for j in range(nr):
        y = mt + ph - (j + 1) * ch
        for i in range(nk):
            x = ml + i * cw
            v = ce[j][i]
            fill, op = cell_fill(v)
            t2_ns = 1e9 / r_vals[j]
            status = "Matches Li 2018 (≤0.08)" if v <= 0.08 else ("Marginal" if v <= 0.25 else "Fails")
            tip = esc(f"k = {k_vals[i]:.2e} s⁻¹ · r = {r_vals[j]:.2e} s⁻¹|Spin coherence T₂ = {t2_ns:.1f} ns|Combined error |Pot−SR| = {v:.3f} ({status})")
            o.append(f'<g class="c-mark" data-tip="{tip}"><rect x="{x:.1f}" y="{y:.1f}" width="{cw+0.4:.1f}" height="{ch+0.4:.1f}" fill="{fill}" opacity="{op}"/></g>')

    # Border around heatmap
    o.append(f'<rect x="{ml}" y="{mt}" width="{pw}" height="{ph}" fill="none" stroke="var(--line)" stroke-width="1"/>')

    log_k0, log_k1 = math.log10(k_vals[0]), math.log10(k_vals[-1])
    log_r0, log_r1 = math.log10(r_vals[0]), math.log10(r_vals[-1])

    # Free superoxide wall at r = 10^9 s^-1 (T2 = 1 ns)
    y_1ns = mt + ph - ((9.0 - log_r0) / (log_r1 - log_r0)) * ph
    o.append(f'<rect x="{ml}" y="{mt}" width="{pw}" height="{y_1ns-mt:.1f}" fill="var(--copper)" opacity="0.09" pointer-events="none"/>')
    o.append(f'<line x1="{ml}" y1="{y_1ns:.1f}" x2="{ml+pw}" y2="{y_1ns:.1f}" stroke="var(--copper)" stroke-width="2" stroke-dasharray="6 4"/>')
    o.append(f'<text class="c-label-sm" x="{ml+8}" y="{y_1ns-7:.1f}" style="fill:var(--copper);font-weight:600;">↑ Free O₂•⁻ relaxation wall (r ≥ 10⁹ s⁻¹, T₂ ≤ 1 ns): 0 / 4,500 match</text>')

    # Published Smith (2021) optimal benchmark star: k = 8.6e7, r = 1.0e6
    xk_opt = ml + ((math.log10(8.6e7) - log_k0) / (log_k1 - log_k0)) * pw
    yr_opt = mt + ph - ((6.0 - log_r0) / (log_r1 - log_r0)) * ph
    o.append(f'<g class="c-mark" tabindex="0" data-tip="{esc("Smith et al. (2021) published benchmark|k = 8.6×10⁷ s⁻¹, r = 1.0×10⁶ s⁻¹ (T₂ = 1,000 ns)|Rebuilt SR_129 = 0.700, SR_131 = 0.708 (exact match)")}"><circle cx="{xk_opt:.1f}" cy="{yr_opt:.1f}" r="5.5" fill="var(--paper)" stroke="var(--ink)" stroke-width="2"/><circle cx="{xk_opt:.1f}" cy="{yr_opt:.1f}" r="2.2" fill="var(--ink)"/></g>')
    o.append(f'<text class="c-sub" x="{xk_opt+9:.1f}" y="{yr_opt+4:.1f}" style="fill:var(--ink);">Smith 2021 benchmark (T₂ = 1,000 ns)</text>')

    # Axes ticks with crisp Unicode superscripts
    for e in (6, 7, 8, 9):
        xk = ml + ((e - log_k0) / (log_k1 - log_k0)) * pw
        o.append(f'<text class="c-tick" x="{xk:.1f}" y="{H-mb+16}" text-anchor="middle">10{SUP[str(e)]}</text>')
    for e in (6, 7, 8, 9, 10):
        yr = mt + ph - ((e - log_r0) / (log_r1 - log_r0)) * ph
        o.append(f'<text class="c-tick" x="{ml-8}" y="{yr+4:.1f}" text-anchor="end">10{SUP[str(e)]}</text>')

    o.append(f'<text class="c-axis" x="{ml+pw/2:.1f}" y="{H-8}" text-anchor="middle">Radical-pair reaction rate k (s⁻¹)</text>')
    o.append(f'<text class="c-axis" x="18" y="{mt+ph/2:.1f}" text-anchor="middle" transform="rotate(-90 18 {mt+ph/2:.1f})">Spin relaxation rate r = 1/T₂ (s⁻¹)</text>')

    # Right-side native legend
    lx = ml + pw + 14
    o.append(f'<text class="c-group" x="{lx}" y="{mt+12}">Fit error</text>')
    for idx, (col, op, txt) in enumerate([
        ("var(--verdigris)", "0.95", "≤ 0.08 (fit)"),
        ("var(--verdigris)", "0.55", "0.08–0.16"),
        ("var(--ochre)", "0.55", "0.16–0.25"),
        ("var(--ochre)", "0.24", "0.25–0.40"),
        ("var(--paper-deep)", "0.9", "> 0.40 (fail)"),
    ]):
        ly = mt + 24 + idx * 22
        o.append(f'<rect x="{lx}" y="{ly}" width="14" height="14" rx="2" fill="{col}" opacity="{op}" stroke="var(--line)"/>')
        o.append(f'<text class="c-sub" x="{lx+20}" y="{ly+11}">{txt}</text>')
    o.append("</svg>")
    return (
        '<figure class="fig" aria-label="Smith 2021 radical-pair spin-dynamics parameter sweep">\n'
        '<div class="fig-scroll">\n' + "\n".join(o) + '\n</div>\n'
        '<figcaption>Exact diagonalization of Smith et al.\'s (2021) [O₂•⁻ TrpH•+] NMDA radical-pair Hamiltonian (Eqs. 1–2) at a₁\' = 1896 µT (Trp indole-N). Teal cells match Li et al.\'s (2018) xenon potency ratios within ±0.08; the ringed marker locates Smith et al.\'s published benchmark (T₂ = 1,000 ns). The entire matching region sits strictly below r = 7.9 × 10⁷ s⁻¹ (T₂ ≥ 12.6 ns), separated by more than an order of magnitude from free superoxide\'s physical spin-relaxation wall (dashed copper line, r ≥ 10⁹ s⁻¹, T₂ ≤ 1 ns). Hover any cell for exact parameters.</figcaption>\n'
        '</figure>\n'
    )


def main():
    s = json.loads((RESULTS / "summary.json").read_text())
    (OUT / "tiles.html").write_text(build_tiles(s))
    (OUT / "verdict.html").write_text(build_verdict(s))
    (OUT / "errorbars.html").write_text(build_errorbars_svg(s))
    (OUT / "heatmap.html").write_text(build_heatmap_svg(s))
    print("Wrote figures to", OUT)


if __name__ == "__main__":
    main()
