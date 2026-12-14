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
  DGAR "about 01:59:08–01:59:18 UTC". The four-hour record is not specified; his reproduction links download
  01:00–03:00 UTC.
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
- **Earthquake catalogues**: ISC, USGS and EMSC event services for 30°S–30°N, 40–110°E, 00:00–04:00 UTC on 8 March
  2014; ISC, magnitude 3.5 and above, same region, 21 January to 23 April 2014. To be downloaded after the lock for
  B0: USGS, magnitude 5.0 and above, the whole Earth, 22:00 UTC on 7 March to 04:00 UTC on 8 March; ISC, any
  magnitude, 50°S–30°N, 30–120°E, the same hours.
- **Inmarsat timing**: Ashton, Shuster Bruce, Colledge and Dickinson (2015), "The Search for MH370", *Journal of
  Navigation* 68:1–22 (open access): Table 2 (positions of the Perth ground station and of the aircraft at the
  gate; satellite positions every 5 minutes before departure), Table 3 (17 timing measurements at the gate), Table 4
  (satellite position and velocity during the flight), Table 6 (in-flight timing values). Transcribed in
  `analysis/inmarsat_tables.tsv` and checked number by number against the paper's text. The two log-on values are
  entered already corrected, as the paper gives them (12,520 µs at 18:25:27 and 18,400 µs at 00:19:29: the measured
  values less a fixed 4,600 µs offset). Following the paper, the values at 18:25:34–18:28:15 and 00:19:37 are not
  used ("should be ignored", §3.3). Measurement standard deviations from Davey et al. (2016), *Bayesian Methods in the
  Search for MH370*, Table 10.1: 29 µs for routine (R1200) messages, 63 µs for the log-on request (R600).
- **Kudahuvadhoo**: 2.6711°N, 72.89345°E (English Wikipedia article "Kudahuvadhoo", coordinates, retrieved
  2026-12-14).

## Method

**Geometry.** Distances along the surface are great-circle distances on a sphere of radius R = 6,371.0 km
(haversine). The point at distance d and initial bearing θ from (φ1, λ1) is found on the same sphere:
φ2 = asin(sin φ1 cos δ + cos φ1 sin δ cos θ), λ2 = λ1 + atan2(sin θ sin δ cos φ1, cos δ − sin φ1 sin φ2), δ = d/R.
For range calculations to the satellite, a point's latitude and longitude are then treated as geodetic coordinates on
the WGS84 ellipsoid (a = 6,378.137 km, f = 1/298.257223563), with height h above it, and converted to Earth-centred,
Earth-fixed (ECEF) coordinates in km. The speed of light is c = 0.299792458 km/µs.

**Points.** K = Kudahuvadhoo. P1, P2, P3 = the points 22 km at 285°, 40 km at 285° and 40 km at 290° from K.

**Times and windows.** A sample's time is the time of the channel's first sample plus i/fs. A sample is in a
half-open window [lo, hi) if lo ≤ t < hi and in a closed window [lo, hi] if lo ≤ t ≤ hi. Times are written as UTC
clock times on 8 March, or as seconds after 00:00:00 UTC of the day in question.

**p-values.** With N baseline days and k of them at least as large as 8 March, p = (k + 1) / (N + 1).

### Part A: satellite timing

The burst timing offset (BTO) measures the round trip ground station → satellite → aircraft → satellite → ground
station, less a fixed bias. For an aircraft at ECEF position X at time t,
BTO = bias + 2 × (|S(t) − X| + |S(t) − G|) / c, in µs, with S the satellite, G the Perth ground station (Table 2),
distances in km and c in km/µs.

- **A1. Calibration check.** For each of the 17 measurements at the gate (Table 3), take the satellite position by
  linear interpolation in time of each ECEF coordinate between the rows of Table 2, X = the aircraft at the gate
  (Table 2), and compute bias_i = BTO_i − 2(|S − X| + |S − G|)/c. Report the mean, the standard deviation (with N − 1)
  and the range, against the paper's −495,679 µs. Parts A2–A4 use −495,679 µs; also report how much the A4 result
  moves if our own mean is used instead.
