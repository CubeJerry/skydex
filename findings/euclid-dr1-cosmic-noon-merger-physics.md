---
id: euclid-dr1-cosmic-noon-merger-physics
name: Euclid DR1 Cosmic-Noon Galaxy Merger Physics
batch_count: 78099
short_description: 78,099 Euclid DR1 Cosmic-Noon galaxy pairs show violent tidal distortion and gas dilution yet 3x-damped starbursts
subtitle: 1,065,438 Euclid DR1 galaxies (EDFN, EDFS, EDFF) · 78,099 Cosmic-Noon SFMS pairs · 526,014 NISP lines · 155,275 SDSS DR18 benchmark
claim: Across 1,065,438 photo-z validated 3D spectroscopic galaxies in all three Euclid DR1 Deep Fields (yielding 78,099 unique
  Cosmic-Noon 0.85 ≤ z ≤ 1.85 SFMS major pairs, 134,569 pair galaxies vs. 205,761 velocity-offset nulls, plus 526,014 direct NISP
  emission lines and a 155,275-galaxy SDSS DR18 anchor), close mergers at 12–25 kpc simultaneously drive violent 0.16" VIS tidal
  distortion (ΔA = +0.0394 ± 0.0051 above identical-θ nulls, +7.7σ; unbinned MLE Δ2lnL = 605.2, p = 3.8e-132) and tidally funneled
  metal-poor gas dilution (Δlog([NII]/Hα) = −0.0911 ± 0.0176 dex vs. null, −5.2σ; Δ(O/H) ≈ −0.04 to −0.05 dex; surviving Hα SNR ≥ 8,
  [NII] SNR ≥ 5 at −4.7σ), yet global star-formation enhancement is damped 3×–4× relative to SDSS DR18 (z = 0.07) to 1.10–1.19× in
  both broadband SED Δlog sSFR (+0.0649 ± 0.0084 dex vs. null, +7.8σ; Δ2lnL = 212.7, p = 6.6e-47) and direct NISP ionized Δlog L(Hα)
  (+0.0759 ± 0.0093 dex vs. null, +8.1σ; Δ2lnL = 156.4, p = 1.1e-34), cutting off sharply at the halo virial velocity |Δv| ≈ 500 km/s
  and doubling in compact n_ser > 2.5 galaxies (+0.108 vs. +0.053 dex in pure disks).
claim_type: new discovery
status: candidate
kind: cosmic-noon-galaxy-merger-physics
moving: false
discoverer: Jerry Jiaheng Chen (@CubeJerry)
discovered_date: '2026-12-13'
viewer: data-plot
identifiers:
- Euclid DR1 2715311483641234854 / 2715324184641229382 (EDFN)
- Euclid DR1 2686988461652803402 / 2686987025652794753 (EDFN)
- Euclid DR1 -632215376486167160 / -632226533486166147 (EDFS)
- Euclid DR1 -576252298483253366 / -576260863483254885 (EDFS)
- Euclid DR1 -519879006277389509 / -519872406277388395 (EDFF)
- Euclid DR1 -529086077277866308 / -529092325277867654 (EDFF)
summary_rows:
- label: damped SF boost
  value: Δlog sSFR = +0.0649 dex (1.16×, +7.8σ)
  dim: 12–25 kpc vs. null · MLE Δ2lnL = 212.7 (p = 6.6×10⁻⁴⁷, r₀ = 37.1 kpc)
- label: direct NISP L(Hα)
  value: Δlog L(Hα) = +0.0759 dex (1.19×, +8.1σ)
  dim: MLE Δ2lnL = 156.4 (p = 1.1×10⁻³⁴, r₀ = 57.2 kpc) · null flat (p = 0.057)
- label: gas dilution
  value: Δlog([NII]/Hα) = −0.0911 dex (−5.2σ)
  dim: Δ(O/H) ≈ −0.04 to −0.05 dex · r₀ = 54.1 kpc · Hα≥8/[NII]≥5 audit −4.7σ
- label: 0.16" VIS tidal ΔA
  value: ΔA = +0.0394 ± 0.0051 (+7.7σ)
  dim: phys +0.0602 vs. null +0.0208 · MLE Δ2lnL = 605.2 (p = 3.8×10⁻¹³², r₀ = 16.2 kpc)
- label: 10-Gyr evolution
  value: 1.36× (SDSS z=0.07) → 1.07–1.10× (z=1.1–1.6)
  dim: L(Hα) 1.77× → 1.12× · wide pairs flip −0.020 (z=0.07) → +0.021 (z=1.3)
- label: virial & controls
  value: Sharp |Δv| ≈ 500 km/s turn-off (+17.9σ → 0)
  dim: 3D β_phys = −0.444 (−8.2σ) · EDFN/EDFS/EDFF · PA isotropic (p = 0.096)
