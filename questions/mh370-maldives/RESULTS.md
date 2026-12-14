# Results: did MH370 end off the Maldives?

Issue #157 · Lane: data · Plan locked 2026-12-14 at 22:26 UTC (commit `42363d7`) · Run 2026-12-14

## The answer

**No.** Neither test supports a Maldives end. By the table fixed in advance, an *incompatible* timing result with
a seismic result of *no support* reads as **against**.

- **Satellite timing (Part A): incompatible.** Taking Inmarsat's published measurements as they stand, the
  aircraft was at least 3,876 km from Kudahuvadhoo at the 00:11 UTC handshake. To reach the island by 01:46 UTC,
  even at 1,000 km/h, it had to be within 1,592 km of it at 00:11. The best fit anywhere in that circle misses the
  recorded timing value by 9,456 µs: 326 times the measurement noise. The rule fixed in advance called anything
  above 10 times *incompatible*.
- **Seismic record (Part B): no support.** The two peaks in the claim are where the posts put them. Diego Garcia's loudest moment
  in the four hours from 00:00 to 04:00 UTC is at 01:59:17 (the posts give 01:59:24), and Kaadedhdhoo's largest value in
  the window before it is at 01:46:42, the posted time to the second. But neither stands out from what those stations
  ordinarily record. On 64 of 87 other days, Diego Garcia recorded a louder moment in the same four hours.
  Kaadedhdhoo matched its 8 March value, in the same window before that day's Diego Garcia peak, on 17 of 76 days.
  The two other recordings that a waterborne sound from the claimed area should have reached show nothing unusual.

None of this shows where MH370 is. It shows that this evidence does not point to the Maldives.

The claim tested is its author's current version, from posts of 13 and 14 December 2026 by the X user who signs
as Adam (@Marvdvv), quoted in `protocol.md`. We did not contact the author.

## Part A: satellite timing

The timing value (BTO) measures how far the aircraft was from the satellite, so each one puts the aircraft on a
ring on the Earth's surface. All values and satellite positions are from Ashton et al. (2015), Tables 2–4 and 6;
the measurement noise is from Davey et al. (2016), Table 10.1 (29 µs for routine messages, 63 µs for the two log-on
requests).

**A1. Calibration.** From the 17 measurements made with the aircraft at the gate, our formula gives a fixed bias of
−495,679.07 µs (standard deviation 31.1 µs, range −495,740 to −495,640). The paper gives −495,679 µs. The formula
and the transcribed tables reproduce Inmarsat's calibration. Using our own bias instead of the paper's moves every
A4 result by 0.07 µs.

**A2 and A3. Each handshake, measured at Kudahuvadhoo.** At sea level (at 10.7 km height the residuals are about
70 µs larger; the trial points P1–P3 differ from Kudahuvadhoo by 22–41 µs):

| Handshake (UTC) | Measured (µs) | Predicted at Kudahuvadhoo (µs) | Residual | Ring's nearest point | Speed needed to reach Kudahuvadhoo by 01:15 / 01:46:30 |
|---|---|---|---|---|---|
| 18:25:27 (log-on) | 12,520 | 5,745 | 6,775 µs (108 σ) | 2,576 km | 377 / 350 km/h |
| 19:41:03 | 11,500 | 5,797 | 5,703 µs (197 σ) | 2,298 km | 413 / 377 km/h |
| 20:41:05 | 11,740 | 5,763 | 5,977 µs (206 σ) | 2,369 km | 519 / 465 km/h |
| 21:41:27 | 12,780 | 5,664 | 7,116 µs (245 σ) | 2,655 km | 746 / 650 km/h |
| 22:41:22 | 14,540 | 5,513 | 9,027 µs (311 σ) | 3,097 km | 1,210 / 1,004 km/h |
| 00:11:00 | 18,040 | 5,209 | 12,831 µs (442 σ) | 3,876 km | 3,634 / 2,435 km/h |
| 00:19:29 (log-on) | 18,400 | 5,178 | 13,222 µs (210 σ) | 3,950 km | 4,269 / 2,724 km/h |

Kudahuvadhoo lies inside every ring, closer to the satellite than the aircraft was. The nearest point of the 00:11
ring is 3,876 km away, east-north-east of the island.

**A4. Reach test.** To be at an end point at a later time T, the aircraft must have been within 1,000 km/h × (time
left) of it at the handshake. Over every position within that distance of Kudahuvadhoo or any of the three posted trial
points, at sea level or 10.7 km, the smallest residual is:

| From the handshake | To arrive by | Reach | Smallest residual |
|---|---|---|---|
| **00:11:00** | **01:46:30** | **1,592 km** | **9,456 µs (326 σ)**: the verdict |
| 00:11:00 | 01:15:00 | 1,067 km | 10,891 µs (376 σ) |
| 00:19:29 | 01:46:30 | 1,450 km | 10,261 µs (163 σ) |
| 00:19:29 | 01:15:00 | 925 km | 11,614 µs (184 σ) |

In each case the best position is at sea level, on the edge of the circle on the side facing the ring, from
Kudahuvadhoo itself (the trial points do 44–105 µs worse). **Verdict: incompatible** (more than 290 µs).

The posts say the official search rested on "an Inmarsat mathematical error" but do not say what it is. This test
cannot check an unnamed error. It shows its size: a Maldives end needs the last two timing values to be wrong by
about 10,000 µs, after the same formula reproduces the gate calibration to a fraction of a microsecond.

## Part B: the seismic signal

The detector for each channel: band-pass filter, energy averaged over 5 s, divided by the day's median energy in
00:00–04:00 UTC (the signal-to-noise ratio, SNR). The baseline is every day from 22 January to 22 April 2014 except
8 March, at the same hours, with the channels complete.

**Is it the claimed signal?** Yes. Our Diego Garcia maximum (II.DGAR.10.BH1, 2–5 Hz) is at 01:59:17, 7 s before
the posted 01:59:24, so the fallback to the marked times was not needed. Our Kaadedhdhoo maximum in the window 680–792 s
earlier (GE.KAAM..BHE, 5–8 Hz) is at 01:46:42. The interval between them is 754.5 s (762 s in the posts). The posts' statement that
the Diego Garcia signal was the strongest in its four-hour record holds for 00:00–04:00 in our main detector and in
variants (a), (b) and (f), and for 01:00–03:00 in variant (e); it does not hold in the 2–8 Hz variant (c), whose
maximum is at 03:46:27.

**B1–B3. How 8 March compares with the other days.** Each p is (k + 1)/(N + 1), with k the baseline days at least
as large as 8 March.

| Detector | Diego Garcia peak, 8 March | Days at least as loud | Kaadedhdhoo peak, 8 March | Days at least as large | Both at once |
|---|---|---|---|---|---|
| Main (5-s mean) | 11.65 | 64 of 87 (p 0.74) | 2.85 | 17 of 76 (p 0.23) | 10 of 76 (p 0.14) |
| (a) 10-s median | 9.30 | 54 of 87 (p 0.63) | 1.88 | 23 of 76 (p 0.31) | 12 of 76 (p 0.17) |
| (b) three components | 6.27 | 78 of 87 (p 0.90) | 2.52 | 39 of 75 (p 0.53) | 36 of 75 (p 0.49) |

On a typical baseline day the loudest Diego Garcia moment is 25 (quartiles 11.3 and 104; largest 5,341). 8 March's
11.65 is near the lower quartile. Within 8 March itself, 18 of the 128 windows of 112 s between 00:00 and 04:00
(L = 0.14) hold a Kaadedhdhoo peak at least as large as the one in the claim's window; the rule asked for 0.05 or less.

**B4. The nearest other recordings.** Where and when a waterborne wave from the claimed area would arrive (from
the four origins, the two posted Diego Garcia onsets and speeds of 1.48–1.50 km/s), 2–8 Hz:

| Recording | Window (UTC) | 8 March | Days at least as large |
|---|---|---|---|
| Kaadedhdhoo, three components (its own waterborne arrival) | 01:48:14–01:51:05 | 1.64 | 46 of 78 (p 0.59) |
| Minicoy (IN.MNC, HHZ), about 620 km north | 01:52:15–01:55:16 | 4.11 | 6 of 36 (p 0.19); see "Found after the result" |

**B5. The claim's timing model** (calculation only). With a fast wave through the crust to Kaadedhdhoo (6 or 8 km/s) and a
waterborne wave to Diego Garcia (1.48 or 1.50 km/s), Kudahuvadhoo and the three trial points give intervals of
708–734 s, short of the 750–762 s measured in the posts. On Kudahuvadhoo's meridian a 756-s interval needs a source 51–97 km
north of the island (3.13–3.54°N, depending on the speeds), not 22–40 km west-north-west of it. The implied origin
times are 01:46:21–01:46:50 UTC.

**Verdicts.**

