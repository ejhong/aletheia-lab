# Lab Log — `xenon-spin-anesthesia` (Issue #152)

- **2026-12-10:** Opened GitHub issue #152 (`lane:data`, `status:active`) and branch `q/xenon-spin-anesthesia`.
- **2026-12-10:** Verified primary dose-response data from Li et al. (2018, *Anesthesiology* 129:271–277, PMID 29642079) and spin-Hamiltonian Eqs. (1)–(2) + DFT parameters from Smith, Zadeh Haghighi, Salahub & Simon (2021, *Scientific Reports* 11:6287, `arXiv:2009.01661v2`). Wrote `protocol.md` and `MANIFEST.md` prior to running any analysis.
- **2026-12-10:** Locked protocol via `scripts/lock.py` (`protocol.lock` SHA-256 `758ec41dd7bc...`, commit `1277878`).
- **2026-12-10:** Ran `analysis/run_xenon.py` and `analysis/make_figures.py` (zero amendments). Verdict: `real_in_sample_shift_but_confounded_and_model_needs_slow_relaxation` (`p = 1.14e-7`, `BF_spin_vs_mass = 169.0`, `4.55×` pure-Xe SD understatement, `0.053%` isoflurane drift confound, `0 / 4,500` realistic `O₂•⁻` matches, minimum `T₂ = 12.6 ns` Trp-N / `115.7 ns` Trp-βH). Wrote `RESULTS.md` and `site/content/xenon-spin-anesthesia.md`.

