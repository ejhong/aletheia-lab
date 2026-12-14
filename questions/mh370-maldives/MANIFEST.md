# Data manifest

Everything here was retrieved on **2026-12-14** by an AI agent (Claude Opus 5.5, Anthropic). Eugene directed the work.
Large files live in `data/`, which git ignores; this table and `analysis/data_files.tsv` let anyone download them
again and check they got the same bytes. `analysis/download.py` does the whole download.

## Seismic waveforms

One miniSEED file per station per day, for every day D from 2014-01-22 to 2014-04-22, covering D−1 23:30:00 to
D 04:10:00 UTC. 637 requests (7 stations × 91 days): 507 returned data, 130 returned "no data" (HTTP 204), none failed. Each file's URL,
size, SHA-256 and retrieval time is a row of `analysis/data_files.tsv`.

| Station (channels) | Service and URL pattern | Licence (as stated) | Files with data |
|---|---|---|---|
| II.DGAR, location 10 (BH1, BH2, BHZ), Diego Garcia | `https://service.earthscope.org/fdsnws/dataselect/1/query?net=II&sta=DGAR&loc=10&cha=BH1,BH2,BHZ&start=…&end=…` | None stated. Network DOI 10.7914/SN/II ("Global Seismograph Network - II"; DataCite lists EarthScope Consortium as creator, 1986). Served openly. | 91 of 91 |
| GE.KAAM (BHE, BHN, BHZ), Kaadedhdhoo, Maldives | `https://geofon.gfz-potsdam.de/fdsnws/dataselect/1/query?net=GE&sta=KAAM&cha=BHE,BHN,BHZ&…` | CC BY 4.0 (GEOFON Seismic Network, GEOFON Data Centre 1993, doi:10.14470/TR560404) | 83 of 91 |
| IN.MNC (HHZ), Minicoy, India | `https://service.earthscope.org/fdsnws/dataselect/1/query?net=IN&sta=MNC&cha=HHZ&…` | None stated ("National Seismic Network of India"; no DOI in the station metadata). Served openly. | 60 of 91 |
| II.PALK, location 10 (BHZ), Pallekele, Sri Lanka | as DGAR, `sta=PALK` | as DGAR | 91 of 91 |
| GE.HALK (BHZ), Sri Lanka | as KAAM, `sta=HALK&cha=BHZ` | as KAAM | 91 of 91 |
| GE.MALK (BHZ), Sri Lanka | as KAAM, `sta=MALK&cha=BHZ` | as KAAM | 91 of 91 |
| GE.HMDM (BHZ), Hanimaadhoo, Maldives | as KAAM, `sta=HMDM&cha=BHZ` | as KAAM | 0 of 91 (no data for 2014) |

`analysis/preprocess.py` turns the files into the standard tables the analysis reads
(`data/standard/<NET.STA.LOC.CHA>/<date>.npy` and `data/standard/index.tsv`). Two KAAM days (2014-03-20 and
2014-04-18) contain a corrupt record that makes the file unreadable; they count as incomplete.

Station coordinates (in `analysis/lib.py`) are from the same services' station metadata
(`fdsnws/station/1/query?…&level=station`).

The Diego Garcia hydrophones of the International Monitoring System (IM.H08) are not public: the EarthScope service
answered "no data" for them.

## Earthquake catalogues

