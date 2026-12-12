# Supporting files: gaia-dr4-long-dimming-giant

Gaia DR4 5834715721684869120 (RA 241.08788, Dec -59.32328). All data are public.

| File | Content |
|---|---|
| `gaia_epoch_photometry.csv` | Gaia DR4 epoch photometry: `year` (decimal, from the transit time in days since 2010-01-01), `G`, `BP`, `RP` (Vega magnitudes; empty where a band is missing). No per-transit errors were in the table used. |
| `gaia_neighbours.csv` | Gaia G of the sources 4.1 and 5.5 arcsec away, same format. |
| `skymapper_epochs.csv` | SkyMapper DR4 `dr4.photometry` joined to `dr4.images` for object 355726844: filter, MJD, year, PSF magnitude (AB) and error. |
| `other_epochs.csv` | 2MASS PSC 16042110-5919237; the unWISE time-domain catalogue source within 1 arcsec (W1 = 22.5 - 2.5 log10 flux, Vega; formal error only); CatWISE2020 J160421.11-591923.7. |
| `known_check_log.csv` | Known-object look-ups with status. Rows beginning CANARY are test queries for known objects. |
| `recompute.py` | Recomputes the quoted numbers. |

The analysis code was written and run with an AI coding assistant under the author's direction.
