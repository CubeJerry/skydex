---
id: vultur-tess-candidates
name: 0 of 24 TESS Planet Candidates Stand (Project VULTUR, withdrawn)
short_description: "0 of 24 TESS candidates stand: full funnel, 1,879,371 stars to zero survivors"
claim: "Of 24 transit signals published 2026-12-01 as uncatalogued planet candidates, 0 stand after all vetting through 2026-12-11. Full funnel: 1,879,371 bright stars scanned, 751,095 raw flags, 79 vetted survivors, 24 published, 0 standing. Kill accounting: 3 killed by independent follow-up, 2 blended EBs found in second-event search, 7 IJspeert EB candidates (4 on-target EBs, 3 neighbour blends incl. former flagship TIC 465453262), 11 failed stacked wide-grid centroiding (7 neighbour dips, 4 inconclusive), and the last survivor TIC 447447071 is a grazing eclipsing binary (Gaia DR4 NSS SB1, P = 33.69651 d; dip separation 31.0006 cycles; TRICERATOPS FPP at that alias 0.9999; implied radius above the 8 Rearth ceiling at every alias). Root causes: single-sector 5x5-pixel centroid window hid neighbours 25-80 arcsec away, and catalogue layers applied late (IJspeert, Gaia NSS). This entry is withdrawn as a candidate batch and retained as a measured null result with the full ledger."
claim_type: null-result
status: withdrawn
kind: exoplanet transit candidates
moving: false
discoverer: "Gilang Adam (@bO-05)"
discovered_date: "2026-12-01"
viewer: data-plot
images:
  cutout: null
  cutouts:
    - src: "findings/assets/vultur-tess-candidates/cutout-447447071.webp"
      label: "DSS2 Red - TIC 447447071, last survivor, now identified as a grazing EB (N up, E left)"
  cutout_label: null
  fov_arcsec: 216
  survey: auto
  blink_surveys: []
  scale_label: "216 arcsec field"
  figure: null
  figure_caption: null
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
  - "TIC 89408968"
  - "TIC 142148228"
  - "TIC 208411530"
  - "TIC 230981701"
  - "TIC 235013992"
  - "TIC 259117607"
  - "TIC 262708210"
  - "TIC 282090844"
  - "TIC 291436895"
  - "TIC 297958526"
  - "TIC 307717272"
  - "TIC 314001570"
  - "TIC 327669298"
  - "TIC 329538966"
  - "TIC 341731802"
  - "TIC 359278618"
  - "TIC 363933313"
  - "TIC 438342844"
  - "TIC 438467637"
  - "TIC 447447071"
  - "TIC 451027736"
  - "TIC 456609929"
  - "TIC 462454008"
  - "TIC 465453262"
