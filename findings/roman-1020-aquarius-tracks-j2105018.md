---
id: roman-1020-aquarius-tracks-j2105018
name: Two Roman moving-source candidates in Aquarius
short_description: An October track heads west and a November track heads east.
claim: Two reserved detections support each of two distinct Aquarius paths. One suspect measurement in the November field is excluded.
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
  - src: findings/assets/roman-1020-aquarius-tracks-j2105018/j2105018-071630-01.webp
    label: J210501.8-071630 · 29 Nov 13:42 UTC · F158 · WFI10
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1020-aquarius-tracks-j2105018/j2105018-071630-02.webp
    label: J210501.8-071630 · 29 Nov 21:16 UTC · F129 · WFI10
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1020-aquarius-tracks-j2105018/j2228460-082320-01.webp
    label: J222846.0-082320 · 25 Oct 04:20 UTC · F106 · WFI06
    crosshair:
    - 0.5
    - 0.5
  fov_arcsec: 3.85
  scale_label: 3.85″ wide · north up, east left
identifiers:
- J210501.8-071630
- HPV05018
- J222846.0-082320
- HPW28460
summary_rows:
- label: J210501.8-071630
  value: 26.7–66.8 km
  dim: 9 positions · 7.60 h · model diameter
- label: J222846.0-082320
  value: 5.5–13.7 km
  dim: 10 positions · 2.12 h · model diameter
viewer_data:
  orbits:
  - a: 33.747639934
    e: 0.0
    i: 10.00601999
    node: 252.8790909
    peri: 65.56546461
    label: J210501.8-071630
  - a: 18.59974988
    e: 0.0
    i: 14.86824589
    node: 334.41883659
    peri: 4.03936561
    label: J222846.0-082320
  dots:
  - - 316.2573257298367
    - -7.274983778645962
    - 33.74763993356134
  - - 337.19172661103084
    - -8.388997018649206
    - 18.599749880264028
  export_pill: Aquarius · 2 illustrative paths
reproduce:
  command: python3 findings/code/roman-1020-aquarius-tracks-j2105018/verify.py
  files:
  - path: findings/code/roman-1020-aquarius-tracks-j2105018/catalog.csv
    label: Candidates, measured arcs and diameter assumptions
  - path: findings/code/roman-1020-aquarius-tracks-j2105018/verify.py
    label: Check position files and recompute sky motion
  - path: findings/code/roman-1020-aquarius-tracks-j2105018/images.csv
    label: Image products, rendering and crosshair positions
  - path: findings/code/roman-1020-aquarius-tracks-j2105018/J210501.8-071630-excluded.csv
    label: J210501.8-071630 · excluded
  - path: findings/code/roman-1020-aquarius-tracks-j2105018/J210501.8-071630-models.json
    label: J210501.8-071630 · Trial orbits and known-object checks
  - path: findings/code/roman-1020-aquarius-tracks-j2105018/J210501.8-071630-pixel-check.csv
    label: J210501.8-071630 · pixel check
  - path: findings/code/roman-1020-aquarius-tracks-j2105018/J210501.8-071630-pixel-groups.csv
    label: J210501.8-071630 · pixel groups
  - path: findings/code/roman-1020-aquarius-tracks-j2105018/J210501.8-071630.csv
    label: J210501.8-071630 · Positions, timing and fluxes
  - path: findings/code/roman-1020-aquarius-tracks-j2105018/J210501.8-071630.psv
    label: J210501.8-071630 · ADES 2022 astrometry
  - path: findings/code/roman-1020-aquarius-tracks-j2105018/J222846.0-082320-models.json
    label: J222846.0-082320 · Trial orbits and known-object checks
  - path: findings/code/roman-1020-aquarius-tracks-j2105018/J222846.0-082320.csv
    label: J222846.0-082320 · Positions, timing and fluxes
  - path: findings/code/roman-1020-aquarius-tracks-j2105018/J222846.0-082320.psv
    label: J222846.0-082320 · ADES 2022 astrometry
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