- **A2. Residuals at K and P1–P3.** For each in-flight value from 18:25:27 onward (18:25:27, 19:41:03, 20:41:05,
  21:41:27, 22:41:22, 00:11:00, 00:19:29), take S(t) = S(t4) + V(t4)·(t − t4), where t4 is the Table 4 time nearest
  to t. (Every handshake is within 87 s of a Table 4 row, so the error of a straight-line step is far below a
  kilometre.) Compute the predicted BTO for an aircraft at each point at heights 0 and 10.668 km (35,000 ft), and
  the residual r = measured − predicted, in µs and in standard deviations (29 µs, or 63 µs for 18:25:27 and
  00:19:29).
- **A3. Distance to each ring.** For each in-flight value and each height, the ring is the set of positions whose
  predicted BTO equals the measured one. For bearings 0°, 0.5°, …, 359.5° from K and distances 0, 1, 2, …, 8,000 km
  along each bearing, find the first distance at which the sign of (predicted − measured) differs from its sign at 0
  km (or the difference is exactly zero); that grid distance is the crossing on that bearing. Bearings without a
  crossing are ignored (their number is reported). The ring distance is the smallest crossing over all bearings.
  Also report, for each in-flight value, the average speed needed to cover the ring distance between that handshake
  and 01:15:00, and between it and 01:46:30.
- **A4. Reach test.** To be at an end point E at time T, the aircraft must have been within D = 1,000 km/h × (T − t)
  of E at an earlier handshake t. (1,000 km/h is above a Boeing 777's top cruising speed, to allow for tailwind.)
  For t = 00:11:00 and t = 00:19:29, T = 01:15:00 (the sighting, 06:15 Maldives time) and T = 01:46:30 (about his
  impact time), and E each of K, P1, P2, P3: find the smallest |r| over all positions within D of E, on a grid of
  bearings every 0.5° and distances 0, 5, 10, … km up to the last multiple of 5 below D, plus D itself, at heights 0
  and 10.668 km. Report, for each t and T, the smallest |r| over the four end points, in µs and in standard
  deviations, and where it is reached. (For positions inside a ring, a lower height gives the smaller residual, so
  height 0 is the lenient bound.)

**Verdict for Part A**, from the 00:11:00 handshake and T = 01:46:30. 00:11:00 is the last routine (R1200) message,
with the smaller noise; 00:19:29 is a corrected log-on value. 01:46:30 is the later, more lenient time.

- **incompatible** if the smallest |r| is more than 10 standard deviations (290 µs);
- **compatible** if it is 3 standard deviations (87 µs) or less;
- **strained** in between.

Report the same figures for the other combinations of t and T. This part cannot test an error Adam has not
specified; it measures how large any error would have to be. The frequency measurements (BFO) are not used. For
context: the paper reports that the aircraft's terminal did not respond to the ground station's log-on interrogation
at 01:15–01:16 UTC; that says the terminal was no longer logged on, not where the aircraft was.

### Part B: the seismic signal

**B0. Catalogues.** Report the events each catalogue lists in the regions and time spans given under "Data and
sources". For each event, report its predicted first arrival at DGAR and at KAAM: the earliest P-type arrival in the
IASP91 model (`obspy.taup`, ObsPy 1.4.1, phase list `ttp`, which includes P, Pdiff, PKP and PKIKP) and a waterborne
arrival at great-circle distance / 1.48 km/s; flag any arrival within 5
minutes of 01:46:42 (KAAM) or 01:59:24 (DGAR).

**Signal processing**, identical for every station, channel and day. A "day" is the 4-hour analysis window
00:00:00–04:00:00 UTC (written [00:00, 04:00)) together with the padding around it.

1. Take the channel's samples from 23:35:00 (the day before) to 04:05:00 and merge the file's segments. A gap is a
   run of missing samples between two recorded ones; its length is the number of missing samples divided by fs.
   Gaps of 1.0 s or less are filled by straight-line interpolation between the recorded samples on either side. If
   a gap is longer than 1.0 s, or the data do not reach both ends of the span, the channel is **incomplete** for that
   day and is left out of every statistic that needs it (counts reported). (This step is done once, in
   `analysis/preprocess.py`; the standard tables hold its output.)
2. Convert to floating point, subtract the mean, and multiply by a Tukey (tapered cosine) window with α = 0.02 over
   the whole span (`scipy.signal.windows.tukey(n, alpha=0.02)`).
3. Band-pass with a 4th-order Butterworth filter (second-order sections, `scipy.signal.butter(4, [f1, f2],
   btype="bandpass", fs=fs, output="sos")`), applied forward and backward (`scipy.signal.sosfiltfilt` with its
   default padding). Call the result y.
4. **Short-term energy** E(t): the mean of y² over a centred window of n samples, n = round(5·fs), plus one if n is
   even; at the ends of the span, the window is cut short to the samples that exist.
5. **Background** b: the median of E(t) over the samples in [00:00, 04:00).
6. **SNR(t) = E(t) / b.** A peak is the largest SNR in a window; its time is the time of that sample (the first, if
   tied).

**B1. Diego Garcia** (II.DGAR.10.BH1, 2–5 Hz). For every day, S_D = the largest SNR in [00:00, 04:00), at time t_D.

**B2. Kaadedhdhoo** (GE.KAAM..BHE, 5–8 Hz). For every day, S_K = the largest SNR in [t_D − 792 s, t_D − 680 s],
wherever in that window it falls; its time is t_K. The window is his interval of 690–762 s, widened by 10 s below
and by 30 s above, so that it still covers his Kaadedhdhoo peak if our t_D is up to 30 s later than his. (It may
start before 00:00, which is why the span begins at 23:35.) Also, the **within-day rate** L: divide [00:00, 04:00)
into 128 consecutive windows of 112 s (the last 64 s unused) and report the share whose largest SNR is at least that
day's S_K.

**Check that we are looking at his signal.** On 8 March, report t_D and t_K against his 01:59:24 and 01:46:42. If
t_D is more than 30 s from 01:59:24 (our largest Diego Garcia burst is elsewhere), the 8 March values used in B1–B3
and in the verdicts are instead: S_D = the largest SNR within 15 s of 01:59:24 (closed window), and S_K and L as
defined above but with 01:59:24 in place of t_D; and the report says that his "strongest in its four-hour record"
does not hold for our window and detector. The check is made separately for each detector (main, and each variant below). Other days always use their own t_D.

**Baseline days**: every day from 2014-01-22 to 2014-04-22 except 2014-03-08, with the needed channels complete.

- p_D: baseline days with S_D ≥ S_D(8 March).
- p_K: baseline days with both channels complete and S_K ≥ S_K(8 March).
- **B3.** p_J: baseline days with both channels complete, S_D ≥ S_D(8 March) and S_K ≥ S_K(8 March).

**Detector variants used in the verdicts.** Each gives p_D, p_K, p_J (and S_D, t_D, S_K for every day):

- (a) **Spike-resistant**: E(t) is the median of y² over a centred window of n = round(10·fs) samples, plus one if n
  is even. (No analysis window comes within 10 s of the ends of the span, so the treatment of the ends does not
  matter.)
- (b) **All three components**: for each of the station's three components (DGAR BH1, BH2, BHZ; KAAM BHE, BHN,
  BHZ), compute E_c(t) and b_c as in steps 2–5, with the same band as the main test; then E(t) = Σ_c E_c(t)/b_c and
  SNR(t) = E(t) / (median of E over [00:00, 04:00)). A day needs all three components complete.

