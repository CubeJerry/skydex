---
id: roman-1083-orion-tracks-j0535265
name: Two Roman moving-source candidates in Orion
short_description: Additional filters test two paths through the Orion field.
claim: The two tracks have nine and eight positions respectively. Both show flux near predicted locations in other filters, with nearby sources or flagged pixels limiting interpretation.
claim_type: candidate detection
status: candidate
kind: Solar System moving-object candidates
moving: true
discoverer: Henry Paradiz (@hparadiz)
discovered_date: '2026-12-12'
viewer: solar-orbit
batch_count: 2
images:
  cutouts:
  - src: findings/assets/roman-1083-orion-tracks-j0535265/j0535265-061515-01.webp
    label: J053526.5-061515 · 08 Oct 09:57 UTC · F062 · WFI11
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1083-orion-tracks-j0535265/j0535265-061515-02.webp
    label: J053526.5-061515 · 08 Oct 14:47 UTC · F158 · WFI03
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1083-orion-tracks-j0535265/j0536439-050410-01.webp
    label: J053643.9-050410 · 08 Oct 18:04 UTC · F146 · WFI09
    crosshair:
    - 0.5
    - 0.5
  fov_arcsec: 3.85
  scale_label: 3.85″ wide · north up, east left
identifiers:
- J053526.5-061515
- HPF35265
- J053643.9-050410
- HPF36439
summary_rows:
- label: J053526.5-061515
  value: 31.4–78.5 km
  dim: 9 positions · 4.83 h · model diameter
- label: J053643.9-050410
  value: 7.1–17.7 km
  dim: 8 positions · 7.28 h · model diameter
viewer_data:
  orbits:
  - a: 79.448510568
    e: 0.5226655536
    i: 31.09608898
    node: 193.08935649
    peri: 251.15697057
    label: J053526.5-061515
  - a: 27.332791844
    e: 0.2956932088
    i: 27.84071915
    node: 171.84355642
    peri: 268.59239959
    label: J053643.9-050410
  dots:
  - - 83.86049991615776
    - -6.254190873635628
    - 37.923510809570445
  - - 84.1830456360387
    - -5.069577451994926
    - 19.250670919505758
  export_pill: Orion · 2 illustrative paths
reproduce:
  command: python3 findings/code/roman-1083-orion-tracks-j0535265/verify.py
  files:
  - path: findings/code/roman-1083-orion-tracks-j0535265/catalog.csv
    label: Candidates, measured arcs and diameter assumptions
  - path: findings/code/roman-1083-orion-tracks-j0535265/verify.py
    label: Check position files and recompute sky motion
  - path: findings/code/roman-1083-orion-tracks-j0535265/images.csv
    label: Image products, rendering and crosshair positions
  - path: findings/code/roman-1083-orion-tracks-j0535265/J053526.5-061515-models.json
    label: J053526.5-061515 · Trial orbits and known-object checks
  - path: findings/code/roman-1083-orion-tracks-j0535265/J053526.5-061515-pixels.csv
    label: J053526.5-061515 · pixels
  - path: findings/code/roman-1083-orion-tracks-j0535265/J053526.5-061515.csv
    label: J053526.5-061515 · Positions, timing and fluxes
  - path: findings/code/roman-1083-orion-tracks-j0535265/J053526.5-061515.psv
    label: J053526.5-061515 · ADES 2022 astrometry
  - path: findings/code/roman-1083-orion-tracks-j0535265/J053643.9-050410-models.json
    label: J053643.9-050410 · Trial orbits and known-object checks
  - path: findings/code/roman-1083-orion-tracks-j0535265/J053643.9-050410.csv
    label: J053643.9-050410 · Positions, timing and fluxes
  - path: findings/code/roman-1083-orion-tracks-j0535265/J053643.9-050410.psv
    label: J053643.9-050410 · ADES 2022 astrometry
  data_inputs: STScI public Roman WFI Program 1083. Each exposure stem locates L2/<stem>_cal.asdf and, where used, L4/<stem>_cat.parquet under s3://stpubdata/roman/public/1083/.
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope, Wide Field Instrument
  measured_by: Henry Paradiz
  found_by: Henry Paradiz (@hparadiz)
  funding: personal
  software: GPT-6.3
