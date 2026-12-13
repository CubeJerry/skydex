---
id: roman-1020-leo-tracks-j1021136
name: Two Roman moving-source candidates in Leo
short_description: One track spans two dates and another spans a single visit.
claim: Ten positions fit a possible 7.78-day link for J092255.9+271539. A different track, J102113.6+191137, has ten positions on 24 October alone.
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
  - src: findings/assets/roman-1020-leo-tracks-j1021136/j1021136p191137-01.webp
    label: J102113.6+191137 · 24 Oct 15:13 UTC · F062 · WFI12
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1020-leo-tracks-j1021136/j1021136p191137-02.webp
    label: J102113.6+191137 · 24 Oct 16:56 UTC · F087 · WFI12
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1020-leo-tracks-j1021136/j0922559p271539-01.webp
    label: J092255.9+271539 · 24 Oct 18:14 UTC · F106 · WFI07
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1020-leo-tracks-j1021136/j0922559p271539-02.webp
    label: J092255.9+271539 · 01 Nov 13:03 UTC · F087 · WFI07
    crosshair:
    - 0.5
    - 0.5
  fov_arcsec: 3.85
  scale_label: 3.85″ wide · north up, east left
identifiers:
- J102113.6+191137
- HPK21136
- J092255.9+271539
- HPJ22559
summary_rows:
- label: J102113.6+191137
  value: 40.0–99.9 km
  dim: 10 positions · 2.35 h · model diameter
- label: J092255.9+271539
  value: 25.9–64.8 km
  dim: 10 positions · 7.78 d · model diameter
viewer_data:
  orbits:
  - a: 40.964719762
    e: 0.0
    i: 43.84391863
    node: 337.76899745
    peri: 167.80003534
    label: J102113.6+191137
  - a: 232.925266702
    e: 0.8273335914
    i: 11.61404798
    node: 31.78660752
    peri: 76.94523957
    label: J092255.9+271539
  dots:
  - - 155.30684830336796
    - 19.193522730160428
    - 40.96471976205063
  - - 140.73280261761138
    - 27.26092999277459
    - 41.89339008818624
  export_pill: Leo · 2 illustrative paths
reproduce:
  command: python3 findings/code/roman-1020-leo-tracks-j1021136/verify.py
  files:
  - path: findings/code/roman-1020-leo-tracks-j1021136/catalog.csv
    label: Candidates, measured arcs and diameter assumptions
  - path: findings/code/roman-1020-leo-tracks-j1021136/verify.py
    label: Check position files and recompute sky motion
  - path: findings/code/roman-1020-leo-tracks-j1021136/images.csv
    label: Image products, rendering and crosshair positions
  - path: findings/code/roman-1020-leo-tracks-j1021136/J092255.9+271539-models.json
    label: J092255.9+271539 · Trial orbits and known-object checks
  - path: findings/code/roman-1020-leo-tracks-j1021136/J092255.9+271539-pixel-check.csv
    label: J092255.9+271539 · pixel check
  - path: findings/code/roman-1020-leo-tracks-j1021136/J092255.9+271539.csv
    label: J092255.9+271539 · Positions, timing and fluxes
  - path: findings/code/roman-1020-leo-tracks-j1021136/J092255.9+271539.psv
    label: J092255.9+271539 · ADES 2022 astrometry
  - path: findings/code/roman-1020-leo-tracks-j1021136/J102113.6+191137-filter-cv.csv
    label: J102113.6+191137 · filter cv
  - path: findings/code/roman-1020-leo-tracks-j1021136/J102113.6+191137-models.json
    label: J102113.6+191137 · Trial orbits and known-object checks
  - path: findings/code/roman-1020-leo-tracks-j1021136/J102113.6+191137-pixel-check.csv
    label: J102113.6+191137 · pixel check
  - path: findings/code/roman-1020-leo-tracks-j1021136/J102113.6+191137-pixel-groups.csv
    label: J102113.6+191137 · pixel groups
  - path: findings/code/roman-1020-leo-tracks-j1021136/J102113.6+191137.csv
    label: J102113.6+191137 · Positions, timing and fluxes
  - path: findings/code/roman-1020-leo-tracks-j1021136/J102113.6+191137.psv
    label: J102113.6+191137 · ADES 2022 astrometry
  data_inputs: STScI public Roman WFI Program 1020. Each exposure stem locates L2/<stem>_cal.asdf and, where used, L4/<stem>_cat.parquet under s3://stpubdata/roman/public/1020/.
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope, Wide Field Instrument
  measured_by: Henry Paradiz
  found_by: Henry Paradiz (@hparadiz)
  funding: personal
  software: GPT-6.3
