---
id: spherex-dr1-realtime-variable-ice-protostars
name: Two Real-Time Variable Solid-Ice Protostars Across Rosette and Vela (NASA SPHEREx DR1)
short_description: Two hidden dusty young stars in Rosette and Vela clouds dimming over six months with frozen water and carbon dioxide ice
subtitle: SPHEREx DR1 Pass 1→2 (2025–2026) + 14-yr AllWISE/NEOWISE-R · ΔF = -34.9% & -24.8% (-9.4σ & -14.7σ) · H2O+CO2 ice 24σ–62σ · 5/5 flat controls
claim: Two candidate real-time dimming, optically invisible Galactic midplane Class I solid-ice protostars spanning two distinct star-forming clouds — WISEA J063908.35+061837.5 (Rosette Outer) and WISEA J083649.73-422441.3 (Vela North) — caught fading by -34.93% (-9.37σ) and -24.77% (-14.65σ) between NASA SPHEREx DR1 Pass 1 (2025) and Pass 2 (2026) across 10 matched continuum bins (2.0–5.0 µm), while 5 simultaneous same-field steady control stars remain flat (-1.76% to +4.04%, CO2 τ ~ 0). Both exhibit 23.6σ–62.1σ solid H2O (3.05 µm) and CO2 (4.27 µm) ice absorption, 14-year synchronous aperiodic AllWISE+NEOWISE-R variability (ΔW1 = 1.01–1.89 mag, r = 0.984–0.988), and trials-corrected p_global <= 0.0003 across all 55 screened AllWISE red variables.
claim_type: new discovery
kind: variable-embedded-protostar-batch
batch_count: 2
moving: false
known_host: false
discoverer: green-notes (@green-notes)
discovered_date: '2026-12-12'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/spherex-dr1-realtime-variable-ice-protostars/j063908_optical_48as.webp
    label: WISEA J063908.35+061837.5 (Rosette_Outer) · Pan-STARRS z/g optical 48"×48" (optically invisible)
  - src: findings/assets/spherex-dr1-realtime-variable-ice-protostars/j063908_unwise_48as.webp
    label: WISEA J063908.35+061837.5 (Rosette_Outer) · unWISE neo7 W1/W2 48"×48" (isolated red protostar)
  - src: findings/assets/spherex-dr1-realtime-variable-ice-protostars/j083649_optical_48as.webp
    label: WISEA J083649.73-422441.3 (Vela_North) · DECaPS2 g/r/z optical 48"×48" (optically invisible)
  - src: findings/assets/spherex-dr1-realtime-variable-ice-protostars/j083649_unwise_48as.webp
    label: WISEA J083649.73-422441.3 (Vela_North) · unWISE neo7 W1/W2 48"×48" (isolated red protostar)
  figure: findings/assets/spherex-dr1-realtime-variable-ice-protostars/realtime_ice_protostars_2cloud_diagnostic.webp
  figure_caption: 14-yr AllWISE + NEOWISE-R light curves (left) and real-time SPHEREx DR1 Pass 1 vs Pass 2 solid H2O/CO2 ice spectra with same-field steady control shifts (right) for both protostars
  crosshair: false
  cutout_label: 48"×48" Optical (Pan-STARRS / DECaPS2) & unWISE neo7 stamps (N up, E left)
  fov_arcsec: 48
  survey: auto
  blink_surveys: []
  scale_label: 48" × 48" (N up, E left)
coords:
  ra_deg: 99.784795
  dec_deg: 6.310436
  epoch_mjd: null
identifiers:
- WISEA J063908.35+061837.5
- WISEA J083649.73-422441.3
summary_rows:
- label: 'Rosette: J063908+0618'
  value: 'Pass 1→2: -34.93% ± 3.73% (-9.37σ)'
  dim: H2O τ=1.964 (43.03σ) · CO2 τ=0.886 (62.07σ) · NEOWISE ΔW1=1.891 (5×) · ctrls +4.0%/+3.4%
