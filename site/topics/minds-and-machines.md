---
# A topic page. "questions:" lists issue numbers in reading order. Edit and push to main; the site rebuilds itself.
# The scorecard and tiles are made by scripts/make_topic_figures.py; rerun it when a result changes.
title: Penrose, Gödel and the machine
summary: Can mathematics settle whether a mind is a machine, whether a machine could be conscious, or whether a capable machine must seek power? Three famous lines of argument say yes, and a proof checker went through all three. Each proves something real and less than its slogan. Penrose's own physical theory of consciousness — Orch OR, tying anaesthesia to quantum effects in neuronal microtubules — has now had six locked tests here: two docking benchmarks, two physics rebuilds, an audit of the rodent epothilone trials, and an audit of xenon nuclear-spin anaesthesia. None of them singled out microtubules; the one genuinely intriguing quantum anomaly (xenon nuclear spin) remains unreplicated, rests on an isoflurane-dominated mixture with unscaled error bars, and is modelled in the conventional NMDA receptor rather than microtubules.
questions: 19, 66, 67, 48, 115, 149, 151, 150, 152, 1
order: 2
atlas: orch-or
atlas_title: Collapse, Not Computation
updated: 2026-12-10
image: minds-and-machines
image_alt: An engraving of a human head in profile facing a brass calculating engine, joined by a ribbon that leaves the head as a loop and reaches the machine as a straight chain.
---

{{figure: topic-minds-and-machines/tiles}}

## The idea

Some of the boldest claims about minds are arguments, not experiments.

Roger Penrose argued from Gödel's incompleteness theorem that human mathematical insight cannot be the work of any computer. If he is right, no machine built on present lines will ever think as a mathematician does.

The "unfolding argument" comes from the other side of the field. It says that any system with feedback loops can be swapped for one without them that behaves identically, so a theory that ties consciousness to such loops is either false or beyond testing. If it is right, the best-known mathematical theory of consciousness is in trouble, and so is any hope of telling whether a system is conscious by looking at how it is built.

A third argument is about what a capable machine would do. Theorems about rational choice are cited to show that any sufficiently capable AI must act like a single-minded maximiser, gather power and resist being switched off.

All three have been argued over for years, in prose, partly because nobody agrees on what exactly they assume. A proof checker does not take sides. Written out in full, an argument either follows from its stated assumptions or it does not, and the checker shows which assumption carries the weight.

## The scorecard

{{figure: topic-minds-and-machines/scorecard}}

## The same thing happened twice

The two arguments about minds point in opposite directions. Penrose's would put minds beyond machines. The unfolding argument would make what goes on inside a machine irrelevant. Under the checker they came apart in the same way.

**Each proves something real.** If your mind were a particular machine, you could not also know that machine to be reliable. And any system with feedback loops does have a loop-free twin, for an experiment of any fixed length.

**Each proves less than its slogan.** "The mind is not a machine" does not follow: a machine can be perfectly reliable without being able to know it. "Loops cannot matter" does not follow either: with no limit on time, a single bit of memory has no loop-free twin at all, and a twin for a thousand steps needs a thousand parts.

**In each, one assumption does the work, and it is not about machines.** For Penrose it is "I know that what I know is true", a claim about self-knowledge that would make trouble for any reasoner. For the unfolding argument it is "behaviour is the only evidence there is about consciousness". Grant that, and the argument reaches every theory that looks inside a system. Refuse it, and nothing follows.

Penrose's argument, as the checker left it:

{{figure: godel-argument/verdict}}

The unfolding argument, by which assumption gives which result:

{{figure: unfolding-argument/premises}}

That is what a proof checker is good for here. It did not settle whether minds are machines. It found, in both cases, the sentence on which the whole dispute turns, and that sentence is one a philosopher has to argue for and no theorem can supply.

## A third argument: must a capable machine seek power?

Three kinds of theorem are usually cited together.

- **Coherence.** An agent whose preferences cannot be exploited must act as if it maximises expected utility.
- **Power-seeking.** For most goals, the best policy keeps its options open, and so gathers power (Turner and others, 2021 and 2022).
- **Shutdown.** An agent that maximises expected utility will either block its off-switch or press it (Soares and others, 2015; Thornley, 2025).

Google's model wrote fourteen statements from these results and proved them all. The order of work was different this time. In the two studies above, outside models read every statement against its source before it was fixed. Here the statements were fixed and proved first, and Anthropic's models checked them against the papers afterwards.

**The real theorems hold.** The expected-utility theorem is proved in full, with all four of its conditions in use. So is the lemma underneath "optimal policies tend to seek power", for finite sets of options, and the counting lemmas of the 2022 paper. One old observation is checked too: "acts as if it maximises some utility" is empty by itself, because any fixed way of behaving maximises some utility over whole histories.

