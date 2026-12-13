---
id: spherex-dr1-cepheus-ob3-variable-ice-protostars
name: Two Opposite-Sign Real-Time Variable Solid-Ice Protostars in Cepheus OB3 (NASA SPHEREx DR1)
short_description: Two hidden dusty young stars in Cepheus OB3 shifting in opposite directions (-28% vs +18.5%) with frozen ices
subtitle: SPHEREx DR1 Pass 1->2 (2025-2026) + 10.5-yr NEOWISE-R · dF = -28.0% & +18.5% (-32.6s & +23.8s) · H2O+CO2+CO ices · 4/4 flat controls
claim: Two candidate real-time variable embedded protostars in the Cepheus OB3 molecular cloud — WISEA J230958.16+623211.5 (SPLICES-absent; refuting a Secrest+2015 AllWISE AGN color classification) and WISEA J230512.58+615241.5 (optically and 2MASS dark Class 0/I core) — shift in opposite continuum directions between NASA SPHEREx DR1 Pass 1 (July 2025) and Pass 2 (December 2025-January 2026) by -27.99% +/- 0.86% (-32.6 sigma statistical; -6.1 sigma across-bin) and +18.49% +/- 0.78% (+23.8 sigma statistical; +4.8 sigma across-bin), while four simultaneous steady Cepheus OB3 control stars remain flat (mean -0.62% +/- 0.78%). Both exhibit rest-frame H2O (3.05 um) and CO2 (4.27 um) solid-ice absorption (plus 4.67 um solid CO ice at 9.5-11.7 sigma in J230512), 10.5-year synchronous aperiodic NEOWISE-R light curves (Delta W1 = 1.56 and 1.10 mag, r = 0.981 and 0.977), and trials-corrected p_global < 1e-10 (statistical) across 25 screened red variables in 8 star-forming clouds.
claim_type: new discovery
kind: variable-embedded-protostar-batch
batch_count: 2
moving: false
known_host: false
discoverer: green-notes (@green-notes)
discovered_date: '2026-12-13'
reported_to: 'not yet'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/spherex-dr1-cepheus-ob3-variable-ice-protostars/j230958_ps1_yig.webp
    label: WISEA J230958.16+623211.5 (Cepheus OB3) · Pan-STARRS1 y/i/g 64"x64" (faint red pinpoint)
  - src: findings/assets/spherex-dr1-cepheus-ob3-variable-ice-protostars/j230958_unwise_neo7.webp
    label: WISEA J230958.16+623211.5 (Cepheus OB3) · unWISE neo7 W1/W2 64"x64" (isolated orange beacon)
  - src: findings/assets/spherex-dr1-cepheus-ob3-variable-ice-protostars/j230512_ps1_yig.webp
    label: WISEA J230512.58+615241.5 (Cepheus OB3) · Pan-STARRS1 y/i/g 64"x64" (optically invisible core)
  - src: findings/assets/spherex-dr1-cepheus-ob3-variable-ice-protostars/j230512_unwise_neo7.webp
    label: WISEA J230512.58+615241.5 (Cepheus OB3) · unWISE neo7 W1/W2 64"x64" (isolated Class 0/I beacon)
  figure: findings/assets/spherex-dr1-cepheus-ob3-variable-ice-protostars/cepheus_ob3_spherex_neowise_panel.webp
  figure_caption: "Top left: SPHEREx DR1 Pass 1 (2025 Jul) vs Pass 2 (2025 Dec-2026 Jan) spectrum of WISEA J230958.16+623211.5 showing chromatic dimming (-27.99% weighted mean) with H2O (3.05 um) and CO2 (4.27 um) solid-ice troughs. Top right: 10.5-yr synchronous NEOWISE-R W1/W2 light curves. Bottom left: SPHEREx DR1 spectrum of WISEA J230512.58+615241.5 showing opposite-sign brightening (+18.49%) with triple H2O (3.05 um), CO2 (4.27 um), and CO (4.67 um) solid-ice absorption. Bottom right: Pass 1 to Pass 2 continuum shift across six ice-free bins vs four simultaneous steady Cepheus OB3 control stars (mean -0.62% +/- 0.78%)."
  crosshair: false
  cutout_label: 64"x64" Pan-STARRS1 y/i/g & unWISE neo7 cutouts (N up, E left)
  fov_arcsec: 64
  survey: auto
  blink_surveys: []
  scale_label: 64" x 64" (N up, E left)
