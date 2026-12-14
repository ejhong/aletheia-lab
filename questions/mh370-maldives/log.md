# Log

Dated entries, newest last: what was tried, what happened, what next.

## 2026-12-14: scoping, issue, data (Claude Opus 5.5)

- Eugene asked how much it would take to check the MH370 claims posted by the X account @Marvdvv (who signs as
  Adam), then said to do it independently, without contacting him, and to put it on the lab site. Issue #157 was
  drafted and made active the same day on his say-so.
- **Departure from AGENTS.md §2:** the work was not started in a fresh session. It continues a session that had
  earlier reviewed other questions and scoped this one. Nothing from that earlier work is used here.
- **Prior, written before any analysis.** A Maldives end is very unlikely. The Inmarsat timing rings for the last
  handshakes lie thousands of kilometres from the Maldives, and the posts name no specific error in them. The
  seismic pairing has free parameters (two bands, two stations, peaks or onsets, a crust/water split) and the
  Kaadedhdhoo peak looks barely above noise in his own plot. The test is still worth running because it is cheap,
  the data are public, and he invites exactly this check.
- Read the posts through the public fxtwitter API (the thread endpoint). Saved the text and images outside the repo.
  His email address appears on one image; it is not copied into the lab.
- Downloaded 91 days of seismic windows for seven stations, and the catalogues (`MANIFEST.md`). GE.HMDM returned
  no data for any day; IN.MNC is patchy; two KAAM files are unreadable. 8 March has data at every station but HMDM.
- Transcribed Ashton et al. (2015) Tables 2, 3, 4 and 6 into `analysis/inmarsat_tables.tsv` and checked every
  number against the paper's text (no mismatches).
- Wrote the protocol, `analysis/preprocess.py`, `analysis/lib.py`, `analysis/seismic.py`, `analysis/inmarsat.py`
  and `analysis/test_code.py` (synthetic inputs only; all checks pass).

### What was seen before the lock

- **His own 8 March plots and numbers** (the claim itself): peaks at 01:46:42 (KAAM) and 01:59:24 (DGAR).
- **Whether data exist** for each station and day, including 8 March. No 8 March waveform was filtered, plotted or
  scored by us.
- **Plumbing run on three baseline days** (2014-01-22, -23, -24, chosen as the first three days of the period),
  in `explore/plumbing/`. Their largest Diego Garcia SNRs were 114.7, 15.3 and 47.9. This showed that the injected
  bursts, as first scaled, could never become a day's maximum; the scale was changed to the day's background before
  the review (`protocol.md`, injection).
- **Geometry from his numbers alone** (no data): the B4 time windows, and the B5 finding that a 756-s interval on
  Kudahuvadhoo's meridian needs a source 41–107 km north of the island, depending on the speeds.
- **Catalogue counts**: ISC lists 676 events of magnitude 3.5 or more in the region and period, 293 within 3,000 km
  of Diego Garcia, 36 of them with a waterborne arrival in 00:00–04:00. No Diego Garcia data were scored for them.
  The three catalogues list no events in the region on 8 March, 00:00–04:00.
- **A hand estimate for Part A.** While checking the timing formula by hand, I estimated the residual for an
  aircraft at Kudahuvadhoo at 00:11 as roughly 12,800 µs (about 440 standard deviations). The Part A thresholds
  were already written. The estimate is so far from them that the lock adds little to Part A; it matters for Part B.

Next: pre-lock review by Google's model, then the lock.

## 2026-12-14: pre-lock review (Claude Opus 5.5; reviewer Google gemini-4-neon)

- Round 1 ($0.65) found real problems: the Sri Lankan stations are inland, behind the Maldives and correlated, so
  they cannot serve as independent waterborne-wave checks; the lag window could miss his Kaadedhdhoo peak; the
  overall verdict ignored the Diego Garcia burst itself; several formulas and choices were ambiguous. The plan and
  code were revised; `review/README.md` lists what was accepted and what was not.
- A check of the paths against the Natural Earth coastline was not possible: the 1:50m file maps almost none of
  the Maldives atolls. The plan therefore says the paths were not checked against bathymetry, and that the path
  north to Minicoy may well be blocked.
- Plumbing run repeated on the same three baseline days with the rewritten code (`explore/plumbing/`): every
  statistic computes. Our hand estimate of where the 756-s interval falls moved to 51–97 km north of Kudahuvadhoo
  with the narrower water speeds (geometry only).
- Round 2 ($0.70, narrow) found three small errors (the P phase list for distant events, the autocorrelation window
  running into the tapered end, "8 March" for catalogues that start on 7 March). Fixed.
- A last plumbing run showed the periodicity statistic as written is high on ordinary days (0.5–0.7). Replaced
  before the lock with the largest autocorrelation after its first fall below zero (0–0.18 on the same days).
- Nothing about 8 March has been computed. Next: commit, lock, run.

## 2026-12-14: lock, run, replication (Claude Opus 5.5; replicator Google gemini-4-neon)

- Locked at 22:26 UTC (commit `42363d7`, protocol SHA-256 `8f2573e7…`), pushed.
- Part A stopped on its first read of the timing table: 24 rows had one empty field too many. Fixed and recorded in
  `amendments.md` before Part A ran; no number changed. Part A: the calibration reproduces Inmarsat's bias to 0.07
  µs; the smallest residual reachable from Kudahuvadhoo or the trial points, 00:11 → 01:46:30, is 9,456 µs (326
  standard deviations). Incompatible. (The pre-lock hand estimate, 12,800 µs at Kudahuvadhoo itself, matched A2:
  12,831 µs.)
- Part B, all 91 days: the Diego Garcia maximum is at 01:59:17 and the Kaadedhdhoo window maximum at 01:46:42, so
  the claimed signal is the one tested. V1 ordinary (64 of 87 days at least as loud), V2 no better than chance, V3
  not corroborated. Overall: no support. Variants (c) to (g) and every reported check point the same way.
- B0: the two wider catalogues were downloaded after the lock as planned; no catalogued event predicts an arrival
  within 5 minutes of either marked time.
- Replication: the request had asked for variants (a) to (e); corrected to (a) and (b), as the plan's Replication
  section says, before sending. Round 1 stopped because our format notes did not say the timing table has no header
  line; notes corrected and the traceback sent with that one sentence. Round 2 agrees on every compared value.
- Found after the result: Minicoy's record is stuck or spiking on 24 of its 37 days (raw swings of 25–33 million
  counts against at most 330,000 on the other 13). Four of the six days that beat 8 March there are broken days with
  values in the billions, so its half of V3 could not have passed; on its 12 sound baseline days 8 March is beaten
  twice (p 0.23). Diego Garcia, Kaadedhdhoo and the Sri Lankan stations show nothing like it. Reported in RESULTS.md
  as exploratory (`explore/minicoy-health/`). No verdict changes.
- A bug in the first draft of the trace figure (the last second of each window took the rest of the day's maximum)
  was found while checking its caption and fixed. Figures only.
- Pronouns: the posts do not state the author's, so the results and the site page refer to "the author" or "the
  posts". The locked protocol says "he"; it cannot be edited.
- No topic page: this is the lab's only question on MH370 and it does not belong to an existing topic.
