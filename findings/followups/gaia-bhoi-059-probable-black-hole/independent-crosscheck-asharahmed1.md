---
parent: gaia-bhoi-059-probable-black-hole
id: independent-crosscheck-asharahmed1
title: 'Independent cross-check: Gaia epoch-astrometry refit, HERMES R = 0.93, no X-ray/radio/blend, and the 2027 periastron test'
kind: follow-up
author: Ashar Ahmed Fazal (@asharahmed1)
date: '2026-12-13'
summary: 'A separate analysis agrees with this page: a blind refit of the Gaia DR4 epoch astrometry recovers the published orbit, DPAC''s HERMES RVs give R = 0.93 [0.80–1.10] (luminous companion needs ~3.9), and X-ray, radio and blend checks are clean.'
evidence:
- label: Data checked
  value: 'Gaia DR4 epoch astrometry (95 transits, bulk "Golden sample" files), epoch photometry and bh_two_body_orbit; the 14 HERMES RVs in Gaia Collaboration, Mazeh et al. 2026 (arXiv:2612.04279, Table 2); LAMOST RV of Qi et al. 2026; SDSS-V RV quoted by An et al. 2026; TESS (11 sectors); X-ray, radio and UV catalogues'
- label: Blind orbit refit
  value: 'P = 141.48 d, e = 0.35 [0.32–0.38], a0 = 0.441 [0.431–0.458] mas, i = 28° [26–33]; DR4: 141.57 d, 0.36, 0.440 mas, 27°. A period search with no DR4 input finds P = 141.3 d (Δχ² = 72)'
- label: Light test
  value: 'HERMES K = 28.5 ± 2.8 km/s against K_pred = 30.5 km/s: R = 0.93 ± 0.15 (DR4 orbit); joint astrometry + RV refit R = 0.93 [0.80–1.10], 2σ 0.70–1.35. Least-luminous luminous companion: R ≈ 3.9'
- label: Companion mass (if dark)
  value: '8.3 [7.7–8.8] M☉ from a0 for M1 = 4.2 [3.8–4.6] M☉ (isochrone; gravity mass 3.9 [2.7–5.7]); 7.3 M☉ from K alone'
- label: Clean checks
  value: 'no Gaia DR4 source within 10″, ipd_frac_multi_peak 0; no X-ray source (only RASS covers it: L_X ≲ 1e32 erg/s) and no radio source in the surveys covering it; no eclipse in TESS or Gaia photometry; Gaia epoch photometry shows nothing at P or P/2 (cannot test: dark model predicts 0.003 mmag)'
- label: Caveat
  value: 'One RV data set carries the light test. The LAMOST DR12 pipeline RV of the 2023-12-08 spectrum (−14.5 ± 2 km/s) differs by ~21 km/s from the value Qi et al. measured (−35.6), probably template mismatch at v sin i ≈ 330 km/s'
- label: 2027 test
  value: 'near periastron on 2027-09-23 a dark companion predicts about +5 km/s and the least-luminous luminous one about +127 km/s; dark minimum −55 km/s about 2027-07-10'
reproduce:
  command: python3 findings/followups/gaia-bhoi-059-probable-black-hole/code/independent-crosscheck-asharahmed1/recompute.py
  files:
  - path: findings/followups/gaia-bhoi-059-probable-black-hole/code/independent-crosscheck-asharahmed1/recompute.py
    label: K fit to the HERMES RVs with the DR4 orbit shape, R with a Monte Carlo range, companion masses, 2027 predictions (standard library only)
  - path: findings/followups/gaia-bhoi-059-probable-black-hole/code/independent-crosscheck-asharahmed1/dr4_orbit.csv
    label: Gaia DR4 bh_two_body_orbit row (exact archive values)
  - path: findings/followups/gaia-bhoi-059-probable-black-hole/code/independent-crosscheck-asharahmed1/rv_bhoi059.csv
    label: 14 HERMES RVs as published by the Gaia Collaboration, plus the LAMOST and SDSS-V epochs
  data_inputs: 'Gaia DR4 (ESA archive TAP; DR4 bulk epoch-astrometry files, range-read); arXiv:2612.04279 Table 2; arXiv:2612.09854; arXiv:2612.09953; TESS via MAST; VizieR/HEASARC catalogues'
