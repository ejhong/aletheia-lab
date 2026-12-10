# Lab Log — `microtubule-superradiance` (Issue #149)

- **2026-12-10:** Opened GitHub issue #149 (`lane:data`, `status:active`) and branch `q/microtubule-superradiance`.
- **2026-12-10:** Downloaded 10 public RCSB PDB structures (CC0) into `data/` and verified complete indole atom counts (`CD2`, `CE2`, `CD1`, `NE1`) and helical symmetry records prior to writing `protocol.md` and `MANIFEST.md`. Excluded three zero-Trp candidates (`1UCU`, `1XCK`, `5O3L`) prior to protocol lock.
- **2026-12-10:** Wrote `MANIFEST.md` and `protocol.md`, locked via `scripts/lock.py` (`protocol.lock` SHA-256 `304d13a5de4b...`, commit `ad142d6`).
- **2026-12-10:** Executed `analysis/run_superradiance.py` (`539.4 s`, zero amendments) and `analysis/make_figures.py`. Verdict: `generic_helical_protein_property` — non-neural helical polymers (`TMV_4UDV`, `F_actin_6BNO`, `PulG_5WDA`) and native unextended complexes (`GABA_A 6X3V`, Complex I `6G72`) match or beat both microtubules across superradiant enhancement and thermal QY gain. Wrote `RESULTS.md` and `site/content/microtubule-superradiance.md`.