viewer_data:
  export_pill: '78,099 Euclid DR1 Cosmic-Noon pairs: damped SF (1.16–1.19×), violent tidal ΔA, and −5.2σ [NII]/Hα dilution'
  plot:
    mode: scatter
    x_label: Projected Physical Separation r_p (kpc, log scale)
    y_label: Offset vs. Matched Isolated Twins (dex, or VIS ΔA)
    x_log: true
    x_min: 12.0
    x_max: 270.0
    y_min: -0.095
    y_max: 0.088
    y_ref: 0.0
    legend_pos: lower-right
    highlight_x:
    - 12.0
    - 50.0
    highlight_label: CLOSE-PAIR INTERACTION ZONE (12–50 kpc)
    annotations:
    - x: 22.0
      y: 0.078
      text: Damped SF boost (1.16–1.19×)
      align: left
      color: '#0284c7'
    - x: 22.0
      y: -0.082
      text: Metal-poor gas dilution (−5.2σ)
      align: left
      color: '#7c3aed'
    - x: 135.0
      y: 0.008
      text: Dead-flat velocity-offset null
      align: center
      color: '#64748b'
    series:
    - label: SED Δlog sSFR MLE (r₀=37.1 kpc, Δ2lnL=213)
      color: '#0284c7'
      style: line
      points:
      - [13.0, 0.07]
      - [16.0, 0.0661]
      - [20.0, 0.0615]
      - [26.0, 0.0554]
      - [34.0, 0.0487]
      - [45.0, 0.0416]
      - [60.0, 0.0347]
      - [80.0, 0.0289]
      - [110.0, 0.0244]
      - [150.0, 0.0221]
      - [200.0, 0.0211]
      - [255.0, 0.0209]
    - label: Direct NISP Δlog([NII]/Hα) MLE (r₀=54.1 kpc)
      color: '#7c3aed'
      style: line
      points:
      - [13.0, -0.0759]
      - [16.0, -0.0725]
      - [20.0, -0.0681]
      - [26.0, -0.0621]
      - [34.0, -0.0551]
      - [45.0, -0.0471]
      - [60.0, -0.0384]
      - [80.0, -0.03]
      - [110.0, -0.022]
      - [150.0, -0.0164]
      - [200.0, -0.0133]
      - [255.0, -0.012]
    - label: Euclid DR1 SED Δlog sSFR (N=134,569)
      color: '#0ea5e9'
      style: points
      points:
      - [20.47, 0.0603, 0.0038]
      - [36.90, 0.0467, 0.0023]
      - [72.61, 0.0315, 0.0019]
      - [137.12, 0.0226, 0.0016]
      - [227.99, 0.0212, 0.0014]
    - label: Direct NISP Δlog L(Hα) (N=27,621)
      color: '#0d9488'
      style: points
      points:
      - [20.47, 0.0657, 0.0040]
      - [36.90, 0.0514, 0.0036]
      - [72.61, 0.0311, 0.0043]
      - [137.12, 0.0149, 0.0044]
      - [227.99, 0.0101, 0.0038]
    - label: Direct NISP Δlog([NII]/Hα) dilution (N=24,244)
      color: '#7c3aed'
      style: points
      points:
      - [20.47, -0.0673, 0.0072]
      - [36.90, -0.0559, 0.0066]
      - [72.61, -0.0301, 0.0085]
      - [137.12, -0.0142, 0.0082]
      - [227.99, -0.0156, 0.0076]
    - label: 0.16" VIS Tidal ΔA phys−null (N=134,517)
      color: '#ef4444'
      style: points
      points:
      - [20.47, 0.0394, 0.0051]
      - [36.90, 0.0234, 0.0024]
      - [72.61, 0.0167, 0.0015]
      - [137.12, 0.0119, 0.0011]
      - [227.99, 0.0095, 0.0010]
    - label: Velocity-offset null sSFR (N=205,761)
      color: '#94a3b8'
      style: points
      points:
      - [20.47, -0.0046, 0.0074]
      - [36.90, -0.0094, 0.0033]
      - [72.61, -0.0048, 0.0017]
      - [137.12, -0.0026, 0.0010]
      - [227.99, -0.0010, 0.0009]
reproduce:
  command: python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py
  files:
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/paper.pdf
    label: Compiled 6-page research paper (ApJ-Letters style PDF with vector figures)
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/paper.tex
    label: Standalone 6-page ApJ-Letters-style LaTeX manuscript (builds paper.pdf via pdflatex)
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/fig_profiles.pdf
    label: 4-panel publication vector figure (Cosmic-Noon multi-probe curves, VIS tidal ΔA, virial |Δv|, 10-Gyr evolution)
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/fig_controls.pdf
    label: 15-row publication forest plot across sky fields, PA quadrants, systematic controls, and morphology splits
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/make_figures.py
    label: Publication vector figure generator reproducing fig_profiles.pdf and fig_controls.pdf from results.json
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/fetch_catalogs.py
    label: End-to-end ESA Euclid DR1 TAP + SDSS DR18 SkyServer public-archive fetcher with exact COUNT(*) audits
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py
    label: Single-source-of-truth pair extraction, SFMS twin matching, MLE, virial, and control verification script
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/results.json
    label: Exact audited statistics and 500-iteration pair-clustered bootstrap uncertainties
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/flagship_pairs.csv
    label: Verified catalog of 11 flagship Cosmic-Noon equal-mass interacting pairs across EDFN, EDFS, and EDFF
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/README.md
    label: Companion directory guide and full reproduction instructions
  repo: null
  data_inputs: Public ESA Euclid DR1 TAP (dr1.spectro_z_spe_galaxy_candidates_deep, mer_catalogue_deep_survey, mer_morphology_deep_survey, phz_photo_z_deep_survey, phz_physical_parameters_deep_survey, spectro_line_features_spe_line_features_deep) and SDSS DR18 SkyServer (SpecObj, galSpecExtra, galSpecLine).
