# Lab Log — `epothilone-anesthesia` (Issue #150)

- **2026-12-10:** Opened GitHub issue #150 (`lane:data`, `status:active`) and branch `q/epothilone-anesthesia`.
- **2026-12-10:** Extracted primary summary statistics from Khan et al. (2024, *eNeuro* 11:ENEURO.0291-24.2024, PMC11363512), Li et al. (2025, *BMC Anesthesiology*, PMC11869693), and Huang et al. (2026, *Neuropharmacology*, PMID 41519196). Wrote `protocol.md` and `MANIFEST.md` prior to running any meta-analysis or statistical audit.
- **2026-12-10:** Locked protocol via `scripts/lock.py` (`protocol.lock` SHA-256 `232d8619d6a8...`, commit `d3d6e21`).
- **2026-12-10:** Ran `analysis/run_epothilone.py` and `analysis/make_figures.py` (zero amendments). Verdict: `inconsistent_opposite_directions_and_confounded` (`pooled_RE_g = -1.70`, `p = 0.328`, `I² = 96.3%`, Khan post-EpoB slope matches drug-free tolerance slope `4.5 s/d`, EpoD `EC50 0.75%` matches destabilizer vinblastine `0.74%`). Wrote `RESULTS.md` and `site/content/epothilone-anesthesia.md`.

