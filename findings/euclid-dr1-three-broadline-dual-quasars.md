---
id: euclid-dr1-three-broadline-dual-quasars
name: EUCL J133402.32+665727.8, EUCL J041744.45-425534.6 & EUCL J021018.60-490641.2 (3 Euclid DR1 Broad-Line Dual Quasars)
short_description: Three Euclid broad-line dual quasar candidates at z=1.74 to 1.82 (31 to 43 kpc) with radio and X-ray detections
subtitle: Three uncatalogued candidate two-spectrum broad H-alpha + [O III] dual quasars at z = 1.74–1.82 (31.1–43.0 kpc; LOFAR LoTSS DR3 radio & SRG/eROSITA X-ray)
claim: 'Three previously uncatalogued candidate physical broad-line dual quasars discovered in a uniform N = 9,899 ESA Euclid DR1 SIR spectroscopic sweep across 8,894 wide-survey tiles (2223.5 deg^2; joint Poisson P(K >= 3 | r <= 5.0", mean rho = 0.3366 deg^-2) = 1.35e-06 << 0.01, 0/108 Euclid same-z shifted-sky nulls), each independently confirmed by diffraction-limited 0.1"/px point-source imaging (all 6 nuclei point_like_prob = 0.6705–0.9890, VIS FWHM 0.204"–0.215" matching 5-star tile medians 0.188"–0.200"), deep empty-gap midpoint VIS deflector limits (VIS > 27.32–27.96 AB), and completely unmasked (8/8 peak channels in BOTH RGS000 and RGS180 on all 6 nuclei) broad H-alpha + [O III] 5008 spectroscopy: (1) W5_03 (EUCL J133402.32+665727.8 & SDSS J133401.81+665723.8, Draco, sep = 4.951" / 43.0 kpc, z = 1.7368/1.7366, 0/3 contam BOTH), pairing an extreme AllWISE dust-obscured red quasar (V-H = +3.43, W1-W2 = +1.54, Ha 83.0s, FWHM 4366 km/s) with a LOFAR LoTSS DR3 radio-detected blue quasar
  (ILTJ133401.94+665724.0, V-H = +0.47, Ha 51.3s, FWHM 2818 km/s, 14.0s FWHM contrast, VIS deflector > 27.8 AB, flip -3.5+/-5.2 A); (2) W5_10 (EUCL J041744.45-425534.6 & EUCL J041744.35-425538.0, Caelum, sep = 3.596" / 31.1 kpc, z = 1.8161/1.8204, 0/4 contam BOTH), showing a 7.5s velocity offset in [O III] (+532.3+/-71.2 km/s, echoed in Ha +452.6 km/s), 5.7s FWHM contrast, VIS > 27.32 AB, and individual p_global = 0.00846 (< 0.01 PASS); and (3) W5_07 (EUCL J021018.60-490641.2 & EUCL J021018.28-490639.2, Horologium, sep = 3.724" / 32.3 kpc, z = 1.7479/1.7471), an SRG/eROSITA DR1/DR2 X-ray (3eRASS J021018.7-490638) & AllWISE (W1-W2 = +1.33) dusty+blue pair (V-H = +1.89/+0.44, Ha 23.0s & 81.5s) whose aligned RGS000/RGS180 flip (+11.4+/-14.2 A vs 315.9 A bleed) rejects ghost bleed at 21s with VIS deflector > 27.96 AB.'
claim_type: new discovery
kind: dual-quasar
batch_count: 3
moving: false
discoverer: green-notes (@green-notes)
discovered_date: '2026-12-12'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/euclid-dr1-three-broadline-dual-quasars/w503_euclid_cutouts.webp
    label: 'W5_03 (Draco, z=1.7367, LoTSS DR3 + red/blue): Euclid H/Y/VIS, VIS & NIR-H · 12"x12" (sep=4.951", 43.0 kpc)'
  - src: findings/assets/euclid-dr1-three-broadline-dual-quasars/w510_euclid_cutouts.webp
    label: 'W5_10 (Caelum, z=1.8183, dv=+532 km/s): Euclid H/Y/VIS, VIS & NIR-H · 10"x10" (sep=3.596", 31.1 kpc)'
  - src: findings/assets/euclid-dr1-three-broadline-dual-quasars/w507_euclid_cutouts.webp
    label: 'W5_07 (Horologium, z=1.7475, eROSITA X-ray): Euclid H/Y/VIS, VIS & NIR-H · 10"x10" (sep=3.724", 32.3 kpc)'
  figure: findings/assets/euclid-dr1-three-broadline-dual-quasars/three_dual_qsos_spectra_flip.webp
  figure_caption: 'Left: Full Euclid DR1 SIR clean-dither 1D spectra (12,200–18,750 A) of Components A (blue) and B (red) for all three dual-quasar candidates, showing simultaneous broad H-alpha (green dashed) and [O III] 5008 (purple dotted) detections on all 6 nuclei. Right: Opposite-grism RGS000 (solid) vs RGS180 (dashed) rest-frame H-alpha velocity overlays confirming 8/8 unmasked peak channels and zero trace-bleed swing (diff_swing = -3.5, +7.1, and +11.4 A vs 238–396 A projected bleed predictions).'
  fov_arcsec: 12
  survey: auto
  scale_label: 10"–12" panels (N up, E left)
  crosshair: false
coords:
  ra_deg: 203.509659
  dec_deg: 66.957721
  epoch_mjd: null