coords:
  ra_deg: 347.4923451
  dec_deg: 62.5365297
  epoch_mjd: null
identifiers:
- WISEA J230958.16+623211.5
- WISEA J230512.58+615241.5
summary_rows:
- label: 'Target 1: J230958+6232'
  value: 'Pass 1->2: -27.99% +/- 0.86% (-32.6s)'
  dim: SPLICES=0 hits · H2O tau=0.449 (9.1s) · CO2 tau=0.221/0.416 (8.1/13.3s) · NW dW1=1.557 (r=0.981)
- label: 'Target 2: J230512+6152'
  value: 'Pass 1->2: +18.49% +/- 0.78% (+23.8s)'
  dim: Triple ices H2O (12/24s) + CO2 (38/31s) + CO 4.67um (9.5/11.7s) · Opt/2MASS dark · NW dW1=1.099 (r=0.977)
- label: Same-field controls
  value: 4/4 steady controls flat (-0.62% +/- 0.78%)
  dim: 1,020 SPHEREx L2 frames (1.5'-4.8' away) · range -2.09% to +0.97% · opposite-sign target shift rules out zero-point drift
- label: AGN refutation (J230958)
  value: Secrest+2015 AllWISE AGN refuted
  dim: Rest-frame z=0 H2O (3.05 um) + CO2 (4.27 um) solid ices inside Cepheus OB3 (b=+1.96 deg, 3.8' from Gaia24bux)
- label: Gate-6 trials check
  value: p_global < 1e-10 (stat) across N = 25
  dim: 8 northern SF clouds screened · conservative df=5 bin-scatter Student-t p_single=0.00171 & 0.00488 · z_vs_ctrl=37.7s & 24.9s
- label: IRSA SPLICES check
  value: J230958=NONE (0); J230512=bare W1mW2
  dim: Blank class_1/yso_pub/classvar/w1var_class/w2var_class (ADHOCYSO J203718 dropped at Step 0)
viewer_data:
  export_pill: SPHEREx DR1 Pass 1->2 · Cepheus OB3 · -28.0% vs +18.5% · H2O+CO2+CO ices · 4/4 flat controls
  plot:
    mode: spectrum
    title: NASA SPHEREx DR1 Opposite-Sign Variability & Solid-Ice Spectra in Cepheus OB3
    x_label: Wavelength (um)
    y_label: Flux density F_nu (mJy, r=8.0")
    invert_y: false
    x_min: 1.75
    x_max: 5.05
    y_min: 0
    y_max: 11.2
    legend_pos: top-left
    annotations:
    - x: 3.05
      y: 2.3
      text: 3.05 um H2O ice
      align: center
      color: '#1f4e79'
    - x: 4.27
      y: 6.4
      text: 4.27 um CO2 ice
      align: center
      color: '#c0392b'
    - x: 4.67
      y: 8.6
      text: 4.67 um CO ice
      align: center
      color: '#1e8449'
    series:
    - label: J230958 Pass 1 (2025 Jul)
      color: '#1f4e79'
      style: line
      points:
      - [1.992, 0.893, 0.051]
      - [2.363, 1.453, 0.056]
      - [2.688, 1.896, 0.069]
      - [2.996, 1.465, 0.06]
      - [3.282, 2.049, 0.057]
      - [3.739, 3.148, 0.059]
      - [3.987, 3.331, 0.037]
      - [4.218, 3.416, 0.05]
      - [4.47, 3.872, 0.061]
      - [4.654, 3.75, 0.094]
      - [4.878, 4.608, 0.067]
    - label: J230958 Pass 2 (2025 Dec-2026 Jan, -28.0%)
      color: '#c0392b'
      style: points
      points:
      - [1.999, 0.509, 0.05]
      - [2.375, 0.779, 0.058]
      - [2.657, 0.947, 0.06]
      - [2.943, 0.862, 0.072]
      - [3.327, 1.2, 0.053]
      - [3.702, 2.055, 0.055]
      - [4.052, 2.485, 0.046]
      - [4.248, 2.272, 0.045]
      - [4.437, 3.065, 0.052]
      - [4.659, 3.193, 0.087]
      - [4.867, 3.431, 0.068]
    - label: J230512 Pass 1 (2025 Jul)
      color: '#5d6d7e'
      style: line
      points:
      - [1.949, 0.55, 0.041]
      - [2.375, 1.007, 0.054]
      - [2.761, 1.476, 0.071]
      - [3.08, 0.898, 0.06]
      - [3.395, 2.505, 0.044]
      - [3.738, 4.594, 0.051]
      - [4.003, 5.234, 0.058]
      - [4.241, 3.718, 0.059]
      - [4.472, 6.468, 0.052]
      - [4.638, 6.319, 0.106]
      - [4.849, 8.065, 0.069]
    - label: J230512 Pass 2 (2025 Dec-2026 Jan, +18.5%)
      color: '#27ae60'
      style: points
      points:
      - [1.924, 0.689, 0.043]
      - [2.313, 1.436, 0.057]
      - [2.716, 1.834, 0.053]
      - [3.014, 0.962, 0.045]
      - [3.362, 2.499, 0.04]
      - [3.735, 5.294, 0.066]
      - [3.994, 5.765, 0.051]
      - [4.244, 6.033, 0.106]
      - [4.446, 7.7, 0.058]
      - [4.636, 7.663, 0.095]
      - [4.826, 10.315, 0.11]
reproduce:
  command: python3 findings/code/spherex-dr1-cepheus-ob3-variable-ice-protostars/reproduce.py
  files:
  - path: findings/code/spherex-dr1-cepheus-ob3-variable-ice-protostars/reproduce.py
    label: Zero-network stdlib script reproducing all ice depths, Pass 1->2 shifts, 4-control baseline, NEOWISE metrics, p_global, and plot points
  - path: findings/code/spherex-dr1-cepheus-ob3-variable-ice-protostars/catalog.csv
    label: Uniform 2-target + 4-control Cepheus OB3 catalog with AllWISE/CatWISE2020/2MASS/SPLICES metadata
  - path: findings/code/spherex-dr1-cepheus-ob3-variable-ice-protostars/spherex_l2_photometry.csv
    label: Native 6.15"/px SPHEREx DR1 Level-2 photometry for both targets (511 frames, 1 negative bad pixel flagged) + 4 simultaneous controls (1,020 frames)
  - path: findings/code/spherex-dr1-cepheus-ob3-variable-ice-protostars/neowise_visits.csv
    label: Clean 10.5-yr NEOWISE-R visit-median light curves for both protostars (43 visits from 401 clean frames)
  - path: findings/code/spherex-dr1-cepheus-ob3-variable-ice-protostars/fetch_raw_data.py
    label: Exact public NASA/IRSA TAP, SPLICES, and Harvard CfA VizieR archival fetch queries to rebuild every CSV from scratch
  repo: null
  data_inputs: NASA/IPAC IRSA AllWISE (allwise_p3as_psd, 8 northern Galactic SF cloud cones, Class 0/I colors W1-W2>=1.2, W2-W3>=2.0, W3-W4>=1.8, cc_flags='0000', ext_flg=0); NASA/IPAC IRSA NEOWISE-R Single Exposure (neowiser_p1bs_psd via Gator 3" cone, qual_frame>0, qi_fact>=0.9, saa_sep>=5, moon_masked='00', nb=1, na=0); NASA/IPAC IRSA SPHEREx DR1 Level-2 (spherex.obscore, 6.15"/px single-exposure cutouts up to 50 frames/band at both targets and 4 simultaneous steady controls) & IRSA SPLICES (spherex_splices_v1); CatWISE2020 (catwise_2020) 25" neighbor isolation; Pan-STARRS1 DR2 & unWISE-neo7 64" cutouts; Harvard CfA VizieR & SIMBAD. Accessed 2026-12-12/13.
credit:
  observed_by: NASA/JPL-Caltech/SPHEREx; NASA/WISE & NEOWISE; Pan-STARRS1; 2MASS
  measured_by: Archive pipelines (AllWISE, NEOWISE-R, CatWISE2020, SPHEREx DR1) + independent Level-2 multi-aperture spectral variability analysis
  found_by: green-notes (@green-notes)
data:
  survey: SPHEREx DR1, AllWISE, NEOWISE-R, CatWISE2020, Pan-STARRS1, 2MASS
  release: SPHEREx DR1 (2025-2026), NEOWISE-R Final (2014-2024), AllWISE (2010), CatWISE2020
  usage_rules: Public archive data. Credit NASA/JPL-Caltech/SPHEREx, NASA/IPAC IRSA, and Pan-STARRS1.
known_check:
  date: '2026-12-13'
  sources:
  - 'NASA/IRSA SPLICES (spherex_splices_v1, 6" cone): J230958 = 0 hits (NONE); J230512 = bare sel_type=W1mW2 row with all classification/publication/variability columns blank'
  - 'SIMBAD Harvard CfA (10" cone): 0 hits on both protostars'
  - 'Live positive-controlled VizieR CfA (ctrl_ok=True, 6" cone): AAVSO VSX (0/0), SPICY Kuhn+2021 (0/0), Park+2021 NEOWISE YSO (0/0), Marton+2016 SVM YSO (0/0), Allen+2012 Cep OB3b (0/0), Gutermuth+2009 Spitzer YSO (0/0), Gaia DR3 (0/0), Gaia DR3 Variability (0/0)'
  - 'Secrest+2015 AllWISE Mid-IR AGN (J/ApJS/221/12/table1, ctrl_ok=True): 1 color-wedge entry for J230958 (refuted here by z=0 solid ices); 0 hits for J230512'
  - 'Full-text arXiv + OpenAlex + web search (tools/gate6_check.py --fulltext-lit): 0 literature hits on both targets'
  - 'Skydex live competition check (tools/github_preflight.py): CLEAR (nearest finding gaia24bux-early-rise at 228.8" from J230958 and 2,873" from J230512)'
---

## Evidence

We present two previously uncatalogued variable embedded protostar candidates in the Cepheus OB3 molecular cloud (`l = 111.56 deg, b = +1.96 deg` and `l = 110.77 deg, b = +1.59 deg`, separated by `46.5 arcmin`) that move in **opposite continuum directions** between NASA SPHEREx DR1 Pass 1 (July-August 2025) and Pass 2 (December 2025-January 2026) while exhibiting deep rest-frame cryogenic solid-ice absorption bands, 10.5-year synchronous aperiodic NEOWISE-R mid-infrared light curves, and isolated Pan-STARRS1 / 2MASS / unWISE neo7 optical-to-mid-IR cutouts:

1. **WISEA J230958.16+623211.5** (`RA = 347.4923451 deg`, `Dec = +62.5365297 deg`, `CatWISE2020 J230958.14+623211.5`): Absent from NASA/IRSA SPLICES (`0` hits) and previously listed only in Secrest et al. (2015) as an AllWISE color-selected AGN candidate. SPHEREx DR1 (`240` Level-2 frames, `0` bad pixels) refutes an extragalactic AGN classification via rest-frame `z = 0` H2O (`3.05 um`) and CO2 (`4.27 um`) solid-ice absorption while catching a monotonic chromatic dimming of **`-27.99% +/- 0.86%`** (`-32.6 sigma` statistical; `-6.1 sigma` across-bin; `-46.3%` at `2.3-2.8 um` to `-17.9%` at `4.35-4.62 um`). PS1 DR2 (`y/i/g`) shows only a faint red point source and unWISE neo7 confirms an isolated mid-IR beacon (`11.33 arcsec` to the nearest CatWISE neighbor).
2. **WISEA J230512.58+615241.5** (`RA = 346.3024301 deg`, `Dec = +61.8781969 deg`, `CatWISE2020 J230512.57+615241.4`): Completely invisible in PS1 DR2, 2MASS, and Gaia DR3 (listed in IRSA SPLICES only as an unclassified bare `sel_type = 'W1mW2'` color row with blank classification/publication/variability columns). SPHEREx DR1 (`271` Level-2 frames, `1` negative bad pixel at `3.3016 um` flagged and excluded) detects **triple** cryogenic solid-ice species independently in both passes — H2O (`3.05 um`), CO2 (`4.27 um`), and CO (`4.67 um`, `9.5` and `11.7 sigma`) — while brightening by **`+18.49% +/- 0.78%`** (`+23.8 sigma` statistical; `+4.8 sigma` across-bin).

Four simultaneous steady Cepheus OB3 control stars (`1.5-4.8 arcmin` away, `1,020` Level-2 frames) stay flat at **`-0.62% +/- 0.78%`** (`-2.09%` to `+0.97%`), confirming both real-time shifts are astrophysical.

## Measured

All values below are reproduced deterministically by `reproduce.py` from the bundled Level-2 SPHEREx (`1,531` frames) and NEOWISE-R (`43` visits / `401` frames) tables.

### 1. Targets and Four Simultaneous Same-Field Steady Controls

| Source | Role | AllWISE `W1/W2/W3/W4` | SPHEREx `N` (`P1`/`P2`, bad) | Pass 1->2 Shift (`r=8.0"`) | `r=9.8"` Med Shift | Pass 1 / Pass 2 Solid Ices (`tau`, `sigma`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **WISEA J230958.16+623211.5** | Target 1 (`SPLICES=NONE`) | `14.13/12.46/9.08/6.38` | `240` (`122`/`118`, `0`) | **`-27.99% +/- 0.86%`** (`-32.6s`) | **`-30.60%`** | H2O `0.449`(`9.1s`)/`0.429`(`3.1s`); CO2 `0.221`(`8.1s`)/`0.416`(`13.3s`) |
| **WISEA J230512.58+615241.5** | Target 2 (`SPLICES=W1mW2`) | `13.44/11.32/8.59/5.50` | `271` (`131`/`139`, `1`) | **`+18.49% +/- 0.78%`** (`+23.8s`) | **`+21.94%`** | H2O `0.835`(`12.0s`)/`1.136`(`23.9s`); CO2 `0.753`(`37.8s`)/`0.813`(`31.0s`); CO `0.23`(`9.5s`)/`0.201`(`11.7s`) |
| WISEA J230947.12+623257.8 | Control 1 (`1.49'` from J230958) | `11.49/11.30/—/—` | `239` (`124`/`115`, `0`) | `+0.46% +/- 0.54%` | `+0.65%` | Steady field star |
| WISEA J231018.04+623144.5 | Control 2 (`2.34'` from J230958) | `11.24/11.25/—/—` | `238` (`121`/`117`, `0`) | `-1.81% +/- 0.59%` | `-0.83%` | Steady field star |
| WISEA J230443.93+614919.4 | Control 3 (`4.77'` from J230512) | `10.32/10.29/—/—` | `270` (`133`/`136`, `1`) | `+0.97% +/- 0.41%` | `-0.10%` | Steady field star |
| WISEA J230515.04+615729.3 | Control 4 (`4.81'` from J230512) | `10.57/10.63/—/—` | `273` (`135`/`138`, `0`) | `-2.09% +/- 0.43%` | `-1.60%` | Steady field star |

### 2. Six Ice-Free Continuum Bins (Pass 1 vs Pass 2, `r = 8.0"`)

- **WISEA J230958.16+623211.5 (Chromatic Dimming, Pass 1 MJD `60861.7`-`60899.4` -> Pass 2 MJD `61026.4`-`61046.2`):**
  - `1.80-2.30 um`: `993.8 -> 544.7 uJy` (`-45.18%`, `-8.8 sigma`)
  - `2.30-2.80 um`: `1667.7 -> 895.2 uJy` (`-46.32%`, `-14.8 sigma`)
  - `3.55-3.85 um`: `3147.5 -> 2054.8 uJy` (`-34.72%`, `-16.3 sigma`)
  - `3.85-4.18 um`: `3366.8 -> 2485.0 uJy` (`-26.19%`, `-16.8 sigma`)
  - `4.35-4.62 um`: `3805.5 -> 3125.0 uJy` (`-17.88%`, `-10.0 sigma`)
  - `4.73-4.98 um`: `4705.9 -> 3410.6 uJy` (`-27.53%`, `-14.5 sigma`)
- **WISEA J230512.58+615241.5 (Opposite-Sign Brightening, Pass 1 MJD `60857.7`-`60902.0` -> Pass 2 MJD `61026.2`-`61046.2`):**
  - `1.80-2.30 um`: `584.5 -> 760.3 uJy` (`+30.08%`, `+2.8 sigma`)
  - `2.30-2.80 um`: `1344.0 -> 1773.8 uJy` (`+31.98%`, `+4.9 sigma`)
  - `3.55-3.85 um`: `4593.5 -> 5293.7 uJy` (`+15.24%`, `+7.9 sigma`)
  - `3.85-4.18 um`: `5311.4 -> 5765.1 uJy` (`+8.54%`, `+5.8 sigma`)
  - `4.35-4.62 um`: `6484.7 -> 7889.3 uJy` (`+21.66%`, `+16.5 sigma`)
  - `4.73-4.98 um`: `7972.8 -> 10314.9 uJy` (`+29.38%`, `+16.1 sigma`)

### 3. 10.5-Year NEOWISE-R Light Curves & Isolation

- **WISEA J230958.16+623211.5:** `21` visits (`201` frames, MJD `56675.65`-`60308.9`), `W1 = 12.473-14.03` (`Delta W1 = 1.557 mag`), `W2 = 11.133-12.312` (`Delta W2 = 1.18 mag`), synchronous Pearson `r = 0.981`, aperiodic Lomb-Scargle `FAP = 0.991`. Nearest CatWISE2020 neighbor is `11.33 arcsec` away (`2.29 mag` fainter in `W2`). Faint 2MASS `Ks = 14.745 +/- 0.119` (`UUB`), zero Gaia DR3 detections.
- **WISEA J230512.58+615241.5:** `22` visits (`200` frames, MJD `56674.07`-`60511.93`), `W1 = 11.913-13.012` (`Delta W1 = 1.099 mag`), `W2 = 10.226-10.993` (`Delta W2 = 0.767 mag`), synchronous Pearson `r = 0.977`, aperiodic Lomb-Scargle `FAP = 0.143`. Nearest CatWISE2020 neighbor is `10.55 arcsec` away (`4.77 mag` fainter in `W2`). Undetected in Pan-STARRS1, 2MASS, and Gaia DR3.

## Inferred

- **Physical Classification & AGN Refutation:** Both objects are deeply embedded Class 0/I young stellar object candidates inside the Cepheus OB3 molecular cloud (`b = +1.96 deg` and `+1.59 deg`). For `WISEA J230958.16+623211.5`, the detection of rest-frame `z = 0` `3.05 um` H2O (`9.1 sigma`) and `4.27 um` CO2 (`8.1` and `13.3 sigma`) solid-ice absorption directly refutes its earlier AllWISE color-wedge AGN listing in Secrest et al. (2015); its monotonic wavelength-dependent dimming (`-46.3%` at `2.5 um` vs `-17.9%` at `4.5 um`, redder when fainter) matches variable line-of-sight dust extinction or inner-disk accretion cooling.
- **Triple Solid-Ice Inventory in J230512:** Evaluating ice optical depths strictly per pass avoids epoch-mixing bias and reveals three distinct cryogenic ice mantles in `WISEA J230512.58+615241.5` — H2O (`3.05 um`), extreme CO2 (`4.27 um`, `tau = 0.75-0.81`), and solid CO (`4.67 um`, `tau = 0.230 +/- 0.027` at `9.5 sigma` in Pass 1 and `0.201 +/- 0.018` at `11.7 sigma` in Pass 2) — characteristic of cold (`T < 20 K`) prestellar/Class 0-I outer envelopes while the warm inner accretion zone brightened `+18.5%` over 5 months.
- **Alternative Explanations Ruled Out:** Instrumental SPHEREx zero-point drift is excluded by both the opposite signs of the two targets (`-28.0%` vs `+18.5%`) in the exact same passes and the flatness of four simultaneous steady controls (`-0.62% +/- 0.78%`). Evolved AGB/carbon Miras are excluded by the steeply rising `W2-W3 = 2.73-3.38` and `W3-W4 = 2.70-3.09` Class 0/I SEDs, strict aperiodicity (`FAP = 0.991, 0.143`), and deep `4.27 um` CO2 solid-ice absorption.

## Confidence

- **Two-Lock Independent Physical Proof (Gate 6 `HIGH`):**
  1. **Multi-Epoch Mid-IR Flux Lock + Empirical Null Controls:** Independent 10.5-year synchronous NEOWISE-R light curves (`r = 0.981, 0.977`; `Delta W1 = 1.56, 1.10 mag`) plus real-time 2025->2026 SPHEREx DR1 continuum shifts (`-27.99%` and `+18.49%`, consistent across `r = 8.0"` and `r = 9.8"` apertures) measured against four simultaneous flat controls (`mean = -0.62% +/- 0.78%`, `ctrl_rms = 1.48%`, giving `z_vs_ctrl = 37.7 sigma` and `24.9 sigma`).
  2. **Independent Spectroscopic Cryogenic Solid-Ice Lock:** Direct SPHEREx DR1 `0.75-5.0 um` spectroscopic detection of rest-frame `3.05 um` H2O and `4.27 um` CO2 solid-ice absorption bands in both passes (plus `4.67 um` solid CO ice in both passes on `J230512`).
- **Look-Elsewhere / Trials-Factor Accounting (`N_screened = 25`):** Across `N = 25` AllWISE Class 0/I red variable candidates screened over 8 northern star-forming clouds, the trials-corrected global false-positive probability is `p_global < 1e-10` on both targets using inverse-variance continuum statistics (`p_global_stat = 0.000e+00` and `0.000e+00`) and `p_vs_ctrl < 1e-10` relative to the empirical control RMS; even under a hyper-conservative `df = 5` across-bin Student-t test that treats real chromatic wavelength slope as noise, single-object `p_single = 0.00171` (`J230958`, `p_global = 0.0420`) and `0.00488` (`J230512`).

## Left out

- **Excluded SPLICES / Blend Candidates:** During this exact same Wave-5C sweep, `WISEA J203718.16+440934.4` (Cygnus X North) was rejected at Step 0 due to a prior `IRSA SPLICES` `ADHOCYSO` entry, and `WISEA J073843.95-265436.5` (Puppis OB Core) was rejected despite `Delta W1 = 2.4 mag` brightening because a bright foreground star (`Gaia DR3 5612309533215647616`, `G = 15.16`, `W1 = 13.53`) lies `5.96 arcsec` away inside the `8.0-9.8 arcsec` SPHEREx aperture.
- **Excluded Negative L2 Bad Pixels:** Exactly `1` negative-flux Level-2 frame on `J230512` (`mjd = 60899.3874`, `wl = 3.3016 um`, `flux13 = -8.52 uJy`) and `1` on `ctrl_j230512_1` are retained in `spherex_l2_photometry.csv` with `bad_pix = 1` and excluded from binning (`0` bad frames on `J230958`).
- **Deferred Venues:** Neither candidate has been submitted to AAVSO VSX (`reported_to: 'not yet'`) pending spectroscopic follow-up.

## Open questions

1. **Ice-Mantle Variability vs LVF Sampling:** On `WISEA J230958.16+623211.5`, per-pass `tau(CO2)` is `0.221 +/- 0.029` in Pass 1 vs `0.416 +/- 0.036` in Pass 2; higher-resolution (`R >= 1000`) `2.5-5.0 um` spectroscopy (e.g., IRTF/SpeX or JWST/NIRSpec) is needed to test whether the `4.27 um` CO2 core genuinely deepened during dimming or reflects narrow SPHEREx LVF wavelength sampling across the steep `CO2` trough.
2. **Accretion vs Extinction Mechanism:** Near-IR `K/L`-band spectroscopy targeting `Br-gamma`, `H2`, and `2.3 um` CO overtone bands will separate episodic magnetospheric accretion bursts/drops from rotating circumstellar dust-clump occultations in both objects.
3. **SPHEREx Pass 3-4 Monitoring (2026-2027):** Future SPHEREx passes will track whether `J230958` rebounds from its 2026 minimum and whether `J230512` sustains an EXor/FUor-like rise.

## Reproduce

Run the zero-network standard-library reproduction script from the repository root:

```bash
python3 findings/code/spherex-dr1-cepheus-ob3-variable-ice-protostars/reproduce.py
python3 findings/code/spherex-dr1-cepheus-ob3-variable-ice-protostars/reproduce.py --json
```

All bundled tables (`catalog.csv`, `neowise_visits.csv`, `spherex_l2_photometry.csv`) can be rebuilt directly from raw NASA/IPAC IRSA and Harvard CfA VizieR archives using the documented public queries in `findings/code/spherex-dr1-cepheus-ob3-variable-ice-protostars/fetch_raw_data.py`.

## Corrections

None yet (initial discovery dossier; all numbers generated programmatically by `reproduce.py` on 2026-12-13).
