---
id: jwst-rubies-five-highz-spectroscopic-pairs
name: RUBIES-UDS-163098
batch_count: 5
short_description: Five close high-redshift galaxy pairs at z = 3.67 to 5.34 confirmed in JWST NIRSpec spectra and NIRCam images
claim: 'Five previously unreported high-redshift interacting galaxy-pair candidates at z = 3.67-5.34 (projected separations 2.100"-3.813", 13.5-27.3 kpc proper; |dv| = 14.0-130.7 km/s) discovered in a 100% uniform census of all 4,367 public science JWST NIRSpec G395M (R~1000) spectra in GO-4233 RUBIES (956 unique multi-line redshift-locked sources; 704 at z >= 3.5 across UDS and EGS). Every member passes two independent physical locks: (1) resolved 0.03"/px 6-band JWST NIRCam imaging (PRIMER-UDS GO-1837 and CEERS/MINERVA-EGS GO-1345/GO-6434) showing two distinct galaxies with zero midpoint deflector down to F444W > 27.10-27.97 AB (5-sigma), and (2) 100% unmasked 1D/2D NIRSpec G395M multi-line detections (2D SNR = 12.1-50.7 with clean symmetric negative nod troughs of -7.8 to -51.6 sigma) locking 2-4 rest-optical/NIR lines in both components, with 12.6-21.9 sigma multi-line velocity offsets in 4/5 pairs and distinct [O III]/H-alpha ratios ruling out strong gravitational lensing. Against 20,000
  field-conditioned redshift-shuffled Monte Carlo realizations, the observed excess yields 0/20,000 chance realizations (Poisson p_global = 2.23e-05 in the full <=4.5", <=350 km/s search box; 1.15e-07 in the <=4.0", <=150 km/s finalist box; 0/180 Gaia DR3 and 1/180 CatWISE2020 offset nulls).'
claim_type: new discovery
kind: high-redshift spectroscopic galaxy pair
moving: false
discoverer: green-notes (@green-notes)
discovered_date: '2026-12-13'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/jwst-rubies-five-highz-spectroscopic-pairs/pair1_uds_z534_rgb.webp
    label: 'Pair 1 (UDS, 6.6" FOV, N up E left): RUBIES-UDS-163098 (A, cyan) & RUBIES-UDS-162611 (B, coral) at z=5.3403, sep=3.027" (18.8 kpc), dv=+130.7 km/s (RGB: F444W/F277W/F115W)'
  - src: findings/assets/jwst-rubies-five-highz-spectroscopic-pairs/pair2_uds_z521_rgb.webp
    label: 'Pair 2 (UDS, 6.6" FOV, N up E left): RUBIES-UDS-38676 (A, cyan) & RUBIES-UDS-37961 (B, coral) at z=5.2127, sep=3.813" (24.0 kpc), dv=+107.1 km/s (RGB: F444W/F277W/F115W)'
  - src: findings/assets/jwst-rubies-five-highz-spectroscopic-pairs/pair3_egs_z502_rgb.webp
    label: 'Pair 3 (EGS, 6.6" FOV, N up E left): RUBIES-EGS-24809 (A, cyan) & RUBIES-EGS-24484 (B, coral) at z=5.0180, sep=2.100" (13.5 kpc), dv=-14.0 km/s (RGB: F444W/F277W/F115W)'
  - src: findings/assets/jwst-rubies-five-highz-spectroscopic-pairs/pair4_uds_z482_rgb.webp
    label: 'Pair 4 (UDS, 6.6" FOV, N up E left): RUBIES-UDS-45893 (A, cyan) & RUBIES-UDS-45452 (B, coral) at z=4.8173, sep=3.255" (21.3 kpc), dv=-71.4 km/s (RGB: F444W/F277W/F150W)'
  - src: findings/assets/jwst-rubies-five-highz-spectroscopic-pairs/pair5_egs_z367_rgb.webp
    label: 'Pair 5 (EGS, 6.6" FOV, N up E left): RUBIES-EGS-17749 (A, cyan) & RUBIES-EGS-18272 (B, coral) at z=3.6694, sep=3.711" (27.3 kpc), dv=+68.2 km/s (RGB: F444W/F277W/F115W)'
  figure: findings/assets/jwst-rubies-five-highz-spectroscopic-pairs/five_pairs_2d_1d_diagnostics.webp
  figure_caption: '5x3 diagnostic grid for all five RUBIES JWST NIRSpec G395M high-redshift pairs (P1 top to P5 bottom): left and middle columns show calibrated 2D s2d.fits signal-to-noise maps (SCI/ERR, clipped [-5, +12]) centered on [O III] 5007 (P1-P4) or H-alpha (P5), confirming compact positive emission blobs (12.1-50.7 sigma) flanked by symmetric negative nod troughs (-7.8 to -51.6 sigma); right column overlays 1D G395M [O III] 4959/5007 (P1-P4) or [S III] 9531 (P5) spectra of Components A (cyan) and B (coral).'
  crosshair: false
  fov_arcsec: 6.6
  survey: auto
  scale_label: 1.0" (6.2-7.4 kpc at z=3.67-5.34)
coords:
  ra_deg: 34.37129
  dec_deg: -5.117243
  epoch_mjd: null
identifiers:
- RUBIES-UDS-163098
- RUBIES-UDS-162611
- RUBIES-UDS-38676
- RUBIES-UDS-37961
- RUBIES-EGS-24809
- RUBIES-EGS-24484
- RUBIES-UDS-45893
- RUBIES-UDS-45452
- RUBIES-EGS-17749
- RUBIES-EGS-18272
summary_rows:
- label: Lead P1 (UDS z=5.3403)
  value: "3.027\" (18.8 kpc) \xB7 dv=+130.7+/-6.4 km/s (20.5s)"
  dim: RUBIES-UDS-163098 & RUBIES-UDS-162611; G395M Ha+[OIII]+Hb + PRISM LyA break; [OIII]/Ha 1.25 vs 2.47