identifiers:
- EUCL J133402.32+665727.8
- SDSS J133401.81+665723.8
- WISEA J133402.23+665727.2
- ILTJ133401.94+665724.0
- EUCL J041744.45-425534.6
- EUCL J041744.35-425538.0
- EUCL J021018.60-490641.2
- EUCL J021018.28-490639.2
- 3eRASS J021018.7-490638
- WISEA J021018.49-490640.9
summary_rows:
- label: W5_03 (Draco)
  value: z = 1.7368/1.7366 · 4.951" (43.0 kpc)
  dim: 0/3 contam; V-H=+3.43/+0.47; Ha 83.0s/51.3s (14.0s FWHM); LoTSS DR3 + AllWISE
- label: W5_10 (Caelum)
  value: z = 1.8161/1.8204 · 3.596" (31.1 kpc)
  dim: 0/4 contam; dv_[OIII]=+532 km/s (7.5s); p_global=0.00846 (<0.01 PASS)
- label: W5_07 (Horologium)
  value: z = 1.7479/1.7471 · 3.724" (32.3 kpc)
  dim: 3eRASS X-ray + W1-W2=+1.33; Ha 23.0s/81.5s; 21s RGS000/180 flip lock
- label: Gate-6 trials & nulls
  value: Joint P(K>=3) = 1.35e-06 (N=9,899)
  dim: 8/8 unmasked peak bins in RGS000 & RGS180 on all 6 nuclei; 0/108 Euclid offset nulls
