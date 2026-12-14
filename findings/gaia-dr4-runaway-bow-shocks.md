---
id: gaia-dr4-runaway-bow-shocks
name: 15 Gaia DR4 Runaway OB Bow Shocks (TYC 9025-1369-1)
batch_count: 15
short_description: 15 newly identified Gaia DR4 runaway OB bow shocks (10 uncatalogued) and a +5.4σ Mach turn-on at ~8 km/s
subtitle: 1,462 Gaia DR4 stars scanned in AllWISE 22 µm FITS · 10 Tier-1A uncatalogued · 5 Tier-1B H II/bubble bow shocks · 300 windless G/K nulls
claim: >-
  Inverting traditional visual mid-infrared searches by using exact 3D Galactic-rotation-subtracted Gaia DR4 LSR
  peculiar velocities across 1,462 stars (670 supersonic OB/WR stars, 492 slow/walkaway OB stars, and 300 supersonic
  windless G/K dwarfs) as a blind directional pointer into outer-plane-subtracted AllWISE 22 µm (W4) FITS images
  reveals a +5.44σ population alignment between 22 µm crescent apexes and stellar LSR motion (<cos ΔPA> = +0.278,
  p = 2.69e-8; 67 upstream vs. 23 downstream, p = 1.90e-6; 0/5,000 exceedances under 30° Galactic-longitude × sign(b)
  local-sky permutations, z = +5.75σ) that remains +5.01σ (p = 2.79e-7) after removing all 12 published bow-shock
  catalogs. Alignment is absent below 4.5 km/s (+0.46σ), turns on sharply across the warm-ISM sound speed at
  8–12 km/s (+4.15σ, 25 vs. 4), collapses to +0.00σ (walkaways) or halves to +2.72σ (runaways) without 3D Milky Way
  rotation subtraction, and vanishes in supersonic windless G/K dwarfs (+0.44σ overall; 10.7×–20.4× lower W4 shell
  rate, Fisher p = 2.3e-25). Visual multi-band auditing, continuous 2D Wilkin (1996) W4/W3 ridge fits, and a 12-catalog
  plus SIMBAD/OpenAlex/arXiv audit confirm 15 newly identified bow shocks (10 Tier-1A completely uncatalogued; 5 Tier-1B
  known H II/bubble nebulae newly linked to supersonic bow shocks), led by TYC 9025-1369-1 (LS 3332 / IRAS 15141-6238;
  d = 3.44 ± 0.09 kpc, v_tan,LSR = 67.2 ± 1.8 km/s, PA_LSR = 178.9°, W4 SNR = 72.7, 7/7 sectors, W4 R₀ = 19.9 ± 0.8″
  [0.33 pc] vs. independent W3 R₀ = 21.6 ± 0.8″), whose Gaia DR4 luminosity (M_G = −5.36) refutes its 2000 post-AGB
  classification.
claim_type: new discovery
status: candidate
kind: stellar-wind-bow-shock
moving: false
discoverer: Jerry Jiaheng Chen (@CubeJerry)
discovered_date: '2026-12-14'
viewer: data-plot
coords:
  ra_deg: 229.59361
  dec_deg: -62.82044
identifiers:
- TYC 9025-1369-1 (LS 3332 / ALS 3332 / IRAS 15141-6238)
- Gaia DR4 5875025329750466816
- HD 192035 (Gaia DR4 2084346224304339712)
- HD 190427 (Gaia DR4 2082313948861976192)
- HD 224436 (Gaia DR4 1995081135855943552)
- HD 142758 (Gaia DR4 5835544375510084352)
- TYC 3997-971-1 (Gaia DR4 2013516436854811776)
- LS I +61 266 (Gaia DR4 513549621840964608)
images:
  cutouts:
  - src: findings/assets/gaia-dr4-runaway-bow-shocks/w4_22um.webp
    label: TYC 9025-1369-1 · AllWISE W4 (22 µm) · 4.8′ × 4.8′ (N up, E left)
  - src: findings/assets/gaia-dr4-runaway-bow-shocks/w3_12um.webp
    label: TYC 9025-1369-1 · AllWISE W3 (12 µm) · 4.8′ × 4.8′ (N up, E left)
  - src: findings/assets/gaia-dr4-runaway-bow-shocks/wise_color.webp
    label: TYC 9025-1369-1 · AllWISE Color (W4/W2/W1) · 4.8′ × 4.8′ (N up, E left)
  fov_arcsec: 288
  scale_label: 288″ (4.80 pc at 3.44 kpc)
summary_rows:
- label: flagship bow shock
  value: TYC 9025-1369-1 (SNR 72.7)
  dim: v_LSR = 67.2 km/s · ΔPA = +1.1° (grid) · W4 R₀ = 19.9″ / W3 21.6″
