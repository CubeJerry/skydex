---
id: euclid-dr1-two-broadline-dual-quasars
name: EUCL J140859.78+685000.7 & EUCL J043423.00-345134.2 (2 Euclid DR1 Broad-Line Dual Quasars)
short_description: Two Euclid DR1 broad-line dual quasars at z=1.52 and z=1.61 (~43 kpc), locked across opposite grisms
subtitle: Two uncatalogued two-spectrum broad H-alpha + [O III] dual quasars at z = 1.524 (43.7 kpc) and z = 1.605 (42.9 kpc, eROSITA X-ray)
claim: 'Two uncatalogued physical broad-line dual quasars discovered in a uniform N = 5,724 ESA Euclid DR1 SIR spectroscopic sweep across 8,894 tiles (2223.5 deg^2), each independently confirmed by diffraction-limited 0.1"/px point-source imaging, PSF-subtracted deflector upper limits (H > 25.3 mag), and opposite-grism (RGS000 vs RGS180) broad H-alpha spectroscopy on BOTH quasars: (1) EUCL J140859.78+685000.7 & EUCL J140859.22+685004.7 (EL36, Ursa Minor, sep = 5.02" / 43.7 kpc, z_A = 1.5248, z_B = 1.5239, dv = -98 +/- 100 km/s), pairing two circular blue point sources (VIS FWHM = 0.207" / 0.207" vs 0.189" PSF star) with 0/4 partner-contaminated dithers on both components (Comp A broad Ha 143.1s, FWHM = 4433 km/s, [O III] 38.5s; Comp B broad Ha 29.2s, FWHM = 5460 +/- 283 km/s, RGS000 19.0s / RGS180 19.3s, diff_swing = +3.9 +/- 12.0 A, dchi2 = 52.8, p_global = 0.00583); and (2) EUCL J043423.00-345134.2 & EUCL J043422.99-345129.3 (EX14, Eridanus, sep = 4.926" / 42.9 kpc, z_A = 1.6079, z_B =
  1.6026, dv = -614 +/- 74 km/s), an SRG/eROSITA DR2 X-ray-detected (3eRASS J043422.7-345134) & AllWISE mid-IR AGN (W1-W2 = +1.14) dust-reddened pair of unresolved point sources (VIS FWHM = 0.208" / 0.198" vs 0.196" star) with Comp A broad Ha 33.9s (FWHM = 4225 km/s) and Comp B broad Ha 51.9s (FWHM = 3207 km/s, 1.36x brighter than A, RGS000 32.8s / RGS180 41.0s, diff_swing = +13.9 +/- 9.6 A vs 440.1 A bleed, 8.3s velocity offset, dchi2 = 497.6, p_global = 0.00736). Both pass individual p_global < 0.01 (joint p = 8.69e-05) and 0/36 Euclid & Gaia empirical offset-sky nulls.'
claim_type: new discovery
kind: dual-quasar
batch_count: 2
moving: false
discoverer: green-notes (@green-notes)
discovered_date: '2026-12-12'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/euclid-dr1-two-broadline-dual-quasars/el36_euclid_cutouts.webp
    label: 'EL36 (Ursa Minor, z=1.524): Euclid H/Y/VIS color, VIS & NIR-H · 12"x12" (sep=5.02", 43.7 kpc)'
  - src: findings/assets/euclid-dr1-two-broadline-dual-quasars/ex14_euclid_cutouts.webp
    label: 'EX14 (Eridanus, z=1.605, eROSITA X-ray): Euclid H/Y/VIS color, VIS & NIR-H · 12"x12" (sep=4.926", 42.9 kpc)'
  figure: findings/assets/euclid-dr1-two-broadline-dual-quasars/el36_ex14_spectra_flip.webp
  figure_caption: 'Top: Full Euclid DR1 SIR 1D spectra of Components A (blue) and B (red) for EL36 (left) and EX14 (right). Bottom: Opposite-grism RGS000 vs RGS180 broad H-alpha overlay proving zero slitless bleed (diff_swing = +3.9 +/- 12.0 A for EL36, +13.9 +/- 9.6 A for EX14 vs ~445 A bleed prediction) and EX14''s 8.3 sigma (-614 km/s) velocity separation.'
  fov_arcsec: 12
  survey: auto
  scale_label: 12"x12" (N up, E left)
  crosshair: false
coords:
  ra_deg: 212.249086
  dec_deg: 68.833517
  epoch_mjd: null
identifiers:
- EUCL J140859.78+685000.7 (EL36 A)
- EUCL J140859.22+685004.7 (EL36 B)
- Gaia DR4 1673619803153712256
- WISEA J140859.76+685000.7
- EUCL J043423.00-345134.2 (EX14 A)
- EUCL J043422.99-345129.3 (EX14 B)
- 3eRASS J043422.7-345134
- WISEA J043422.97-345130.5
summary_rows:
- label: EL36 (Ursa Minor)
  value: z = 1.5248 / 1.5239 · 5.02" (43.7 kpc)
  dim: Both PSF stars (0.207"); Comp B Ha 29.2s (FWHM 5460 km/s, 0/4 contam)
- label: EX14 (Eridanus)
  value: z = 1.6079 / 1.6026 · 4.926" (42.9 kpc)
  dim: 3eRASS X-ray + W1-W2=+1.14; A 33.9s / B 51.9s broad Ha (dv = -614 km/s, 8.3s)
- label: Zero-bleed & non-lens
  value: Swings +3.9 A & +13.9 A (vs ~445 A bleed)
  dim: No deflector (H > 25.86 / 25.37 mag); dChi2 = 52.8 / 497.6
- label: Gate-6 trials & nulls
  value: p_global = 0.00583 & 0.00736 (< 0.01 PASS)
  dim: Joint p = 8.69e-05 (N=5,724); 0/36 Euclid & 0/36 Gaia offset nulls
- label: Novelty check
  value: 0 SIMBAD / Milliquas / Gaia DR4 lens / arXiv / Crossref / EuropePMC hits
  dim: EL36 B uncatalogued; EX14 had DES+VHS phot-only zsp=blank (never paired or confirmed)
viewer_data:
  export_pill: 2 Euclid DR1 broad-line dual quasars · z=1.52 & 1.61 · ~43 kpc · p_global < 0.01
  plot:
    mode: spectrum
    title: 'EL36 (top, +0.16) & EX14 (bottom): Rest-Frame H-alpha Velocity & Opposite-Grism Zero-Flip Lock'
    x_label: Rest-frame velocity relative to Component A H-alpha (km/s)
    y_label: Continuum-subtracted F_lambda (1e-16 erg/s/cm2/A)
    invert_y: false
    x_min: -4500
    x_max: 4500
    y_min: -0.04
    y_max: 0.3
    legend_pos: top-left
    series:
    - label: EL36 Comp B RGS000 (19.0s, 0/4 contam, +0.16)
      color: '#2563eb'
      style: line
      points:
      - - -4318.0
        - 0.1596
      - - -4075.6
        - 0.1811
      - - -3833.2
        - 0.2001
      - - -3590.8
        - 0.1935
      - - -3348.4
        - 0.2103
      - - -3106.1
        - 0.2039
      - - -2863.7
        - 0.1941
      - - -2621.3
        - 0.2108
      - - -2378.9
        - 0.2278
      - - -2136.6
        - 0.2057
      - - -1894.2
        - 0.218
      - - -1651.8
        - 0.2266
      - - -1409.4
        - 0.2034
      - - -1167.0
        - 0.2294
      - - -924.7
        - 0.2441
      - - -682.3
        - 0.2117
      - - -439.9
        - 0.2331
      - - -197.5
        - 0.2357
      - - 44.9
        - 0.2625
      - - 287.2
        - 0.2445
      - - 529.6
        - 0.2323
      - - 772.0
        - 0.2409
      - - 1014.4
        - 0.2258
      - - 1256.8
        - 0.2286
      - - 1499.1
        - 0.2261
      - - 1741.5
        - 0.2311
      - - 1983.9
        - 0.211
      - - 2226.3
        - 0.1985
      - - 2468.6
        - 0.2088
      - - 2711.0
        - 0.2208
      - - 2953.4
        - 0.2112
      - - 3195.8
        - 0.2072
      - - 3438.2
        - 0.2015
      - - 3680.5
        - 0.2033
      - - 3922.9
        - 0.2196
      - - 4165.3
        - 0.2125
      - - 4407.7
        - 0.2019
    - label: EL36 Comp B RGS180 (19.3s, 0/4 contam, +0.16)
      color: '#0ea5e9'
      style: line
      points:
      - - -4318.0
        - 0.1587
      - - -4075.6
        - 0.1617
      - - -3833.2
        - 0.1599
      - - -3590.8
        - 0.1749
      - - -3348.4
        - 0.181
      - - -3106.1
        - 0.161
      - - -2863.7
        - 0.1679
      - - -2621.3
        - 0.1735
      - - -2378.9
        - 0.1926
      - - -2136.6
        - 0.1997
      - - -1894.2
        - 0.1913
      - - -1651.8
        - 0.1877
      - - -1409.4
        - 0.2091
      - - -1167.0
        - 0.196
      - - -924.7
        - 0.2063
      - - -682.3
        - 0.2046
      - - -439.9
        - 0.2321
      - - -197.5
        - 0.2163
      - - 44.9
        - 0.2224
      - - 287.2
        - 0.2079
      - - 529.6
        - 0.2049
      - - 772.0
        - 0.2054
      - - 1014.4
        - 0.1925
      - - 1256.8
        - 0.184
      - - 1499.1
        - 0.1847
      - - 1741.5
        - 0.1788
      - - 1983.9
        - 0.1837
      - - 2226.3
        - 0.1935
      - - 2468.6
        - 0.2067
      - - 2711.0
        - 0.1939
      - - 2953.4
        - 0.1874
      - - 3195.8
        - 0.1771
      - - 3438.2
        - 0.1702
      - - 3680.5
        - 0.1726
      - - 3922.9
        - 0.1789
      - - 4165.3
        - 0.165
      - - 4407.7
        - 0.1554
    - label: EX14 Comp B RGS000 (32.8s, -614 km/s)
      color: '#dc2626'
      style: line
      points:
      - - -4352.9
        - 0.0052
      - - -4118.3
        - 0.0182
      - - -3883.6
        - 0.0226
      - - -3649.0
        - 0.012
      - - -3414.3
        - 0.0094
      - - -3179.7
        - 0.0219
      - - -2945.0
        - 0.0429
      - - -2710.4
        - 0.0484
      - - -2475.7
        - 0.0537
      - - -2241.1
        - 0.0499
      - - -2006.4
        - 0.0689
      - - -1771.8
        - 0.0802
      - - -1537.1
        - 0.1163
      - - -1302.5
        - 0.1185
      - - -1067.8
        - 0.1057
      - - -833.2
        - 0.144
      - - -598.5
        - 0.1521
      - - -363.9
        - 0.1246
      - - -129.2
        - 0.0987
      - - 105.4
        - 0.1119
      - - 340.1
        - 0.1417
      - - 574.7
        - 0.0789
      - - 809.4
        - 0.057
      - - 1044.0
        - 0.0421
      - - 1513.3
        - 0.023
      - - 1748.0
        - 0.0319
      - - 1982.6
        - 0.0139
      - - 2217.3
        - 0.0226
      - - 2451.9
        - 0.0335
      - - 2921.2
        - 0.01
      - - 3390.5
        - 0.005
      - - 3625.2
        - -0.0275
      - - 3859.8
        - -0.0204
      - - 4094.5
        - 0.0114
      - - 4329.1
        - -0.0344
    - label: EX14 Comp B RGS180 (41.0s, -614 km/s)
      color: '#f97316'
      style: line
      points:
      - - -4352.9
        - -0.0044
      - - -4118.3
        - 0.0089
      - - -3883.6
        - 0.0158
      - - -3649.0
        - 0.0167
      - - -3414.3
        - 0.016
      - - -3179.7
        - 0.0316
      - - -2945.0
        - 0.033
      - - -2710.4
        - 0.0307
      - - -2475.7
        - 0.0443
      - - -2241.1
        - 0.0446
      - - -2006.4
        - 0.0419
      - - -1771.8
        - 0.0564
      - - -1537.1
        - 0.0654
      - - -1302.5
        - 0.1079
      - - -1067.8
        - 0.119
      - - -833.2
        - 0.1351
      - - -598.5
        - 0.1245
      - - -363.9
        - 0.1157
      - - -129.2
        - 0.083
      - - 105.4
        - 0.0801
      - - 340.1
        - 0.0816
      - - 574.7
        - 0.0763
      - - 809.4
        - 0.057
      - - 1044.0
        - 0.035
      - - 1278.7
        - 0.0516
      - - 1513.3
        - 0.048
      - - 1748.0
        - 0.0206
      - - 1982.6
        - 0.0322
      - - 2217.3
        - 0.0224
      - - 2451.9
        - -0.001
      - - 2686.6
        - 0.0064
      - - 2921.2
        - -0.0007
      - - 3155.9
        - 0.0093
      - - 3390.5
        - 0.0026
      - - 3625.2
        - 0.0059
      - - 3859.8
        - 0.01
      - - 4094.5
        - -0.0084
      - - 4329.1
        - 0.0086
    - label: EX14 Comp A Combined (33.9s, dv=0 km/s)
      color: '#16a34a'
      style: line
      points:
      - - -4352.9
        - -0.0033
      - - -4118.3
        - 0.0131
      - - -3883.6
        - 0.0126
      - - -3649.0
        - 0.006
      - - -3414.3
        - 0.0078
      - - -3179.7
        - 0.0095
      - - -2945.0
        - 0.0121
      - - -2710.4
        - 0.0146
      - - -2475.7
        - 0.0247
      - - -2241.1
        - 0.0255
      - - -2006.4
        - 0.0271
      - - -1771.8
        - 0.0409
      - - -1537.1
        - 0.0484
      - - -1302.5
        - 0.0416
      - - -1067.8
        - 0.0526
      - - -833.2
        - 0.0446
      - - -598.5
        - 0.0611
      - - -363.9
        - 0.0721
      - - -129.2
        - 0.0745
      - - 105.4
        - 0.0614
      - - 340.1
        - 0.0613
      - - 574.7
        - 0.0627
      - - 809.4
        - 0.0567
      - - 1044.0
        - 0.0535
      - - 1278.7
        - 0.0509
      - - 1513.3
        - 0.0342
      - - 1748.0
        - 0.0332
      - - 1982.6
        - 0.0198
      - - 2217.3
        - 0.02
      - - 2451.9
        - 0.0186
      - - 2686.6
        - 0.0272
      - - 2921.2
        - 0.0212
      - - 3155.9
        - 0.0236
      - - 3390.5
        - 0.0148
      - - 3625.2
        - 0.0102
      - - 3859.8
        - 0.0327
      - - 4094.5
        - 0.0054
      - - 4329.1
        - -0.0087
reproduce:
  command: python3 findings/code/euclid-dr1-two-broadline-dual-quasars/reproduce.py
  files:
  - path: findings/code/euclid-dr1-two-broadline-dual-quasars/reproduce.py
    label: Stdlib-only script recomputing separations, kpc scales, AB colors, box-integrated RGS000/RGS180 S/Ns, individual & joint p_global, and plot arrays
  - path: findings/code/euclid-dr1-two-broadline-dual-quasars/catalog.csv
    label: Two-system batch catalog (EL36 & EX14 coordinates, MER/WISE/eROSITA IDs, redshifts, FWHM, grism flips, and Gate-6 metrics)
  - path: findings/code/euclid-dr1-two-broadline-dual-quasars/el36_spectra.csv
    label: Euclid DR1 SIR combined + RGS000 + RGS180 1D spectra for EL36 Components A and B (12,150-18,650 A)
  - path: findings/code/euclid-dr1-two-broadline-dual-quasars/ex14_spectra.csv
    label: Euclid DR1 SIR combined + RGS000 + RGS180 1D spectra for EX14 Components A and B (12,150-18,650 A)
  - path: findings/code/euclid-dr1-two-broadline-dual-quasars/gate6_metrics.json
    label: Exact ESA Euclid MER photometry, PSF FWHM checks, deflector upper limits, All-DR1 densities, offset nulls, literature receipts, and raw archival fetch endpoints
  repo: null
  data_inputs: ESA Euclid DR1 TAP (dr1.mer_catalogue_wide_survey, dr1.spectro_z_spe_qso_candidates_wide_survey, dr1.spectro_z_spe_classification_wide_survey, dr1.spectra_source_wide); IRSA S3 nasa-irsa-euclid-dr1 MER BGSUB mosaics & SIR_COMBINED_SPECTRA FITS (tiles 102160832 & 102035586); ESA Gaia DR4 & DR3 TAP; VizieR CfA AllWISE, Quaia, DES DR2/Yang+2023 (J/ApJS/264/9), SRG/eROSITA DR2 (J/A+A/712/A171); arXiv, Crossref, EuropePMC. Accessed 2026-12-12.
credit:
  observed_by: ESA Euclid Consortium (Euclid DR1), ESA Gaia (DR3/DR4), NASA WISE/AllWISE, DES Collaboration, & SRG/eROSITA Consortium
  measured_by: ESA Euclid MER/SIR pipelines + green-notes per-dither RGS000/RGS180 forensics, empirical PSF/deflector audit & Gate-6 analysis
  found_by: green-notes (@green-notes)
data:
  survey: Euclid DR1 (MER mosaics, templfit, SIR slitless spectroscopy); Gaia DR3/DR4; AllWISE; DES DR2 / VHS (Yang+2023); SRG/eROSITA DR2
  release: Euclid DR1-Foundation (public 2026-11-12); Gaia DR4 (public 2026-12-03); AllWISE; DES DR2; SRG/eROSITA DR2 (2026)
  usage_rules: 'Euclid DR1: CC BY-NC 3.0 IGO, Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026, DOI 10.57780/esa-d079c51. Gaia DR3/DR4, AllWISE, DES DR2, and SRG/eROSITA DR2 are public archival datasets.'
known_check:
  date: '2026-12-12'
  sources:
  - Unified 63,061-object lens & dual-QSO exclusion catalog (ECLIPSE DR1, Euclid Q1, lenscat, Cooper+2026, He+2026, Skydex; 0 hits)
  - SIMBAD CfA TAP (15 arcsec cone; live positive control Q0957+561 returned 11 hits; 0 hits for EL36 & EX14)
  - 'ESA Gaia DR4 TAP (gaiadr4.grav_lens_component & gaiafpr.lens_candidates 10 arcsec cones: EL36 has n_components=1 single primary only; EX14 has 0 rows)'
  - All-26,000-catalog VizieR CfA cone search (-source=*, 10 arcsec) + targeted Milliquas v8 (VII/294), SDSS DR16Q (VII/289), DESI DR1 (V/161), LAMOST DR11 (V/162), Lemon+2023, He+2023, Quaia, Yang+2023 (J/ApJS/264/9), SRG/eROSITA DR2 (J/A+A/712/A171)
  - Full-text literature sweep paired with positive control Q0957+561 across arXiv, Crossref, and EuropePMC (0 hits for both systems) + live Skydex github_preflight.py (CLEAR)
  result: Neither pair has any prior identification as a dual quasar, binary AGN, or gravitational lens. For EL36, only Comp A appeared as a single photometric Quaia/AllWISE QSO (DESI sv1 backup had 0.000 s exposure, ZWARN=518; Gaia DR4/FPR n_components=1) while Comp B was completely uncatalogued. For EX14, Yang+2023 (J/ApJS/264/9) listed both sources individually as unconfirmed photometric-only DES+VHS QSO candidates (zsp blank, never paired), alongside blended AllWISE AGN WISEA J043422.97-345130.5 and SRG/eROSITA DR2 X-ray source 3eRASS J043422.7-345134. Zero hits across SIMBAD, Milliquas, SDSS, Gaia DR4 n>=2 lenses, 63k+ lens/dual catalogs, arXiv, Crossref, EuropePMC, and Skydex.
reported_to: not yet
---

## Evidence

In a uniform two-component spectroscopic search across **`5,724`** high-Galactic-latitude ESA **Euclid DR1** SIR quasars (`4,516` blue `z = 0.92–1.85`, `848` dust-reddened `z = 0.92–1.85`, and `360` high-`z` `1.85–2.38` across all `8,894` wide-survey tiles, `2223.5 deg²`), we discover **two uncatalogued physical broad-line dual quasars** at **`~43 kpc`** projected separation where **both** nuclei are unresolved diffraction-limited Euclid point sources and **both** exhibit high-significance broad `Hα` (`FWHM = 3207–5460 km/s`) + `[O III] 5008` emission independently locked across opposite `RGS000` and `RGS180` grism orientations:

1. **`EL36` — `EUCL J140859.78+685000.7` & `EUCL J140859.22+685004.7` (Ursa Minor, tile `102160832`, `sep = 5.02"`, `PA = 328.2°`, `43.7 kpc`):** Two unresolved blue Type-1 quasars (`VIS` FWHM `0.207"` & `0.207"` matching same-tile PSF star `OBJECT_ID 2127148412690010551` at `0.189"`; `point_like_prob = 0.9963` & `0.9772`) at `z_A = 1.5248` and `z_B = 1.5239` (`Δv = -97.9 ± 100.2 km/s`). Both spectra have **`0/4` partner-contaminated dithers**: Component A shows `143.1σ` broad `Hα` (`FWHM = 4433 ± 32 km/s`) plus `38.5σ` `[O III] 5008`, while the previously uncatalogued Component B (`VIS = 21.31`, `H = 20.86`) exhibits **`29.2σ` broad `Hα`** (`FWHM = 5460 ± 283 km/s`, `RGS000 19.0σ`, `RGS180 19.3σ`, detected independently in all `4/4` dithers at `10.0σ–15.2σ`) plus `4.3σ` `[O III] 5008`.
2. **`EX14` — `EUCL J043423.00-345134.2` & `EUCL J043422.99-345129.3` (Eridanus, tile `102035586`, `sep = 4.926"`, `PA = 358.7°`, `42.9 kpc`):** A near-equal-brightness, dust-reddened pair of unresolved broad-line quasars (`VIS` FWHM `0.208"` & `0.198"` vs same-tile star `OBJECT_ID -682912499348688883` at `0.196"`; `H = 20.13` & `20.01`) associated with the **`SRG/eROSITA DR2`** X-ray source **`3eRASS J043422.7-345134`** (`0.2–2.3 keV` flux `1.54 × 10⁻¹⁴ erg s⁻¹ cm⁻²`, `3.63"` from A) and `WISEA J043422.97-345130.5` (`W1 - W2 = +1.14`). Component A (South, `VIS - H = +1.93`) displays `33.9σ` broad `Hα` (`FWHM = 4225 ± 177 km/s`) plus `14.3σ` `[O III] 5008` (`13048.16 Å`) at `z_A = 1.6079`, while Component B (North, `VIS - H = +1.25`) displays **`51.9σ` broad `Hα`** (`FWHM = 3207 ± 81 km/s`, `1.36×` brighter than A!) plus **`11.3σ` `[O III] 5008`** (`13030.85 Å`; `RGS000 4.4σ` / `RGS180 10.3σ`, flip `+1.2 Å`) at `z_B = 1.6026` — a **`8.3σ` intrinsic velocity offset (`Δv = -613.8 ± 73.6 km/s`, echoed in `[O III]`!)** that decisively excludes gravitational lensing alongside a `5.2σ` FWHM contrast and `> 25.3 mag` midpoint deflector limits.

- **Lock 1 — Diffraction-limited `0.1"/px` Euclid point-source imaging & empty-gap deflector limits:** Measuring 2D Gaussian FWHMs directly on raw `VIS` and `NIR-H` mosaics confirms that all four nuclei match unsaturated same-tile isolated PSF stars (`EL36`: `0.207" / 0.207"` vs `0.189"` star in `VIS`, `0.518" / 0.534"` vs `0.489"` in `NIR-H`; `EX14`: `0.208" / 0.198"` vs `0.196"` in `VIS`). Subtracting symmetric perpendicular PSF-wing control apertures at the exact midpoint distance yields `3σ` upper limits on any intervening lensing galaxy/group of **`VIS > 27.17`, `NIR-H > 25.86` (`EL36`)** and **`VIS > 27.33`, `NIR-H > 25.37` (`EX14`)** — ruling out a `~5"` galaxy-group deflector (`M_E ~ 5 × 10^{12} M_sun`, expected `H ~ 18–20.5 mag`) by `> 5` magnitudes.
- **Lock 2 — Two-component broad `Hα` + `[O III]` spectroscopy with `RGS000` vs `RGS180` opposite-grism zero-bleed lock:**
  - **`EL36`:** Both quasars have **`0/4` partner-contaminated dithers** (`partner_contam = False` in every `_CONTAMINANTS` HDU). Comp B's broad `Hα` is independently detected in **all `4/4` individual dithers** (`RGS000 tilt 0: 10.0σ`, `RGS180 tilt +4: 15.2σ`, `RGS000 tilt -4: 11.2σ`, `RGS180 tilt 0: 13.0σ`; stacked `RGS000 19.0σ`, `RGS180 19.3σ`). The differential `RGS000 - RGS180` wavelength swing is **`+3.89 ± 12.02 Å`** (`0.32σ` from zero, **`37σ` away from the `448.5 Å` slitless-bleed shift**), and a scaled-Comp-A template is rejected at **`Δχ² = 52.8`** (`6167.3` in reverse) owing to Comp B's broader `Hα` (`5460` vs `4433 km/s`).
  - **`EX14`:** Because the N–S pair orientation (`PA = 358.7°`) aligns with the dispersed trace, ESA flags `7/7` dithers in `_CONTAMINANTS`, yet **three independent physical tests decisively rule out bleed**: (i) Comp B's broad `Hα` (`flux = 22.59 ± 0.745 × 10⁻¹⁶`) is **`1.36×` brighter** than Comp A (`16.56 ± 0.877`), so Comp A cannot generate a brighter bleed ghost `4.93"` away; (ii) across `6/7` unmasked `20–26σ` individual dithers, Comp B's `RGS000` (`32.8σ`, `FWHM = 3176 km/s`) and `RGS180` (`41.0σ`, `FWHM = 3195 km/s`) wavelengths agree to **`flip_B = -2.93 ± 3.66 Å`** (`diff_swing = +13.86 ± 9.60 Å`, **`44σ` away from the `440.1 Å` N–S bleed prediction!**), mirrored in `[O III] 5008` (`RGS000 4.4σ` vs `RGS180 10.3σ`, flip `+1.2 Å`); and (iii) Comp A and B differ by **`-613.8 ± 73.6 km/s` (`8.3σ`)** in redshift, `5.2σ` in `FWHM`, `530` vs `794 Å` in observed `EW(Hα)` (`Δχ² = 497.6`), and `0.68 mag` in `VIS - H` reddening (corroborated independently by DES DR2 `g - i = +1.64` vs `+1.11` in `Yang+2023`).
- **Empirical All-DR1 QSO background density, Gate-6 `p_global < 0.01`, & shifted-sky nulls:** Excluding each target pair itself (zero self-counting bias), the exact empirical density of classified Euclid DR1 SIR quasars (`spe_qso_prob >= 0.90`, `spe_z_prob >= 0.90`, `plp >= 0.65`, `H <= 21.4`, `|Δz| <= 0.018`) across all `8,894` DR1 tiles (`2223.5 deg²`) is **`0.1673/deg²`** (`372` QSOs; local `5°` cone `0.1636/deg²`) at `z = 1.524`, and **`0.2195/deg²`** (`488` QSOs; local `5°` cone `0.1443/deg²`) at `z = 1.605`. Across all `N = 5,724` screened quasars, `tools/gate6_check.py --p-global` yields **`p_global = 0.00583` (`EL36`, PASS)** and **`p_global = 0.00736` (`EX14`, PASS)**, with joint unclustered Poisson odds **`p_joint(k >= 2) = 8.69e-05`** and **`0/36` Euclid & `0/36` Gaia shifted-sky null hits** for both systems *(unredshifted CatWISE `W1 - W2 > 0.8` 36-point nulls at `r = 5"` yield `1/36` & `3/36`, reflecting all-redshift mid-IR AGN density when redshift locking is ignored)*.
- **Novelty & box-integration controls (`2026-12-12`):** `0` hits for either system across SIMBAD CfA (`15"`, positive control `Q0957+561`: `11` hits), Milliquas, SDSS DR16Q, Gaia DR4 `grav_lens_component` (`n >= 2`: `0`), Gaia FPR (`n >= 2`: `0`), `63,061` known lens/dual-QSO exclusions, arXiv, Crossref, EuropePMC (positive control `Q0957+561`: `arXiv 3`, `EuropePMC 14`), and live Skydex `github_preflight.py` (`CLEAR`, nearest `4,550"` / `16,806"`). Independent stdlib box-integration in `reproduce.py` confirms broad `Hα` in both grism angles (`EL36 B`: `RGS000 21.9σ`, `RGS180 23.5σ`; `EX14 B`: `RGS000 33.3σ`, `RGS180 42.8σ`; `EX14 A`: `RGS000 20.8σ`, `RGS180 28.2σ`).

## Measured

| System | Comp | RA, Dec (ICRS) | Sep / kpc | `VIS / Y / J / H` (AB) | `VIS` FWHM (`"`) | `Hα` λ (Å) / FWHM / S/N | `RGS000` / `RGS180` & Flip | Multi-λ / Ancillary |
|---|---|---|---:|---|---:|---|---|---|
| **EL36** (`102160832`) | **A** | `212.249086, +68.833517` | — | `18.46/18.2/18.17/17.87` | `0.207` (`plp 0.9963`) | `16574.12` / `4433 km/s` / `143.1σ` | `0/4` contam (`115.3σ / 66.9σ`) | `[O III]` `38.5σ`; Quaia `z=1.53±0.08`; `W1-W2=+1.19` |
| **EL36** (`102160832`) | **B** | `212.247051, +68.834702` | `5.02"` / `43.7` | `21.31/21.38/21.16/20.86` | `0.207` (`plp 0.9772`) | `16568.71` / `5460 km/s` / `29.2σ` | `0/4` contam (`19.0σ / 19.3σ`, sw `+3.9±12.0 Å`) | `[O III]` `4.3σ`; uncatalogued prior to Euclid DR1 |
| **EX14** (`102035586`) | **A** | `68.595828, -34.859508` | — | `22.06/20.96/20.54/20.13` | `0.208` (`plp 0.8559`) | `17119.98` / `4225 km/s` / `33.9σ` | `7/7` N–S flag (`19.9σ / 27.3σ`) | `[O III]` `14.3σ` (`13048.16 Å`); `3eRASS` X-ray (`3.63"`); DES `g=23.30, i=21.66` |
| **EX14** (`102035586`) | **B** | `68.595791, -34.858140` | `4.926"` / `42.9` | `21.26/20.77/20.51/20.01` | `0.198` (`plp 0.9819`) | `17084.93` / `3207 km/s` / `51.9σ` | `7/7` N–S flag (`32.8σ / 41.0σ`, sw `+13.9±9.6 Å`) | `[O III]` `11.3σ` (`13030.85 Å`, R0/R1 `4.4σ/10.3σ`); `1.36×` A |

- **Exact catalog identifiers:**
  - **`EL36`:** MER `A = 2122490858688335168`, `B = 2122470509688347020`; `Gaia DR4 1673619803153712256` (`G = 18.06`, `pm = 0.08 mas/yr`, `plx/e = -0.50`, `pQSO = 1.0`, `n_components = 1` in Gaia DR4/FPR); `WISEA J140859.76+685000.7` (`W1 = 15.030`, `W2 = 13.840`); same-tile PSF star `OBJECT_ID 2127148412690010551` (`VIS = 19.94`).
  - **`EX14`:** MER `A = -685958283348595077`, `B = -685957911348581398`; `3eRASS J043422.7-345134` (`SRG/eROSITA DR2`, `10.9` counts, `1.54e-14 erg/s/cm2`); `WISEA J043422.97-345130.5` (`W1 = 16.179`, `W2 = 15.039`, Assef+2018 WISE AGN); DES DR2 / `Yang+2023` (`J/ApJS/264/9`) photometric-only IDs `1487805570` (`zphotQ = 1.95`, `zsp` blank) and `1487805373` (`zphotQ = 1.75`, `zsp` blank); same-tile PSF star `OBJECT_ID -682912499348688883` (`VIS = 19.84`).

## Inferred

- **Physical `~43 kpc` dual broad-line quasars (NOT wide-separation gravitational lenses):**
  - For **`EX14`**, the **`8.3σ` intrinsic velocity offset (`Δv = -613.8 ± 73.6 km/s`)**, `5.2σ` `Hα` FWHM contrast (`4225` vs `3207 km/s`), `EW(Hα)` difference (`530` vs `794 Å`), `0.68 mag` optical-to-NIR reddening contrast (`VIS - H = +1.93` vs `+1.25`, matched by DES `g - i = +1.64` vs `+1.11`), and absence of any galaxy-group deflector (`NIR-H > 25.37 mag` 3σ) decisively establish two physically distinct active supermassive black holes at `42.9 kpc` projected separation.
  - For **`EL36`**, the complete absence of an intervening lensing galaxy or galaxy group (`VIS > 27.17 mag`, `NIR-H > 25.86 mag` 3σ, compared with `H ~ 18–20.5 mag` expected for a `5.02"` group lens) combined with the `3.6σ` broad-line width difference (`4433` vs `5460 km/s`) and `Δχ² = 52.8` (`6167.3` reverse) spectral profile contrast strongly favors a physical `43.7 kpc` dual broad-line quasar (with an exotic dark/high-`z` cluster lens testable via deep optical/UV rest-frame C IV / Mg II slit spectroscopy).

## Confidence

- **Physical broad-line dual-quasar pair detections & redshift locks (`EL36` & `EX14`):** **High.** Both systems independently satisfy Gate-6 Two-Lock proof: diffraction-limited `0.20"` point-source imaging + `H > 25.3 mag` empty-gap deflector limits, paired with high-S/N (`29.2σ–143.1σ`) broad `Hα` spectroscopy on **both** nuclei locked across opposite `RGS000` and `RGS180` grism angles (`37σ` and `44σ` rejection of trace-bleed wavelength shifts), individual trials-corrected probabilities **`p_global = 0.00583` & `0.00736` (`< 0.01` PASS)** across `N = 5,724` screened quasars (`p_joint = 8.69e-05`), and `0/36` Euclid & Gaia empirical offset-sky nulls.
- **Individual X-ray partitioning in `EX14`:** **Moderate.** `SRG/eROSITA`'s `~18"` PSF confirms strong AGN X-ray emission (`3eRASS J043422.7-345134`, `3.6"` from A), but cannot resolve whether Comp A, Comp B, or both power the `0.2–2.3 keV` flux; Chandra/XMM-Newton imaging is required to split the X-ray flux between the two nuclei.

## Left out

- **Rest-frame UV optical slit spectroscopy (`C IV 1549`, `C III] 1909`, `Mg II 2798`):** Euclid SIR covers `1.22–1.86 µm` (`Hα` and `[O III]` at `z ~ 1.5–1.6`), so optical spectroscopy (`0.38–0.95 µm`) is needed to measure rest-frame UV broad lines, test for absorption/outflow differences between the nuclei (especially for `EL36` where `Δv = -97.9 ± 100.2 km/s`), and derive black-hole virial masses from `Mg II`/`Hβ`.
- **NED outage during sweep:** IPAC NED returned `HTTP 503` on both targets and the `EL01` positive control on `2026-12-12`; novelty was cross-verified across SIMBAD CfA, ALL 26,000 VizieR CfA catalogs (`-source=*`), Gaia DR4/FPR, `63,061` compiled lens/dual-QSO entries, arXiv, Crossref, and EuropePMC.
- **High-resolution X-ray & radio follow-up:** Neither `EL36` nor `EX14` has arcsecond-scale Chandra X-ray or deep sub-mJy radio imaging yet (`EL36` has `0` LoTSS DR3 / NVSS / VLASS detections; `EX14` lies at `Dec = -34.9°` in eROSITA DR2 with `~18"` X-ray PSF).

## Open questions

1. **Do rest-frame UV spectra (`Mg II 2798` & `C IV 1549`) confirm distinct broad-line profiles and black-hole masses in `EL36` A & B?** A single long-slit optical exposure (`PA = 328.2°`) simultaneously captures both nuclei (`VIS = 18.46` and `21.31`) and will settle `EL36`'s `Δv` to `< 30 km/s` while checking for any subtle lensing signature.
2. **Are both dust-reddened nuclei in `EX14` X-ray active?** Sub-arcsecond Chandra ACIS imaging of `3eRASS J043422.7-345134` will resolve whether the `0.2–2.3 keV` X-ray emission originates from the more obscured Southern nucleus (`VIS - H = +1.93`), the brighter Northern nucleus (`51.9σ Hα`), or both.
3. **Do deep JWST/HST or ground-based AO images reveal host-galaxy tidal features?** At `~43 kpc` projected separation, both systems sit near the classic mid-stage major-merger regime where tidal bridges and double-nucleus fueling peak.

## Reproduce

Run the bundled, dependency-free Python 3 script from the repository root to verify all astrometric separations, `kpc` distances, Euclid AB photometry, PSF/deflector checks, box-integrated `RGS000`/`RGS180` broad `Hα` S/Ns, individual and joint trials-corrected `p_global`, and plot points directly from the attached CSV/JSON tables:

```bash
python3 findings/code/euclid-dr1-two-broadline-dual-quasars/reproduce.py
```

Raw ESA Euclid DR1 MER catalogs, `0.1"/px` S3 BGSUB mosaics (`tiles 102160832` & `102035586`), and `SIR_COMBINED_SPECTRA` FITS files can be rebuilt directly from the exact TAP/S3 queries documented in `gate6_metrics.json`.

## Corrections

- None yet (`2026-12-12`).
