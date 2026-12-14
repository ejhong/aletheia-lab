# Did MH370 end off the Maldives? Testing a seismic claim and the satellite timing

Issue: #157 · Lane: data · Budget: $10

## Question

On 13–14 December 2026 an X user who signs as Adam (@Marvdvv) posted that Malaysia Airlines flight MH370 ran out of
fuel about 40 km off Kudahuvadhoo in the Maldives on the morning of 8 March 2014, and that seismometers recorded it.
Two questions:

- **A. Satellite timing.** Taking Inmarsat's published timing measurements at face value, could the aircraft have
  reached Kudahuvadhoo by 01:15 UTC (the reported sighting) or by about 01:46 UTC (the claimed impact)? If not, how
  large a timing error would that need, compared with the measurement noise?
- **B. Seismic record.** Is the pair of seismic peaks he cites (at Kaadedhdhoo in the Maldives, then at Diego
  Garcia 762 seconds later) out of the ordinary for those two stations at those hours? And do public stations he
  did not use show anything at the times a source in his area would predict?

## Why it matters

MH370 has not been found. The searches of 2014–2017, 2018 and 2025–2026 followed the "7th arc" in the southern
Indian Ocean, which rests on the same Inmarsat timing data. A Maldives end would move the search by thousands of
kilometres, and he calls the seismic signal "the most profound breakthrough I made during the investigation". No
Aletheia case covers MH370; this question tests a public claim.

## The claim tested (his current version)