data:
  survey: Roman WFI
  release: Public commissioning observations, Program 1020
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

### J102113.6+191137

The initial fit used 7 positions. Another 3 positions in 2 reserved filter groups fell within 24.0 milliarcseconds of the predictions. The final linear fit has 16.1 milliarcseconds RMS scatter.

In a separate pixel check on 2 reserved exposures, 0 of 172 nearby controls equaled or exceeded the signal along the track. These images sample the same visit.

### J092255.9+271539

Four positions on 24 October and six on 1 November fit a single path to 14 milliarcseconds RMS. Fitting without the two November F062 exposures predicted their positions within 13 milliarcseconds RMS.

Fourteen of the 18 images left out of the orbit fit showed light at the predicted spot above 2.5 times the local scatter. The median response across those 18 exceeded all 624 shifted controls. In total, 24 of 28 images passed. The two October F158 catalog positions are more than 0.2″ away and stay out of the orbit and ADES draft.

One October F129 position has a flagged profile fit. Removing it changes the fitted distance from 41.89 to 41.53 AU. Both inward and outward motions can explain these observations. Predictions for earlier years differ by degrees.

## Measured

| Working designation | ADES track ID | UTC dates in 2026 | Positions | Exposures | Arc | Filters |
| --- | --- | --- | --- | --- | --- | --- |
| J102113.6+191137 | HPK21136 | 10-24 | 10 | 10 | 2.35 h | F062 F087 F106 F129 F158 F184 |
| J092255.9+271539 | HPJ22559 | 10-24, 11-01 | 10 | 10 | 7.78 d | F062 F087 F106 F129 |

The displayed cutouts are centered on the source or its predicted path. They sample the visit, with the full positions and fluxes in the per-object CSV files. Display contrast varies between frames.

## Inferred

Roman did not resolve a disk. The viewer illustrates one possible prograde orbit per track. Diameters use reflected sunlight, a phase factor of one and geometric reflectivities of 25% and 4%. These ranges describe the albedo choices at the stated distances. They are not confidence intervals.

| Candidate | Flux used | Solar distance | Roman distance | Model diameter |
| --- | --- | --- | --- | --- |
| J102113.6+191137 | 334.1 nJy (F129/F158 proxy) | 40.96 AU | 41.45 AU | 40.0–99.9 km |
| J092255.9+271539 | 138.3 nJy (F129) | 41.89 AU | 42.12 AU | 25.9–64.8 km |

## Confidence

The working designations encode sky positions. These are candidate measurements, with no claim of discovery priority or a secure orbit. The control counts describe the specific tests above. The search explored many trial paths and has no calibrated survey-wide false-positive rate.

We compared the Roman observations with 1,599,031 nominal MPC orbits. None met both the 5″ RMS and 0.5″/h rate criteria. A poorly constrained catalog orbit could still be the source. The table gives the nearest nominal prediction for each visit.

| Candidate | Positions checked | Nearest nominal prediction | RMS offset | Rate mismatch |
| --- | --- | --- | --- | --- |
| J102113.6+191137 | 10 | (389518) 2010 GX144 | 348.57″ | 49.61″/h |
| J092255.9+271539 | 4 | 2020 SP31 | 154.57″ | 35.76″/h |
| J092255.9+271539 | 6 | 2015 TT171 | 130.69″ | 36.65″/h |

J102113.6+191137 · No positional match in the overlapping comparison tables.

J092255.9+271539 · No positional match in the overlapping comparison tables.

## Left out

Only the Roman positions in the ADES files enter the reported astrometry. Additional pixel checks and possible archival associations contribute no positions. No official designation has been assigned here.

## Open questions

Can a separate visit recover the motion and yield consistent positions on a common orbit? A wider time baseline would test the distance and the inferred diameter.

## Reproduce

Run `python3 findings/code/roman-1020-leo-tracks-j1021136/verify.py` with Python 3.10 or newer. It checks the ADES hashes, UTC times and coordinates, then fits unweighted linear motion per visit and scales the example diameters by reflectivity. The local straight-line fit is a diagnostic. It does not repeat the blind search or solve the orbit.

Use the exposure stems in the measurement files to retrieve the [public Roman products](https://stpubdata.s3.amazonaws.com/?list-type=2&prefix=roman/public/1020/). The image list records the frame selection and crosshairs. The model files include the trial orbital bases and nominal-orbit comparisons.

Henry Paradiz measured the public NASA Roman WFI data with assistance from GPT-6.3. Funding was personal. The ADES files are unsigned working records.

## Corrections

Initial posting.
