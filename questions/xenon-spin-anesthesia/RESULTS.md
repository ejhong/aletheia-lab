# Results — How Strong Is the Xenon Nuclear-Spin Anesthesia Evidence and How Finely Tuned Is the Radical-Pair Model? (`xenon-spin-anesthesia`, Issue #152)

**Answer:** **Genuine in-sample shift, serious experimental fragility, and a physical barrier for the leading quantum model.** In **Li et al. (2018)**, the mixed-gas difference between spin-bearing xenon (`¹²⁹Xe`, `¹³¹Xe`, mean `22.5%`) and spin-zero xenon (`¹³²Xe`, `¹³⁴Xe`, mean `15.5%`) is statistically strong (`Welch t = 5.89`, `p = 1.14 × 10⁻⁷`, `Cohen's d = 1.32`) and favors a binary nuclear-spin step over a linear atomic-mass ramp (`BIC Bayes factor = 169:1`, `R² = 0.98` vs `0.68`). **However**, Li et al. divided their means by `0.22` to extrapolate pure-xenon `ED50` (`70–105% atm`) without scaling the standard deviations — understating pure-xenon SDs by **`4.55×`** (`±18–32%` fixed-denominator, `±22–37%` with isoflurane uncertainty) — and because `0.50%` isoflurane already supplies `78%` of anaesthesia, an unrecorded `0.053%` chamber drift in isoflurane mimics the entire isotope gap. On the theory side, our exact diagonalization reproduces **Smith et al. (2021)** to `0.002` (`SR_129 = 0.6996`, `SR_131 = 0.7084`) and finds `10.6%` (`Trp-N`) / `3.63%` (`Trp-βH`) matching points in their search window — **but `0 / 4,500` (`0.0%`) points survive realistic free-superoxide `O₂•⁻` spin-relaxation rates (`T₂ ≤ 1 ns`, `r ≥ 10⁹ s⁻¹`)**, where the predicted isotope attenuation disappears (`SR ≥ 0.977`). Verdict: **`real_in_sample_shift_but_confounded_and_model_needs_slow_relaxation`**.

---

## 1. Pre-Registered Verdict & Key Numbers

| Metric | Result | Pre-Registered Meaning |
|---|---|---|
| Verdict code | `real_in_sample_shift_but_confounded_and_model_needs_slow_relaxation` | Real in-sample signal; understated errors & `C_iso` vulnerability; model blocked by `O₂•⁻` `T₂` |
| Li (2018) mixed-gas spin vs spin-zero (`N = 80`) | `22.5%` vs `15.5%` (`+7.0%`, `d = 1.32`, `p = 1.14 × 10⁻⁷`) | Not sampling noise within the 2018 dataset |
| BIC Bayes factor: nuclear spin vs linear atomic mass | **`BF = 169.0`** (`R² = 0.98` vs `0.68`, `p_GOF = 0.666` vs `0.0002`) | Data fit a binary spin step much better than a linear mass slope |
| Pure-xenon SD understatement factor (`1 / 0.22`) | **`4.55×`** (`±4–7%` reported vs `±18.2–31.8%` propagated) | Extrapolated pure-xenon `ED50` bars were not rescaled |
| Isoflurane drift explaining full `+7%` Xe gap | **`0.0527%` atm** (`5.3×` reported `±0.01%` SD) | `78.1%` of anaesthetic depth came from co-administered isoflurane |
| Smith (2021) exact Hamiltonian rebuild at benchmark | `SR_129 = 0.6996`, `SR_131 = 0.7084` (paper: `0.70`, `0.71`) | Exact reproduction within `< 0.002` |
| Matching fraction in Smith's search window (`7,500` pts) | **`10.6%`** (`Trp-N`), **`3.63%`** (`Trp-βH`) | Moderate band inside Smith's slow-relaxation window |
| Matching fraction at realistic free `O₂•⁻` (`r ≥ 10⁹ s⁻¹`) | **`0.0%` (`0 / 4,500`)** for both `Trp-N` and `Trp-βH` | Minimum spin coherence required: **`T₂ ≥ 12.6 ns`** (`Trp-N`) / **`115.7 ns`** (`Trp-βH`) |

---

## 2. Part A — Statistical & Error-Propagation Audit of Li et al. (2018)

### 2.1 Unscaled Standard Deviations in Extrapolated Pure-Xenon `ED50`

Li et al. (2018, *Anesthesiology* 129:271–277, `PMID 29642079`) could not induce normobaric anaesthesia with pure xenon without hypoxia, so every mouse (`N = 80`, `n = 20`/isotope) breathed **`0.50 ± 0.01%` isoflurane** (`0.50 / 0.64 = 78.1%` of mouse isoflurane `ED50`). Using linear additivity, xenon contributed only `21.9%` (`0.22`) of the anaesthetic requirement. Dividing the mixed-gas xenon `ED50` by `0.22` reproduces their extrapolated means (`68.2–104.5%` vs reported `70–105%`), **but their reported pure-xenon SDs (`±4, ±5, ±5, ±7%`) are identical to the unscaled mixed-gas SDs**:

| Isotope | Spin `I` | Mixed-Gas `ED50 ± SD` | Reported Pure `ED50 ± SD` | Fixed-Denom (`÷0.22`) Pure SD | Full MC Pure SD (incl. `C_iso`, `ED50_iso`) | True Group SEM (MC) |
|---|---:|---:|---:|---:|---:|---:|
| `¹³²Xe` | `0` | `15 ± 4%` | `70 ± 4%` | **`±18.2%`** (`4.55×`) | **`±21.6%`** | `±11.1%` |
| `¹³⁴Xe` | `0` | `16 ± 5%` | `72 ± 5%` | **`±22.7%`** (`4.55×`) | **`±25.9%`** | `±12.1%` |
| `¹³¹Xe` | `3/2` | `22 ± 5%` | `99 ± 5%` | **`±22.7%`** (`4.55×`) | **`±27.9%`** | `±16.0%` |
| `¹²⁹Xe` | `1/2` | `23 ± 7%` | `105 ± 7%` | **`±31.8%`** (`4.55×`) | **`±36.6%`** | `±17.3%` |

*(Note: because the relative potency ratios `ED50(I=0) / ED50(I>0)` cancel the `0.22` denominator, the group-mean ratio SEM stays `±0.05–0.06` — close to Smith et al.'s `±0.08` — whereas individual-mouse pure-xenon ratios carry `±0.24–0.26` dispersion. The mixed-gas Welch `t`-test on the raw measured concentrations remains `t = 5.89, p = 1.14 × 10⁻⁷`.)*

### 2.2 Nuclear Spin vs. Linear Atomic Mass & Isoflurane Drift Vulnerability

On Li et al.'s 4 isotopes, the two spin-bearing isotopes (`¹²⁹Xe`, `¹³¹Xe`) are also the two lightest, creating an experimental mass–spin confound. However, within the 4 reported means (`15, 16, 22, 23%`), the sharp step between `131` and `132` (`6%` jump in `1 amu`) with flat plateaus within each spin class (`15` vs `16%`; `22` vs `23%`) strongly favors a binary spin step over a linear mass trend:

| Model (`N = 80`) | Parameters | `χ²` (4 means) | `df` | Goodness-of-fit `p` | `R²` (means) | `BIC` | Bayes Factor vs Null |
|---|---:|---:|---:|---:|---:|---:|---:|
| `M_null` (constant `19.0%`) | `1` | `40.93` | `3` | `< 10⁻⁸` | `0.000` | `530.53` | `1.0` |
| `M_mass` (linear in mass, `-1.62%/amu`) | `2` | `17.45` | `2` | `0.0002` | `0.679` | `515.75` | `1,620` |
| **`M_spin` (binary `I > 0`, `+7.0%`)** | `2` | **`0.82`** | `2` | **`0.6655`** | **`0.980`** | **`505.49`** | **`273,758`** (`BF_spin/mass = 169`) |

Yet a single non-quantum confound remains unaddressed in Li (2018): because isoflurane carries `78%` of the anaesthetic load, a systematic shift of just **`0.0527%` atm** in delivered isoflurane between the `¹²⁹/¹³¹Xe` and `¹³²/¹³⁴Xe` test blocks (for example, gas-analyzer cross-sensitivity, tank calibration drift, or block ordering) reproduces the entire `+7.0%` mixed-gas xenon difference. Furthermore, **no independent laboratory has replicated Li et al. (2018) in the eight years since publication**.

### 2.3 Prospective Hyperbaric Isoflurane-Free `¹³⁰Xe` Power Table

Testing spin-zero **`¹³⁰Xe`** (`I = 0`, mass `130` — sitting directly between spin-bearing `¹²⁹Xe` and `¹³¹Xe`) as a **pure hyperbaric gas without isoflurane** cleanly breaks both the mass confound and the isoflurane-additivity confound. Required mice **per isotope group** (`α = 0.05`, two-sided Welch `t`-test):

| True Pure-Xe `ΔED50` | Assumed Pure-Xe SD | `Cohen's d` | `n` / group (80% power) | `n` / group (90% power) |
|---:|---:|---:|---:|---:|
| `30% atm` (Li 2018 face value) | `15% atm` | `2.00` | **`5`** | **`7`** |
| `25% atm` | `15% atm` | `1.67` | **`7`** | **`9`** |
| `25% atm` | `20% atm` | `1.25` | **`12`** | **`15`** |
| `15% atm` (conservative) | `15% atm` | `1.00` | **`17`** | **`23`** |
| `15% atm` (conservative) | `20% atm` | `0.75` | **`29`** | **`39`** |

---

## 3. Part B — Exact Quantum Spin-Dynamics Audit of Smith et al. (2021)

We rebuilt Equations (1)–(2) of **Smith, Zadeh Haghighi, Salahub & Simon (2021, *Scientific Reports*, `arXiv:2009.01661v2`)** — modeling a `[O₂•⁻ TrpH•+]` radical pair at the NMDA receptor glycine site (not microtubules!). At their published benchmark (`a₁' = 1896 µT`, `k = 8.6 × 10⁷ s⁻¹`, `r = 1.0 × 10⁶ s⁻¹`, `B = 50 µT`, `Trp-N` `a₂' = 347 µT`), our exact diagonalization reproduces their reported singlet-yield ratios almost identically: **`SR_129 = 0.6996`** (paper `0.70`) and **`SR_131 = 0.7084`** (paper `0.71`), with `Φ_S(I=0) = 0.7601`.

Sweeping the full 3D parameter space `(a₁' ∈ [955, 2644] µT, k, r)` reveals the exact physical bottleneck:

| Parameter Window & Radical-Pair Nucleus | Grid Points | Matching Points (`SR` within `Li 2018 ± 0.08`) | Match % | Max Allowed `r` (`s⁻¹`) | Min Coherence `T₂ = 1/r` | Best Achievable `SR_129`, `SR_131` |
|---|---:|---:|---:|---:|---:|---|
| `Trp indole-N` (`347 µT`), Smith window (`r ≤ 10⁹`) | `7,500` | `795` | **`10.60%`** | `7.94 × 10⁷` | **`12.6 ns`** | `0.695`, `0.710` |
| **`Trp indole-N` (`347 µT`), realistic free `O₂•⁻` (`r ≥ 10⁹`)** | `4,500` | **`0`** | **`0.00%`** | none | **fails (`< 1 ns`)** | `0.977`, `0.989` (no effect) |
| `Trp β-H` (`1600 µT`), Smith window (`r ≤ 10⁹`) | `7,500` | `272` | **`3.63%`** | `8.65 × 10⁶` | **`115.7 ns`** | `0.716`, `0.711` |
| **`Trp β-H` (`1600 µT`), realistic free `O₂•⁻` (`r ≥ 10⁹`)** | `4,500` | **`0`** | **`0.00%`** | none | **fails (`< 1 ns`)** | `0.979`, `0.990` (no effect) |

**Why this matters physically:** As Player & Hore (2019) proved — and Smith et al. acknowledge in their Discussion — free superoxide `O₂•⁻` in aqueous solution undergoes spin-rotational relaxation in **`T₂ < 1 ns`** (`r ≥ 10⁹ s⁻¹`), which washes out hyperfine-driven singlet–triplet mixing completely (`SR_129 ≥ 0.977`, `SR_131 ≥ 0.989`). For the radical-pair model to match Li (2018), the superoxide spin must be immobilized inside the protein pocket to slow its spin relaxation by at least **`13×` (`Trp-N`, `T₂ ≥ 12.6 ns`)** to **`116×` (`Trp-βH`, `T₂ ≥ 115.7 ns`)**.

**Bonus testable prediction (magnetic-field sweep):** At Smith et al.'s optimal point, sweeping external static magnetic field `B` from `50 µT` to `10 mT` leaves `¹²⁹Xe` nearly unchanged (`SR_129 = 0.700 → 0.654 → 0.698`) while strongly attenuating the `¹³¹Xe` spin deficit (`SR_131 = 0.708 → 0.775` at `2 mT` → `0.842` at `10 mT`), providing an inexpensive electromagnetic control test if the mouse isotope effect ever replicates.

---

## 4. What This Means

Xenon nuclear-spin anaesthesia is the single most genuinely intriguing anomaly in the quantum-consciousness literature — and the only one with no obvious classical binding-affinity explanation if it replicates. Our audit shows why it deserves neither dismissal nor premature acceptance: Li et al.'s (2018) mixed-gas difference is statistically real and fits a spin step far better than a linear mass slope (`BF = 169`), **but** it comes from one unreplicated paper where `78%` of anaesthesia came from co-administered isoflurane, pure-xenon error bars were understated `4.55×`, and an unrecorded `0.053%` isoflurane drift could mimic the whole gap. Meanwhile, the leading radical-pair explanation works inside the **conventional NMDA receptor** (it does not require microtubules or Orch OR at all) and fails completely (`0%` match) unless bound superoxide maintains spin coherence `13×` to `116×` longer than free superoxide in water. A hyperbaric, isoflurane-free **`¹³⁰Xe`** replication (`n ≈ 12–15` mice per group) is the clean test that settles whether the anomaly is real.

---

**Authorship & Reproducibility:** AI did this work. Antigravity (Google DeepMind) extracted the primary data and equations, locked the protocol (`758ec41dd7bc`), ran the statistical audit and exact spin-Hamiltonian sweeps (`analysis/run_xenon.py`, zero amendments) and built the figures on 10 December 2026. Eugene directed it.