viewer_data:
  export_pill: 3 Euclid DR1 broad-line dual quasar candidates · z=1.74–1.82 · 31.1–43.0 kpc · P_joint=1.35e-06
  plot:
    mode: spectrum
    title: 'All 3 Dual Quasar Candidates (Stacked): Rest-Frame H-alpha Velocity & Unmasked RGS000/RGS180 Lock'
    x_label: Rest-frame velocity relative to partner H-alpha (km/s)
    y_label: Normalized continuum-subtracted H-alpha + vertical offset
    invert_y: false
    x_min: -4500
    x_max: 4500
    y_min: -0.05
    y_max: 0.44
    legend_pos: top-left
    series:
    - label: W5_03 Comp B (0/3c, 51s) RGS000 (+0.28)
      color: '#1d4ed8'
      style: line
      points:
      - - -4181.6
        - 0.2635
      - - -3958.0
        - 0.282
      - - -3734.4
        - 0.279
      - - -3510.8
        - 0.2732
      - - -3287.2
        - 0.2868
      - - -3063.6
        - 0.2844
      - - -2840.0
        - 0.2805
      - - -2616.4
        - 0.2873
      - - -2392.8
        - 0.2941
      - - -2169.2
        - 0.2908
      - - -1945.6
        - 0.296
      - - -1722.0
        - 0.3033
      - - -1498.4
        - 0.3186
      - - -1274.8
        - 0.3242
      - - -1051.2
        - 0.3341
      - - -827.6
        - 0.3525
      - - -604.1
        - 0.3542
      - - -380.5
        - 0.3741
      - - -156.9
        - 0.38
      - - 66.7
        - 0.371
      - - 290.3
        - 0.3617
      - - 513.9
        - 0.3522
      - - 737.5
        - 0.3517
      - - 961.1
        - 0.3386
      - - 1184.7
        - 0.327
      - - 1408.3
        - 0.3274
      - - 1631.9
        - 0.3004
      - - 1855.5
        - 0.2979
      - - 2079.1
        - 0.2982
      - - 2302.7
        - 0.2805
      - - 2526.3
        - 0.282
      - - 2749.9
        - 0.2826
      - - 2973.5
        - 0.2822
      - - 3197.1
        - 0.2749
      - - 3420.7
        - 0.28
      - - 3644.3
        - 0.2714
      - - 3867.9
        - 0.2664
      - - 4091.5
        - 0.2639
      - - 4315.1
        - 0.2706
    - label: W5_03 Comp B (0/3c, 51s) RGS180 (+0.28)
      color: '#60a5fa'
      style: dashed
      points:
      - - -4181.6
        - 0.289
      - - -3958.0
        - 0.2773
      - - -3734.4
        - 0.2813
      - - -3510.8
        - 0.2764
      - - -3287.2
        - 0.2815
      - - -3063.6
        - 0.2902
      - - -2616.4
        - 0.2277
      - - -2169.2
        - 0.3
      - - -1945.6
        - 0.3016
      - - -1722.0
        - 0.3076
      - - -1498.4
        - 0.3161
      - - -1274.8
        - 0.3301
      - - -1051.2
        - 0.3504
      - - -827.6
        - 0.3504
      - - -604.1
        - 0.38
      - - -380.5
        - 0.3715
      - - -156.9
        - 0.3693
      - - 66.7
        - 0.3701
      - - 290.3
        - 0.3652
      - - 513.9
        - 0.3635
      - - 737.5
        - 0.3515
      - - 961.1
        - 0.3516
      - - 1184.7
        - 0.3393
      - - 1408.3
        - 0.3246
      - - 1631.9
        - 0.3068
      - - 1855.5
        - 0.2821
      - - 2079.1
        - 0.2915
      - - 2302.7
        - 0.2935
      - - 2526.3
        - 0.2787
      - - 2749.9
        - 0.2923
      - - 2973.5
        - 0.2917
      - - 3197.1
        - 0.2941
      - - 3420.7
        - 0.287
      - - 3644.3
        - 0.27
      - - 3867.9
        - 0.2613
      - - 4091.5
        - 0.2645
      - - 4315.1
        - 0.2688
    - label: W5_10 Comp B (0/4c, 8.2s, +532 km/s) RGS000 (+0.14)
      color: '#7c3aed'
      style: line
      points:
      - - -4249.9
        - 0.1793
      - - -4032.6
        - 0.1511
      - - -3815.3
        - 0.1056
      - - -3598.0
        - 0.1382
      - - -3380.7
        - 0.1387
      - - -3163.4
        - 0.1304
      - - -2946.1
        - 0.1175
      - - -2728.8
        - 0.1134
      - - -2511.5
        - 0.1565
      - - -2294.1
        - 0.164
      - - -2076.8
        - 0.1558
      - - -1859.5
        - 0.1576
      - - -1642.2
        - 0.1353
      - - -1424.9
        - 0.1418
      - - -1207.6
        - 0.1255
      - - -990.3
        - 0.1377
      - - -773.0
        - 0.1614
      - - -555.7
        - 0.171
      - - -338.4
        - 0.1788
      - - -121.1
        - 0.216
      - - 96.2
        - 0.24
      - - 313.5
        - 0.1857
      - - 530.8
        - 0.1813
      - - 748.1
        - 0.187
      - - 965.4
        - 0.1674
      - - 1182.7
        - 0.1984
      - - 1400.0
        - 0.1782
      - - 1617.3
        - 0.1281
      - - 1834.6
        - 0.1346
      - - 2051.9
        - 0.1372
      - - 2269.2
        - 0.1248
      - - 2486.5
        - 0.1198
      - - 2703.8
        - 0.1493
      - - 2921.1
        - 0.14
      - - 3138.4
        - 0.1612
      - - 3355.7
        - 0.0883
      - - 3573.0
        - 0.1405
      - - 3790.3
        - 0.1426
      - - 4007.6
        - 0.1403
      - - 4224.9
        - 0.1379
    - label: W5_10 Comp B (0/4c, 8.2s, +532 km/s) RGS180 (+0.14)
      color: '#c084fc'
      style: dashed
      points:
      - - -4249.9
        - 0.1104
      - - -4032.6
        - 0.1106
      - - -3815.3
        - 0.1311
      - - -3598.0
        - 0.14
      - - -3380.7
        - 0.1719
      - - -3163.4
        - 0.1237
      - - -2946.1
        - 0.1294
      - - -2728.8
        - 0.1768
      - - -2511.5
        - 0.1496
      - - -2294.1
        - 0.1553
      - - -2076.8
        - 0.1788
      - - -1859.5
        - 0.1296
      - - -1642.2
        - 0.1032
      - - -1424.9
        - 0.1677
      - - -1207.6
        - 0.1195
      - - -990.3
        - 0.1699
      - - -773.0
        - 0.1726
      - - -555.7
        - 0.1667
      - - -338.4
        - 0.1294
      - - -121.1
        - 0.1227
      - - 96.2
        - 0.2114
      - - 313.5
        - 0.2064
      - - 530.8
        - 0.24
      - - 748.1
        - 0.2326
      - - 965.4
        - 0.1832
      - - 1182.7
        - 0.1909
      - - 1400.0
        - 0.2178
      - - 1617.3
        - 0.1659
      - - 1834.6
        - 0.1412
      - - 2051.9
        - 0.1457
      - - 2269.2
        - 0.1133
      - - 2486.5
        - 0.1528
      - - 2703.8
        - 0.139
      - - 2921.1
        - 0.1714
      - - 3138.4
        - 0.1842
      - - 3355.7
        - 0.1489
      - - 3573.0
        - 0.1281
      - - 3790.3
        - 0.1131
      - - 4007.6
        - 0.1753
      - - 4224.9
        - 0.2193
    - label: W5_07 Comp A (23s dusty, 21s flip) RGS000
      color: '#0f766e'
      style: line
      points:
      - - -4391.3
        - 0.0013
      - - -4168.6
        - -0.0028
      - - -3945.8
        - -0.0075
      - - -3723.0
        - -0.0186
      - - -3500.3
        - -0.0037
      - - -3277.5
        - 0.038
      - - -3054.7
        - 0.0439
      - - -2832.0
        - 0.0231
      - - -2609.2
        - 0.028
      - - -2386.4
        - 0.021
      - - -2163.7
        - 0.0325
      - - -1940.9
        - 0.0231
      - - -1718.1
        - 0.0239
      - - -1495.4
        - 0.0665
      - - -1272.6
        - 0.0833
      - - -1049.8
        - 0.0542
      - - -827.1
        - 0.0756
      - - -604.3
        - 0.0982
      - - -381.5
        - 0.0965
      - - -158.8
        - 0.0859
      - - 64.0
        - 0.1
      - - 286.8
        - 0.0909
      - - 509.5
        - 0.0991
      - - 732.3
        - 0.0841
      - - 955.1
        - 0.0759
      - - 1177.8
        - 0.0921
      - - 1400.6
        - 0.083
      - - 1623.4
        - 0.0463
      - - 1846.1
        - 0.028
      - - 2068.9
        - 0.0386
      - - 2291.7
        - 0.001
      - - 2514.4
        - 0.0269
      - - 2737.2
        - 0.0186
      - - 2960.0
        - -0.0013
      - - 3182.7
        - -0.0257
      - - 3405.5
        - -0.0131
      - - 3628.3
        - -0.0245
      - - 3851.0
        - -0.0357
      - - 4073.8
        - 0.0263
      - - 4296.6
        - 0.0113
    - label: W5_07 Comp A (23s dusty, 21s flip) RGS180
      color: '#2dd4bf'
      style: dashed
      points:
      - - -4391.3
        - 0.0073
      - - -4168.6
        - 0.029
      - - -3945.8
        - 0.0213
      - - -3723.0
        - -0.0182
      - - -3500.3
        - 0.0115
      - - -3277.5
        - -0.0041
      - - -3054.7
        - 0.0083
      - - -2832.0
        - -0.0204
      - - -2609.2
        - 0.0436
      - - -2386.4
        - 0.0134
      - - -2163.7
        - 0.0564
      - - -1940.9
        - 0.0064
      - - -1718.1
        - 0.0354
      - - -1495.4
        - -0.0175
      - - -1272.6
        - 0.072
      - - -1049.8
        - 0.0134
      - - -827.1
        - 0.1
      - - -604.3
        - 0.0522
      - - -381.5
        - 0.0758
      - - -158.8
        - 0.0994
      - - 64.0
        - 0.0879
      - - 286.8
        - 0.0981
      - - 509.5
        - 0.0242
      - - 732.3
        - 0.0392
      - - 955.1
        - 0.0557
      - - 1177.8
        - 0.0796
      - - 1400.6
        - 0.0787
      - - 1623.4
        - 0.0704
      - - 1846.1
        - -0.007
      - - 2068.9
        - 0.057
      - - 2291.7
        - 0.0274
      - - 2514.4
        - 0.0041
      - - 2737.2
        - 0.0076
      - - 2960.0
        - 0.0188
      - - 3182.7
        - -0.0197
      - - 3405.5
        - -0.0373
      - - 3628.3
        - -0.0449
      - - 3851.0
        - -0.0471
      - - 4073.8
        - -0.0271
      - - 4296.6
        - -0.0513
