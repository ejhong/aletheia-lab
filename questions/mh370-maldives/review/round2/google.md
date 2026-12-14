<!-- {"vendor": "google", "model": "gemini-4-neon", "utc": "2026-12-14T22:24:12.271493+00:00", "input_tokens": 8299, "output_tokens": 45249, "cost_usd_list_price": 0.7036} -->

### (a) Errors of sign, algebra or logic

1. **B0 (`obspy.taup` IASP91 `P` arrival for global events):**
   > "For each event, report its predicted first arrival at DGAR and at KAAM: P from the IASP91 model (`obspy.taup`, ObsPy 1.4.1) and a waterborne arrival at great-circle distance / 1.48 km/s; flag any arrival within 5 minutes of 01:46:42 (KAAM) or 01:59:24 (DGAR)."

   **Correction:** In IASP91, direct `P` does not exist beyond the ~99° core shadow zone, so requesting `P` alone returns no arrival for distant events in the whole-Earth USGS M ≥ 5.0 catalogue. Take the earliest arrival from `phase_list=["P", "Pdiff", "PKP", "PKIKP"]` (or ObsPy's `"ttbasic"`) instead of `P` alone.

### (b) Factual statements I am confident are wrong

Nothing found.

### (c) Instructions that contradict each other

1. **30-minute autocorrelation window vs. the preprocessed span (`23:35:00–04:05:00`):**
   > "and the largest autocorrelation of E (main, taken at whole seconds, mean removed; Σ x_i x_(i+lag) / Σ x_i²) at lags of 5 to 120 s over the 30 minutes centred on the peak, as a check for regularly repeated pulses such as air-gun surveys. The same two numbers for every baseline day's t_D (DGAR) give the comparison."

   **Correction:** Since `t_D` can fall anywhere in `[00:00, 04:00)`, a 30-minute window centred on `t_D` extends up to `04:15:00`, past both the `04:05:00` end of the Step 1 span (and its Tukey taper starting at `04:02:18`) and the `04:10:00` download limit. Either restrict the autocorrelation window to the portion inside the untapered span or omit baseline days whose 30-minute window extends past `04:02:18` (or `04:00:00`, as in Controls (i)).

2. **B0 date wording vs. the B0 catalogue hours in "Data and sources":**
   > "Report the events each catalogue lists for 8 March 2014 in the regions and hours given under 'Data and sources'."

   **Correction:** The two B0 catalogues under "Data and sources" run from `22:00 UTC on 7 March to 04:00 UTC on 8 March`, so filtering to "8 March 2014" would drop the 7 March hours downloaded specifically for B0. Change to "Report the events each catalogue lists in the regions and time spans given under 'Data and sources'."
