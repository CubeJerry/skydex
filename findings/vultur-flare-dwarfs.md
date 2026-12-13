---
id: vultur-flare-dwarfs
name: "4 Uncatalogued Flare Dwarfs from TESS (Project VULTUR, corrected)"
batch_count: 4
short_description: "4 red dwarfs with repeated TESS flares, PSF-confirmed on-target; 26 of 30 withdrawn"
claim: "Corrected batch: 4 red dwarfs (Gaia M_G >= 6, bp_rp >= 1.5) show repeated fast-rise flares in TESS QLP light curves (peak amplitudes up to 156,037 ppm), have no VSX entry, no non-plain SIMBAD identity and no Gaia DR4 variability class, and survive wide-grid difference-image centroiding plus multi-sector PSF-fit localisation (TIC 294549967 PSF-consistent 0.18 px over 208 events/6 sectors; TIC 446725988 0.11 px; TIC 454132399 pass-weak flagged; TIC 262822999 single-sector, flagged). This replaces the original 21-member headline plus 9 phase-3 additions: of the combined 30, 20 are neighbour-flare blends and 6 are localisation-inconclusive, all withdrawn below, including TIC 448331621 (multi-sector PSF offset to a G 9.74 neighbour) and TIC 301866247 (downgraded inconclusive, 5 events). Root cause: the original centroiding used a narrow 5x5-pixel window that truncated neighbour difference signal 25-80 arcsec away, so neighbour flares read as on-target."
claim_type: new discovery
status: candidate
kind: flare star candidates
moving: false
discoverer: "Gilang Adam (@bO-05)"
discovered_date: "2026-12-11"
viewer: data-plot
images:
  cutout: null
  cutouts:
    - src: "findings/assets/vultur-flare-dwarfs/cutout-294549967.webp"
      label: "DSS2 Red - TIC 294549967, strongest surviving member (N up, E left)"
    - src: "findings/assets/vultur-flare-dwarfs/cutout-454132399.webp"
      label: "DSS2 Red - TIC 454132399 (N up, E left)"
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
  - "TIC 294549967"
  - "TIC 454132399"
  - "TIC 446725988"
  - "TIC 262822999"
summary_rows:
  - label: source sample
    value: "3,000 Gaia-selected red dwarfs (M_G >= 6, bp_rp >= 1.5), one QLP sector each, plus phase-1 and single-event re-screens across all sectors"
  - label: this batch
    value: "4 multi-event flare dwarfs, no catalogue identity, PSF-confirmed on-target (2 flagged); 26 of the original 30 withdrawn (20 neighbour blends, 6 inconclusive)"
  - label: events / amplitudes
    value: "29 flares in flagship sector; 208 events/6 sectors for TIC 294549967; peak amplitudes 18,265-156,037 ppm"
  - label: status
    value: "candidates - flare nature from light-curve shape and localisation; no spectroscopy"
viewer_data:
  plot:
    mode: scatter
    x_label: "Flare peak time (BTJD)"
    y_label: "Peak amplitude (ppm)"
    series:
      - label: "TIC 294549967 - 29 flares, QLP sector 38"
        points: [[2334.723, 66457.0, 6310.0], [2334.883, 51827.0, 6310.0], [2335.049, 46091.0, 6310.0], [2335.473, 38745.0, 6310.0], [2336.056, 35979.0, 6310.0], [2336.209, 32077.0, 6310.0], [2336.515, 35106.0, 6310.0], [2336.674, 41712.0, 6310.0], [2336.834, 36618.0, 6310.0], [2343.397, 33383.0, 6310.0], [2347.966, 156037.0, 6310.0], [2348.001, 126713.0, 6310.0], [2348.057, 147245.0, 6310.0], [2348.216, 52323.0, 6310.0], [2348.355, 69547.0, 6310.0], [2348.522, 50894.0, 6310.0], [2348.807, 55766.0, 6310.0], [2348.959, 63613.0, 6310.0], [2349.098, 44636.0, 6310.0], [2349.126, 32400.0, 6310.0], [2349.543, 32695.0, 6310.0], [2350.161, 32650.0, 6310.0], [2350.439, 34823.0, 6310.0], [2355.383, 36602.0, 6310.0], [2355.515, 37911.0, 6310.0], [2357.584, 33447.0, 6310.0], [2357.73, 33404.0, 6310.0], [2357.869, 32246.0, 6310.0], [2358.036, 32768.0, 6310.0]]
