# Lab Log — `chiral-anesthetics-tubulin` (Issue #151)

- **2026-12-10:** Opened GitHub issue #151 (`lane:data`, `status:active`) and branch `q/chiral-anesthetics-tubulin`.
- **2026-12-10:** Downloaded 7 RCSB PDB structures (CC0) into `data/` (`6X3V.pdb`, `9YNN.cif`, `6X3T.pdb`, `1JFF.pdb`, `4I4T.pdb`, `1E7B.pdb`, `1DPX.pdb`), verified SHA-256 hashes and cryo-EM ligand centroids (`V8D`, `A1CYU`, `PFL`), and verified distinct stereoisomer InChIKeys for all 6 chiral/isomeric pairs prior to locking.
- **2026-12-10:** Locked protocol via `scripts/lock.py` (`protocol.lock` SHA-256 `1cc7bc9f79cf...`, commit `4d1b4b0`).
- **2026-12-10:** Logged Amendments 1 (RCSB CCD `RI5_ideal.sdf` for picrotoxinin after Open Babel wrote zero coordinates) and 2 (native Vina `--batch` at convergence-verified `exhaustiveness = 4`) in `amendments.md` (`commit 12e643b`) prior to running the full 544-docking suite.
- **2026-12-10:** Completed all 544 dockings (`34/34` batches) and generated figures. Verdict: `docking_cannot_resolve_chirality_even_on_gabaa` — redocking succeeded (`0.24–1.01 Å`), but both Vina and Vinardo failed the `GABA_A` `6X3V`/`9YNN` chirality gate while lysozyme beat `GABA_A` on etomidate; tubulin `1JFF` showed no stereoselectivity (`3/6` Vina, `2/6` Vinardo). Wrote `RESULTS.md` and `site/content/chiral-anesthetics-tubulin.md`.

