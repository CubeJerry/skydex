# Supporting files: gaia-dr4-unlisted-transients

All data are public. Nothing here was taken from a proprietary source.

## Method in brief

1. `gaiadr4.all_source_astrometry` read over |b| >= 20 deg outside the Magellanic Clouds (26,864 deg2) in 584 HEALPix level-3 tiles by source_id range; server filter: 3-40 matched transits, at most 2 matched half-years, raw G < 20.3, no Solar System match, Gaia's own spike / one-observation / processing flags not set.
2. Catalogue cuts: G < 19.5; one or two adjacent half-years; at least 4 matched transits; at least 2 visibility periods; no long-lived source within 2 arcsec; not in a swarm; no G < 16 source within 5 arcsec; not a published Gaia alert (`gaiadr4.science_alerts`). Result: the 'clean list' (3,866 with alerts, 2,266 without).
3. Transit-level record from `gaiadr4.onboard_detection_af_xp`: transit times predicted from the commanded scan law (the position reaches the AF1 column 0.489 deg ahead of the tabulated field centre), each predicted transit looked up in a 2 s window and a 2.5 arcsec box, from 75 days before to 75 days after the matched half-years.
4. Light-curve tests, context (Pan-STARRS, SkyMapper, Legacy Surveys, NED, SIMBAD, AllWISE) and registry look-ups as described in the entry.

## Files

| File | Content |
|---|---|
| `catalog.csv` | One row per candidate (794): `counted` (yes for the 163 batch members), `why_not_counted` (including the 8 members dropped as doubtful, with the reason), `tier`, Gaia DR4 designation, position (deg, ICRS, from all_source_astrometry), dates of first and last detection and of the bracketing non-detections, brightest on-board G, detections, visits, duration bounds (days), seen in both telescopes, bracketed, context class, host separation (arcsec), host name and redshift, absolute magnitude at the brightest visit, independent detections, per-visit times (days since 2010-01-01) and magnitudes, then one column per registry: `none` = reached, no match within 5 arcsec (30 arcsec for Skydex); `not reached` = the look-up failed or was not made. |
| `clean_list_compact.csv` | The clean list: mean G, Gaia alert name if published, `measured` (light curve rebuilt), `real_transient` (passes the light-curve tests and is not a persistent source or galaxy core), date of first detection. |
| `miss_rate_by_magnitude.csv`, `miss_rate_by_era.csv` | The two by-product tables. |
| `offline_list_completeness.csv` | Share of each independent list (2014-2019, in the search area) found within 5 arcsec in the Open Supernova Catalog snapshot. |
| `known_check_log_first_run.csv` | Look-ups of the first run for the counted members. |
| `known_check_log_recheck.csv` | Re-check of this session, every query. Rows whose source begins with CANARY are test queries for known objects. |
| `known_check_log_recheck_first_attempt_tns.csv` | The one TNS query of a first attempt that was stopped: a test query for a known object that came back empty. |
| `known_check_log_10as_recheck.csv` | A second Transient Name Server search at 10 arcsec (and VSX at 5 arcsec) for 54 catalogue objects, made on 2026-12-11 22:08-23:22 UTC for a separate registry-report package; `target` is the Gaia DR4 source_id. Its result is in the `tns_recheck_10as` column of `catalog.csv`. Rows with status `failed` were repeated. |
| `lead_*.csv` | The lead object: Gaia epoch photometry, on-board record (jd_tcb = days since 2010-01-01 TCB; ndet = 0 means a valid transit with no detection), infrared tables, measured numbers, class comparison. |
| `recompute.py` | Recomputes the quoted counts and tables from the files above. |

The analysis code was written and run with an AI coding assistant under the author's direction.