summary_rows:
  - label: sample scanned
    value: "1,879,371 bright TESS stars (Tmag <= 13.0), scan complete 2026-12-10 (200 of 200 shards, 751,095 raw flags)"
  - label: vetting survivors
    value: "79 survivors carried through every layer (40 periodic + 39 single-transit); 76 had no archive/TOI entry on 2026-12-01; original centroid-clean verdicts later voided, see Corrections"
  - label: this batch
    value: "24 published; 0 stand after stacked centroid recheck and TIC 447447071 deep vetting, both 2026-12-11 (see Corrections)"
  - label: last survivor, killed
    value: "TIC 447447071: two dips 1044.612 d apart = 31.0006 cycles of its Gaia DR4 NSS SB1 period 33.69651 d; grazing EB, m2 ~0.48 Msun, FPP 0.9999 at n=31"
  - label: status
    value: "withdrawn - 0 standing candidates; retained as a measured null result with full 79-survivor ledger"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Days from transit centre"
    y_label: "Relative flux (ppm)"
    series:
      - label: "TIC 447447071 grazing EB eclipse 1 - sector 66, BTJD 3115.858 (QLP SAP, 0.02 d bins)"
        points: [[-0.34, -965.5, 231.2], [-0.32, -1025.3, 347.9], [-0.3, -568.9, 311.0], [-0.28, -293.6, 333.6], [-0.26, -721.9, 354.2], [-0.24, -971.5, 245.2], [-0.22, -104.6, 381.2], [-0.2, -566.3, 461.4], [-0.18, -305.1, 178.3], [-0.16, 24.9, 116.8], [-0.14, -1088.3, 220.7], [-0.12, -1110.6, 227.7], [-0.1, -1330.5, 304.6], [-0.08, -1728.6, 291.3], [-0.06, -3538.5, 324.0], [-0.04, -5650.5, 183.6], [-0.02, -7522.6, 186.5], [0.0, -7911.1, 145.9], [0.02, -6850.7, 163.5], [0.04, -6283.5, 300.4], [0.06, -2746.3, 646.3], [0.08, -1665.0, 330.6], [0.1, -700.7, 473.8], [0.12, -228.2, 192.1], [0.14, 453.6, 154.3], [0.16, 208.4, 310.6], [0.18, 705.1, 338.4], [0.2, 1416.3, 240.1], [0.22, 289.0, 201.5], [0.24, 789.2, 365.4], [0.26, 689.1, 229.4], [0.28, 573.2, 247.5], [0.3, 1148.7, 186.7], [0.32, -135.6, 544.5], [0.34, 181.7, 382.0]]
      - label: "TIC 447447071 grazing EB eclipse 2 - sector 103, BTJD 4160.474 (QLP SAP, 0.02 d bins)"
        points: [[-0.34, -254.8, 166.7], [-0.32, 25.6, 177.5], [-0.3, 538.6, 171.5], [-0.28, 594.9, 206.9], [-0.26, -15.1, 161.7], [-0.24, -151.5, 197.6], [-0.22, -573.6, 219.0], [-0.2, -370.3, 178.7], [-0.18, -618.0, 224.1], [-0.16, -671.1, 167.9], [-0.14, -236.6, 305.4], [-0.12, -1045.8, 141.9], [-0.1, -1068.2, 216.5], [-0.08, -1148.1, 228.2], [-0.06, -2757.6, 172.0], [-0.04, -4430.2, 281.5], [-0.02, -5574.7, 373.1], [0.0, -5687.0, 119.5], [0.02, -5670.0, 176.8], [0.04, -4928.2, 276.2], [0.06, -2478.6, 399.2], [0.08, -227.8, 290.1], [0.1, 501.5, 233.4], [0.12, 309.1, 340.0], [0.14, 740.3, 135.2], [0.16, 125.3, 151.3], [0.18, 466.6, 219.4], [0.2, 637.2, 360.5], [0.22, 303.3, 80.3], [0.24, 634.6, 157.1], [0.26, -19.2, 110.2], [0.28, 652.8, 210.4], [0.3, 190.2, 194.0], [0.32, -54.0, 46.3], [0.34, -293.6, 199.7]]
reproduce:
  command: null
  files:
    - path: findings/code/vultur-tess-candidates/catalog.csv
      label: "Full 79-survivor ledger: measurements plus every catalogue-layer, TCE, ephemeris and Gaia DR4 flag (<= 500 KB)"
    - path: findings/code/vultur-tess-candidates/fpp_table.csv
      label: "TRICERATOPS FPP/NFPP for 12 core targets x 3 period aliases, 3 seeds each"
    - path: findings/code/vultur-tess-candidates/stacked_table_planet19.csv
      label: "Stacked wide-grid centroid recheck, 19 targets (12 standing + 7 IJspeert-flagged): verdict, offset, sigma, neighbour candidate"
  repo: "https://github.com/bO-05/project-vultur-remeasurement/commit/ffd0b9bc06e8d86eeb9c296f6af76fb7ffbe2ade"
  data_inputs: "NASA TESS SPOC and QLP light curves and target pixel files via MAST; bright-star sample from TIC v8.2 (Tmag <= 13.0)"
credit:
  observed_by: "NASA TESS (public archive)"
  measured_by: "Gilang Adam"
  found_by: "Gilang Adam (Project VULTUR)"
data:
  survey: "NASA TESS"
  release: "SPOC + QLP FFI light curves, sectors 1-96 and later"
  usage_rules: "Public archive data (MAST); no proprietary restrictions"