From his posts of 13 December 2026 (thread starting https://x.com/Marvdvv/status/2132175961776930864) and
14 December 2026 (https://x.com/Marvdvv/status/2132529434242474027, https://x.com/Marvdvv/status/2132574932408397980,
and the attached "Seismic brief" image dated 14 December 2026):

- "Fuel ran out roughly 40 km (~25 mi) off the coast of Kudahuvadhoo", with contact with the sea "@ ~6:43am
  Maldives time" (01:43 UTC); the brief gives "a rough origin near 01:44 UTC". A map in the thread marks three trial
  points: 22 km on a bearing of 285°, 40 km at 285° and 40 km at 290°, measured from Kudahuvadhoo.
- "Official search was based on an Inmarsat mathematical error." The error is not specified.
- Seismic: station GE.KAAM (Kaadedhdhoo, Maldives), channel BHE, 5–8 Hz, "Marked peak 01:46:42"; station II.DGAR
  (Diego Garcia), location 10, channel BH1, 2–5 Hz, "Marked peak 01:59:24". "The Diego Garcia signal was the strongest
  in its four-hour record. It followed the Maldives peak by 762 seconds". Onsets: KAAM "about 01:46:30–01:46:42 UTC",
  DGAR "about 01:59:08–01:59:18 UTC".
- His reading: "a fast sound wave through the crust reached KAAM; a slow sound wave through the deep-water channel
  reached DGAR". Two arrivals of one waterborne wave could be at most 587 s apart ("881 / 1.50"); for his model the
  "applicable mixed-phase interval from near Kudahuvadhoo is about 690–762 seconds".
- He invites the test: "please go pull the seismic data from both locations & find another sound like this".

Not tested here: his drift modelling, the marine-life labels, the ocean-temperature and telephone points, and the
eyewitness reports.

## Data and sources

Details, URLs, licences and checksums are in `MANIFEST.md` and `analysis/data_files.tsv`.

- **Seismic waveforms** (public FDSN web services, EarthScope and GEOFON), for every day from 2014-01-22 to
  2014-04-22, from 23:30 UTC the day before to 04:10 UTC: II.DGAR.10.BH1, BH2, BHZ (Diego Garcia, 40 samples/s);
  GE.KAAM..BHE, BHN, BHZ (Kaadedhdhoo, Maldives, 20/s); IN.MNC..HHZ (Minicoy, India, 100/s); II.PALK.10.BHZ
  (Pallekele, Sri Lanka, 40/s); GE.HALK..BHZ and GE.MALK..BHZ (Sri Lanka, 20/s); GE.HMDM..BHZ (Hanimaadhoo,
  Maldives, 20/s). Station coordinates from the same services' station metadata. Availability, checked before this
  plan was locked (the counts say only whether data exist): every channel has data on 8 March except GE.HMDM, which
  returned no data for any day of the period; IN.MNC is complete on 37 of the 91 days; the others on 79 to 91.
- **Earthquake catalogues**: ISC, USGS and EMSC event services for 30°S–30°N, 40–110°E: 00:00–04:00 UTC on 8 March
  2014, and (ISC, magnitude 3.5 and above) 21 January to 23 April 2014.
- **Inmarsat timing**: Ashton, Shuster Bruce, Colledge and Dickinson (2015), "The Search for MH370", *Journal of
  Navigation* 68:1–22 (open access): Table 2 (positions of the Perth ground station and of the aircraft at the
  gate; satellite positions before departure), Table 3 (17 timing measurements at the gate), Table 4 (satellite
  position and velocity during the flight), Table 6 (in-flight timing values, including the two log-on values
  corrected by 4,600 µs). Transcribed in `analysis/inmarsat_tables.tsv` and checked number by number against the
  paper's text. Measurement standard deviations from Davey et al. (2016), *Bayesian Methods in the Search for
  MH370*, Table 10.1: 29 µs for routine (R1200) messages, 63 µs for the log-on request (R600).
- **Kudahuvadhoo**: 2.6711°N, 72.89345°E (English Wikipedia article "Kudahuvadhoo", coordinates, retrieved
  2026-12-14).

## Method

Distances along the surface are great-circle distances on a sphere of radius 6,371.0 km. Positions used in
range calculations to the satellite are converted to Earth-centred coordinates on the WGS84 ellipsoid. The speed
of light is 299,792.458 km/s.

**Points.** K = Kudahuvadhoo. P1, P2, P3 = the points 22 km at 285°, 40 km at 285° and 40 km at 290° from K,
along great circles.

### Part A: satellite timing

The burst timing offset (BTO) measures the round trip ground station → satellite → aircraft → satellite → ground
station, less a fixed bias. For an aircraft at position X at time t,
BTO = bias + 2 × (|S(t) − X| + |S(t) − G|) / c, with S the satellite, G the Perth ground station (Table 2) and
c the speed of light; times in µs, distances in km.

- **A1. Calibration check.** For each of the 17 measurements at the gate (Table 3), take the satellite position by
  linear interpolation in time between the rows of Table 2 (5-minute spacing), X = the aircraft at the gate (Table
  2), and compute bias_i = BTO_i − 2(|S − X| + |S − G|)/c. Report the mean, standard deviation and range, against
  the paper's −495,679 µs. Parts A2–A4 use −495,679 µs; also report how much the A4 result moves if our own mean
  is used instead.
- **A2. Residuals at K and P1–P3.** For each in-flight value in Table 6 from 18:25:27 onward (18:25:27 corrected,
  19:41:03, 20:41:05, 21:41:27, 22:41:22, 00:11:00, 00:19:29 corrected), take S(t) = S(t4) + V(t4)·(t − t4), where t4
  is the Table 4 time nearest to t. Compute the predicted BTO for an aircraft at each point at heights 0 and 10.668
  km (35,000 ft), and the residual r = measured − predicted, in µs and in standard deviations (29 µs, or 63 µs for
  the two corrected log-on values).
- **A3. Distance to each ring.** For each in-flight value and each height, the ring is the set of positions whose
  predicted BTO equals the measured one. Find the shortest great-circle distance from K to the ring: for bearings
  0°, 0.5°, …, 359.5° from K, step outward in 1-km steps from 0 to 8,000 km and record the first distance at which the
  predicted BTO crosses the measured value; report the smallest over bearings. For 00:11:00 and 00:19:29, also report
  the average speed needed to cover that distance by 01:15:00 and by 01:46:30.
- **A4. Reach test.** To be at K at time T, the aircraft must have been within D = 1,000 km/h × (T − t) of K at an
  earlier handshake t. (1,000 km/h is above a Boeing 777's top cruising speed, to allow for tailwind.) For t =
  00:11:00 and t = 00:19:29, and for T = 01:15:00 (the sighting, 06:15 Maldives time) and T = 01:46:30 (about his
  impact time), find the smallest |r| over all positions within D of K: bearings every 0.5°, distances every 5 km from
  0 to D, heights 0 and 10.668 km. Report it in µs and in standard deviations.

**Verdict for Part A**, from the 00:11:00 handshake (the routine message nearest the end) and T = 01:46:30 (the more
lenient of the two times):

- **incompatible** if the smallest |r| is more than 10 standard deviations (290 µs);
- **compatible** if it is 3 standard deviations (87 µs) or less;
- **strained** in between.

Report the same figures for the other combinations of t and T. This part cannot test an error Adam has not
specified; it measures how large any error would have to be.

### Part B: the seismic signal

**B0. Catalogues.** Report the number of earthquakes each catalogue lists for 00:00–04:00 UTC on 8 March 2014 in
30°S–30°N, 40–110°E.

**Signal processing**, identical for every station, channel and day. A "day" is the 4-hour analysis window
00:00:00–04:00:00 UTC (written [00:00, 04:00)) together with the padding around it.

1. Take the channel's samples from 23:35:00 (the day before) to 04:05:00. Merge the file's segments. Gaps of 1.0 s or
   less are filled by straight-line interpolation. If a gap is longer than 1.0 s, or the data do not cover the whole
   span, the channel is **incomplete** for that day and is left out of every statistic that needs it (counts
   reported).
2. Convert to floating point, subtract the mean, and multiply by a Tukey (tapered cosine) window with α = 0.02 over
   the whole span.
3. Band-pass with a 4th-order Butterworth filter (second-order sections, `scipy.signal.butter(4, [f1, f2],
   btype="bandpass", fs=fs, output="sos")`), applied forward and backward (`sosfiltfilt`). Call the result y.
4. **Short-term energy** E(t): the mean of y² over a centred window of 5 s (for a sampling rate fs, n = round(5·fs)
   samples, plus one if n is even; at the ends of the span, the window is cut short).
5. **Background** b: the median of E(t) over [00:00, 04:00).
6. **SNR(t) = E(t) / b.** A peak is a maximum of SNR(t); its time is the time of that sample (the first, if tied).

**B1. Diego Garcia** (II.DGAR.10.BH1, 2–5 Hz). For every day, S_D = the largest SNR in [00:00, 04:00), at time t_D.

**B2. Kaadedhdhoo** (GE.KAAM..BHE, 5–8 Hz). For every day, S_K = the largest SNR in [t_D − 772 s, t_D − 680 s]
(his interval of 690–762 s, widened by 10 s each side; the window may start before 00:00, which is why the span
begins at 23:35). Also, for every day, the **within-day rate** L: divide [00:00, 04:00) into 156 consecutive windows
of 92 s (the last 48 s unused) and report the fraction whose largest SNR is at least that day's S_K.

**Check that we are looking at his signal.** On 8 March, t_D should be within 30 s of 01:59:24 and the time of S_K
within 30 s of 01:46:42. If t_D is more than 30 s from 01:59:24 (our largest Diego Garcia burst is elsewhere),
the 8 March values used in B1–B3 are instead the largest SNR within 15 s of 01:59:24 (DGAR) and within 15 s of
01:46:42 (KAAM), compared against the other days' ordinary B1–B2 values; report that his "strongest in its
four-hour record" does not hold for our window and detector.

**Baseline days**: every day from 2014-01-22 to 2014-04-22 except 2014-03-08, with the needed channels complete.

- p_D = share of baseline days with S_D ≥ S_D(8 March).
- p_K = share of baseline days (both channels complete) with S_K ≥ S_K(8 March).
- **B3.** p_J = share of baseline days (both channels complete) with S_D ≥ S_D(8 March) and S_K ≥ S_K(8 March).

**B4. Stations he did not use.** If his source were real, each of these should be reached by a sound wave through
the water. Origins: K, P1, P2, P3. For each origin, each Diego Garcia onset time o ∈ {01:59:08, 01:59:18} and each
waterborne speed v ∈ {1.47, 1.48, 1.49, 1.50, 1.51} km/s, the predicted arrival at station s is o − (d_DGAR − d_s)/v,
with d the great-circle distance from the origin. The window for station s runs from 60 s before the earliest of
these predictions to 60 s after the latest. Stations: GE.KAAM (BHZ, its own waterborne arrival, which his model
requires after the fast wave), IN.MNC (HHZ), II.PALK.10 (BHZ), GE.HALK (BHZ), GE.MALK (BHZ), and GE.HMDM (BHZ, which
has no data and is listed only for completeness); all at 2–5 Hz. Statistic: the largest SNR within the window. For each station, p_s = share of baseline days (channel
complete) whose largest SNR within the same clock-time window is at least the 8 March value. A station with no data
on 8 March is reported as such.

**B5. His timing model** (calculation only; no verdict). For each origin, the interval between a fast wave
through the crust to KAAM (speeds 6.0 and 8.0 km/s) and the waterborne wave to DGAR (1.47 and 1.51 km/s) is
d_DGAR/v_water − d_KAAM/v_crust. Report these intervals against his measured 750–762 s, the origin times they imply
from his DGAR onsets, and the latitude on the meridian of K at which each speed pair gives 756 s.

**Verdicts for Part B.**

- **V1, the Diego Garcia burst:** *unusual* if p_D ≤ 0.02; *somewhat unusual* if 0.02 < p_D ≤ 0.10; *ordinary* if
  p_D > 0.10.
- **V2, the pairing with Kaadedhdhoo:** *better than chance* if p_K ≤ 0.05 and L(8 March) ≤ 0.05; otherwise *no
  better than chance*.
- **V3, other stations:** *corroborated* if at least two of the stations with data on 8 March have p_s ≤ 0.05;
  otherwise *not corroborated*. (With five independent stations, two at 0.05 by chance has a probability of about
  2%.)
- **Overall:** the seismic record *supports* a source near the Maldives if V2 is better than chance and V3 is
  corroborated; it gives *no support* if V2 is no better than chance and V3 is not corroborated; otherwise
  *mixed*.

### Reported alongside (no verdict)

- **Variants**, each giving p_D, p_K, p_J: (a) short-term energy as the median of y² over 10 s in place of the mean
  over 5 s; (b) the three components summed (DGAR BH1+BH2+BHZ, KAAM BHE+BHN+BHZ: E is the 5-s mean of the summed
  y²); (c) 2–8 Hz at both stations; (d) baseline restricted to the 30 days on either side of 8 March (2014-02-06 to
  2014-04-07); (e) the Diego Garcia maximum searched for only in [01:00, 03:00), the span of the download links he
  gives (the background b is unchanged).
- **Sensitivity (injection).** For each baseline day with DGAR BH1 complete, add to y (after filtering) a synthetic
  burst and recompute SNR(t) and S_D. The burst: from numpy's `default_rng` seeded with the day's date as the
  integer YYYYMMDD, first draw its centre time uniformly from [00:30, 03:30], then draw 60 s of standard normal noise;
  filter the noise 2–5 Hz with the same filter, keep its central 20 s, multiply by a 20-s Hann window, and scale it
  so that its mean square over its central 10 s is k times that day's background b (step 5). For k = 4, 16, 64, 256
  (a burst adding roughly k to the SNR), report the share of days on which the burst becomes that day's t_D (within
  10 s) and the median rank of the new S_D among the real baseline S_D values. This shows how strong a burst must be
  to stand out. (k was rescaled after a plumbing test on three baseline days showed that bursts scaled to the median
  of y² never could.)
- **Real earthquakes.** For each ISC event of magnitude 3.5 or more within 3,000 km of DGAR in the period whose
  waterborne arrival at DGAR (distance / 1.48 km/s) falls in [00:00, 04:00) of a day in the period, report that
  day's largest DGAR SNR within 60 s of the predicted arrival, and the rank of that day's S_D.
- The ten baseline days with the largest S_D and their t_D; the distribution of S_D, S_K and L.

## What would count

- **For a Maldives end:** Part A *compatible* or *strained*, and Part B *supports*. That would make the Maldives
  worth a closer look; it would not by itself show MH370 was there.
- **Against:** Part A *incompatible* means a Maldives end needs the satellite timing to be wrong by more than ten
  times its measurement noise; Part B *no support* means the seismic pair is the kind of thing these stations record
  on ordinary days, or no better than a chance pairing.
- **Inconclusive:** Part A *strained*, or Part B *mixed*. The results then say which piece fails.

## Known weaknesses

- Our detector is not his (his is not fully described). It uses his stations, channels, bands, times and
  interval; the variants show how much the choice matters.
- An unusual burst would not show it was an aircraft: small earthquakes, landslides, marine life and human activity
  all make sound in the sea.
- The atolls and banks between the claimed area and some stations can block waterborne sound, so silence at a
  station in B4 is weak evidence. The Diego Garcia hydrophones, which could give a direction, are not public.
- The baseline is 90 days at the same clock hours, so seasonal changes in noise can matter a little; variant (d)
  narrows it.
- Part A takes the published measurements and satellite positions as given. It cannot test a claim that the raw
  logs are wrong, only how wrong they would need to be.

## Replication

Google's model (`gemini-4-neon`) writes its own program from this protocol and `replication/FORMAT.md` alone, and
the two sets of results are compared. It works from standard tables (`.npy` arrays converted from the miniSEED
files, and `analysis/inmarsat_tables.tsv`). It does not repeat the download, the conversion, the injection test,
the real-earthquake list or the figures.

## Budget

$10: about $1 for the plan review and $1 for the replication with Google's model. The data are free.