reproduce:
  command: null
  files:
    - path: findings/code/vultur-flare-dwarfs/stacked_table_flare30.csv
      label: "Wide-grid stacked centroid recheck of all 30 claimed members: verdicts, offsets, neighbour candidates, dispositions"
    - path: findings/code/vultur-flare-dwarfs/shortlist.csv
      label: "56 multi-event uncatalogued flare dwarfs with layers and original centroid verdicts (superseded localisation)"
    - path: findings/code/vultur-flare-dwarfs/flares.csv
      label: "All detected flare events in the dwarf screen (amplitude, duration, equivalent duration)"
  repo: "https://github.com/bO-05/project-vultur-remeasurement"
  data_inputs: "NASA TESS QLP light curves and TESSCut cutouts via MAST; Gaia DR4 for dwarf selection"
credit:
  observed_by: "NASA TESS (public archive)"
  measured_by: "Gilang Adam"
  found_by: "Gilang Adam (Project VULTUR)"
data:
  survey: "NASA TESS"
  release: "QLP FFI light curves"
  usage_rules: "Public archive data (MAST); no proprietary restrictions"
known_check:
  date: "2026-12-11"
  sources:
    - "AAVSO VSX full bulk catalogue (local copy, 10,305,140 rows)"
    - "SIMBAD via Harvard mirror TAP (otype)"
    - "Gaia DR4 variability classification"
  result: "None of the 4 has a VSX entry, a non-plain SIMBAD identity, or a Gaia DR4 variability class. ASAS-SN/ZTF/ATLAS flare catalogues were not checked; catalogue absence is stated only for the sources listed."
reported_to: "not yet"
---

## Evidence

Project VULTUR screened for fast-rise brightenings in TESS QLP light curves. Phase 2 screened
3,000 Gaia-selected red dwarfs (M_G >= 6, bp_rp >= 1.5), one sector each: 1,053 flare events,
200 tier A/B flare stars, 143 uncatalogued after VSX/SIMBAD/Gaia-variability layers, 56
multi-event. Phase 3 re-screened 87 single-event objects across all sectors and added 9
multi-event candidates. With the phase-1 survivor TIC 436998130, the claimed pool was 30.

MAJOR CORRECTION (2026-12-11, PSF resolution 2026-12-12): wide-grid difference-image
centroiding of all 30 claimed members, then multi-sector PSF-fit localisation of the
survivors (all sectors, events re-detected per sector), leaves 4 standing. TIC 448331621
is a neighbour blend (centroid offset 0.67 px at 6.3 sigma over 84 events/7 sectors, PSF
offset NW every sector toward Gaia 5847041384428074368, G 9.74 at 35.5 arcsec); TIC
301866247 is downgraded inconclusive (5 events/2 sectors, PSF offset 1.39 px). Flagship
TIC 294549967 passes: PSF-consistent 0.18 px (SNR 24.3), 208 events/6 sectors. TIC
454132399 pass-weak and TIC 262822999 single-sector are kept flagged. 19 further members
are neighbour-flare blends with centroid offsets
0.67-1.23 px, including TIC 436998130 (0.78 px, 7.9 sigma, 5 sectors), both members originally
called centroid-clean (TIC 222120643 at 1.16 px, TIC 317247383 at 0.78 px), and the strongest
phase-3 object TIC 363088790 (1.17 px, 113 sigma). 5 more are localisation-inconclusive
(difference peak below 2.3 sigma, offsets 0.55-1.05 px) and are withdrawn as unproven.
Root cause, stated plainly: the original centroid measurement used a narrow 5x5-pixel
window. Neighbour difference signal 25-80 arcsec from the target fell outside the window,
so the truncated centroid sat on the target and neighbour flares passed as on-target. The
same artifact forced corrections to the variable and planet batches. Wide-grid centroiding
is now the permanent pipeline standard.

