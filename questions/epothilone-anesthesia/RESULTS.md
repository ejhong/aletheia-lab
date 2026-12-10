# Results — Does Microtubule Stabilization Consistently Delay General Anesthesia in Rodents? (`epothilone-anesthesia`, Issue #150)

**Answer:** **No.** Across all published rodent studies testing brain-penetrant epothilone microtubule stabilizers against isoflurane anaesthesia, the effects run in **opposite directions** — and the headline rat resistance result is heavily confounded by repeated-isoflurane tolerance. Pooling all three brain-penetrant rodent epothilone studies (Khan et al. 2024 Epothilone B, Li et al. 2025 Epothilone D, and Huang et al. 2026 Epothilone B) yields a non-significant random-effects pooled Hedges' `g = -1.70` (95% CI `[-5.10, +1.71]`, `p = 0.33`) with extreme heterogeneity (`I² = 96.3%`, Cochran's `Q = 53.82`, `p = 2.1 × 10⁻¹²`). Under the pre-registered decision rules, the verdict is **`inconsistent_opposite_directions_and_confounded`**.

---

## 1. Pre-Registered Verdict & Key Numbers

| Metric | Result | Pre-Registered Interpretation |
|---|---|---|
| Verdict code | `inconsistent_opposite_directions_and_confounded` | Opposite signs across epothilones, `I² ≥ 50%`, pooled CI crosses zero |
| Sign consistency across brain-penetrant epothilones | **Failed (`2` positive, `1` strongly negative)** | EpoB delayed latency (`+69 s`, `+29 s`); EpoD lowered steady-state `EC50` (`-22.7%`) |
| Pooled random-effects Hedges' `g` (3 brain-penetrant arms, `N_Huang = 16`) | **`-1.70` (`[-5.10, +1.71]`, `p = 0.328`)** | Insensitive to `N_Huang ∈ {8, 12, 16, 24}` (`g = -1.76` to `-1.67`, all `p > 0.32`) |
| Heterogeneity across rodent epothilone studies | **`I² = 96.3%`, `Q = 53.82` (`p = 2.1 × 10⁻¹²`)** | Studies do not estimate a single consistent directional effect |
| Khan et al. (2024) post-EpoB slope vs drug-free tolerance slope | **`+4.5 s/d` vs `+4.5 ± 1.0 s/d`** | Identical rate once testing interval compressed (`3.1 d → 2.0 d`) |
| Li et al. (2025) EpoD vs microtubule destabilizer Vinblastine `EC50` | **`0.75%` vs `0.74%` (ratio `1.014`)** | Stabilizer and destabilizer shifted sensitivity identically leftward |

---

## 2. Finding 1 — Tolerance-Confound Audit of Khan et al. (2024)

In **Khan et al. (2024, *eNeuro*, `PMC11363512`)**, `N = 8` rats received repeated `4%` isoflurane exposures before and after subcutaneous Epothilone B (`0.75 mg/kg`), with **no concurrent vehicle-injected control group**. The primary result was a `+69 s` increase in LORR latency (`Cohen's d = 1.9`, `p = 0.0016`, inferring paired `SD_diff = 36.32 s`, `SE_diff = 12.84 s`).

Crucially, two facts printed inside Khan et al.'s own paper and Table 3 undercut attributing the `+69 s` shift to Epothilone B:

1. **Inter-session spacing shrank right after Epothilone B:** Pre-EpoB exposures averaged `3.1 days` apart (slope `-1.3 ± 1.8 s/d`), whereas post-EpoB exposures averaged `2.0 days` apart (slope `+4.5 s/d`).
2. **The drug-free Tolerance group (`N = 4`) reproduced the exact same shift and slope:** Without receiving any Epothilone B, the drug-free tolerance group showed an early-vs-late latency increase of **`+69 s` (`p = 0.009`)** — identical to the main group's headline `+69 s` — and after a 41-day hiatus, when re-tested at a `2.65-day` interval, drifted upward at **`+4.5 ± 1.0 s/d`**, identical to the Main group's post-EpoB slope (`+4.5 s/d`).