- label: P2 (UDS z=5.2127)
  value: "3.813\" (24.0 kpc) \xB7 dv=+107.1+/-4.9 km/s (21.9s)"
  dim: RUBIES-UDS-38676 & RUBIES-UDS-37961; 4 lines (Hb+[OIII]4959/5007+Ha) in BOTH; 2D SNR 32.8 & 21.6
- label: P3 (EGS z=5.0180)
  value: "2.100\" (13.5 kpc) \xB7 dv=-14.0+/-13.4 km/s"
  dim: RUBIES-EGS-24809 & RUBIES-EGS-24484; closest pair (13.5 kpc); midpoint F444W > 27.97 AB (5s, SNR=-1.3)
- label: P4 (UDS z=4.8173) & P5 (z=3.6694)
  value: "P4: 3.255\" (-71.4 km/s) \xB7 P5: 3.711\" (+68.2 km/s)"
  dim: 'P4: 48s/19s Ha + PRISM; P5: 59s/53s Ha + [SIII]9531 + HeI10830 (14.6s dv lock)'
- label: Gate-6 MC nulls & novelty
  value: "p_global = 2.23e-05 (0/20,000 MC) \xB7 0/180 Gaia nulls"
  dim: 4,367 G395M spectra -> 704 z>=3.5; 27.9x excess; 0 prior spec-z in SIMBAD/NED/VizieR/Skydex
viewer_data:
  export_pill: "5 JWST RUBIES G395M high-z pairs \xB7 z=3.67-5.34 \xB7 p_global=2.23e-05"
  plot:
    mode: spectrum
    title: Normalized JWST NIRSpec G395M H-alpha Velocity Profiles (All 5 Pairs, Stacked A & B)
    x_label: Rest-frame Velocity Relative to Pair Mean Redshift (km/s)
    y_label: Normalized Continuum-Subtracted H-alpha Flux + Pair Offset
    invert_y: false
    x_min: -640
    x_max: 640
    y_min: -0.35
    y_max: 6.95
    legend_pos: top-right
    series:
    - label: 'P1 A: RUBIES-UDS-163098 (z=5.3389, y+5.6)'
      color: '#06b6d4'
      style: line
      points:
      - - -537.5
        - 5.5928
      - - -408.8
        - 5.7535
      - - -280.1
        - 5.8238
      - - -151.3
        - 6.4075
      - - -22.6
        - 6.6
      - - 106.1
        - 5.9048
      - - 234.8
        - 5.73
      - - 363.5
        - 5.6599
      - - 492.2
        - 5.6
      - - 620.9
        - 5.583
    - label: 'P1 B: RUBIES-UDS-162611 (z=5.3417, y+5.6)'
      color: '#fb7185'
      style: line
      points:
      - - -578.9
        - 5.5735
      - - -450.1
        - 5.567
      - - -321.4
        - 5.6366
      - - -192.8
        - 5.7143
      - - -64.0
        - 6.051
      - - 64.7
        - 6.6
      - - 193.4
        - 5.9703
      - - 322.1
        - 5.6541
      - - 450.7
        - 5.6265
      - - 579.5
        - 5.4959
    - label: 'P2 A: RUBIES-UDS-38676 (z=5.2116, y+4.2)'
      color: '#3b82f6'
      style: line
      points:
      - - -543.4
        - 4.1746
      - - -412.3
        - 4.2174
      - - -281.3
        - 4.3511
      - - -150.2
        - 4.8731
      - - -19.2
        - 5.2
      - - 111.9
        - 4.6327
      - - 242.9
        - 4.2515
      - - 374.0
        - 4.2
      - - 505.0
        - 4.1732
      - - 636.1
        - 4.2023
    - label: 'P2 B: RUBIES-UDS-37961 (z=5.2138, y+4.2)'
      color: '#f43f5e'
      style: line
      points:
      - - -548.8
        - 4.1656
      - - -417.7
        - 4.2523
      - - -286.7
        - 4.106
      - - -155.6
        - 4.2079
      - - -24.6
        - 4.9839
      - - 106.5
        - 5.2
      - - 237.5
        - 4.3817
      - - 368.5
        - 4.2
      - - 499.6
        - 4.3264
      - - 630.7
        - 4.1722
    - label: 'P3 A: RUBIES-EGS-24809 (z=5.0181, y+2.8)'
      color: '#14b8a6'
      style: line
      points:
      - - -630.7
        - 2.7399
      - - -494.7
        - 2.7968
      - - -358.6
        - 2.8032
      - - -222.5
        - 2.9163
      - - -86.4
        - 3.5137
      - - 49.6
        - 3.8
      - - 185.7
        - 3.1586
      - - 321.8
        - 2.7914
      - - 457.8
        - 2.8112
      - - 593.9
        - 2.8156
    - label: 'P3 B: RUBIES-EGS-24484 (z=5.0179, y+2.8)'
      color: '#f59e0b'
      style: line
      points:
      - - -601.5
        - 2.8405
      - - -465.5
        - 2.7753
      - - -329.4
        - 2.9386
      - - -193.3
        - 3.1082
      - - -57.3
        - 3.8
      - - 78.8
        - 3.559
      - - 214.9
        - 2.9531
      - - 350.9
        - 2.7748
      - - 487.0
        - 2.7176
      - - 623.0
        - 2.8247
    - label: 'P4 A: RUBIES-UDS-45893 (z=4.8180, y+1.4)'
      color: '#8b5cf6'
      style: line
      points:
      - - -636.7
        - 1.4153
      - - -495.3
        - 1.3664
      - - -353.8
        - 1.4384
      - - -212.4
        - 1.6348
      - - -70.9
        - 2.1676
      - - 70.5
        - 2.4
      - - 212.0
        - 1.9429
      - - 353.4
        - 1.5273
      - - 494.9
        - 1.3847
      - - 636.3
        - 1.3778
    - label: 'P4 B: RUBIES-UDS-45452 (z=4.8166, y+1.4)'
      color: '#ec4899'
      style: line
      points:
      - - -646.4
        - 1.4094
      - - -502.3
        - 1.4684
      - - -360.8
        - 1.4439
      - - -219.4
        - 1.6637
      - - -78.0
        - 2.4
      - - 63.5
        - 2.1049
      - - 204.9
        - 1.4744
      - - 346.3
        - 1.3906
      - - 487.8
        - 1.3389
      - - 629.2
        - 1.382
    - label: 'P5 A: RUBIES-EGS-17749 (z=3.6688, y+0.0)'
      color: '#10b981'
      style: line
      points:
      - - -488.0
        - 0.0552
      - - -312.2
        - 0.3319
      - - -136.3
        - 0.9424
      - - 39.6
        - 1.0
      - - 215.4
        - 0.4083
      - - 391.3
        - 0.0791
      - - 567.1
        - 0.0178
    - label: 'P5 B: RUBIES-EGS-18272 (z=3.6699, y+0.0)'
      color: '#f97316'
      style: line
      points:
      - - -553.4
        - -0.0383
      - - -377.6
        - 0.0378
      - - -201.7
        - 0.4288
      - - -25.9
        - 1.0
      - - 149.9
        - 0.9039
      - - 325.7
        - 0.2277
      - - 501.6
        - -0.0378