- **V1, the Diego Garcia burst: ordinary** (p 0.74 in the main test, above 0.10).
- **V2, the pairing with Kaadedhdhoo: no better than chance** (p 0.23, 0.31 and 0.53; L 0.14).
- **V3, the nearest other recordings: not corroborated** (p 0.59 and 0.19; Minicoy's record turned out to be broken on most days, so its half of the test could not have passed: see "Found after the result").
- **Overall: no support.**

## Reported alongside (no verdict)

- **More detectors.** (c) 2–8 Hz at both stations: our Diego Garcia maximum is elsewhere (03:46:27), so the values
  at the marked times were used: 8.87 (p 0.94) and 2.00 (p 0.22), both at once p 0.19. (d) Baseline of the 30 days either
  side (58 days): p 0.69, 0.29, 0.16. (e) Diego Garcia searched only in 01:00–03:00: same peak, p 0.61, 0.18, 0.10.
  (f) Local background (each second against the 28 minutes around it): 11.34 (p 0.76), 2.92 (p 0.23), p 0.18.
  (g) Baseline without the 14 days with a catalogued earthquake arrival (73 days): p 0.72, 0.22, 0.14.
- **Stations across the atoll chain** (Sri Lanka, BHZ, 2–8 Hz): Pallekele 1.94 (p 0.36), HALK 2.50 (p 0.30), MALK
  1.55 (p 0.80).
- **A wave through the crust** (5–8 Hz, from the posted Kaadedhdhoo onsets at 6–8 km/s): Minicoy 4.38 (p 0.22), Pallekele
  2.43 (p 0.22), HALK 2.63 (p 0.33), MALK 1.10 (p 0.99).
- **Controls.** Kaadedhdhoo 680–792 s *after* the Diego Garcia peak instead of before: 1.38 (p 0.81). Across
  baseline days, the Diego Garcia and Kaadedhdhoo peaks are not related (Spearman −0.13, 76 days). The baseline
  days' Diego Garcia maxima fall in every hour (00, 01, 02 and 03 UTC: 20, 17, 30 and 20 days).
- **Shape of the bursts.** The Diego Garcia burst stays above half its peak for 6.5 s (baseline quartiles 5.2 and
  7.8 s) and shows no repeated pulses (largest autocorrelation −0.002; baseline median 0.02). The Kaadedhdhoo burst
  lasts 9.3 s; its autocorrelation gives no value (it stays above zero to 120 s).
- **What the detector can see.** Synthetic bursts adding about 4, 16, 64 and 256 to the SNR became the day's
  Diego Garcia maximum on 8%, 46%, 74% and 90% of days; even the largest would rank only about 9th of 87. Of 36
  catalogued earthquakes (ISC, magnitude 3.5 or more, within 3,000 km) whose waterborne sound reached Diego Garcia in
  these hours, 12 produced a peak at least as large as 8 March's within 60 s of the predicted arrival, and 8 produced
  more than 50.
- **Catalogued earthquakes on 8 March (B0).** USGS, ISC and EMSC list nothing at 30°S–30°N, 40–110°E between 00:00
  and 04:00. Wider searches from 22:00 on 7 March find one event of magnitude 5 or more worldwide (5.2, near Tual,
  Indonesia, 03:37:52) and three smaller ones in ISC's wider box (50°S–30°N, 30–120°E), all before midnight (3.7
  Mauritius–Réunion region, 3.6 Pakistan, 4.0 south of Java). None predicts an arrival within 5 minutes of either marked time. So no
  catalogued earthquake explains either peak, which is also true of the loudest moments on most other days:
  removing the earthquake days leaves p at 0.72.
- **The loudest baseline days** at Diego Garcia: 23 Feb (5,341), 25 Feb (3,056), 17 Apr (2,000 at 01:47:52), 30 Jan
  (1,373), 5 Feb (712), 17 Mar (479), 28 Mar (430), 27 Feb (395), 16 Apr (354), 20 Mar (222).
- **The traces.** `site/figures/mh370-maldives/traces.html` shows all three components of both stations for ten
  minutes around each marked time. At 01:59 Diego Garcia's BH1 burst (about 12 times background) shows on BH2 at
  half the size; on the vertical component it is smaller than a burst two minutes earlier. At 01:46 Kaadedhdhoo's
  BHE peak is the largest of its ten minutes but only about three times background; the vertical component has
  two bursts of about five times its background, at 01:42:15 and 01:46:30.

## Replication