| Tolerance-Subtraction Scenario (`Khan 2024`, `N = 8`) | Assumed Slope | Effective Days | Predicted Tolerance | % of `+69 s` Explained | Residual Shift | Residual `d` | Two-Sided `p` |
|---|---:|---:|---:|---:|---:|---:|---:|
| Zero tolerance (authors' raw baseline) | `0.00 s/d` | `11 d` | `0.0 s` | `0.0%` | `+69.0 s` | `+1.90` | `0.0010` |
| Tolerance group pre-pause slope | `0.97 s/d` | `11 d` | `10.7 s` | `15.5%` | `+58.3 s` | `+1.61` | `0.0027` |
| Authors' 2-day slope estimate | `2.50 s/d` | `11 d` | `27.5 s` | `39.9%` | `+41.5 s` | `+1.14` | `0.0144` |
| **Authors' own reported 2-day tolerance projection** | `3.64 s/d` | `11 d` | **`40.0 s`** | **`58.0%`** | `+29.0 s` | `+0.80` | **`0.0584`** |
| **Tolerance group post-pause slope (`4.5 s/d`, `t = 11 d`)** | **`4.50 s/d`** | `11 d` | **`49.5 s`** | **`71.7%`** | `+19.5 s` | `+0.54` | **`0.1726`** |
| Tolerance group post-pause slope (`4.5 s/d`, `t = 16 d`) | `4.50 s/d` | `16 d` | `72.0 s` | `104.3%` | `-3.0 s` | `-0.08` | `0.8219` |
| Tolerance group observed early-vs-late shift | `6.27 s/d` | `11 d` | `69.0 s` | `100.0%` | `0.0 s` | `0.00` | `1.0000` |

Subtracting even the authors' own reported `40 s` 2-day tolerance estimate drops the residual effect below two-sided statistical significance (`+29.0 s`, `p = 0.0584`), and subtracting the drug-free tolerance group's post-pause slope (`4.5 s/d` over `11 d`) explains `71.7%` of the effect (`residual +19.5 s`, `p = 0.173`).

---

## 3. Finding 2 — Randomized Mouse Trial (Li et al. 2025) Runs in the Opposite Direction

In **Li et al. (2025, *BMC Anesthesiology*, `PMC11869693`)**, an independent group at Massachusetts General Hospital tested four drugs in randomized, temperature-clamped (`37 ± 0.5 °C`) CD1 mice with concurrent saline controls and arterial blood-gas monitoring, measuring steady-state isoflurane `LORR EC50`:

| Drug Arm (`Li et al. 2025`) | Mechanism & BBB Penetration | `EC50` Drug vs Saline | % Shift | Direction | Hedges' `g` | `1.2%` Latency (`p`) | Physiological Confound |
|---|---|---|---:|---|---:|---|---|
| **Epothilone D** (`n = 12` vs `12`) | **Brain-penetrant MT stabilizer** | **`0.75%` vs `0.97%`** | **`-22.7%`** | **Sensitization (left)** | **`-8.54`** | `p = 0.08` (ind), `0.09` (em) | **Altered arterial `pCO₂` & pH** |
| **Vinblastine** (`n = 11` vs `12`) | **MT destabilizer** (low BBB) | **`0.74%` vs `0.98%`** | **`-24.5%`** | **Sensitization (left)** | **`-15.08`** | `p = 0.03` (ind), `0.001` (em) | No blood-gas/weight change |
| **Paclitaxel** (`n = 11` vs `12`) | Poor-BBB MT stabilizer | `1.05%` vs `0.98%` | `+7.1%` | Resistance (right) | `+3.52` | `p = 0.50` (ind), `0.30` (em) | Weight loss |
| **Morphine** (`n = 11` vs `12`) | Opioid comparator (high BBB) | `1.16%` vs `0.97%` | `+19.6%` | Resistance (right) | `+14.66` | `p = 0.003` (ind), `0.02` (em) | Weight loss |

Three results here directly contradict the Orch OR microtubule-stabilization prediction:

1. **Brain-penetrant Epothilone D sensitized mice to isoflurane (`-22.7%` `EC50`)**, the exact opposite of resistance.
2. **Epothilone D (stabilizer) and Vinblastine (destabilizer) produced nearly identical leftward shifts (`0.75%` vs `0.74%`, ratio `1.014`)**, showing the shift does not track stabilization versus destabilization.
3. **Poorly brain-penetrant Paclitaxel shifted `EC50` slightly rightward (`+7.1%`)** while brain-penetrant Epothilone D shifted it strongly leftward (`-22.7%`) and perturbed arterial `pCO₂`/pH — pointing to peripheral, systemic, or respiratory-acidosis effects rather than a clean cortical microtubule mechanism.

---

## 4. Finding 3 — Random-Effects Meta-Analysis Across All Rodent Studies

Pooling all three brain-penetrant epothilone rodent studies (`Khan 2024` EpoB `g = +1.69 ± 0.55`, `Li 2025` EpoD `g = -8.54 ± 1.30`, `Huang 2026` EpoB `g = +0.76 ± 0.28` at `N = 16`):

| Meta-Analysis Model | `k` | Pooled `g_RE` | 95% CI | `z` | `p` | Cochran's `Q` | `I²` |
|---|---:|---:|---|---:|---:|---:|---:|
| **Primary (3 brain-penetrant epothilones, `N_Huang = 16`)** | `3` | **`-1.70`** | **`[-5.10, +1.71]`** | `-0.98` | **`0.328`** | **`53.82`** | **`96.3%`** |
| Sensitivity: `N_Huang = 8` | `3` | `-1.76` | `[-5.44, +1.91]` | `-0.94` | `0.346` | `53.46` | `96.3%` |
| Sensitivity: `N_Huang = 12` | `3` | `-1.72` | `[-5.22, +1.78]` | `-0.96` | `0.335` | `53.68` | `96.3%` |
| Sensitivity: `N_Huang = 24` | `3` | `-1.67` | `[-4.97, +1.63]` | `-0.99` | `0.321` | `53.98` | `96.3%` |
| Sensitivity: Khan 2024 tolerance-adjusted (`-40 s`) | `3` | `-1.84` | `[-4.53, +0.85]` | `-1.34` | `0.180` | `49.60` | `96.0%` |
| Sensitivity: All 4 MT stabilizers (incl. Paclitaxel) | `4` | `-0.33` | `[-3.07, +2.40]` | `-0.24` | `0.811` | `70.60` | `95.8%` |

*(Non-rodent & clinical context, not pooled: **Emerson et al. 2013**, `PMC3671381`, reported reduced immobilization in* Xenopus *tadpoles exposed to anthracene-derived photo-anesthetics 1-AMA/1-AZA after EpoD or discodermolide — exact Fisher `p = 0.041` for 1-AMA+EpoD, `p = 0.0094` for 1-AMA+discodermolide, `p = 0.112` for 1-AZA+EpoD — where the drugs were photo-affinity ligands designed to bind tubulin directly. **Linganna et al. 2015** examined retrospective human surgical charts for taxane chemotherapy patients and found no consistent anaesthetic resistance; the clinical literature remains confounded by cancer status, neuropathy, and polypharmacy.)*

---

## 5. Limits & Experimental Design Implications

1. **Different dosing regimens and endpoints:** Khan (2024) and Huang (2026) used **acute single-dose Epothilone B** and measured **fixed-concentration induction latency** (which is sensitive to respiration rate, cardiac output, and repeated-exposure tolerance), whereas Li (2025) used **chronic 14-day Epothilone D** and measured **steady-state `LORR EC50`** (which removes pharmacokinetic induction-rate confounds, though chronic dosing introduces toxicity and blood-gas shifts).
2. **Paywalled details in Huang et al. (2026):** Exact sample size `N` and raw vehicle-control curves from `PMID 41519196` were not in the open PubMed abstract; our sensitivity sweep from `N = 8` to `24` shows the pooled conclusion does not depend on `N`.
3. **What a decisive next rodent experiment requires:** Any new Epothilone B trial (such as an acute etomidate `EC50` curve in mice) needs (a) **randomized concurrent vehicle controls** with no pre-exposure tolerance confounding, (b) a **non-brain-penetrant microtubule stabilizer comparator** (e.g., paclitaxel or ixabepilone) to separate cortical from peripheral/PK effects, (c) **blood-gas / physiological monitoring**, and (d) **both hypnosis (`LORR`) and immobility/nociception endpoints** to test whether any shift is selective for consciousness.

---

## 6. What This Means

Right now, the rodent evidence does not establish that stabilizing brain microtubules makes animals resistant to general anaesthesia. The two studies reporting slower induction after Epothilone B come from the same lab using induction-latency assays — and in the first study, the drug-free tolerance group drifted by the exact same `+69 seconds` and at the exact same slope (`+4.5 s/day`) as the drug-treated rats. Meanwhile, the only independent, randomized, steady-state `EC50` study tested brain-penetrant Epothilone D and found the **opposite** result: mice became `23%` *more* sensitive to isoflurane, matching the microtubule *destabilizer* vinblastine (`-25%`) while shifting blood carbon dioxide and pH. Until a blinded, concurrent-controlled steady-state study with a non-brain-penetrant comparator resolves this contradiction, epothilone animal studies do not provide reliable support for microtubule-driven consciousness.

---

**Authorship & Reproducibility:** AI did this work. Antigravity (Google DeepMind) extracted the primary statistics, locked the protocol (`232d8619d6a8`), ran the analysis (`analysis/run_epothilone.py`, zero amendments) and generated the figures on 10 December 2026. Eugene directed it.
