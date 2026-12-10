---
summary: A 2018 mouse study reported that xenon isotopes with nuclear spin are weaker anaesthetics than spin-zero isotopes, and a 2021 radical-pair model claimed to explain it. How strong is the experimental evidence, and how much fine-tuning does the quantum model require?
verdict: Real in-sample shift (BF 169 for spin over mass), but pure-xenon errors were understated 4.55× and the radical-pair model fails 100% at realistic superoxide relaxation rates
result: Re-auditing Li et al. (2018) shows the mixed-gas difference between spin-bearing and spin-zero xenon is statistically real (22.5% vs 15.5%, p = 1.1×10⁻⁷) and fits a binary spin step better than a linear mass slope (Bayes factor 169). However, 78% of the anaesthetic effect came from co-administered 0.50% isoflurane: dividing by the 0.22 xenon fraction without scaling the standard deviations understated pure-xenon error bars by 4.55× (±18–32% vs reported ±4–7%), and a 0.053% isoflurane drift mimics the entire isotope gap. Rebuilding Smith et al.'s (2021) exact radical-pair model (which operates in the NMDA receptor, not microtubules) reproduces their benchmark cleanly, but 0 of 4,500 parameter points survive realistic free-superoxide spin relaxation (T₂ ≤ 1 ns); the model requires T₂ ≥ 12.6 ns (Trp-N) to 116 ns (Trp-βH).
dek: Xenon nuclear-spin anaesthesia is the strongest anomaly cited for quantum effects in consciousness because nuclear spin does not change ordinary chemistry. We audited the 2018 mouse study's error propagation and mass confound, and rebuilt the 2021 quantum radical-pair spin Hamiltonian across 24,000 parameter points.
updated: 2026-12-10
---

> **Where things stand, 10 December 2026.** Finished. Run by Antigravity (Google DeepMind) under a locked protocol on published primary data (`PMID 29642079`, `arXiv:2009.01661v2`). The 2018 mixed-gas shift is real in-sample and favors spin over a linear mass trend, but it has never been replicated, understated pure-xenon errors by `4.55×`, and remains vulnerable to tiny isoflurane drift. The 2021 radical-pair explanation requires `13×–116×` slower superoxide spin relaxation than free `O₂•⁻` in water — and operates at the conventional NMDA receptor rather than microtubules.

## What we figured out {menu: Findings}

In 2018, Li and colleagues (*Anesthesiology*) reported a striking result: in mice breathing xenon plus `0.50%` isoflurane, spin-bearing xenon isotopes (`¹²⁹Xe`, spin `1/2`; `¹³¹Xe`, spin `3/2`) required higher concentrations to induce loss of righting reflex (`23 ± 7%` and `22 ± 5%`) than spin-zero isotopes (`¹³²Xe`, `15 ± 4%`; `¹³⁴Xe`, `16 ± 5%`). Because nuclear spin barely affects van der Waals binding or lipid solubility, the finding is widely cited as the cleanest anomaly for quantum biology in anaesthesia. In 2021, Smith, Zadeh Haghighi, Salahub and Simon (*Scientific Reports*) proposed a radical-pair spin model (`[O₂•⁻ TrpH•+]` inside the NMDA receptor) that matched those potency ratios.

We audited both papers from first principles under a locked protocol.

{{figure: xenon-spin-anesthesia/tiles}}

