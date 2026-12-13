---
id: roman-1054-sagittarius-tracks-j1744307
name: Five paths tested in crowded Sagittarius images
short_description: Four candidates and one below-threshold path near the Galactic center.
claim: Four paths have supporting measurements in reserved F146 exposures. J174725.0-292827 scored 3.72 against a cutoff of 4.10 and is retained only as an exploratory comparison.
claim_type: candidate detection
status: candidate
kind: Solar System moving-object candidates
moving: true
discoverer: Henry Paradiz (@hparadiz)
discovered_date: '2026-12-12'
viewer: solar-orbit
batch_count: 5
images:
  cutouts:
  - src: findings/assets/roman-1054-sagittarius-tracks-j1744307/j1744307-290514-01.webp
    label: J174430.7-290514 · F146 · 22 exposures · moving stack
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1054-sagittarius-tracks-j1744307/j1745011-285431-01.webp
    label: J174501.1-285431 · F146 · 35 exposures · moving stack
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1054-sagittarius-tracks-j1744307/j1747323-290125-01.webp
    label: J174732.3-290125 · F146 · 25 exposures · moving stack
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1054-sagittarius-tracks-j1744307/j1746288-285849-01.webp
    label: J174628.8-285849 · F146 · 28 exposures · moving stack
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1054-sagittarius-tracks-j1744307/j1747250-292827-01.webp
    label: J174725.0-292827 · F146 · 21 exposures · moving stack
    crosshair:
    - 0.5
    - 0.5
  fov_arcsec: 3.85
  scale_label: 3.85″ wide · north up, east left
identifiers:
- J174430.7-290514
- HPR44307
- J174501.1-285431
- HPR45011
- J174732.3-290125
- HPR47323
- J174628.8-285849
- HPR46288
- J174725.0-292827
- HPR47250
summary_rows:
- label: J174430.7-290514
  value: 38.7–96.9 km
  dim: 4 positions · 3.73 h · model diameter
- label: J174501.1-285431
  value: 37.5–93.9 km
  dim: 5 positions · 4.20 h · model diameter
- label: J174732.3-290125
  value: 36.7–91.7 km
  dim: 5 positions · 4.60 h · model diameter
- label: J174628.8-285849
  value: 30.4–76.1 km
  dim: 6 positions · 3.88 h · model diameter
- label: J174725.0-292827
  value: 21.6–54.1 km
  dim: 4 positions · 3.71 h · below cutoff
viewer_data:
  orbits:
  - a: 38.843348208
    e: 0.0
    i: 7.76832182
    node: 40.84980837
    peri: 227.49006487
    label: J174430.7-290514
  - a: 48.006363376
    e: 0.0
    i: 22.64369321
    node: 281.32512216
    peri: 345.5004141
    label: J174501.1-285431
  - a: 39.262467939
    e: 0.0
    i: 26.77985555
    node: 77.44925566
    peri: 192.59081919
    label: J174732.3-290125
  - a: 37.899651455
    e: 0.0
    i: 5.71298151
    node: 10.02043937
    peri: 258.57939076
    label: J174628.8-285849
  - a: 34.654230679
    e: 0.0
    i: 57.12170206
    node: 84.94943905
    peri: 187.25987684
    label: J174725.0-292827
  dots:
  - - 266.12803811289535
    - -29.087293070464646
    - 38.843348207588704
  - - 266.2545717189911
    - -28.908483803565325
    - 48.0063633763629
  - - 266.884557139413
    - -29.02364191037707
    - 39.262467938658965
  - - 266.6199721798042
    - -28.980186815398024
    - 37.89965145531746
  - - 266.85423201801797
    - -29.474244093075434
    - 34.654230679375445
  export_pill: Sagittarius · 5 illustrative paths
