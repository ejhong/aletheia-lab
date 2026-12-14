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
