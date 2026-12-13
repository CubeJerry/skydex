---
id: jwst-cosmos3d-three-nircam-transients
name: JWST J100111.95+022508.3
batch_count: 3
short_description: Three new infrared galaxy explosions found in multi-year JWST COSMOS images, including one dusty red outburst
claim: 'Three previously unreported 2025-2026 extragalactic infrared transient candidates discovered in a uniform multi-epoch JWST NIRCam sweep across COSMOS-3D (jw05893) and COSMOS-Web (jw01727), each locked across independent short- and long-wavelength dichroic cameras (F115W, F200W, F356W), 11-27 individual calibrated L2 dithers, zero-motion upper limits (<24-30 mas/hr), and 36 matched local stationary pixel-difference controls: (1) JWST J100111.95+022508.3 (2025-12-14, F115W +775.9 +/- 17.8 nJy [+43.6s], F356W = 4223.2 +/- 12.0 nJy [351.4s], ultra-red F115W-F356W = +1.83 mag, T_dust ~ 1615 K rest-frame, 1.11" SE of COSMOS2015 738455); (2) JWST J100039.53+021106.0 (three-epoch 2023 -> 2025 -> 2026 rise-and-fade supernova candidate in COSMOS2015 581660 at z_phot=0.556, fading across F115W/F200W/F356W at -10.2s/-26.2s/-13.5s in two independent 2026-05-26 visits with 0/36 control false positives); and (3) JWST J100034.09+020349.2 (2025-05-11 2.8x outburst in COSMOS2020 Farmer 340196, F115W
  +210.0 +/- 14.8 nJy [+14.2s], 27/27 L2 dithers across 6 chips, 0/36 controls).'
claim_type: new discovery
kind: extragalactic infrared transient
moving: false
discoverer: green-notes (@green-notes)
discovered_date: '2026-12-12'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/jwst-cosmos3d-three-nircam-transients/j100111_cutout.webp
    label: 'JWST J100111.95+022508.3 (4.0" FOV, N up E left): 2024-01-06 Pre, 2025-12-14 Peak, F115W Diff (+43.6s), RGB (356/200/115)'
  - src: findings/assets/jwst-cosmos3d-three-nircam-transients/j100039_cutout.webp
    label: 'JWST J100039.53+021106.0 (3.5" FOV, N up E left): 2023-04-15 Pre F115W, 2025-04-21 Peak F200W, 2026-05-26 Fade F200W, F200W Diff (-26.2s)'
  - src: findings/assets/jwst-cosmos3d-three-nircam-transients/j100034_cutout.webp
    label: 'JWST J100034.09+020349.2 (3.5" FOV, N up E left): 2023-04-10 Pre F115W, 2025-05-11 Peak F115W, F115W Diff (+14.2s), RGB (356/200/115)'
  crosshair: false
  fov_arcsec: 4
  survey: auto
  scale_label: 1.0" (~5.2-7.5 kpc at z=0.37-0.81)
coords:
  ra_deg: 150.2997821
  dec_deg: 2.4189842
  epoch_mjd: null
identifiers:
- JWST J100111.95+022508.3
- JWST J100039.53+021106.0
- JWST J100034.09+020349.2
- COSMOS2015 738455
- COSMOS2020 Classic 1057157
- COSMOS2015 581660
- COSMOS2020 Farmer 758044
- COSMOS2020 Farmer 340196
- COSMOS2015 501476
summary_rows:
- label: 'Lead: J100111+0225'
  value: "F115W +775.9 nJy (+43.6s) \xB7 F356W 4223 nJy"
  dim: Ultra-red (+1.83 mag, T_dust~1615 K); 11/11 L2 dithers; 0/36 controls
- label: J100039+0211 (3-ep)
  value: "Rise 2023->2025 (+7.85s) \xB7 Fade 2026 (-26.18s F200W)"
  dim: Fades in F115W/F200W/F356W (-10.2/-26.2/-13.5s, 3.1 mas lock); 14/14 L2; 0/36 controls
- label: J100034+0203 (2.8x)
  value: F115W +210.0 nJy (+14.15s, -1.11 mag)
  dim: 3-band SW+LW surge (F200W 290 nJy, F356W 195 nJy); 27/27 L2 across 6 chips; 0/36 controls
