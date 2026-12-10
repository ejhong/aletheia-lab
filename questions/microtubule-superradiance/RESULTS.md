# Results — Are Microtubules Uniquely Superradiant Among Protein Assemblies? (`microtubule-superradiance`, Issue #149)

**Short answer (`generic_helical_protein_property`):** No. Under the exact single-excitation non-Hermitian radiative dipole–dipole Hamiltonian of Celardo et al. (2019) and Babcock, Kurian et al. (2024), our calculation **reproduces** strong ultraviolet (`280 nm`) tryptophan superradiance and disorder-resistant room-temperature quantum-yield (`QY`) enhancement in `1JFF` microtubules (`S_max = 171.8×` ordered, `9.1 ± 1.2×` at physiological disorder `W = 200 cm⁻¹`, `QY = 14.24%`, `+14.8%` above isolated tryptophan `12.4%`). **However, microtubules do not stand out among protein assemblies on either metric:**

1. **A plant virus beats both microtubules on superradiance at every disorder level.** Tobacco Mosaic Virus capsid (`TMV 4UDV`, `N = 1,176` Trp) reaches `S_max = 176.5×` (`W = 0`), `39.4 ± 6.8×` (`W = 100 cm⁻¹`), and `12.9 ± 1.9×` (`W = 200 cm⁻¹`), exceeding both the Celardo/Babcock `1JFF` microtubule (`171.8× / 12.8× / 9.1×`) and an experimental cryo-EM GMPCPP microtubule (`6DPU`, `68.8× / 5.4× / 5.0×`).
2. **Ordinary F-actin beats both microtubules by 4× to 7× on room-temperature thermal quantum-yield gain.** Non-microtubule cytoskeletal F-actin (`6BNO`, `N = 1,040` Trp) reaches `QY = 20.14 ± 0.02%` (`+62.4%` above isolated Trp at `W = 200 cm⁻¹`), compared with `+14.8%` for `1JFF` microtubules and `+9.3%` for cryo-EM `6DPU` microtubules — and exceeds cryo-EM `6DPU` on disordered superradiance (`6.55×` vs `4.98×`).
3. **A bacterial pilus ties `1JFF` ordered and beats cryo-EM `6DPU` across all disorder levels.** *Klebsiella* PulG pseudopilus (`5WDA`, `N = 1,040` Trp) gives `S_max = 171.0×` (`W = 0`) and `6.12 ± 0.77×` (`W = 200 cm⁻¹`), and is `2×–6×` more superradiant than microtubules at shorter lengths (`N = 104–624`).
4. **Even native non-filamentous complexes — including the `GABA_A` receptor itself — exceed a 1,040-Trp microtubule on thermal QY gain.** Native unextended human `GABA_A` (`6X3V`, just `45` Trp) gives `QY = 14.65%` (`+18.2%` at `W = 200 cm⁻¹`), and mitochondrial Complex I (`6G72`, `168` Trp) gives `14.31%` (`+15.4%`).
5. **Periodic symmetry genuinely matters — random dipole angles erase the thermal QY gain.** Randomizing dipole orientations on the exact `1JFF` microtubule Trp coordinates (`MT_rand_orient`) collapses ordered `S_max` from `171.8×` to `7.3 ± 1.1×` and reduces thermal `ΔQY` from `+14.8%` to `+0.8%`. Notably, however, at physiological disorder (`W = 200 cm⁻¹`), random orientations (`S_max = 5.24 ± 0.59×`) slightly exceed real cryo-EM `6DPU` microtubules (`4.98 ± 0.52×`).

---

## 1. Protocol Compliance & Physics Sanity Checks

- **Lock:** `questions/microtubule-superradiance/protocol.lock` (`sha256: 304d13a5de4b`, locked `2026-12-10T16:29:38Z`, committed in `ad142d6` before any Hamiltonian calculation was run).
- **Amendments:** None (`amendments.md` not needed; zero changes to locked model, assemblies, disorder levels, or verdict criteria).
- **Pre-registered physics checks:**
  - **T1 (Trace conservation):** `|∑_j Γ_j / (N γ) − 1| < 10⁻⁸` passed across every assembly and disorder draw.
  - **T2 (Analytic near-field Dicke limit, `r = 5 Å`):** Parallel H-dimer yields `Γ/γ = [2.5×10⁻⁵, 1.99997]` with bright state shifted upward (`+1,451.3 cm⁻¹`); head-to-tail J-dimer yields `[1.3×10⁻⁵, 1.99999]` with bright state shifted downward (`−2,902.9 cm⁻¹`).
  - **T3 (Microtubule replication):** `MT_1JFF` at `N = 1,040` (`10` spirals, `W = 0`) reproduces strong superradiance (`S_max = 171.8× > 20`) and thermal QY elevation (`QY = 14.26%`, matching Gassab & Craddock 2026's `14.2%` plateau and Babcock et al. 2024's disorder-insensitive QY behavior).