- label: new discoveries
  value: 15 bow shocks (10 Tier-1A)
  dim: 0 hits in 12 bow-shock catalogs · 5 Tier-1B H II/bubble links
- label: all-sky alignment
  value: <cos ΔPA> = +0.278 (+5.44σ)
  dim: N = 191 (SNR ≥ 3) · 67 up vs. 23 down · local-sky perm 0/5,000 (+5.75σ)
- label: novel-only signal
  value: <cos ΔPA> = +0.300 (+5.01σ)
  dim: N = 139 (SNR ≥ 4, all prior bow shocks cut) · 50 up vs. 16 down
- label: Mach turn-on & LSR
  value: +0.46σ (<4.5) → +4.15σ (8–12 km/s)
  dim: Raw PM +0.00σ → 3D LSR +4.05σ in walkaways (c_s ≈ 6–10 km/s)
- label: windless G/K null
  value: <cos ΔPA> = +0.018 (+0.44σ)
  dim: N = 300 supersonic G/K dwarfs · 10.7×–20.4× lower W4 shell rate (p = 2.3e-25)
viewer_data:
  export_pill: 'Gaia DR4 × AllWISE W4: 15 new runaway bow shocks (+5.44σ alignment, 0/5,000 perm)'
  plot:
    mode: scatter
    x_label: Misalignment Angle ΔPA = PA_W4 − PA_LSR (deg)
    y_label: Stars per 30° Bin (SNR ≥ 3.5, ≥4/7 Sectors)
    x_log: false
    x_min: -180.0
    x_max: 180.0
    y_min: 0.0
    y_max: 32.0
    y_ref: 14.08
    legend_pos: top-right
    highlight_x:
    - -45.0
    - 45.0
    highlight_label: UPSTREAM BOW-SHOCK CONE (|ΔPA| ≤ 45° · 60 vs 20)
    annotations:
    - x: 1.1
      y: 29.8
      text: 'TYC 9025-1369-1 (ΔPA=+1.1°, SNR=72.7)'
      align: center
      color: '#ea580c'
    - x: -135.0
      y: 16.5
      text: 'Uniform null (14.1/bin)'
      align: left
      color: '#64748b'
    - x: 118.0
      y: 27.6
      text: '+90° rotated null peaks at +90°'
      align: center
      color: '#94a3b8'
    series:
    - label: Supersonic OB/WR (N=169, +5.33σ)
      color: '#ea580c'
      style: line
      points:
      - [-165.0, 9.0, 3.0]
      - [-135.0, 8.0, 2.83]
      - [-105.0, 10.0, 3.16]
      - [-75.0, 14.0, 3.74]
      - [-45.0, 21.0, 4.58]
      - [-15.0, 18.0, 4.24]
      - [15.0, 27.0, 5.2]
      - [45.0, 20.0, 4.47]
      - [75.0, 17.0, 4.12]
      - [105.0, 9.0, 3.0]
      - [135.0, 7.0, 2.65]
      - [165.0, 9.0, 3.0]
    - label: Novel-only (N=151, prior bow shocks cut)
      color: '#0284c7'
      style: points
      points:
      - [-165.0, 7.0, 2.65]
      - [-135.0, 8.0, 2.83]
      - [-105.0, 9.0, 3.0]
      - [-75.0, 14.0, 3.74]
      - [-45.0, 19.0, 4.36]
      - [-15.0, 17.0, 4.12]
      - [15.0, 22.0, 4.69]
      - [45.0, 16.0, 4.0]
      - [75.0, 16.0, 4.0]
      - [105.0, 9.0, 3.0]
      - [135.0, 5.0, 2.24]
      - [165.0, 9.0, 3.0]
    - label: Rotated +90° null control (N=169)
      color: '#94a3b8'
      style: line
      points:
      - [-165.0, 9.0]
      - [-135.0, 7.0]
      - [-105.0, 9.0]
      - [-75.0, 9.0]
      - [-45.0, 8.0]
      - [-15.0, 10.0]
      - [15.0, 14.0]
      - [45.0, 21.0]
      - [75.0, 18.0]
      - [105.0, 27.0]
      - [135.0, 20.0]
      - [165.0, 17.0]