Detector: QLP det_flux/kspsap_flux, rolling-median detrend, peak >= max(5 sigma, 1,000 ppm),
>= 2 cadences above 3 sigma, duration < 1 d, fast rise, return to baseline, 0.3 d segment-edge
exclusion, systematic veto removing events shared by 10+ stars in a time bin. Controls: known
VSX/SIMBAD UV-type flare stars recovered 7/19 in a single sector; quiet blue field stars 1/20
false alarm, traced to a sector-12 systematic.

## Measured

Surviving batch (wide-grid + PSF verdicts; on-target-consistent = offset < 0.5 px with difference
peak >= 3 sigma, formal sigma above 3 only because bootstrap errors are small):

| TIC | Events | Max amplitude (ppm) | Total equiv. duration (s) | M_G | Wide-grid verdict | Offset (px) | Offset sigma | Diff peak sigma |
|---|---|---|---|---|---|---|---|---|
| TIC 294549967 | 29 | 156,037 | 3,134 | 9.91 | centroid-clean | 0.25 | 1.5 | 6.3 |
| TIC 454132399 | 6 | 111,852 | 2,090 | 12.57 | on-target-consistent | 0.46 | 5.3 | 10.9 |
| TIC 446725988 | 4 | 21,638 | 196 | 8.34 | on-target-consistent | 0.14 | 8.1 | 41.7 |
| TIC 262822999 | 2 | 18,265 | 265 | 10.11 | on-target-consistent | 0.14 | 9.0 | 11.8 |

Withdrawn (20 neighbour blends, 6 inconclusive; neighbour = brightest aligned TIC candidate
within 90 arcsec, not a proven source):