plot:
  mode: phase
  x_label: Orbital phase from periastron (Gaia DR4 orbit, P = 141.6 d)
  y_label: Radial velocity (km/s)
  legend_pos: bottom-right
  series:
  - label: 'Luminous companion would need K = 120 km/s (R = 3.9)'
    color: '#d9541e'
    style: line
    dashed: true
    points:
    - [0.0, 126.5]
    - [0.008333333333333333, 124.2]
    - [0.016666666666666666, 120.2]
    - [0.025, 114.8]
    - [0.03333333333333333, 108.0]
    - [0.041666666666666664, 100.3]
    - [0.05, 91.6]
    - [0.058333333333333334, 82.4]
    - [0.06666666666666667, 72.8]
    - [0.075, 63.0]
    - [0.08333333333333333, 53.2]
    - [0.09166666666666666, 43.5]
    - [0.1, 34.0]
    - [0.10833333333333334, 24.8]
    - [0.11666666666666667, 15.9]
    - [0.125, 7.4]
    - [0.13333333333333333, -0.7]
    - [0.14166666666666666, -8.4]
    - [0.15, -15.7]
    - [0.15833333333333333, -22.5]
    - [0.16666666666666666, -29.0]
    - [0.175, -35.2]
    - [0.18333333333333332, -40.9]
    - [0.19166666666666668, -46.3]
    - [0.2, -51.4]
    - [0.20833333333333334, -56.2]
    - [0.21666666666666667, -60.7]
    - [0.225, -64.9]
    - [0.23333333333333334, -68.8]
    - [0.24166666666666667, -72.5]
    - [0.25, -75.9]
    - [0.25833333333333336, -79.2]
    - [0.26666666666666666, -82.2]
    - [0.275, -85.0]
    - [0.2833333333333333, -87.6]
    - [0.2916666666666667, -90.1]
    - [0.3, -92.4]
    - [0.30833333333333335, -94.5]
    - [0.31666666666666665, -96.5]
    - [0.325, -98.3]
    - [0.3333333333333333, -100.0]
    - [0.3416666666666667, -101.6]
    - [0.35, -103.0]
    - [0.35833333333333334, -104.3]
    - [0.36666666666666664, -105.5]
    - [0.375, -106.6]
    - [0.38333333333333336, -107.6]
    - [0.39166666666666666, -108.5]
    - [0.4, -109.2]
    - [0.4083333333333333, -109.9]
    - [0.4166666666666667, -110.5]
    - [0.425, -110.9]
    - [0.43333333333333335, -111.3]
    - [0.44166666666666665, -111.6]
    - [0.45, -111.8]
    - [0.4583333333333333, -112.0]
    - [0.4666666666666667, -112.0]
    - [0.475, -112.0]
    - [0.48333333333333334, -111.8]
    - [0.49166666666666664, -111.6]
    - [0.5, -111.3]
    - [0.5083333333333333, -110.9]
    - [0.5166666666666667, -110.5]
    - [0.525, -109.9]
    - [0.5333333333333333, -109.3]
    - [0.5416666666666666, -108.6]
    - [0.55, -107.8]
    - [0.5583333333333333, -106.9]
    - [0.5666666666666667, -105.9]
    - [0.575, -104.8]
    - [0.5833333333333334, -103.7]
    - [0.5916666666666667, -102.4]
    - [0.6, -101.1]
    - [0.6083333333333333, -99.6]
    - [0.6166666666666667, -98.1]
    - [0.625, -96.4]
    - [0.6333333333333333, -94.6]
    - [0.6416666666666667, -92.8]
    - [0.65, -90.8]
    - [0.6583333333333333, -88.7]
    - [0.6666666666666666, -86.4]
    - [0.675, -84.1]
    - [0.6833333333333333, -81.5]
    - [0.6916666666666667, -78.9]
    - [0.7, -76.1]
    - [0.7083333333333334, -73.1]
    - [0.7166666666666667, -70.0]
    - [0.725, -66.7]
    - [0.7333333333333333, -63.3]
    - [0.7416666666666667, -59.6]
    - [0.75, -55.8]
    - [0.7583333333333333, -51.7]
    - [0.7666666666666667, -47.4]
    - [0.775, -42.9]
    - [0.7833333333333333, -38.2]
    - [0.7916666666666666, -33.2]
    - [0.8, -27.9]
    - [0.8083333333333333, -22.3]
    - [0.8166666666666667, -16.5]
    - [0.825, -10.4]
    - [0.8333333333333334, -3.9]
    - [0.8416666666666667, 2.8]
    - [0.85, 9.9]
    - [0.8583333333333333, 17.3]
    - [0.8666666666666667, 25.0]
    - [0.875, 32.9]
    - [0.8833333333333333, 41.2]
    - [0.8916666666666667, 49.6]
    - [0.9, 58.3]
    - [0.9083333333333333, 67.0]
    - [0.9166666666666666, 75.7]
    - [0.925, 84.3]
    - [0.9333333333333333, 92.7]
    - [0.9416666666666667, 100.6]
    - [0.95, 107.8]
    - [0.9583333333333334, 114.3]
    - [0.9666666666666667, 119.6]
    - [0.975, 123.6]
    - [0.9833333333333333, 126.2]
    - [0.9916666666666667, 127.2]
    - [1.0, 126.5]
  - label: 'Dark companion from the photocentre orbit: K = 30.5 km/s'
    color: '#2563eb'
    style: line
    points:
    - [0.0, 6.1]
    - [0.008333333333333333, 5.5]
    - [0.016666666666666666, 4.5]
    - [0.025, 3.1]
    - [0.03333333333333333, 1.4]
    - [0.041666666666666664, -0.6]
    - [0.05, -2.8]
    - [0.058333333333333334, -5.1]
    - [0.06666666666666667, -7.6]
    - [0.075, -10.1]
    - [0.08333333333333333, -12.6]
    - [0.09166666666666666, -15.0]
    - [0.1, -17.5]
    - [0.10833333333333334, -19.8]
    - [0.11666666666666667, -22.1]
    - [0.125, -24.3]
    - [0.13333333333333333, -26.3]
    - [0.14166666666666666, -28.3]
    - [0.15, -30.1]
    - [0.15833333333333333, -31.9]
    - [0.16666666666666666, -33.6]
    - [0.175, -35.1]
    - [0.18333333333333332, -36.6]
    - [0.19166666666666668, -38.0]
    - [0.2, -39.3]
    - [0.20833333333333334, -40.5]
    - [0.21666666666666667, -41.6]
    - [0.225, -42.7]
    - [0.23333333333333334, -43.7]
    - [0.24166666666666667, -44.6]
    - [0.25, -45.5]
    - [0.25833333333333336, -46.3]
    - [0.26666666666666666, -47.1]
    - [0.275, -47.8]
    - [0.2833333333333333, -48.5]
    - [0.2916666666666667, -49.1]
    - [0.3, -49.7]
    - [0.30833333333333335, -50.3]
    - [0.31666666666666665, -50.8]
    - [0.325, -51.2]
    - [0.3333333333333333, -51.7]
    - [0.3416666666666667, -52.1]
    - [0.35, -52.4]
    - [0.35833333333333334, -52.8]
    - [0.36666666666666664, -53.1]
    - [0.375, -53.3]
    - [0.38333333333333336, -53.6]
    - [0.39166666666666666, -53.8]
    - [0.4, -54.0]
    - [0.4083333333333333, -54.2]
    - [0.4166666666666667, -54.3]
    - [0.425, -54.4]
    - [0.43333333333333335, -54.5]
    - [0.44166666666666665, -54.6]
    - [0.45, -54.7]
    - [0.4583333333333333, -54.7]
    - [0.4666666666666667, -54.7]
    - [0.475, -54.7]
    - [0.48333333333333334, -54.7]
    - [0.49166666666666664, -54.6]
    - [0.5, -54.5]
    - [0.5083333333333333, -54.4]
    - [0.5166666666666667, -54.3]
    - [0.525, -54.2]
    - [0.5333333333333333, -54.0]
    - [0.5416666666666666, -53.8]
    - [0.55, -53.6]
    - [0.5583333333333333, -53.4]
    - [0.5666666666666667, -53.2]
    - [0.575, -52.9]
    - [0.5833333333333334, -52.6]
    - [0.5916666666666667, -52.3]
    - [0.6, -51.9]
    - [0.6083333333333333, -51.6]
    - [0.6166666666666667, -51.2]
    - [0.625, -50.7]
    - [0.6333333333333333, -50.3]
    - [0.6416666666666667, -49.8]
    - [0.65, -49.3]
    - [0.6583333333333333, -48.8]
    - [0.6666666666666666, -48.2]
    - [0.675, -47.6]
    - [0.6833333333333333, -46.9]
    - [0.6916666666666667, -46.3]
    - [0.7, -45.6]
    - [0.7083333333333334, -44.8]
    - [0.7166666666666667, -44.0]
    - [0.725, -43.2]
    - [0.7333333333333333, -42.3]
    - [0.7416666666666667, -41.4]
    - [0.75, -40.4]
    - [0.7583333333333333, -39.3]
    - [0.7666666666666667, -38.2]
    - [0.775, -37.1]
    - [0.7833333333333333, -35.9]
    - [0.7916666666666666, -34.6]
    - [0.8, -33.3]
    - [0.8083333333333333, -31.8]
    - [0.8166666666666667, -30.4]
    - [0.825, -28.8]
    - [0.8333333333333334, -27.1]
    - [0.8416666666666667, -25.4]
    - [0.85, -23.6]
    - [0.8583333333333333, -21.7]
    - [0.8666666666666667, -19.8]
    - [0.875, -17.7]
    - [0.8833333333333333, -15.6]
    - [0.8916666666666667, -13.5]
    - [0.9, -11.3]
    - [0.9083333333333333, -9.1]
    - [0.9166666666666666, -6.8]
    - [0.925, -4.6]
    - [0.9333333333333333, -2.5]
    - [0.9416666666666667, -0.5]
    - [0.95, 1.4]
    - [0.9583333333333334, 3.0]
    - [0.9666666666666667, 4.4]
    - [0.975, 5.4]
    - [0.9833333333333333, 6.1]
    - [0.9916666666666667, 6.3]
    - [1.0, 6.1]
  - label: 'HERMES (Gaia Collaboration 2026, Table 2), ± 1σ'
    color: '#111111'
    style: points
    points:
    - [0.5208, -41.0, 5.1]
    - [0.521, -51.3, 4.9]
    - [0.5493, -47.7, 4.7]
    - [0.5563, -56.0, 4.6]
    - [0.5633, -62.5, 6.3]
    - [0.9447, 8.3, 4.6]
    - [0.0283, -9.1, 4.0]
    - [0.0782, -14.7, 4.6]
    - [0.1137, -19.4, 4.0]
    - [0.114, -14.9, 3.7]
    - [0.1494, -32.6, 3.6]
    - [0.1991, -40.6, 3.2]
    - [0.2058, -43.7, 4.1]
    - [0.206, -44.2, 4.0]
  - label: 'LAMOST 2023-12-08 (Qi et al. 2026)'
    color: '#0e9f6e'
    style: points
    points:
    - [0.216, -35.6, 5.8]
  - label: 'SDSS-V 2024-12 (An et al. 2026; date approximate)'
    color: '#7c3aed'
    style: points
    points:
    - [0.7829, -27.2, 6.6]