**B4. The nearest other recordings.** A waterborne wave from his area should also reach stations he did not use,
unless atolls or banks block it. Two lie on the same side of the Maldives as the claimed area: Kaadedhdhoo itself,
240–260 km away (by the waterborne wave his model implies arrives after the fast one), and Minicoy (IN.MNC), about
620 km to the north. The paths were not checked against bathymetry: the one to Kaadedhdhoo runs west of the atolls
in between; the one to Minicoy runs along the western chain of atolls and may be partly blocked. For each origin (K, P1, P2, P3), each Diego Garcia onset time o ∈ {01:59:08, 01:59:18} and
each waterborne speed v ∈ {1.48, 1.49, 1.50} km/s, the predicted arrival at station s is o − (d_DGAR − d_s)/v, with d
the great-circle distance from the origin. The window for station s runs from 60 s before the earliest of these
predictions to 90 s after the latest (a peak follows its onset). Band 2–8 Hz, covering both of his bands. KAAM uses
all three components as in variant (b); MNC uses HHZ. Statistic: the largest SNR within the window. p_s: baseline
days (channel complete) whose largest SNR within the same clock-time window is at least the 8 March value.

**B5. His timing model** (calculation only; no verdict). For each origin, the interval between a fast wave through
the crust to KAAM (6.0 and 8.0 km/s) and the waterborne wave to DGAR (1.48 and 1.50 km/s) is
d_DGAR/v_water − d_KAAM/v_crust. Report these intervals against his measured 750–762 s, the origin times they imply
from his DGAR onsets, and, for each speed pair, the latitude on K's meridian, searched from 0.6°N to 12.0°N in steps of
0.001°, at which the interval is closest to 756 s.