| TIC | Group | Verdict | Offset (px) | Offset sigma | Neighbour candidate |
|---|---|---|---|---|---|
| TIC 448331621 | phase2-headline | PSF-offset (multi-sector) | 0.67 | 6.3 | Gaia 5847041384428074368 (35.5 arcsec NW, G 9.74) |
| TIC 301866247 | phase2-headline | localisation-inconclusive (downgraded) | 0.69 | - | 5 events/2 sectors, PSF 1.39 px |
| TIC 363088790 | phase3-new | centroid-offset | 1.17 | 113.2 | TIC 363088783 (69 arcsec, Tmag 15.1) |
| TIC 262156170 | phase2-headline | centroid-offset | 0.89 | 101.0 | TIC 262156203 (80 arcsec, Tmag 12.1) |
| TIC 449464120 | phase3-new | centroid-offset | 0.75 | 88.5 | TIC 449463980 (55 arcsec, Tmag 13.0) |
| TIC 220736891 | phase2-headline | centroid-offset | 0.96 | 85.0 | TIC 220737074 (88 arcsec, Tmag 12.5) |
| TIC 43341089 | phase2-headline | centroid-offset | 0.99 | 63.0 | TIC 43341269 (65 arcsec, Tmag 12.6) |
| TIC 392734823 | phase3-new | centroid-offset | 1.00 | 56.7 | TIC 364661208 (62 arcsec, Tmag 14.0) |
| TIC 221971019 | phase3-new | centroid-offset | 0.94 | 56.2 | TIC 221970937 (66 arcsec, Tmag 12.6) |
| TIC 456423132 | phase3-new | centroid-offset | 0.92 | 55.7 | TIC 456423122 (32 arcsec, Tmag 13.6) |
| TIC 317247383 | phase2-headline | centroid-offset | 0.78 | 41.8 | TIC 317247380 (71 arcsec, Tmag 16.4) |
| TIC 222120643 | phase2-headline | centroid-offset | 1.16 | 34.4 | TIC 222120714 (49 arcsec, Tmag 14.2) |
| TIC 312572770 | phase2-headline | centroid-offset | 1.23 | 27.9 | TIC 312572898 (78 arcsec, Tmag 15.5) |
| TIC 466276260 | phase2-headline | centroid-offset | 0.93 | 24.2 | query failed RemoteServiceError |
| TIC 341219407 | phase3-new | centroid-offset | 0.95 | 22.1 | TIC 341219428 (24 arcsec, Tmag 12.9) |
| TIC 436998130 | phase2-headline | centroid-offset | 0.78 | 7.9 | TIC 437007117 (49 arcsec, Tmag 11.9) |
| TIC 447327467 | phase3-new | centroid-offset | 0.91 | 7.9 | TIC 447327471 (11 arcsec, Tmag 14.0) |
| TIC 296278372 | phase2-headline | centroid-offset | 1.02 | 7.9 | TIC 296278533 (89 arcsec, Tmag 14.9) |
| TIC 342206823 | phase3-new | centroid-offset | 0.67 | 7.7 | TIC 342206838 (87 arcsec, Tmag 14.9) |
| TIC 457312397 | phase2-headline | centroid-offset | 0.86 | 4.7 | TIC 457312395 (68 arcsec, Tmag 13.9) |
| TIC 261501706 | phase2-headline | centroid-offset | 1.17 | 4.5 | TIC 261501700 (87 arcsec, Tmag 13.6) |
| TIC 70966655 | phase2-headline | centroid-inconclusive | 1.05 | 2.6 | TIC 70975060 (72 arcsec, Tmag 14.1) |
| TIC 257721827 | phase2-headline | centroid-inconclusive | 0.65 | 1.7 | TIC 257721816 (68 arcsec, Tmag 16.9) |
| TIC 341230231 | phase2-headline | centroid-inconclusive | 0.87 | 1.6 | TIC 341230239 (47 arcsec, Tmag 16.4) |
| TIC 90428053 | phase2-headline | centroid-inconclusive | 0.59 | 1.1 | TIC 90432984 (38 arcsec, Tmag 12.4) |
| TIC 306134115 | phase2-headline | centroid-inconclusive | 0.55 | 1.1 | TIC 306134200 (81 arcsec, Tmag 8.1) |

## Confidence

Judgment call, not a computed probability. Aperture contamination is the demonstrated risk:
26 of 30 claimed members failed localisation. Of the 4 survivors, TIC 294549967 and
TIC 446725988 are PSF-confirmed multi-sector; TIC 454132399 is pass-weak and TIC
262822999 rests on a single sector, both flagged. Amplitudes are QLP
aperture values and run diluted. No spectroscopy; rotation periods and flare energies in
physical units are not claimed.

## Next

Further-sector confirmation for the 2 flagged survivors and the 87 single-event ledger
objects; ASAS-SN/ZTF/ATLAS flare catalogue layer; rotation-period measurement from spot
modulation; ground-based photometry at Tmag 12.2-12.7 is feasible for the strongest members.

## Corrections

- 2026-12-11: batch 21 (plus 9 phase-3 additions, 30 claimed) corrected to 6 after wide-grid
  centroid recheck. 19 withdrawn as neighbour blends, 5 as localisation-inconclusive.
  Original narrow-window centroid verdicts are superseded in full; see Evidence.
- 2026-12-12: multi-sector PSF-fit resolution corrected 6 to 4. TIC 448331621 removed as a
  neighbour blend; TIC 301866247 downgraded inconclusive. Flagship TIC 294549967 confirmed.