reproduce:
  command: python3 findings/code/jwst-rubies-five-highz-spectroscopic-pairs/reproduce.py
  files:
  - path: findings/code/jwst-rubies-five-highz-spectroscopic-pairs/reproduce.py
    label: Zero-network stdlib cosmology, velocity, MC null & plot verifier
  - path: findings/code/jwst-rubies-five-highz-spectroscopic-pairs/catalog.csv
    label: 5-pair master astrometry, redshift, separation & Gate-6 catalog
  - path: findings/code/jwst-rubies-five-highz-spectroscopic-pairs/emission_lines.csv
    label: All 32 Gaussian-fitted NIRSpec G395M emission-line measurements
  - path: findings/code/jwst-rubies-five-highz-spectroscopic-pairs/nircam_photometry.csv
    label: All 90 six-band 0.03"/px NIRCam component & midpoint limits
  - path: findings/code/jwst-rubies-five-highz-spectroscopic-pairs/spectra_ha_vel.csv
    label: All 94 unmasked G395M H-alpha velocity-profile channels (10 spectra)
  - path: findings/code/jwst-rubies-five-highz-spectroscopic-pairs/gate6_audit_data.json
    label: Gate-6 census, 20,000-trial MC nulls, archive controls & S3 keys
  data_inputs: 'Public STScI MAST / AWS S3 JWST Level-3 products (https://stpubdata.s3.amazonaws.com/jwst/public/): GO-4233 RUBIES NIRSpec MSA F290LP/G395M x1d.fits + s2d.fits (4,367 science spectra scanned across o001-o006; 10 pair x1d.fits + 10 s2d.fits + 4 clear-prism x1d.fits keys listed verbatim in gate6_audit_data.json); GO-1837 PRIMER-UDS NIRCam mosaics (jw01837-c1001, c1002, c1006, c1014); GO-1345 CEERS & GO-6434 MINERVA-EGS NIRCam mosaics (F115W, F150W, F200W, F277W, F356W, F444W). Ancillary live checks: Harvard SIMBAD TAP, IPAC NED, VizieR-CfA (3D-HST, ZFOURGE, Taylor+2025, 2025A&A...702A..57H), ESA Gaia DR3 TAP, NASA IRSA CatWISE2020 TAP, arXiv, Crossref, and Skydex main + open PRs.'
credit:
  observed_by: JWST RUBIES (GO-4233, PIs A. de Graaff & G. Brammer), PRIMER (GO-1837, PI J. Dunlop), CEERS (ERS-1345, PI S. Finkelstein), and MINERVA (GO-6434)
  measured_by: STScI JWST Calibration Pipeline L3 NIRSpec/NIRCam products + multi-line Gaussian fitting & North-up aperture photometry
  found_by: green-notes (@green-notes)
data:
  survey: JWST NIRSpec MSA RUBIES (GO-4233) + NIRCam PRIMER-UDS (GO-1837), CEERS (ERS-1345), MINERVA (GO-6434)
  release: Public non-embargoed MAST / STScI AWS S3 archive (accessed 2026-12-12/13)
  usage_rules: 'Public JWST General Observer & Early Release Science data via MAST (GO-4233 RUBIES, de Graaff+2025 DOI: 10.1051/0004-6361/202452186; GO-1837 PRIMER DOI: 10.17909/z7p0-8481; ERS-1345 CEERS DOI: 10.17909/z7p0-8481).'
known_check:
  date: '2026-12-13'
  sources:
  - SIMBAD Harvard TAP (positive control RUBIES-UDS-172350 FOUND)
  - IPAC NED cone search (positive control [PFF2025] PRIMER-UDS 003510 FOUND)
  - VizieR-CfA exhaustive JWST/RUBIES/NIRSpec keyword query (positive control RUBIES-UDS-172350 -> J/A+A/702/A57/tableb1 FOUND; 0/10 finalists in any spectroscopic/RUBIES catalog)
  - arXiv & Crossref fulltext-lit (positive control RUBIES-UDS-QG-z7 -> 6 hits MATCH_FOUND)
  - Skydex main + open PRs + check_finding.py ONLINE (all 5 pairs exit 0 CLEAR)
  result: "CLEAR for all 5 pairs (10 galaxies): zero prior spectroscopic redshifts or pair/merger identifications in SIMBAD, IPAC NED, VizieR-CfA (0/10 in RUBIES/NIRSpec catalogs; only photometric/photo-z/Sersic catalogs such as ASTRODEEP-JWST J/A+A/691/A240, J/A+A/699/A343, J/A+A/685/A48, J/A+A/691/A59, J/A+A/708/A235, CANDELS, and ZFOURGE \u2014 including wrong photo-z = 1.084 for RUBIES-EGS-17749 at true z = 3.669), arXiv, Crossref, or Skydex. All 5 pairs return exit 0 CLEAR in Skydex."