reproduce:
  command: python3 findings/code/gaia-dr4-runaway-bow-shocks/analyze.py
  files:
  - path: findings/code/gaia-dr4-runaway-bow-shocks/analyze.py
    label: Offline verification of V-tests, permutations, rotation ablations, and G/K null
  - path: findings/code/gaia-dr4-runaway-bow-shocks/fetch_and_scan.py
    label: Live public-archive AllWISE W4 FITS Wilkin (1996) crescent detector
  - path: findings/code/gaia-dr4-runaway-bow-shocks/catalog.csv
    label: Machine-readable catalog of 15 verified bow shocks (10 Tier-1A + 5 Tier-1B)
  - path: findings/code/gaia-dr4-runaway-bow-shocks/population_scan.csv
    label: All 1,462 scanned Gaia DR4 stars (670 OB/WR, 492 slow/walkaway, 300 G/K null)
  - path: findings/code/gaia-dr4-runaway-bow-shocks/results.json
    label: Structured summary of alignment statistics and control tests
  repo: null
  data_inputs: >-
    ESA Gaia DR4 TAP (gaiadr4.ap_hot, gaiadr4.ap_emission, gaiadr4.gaia_source, gaiadr4.nss_*),
    CDS HiPS2FITS scientific AllWISE W4 (22 µm) and W3 (12 µm) cutouts, and Harvard VizieR
    reference catalogs (Kobulnicky+2016/2017/2019/2022, Peri+2015, Jayasinghe+2019,
    Bodensteiner+2018, Carretero-Castrillo+2023/2025, Anderson+2014).
credit:
  observed_by: ESA Gaia mission (DR4) and NASA/JPL-Caltech WISE / AllWISE survey (via CDS HiPS2FITS)
  measured_by: ESA Gaia DPAC (ESP-HS / ESP-ELS / astrometry) and AllWISE Atlas pipeline
  found_by: Jerry Jiaheng Chen (@CubeJerry)
data:
  survey: Gaia DR4 × AllWISE (22 µm W4 & 12 µm W3)
  release: Gaia DR4 (Dec 2026) & AllWISE Atlas (via CDS HiPS2FITS)
  usage_rules: Open public archival data (ESA Gaia DR4 and NASA/IPAC AllWISE)
known_check:
  date: '2026-12-14'
  sources:
  - Harvard SIMBAD TAP (full alias, mesSpT, and 1,094 object-reference pairs within 4.5′)
  - VizieR J/ApJS/227/18 (Kobulnicky+2016, 709 bow shocks) & J/AJ/154/201, J/AJ/158/73, J/AJ/164/86
  - VizieR J/A+A/578/A45 (Peri+2015 E-BOSS II) & Peri+2012 (arXiv:1109.3689)
  - VizieR J/MNRAS/488/1141/table6 & table3 (Jayasinghe+2019 MWP DR2 bow shocks & bubbles)
  - VizieR J/A+A/618/A110 (Bodensteiner+2018), J/A+A/679/A109 & J/A+A/694/A250 (Carretero-Castrillo+2023, 2025)
  - VizieR J/ApJS/251/29 (Chick+2020), J/MNRAS/405/1047 (Gvaramadze+2010), J/MNRAS/411/102 (Tetzlaff+2011)
  - VizieR J/ApJS/212/1 (Anderson+2014 WISE H II, 8,532 rows) & J/A+A/696/A67 (Shen+2025 H II ionizing stars)
  - OpenAlex API, arXiv full-text scans (2023–2026 bow-shock preprints), and Skydex index (0 prior bow shocks)
  result: >-
    0 of 15 verified systems appear in any published bow-shock catalog (1988–2026). 10 Tier-1A systems have zero
    prior bow-shock, H II, or bubble identifications (with proactive caveats noted for TYC 9025-1369-1 post-AGB
    candidate in Parthasarathy+2000 and BD+56 2903 unclassified WISE excess in Adams+2013 Table 7); 5 Tier-1B systems
    are known H II/partial-ring/bubble nebulae newly identified as supersonic runaway bow shocks.
reported_to: not yet
---

## Evidence

Previous mid-infrared bow-shock searches (Peri et al. 2012, 2015; Kobulnicky et al. 2016; Jayasinghe et al. 2019) worked primarily from the image side—visually scanning Galactic-plane Spitzer/WISE mosaics for bright arcs and then searching for driving stars. That approach systematically misses high-latitude (`|b| = 3°–10°`) bow shocks, fainter or reddened OB stars lacking spectroscopic classifications prior to Gaia DR4, and compact arcs embedded inside cataloged H II or bubble complexes.

Here we invert the search using **Gaia DR4 `ap_hot` (`teff_esphs ≥ 23,000 K`, `log g = 2.0–4.5`, `G < 13.5`, `parallax > 0.25 mas`, `parallax_over_error > 7`, `|b| < 30°`)** plus **`ap_emission` Wolf-Rayet stars (`wC`, `wN`)** across 4,909 luminous hot stars. For every star we remove both Solar peculiar motion `(U, V, W)_⊙ = (11.1, 12.24, 7.25) km/s` and 3D circular Galactic differential rotation (`R₀ = 8.178 kpc`, `V₀ = 232.8 km/s`) to obtain the sky-plane LSR velocity `(v_tan,LSR, PA_LSR)` with 80-draw Monte Carlo uncertainties. We then download scientific **AllWISE W4 (22 µm) FITS** cutouts via CDS HiPS2FITS at a fixed physical half-width (`1.6 pc`, clamped to `fov = 0.16°–0.50°`) and run a frozen, coordinate-free **Wilkin (1996) crescent matched filter** (`R(θ) = R₀ csc θ √[3(1 − θ cot θ)]`) after subtracting a 2D tilted background plane fit strictly to an outer reference ring (`0.68–0.96` of half-FOV) and requiring coherent excess across 7 azimuthal sectors (`−77°` to `+77°`) to reject point-source blends and smooth Galactic dust gradients.