reproduce:
  command: python3 findings/code/roman-1054-sagittarius-tracks-j1744307/verify.py
  files:
  - path: findings/code/roman-1054-sagittarius-tracks-j1744307/catalog.csv
    label: Candidates, measured arcs and diameter assumptions
  - path: findings/code/roman-1054-sagittarius-tracks-j1744307/verify.py
    label: Check position files and recompute sky motion
  - path: findings/code/roman-1054-sagittarius-tracks-j1744307/images.csv
    label: Image products, rendering and crosshair positions
  - path: findings/code/roman-1054-sagittarius-tracks-j1744307/J174430.7-290514-individual.csv
    label: J174430.7-290514 · individual
  - path: findings/code/roman-1054-sagittarius-tracks-j1744307/J174430.7-290514-models.json
    label: J174430.7-290514 · Trial orbits and known-object checks
  - path: findings/code/roman-1054-sagittarius-tracks-j1744307/J174430.7-290514.csv
    label: J174430.7-290514 · Positions, timing and fluxes
  - path: findings/code/roman-1054-sagittarius-tracks-j1744307/J174430.7-290514.psv
    label: J174430.7-290514 · ADES 2022 astrometry
  - path: findings/code/roman-1054-sagittarius-tracks-j1744307/J174501.1-285431-individual.csv
    label: J174501.1-285431 · individual
  - path: findings/code/roman-1054-sagittarius-tracks-j1744307/J174501.1-285431-models.json
    label: J174501.1-285431 · Trial orbits and known-object checks
  - path: findings/code/roman-1054-sagittarius-tracks-j1744307/J174501.1-285431.csv
    label: J174501.1-285431 · Positions, timing and fluxes
  - path: findings/code/roman-1054-sagittarius-tracks-j1744307/J174501.1-285431.psv
    label: J174501.1-285431 · ADES 2022 astrometry
  - path: findings/code/roman-1054-sagittarius-tracks-j1744307/J174628.8-285849-individual.csv
    label: J174628.8-285849 · individual
  - path: findings/code/roman-1054-sagittarius-tracks-j1744307/J174628.8-285849-models.json
    label: J174628.8-285849 · Trial orbits and known-object checks
  - path: findings/code/roman-1054-sagittarius-tracks-j1744307/J174628.8-285849.csv
    label: J174628.8-285849 · Positions, timing and fluxes
  - path: findings/code/roman-1054-sagittarius-tracks-j1744307/J174628.8-285849.psv
    label: J174628.8-285849 · ADES 2022 astrometry
  - path: findings/code/roman-1054-sagittarius-tracks-j1744307/J174725.0-292827-individual.csv
    label: J174725.0-292827 · individual
  - path: findings/code/roman-1054-sagittarius-tracks-j1744307/J174725.0-292827-models.json
    label: J174725.0-292827 · Trial orbits and known-object checks
  - path: findings/code/roman-1054-sagittarius-tracks-j1744307/J174725.0-292827.csv
    label: J174725.0-292827 · Positions, timing and fluxes
  - path: findings/code/roman-1054-sagittarius-tracks-j1744307/J174725.0-292827.psv
    label: J174725.0-292827 · ADES 2022 astrometry
  - path: findings/code/roman-1054-sagittarius-tracks-j1744307/J174732.3-290125-individual.csv
    label: J174732.3-290125 · individual
  - path: findings/code/roman-1054-sagittarius-tracks-j1744307/J174732.3-290125-models.json
    label: J174732.3-290125 · Trial orbits and known-object checks
  - path: findings/code/roman-1054-sagittarius-tracks-j1744307/J174732.3-290125.csv
    label: J174732.3-290125 · Positions, timing and fluxes
  - path: findings/code/roman-1054-sagittarius-tracks-j1744307/J174732.3-290125.psv
    label: J174732.3-290125 · ADES 2022 astrometry
  data_inputs: STScI public Roman WFI Program 1054. Each exposure stem locates L2/<stem>_cal.asdf and, where used, L4/<stem>_cat.parquet under s3://stpubdata/roman/public/1054/.
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope, Wide Field Instrument
  measured_by: Henry Paradiz
  found_by: Henry Paradiz (@hparadiz)
  funding: personal
  software: GPT-6.3
data:
  survey: Roman WFI
  release: Public commissioning observations, Program 1054
  usage_rules: Public STScI Roman archive. Derived measurements and small science cutouts only.
known_check:
  date: '2026-12-12'
  sources:
  - MPCORB, 1,599,031 nominal orbits
  - SkyDex main at f5afc140fee2f27ffc40a70b22dd50e5a8854c9a
  - Public Roman comparison tables including bmwwoo
  result: No nominal position and rate match. Comparison coverage varies by object. Short arcs and incomplete catalogs leave identity open.
reported_to: not yet
---

## Evidence

### J174430.7-290514

The search found a moving point in 15 images. All seven usable images left out of that search show positive light at the predicted positions. The score there is 8.70, compared with 0.60 for a fixed source, 1.31 with reversed motion and 2.42 for the strongest of 24 nearby paths.

This track passed a secondary search that allowed fewer usable images. The primary search required at least 17 initial images and eight reserved images. Thirteen of the 35 images were unusable here.

### J174501.1-285431

The search used 25 images to predict a path in ten more. All ten showed positive light on that path. The combined check scored 5.51, compared with 0.02 for a stationary source and 0.17 for the reversed motion. The strongest of 24 nearby comparison paths scored 1.78.

A second fit using just the ten reserved images gave 1.00″ per hour east and 0.43″ per hour north. The original fit gave 0.96″ east and 0.43″ north. The direction is consistent even when the images are split.

### J174732.3-290125

The original search predicted the path in eight usable images left out of the fit. Seven exceeded twice the local scatter. The combined score was 8.36, compared with 0.58 along the reversed path and 2.09 for the strongest nearby control.

We excluded a run of ten exposures. Only one had a usable source measurement there, and its center missed the path by 1.41 pixels. The other 25 exposures all gave positive flux after subtracting the background.

### J174628.8-285849

The search found a moving point in 21 images. Eight more images left out of the search showed positive light where predicted. The combined score was 9.50. The strongest of 24 nearby paths scored 1.10.

Six frames failed the initial checks. A seventh had a flagged center at the refined position. We left it out of the final measurement.

We compared the reserved exposures in pairs after subtracting the fixed stars. All 23 usable differences were positive. Their median was 263 nJy, compared with at most 81 nJy for 214 nearby paths. Several pairs share images.

