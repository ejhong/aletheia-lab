---
# To update this page, edit this file and push to main; the site rebuilds itself.
# The figures are made by questions/mh370-maldives/analysis/make_figures.py from the results files.
summary: An X user says seismometers recorded MH370 hitting the sea off the Maldives on 8 March 2014, and that the official search rests on an error in the satellite data. Do the seismic records and the satellite timing bear the claim out?
verdict: No. The published satellite timing rules out the Maldives, and the seismic peaks are ordinary
result: Taken as published, the satellite's timing puts the aircraft at least 3,876 km from the Maldives at 00:11 UTC, and the best path to the claimed spot by the claimed time misses the record by 326 times its noise. The two seismic peaks in the claim are real and where the posts put them, but on 64 of 87 other mornings Diego Garcia recorded something louder in the same hours, and the nearby recordings heard nothing unusual.
dek: On 13 and 14 December 2026 an X user who signs as Adam posted that MH370 ran out of fuel about 40 km off Kudahuvadhoo in the Maldives, that seismometers in the Maldives and on Diego Garcia caught the impact, and that the official search followed an error in the satellite data. The posts asked people to pull the seismic data and look. We did, with the test fixed before the records of 8 March were scored.
updated: 2026-12-14
---

> **Where things stand, 14 December 2026.** Finished and replicated. The satellite timing, taken as published, is incompatible with a Maldives end. The seismic peaks in the claim are real but ordinary for those stations, and the stations that should also have heard the sound did not. This cannot say where MH370 is.

## What we figured out

Malaysia Airlines flight MH370 disappeared on 8 March 2014. The searches of 2014–2017, 2018 and 2025–2026 followed the "7th arc" in the southern Indian Ocean, a line drawn from the aircraft's last automatic contacts with an Inmarsat satellite. A Maldives end would move the search thousands of kilometres. The posts call the seismic signal "the most profound breakthrough" of the author's investigation. We tested the current version of the claim, from the posts themselves, without contacting the author.

{{figure: mh370-maldives/verdict}}

{{figure: mh370-maldives/tiles}}

1. **The satellite timing rules it out, as published.** Each automatic contact gives the aircraft's distance from the satellite, so it puts the aircraft on a ring. At 00:11 UTC the nearest point of that ring was 3,876 km from Kudahuvadhoo. Even at 1,000 km/h, the aircraft could have reached the island by the claimed time only from within 1,592 km of it, and the best fit anywhere in that circle is still 9,456 µs off the recorded value. The measurement noise is 29 µs.
2. **The seismic peaks are real.** Diego Garcia's loudest moment between 00:00 and 04:00 UTC is at 01:59:17; the posts give 01:59:24. Kaadedhdhoo, in the Maldives, peaks 754 seconds earlier, at 01:46:42, the posted time to the second.
3. **But they are ordinary.** On 64 of 87 other mornings Diego Garcia recorded a louder moment in the same four hours. Kaadedhdhoo's peak, in the same window before Diego Garcia's, is matched on 17 of 76 days. Using all three components of each seismometer, both look even more ordinary.
4. **Nothing else heard it.** A waterborne sound from the claimed area should also reach Kaadedhdhoo itself and Minicoy, 620 km to the north, a few minutes later. Neither shows anything unusual then. No catalogued earthquake explains the peaks, but the same is true of the loudest moments on most other days.
5. **The claim's own timing model does not fit the claimed spot.** For a fast wave through the rock to Kaadedhdhoo and a slow one through the water to Diego Garcia, the posted trial points give intervals of 708–734 seconds, not the 750–762 measured. That interval needs a source 51–97 km north of the island. (A calculation only; it was not part of the verdict.)

## The satellite timing

{{figure: mh370-maldives/map}}

The timing values and satellite positions are the ones Inmarsat's engineers published in 2015 (Ashton and colleagues, *Journal of Navigation*). We rebuilt their calculation from the published tables. Before using it on the flight we checked it on the 17 measurements made while the aircraft stood at the gate in Kuala Lumpur: it reproduces Inmarsat's calibration to 0.07 µs.

At every contact from 18:25 UTC on, an aircraft at Kudahuvadhoo would have been far closer to the satellite than the recorded values say: by 5,700 µs or more, and by 12,831 µs at 00:11. The posts say the search rested on "an Inmarsat mathematical error" but do not say what it is. A Maldives end needs the last two values to be wrong by about 10,000 µs each, when the same arithmetic gets the calibration right.