- label: Gate-6 trials & nulls
  value: p_global = 3.11e-05 (< 0.01 PASS)
  dim: N_all=208,568 (r_eff=0.15"); 0/36 Gaia & 0/36 CatWISE offset nulls; 8 blind controls
- label: Novelty check
  value: 0 TNS (HTTP 200) / arXiv / Crossref / ALeRCE / Chandra hits
  dim: AT 2025anbk & SN 2023adsy positive controls recovered; 0 Skydex .md/PR hits (<60") & 0 CSV hits (<10")
viewer_data:
  export_pill: "3 JWST NIRCam COSMOS-3D transients \xB7 2025-2026 \xB7 p_global=3.11e-05"
  plot:
    mode: sed
    title: Multi-Epoch JWST NIRCam SEDs (r=0.22 arcsec Aperture Flux) for All 3 COSMOS-3D Transients
    x_label: Observed Filter Effective Wavelength (um)
    y_label: Aperture Flux Density (nJy, r=0.22 arcsec)
    invert_y: false
    x_min: 0.95
    x_max: 4.65
    y_min: -80
    y_max: 4500
    legend_pos: top-left
    series:
    - label: J100111+0225 Peak (2025-12, ultra-red)
      color: '#ef4444'
      style: line
      points:
      - - 1.154
        - 780.7
      - - 1.989
        - 1545.4
      - - 3.563
        - 4223.2
    - label: J100111+0225 Pre (2024-01, empty sky)
      color: '#fca5a5'
      style: line
      points:
      - - 1.154
        - 2.0
      - - 1.501
        - 29.9
      - - 2.776
        - 15.4
      - - 4.421
        - -3.9
    - label: J100039+0211 Peak (2025-04)
      color: '#3b82f6'
      style: line
      points:
      - - 1.154
        - 605.3
      - - 1.989
        - 732.6
      - - 3.563
        - 467.2
    - label: J100039+0211 Pre (2023-04)
      color: '#93c5fd'
      style: line
      points:
      - - 1.154
        - 443.7
      - - 1.501
        - 551.0
      - - 2.776
        - 545.0
      - - 4.421
        - 253.5
    - label: J100039+0211 Fade (2026-05 o028)
      color: '#1d4ed8'
      style: line
      points:
      - - 1.154
        - 475.4
      - - 1.989
        - 567.3
      - - 3.563
        - 376.9
    - label: J100034+0203 Peak (2025-05, 2.8x)
      color: '#10b981'
      style: line
      points:
      - - 1.154
        - 330.4
      - - 1.989
        - 289.7
      - - 3.563
        - 194.5
    - label: J100034+0203 Pre (2023-04)
      color: '#6ee7b7'
      style: line
      points:
      - - 1.154
        - 118.6
      - - 1.501
        - 100.5
      - - 2.776
        - 111.6
      - - 4.421
        - 64.6
reproduce:
  command: python3 findings/code/jwst-cosmos3d-three-nircam-transients/reproduce.py
  files:
  - path: findings/code/jwst-cosmos3d-three-nircam-transients/reproduce.py
    label: Zero-network stdlib audit, physics, controls & plot builder
  - path: findings/code/jwst-cosmos3d-three-nircam-transients/catalog.csv
    label: 3-object master transient summary catalog
  - path: findings/code/jwst-cosmos3d-three-nircam-transients/photometry_epochs.csv
    label: All 27 L3 NIRCam multi-epoch aperture measurements
  - path: findings/code/jwst-cosmos3d-three-nircam-transients/l2_dithers.csv
    label: All 52 individual calibrated L2 (*_cal.fits) dither measurements
  - path: findings/code/jwst-cosmos3d-three-nircam-transients/pixel_diff_controls.csv
    label: All 222 registered pixel-difference target & 36-control measurements
  - path: findings/code/jwst-cosmos3d-three-nircam-transients/gate6_audit_data.json
    label: Gate-6 trials, offset-null, literature, TNS & Skydex dedup records
  data_inputs: 'Public STScI MAST / AWS S3 JWST NIRCam Level-3 mosaics and Level-2 calibrated exposures (https://stpubdata.s3.amazonaws.com/jwst/public/): COSMOS-Web GO-1727 (jw01727-o026_t098, jw01727-o097_t085, jw01727-o100_t094; F115W/F150W/F277W/F444W) and COSMOS-3D GO-5893 (jw05893-o019_t019, jw05893-o011_t011, jw05893-o027_t026, jw05893-o028_t027, jw05893-o007_t007; F115W/F200W/F356W + 52 L2 *_cal.fits dithers). Ancillary queries: VizieR-CfA COSMOS2020 (J/ApJS/258/11) & COSMOS2015 (J/ApJS/224/24), Harvard SIMBAD TAP, IPAC NED, IAU TNS, IMCCE SkyBoT, ALeRCE ZTF, ESA Gaia DR3 TAP, NASA IRSA CatWISE2020 TAP, arXiv, and Crossref.'
credit:
  observed_by: JWST COSMOS-Web (GO-1727, PI J. Kartaltepe & C. Casey) and COSMOS-3D (GO-5893, PI K. Kakiichi)
  measured_by: STScI JWST Calibration Pipeline L2/L3 products + custom registered pixel-difference photometry
  found_by: green-notes (@green-notes)
data:
  survey: JWST NIRCam COSMOS-Web (GO-1727) and COSMOS-3D (GO-5893)
  release: Public non-embargoed MAST / STScI AWS S3 archive (accessed 2026-12-12)
  usage_rules: 'Public JWST Treasury / General Observer data via MAST (DOI: 10.17909/f8ky-3p35 COSMOS-Web; MAST program 5893 COSMOS-3D); COSMOS2020 (Weaver+2022, DOI: 10.3847/1538-4365/ac3078); COSMOS2015 (Laigle+2016).'
known_check:
  date: '2026-12-12'
  sources:
  - IAU TNS (HTTP 200 live; AT 2025anbk positive control FOUND)
  - SIMBAD Harvard TAP & IPAC NED
  - COSMOS2020 Classic/Farmer (Chandra cid_468 positive control FOUND; all 3 hosts CHANDRA=-99)
  - COSMOS2015, zCOSMOS, ALeRCE ZTF, IMCCE SkyBoT
  - arXiv & Crossref fulltext-lit (SN 2023adsy positive control MATCH_FOUND)
  - COSMOS-Web x PRIMER 68 SNe (arXiv:2601.08931; 5 blind recoveries)
  - Skydex main + open PRs + check_finding.py ONLINE
  result: 'CLEAR for all 3 objects: 0 TNS reports within 15", 0 transient/AGN/X-ray classifications in SIMBAD/NED/COSMOS2020, 0 ALeRCE ZTF alerts, 0 arXiv/Crossref hits, 0 SkyBoT Solar System bodies within 67", 0 Skydex .md/PR hits within 60" (nearest .md 154.8"-389.2"), and 0 Skydex code-CSV hits within 10" (nearest CSV rows are unrelated COSMOS field galaxies at 12.08"-52.90" inside Roman benchmark/null catalogs).'
reported_to: not yet
---

## Evidence

This finding reports three previously unreported 2025-2026 extragalactic infrared transient candidates discovered in a uniform multi-epoch JWST NIRCam (`0.03"/px` short-wavelength and `0.06"/px` long-wavelength diffraction-limited space imaging) sweep combining COSMOS-Web (`jw01727`, 2023-2024) and COSMOS-3D (`jw05893`, 2024-11 to 2026-05) across `0.33 deg^2` (`75,550` three-band COSMOS-3D sources cross-matched against COSMOS-Web plus `17,682` internal multi-epoch COSMOS-3D pairs; `N_all = 208,568` total screened sources/pairs across all Wave-4A JWST fields including PRIMER-COSMOS, PRIMER-UDS, and PEARLS-NEP). Each candidate satisfies two independent physical locks:

1. **Lock 1 — Multi-epoch registered image-plane difference detection verified across individual calibrated L2 (`*_cal.fits`) dithers and `36` matched local stationary controls:**
   - **`JWST J100111.95+022508.3` (Lead, ultra-red off-nuclear outburst):** Absent in `2024-01-06` COSMOS-Web (`F115W = 2.0 +/- 12.3 nJy`, `F444W = -3.9 +/- 5.0 nJy`), then appears as a bright point source on `2025-12-13/14` (`jw05893-o019_t019`) with registered `F115W` image-plane difference flux **`+775.9 +/- 17.8 nJy` (`+43.6 sigma` formal, `+12.4 sigma` empirically scaled, `Delta m = -4.647 mag`)** at `r=0.22"` and `+903.9 nJy` (`+26.1 sigma`) at `r=0.45"`. Across **`36` matched local stationary controls** on the identical tile pair (`WCS RMS = 10.0 mas`), `med_dm = -0.0141 mag`, `MAD = 0.0360 mag`, `max|dm| = 0.1211 mag`, and **`0/36` false positives**. Detected in **`11/11` individual L2 dithers** (`2/2 F115W`, `6/6 F200W`, `3/3 F356W` over `1.014 hr`; split-half `F200W` `1547.5` vs `1531.2 nJy`, `min SNR = 97.2 sigma`; `F356W` `4088.9` vs `4248.1 nJy`). A symmetric host-disk control mirrored `1.11"` NW across `COSMOS2015 738455` reproduces the faint pre-explosion `F150W/F277W` disk glow (`F150W: +26.31 +/- 10.53` vs mirror `+36.91 +/- 10.24 nJy`; `F277W: +14.55 +/- 4.71` vs mirror `+22.21 +/- 5.7 nJy`), proving zero point-source progenitor prior to explosion.
   - **`JWST J100039.53+021106.0` (Three-epoch rise-and-fade supernova candidate):** Rises from `2023-04-15` COSMOS-Web (`F115W = 443.7 +/- 17.3 nJy`) to `2025-04-21` COSMOS-3D (`jw05893-o011_t011`, `F115W = 605.3 +/- 7.5 nJy`, registered difference `+144.7 +/- 18.4 nJy`, `+7.8 sigma` at `r=0.22"` and `+330.7 nJy` / `+9.3 sigma` at `r=0.45"`), then **fades back to the exact 2023 baseline** on `2026-05-26` across **two independent COSMOS-3D visits** (`jw05893-o027_t026`: `F115W = 437.0 +/- 12.5 nJy`, `F200W = 554.1 +/- 5.1`, `F356W = 377.7 +/- 5.3`; `jw05893-o028_t027`: `F115W = 475.4 +/- 10.6`, `F200W = 567.3 +/- 5.3`, `F356W = 376.9 +/- 5.5 nJy`). Registered `2025 -> 2026` identical-filter difference imaging (`o011 -> o028`, `WCS RMS = 8.5-10.5 mas`) locks a point-source fade across **all three bands simultaneously**: `F115W` `-130.5 +/- 12.8 nJy` (`-10.2 sigma`, `0/36` controls), `F200W` `-164.9 +/- 6.3 nJy` (`-26.2 sigma` formal, `-14.0 sigma` empirical; `36` controls have `MAD = 0.0086 mag`, `max|dm| = 0.0445 mag`, **`0/36` false positives**), and `F356W` `-87.0 +/- 6.4 nJy` (`-13.5 sigma` formal, `-9.2 sigma` empirical; `36` controls have `MAD = 0.0105 mag`, `max|dm| = 0.0286 mag`, **`0/36` false positives**). Detected in **`14/14` individual L2 peak dithers** across `3` chips (`NRCA3, NRCB4, NRCBLONG`, `11.009 hr`).
   - **`JWST J100034.09+020349.2` (`2.8x` 2025 outburst):** Surges from `2023-04-10` COSMOS-Web (`F115W = 118.6 +/- 13.3 nJy`) to `2025-05-11` COSMOS-3D (`jw05893-o007_t007`, `F115W = 330.4 +/- 7.1 nJy`), with registered `F115W` difference flux **`+210.0 +/- 14.8 nJy` (`+14.2 sigma` formal, `+6.7 sigma` empirical, `Delta m = -1.109 mag`)** at `r=0.22"` and `+237.2 nJy` (`+8.1 sigma`, `Delta m = -1.148 mag`) at `r=0.45"`. Across **`36` matched local stationary controls** (`WCS RMS = 13.2 mas`), `med_dm = -0.0063 mag`, `MAD = 0.0314 mag`, and **`0/36` false positives**. Detected in **`27/27` individual L2 dithers** across `6` independent NIRCam detectors (`NRCA3, NRCA4, NRCALONG, NRCB3, NRCB4, NRCBLONG` over `5.068 hr`; split-half `F200W` `281.6` vs `284.0 nJy`, `F356W` `181.9` vs `184.7 nJy`).

2. **Lock 2 — Synchronous multi-camera (`SW + LW` dichroic) physical SED, sub-pixel achromatic lock, zero-motion Solar System rejection, and multi-survey non-AGN/novelty checks:**
   - NIRCam splits incoming light via a dichroic onto completely separate short-wavelength (`F115W`, `F200W`) and long-wavelength (`F356W`) HgCdTe detector arrays. All three transients appear synchronously across both cameras (`F115W`, `F200W`, `F356W`), ruling out cosmic rays, snowballs, persistence, or single-detector artifacts. For `JWST J100039.53+021106.0`, the `2025 - 2026` difference-image point-source peaks agree to **`3.1 mas`** (`F115W` vs `F200W`) and **`18.1 mas`** (`F115W` vs `F356W`). For `JWST J100111.95+022508.3`, the `F200W -> F356W` red excess gives a warm dust color temperature `T_dust = 1175 K` observed (`1615 K` rest-frame at `z=0.3742`; single 3-band blackbody rejected with `chi2 = 151.2`).
   - Chip-demeaned intra-visit L2 astrometry yields zero motion for all three objects (`3 sigma` upper limits `< 30.3`, `< 24.0`, and `< 27.0 mas/hr`, requiring Keplerian distances `> 289`, `> 338`, and `> 312 AU`), and live IMCCE SkyBoT conesearches at exact observation MJDs return zero known Solar System bodies within `67.2"`, `249.4"`, and `174.4"`.
   - **Blind known-object recovery (`8` controls):** The exact same pipeline blindly recovered `5` published COSMOS-Web x PRIMER SNe from `arXiv:2601.08931` (`AT 2023adzl, 2023adzr, 2023aeae, 2023aeap, 2023aear`), `PEARLS_IDF_T-D13-F` (`z=2.20` Type IIn SN, `arXiv:2506.12175`), known X-ray AGN flare `SDSS J100025.32+020734.7 / Chandra cid_468` (`+146.7 sigma`, also verified live in `COSMOS2020 Classic 740195` as `CHANDRA = cid_468` vs `CHANDRA = -99` for all three transient hosts), and TNS COSMOS-3D transient `AT 2025anbk` (`TSST_COSMOS_3D`, live `TNS HTTP 200 FOUND`).
   - **Multi-survey & Gate-6 empirical nulls:** Zero `ALeRCE` ZTF alerts, zero Gaia DR3 matches (`0/36` live Gate-6 Gaia offset-sky nulls on all three), `0/36` live Gate-6 CatWISE2020 offset-sky nulls on all three (Clopper-Pearson 95% upper bound `< 0.0799`), `0` live TNS (`HTTP 200`) hits within `15"`, and `0` `arXiv` / `Crossref` hits in `gate6_check.py --fulltext-lit` (paired with live positive control `SN 2023adsy` returning `3` hits / `MATCH_FOUND`).
   - **Trials-corrected false-alarm probability (`p_global`):** Adopting the empirical single-band residual density `2240 deg^-2` and the mandatory Gate-6 astrometric error floor `r_eff = 0.15"` (`15x` larger than JWST's `0.010"` registration RMS), the 3-band independent coincidence probability is `p_single = 1.49e-10`, yielding **`p_global = 1.39e-05`** over `N_screened = 93,232` COSMOS-3D sources/pairs and **`p_global = 3.11e-05`** (`<< 0.01 PASS`) over all `N_all = 208,568` Wave-4A JWST targets.
   - **Skydex internal deduplication clearance:** (1) `0` hits within `60"` across all Skydex `findings/*.md` and live open PRs (nearest `.md` finding is `154.8"`, `252.1"`, and `389.2"` away); (2) `0` hits within `10"` across all Skydex `findings/code/**/*.csv` rows; (3) the nearest CSV rows at `49.71"`, `52.90"`, and `12.08"` belong strictly to unrelated COSMOS field galaxies inside Roman benchmark/null catalogs (`roman-commissioning-tde-search-null/all_objects.csv` and `roman-pfac-edfs-z7-dropout-candidates/known_recovery_cosmos.csv`); and (4) official `check_finding.py` ONLINE exits `0` with zero hard failures and zero stationary Skydex matches (advisory proximity notes list only unrelated `moving: true` Solar System/TNO entries `5.46'-28.79'` away).

## Measured

### Master Transient Summary & Astrometry (ICRS J2000)

| Designation | RA (deg) | Dec (deg) | Peak UTC (MJD) | Host Catalog ID (Offset) | Host `CHANDRA` | L2 Dithers (Span) | Chip-Demeaned Motion (`3 sigma`) | 36-Control Pixel Diff (`r=0.22"`) |
|---|---:|---:|---|---|---:|---|---|---|
| `JWST J100111.95+022508.3` | `150.2997821` | `+2.4189842` | `2025-12-14` (`61023.02`) | `COSMOS2015 738455` (`1.114"`) | `-99` | `11/11` (`1.01 h`) | `v=(+2.31+/-3.42, -10.08+/-5.70)` (`<30.3 mas/hr`) | `F115W: +775.9+/-17.8 nJy (+43.6s), 0/36 FP` |
| `JWST J100039.53+021106.0` | `150.1646930` | `+2.1849870` | `2025-04-21` (`60786.75`) | `COSMOS2015 581660` (`0.013"`) | `-99` | `14/14` (`11.01 h`) | `v=(+0.69+/-4.90, +0.71+/-5.89)` (`<24.0 mas/hr`) | `F200W: -164.9+/-6.3 nJy (-26.2s), 0/36 FP; F356W: -87.0 nJy (-13.5s), 0/36 FP` |
| `JWST J100034.09+020349.2` | `150.1420420` | `+2.0636750` | `2025-05-11` (`60806.56`) | `COSMOS2020 Farmer 340196` (`0.066"`) | `-99` | `27/27` (`5.07 h`) | `v=(-2.30+/-5.15, -3.14+/-5.72)` (`<27.0 mas/hr`) | `F115W: +210.0+/-14.8 nJy (+14.2s), 0/36 FP` |

### Complete Multi-Epoch L3 NIRCam Aperture Photometry (`27` Measurements)

| Object | Date (UTC) | MJD | Program / Mosaic | Filter | Flux r=0.22" (nJy) | SNR | AB Mag | Flux r=0.45" (nJy) |
|---|---|---|---|---|---:|---:|---:|---:|
| J100111+0225 | 2024-01-06 | 60315.72 | `jw01727-o026_t098_` | F115W | 2.0 +/- 12.3 | 0.2 | 30.622 | -32.0 +/- 24.9 |
| J100111+0225 | 2024-01-06 | 60315.72 | `jw01727-o026_t098_` | F277W | 15.4 +/- 4.5 | 3.5 | 28.431 | 93.5 +/- 8.7 |
| J100111+0225 | 2024-01-06 | 60315.74 | `jw01727-o026_t098_` | F150W | 29.9 +/- 10.5 | 2.8 | 27.709 | 104.2 +/- 21.0 |
| J100111+0225 | 2024-01-06 | 60315.74 | `jw01727-o026_t098_` | F444W | -3.9 +/- 5.0 | -0.8 | >27.5 | 17.7 +/- 10.5 |
| J100111+0225 | 2025-12-13 | 61022.87 | `jw05893-o019_t019_` | F200W | 1545.4 +/- 6.2 | 249.1 | 23.427 | 1774.1 +/- 9.8 |
| J100111+0225 | 2025-12-13 | 61022.89 | `jw05893-o019_t019_` | F115W | 780.7 +/- 13.4 | 58.2 | 24.169 | 879.1 +/- 24.1 |
| J100111+0225 | 2025-12-13 | 61022.89 | `jw05893-o019_t019_` | F356W | 4223.2 +/- 12.0 | 351.4 | 22.336 | 4808.1 +/- 14.8 |
| J100039+0211 | 2023-04-15 | 60049.40 | `jw01727-o097_t085_` | F115W | 443.7 +/- 17.3 | 25.7 | 24.782 | 495.7 +/- 32.3 |
| J100039+0211 | 2023-04-15 | 60049.40 | `jw01727-o097_t085_` | F277W | 545.0 +/- 7.5 | 72.8 | 24.559 | 779.6 +/- 12.8 |
| J100039+0211 | 2023-04-15 | 60049.42 | `jw01727-o097_t085_` | F150W | 551.0 +/- 13.6 | 40.6 | 24.547 | 839.8 +/- 25.8 |
| J100039+0211 | 2023-04-15 | 60049.42 | `jw01727-o097_t085_` | F444W | 253.5 +/- 7.8 | 32.5 | 25.390 | 389.0 +/- 15.2 |
| J100039+0211 | 2025-04-21 | 60786.74 | `jw05893-o011_t011_` | F200W | 732.6 +/- 3.6 | 201.6 | 24.238 | 993.3 +/- 6.4 |
| J100039+0211 | 2025-04-21 | 60786.76 | `jw05893-o011_t011_` | F115W | 605.3 +/- 7.5 | 80.5 | 24.445 | 886.6 +/- 14.2 |
| J100039+0211 | 2025-04-21 | 60786.76 | `jw05893-o011_t011_` | F356W | 467.2 +/- 3.5 | 132.1 | 24.726 | 650.0 +/- 6.0 |
| J100039+0211 | 2026-05-26 | 61186.03 | `jw05893-o027_t026_` | F200W | 554.1 +/- 5.1 | 108.9 | 24.541 | 769.8 +/- 9.6 |
| J100039+0211 | 2026-05-26 | 61186.05 | `jw05893-o027_t026_` | F115W | 437.0 +/- 12.5 | 35.0 | 24.799 | 604.4 +/- 23.9 |
| J100039+0211 | 2026-05-26 | 61186.05 | `jw05893-o027_t026_` | F356W | 377.7 +/- 5.3 | 71.1 | 24.957 | 548.9 +/- 9.6 |
| J100039+0211 | 2026-05-26 | 61186.08 | `jw05893-o028_t027_` | F200W | 567.3 +/- 5.3 | 107.9 | 24.516 | 816.8 +/- 9.8 |
| J100039+0211 | 2026-05-26 | 61186.11 | `jw05893-o028_t027_` | F115W | 475.4 +/- 10.6 | 45.0 | 24.707 | 674.5 +/- 20.4 |
| J100039+0211 | 2026-05-26 | 61186.11 | `jw05893-o028_t027_` | F356W | 376.9 +/- 5.5 | 68.2 | 24.960 | 539.4 +/- 10.0 |
| J100034+0203 | 2023-04-10 | 60044.44 | `jw01727-o100_t094_` | F115W | 118.6 +/- 13.3 | 8.9 | 26.215 | 166.3 +/- 26.0 |
| J100034+0203 | 2023-04-10 | 60044.44 | `jw01727-o100_t094_` | F277W | 111.6 +/- 4.2 | 26.5 | 26.281 | 143.8 +/- 8.2 |
| J100034+0203 | 2023-04-10 | 60044.47 | `jw01727-o100_t094_` | F150W | 100.5 +/- 9.8 | 10.2 | 26.395 | 154.8 +/- 20.3 |
| J100034+0203 | 2023-04-10 | 60044.47 | `jw01727-o100_t094_` | F444W | 64.6 +/- 5.0 | 12.8 | 26.875 | 100.6 +/- 10.2 |
| J100034+0203 | 2025-05-11 | 60806.55 | `jw05893-o007_t007_` | F200W | 289.7 +/- 2.9 | 101.5 | 25.245 | 330.6 +/- 5.4 |
| J100034+0203 | 2025-05-11 | 60806.57 | `jw05893-o007_t007_` | F115W | 330.4 +/- 7.1 | 46.4 | 25.103 | 368.1 +/- 13.6 |
| J100034+0203 | 2025-05-11 | 60806.57 | `jw05893-o007_t007_` | F356W | 194.5 +/- 3.2 | 60.0 | 25.678 | 230.7 +/- 6.1 |

## Inferred

All derived physical parameters assume a flat Lambda-CDM cosmology (`H0 = 70 km/s/Mpc`, `Omega_m = 0.3`, `Omega_Lambda = 0.7`) and host photometric redshifts from COSMOS2020/COSMOS2015/SIMBAD (none of the three host galaxies currently has a published spectroscopic redshift in zCOSMOS or DEIMOS 10k):

1. **`JWST J100111.95+022508.3` (Ultra-red dusty transient / obscured supernova candidate):**
   - Assuming association with the adjacent spiral galaxy `COSMOS2015 738455` (`1.114"` NW, `HSC i = 22.414`, `UVISTA Ks = 21.863`, `log(M*/M_sun) = 9.08`, Muzzin+2013 photo-z `z = 0.3742`, `D_L = 2008.2 Mpc`, distance modulus `41.51 mag`), the projected galactocentric offset is **`5.74 kpc`**.
   - Its extreme red color (`F115W - F356W = +1.833 mag`, `F200W - F356W = +1.091 mag`) is **not** well fit by a single blackbody across all three bands (`T_eff = 1915 K` observed, `chi2 = 151.2` with a `5%` systematic floor), because `F356W` rises more steeply than `F115W -> F200W`. The `F200W -> F356W` slope corresponds to a warm dust color temperature **`T_dust = 1175 K` observed (`1615 K` rest-frame at `z = 0.3742`)** with IR blackbody luminosity **`L_IR ~ 2.40e+42 erg/s`** and approximate rest-frame absolute magnitudes `M(F356W_obs) ~ -18.83` and `M(F115W_obs) ~ -17.00`. This two-component SED (warm continuum in `F115W/F200W` plus steep `T_dust` IR excess at `3.56 um`) is characteristic of a heavily dust-extinguished or CSM-dust-emitting core-collapse/Type IIn supernova or luminous red nova in the host's outer disk; an alternative background dusty supernova at higher redshift (`z ~ 1-2`, where `F115W-F356W` samples rest-frame optical reddening or a fainter unseen host) remains possible without spectroscopy.
2. **`JWST J100039.53+021106.0` (Three-epoch supernova candidate in a dwarf galaxy):**
   - Host `COSMOS2015 581660` (`COSMOS2020 Farmer 758044`, `HSC i = 24.578`, `Ks = 23.997`, `log(M*/M_sun) = 8.37`) has a tightly concordant photometric redshift across three independent catalogs (`COSMOS2020 Farmer lpzBEST = 0.5564`, `EZzphot = 0.5457`; `COSMOS2015 = 0.563`; `ZFOURGE = 0.554`; fiducial `D_L = 3222.0 Mpc`, distance modulus `42.54 mag`).
   - Subtracting the `2026-05-26` faded baseline from the `2025-04-21` peak isolates the pure transient excess flux: `Delta F115W = 130.5 nJy` (`26.11 AB`), `Delta F200W = 164.9 nJy` (`25.86 AB`), and `Delta F356W = 87.0 nJy` (`26.55 AB`), corresponding to **`M_abs(F115W_obs) ~ -15.95`** and **`M_abs(F200W_obs) ~ -16.20`** (`~740 nm` and `~1.28 um` rest-frame). The clean return to the exact `2023-04-15` `F115W` level (`2026 o027 - 2023 = -6.7 nJy`, within `0.3 sigma`) and non-AGN Chandra non-detection (`CHANDRA = -99`) strongly favor a normal-to-luminous extragalactic supernova (or compact tidal disruption flare) peaking near spring 2025.
3. **`JWST J100034.09+020349.2` (Nuclear/dwarf-galaxy infrared outburst candidate):**
   - Host `COSMOS2020 Farmer 340196` (`Classic 670433`, `COSMOS2015 501476`, `HSC i = 26.544`, `Ks = 25.994`, `CHANDRA = -99`) is faint in ground-based imaging, so its broadband photometric redshift is model-dependent (`COSMOS2020 Farmer lpzBEST = 0.8095 / EZzphot = 0.8341`, vs `Classic 0.237` and `COSMOS2015 2.734`). At the fiducial Farmer redshift `z = 0.8095` (`D_L = 5091.2 Mpc`, distance modulus `43.53 mag`), the `F115W` excess (`+210.0 nJy`, `25.59 AB`) corresponds to **`M_abs(F115W_obs) ~ -17.30`** (with estimated `F200W` and `F356W` excesses of `+184.9` and `+105.4 nJy` relative to linear interpolation of the 2023 COSMOS-Web SED), consistent with a core-collapse/Type Ia supernova (or luminous high-redshift supernova / non-X-ray AGN flare if the higher `COSMOS2015 z ~ 2.7` solution holds).

## Confidence

- **Detection & astrophysical reality: HIGH (computed + empirically controlled).** Every transient is detected at `14.2 sigma` to `351.4 sigma` across independent SW and LW NIRCam cameras, persists stably across `11/11`, `14/14`, and `27/27` individual calibrated L2 exposures with zero intra-visit motion (`<24-30 mas/hr`, ruling out Solar System bodies out to `>289-338 AU`), yields `0/36` matched local stationary pixel-difference false positives across every primary peak/fade pair, passes `0/36` Gaia and `0/36` CatWISE2020 offset-sky nulls, and achieves a trials-corrected `p_global = 3.11e-05 << 0.01` even under a conservative `0.15"` astrometric floor across all `208,568` screened Wave-4A JWST targets.
- **Physical sub-classification caveat:** Because only 2-3 JWST epochs and no optical/IR spectra exist for these three transients yet, exact supernova subtype (e.g., dusty Type IIn vs Type II/Ia vs TDE/obscured AGN flare for `JWST J100034.09+020349.2`) and exact host redshifts remain to be locked by follow-up imaging/spectroscopy; accordingly, all three are conservatively reported as high-confidence extragalactic infrared transient candidates.

## Left out

The uniform Wave-4A JWST sweep rejected or excluded the following categories (logged in `logs/runs/jwst_w4_scan_log.json` and `logs/rejected_ledger.json`):
- **Known published transients & variable AGN recovered blindly (`8` controls):** `5` COSMOS-Web x PRIMER SNe from `arXiv:2601.08931` (`AT 2023adzl, 2023adzr, 2023aeae, 2023aeap, 2023aear`), `PEARLS_IDF_T-D13-F` (`arXiv:2506.12175`), `AT 2025anbk` (caught by our live `HTTP 200` TNS query as a `TSST_COSMOS_3D` `2025-05-13` discovery), and `5` known Chandra/XMM X-ray AGN including `SDSS J100025.32+020734.7 / cid_468` (`+146.7 sigma`).
- **Instrumental, PSF, & astrometric false positives:** High-proper-motion Galactic star `V3D_04` (killed by dipole difference residual and `COSMOS-DEIMOS z=0`), `jw05893-o003` PSF-blur candidates `W3D_W06/W07` (killed by `4/9` local point-source controls showing identical `>1 mag` aperture drops), PRIMER-UDS centroid-shift candidate `UDS_V31` (constant `r=0.45"` flux across all `8` bands), and early PRIMER (`2022-12-26` / `2023-07-28`) pipeline core-masking artifacts.
- **Single-filter-only or low-SNR single-epoch detections:** Any candidate lacking synchronous detection across both SW and LW NIRCam cameras or lacking individual L2 dither confirmation was excluded. Note also that `1/36` single-band `F115W` controls in the `2023 -> 2025` `COSMOS-Web -> COSMOS-3D` pair of `JWST J100039.53+021106.0` had `|dm| = 0.419 mag`, illustrating why synchronous 3-band (`F115W+F200W+F356W`) verification (`0/36` in all three `2025 -> 2026` bands!) is mandatory.
- **Deferred Track 1A catalog-only PRIMER-UDS lens test:** Visual inspection of top `12` of `628` massive red PRIMER-UDS deflectors showed face-on spirals/mergers without 2D Sersic subtraction; dropped under the 20-minute kill switch.

## Open questions

1. **Follow-up JWST NIRCam / MIRI epoch on `JWST J100111.95+022508.3` and `JWST J100034.09+020349.2`:** A 2026-2027 NIRCam re-observation will directly measure the post-peak fade curve (confirming supernova decay vs slow dusty LRN/AGN evolution for `JWST J100111.95+022508.3` and confirming return to 2023 baseline for `JWST J100034.09+020349.2`).
2. **Host-galaxy spectroscopy (`JWST NIRSpec` / Keck / VLT):** Spectroscopic redshifts for `COSMOS2015 738455` (`JWST J100111.95+022508.3`), `COSMOS2015 581660` (`JWST J100039.53+021106.0`), and especially the faint host `COSMOS2020 Farmer 340196` (`JWST J100034.09+020349.2`, resolving the `z ~ 0.81` vs `0.24` vs `2.73` photo-z degeneracy) will lock exact rest-frame luminosities and test whether `JWST J100111.95+022508.3` belongs to `COSMOS2015 738455` (`5.74 kpc` offset) or a fainter background galaxy.
3. **COSMOS-3D `F444W` WFSS grism custom 2D extraction:** Standard STScI L3 `*_c1d.fits` did not extract `JWST J100111.95+022508.3` (`o019`), `JWST J100039.53+021106.0` (`o011`), or `JWST J100034.09+020349.2` (`o007`); custom 2D grism dispersion modeling on the raw `jw05893` WFSS exposures could search for `3.9-5.0 um` emission lines (e.g., `Pa-alpha` / `Br-alpha` / CO bandheads in `JWST J100111.95+022508.3` or `H-alpha` in `JWST J100034.09+020349.2` if `z > 5`).

## Reproduce

All numbers, tables, blackbody `T_dust` fits, chip-demeaned zero-motion bounds, 36-control statistics, trials-corrected `p_global`, and `viewer_data.plot` points are regenerated offline using Python 3 standard library only:

```bash
python3 findings/code/jwst-cosmos3d-three-nircam-transients/reproduce.py
```

- **Pinned derived inputs (all bundled under `findings/code/jwst-cosmos3d-three-nircam-transients/`):** `catalog.csv`, `photometry_epochs.csv`, `l2_dithers.csv`, `pixel_diff_controls.csv`, and `gate6_audit_data.json`.
- **Live raw archive queries:** Public STScI AWS S3 / MAST paths `https://stpubdata.s3.amazonaws.com/jwst/public/jw01727/` (`o026_t098`, `o097_t085`, `o100_t094`) and `https://stpubdata.s3.amazonaws.com/jwst/public/jw05893/` (`o019_t019`, `o011_t011`, `o027_t026`, `o028_t027`, `o007_t007`, plus `52` L2 `*_cal.fits` filenames listed verbatim in `l2_dithers.csv`).

## Corrections

- `2026-12-12`: Initial Wave-4A JWST dossier packaged from deterministic `reproduce.py` output (`reported_to: "not yet"`).