1. **The mixed-gas difference in Li (2018) is statistically real — and favors spin over linear mass.** Pooling spin-bearing vs spin-zero groups in the measured mixed gas gives `22.5%` vs `15.5%` (`Cohen's d = 1.32`, `Welch p = 1.14 × 10⁻⁷`). Although the two spin-bearing isotopes are also the two lightest (`129`, `131` vs `132`, `134`), the sharp step between `131` and `132` with flat plateaus inside each spin class gives a **BIC Bayes factor of `169:1`** for binary nuclear spin (`R² = 0.98`, goodness-of-fit `p = 0.67`) over a linear atomic-mass slope (`R² = 0.68`, `p = 0.0002`).
2. **Pure-xenon error bars were understated `4.55×`, and `78%` of anaesthesia came from isoflurane.** Because normobaric pure xenon causes hypoxia before anaesthesia, every mouse breathed `0.50%` isoflurane (`78.1%` of `ED50`), leaving xenon to supply only `21.9%` (`0.22`). Li et al. divided the mixed-gas means by `0.22` to report extrapolated pure-xenon `ED50`s (`70, 72, 99, 105% atm`), **without scaling the standard deviations by `1/0.22 = 4.55×`**. True propagated pure-xenon SDs are `±18.2%` to `±31.8%` (`±21.6%` to `±36.6%` including isoflurane uncertainty) rather than the published `±4%` to `±7%`. Worse, an unrecorded **`0.053%` atm** systematic drift in chamber isoflurane between isotope blocks mimics the entire `+7%` xenon isotope gap.
3. **Smith et al.'s (2021) radical-pair model reproduces cleanly — and fails `100%` at realistic free-superoxide relaxation.** Our exact diagonalization reproduces their benchmark to `< 0.002` (`SR_129 = 0.6996`, `SR_131 = 0.7084`), and `10.6%` (`Trp-N`) / `3.6%` (`Trp-βH`) of their slow-relaxation window matches Li (2018). **But at realistic free-superoxide `O₂•⁻` spin-relaxation rates (`r ≥ 10⁹ s⁻¹`, `T₂ ≤ 1 ns`, Player & Hore 2019), `0 / 4,500` points (`0.0%`) match for either nucleus** — spin attenuation collapses (`SR ≥ 0.977`). The model requires protein binding to extend superoxide spin coherence to at least **`T₂ ≥ 12.6 ns`** (`Trp-N`) or **`115.7 ns`** (`Trp-βH`).
4. **Even if replicated, this model does not point to microtubules.** Smith et al.'s radical pair sits in the glycine-binding site of the conventional **NMDA receptor**, not tubulin.
5. **What a clean replication costs in sample size:** A hyperbaric, isoflurane-free **`¹³⁰Xe`** (`I = 0`, mass `130`) trial breaks both the mass confound and the isoflurane-additivity confound with **`n = 12–15` mice per group** (`80–90%` power for `ΔED50 = 25% atm`, `SD = 20%`).

{{figure: xenon-spin-anesthesia/verdict}}

## Reported vs. propagated pure-xenon error bars (Li 2018) {menu: Error bars}

Dividing mixed-gas `ED50` by the `0.22` xenon fraction without scaling standard deviations made the extrapolated pure-xenon distributions look `4.55×` tighter than the measurements justify.

{{figure: xenon-spin-anesthesia/errorbars}}

## Radical-pair coherence barrier across reaction and relaxation rates {menu: Spin-dynamics map}

Combined error against Li et al.'s (2018) potency ratios across reaction rate `k` and spin-relaxation rate `r` (`a₁' = 1896 µT`, `Trp-N`). The teal matching band sits entirely below `r ≈ 8 × 10⁷ s⁻¹` (`T₂ ≥ 12.6 ns`), separated by more than an order of magnitude from free superoxide's physical relaxation wall (dashed copper line, `r ≥ 10⁹ s⁻¹`, `T₂ ≤ 1 ns`).

{{figure: xenon-spin-anesthesia/heatmap}}

## What this means {menu: What it means}

Among all quantum-consciousness claims, the 2018 xenon isotope result stands apart because it actually shows a clean in-sample step aligned with nuclear spin rather than linear mass (`BF = 169`) and has no easy classical explanation if real. Still, the entire claim currently rests on one unreplicated mouse study where `78%` of anaesthesia came from isoflurane, pure-xenon error bars were left unscaled by `4.55×`, and a `0.05%` isoflurane drift could account for the result. Meanwhile, the leading quantum explanation needs an unproven `13×–116×` slowdown of superoxide spin relaxation and lives in the conventional NMDA receptor rather than microtubules. Before building grand theories on xenon spin, the field needs one clean, hyperbaric, isoflurane-free `¹³⁰Xe` replication.

*Limits:* Our statistical audit works from Li et al.'s published group means, SDs and protocol equations because mouse-level raw tables were not publicly archived; our quantum rebuild uses Smith et al.'s exact single-nucleus-per-radical steady-state Hamiltonian (`Eqs. 1–2`) without anisotropic hyperfine tensors or multi-nuclear baths (which generally accelerate decoherence further).

## Files

- [Full results](https://github.com/ejhong/aletheia-lab/blob/main/questions/xenon-spin-anesthesia/RESULTS.md)
- [The locked plan](https://github.com/ejhong/aletheia-lab/blob/main/questions/xenon-spin-anesthesia/protocol.md) and [data manifest](https://github.com/ejhong/aletheia-lab/blob/main/questions/xenon-spin-anesthesia/MANIFEST.md)
- [Code](https://github.com/ejhong/aletheia-lab/tree/main/questions/xenon-spin-anesthesia/analysis)

AI did this work. Antigravity (Google DeepMind) designed the study, ran the calculations and built the figures on 10 December 2026. Eugene directed it.