**They prove less than the slogan, and their authors say so.** The theorems describe an idealised agent. Turner and others (2021) write: "Our results do not mathematically prove that hypothetical superintelligent AI agents will seek power." They add what they expect of such agents, as conjecture. Whether real systems will be of the idealised kind is a question about training and engineering, and no theorem here answers it.

**The search for the one assumption did not come off.** The study offered counterexamples meant to show that each conclusion fails when a single assumption is dropped. Checked against the papers, five of the fourteen statements are small examples that do not show it. Three of them drop no assumption that the power-seeking theorems make. One was aimed at a question philosophers still dispute, whether an agent with gaps in its preferences can be exploited, and was credited to a book that argues the opposite.

{{figure: power-seeking/premises}}

So two parts of the pattern repeat: a real theorem, and a slogan larger than the theorem. The third part, the sentence on which the dispute turns, was not found. The reason is the order of work. Statements that had been read against their sources before they were fixed could be mended. These could only be reported. Read more: [the power-seeking study](../../questions/power-seeking/).

## Penrose's physics: anaesthetics, microtubules, and quantum spin

Penrose did not stop at logic. With the anaesthetist Stuart Hameroff he proposed where in the brain the non-mechanical thing happens: in microtubules, the scaffolding inside nerve cells, through an effect of quantum physics. The theory is called Orch OR. One of its plainest claims is about anaesthesia: that the drugs which switch consciousness off do so by acting on the microtubule protein, and not, as most researchers think, on ion channels at the cell's surface.

We have now run **six** locked studies covering the computational, biophysical, animal, and quantum-spin pillars of that case.

**1. Do anaesthetic gases — or mirror-image IV drugs — pick out microtubules in docking?** First, a docking program was asked how tightly 27 anaesthetic gases and 7 look-alike non-immobilizers sit in pockets on tubulin and seven other proteins ([`#48`](../../questions/anaesthetics-microtubules/)). Tubulin did not stand out — but neither did the known ion-channel targets, because the scores mostly tracked molecule size. Next, we removed size and oiliness altogether by testing six mirror-image (chiral) and isomeric intravenous anaesthetic pairs — including `(R)`- vs `(S)`-etomidate (`10–20×` different potency, identical size) and `(S)`- vs `(R)`-nidradine — across 544 AutoDock Vina and Vinardo runs ([`#151`](../../questions/chiral-anesthetics-tubulin/)). Both scorers redocked native drugs back into cryo-EM `GABA_A` pockets within `0.24–1.01 Å`, yet both failed the positive-control chirality gate even on `GABA_A` (`6X3V`, `9YNN`), while egg-white lysozyme scored a larger etomidate preference than `GABA_A`. Tubulin showed no stereoselectivity (`3/6` Vina, `2/6` Vinardo) and stayed size-biased. The lesson is sharp: rigid empirical docking cannot settle chiral anaesthetic selectivity — wet-lab chiral assays or alchemical free-energy simulations are required.

**2. Do microtubules have special terahertz vibrations or ultraviolet superradiance?** Two flagship theory papers are cited for special collective physics inside tubulin's aromatic tryptophan rings: Craddock, Hameroff and colleagues' 2017 classical terahertz dipole model, and Babcock, Kurian and colleagues' 2024 quantum ultraviolet superradiance model. Rebuilding the 2017 vibration model across nine proteins and 35 gases ([`#115`](../../questions/anaesthetics-terahertz/)) showed that its slowing-versus-speeding split follows molecule size and shows up equally in egg-white protein and random rings; scored the paper's own way, tubulin does no better than `GABA_A` or a blood carrier protein. Rebuilding the 2024 non-Hermitian superradiance model at matched tryptophan counts ([`#149`](../../questions/microtubule-superradiance/)) reproduced the collective optical effect in microtubules cleanly (`172×` ordered, `9.1×` disordered, `+14.8%` room-temperature quantum yield in `1JFF`; `69×`, `5.0×` and `+9.3%` in cryo-EM `6DPU`) — and then showed that a **plant virus** (Tobacco Mosaic Virus) beats both microtubules on superradiance at every disorder level (`177×` / `12.9×`), ordinary **F-actin** gives `4×` to `7×` larger room-temperature quantum-yield gain (`+62.4%`), and even a 45-tryptophan `GABA_A` channel (`+18.2%`) outscores a 1,040-tryptophan microtubule. Periodic protein geometry matters, but microtubules do not stand out.

{{figure: microtubule-superradiance/verdict}}

