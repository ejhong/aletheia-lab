# Format notes for the replication

These notes describe the input files and the output wanted. They add no analysis choice; every choice is in
`protocol.md`. Paths are relative to the working directory, `questions/mh370-maldives/`. Python 3.12, numpy and
scipy are available. No other packages.

## Input files

**`data/standard/index.tsv`**: tab-separated, UTF-8, header line
`id	date	fs	start_utc	n	complete	max_gap_s	note`. One row per channel and day.

- `id`: the channel, `NET.STA.LOC.CHA`, for example `II.DGAR.10.BH1`, `GE.KAAM..BHE` (empty location code).
- `date`: the analysis day, `YYYY-MM-DD`, from 2014-01-22 to 2014-04-22.
- `fs`: samples per second (empty if there is no data).
- `start_utc`: the UTC time of the first sample, ISO 8601, for example `2014-03-07T23:34:59.994500Z` (it is
  within one sample of 23:35:00 on the day before `date`).
- `n`: the number of samples.
- `complete`: `1` if the channel-day is complete in the sense of protocol step 1, else `0`.
- `max_gap_s`, `note`: for information.

**`data/standard/<id>/<date>.npy`**: for each complete channel-day only, a one-dimensional float32 numpy array of
`n` samples (raw counts), evenly spaced at `fs`, starting at `start_utc` and running to 04:05:00 on `date`. Gaps
of 1 s or less have already been filled as step 1 says, so the array can be used as is from step 2 on.

The channels: `II.DGAR.10.BH1`, `II.DGAR.10.BH2`, `II.DGAR.10.BHZ`, `GE.KAAM..BHE`, `GE.KAAM..BHN`, `GE.KAAM..BHZ`,
`IN.MNC..HHZ`, `II.PALK.10.BHZ`, `GE.HALK..BHZ`, `GE.MALK..BHZ`, `GE.HMDM..BHZ` (never complete).

Station coordinates (degrees, from the stations' metadata):

| Station | Latitude | Longitude |
|---|---|---|
| DGAR | −7.4121 | 72.4525 |
| KAAM | 0.49264 | 72.99486 |
| MNC | 8.281517 | 73.059799 |
| HMDM | 6.77314 | 73.182159 |
| PALK | 7.2728 | 80.7022 |
| HALK | 6.0877 | 80.6806 |
| MALK | 8.39682 | 80.54254 |

**`analysis/inmarsat_tables.tsv`**: tab-separated, UTF-8. Lines starting with `#` are comments. There is no header
line: every other line has these ten fields, in this order:
`kind	time_utc	x	y	z	vx	vy	vz	bto_us	note`; unused cells are empty.

- `terminal` rows: `time_utc` holds the name (`GES_Perth`, `AES_KLIA`); x, y, z are its ECEF position in km.
- `sat_t2` rows: satellite ECEF position (km) at `time_utc` (Ashton et al. Table 2).
- `sat_t4` rows: satellite ECEF position (km) and velocity (km/s) at `time_utc` (Table 4).
- `ground` rows: a BTO measured with the aircraft at the gate (Table 3), in µs.
- `flight` rows: an in-flight BTO (Table 6), in µs. The `note` says `R600` for the two corrected log-on values;
  the others are R1200.

Times are ISO 8601 without a zone and are UTC.

## Output wanted

Write `summary.json` to the directory given as the first command-line argument (`python replicate.py OUTDIR`).
Times of day are numbers: seconds after 00:00:00 UTC of the analysis day (negative before midnight). Round to 4
decimals on output, nothing before. Use `null` where a value does not exist.

```
{
 "partA": {
  "A1": {"n", "mean_us", "sd_us", "min_us", "max_us"},
  "A2": [{"point": "K"|"P1"|"P2"|"P3", "height_km": 0 or 10.668, "time_utc": as in the table, "predicted_us", "residual_us"}, ...],
  "A3": [{"time_utc", "height_km", "min_km"}, ...],
  "A4": [{"from_utc": "2014-03-08T00:11:00" or "2014-03-08T00:19:29", "arrive_utc": "01:15:00" or "01:46:30",
          "min_abs_residual_us", "end_point": "K"|"P1"|"P2"|"P3"}, ...],
  "verdict": "incompatible"|"strained"|"compatible"
 },
 "partB": {
  "days": {"main"|"a"|"b": {"YYYY-MM-DD": {"S_D", "t_D", "S_K", "t_K"}, ...}},   // every day the detector can run
  "L": {"YYYY-MM-DD": L, ...},                                                    // main detector
  "target": {"main"|"a"|"b": {"used_his_marked_times": true|false, "S_D_target", "S_K_target",
                               "p_D", "n_D", "p_K", "n_K", "p_J", "n_J"}},
  "L_target": number,
  "b4": {"KAAM"|"MNC": {"window": [start, end], "target", "p", "n"}},
  "b4_days": {"YYYY-MM-DD": {"KAAM", "MNC"}, ...},
  "b5": [{"origin": "K"|"P1"|"P2"|"P3", "v_water", "v_crust", "interval_s"}, ...],
  "b5_latitudes": [{"v_water", "v_crust", "lat_for_756s"}, ...],
  "verdicts": {"V1", "V2", "V3", "overall"}
 }
}
```

In `days`, `S_K` and `t_K` are `null` on days where the Kaadedhdhoo channel(s) the detector needs are not complete.
`n_*` is the number of baseline days in each p-value. Print nothing but one short line for each part.
