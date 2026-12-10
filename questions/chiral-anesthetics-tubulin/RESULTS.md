# Results — Do Chiral Intravenous Anaesthetics Show Stereoselective Binding to Tubulin Compared with GABA_A? (`chiral-anesthetics-tubulin`, Issue #151)

**Answer:** **Tubulin shows no consistent stereoselectivity (`3/6` active wins under Vina, `2/6` under Vinardo) — and rigid empirical docking fails our positive-control chirality gate even on cryo-EM `GABA_A` co-crystals.** Although AutoDock Vina and Vinardo place native `(R)`-etomidate (`6X3V`), `(S)`-nidradine (`9YNN`), and propofol (`6X3T`) right back into their experimental cryo-EM pockets (`0.24–1.01 Å` centroid error), neither scorer reliably resolves the known `10–20×` stereoselective potency gap on `GABA_A` (`Vina`: `+0.11 kcal/mol` for `(R)−(S)` etomidate, `−0.15 kcal/mol` for `(S)−(R)` nidradine; `Vinardo`: `+0.56` and `+0.01 kcal/mol`). Meanwhile, chicken egg-white lysozyme (`1DPX`) scores a larger `(R)−(S)` etomidate preference (`+0.51` Vina / `+0.69` Vinardo) than `GABA_A` does. Under our pre-registered decision rules, the verdict is **`docking_cannot_resolve_chirality_even_on_gabaa`** — meaning rigid empirical docking is the wrong tool to settle chiral anaesthetic selectivity on tubulin, and either wet-lab chiral assays (such as `(R)`- vs `(S)`-etomidate in Kalra's TCSPC exciton assay) or alchemical free-energy perturbation (FEP) is required.

---

## 1. Pre-Registered Verdict & Key Numbers

| Metric | AutoDock Vina (`vina`) | Vinardo (`vinardo`) | Pre-Registered Benchmark |
|---|---:|---:|---|
| Verdict code | **`docking_cannot_resolve_chirality_even_on_gabaa`** | (combined) | Stage 1 positive-control chirality gate failed |
| Stage 1a: Cryo-EM redock error (`6X3V` / `9YNN` / `6X3T`) | `1.01 / 0.24 / 0.75 Å` | `0.35 / 0.31 / 0.28 Å` | Sub-Ångström pocket localization succeeds |
| Stage 1b: `GABA_A 6X3V` `(R)−(S)` etomidate `ΔB` | **`+0.11 kcal/mol`** | **`+0.56 kcal/mol`** | Gate required `≥ +0.50` (exp: `+1.4 to +1.8`) |
| Stage 1b: `GABA_A 9YNN` `(S)−(R)` nidradine `ΔB` | **`−0.15 kcal/mol`** | **`+0.01 kcal/mol`** | Gate required `≥ +0.50` (fails on both scorers) |
| Stage 2: Tubulin `1JFF` (8 sites) active wins / 6 pairs | **`3 / 6`** (`+0.24 kcal/mol`) | **`2 / 6`** (`−0.38 kcal/mol`) | No consistent active-over-inactive preference |
| Stage 2: Tubulin `1JFF` `(R)−(S)` etomidate `ΔB` | `−0.16 kcal/mol` | `+0.12 kcal/mol` | Wrong sign (Vina) or noise (Vinardo) |
| Stage 2: Egg-White Lysozyme `1DPX` `(R)−(S)` etomidate `ΔB` | **`+0.51 kcal/mol`** | **`+0.69 kcal/mol`** | Unrelated enzyme beats `GABA_A 6X3V` |
| Tubulin `1JFF` propofol minus inactive `2,6-` / `2,4-DTBP` | `−0.29 / −1.28 kcal/mol` | `+0.16 / −0.52 kcal/mol` | Bulky inactive phenols bind as tightly or tighter |
| Tubulin `1JFF` picrotoxinin score `B` vs `(R)`-etomidate | `6.69` vs `6.56 kcal/mol` | `3.64` vs `4.76 kcal/mol` | Convulsant binds tubulin comparably to etomidate |
| Tubulin `1JFF` heavy-atom size bias (`ρ`, `p`) | **`+0.787` (`p = 0.0003`)** | `+0.146` (`p = 0.59`) | Vina still driven strongly by molecule size |

---

## 2. Stage 1 — Positive-Control Benchmark on Cryo-EM `GABA_A` Co-Crystals

Before trusting any docking score on tubulin, we tested whether rigid empirical docking (`AutoDock Vina v1.2.5`, `vina` and `vinardo`) could recover known experimental stereoselectivity on three cryo-EM human `GABA_A` structures: **`6X3V`** (bound to `(R)`-etomidate, Kim et al. 2020), **`9YNN`** (bound to `(S)`-nidradine, Marinas, Hibbs & Weinrich 2026), and **`6X3T`** (bound to propofol, Kim et al. 2020).

1. **Pose localization worked cleanly:** Both scorers redocked all three native ligands back onto their exact cryo-EM binding coordinates within `0.24–1.01 Å` (Vinardo: `0.28–0.35 Å` across all three).
2. **Enantiomer scoring failed the pre-registered gate:** Despite putting `(R)`-etomidate and `(S)`-nidradine in the right pockets, `vina` scored `(R)`- vs `(S)`-etomidate in `6X3V` at just `+0.106 kcal/mol` (`7.032` vs `6.926 kcal/mol`, vs ~`+1.4 to +1.8 kcal/mol` experimentally) and scored `(S)`-nidradine *worse* than inactive `(R)`-nidradine in `9YNN` (`−0.146 kcal/mol`: `9.353` vs `9.499 kcal/mol`). `vinardo` cleared `+0.50 kcal/mol` on `6X3V` etomidate (`+0.561 kcal/mol`) but gave essentially zero separation on `9YNN` nidradine (`+0.006 kcal/mol`: `5.959` vs `5.953 kcal/mol`).
3. **False positives on an unrelated control protein:** Under both scorers, chicken egg-white lysozyme (`1DPX`) favored `(R)`- over `(S)`-etomidate (`+0.510` Vina, `+0.687 kcal/mol` Vinardo) *more strongly* than `GABA_A 6X3V` did.

---

## 3. Stage 2 — Full 6-Pair Chiral & Analog Panel Across Targets

Active-minus-inactive score differences `ΔB = B_active − B_inactive` (`kcal/mol`; positive means active anaesthetic binds tighter):

### AutoDock Vina (`vina`)

| Target | Etomidate `(R−S)` | Nidradine `(S−R)` | Alphaxalone `(−Δ16)` | Allopreg. `(3α−3β)` | Ketamine `(S−R)` | Thiopental `(S−R)` | Wins/6 | Mean `ΔB` | Size `ρ` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`GABA_A` `6X3V` (etomidate)** | `+0.11` | `+0.73` | `+1.44` | `−2.18` | `+0.05` | `−0.19` | `4/6` | `−0.01` | `−0.31` |
| **`GABA_A` `9YNN` (`(S)`-nidradine)** | `−0.08` | `−0.15` | `+0.19` | `−1.05` | `+0.54` | `+0.73` | `3/6` | `+0.03` | `+0.62` |
| **`GABA_A` `6X3T` (propofol)** | `+0.16` | `+0.09` | `−0.51` | `−0.29` | `−0.14` | `−0.25` | `2/6` | `−0.16` | `−0.18` |
| **Tubulin `1JFF` (8 Craddock sites)** | **`−0.16`** | `+0.60` | `+1.59` | `−0.71` | `+0.26` | `−0.12` | **`3/6`** | **`+0.24`** | **`+0.79`** |
| Egg-White Lysozyme `1DPX` | `+0.51` | `+0.32` | `−0.18` | `−1.32` | `+0.37` | `−0.08` | `3/6` | `−0.06` | `+0.80` |

### Vinardo (`vinardo`)

| Target | Etomidate `(R−S)` | Nidradine `(S−R)` | Alphaxalone `(−Δ16)` | Allopreg. `(3α−3β)` | Ketamine `(S−R)` | Thiopental `(S−R)` | Wins/6 | Mean `ΔB` | Size `ρ` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`GABA_A` `6X3V` (etomidate)** | `+0.56` | `+0.26` | `+0.26` | `−1.03` | `+0.15` | `−0.07` | `4/6` | `+0.02` | `−0.63` |
| **`GABA_A` `9YNN` (`(S)`-nidradine)** | `−0.15` | `+0.01` | `+0.60` | `+0.69` | `−0.10` | `+0.09` | `4/6` | `+0.19` | `−0.59` |
| **`GABA_A` `6X3T` (propofol)** | `+0.31` | `+0.16` | `+0.10` | `−0.40` | `−0.11` | `+0.04` | `4/6` | `+0.02` | `−0.62` |
| **Tubulin `1JFF` (8 Craddock sites)** | **`+0.12`** | `+0.17` | `−0.51` | `−1.02` | `−0.36` | `−0.69` | **`2/6`** | **`−0.38`** | `+0.15` |
| Egg-White Lysozyme `1DPX` | `+0.69` | `+0.21` | `+0.24` | `−0.50` | `−0.04` | `+0.17` | `4/6` | `+0.13` | `+0.55` |

On `tubulin_1jff` (all 8 Craddock sites), neither scorer shows stereoselective anaesthetic binding (`3/6` Vina, `2/6` Vinardo). Under Vina, the bulky non-anaesthetic propofol analogs `2,6-` and `2,4-di-tert-butylphenol` bind *tighter* to tubulin than propofol (`ΔB = −0.29` and `−1.28 kcal/mol`), convulsant picrotoxinin scores `6.69 kcal/mol` (tighter than `(R)`-etomidate's `6.56`), and scores remain dominated by heavy-atom count (`ρ = +0.787, p = 0.0003`) — matching lysozyme (`ρ = +0.803`). (Note: on `GABA_A 6X3T`, Vinardo *did* cleanly prefer propofol over both bulky inactive phenols by `+1.04` and `+0.75 kcal/mol`, reflecting steric rejection in the tight transmembrane propofol pocket.)

---

## 4. Amendments & Limits

- **Reported Amendments (`amendments.md`, logged before execution):**
  1. *Amendment 1:* Open Babel 3.1.1 `--gen3d --fast` wrote all-zero coordinates on bridged polycyclic picrotoxinin (crashing Vina at `tree.h(101)`). Picrotoxinin was converted instead from RCSB CCD `RI5_ideal.sdf` (CC0, SHA-256 `3f0ed8c407f0...`).
  2. *Amendment 2:* Switched from sequential per-ligand Vina calls (`exhaustiveness = 8`) to native Vina `--batch` mode at `exhaustiveness = 4` after confirming `0.000 kcal/mol` convergence difference on `6X3V (R)`-etomidate (`−7.032` vs `−7.032 kcal/mol`), matching `#48`.
- **Secondary-structure box-offset limit (`tubulin_4i4t`, `albumin_1e7b`):** Unlike `6X3V`, `9YNN`, `6X3T`, `1JFF` (all 8 Craddock sites), and `1DPX` — all of which yielded deep, realistic pocket affinities (`4–9.5 kcal/mol`) — the pre-registered approximate box centers on secondary structures `albumin_1e7b` (`B ≈ 0.00`) and `tubulin_4i4t` (`B ≈ 0.1–0.5 kcal/mol`) landed outside open buried cavities and are omitted from the main summary table above (full raw numbers remain in `results/summary.json`). This does not affect Stage 1 (`6X3V`/`9YNN`/`6X3T`) or primary tubulin (`1JFF`).
- **Why this matters for computational proposals (e.g. Boltz-2 / docking):** Because rigid empirical docking fails to resolve `10–20×` enantiomer potency differences even inside `2.9–3.5 Å` cryo-EM `GABA_A` co-crystal structures, any docking-only screen of anaesthetics on tubulin — whether Vina, Vinardo, or an uncalibrated co-folding model trained on nanomolar ligands — must pass an explicit positive-control chirality benchmark on `6X3V` and `9YNN` before its tubulin rankings can be treated as evidence for or against Orch OR.

---

## 5. What This Means

Mirror-image anaesthetic pairs like `(R)`- and `(S)`-etomidate are the sharpest test of whether a protein pocket genuinely tracks consciousness rather than oiliness, because both mirror images have identical size, polarizability, and solubility. When we ran that test through standard molecular docking across 544 runs, tubulin showed no consistent preference for active anaesthetics over their inactive mirror images (`3/6` wins under Vina, `2/6` under Vinardo). **Crucially, however, neither did `GABA_A`** — even inside the exact cryo-EM structures where `(R)`-etomidate and `(S)`-nidradine were solved experimentally, and even though the docking program put both drugs back in the exact right spot to within `1 Å`. That result delivers an important warning before anyone invests in large computational docking screens for Orch OR: standard rigid docking cannot reliably distinguish chiral anaesthetics from their mirror images, so testing `(R)`- vs `(S)`-etomidate on microtubules has to be done either with physics-based alchemical free-energy simulations or directly in the wet lab (for instance, in Kalra's fluorescence assay).

---

**Authorship & Reproducibility:** AI did this work. Antigravity (Google DeepMind) retrieved the public RCSB structures, locked the protocol (`1cc7bc9f79cf`), logged two pre-run amendments (`amendments.md`), executed all 544 AutoDock Vina v1.2.5 dockings (`analysis/run_chiral_docking.py`), and built the figures on 10 December 2026. Eugene directed it.
