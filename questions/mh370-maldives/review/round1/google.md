<!-- {"vendor": "google", "model": "gemini-4-neon", "utc": "2026-12-14T22:08:33.883734+00:00", "input_tokens": 6128, "output_tokens": 41960, "cost_usd_list_price": 0.6478} -->

Below is a critical pre-registration review organized by your five topics. Each item carries a severity tag: **must fix**, **should fix**, or **minor**.

---

### 1. Flaws That Could Produce False Positives or False Negatives

1. **B4 treats three blocked, inland, spatially correlated Sri Lankan stations as independent open-ocean T-wave receivers — simultaneous false-negative and false-positive trap** *(must fix)*
   - `II.PALK`, `GE.HALK`, and `GE.MALK` are all 70–100+ km inland in Sri Lanka, behind a continental shelf **and** directly behind the shallow Maldives (Chagos–Laccadive) ridge from a source 22–40 km WNW of Kudahuvadhoo (`P1–P3`). Water depths over the ridge (<500 m) block SOFAR-channel (~1,200 m) waves, and T-waves attenuate sharply over 70–100 km of land. Effectively only two of the five stations (`KAAM` and `MNC`, both on the western flank of the ridge) have a realistic physical path for a waterborne arrival. Requiring $\ge 2$ of 5 stations in **V3** therefore requires *both* unblocked stations to pass $p_s \le 0.05$, inflating the false-negative rate.
   - Conversely, the three Sri Lankan stations are only ~60–170 km apart and share local/regional seismicity, storms, and cultural noise. They are **not** independent, so the plan’s binomial claim ("about 2%" false-positive rate for 2 of 5 at 0.05) understates the true false-positive rate of **V3**.
   - Additionally, B4 uses pure waterborne speed (`1.47–1.51 km/s`) all the way to inland Sri Lankan stations. A T-wave converting to a crustal wave at the Sri Lankan continental slope travels the last ~100–130 km at ~3.5–6 km/s rather than 1.49 km/s, arriving **~45–60 s earlier** than `o − (d_DGAR − d_s)/v` — pushing the true arrival to or past the early edge of the `±60 s` window.
   - Finally, B4 inspects only vertical components (`BHZ`/`HHZ`), even though the claimant’s own peaks at DGAR and KAAM are on horizontal components (`BH1`, `BHE`). Converted T-waves at island slopes often have strong horizontal energy.

2. **Lag-window margin (`+10 s`) conflicts with the `±30 s` signal-identification check — concrete false-negative bug** *(must fix)*
   - The signal check accepts `t_D` anywhere within `±30 s` of `01:59:24` without triggering the fallback. However, the B2 search window `[t_D − 772 s, t_D − 680 s]` gives only **10 s** of margin beyond the claimant’s 762 s lag (`01:59:24 − 01:46:42`).
   - Because T-waves are emergent and last 20–60 s, the 5-s energy peak `t_D` can easily land 12–20 s after `01:59:24` (e.g., `01:59:36`, passing the `±30 s` check). Then `t_D − 772 s = 01:46:44`, which **cuts off and misses the claimant’s KAAM peak at `01:46:42` and onset at `01:46:30–01:46:42`** without triggering the fallback.
   - Furthermore, when the fallback *does* trigger, `S_K(8 March)` is taken over a **30-s** window (`01:46:42 ± 15 s`) and compared against baseline `S_K` values taken over a **92-s** window — an apples-to-oranges comparison biased against 8 March.

3. **Unaddressed look-elsewhere / post-hoc selection bias in B1–B2 — major false-positive risk** *(must fix)*
   - The claimant selected one of three components at DGAR (`BH1`), one of three components at KAAM (`BHE`), two *different* frequency bands (`2–5 Hz` vs `5–8 Hz`), and a mixed-phase lag interval whose upper bound (`762 s`) sits right on his observed lag.
   - Testing his hand-picked component/band combination at a nominal `0.05` threshold in **V2** does not account for the hidden trials across components, bands, and lag hypotheses. Moreover, `p_K` and `L(8 March)` are strongly positively correlated (a large `S_K` on 8 March simultaneously lowers both), so requiring `p_K ≤ 0.05` and `L ≤ 0.05` does not yield a `0.0025` false-positive rate; it remains near `~0.03–0.05` for a single trial, and much higher after post-hoc band/component selection.
   - Variants `(b)` (3-component sum) and `(c)` (common `2–8 Hz` band) directly probe this, yet they carry no verdict weight.

