# Amendments — `chiral-anesthetics-tubulin` (Issue #151)

Per `AGENTS.md` §3, `protocol.md` is never edited after locking (`protocol.lock` SHA-256 `1cc7bc9f79cf`). Any operational changes required before running the final docking pipeline are logged here in advance and reported in `RESULTS.md`.

## Amendment 1 (2026-12-10) — RCSB CCD 3D Conformer for Picrotoxinin (`RI5_ideal.sdf`)

- **What changed:** Instead of generating 3D coordinates for picrotoxinin from SMILES via `obabel --gen3d --fast`, picrotoxinin is converted to PDBQT (`obabel RI5_ideal.sdf -O picrotoxinin.pdbqt -p 7.4`) directly from the RCSB Chemical Component Dictionary ideal 3D conformer `RI5_ideal.sdf` (`https://files.rcsb.org/ligands/download/RI5_ideal.sdf`, CC0 1.0, retrieved 2026-12-10, SHA-256 `3f0ed8c407f083aaf90cab236e056e020abfa778d45b2caada020055c470ef97`).
- **Why:** Open Babel 3.1.1 `--gen3d --fast` failed on the bridged polycyclic sesquiterpene cage of picrotoxinin and silently emitted all-zero (`0.000, 0.000, 0.000`) atomic coordinates, triggering an AutoDock Vina `tree.h(101)` crash. All 15 other ligands verified valid 3D coordinates (`std = 1.96–5.05 Å`) and passed Vina validation.

## Amendment 2 (2026-12-10) — Native Vina `--batch` Execution and `exhaustiveness = 4`

- **What changed:** Switched from sequential single-ligand `vina` invocations at `--exhaustiveness 8` to AutoDock Vina v1.2.5's native `--batch` mode (computing each receptor pocket grid once for all 16 ligands) with `--exhaustiveness 4`, matching Amendment 1 of our earlier docking study (`#48 anaesthetics-microtubules`).
- **Why:** Recomputing grids per ligand on 18,000-atom cryo-EM `GABA_A` pentamers at `exhaustiveness = 8` on 2 CPU cores projected > 90 minutes runtime. Pre-run convergence check on the `6X3V (R)`-etomidate positive control confirmed `0.000 kcal/mol` difference between `exhaustiveness = 8` (`-7.032 kcal/mol`) and `exhaustiveness = 4` (`-7.032 kcal/mol`). All ligands, receptors, box dimensions (`18 × 18 × 18 Å`), scoring functions (`vina`, `vinardo`), and random seed (`20261210`) remain unchanged.