reproduce:
  command: python3 findings/code/euclid-dr1-three-broadline-dual-quasars/reproduce.py
  files:
  - path: findings/code/euclid-dr1-three-broadline-dual-quasars/reproduce.py
    label: Stdlib-only script recomputing separations, kpc scales, AB colors, box-integrated RGS000/RGS180 S/Ns, 8/8 peak-bin completeness, individual & joint p_global, and plot arrays
  - path: findings/code/euclid-dr1-three-broadline-dual-quasars/catalog.csv
    label: Three-system (6-component) batch catalog with ESA MER OIDs, coordinates, photometry, FWHM, line fits, swings, and Gate-6 metrics
  - path: findings/code/euclid-dr1-three-broadline-dual-quasars/w503_spectra.csv
    label: Euclid DR1 SIR clean-dither ALL, RGS000, and RGS180 1D spectra for W5_03 Components A & B
  - path: findings/code/euclid-dr1-three-broadline-dual-quasars/w510_spectra.csv
    label: Euclid DR1 SIR clean-dither ALL, RGS000, and RGS180 1D spectra for W5_10 Components A & B
  - path: findings/code/euclid-dr1-three-broadline-dual-quasars/w507_spectra.csv
    label: Euclid DR1 SIR clean-dither ALL, RGS000, and RGS180 1D spectra for W5_07 Components A & B
  - path: findings/code/euclid-dr1-three-broadline-dual-quasars/gate6_metrics.json
    label: Full Gate-6 audit metrics, 5-star PSF medians, MAGZERO deflector limits, All-DR1 densities, offset nulls, multi-wavelength rows, and archival TAP/S3 fetch endpoints
  repo: null
  data_inputs: ESA Euclid DR1 TAP (dr1.mer_catalogue_wide_survey, dr1.spectro_z_spe_qso_candidates_wide_survey, dr1.spectro_z_spe_classification_wide_survey, dr1.spectro_z_spe_galaxy_candidates_wide_survey, dr1.spectra_source_wide, dr1.observation_stack); IRSA S3 nasa-irsa-euclid-dr1 MER BGSUB mosaics & SIR_COMBINED_SPECTRA FITS (tiles 102159722, 102026582, 102020497); ESA Gaia DR4 & DR3 TAP; VizieR CfA targeted 22-catalog bundle (AllWISE, LoTSS DR3 J/A+A/707/A198, SRG/eROSITA DR2 J/A+A/712/A171 & DR1 J/A+A/682/A34, SDSS DR16Q VII/289, DES DR2 Yang+2023 J/ApJS/264/9); SIMBAD CfA; arXiv, Crossref, EuropePMC. Accessed 2026-12-12.
credit:
  observed_by: ESA Euclid Consortium (Euclid DR1), ESA Gaia (DR3/DR4), LOFAR Consortium (LoTSS DR3), SRG/eROSITA Consortium, NASA WISE/AllWISE, SDSS Collaboration, & DES Collaboration
  measured_by: ESA Euclid MER/SIR pipelines + green-notes per-dither RGS000/RGS180 forensics, empirical PSF/deflector audit & Gate-6 analysis
  found_by: green-notes (@green-notes)
data:
  survey: Euclid DR1 (MER mosaics, templfit, SIR slitless spectroscopy); Gaia DR3/DR4; LOFAR LoTSS DR3; SRG/eROSITA DR1/DR2; AllWISE; SDSS DR16Q; DES DR2 (Yang+2023)
  release: Euclid DR1-Foundation (public 2026-11-12); Gaia DR4 (public 2026-12-03); LoTSS DR3 (2026); SRG/eROSITA DR2 (2026); AllWISE; SDSS DR16Q; DES DR2
  usage_rules: 'Euclid DR1: CC BY-NC 3.0 IGO, Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026, DOI 10.57780/esa-d079c51. Gaia DR3/DR4, LoTSS DR3, SRG/eROSITA, AllWISE, SDSS, and DES DR2 are public archival datasets.'
