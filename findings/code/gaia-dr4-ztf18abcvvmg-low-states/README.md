# Supporting files: gaia-dr4-ztf18abcvvmg-low-states

Gaia DR4 4157697328037149440 = ZTF18abcvvmg (RA 273.61762, Dec -9.71100). All data are public.

| File | Content |
|---|---|
| `lightcurve_all.csv` | `survey`, `band`, `year`, `mag`, `err`, `is_limit` (True = not detected), `good` (survey quality flag passed: Pan-STARRS psfQfPerfect > 0.85, ZTF catflags = 0), `normal` (median of the quiet stretches in that band), `below_normal` (= mag - normal). ZTF-alert rows with `is_limit` True are alerts in which the star's whole reference flux is missing from the image; their `mag` of 20.0 is a placeholder, not a measurement. unWISE limits are estimated from the catalogue depth at that epoch. |
| `gaia_epoch_photometry.csv` | Gaia DR4 epoch photometry: `year`, `G`, `BP`, `RP` (Vega). No per-transit errors were in the table used. |
| `measured_numbers.csv` | Numbers from the analysis with notes. Where `recompute.py` prints a slightly different value (it uses only quality-passed points), the entry quotes the recomputed one. |
| `sightline_reddening_neighbours.csv` | Gaia DR4 reddening of stars within 6 arcmin, by distance. |
| `comparison_table.csv` | Literature values for comparison objects; not re-derived here. |
| `known_check_log.csv` | Known-object look-ups with status. Rows beginning CANARY are test queries for known objects. |
| `recompute.py` | Recomputes the quoted numbers. |

Sources: Pan-STARRS1 DR2 detections (MAST), ZTF light curves (IRSA), ZTF alerts (ALeRCE), SkyMapper DR4, UKIDSS GPS and 2MASS (VizieR, CfA mirror), unWISE time-domain catalogue, CatWISE2020, Gaia DR4 (ESA archive).

The analysis code was written and run with an AI coding assistant under the author's direction.