Google's `gemini-4-neon` wrote its own program from the plan and the format notes alone (`replication/`). Its
first version stopped on reading the timing table, because our notes did not say the table has no header line; the
notes were corrected and the traceback sent back with that one sentence. The second version ran. **Every compared
value agrees**: all of Part A, every day's values in the main detector and variants (a) and (b), every p-value,
both nearby recordings, the B5 geometry and all the verdicts (largest difference 0.09 %, in one day's Minicoy value).
The replication does not cover the items reported alongside, which only our program computes.

## Found after the result (exploratory)

The Minicoy record is broken on most days of the period. Checked after the result (`explore/minicoy-health/`): on
24 of its 37 complete days, from 29 January to 4 March, the record is stuck or spiking, with swings of 25–33
million counts; on the other 13 days, 8 March among them, the largest swing is at most 330,000 counts. (Diego
Garcia, Kaadedhdhoo and the Sri Lankan stations show nothing of the kind on any day.) On four of the broken days
the Minicoy value in the B4 window is 2 to 14 billion: these four are among the six days that beat 8 March. They
mean that Minicoy's p could not have fallen below 0.14 whatever 8 March held, so in practice V3 rested on
Kaadedhdhoo's own waterborne arrival alone. On Minicoy's 12 sound baseline days, 8 March (4.11) is beaten on 9 March
(4.53) and 11 March (5.69): p 0.23, where 12 days could not have given less than 0.077. The crustal check at Minicoy
behaves the same way (p 0.22 with every day, 0.31 with the sound ones). No verdict changes. The plan should have
checked the records' health before the lock, not only whether they had gaps.

## Changes after the lock

- **The timing table** (`amendments.md`). Part A's program stopped on its first read of
  `analysis/inmarsat_tables.tsv`, before computing anything: 24 rows had one empty field too many. The field was
  removed; no number changed. Recorded before Part A ran. Not a change of method.
- **The replication request** asked for detector variants (a) to (e); the plan's Replication section names only
  (a) and (b). The request was corrected before it was sent.
- **A figure bug.** The first draft of the trace figure took, for the last second of each window, the largest value
  of the rest of the day. Found while checking its caption against the data and fixed; no analysis result used that
  code.
- **The replication's format notes** did not say that the timing table has no header line. They were corrected
  after the replication program's first run stopped on it (see Replication).

## Limits

- Part A takes the published measurements and satellite positions as given. It cannot test a claim that the raw
  logs are wrong, only how wrong they would have to be.
- Our detector is not the author's, which is not fully described. It uses the claim's stations, channels, bands,
  times and interval, and the variants show how much the choices matter. Those were chosen after the author had
  looked at the data, so the p-values are, if anything, lenient to the claim.
- An unusual burst would not have shown that an aircraft made it. This study does not judge whether an aircraft
  striking the sea could shake the ground measurably 240 km away.
- Silence at the other stations is weak evidence. Atolls and banks can block waterborne sound, no bathymetry was
  used, and Minicoy's record is sound on only 13 of the 91 days. The Diego Garcia hydrophones, which could give a direction, are
  not public.
- The baseline is 87 days at the same clock hours. Seasonal changes and earthquakes stay in it on purpose (the
  question is whether 8 March stands out from what these stations ordinarily record); variants (d), (f) and (g)
  show they do not change the answer.
- The work was not done in a fresh session: it continued a session that had scoped the question (`log.md`).
- One AI session proposed, designed, ran and wrote up the study, with an outside model's review and replication.
  No human has checked the numbers.

## Who did this

AI did this work. Claude Opus 5.5 (Anthropic, `claude-opus-5-5`) read the posts, wrote the plan and the code, ran
the analysis and wrote this report on 14 December 2026. Google's `gemini-4-neon` reviewed the plan twice before the
lock and wrote the independent replication program the same day. Eugene directed it. Cost: $2.42 at list price
(Google API calls; the data are free). See `SPENDING.md`.

## What this means

An X user says that seismometers in the Maldives and on Diego Garcia recorded MH370 hitting the sea off the
Maldives on the morning of 8 March 2014. We found the two peaks exactly where the posts put them, but they are the kind of
thing these stations record most mornings: on about three days in four, Diego Garcia heard something louder in
the same hours, and the Maldives peak is matched about one day in five. The stations that should also have heard a sound from the
claimed area heard nothing unusual. The satellite's timing records, taken as published, place the aircraft thousands of
kilometres away at its last handshakes, too far to reach the Maldives by the claimed time at any realistic speed, and the
same calculation reproduces Inmarsat's own calibration. This cannot prove where MH370 is. It says that this
evidence does not point to the Maldives.