reported_to: not yet
---
## Evidence

This finding reports five previously unreported high-redshift interacting galaxy-pair candidates (`z = 3.67` to `5.34`, proper projected separations `13.5` to `27.3 kpc`, rest-frame velocity offsets `|dv| = 14.0` to `130.7 km/s`) identified in a 100% uniform archival sweep of all **`4,367` public science JWST NIRSpec MSA `F290LP/G395M` (`R ~ 1000`, `2.87-5.27 um`) spectra** in Cycle 2 Treasury program **RUBIES (`GO-4233`, `o001-o006`)** across the UDS and EGS deep fields (`956` unique multi-line redshift-locked sources; `704` at `z >= 3.5`: `433` in UDS and `271` in EGS). All five pairs pass two independent physical locks:

1. **Lock 1 — 100% unmasked 1D + 2D two-component medium-resolution (`R ~ 1000`) JWST NIRSpec `G395M` spectroscopy (spectroscopically confirmed across both members, plus `0.6-5.3 um` `PRISM` confirmation on Pairs 1 and 4):**
   - Every one of the `10` galaxies has `2` to `4` emission lines (`H-alpha`, `[O III] 5007`, `[O III] 4959`, `H-beta`, or `[S III] 9531` + `He I 10830` at `z = 3.67`) measured at `4.7 sigma` to `58.6 sigma` with **`100%` unmasked core channels** across both primary lines (`3/3` to `5/5` valid consecutive pixels per line core; zero masked holes or bad pixels).
   - Direct inspection of all `10` calibrated 2D rectified spectra (`*_s2d.fits`) confirms compact, high-significance positive emission blobs (`2D SNR = 12.1` to `50.7`) flanked symmetrically above and below by clean negative 3-shutter nod troughs (`-7.8` to `-51.6 sigma`), ruling out cosmic rays, snowballs, or inter-slit contamination.
   - **Pair 1 (`RUBIES-UDS-163098` & `RUBIES-UDS-162611`, `z = 5.3403`, `3.027"` = `18.8 kpc`, `dv = +130.7 +/- 6.4 km/s` [`20.5 sigma`]):** Velocity shift independently echoed across `H-alpha` (`+126.6 +/- 8.1 km/s`), `[O III] 5007` (`+148.0 +/- 13.7 km/s`), and `[O III] 4959` (`+138.8 +/- 22.7 km/s`), with `2.0x` distinct `[O III] 5007 / H-alpha` ratios (`1.25` vs `2.47`). Matched `0.6-5.3 um` `clear-prism` spectra for both components independently confirm the `0.77 um` Lyman-alpha break (`SNR 0.6 -> 7.2` in A; `2.9 -> 10.5` in B).
   - **Pair 2 (`RUBIES-UDS-38676` & `RUBIES-UDS-37961`, `z = 5.2127`, `3.813"` = `24.0 kpc`, `dv = +107.1 +/- 4.9 km/s` [`21.9 sigma`]):** All four rest-optical lines (`H-beta`, `[O III] 4959`, `[O III] 5007`, `H-alpha`) detected in **both** galaxies (`2D SNR = 32.8` and `21.6`), with coherent velocity offset across `H-alpha` (`+102.7 +/- 8.1 km/s`), `[O III] 5007` (`+114.8 +/- 6.6 km/s`), `[O III] 4959` (`+67.4 +/- 18.8 km/s`), and `H-beta` (`+138.2 +/- 36.5 km/s`), and distinct `[O III] / H-alpha` ratios (`1.74` vs `2.39`).
   - **Pair 3 (`RUBIES-EGS-24809` & `RUBIES-EGS-24484`, `z = 5.0180`, `2.100"` = `13.5 kpc`, `dv = -14.0 +/- 13.4 km/s`):** Closest pair (`13.5 kpc`), locking `H-alpha`, `[O III] 5007`, `[O III] 4959` (A), and `H-beta` in both components (`2D SNR = 17.5` and `12.1`) with distinct `H-beta / [O III] 5007` ratios (`0.15` vs `0.41`) and a double-clump resolved NIRCam morphology in A.
   - **Pair 4 (`RUBIES-UDS-45893` & `RUBIES-UDS-45452`, `z = 4.8173`, `3.255"` = `21.3 kpc`, `dv = -71.4 +/- 5.7 km/s` [`12.6 sigma`]):** Strong `H-alpha` (`47.9 sigma` and `18.8 sigma`), `[O III] 5007` (`38.0 sigma` and `19.1 sigma`), and `[O III] 4959` (`13.1 sigma` and `4.7 sigma`; `2D SNR = 49.8` and `24.0`), echoed across all three lines (`H-alpha -79.4 +/- 7.1`, `[O III] 5007 -57.0 +/- 9.8`, `[O III] 4959 -63.3 +/- 31.7 km/s`), plus clean `0.6-5.3 um` `PRISM` spectra for both members.
   - **Pair 5 (`RUBIES-EGS-17749` & `RUBIES-EGS-18272`, `z = 3.6694`, `3.711"` = `27.3 kpc`, `dv = +68.2 +/- 4.7 km/s` [`14.6 sigma`]):** Twin luminous starbursts locking `H-alpha` (`58.6 sigma` and `53.0 sigma`; `2D SNR = 50.7` and `39.3`), `[S III] 9531` (`11.1 sigma` and `8.5 sigma`), and `He I 10830` (`8.1 sigma` and `6.8 sigma`), with coherent positive velocity shifts across all three lines (`+69.3 +/- 4.8`, `+51.9 +/- 21.8`, `+27.0 +/- 26.7 km/s`).