---

## Findings

I analysed Gaia-BHOI-059 separately, as part of a look at all 29 "uncertain" Gaia DR4 black-hole candidates, and reached the same answer by partly different routes. Varun Mathur's line-by-line HERMES amplitude here and Ricardo Pinho's scorecard (with its own epoch-astrometry refit) came first. This follow-up is offered as independent agreement, plus a few checks I did not see on the page.

- **The orbit holds up without DPAC's solution.** A circular-orbit period search on the raw DR4 epoch abscissae, with no DR4 orbit input, finds P = 141.3 d. A full Keplerian refit gives P = 141.48 d, e = 0.35, a0 = 0.441 mas and i = 28°, all matching DR4.
- **The light test uses the published HERMES velocities rather than a re-measurement.** I fitted the 14 RVs in DPAC's own Table 2, with the orbit shape fixed, and got K = 28.5 ± 2.8 km/s. Against K_pred = 30.5 km/s that gives R = 0.93 ± 0.15. A joint fit with the epoch astrometry gives 0.93 [0.80–1.10]. This agrees with K = 28.5 ± 1.5 from the He I lines on this page. Only the (ω+180°, Ω+180°) branch of the astrometric orbit fits the velocities. That is the usual ambiguity of astrometry alone, not a tension.
- **A luminous companion would be obvious.** Any coeval star or inner pair heavy enough would be several times brighter than a B6 V star and would need R ≈ 3.9.
- **No blend, X-ray or radio source.** There is no Gaia DR4 neighbour within 10″ and the blend flags are 0. There is no X-ray source in 2RXS, RASS BSC/FSC, 4XMM-DR13, CSC 2.0 or 2SXPS. Only RASS covers the position (L_X ≲ 1 × 10³² erg/s at 1.86 kpc; eRASS1 does not cover this half of the sky). There is no radio source in the surveys that cover it (among NVSS, VLASS, WENSS, TGSS and LoTSS).
- **TESS pulsation timing is inconclusive.** TESS (11 sectors) shows the SPB g modes noted on this page (1.079, 0.616 and 1.306 c/d). Pulsation timing gives a time-delay scale s = 2.9 ± 2.6, where dark = 1 and luminous = 3.9. That does not constrain the orbit size, because intrinsic phase noise dominates.
- **One caveat for whoever observes next.** The LAMOST DR12 pipeline RV for the 2023-12-08 spectrum is −14.5 ± 2 km/s, while Qi et al. measured −35.6 from the same spectrum. The dark orbit predicts about −41. The pipeline value is probably template-limited at v sin i ≈ 330 km/s, but this deserves a look.
- **2027 test.** Periastron passages fall on 2027-05-05 and about 2027-09-23. Near the September periastron a dark companion predicts about +5 km/s and the least-luminous luminous companion about +127 km/s. Twelve to fifteen spectra at R ≥ 20 000, May–September 2027 and dense within ±10 d of September 23, would pin K to about ±2 km/s with e and ω free.
- Measured by Ashar Ahmed Fazal, with Claude (Anthropic) as AI research assistant. Agreement between two AI-assisted analyses is not independent confirmation. The HERMES spectra are the common input.