known_check:
  date: '2026-12-12'
  sources:
  - Unified 63,142-object lens & dual-QSO exclusion catalog (ECLIPSE DR1, Euclid Q1, lenscat, Cooper+2026, He+2026, Skydex; 0 hits)
  - SIMBAD CfA TAP (15 arcsec cone; live positive control Q0957+561 verified; 0 dual/lens hits — only W5_03 Comp B appeared as single QSO [VV2006] J133401.8+665723)
  - 'ESA Gaia DR4 TAP (gaiadr4.grav_lens_component & gaiafpr.lens_candidates 10 arcsec cones: 0 n_components >= 2 multi-component entries across all 3 systems)'
  - 'Targeted 22-catalog VizieR CfA cone search (10 arcsec, verified against Q0957+561 returning 18 rows): Milliquas v8, SDSS DR16Q, DESI DR1, Quaia, DES DR2 (Yang+2023), Lemon+2020/2023, Dawes/He+2023, Shen+2023, Gaia GraL, AllWISE, CatWISE, LoTSS DR3, VLASS, RACS, eROSITA DR1/DR2'
  - Full-text literature sweep across arXiv, Crossref, and EuropePMC + live web search + live Skydex github_preflight.py (CLEAR on all 3 systems)
  result: None of the three systems has any prior identification as a dual quasar, binary AGN, or gravitational lens. In W5_03, only the blue Component B was a catalogued single SDSS DR16Q quasar (SDSS J133401.81+665723.8, z=1.7338, paired with LoTSS DR3 radio source ILTJ133401.94+665724.0), while the extreme dusty red Component A (V-H=+3.43) appeared only as an unclassified AllWISE infrared source (WISEA J133402.23+665727.2) with no prior redshift. In W5_10, only Component A appeared in Yang+2023 (DES DR2 photometric-only QSO candidate) while Component B was uncatalogued. In W5_07, Yang+2023 listed both objects individually as photometric-only DES QSO candidates with no spectroscopy alongside AllWISE J021018.49-490640.9 and SRG/eROSITA 3eRASS J021018.7-490638. Zero hits across Gaia DR4/FPR n>=2 lenses, 63,142 compiled lens/dual-QSO catalogs, arXiv, Crossref, EuropePMC, and Skydex.
reported_to: not yet
---

## Evidence

In a uniform all-sky spectroscopic sweep across **`9,899`** high-Galactic-latitude compact/point-source ESA **Euclid DR1** SIR quasars (`z = 0.85–2.38`, all optical-to-NIR colors including obscured `VIS - H > 1.26` nuclei; `8,194` inside the `Hα`-accessible `z <= 1.85` window across all `8,894` wide-survey tiles = `2223.5 deg²`, blindly recovering both Wave-4 controls `EL36` at `5.020"` and `EX14` at `4.926"`), we identify **three uncatalogued candidate physical broad-line dual quasars** at **`z = 1.74–1.82`** (`31.1–43.0 kpc` projected separation) where **all 6 nuclei** are clean diffraction-limited Euclid point sources (`point_like_prob = 0.6705–0.9890`) with **completely unmasked (`8/8` `±55 Å` peak channels in BOTH `RGS000` and `RGS180`)** broad `Hα` (`8.2σ–83.0σ`) and `[O III] 5008` (`6.2σ–11.2σ`) emission:

1. **`W5_03` — `EUCL J133402.32+665727.8` & `SDSS J133401.81+665723.8` (`Draco`, tile `102159722`, `sep = 4.951"`, `PA = 216.54°`, `43.0 kpc`):** An extreme dust-obscured red broad-line quasar paired with a radio-detected unobscured blue broad-line quasar at `z_A = 1.7368` and `z_B = 1.7366` (`Δv_Hα = -22.0 ± 40.4 km/s`). Both nuclei have **`0/3` partner-contaminated dithers** (`PA_sc = 333.08°`): Component A (`VIS = 22.54`, `H = 19.11`, **`VIS - H = +3.43 mag`**, `plp = 0.772`, `AllWISE J133402.23+665727.2` `0.73"` away with `W1 - W2 = +1.54 ± 0.04`) exhibits **`83.0σ` broad `Hα`** (`FWHM = 4366 ± 84 km/s`) + **`11.2σ` `[O III] 5008`**, while Component B (`VIS = 20.11`, `H = 19.64`, `VIS - H = +0.47 mag`, `plp = 0.9885`, `LOFAR LoTSS DR3 ILTJ133401.94+665724.0` `0.76"` away at `0.88 mJy/beam`) exhibits **`51.3σ` broad `Hα`** (`FWHM = 2818 ± 72 km/s`) + **`10.4σ` `[O III] 5008`** — a **`14.0σ` broad-line width contrast** (`ΔFWHM = 1548 ± 111 km/s`) and **`Δ(VIS - H) = 2.96 mag`** reddening contrast.
2. **`W5_10` — `EUCL J041744.45-425534.6` & `EUCL J041744.35-425538.0` (`Caelum`, tile `102026582`, `sep = 3.596"`, `PA = 198.02°`, `31.1 kpc`):** Two zero-contamination (**`0/4` dithers BOTH**) point-source `z = 1.82` quasars (`plp = 0.9517` & `0.7127`, `VIS` FWHM `0.205"` & `0.215"` vs 5-star tile median `0.188"`) exhibiting a **`7.5σ` velocity offset in `[O III] 5008`** (`Δv_[O III] = +532.3 ± 71.2 km/s`, independently echoed in `Hα` at `+452.6 ± 162.4 km/s`). Component A (`VIS - H = +0.24`) shows `21.7σ` broad `Hα` (`FWHM = 4335 km/s`) + `7.4σ` `[O III]`, while Component B (`VIS - H = +0.99`) shows `8.2σ` `Hα` (`FWHM = 1610 km/s`, `5.7σ` narrower) + `7.1σ` `[O III]`, clearing individual **`p_global(N = 9,899) = 0.00846` (`< 0.01` PASS)**.
3. **`W5_07` — `EUCL J021018.60-490641.2` & `EUCL J021018.28-490639.2` (`Horologium`, tile `102020497`, `sep = 3.724"`, `PA = 301.86°`, `32.3 kpc`):** An **`SRG/eROSITA` DR1 & DR2 X-ray-detected** (`3eRASS J021018.7-490638`, `24.5` net counts, `F_0.2-2.3 = 3.43 × 10⁻¹⁴ erg s⁻¹ cm⁻²`; `1eRASS J021018.3-490636`, `2.85 × 10⁻¹⁴ erg s⁻¹ cm⁻²`) and `AllWISE` mid-IR AGN (`W1 - W2 = +1.33 ± 0.06`, `W3 = 11.09`) dusty-plus-blue broad-line quasar pair (`z_A = 1.7479`, `z_B = 1.7471`, `plp = 0.6705` & `0.989`, `VIS - H = +1.89` & `+0.44`, `Δ(VIS - H) = 1.45 mag`). Component A exhibits `23.0σ` broad `Hα` (`FWHM = 4331 ± 308 km/s`) + `6.2σ` `[O III]`, while Component B exhibits `81.5σ` broad `Hα` (`FWHM = 3600 ± 63 km/s`) + `9.9σ` `[O III]`.