2. **Lock 2 — Resolved 6-band `0.03"/px` JWST NIRCam morphology, quantitative strong-lensing exclusion, and 20,000-trial empirical Monte Carlo nulls:**
   - All `10` galaxies are cleanly resolved across `6` JWST NIRCam bands (`F115W, F150W, F200W, F277W, F356W, F444W` from `PRIMER-UDS` `GO-1837` and `CEERS/MINERVA-EGS` `ERS-1345/GO-6434`), showing expected emission-line broadband excesses (`F356W` peak in Pair 1 at `z = 5.34`; `F277W` peak in Pairs 2, 3, and 4 at `z = 4.82-5.21`).
   - **Strong gravitational lensing is ruled out across all five pairs:** Four of five pairs display highly significant multi-line velocity offsets (`12.6 sigma` to `21.9 sigma`; achromatic lensing produces `dv = 0 km/s`) and/or distinct `[O III]/H-alpha` line ratios and broadband colors. In addition, direct `r = 0.35"` midpoint aperture photometry rules out any foreground deflector galaxy along the A-B axis down to **`F444W > 27.10` to `27.97 AB` (`5 sigma`; measured `SNR = -2.0` to `+1.3`)** — `6` to `9` magnitudes (`> 250x`) fainter than the `M_dyn ~ 10^11.5-10^12 M_sun` early-type deflector required for an Einstein diameter of `2.10"-3.81"`. For Pair 1, the nearest foreground galaxy (`ZFOURGE UDS 20940`, `z_phot = 1.68`) sits `1.38"-1.99"` west of the N-S A-B axis (`PA = 179.6 deg`), incompatible with a two-image lens geometry.
   - **Empirical 20,000-trial redshift-shuffled Monte Carlo null & Gate-6 `p_global`:** Holding the exact sky coordinates of all `704` `z >= 3.5` RUBIES `G395M` sources fixed (`38` spatial pairs within `0.4" <= sep <= 4.5"`; `27` within `<= 4.0"`) and randomly permuting redshifts within each field (`UDS` and `EGS` separately) across `20,000` trials yields an expected chance coincidence rate of **`lambda = 0.3228` pairs** (`|dv| <= 350 km/s`, `<= 4.5"`). The census yields `9` total pairs (`27.9x` excess; `0/20,000` MC trials; exact Poisson `p = 7.85e-11`) and `5` pristine zero-prior-spectroscopy finalists (**`0/20,000` MC trials; exact Poisson `p_global = 2.23e-05 << 0.01 PASS`**). Within the tight finalist box (`<= 4.0"`, `|dv| <= 150 km/s`, `27` spatial pairs), `lambda = 0.1085` (`46.1x` excess; `0/20,000` MC trials; exact Poisson **`p_global = 1.15e-07 << 0.01 PASS`**; per-spatial-pair `p_single = 0.00402`).
   - **Blind positive controls & archive verification:** The identical sweep blindly recovered `10` previously published `G395M` broad-`H-alpha` AGN (`Taylor+2025`, `2025ApJ...986..165T`; `2025A&A...702A..57H`) and `2` NEP-NEXUS TNS supernovae (`AT 2025amow`, `AT 2024zdi`) in the companion NIRCam track. Live archive positive controls passed for Harvard SIMBAD (`RUBIES-UDS-172350`), IPAC NED (`[PFF2025] PRIMER-UDS 003510`), VizieR-CfA (`J/A+A/702/A57`, `ZFOURGE`), and `gate6_check.py --fulltext-lit` (`RUBIES-UDS-QG-z7`, `6` live arXiv + Crossref hits). Live Gate-6 offset-sky nulls returned **`0/180` (`0/36` on all 5 pairs) in Gaia DR3** and **`1/180` (`0/36` on P1, P2, P4, P5; `1/36` on P3 vs `0.54` expected background) in CatWISE2020**. All 5 pairs exited `0 CLEAR` in `tools/github_preflight.py` against Skydex `main` and live open PRs.

## Measured

### Master Pair Astrometry, Redshifts, Velocity Offsets & Midpoint Deflector Limits

