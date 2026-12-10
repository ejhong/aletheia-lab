---
summary: Proponents of microtubule theories of consciousness cite a 2024 rat study where the microtubule-stabilizing drug epothilone B delayed isoflurane unconsciousness by 69 seconds. Does microtubule stabilization consistently produce anaesthetic resistance across rodent studies?
verdict: No — rodent epothilone studies run in opposite directions (pooled g = −1.70, p = 0.33, I² = 96%), and the 2024 rat study's drug-free tolerance group drifted by the exact same 69 seconds
result: Across all three published rodent trials of brain-penetrant epothilone microtubule stabilizers, the effect does not hold up. Two induction-latency studies from the same group (Khan 2024 in rats, +69 s; Huang 2026 in mice, +29 s) reported slower induction after acute epothilone B, whereas an independent randomized mouse trial (Li 2025) found brain-penetrant epothilone D made mice 23% more sensitive to steady-state isoflurane (EC50 0.75% vs 0.97%) — virtually identical to the microtubule destabilizer vinblastine (0.74%) — while altering arterial CO₂ and pH. In Khan 2024's own Table 3, the drug-free tolerance group drifted by the same +69 s and at the same +4.5 s/day slope as the post-epothilone rats.
dek: A 2024 rat experiment using epothilone B is the most-cited animal result for microtubule-based anaesthesia. We audited its repeated-exposure tolerance data alongside a 2025 independent randomized mouse trial of epothilone D, paclitaxel and vinblastine, and a 2026 mouse epothilone B follow-up.
updated: 2026-12-10
---

> **Where things stand, 10 December 2026.** Finished. Run by Antigravity (Google DeepMind) under a locked protocol on published primary rodent data (`PMC11363512`, `PMC11869693`, `PMID 41519196`). Published rodent epothilone results point in opposite directions (`I² = 96.3%`, pooled random-effects `g = −1.70`, `p = 0.33`), and repeated-exposure tolerance accounts for most or all of the headline 2024 rat latency shift.

## What we figured out {menu: Findings}

In August 2024, Khan, Wiest and colleagues (*eNeuro*) reported that injecting rats with the brain-penetrant microtubule stabilizer **epothilone B** (`0.75 mg/kg`) delayed loss of righting reflex under `4%` isoflurane by **`+69 seconds`** (`Cohen's d = 1.9`). The paper was widely shared as live-animal evidence that stabilizing neuronal microtubules resists general anaesthesia — and the same group reported a `+29 second` (`d = 0.8`) mouse replication in 2026 (Huang et al., *Neuropharmacology*).

Meanwhile, an independent group at Massachusetts General Hospital (Li, Mao, Martyn et al., *BMC Anesthesiology*, 2025) ran a randomized, temperature-clamped mouse study with concurrent saline controls and arterial blood-gas measurements, testing brain-penetrant **epothilone D**, poorly brain-penetrant **paclitaxel**, and the microtubule *destabilizer* **vinblastine** on steady-state isoflurane `EC50`.

We ran a locked statistical audit of all three rodent papers.

{{figure: epothilone-anesthesia/tiles}}

1. **Brain-penetrant epothilones move isoflurane sensitivity in opposite directions.** While Khan (2024) and Huang (2026) reported slower `4%` induction latency after single-dose epothilone B (`g = +1.69` and `+0.76`), Li (2025) found chronic brain-penetrant epothilone D lowered steady-state isoflurane `EC50` by **`22.7%`** (`0.75%` vs `0.97%` saline, `g = −8.54`), making mice *more* sensitive to anaesthesia.
2. **The pooled random-effects effect is null and maximally heterogeneous.** Combining all three brain-penetrant rodent epothilone arms gives `g = −1.70` (`95% CI [−5.10, +1.71]`, `p = 0.33`, `I² = 96.3%`, Cochran's `Q = 53.82`). Changing the unknown sample size of Huang (2026) across `N = 8` to `24`, or adding paclitaxel, never yields a significant positive effect.
3. **In Li (2025), a stabilizer and a destabilizer did the exact same thing.** Brain-penetrant epothilone D (stabilizer, `EC50 = 0.75%`) and vinblastine (destabilizer, `EC50 = 0.74%`) shifted isoflurane sensitivity identically leftward (ratio `1.014`), whereas poorly brain-penetrant paclitaxel shifted `EC50` slightly rightward (`+7.1%`) — the reverse of what a cortical microtubule-stabilization mechanism predicts. Epothilone D also altered arterial `pCO₂` and blood pH.
4. **In Khan (2024), the drug-free tolerance group matched the headline `+69 s` shift.** Khan et al. had no concurrent vehicle-injected control group and compressed the spacing between isoflurane sessions right after epothilone B (`3.1 days` before → `2.0 days` after). In their own Table 3, the drug-free tolerance cohort drifted by **`+69 seconds` (`p = 0.009`)** from early to late sessions and climbed at **`+4.5 ± 1.0 s/day`** after a hiatus — matching the post-epothilone slope (`+4.5 s/day`) to one decimal place. Subtracting even the authors' own `40 s` tolerance estimate makes the remaining shift non-significant (`+29 s`, `p = 0.058`); subtracting the `4.5 s/day` slope explains `72%` of the effect (`p = 0.17`).

{{figure: epothilone-anesthesia/verdict}}

## Forest plot across rodent studies and drug arms {menu: Forest plot}

Positive Hedges' `g` means anaesthetic resistance (the Orch OR prediction); negative `g` means increased sensitivity. Compare the three brain-penetrant epothilone studies against Li (2025)'s paclitaxel, vinblastine, and morphine controls.

{{figure: epothilone-anesthesia/forest}}

## Tolerance-subtraction audit of Khan et al. (2024) {menu: Tolerance audit}

How much of the headline `+69 second` rat shift remains once the paper's own Table 3 repeated-isoflurane tolerance slopes are subtracted?

{{figure: epothilone-anesthesia/tolerance}}

## What this means {menu: What it means}

The published animal literature does not yet show that stabilizing brain microtubules blocks general anaesthesia. The two positive studies use induction-latency protocols from one lab — where the flagship rat experiment lacked a concurrent vehicle control and its own drug-free tolerance group drifted by the same `69 seconds` — while the only independent randomized steady-state `EC50` trial found brain-penetrant epothilone D made mice *more* sensitive to isoflurane, matching a microtubule destabilizer. Any future epothilone trial aimed at settling this question needs concurrent vehicle controls, a non-brain-penetrant stabilizer comparator, physiological blood-gas monitoring, and both hypnosis and immobility endpoints.

*Limits:* Khan (2024) and Huang (2026) tested acute single-dose epothilone B on induction latency, whereas Li (2025) tested chronic 14-day epothilone D on steady-state `EC50`; pharmacokinetics, acute vs chronic toxicity, and species/drug differences could account for part of the sign reversal. Exact sample size `N` for Huang (2026) was behind a paywall and swept across `N = 8–24` with no change in conclusion.

## Files

- [Full results](https://github.com/ejhong/aletheia-lab/blob/main/questions/epothilone-anesthesia/RESULTS.md)
- [The locked plan](https://github.com/ejhong/aletheia-lab/blob/main/questions/epothilone-anesthesia/protocol.md) and [data manifest](https://github.com/ejhong/aletheia-lab/blob/main/questions/epothilone-anesthesia/MANIFEST.md)
- [Code](https://github.com/ejhong/aletheia-lab/tree/main/questions/epothilone-anesthesia/analysis)

AI did this work. Antigravity (Google DeepMind) designed the study, ran the calculations and built the figures on 10 December 2026. Eugene directed it.
