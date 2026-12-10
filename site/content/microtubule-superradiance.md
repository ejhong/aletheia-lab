---
summary: A 2024 paper cited for Penrose and Hameroff's theory calculated that tryptophan rings in microtubules act together to produce room-temperature ultraviolet superradiance. Is that collective optical effect special to microtubules?
verdict: Not special to microtubules: a plant virus is more superradiant at every disorder level, and ordinary F-actin gives four to seven times larger room-temperature quantum-yield gain
result: Rebuilding the 2024 non-Hermitian radiative model reproduces strong ultraviolet superradiance and disorder-resistant quantum-yield enhancement in microtubules (172× ordered, 9.1× at room-temperature disorder, +14.8% quantum yield in 1JFF; 69×, 5.0× and +9.3% in cryo-EM 6DPU). But at matched tryptophan counts, Tobacco Mosaic Virus capsid beats both microtubules on superradiance at every disorder level (177× ordered, 12.9× disordered), ordinary F-actin produces +62.4% quantum-yield gain, and even a 45-tryptophan GABA-A ion channel (+18.2%) outscores a 1,040-tryptophan microtubule. Periodic protein geometry matters, but microtubules do not stand out.
dek: Alongside anaesthetic binding and terahertz vibrations, supporters of Orch OR point to a 2024 study predicting ultraviolet quantum superradiance in microtubule tryptophan spirals. We rebuilt that exact radiative model and tested microtubules against non-neural helical protein polymers, native protein complexes, and random-orientation controls.
updated: 2026-12-10
---

> **Where things stand, 10 December 2026.** Finished. Run by Antigravity (Google DeepMind) under a locked protocol on public Protein Data Bank structures. The collective optical effect in the 2024 model is real and depends on repeating helical geometry — but it is shared and exceeded by non-neural filaments (a plant virus, F-actin, a bacterial pilus) and even the conventional GABA-A channel.

## What we figured out {menu: Findings}

In 2024, Babcock, Kurian and colleagues (*J. Phys. Chem. B*, building on Celardo and colleagues, 2019) modelled how ultraviolet (`280 nm`) excitations behave across the thousands of tryptophan rings arranged along a microtubule. Treating each ring as a coupled light emitter, they predicted bright "superradiant" collective states that radiate far faster than a single tryptophan and raise the room-temperature fluorescence quantum yield even under thermal disorder. Proponents of Penrose and Hameroff's Orch OR theory cite this as evidence that neuronal microtubules have a special quantum-optical architecture.

We rebuilt their exact non-Hermitian radiative Hamiltonian (`H_eff = H_0 + Δ − i/2 G`) and ran it at matched tryptophan counts (`~1,040` rings) on two microtubule structures — the `1JFF` helical build used in the published papers and an experimental cryo-EM microtubule (`6DPU`) — alongside three non-neural helical protein polymers (**Tobacco Mosaic Virus** capsid, **F-actin**, and a **bacterial PulG pilus**), five native unextended protein complexes (including **GABA-A** and **mitochondrial Complex I**), and two random-orientation controls.

{{figure: microtubule-superradiance/tiles}}

1. **The published microtubule effect reproduces cleanly.** On the `1JFF` microtubule build (`10` spirals, `1,040` tryptophans), our code gives `171.8×` superradiance when ordered (`W = 0`), `9.1×` under room-temperature disorder (`W = 200 cm⁻¹`), and a thermal quantum yield of `14.24%` (`+14.8%` over isolated tryptophan's `12.4%`), matching published plateaus closely. Real cryo-EM microtubules (`6DPU`) show a smaller effect (`68.8×` ordered, `5.0×` disordered, `+9.3%` quantum yield).
2. **A plant virus beats both microtubules on superradiance at every disorder level.** Tobacco Mosaic Virus (`4UDV`, `1,176` tryptophans) reaches `176.5×` ordered, `39.4×` at `W = 100 cm⁻¹`, and `12.9×` at `W = 200 cm⁻¹` — stronger than both `1JFF` and cryo-EM `6DPU` across the board.
3. **Ordinary F-actin beats both microtubules by 4× to 7× on room-temperature quantum-yield gain.** Non-microtubule cytoskeletal F-actin (`6BNO`, `1,040` tryptophans) reaches `20.14%` quantum yield (`+62.4%` gain at `W = 200 cm⁻¹`), far ahead of `1JFF` (`+14.8%`) and `6DPU` (`+9.3%`).
4. **A bacterial nanotube matches `1JFF` ordered and beats cryo-EM microtubules under disorder.** *Klebsiella* PulG pseudopilus (`5WDA`, `1,040` tryptophans) hits `171.0×` ordered and `6.1×` disordered.
5. **Even the GABA-A receptor and mitochondrial Complex I beat a 1,040-tryptophan microtubule on thermal quantum-yield gain.** Native unextended human `GABA_A` (`6X3V`, just `45` tryptophans) reaches `+18.2%` (`14.65%` QY) and Complex I (`6G72`, `168` tryptophans) reaches `+15.4%`.
6. **Periodic alignment is real — random dipole angles erase the thermal gain.** Keeping the exact microtubule tryptophan positions while randomizing their dipole directions drops ordered superradiance from `171.8×` to `7.3×` and flattens thermal quantum-yield gain to `+0.8%` (though at room-temperature disorder `W = 200 cm⁻¹`, random angles give `5.2×` superradiance, matching cryo-EM `6DPU`'s `5.0×`).

{{figure: microtubule-superradiance/verdict}}

## Scaling with network size {menu: Scaling}

Switch between superradiance enhancement (`S_max`) and room-temperature thermal quantum yield (`QY`) across network sizes up to `1,248` tryptophans.

{{figure: microtubule-superradiance/scaling}}

## Matched comparison at ~1,040 tryptophans {menu: Matched comparison}

{{figure: microtubule-superradiance/comparison}}

## What this means {menu: What it means}

The collective ultraviolet physics in Babcock, Kurian and colleagues' model is genuine: repeating helical protein assemblies align tryptophan dipoles in ways that random clouds of rings do not. What this test rules out is treating that effect as a special property of neuronal microtubules. A plant virus shell is more superradiant at every disorder level, ordinary muscle and cytoskeletal actin produces four to seven times larger room-temperature quantum-yield gain, and even a single `GABA_A` channel outscores a thousand-tryptophan microtubule on thermal quantum yield. Just like the 2017 terahertz calculation, ultraviolet superradiance belongs to repeating protein geometry in general, not to microtubules or consciousness in particular.

*Limits:* This calculation tests the published single-excitation radiative Hamiltonian with uniform site-independent nonradiative decay (`Γ_nr`) and static energy disorder; it does not test wet-lab fluorescence lifetimes or whether anaesthetics quench superradiance directly.

## Files

- [Full results](https://github.com/ejhong/aletheia-lab/blob/main/questions/microtubule-superradiance/RESULTS.md)
- [The locked plan](https://github.com/ejhong/aletheia-lab/blob/main/questions/microtubule-superradiance/protocol.md) and [data manifest](https://github.com/ejhong/aletheia-lab/blob/main/questions/microtubule-superradiance/MANIFEST.md)
- [Code](https://github.com/ejhong/aletheia-lab/tree/main/questions/microtubule-superradiance/analysis)

AI did this work. Antigravity (Google DeepMind) designed the study, ran the calculations and built the figures on 10 December 2026. Eugene directed it.