**3. Does stabilizing microtubules make rodents resistant to anaesthesia?** The most-cited live-animal study for Orch OR (Khan et al., 2024) reported that brain-penetrant epothilone B delayed rat `4%` isoflurane induction by `+69 seconds`, followed by a `+29 second` mouse study from the same group (Huang et al., 2026). Auditing all published rodent epothilone trials ([`#150`](../../questions/epothilone-anesthesia/)) overturned that picture. An independent, randomized steady-state mouse trial (Li et al., 2025) found that brain-penetrant **epothilone D** pushed sensitivity in the **opposite** direction (`−22.7%` `EC50`), virtually identical to the microtubule *destabilizer* vinblastine (`−24.5%`), while altering arterial `pCO₂` and pH. Pooling all three brain-penetrant rodent studies gives a null random-effects estimate (`g = −1.70`, `p = 0.33`) with `96%` heterogeneity — and in Khan (2024)'s own Table 3, the drug-free repeated-isoflurane tolerance cohort drifted by the exact same `+69 seconds` (`p = 0.009`) and `+4.5 s/day` slope as the post-epothilone rats.

**4. What about xenon nuclear-spin anaesthesia?** In 2018, Li et al. reported that spin-bearing xenon isotopes (`¹²⁹Xe`, `¹³¹Xe`) were weaker anaesthetics in mice than spin-zero isotopes (`¹³²Xe`, `¹³⁴Xe`). Because nuclear spin does not touch classical chemistry, this is the single anomaly with the highest ceiling. Auditing the 2018 data and rebuilding Smith et al.'s (2021) quantum radical-pair model ([`#152`](../../questions/xenon-spin-anesthesia/)) yielded a split verdict. Within the 2018 dataset, the mixed-gas difference is statistically real (`p = 1.1 × 10⁻⁷`) and fits a binary spin step much better than a linear atomic-mass slope (`Bayes factor = 169`). Yet `78%` of anaesthesia came from co-administered `0.50%` isoflurane: dividing by the `0.22` xenon fraction without rescaling standard deviations understated pure-xenon error bars by **`4.55×`** (`±18–32%` instead of `±4–7%`), and an unrecorded `0.053%` isoflurane drift mimics the entire isotope gap. On the theory side, the 2021 radical-pair model lives inside the conventional **NMDA receptor** (not microtubules) and fails `100%` (`0 / 4,500` parameter points) at realistic free-superoxide spin relaxation (`T₂ ≤ 1 ns`), requiring `13×` to `116×` slower relaxation (`T₂ ≥ 12.6–116 ns`) inside the pocket.

{{figure: xenon-spin-anesthesia/verdict}}

Put together, none of the six studies found an anaesthetic or quantum-optical property unique to microtubules. Two computational pillars (terahertz shifts and ultraviolet superradiance) turned out to be generic properties of repeating protein structures; both docking studies showed that rigid empirical docking cannot resolve anaesthetic selectivity even on `GABA_A`; the rodent epothilone literature runs in opposite directions and is confounded by repeated-exposure tolerance; and the one genuinely intriguing quantum anomaly (xenon nuclear spin) remains unreplicated, carries `4.55×` understated pure-gas error bars, and does not implicate microtubules even if it holds up.

## What this does not settle

- **Whether the assumptions are true of real minds.** A proof checker says what follows from what. An argument that fails as a proof may still have a true conclusion.
- **Wet-lab chiral exciton assays on purified microtubules.** Neither docking study can substitute for running `(R)`- vs `(S)`-etomidate (at clinical `2–5 µM`), non-immobilizer `F6`, and convulsant picrotoxin blinded in Kalra et al.'s (2023) TCSPC tryptophan exciton-diffusion assay — nor for checking whether reported exciton drops reflect depolymerization or dye interference.
- **A clean, concurrent-controlled epothilone trial.** Resolving Khan (2024) vs Li (2025) requires randomized concurrent vehicle controls, a non-brain-penetrant stabilizer comparator, blood-gas monitoring, and both hypnosis (`LORR`) and immobility endpoints.
- **A hyperbaric, isoflurane-free `¹³⁰Xe` replication.** Testing spin-zero `¹³⁰Xe` (intermediate mass `130`) without isoflurane (`n ≈ 12–15` mice/group) cleanly breaks both the mass confound and the isoflurane-additivity confound of Li (2018).
- **The rest of Penrose's physics.** Whether quantum coherence survives to millisecond timescales in living brains, and whether gravity collapses quantum states, are questions for experimental physics and neuroscience.
- **How any AI system will behave.** The power-seeking theorems are about idealised agents. Whether trained systems resemble them is not a question a proof checker can take.
- **Whether gaps in preferences protect an agent from being exploited, or keep it willing to be switched off.** The study's statements did not test either, and both are in live dispute.
- **Whether machines will in fact do what Penrose said they could not.** A standing watch on that is planned.
- **The limits of the work itself.** AI models wrote the formal statements, proofs, and all six anaesthesia studies. Outside models checked the formal statements and earlier anaesthesia studies; the four newest studies (`#149–#152`) were run under locked pre-registered protocols by Antigravity (Google DeepMind) and await independent second-vendor replication. No human specialist has audited any of it, and the authors are themselves the kind of system these arguments are about.

