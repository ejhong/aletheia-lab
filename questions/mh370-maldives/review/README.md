# Review before the lock

One outside model, Google `gemini-4-neon`, read `protocol.md` twice on 2026-12-14, before any statistic for
8 March 2014 had been computed and before the satellite-timing calculation had been run.

- `round1/`: a full critique of the first plan (`round1/protocol_as_reviewed.md`). Accepted:
  1. The three Sri Lankan stations lie inland and behind the Maldives, and close to one another, so they are neither
     independent nor likely to receive a waterborne wave. They are now reported without a verdict, with wider
     windows (the last leg is over land) and a separate check for a wave through the crust. The station test (V3)
     now rests on the two nearest recordings, Kaadedhdhoo's own waterborne arrival and Minicoy, and the plan says
     plainly that their paths were not checked against bathymetry.
  2. The lag window had 10 s of margin while the identity check allowed Diego Garcia to be 30 s late, so his
     Kaadedhdhoo peak could fall outside the window. The window is now 680–792 s. The fallback for a missed Diego
     Garcia peak used a 30-s Kaadedhdhoo window against the other days' 92-s one; it now uses the same window.
  3. His channels and bands were picked after looking. The verdicts now require the result to hold in a
     spike-resistant detector (variant a) and with all three components (variant b) as well as in the main test.
  4. The overall verdict ignored whether the Diego Garcia burst was itself unusual. It now requires that it is not
     ordinary.
  5. p-values now count 8 March in the reference set: (k + 1)/(N + 1).
  6. "What would count" contradicted itself for a *strained* timing result; it is now a full table of the nine
     combinations.
  7. Ambiguities for an independent programmer: the units of c in the timing formula, how points at a distance
     and bearing are found, the ellipsoid, the end of the reach grid (D itself is now included), the ring-crossing
     rule, the interpolation of satellite positions, the standard deviation, the gap rule, the case where only the
     Kaadedhdhoo time differs, the three-component sum (now each component divided by its own background), the
     injection's background, and the B5 search range. All specified.
  8. The reach test now starts from all four end points, not only Kudahuvadhoo; the choice of 00:11 for the
     verdict is explained, with the paper's reason for ignoring the 00:19:37 value.
  9. Added, without verdicts: a local-background detector (daily noise changes), a baseline without earthquake days,
     global and wider catalogues for 8 March with predicted arrivals, a control with Kaadedhdhoo after Diego Garcia,
     the correlation between the two stations, the clock hours of the other days' bursts, and the duration and
     regularity of the 8 March bursts (a check for air-gun surveys).
  10. Waterborne speeds are now 1.48–1.50 km/s (the reviewer judged 1.47 too slow for these latitudes; the plan
      does not rely on that judgement, which was not checked against a source).

  Not adopted: the direction of ground motion at Diego Garcia (a 180° ambiguity, and the Maldives lie due north of
  it, on the same axis as sources to the south); cubic interpolation of the satellite (every handshake is within
  87 s of a tabulated position, so a straight-line step is accurate to well under a kilometre); a statement on
  whether an aircraft could shake the crust 240 km away (the plan now says it does not judge this).
- `round2/`: a narrow check of the revised plan for errors of logic and contradictions. It found three, all fixed:
  direct P does not exist beyond about 99°, so B0 now names the full P-type phase list the code already used; the
  30-minute autocorrelation window could run past the end of the span and into its taper, so it and the local
  background of variant (f) are now cut to 23:38:00–04:02:00; and B0 said "8 March" for catalogues that start on
  7 March.

After round 2, a plumbing run on the same three baseline days showed that the periodicity check, as written, is high
on ordinary days (0.5–0.7) because the envelope varies slowly. It was replaced, before the lock, by the largest
autocorrelation after the first fall below zero, which reads 0–0.18 on those days.

`run_review.py` is the script used. Cost at list price: $0.65 (round 1) and $0.70 (round 2).
