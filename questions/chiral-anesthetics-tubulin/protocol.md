# Protocol — Do Chiral Intravenous Anaesthetics Show Stereoselective Binding to Tubulin Compared with GABA_A? (`chiral-anesthetics-tubulin`, Issue #151)

## 1. Exact Question

Our earlier docking study (`#48 anaesthetics-microtubules`) tested 35 *volatile* gases and found that classical AutoDock Vina / Vinardo could not distinguish anaesthetics from non-immobilizers on either tubulin or `GABA_A` because empirical scores are dominated by heavy-atom count (`ρ = 0.79–0.97`). Chiral intravenous (IV) anaesthetic enantiomers eliminate heavy-atom and lipophilicity bias completely: **`(R)`-etomidate** and **`(S)`-etomidate** have identical formula, molecular weight, heavy-atom count (`18`), polarizability, and oil solubility, yet `(R)`-etomidate is `10–20×` more potent clinically (`ΔΔG_exp ≈ +1.4 to +1.8 kcal/mol` at `GABA_A`). Similarly, **Weinrich et al. (2026)** recently solved the `2.9 Å` cryo-EM structure of human `GABA_A` bound to **`(S)`-nidradine (`PDB 9YNN`)**, alongside Kim et al. (2020) cryo-EM structures of `GABA_A` bound to **`(R)`-etomidate (`6X3V`)** and **propofol (`6X3T`)**.

**Exact question (two-stage pre-registered design):**
1. **Stage 1 (Positive-Control Benchmark on `GABA_A`):** Can rigid empirical docking (`AutoDock Vina v1.2.5`, `vina` and `vinardo` scoring functions, `exhaustiveness = 8`) both redock native `(R)`-etomidate (`6X3V`), `(S)`-nidradine (`9YNN`), and propofol (`6X3T`) into their cryo-EM pockets AND resolve the known stereoselective preference (`ΔB = B_active − B_inactive ≥ +0.5 kcal/mol` for `(R)`- vs `(S)`-etomidate in `6X3V` AND `(S)`- vs `(R)`-nidradine in `9YNN`)?
2. **Stage 2 (Tubulin vs. `GABA_A` & Controls):** Across 6 matched chiral/isomeric IV anaesthetic pairs (`(R)/(S)`-etomidate, `(S)/(R)`-nidradine, `alphaxalone/Δ¹⁶-alphaxalone`, `allopregnanolone/epiallopregnanolone`, `(S)/(R)`-ketamine, `(S)/(R)`-thiopental) plus `propofol` vs. bulky inactive phenol decoys (`2,6-` and `2,4-di-tert-butylphenol`) and convulsant `picrotoxinin` (16 ligands × 17 pockets × 2 scorers = 544 dockings), does tubulin (`1JFF` 8 Craddock sites, `4I4T` colchicine/taxane sites) show stereoselective active-over-inactive binding or reject bulky decoys compared with `GABA_A` (`6X3V`, `9YNN`, `6X3T`), Human Serum Albumin (`1E7B`), and Egg-White Lysozyme (`1DPX`)?

## 2. Structures, Ligands, and Parameters

- **Receptors (all RCSB PDB CC0, listed with SHA-256 in `MANIFEST.md`):**
  - `6X3V.pdb` (`GABA_A` α1β2γ2 + `(R)`-etomidate, 2 β–α pockets at `(146.11, 129.74, 121.97)` & `(128.03, 120.40, 146.31)`)
  - `9YNN.cif` (`GABA_A` α1β2γ2 + `(S)`-nidradine, pocket at `(128.00, 109.54, 143.00)`)
  - `6X3T.pdb` (`GABA_A` α1β2γ2 + propofol, 2 pockets at `(134.05, 120.75, 156.36)` & `(110.13, 136.34, 141.96)`)
  - `1JFF.pdb` (bovine αβ-tubulin, all 8 Craddock 2012/2017 persistent sites)
  - `4I4T.pdb` (high-res `1.80 Å` αβ-tubulin, colchicine interface & β-taxane pocket)
  - `1E7B.pdb` (Human Serum Albumin halothane site) and `1DPX.pdb` (Egg-White Lysozyme active cleft)
- **Ligands (16 total):** Built deterministically from canonical isomeric SMILES (using RCSB CCD `V8D` for `(R)`-etomidate and `A1CYU` for `(S)`-nidradine) via Open Babel 3.1.1 (`--gen3d --fast -p 7.4`).
- **Docking settings:** AutoDock Vina v1.2.5 (`--scoring vina` and `--scoring vinardo`), `18 × 18 × 18 Å` box, `--exhaustiveness 8`, `--seed 20261210`. Score `B = −ΔG` (`kcal/mol`, higher = tighter); multi-site targets take `B_best = max_site B`.

## 3. Pre-Registered Verdict Rules

1. **`docking_cannot_resolve_chirality_even_on_gabaa`:** Neither `vina` nor `vinardo` passes the Stage 1 positive-control chirality gate (`ΔB ≥ +0.5 kcal/mol` on BOTH `6X3V (R)/(S)-etomidate` and `9YNN (S)/(R)-nidradine`). Under this outcome, rigid empirical docking is judged unable to resolve stereoselective binding energy even on cryo-EM co-crystals, so null tubulin scores cannot rule out a chiral tubulin pocket (alchemical FEP or wet-lab chiral assays are required).
2. **`stereoselective_tubulin_binding_detected`:** Stage 1 passes AND tubulin `1JFF` favors the active isomer in `≥ 5/6` pairs with mean `ΔB ≥ +0.5 kcal/mol`.
3. **`no_stereoselective_tubulin_binding`:** Stage 1 passes AND tubulin `1JFF` fails the stereoselectivity criterion above.

## 4. Budget & Reproducibility

- **Budget:** `\$0` (RCSB PDB public structures + open-source AutoDock Vina v1.2.5 & Open Babel 3.1.1).
- **Pre-lock rule:** `protocol.lock` committed in its own commit before running any dockings.