known_check:
  date: "2026-12-11"
  sources:
    - "NASA Exoplanet Archive / TOI list (fresh TAP pull, 2026-12-01)"
    - "ExoFOP TOI + CTOI tables (fresh pull, 2026-12-07)"
    - "SPOC TCE bulk DV statistics, all single-sector and multi-sector runs (2026-12-07)"
    - "Ephemeris matching vs the full multi-sector SPOC TCE corpus (2026-12-07)"
    - "VSX (2026-12-07)"
    - "Kostov et al. 2025 vetted EB catalogue and ~900k unvetted FFI eclipse-like list (2026-12-07)"
    - "ASAS-SN (2026-12-07)"
    - "Gaia DR4: NSS two-body orbits, variability classification, GSP-Phot host parameters (2026-12-04)"
    - "SIMBAD via the Harvard mirror TAP (2026-12-08)"
    - "IJspeert et al. 2024 EB-candidate catalog, J/A+A/691/A242/obaf-eb1 (follow-up by Sneiderman 2026-12-09, verified by us 2026-12-11)"
    - "Chakraborty, Wheeler & Kipping 2020, J/MNRAS/499/4011 (2026-12-11)"
  result: "None of the 24 appears in the NASA Exoplanet Archive or the TOI/CTOI lists, and none carries an EB/SB/variable identity in VSX, SIMBAD, ASAS-SN, the Kostov lists, or Gaia DR4. The IJspeert et al. EB-candidate catalog (a layer we had not applied) does list 8 of the 24, and independent follow-up killed 3 members outright; see Corrections 2026-12-11. Per-object exceptions are disclosed in Measured: 8 of the 24 have a SPOC TCE entry, 1 is an ephemeris-match suspect, and 3 have Gaia DR4 RUWE > 1.4. Stacked centroid recheck plus TIC 447447071 deep vetting, both 2026-12-11 (see Corrections), withdraw all 24; the host of the last survivor is a Gaia DR4 NSS spectroscopic binary (P = 33.69651 d) absent from every EB catalogue above."
reported_to: "not yet"
---

## Evidence
Project VULTUR scanned 1,879,371 bright TESS stars (Tmag <= 13.0, TIC v8.2) for transit-like dips; the scan completed on 2026-12-10 (200 of 200 shards, 751,095 raw flags); flags from the final 3 shards were vetted through the same funnel on 2026-12-11 and added zero survivors. Detections passed a fixed vetting funnel whose rules were written before the runs: depth/duration/SNR cuts, odd-vs-even transit comparison, secondary-eclipse and epoch-clustering screens (which removed large spacecraft-systematic clusters), and difference-image centroid vetting (the signal must sit on the target star, not a neighbour). 79 signals survived the original centroid screen: 40 periodic and 39 single-transit detections. That screen used a single-sector 5x5-pixel difference-image window; the stacked wide-grid recheck on 2026-12-11 (Corrections) showed it hid neighbours 25-80 arcsec away, and its CLEAN verdicts are void. A fresh NASA Exoplanet Archive cross-match on 2026-12-01 showed 76 of the 79 had no archive or TOI entry; the other 3 are known planets/candidates and are kept in the ledger.

Blind known-object recovery: the sample was never catalogue-filtered, and the pipeline re-detected 12 of 12 confirmed planets present in it, with periods matching the archive to <= 0.12% - an inadvertent end-to-end recovery test. SIMBAD independently lists planets for the three catalogued singles in the wider survivor set (TOI-4406 b, TOI-3362 b, TOI-1985.01).