data:
  survey: Roman WFI
  release: Public commissioning observations, Program 1083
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

### J053526.5-061515

Six F062 and F106 positions predict three F158 detections. F158 was also used in other search combinations. Three more F146 images contain light near the path, with a median fitted flux of 293 nJy. A flagged pixel complicates that estimate. The F146 images contribute no positions.

### J053643.9-050410

Four F106 and F158 positions predict four further detections in F062 and F146. One F158 measurement has another source within 0.6″, which can bias the centroid.

## Measured

| Working designation | ADES track ID | UTC dates in 2026 | Positions | Exposures | Arc | Filters |
| --- | --- | --- | --- | --- | --- | --- |
| J053526.5-061515 | HPF35265 | 10-08 | 9 | 9 | 4.83 h | F062 F106 F158 |
| J053643.9-050410 | HPF36439 | 10-08 | 8 | 8 | 7.28 h | F062 F106 F146 F158 |

The displayed cutouts are centered on the source or its predicted path. They sample the visit, with the full positions and fluxes in the per-object CSV files. Display contrast varies between frames.

## Inferred

Roman did not resolve a disk. The viewer illustrates one possible prograde orbit per track. Diameters use reflected sunlight, a phase factor of one and geometric reflectivities of 25% and 4%. These ranges describe the albedo choices at the stated distances. They are not confidence intervals.

| Candidate | Flux used | Solar distance | Roman distance | Model diameter |
| --- | --- | --- | --- | --- |
| J053526.5-061515 | 293.0 nJy (F146) | 37.92 AU | 37.59 AU | 31.4–78.5 km |
| J053643.9-050410 | 227.3 nJy (F146) | 19.25 AU | 18.91 AU | 7.1–17.7 km |

## Confidence

The working designations encode sky positions. These are candidate measurements, with no claim of discovery priority or a secure orbit. The control counts describe the specific tests above. The search explored many trial paths and has no calibrated survey-wide false-positive rate.

We compared the Roman observations with 1,599,031 nominal MPC orbits. None met both the 5″ RMS and 0.5″/h rate criteria. A poorly constrained catalog orbit could still be the source. The table gives the nearest nominal prediction for each visit.

| Candidate | Positions checked | Nearest nominal prediction | RMS offset | Rate mismatch |
| --- | --- | --- | --- | --- |
| J053526.5-061515 | 9 | 2006 DN206 | 787.92″ | 19.91″/h |
| J053643.9-050410 | 8 | (770533) 2016 AW132 | 822.40″ | 21.91″/h |

J053526.5-061515 · No positional match in the overlapping comparison tables.

J053643.9-050410 · No positional match in the overlapping comparison tables.

## Left out

Only the Roman positions in the ADES files enter the reported astrometry. Additional pixel checks and possible archival associations contribute no positions. No official designation has been assigned here.

## Open questions

Can a separate visit recover the motion and yield consistent positions on a common orbit? A wider time baseline would test the distance and the inferred diameter.

## Reproduce

Run `python3 findings/code/roman-1083-orion-tracks-j0535265/verify.py` with Python 3.10 or newer. It checks the ADES hashes, UTC times and coordinates, then fits unweighted linear motion per visit and scales the example diameters by reflectivity. The local straight-line fit is a diagnostic. It does not repeat the blind search or solve the orbit.

Use the exposure stems in the measurement files to retrieve the [public Roman products](https://stpubdata.s3.amazonaws.com/?list-type=2&prefix=roman/public/1083/). The image list records the frame selection and crosshairs. The model files include the trial orbital bases and nominal-orbit comparisons.

Henry Paradiz measured the public NASA Roman WFI data with assistance from GPT-6.3. Funding was personal. The ADES files are unsigned working records.

## Corrections

Initial posting.