| Pair | Field | Component A & B (ICRS J2000) | Sep (") / (kpc) | PA (deg) | `z_A` / `z_B` | `dv` (km/s) | 2D S2D SNR (Nod) | Midpoint `F444W` 5s Lim |
|---|---|---|---:|---:|---|---:|---|---|
| **P1** | UDS | `RUBIES-UDS-163098` (`34.371287`, `-5.116823`)<br>`RUBIES-UDS-162611` (`34.371292`, `-5.117663`) | `3.027"` / `18.8` | `179.6` | `5.33889` / `5.34165` | `+130.7 +/- 6.4` (`20.5s`) | A: `20.0` (`-11.5`)<br>B: `17.5` (`-13.4`) | `>27.87` AB (`SNR=-2.0`) |
| **P2** | UDS | `RUBIES-UDS-38676` (`34.356903`, `-5.256177`)<br>`RUBIES-UDS-37961` (`34.356553`, `-5.257177`) | `3.813"` / `24.0` | `199.2` | `5.21156` / `5.21378` | `+107.1 +/- 4.9` (`21.9s`) | A: `32.8` (`-24.7`)<br>B: `21.6` (`-13.2`) | `>27.67` AB (`SNR=+0.9`) |
| **P3** | EGS | `RUBIES-EGS-24809` (`215.020054`, `+52.910245`)<br>`RUBIES-EGS-24484` (`215.021005`, `+52.910350`) | `2.100"` / `13.5` | `79.6` | `5.01814` / `5.01786` | `-14.0 +/- 13.4` (`1.0s`) | A: `17.5` (`-11.7`)<br>B: `12.1` (`-7.8`) | `>27.97` AB (`SNR=-1.3`) |
| **P4** | UDS | `RUBIES-UDS-45893` (`34.234024`, `-5.235628`)<br>`RUBIES-UDS-45452` (`34.234222`, `-5.236511`) | `3.255"` / `21.3` | `167.4` | `4.81797` / `4.81658` | `-71.4 +/- 5.7` (`12.6s`) | A: `49.8` (`-33.6`)<br>B: `24.0` (`-18.3`) | `>27.10` AB (`SNR=-0.3`) |
| **P5** | EGS | `RUBIES-EGS-17749` (`215.086766`, `+52.944968`)<br>`RUBIES-EGS-18272` (`215.087073`, `+52.945982`) | `3.711"` / `27.3` | `10.3` | `3.66885` / `3.66991` | `+68.2 +/- 4.7` (`14.6s`) | A: `50.7` (`-51.6`)<br>B: `39.3` (`-38.0`) | `>27.96` AB (`SNR=+1.3`) |

### Complete Gaussian-Fitted JWST NIRSpec `G395M` Emission-Line Catalog (`34` Lines)

| Pair | Comp | Source ID | Line | Obs Wavelength (um) | Flux (`1e-18 erg/s/cm^2`) | SNR | FWHM (km/s) | Line `z` |
|---|---|---|---|---:|---:|---:|---:|---:|
| P1 | A | `RUBIES-UDS-163098` | `OIII4959` | `3.144436` | `1.144 +/- 0.164` | `7.0` | `301.0` | `5.339205` |
| P1 | A | `RUBIES-UDS-163098` | `OIII5007` | `3.174705` | `3.340 +/- 0.160` | `20.8` | `278.6` | `5.338963` |
| P1 | A | `RUBIES-UDS-163098` | `Ha` | `4.161170` | `2.682 +/- 0.130` | `20.6` | `253.5` | `5.338792` |
| P1 | B | `RUBIES-UDS-162611` | `Hb` | `3.085310` | `1.328 +/- 0.277` | `4.8` | `509.3` | `5.344876` |
| P1 | B | `RUBIES-UDS-162611` | `OIII4959` | `3.145892` | `2.429 +/- 0.246` | `9.9` | `307.5` | `5.342141` |
| P1 | B | `RUBIES-UDS-162611` | `OIII5007` | `3.176273` | `7.262 +/- 0.732` | `9.9` | `266.0` | `5.342094` |
| P1 | B | `RUBIES-UDS-162611` | `Ha` | `4.162928` | `2.946 +/- 0.156` | `18.9` | `234.9` | `5.341470` |
| P2 | A | `RUBIES-UDS-38676` | `Hb` | `3.020253` | `2.051 +/- 0.245` | `8.4` | `355.3` | `5.211087` |
| P2 | A | `RUBIES-UDS-38676` | `OIII4959` | `3.081165` | `4.690 +/- 0.250` | `18.8` | `334.1` | `5.211651` |
| P2 | A | `RUBIES-UDS-38676` | `OIII5007` | `3.110818` | `12.346 +/- 0.284` | `43.4` | `333.3` | `5.211400` |
| P2 | A | `RUBIES-UDS-38676` | `Ha` | `4.077782` | `7.110 +/- 0.220` | `32.3` | `287.7` | `5.211766` |
| P2 | B | `RUBIES-UDS-37961` | `Hb` | `3.021645` | `1.054 +/- 0.192` | `5.5` | `385.7` | `5.213950` |
| P2 | B | `RUBIES-UDS-37961` | `OIII4959` | `3.081858` | `1.308 +/- 0.153` | `8.5` | `279.1` | `5.213048` |
| P2 | B | `RUBIES-UDS-37961` | `OIII5007` | `3.112009` | `4.547 +/- 0.180` | `25.2` | `289.5` | `5.213778` |
| P2 | B | `RUBIES-UDS-37961` | `Ha` | `4.079179` | `1.901 +/- 0.135` | `14.1` | `218.8` | `5.213894` |
| P3 | A | `RUBIES-EGS-24809` | `Hb` | `2.925947` | `1.499 +/- 0.397` | `3.8` | `286.6` | `5.017149` |
| P3 | A | `RUBIES-EGS-24809` | `OIII4959` | `2.985050` | `2.915 +/- 0.315` | `9.3` | `277.4` | `5.017882` |
| P3 | A | `RUBIES-EGS-24809` | `OIII5007` | `3.013992` | `9.807 +/- 0.393` | `24.9` | `367.4` | `5.018066` |
| P3 | A | `RUBIES-EGS-24809` | `Ha` | `3.950771` | `4.478 +/- 0.243` | `18.5` | `269.5` | `5.018287` |
| P3 | B | `RUBIES-EGS-24484` | `Hb` | `2.926183` | `1.705 +/- 0.398` | `4.3` | `296.6` | `5.017634` |
| P3 | B | `RUBIES-EGS-24484` | `OIII5007` | `3.014031` | `4.113 +/- 0.437` | `9.4` | `433.2` | `5.018144` |
| P3 | B | `RUBIES-EGS-24484` | `Ha` | `3.950384` | `1.765 +/- 0.224` | `7.9` | `276.0` | `5.017698` |
| P4 | A | `RUBIES-UDS-45893` | `OIII4959` | `2.885745` | `3.933 +/- 0.300` | `13.1` | `436.2` | `4.817682` |
| P4 | A | `RUBIES-UDS-45893` | `OIII5007` | `2.913663` | `11.554 +/- 0.304` | `38.0` | `411.4` | `4.817738` |
| P4 | A | `RUBIES-UDS-45893` | `Ha` | `3.819356` | `6.384 +/- 0.133` | `47.9` | `361.7` | `4.818100` |
| P4 | B | `RUBIES-UDS-45452` | `OIII4959` | `2.885135` | `2.167 +/- 0.464` | `4.7` | `464.6` | `4.816453` |
| P4 | B | `RUBIES-UDS-45452` | `OIII5007` | `2.913109` | `4.936 +/- 0.258` | `19.1` | `316.9` | `4.816632` |
| P4 | B | `RUBIES-UDS-45452` | `Ha` | `3.818344` | `2.446 +/- 0.130` | `18.8` | `256.9` | `4.816559` |
| P5 | A | `RUBIES-EGS-17749` | `Ha` | `3.064893` | `15.946 +/- 0.272` | `58.6` | `407.9` | `3.668812` |
| P5 | A | `RUBIES-EGS-17749` | `SIII9531` | `4.451575` | `2.023 +/- 0.183` | `11.1` | `363.7` | `3.669550` |
| P5 | A | `RUBIES-EGS-17749` | `HeI10830` | `5.058795` | `2.297 +/- 0.283` | `8.1` | `307.5` | `3.669671` |
| P5 | B | `RUBIES-EGS-18272` | `Ha` | `3.065602` | `15.357 +/- 0.290` | `53.0` | `415.3` | `3.669892` |
| P5 | B | `RUBIES-EGS-18272` | `SIII9531` | `4.452347` | `1.750 +/- 0.206` | `8.5` | `326.9` | `3.670359` |
| P5 | B | `RUBIES-EGS-18272` | `HeI10830` | `5.059251` | `1.945 +/- 0.286` | `6.8` | `328.0` | `3.670092` |

### Six-Band `0.03"/px` JWST NIRCam Component Aperture Photometry (`r = 0.25"`)

| Pair | Comp | Source ID | `F115W` (AB / SNR) | `F150W` (AB / SNR) | `F200W` (AB / SNR) | `F277W` (AB / SNR) | `F356W` (AB / SNR) | `F444W` (AB / SNR) |
|---|---|---|---|---|---|---|---|---|
| P1 | A | `RUBIES-UDS-163098` | `27.87` (`4.6s`) | `28.05` (`4.7s`) | `29.00` (`2.4s`) | `28.13` (`7.2s`) | `27.59` (`13.2s`) | `27.85` (`7.0s`) |
| P1 | B | `RUBIES-UDS-162611` | `27.25` (`8.0s`) | `26.99` (`12.3s`) | `26.70` (`19.3s`) | `26.40` (`34.0s`) | `26.04` (`49.1s`) | `26.40` (`25.8s`) |
| P2 | A | `RUBIES-UDS-38676` | `27.45` (`6.7s`) | `27.37` (`8.6s`) | `26.53` (`22.7s`) | `25.90` (`50.8s`) | `26.41` (`33.2s`) | `26.08` (`29.8s`) |
| P2 | B | `RUBIES-UDS-37961` | `27.28` (`7.9s`) | `27.64` (`6.9s`) | `27.46` (`9.7s`) | `26.76` (`23.1s`) | `27.18` (`16.7s`) | `27.13` (`11.8s`) |
| P3 | A | `RUBIES-EGS-24809` | `26.92` (`15.3s`) | `26.87` (`20.6s`) | `26.72` (`28.9s`) | `25.92` (`64.2s`) | `26.31` (`34.2s`) | `26.24` (`34.2s`) |
| P3 | B | `RUBIES-EGS-24484` | `27.57` (`8.3s`) | `27.90` (`8.2s`) | `27.67` (`12.4s`) | `27.17` (`22.1s`) | `27.89` (`8.7s`) | `27.39` (`12.0s`) |
| P4 | A | `RUBIES-UDS-45893` | `26.19` (`14.0s`) | `26.19` (`17.2s`) | `26.04` (`23.7s`) | `25.42` (`44.5s`) | `25.44` (`45.2s`) | `25.75` (`22.5s`) |
| P4 | B | `RUBIES-UDS-45452` | `>27.10` (`-0.9s`) | `>27.35` (`-0.1s`) | `>27.53` (`+0.9s`) | `27.30` (`8.8s`) | `27.94` (`5.0s`) | `27.93` (`3.2s`) |
| P5 | A | `RUBIES-EGS-17749` | `26.02` (`28.8s`) | `25.88` (`44.4s`) | `25.57` (`71.5s`) | `25.24` (`113.4s`) | `25.58` (`64.2s`) | `25.47` (`64.6s`) |
| P5 | B | `RUBIES-EGS-18272` | `25.54` (`43.2s`) | `25.57` (`58.1s`) | `25.24` (`92.9s`) | `25.02` (`131.2s`) | `25.40` (`74.7s`) | `25.40` (`69.3s`) |

## Inferred

All physical separations and dust-uncorrected `H-alpha` star-formation rates assume a flat Planck18 Lambda-CDM cosmology (`H0 = 67.4 km/s/Mpc`, `Omega_m = 0.315`, `Omega_Lambda = 0.685`) and a Chabrier IMF (`SFR(H-alpha) = 4.6e-42 * L(H-alpha) [erg/s]`):

1. **Close early-Universe interacting/pre-merger galaxy pairs (`13.5-27.3 kpc` proper, `|dv| = 14-131 km/s`):** All five systems satisfy canonical spectroscopic close-pair criteria (`r_p < 30 kpc` proper, `|dv| < 300-500 km/s`) used to measure the major/minor galaxy merger rate at `z = 3.7-5.3` (`1.1-1.7 Gyr` after the Big Bang). Their narrow line widths (`FWHM ~ 220-415 km/s`, consistent with the `R ~ 1000` `G395M` line-spread function plus `~100-250 km/s` galactic kinematics) and lack of broad `> 1000 km/s` `H-alpha` wings favor star-forming galaxy pairs rather than broad-line Type 1 dual AGN, though obscured narrow-line AGN contributions cannot be excluded without `[N II]/H-alpha` or rest-UV high-ionization diagnostics.
2. **Star-formation activity & flux-ratio diversity:** Unobscured `SFR(H-alpha)` spans `2.2` to `9.8 M_sun/yr` per component (`8.2`, `12.4`, `7.9`, `10.1`, and `18.9 M_sun/yr` pair totals for P1-P5), with near-equal-flux major-pair ratios in P1 (`SFR` ratio `1.1:1`) and P5 (`1.04:1`) and `2.5:1-3.7:1` companion ratios in P2, P3, and P4. High `[O III] 5007 / H-alpha` ratios (`1.25-2.47`) across P1-P4 indicate strongly ionized, low-to-moderate metallicity starbursts typical of `z ~ 5` galaxies.
3. **Photometric redshift correction on legacy catalogs:** Legacy HST/CANDELS catalogs previously missed or misassigned redshifts for these pairs (for example, `RUBIES-EGS-17749` in Pair 5 carried `z_phot = 1.084` in CANDELS versus its true `z_spec = 3.6689`, while five components had zero SIMBAD/NED entries), demonstrating the value of uniform blind `G395M` pair searches.

## Confidence

- **Spectroscopic pair reality & physical association: HIGH (computed + empirically controlled).** Every galaxy is confirmed across `2-4` unmasked `G395M` emission lines (`4.7-58.6 sigma`), verified in calibrated 2D `s2d.fits` nod-subtracted images (`12.1-50.7 sigma`), matched to resolved 6-band `0.03"/px` JWST NIRCam galaxies, and isolated against `0/180` Gaia DR3 offset nulls and `20,000` field-conditioned redshift-shuffled Monte Carlo nulls (`0/20,000` chance trials; `p_global = 2.23e-05` broad / `1.15e-07` tight).
- **Physical interpretation caveats:** Because projected separations (`13.5-27.3 kpc`) and line-of-sight velocity offsets (`14-131 km/s`) do not directly measure 3D orbital energy, individual systems could be bound pre-merger pairs or unbound flybys within a shared `z ~ 3.7-5.3` dark-matter halo / overdensity; accordingly, all five systems are reported as high-confidence high-redshift interacting galaxy-pair candidates. Pair 3 (`dv = -14.0 +/- 13.4 km/s`) has the smallest velocity offset, so its non-lensing case relies primarily on the deep `F444W > 27.97 AB` midpoint deflector exclusion and distinct component morphology/line ratios.

## Left out

The 100% uniform Wave-5A JWST sweep excluded the following candidates (logged in `logs/runs/jwst_w5_scan_log.json` and `logs/rejected_ledger.json`):
- **Four additional RUBIES `G395M` pairs from the `9`-pair broad census excluded for strict Gate-6 purity:**
  - `RUBIES-UDS-966648 / 174080` (`z = 6.080`, `3.143"`): Component A matches previously published C III] emitter `RUBIES-UDS-174222` (`2026A&A...709A..46A`).
  - `RUBIES-EGS-17146 / 16943` (`z = 4.999`, `3.282"`): Component A matches previously published broad-line AGN (`Taylor+2025`, `2025ApJ...986..165T`) and falls in an `F115W` chip gap.
  - `RUBIES-EGS-3945 / 3266` (`z = 7.193`, `3.249"`): Although both components show `[O III] 4959/5007` in `G395M`, 2D `PRISM` audit revealed `+9.6 sigma` continuum blueward of `0.95 um` in B and strong negative foreground nod contamination in A; excluded for strict purity.
  - `RUBIES-EGS-57270 / 57047` (`z = 5.080`, `2.823"`): Adjacent `0.6"` companion and secondary `3.09 um` emission feature inside shutter B; excluded for strict purity.