Every survivor was then cross-matched against nine further layers (ExoFOP CTOI, VSX, Kostov vetted + unvetted lists, ASAS-SN, SIMBAD, Gaia DR4 NSS/variability, SPOC TCE, and ephemeris matching against 20,207 TCEs). 55 of the 79 were flagged by at least one layer - including five earlier finalists killed by TRICERATOPS false-positive probabilities of 1.0000 - and every flag, kill, and refutation is kept in the attached ledger (catalog.csv) rather than dropped. The 24 in this batch are the survivors no catalogue layer flagged through 2026-12-08. On 2026-12-09 Rob Sneiderman published an independent follow-up (skydex.org/vultur-eclipse-periods) applying a layer we had missed - the IJspeert et al. 2024 eclipsing-binary candidate catalog - plus multi-sector eclipse timing and difference-image source checks. We verified every claim ourselves on 2026-12-11 (IJspeert cross-match on two VizieR mirrors, QLP epoch checks, TESSCut centroids, catalogue rows) and all of it holds; the Corrections section records what it does to this batch.

## Measured
Depths, durations and SNR are pipeline measurements on SPOC/QLP light curves; periods are measured for the 6 periodic signals, and single-transit rows give the event epoch (BTJD) instead. SPOC TCE, ephemeris and Gaia DR4 RUWE columns are disclosed per object - they are part of the measurement record, not hidden.

| TIC | Kind | Period / epoch | Depth (ppm) | Duration (h) | SNR | Sector(s) | Tmag | SPOC TCE | Ephemeris | Gaia DR4 RUWE |
|---|---|---|---|---|---|---|---|---|---|---|
| TIC 89408968 | single | single event at BTJD 2259.582 | 417.0 | 6.0 | 48.9 | 35 | 6.54 | yes | CLEAN |  |
| TIC 142148228 | periodic | P = 0.78058 d, 36.0 transits | 3348.0 | 0.96 | 74.6 | 1 | 8.4 | yes | CLEAN |  |
| TIC 208411530 | single | single event at BTJD 2368.1889 | 20593.0 | 6.0 | 32.3 | 39 | 10.5 | no | CLEAN | 1.04 |
| TIC 230981701 | single | single event at BTJD 2105.3093 | 1789.0 | 2.5 | 15.3 | 29 | 10.33 | no | CLEAN | 0.97 |
| TIC 235013992 | single | single event at BTJD 1339.6853 | 3604.0 | 1.5 | 15.8 | 1 | 9.96 | no | CLEAN | 3.98 |
| TIC 259117607 | single | single event at BTJD 2343.667 | 828.0 | 6.0 | 22.2 | 38 | 9.74 | yes | CLEAN | 0.99 |
| TIC 262708210 | single | single event at BTJD 1475.6556 | 2733.0 | 6.0 | 49.2 | 6 | 9.72 | no | CLEAN | 1.07 |
| TIC 282090844 | single | single event at BTJD 1478.114 | 11528.0 | 1.5 | 21.4 | 6 | 10.88 | no | CLEAN |  |
| TIC 291436895 | single | single event at BTJD 4087.076 | 1034.0 | 4.0 | 16.7 | 100 | 9.89 | no | CLEAN | 1.0 |
| TIC 297958526 | single | single event at BTJD 2369.2719 | 3886.0 | 1.5 | 15.9 | 39 | 10.12 | no | CLEAN |  |
| TIC 307717272 | single | single event at BTJD 2194.578 | 1315.0 | 6.0 | 16.6 | 32 | 10.85 | yes | CLEAN |  |
| TIC 314001570 | single | single event at BTJD 2327.6248 | 1940.0 | 4.0 | 15.8 | 37 | 10.7 | no | CLEAN | 0.98 |
| TIC 327669298 | single | single event at BTJD 3162.168 | 475.0 | 6.0 | 15.3 | 68 | 9.09 | no | CLEAN | 1.03 |
| TIC 329538966 | single | single event at BTJD 2350.8259 | 1221.0 | 4.0 | 62.2 | 38 | 8.04 | yes | CLEAN |  |
| TIC 341731802 | single | single event at BTJD 1504.8038 | 2418.0 | 4.0 | 24.0 | 7 | 8.25 | no | CLEAN |  |
| TIC 359278618 | single | single event at BTJD 1562.6574 | 432.0 | 6.0 | 17.3 | 9 | 3.95 | no | CLEAN | 0.97 |
| TIC 363933313 | periodic | P = 4.6866 d, 5.0 transits | 4337.0 | 2.21 | 25.2 | 12 | 10.43 | yes | CLEAN | 3.02 |
| TIC 438342844 | single | single event at BTJD 2337.1463 | 1592.0 | 4.0 | 23.0 | 38 | 10.58 | no | CLEAN | 1.01 |
| TIC 438467637 | periodic | P = 1.16132 d, 21.0 transits | 8764.0 | 2.16 | 85.5 | 9 | 9.98 | no | SUSPECT |  |
| TIC 447447071 | single | single event at BTJD 3115.8576 | 3281.0 | 2.5 | 32.9 | 66 | 9.81 | no | CLEAN |  |
| TIC 451027736 | periodic | P = 5.55297 d, 4.0 transits | 1157.0 | 2.21 | 24.6 | 37 | 9.29 | yes | CLEAN |  |
| TIC 456609929 | periodic | P = 2.28372 d, 12.0 transits | 8029.0 | 3.17 | 62.0 | 13 | 8.72 | yes | CLEAN | 8.18 |
| TIC 462454008 | single | single event at BTJD 1566.8885 | 4259.0 | 2.5 | 15.4 | 9 | 10.87 | no | CLEAN | 0.96 |
| TIC 465453262 | periodic | P = 1.32069 d, 20.0 transits | 9208.0 | 3.17 | 43.2 | 10 | 9.52 | no | CLEAN |  |

