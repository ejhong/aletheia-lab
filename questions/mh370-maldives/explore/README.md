Exploratory work. Nothing here is a finding.

- `plumbing/`: the seismic code run on three baseline days only (2014-01-22, -23 and -24, the first three days of
  the period), to check that every statistic computes. No 8 March data were used. Made with
  `analysis/seismic.py --days 2014-01-22,2014-01-23,2014-01-24 --out explore/plumbing`.
- `minicoy-health/`: written **after** the locked result was seen. `health.py` measures, for every channel and
  day, the share of repeated consecutive samples and the largest raw swing; Minicoy (IN.MNC..HHZ) turns out to be
  stuck or spiking on 24 of its 37 complete days. `minicoy_sound_days.py` repeats the Minicoy comparisons on its
  13 sound days. Reported in `RESULTS.md` under "Found after the result"; it changes no verdict.