### J174725.0-292827 · below the original threshold

We fitted a path through the Galactic center field, then checked images held back from that fit. All nine usable checks were positive. Together they scored 3.72, below the required 4.10. This track is listed separately from detections that passed the original test.

Four groups totaling 21 exposures had enough signal for positions. We kept two weaker groups, with scores of 2.43 and 2.76, as diagnostics. We omitted three other exposures because the predicted center was masked.

## Measured

| Working designation | ADES track ID | UTC dates in 2026 | Positions | Exposures | Arc | Filters |
| --- | --- | --- | --- | --- | --- | --- |
| J174430.7-290514 | HPR44307 | 09-29, 09-30 | 4 | 22 | 3.73 h | F146 |
| J174501.1-285431 | HPR45011 | 09-29, 09-30 | 5 | 35 | 4.20 h | F146 |
| J174732.3-290125 | HPR47323 | 09-29, 09-30 | 5 | 25 | 4.60 h | F146 |
| J174628.8-285849 | HPR46288 | 09-29, 09-30 | 6 | 28 | 3.88 h | F146 |
| J174725.0-292827 | HPR47250 | 09-29, 09-30 | 4 | 21 | 3.71 h | F146 |

The positions are fits to groups of background-subtracted F146 images. Each group shares a stellar registration with the others. The first image for each object combines the exposures used for its positions, aligned along the candidate path. The positions span the group midpoints.

## Inferred

Roman did not resolve a disk. The viewer illustrates one possible prograde orbit per track. Diameters use reflected sunlight, a phase factor of one and geometric reflectivities of 25% and 4%. These ranges describe the albedo choices at the stated distances. They are not confidence intervals.

| Candidate | Flux used | Solar distance | Roman distance | Model diameter |
| --- | --- | --- | --- | --- |
| J174430.7-290514 | 394.5 nJy (F146) | 38.84 AU | 39.00 AU | 38.7–96.9 km |
| J174501.1-285431 | 159.0 nJy (F146) | 48.01 AU | 48.16 AU | 37.5–93.9 km |
| J174732.3-290125 | 339.0 nJy (F146) | 39.26 AU | 39.41 AU | 36.7–91.7 km |
| J174628.8-285849 | 269.0 nJy (F146) | 37.90 AU | 38.05 AU | 30.4–76.1 km |
| J174725.0-292827 | 194.4 nJy (F146) | 34.65 AU | 34.80 AU | 21.6–54.1 km |

## Confidence

The working designations encode sky positions. These are candidate measurements, with no claim of discovery priority or a secure orbit. The control counts describe the specific tests above. The search explored many trial paths and has no calibrated survey-wide false-positive rate.

We compared the Roman observations with 1,599,031 nominal MPC orbits. None met both the 5″ RMS and 0.5″/h rate criteria. A poorly constrained catalog orbit could still be the source. The table gives the nearest nominal prediction for each visit.

| Candidate | Positions checked | Nearest nominal prediction | RMS offset | Rate mismatch |
| --- | --- | --- | --- | --- |
| J174430.7-290514 | 4 | 2019 UW40 | 240.83″ | 31.38″/h |
| J174501.1-285431 | 5 | 2019 WD31 | 57.90″ | 33.66″/h |
| J174732.3-290125 | 5 | 2019 AN112 | 101.38″ | 29.75″/h |
| J174628.8-285849 | 6 | (488410) 2016 WD55 | 64.14″ | 33.11″/h |
| J174725.0-292827 | 4 | (597156) 2006 TX133 | 134.40″ | 56.47″/h |

J174430.7-290514 · No overlapping Roman comparison entries in this field and time window.

J174501.1-285431 · No overlapping Roman comparison entries in this field and time window.

J174732.3-290125 · No overlapping Roman comparison entries in this field and time window.

J174628.8-285849 · No overlapping Roman comparison entries in this field and time window.

J174725.0-292827 · No overlapping Roman comparison entries in this field and time window.

## Left out

Only the Roman positions in the ADES files enter the reported astrometry. Additional pixel checks and possible archival associations contribute no positions. No official designation has been assigned here.

## Open questions

Can a separate visit recover the motion and yield consistent positions on a common orbit? A wider time baseline would test the distance and the inferred diameter.

## Reproduce

Run `python3 findings/code/roman-1054-sagittarius-tracks-j1744307/verify.py` with Python 3.10 or newer. It checks the ADES hashes, UTC times and coordinates, then fits unweighted linear motion per visit and scales the example diameters by reflectivity. The local straight-line fit is a diagnostic. It does not repeat the blind search or solve the orbit.

Use the exposure stems in the measurement files to retrieve the [public Roman products](https://stpubdata.s3.amazonaws.com/?list-type=2&prefix=roman/public/1054/). The image list records the frame selection and crosshairs. The model files include the trial orbital bases and nominal-orbit comparisons.

Henry Paradiz measured the public NASA Roman WFI data with assistance from GPT-6.3. Funding was personal. The ADES files are unsigned working records.

## Corrections

Initial posting.