## The seismic test

{{figure: mh370-maldives/dgar}}

The detector is simple: filter the record to the band the claim uses, measure the energy over five seconds, and divide by the morning's typical level. On 8 March the loudest moment at Diego Garcia is 11.7 times that level. On a typical morning it is 25 times, and on the loudest it is over 5,000. The rule fixed in advance called the burst unusual only if no other day was as loud. Nearly three days in four were louder.

{{figure: mh370-maldives/kaam}}

The claim pairs the Diego Garcia burst with one at Kaadedhdhoo about 12½ minutes earlier. Taking each day's own loudest Diego Garcia moment and looking at Kaadedhdhoo in the same gap before it gives the chart above. 8 March sits in the upper part of the pack, not at the top. And on 8 March itself, 18 of the 128 stretches of the same length between 00:00 and 04:00 hold a Kaadedhdhoo peak as large.

{{figure: mh370-maldives/traces}}

## How it was done

- **Public data.** 91 mornings of seismic records from six stations (a seventh returned nothing), from the EarthScope and GEOFON archives; earthquake catalogues from ISC, USGS and EMSC; the timing tables from Inmarsat's open-access paper.
- **Fixed in advance.** The plan, the detector, the thresholds and the rule for each verdict were written and locked before any statistic for 8 March was computed. Only three other mornings were run first, to test the code.
- **Reviewed before the lock.** Google's model criticised the plan twice. Its first review found real problems: the Sri Lankan stations sit inland and behind the atolls, so they are now reported without a verdict; the window for the Kaadedhdhoo peak could have missed the posted one; and the overall verdict ignored whether the Diego Garcia burst was unusual.
- **Replicated.** Google's model wrote its own program from the plan alone. After one fix to our unclear notes on the timing table, every compared number and verdict matched.
- **Cost.** $2.42 for the Google API calls. The data are free.

## What went wrong

- **The first plan had real flaws**, found by the outside review before anything was run.
- **Our transcription of the timing table had a column shift** in 24 rows, which stopped the first run before anything was computed. No number changed.
- **A figure was wrong in draft.** The ten-minute traces took, for the last second of each window, the largest value of the rest of the morning. It was caught when we checked the caption against the data.
- **The replication's first program stopped** because our notes did not say that the timing table has no header line.
- **Minicoy's record is broken on most days**, which we did not check before the lock: on 24 of its 37 days it is stuck or spiking. Four of the six days that beat 8 March there are broken days, so Minicoy's half of the station test could not have passed. On its 12 sound days, 8 March is beaten twice. The verdict stands on Kaadedhdhoo's own arrival, which is ordinary.

## What this cannot tell you

- Where MH370 is.
- Whether Inmarsat's raw logs are wrong. The test takes the published values as given and shows how wrong they would have to be.
- Whether an aircraft hitting the sea could register on a seismometer 240 km away. We tested only whether the recorded peaks stand out.
- Much from silence. Atolls and banks can block sound in the water, no seafloor maps were used, and Minicoy's record is sound on only 13 of the 91 days.
- Anything about the claim's other evidence: the drift modelling, the sightings, the marine-life labels and the rest were not tested.
- One AI session designed, ran and wrote up the study, with an outside model's review and replication. No human has checked the numbers.

## Files

- [Full results](https://github.com/ejhong/aletheia-lab/blob/main/questions/mh370-maldives/RESULTS.md)
- [The locked plan](https://github.com/ejhong/aletheia-lab/blob/main/questions/mh370-maldives/protocol.md) and [the review before the lock](https://github.com/ejhong/aletheia-lab/blob/main/questions/mh370-maldives/review/README.md)
- [Code](https://github.com/ejhong/aletheia-lab/tree/main/questions/mh370-maldives/analysis), the [data list](https://github.com/ejhong/aletheia-lab/blob/main/questions/mh370-maldives/MANIFEST.md) and the [replication](https://github.com/ejhong/aletheia-lab/tree/main/questions/mh370-maldives/replication)

AI did this work: Claude Opus 5.5 (Anthropic), with Google `gemini-4-neon` as reviewer and replicator. Eugene directed it.
