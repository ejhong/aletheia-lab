# Protocol — Are Microtubules Uniquely Superradiant Among Protein Assemblies? (`microtubule-superradiance`, Issue #149)

## 1. Exact Question

Babcock, Montes-Cabrera, Oberhofer, Chergui, Celardo, and Kurian (*J. Phys. Chem. B* 128(17):4035–4046, 2024; building on Celardo, Angeli, Craddock & Kurian, *New J. Phys.* 21:023005, 2019) modeled ultraviolet (`280 nm`) tryptophan (`Trp`) dipole networks in microtubules using a single-excitation non-Hermitian radiative Hamiltonian (`H_eff = H_0 + Δ − i/2 G`), predicting strongly superradiant eigenmodes (`max(Γ_j/γ) >> 1`) and enhanced room-temperature thermal fluorescence quantum yields (`QY`) that persist under physiological disorder (`W = 200 cm⁻¹`). Orch OR proponents cite this result as evidence that neuronal microtubules possess a special collective quantum-optical architecture.

**Exact question:** Under the exact same non-Hermitian radiative dipole–dipole Hamiltonian, are microtubules (`1JFF`-built 13-protofilament helix and experimental cryo-EM `6DPU`) uniquely or distinctively superradiant — either in maximum radiative enhancement `max(Γ_j/γ)` or in room-temperature thermal quantum yield gain `ΔQY` at `W = 0` and `W = 200 cm⁻¹` — compared with:
1. **Non-neural helical protein polymers** built directly from cryo-EM PDB coordinates at matched Trp network sizes (`N ≈ 100` to `1,250` Trp): **F-actin (`6BNO`)**, **Tobacco Mosaic Virus capsid (`4UDV`)**, and **bacterial PulG pseudopilus (`5WDA`)**;
2. **Native unextended biological mega-complexes**: **HIV-1 capsid (`3J34`, 210 Trp)**, **mitochondrial Complex I (`6G72`, 168 Trp)**, **spinach RuBisCO (`8RUC`, 96 Trp)**, **`GABA_A` receptor (`6X3V`, 45 Trp)**, and **20S proteasome (`4R3O`, 36 Trp)**; and
3. **Orientational and positional null controls** matched identically to the microtubule: **`MT_rand_orient`** (exact `1JFF` microtubule Trp coordinates with isotropic random dipole unit vectors) and **`MT_rand_cyl`** (random uniform Trp positions and isotropic dipole orientations on the same `R = 11.2 nm` hollow cylinder)?

---

## 2. Exact Physical Model (Rebuilding Celardo 2019 / Babcock 2024)

### 2.1 Tryptophan Chromophore Positions and `¹L_a` Transition Dipoles
For every complete `TRP` residue (containing indole atoms `CD2`, `CE2`, `CD1`, `NE1`), following Celardo et al. (2019), Patwa, Babcock & Kurian (2024, *Front. Phys.* 12:1387271), and Gassab & Craddock (2026):
- **Position `r_n`:** Midpoint of `CD2` and `CE2`.
- **Unit transition dipole `μ̂_n` (`¹L_a` UV band):** Unit vector lying in the indole plane spanned by `v_1 = CD1 − r_n` and `v_2 = NE1 − r_n`, rotated by **`46.2°`** from `v̂_1` toward `v_2` (`NE1`).