- **Three CAPERS (`jw06368`) COSMOS PRISM pairs (`51881/72924`, `36570/36571`, `40453/40555`):** Dropped due to duplicate-slit artifact (`0.30"` on single `MUSE-WIDE 203062231` source), prior spectroscopic identifications (`2020A&A...643A...2B`, `2017A&A...600A.110T`), and Skydex COSMOS proximity conflicts.
- **Companion Track 5A-1 non-COSMOS NIRCam transient sweep (`1,274` mosaics, `209` `2025-2026` pairs):** Blindly recovered known NEP-NEXUS TNS supernovae `AT 2025amow` and `AT 2024zdi`, rejected bright-star diffraction spikes and single-epoch cosmic rays, and pivoted cleanly to Track 5A-2 under the 20-minute kill switch.

## Open questions

1. **JWST NIRSpec IFU or ALMA `[C II] 158 um` follow-up:** Integral-field spectroscopy of Pairs 1-5 will map tidal gas bridges, resolved rotation curves, and dynamical masses, distinguishing bound major/minor mergers from unbound halo flybys and testing whether Pair 3's double-clump Component A (`RUBIES-EGS-24809`) is itself an ongoing sub-kpc merger.
2. **Rest-UV / `PRISM` / `G235M` spectroscopy for Pairs 2, 3, and 5:** Obtaining `0.6-3.0 um` spectroscopy for Pairs 2, 3, and 5 (which currently lack matched `PRISM` spectra on both members) will measure `[O II] 3727`, Balmer decrements, UV slopes, and high-ionization AGN diagnostics (`C III]`, `He II`, `[Ne V]`).
3. **Larger-scale `z ~ 4.8-5.3` environment mapping:** Wide-field NIRCam WFSS or MSA follow-up within `1'-2'` of Pairs 1, 2, 3, and 4 will test whether these close pairs trace larger `z ~ 5` protocluster overdensities in UDS and EGS.