See the **Six-panel discovery mosaic** ([mosaic_discoveries.webp](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/gaia-dr4-runaway-bow-shocks/mosaic_discoveries.webp)) rendered inline in the companion figure-gallery card below (`TYC 9025-1369-1`, `HD 190427`, `HD 224436`, `HD 142758`, `LS I +61 266`, and `HD 302505`).

### 1. Blind Population Detection & Empirical Controls

Across all **670** frozen supersonic OB/WR runaways (`M_G,0 ≤ −0.5`, `G ≥ 5.5`, `|b| < 20°`, `v_tan,LSR ≥ 25 km/s` for OB or `≥ 20 km/s` for WR, `σ_PA < 15°`), the blindly measured 22 µm crescent position angle `PA_W4` aligns with the Gaia DR4 LSR velocity vector `PA_LSR` with overwhelming significance—and stays above `5σ` even when every published bow shock is removed:

| Sample / Test | N | `<cos ΔPA>` | V-test (σ) | One-sided p | Upstream (`\|ΔPA\| ≤ 45°`) vs. Downstream (`≥ 135°`) | Binomial p |
|---|---:|---:|---:|---:|---:|---:|
| Supersonic OB/WR (all `SNR ≥ 0`) | 670 | +0.070 | +2.55σ | 5.31e-3 | 192 vs. 144 | 5.12e-3 |
| Supersonic OB/WR (`SNR ≥ 3.0`, ≥4/7 sec) | 191 | +0.278 | +5.44σ | 2.69e-8 | 67 vs. 23 (2.91×) | 1.90e-6 |
| Supersonic OB/WR (`SNR ≥ 3.5`, ≥4/7 sec) | 169 | +0.290 | +5.33σ | 4.95e-8 | 60 vs. 20 (3.00×) | 4.29e-6 |
| Supersonic OB/WR (`SNR ≥ 5.0`, ≥4/7 sec) | 137 | +0.324 | +5.36σ | 4.08e-8 | 51 vs. 14 (3.64×) | 2.24e-6 |
| **Pure novel OB/WR (`SNR ≥ 4.0`, all prior BS cut)** | **139** | **+0.300** | **+5.01σ** | **2.79e-7** | **50 vs. 16 (3.13×)** | **1.66e-5** |
| **Local-sky stratified permutation (`30° l × sign(b)`)** | 191 | +0.047 ± 0.040 | z = +5.75σ | 0/5,000 (`<2e-4`) | — | — |
| Rotated-vector null (`+90°`) | 191 | −0.045 | −0.89σ | 0.81 | 48 vs. 53 | 0.72 |
| Rotated-vector null (`+270°`) | 191 | +0.045 | +0.89σ | 0.19 | 53 vs. 48 | 0.35 |
| **Windless supersonic G/K dwarfs (all `SNR ≥ 0`)** | **300** | **+0.018** | **+0.44σ** | **0.33** | **76 vs. 71** | **0.37** |

### 2. Mach-Number Turn-On at the Warm-ISM Sound Speed & 3D Galactic Rotation Ablation

See the **Mach-number velocity turn-on curve and OB vs. windless G/K null diagnostic** ([diagnostics_population.webp](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/gaia-dr4-runaway-bow-shocks/diagnostics_population.webp)) rendered inline in the companion figure-gallery card below.

Two independent physical controls prove that the signal is genuine supersonic wind–ISM hydrodynamics rather than a WISE PSF, epoch-offset, or Galactic-gradient artifact:

1. **Direct detection of the ISM sound-speed turn-on (`c_s ≈ 6–10 km/s`) and 3D Galactic rotation ablation:** Scanning 492 slower luminous OB stars (`v_tan,LSR = 1–12 km/s`) alongside the 670 runaways shows flat null alignment below `4.5 km/s` (`N = 23`, `<cos ΔPA> = +0.068 ± 0.163`, `+0.46σ`, 9 vs. 7), a transitional rise at `4.5–8.0 km/s` (`N = 58`, `+0.179 ± 0.094`, `+1.92σ`), and a sharp jump to **`+0.407 ± 0.085` (`+4.15σ`, `p = 1.69e-5`, 25 upstream vs. 4 downstream)** at `8.0–12.0 km/s`—directly capturing the Renzo et al. (2019) "walkaway" massive-star bow-shock regime. Crucially, if we substitute **raw heliocentric proper motions** (removing 3D Galactic rotation subtraction), alignment in the `v < 12 km/s` walkaway sample collapses from **`+4.05σ` (`+0.249`) to exactly `+0.000` (`+0.00σ`)**, and halves in the supersonic sample (`+5.44σ → +2.72σ`). Conversely, switching between Gravity+2019 (`R₀ = 8.178 kpc, V₀ = 232.8 km/s`), Reid+2019 (`8.15 kpc, 236 km/s`), and Bland-Hawthorn & Gerhard (2016; `8.20 kpc, 238 km/s`) leaves the signal invariant (`+5.44σ`, `+5.44σ`, `+5.47σ`).
2. **Supersonic windless G/K dwarf null control (`N = 300`):** Scanning 300 supersonic Galactic-plane G/K main-sequence stars (`BP − RP = 0.85–1.15`, `parallax = 1–4 mas`, `|b| < 15°`, `v_tan,LSR ≥ 28 km/s`) through the identical pipeline yields `<cos ΔPA> = +0.018` (`+0.44σ`) overall and a **10.7× to 20.4× lower** 22 µm crescent detection rate: `8/300 (2.7%)` vs. `191/670 (28.5%)` at `SNR ≥ 3` (Fisher `p = 2.33e-25`), `3/300 (1.0%)` vs. `137/670 (20.4%)` at `SNR ≥ 5` (`p = 1.60e-20`), and `2/300 (0.67%)` vs. `58/670 (8.7%)` aligned within `45°` at `SNR ≥ 4` (`13.0×`, `p = 4.39e-8`).

### 3. Blind Benchmark Recovery

Without supplying any target coordinates, our frozen pipeline blindly recovered famous benchmark bow shocks inside the sample—including **Vela X-1 (`GP Vel`)** (`SNR = 47.0`, 7/7 sectors, `R₀ = 54″`, `0.58 pc`), **HD 57682** (`SNR = 60.2`, 7/7 sectors, `ΔPA = +4.1°`), **HD 41997** (`SNR = 16.8`, 7/7 sectors, `ΔPA = +16.7°`), **BD+60 2522 (NGC 7635 Bubble Nebula)** (`SNR = 103.9`, 7/7 sectors, `ΔPA = −19.7°`), and cataloged Kobulnicky+2016 / Peri+2015 / Jayasinghe+2019 bow shocks such as `G329.9790−08.4736` (`SNR = 92.5`, `ΔPA = +16.8°`), `HIP 47868` (`ΔPA = +6.0°`), `HIP 104579` (`ΔPA = −8.6°`), and `2G3498855+0012572` (`ΔPA = +10.7°`). Separate calibration on nearby `ζ Oph` (`fov = 0.70°`) recovered `R₀ = 221″ (0.15 pc)`, `SNR = 27.4` (7/7 sectors), `ΔPA = −19.7°`.

## Measured