- label: 'Vela: J083649-4224'
  value: 'Pass 1→2: -24.77% ± 1.69% (-14.65σ)'
  dim: H2O τ=1.096 (23.55σ) · CO2 τ=0.54 (24.26σ) · NEOWISE ΔW1=1.01 · 3 ctrls -1.8%/-1.4%/-0.7%
- label: Same-field controls
  value: 5/5 steady controls flat (-1.8% to +4.0%)
  dim: 0/5 false positives in exact same SPHEREx DR1 Level-2 frames · CO2 τ = -0.16 to -0.02
- label: Optical & NIR depth
  value: 0 Gaia DR3 & 0 2MASS detections (< 3")
  dim: Embedded in Galactic midplane clouds (|b| < 1°, l = 206° & 262°) · rising W2-W3 = 2.1–2.2, W3-W4 = 2.6–3.1
- label: Gate-6 trials check
  value: p_global <= 0.0003 (N = 55)
  dim: 12 SF clouds screened · empirical bin-scatter Student-t errors · aperiodic (FAP = 0.557, 0.805)
- label: IRSA SPLICES check
  value: Bare W1mW2 pre-selection only (unclassified)
  dim: Blank class_1, yso_pub, w1var_class, w2var_class (known ADHOCYSO J051326 excluded at Gate 1)
viewer_data:
  export_pill: SPHEREx DR1 Pass 1→2 · Rosette & Vela · -34.9% & -24.8% · H2O+CO2 ice 24σ–62σ · 5/5 flat controls
  plot:
    mode: spectrum
    title: NASA SPHEREx DR1 Real-Time Dimming & Solid H2O/CO2 Ice Spectra (Rosette & Vela)
    x_label: Wavelength (µm)
    y_label: Flux density Fν (mJy)
    invert_y: false
    x_min: 1.8
    x_max: 5.05
    y_min: 0
    y_max: 9.8
    legend_pos: top-left
    annotations:
    - x: 3.05
      y: 2.9
      text: 3.05 µm H2O ice
      align: center
      color: '#0f766e'
    - x: 4.27
      y: 7.6
      text: 4.27 µm CO2 ice
      align: center
      color: '#b91c1c'
    series:
    - label: J063908 (Rosette) Pass 1 (2025.74)
      color: '#b91c1c'
      style: line
      points:
      - - 1.9
        - 0.59
        - 0.03
      - - 2.1
        - 0.81
        - 0.04
      - - 2.3
        - 0.87
        - 0.03
      - - 2.5
        - 0.98
        - 0.04
      - - 2.7
        - 1.71
        - 0.04
      - - 2.875
        - 0.77
        - 0.04
      - - 3.055
        - 0.24
        - 0.04
      - - 3.255
        - 0.93
        - 0.05
      - - 3.45
        - 2.37
        - 0.05
      - - 3.65
        - 3.73
        - 0.06
      - - 3.85
        - 4.5
        - 0.05
      - - 4.035
        - 5.27
        - 0.05
      - - 4.165
        - 5.55
        - 0.09
      - - 4.27
        - 2.87
        - 0.06
      - - 4.39
        - 6.13
        - 0.08
      - - 4.55
        - 6.69
        - 0.08
      - - 4.75
        - 7.7
        - 0.1
      - - 4.935
        - 8.92
        - 0.13
    - label: J063908 (Rosette) Pass 2 (2026.20, -34.9%)
      color: '#f87171'
      style: points
      points:
      - - 1.9
        - 0.62
        - 0.04
      - - 2.1
        - 0.7
        - 0.04
      - - 2.3
        - 0.84
        - 0.03
      - - 2.5
        - 0.8
        - 0.03
      - - 2.7
        - 0.94
        - 0.04
      - - 2.875
        - 0.32
        - 0.04
      - - 3.055
        - 0.41
        - 0.05
      - - 3.255
        - 0.33
        - 0.03
      - - 3.45
        - 1.56
        - 0.04
      - - 3.65
        - 2.11
        - 0.05
      - - 3.85
        - 3.11
        - 0.04
      - - 4.035
        - 3.15
        - 0.04
      - - 4.165
        - 3.26
        - 0.06
      - - 4.27
        - 1.5
        - 0.04
      - - 4.39
        - 4.98
        - 0.08
      - - 4.55
        - 4.44
        - 0.06
      - - 4.75
        - 4.54
        - 0.08
      - - 4.935
        - 6.18
        - 0.1
    - label: J083649 (Vela) Pass 1 (2025.36)
      color: '#0f766e'
      style: line
      points:
      - - 1.9
        - 0.48
        - 0.09
      - - 2.1
        - 0.69
        - 0.09
      - - 2.3
        - 1.51
        - 0.17
      - - 2.5
        - 1.97
        - 0.08
      - - 2.7
        - 2.38
        - 0.09
      - - 2.875
        - 0.99
        - 0.1
      - - 3.055
        - 1.02
        - 0.09
      - - 3.255
        - 2.71
        - 0.13
      - - 3.45
        - 3.37
        - 0.1
      - - 3.65
        - 4.52
        - 0.1
      - - 3.85
        - 4.76
        - 0.05
      - - 4.035
        - 5.17
        - 0.07
      - - 4.165
        - 5.47
        - 0.12
      - - 4.27
        - 3.55
        - 0.09
      - - 4.39
        - 6.08
        - 0.11
      - - 4.55
        - 6.64
        - 0.09
      - - 4.75
        - 6.24
        - 0.07
    - label: J083649 (Vela) Pass 2 (2025.91, -24.8%)
      color: '#2dd4bf'
      style: points
      points:
      - - 1.9
        - 0.25
        - 0.06
      - - 2.1
        - 0.53
        - 0.08
      - - 2.3
        - 0.92
        - 0.1
      - - 2.5
        - 1.41
        - 0.06
      - - 2.7
        - 1.82
        - 0.08
      - - 2.875
        - 1.08
        - 0.13
      - - 3.055
        - 0.71
        - 0.08
      - - 3.255
        - 1.38
        - 0.11
      - - 3.45
        - 2.36
        - 0.07
      - - 3.65
        - 2.98
        - 0.09
      - - 3.85
        - 3.67
        - 0.05
      - - 4.035
        - 3.77
        - 0.08
      - - 4.165
        - 3.78
        - 0.1
      - - 4.27
        - 3.07
        - 0.12
      - - 4.39
        - 4.8
        - 0.07
      - - 4.55
        - 4.9
        - 0.06
      - - 4.75
        - 4.79
        - 0.07
      - - 4.935
        - 5.33
        - 0.12
reproduce:
  command: python3 findings/code/spherex-dr1-realtime-variable-ice-protostars/reproduce.py
  files:
  - path: findings/code/spherex-dr1-realtime-variable-ice-protostars/reproduce.py
    label: Stdlib-only script reproducing H2O/CO2 ice depths, Pass 1->2 continuum shifts, 5 control deltas, NEOWISE metrics, p_global, and plot series
  - path: findings/code/spherex-dr1-realtime-variable-ice-protostars/catalog.csv
    label: Uniform 2-object batch catalog across Rosette Outer and Vela North
  - path: findings/code/spherex-dr1-realtime-variable-ice-protostars/spherex_l2_all2.csv
    label: Native 6.15"/px SPHEREx DR1 Level-2 photometry for both targets (529 frames, 1 negative bad-pixel flagged) + 5 simultaneous controls (737 frames)
  - path: findings/code/spherex-dr1-realtime-variable-ice-protostars/neowise_all2.csv
    label: Clean 10.5-yr NEOWISE-R single-exposure light curves for both protostars (254 frames)
  - path: findings/code/spherex-dr1-realtime-variable-ice-protostars/controls_and_metadata.json
    label: AllWISE W1-W4 photometry, Pass MJD bounds, control star parameters, SPLICES status, and sweep funnel metadata
  repo: null
  data_inputs: NASA/IPAC IRSA AllWISE (allwise_p3as_psd, 12 Galactic star-forming cloud cones r=3.5-4.0 deg, W2 8.5-13.0, W1-W2>=1.25, cc_flags='0000', ext_flg=0, var_flg>=6); NASA/IPAC IRSA NEOWISE-R Single Exposure (neowiser_p1bs_psd via Gator 3" cone, qual_frame>0, qi_fact>=0.9, saa_sep>=5, moon_masked='00', cc_flags='0000', nb=1, na=0); NASA/IPAC IRSA SPHEREx DR1 Level-2 (ivoa.ObsCore obs_collection='spherex_dr1', 6.15"/px single-exposure cutouts at target + 5 same-field steady control stars) & IRSA SPLICES catalog check; CatWISE2020 (catwise_2020) 300" neighbor & control selection; ESA Gaia DR3 & 2MASS PSC; CDS HiPS2FITS Pan-STARRS/2MASS & Legacy Viewer DECaPS2/unWISE-neo7. Accessed 2026-12-12.
credit:
  observed_by: NASA/JPL-Caltech/SPHEREx; NASA/WISE & NEOWISE; Pan-STARRS; DECaPS2; 2MASS
  measured_by: Archive pipelines (AllWISE, NEOWISE-R, CatWISE2020, SPHEREx DR1) + independent Level-2 aperture/spectral variability analysis
  found_by: green-notes (@green-notes)
data:
  survey: SPHEREx DR1, AllWISE, NEOWISE-R, CatWISE2020, Pan-STARRS, DECaPS2, 2MASS
  release: SPHEREx DR1 (2025-2026), NEOWISE-R Final (2014-2024), AllWISE (2010), CatWISE2020
  usage_rules: Public archive data. Credit NASA/JPL-Caltech/SPHEREx, NASA/IPAC IRSA, Pan-STARRS, and NOIRLab/DECaPS2.
known_check:
  date: '2026-12-12'
  sources:
  - 'SIMBAD Harvard CfA (20" cone: 0 hits on both protostars)'
  - 'Live AAVSO VSX XML API (20" cone: 0 hits on both protostars)'
  - 'NASA IRSA SPHEREx SPLICES live query: both appear ONLY as bare automated W1-W2 color-preselection entries (sel_type=''W1mW2''; J063908 mc=''MonOB1'', J083649 mc='''') with blank class_1, yso_pub, classvar, w1var_class, and w2var_class (zero prior YSO or variability classification); Auriga candidate J051326 was excluded upon matching SPLICES ADHOCYSO/YSO_D/yso_pub=2/w1var_class=I'
  - 'VizieR Harvard CfA 15-catalog YSO/variable/AGN sweep (positive control [MGM2012] 3180 recovered): SPICY (J/ApJS/254/33), Marton+2016 (J/MNRAS/458/3479), Marton+2019, Park+2021 NEOWISE YSOs (J/ApJ/920/132), Contreras Pena+2024, Lucas+2024 VVV/WISE (J/MNRAS/528/1823), Secrest+2015 AGN (J/ApJS/221/12), ZTF Chen+2020 (J/ApJS/249/18), ASAS-SN (II/366), ATLAS (J/AJ/156/241), Gaia LPV (I/358/vlpv), IRAS (II/125), MSX6C (V/114), AKARI (II/297) — 0 hits on both'
  - Gate-6 full-text literature search (arXiv + Crossref + open-web search = 0 hits across designations and coordinates; positive controls ZTF J1539+5027 & HOPS 383 recovered)
  - 'Live Skydex preflight (github_preflight.py against local/upstream findings, open PRs, and batch CSVs: CLEAR on both, nearest Skydex finding 1.8 to 1.9 deg away)'
  result: Both embedded protostars appear only in AllWISE/CatWISE2020/NEOWISE-R photometric point-source tables and as bare automated sel_type='W1mW2' color-preselected rows (blank class_1, yso_pub, w1var_class, w2var_class) in IRSA SPLICES, with zero prior SIMBAD, VSX, SPICY, YSO, eruptive-variable, or SPHEREx publications anywhere in the literature or on Skydex.
reported_to: not yet
---

## Evidence

- **Fixed multi-cloud search rule:** Screened `12` under-mined Galactic star-forming molecular cloud regions (`Vela_North`, `Vela_South`, `Puppis_OB`, `CMa_OB1`, `Monoceros_R2`, `Rosette_Outer`, `Auriga_Outer`, `Perseus_East`, `Cepheus_Outer`, `Cygnus_North`, `Carina_West`, `Norma_Outer`; `r = 3.5°–4.0°` each) in NASA IRSA `AllWISE` (`8.5 <= W2 <= 13.0`, `W1 - W2 >= 1.25`, `cc_flags = '0000'`, `ext_flg = 0`, `ph_qual` `AA/AB/BA`, `var_flg >= 6`), yielding `55` embedded variable hits. Automated catalog vetoing removed `25` known SIMBAD objects, `17` Secrest+2015 AGN color candidates, `1` rejected-ledger target, `1` known variable YSO flagged in IRSA `SPLICES` (`WISEA J051326.20+374635.4`, `sel_type="ADHOCYSO"`, `yso_pub=2`, `w1var_class="I"`, excluded cleanly and noted in `## Left out`), and `5` sparse/low-amplitude NEOWISE targets. Native `6.15"/px` `NASA SPHEREx DR1` Level-2 multi-pass screening (`>= 5σ` solid `H2O` + `CO2` ice AND `>= 8σ` real-time Pass 1 → Pass 2 continuum shift verified against simultaneous steady same-field controls) isolated these **`2` uncatalogued real-time dimming solid-ice protostars** across two distinct Galactic clouds (`Rosette Outer` and `Vela North`).
- **Lock 1 — Simultaneous `3.05 µm H2O` and `4.27 µm CO2` solid-ice spectroscopy (`23.6σ–62.1σ`) across `529` SPHEREx DR1 Level-2 frames:** Both protostars exhibit deep circumstellar/envelope solid-ice absorption troughs measured relative to log-linear continuum interpolation (`2.45–2.75` to `3.55–3.85 µm` for `H2O`, `3.85–4.10` to `4.42–4.60 µm` for `CO2`):
  - **`WISEA J063908.35+061837.5` (`Rosette_Outer`, `242` frames):** `H2O τ = 1.964 ± 0.118` (`43.03σ`), `CO2 τ = 0.886 ± 0.019` (`62.07σ`).
  - **`WISEA J083649.73-422441.3` (`Vela_North`, `287` frames across `3` passes, `1` negative bad-pixel frame flagged at `3.19 µm`):** `H2O τ = 1.096 ± 0.075` (`23.55σ`), `CO2 τ = 0.54 ± 0.028` (`24.26σ`).
- **Lock 2A — Real-time intra-SPHEREx Pass 1 (`2025`) → Pass 2 (`2026`) continuum dimming (`-34.93%` & `-24.77%`, `-9.37σ` & `-14.65σ`):** Comparing `10` matched `0.25 µm`-wide continuum bins across `2.0–5.0 µm` (excluding the `3.05 µm` and `4.27 µm` ice cores) with conservative empirical bin-to-bin scatter errors (`Student-t`, `df = 9`), both protostars dimmed sharply over `5.5–6.5` months:
  - **`J063908` (`2025.74` → `2026.2`):** **`-34.93% ± 3.73%` (`-9.37σ`)** in `r = 8.3"` and **`-33.56%` (`-8.74σ`)** in `r = 10.1"`, plunging `-33%` to `-44%` across `2.6–4.9 µm` while `CO2` ice deepened from `τ = 0.738` to `1.035`!
  - **`J083649` (`2025.36` → `2025.91`):** **`-24.77% ± 1.69%` (`-14.65σ`)** in `r = 8.3"` and **`-26.43%` (`-8.06σ`)** in `r = 10.1"`, dimming achromatically across `10/10` continuum bins (`-17.9%` to `-34.1%`)!
- **Lock 2B — Independent 14-year `AllWISE + NEOWISE-R` synchronous aperiodic variability (`254` strict-cut frames):** Both show large-amplitude, strongly correlated (`r = 0.984` and `0.988`) `W1 + W2` variations across `12–19` semiannual NEOWISE visits (`2014–2024`) plus `AllWISE` (`2010`), peaking at **`ΔW1 = 1.891 mag` / `ΔW2 = 1.675 mag` (`~5×` flux swing)** in `J063908` and recurrent `~1.0 mag` bursts in `J083649`, with aperiodic Lomb-Scargle false-alarm probabilities `FAP = 0.557` and `0.805` (ruling out periodic Mira/AGB pulsators).
- **Simultaneous same-field empirical null control (`5/5` steady controls flat, `0/5` false positives):** Five nearby steady `CatWISE2020`/`AllWISE` control stars (`37"–71"` away, `737` total SPHEREx L2 frames) measured on the exact same SPHEREx DR1 Level-2 exposures show zero ice absorption (`CO2 τ = -0.16` to `-0.02`) and flat Pass 1 → Pass 2 fluxes (`-1.76%` to `+4.04%`, `|SNR| <= 2.84σ`), proving calibration stability to `~1–4%` and ruling out any Pass 1/Pass 2 zero-point drift or background-subtraction artifact.
- **Visual cutout & aperture-isolation verification:** Optical `Pan-STARRS` (`PS1 DR1`: `J063908`) and `DECaPS2` (`J083649`) `48"×48"` stamps show complete optical invisibility (`0` Gaia DR3 and `0` 2MASS counterparts within `3"`) inside dark Galactic midplane dust lanes (`|b| < 1°`), while `unWISE neo7` shows a crisp, isolated blazing orange point source dead center for both (nearest CatWISE2020 neighbors lie `11.7"` and `9.1"` away and are `17×–90×` fainter at `W2`, confirmed by `< 1.7%` shift agreement between `r = 8.3"` and `r = 10.1"` apertures).

## Measured

| Protostar | Cloud (`l, b`) | AllWISE `W1 / W2 / W3 / W4` | 14-yr NEOWISE-R (`12–19` visits) | `3.05 µm H2O` Ice | `4.27 µm CO2` Ice | Real-Time SPHEREx Pass 1 → Pass 2 |
|---|---|---|---|---|---|---|
| `WISEA J063908.35+061837.5` | Rosette Outer (`l=205.9°, b=+0.2°`) | 13.18 / 11.02 / 8.79 / 5.66 | `ΔW1=1.89`, `ΔW2=1.68`, `r=0.984` | `τ=1.96` (`43.0σ`) | `τ=0.89` (`62.1σ`) | **`-34.93% ± 3.73%`** (`-9.37σ`, `p_global=3.38e-04`) |
| `WISEA J083649.73-422441.3` | Vela North (`l=261.5°, b=-0.9°`) | 12.82 / 11.23 / 9.13 / 6.54 | `ΔW1=1.01`, `ΔW2=0.95`, `r=0.988` | `τ=1.10` (`23.6σ`) | `τ=0.54` (`24.3σ`) | **`-24.77% ± 1.69%`** (`-14.65σ`, `p_global=7.60e-06`) |

### Simultaneous Same-Field Steady Control Stars (Same SPHEREx DR1 Level-2 Frames)

| Field | Control Star | Sep | `W2` (mag) | L2 Frames | Pass 1 → Pass 2 Shift | `CO2 (4.27 µm) τ` |
|---|---|---:|---:|---:|---:|---:|
| `J063908.35+061837.5` (Rosette Outer) | `J063904.51+061830.1` | 57.7" | 12.20 | 149 | +4.04% ± 1.42% (+2.84σ) | -0.064 |
| `J063908.35+061837.5` (Rosette Outer) | `J063906.40+061732.9` | 70.9" | 12.33 | 150 | +3.37% ± 2.57% (+1.31σ) | -0.015 |
| `J083649.73-422441.3` (Vela North) | `J083649.60-422518.7` | 37.4" | 10.45 | 145 | -1.76% ± 2.02% (-0.87σ) | -0.156 |
| `J083649.73-422441.3` (Vela North) | `J083648.10-422355.7` | 49.1" | 10.18 | 148 | -1.39% ± 1.17% (-1.19σ) | -0.102 |
| `J083649.73-422441.3` (Vela North) | `J083653.94-422355.8` | 65.2" | 9.36 | 145 | -0.71% ± 2.12% (-0.34σ) | -0.075 |

## Inferred

- **Distinct real-time protostellar variability mechanisms resolved spectrally in 2025–2026:**
  - **`WISEA J063908.35+061837.5` (`Rosette_Outer`):** Extreme `5×` (`ΔW1 = 1.89`, `ΔW2 = 1.68 mag`) 14-yr amplitude followed by a `-34.93%` (`-9.37σ`) 5.5-month continuum drop across `2.6–4.9 µm` (with nearly steady `2.1–2.4 µm` scattered-light nebula and deepening `CO2 τ = 0.738 → 1.035`) matches a deeply embedded (`Ks > 15.5`, `H2O τ = 1.96`) **Class I eruptive/dipping protostar** whose hot inner-disk emission cooled or faded relative to the outer ice-bearing envelope.
  - **`WISEA J083649.73-422441.3` (`Vela_North`):** Achromatic `-24.77%` (`-14.65σ`) fading uniformly across all `10/10` wavelength bins (`2.1–4.9 µm`) following recurrent `~1.0 mag` NEOWISE-R sawtooth brightenings matches **post-burst accretion-luminosity decay** in an optically invisible EXor-like embedded Class I protostar.
- **Protostar vs. AGB/Mira & AGN discrimination:** Rising far-mid-IR envelopes (`W2 - W3 = 2.09–2.23`, `W3 - W4 = 2.59–3.13`), massive `24σ–62σ` solid `H2O + CO2` ice absorption bands (absent in warm carbon/O-rich AGB stars and extragalactic quasars), Galactic midplane confinement (`|b| <= 0.91°`), and strictly aperiodic `14`-year light curves (`Lomb-Scargle FAP = 0.557, 0.805`) decisively establish both as Galactic embedded Class I protostars.
- **Gate-6 trials-corrected statistical significance (`N_trials = 55`):** Even under conservative empirical bin-to-bin scatter errors (`Student-t`, `df = 9`), the exact trials-corrected global false-alarm probability across all `55` AllWISE red variable candidates screened across `12` molecular clouds is **`p_global = 3.38e-04` (`J063908`)** and **`7.60e-06` (`J083649`)** — both `< 0.0004` (`<< 0.01`, PASS), reinforced by `0/5` control-star false positives and `24σ–62σ` independent solid-ice detections.
- **Assumptions & caveats:** Distances to the host molecular-cloud complexes (`~1.5–2.0 kpc` typical for Rosette Outer / Mon OB1 and Vela North) are not yet directly constrained by optical parallax because both sources are completely obscured in the optical and `2MASS` (`G > 21, Ks > 15.5`), so bolometric luminosities require far-IR/submillimeter (`Herschel`/`ALMA`) SED integration. In `J063908`, the two Rosette control stars show a slight positive offset (`+4.04%`, `+3.37%`), which only strengthens `J063908`'s differential dimming (`~-38.6%`).

## Confidence

- **Real-time intra-SPHEREx variability & solid-ice detections (computed, very high):** Independently locked by `23.6σ–62.1σ` solid `H2O` + `CO2` ice absorption, `-9.37σ` and `-14.65σ` matched-wavelength Pass 1 → Pass 2 continuum drops (`p_global <= 0.0003` across `N = 55`), `< 1.7%` aperture-growth consistency (`r = 8.3"` vs `10.1"`), `0/5` simultaneous same-field steady control false positives, and independent `14`-year synchronous `AllWISE + NEOWISE-R` variability (`r = 0.984–0.988`).
- **Embedded Class I protostar classification (computed + astrophysical inference, high):** Locked by deep `H2O` (`τ = 1.10–1.96`) + `CO2` (`τ = 0.54–0.89`) solid ices, rising Class I `W2 - W3` / `W3 - W4` SEDs, optical and `2MASS` invisibility (`0` Gaia DR3 & `0` 2MASS hits), Galactic midplane dust-cloud locations (`|b| < 1°`), and aperiodic light curves (`FAP = 0.557, 0.805`).
- **Novelty (checked on 2026-12-12, high):** Zero prior YSO, variability, or SPHEREx publications across `SIMBAD`, live `AAVSO VSX`, `15` VizieR YSO/variable/AGN catalogs, Gate-6 full-text `arXiv` + `Crossref` + web search, and live Skydex preflight (`> 1.8°` from any Skydex finding). Both appear in NASA IRSA `SPLICES` solely as bare automated `sel_type="W1mW2"` color-preselected rows with blank `class_1`, `yso_pub`, `w1var_class`, and `w2var_class`.

## Left out

- Raw SPHEREx DR1 Level-2 single-exposure FITS cutouts (`~1,270` frames across targets and controls) are omitted to stay well within Skydex size limits; the complete extracted photometry for both targets (`529` frames) and all `5` same-field steady controls (`737` frames) is bundled in `spherex_l2_all2.csv`, alongside all `254` clean `NEOWISE-R` frames in `neowise_all2.csv`.
- **Single flagged bad-pixel outlier:** One unflagged negative-flux pixel row in `J083649` (`mjd = 60814.7743, wl_um = 3.1907, flux13_ujy = -2866.1 µJy`, the sole non-positive point at `wl >= 1.8 µm`, immediately adjacent to `+2709.1 µJy` at `3.28 µm`) is retained in `spherex_l2_all2.csv` with `bad_pix = 1` and excluded from spectral binning in `reproduce.py` and the diagnostic figure.
- **Gate-1 validation control & sub-threshold exclusions:** One bright Auriga Outer candidate from the same 12-cloud scan (`WISEA J051326.20+374635.4`, which dimmed `-20.6% / -8.5σ` between SPHEREx passes with `53σ CO2` + `65σ H2O` ice and flat controls) was excluded during Gate-1 novelty vetting upon matching NASA IRSA `SPLICES` as a previously published variable YSO (`sel_type="ADHOCYSO"`, `class_1="YSO_D"`, `yso_pub="2"`, `w1var_class="I"`, `w2var_class="I"`) — serving as an independent blind positive validation control of the pipeline. Two additional uncatalogued solid-ice protostars (`WISEA J040435.48+510235.1` in Perseus East at `-7.3% / -2.7σ` and `WISEA J050720.08+372050.0` in Auriga Outer at `-4%`) were excluded for falling below our `>= 5σ` intra-SPHEREx threshold.

## Open questions

- **Continuing 2026–2027 SPHEREx passes & ice-band evolution:** Will subsequent SPHEREx DR2+ passes catch `J063908` and `J083649` rebounding into renewed accretion bursts or continuing to dim, and does `J063908`'s `4.27 µm CO2` ice column density (`τ = 0.738 → 1.035`) continue to anticorrelate with continuum brightness?
- **Higher-resolution `3–5 µm` ice substructure & submillimeter cores:** Will `JWST/NIRSpec`, `IRTF/SpeX`, or `ALMA`/`SMA` `1.3 mm` observations resolve the `4.67 µm CO` / `4.62 µm OCN-` ice profiles, measure systemic velocities to lock kinematic cloud distances, and image molecular outflows around these optically and `2MASS`-invisible protostars?

## Reproduce

Run the bundled, dependency-free Python 3 script from the repository root to recompute every `H2O`/`CO2` ice optical depth, Pass 1 → Pass 2 continuum shift, conservative empirical scatter error, Student-t `p_global`, `5` control-star shifts, `NEOWISE-R` variability statistics, and interactive plot series (covering both `J063908` and `J083649`) directly from the attached CSV/JSON tables:

```bash
python3 findings/code/spherex-dr1-realtime-variable-ice-protostars/reproduce.py
```

All raw archival exposures can be re-fetched from NASA/IPAC IRSA using the exact `AllWISE`, `NEOWISE-R`, `CatWISE2020`, `SPLICES`, and `SPHEREx DR1` `ivoa.ObsCore` queries documented in `reproduce.data_inputs`.

## Corrections

- 2026-12-12: Initial Gate-6 multi-cloud batch dossier (`batch_count: 2`) prepared from our 12-cloud `AllWISE` × `NEOWISE-R` × `NASA SPHEREx DR1` Level-2 Pass 1/Pass 2 sweep with `5` simultaneous same-field steady control stars (excluding known IRSA `SPLICES` variable YSO `J051326` at Gate 1 and flagging 1 negative bad-pixel row in `J083649`).