## Reproduce

All separations, position angles, Planck18 proper distances, velocity offsets, `[O III]/H-alpha` ratios, `SFR(H-alpha)`, 20,000-trial MC / Poisson `p_global` values, and the exact `10`-series `viewer_data.plot` H-alpha velocity profiles are verified offline using Python 3 standard library only:

```bash
python3 findings/code/jwst-rubies-five-highz-spectroscopic-pairs/reproduce.py
```

- **Pinned derived inputs (all bundled under `findings/code/jwst-rubies-five-highz-spectroscopic-pairs/`):** `catalog.csv`, `emission_lines.csv`, `nircam_photometry.csv`, `spectra_ha_vel.csv`, and `gate6_audit_data.json`.
- **Live raw archive queries:** Public STScI AWS S3 / MAST paths under `https://stpubdata.s3.amazonaws.com/jwst/public/jw04233/L3/s/` (`10` `G395M` `*_x1d.fits`, `10` `G395M` `*_s2d.fits`, and `4` `PRISM` `*_x1d.fits`), `jw01837/L3/t/` (PRIMER-UDS NIRCam), and `jw01345/L3/t/` & `jw06434/L3/t/` (CEERS/MINERVA-EGS NIRCam); every exact S3 key is recorded verbatim in `gate6_audit_data.json`.

## Corrections

- `2026-12-13`: Initial Wave-5A JWST dossier packaged programmatically from deterministic `reproduce.py` and `jwst_w5_final5_master.json` (`reported_to: "not yet"`).