credit:
  observed_by: ESA Euclid Mission (DR1 Deep Fields EDFN, EDFS, EDFF), Sloan Digital Sky Survey (SDSS DR18)
  measured_by: ESA Euclid Consortium (VIS, NISP SPE, MER, PHZ pipelines), SDSS MPA-JHU spectroscopic pipeline
  found_by: Jerry Jiaheng Chen (@CubeJerry)
data:
  survey: ESA Euclid DR1 Deep Survey (EDFN, EDFS, EDFF), SDSS DR18 North Galactic Cap
  release: Euclid DR1 (2026), SDSS DR18 (Abdurro'uf et al. 2022)
  usage_rules: Public archive catalogs; no proprietary pixels or restricted products.
known_check:
  date: '2026-12-13'
  sources:
  - arXiv & OpenAlex literature search ("Euclid DR1" galaxy pairs / close pairs / Cosmic Noon mergers / metallicity dilution)
  - Shah et al. (2022, ApJ 940, 4) — HST/CANDELS N ~ 200 spectroscopic pairs at z = 0.5–3.0 (too small to separate 1.15× damped enhancement from null or map [NII]/Hα dilution)
  - Fensch et al. (2017, MNRAS 465, 1934) & Patton et al. (2020, MNRAS 494, 4969) — hydrodynamical / IllustrisTNG theoretical predictions of damped high-z starbursts
  - Ellison et al. (2008, AJ 135, 1877), Scudder et al. (2012, MNRAS 426, 549), & Patton et al. (2013, MNRAS 433, L59) — local SDSS z ~ 0.08 close-pair benchmarks
  - All 746 existing Skydex entries and open PRs (zero prior Euclid DR1 spectroscopic galaxy-merger physics, Cosmic-Noon starburst damping, or [NII]/Hα dilution censuses)
  result: No prior Euclid DR1 3D spectroscopic close-pair merger census across 1.06 million galaxies, Cosmic-Noon [NII]/Hα metallicity dilution detection, or 10-Gyr SDSS-to-Euclid SFMS evolution test found as of 2026-12-13.
reported_to: not yet
---

## Evidence

We test how gravitational galaxy interactions operate at Cosmic Noon (`0.85 ≤ z ≤ 1.85`) versus the local universe (`0.03 ≤ z ≤ 0.12`) by combining **1,065,438** untruncated, photo-z validated 3D spectroscopic galaxies across all three ESA Euclid DR1 Deep Fields — EDFN (`357,995`), EDFS (`672,449`), and EDFF (`34,994`), each 100.0% verified against exact server `SELECT COUNT(*)` — with **155,275** SDSS DR18 North Galactic Cap galaxies and **526,014** direct Euclid NISP slitless emission-line detections (`SNR ≥ 3`, `F > 0`). Applying a strict angular safety floor (`θ ≥ 2.0"`, >12.5 Euclid VIS PSF FWHMs; `≥ 5.0"` in SDSS), unbiased mean-vs-mean `K = 10` `(field, z, log M_*)` Star-Forming Main-Sequence (SFMS) isolated twin matching, identical-θ velocity-offset projected nulls (`3,000 ≤ |Δv| < 15,000 km/s`), and 500-iteration pair-clustered bootstraps yields **78,099 unique Cosmic-Noon SFMS major pairs** (`134,569` pair galaxies, mass ratio ≤ 1:4, `|Δv| < 500 km/s`) versus **205,761** velocity-offset null galaxies.

1. **Four independent physical probes lock together monotonically across `r_p = 12–280 kpc`:**
   - **Broadband SED `Δlog sSFR`:** Rises smoothly from `+0.0212 ± 0.0014 dex` at `175–280 kpc` to `+0.0603 ± 0.0038 dex` (median `+0.0496 dex`) at `12–25 kpc`, reaching **`+0.0649 ± 0.0084 dex` (`1.16×`, `+7.8σ`)** above the dead-flat velocity-offset null (`−0.0046 ± 0.0074 dex`) and **`+0.0390 ± 0.0037 dex` (`+10.4σ`)** in self-referenced close-minus-wide (`[12,25) − [175,280) kpc`). Unbinned Gaussian MLE rejects a flat profile at **Δ(2 ln L) = 212.68 (`p = 6.55 × 10⁻⁴⁷`, `r₀ = 37.1 kpc`)**.
   - **Direct NISP ionized `Δlog L(Hα)` (zero broadband SED dependence):** Tracks broadband `Δlog sSFR` within `0.005 dex` in every radial bin, surging from `+0.0101 ± 0.0038 dex` at `175–280 kpc` to **`+0.0657 ± 0.0040 dex`** (**`+0.0759 ± 0.0093 dex` or `1.19×` vs. null, `+8.1σ`**; close-minus-wide `+0.0556 ± 0.0055 dex`, `+10.0σ`) at `12–25 kpc`. Unbinned MLE yields **Δ(2 ln L) = 156.41 (`p = 1.09 × 10⁻³⁴`, `r₀ = 57.2 kpc`)**, while the velocity-offset null is flat (`Δ(2 ln L) = 5.73`, `p = 0.057`).
   - **Direct NISP gas-phase metallicity dilution `Δlog([NII] 6585 / Hα)`:** Across `24,244` Cosmic-Noon pair galaxies with detected `Hα` and `[NII]`, `Δlog([NII]/Hα)` plunges monotonically from `−0.0156 ± 0.0076 dex` at `175–280 kpc` to `−0.0559 ± 0.0066 dex` (`−4.8σ` vs. null) at `25–50 kpc` and **`−0.0673 ± 0.0072 dex`** (**`−0.0911 ± 0.0176 dex` vs. null, `−5.2σ`**; close-minus-wide `−0.0517 ± 0.0103 dex`, `−5.0σ`) at `12–25 kpc` (unbinned MLE **Δ(2 ln L) = 39.24, `p = 3.01 × 10⁻⁹`, `r₀ = 54.1 kpc`**; velocity-offset null completely flat at `Δ(2 ln L) = 1.82`, `p = 0.402`). Crucially, `Δlog L([NII])` stays flat (`−0.008 dex`) while `L(Hα)` rises, and the dilution survives strict high-SNR cuts (`Hα SNR ≥ 8`, `[NII] SNR ≥ 5`): **`−0.0583 ± 0.0088 dex` at `12–25 kpc` vs. `+0.0042 ± 0.0098 dex` at `175–280 kpc` (`−0.0626 ± 0.0132 dex`, `−4.7σ`, `N = 3,127`)**.
   - **0.16" Euclid VIS tidal asymmetry `ΔA`:** Surges sharply at close separation (**Δ(2 ln L) = 605.20, `p = 3.81 × 10⁻¹³²`, `r₀ = 16.2 kpc`**) to `+0.0602 ± 0.0025` at `12–25 kpc`. The identical-θ velocity-offset null cleanly captures the `+0.0208 ± 0.0045` optical aperture wing at `2"–3"` (falling to `+0.0010–0.0020` beyond `50 kpc`), isolating a net physical tidal distortion of **`+0.0394 ± 0.0051` (`+7.7σ`)** at `12–25 kpc`, **`+0.0234 ± 0.0024` (`+9.7σ`)** at `25–50 kpc`, and **`+0.0167 ± 0.0015` (`+10.8σ`)** at `50–100 kpc`.
2. **Sharp gravitational virial velocity turn-off (`r_p = 12–50 kpc`, `N = 43,444`):** `Δlog sSFR` stays strongly positive across bound halo velocities — **`+0.0543 ± 0.0030` (`+17.9σ`)** at `0–100 km/s`, **`+0.0497 ± 0.0031` (`+16.3σ`)** at `100–250 km/s`, and **`+0.0462 ± 0.0042` (`+10.9σ`)** at `250–500 km/s` — before dropping by 70% across `500–1,000 km/s` (`+0.0160 ± 0.0083`, `+1.9σ`) and vanishing identically at `1,000–2,500 km/s` (`−0.0123 ± 0.0073`) and `3,000–15,000 km/s` (`−0.0061 ± 0.0029`). VIS `ΔA` shows the same virial step (`+0.036` to `+0.047`, `+18.5σ` below `500 km/s` → `+0.0094` above `3,000 km/s`). Pair-velocity forensics confirm a ~51:1 physical clustering contrast (~98% physical pair purity) and independent broadband photo-z agreement `med |z_ph,1 − z_ph,2| / (1 + z) = 0.031–0.037` with zero grism redshift-copying spike.
3. **3D redshift-controlled physical-vs-angular scale decoupling (`z = 0.30–1.85`, `N = 141,223`):** Fitting `y = b₀ + β_phys · log₁₀(r_p) + β_ang · log₁₀(θ) + β_z · z` proves physical separation drives `Δlog sSFR` at **`β_phys = −0.4435 ± 0.0540` (`−8.21σ`)** while **`β_ang = +0.4071 ± 0.0540` (`+7.54σ`, opposite sign to close-angular blending)**; the identical regression on `225,197` velocity-offset nulls returns pure noise (`β_phys = −0.0018`, `−0.05σ`; `β_ang = +0.0108`, `+0.28σ`).
4. **10-Gyr cosmological damping anchored to SDSS DR18 (matched `9.5 ≤ log M_* ≤ 11.0`, SFMS, close minus wide `175–280 kpc`):**
   - **SED `Δlog sSFR` (`12–25` minus `175–280 kpc`):** Drops from **`+0.1346 ± 0.0257 dex` (`1.36×`, `+5.2σ`)** in SDSS (`z = 0.073`; `+0.1131 ± 0.0134 dex` / `1.30×` at `12–50 kpc`) through **`+0.0759 ± 0.0160 dex` (`1.19×`, `12–50 kpc`)** inside Euclid DR1 at `z = 0.706`, down to **`+0.0301 ± 0.0071 dex` (`1.07×`)** at `z = 1.085` and **`+0.0423 ± 0.0055 dex` (`1.10×`; `+0.0199 ± 0.0035 dex` at `12–50 kpc`)** at `z = 1.571` — a 3.7σ decline at `12–25 kpc`, 6.7σ at `12–50 kpc`, and 3.4σ internally within Euclid DR1 alone (`z = 0.71 → 1.57`).
   - **Direct `Δlog L(Hα)` (`12–25` minus `175–280 kpc`):** Declines monotonically from **`+0.2474 ± 0.0368 dex` (`1.77×`, `+6.7σ`)** in SDSS (`z = 0.073`, 3" nuclear fiber) to **`+0.0702 ± 0.0089 dex` (`1.18×`, `+7.8σ`)** at `z = 1.085` and **`+0.0487 ± 0.0083 dex` (`1.12×`, `+5.9σ`)** at `z = 1.571`.
   - **Wide-pair SFR-density reversal:** Wide `175–280 kpc` SFMS pairs reverse sign from local group suppression (`−0.0200 ± 0.0044 dex`, `−4.5σ` at `z = 0.073`) to Cosmic-Noon enhancement (`+0.0199–0.0206 dex` at `z = 1.08–1.57`).
5. **Independent sky-hemisphere replication, PA-quadrant grism immunity, and strict systematic controls (`r_p < 50 kpc`, Cosmic Noon):**
   - **Three independent sky fields:** EDFN (`N = 6,068`: `ΔsSFR = +0.0550 ± 0.0087`, `+6.3σ`; `ΔA = +0.0159`, `+3.6σ`), EDFS (`N = 19,761`: `ΔsSFR = +0.0597 ± 0.0040`, `+14.9σ`; `ΔA = +0.0339`, `+12.7σ`), and EDFF (`N = 276`: `ΔsSFR = +0.0887 ± 0.0333`, `+2.7σ`; `ΔA = +0.0333`, `+1.9σ`).
   - **PA isotropy & grism-axis immunity:** Across `13,873` unique close pairs, the 6×30° PA histogram `[2279, 2412, 2359, 2285, 2225, 2313]` is isotropic (`χ² = 9.34`, `p = 0.096`), and all four 45° quadrants yield identical signals (`ΔsSFR = +0.0520` to `+0.0681 dex`, `+7.2σ` to `+9.3σ`; `ΔA = +0.0240` to `+0.0343`, `+5.7σ` to `+7.3σ`).
   - **Angular floor, tight photo-z, and 3D `(z, log M_*, n_ser)`-matched controls:** Raising the angular cut to `θ ≥ 3.0"` (`+0.0557 dex`, `+14.2σ`; `ΔA = +0.0233`, `+9.0σ`) and `θ ≥ 4.0"` (>25 VIS PSF FWHMs: `+0.0549 dex`, `+11.9σ`; `ΔA = +0.0190`, `+6.5σ`), tightening photo-z agreement 3× to `|z_ph − z| / (1 + z) < 0.05` (`+0.0523 dex`, `+12.1σ`; close−wide `+0.0331`, `+11.8σ`; `ΔA = +0.0325`, `+11.2σ`), and matching twins in 3D `(z, log M_*, log n_ser)` (`+0.0624 dex`, `+17.1σ`; `ΔA = +0.0274`, `+12.8σ`) all leave the results unchanged.
6. **Slitless-grism `EW(Hα)` continuum-overlap bias discovery:** Unlike `L(Hα)`, raw NISP `Δlog EW(Hα)` in the velocity-offset null plunges to **`−0.0919 ± 0.0130 dex`** at `12–25 kpc` (`Δ(2 ln L) = 110.2`, `p = 1.2 × 10⁻²⁴`) due to neighbor continuum overlap in 2D slitless extraction. Subtracting the identical-θ velocity-offset null cleanly recovers **`Δlog EW(Hα)_phys − Δlog EW(Hα)_null = +0.1068 ± 0.0143 dex` (`+7.4σ`)** at `12–25 kpc` and `+0.0492 ± 0.0103 dex` (`+4.8σ`) at `25–50 kpc`.

## Measured

### Cosmic-Noon (`0.85 ≤ z ≤ 1.85`) SFMS major-pair radial profiles across four probes

| r_p bin (kpc) | Median r_p (kpc) | N_phys / N_null | SED Δlog sSFR Phys (Null) | SED ΔsSFR Phys−Null | 0.16" VIS ΔA Phys (Null) | VIS ΔA Phys−Null | NISP Δlog L(Hα) Phys−Null | NISP Δlog([NII]/Hα) Phys−Null |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 12–25 | 20.5 | 7,464 / 1,765 | +0.0603 (−0.0046) | +0.0649 ± 0.0084 (+7.8σ) | +0.0602 (+0.0208) | +0.0394 ± 0.0051 (+7.7σ) | +0.0759 ± 0.0093 (+8.1σ) | −0.0911 ± 0.0176 (−5.2σ) |
| 25–50 | 36.9 | 18,641 / 8,973 | +0.0467 (−0.0094) | +0.0561 ± 0.0040 (+14.0σ) | +0.0295 (+0.0062) | +0.0234 ± 0.0024 (+9.7σ) | +0.0569 ± 0.0063 (+9.0σ) | −0.0602 ± 0.0125 (−4.8σ) |
| 50–100 | 72.6 | 27,174 / 29,818 | +0.0315 (−0.0048) | +0.0363 ± 0.0025 (+14.5σ) | +0.0177 (+0.0010) | +0.0167 ± 0.0015 (+10.8σ) | +0.0375 ± 0.0050 (+7.5σ) | −0.0332 ± 0.0097 (−3.4σ) |
| 100–175 | 137.1 | 33,829 / 64,778 | +0.0226 (−0.0026) | +0.0252 ± 0.0019 (+13.0σ) | +0.0136 (+0.0016) | +0.0119 ± 0.0011 (+10.6σ) | +0.0190 ± 0.0046 (+4.1σ) | −0.0131 ± 0.0087 (−1.5σ) |
| 175–280 | 228.0 | 47,461 / 100,427 | +0.0212 (−0.0010) | +0.0222 ± 0.0016 (+13.6σ) | +0.0115 (+0.0020) | +0.0095 ± 0.0010 (+9.1σ) | +0.0114 ± 0.0040 (+2.9σ) | −0.0179 ± 0.0079 (−2.2σ) |

### 10-Gyr cosmic evolution at matched stellar mass (`9.5 ≤ log M_* ≤ 11.0`, SFMS major pairs)

| Survey / Epoch | Median z | N_25 / N_50 | Wide 175–280 kpc (dex vs. iso) | SED Δlog sSFR (12–25 − Wide) | SED Δlog sSFR (12–50 − Wide) | Direct Δlog L(Hα) (12–25 − Wide) | VIS ΔA_25 (Phys−Null) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SDSS DR18 (0.03–0.12) | 0.073 | 205 / 710 | −0.0200 ± 0.0044 | +0.1346 ± 0.0257 (1.36×) | +0.1131 ± 0.0134 (1.30×) | +0.2474 ± 0.0368 (1.77×) | — |
| Euclid DR1 (0.30–0.85) | 0.706 | 343 / 1,133 | +0.0395 ± 0.0107 | +0.0553 ± 0.0259 (1.14×) | +0.0759 ± 0.0160 (1.19×) | — | +0.0551 ± 0.0181 |
| Euclid DR1 (0.85–1.35) | 1.085 | 3,023 / 11,041 | +0.0199 ± 0.0024 | +0.0301 ± 0.0071 (1.07×) | +0.0326 ± 0.0042 (1.08×) | +0.0702 ± 0.0089 (1.18×) | +0.0539 ± 0.0077 |
| Euclid DR1 (1.35–1.85) | 1.571 | 2,939 / 10,003 | +0.0206 ± 0.0021 | +0.0423 ± 0.0055 (1.10×) | +0.0199 ± 0.0035 (1.05×) | +0.0487 ± 0.0083 (1.12×) | +0.0363 ± 0.0098 |

### Unbinned Gaussian MLE exponential decay fits `y(r_p) = A₀ · exp(−r_p / r₀) + c₀`

- **Cosmic-Noon SED `Δlog sSFR` (phys, `N = 134,569`):** `A₀ = +0.070`, `r₀ = 37.1 kpc`, `c₀ = +0.021`, Δ(2 ln L) = 212.7 (`p = 6.6 × 10⁻⁴⁷`) vs. constant, Δ(2 ln L) = 1,501.1 vs. zero.
- **Cosmic-Noon direct NISP `Δlog L(Hα)` (phys, `N = 27,621`):** `A₀ = +0.084`, `r₀ = 57.2 kpc`, `c₀ = +0.007`, Δ(2 ln L) = 156.4 (`p = 1.1 × 10⁻³⁴`) vs. constant (`null`: Δ(2 ln L) = 5.7, `p = 0.057`).
- **Cosmic-Noon direct NISP `Δlog([NII]/Hα)` (phys, `N = 24,244`):** `A₀ = −0.082`, `r₀ = 54.1 kpc`, `c₀ = −0.011`, Δ(2 ln L) = 39.2 (`p = 3.0 × 10⁻⁹`) vs. constant (`null`: Δ(2 ln L) = 1.8, `p = 0.402`).
- **Cosmic-Noon 0.16" VIS `ΔA` (phys, `N = 134,517`):** `A₀ = +0.167`, `r₀ = 16.2 kpc`, `c₀ = +0.013`, Δ(2 ln L) = 605.2 (`p = 3.8 × 10⁻¹³²`) vs. constant.
- **SDSS DR18 SFMS benchmark (`N = 11,902`):** `Δlog sSFR` (`A₀ = +0.185`, `r₀ = 55.6 kpc`, Δ(2 ln L) = 98.3), `Δlog L(Hα)` (`A₀ = +0.329`, `r₀ = 55.2 kpc`, Δ(2 ln L) = 160.3), and `Δlog EW(Hα)` (`A₀ = +0.293`, `r₀ = 51.3 kpc`, Δ(2 ln L) = 220.2).

### Physical scaling & structural dichotomy (`r_p < 50 kpc`, Cosmic Noon SFMS, Phys−Null)

- **Mass ratio:** Major 1:1–1:2 (`N = 15,021`): `+0.0621 ± 0.0046 dex` (`+13.4σ`), `ΔA = +0.0283`; Major 1:2–1:4 (`N = 11,084`): `+0.0551 ± 0.0055 dex` (`+10.0σ`), `ΔA = +0.0316`; Minor 1:4–1:10 (`N = 8,477`): `+0.0549 ± 0.0065 dex` (`+8.5σ`), `ΔA = +0.0245`.
- **Stellar mass:** Low (`9.0–9.7`): `+0.0627 ± 0.0042 dex`; Mid (`9.7–10.3`): `+0.0582 ± 0.0056 dex`; High (`≥ 10.3`): `+0.0576 ± 0.0146 dex`.
- **VIS Sérsic morphology (`n_ser`) — factor-of-two dichotomy:** Extended pure disks (`n_ser < 1.5`, `N = 18,515`): **`+0.0530 ± 0.0039 dex` (`1.13×`, `+13.6σ`; `+0.0560` under 3D `n_ser`-matched controls)** despite maximal tidal asymmetry (`ΔA = +0.0329`, `+13.8σ`). Compact/bulge-dominated galaxies (`n_ser > 2.5`, `N = 3,638`): **`+0.1082 ± 0.0121 dex` (`1.28×`, `+8.9σ`; `+0.1096 ± 0.0132` under strict 3D `n_ser`-matched controls)**.

### Selected flagship Cosmic-Noon equal-mass interacting pairs (`flagship_pairs.csv`)

| Field | Euclid DR1 `object_id_1` / `object_id_2` | z₁ / z₂ | θ (") | r_p (kpc) | \|Δv\| (km/s) | log M_* (1 / 2) | A₁ (ΔA₁) | Δlog sSFR₁ | log L(Hα) (ΔL_Hα) | Δlog([NII]/Hα)₁ |
|---|---|---|---:|---:|---:|---|---|---:|---|---:|
| EDFN | `2715311483641234854` / `...24184641229382` | 1.1897 / 1.1899 | 2.80 | 23.2 | 30 | 10.13 / 10.18 | 0.864 (+0.541) | +0.32 | 43.02 (+0.74) | — |
| EDFN | `2686988461652803402` / `...987025652794753` | 1.1114 / 1.1118 | 3.12 | 25.6 | 60 | 10.45 / 10.70 | 0.554 (+0.250) | +0.48 | 42.45 (+0.38) | −0.18 |
| EDFS | `-632215376486167160` / `...226533486166147` | 1.5165 / 1.5175 | 2.68 | 22.7 | 120 | 10.00 / 9.76 | 1.226 (+0.883) | +0.45 | 42.21 (+0.29) | −0.14 |
| EDFS | `-576252298483253366` / `...60863483254885` | 1.3388 / 1.3377 | 2.12 | 17.8 | 150 | 10.12 / 9.87 | 1.141 (+0.813) | +0.57 | 42.60 (+0.73) | +0.16 |
| EDFF | `-519879006277389509` / `...872406277388395` | 0.9331 / 0.9324 | 2.14 | 16.8 | 120 | 10.18 / 10.50 | 0.867 (+0.549) | +0.27 | 42.47 (+0.24) | −0.03 |
| EDFF | `-529086077277866308` / `...092325277867654` | 1.0453 / 1.0443 | 2.05 | 16.6 | 150 | 10.03 / 10.13 | 0.545 (+0.155) | +0.27 | 42.54 (+0.16) | −0.27 |

## Inferred

1. **Resolution of the Cosmic-Noon merger starburst debate:** High-gas-fraction (`f_gas ~ 40–60%`), supersonically turbulent Cosmic-Noon disks already form stars near their local gravitational instability ceiling, dampening merger-driven SFR enhancements by 3×–4× compared to cold low-redshift disks (to `1.10–1.19×` at `12–25 kpc`), directly validating hydrodynamical simulations (Fensch et al. 2017; Patton et al. 2020) and explaining why prior `N ~ 200` HST/CANDELS studies (Shah et al. 2022) lacked power to separate this `0.05–0.07 dex` enhancement from zero.
2. **Active metal-poor gas inflows at `z ~ 1.3`:** Both ionized `Δlog L(Hα)` (`r₀ = 57.2 kpc`) and `Δlog([NII]/Hα)` (`r₀ = 54.1 kpc`) follow the exact same ~55 kpc exponential tidal-inflow scale length measured in local SDSS mergers (`r₀ = 51–56 kpc`), while `0.16"` VIS tidal asymmetry rises steeply below `25 kpc` (`r₀ = 16.2 kpc`). Under the Pettini & Pagel (2004) N2 calibration (`12 + log(O/H) = 8.90 + 0.57 · log([NII]/Hα)`), the `−0.067` to `−0.091 dex` `[NII]/Hα` drop implies **`Δ[12 + log(O/H)] ≈ −0.038 to −0.052 dex`** of pristine outer-disk gas funneled inward by tidal torques (Torrey et al. 2012; Bustamante et al. 2020).
3. **Compaction-assisted nuclear starbursts ("blue nuggets"):** Compact/bulge-dominated pairs (`n_ser > 2.5`) achieve twice the merger starburst boost (`1.28×`) of extended pure disks (`n_ser < 1.5`, `1.13×`) even when matched strictly to isolated `n_ser > 2.5` twins, consistent with deeper central potentials converting tidally funneled gas into nuclear starbursts (Dekel & Burkert 2014; Zolotov et al. 2015).
4. **Wide-pair environmental reversal:** The sign flip in wide `175–280 kpc` SFMS pairs from `−0.020 dex` suppression at `z = 0.07` to `+0.021 dex` enhancement at Cosmic Noon directly traces the cosmological SFR-density reversal (Elbaz et al. 2007) and gas-rich filament accretion.

## Confidence

High (computed). Every primary Cosmic-Noon signal exceeds `5σ` to `24σ` under 500-iteration pair-clustered bootstraps and unbinned likelihood-ratio tests (`Δ2lnL = 605.2` for VIS `ΔA`, `212.7` for SED `Δlog sSFR`, `156.4` for direct NISP `Δlog L(Hα)`, and `39.2` for `Δlog([NII]/Hα)`); the `|Δv|` velocity profile drops sharply at the halo virial scale `~500 km/s`; 3D redshift-controlled regression isolates physical separation at `−8.2σ`; and all effects survive independent three-hemisphere replication, PA-quadrant grism tests, `θ ≥ 4.0"`, strict `|z_ph − z| / (1 + z) < 0.05`, 3D `(z, log M_*, n_ser)`-matched controls, and high-SNR (`Hα ≥ 8`, `[NII] ≥ 5`) spectroscopic audits. Note explicitly two physical/instrumental caveats: (a) SDSS 3" fibers sample nuclear `~4.5 kpc` light whereas NISP slitless spectra integrate full-galaxy light (hence our primary 10-Gyr damping proof rests on both aperture-matched total SED `sSFR` and internal Euclid evolution `z = 0.71 → 1.57`), and (b) Euclid NISP Red Grism resolution (`R ~ 380–450`) partially blends `Hα` and `[NII] 6585` (jointly deblended by the Euclid SPE pipeline; flat in the velocity-offset null and robust at `SNR ≥ 8/5`).

## Left out

- **Quiescent galaxies in primary SFMS matching:** All `1,065,438` Euclid and `155,275` SDSS galaxies were used to enforce strict physical isolation (`r_p > 300 kpc`, `|Δv| > 1,500 km/s`), but primary pair-vs-twin matching restricted both pairs and isolated controls to epoch-matched SFMS galaxies (`log sSFR > −10.8` in SDSS, `> −10.3` at `z = 0.30–0.85`, `> −10.0` at `z = 0.85–1.85`) because 49% of SDSS galaxies are quenched red-sequence systems while quiescent Euclid NISP spectra exhibit `2.7×` larger photo-z scatter (`0.065` vs. `0.024`).
- **Ultra-compact blends (`θ < 2.0"` in Euclid, `r_p ≲ 16 kpc` at `z ~ 1.3`):** Excluded by design to stay >12.5 VIS PSF FWHMs clear of nuclear deblending artifacts; late-stage coalescing mergers (`r_p < 12 kpc`) require dedicated post-merger image classification.
- **Broad-line Type-1 AGN (`Ha_broad`):** An untruncated pull of all `4,514` Euclid DR1 `Ha_broad` (`SNR ≥ 5`) detections showed only `705` pass `extended_prob > 0.9` (bright quasars are point-like) and broad lines carry `~500 km/s` centroid uncertainty (`med z_err = 0.0036`, 6–9× larger than narrow `Hα`), preventing unbiased `|Δv| < 500 km/s` pair selection without relaxing point-source and velocity cuts.
- **Stratified NISP line fetch:** Direct emission lines were fetched for 100% of all `12–25 kpc` pairs and nulls plus deterministic seeded draws (`random_state = 42`, `526,014` lines across `152,657` target galaxies) across `25–280 kpc` to keep live TAP reproduction under ~6 minutes.

## Open questions

1. Higher-resolution near-IR spectroscopy (`R ≥ 3,000`, e.g., JWST/NIRSpec, VLT/MOONS, Keck/MOSFIRE) of our flagship `12–25 kpc` Cosmic-Noon pairs (`flagship_pairs.csv`) will cleanly resolve `Hα` from `[NII] 6585` to directly measure nuclear metallicity gradients and separate metallicity dilution from ionization-parameter shifts.
2. Extending this exact SFMS twin-control framework to Euclid DR1/DR2 Wide Survey fields (`~10×` sky area) and deep-learning post-merger coalescence classifiers (`r_p < 12 kpc`) will test whether damped pre-coalescence starbursts remain damped at final nuclear coalescence or spike briefly during compaction.
3. Mid-IR / X-ray cross-matching (e.g., Chandra/eROSITA/Spitzer/JWST over EDFN and EDFS) can measure dust-obscured starburst and obscured-AGN enhancement in these exact `78,099` Cosmic-Noon pairs.

## Reproduce

Inspect the audited `results.json` summary offline (zero network required):

```bash
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py
```

To rebuild all untruncated catalogs directly from public ESA Euclid DR1 TAP and SDSS DR18 SkyServer archives, recompute every statistic and control, regenerate the publication vector figures, and compile the 6-page ApJ-Letters-style PDF (`numpy`, `scipy`, `pandas`, `requests`, `matplotlib`, `pdflatex`):

```bash
CACHE_DIR=./euclid_merger_cache
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/fetch_catalogs.py --cache-dir "$CACHE_DIR"
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py --cache-dir "$CACHE_DIR" --export-line-targets
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/fetch_catalogs.py --cache-dir "$CACHE_DIR" --fetch-lines
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py --cache-dir "$CACHE_DIR" --recompute
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/make_figures.py
cd findings/code/euclid-dr1-cosmic-noon-merger-physics && pdflatex paper.tex && pdflatex paper.tex
```

## Corrections

- 2026-12-13: Initial verified submission prepared for Skydex with clean Unicode typography (zero raw LaTeX in Markdown), interactive `data-plot` viewer, audited `results.json`, `flagship_pairs.csv`, publication vector figures, and compiled 6-page `paper.pdf`.