---

## 2. Matched-Scale Comparison (`N ≈ 1,040` Tryptophans)

| Assembly | Category | `N` Trp | Min Trp Dist (Å) | `S_max` (`W = 0`) | `S_max` (`W = 100`) | `S_max` (`W = 200 cm⁻¹`) | Thermal `QY` (`W = 200`) | Relative `ΔQY` (`W = 200`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **Microtubule (`1JFF`)** | Primary Orch OR | 1,040 | 14.4 | `171.8×` | `12.8 ± 3.1×` | `9.1 ± 1.2×` | `14.24%` | `+14.8%` |
| **Microtubule (`6DPU`, cryo-EM)** | Cryo-EM MT repeat | 1,040 | 14.0 | `68.8×` | `5.4 ± 0.7×` | `5.0 ± 0.5×` | `13.55%` | `+9.3%` |
| **TMV Capsid (`4UDV`)** | Plant virus tube | 1,176 | 9.4 | **`176.5×`** | **`39.4 ± 6.8×`** | **`12.9 ± 1.9×`** | `11.14%` | `−10.1%` |
| **F-Actin (`6BNO`)** | Non-MT cytoskeleton | 1,040 | 9.4 | `56.7×` | `7.7 ± 0.9×` | `6.6 ± 1.1×` | **`20.14%`** | **`+62.4%`** |
| **PulG Pseudopilus (`5WDA`)** | Bacterial nanotube | 1,040 | 28.4 | `171.0×` | `8.2 ± 1.4×` | `6.1 ± 0.8×` | `12.71%` | `+2.5%` |
| `MT_rand_orient` | Random dipole angles | 1,040 | 14.4 | `7.3 ± 1.1×` | `6.5 ± 1.0×` | `5.2 ± 0.6×` | `12.50%` | `+0.8%` |
| `MT_rand_cyl` | Random cylinder | 1,040 | — | `5.5 ± 0.7×` | `5.2 ± 0.6×` | `4.6 ± 0.4×` | `10.90%` | `−12.1%` |

---

## 3. Native Unextended Biological Mega-Complexes (Exact PDB Coordinates)

| Complex (PDB) | Role | `N` Trp | `S_max` (`W = 0`) | `S_max` (`W = 200`) | Thermal `QY` (`W = 200`) | Relative `ΔQY` (`W = 200`) |
|---|---|---:|---:|---:|---:|---:|
| Single Tubulin Dimer (`1JFF`) | Monomer unit | 8 | `2.04×` | `2.14×` | `13.35%` | `+7.7%` |
| **Human `GABA_A` Receptor (`6X3V`)** | Conventional anaesthetic channel | 45 | `3.84×` | `2.82×` | **`14.65%`** | **`+18.2%`** |
| **Mitochondrial Complex I (`6G72`)** | Respiratory enzyme | 168 | `5.65×` | `3.88×` | **`14.31%`** | **`+15.4%`** |
| HIV-1 Capsid Patch (`3J34`) | Retroviral capsid | 210 | `13.33×` | `3.56×` | `7.99%` | `−35.6%` |
| Spinach RuBisCO (`8RUC`) | Plant enzyme | 96 | `10.64×` | `3.53×` | `10.75%` | `−13.3%` |
| Human 20S Proteasome (`4R3O`) | Degradation barrel | 36 | `5.92×` | `2.82×` | `12.21%` | `−1.6%` |

---

## 4. What This Means

Collective ultraviolet superradiance in this model is real physics — periodic biological protein helices genuinely align tryptophan transition dipoles so bright states emerge and shift room-temperature fluorescence quantum yield far beyond what randomly oriented tryptophans produce. **But nothing in that physics picks out neuronal microtubules.** A plant virus shell (`TMV`) produces stronger superradiance at every disorder level; ordinary muscle/cytoskeletal `F-actin` produces four to seven times larger room-temperature quantum-yield enhancement; a bacterial pilus (`PulG`) matches `1JFF` and beats real cryo-EM microtubules (`6DPU`); and even the conventional anaesthetic target `GABA_A` (`45` Trp) beats a 1,040-Trp microtubule on thermal quantum-yield gain. Like the 2017 terahertz dipole model (`#115`), ultraviolet tryptophan superradiance is a generic consequence of repeating aromatic protein geometry rather than a consciousness-specific signature of microtubules.

*Limits:* This study evaluates the exact published single-excitation radiative model (fixed site-independent nonradiative decay `Γ_nr`, static box disorder `W`, no multi-excitation or solvent quenching dynamics) and does not test wet-lab fluorescence lifetimes or whether anaesthetics alter superradiance directly.

---

## 5. Authorship

AI did this work. Antigravity (Google DeepMind) designed the protocol, built and ran the simulation and figures on 10 December 2026. Eugene directed it.