Withdrawn flagship note: TIC 465453262 folds to about 15,000 ppm in public QLP light curves, but stacked centroiding puts that dip 1.30 px (17.2 sigma) off target, toward neighbour candidate TIC 465453182 at 51 arcsec; it is a neighbour eclipsing binary, not a candidate on TIC 465453262. The data plot shows TIC 447447071, the last survivor, at both eclipse epochs; deep vetting (Corrections, final entry) identifies it as a grazing eclipsing binary.

Disclosed exceptions inside this batch: TIC 438467637 is an ephemeris-match SUSPECT (odd transits ~2.9x deeper than even, consistent with an eclipsing binary at twice the measured period). TIC 235013992 (RUWE 3.98), TIC 363933313 (RUWE 3.02) and TIC 456609929 (RUWE 8.18) have Gaia DR4 RUWE > 1.4.

Stacked wide-grid centroid recheck, 2026-12-11 (19 targets: 12 then-standing + 7 IJspeert-flagged; up to 6 TESSCut sectors, 11x11 cutouts, sky grid +-42 arcsec, bootstrap errors; full table attached as stacked_table_planet19.csv). Standing 12: 1 CLEAN (TIC 447447071, 0.03 px, 0.3 sigma, both epochs), 7 OFFSET neighbour dips (TIC 89408968 1.32 px, 208411530 1.60 px, 235013992 1.06 px, 291436895 0.76 px, 327669298 0.95 px, 341731802 0.84 px, 359278618 1.94 px), 4 INCONCLUSIVE with large offsets (230981701 0.83 px, 262708210 1.28 px with no difference signal in the aperture, 282090844 0.63 px, 314001570 1.34 px). None of those 11 can be claimed on-target. IJspeert-flagged 7: 4 CLEAN on-target EBs (142148228, 307717272, 438467637, 456609929), 3 OFFSET (259117607, 451027736, 465453262). Singles have one event sector, so this is wide-grid single-sector difference imaging rather than multi-sector stacking; that is exactly the fix for the 5x5-window truncation, and offset magnitudes (0.76-1.94 px) are the robust part. Net at that stage: 1 of 24 stood; the final correction below removes it.

## Inferred
Implied companion radii rest on Gaia DR4 GSP-Phot host radii and the measured depths, assuming a dark companion crossing the target star: the batch spans roughly Neptune-scale to above-Jupiter-scale implied radii, and the largest (e.g. the 20,593 ppm single event on TIC 208411530) are more plausibly stellar than planetary. No radius is claimed per object here because recovered depths in our control tests ran below catalogue depths, so implied radii are approximate. For the 18 single-transit signals any period - and therefore any radius-via-duration or occurrence statement - is alias-conditional; no period is inferred for them.