4. **5-second mean-square detector (`E(t)`) is vulnerable to short glitches and local spikes** *(should fix)*
   - `GE.KAAM` sits at **Kaadedhdhoo Airport** and `II.DGAR` is on an active military airbase/port. A single 0.1–1 s telemetry glitch or impulsive local transient produces a huge 5-s mean `E(t)`, whereas a true T-wave spreads its energy over 20–60 s.
   - Spikes on baseline days inflate the baseline `S_D` and `S_K` maxima (false negative for a sustained burst on 8 March); a short local spike at KAAM on 8 March can falsely trigger **V2** (false positive). Variant `(a)` (10-s median of `y²`) mitigates this well, but is currently ungraded.

5. **Diurnal morning noise ramp (`00:00–04:00 UTC` = `05:00–09:00` local time) distorts `SNR(t)` and `L`** *(should fix)*
   - `00:00–04:00 UTC` is `05:00–09:00 AM` Maldives time (UTC+5) and `06:00–10:00 AM` Diego Garcia time (UTC+6), spanning pre-dawn quiet into morning airport/base operations.
   - Normalizing by a single 4-hour median `b` systematically depresses `SNR` before sunrise and inflates `SNR` after ~07:00 local time. That biases baseline `t_D` toward the late end of the window (`02:00–04:00 UTC`) and distorts the within-day rate `L` (which treats `00:00–01:00` and `02:00–04:00` as stationary).

6. **Earthquakes and airgun surveys remain in the baseline, and B0/real-earthquake checks miss seismic phases and distant T-waves** *(should fix)*
   - Leaving catalogued Indian Ocean earthquakes in the 90-day baseline makes `p_D ≤ 0.02` require an aircraft impact to outperform nearly every regional earthquake over three months (false negative for **V1**), and earthquakes simultaneously shake multiple stations (correlating baseline `S_D`, `S_K`, and `p_s`).
   - Conversely, B0 (`30°S–30°N, 40–110°E`) misses global $M \ge 5.5$ teleseismic P/PKP waves and $30^\circ\text{S}–45^\circ\text{S}$ Southwest/Southeast Indian Ridge T-waves that propagate cleanly to Diego Garcia on 8 March (false positive risk). And the "Real earthquakes" list only computes waterborne arrivals (`d / 1.48`), ignoring faster seismic P/S arrivals of regional earthquakes.
   - Marine airgun surveys (repeating 2–8 Hz pulses every 10–20 s for hours) are not screened; an active survey either elevates `b` (suppressing `SNR`) or generates hundreds of spurious peaks if it starts/stops mid-window, and can violate day-to-day independence across multi-day surveys or aftershock sequences.

7. **Empirical p-value formula omits the `+1` correction, and `IN.MNC` has only 36 baseline days** *(should fix)*
   - Computing `p = k / N` instead of the standard `(k + 1) / (N + 1)` allows `p = 0` and fails to strictly control Type I error under exchangeability (e.g., for `IN.MNC` with `N = 36` baseline days, `k = 1` passes `1/36 = 0.028 ≤ 0.05`, whereas `(1+1)/(36+1) = 0.054 > 0.05`; for `p_D` with `N = 90`, `k = 1` gives `2/91 = 0.022 > 0.02`).
   - Also, `IN.MNC`’s missing 54 days could be non-random (seasonal/maintenance), reducing power and comparability across stations.

