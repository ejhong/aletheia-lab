# Replication

Google's `gemini-4-neon` wrote its own program from `protocol.md` and `FORMAT.md` alone, on 2026-12-14, after the
lock and after our own run. It saw none of our code and none of our numbers. `run_replication.py` sends the request;
`google/` holds the conversation, the call log, both versions of the program and the output.

- **Round 1** ($0.73): the program stopped on its first read of `analysis/inmarsat_tables.tsv`. It expected a header
  line, which the file does not have and our format notes did not rule out. `FORMAT.md` was corrected, and the
  follow-up sent the traceback with one sentence on the cause (the file's ten fields, in order). Nothing about
  results was sent.
- **Round 2** ($0.34): the program changed only its reader (it now names the ten fields). It ran in 2.6 minutes.

**Comparison** (`compare.py`, output in `google/comparison.txt`): Part A, every A1 statistic, all 56 residuals, all
14 ring distances, all four reach results with their end points, and the verdict; Part B, S and time at both
stations for every day in the main detector and variants (a) and (b), L for every day, every target value, p and
day count, both nearby-recording windows, values and p-values, the day values behind them, the 16 B5 intervals,
the four B5 latitudes, and all four verdicts. Tolerances: 0.1 % for SNR values, 0.1 s for times, 0.5–1 µs for
timing residuals, 1 km for ring distances, exact for p-values, counts and verdicts.

**Result: every compared value agrees.** The largest difference anywhere is 0.09 %, in one day's Minicoy value
(a day on which that record is broken; see `RESULTS.md`). The two programs represent missing days differently
(ours lists them as empty, theirs leaves them out); on the days where both have values, the days and values are the
same.