## Confidence
TRICERATOPS false-positive probabilities were computed for the 12 core targets on 2026-12-11 (alias-conditional: assumed periods 10/100/500 d, 3 seeds each, no imaging contrast curve; full table attached as fpp_table.csv). None is validated and none crosses FPP < 0.015 at any alias. Five are FPP = 1.000 at every alias (TIC 208411530, 327669298, 359278618, 438342844 - already killed - and effectively 235013992 and 447447071 at 0.91-1.00). The lowest FPP in the core is TIC 341731802 at 0.18-0.35 across aliases, still 12x above the validation bar; TIC 282090844 (0.30-0.47), TIC 314001570 (0.30-0.69), TIC 262708210 (0.22-1.00) and TIC 230981701 (0.38-1.00) follow. Most hosts are giants, so implied radii from ledger depths are stellar for most members, which alone bars validated language. These remain candidates in the catalogue-absence sense; the FPP results say most are probably false positives, consistent with the five earlier finalists killed at FPP 1.0000. The follow-up base rate is now measured on this batch itself: independent follow-up killed or flagged 10 of 24, and our own stacked centroid recheck then removed 11 of the remaining 12. That prior was borne out the same day: per-alias TRICERATOPS for TIC 447447071 (n = 1-20 plus the physical n = 31, 3 seeds, depth 7,045 ppm) gives no alias with mean FPP < 0.015 and FPP 0.9999 at n = 31, with EB-family scenarios dominant and NFPP ~0 throughout - nearby stars were never the false-positive channel; on-target and unresolved-companion EBs were, and centroid localisation does not remove those. Injection-recovery (3,000 injections) puts grid-averaged end-to-end periodic completeness at about 3%, with centroid localisation the binding constraint; see the evidence repo validation section.

## Left out
55 of the 79 survivors were flagged by at least one layer and are excluded from this batch but retained, with their flags and kill reasons, in the attached ledger (catalog.csv). Flags from the final 3 scan shards (10,912 flags) were vetted through the identical funnel on 2026-12-11: zero new survivors, so the batch membership is final for this scan. QLP-only failed TCEs are not available in bulk (they live only in the TESS Exoplanet Vetter interface), so the TCE layer covers SPOC runs only. Raw flags from the scan (751,095) were reduced by the vetting funnel; intermediate rejection lists are in the public evidence repo, not attached here.

## Open questions
None for this batch: no member stands. The 4 inconclusive singles (230981701, 262708210, 282090844, 314001570) are not claimed on-target and would need deeper difference imaging plus a second event to re-enter consideration; nothing in hand supports that spend. What the null bounds: in a complete scan of 1,879,371 bright stars (Tmag <= 13.0) with this pipeline's depth/duration/SNR cuts, zero uncatalogued planet candidates survived full vetting, while 12 of 12 known confirmed planets in the sample were re-detected. It does not bound planet occurrence. Injection-recovery (3,000 injections, 2026-12-11; evidence repo docs/VALIDATION.md section 5) measures end-to-end completeness at about 3% grid-averaged for periodic signals, sensitive mainly to Rp above ~8 Rearth at P under ~6 d; small and long-period planets were largely invisible to this pipeline, so their absence here carries no occurrence information. What it does bound is the false-positive composition of catalogue-absence candidate lists at this brightness: of 24 such candidates, 10 were neighbour blends or off-target dips, 9 were on-target or blended eclipsing binaries, 4 could not be localised, and 1 was a grazing EB hiding in a spectroscopic-binary solution. Catalogue absence plus a truncated centroid window is not evidence for a planet.