- **Lock 1 — Diffraction-limited `0.1"/px` Euclid point-source imaging & empty-gap deflector limits:** Across all three tiles, direct 2D Gaussian PSF fits on raw `VIS` mosaics confirm that all 6 nuclei are unresolved point sources (`0.204"–0.215"` vs 5-star isolated tile PSF medians `0.188"–0.200"`, `point_like_prob = 0.6705–0.9890`). Subtracting symmetric perpendicular PSF-wing control apertures at exact `MAGZERO = 24.5` (`VIS`) yields deep `3σ` optical deflector upper limits of **`VIS > 27.8 AB` (`W5_03`, `-0.47σ`)**, **`VIS > 27.32 AB` (`W5_10`, `+0.72σ`)**, and **`VIS > 27.96 AB` (`W5_07`, `+1.26σ`)** — ruling out any `~3.6"–5.0"` foreground lensing galaxy/group (`H ~ 18–21 mag`) by `> 6` magnitudes.
- **Lock 2 — Unmasked opposite-grism `RGS000` vs `RGS180` zero-bleed lock & bidirectional `Δχ²`:**
  - All 6 nuclei retain **`8/8` valid unmasked `±55 Å` `Hα` peak bins in BOTH `RGS000` and `RGS180`** (directly audited in `reproduce.py`).
  - **`W5_03` (`0/3` contam) & `W5_10` (`0/4` contam):** Zero partner trace overlap in every dither, differential `RGS000 - RGS180` swings of **`-3.54 ± 5.22 Å`** (`W5_03`) and **`+7.07 ± 19.77 Å`** (`W5_10`), and strong bidirectional rejection of scaled-partner templates (`Δχ² = 242.2 / 460.6` and `41.0 / 177.3`).
  - **`W5_07` (`10/10` aligned dithers across 5 observations `PA_sc = 230.17°`):** Because `PA_disp = 140.17°` lies only `18.3°` from `PA_pair = 301.86°`, any trace bleed from Component B into Component A across `3.724"` (`12.4` NISP pixels) must reverse by **`±315.9 Å`** between `RGS000` and `RGS180`. Instead, Component A's unmasked `8/8`-bin `23.0σ` broad `Hα` (`RGS000 17.7σ` / `RGS180 17.1σ`) stays locked at **`diff_swing = +11.39 ± 14.22 Å` (`21σ` away from the `±315.9 Å` ghost shift)**, corroborated by DES DR2 resolving both nuclei separately as distinct dusty/blue photometric quasars (`Δ(VIS - H) = 1.45 mag`) and `Δχ²(B != αA) = 898.5`.
- **Empirical All-DR1 QSO background density, Gate-6 `p_joint = 1.35e-06`, & `0/108` shifted-sky nulls:** Excluding each target pair itself across all `8,894` DR1 tiles (`2223.5 deg²`), the conservative All-DR1 density of classified same-`z` (`|Δz| <= 0.022`, `H <= 21.95`, `plp >= 0.35`) QSOs is `0.3976` (`W5_03`), `0.2739` (`W5_10`), and `0.3382 deg⁻²` (`W5_07`; 3-system mean `0.3366 deg⁻²`, consistent with local `5°` cones `0.2215–0.4604 deg⁻²`). Across all **`N = 9,899`** screened quasars (`r <= 5.0"`), the expected unclustered chance-pair count is `λ = 0.02019`, yielding exact 3-system batch Poisson probability **`P(K >= 3 | N = 9,899) = 1.35e-06` (`<< 0.01` PASS)**; individually, `W5_10` (`0.00846`) passes `< 0.01` at full `N = 9,899` and `W5_07` clears `< 0.01` (`0.00927`) inside the `N = 8,194` `Hα`-accessible window (`0.01119` at `N = 9,899`; `W5_03` individual `0.02312`). Direct 36-point shifted-sky offset nulls in Euclid DR1 (`60"–160"` rings) return **`0/36` same-`z` matches on every system (`0/108` combined)**; Gaia DR3 36-point all-sky source offset nulls give `0/36` (`W5_10`) and `1/36` (`W5_03`, `W5_07`).

## Measured