**Verdicts for Part B.**

- **V1, the Diego Garcia burst:** *unusual* if p_D ≤ 0.02 in the main test and in variants (a) and (b) (with about
  87 baseline days, this means no other day was as loud); *ordinary* if p_D > 0.10 in the main test; otherwise *somewhat
  unusual*.
- **V2, the pairing with Kaadedhdhoo:** *better than chance* if p_K ≤ 0.05 in the main test and in variants (a) and
  (b), and L(8 March) ≤ 0.05 in the main test; otherwise *no better than chance*. Requiring (a) guards against a
  short glitch; requiring (b) against the choice of one component out of three.
- **V3, the nearest other recordings:** *corroborated* if KAAM or MNC has p_s ≤ 0.05; otherwise *not corroborated*. (By
  chance alone, one of two passes about 10% of the time.)
- **Overall:** the seismic record *supports* a source near the Maldives if V1 is not *ordinary*, V2 is *better than
  chance* and V3 is *corroborated*; it gives *no support* if V2 is *no better than chance* and V3 is *not
  corroborated*; otherwise it is *mixed*.

### Reported alongside (no verdict)

- **More variants**, each giving p_D, p_K, p_J: (c) 2–8 Hz at both stations; (d) baseline restricted to the 30
  days on either side of 8 March (2014-02-06 to 2014-04-07); (e) the Diego Garcia maximum searched for only in
  [01:00, 03:00), the span of his download links (b unchanged); (f) a local background: E (main) is taken at the
  sample nearest each whole second, and the SNR at second k is E(k) divided by the median of E over seconds
  k − 900 … k − 61 and k + 61 … k + 900 that lie within 23:38:00–04:02:00, the span less its tapered ends (times
  then have 1-s resolution); (g) baseline
  without earthquake days: leave out baseline days on which an event in the ISC period catalogue of magnitude 4.0
  or more, within 3,000 km of DGAR, has a predicted arrival at DGAR in [00:00, 04:00), either P (distance / 8.0 km/s)
  or waterborne (distance / 1.48 km/s); report how many days remain.
- **Stations across the atoll chain** (Sri Lanka: II.PALK.10, GE.HALK, GE.MALK; BHZ, 2–8 Hz). Their paths cross the
  Maldives and they lie inland, so a waterborne wave is unlikely to reach them intact. Report the statistic and p as
  in B4, with windows from 120 s before the earliest prediction (the last leg is over land, which is faster) to 90 s
  after the latest. GE.HMDM has no data.
- **Crustal arrivals** at MNC, PALK, HALK and MALK (vertical, 5–8 Hz): if a fast wave through the crust reached KAAM
  at his onsets (01:46:30, 01:46:42), it would reach station s at onset + (d_s − d_KAAM)/v, for v = 6.0 and 8.0 km/s
  and each origin. Window: 30 s before the earliest to 60 s after the latest prediction. Report the statistic and p.
- **Controls for the pairing**: (i) the same statistic with Kaadedhdhoo *after* Diego Garcia, the largest SNR in
  [t_D + 680, t_D + 792], with its p for 8 March (days whose window would end after 04:00 are left out); (ii) the Spearman rank correlation between S_D and S_K over the
  baseline days; (iii) the number of baseline days whose t_D falls in each clock hour of [00:00, 04:00).
- **Shape of the 8 March bursts.** For the DGAR (2–5 Hz) and KAAM (5–8 Hz) peaks used in the verdicts: the duration
  of the unbroken stretch around the peak where SNR is at least half the peak; and the largest autocorrelation of E
  (main, taken at whole seconds, mean removed; Σ x_i x_(i+lag) / Σ x_i²) at lags from the first lag at which it falls
  below zero (but at least 5 s) up to 120 s, over the 30 minutes centred on the peak, cut to 23:38:00–04:02:00 (no
  value if it does not fall below zero by 120 s). A high value marks regularly repeated pulses such as air-gun
  surveys. (This replaced the largest value at any lag from 5 s, which a plumbing run showed is high on ordinary
  days because the envelope varies slowly.) The same two numbers for every baseline day's t_D
  (DGAR) give the comparison. A figure shows all three components at both stations around both times.