Pipeline layers now permanent in VULTUR, each added because this batch failed without it: stacked wide-grid (11x11, +-42 arcsec) difference-image centroiding as the only localisation standard; IJspeert et al. 2024 and Chakraborty et al. 2020 EB-candidate catalogues; Gaia DR4 NSS orbital/SB1 solutions checked against every candidate's epoch separation (including aliases beyond n = 20) and null RUWE never read as clean; SPOC TCE and ephemeris matching; VSX/SIMBAD/ASAS-SN/Kostov/ExoFOP CTOI; second-event search with cadence-shuffle controls; per-alias TRICERATOPS with multi-seed reporting; implied-radius ceiling (above 8 Rearth never validated) applied before any candidate language.
## Reproduce
Public evidence repo (scan log, vetting tables, catalogue cross-matches, pipeline-gap register): https://github.com/bO-05/project-vultur-remeasurement - pinned commit in the reproduce block above. The attached catalog.csv is the complete 79-survivor ledger with per-object measurements and every flag applied through 2026-12-11. Parent sample: TIC v8.2, Tmag <= 13.0, 1,879,371 stars in 200 contiguous shards; light curves are public at MAST.

## Corrections
2026-12-10 - Visual upgrade only: added DSS2 Red cutouts for three cleanest-core members and replaced the sky-map with the flagship periodic's phase-folded QLP light curve (TIC 465453262, sectors 37+38) as the data plot; added the QLP depth cross-check note in Measured. No measurements, membership, or claims changed.
2026-12-11 - Independent follow-up absorbed. Rob Sneiderman (skydex.org/vultur-eclipse-periods) applied the IJspeert et al. 2024 EB-candidate catalog (J/A+A/691/A242/obaf-eb1), a layer this entry had not used, and ran multi-sector timing and source checks. We verified all claims on 2026-12-11 and they hold. Effects on this batch, marked in the ledger (catalog.csv, disposition_2026_12_11): (1) KILLED as planet candidates - TIC 297958526 is an eclipsing binary with a 23.112 d recurrence (7 eclipses, sectors 39-102); TIC 462454008 is an off-target blend, the dip belongs to neighbour TIC 462454007 at 12.1977 d; TIC 363933313 is an eclipsing binary (Chakraborty et al. 2020 class eb; Gaia DR4 spectroscopic orbit on the brighter component matches the TESS period). (2) FLAGGED with prior EB-candidate classifications in IJspeert et al. - TIC 142148228, 438467637 and 456609929 (both at twice our period), 451027736, 465453262, 259117607, 307717272; a candidate-list match is a prior classification, not a confirmation, but these 7 are downgraded pending false-positive probabilities. (3) TIC 314001570 stands, with a contamination note: known EB neighbour TIC 314001495 leaks 96-326 ppm into its aperture, and the original 1,940 ppm event does not repeat at that period. Net: 14 of the 24 remain unflagged by every layer now applied, and the cleanest core is 11 after the second-event kills below. The IJspeert layer is now permanent in the VULTUR pipeline. Credit for the follow-up measurements: Rob Sneiderman.
2026-12-11 - Second-event search and final-wave vetting. (1) Final 3 shards: 10,912 flags through the identical funnel added zero survivors (519 shortlisted; singles all died on epoch-cluster systematics; 8 centroid-core periodics all inconclusive). Scan membership is final. (2) All 14 standing singles searched for repeats across every QLP/SPOC sector with cadence-shuffle controls, independent fixed-window re-measurement, and TESSCut centroid comparison. TIC 447447071 gained an on-target second transit at BTJD 4160.474 (5,373 +/- 204 ppm; original epoch 6,743-7,089 ppm by the same estimator; centroids 3.4 and 4.7 arcsec, same vector; separation 1,044.616 d, period aliases 1044.616/k d unconstrained) and is now a two-transit candidate. TIC 438342844 (blended periodic EB, P = 28.8139 d, source 36.5 arcsec off-target) and TIC 329538966 (blended eccentric EB, P ~ 12.71 d, centroids ~30 arcsec off) are KILLED. TIC 89408968 and TIC 230981701 have possible but inconclusive repeats. The other nine have quantified no-repeat coverage in the ledger, strongest TIC 262708210 (13 sectors, 2,387 d). Net: 12 of the 24 stand, cleanest core 11.

- 2026-12-11 - Internal-consistency pass after self-audit: stale cleanest-core list in Measured (still named killed TIC 438342844) corrected to the 11-object core; FPP sentence updated from 24 to the 12 standing. No measurements changed.

