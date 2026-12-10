# Protocol — Does Microtubule Stabilization Consistently Delay General Anesthesia in Rodents? (`epothilone-anesthesia`, Issue #150)

## 1. Exact Question

Proponents of Orch OR and microtubule-mediated anaesthesia cite **Khan, Huang, Timuçin, ..., Wiest (*eNeuro*, Aug 2024, `PMC11363512`)** — where subcutaneous Epothilone B (`0.75 mg/kg`) delayed rat `4%` isoflurane loss of righting reflex (LORR) latency by `+69 s` (`Cohen's d = 1.9`) — and its mouse follow-up **Huang, Qiu, Yu, ..., Wiest (*Neuropharmacology*, Apr 2026, `PMID 41519196`, `+29 s`, `d = 0.8`)** as in vivo proof that stabilizing neuronal microtubules causes general anaesthetic resistance. However, an independent randomized study from Massachusetts General Hospital (**Li, You, Ren, ..., Mao & Martyn, *BMC Anesthesiology*, Feb 2025, `PMC11869693`**) tested prolonged brain-penetrant **Epothilone D**, poorly brain-penetrant **Paclitaxel**, microtubule destabilizer **Vinblastine**, and **Morphine** on steady-state isoflurane `LORR EC50` in mice and reported shifts in the opposite direction for Epothilone D.

**Exact question:** Across all published rodent studies testing brain-penetrant epothilone microtubule stabilizers against isoflurane anaesthesia:
1. Does brain-penetrant microtubule stabilization **consistently** shift rodent anaesthetic sensitivity toward resistance (sign consistency, pooled random-effects Hedges' `g`, and heterogeneity `I²`)?
2. How much of **Khan et al. (2024)**'s `+69 s` rat latency shift is explained by repeated-isoflurane tolerance when evaluated against the paper's own Table 3 tolerance slopes and inter-session interval shift (`3.1 d` pre-EpoB → `2.0 d` post-EpoB)?
3. In **Li et al. (2025)**, do microtubule stabilizers (Epothilone D, Paclitaxel) and a microtubule destabilizer (Vinblastine) separate in opposite directions on steady-state `EC50` and `1.2%` latency?

## 2. Primary Data & Extraction Rules

All numbers are taken verbatim from the three primary peer-reviewed rodent papers (plus two non-rodent/clinical contextual studies — **Emerson et al. 2013**, *Xenopus* tadpoles, `PMC3671381`, and **Linganna et al. 2015**, human surgical charts — reported separately and never pooled with rodents). Exact sources and verbatim extracted tables are listed in `MANIFEST.md`.

- **Khan et al. (2024):** `N = 8` main rats (`+69 s`, `d = 1.9`, `p = 0.0016`; Table 3 pre-EpoB slope `-1.3 ± 1.8 s/d` at `3.1 d` interval, post-EpoB slope `+4.5 s/d` at `2.0 d` interval; `N = 4` tolerance group pre-pause slope `+0.97 s/d`, early-vs-late `+69 s` `p = 0.009`, post-41d-hiatus slope `+4.5 ± 1.0 s/d` at `2.65 d` interval, authors' 2-day tolerance projection `40 s`).
- **Li et al. (2025):** Male CD1 mice, randomized concurrent saline controls, temperature clamped `37 ± 0.5 °C`, arterial blood gases & BP measured:
  - Epothilone D (`2 mg/kg i.p.` × 14 d, `n = 12` vs `12`): steady-state `EC50 = 0.75% [0.73, 0.77]` vs saline `0.97% [0.96, 0.98]` (`p < 0.01`).
  - Paclitaxel (`20 mg/kg i.p.` 3×/wk × 4 wk, `n = 11` vs `12`): `EC50 = 1.05% [1.03, 1.06]` vs `0.98% [0.97, 0.99]` (`p < 0.01`).
  - Vinblastine (`0.2 mg/kg i.p.` × 5 wk, `n = 11` vs `12`): `EC50 = 0.74% [0.73, 0.75]` vs `0.98% [0.97, 0.99]` (`p < 0.01`).
  - Morphine (`10 mg/kg i.p.` × 14 d, `n = 11` vs `12`): `EC50 = 1.16% [1.15, 1.16]` vs `0.97% [0.96, 0.98]` (`p < 0.01`).
- **Huang et al. (2026):** C57BL/6 mice, single s.c. `8 mg/kg` EpoB: `+29 s` within-subject day-1 isoflurane LORR latency increase (`Cohen's d = 0.8`). Because exact `N` is behind the paywall and not printed in the PubMed abstract, we pre-register a sensitivity grid across `N ∈ {8, 12, 16, 24}` (`N = 16` primary benchmark).

## 3. Pre-Registered Statistical Methods & Verdict Criteria

1. **Tolerance-Slope Sensitivity Audit (`Khan 2024`):** Infer paired `SD_diff = 69 / 1.9 = 36.32 s`, `SE_diff = 36.32 / √8 = 12.84 s`; subtract predicted cumulative tolerance over `t_eff = 11 d` (post-EpoB midpoint) and `16 d` across Table 3 slopes (`0.97`, `2.5`, `4.5 s/d`, plus the authors' `40 s` and tolerance-group `69 s` shifts) to compute residual `d` and two-sided paired `t`-test `p`-values.
2. **Standardized Effect-Size Conversion (`Li 2025`):** Convert 95% CIs on `EC50` conservatively via `t_{0.975, n-1}` quantiles into pooled SDs and Hedges' `g` (positive = resistance / rightward; negative = sensitization / leftward).
3. **DerSimonian–Laird Random-Effects Meta-Analysis:** Pool all three brain-penetrant rodent epothilone arms (`Khan 2024`, `Li 2025 EpoD`, `Huang 2026`) across `N_Huang ∈ {8, 12, 16, 24}`, plus two sensitivity models: (a) subtracting Khan's own `40 s` tolerance estimate, and (b) adding `Li 2025 Paclitaxel` (all 4 MT-stabilizer rodent arms). Report pooled `g_RE`, 95% CI, `p_RE`, Cochran's `Q`, and `I²`.
4. **Pre-Registered Verdict Rules:**
   - `consistent_anesthetic_resistance`: `I² < 50%`, `Li 2025 EpoD g > 0`, AND `pooled 95% CI > 0`.
   - `inconsistent_opposite_directions_and_confounded`: `I² ≥ 50%` (or opposite signs across brain-penetrant epothilones) AND pooled 95% CI includes zero (or is negative).
   - `mixed_heterogeneous_evidence`: otherwise.

## 4. Budget & Reproducibility

- **Budget:** `\$0` (published peer-reviewed literature + open Python/NumPy/SciPy).
- **Pre-lock rule:** `protocol.lock` committed in its own commit before running any calculations.