| File (under `data/catalogs/`) | URL | Result | SHA-256 |
|---|---|---|---|
| `isc_period.xml` | `https://www.isc.ac.uk/fdsnws/event/1/query?starttime=2014-01-21T00:00:00&endtime=2014-04-23T00:00:00&minlatitude=-30&maxlatitude=30&minlongitude=40&maxlongitude=110&minmagnitude=3.5` | 676 events (QuakeML) | `5792ae70befe4ee96fa36c36c906e82a67b7492f51e1a8ee7050ec5e8341442e` |
| `isc_target.xml` | ISC, as above, 2014-03-08 00:00–04:00, no magnitude limit | no events (HTTP 204) | — |
| `usgs_target.txt` | `https://earthquake.usgs.gov/fdsnws/event/1/query?format=text&starttime=2014-03-08T00:00:00&endtime=2014-03-08T04:00:00&minlatitude=-30&maxlatitude=30&minlongitude=40&maxlongitude=110` | header only: no events | `6fce51b83f9b0a2caf83c2506ed442bce6e0a48949cd3c9b1dbec45d0b47a9ae` |
| `emsc_target.txt` | `https://www.seismicportal.eu/fdsnws/event/1/query?format=text&start=2014-03-08T00:00:00&end=2014-03-08T04:00:00&minlat=-30&maxlat=30&minlon=40&maxlon=110` | no events (HTTP 204) | — |
| `usgs_global_m5.txt` (after the lock, for B0) | `https://earthquake.usgs.gov/fdsnws/event/1/query?format=text&starttime=2014-03-07T22:00:00&endtime=2014-03-08T04:00:00&minmagnitude=5.0` | 1 event | `dbbd28f0870e23788f1d02f6635b638cfb0a6c1e52c2f118b4c4263978208420` |
| `isc_wide.xml` (after the lock, for B0) | `https://www.isc.ac.uk/fdsnws/event/1/query?starttime=2014-03-07T22:00:00&endtime=2014-03-08T04:00:00&minlatitude=-50&maxlatitude=30&minlongitude=30&maxlongitude=120` | 3 events (QuakeML) | `fd6bc91d9015fa34be4166b066e54c574751cde807d4dc30bdbfb226a207e87e` |

The first four were retrieved on 2026-12-14 before the lock; the last two on 2026-12-14 at 22:27 UTC, after it
(`analysis/b0_catalogs.py`, logged in `analysis/data_files_b0.tsv`). Licences: none stated in the responses.

## Satellite timing

| Name | Source | Retrieved | Licence | SHA-256 of the PDF |
|---|---|---|---|---|
| Ashton, Shuster Bruce, Colledge and Dickinson (2015), "The Search for MH370", *Journal of Navigation* 68(1):1–22, doi:10.1017/S037346331400068X | Cambridge University Press (open access) | 2026-12-14 | CC BY | `2ff0f10c1cf0bad299e5398ad9019a113963f6a5bd86b96bf4d04d330bc08028` |
| Davey, Gordon, Holland, Rutten and Williams (2016), *Bayesian Methods in the Search for MH370*, Springer, doi:10.1007/978-981-10-0379-0 | OAPEN library (open access) | 2026-12-14 | CC BY-NC 4.0 | `37554ca5f0c0ef14fddb825748d9f9dc9059a26563f783a3e4dfafcd0ced91b2` |

The PDFs are kept outside the repository. `analysis/inmarsat_tables.tsv` holds the numbers used, transcribed from
Ashton et al. Tables 2, 3, 4 and 6 and checked number by number against the paper's text. The two measurement
standard deviations (29 and 63 µs) are from Davey et al., Table 10.1.

## Place

Kudahuvadhoo, Dhaalu Atoll, Maldives: 2.6711°N, 72.89345°E, from the coordinates of the English Wikipedia article
"Kudahuvadhoo" (retrieved 2026-12-14).

## The claim

The posts tested are by the X account @Marvdvv, 13–14 December 2026, read through the public fxtwitter API on
2026-12-14. The links are in `protocol.md`.

## Map

| Name | URL | Retrieved | Licence | SHA-256 |
|---|---|---|---|---|
| Natural Earth 1:50m coastline, v5.1.2 (`data/naturalearth/ne_50m_coastline.geojson`) | <https://raw.githubusercontent.com/nvkelso/natural-earth-vector/v5.1.2/geojson/ne_50m_coastline.geojson> | 2026-12-14 | Public domain | `271f1c4c1908312bac6b29d158ea1356544beafc129f260005300913aa5ea283` |

Used only to draw the map on the site page. The same file, with the same hash, is in `questions/population-y`.