- 2026-12-11 - TRICERATOPS FPP/NFPP for the 12 core targets (alias-conditional 10/100/500 d,
  3 seeds, fpp_table.csv attached). None validated, none below FPP 0.015 at any alias; five at
  FPP 1.000 everywhere; best TIC 341731802 at 0.18-0.35. Seed scatter is large for TIC 291436895,
  447447071, 230981701 and 235013992 - quote min-max from the table, not means. No contrast curve,
  so NFPP carries no imaging constraint. TIC 230981701 field-star geometry came from sector 68
  (sector 29 TessCut empty); its NFPP = 0 carries that substitution.

- 2026-12-11 - MAJOR CORRECTION, stacked centroid recheck: standing count 12 -> 1.
  Re-running difference-image centroiding with wide-grid (11x11 TESSCut, +-42 arcsec sky
  grid, up to 6 sectors stacked, bootstrap errors) on the 12 standing and 7 IJspeert-flagged
  members: only TIC 447447071 is on-target (0.03 px, 0.3 sigma, both transit epochs).
  7 standing singles are neighbour dips (offsets 0.76-1.94 px), 4 are inconclusive with
  large offsets (0.63-1.34 px); former flagship TIC 465453262 is OFFSET 1.30 px at
  17.2 sigma toward TIC 465453182. The 4 IJspeert-flagged members that are on-target
  (142148228, 307717272, 438467637, 456609929) are eclipsing binaries, as that catalog
  implied. Root cause, stated plainly: the original centroid screen used a single-sector
  5x5-pixel window, which truncated difference images and hid neighbours 25-80 arcsec
  away; its CLEAN verdicts were artifacts for most members. The same failure withdrew
  13 of 17 in our variable batch and 16 of 21 in our flare batch; stacked wide-grid
  centroiding is now the required localisation standard for every VULTUR batch.
  Headline, batch_count, cutouts and data plot now show the sole standing candidate;
  the full 19-target stacked table is attached (stacked_table_planet19.csv) and the
  24-row measured table is retained as the historical record. TRICERATOPS context is
  unchanged: none validated, TIC 447447071 FPP 0.91-1.00.

- 2026-12-11 - FINAL CORRECTION, zero survivors: standing count 1 -> 0, batch withdrawn.
  Deep vetting of TIC 447447071, the sole survivor of the stacked recheck, identifies it as a
  grazing eclipsing binary. The host is a Gaia DR4 NSS single-lined spectroscopic binary,
  P = 33.69651 +/- 0.01025 d, e = 0.332, i = 85.52 deg, K1 = 25.63 km/s, m2 = 0.478 Msun;
  the two dips (BTJD 3115.859 and 4160.472, separation 1044.612 d) are 31.0006 cycles apart,
  an alias (n = 31) outside the n = 1-20 range originally searched, with no intermediate
  epoch in coverage. Both eclipses are V-shaped (ingress ~2 h of ~4.5-5 h total, flat bottom
  <= 1 h; Mandel-Agol b ~0.96, Rp/Rs ~0.114); implied radius is above the 8 Rearth ceiling
  at every alias and every depth estimate (10.7-16.6 Rearth); TRICERATOPS FPP at n = 31 is
  0.9999 and no alias in n = 1-20 has mean FPP < 0.015. The clean stacked centroid
  (0.027 px, both epochs) is consistent with an on-target eclipse and never argued against
  an on-target EB. Catalogue stack (NEA, TOI/CTOI, TCE, VSX, SIMBAD, ASAS-SN, IJspeert,
  Chakraborty, Kostov) is uniformly empty for this star: a 33.7 d grazing SB1 with ~0.7%
  eclipses is what those catalogues miss and Gaia NSS catches. Final accounting for the 24:
  3 killed by independent follow-up, 2 blended EBs, 7 IJspeert EB candidates (4 on-target,
  3 blends), 11 stacked-centroid failures (7 neighbour dips, 4 inconclusive), 1 grazing EB.
  Headline, status (withdrawn), claim_type (null-result) and plot labels updated; measured
  table and ledger retained as the historical record. Full funnel: 1,879,371 stars,
  751,095 flags, 79 vetted, 24 published, 0 stand.
