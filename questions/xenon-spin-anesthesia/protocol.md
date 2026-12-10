# Protocol — How Strong Is the Xenon Nuclear-Spin Anesthesia Evidence and How Finely Tuned Is the Radical-Pair Model? (`xenon-spin-anesthesia`, Issue #152)

## 1. Exact Question

**Li et al. (*Anesthesiology*, Aug 2018; 129(2):271–277, `PMID 29642079`)** reported that spin-bearing xenon isotopes (`¹²⁹Xe`, `I = 1/2`; `¹³¹Xe`, `I = 3/2`) are less potent anaesthetics in mice than spin-zero isotopes (`¹³²Xe`, `¹³⁴Xe`, `I = 0`) when co-administered with `0.50%` isoflurane, extrapolating pure-xenon `LORR ED50` values of `70 ± 4%` (`¹³²Xe`), `72 ± 5%` (`¹³⁴Xe`), `99 ± 5%` (`¹³¹Xe`), and `105 ± 7%` (`¹²⁹Xe`). **Smith, Zadeh Haghighi, Salahub & Simon (*Scientific Reports*, 2021; `arXiv:2009.01661v2`)** proposed a quantum radical-pair model (`[O₂•⁻ TrpH•+]` in the NMDA receptor glycine site) reproducing the relative potency ratios `Pot_{1/2} = 0.67 ± 0.08` and `Pot_{3/2} = 0.71 ± 0.08`.

**Exact question:**
1. **Statistical & error-propagation audit (`Li 2018`):** When uncertainty is properly propagated through Li et al.'s `0.50%` isoflurane additivity denominator (`1 − 0.50/0.64 = 0.22`), how large are the true pure-xenon uncertainties, how small an unrecorded chamber drift in isoflurane mimics the entire xenon isotope gap, what is the Bayesian support (`BF`) for nuclear spin over a linear atomic-mass trend on their 4 isotopes (where the two spin-bearing isotopes are also the two lightest), and what sample size is required for a clean hyperbaric isoflurane-free **`¹³⁰Xe`** (`I = 0`, intermediate mass `130`) replication?
2. **Exact quantum spin-dynamics rebuild (`Smith 2021`):** Rebuilding Equations (1)–(2) of Smith et al. (2021) exactly, what fraction of the `(a₁', k, r)` parameter space matches Li et al. (2018) for both Trp indole-N (`I₂ = 1, a₂' = 347 µT`) and Trp β-hydrogen (`I₂ = 1/2, a₂' = 1600 µT`), and does ANY point in the model survive realistic free-superoxide `O₂•⁻` spin-relaxation rates (`r ≥ 10⁹ s⁻¹`, `T₂ ≤ 1 ns`, Player & Hore 2019)?

## 2. Primary Data & Equations

- **Li et al. (2018) verbatim data (`N = 80` C57BL/6 male mice, `n = 20` per isotope):**
  - Constant isoflurane: `0.50 ± 0.01%` atm; mouse isoflurane `LORR ED50 = 0.64%` → isoflurane fraction `0.50 / 0.64 = 0.781` (paper: `0.78`), xenon fraction `0.22`.
  - Measured mixed-gas xenon `LORR ED50` (`mean ± SD`): `¹³²Xe = 15 ± 4%`, `¹³⁴Xe = 16 ± 5%`, `¹³¹Xe = 22 ± 5%`, `¹²⁹Xe = 23 ± 7%`.
  - Extrapolated pure-xenon `LORR ED50` (`mean ± SD` as reported): `70 ± 4%`, `72 ± 5%`, `99 ± 5%`, `105 ± 7%`.
- **Smith et al. (2021) exact spin Hamiltonian & singlet yield (Eqs. 1–2):**
  $$\hat{H} = \omega(\hat{S}_{Az} + \hat{S}_{Bz}) + a_1 \hat{\mathbf{S}}_A \cdot \hat{\mathbf{I}}_1 + a_2 \hat{\mathbf{S}}_B \cdot \hat{\mathbf{I}}_2$$
  $$\Phi_S = \frac{1}{4} - \frac{k}{4(k+r)} + \frac{1}{M}\sum_{m=1}^{4M}\sum_{n=1}^{4M} |\langle m | \hat{P}^S | n \rangle|^2 \frac{k(k+r)}{(k+r)^2 + (\omega_m - \omega_n)^2}$$
  with `γ_e = 1.76086 × 10¹¹ rad/(s·T)`, `γ_{129} = −7.441 × 10⁷`, `γ_{131} = +2.206 × 10⁷ rad/(s·T)`, `B = 50 µT`, DFT hyperfine range `a₁' ∈ [955, 2644] µT`, optimal benchmark `a₁' = 1896 µT, k = 8.6 × 10⁷ s⁻¹, r = 1.0 × 10⁶ s⁻¹` (`SR_{1/2} = 0.70, SR_{3/2} = 0.71`).

## 3. Pre-Registered Analyses & Verdict Rules

1. **Error propagation:** Exact analytical scaling (`1/0.22 = 4.55×`) + `50,000`-draw Monte Carlo (`seed = 20261210`) propagating chamber `C_iso = 0.50 ± 0.01%` and `ED50_iso = 0.64 ± 0.02%`.
2. **Model comparison (`N = 80` sufficient-statistics Gaussian likelihood & BIC Bayes factors):** Compare `M_null` (constant), `M_spin` (binary `I > 0`), and `M_mass` (linear in mass `129, 131, 132, 134`).
3. **Prospective `¹³⁰Xe` hyperbaric power table:** Required `n` per group for 80% and 90% power across `ΔED50 ∈ {15, 25, 30}% atm` and `SD ∈ {10, 15, 20}% atm`.
4. **Quantum parameter sweep:** Exact diagonalization across `12 × 25 × 25 = 7,500` `(a₁', k, r)` points in Smith's search window (`k, r ∈ [5×10⁵, 10⁹] s⁻¹`) AND `12 × 25 × 15 = 4,500` points in the realistic free-superoxide relaxation window (`r ∈ [10⁹, 10¹¹] s⁻¹`), for both `Trp-N` (`347 µT`) and `Trp-βH` (`1600 µT`), plus magnetic field sweep `B ∈ [0, 10 mT]`.
5. **Pre-registered verdict criteria:** Report separately (a) whether the in-sample mixed-gas difference is statistically real and favors spin over linear mass (`BF > 10`), (b) whether Li 2018 understated pure-xenon SDs by `> 4×` and remains vulnerable to `C_iso` drift, and (c) whether the `[O₂•⁻ TrpH•+]` radical-pair model fails (`0%` match) at realistic free-superoxide `T₂ ≤ 1 ns`.

## 4. Budget & Reproducibility

- **Budget:** `\$0` (published peer-reviewed data + open Python/NumPy/SciPy).
- **Pre-lock rule:** `protocol.lock` committed in its own commit before running any calculations.