8. **Minor baseline/window-edge issues in `L` and `B4`** *(minor)*
   - When a baseline day’s `t_D` falls in `[00:00:00, 00:12:52)`, `[t_D − 772, t_D − 680]` lies partly or wholly outside `[00:00, 04:00)`, allowing `L = 0`, whereas on 8 March the KAAM window lies inside `[00:00, 04:00)` so `L ≥ 1/156`.
   - In B4, arrival predictions use the claimant’s *onset* `o` (`01:59:08–01:59:18`), while the extracted statistic is the *peak* SNR (which typically lags T-wave onset by 10–30 s). The `±60 s` padding mostly absorbs this at KAAM/MNC, though it is asymmetric.

---

### 2. Decision Rules (Fairness, Calibration, and Part A Satellite Timing)

1. **`V1` (Diego Garcia) and `B3` (`p_J`) are excluded from the Part B Overall verdict** *(must fix)*
   - Overall depends **only** on `V2` and `V3`. Consequently, even if the Diego Garcia peak is completely ordinary noise (`p_D = 0.80`, or fails the "strongest in four hours" claim), **Overall** can still come out *mixed* (if KAAM has a local airport spike) or even *supports* (if two correlated Sri Lankan stations also spike). That does not test the claimant’s core claim that the DGAR burst and KAAM pairing are jointly extraordinary.

2. **Contradiction and gaps in "What would count"** *(should fix)*
   - "For a Maldives end" includes `Part A strained + Part B supports`, while "Inconclusive" includes `Part A strained` (regardless of Part B). Those two rules directly contradict each other.
   - Outcomes like `Part A incompatible + Part B supports` or `Part A compatible + Part B no support` are not cleanly mapped. Define a complete $3 \times 3$ outcome table.

3. **Part A BTO formula is missing the `10^6` conversion factor** *(must fix)*
   - The plan states `BTO = bias + 2 × (|S(t) − X| + |S(t) − G|) / c` with "times in µs, distances in km" and `c = 299,792.458 km/s`. Without multiplying the second term by `10^6` (or expressing `c` in `km/µs`), the equation adds seconds (~0.51 s) to microseconds (`−495,679 µs`).

4. **Part A2 single-point linear extrapolation of satellite position (`S(t4) + V(t4)·(t − t4)`) may introduce tens of µs error** *(should fix)*
   - For Inmarsat-3 F1’s inclined geosynchronous orbit (~1.6° inclination, N–S amplitude ~1,180 km, acceleration $\omega^2 A \approx 6.3 \times 10^{-6}\text{ km/s}^2$), if Table 4 is tabulated hourly (`|t − t4|` up to 1,800 s), neglecting $\tfrac{1}{2}a\,\Delta t^2$ causes up to ~10 km satellite-position error (~15–40 µs BTO error, i.e., ~0.5–1.5 $\sigma$). Using cubic Hermite interpolation between the two bracketing rows of Table 4 eliminates this error completely. (If Table 4 rows are within ~1–2 min of each handshake, linear extrapolation is fine—state the spacing explicitly.)

5. **Part A verdict thresholds (`3σ` / `10σ`), choice of `00:11:00`, and Reach Test fairness** *(should fix)*
   - **Reach speed (`1,000 km/h`) and thresholds (`10σ = 290 µs`)**: Both are generous/fair toward the claimant (a Boeing 777 max cruise is ~905–945 km/h TAS, and `10σ` easily absorbs unmodeled altitude, wind, or few-µs calibration offsets). Using `00:11:00` (routine R1200) rather than `00:19:29` (R600 log-on immediately after SDU reboot, which has well-known offset caveats in the MH370 literature) for the primary verdict is scientifically sensible, **but the plan should state that rationale explicitly** (and explain why `00:19:37` is omitted).
   - **Minor reach-test detail**: Testing reach to `K` rather than `P1–P3` (22–40 km WNW of `K`) is slightly conservative for the `01:46:30` impact claim (`P2`/`P3` are ~14 km closer to the sub-satellite point or ~40 km further west, changing BTO by at most ~0.1–0.2 ms, negligible relative to the multi-thousand-µs gap, though computing A4 for `P2`/`P3` or expanding `D` by 40 km is trivial and removes any quibble).
   - **Altitude ceiling**: `10.668 km` (35,000 ft) is fine because `0 km` maximizes distance to the satellite (giving the *smallest* residual for points inside the ring, so higher altitudes like 43,000 ft only make the fit worse). Still worth noting that `0 km` is the conservative bound here.