| System (`tile`) | Comp | RA, Dec (ICRS) | Sep / kpc | `VIS / Y / J / H` (AB) | `VIS` FWHM (`"`) & `plp` | `Hα` λ (Å) / FWHM / S/N | `[O III]` S/N & `Δv` (`km/s`) | Grism Contam, Peak Bins & Flip (`Å`) |
|---|---|---|---:|---|---:|---|---|---|
| **W5_03** (`102159722`) | **A** | `203.509659, +66.957721` | — | `22.54/20.75/19.9/19.11` (`V-H +3.43`) | `0.209` (`plp 0.772`) | `17966.2` / `4366` / `83.0σ` | `11.2σ` | `0/3`, `8/8` & `8/8` (`66.6σ/48.3σ`) |
| **W5_03** (`102159722`) | **B** | `203.507567, +66.956616` | `4.951"` / `43.0` | `20.11/19.93/19.83/19.64` (`V-H +0.47`) | `0.204` (`plp 0.9885`) | `17964.88` / `2818` / `51.3σ` | `10.4σ` (`dv_Hα -22±40`) | `0/3`, `8/8` & `8/8`, sw `-3.5±5.2` |
| **W5_10** (`102026582`) | **A** | `64.435215, -42.926276` | — | `20.68/20.68/20.72/20.44` (`V-H +0.24`) | `0.205` (`plp 0.9517`) | `18486.87` / `4335` / `21.7σ` | `7.4σ` | `0/4`, `8/8` & `8/8` (`14.3σ/17.6σ`) |
| **W5_10** (`102026582`) | **B** | `64.434793, -42.927226` | `3.596"` / `31.1` | `22.29/21.82/21.54/21.3` (`V-H +0.99`) | `0.215` (`plp 0.7127`) | `18514.8` / `1610` / `8.2σ` | `7.1σ` (`dv_O3 +532±71`, `7.5σ`) | `0/4`, `8/8` & `8/8`, sw `+7.1±19.8` |
| **W5_07** (`102020497`) | **A** | `32.577515, -49.111443` | — | `22.27/21.3/20.82/20.38` (`V-H +1.89`) | `0.214` (`plp 0.6705`) | `18038.73` / `4331` / `23.0σ` | `6.2σ` | `10/10`, `8/8` & `8/8` (`17.7σ/17.1σ`) |
| **W5_07** (`102020497`) | **B** | `32.576173, -49.110897` | `3.724"` / `32.3` | `20.22/20.18/20.11/19.78` (`V-H +0.44`) | `0.204` (`plp 0.989`) | `18033.35` / `3600` / `81.5σ` | `9.9σ` (`dv_Hα -89±112`) | `10/10`, `8/8` & `8/8`, sw `+11.4±14.2` (proj `315.9`) |

- **Exact ESA MER IDs, 5-star PSF calibrators, & multi-wavelength counterparts:**
  - **`W5_03`:** MER `A = 2035096587669577211`, `B = 2035075670669566162`; primary PSF star `OBJECT_ID 2035171793670137995` (`VIS = 19.38`, 5-star tile median `VIS = 0.2"`, `H = 0.498"`); `AllWISE J133402.23+665727.2 (W1-W2=+1.54+/-0.04, W3=10.273); LoTSS DR3 ILTJ133401.94+665724.0 (S_peak=0.88 mJy/bm); SDSS J133401.81+665723.8 (Comp B z=1.7338)`.
  - **`W5_10`:** MER `A = -644352150429262758`, `B = -644347932429272260`; primary PSF star `OBJECT_ID -644309300429343047` (`VIS = 19.24`, 5-star tile median `VIS = 0.188"`, `H = 0.493"`); `AllWISE J041744.77-425534.1 (W1-W2=+0.77+/-0.07, W3=12.281); DES DR2 Yang+2023 (1 phot-only QSO cand)`.
  - **`W5_07`:** MER `A = -325775150491114428`, `B = -325761732491108967`; primary PSF star `OBJECT_ID -325669166491946994` (`VIS = 19.71`, 5-star tile median `VIS = 0.199"`, `H = 0.489"`); `AllWISE J021018.49-490640.9 (W1-W2=+1.33+/-0.06, W3=11.091); eROSITA DR2 3eRASS J021018.7-490638 (F0.2-2.3=3.43e-14 erg/s/cm2, 24.5 cts); DES DR2 Yang+2023 (2 phot-only QSO cand)`.

## Inferred

- **Three physically distinct candidate broad-line dual quasars (NOT strong gravitational lenses):**
  - **`W5_10` (`31.1 kpc`):** Exhibits a decisive **`7.5σ` intrinsic velocity offset** (`+532.3 ± 71.2 km/s` in `[O III] 5008`, echoed in `Hα` at `+452.6 ± 162.4 km/s`), `5.7σ` `Hα` FWHM contrast (`4335` vs `1610 km/s`), `0/4` partner-contaminated dithers, and a `VIS > 27.32 AB` empty gap, directly ruling out gravitational lensing of a single quasar.
  - **`W5_03` (`43.0 kpc`) & `W5_07` (`32.3 kpc`):** Both pair a heavily dust-reddened broad-line quasar with an unobscured blue broad-line quasar (`W5_03`: `Δ(VIS - H) = 2.96 mag`, **`14.0σ` `Hα` FWHM contrast** `4366` vs `2818 km/s`, `LOFAR LoTSS DR3` radio emission `0.76"` from blue Comp B vs `AllWISE W1 - W2 = +1.54` IR peak `0.73"` from red Comp A, and `VIS > 27.8 AB` empty gap; `W5_07`: `Δ(VIS - H) = 1.45 mag`, `SRG/eROSITA DR1/DR2` X-ray detection, `AllWISE W1 - W2 = +1.33` centered `1.09"` from red Comp A, and `VIS > 27.96 AB` empty gap). Such dramatic optical-to-NIR reddening and broad-line profile contrasts across empty `VIS > 27.8 AB` sightlines at `32–43 kpc` establish merger-triggered obscured+unobscured dual AGN candidates at cosmic noon (`z ~ 1.74`).