### 2.2 Non-Hermitian Radiative Effective Hamiltonian
Single-excitation manifold (`N × N` complex symmetric matrix):
$$H_{\text{eff}} = H_0 + \Delta - \frac{i}{2} G$$
with published tryptophan UV parameters:
- Bare transition wavenumber: `e_0 = 3.57 × 10⁴ cm⁻¹` (`λ_0 = 280.1 nm`, `k_0 = 2π e_0 × 10⁻⁸ Å⁻¹`).
- Bare spontaneous radiative decay rate: `γ = 2.73 × 10⁻³ cm⁻¹` (`μ = 6.0 D`).
- Diagonal energies: `(H_0)_{nn} = e_0 + δ_n`, where static energetic disorder `δ_n ~ Uniform[−W/2, +W/2]` for `W ∈ {0, 100, 200} cm⁻¹` (`W = 200 cm⁻¹ ≈ k_B T` at room temperature).
- Off-diagonal (`m ≠ n`) radiative dipole–dipole matrices, with `r_{mn} = ||r_m − r_n||`, `r̂_{mn} = (r_m − r_n)/r_{mn}`, `α = k_0 r_{mn}`, `p = μ̂_m · μ̂_n`, `q = (μ̂_m · r̂_{mn})(μ̂_n · r̂_{mn})`:
$$\Delta_{mn} = \frac{3\gamma}{4}\left[-\frac{\cos\alpha}{\alpha}(p - q) + \left(\frac{\sin\alpha}{\alpha^2} + \frac{\cos\alpha}{\alpha^3}\right)(p - 3q)\right]$$
$$G_{mn} = \frac{3\gamma}{2}\left[\frac{\sin\alpha}{\alpha}(p - q) + \left(\frac{\cos\alpha}{\alpha^2} - \frac{\sin\alpha}{\alpha^3}\right)(p - 3q)\right]$$
and diagonal `Δ_{nn} = 0`, `G_{nn} = γ`.

### 2.3 Observables (Complex Eigenvalues `E_j − i Γ_j / 2`)
1. **Superradiance enhancement factor:** `S_max = max_j (Γ_j / γ)` (dimensionless).
2. **Lowest-band radiative enhancement & energy position:** `E_SR − E_min` (gap in `cm⁻¹` between the brightest superradiant eigenstate and the lowest excitonic state `E_min`).
3. **Room-temperature thermal radiative rate & quantum yield (`T = 298 K`, `k_B T = 207 cm⁻¹`):**
$$\langle\Gamma\rangle_{\text{th}} = \frac{\sum_j \Gamma_j \exp(-(E_j - E_{\min}) / k_B T)}{\sum_j \exp(-(E_j - E_{\min}) / k_B T)}, \qquad \text{QY} = \frac{\langle\Gamma\rangle_{\text{th}}}{\langle\Gamma\rangle_{\text{th}} + \Gamma_{\text{nr}}}$$
with `Γ_nr = γ (1 − QY_0) / QY_0` calibrated to isolated Trp in water/buffer (`QY_0 = 0.124`, Babcock et al. 2024 Table 1 → `Γ_nr = 7.0645 γ`). Primary thermal cooperativity metric: **relative quantum-yield gain `ΔQY_rel = (QY − QY_0) / QY_0`** (and absolute `QY`).
4. **Disorder robustness:** Mean and 95% bootstrap/Monte Carlo range of `S_max` and `QY` across `n_rep = 20` independent disorder realizations at `W = 100 cm⁻¹` and `W = 200 cm⁻¹` (fixed random seed `20261210`).

---

## 3. Protein Assembly Construction (Zero Free Geometric Parameters)

1. **`MT_1JFF` (Primary Benchmark — Celardo 2019 / Babcock 2024):** Place `1JFF` tubulin heterodimer at radius `R = 112 Å`, 13 dimers per turn (`27.692°` azimuthal step, `9.23 Å` axial rise per dimer = `120 Å` 3-start helical rise), replicating turns axially by `80 Å` (`8.0 nm`), evaluated at `1, 2, 4, 6, 8, 10, 12` spirals (`N = 104, 208, 416, 624, 832, 1040, 1248` Trp).
2. **`MT_6DPU` (Cryo-EM Microtubule Replication):** Extract the exact lateral rigid transform (`R_lat, t_lat`) between neighboring dimers `(E,F) → (A,B)` and axial dimer repeat (`z_step = 83.9 Å`) directly from `6DPU` via Kabsch SVD alignment; build full 13-protofilament rings (`104` Trp/ring) and stack to `1, 2, 4, 6, 8, 10, 12` rings (`N = 104..1248` Trp).
3. **`F_actin_6BNO` (Non-MT Cytoskeletal Filament):** Extract exact subunit-to-subunit Kabsch helical transform `(chain A → chain B)` directly from `6BNO` (4 Trp/subunit, rise `~28.1 Å`, twist `~-166.7°`); generate filaments of `N = 104, 208, 416, 624, 832, 1040, 1248` Trp (26 to 312 actin subunits) — exact Trp-count match to microtubules!
4. **`TMV_4UDV` (Plant Virus Hollow Nanotube):** Apply all 49 crystallographic `REMARK 350 BIOMT` matrices in `4UDV` to generate one exact 3-turn helical unit (`147` Trp, axial length `68.99 Å`); stack `1, 2, 3, 4, 6, 8` units axially (`N = 147, 294, 441, 588, 882, 1176` Trp).
5. **`PulG_5WDA` (Bacterial Pseudopilus Nanotube):** Extract exact subunit-to-subunit Kabsch transform `(chain A → chain B)` from `5WDA` (1 Trp/subunit, rise `~10.18 Å`); generate filaments of `N = 104, 208, 416, 624, 832, 1040` Trp.
6. **Native Unextended Complexes (Exact PDB Coordinates):** `HIV1_3J34` (`210` Trp), `ComplexI_6G72` (`168` Trp), `RuBisCO_8RUC` (`96` Trp via `BIOMT`), `GABAA_6X3V` (`45` Trp), `Proteasome_4R3O` (`36` Trp), plus single tubulin dimer `TuD_1JFF` (`8` Trp).
7. **Matched Null Controls (`N = 104, 208, 416, 624, 832, 1040` Trp, `n_null = 10` seeds):**
   - `MT_rand_orient`: exact `MT_1JFF` Trp coordinates, isotropic random dipole unit vectors.
   - `MT_rand_cyl`: uniform random positions on cylinder `R = 112 Å`, length `80 Å × turns`, isotropic random dipole unit vectors.

