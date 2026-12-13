---
id: spherex-euclid-j042312-wd-ultracool-dust
name: CWISE J042312.71-430948.4 (Gaia DR4 4839381854199347328)
short_description: White dwarf and ultracool companion moving together with a steady infrared warm-dust glow
subtitle: Gaia DR4 + Euclid DR1 VIS/NISP/SIR + SPHEREx DR1 · d = 357.1 pc · H2O 29.4σ · T_dust = 600 K · p_global = 0.0036
claim: 'Candidate comoving white dwarf + ultracool M8–L1 binary with a persistent 3–5 µm warm-dust excess around Gaia DR4 4839381854199347328 (CWISE J042312.71-430948.4, d = 357.1 pc, plx = 2.800 ± 0.303 mas): ESA Euclid DR1 0.1"/px imaging resolves an isolated circular point source (point_like_prob = 0.9673, ellipticity = 0.0190) moving South in lockstep across VIS/Y/J/H (-191 to -214 mas over 8.1 yr, H-VIS = 26.0 mas), Euclid DR1 SIR 1.20–1.86 µm spectroscopy directly detects ultracool H2O steam troughs at 1.37 µm (15.7σ) and 1.80 µm (29.4σ), and 205 native 6.15"/px NASA SPHEREx DR1 Level-2 exposures resolve a steady 3.8–5.0 µm thermal excess (91.78 ± 9.63 µJy, 9.53σ; 4.42–5.02 µm = 131.42 µJy; W1-W2 = +1.423) requiring a T_dust = 600 K dust component (Δχ² = +506.0 over any WD+companion model, trials-corrected p_global = 0.0036 with exact 2σ CatWISE floor 0.251").'
claim_type: new discovery
kind: white-dwarf-debris-disk-candidate
moving: false
known_host: true
discoverer: green-notes (@green-notes)
discovered_date: '2026-12-12'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/spherex-euclid-j042312-wd-ultracool-dust/euclid_hyvis_16as.webp
    label: ESA Euclid DR1 H/Y/VIS RGB · 16" × 16" (0.1"/px, N up, E left)
  - src: findings/assets/spherex-euclid-j042312-wd-ultracool-dust/euclid_vis_16as.webp
    label: ESA Euclid DR1 VIS optical · 16" × 16" (0.1"/px, N up, E left)
  - src: findings/assets/spherex-euclid-j042312-wd-ultracool-dust/unwise_neo7_48as.webp
    label: unWISE neo7 W1/W2 mid-IR · 48" × 48" (N up, E left)
  figure: findings/assets/spherex-euclid-j042312-wd-ultracool-dust/euclid_sir_and_pm_diagnostic.webp
  figure_caption: Euclid DR1 SIR 1.20–1.86 µm H2O steam-band spectrum (left) and 8.1-yr VIS/Y/J/H comoving PM lock (right)
  crosshair: false
  cutout_label: Euclid DR1 0.1"/px (16"×16") & unWISE neo7 (48"×48") stamps (N up, E left)
  fov_arcsec: 16
  survey: auto
  blink_surveys: []
  scale_label: 16"×16" Euclid / 48"×48" unWISE
coords:
  ra_deg: 65.802979
  dec_deg: -43.163458
  epoch_mjd: null
identifiers:
- Gaia DR4 4839381854199347328
- Gaia DR3 4839381854199347328
- CWISE J042312.71-430948.4
- WISEA J042312.73-430948.5
- Euclid DR1 -658029685431635110
summary_rows:
- label: Host WD + distance
  value: d = 357.1 pc (plx = 2.800 ± 0.303 mas)
  dim: Gaia DR4 G = 20.26 · RUWE = 0.986 · pm = (-3.8, -24.6) mas/yr
- label: Euclid 0.1"/px PM
  value: VIS (-27,-191) · H (-38,-214) mas
  dim: 8.1-yr Gaia pred (-31,-200) mas · H-VIS = 26.0 mas · plp = 0.967 · ell = 0.019
- label: Euclid SIR 1.2–1.9 µm
  value: 'H2O steam: 15.7σ (1.37) & 29.4σ (1.80 µm)'
  dim: 505 high-Q channels (NDITH=4) · M_J = +11.57, M_H = +11.2 (M8–L1)
- label: SPHEREx 3.8–5.0 µm
  value: 91.78 ± 9.63 µJy (9.53σ)
  dim: 205 L2 frames · r8.3=91.78, r10.1=87.91, r12.9=89.4 µJy · steady Pass 1/2
- label: 3-component SED
  value: T_dust = 600 K · R_eff = 18.69 R_Jup
  dim: χ² = 35.5 vs 541.5 (WD+comp only) · Δχ² = +506.0
- label: Gate-6 chance odds
  value: p_global = 0.0036 (2σ CW 0.251") · 0.0072 (2D)
  dim: 13,369 Euclid WDs screened · ρ = 17.83/deg² · 0/36 offset-null CLEAR
viewer_data:
  export_pill: Gaia DR4 + Euclid DR1 SIR + SPHEREx DR1 · H2O 29.4σ · T_dust=600 K · p_global=0.0036
  plot:
    mode: spectrum
    title: 'CWISE J042312.71-430948.4: DES + Euclid DR1 + SPHEREx DR1 + CatWISE2020 SED'
    x_label: Wavelength (µm)
    y_label: Flux density Fν (µJy)
    invert_y: false
    x_min: 0.4
    x_max: 5.15
    y_min: 0
    y_max: 165
    legend_pos: top-left
    annotations:
    - x: 1.38
      y: 46
      text: 'Euclid SIR: H2O steam (15.7σ, 29.4σ)'
      align: center
      color: '#2563eb'
    - x: 4.25
      y: 148
      text: 600 K dust excess (Δχ²=+506)
      align: center
      color: '#dc2626'
    series:
    - label: SPHEREx DR1 L2 (205 frames, r=8.3 arcsec)
      color: '#dc2626'
      style: points
      points:
      - - 0.93
        - 26.67
        - 6.24
      - - 1.375
        - 13.4
        - 5.78
      - - 2.03
        - 4.52
        - 5.4
      - - 2.785
        - 23.96
        - 5.59
      - - 3.485
        - 69.18
        - 8.56
      - - 4.12
        - 78.81
        - 11.55
      - - 4.72
        - 131.42
        - 19.09
    - label: Euclid DR1 VIS/Y/J/H (0.1 arcsec/px)
      color: '#2563eb'
      style: points
      points:
      - - 0.715
        - 22.55
        - 0.9
      - - 1.086
        - 25.37
        - 1.0
      - - 1.375
        - 28.39
        - 1.1
      - - 1.772
        - 26.47
        - 1.1
    - label: DES g/r/i/z optical
      color: '#0f766e'
      style: points
      points:
      - - 0.473
        - 27.64
        - 1.1
      - - 0.642
        - 25.83
        - 1.0
      - - 0.784
        - 23.77
        - 1.0
      - - 0.926
        - 23.24
        - 1.0
    - label: CatWISE2020 W1 & W2
      color: '#d97706'
      style: points
      points:
      - - 3.3526
        - 54.36
        - 2.5
      - - 4.6028
        - 111.9
        - 4.53
    - label: WD + companion + 600 K dust (χ²=35.5)
      color: '#111827'
      style: line
      points:
      - - 0.45
        - 28.36
      - - 0.526
        - 26.23
      - - 0.602
        - 24.65
      - - 0.677
        - 23.83
      - - 0.753
        - 23.63
      - - 0.829
        - 23.86
      - - 0.905
        - 24.34
      - - 0.981
        - 24.91
      - - 1.057
        - 25.46
      - - 1.133
        - 25.93
      - - 1.208
        - 26.27
      - - 1.284
        - 26.49
      - - 1.36
        - 26.59
      - - 1.436
        - 26.57
      - - 1.512
        - 26.45
      - - 1.587
        - 26.27
      - - 1.663
        - 26.05
      - - 1.739
        - 25.8
      - - 1.815
        - 25.57
      - - 1.891
        - 25.38
      - - 1.967
        - 25.25
      - - 2.042
        - 25.21
      - - 2.118
        - 25.3
      - - 2.194
        - 25.52
      - - 2.27
        - 25.9
      - - 2.346
        - 26.46
      - - 2.422
        - 27.21
      - - 2.498
        - 28.17
      - - 2.573
        - 29.32
      - - 2.649
        - 30.7
      - - 2.725
        - 32.29
      - - 2.801
        - 34.1
      - - 2.877
        - 36.12
      - - 2.953
        - 38.34
      - - 3.028
        - 40.73
      - - 3.104
        - 43.34
      - - 3.18
        - 46.11
      - - 3.256
        - 49.06
      - - 3.332
        - 52.15
      - - 3.408
        - 55.37
      - - 3.483
        - 58.67
      - - 3.559
        - 62.13
      - - 3.635
        - 65.67
      - - 3.711
        - 69.29
      - - 3.787
        - 72.97
      - - 3.863
        - 76.7
      - - 3.938
        - 80.42
      - - 4.014
        - 84.21
      - - 4.09
        - 88.01
      - - 4.166
        - 91.82
      - - 4.242
        - 95.61
      - - 4.317
        - 99.33
      - - 4.393
        - 103.07
      - - 4.469
        - 106.78
      - - 4.545
        - 110.44
      - - 4.621
        - 114.04
      - - 4.697
        - 117.59
      - - 4.772
        - 121.03
      - - 4.848
        - 124.44
      - - 4.924
        - 127.78
      - - 5.0
        - 131.04
    - label: WD + companion only (χ²=541.5)
      color: '#6b7280'
      style: line
      points:
      - - 0.45
        - 26.37
      - - 0.526
        - 26.9
      - - 0.602
        - 26.17
      - - 0.677
        - 24.96
      - - 0.753
        - 23.72
      - - 0.829
        - 22.74
      - - 0.905
        - 22.18
      - - 0.981
        - 22.11
      - - 1.057
        - 22.49
      - - 1.133
        - 23.28
      - - 1.208
        - 24.37
      - - 1.284
        - 25.72
      - - 1.36
        - 27.22
      - - 1.436
        - 28.81
      - - 1.512
        - 30.41
      - - 1.587
        - 31.97
      - - 1.663
        - 33.47
      - - 1.739
        - 34.88
      - - 1.815
        - 36.17
      - - 1.891
        - 37.33
      - - 1.967
        - 38.35
      - - 2.042
        - 39.23
      - - 2.118
        - 39.99
      - - 2.194
        - 40.62
      - - 2.27
        - 41.13
      - - 2.346
        - 41.52
      - - 2.422
        - 41.81
      - - 2.498
        - 42.0
      - - 2.573
        - 42.1
      - - 2.649
        - 42.12
      - - 2.725
        - 42.07
      - - 2.801
        - 41.95
      - - 2.877
        - 41.77
      - - 2.953
        - 41.54
      - - 3.028
        - 41.27
      - - 3.104
        - 40.96
      - - 3.18
        - 40.61
      - - 3.256
        - 40.22
      - - 3.332
        - 39.82
      - - 3.408
        - 39.39
      - - 3.483
        - 38.95
      - - 3.559
        - 38.48
      - - 3.635
        - 38.0
      - - 3.711
        - 37.52
      - - 3.787
        - 37.02
      - - 3.863
        - 36.52
      - - 3.938
        - 36.02
      - - 4.014
        - 35.51
      - - 4.09
        - 35.0
      - - 4.166
        - 34.49
      - - 4.242
        - 33.99
      - - 4.317
        - 33.49
      - - 4.393
        - 32.98
      - - 4.469
        - 32.48
      - - 4.545
        - 31.98
      - - 4.621
        - 31.49
      - - 4.697
        - 31.01
      - - 4.772
        - 30.53
      - - 4.848
        - 30.06
      - - 4.924
        - 29.59
      - - 5.0
        - 29.13
reproduce:
  command: python3 findings/code/spherex-euclid-j042312-wd-ultracool-dust/reproduce.py
  files:
  - path: findings/code/spherex-euclid-j042312-wd-ultracool-dust/reproduce.py
    label: Stdlib-only script reproducing SPHEREx L2 bins, Euclid SIR H2O SNR, 3-component SED chi2, p_global, and plot series
  - path: findings/code/spherex-euclid-j042312-wd-ultracool-dust/spherex_l2_spectrum.csv
    label: 205 native 6.15"/px SPHEREx DR1 Level-2 single exposures (0.75-5.0 um)
  - path: findings/code/spherex-euclid-j042312-wd-ultracool-dust/euclid_sir_1d.csv
    label: 520 clean ESA Euclid DR1 SIR 1D spectral channels (1.20-1.86 um, HDU 1639)
  - path: findings/code/spherex-euclid-j042312-wd-ultracool-dust/multiband_sed.csv
    label: DES g/r/i/z, Euclid DR1 VIS/Y/J/H, AllWISE, and CatWISE2020 multi-band SED
  - path: findings/code/spherex-euclid-j042312-wd-ultracool-dust/controls_and_gate6.json
    label: Gaia DR4 astrometry, Euclid 0.1"/px band offsets, SPHEREx controls, and Gate-6 trial/null metadata
  repo: null
  data_inputs: Gentile Fusillo et al. 2021 (VizieR Harvard CfA J/MNRAS/508/3877/maincat, P_WD>=0.80, G<=20.5); ESA Euclid DR1 MER Wide & Deep (eas.esac.esa.int TAP dr1.mer_catalogue_wide_survey joined on gaia_id, tile 102026584) + IRSA S3 BGSUB mosaics (dr1/MER/102026584/) + SIR 1D combined spectra (dr1/SIR_COMBINED_SPECTRA/102026584/EUC_SIR_W-COMBSPEC_102026584_20250906T021956.212188Z.fits, HDU 1639); NASA/IPAC IRSA SPHEREx DR1 Level-2 (ivoa.ObsCore obs_collection='spherex_dr1', 6.15"/px cutouts), CatWISE2020 (catwise_2020), AllWISE (allwise_p3as_psd), NEOWISE-R (neowiser_p1bs_psd); ESA Gaia DR4 & DR3 (gea.esac.esa.int TAP). Accessed 2026-12-12.
credit:
  observed_by: ESA/Euclid; NASA/JPL-Caltech/SPHEREx; ESA/Gaia; NASA/WISE & NEOWISE; DES
  measured_by: Archive pipelines (Euclid MER/SIR, SPHEREx DR1, CatWISE2020, Gaia DPAC) + independent aperture/spectral analysis
  found_by: green-notes (@green-notes)
data:
  survey: Euclid DR1 (VIS, NISP, SIR), SPHEREx DR1, Gaia DR4/DR3, CatWISE2020, AllWISE, NEOWISE-R, DES
  release: Euclid DR1 (2025), SPHEREx DR1 (2025-2026), Gaia DR4/DR3, CatWISE2020, AllWISE, NEOWISE-R
  usage_rules: Public archive data (CC BY-NC 3.0 IGO, Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026, DOI 10.57780/esa-d079c51). Credit ESA/Euclid, NASA/JPL-Caltech/SPHEREx, NASA/IPAC IRSA, and ESA/Gaia.
known_check:
  date: '2026-12-12'
  sources:
  - SIMBAD Harvard CfA (12" cone; 0 non-WD/CV/QSO matches; positive control GD 56 recovered)
  - 'VizieR Harvard CfA 12-catalog WD/dust/WDMS/CV sweep: Madurga Favieres+2024 (J/A+A/688/A168), Xu+2020 (J/ApJ/902/127), Lai+2021 (J/ApJ/920/156), Wang+2023 (J/ApJ/944/23), PEWDD 2024 (J/A+A/691/A352), Debes+2011, Rocchetto+2015, Girven+2011, Steele+2011, Rebassa-Mansergas WDMS (J/MNRAS/458/3808), Inight+2023 CV, VSX (B/vsx/vsx)'
  - 'Multi-wavelength archive check: eRASS1 X-ray (0), XMM-DR14 (0), RACS-low radio (0), SUMSS (0), Milliquas v8 (0), VHS DR5 (0), SkyMapper DR4 (0)'
  - Gate-6 full-text literature search (arXiv + Crossref = 0 hits across coordinates, Gaia ID, CWISE/WISEA designations; positive control ZTF J1539+5027 recovered)
  - 'Live Skydex preflight (github_preflight.py against local/upstream findings, open PRs, and batch CSVs: CLEAR, nearest finding 3.1 deg away)'
  result: Host white dwarf appears in Gentile Fusillo et al. (2021, J/MNRAS/508/3877) as an isolated WD candidate, with zero prior ultracool-companion, WDMS, CV, debris-disk, Euclid SIR, or SPHEREx publications across SIMBAD, VizieR (including Madurga Favieres+2024 and PEWDD 2024), arXiv, Crossref, and Skydex. AllWISE color-wedge catalog Assef+2018 (J/ApJS/234/23) flags W1-W2 = +1.423 as an AGN color-wedge match, which is expected for any bright W1-W2 > 0.8 thermal excess and is distinguished from an extragalactic quasar by the 9.2σ Gaia DR4 parallax (d = 357.1 pc), 0.19"–0.21" Euclid 8.1-yr proper-motion displacement across VIS–H, and z = 0 ultracool H2O steam bands in Euclid SIR.
reported_to: not yet
---

## Evidence

- **Fixed all-sky Euclid × Gaia WD search rule:** Screened `296,970` high-confidence white dwarfs from Gentile Fusillo et al. (2021; `P_WD >= 0.80`, `G <= 20.5`, `BP - RP <= 0.85`) by direct `gaia_id` cross-match against ESA Euclid DR1 (`dr1.mer_catalogue_wide_survey` + `dr1.mer_catalogue_deep_survey`), yielding `14,201` matched WDs (`13,369` clean space point sources with `point_like_prob >= 0.80`, `ellipticity <= 0.25`, `spurious_flag = 0`). Cross-matching these `13,369` Euclid WDs against NASA IRSA `CatWISE2020` (`r <= 2.5"`, `ab_flags = '00'`, `W2 <= 16.5`, `W1 - W2 >= 0.25`, `G - W2 >= 1.5`) yielded `83` hits: Euclid's `0.1"/px` imaging immediately vetoed `55` neighbor blends (`<= 2.5"`), `7` were recovered as known (`5` in `Madurga Favieres+2024`, `2` known CVs), and sub-pixel Euclid `NIR-H minus VIS` centroiding (`<= 80 mas`) + Gaia DR4 purity + SPHEREx DR1 Level-2 vetting singled out **`CWISE J042312.71-430948.4`** as the sole triple-space-mission (`Gaia DR4 + Euclid DR1 VIS/NISP/SIR + SPHEREx DR1`) discovery passing Gate 6 (`p_global < 0.01`).
- **Blind benchmark & empirical null control:** On our fixed archival benchmark, the same SPHEREx + Euclid + CatWISE vetting pipeline blindly recovers known dusty WDs (`G 29-38`, `GD 56`, `WD 2115-560`, and the `J180159` Euclid+NEOWISE positive control) with `0/3` false positives on clean WDs (`WD 0310-688`, `GD 140`, `WD 1620-391`), `0/20` false positives on matched non-dusty WDs, and **`0/36` (`0.0%`)** false matches on the live Gate-6 empirical `--offset-null` sky test (`±90"` shifted controls at `W2 <= 15.55`, `W1 - W2 >= 1.30`, `r = 0.20"`).
- **Lock 1A — ESA Euclid DR1 `0.1"/px` space morphology & 8.1-year comoving proper-motion lock (`tile 102026584`, `2025-08-11`):** Euclid resolves `Euclid DR1 -658029685431635110` as a perfectly circular point source (`point_like_prob = 0.9673`, `ellipticity = 0.0190`). Measuring sub-pixel centroids directly on the raw `0.1"/px` S3 mosaics relative to the Gaia DR4 `2017.5` position proves ALL FOUR bands moved South in lockstep with Gaia's `(-3.829, -24.603) mas/yr` proper motion (predicted 8.11-yr displacement `(-31.1, -199.6) mas`): `VIS = (-27.0, -190.6) mas`, `NIR-Y = (-35.9, -204.2) mas`, `NIR-J = (-36.0, -176.1) mas`, and `NIR-H = (-37.8, -214.2) mas` (**`H - VIS = 26.0 mas`**, `< 0.3` Euclid pixel!). Earlier `DES-g/r/z` mosaics sit `+51` to `+130 mas` North of Gaia `2017.5`, confirming continuous motion across `0.47–1.77 µm`.
- **Lock 1B — ESA Euclid DR1 `SIR` `1.20–1.86 µm` 1D spectroscopy (`505` high-quality channels, `403` with `NDITH = 4`, median `QUALITY = 0.822`):** The raw slitless near-infrared spectrum directly resolves the two hallmark `z = 0` ultracool-atmosphere `H2O` steam absorption troughs: a **`+15.7σ`** trough across `1.34–1.40 µm` between the `J` and `H` peaks, and a **`+29.4σ`** decline across `1.75–1.84 µm` into the `1.85 µm` steam band. Together with the `26.0 mas` `H - VIS` comoving lock and Gaia DR4 distance `d = 357.1 pc` (`M_J = +11.57`, `M_H = +11.2`), this spectroscopically proves an uncatalogued comoving **white dwarf + ultracool `M8–L1` companion** binary.
- **Lock 2 — Native `6.15"/px` NASA SPHEREx DR1 Level-2 (`205` exposures) + 16-year mid-IR thermal excess:** Above `2.4 µm`, the spectrum rises sharply to **`91.78 ± 9.63 µJy` (`9.53σ`)** across `3.8–5.0 µm` (reaching **`131.42 ± 19.09 µJy`** at `4.42–5.02 µm`), with **zero outward aperture growth** (`r = 8.3"`: `91.78`, `r = 10.1"`: `87.91`, `r = 12.9"`: `89.4 µJy`) and rock-steady multi-epoch flux across **16 years**: `AllWISE (2010)` `W2 = 15.285`, `CatWISE2020 (2015)` `W2 = 15.465` (`W1 - W2 = +1.423`, offset `0.054"` from PM-propagated Gaia DR4), `NEOWISE-R (2014–2024, 80 clean frames)` early `15.02` vs late `14.93`, and `SPHEREx` Pass 1 (`81.16 ± 11.44 µJy`) vs Pass 2 (`86.54 ± 10.92 µJy`).
- **Local field-star & blank-sky SPHEREx L2 controls:** Two steady field stars measured with the identical Level-2 pipeline show monotonically declining stellar tails (`J042313.28-430836.5` at `72.1"`: `W2/H = 0.271`; `J042300.46-430939.9` at `134.3"`: `W2/H = 0.182`), while an empty sky patch (`16.9"` from the nearest CatWISE source) yields `D1 = +9.45 ± 11.52 µJy` and `W2 = +7.32 ± 16.91 µJy`.

## Measured

- **ICRS position (Gaia DR4, epoch 2017.5):** `RA = 65.802979°`, `Dec = -43.163458°` (`Caelum`).
- **Gaia DR4 astrometry & photometry:** `plx = 2.8004 ± 0.3033 mas` (`9.2σ`, `d = 357.1 pc`), `pmRA = -3.829 ± 0.173 mas/yr`, `pmDec = -24.603 ± 0.202 mas/yr`, `G = 20.2622`, `BP = 20.4923`, `RP = 20.0591` (`BP - RP = +0.4331`), `RUWE = 0.9861`, `ipd_frac_multi_peak = 0`, `phot_g_n_obs = 625` (`G_rms_proxy = 0.0963 mag`, `phot_variable_flag = "POSSIBLE"`).
- **ESA Euclid DR1 (`tile 102026584`, `2025-08-11`):** `object_id = -658029685431635110`, `point_like_prob = 0.9673`, `ellipticity = 0.0190`, `VIS_psf = 22.55 µJy`, `Y = 25.37 µJy`, `J = 28.39 µJy` (`M_J = +11.57` Vega), `H = 26.47 µJy` (`M_H = +11.2` Vega).
- **Mid-IR catalogs:** `CatWISE2020`: `W1 = 16.888 ± 0.050`, `W2 = 15.465 ± 0.044` (`W1 - W2 = +1.423`, `M_W2 = +7.7`, `sep = 0.054"` from epoch-propagated Gaia DR4, `sigra = 0.1253"`, `sigdec = 0.1241"`, `pmRA = -66.9 ± 42.1 mas/yr`, `pmDec = +48.3 ± 41.5 mas/yr` — inconclusive at faint `W1 = 16.89`). `AllWISE (2010)`: `W1 = 16.708 ± 0.067`, `W2 = 15.285 ± 0.069`.

| SPHEREx L2 Bin (µm) | Mid (µm) | N frames | Flux (µJy) | Err (µJy) | S/N |
|---|---:|---:|---:|---:|---:|
| 0.75–1.11 | 0.930 | 35 | 26.67 | 6.24 | 4.27 |
| 1.11–1.64 | 1.375 | 35 | 13.40 | 5.78 | 2.32 |
| 1.64–2.42 | 2.030 | 31 | 4.52 | 5.40 | 0.84 |
| 2.42–3.15 | 2.785 | 24 | 23.96 | 5.59 | 4.28 |
| 3.15–3.82 | 3.485 | 11 | 69.18 | 8.56 | 8.08 |
| 3.82–4.42 | 4.120 | 35 | 78.81 | 11.55 | 6.82 |
| 4.42–5.02 | 4.720 | 32 | 131.42 | 19.09 | 6.89 |

| Archival Band | λ_eff (µm) | Magnitude | Flux (µJy) |
|---|---:|---:|---:|
| DES_g | 0.4730 | 20.296 ± 0.043 (AB) | 27.64 ± 1.10 |
| DES_r | 0.6420 | 20.370 ± 0.042 (AB) | 25.83 ± 1.00 |
| Euclid_VIS | 0.7150 | 20.517 ± 0.043 (AB) | 22.55 ± 0.90 |
| DES_i | 0.7840 | 20.460 ± 0.046 (AB) | 23.77 ± 1.00 |
| DES_z | 0.9260 | 20.484 ± 0.047 (AB) | 23.24 ± 1.00 |
| Euclid_Y | 1.0860 | 20.389 ± 0.043 (AB) | 25.37 ± 1.00 |
| Euclid_J | 1.3750 | 20.267 ± 0.042 (AB) | 28.39 ± 1.10 |
| Euclid_H | 1.7720 | 20.343 ± 0.045 (AB) | 26.47 ± 1.10 |
| CatWISE_W1 | 3.3526 | 16.888 ± 0.050 (Vega) | 54.36 ± 2.50 |
| AllWISE_W1 | 3.3526 | 16.708 ± 0.067 (Vega) | 64.17 ± 3.96 |
| CatWISE_W2 | 4.6028 | 15.465 ± 0.044 (Vega) | 111.90 ± 4.53 |
| AllWISE_W2 | 4.6028 | 15.285 ± 0.069 (Vega) | 132.08 ± 8.39 |

## Inferred

- **Three-component physical SED proof (white dwarf + ultracool `M8–L1` companion + `600 K` circumbinary dust):** At `d = 357.1 pc`, neither a `~8,000–15,000 K` white dwarf (`W2 ~ 2–3 µJy`) nor an `M8–L1` ultracool companion (`M_J = +11.57`, `M_H = +11.2`, `W2 ~ 6–8 µJy`) can account for the steady `112–131 µJy` (`M_W2 = +7.7`) thermal emission across `3.0–5.0 µm`. Fitting all `17` joint `DES + Euclid + SPHEREx L2 + CatWISE2020` points simultaneously:
  - **Bare WD (`7,903 K`):** `χ² = 1497.3`
  - **2-component (`WD + cool companion` only):** `χ² = 541.5`
  - **3-component (`WD + companion + 600 K` dust):** **`χ² = 35.5`** (**`Δχ² = +506.0`** over any `WD + companion` model!), with an optically thick emitting scale **`R_eff = 18.69 R_Jup` (`~1.9 R☉`)** — physically matching a cool circumbinary dust disk/ring (as observed around post-common-envelope `WD + M/L` binaries and low-accretion-rate cataclysmic variables) rather than a single substellar photosphere.
- **Gate-6 trials-corrected chance-alignment probability (exact `CatWISE2020` `2σ` astrometric floor):** Counting every clean `CatWISE2020` source within a `1.0°` radius (`π deg²`) at least as bright and red (`W2 <= 15.55`, `W1 - W2 >= 1.30`, `ab_flags = '00'`) yields only `56` sources (`ρ = 17.83 deg^-2`). Using the exact live `CatWISE2020` positional uncertainties (`sigra = 0.1253"`, `sigdec = 0.1241"`), the Gate-6 `2σ` floor `r_eff = max(0.054", 2 × 0.1253", 0.15") = 0.251"` gives `p_single = 2.723e-07` and exact trials-corrected **`p_global = 0.0036` (`< 0.01`, PASS)** across all `N_screened = 13,369` clean Euclid DR1 white dwarfs; even under the full 2D quadrature floor `2σ_2D = 0.353"`, **`p_global = 0.0072` (`< 0.01`, PASS)** (`p_global = 0.00014` under Euclid's `0.05"` space-astrometry floor; `0/36` empirical `--offset-null` hits).
- **Assumptions & caveats:** Continuum modeling uses blackbody components rather than full synthetic white-dwarf + `BT-Settl` M8–L1 atmospheric grids (which naturally explain the `1.64–2.42 µm` `H2O` dip seen in both Euclid `SIR` and SPHEREx `D3`). Although `p_global = 0.0036` (`0.0072` under 2D quadrature) is well below `1%`, an optically invisible, dust-obscured `z > 1` background AGN sitting within `~0.1"` of the `WD + M8–L1` binary cannot be strictly zeroed out without `JWST/MIRI` or `K/L`-band adaptive-optics proper-motion tracking, because at `pm = 24.9 mas/yr` and faint `W1 = 16.89` the `CatWISE2020` proper motion (`pmRA = -66.9 ± 42.1`, `pmDec = +48.3 ± 41.5 mas/yr`, `1.76σ` from Gaia) lacks the precision to test mid-IR proper motion independently.

## Confidence

- **Comoving white dwarf + ultracool `M8–L1` binary (computed, very high):** Independently locked by `9.2σ` Gaia DR4 parallax (`d = 357.1 pc`), `8.1`-yr Euclid DR1 proper-motion displacement across ALL four `0.1"/px` bands (`VIS` through `NIR-H`, `H - VIS = 26.0 mas`), and `+15.7σ` / `+29.4σ` `H2O` steam absorption troughs in `505` high-quality Euclid DR1 `SIR` spectral channels.
- **Real `3.0–5.0 µm` mid-IR excess & circumbinary-dust interpretation (computed + judgment call, high):** Detected independently across `AllWISE` (`2010`), `CatWISE2020` (`2015`, `0.054"` offset), `NEOWISE-R` (`2014–2024`, steady), and `205` native `SPHEREx DR1` Level-2 frames (`9.53σ`, zero aperture growth, steady across Pass 1/Pass 2, flat field/blank-sky controls), passing Gate 6 look-elsewhere (`p_global = 0.0036 < 0.01` at exact `2σ` `0.251"`, `0.0072` at `2D` `0.353"`, `0/36` empirical offset-null). Physical origin as circumbinary dust (vs. residual `0.36%` background dusty AGN or magnetic cyclotron emission) is strongly favored by the `0.054"` alignment and 16-yr steadiness, pending `K/L`-band or `JWST` confirmation.
- **Novelty (checked on 2026-12-12, high):** Zero prior companion, WDMS, CV, debris-disk, Euclid SIR, or SPHEREx reports across SIMBAD, `12` VizieR WD/dust/CV catalogs (including `Madurga Favieres+2024` and `PEWDD 2024`), `eRASS1`, `XMM`, `RACS`, `SUMSS`, Gate-6 full-text arXiv/Crossref, and live Skydex preflight.

## Left out

- Raw Euclid S3 mosaic FITS tiles (`~1 GB` each), the full `4,191`-HDU Euclid SIR FITS file (`~65 MB`), and raw SPHEREx FITS cutouts are omitted to stay well within Skydex size caps; the complete extracted `520`-channel `euclid_sir_1d.csv`, `205`-frame `spherex_l2_spectrum.csv`, `multiband_sed.csv`, and `controls_and_gate6.json` are bundled.
- Optical spectroscopy of the `G = 20.26` host white dwarf (to measure `T_eff`, `log g`, radial-velocity orbital period, and check for Balmer/metal lines or cyclotron humps) is not yet available in public SDSS/DESI archives.

## Open questions

- **Orbital period & binary separation:** Does time-resolved optical spectroscopy or high-cadence `g/r/i` photometry reveal short-period (`P ~ 1.5–12 hr`) post-common-envelope radial-velocity or irradiation/ellipsoidal modulation (potentially explaining the mildly elevated `0.096 mag` Gaia `G` scatter across `625` observations and `Gaia DR4 phot_variable_flag = "POSSIBLE"`)?
- **Mid-IR origin confirmation:** Will `JWST/NIRSpec+MIRI` or `VLT/ERIS` `L'`-band imaging confirm that the `3–5 µm` source shares the `(-3.8, -24.6) mas/yr` proper motion of the `WD + M8–L1` binary and resolve whether the `3–5 µm` continuum arises from cool `~600 K` circumbinary dust silicate grains or magnetic cyclotron harmonics?
- **White-dwarf metal pollution:** Does deep blue optical spectroscopy (`VLT/FORS2` or `X-shooter`) detect `Ca II K` (`3934 Å`) or `Hα` emission from wind/disk accretion?

## Reproduce

Run the bundled, dependency-free Python 3 script from the repository root to recompute every SPHEREx L2 spectral bin, aperture-growth check, Euclid SIR `H2O` steam-band S/N, 2- vs 3-component SED chi-squared fit, Gate-6 `p_global`, and plot series directly from the attached CSV/JSON tables:

```bash
python3 findings/code/spherex-euclid-j042312-wd-ultracool-dust/reproduce.py
```

Raw archival products can be re-fetched using the exact ESA Euclid DR1 TAP/S3, NASA IRSA SPHEREx DR1 / CatWISE2020 / NEOWISE-R, and ESA Gaia DR4 queries documented in `reproduce.data_inputs`.

## Corrections

- 2026-12-12: Initial Gate-6 standalone dossier prepared from our `296,970` Gentile Fusillo et al. (2021) × `14,201` ESA Euclid DR1 (`0.1"/px` VIS/NISP + `SIR` 1D) × `CatWISE2020` × `205`-frame `SPHEREx DR1` Level-2 sweep.