- **Sensitivity (injection).** For each baseline day with DGAR BH1 complete, add to y (after filtering) a synthetic
  burst and recompute E, b, SNR(t) and S_D. The burst: from numpy's `default_rng` seeded with the day's date as the
  integer YYYYMMDD, first draw its centre time uniformly from [00:30, 03:30], then draw 60 s of standard normal noise;
  filter the noise 2–5 Hz with the same filter, keep its central 20 s, multiply by a 20-s Hann window, and scale it
  so that its mean square over its central 10 s is k times that day's background b before the injection. For k = 4,
  16, 64, 256 (a burst adding roughly k to the SNR), report the share of days on which the burst becomes that day's
  t_D (within 10 s) and the median rank of the new S_D among the real baseline S_D values. This shows how strong a
  burst must be to stand out. (k was rescaled after a plumbing test on three baseline days showed that bursts scaled
  to the median of y² never could.)
- **Real earthquakes.** For each ISC event of magnitude 3.5 or more within 3,000 km of DGAR in the period whose
  waterborne arrival at DGAR (distance / 1.48 km/s) falls in [00:00, 04:00) of a day in the period, report that
  day's largest DGAR SNR within 60 s of the predicted arrival, and the rank of that day's S_D.
- The ten baseline days with the largest S_D and their t_D; the distribution of S_D, S_K and L.

## What would count

| Part B (seismic) → / Part A (timing) ↓ | *supports* | *mixed* | *no support* |
|---|---|---|---|
| *compatible* | For a Maldives end: worth a closer look | Inconclusive | The timing allows it; the seismic record gives no support |
| *strained* | Worth a closer look, with the timing as the obstacle | Inconclusive | Against, weakly |
| *incompatible* | Conflict: the seismic record and the timing disagree; one of them has another explanation | Against | Against |

Part A *incompatible* means a Maldives end needs the satellite timing to be wrong by more than ten times its
measurement noise. Part B *no support* means the seismic pair is the kind of thing these stations record on ordinary
days, or no better than a chance pairing, and the stations that should also have heard it did not. None of these
outcomes could by itself show that MH370 was or was not anywhere.

## Known weaknesses

- Our detector is not his (his is not fully described). It uses his stations, channels, bands, times and
  interval; the variants show how much the choices matter.
- His channels, bands and interval were chosen after he had looked at the data. Requiring variants (a) and (b) to
  agree removes some of that freedom but not all; the nominal p-values are therefore lenient to the claim.
- An unusual burst would not show it was an aircraft: earthquakes, landslides, marine life, ships, air-gun surveys
  and activity on the islands all make sound or shaking. This plan does not judge whether an aircraft striking the
  sea could send a 5–8 Hz wave through the crust strong enough to register 240 km away; it tests only whether the
  recorded peaks stand out.
- Banks and atolls can block waterborne sound, so silence at a station is weak evidence, B4 rests on two
  stations, and no bathymetry was used to judge their paths (the path north to Minicoy may well be blocked). The Diego Garcia hydrophones, which could give a direction, are not public. The direction of ground
  motion at Diego Garcia cannot separate north from south, and the Maldives lie almost due north of it, so it is
  not used.
- IN.MNC is complete on only 37 days, and its missing days may not be random.
- The baseline is about 90 days at the same clock hours (05:00–09:00 in the Maldives), so seasonal and daily changes
  in noise can matter; variants (d) and (f) address this. Earthquakes and air-gun surveys remain in the main
  baseline on purpose: the question is whether 8 March stands out from what these stations ordinarily record.
  Variant (g) removes catalogued earthquakes; the ISC period catalogue stops at 30°S.
- Part A takes the published measurements and satellite positions as given. It cannot test a claim that the raw
  logs are wrong, only how wrong they would need to be.

## Replication

Google's model (`gemini-4-neon`) writes its own program from this protocol and `replication/FORMAT.md` alone, and
the two sets of results are compared. It works from standard tables (`.npy` arrays converted from the miniSEED
files, and `analysis/inmarsat_tables.tsv`). It covers Part A, B1–B5 with variants (a) and (b), and the verdicts. It
does not repeat the download, the conversion, B0, the items reported alongside, or the figures.

## Budget

$10: about $1.50 for the plan review and $1 for the replication with Google's model. The data are free.