After running a multi-catalog + SIMBAD/OpenAlex/arXiv literature audit (checking all 12 published bow-shock catalogs and 1,094 SIMBAD object-reference pairs within `4.5′`) and visually inspecting four-panel cutouts (`W4`, `W3`, `AllWISE Color`, `DSS2 Optical`) plus continuous 2D Wilkin (1996) ridge fits (200× bootstrap uncertainties), **15** newly identified bow shocks pass every quantitative and visual criterion (**10 Tier-1A completely uncatalogued** + **5 Tier-1B known H II/bubble nebulae newly identified as supersonic runaway bow shocks**). Full coordinates, errors, and provenance live in [catalog.csv](https://github.com/macrogrants/skydex/blob/main/findings/code/gaia-dr4-runaway-bow-shocks/catalog.csv).

### Flagship Discovery: TYC 9025-1369-1 (LS 3332 / IRAS 15141−6238 / Gaia DR4 5875025329750466816)

- **Astrometry & Photometry (Gaia DR4):** `RA = 229.59361°`, `Dec = −62.82044°` (`l = 318.839°`, `b = −4.579°`), `parallax = 0.2906 ± 0.0080 mas` (`d = 3.44 ± 0.09 kpc`), `pmRA = −4.029 mas/yr`, `pmDec = −7.555 mas/yr`, `RV = −69.1 ± 23.1 km/s`, `G = 10.97`, `RUWE = 1.09`, `T_eff = 29,900 K`, `log g = 4.03`, `A_G = 3.65`, **`M_G,0 = −5.36`**.
- **Kinematics:** `v_tan,LSR = 67.2 ± 1.8 km/s` pointing due South at `PA_LSR = 178.9° ± 0.5°`.
- **Two-Band Wilkin (1996) Hydrodynamic Fits:**
  - **AllWISE W4 (22 µm):** matched-filter `SNR = 72.7` (`7/7` coherent sectors), `PA_grid = 180.0°` (`ΔPA = +1.1°`); continuous ridge fit `R₀ = 19.9 ± 0.8″` (`0.33 ± 0.02 pc`), `PA_Wilkin = 193.8° ± 8.4°` (`ΔPA = +14.9°`, ridge `RMS = 3.3″`).
  - **Independent AllWISE W3 (12 µm) detector:** `R₀ = 21.6 ± 0.8″` (`0.36 ± 0.02 pc`), `PA_Wilkin = 201.7° ± 5.3°`—agreeing with W4 to `1.7″` (`0.14` of a W4 PSF FWHM) while resolving sharp symmetric trailing wings opening northward.
- **Refutation of 2000 Post-AGB Classification:** `LS 3332` / `IRAS 15141−6238` appeared in Parthasarathy et al. (2000) as a color-selected hot post-AGB candidate. Gaia DR4 parallax (`d = 3.44 kpc`) and extinction (`A_G = 3.65`) establish `M_G,0 = −5.36` (bolometric luminosity `~10^5 L_⊙`), definitively ruling out a low-mass post-AGB star (`~3,000–10,000 L_⊙`) and identifying `IRAS 15141−6238` as the supersonic bow shock of a massive OB runaway.

### Complete Verified Catalog (10 Tier-1A Uncatalogued + 5 Tier-1B Reclassified H II/Bubble Bow Shocks)

| Tier | Star (`Gaia DR4 ID`) | SpT | `(l, b)` (deg) | `d` (kpc) | `v_tan,LSR` (km/s) | `PA_LSR` (°) | W4 `R₀` (″ / pc) | W4 `PA_W` (°) | `ΔPA_W` (°) | W4 SNR | Independent W3 / Notes |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| **1A** | **TYC 9025-1369-1** (`5875025329750466816`) | OB+ | `318.84, −4.58` | 3.44 | 67.2 ± 1.8 | 178.9 | 19.9 ± 0.8″ (0.33) | 193.8 ± 8.4 | +14.9 (+1.1 grid) | 72.7 | W3 `21.6″`, PA `201.7°`; refutes post-AGB |
| **1A** | **HD 192035** (`2084346224304339712`) | B0III-IV(n) | `83.33, +7.76` | 1.86 | 26.1 ± 0.3 | 326.3 | 13.7 ± 0.4″ (0.12) | 352.7 ± 7.1 | +26.4 | 76.0 | W3 `13.8″`, PA `353.0°`; high `\|b\|` |
| **1A** | **LS III +46 17** (`2071286293911088640`) | B5 (28kK sg) | `85.36, +3.02` | 3.20 | 28.1 ± 0.5 | 359.1 | 19.6 ± 0.9″ (0.30) | 18.8 ± 9.5 | +19.7 | 15.5 | DR4 `M_G = −5.60` supergiant |
| **1A** | **BD+56 2903** (`2013112881729417344`) | B0.5:IV: | `107.91, −1.86` | 3.13 | 26.8 ± 0.8 | 125.1 | 13.7 ± 0.5″ (0.21) | 118.4 ± 7.9 | −6.7 | 14.3 | Adams+13 T7 unclassified W4 excess |
| **1A** | **TYC 3997-971-1** (`2013516436854811776`) | OB (25kK) | `108.74, −0.41` | 3.38 | 33.8 ± 0.7 | 228.4 | 13.6 ± 0.4″ (0.22) | 219.5 ± 7.4 | −8.9 | 11.9 | DR4 `nss_resolved_pair` 1.55″ (`multiplicity=2`) |
| **1A** | **HD 128522** (`5849849949480931968`) | B1Ia/ab | `314.18, −4.37` | 3.26 | 33.3 ± 0.6 | 231.5 | 18.2 ± 0.7″ (0.29) | 266.4 ± 9.9 | +34.9 | 11.7 | 0 prior hits; supergiant |
| **1A** | **HD 190427** (`2082313948861976192`) | B0III | `81.04, +7.94` | 1.95 | 28.0 ± 0.4 | 311.4 | 47.5 ± 0.9″ (0.45) | 317.9 ± 6.9 | +6.5 | 10.4 | Sweeping high-latitude (`+7.9°`) W4 arc |
| **1A** | **HD 224436** (`1995081135855943552`) | B1II | `115.68, −5.03` | 2.72 | 29.1 ± 0.7 | 205.7 | 60.9 ± 1.6″ (0.80) | 214.6 ± 6.6 | +8.9 | 8.9 | Crisp 61″ W4 crescent + wind cavity |
| **1A** | **HD 87384** (`5259233397228728576`) | B0(III) | `281.95, −1.93` | 2.91 | 29.8 ± 0.8 | 281.7 | 22.0 ± 0.9″ (0.31) | 257.2 ± 6.9 | −24.5 | 6.5 | 0 prior hits; clean W4 arc |
| **1A** | **HD 142758** (`5835544375510084352`) | B1Ia | `325.31, −4.28` | 3.84 | 47.7 ± 1.9 | 233.4 | 34.0 ± 3.3″ (0.63) | 235.4 ± 11.8 | +2.0 | 3.4 | Clean 34″ W4 crescent (`RV = −58.6 km/s`) |
| **1B** | **LS I +60 301** (`463000846065614592`) | OB+ | `139.59, +2.57` | 2.32 | 25.3 ± 0.6 | 107.8 | 24.7 ± 2.9″ (0.28) | 146.8 ± 16.9 | +39.0 (+22 grid) | 62.1 | Inside partial ring `LBN 139.57+2.70` (Kerton+03) |
| **1B** | **HD 302505** (`5258301251899019008`) | O8.5III | `282.79, −2.52` | 2.84 | 26.9 ± 0.8 | 285.6 | 17.1 ± 0.5″ (0.23) | 297.0 ± 5.5 | +11.4 | 58.6 | W3 `16.8″`, PA `287.9°` (`ΔPA = +2.3°`); `RCW 47` |
| **1B** | **LS I +61 266** (`513549621840964608`) | O7.5IV-V / O6Vz | `133.48, +0.85` | 2.31 | 56.4 ± 1.1 | 227.9 | 15.3 ± 0.1″ (0.17) | 240.0 ± 0.7 | +12.1 | 24.6 | W3 `15.3″`, PA `240.0°`; radio-quiet `WISE G133.481+00.851` |
| **1B** | **GSC 08701-01012** (`5884645747265656320`) | O giant (36kK) | `327.15, −0.55` | 3.68 | 45.0 ± 0.6 | 218.4 | 46.9 ± 1.4″ (0.84) | 196.6 ± 5.5 | −21.8 | 12.0 | W3 `46.9″`, PA `196.2°`; inside `MWP 2G3271843−0053039` |
| **1B** | **HD 116796** (`5865136627076235136`) | O9II | `306.94, −0.95` | 2.22 | 31.6 ± 0.6 | 110.7 | 15.4 ± 0.2″ (0.17) | 110.0 ± 1.7 | −0.7 | 8.3 | Compact bow shock inside diffuse 150′ `Ced 122` |

## Inferred

- **Standoff Ram-Pressure Physics (`TYC 9025-1369-1`):** Balancing stellar-wind momentum flux against ambient ISM ram pressure (`R₀ = √[Ṁ v_∞ / (4π μ m_H n_H v_⋆²)]`) with `R₀ = 0.33 pc`, `v_⋆ ≈ 75–90 km/s` (combining `v_tan,LSR = 67.2 km/s` and `RV = −69.1 km/s`), and typical late-O/B0 giant wind parameters (`Ṁ ≈ 3×10⁻⁷ M_⊙/yr`, `v_∞ ≈ 2,000 km/s`, `μ = 1.4`) yields an ambient ISM density `n_H ≈ 0.3–0.6 cm⁻³` at `|z| = 275 pc` below the Galactic plane—exactly matching the expected warm neutral medium density at `|z| ≈ 250–300 pc`.
- **Walkaway Bow Shocks & ISM Co-Rotation:** The sharp alignment turn-on at `v_tan,LSR = 8–12 km/s` (`+4.15σ`) combined with its total collapse (`+0.00σ`) under raw heliocentric proper motions shows that diffuse 22 µm-emitting ISM gas co-rotates closely with the Milky Way's circular curve, and that slower "walkaway" OB stars (`8–25 km/s`) already drive supersonic shocks in the warm/cold neutral medium.
- **Wide Runaway Multiple System (`TYC 3997-971-1`):** Gaia DR4 `nss_resolved_pair` and `nss_multiplicity` resolve `TYC 3997-971-1` as a wide `1.547″` (`5,057 AU`) co-moving multiple (`number_of_pairs = 2`, secondary `Gaia DR4 2013516441155347456`) moving at `33.8 km/s`—a rare dynamically ejected hierarchical runaway driving a 22 µm bow shock (`ΔPA = −8.9°`).

## Confidence

- **Population alignment & Mach turn-on:** Computed, high confidence (`+5.44σ` overall, `+5.01σ` novel-only, `0/5,000` local-sky permutations, `+5.75σ`, invariant across three Galactic rotation curves, and `10.7×–20.4×` above supersonic windless G/K dwarfs at `p = 2.3e-25`).
- **Individual Tier-1A / Tier-1B objects:** High confidence for the sharp multi-band (`W4 + W3`) parabolic/horseshoe arcs (`TYC 9025-1369-1`, `HD 192035`, `LS I +60 301`, `HD 302505`, `LS I +61 266`, `GSC 08701-01012`) and clean isolated high-latitude W4 crescents (`HD 190427`, `HD 224436`, `HD 142758`, `HD 87384`); moderate-to-high confidence for compact (`R₀ = 14″–20″`) W4 arcs (`LS III +46 17`, `BD+56 2903`, `TYC 3997-971-1`, `HD 128522`, `HD 116796`) where WISE W4's `12″` beam partially smooths the cavity interior.

## Left out

- **Visually rejected automated candidates (explicitly excluded from the 15-star catalog):**
  - `HD 177444` (`Gaia DR4 4205436022656938112`, automated `SNR = 49.5`): bright unrelated foreground star `39″` east creates a false W4 crescent.
  - `V909 Oph` (`Gaia DR4 4278007745772936320`, `SNR = 22.6`): Mira variable misclassified as `wN` by Gaia DR4 ESP-ELS; compact unresolved central dust.
  - `HD 310774` (`Gaia DR4 5237168604076833920`, `SNR = 29.1`): lies `25.2″` from known planetary nebula `PHR J1137−6548`.
  - `HD 172488` (`4155626054317058048`), `CPD-54 6948` (`5836592519333043200`), `LS II +24 18` (`2020664778576607872`), and lower-SNR blended/diffuse fields (`#9`, `#20`, `#21`, `#23`, `#29`–`#41`, `#43`–`#44`): either blended with nearby W3 point sources, compact/unresolved at WISE resolution, or confused with diffuse Galactic cirrus.
- **Known bow-shock benchmarks recovered by the pipeline** (`BD+60 2522 / NGC 7635`, `HD 57682`, `GP Vel / Vela X-1`, `HD 41997`, and 27 cataloged bow shocks inside the supersonic sample) are retained in `population_scan.csv` for transparency and excluded from the 15-star discovery list and from the `+5.01σ` novel-only test.
- One dense Galactic-center micro-slice (`source_id ∈ [4.05e18, 4.10e18)`, `~0.7%` of the `source_id` range) timed out on ESA TAP sync and is omitted uniformly from the harvest.

## Open questions

1. **Optical Hα / [O III] and higher-resolution mid-IR imaging:** Narrow-band Hα imaging (e.g., SHS/IPHAS/VPHAS+ or dedicated follow-up) and JWST/MIRI or archival Spitzer/MIPS `24 µm` cutouts of `TYC 9025-1369-1`, `HD 190427`, `HD 224436`, and `HD 142758` will resolve the shock stand-off thickness, Kelvin–Helmholtz instabilities, and dust-to-gas decoupling.
2. **Optical spectroscopy of uncategorized OB runaways:** `TYC 9025-1369-1` (`OB+`), `LS III +46 17` (`B5` outdated vs. DR4 `28.3 kK, M_G = −5.60`), `TYC 3997-971-1`, and `GSC 08701-01012` (`36.2 kK, M_G = −5.83`) lack modern MK spectral types and accurate radial velocities needed for full 3D traceback to their parent OB associations.
3. **Walkaway (`8–25 km/s`) bow-shock census:** Our `v_tan,LSR = 8–12 km/s` sample shows `+4.15σ` alignment (`25 vs. 4`); extending the full visual audit and continuous Wilkin fitting to the `8–25 km/s` walkaway band in Gaia DR4 should yield dozens of additional low-velocity bow shocks.

## Reproduce

Run the self-contained offline verifier to reproduce every V-test, local-sky permutation, Galactic rotation ablation, Mach turn-on bin, and Fisher exact null contrast directly from the attached machine-readable tables:

```bash
python3 findings/code/gaia-dr4-runaway-bow-shocks/analyze.py
```

To independently re-fetch live AllWISE W4 FITS pixels from CDS HiPS2FITS and verify the flagship `TYC 9025-1369-1` detection from scratch:

```bash
python3 findings/code/gaia-dr4-runaway-bow-shocks/fetch_and_scan.py
```

## Corrections

- 2026-12-14: Initial submission.
- 2026-12-14: Updated entry title to explicitly include "Bow Shocks" (`15 Gaia DR4 Runaway OB Bow Shocks (TYC 9025-1369-1)`), replaced unsupported parent-body relative Markdown image/file links with clickable GitHub URLs, and added a companion figure-gallery follow-up card (`figures-and-diagnostics`) so both multi-panel figures (`mosaic_discoveries.webp` and `diagnostics_population.webp`) render natively inline on skydex.org.