6. **Part B V3 threshold is miscalibrated for the actual effective number of stations** *(must fix — linked to #1 above)*
   - If Sri Lankan stations are blocked/correlated, V3 neither tests independent corroboration nor has its stated ~2% false-positive rate.

---

### 3. Ambiguities That Could Cause an Independent Programmer to Diverge

1. **Spherical vs WGS84 ellipsoidal forward geodesic for `P1–P3`, A3, and A4** *(must fix)*
   - The plan says surface distances are spherical (`R = 6,371.0 km`) while satellite ranges use WGS84 ECEF, but does not specify whether destination coordinates `(lat, lon)` at `(distance, bearing)` from `K` are computed via spherical trigonometry (then treated as WGS84 geodetic lat/lon) or via a WGS84 ellipsoidal geodesic (e.g., Karney/Vincenty). At 1,500–4,000 km (A3 and A4), these differ by ~10–20 km (tens of µs in BTO). Also specify WGS84 constants (`a = 6,378.137 km`, `f = 1/298.257223563`).

2. **A4 distance grid endpoint `D`** *(must fix)*
   - "Distances every 5 km from 0 to D": For all four `(t, T)` pairs, `D` is not a multiple of 5 km (e.g., `1,591.67 km` for `00:11:00` to `01:46:30`). Because the minimum `|r|` occurs on the outer boundary `d = D`, stopping at `1,590 km` (`arange`) vs explicitly appending `D` shifts `|r|` by up to ~1.7 km (~5–8 µs). Specify explicitly whether `D` is appended.

3. **A3 crossing definition at 1-km steps** *(should fix)*
   - "Record the first distance at which the predicted BTO crosses the measured value": Specify whether this is the upper grid point `d_k`, lower grid point `d_{k-1}`, midpoint, or linearly interpolated crossing distance, and clarify that bearings with no crossing within `[0, 8000]` km (or below the satellite horizon) are ignored.

4. **A1 interpolation coordinates, `ddof`, and `4,600 µs` pre-applied status** *(should fix)*
   - Specify whether Table 2 linear interpolation is performed in ECEF `(X, Y, Z)` or geodetic `(lat, lon, alt)`.
   - Specify whether the standard deviation of the 17 `bias_i` values uses `ddof=1` (sample) or `ddof=0` (population).
   - Clarify whether `analysis/inmarsat_tables.tsv` already has the `−4,600 µs` correction applied to `18:25:27` and `00:19:29` or whether the code must subtract it.

5. **Signal-processing Step 1: exact definition of "gap ≤ 1.0 s" and span boundaries** *(must fix)*
   - At `fs = 20 Hz`, 20 missing samples equals a 1.05 s gap between adjacent valid samples (`(n_missing + 1)/fs`), whereas `n_missing / fs = 1.00 s`. Different programmers will accept vs reject borderline days. Specify the exact formula in samples (and state that leading/trailing NaNs cannot be interpolated and mark the day incomplete).
   - Clarify how `[00:00, 04:00)` vs closed intervals (`[t_D − 772, t_D − 680]`, `±15 s`, `±60 s`) map onto sample timestamps when miniSEED start times are slightly sub-sample offset from whole seconds.

6. **B2 fallback trigger when `t_D` passes `±30 s` but `t_K` fails `±30 s`** *(must fix)*
   - The plan states both checks ("`t_D` should be within 30 s of `01:59:24` and the time of `S_K` within 30 s of `01:46:42`"), but only specifies a fallback action when `t_D` fails. An independent programmer will not know what to do if `t_D` is within 30 s of `01:59:24` while `S_K` is >30 s from `01:46:42`.

7. **Variant (a) window length parity and Variant (b) channel gains & completeness** *(should fix)*
   - For Variant (a) ("median of `y²` over 10 s"), state whether `n` is forced odd (`round(10·fs) + 1`) as in Step 4.
   - For Variant (b) (3 components summed), specify: (i) whether all 3 components must be complete for a day to be included, and (ii) whether raw counts are summed directly or first divided by each channel’s gain/sensitivity (or each channel’s own background `b`), because unequal component sensitivities in raw counts would silently distort the sum.

8. **Injection test `b` recomputation and B5 latitude search domain** *(minor)*
   - State whether `b` is held fixed or recomputed after injecting the synthetic burst (negligible numerical effect, but avoids replication noise).
   - In B5, specify the latitude search interval (e.g., `0.5°N` to `30°N`, north of KAAM) and root-finding method/tolerance.

---

### 4. Important Missing Checks (In Order of Importance, Feasible With Named Public Data)

1. **Waveform duration, impulsiveness, periodicity, and 3-component polarization check on 8 March** *(must fix)*
   - Using the already-named 3-component waveforms at DGAR and KAAM, measure burst duration (e.g., time above 50% peak SNR), kurtosis/crest factor, and check ±30 min around `01:46` and `01:59` for repeating pulses (airgun surveys, airport/base machinery). Check whether the 8 March bursts appear coherently across all three components (`BH1/BH2/BHZ` at DGAR, `BHE/BHN/BHZ` at KAAM) and compute horizontal particle-motion azimuth on DGAR/KAAM to see if the wave even comes from the claimed direction.

2. **Earthquake-excluded baseline sensitivity run and expanded 8 March earthquake check** *(should fix)*
   - Recompute `p_D`, `p_K`, `p_J`, and `p_s` after excluding baseline days with ISC $M \ge 3.5$ events whose **either** seismic P/S **or** waterborne T-wave arrival falls in `[00:00, 04:00)`. On 8 March, also check global $M \ge 5.0$ events (teleseismic P/PKP) and extend the regional box south to `45°S` for Indian Ridge T-waves.

3. **Diurnal stationarity & local sliding-window background check** *(should fix)*
   - Plot/tabulate the clock-time distribution of baseline `t_D` (and KAAM 4-hour maxima) across `00:00–04:00 UTC` to detect recurring morning activity (e.g., scheduled flights at Kaadedhdhoo Airport). Recompute `S_D`, `S_K`, and `L` using a local sliding median background (e.g., ±15 min excluding ±60 s around `t`) so diurnal noise ramps do not skew `SNR(t)` or `L`.

4. **Crustal P/S arrival check at `IN.MNC` and Sri Lanka (`PALK`, `HALK`, `MALK`)** *(should fix)*
   - The claimant’s model explicitly requires a **crustal wave** strong enough to register at KAAM (243 km). Checking the predicted crustal P/S windows (~75–220 s after implied origin `~01:44–01:46 UTC`) at MNC (~625 km) and Sri Lanka (~1,000 km) directly tests whether a real crustal/seismic source occurred (which inland Sri Lankan stations *can* detect, unlike blocked T-waves).

5. **Control-lag null check and baseline `S_D`–`S_K` correlation** *(should fix)*
   - Evaluate `S_K` at unphysical control lags (e.g., KAAM *after* DGAR `[t_D + 680, t_D + 772]` or shifted ±30 min) on 8 March, and report the rank correlation between `S_D` and `S_K` across baseline days to verify whether common regional events/storms couple the two stations.

6. **Part A: include the `01:15:56 UTC` unanswered interrogation and reachability from earlier arcs** *(minor)*
   - Ashton et al. (2015) documents an unanswered GES log-on interrogation at `01:15:56 UTC`, which directly bears on a claim that the aircraft flew with fuel until `01:43 UTC`. Computing minimum required ground speed to reach `K` from the `22:41:22` arc (as well as `00:11:00` and `00:19:29`) and noting why Burst Frequency Offset (BFO) is excluded completes the Part A context.

---

### 5. Errors in the Plan’s Account of the Claim, Seismology/Hydroacoustics, or Inmarsat

1. **BTO equation unit error** *(must fix — Confidence: 100%)*
   - `BTO = bias + 2 × (|S(t) − X| + |S(t) − G|) / c` mixes µs and s when `c` is in km/s and distances are in km; it is missing a factor of `10^6`.

2. **Hydroacoustic propagation and timing to inland Sri Lankan stations in B4** *(must fix — Confidence: ~95%)*
   - The statement *"If his source were real, each of these should be reached by a sound wave through the water"* and the pure-water travel time `o − (d_DGAR − d_s)/v` are physically wrong for `PALK`, `HALK`, and `MALK`: all three sit 70–100+ km inland behind both the Sri Lankan shelf and the shallow Maldives ridge, causing severe SOFAR blockage/attenuation, a ~45–60 s earlier arrival if coupled at the slope, and strong spatial correlation across the three stations (invalidating the stated 2% independence calculation).

3. **Tropical Indian Ocean waterborne speed range (`1.47–1.51 km/s`) in B5** *(should fix — Confidence: ~90%)*
   - `1.47 km/s` is unrealistically slow for equatorial/tropical Indian Ocean SOFAR propagation (typical minimum sound speed / T-wave group speed between 7°S and 8°N is **~1.485–1.50 km/s**; 1.47 km/s is characteristic of cold Southern Ocean waters). Using `1.47 km/s` in B5 artificially stretches predicted DGAR travel times by ~15 s, making a 762 s lag appear more compatible with Kudahuvadhoo than realistic oceanography permits.

4. **Physical plausibility of a sea-surface crash generating a 5–8 Hz crustal wave at 243 km** *(minor — Confidence: ~90%)*
   - The plan treats the claimant’s "fast sound wave through the crust to KAAM" purely kinematically. In reality, an aircraft impacting the ocean surface over ~2–3 km deep water couples vanishingly little kinetic energy into seafloor crustal P-waves at 5–8 Hz over 243 km (where crustal attenuation is also severe). While testing the claim empirically as stated is right, "Known weaknesses" should note this physical barrier alongside the acoustic caveats.

5. **Single-point linear satellite-position extrapolation in A2** *(should fix — Confidence: ~70%, contingent on Table 4 time spacing)*
   - If Ashton et al. (2015) Table 4 is tabulated at 1-hour intervals, `S(t4) + V(t4)·(t − t4)` incurs up to ~10 km (~15–40 µs) orbital-curvature error; two-point cubic Hermite interpolation eliminates it. (If Table 4 rows are within ~1–2 min of each handshake, the error is negligible.)

---

### Three Changes to Make First

1. **Overhaul Part B’s verdict logic and B4 ("other stations") design:** Require `V1` (`p_D`) or `B3` (`p_J`) in the Overall verdict so an ordinary DGAR wiggle cannot yield *supports*/*mixed*; align the B2 lag margin and fallback window widths so a valid DGAR peak shift cannot silently drop the KAAM burst; and separate unblocked western-flank island stations (`KAAM`, `MNC`, checking horizontal components too) from blocked, inland, correlated Sri Lankan stations (`PALK`, `HALK`, `MALK`, where crustal arrivals and land-path timing shifts belong).
2. **Fix Part A’s formula/interpolation and lock down every replication ambiguity:** Add the `10^6` factor in the BTO equation, use cubic Hermite interpolation for Table 4 satellite positions, and explicitly define the spherical-vs-WGS84 forward geodesic, `D` endpoint inclusion in A4, A3 crossing rule, exact sample-gap cutoff (`≤ 1.0 s`), Variant (b) sensitivity normalization, and the B2 `t_K`-mismatch fallback.
3. **Protect the seismic inference against look-elsewhere, spikes, diurnal ramps, and baseline earthquakes:** Incorporate spike-resistant (`10-s median`) and component/band-agnostic (`3-comp`, `2–8 Hz`) checks into the primary evaluation (or apply explicit look-elsewhere scrutiny), use `(k + 1)/(N + 1)` empirical p-values, and add both an earthquake-excluded baseline run and a local sliding-window / time-of-day stationarity check.