---

## 4. Pre-Registered Tests & Decision Rules

### Sanity / Physics Validation Tests (Must Pass Before Interpreting Results)
- **T1 (Trace conservation):** `|∑_j Γ_j / (N γ) − 1| < 10⁻⁸` for every assembly.
- **T2 (Near-field analytic Dicke limit):** Two parallel dipoles separated by `r ≪ λ_0` yield `Γ_+ / γ → 2.000`, `Γ_− / γ → 0.000`, and head-to-tail J-dimer shifts bright state downward while side-by-side H-dimer shifts bright state upward.
- **T3 (Microtubule superradiance replication):** `MT_1JFF` at `N = 1,040` (`10` spirals, `W = 0`) reproduces strong superradiance (`S_max > 20`) and thermal QY elevation (`QY > QY_0 = 0.124`), confirming faithful implementation of Celardo 2019 / Babcock 2024.

### Primary Decision Rules (Evaluated at Matched Scale `N ≈ 1,040` Trp & Across the Scaling Curve)
1. **`microtubules_uniquely_superradiant`:** Both `MT_1JFF` and `MT_6DPU` exceed **all** non-neural helical protein controls (`TMV_4UDV`, `F_actin_6BNO`, `PulG_5WDA`) AND `MT_rand_orient` by at least **1.5×** on `S_max` (`W = 0` and `W = 200 cm⁻¹`) AND show higher thermal quantum-yield gain `ΔQY` at `W = 200 cm⁻¹` than all non-neural helical controls.
2. **`generic_helical_protein_property`:** At least one non-neural filamentous protein (`TMV_4UDV`, `F_actin_6BNO`, or `PulG_5WDA`) **matches or exceeds** both microtubule structures on `S_max` (at `W = 0` or `W = 200 cm⁻¹`) **and/or** achieves comparable or larger room-temperature thermal quantum-yield gain `ΔQY` (`≥ 80%` of the microtubule `ΔQY` at `W = 200 cm⁻¹`).
3. **`geometry_not_orientation`:** If `MT_rand_orient` (random dipole angles on the exact MT coordinates) matches or exceeds `MT_1JFF` on `S_max` or `ΔQY` at `W = 200 cm⁻¹`, flag explicitly that specific evolutionary dipole alignment is unnecessary for the observed effect.
4. **`no_thermal_qy_enhancement`:** If `MT_1JFF` and `MT_6DPU` fail to show `ΔQY_rel > +5%` at `W = 200 cm⁻¹` (`T = 298 K`).

---

## 5. Budget & Reproducibility

- **Budget:** `\$0` (public RCSB PDB structures + open-source Python/NumPy/SciPy on CPU).
- **Determinism:** Fixed PRNG seed `20261210` for all disorder and null-orientation draws.
- **Pre-lock rule:** `protocol.lock` committed in its own commit before running any Hamiltonian calculation or inspecting any results.