### J210501.8-071630

The initial fit used 7 positions. Another 2 positions in 1 reserved filter groups fell within 28.4 milliarcseconds of the predictions. The final linear fit has 16.0 milliarcseconds RMS scatter.

In a separate pixel check on 1 reserved exposure, 0 of 172 nearby controls equaled or exceeded the signal along the track. These images sample the same visit.

One measurement on a recurring detector defect was excluded.

### J222846.0-082320

The initial fit used 8 positions. Another 2 positions in 2 reserved filter groups fell within 49.8 milliarcseconds of the predictions. The final linear fit has 27.3 milliarcseconds RMS scatter.

## Measured

| Working designation | ADES track ID | UTC dates in 2026 | Positions | Exposures | Arc | Filters |
| --- | --- | --- | --- | --- | --- | --- |
| J210501.8-071630 | HPV05018 | 11-29 | 9 | 9 | 7.60 h | F062 F087 F106 F129 F158 |
| J222846.0-082320 | HPW28460 | 10-25 | 10 | 10 | 2.12 h | F062 F087 F106 F129 F158 F184 |

The displayed cutouts are centered on the source or its predicted path. They sample the visit, with the full positions and fluxes in the per-object CSV files. Display contrast varies between frames.

## Inferred

Roman did not resolve a disk. The viewer illustrates one possible prograde orbit per track. Diameters use reflected sunlight, a phase factor of one and geometric reflectivities of 25% and 4%. These ranges describe the albedo choices at the stated distances. They are not confidence intervals.

| Candidate | Flux used | Solar distance | Roman distance | Model diameter |
| --- | --- | --- | --- | --- |
| J210501.8-071630 | 325.3 nJy (F129/F158 proxy) | 33.75 AU | 34.08 AU | 26.7–66.8 km |
| J222846.0-082320 | 161.2 nJy (F129/F158 proxy) | 18.60 AU | 18.01 AU | 5.5–13.7 km |

## Confidence

The working designations encode sky positions. These are candidate measurements, with no claim of discovery priority or a secure orbit. The control counts describe the specific tests above. The search explored many trial paths and has no calibrated survey-wide false-positive rate.

We compared the Roman observations with 1,599,031 nominal MPC orbits. None met both the 5″ RMS and 0.5″/h rate criteria. A poorly constrained catalog orbit could still be the source. The table gives the nearest nominal prediction for each visit.

| Candidate | Positions checked | Nearest nominal prediction | RMS offset | Rate mismatch |
| --- | --- | --- | --- | --- |
| J210501.8-071630 | 9 | 2003 TD26 | 257.56″ | 57.67″/h |
| J222846.0-082320 | 10 | (189683) 2001 SR99 | 56.65″ | 10.24″/h |

J210501.8-071630 · No overlapping Roman comparison entries in this field and time window.

J222846.0-082320 · No positional match in the overlapping comparison tables.

## Left out

Only the Roman positions in the ADES files enter the reported astrometry. Additional pixel checks and possible archival associations contribute no positions. No official designation has been assigned here.

## Open questions

Can a separate visit recover the motion and yield consistent positions on a common orbit? A wider time baseline would test the distance and the inferred diameter.

## Reproduce

Run `python3 findings/code/roman-1020-aquarius-tracks-j2105018/verify.py` with Python 3.10 or newer. It checks the ADES hashes, UTC times and coordinates, then fits unweighted linear motion per visit and scales the example diameters by reflectivity. The local straight-line fit is a diagnostic. It does not repeat the blind search or solve the orbit.

Use the exposure stems in the measurement files to retrieve the [public Roman products](https://stpubdata.s3.amazonaws.com/?list-type=2&prefix=roman/public/1020/). The image list records the frame selection and crosshairs. The model files include the trial orbital bases and nominal-orbit comparisons.

Henry Paradiz measured the public NASA Roman WFI data with assistance from GPT-6.3. Funding was personal. The ADES files are unsigned working records.

## Corrections

Initial posting.
