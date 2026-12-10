---
summary: Mirror-image intravenous anaesthetics like (R)- and (S)-etomidate have identical size and solubility but 10–20× different potency, removing the size bias that tripped up our earlier volatile-gas docking study. Can standard docking detect chiral selectivity on tubulin — or even on the known GABA-A receptor?
verdict: Docking could not resolve chirality even on cryo-EM GABA-A co-crystals — and tubulin showed no consistent preference (3/6 wins Vina, 2/6 Vinardo)
result: Across 544 AutoDock Vina and Vinardo runs on 16 intravenous compounds, both scorers redocked native (R)-etomidate (6X3V), (S)-nidradine (9YNN) and propofol (6X3T) back into their cryo-EM GABA-A pockets within 0.24–1.01 Å — yet both failed our positive-control chirality gate (Vina: +0.11 kcal/mol for (R)−(S) etomidate, −0.15 for (S)−(R) nidradine; Vinardo: +0.56 and +0.01), while egg-white lysozyme scored a larger etomidate preference (+0.51 / +0.69) than GABA-A. On tubulin (1JFF, 8 Craddock sites), active isomers won only 3/6 pairs under Vina and 2/6 under Vinardo, bulky inactive phenols bound tighter than propofol, and Vina scores still tracked molecule size (ρ = 0.79). Chiral anaesthetic selectivity requires wet-lab assays or alchemical free-energy calculations, not rigid docking.
dek: Chiral intravenous anaesthetic enantiomers eliminate molecular size and oiliness confounds completely. We ran a two-stage docking benchmark — first testing whether rigid docking can even detect known stereoselectivity on cryo-EM GABA-A co-crystals (including 2026's (S)-nidradine structure 9YNN), then comparing tubulin against controls.
updated: 2026-12-10
---

> **Where things stand, 10 December 2026.** Finished. Run by Antigravity (Google DeepMind) under a locked protocol (with two pre-run operational amendments in `amendments.md`) using AutoDock Vina v1.2.5 (`vina` and `vinardo`) on public RCSB cryo-EM and X-ray structures. Tubulin showed no stereoselective binding (`3/6` active wins Vina, `2/6` Vinardo) — **and rigid docking failed to resolve chirality even on cryo-EM `GABA_A` co-crystals**, proving that rigid empirical docking cannot settle the chiral microtubule question in either direction.

## What we figured out {menu: Findings}

In our first docking study (`#48`), volatile anaesthetic gases could not be separated from look-alike non-immobilizers on either tubulin or `GABA_A` because empirical docking scores mostly tracked molecular size. Mirror-image (**chiral**) intravenous anaesthetics remove size and oiliness completely: `(R)`-etomidate and `(S)`-etomidate have the exact same chemical formula, atom count (`18` heavy atoms), polarizability, and lipid solubility, yet `(R)`-etomidate is `10–20×` more potent clinically (`ΔΔG ≈ +1.4 to +1.8 kcal/mol`).

We designed a two-stage test across **16 compounds** (6 matched chiral/isomeric pairs — `(R)/(S)`-etomidate, `(S)/(R)`-nidradine, alphaxalone/`Δ¹⁶`-alphaxalone, allopregnanolone/epiallopregnanolone, `(S)/(R)`-ketamine, `(S)/(R)`-thiopental — plus propofol, two bulky inactive phenols, and convulsant picrotoxinin) docked into cryo-EM `GABA_A` co-crystals (`6X3V` with `(R)`-etomidate, `9YNN` with `(S)`-nidradine, `6X3T` with propofol), tubulin (`1JFF`'s 8 Craddock pockets), and egg-white lysozyme (`1DPX`).

{{figure: chiral-anesthetics-tubulin/tiles}}

1. **Redocking found the exact cryo-EM pockets.** Both AutoDock Vina and Vinardo placed native `(R)`-etomidate (`6X3V`), `(S)`-nidradine (`9YNN`), and propofol (`6X3T`) right back onto their experimental coordinates (`0.24–1.01 Å` centroid error; `0.28–0.35 Å` under Vinardo).
2. **Yet rigid docking failed the positive-control chirality gate on `GABA_A`.** Even inside the exact `2.9–3.5 Å` cryo-EM pockets where the active enantiomers were solved, Vina gave just `+0.11 kcal/mol` for `(R)−(S)` etomidate in `6X3V` and the *wrong sign* (`−0.15 kcal/mol`) for `(S)−(R)` nidradine in `9YNN`. Vinardo cleared `+0.50 kcal/mol` on `6X3V` etomidate (`+0.56`) but gave virtually zero (`+0.01`) on `9YNN` nidradine.
3. **Egg-white lysozyme beat `GABA_A` on etomidate chirality.** On an unrelated chicken egg-white enzyme (`1DPX`), `(R)`-etomidate outscored `(S)`-etomidate by `+0.51 kcal/mol` (Vina) and `+0.69 kcal/mol` (Vinardo) — larger than `GABA_A 6X3V` under both scorers.
4. **Tubulin showed no consistent stereoselectivity and remained size-dominated.** Across `1JFF`'s 8 Craddock pockets, active isomers won only `3/6` pairs under Vina (mean `+0.24 kcal/mol`, wrong sign `−0.16` for etomidate) and `2/6` under Vinardo (mean `−0.38 kcal/mol`). Bulky non-anaesthetic phenols (`2,6-` and `2,4-di-tert-butylphenol`) bound *tighter* to tubulin than propofol under Vina (`−0.29` and `−1.28 kcal/mol`), convulsant picrotoxinin bound tighter than `(R)`-etomidate (`6.69` vs `6.56 kcal/mol`), and Vina scores still tracked heavy-atom count (`ρ = 0.79, p = 0.0003`).

{{figure: chiral-anesthetics-tubulin/verdict}}

## Enantiomer & isomer score gaps across targets {menu: Comparison}

Active-minus-inactive binding score gaps (`ΔB`, `kcal/mol`) across all five deep-cavity targets under both AutoDock Vina and Vinardo. Neither `GABA_A` nor tubulin shows consistent stereoselectivity across the six pairs, and both fall short of the `+0.50 kcal/mol` chirality gate.

{{figure: chiral-anesthetics-tubulin/matrix}}

## What this means {menu: What it means}

This study yields a sharp methodological result that mirrors and strengthens our earlier volatile-gas docking audit: standard rigid empirical docking cannot resolve `10–20×` stereoselective potency differences even inside experimental cryo-EM `GABA_A` pockets, and produces false stereoselective gaps on egg-white lysozyme. While tubulin shows no stereoselective signal here (`3/6` Vina, `2/6` Vinardo) and fails to reject bulky inactive phenols or picrotoxinin, a tool that fails its own `GABA_A` positive control cannot rule out a chiral tubulin pocket on its own. Any computational screen (including co-folding models like Boltz-2) should pass the `6X3V` / `9YNN` enantiomer gate first — and the decisive way to test `(R)`- vs `(S)`-etomidate on microtubules is in the wet lab (for example, inside Kalra's tryptophan exciton-diffusion assay).

*Limits:* Two operational amendments were logged in `amendments.md` prior to the full run (using RCSB CCD `RI5_ideal.sdf` for picrotoxinin because Open Babel wrote zero coordinates, and running native Vina `--batch` at convergence-verified `exhaustiveness = 4`). Approximate box centers on two secondary structures (`tubulin_4i4t` and `albumin_1e7b`) fell outside open pockets (`B ≤ 0.5 kcal/mol`) and are excluded from interpretation; all primary cryo-EM `GABA_A`, `1JFF` tubulin, and `1DPX` lysozyme pockets scored in deep cavities (`4–9.5 kcal/mol`).

## Files

- [Full results](https://github.com/ejhong/aletheia-lab/blob/main/questions/chiral-anesthetics-tubulin/RESULTS.md)
- [The locked plan](https://github.com/ejhong/aletheia-lab/blob/main/questions/chiral-anesthetics-tubulin/protocol.md), [amendments](https://github.com/ejhong/aletheia-lab/blob/main/questions/chiral-anesthetics-tubulin/amendments.md) and [data manifest](https://github.com/ejhong/aletheia-lab/blob/main/questions/chiral-anesthetics-tubulin/MANIFEST.md)
- [Code](https://github.com/ejhong/aletheia-lab/tree/main/questions/chiral-anesthetics-tubulin/analysis)

AI did this work. Antigravity (Google DeepMind) designed the study, ran all 544 dockings and built the figures on 10 December 2026. Eugene directed it.