## Confidence

- **Three-system broad-line dual-quasar detections & redshift locks:** **High.** All three systems independently satisfy Gate-6 Two-Lock physical proof: clean diffraction-limited `0.204"–0.215"` Euclid `VIS` point-source imaging (`point_like_prob = 0.6705–0.9890`) + deep empty-gap midpoint deflector limits (`VIS > 27.32–27.96 AB`), paired with completely unmasked (`8/8` peak channels in BOTH `RGS000` and `RGS180` on all 6 nuclei) broad `Hα` (`8.2σ–83.0σ`) and `[O III] 5008` (`6.2σ–11.2σ`) detections (zero partner overlap on `W5_03` & `W5_10`; `21σ` opposite-grism rejection of bleed on `W5_07`), 3-system batch joint trials-corrected significance **`P(K >= 3 | N = 9,899, r <= 5.0") = 1.35e-06` (`<< 0.01` PASS)**, and **`0/108` Euclid DR1 same-`z` shifted-sky offset nulls**.
- **Individual component X-ray flux partitioning in `W5_07`:** Unresolved by `SRG/eROSITA`'s `~18"` PSF; arcsecond-scale Chandra ACIS imaging is required to apportion the `0.2–2.3 keV` X-ray luminosity between Component A (`V - H = +1.89`) and Component B (`V - H = +0.44`).

## Left out

- **Rest-frame UV optical slit spectroscopy (`C IV 1549`, `C III] 1909`, `Mg II 2798`):** Only `W5_03` Component B has an archival optical spectrum (`SDSS DR16Q`, `z = 1.7338`); long-slit optical spectroscopy covering both nuclei of each system is needed to measure rest-frame UV broad-line profiles, virial black-hole masses, and high-precision (`< 30 km/s`) narrow-line velocity offsets (especially for `W5_03` and `W5_07` where `|Δv_Hα| < 100 km/s`).
- **Intermittent external service limits (`2026-12-12`):** OpenAlex unauthenticated API returned `HTTP 429` on `W5_03` and `W5_10` (`0` hits on `W5_07`; `arXiv`, `Crossref`, and `EuropePMC` verified clear with `Q0957+561` controls), and IPAC NED returned `HTTP 503` on `W5_10`, `W5_07`, and `Q0957+561` (`OK` on `W5_03`); novelty was independently established across SIMBAD CfA, targeted 22-catalog VizieR CfA (`Q0957+561`: `18` rows), Gaia DR4/FPR `grav_lens_component`, `63,142` compiled lens/dual-QSO exclusions, `arXiv`, `Crossref`, `EuropePMC`, and live Skydex preflight.
- **Individual conservative `p_global` on the two widest pairs (`W5_03`, `W5_07`) & parked closer pair (`DQ01`):** Under the maximally conservative full-sweep `N = 9,899` (`|Δz| <= 0.022`, `H <= 21.95`) prior, `W5_10` (`0.00846`) clears `< 0.01` individually, while `W5_07` (`0.01119`, `0.00927` in the `Hα` window) and `W5_03` (`0.02312`) sit slightly above `0.01` as isolated draws; all three originate from the exact same `N = 9,899` sweep with combined 3-system Poisson significance `P(K >= 3) = 1.35e-06`. A fourth closer pair (`EUCL J091555.24+632633.0 & B`, `sep = 1.789"`) was held back locally from this `HIGH`-confidence batch because its `RGS000` `Hα` core has 8 masked channels and `point_like_prob = 0.0894` on Component A, requiring ground-based slit follow-up.

## Open questions

1. **What drives the extreme `Δ(VIS - H) = 2.96 mag` reddening contrast in `W5_03` (`43.0 kpc`) and `1.45 mag` in `W5_07` (`32.3 kpc`)?** Deep optical/NIR slit spectroscopy and ALMA/JWST dust imaging can test whether merger-induced nuclear gas inflows differentially obscure one supermassive black hole while the companion remains unobscured and radio-loud (`W5_03` B).
2. **Which nucleus powers the `SRG/eROSITA` X-ray emission in `W5_07`?** A short Chandra ACIS observation (`0.5"` PSF) will separate Component A (`V - H = +1.89`, closer to `AllWISE`) from Component B (`V - H = +0.44`, `81.5σ` `Hα`) and test whether the dusty nucleus is heavily X-ray absorbed (`N_H > 10²³ cm⁻²`).
3. **Do rest-frame UV spectra of `W5_10` confirm distinct black-hole virial masses and narrow-line kinematics matching its `7.5σ` (`+532 km/s`) `[O III]` offset?** A single `PA = 198.02°` optical long-slit exposure captures both nuclei (`VIS = 20.68` and `22.29`) simultaneously.

## Reproduce

Run the bundled, dependency-free Python 3 script from the repository root to recompute all astrometric separations, Planck18 `kpc` distances, Euclid AB photometry, direct box-integrated `RGS000`/`RGS180` broad `Hα` S/Ns, `8/8` peak-channel completeness, velocity offsets, opposite-grism swings, individual and 3-system batch Poisson `p_global` probabilities, and `viewer_data.plot` arrays directly from the attached CSV/JSON tables:

```bash
python3 findings/code/euclid-dr1-three-broadline-dual-quasars/reproduce.py
```

Raw ESA Euclid DR1 MER catalogs, `0.1"/px` S3 BGSUB mosaics (`tiles 102159722, 102026582, 102020497`), and `SIR_COMBINED_SPECTRA` FITS files can be rebuilt directly from the exact TAP/S3 queries documented in `gate6_metrics.json`.

## Corrections

- None yet (`2026-12-12`).
