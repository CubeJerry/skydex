---
id: euclid-dr1-cosmic-noon-merger-physics
name: Euclid DR1-Foundation Cosmic-Noon Galaxy Merger Physics
batch_count: 78099
short_description: 78,099 Euclid DR1-Foundation Cosmic-Noon galaxy pairs show excess asymmetry & N2 depression with damped SF
subtitle: 1,065,438 Euclid DR1-Foundation galaxies (EDFN, EDFS, EDFF) · 78,099 Cosmic-Noon major pairs · 526,014 NISP line rows · 155,275 SDSS Legacy/MPA-JHU benchmark
claim: Across 1,065,438 photo-z validated spectroscopic galaxies in all three Euclid DR1-Foundation Deep Fields (DR1_R1, released
  12 November 2026; yielding 78,099 unique Cosmic-Noon 0.85 ≤ z ≤ 1.85 star-forming major pairs, 134,569 pair galaxies in 63,968
  connected components vs. 205,761 velocity-offset nulls, plus 526,014 direct NISP line rows across 142,886 unique galaxies and a
  155,275-galaxy SDSS-I/II Legacy + MPA-JHU local benchmark), close pairs at 12–25 kpc simultaneously show enhanced ~0.18" VIS
  optical asymmetry (ΔA = +0.0394 ± 0.0051 above identical-θ projected nulls, +7.7σ; working-likelihood Δ2lnL = 605.2, r₀ = 16.2
  kpc) and a single-grism RGS (spe_line_qual_gf in {212, 252}) N2-index depression (Δlog([NII]/Hα) = −0.0794 ± 0.0180 dex vs. null,
  −4.4σ; close−wide −0.0510 dex, −4.7σ; PP04-equivalent Δ(O/H) ≈ −0.038 to −0.045 dex, surviving qual == 212 at −5.0σ, Hα SNR ≥ 8 /
  [NII] SNR ≥ 5 at −4.6σ, Hα ≥ 10 at −4.1σ, Ha_broad AGN exclusion at −4.9σ, det_quality_flag = 0 at −3.7σ, and both sides of the
  z = 1.08 grism transition), while total-SED star-formation enhancement is damped over ~8.5 Gyr in median lookback time (z = 0.073
  to 1.571) from 1.36× (+0.135 dex) locally to 1.07–1.10× (+0.030–0.042 dex) at Cosmic Noon — and monotonically under a common
  17.5–50 kpc completeness floor from 1.28× (+0.108 dex) to 1.04× (+0.019 dex, 6.2σ decline) — alongside observed RGS Δlog L(Hα)
  = +0.0761 ± 0.0094 dex (1.19× vs. null, +8.1σ; direct-integration +11.9σ) and approximately twice the logarithmic sSFR offset in
  compact n_ser > 2.5 galaxies (+0.108 vs. +0.053 dex in disk-like n_ser < 1.5 systems; 1.28× vs. 1.13×).
claim_type: new discovery
status: candidate
kind: cosmic-noon-galaxy-merger-physics
moving: false
discoverer: Jerry Jiaheng Chen (@CubeJerry)
discovered_date: '2026-12-13'
viewer: data-plot
identifiers:
- Euclid DR1-F 2715311483641234854 / 2715324184641229382 (EDFN)
- Euclid DR1-F 2686988461652803402 / 2686987025652794753 (EDFN)
- Euclid DR1-F -632215376486167160 / -632226533486166147 (EDFS)
- Euclid DR1-F -576252298483253366 / -576260863483254885 (EDFS)
- Euclid DR1-F -519879006277389509 / -519872406277388395 (EDFF)
- Euclid DR1-F -529086077277866308 / -529092325277867654 (EDFF)
summary_rows:
- label: damped SF boost
  value: Δlog sSFR = +0.0649 dex (1.16×, +7.8σ)
  dim: 12–25 kpc vs. null · connected-component bootstrap · r₀ = 37.1 kpc
- label: RGS observed L(Hα)
  value: Δlog L(Hα) = +0.0761 dex (1.19×, +8.1σ)
  dim: RGS qual 212/252 · r₀ = 50.6 kpc (HT-wt 50.8 kpc) · DI +11.9σ
- label: RGS N2 depression
  value: Δlog([NII]/Hα) = −0.0794 dex (−4.4σ)
  dim: PP04-equiv −0.038 to −0.045 dex · qual==212 −5.0σ · z<1.08 & ≥1.08
- label: ~0.18" VIS asymmetry
  value: ΔA = +0.0394 ± 0.0051 (+7.7σ)
  dim: phys +0.0602 vs. null +0.0208 · r₀ = 16.2 kpc · det_flag=0 +4.6σ
- label: ~8.5-Gyr evolution
  value: 1.28× (z=0.07) → 1.04× (z=1.57) [17.5–50 kpc]
  dim: 12–25 kpc 1.36× → 1.07–1.10× · wide baseline flips −0.020 → +0.021
- label: quality & controls
  value: Non-circular |Δv| decline + Le Brun+26 HQ SPE
  dim: med σ_Δv = 100 km/s · fixed-θ/fixed-z −13.3σ · placebo <0.001 dex
viewer_data:
  export_pill: '78,099 Euclid DR1-Foundation Cosmic-Noon pairs: damped SF (1.16–1.19×), excess VIS ΔA, and RGS N2 depression'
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
      y: 0.079
      text: Damped SF boost (1.16–1.19×)
      align: left
      color: '#0284c7'
    - x: 22.0
      y: -0.082
      text: RGS 212/252 N2 depression (−4.4σ)
      align: left
      color: '#7c3aed'
    - x: 135.0
      y: 0.008
      text: Small-amplitude velocity-offset null
      align: center
      color: '#64748b'
    series:
    - label: SED Δlog sSFR exp. fit (r₀=37.1 kpc, Δ2lnL=213)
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
    - label: RGS 212/252 Δlog([NII]/Hα) fit (r₀=51.6 kpc)
      color: '#7c3aed'
      style: line
      points:
      - [13.0, -0.0741]
      - [16.0, -0.0706]
      - [20.0, -0.0662]
      - [26.0, -0.0603]
      - [34.0, -0.0533]
      - [45.0, -0.0454]
      - [60.0, -0.0369]
      - [80.0, -0.0289]
      - [110.0, -0.0214]
      - [150.0, -0.0162]
      - [200.0, -0.0135]
      - [255.0, -0.0124]
    - label: Euclid DR1-F SED Δlog sSFR (N=134,569)
      color: '#0ea5e9'
      style: points
      points:
      - [20.47, 0.0603, 0.0038]
      - [36.90, 0.0467, 0.0023]
      - [72.61, 0.0315, 0.0019]
      - [137.12, 0.0226, 0.0016]
      - [227.99, 0.0212, 0.0014]
    - label: NISP RGS Δlog L(Hα) (N=26,683)
      color: '#0d9488'
      style: points
      points:
      - [20.47, 0.0689, 0.0039]
      - [36.90, 0.0530, 0.0037]
      - [72.61, 0.0312, 0.0047]
      - [137.12, 0.0156, 0.0047]
      - [227.99, 0.0126, 0.0042]
    - label: NISP RGS Δlog([NII]/Hα) (N=23,233)
      color: '#7c3aed'
      style: points
      points:
      - [20.47, -0.0662, 0.0074]
      - [36.90, -0.0537, 0.0069]
      - [72.61, -0.0277, 0.0088]
      - [137.12, -0.0155, 0.0089]
      - [227.99, -0.0151, 0.0083]
    - label: ~0.18" VIS ΔA phys−null (N=134,517)
      color: '#ef4444'
      style: points
      points:
      - [20.47, 0.0394, 0.0051]
      - [36.90, 0.0234, 0.0025]
      - [72.61, 0.0167, 0.0016]
      - [137.12, 0.0119, 0.0012]
      - [227.99, 0.0095, 0.0009]
    - label: Velocity-offset null SED (N=205,761)
      color: '#94a3b8'
      style: points
      points:
      - [20.47, -0.0046, 0.0074]
      - [36.90, -0.0094, 0.0034]
      - [72.61, -0.0048, 0.0016]
      - [137.12, -0.0026, 0.0011]
      - [227.99, -0.0010, 0.0009]
reproduce:
  command: python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py
  files:
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/paper.pdf
    label: Compiled 7-page research paper (two-column PDF with vector figures)
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/paper.tex
    label: Standalone 7-page two-column LaTeX manuscript (builds paper.pdf via pdflatex)
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/fig_profiles.pdf
    label: 4-panel publication vector figure (Cosmic-Noon diagnostics, VIS ΔA, non-circular |Δv|, ~8.5-Gyr evolution)
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/fig_controls.pdf
    label: 17-row publication forest plot across Deep Fields, PA quadrants, DR1-Foundation quality audits, and morphology splits
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/make_figures.py
    label: Publication vector figure generator reproducing fig_profiles.pdf and fig_controls.pdf from results.json
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/fetch_catalogs.py
    label: End-to-end ESA Euclid DR1-Foundation TAP + SDSS Legacy/MPA-JHU public-archive fetcher with COUNT(*) and quality flags
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py
    label: Single-source-of-truth pair extraction, connected-component bootstrap, RGS 212/252 line filtering, and quality audits
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/results.json
    label: Exact audited statistics, 500-iteration connected-component bootstraps, quality audits, and placebo tests
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/flagship_pairs.csv
    label: Verified catalog of 11 flagship Cosmic-Noon equal-mass interacting pairs with coordinates and σ_Δv across EDFN, EDFS, EDFF
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/README.md
    label: Companion directory guide and full reproduction instructions
  repo: null
  data_inputs: Public ESA Euclid DR1-Foundation TAP (DR1_R1; spectro_z_spe_galaxy_candidates_deep, spectro_z_spe_classification_deep, spectro_z_spe_quality_deep, mer_catalogue_deep_survey, mer_morphology_deep_survey, phz_photo_z_deep_survey, phz_physical_parameters_deep_survey, spectro_line_features_spe_line_features_deep) and SDSS-I/II Legacy + MPA-JHU (SpecObj, galSpecExtra, galSpecLine) retrieved via SDSS DR18 SkyServer.
credit:
  observed_by: ESA Euclid Mission (DR1-Foundation Deep Fields EDFN, EDFS, EDFF), Sloan Digital Sky Survey (SDSS-I/II Legacy)
  measured_by: ESA Euclid Consortium (VIS, NISP SPE, MER, PHZ pipelines), MPA-JHU spectroscopic pipeline
  found_by: Jerry Jiaheng Chen (@CubeJerry)
data:
  survey: ESA Euclid DR1-Foundation Deep Survey (EDFN, EDFS, EDFF), SDSS-I/II Legacy North Galactic Cap
  release: Euclid DR1-Foundation (DR1_R1, 12 November 2026; Aussel et al. 2026; Le Brun et al. 2026), MPA-JHU DR7/DR8 via SDSS DR18 SkyServer (Almeida et al. 2023)
  usage_rules: Public archive catalogs; no proprietary pixels or restricted products.
known_check:
  date: '2026-12-13'
  sources:
  - arXiv & OpenAlex literature search ("Euclid DR1" galaxy pairs / close pairs / Cosmic Noon mergers / metallicity dilution)
  - Shah et al. (2022, ApJ 940, 4) — 2,351 spectroscopic galaxy pairs (1,327 with ΔV < 1,000 km/s) across COSMOS/CANDELS at 0.5 < z < 3.0 (plus smaller visually classified subsamples), finding 1.23× SFR enhancement at <25 kpc without homogeneous space-based Hα / [NII] line spectroscopy
  - Euclid Collaboration: Aussel et al. (2026, arXiv:2611.16510) & Le Brun et al. (2026, arXiv:2611.17960) — DR1-Foundation release and spectroscopic validation papers
  - Fensch et al. (2017, MNRAS 465, 1934) & Patton et al. (2020, MNRAS 494, 4969) — hydrodynamical / IllustrisTNG models motivating damped high-z merger SFR boosts
  - Ellison et al. (2008, AJ 135, 1877), Scudder et al. (2012, MNRAS 426, 549), & Patton et al. (2013, MNRAS 433, L59) — local SDSS z ~ 0.08 close-pair benchmarks
  - All 746 existing Skydex entries and open PRs (zero prior Euclid DR1-Foundation spectroscopic galaxy-merger physics, Cosmic-Noon starburst damping, or RGS N2-depression censuses)
  result: No prior Euclid DR1-Foundation 78,099-pair Cosmic-Noon merger census combining broadband SED sSFR, ~0.18" VIS asymmetry, and quality-filtered single-grism RGS Hα + [NII]/Hα spectroscopy with an ~8.5-Gyr SDSS Legacy/MPA-JHU comparison found as of 2026-12-13.
reported_to: not yet
---

## Evidence

We test how galaxy interactions behave at Cosmic Noon (`0.85 ≤ z ≤ 1.85`) versus the local universe (`0.03 ≤ z ≤ 0.12`) by combining **1,065,438** untruncated, photo-z validated spectroscopic galaxies across all three ESA **Euclid DR1-Foundation** (`data_set_release = DR1_R1`, released 12 November 2026; complete DR1 with LE3 weak-lensing/clustering products follows in June 2027) Deep Fields — EDFN (`357,995`, median `spe_n_dith_med = 20`), EDFS (`672,449`, median `26`), and EDFF (`34,994`, median `3`) over the `~53 deg²` Deep Survey footprint — with **155,275** SDSS-I/II Legacy + MPA-JHU (`galSpecExtra` / `galSpecLine`, retrieved via the SDSS DR18 SkyServer) local benchmark galaxies and **526,014** raw Euclid NISP emission-line measurements across **142,886** unique galaxies.

Applying a strict angular floor (`θ ≥ 2.0"` in Euclid, >11.1 effective `~0.18"` VIS PSF FWHMs; `≥ 5.0"` in SDSS), major-pair mass ratio `0.25 ≤ q = M_sec / M_prim ≤ 1` (`|Δlog M_*| ≤ 0.602`), unbiased mean-vs-mean `K = 10` `(field, z, log M_*)` star-forming-selected isolated twin controls (validated by `N = 5,000`/field matched pseudo-pair placebos at `−0.0005` to `−0.0003 dex`), identical-θ velocity-offset projected nulls (`3,000 ≤ |Δv| < 15,000 km/s`), and 500-iteration **connected-component cluster-robust bootstraps** (Union-Find over the galaxy-pair graph) yields **78,099 unique Cosmic-Noon star-forming major pairs** (`134,569` pair galaxies in `63,968` connected components: `72.3%` mutual two-member pairs and `27.7%` one-sided pairs where the partner has a closer neighbor or falls outside the star-forming/redshift cut; `|Δv| < 500 km/s`) versus **205,761** velocity-offset null galaxies. Median per-pair propagated velocity uncertainty is `σ_Δv = 100.0 km/s` (`p10–p90 = 54–185 km/s`, consistent with Le Brun et al. 2026's empirical `σ_{Δz/(1+z)} ≈ 3 × 10⁻⁴ ≈ 90 km/s` per galaxy), making `|Δv| < 500 km/s` a well-resolved probabilistic redshift-space boundary (`33.5:1` normalized pair-density clustering contrast vs. `3,000–6,000 km/s` at `12–50 kpc`).

1. **Four complementary observational diagnostics track projected separation `r_p = 12–280 kpc`:**
   - **Broadband SED `Δlog sSFR`:** Rises monotonically from `+0.0212 ± 0.0014 dex` at `175–280 kpc` to `+0.0603 ± 0.0038 dex` (median `+0.0496 dex`) at `12–25 kpc`. The velocity-offset null stays small in amplitude (`[−0.0094, −0.0010] dex`), though the working-likelihood exponential fit detects a slight residual trend (`Δ2lnL = 11.0`, `p = 0.0042`). Double-differential excess reaches **`+0.0649 ± 0.0083 dex` (`1.16×`, `+7.8σ`)** at `12–25 kpc` and **`+0.0561 ± 0.0041 dex` (`1.14×`, `+13.7σ`)** at `25–50 kpc`; self-referenced close−wide (`[12,25) − [175,280) kpc`) yields **`+0.0390 ± 0.0040 dex` (`+9.8σ`)** (working-likelihood `Δ2lnL = 212.7`, `r₀ = 37.1 kpc`).
   - **Single-grism RGS (`spe_line_qual_gf in {212, 252}`) observed NISP `Δlog L(Hα)`:** Filtering strictly to official Euclid DR1-Foundation single-grism RGS good/acceptable Gaussian fits (eliminating unreliable `281/282` missing-pixel fits and cross-grism duplicates; `N = 26,683` pair galaxies) shows a broadly similar separation-dependent boost to SED sSFR (differing by `0.0003–0.0086 dex` across bins, with small divergences at `100–280 kpc`), rising from `+0.0126 ± 0.0042 dex` at `175–280 kpc` to **`+0.0689 ± 0.0039 dex`** (**`+0.0761 ± 0.0094 dex` or `1.19×` vs. null, `+8.1σ`**; close−wide `+0.0563 ± 0.0056 dex`, `+10.1σ`) at `12–25 kpc`. Unweighted (`r₀ = 50.6 kpc`, `Δ2lnL = 155.5`) and Horvitz–Thompson inclusion-probability weighted (`r₀ = 50.8 kpc`, `Δ2lnL = 99.1`) fits agree identically, and independent Direct-Integration (`spe_line_lum_di`) fluxes confirm **`+0.0634 ± 0.0053 dex` (`+11.9σ`, `N = 5,917`)**. Because `spe_line_lum_gf` is not dust-corrected, we treat this strictly as an observed `Hα` luminosity enhancement complementary to broadband SED sSFR.
   - **Single-grism RGS `212/252` N2-index depression `Δlog([NII]/Hα)`:** Across `23,233` pair galaxies, `Δlog([NII]/Hα)` sits on a flat outer plateau (`−0.0151` to `−0.0155 dex` at `100–280 kpc`) before dropping sharply inside `100 kpc` to `−0.0537 ± 0.0069 dex` (`−4.8σ` vs. null) at `25–50 kpc` and **`−0.0662 ± 0.0074 dex`** (**`−0.0794 ± 0.0180 dex` vs. null, `−4.4σ`**; close−wide `−0.0510 ± 0.0108 dex`, `−4.7σ`) at `12–25 kpc` (working-likelihood `Δ2lnL = 34.7, r₀ = 51.6 kpc`; HT-weighted `r₀ = 40.6 kpc`; velocity-offset null completely flat at `Δ2lnL = 0.5, p = 0.80`). Under Pettini & Pagel (2004), this corresponds to a PP04-equivalent shift of `Δ[12 + log(O/H)] ≈ −0.038 to −0.045 dex` — consistent with interaction-driven metal-poor gas inflow (noting that Euclid reports total blended `[NII] 6549+6585` doublet flux whose constant `2/3` ratio cancels in `Δlog`, while ionization, N/O, and deblending systematics warrant higher-resolution follow-up). Crucially, `[NII]` luminosity itself stays flat (`+0.015 ± 0.011 dex`, `+1.4σ`), and the N2 depression survives **every line-quality and AGN audit**: strict `qual == 212` only (`−0.0531`, `−5.0σ`, `N = 5,239`), `Hα SNR ≥ 8 / [NII] ≥ 5` (`−0.0612`, `−4.6σ`, `N = 3,008`), `Hα SNR ≥ 10` (`−0.0643`, `−4.1σ`, `N = 1,989`), `Ha_broad` broad-line AGN exclusion (`−0.0510`, `−4.9σ`), doublet-corrected AGN-N2 exclusion (`−0.0442`, `−4.2σ`), `det_quality_flag = 0` (`−0.0723`, `−3.7σ`), and **both sides of the `z = 1.08` BGS+RGS / RGS-only grism transition** (`−0.0716`, `−3.5σ` at `z < 1.08` vs. `−0.0365`, `−3.3σ` at `z ≥ 1.08`; `−0.0737`, `−3.9σ` vs. null at `12–25 kpc`).
   - **`~0.18"` Euclid VIS optical asymmetry `ΔA`:** Rises sharply at small `r_p` (`Δ2lnL = 605.2`, `r₀ = 16.2 kpc`) to `+0.0602 ± 0.0026` at `12–25 kpc`. The identical-θ velocity-offset null captures the `+0.0208 ± 0.0044` projected aperture wing at `2"–3"`, isolating an excess physical asymmetry of **`+0.0394 ± 0.0051` (`+7.7σ`)** at `12–25 kpc`, **`+0.0234 ± 0.0025` (`+9.3σ`)** at `25–50 kpc`, and **`+0.0167 ± 0.0016` (`+10.6σ`)** at `50–100 kpc`, consistent with interaction-induced disturbance.
2. **Non-circular line-of-sight velocity profile (`r_p = 12–50 kpc`, `N = 47,617`):** Selecting each galaxy's *minimum-`|Δv|`* major neighbor across `0 ≤ |Δv| < 15,000 km/s` independently of `500 km/s` yields steadily elevated `Δlog sSFR` below `500 km/s` — `+0.0548 ± 0.0029` (`+18.9σ`, `0–100 km/s`, `med σ_Δv = 82 km/s`), `+0.0495 ± 0.0030` (`+16.5σ`, `100–250 km/s`), and `+0.0452 ± 0.0042` (`+10.7σ`, `250–500 km/s`) — followed by a smooth decline across `500–1,000 km/s` (`+0.0202 ± 0.0073`, `+2.8σ`, `med σ_Δv = 127 km/s`) consistent with `~100–130 km/s` pairwise redshift scatter convolved with pair kinematics, vanishing at `1,000–2,500 km/s` (`−0.0032 ± 0.0066`, `−0.5σ`) and `3,000–15,000 km/s` (`−0.0006 ± 0.0024`, `−0.2σ`).
3. **Collinearity-free fixed-`θ` and fixed-`z` scale decoupling:** Holding angular separation fixed in five narrow `θ` bins (`2–3"`, `3–4"`, `4–6"`, `6–10"`, `10–20"`), physical pairs exceed identical-`θ` nulls at `+7.8σ` to `+14.0σ` (`ΔsSFR = +0.0667` down to `+0.0262 dex`; `ΔA = +0.0410` down to `+0.0125`). In a fixed-`z` (`Δz = 0.05` fixed-effects, constant `D_A` per slice) connected-component cluster-robust regression on `log₁₀(r_p)`, physical pairs yield **`β = −0.0338 ± 0.0025` (`−13.3σ`)** versus an opposite-sign **`+0.0085 ± 0.0028` (`+3.0σ`)** in identical-`θ` nulls.
4. **`~8.5-Gyr` cosmological damping across median epochs (`z = 0.073 → 1.571`, matched `9.5 ≤ log M_* ≤ 11.0`, star-forming major pairs):**
   - **Total SED `Δlog sSFR` (`12–25` minus `175–280 kpc`):** Drops from **`+0.1346 ± 0.0248 dex` (`1.36×`, excess above unity `+36.3%`)** in SDSS Legacy/MPA-JHU (`z = 0.073`, `t_LB = 0.97 Gyr`) to **`+0.0301 ± 0.0076 dex` (`1.07×`, `+7.2%`)** at `z = 1.085` (`8.04 Gyr`) and **`+0.0423 ± 0.0058 dex` (`1.10×`, `+10.2%`)** at `z = 1.571` (`9.43 Gyr`) — a `3.2×–4.5×` reduction in log offset (`3.6×–5.0×` in excess above unity, `3.6σ`).
   - **Strict common-completeness floor (`17.5–50` minus `175–280 kpc`, 100% accessible above `θ ≥ 2.0"` at every redshift):** Declines strictly monotonically from **`+0.1084 ± 0.0141 dex` (`1.28×`, `+28.4%`)** at `z = 0.073` → **`+0.0823 ± 0.0168 dex` (`1.21×`, `+20.9%`)** at `z = 0.706` → **`+0.0321 ± 0.0043 dex` (`1.08×`, `+7.7%`)** at `z = 1.085` → **`+0.0186 ± 0.0035 dex` (`1.04×`, `+4.4%`)** at `z = 1.571` — a **`6.2σ` decline over `8.46 Gyr`** and **`3.7σ` purely internal to Euclid DR1-Foundation (`z = 0.71 → 1.57`)**.
   - **Suggestive `Δlog L(Hα)` comparison & environmental reversal:** Observed `L(Hα)` drops from `+0.2474 ± 0.0354 dex` (`1.77×`, SDSS 3" nuclear fiber) to `+0.0741 ± 0.0090 dex` (`1.19×`, `z = 1.085`) and `+0.0485 ± 0.0087 dex` (`1.12×`, `z = 1.571`; aperture mismatch caveated). Wide `175–280 kpc` pairs invert from local suppression (`−0.0200 ± 0.0044 dex`) to Cosmic-Noon enhancement (`+0.0199–0.0206 dex`).
5. **Official DR1-Foundation quality audits, sky fields, PA isotropy, and morphology (`r_p < 50 kpc`):**
   - **Clean SPE+MER+PHZ (`det_quality_flag = 0`, `spe_class = 'galaxy'`, zero error/PHZ flags on both members; `N = 8,621`):** `ΔsSFR = +0.0437 ± 0.0056` (`+7.8σ`), `ΔA = +0.0147 ± 0.0032` (`+4.6σ`), N2 close−wide `−0.0723 ± 0.0198` (`−3.7σ`).
   - **Le Brun et al. (2026) HQ SPE on both pair members (`spe_z_prob ≥ 0.999`, `spe_z_rel ≥ 0.5`, `spe_npix > 800`, `spe_n_dith_med ≥ 12`, `|Δz_ph|/(1+z) < 0.05`; `N = 908`):** `ΔsSFR = +0.0630 ± 0.0217` (`+2.9σ`, matching full-sample amplitude).
   - **Tight velocity precision (`σ_Δv < 100 km/s` & `|Δv| < 300 km/s`; `N = 14,060`):** `ΔsSFR = +0.0488` (`+9.4σ`), `ΔA = +0.0230` (`+6.7σ`), `Δlog L(Hα) = +0.0495` (`+6.3σ`), `ΔN2 = −0.0332` (`−2.2σ`).
   - **Empirical `(z, M_*)` SFMS ridge (`> ridge − 0.50 dex`):** `ΔsSFR = +0.0472` (`+15.2σ`), `ΔA = +0.0301` (`+13.1σ`).
   - **Deep Fields, PA quadrants, angular floor, & morphology:** Replicates in EDFN (`+6.8σ` / `+3.4σ`) and EDFS (`+15.3σ` / `+13.4σ`), with shallower EDFF (`N = 276`, median 3 dithers) consistent in sign/amplitude (`+0.089`, `+2.6σ`; `ΔA = +0.033`, `+1.9σ`); isotropic across 6×30° PA bins (`χ² = 9.34, p = 0.096`) and all 4 quadrants; robust to `θ ≥ 4.0"` (`>22` VIS PSF FWHMs: `+0.0549`, `+11.4σ`) and 3D `(z, M_*, n_ser)` matching (`+0.0624`, `+17.3σ`). Compact/high-`n` galaxies (`n_ser > 2.5`) exhibit approximately twice the logarithmic sSFR offset of disk-like systems (`n_ser < 1.5`): **`+0.1082 ± 0.0120 dex` (`1.28×`, `+9.0σ`)** vs. **`+0.0530 ± 0.0040 dex` (`1.13×`, `+13.3σ`)** (surviving 3D `n_ser`-matched controls at `+0.1096` vs. `+0.0560 dex`).
6. **Slitless-grism `EW(Hα)` crowding bias caution:** Raw RGS `Δlog EW(Hα)` in the velocity-offset null drops to `−0.0859 ± 0.0132 dex` at `12–25 kpc` (`Δ2lnL = 102.8`), with mild PA variation (`−0.025` to `−0.060 dex` across quadrants) due to slitless continuum overlap; first-order null subtraction recovers `+0.0988 ± 0.0146 dex` (`+6.8σ`) at `12–25 kpc`.

## Measured

### Cosmic-Noon (`0.85 ≤ z ≤ 1.85`) star-forming major-pair profiles across four complementary diagnostics

| r_p bin (kpc) | Median r_p (kpc) | N_gal (N_comp) / N_null | SED Δlog sSFR Phys (Null) | SED Phys−Null | ~0.18" VIS ΔA Phys (Null) | VIS ΔA Phys−Null | RGS Δlog L(Hα) Phys−Null | RGS Δlog([NII]/Hα) Phys−Null |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 12–25 | 20.5 | 7,464 (3,772) / 1,765 | +0.0603 (−0.0046) | +0.0649 ± 0.0083 (+7.8σ) | +0.0602 (+0.0208) | +0.0394 ± 0.0051 (+7.7σ) | +0.0761 ± 0.0094 (+8.1σ) | −0.0794 ± 0.0180 (−4.4σ) |
| 25–50 | 36.9 | 18,641 (9,477) / 8,973 | +0.0467 (−0.0094) | +0.0561 ± 0.0041 (+13.7σ) | +0.0295 (+0.0062) | +0.0234 ± 0.0025 (+9.3σ) | +0.0614 ± 0.0062 (+9.9σ) | −0.0592 ± 0.0124 (−4.8σ) |
| 50–100 | 72.6 | 27,174 (14,198) / 29,818 | +0.0315 (−0.0048) | +0.0363 ± 0.0025 (+14.6σ) | +0.0177 (+0.0010) | +0.0167 ± 0.0016 (+10.6σ) | +0.0366 ± 0.0053 (+6.8σ) | −0.0262 ± 0.0102 (−2.6σ) |
| 100–175 | 137.1 | 33,829 (18,129) / 64,778 | +0.0226 (−0.0026) | +0.0252 ± 0.0020 (+12.8σ) | +0.0136 (+0.0016) | +0.0119 ± 0.0012 (+9.9σ) | +0.0193 ± 0.0050 (+3.9σ) | −0.0141 ± 0.0094 (−1.5σ) |
| 175–280 | 228.0 | 47,461 (26,260) / 100,427 | +0.0212 (−0.0010) | +0.0222 ± 0.0016 (+13.7σ) | +0.0115 (+0.0020) | +0.0095 ± 0.0009 (+10.1σ) | +0.0134 ± 0.0043 (+3.1σ) | −0.0177 ± 0.0086 (−2.0σ) |

### ~8.5-Gyr cosmic evolution at matched stellar mass (`9.5 ≤ log M_* ≤ 11.0`, star-forming major pairs)

| Survey / Epoch | Median z (t_LB) | r_p floor (kpc) | N_25 / N_17.5–50 (gals) | Wide 175–280 kpc (dex vs. iso) | Total SED (12–25 − Wide) | Common-Floor SED (17.5–50 − Wide) | Obs. Δlog L(Hα) (12–25 − Wide)* |
|---|---:|---:|---:|---:|---:|---:|---:|
| SDSS Legacy/MPA-JHU (0.03–0.12) | 0.073 (0.97 Gyr) | 6.9 | 205 / 608 | −0.0200 ± 0.0044 | +0.1346 ± 0.0248 (1.36×, +36%) | +0.1084 ± 0.0141 (1.28×, +28%) | +0.2474 ± 0.0354 (1.77×) |
| Euclid DR1-F (0.30–0.85) | 0.706 (6.34 Gyr) | 14.3 | 343 / 1,020 | +0.0395 ± 0.0097 | +0.0553 ± 0.0243 (1.14×, +14%) | +0.0823 ± 0.0168 (1.21×, +21%) | — |
| Euclid DR1-F (0.85–1.35) | 1.085 (8.04 Gyr) | 16.3 | 3,023 / 10,560 | +0.0199 ± 0.0024 | +0.0301 ± 0.0076 (1.07×, +7%) | +0.0321 ± 0.0043 (1.08×, +8%) | +0.0741 ± 0.0090 (1.19×) |
| Euclid DR1-F (1.35–1.85) | 1.571 (9.43 Gyr) | 16.9 | 2,939 / 9,733 | +0.0206 ± 0.0021 | +0.0423 ± 0.0058 (1.10×, +10%) | +0.0186 ± 0.0035 (1.04×, +4%) | +0.0485 ± 0.0087 (1.12×) |

*Note: SDSS `Hα` uses 3" nuclear fibers (~4.1 kpc diameter) whereas Euclid NISP integrates full-galaxy light; `L(Hα)` evolution is shown as suggestive context while quantitative evolution rests on total SED `Δlog sSFR` and internal Euclid trends.*

### Working-likelihood exponential fits `y(r_p) = A₀ · exp(−r_p / r₀) + c₀`

- **Cosmic-Noon SED `Δlog sSFR` (phys, `N = 134,569`):** `A₀ = +0.070`, `r₀ = 37.1 kpc`, `c₀ = +0.021`, nominal Δ(2 ln L) = 212.7 (`p_nom = 6.6 × 10⁻⁴⁷`) vs. constant (`null`: Δ(2 ln L) = 11.0, `p_nom = 0.0042`, amplitude `≤ 0.009 dex`).
- **Cosmic-Noon RGS `212/252` `Δlog L(Hα)` (phys, `N = 26,683`):** `A₀ = +0.088`, `r₀ = 50.6 kpc`, `c₀ = +0.010`, Δ(2 ln L) = 155.5 (`p_nom = 1.7 × 10⁻³⁴`); Horvitz–Thompson inclusion-weighted fit `A₀ = +0.088`, `r₀ = 50.8 kpc`, Δ(2 ln L) = 99.1 (`p_nom = 3.0 × 10⁻²²`).
- **Cosmic-Noon RGS `212/252` `Δlog([NII]/Hα)` (phys, `N = 23,233`):** `A₀ = −0.080`, `r₀ = 51.6 kpc`, `c₀ = −0.012`, Δ(2 ln L) = 34.7 (`p_nom = 3.0 × 10⁻⁸`); HT-weighted `A₀ = −0.089`, `r₀ = 40.6 kpc`, Δ(2 ln L) = 21.0; velocity-offset null completely flat (`Δ(2 ln L) = 0.5`, `p_nom = 0.80`).
- **Cosmic-Noon `~0.18"` VIS `ΔA` (phys, `N = 134,517`):** `A₀ = +0.167`, `r₀ = 16.2 kpc`, `c₀ = +0.013`, Δ(2 ln L) = 605.2 (`p_nom = 3.8 × 10⁻¹³²`).
- **SDSS Legacy/MPA-JHU `Δlog sSFR` (phys, `N = 11,902`):** `A₀ = +0.185`, `r₀ = 55.6 kpc`, `c₀ = −0.024`, Δ(2 ln L) = 98.3 (`p_nom = 4.4 × 10⁻²²`).

### Selected flagship Cosmic-Noon equal-mass interacting pairs (full 11-pair catalog in `flagship_pairs.csv`)

| Field | Euclid DR1-F `object_id_1` / `object_id_2` | z₁ / z₂ | θ (") | r_p (kpc) | |Δv| ± σ_Δv (km/s) | log M_* (1 / 2) | VIS A₁ (ΔA₁) | Δlog sSFR₁ | log L(Hα) (ΔL) | Δlog([NII]/Hα)₁ |
|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|
| EDFN | `2715311483641234854` / `2715324184641229382` | 1.1897 / 1.1899 | 2.80 | 23.2 | 30 ± 43 | 10.13 / 10.18 | 0.864 (+0.541) | +0.32 | 43.02 (+0.74) | — |
| EDFN | `2686988461652803402` / `2686987025652794753` | 1.1114 / 1.1118 | 3.12 | 25.6 | 60 ± 58 | 10.45 / 10.70 | 0.554 (+0.250) | +0.48 | 42.45 (+0.38) | −0.18 |
| EDFS | `-632215376486167160` / `-632226533486166147` | 1.5165 / 1.5175 | 2.68 | 22.7 | 120 ± 81 | 10.00 / 9.76 | 1.226 (+0.883) | +0.45 | 42.21 (+0.29) | −0.14 |
| EDFS | `-576252298483253366` / `-576260863483254885` | 1.3388 / 1.3377 | 2.12 | 17.8 | 150 ± 139 | 10.12 / 9.87 | 1.141 (+0.813) | +0.57 | 42.60 (+0.73) | +0.16 |
| EDFF | `-519879006277389509` / `-519872406277388395` | 0.9331 / 0.9324 | 2.14 | 16.8 | 120 ± 94 | 10.18 / 10.50 | 0.867 (+0.549) | +0.27 | 42.47 (+0.44) | +0.45 |
| EDFF | `-529086077277866308` / `-529092325277867654` | 1.0453 / 1.0443 | 2.05 | 16.6 | 150 ± 96 | 10.03 / 10.13 | 0.545 (+0.155) | +0.27 | 42.52 (−0.16) | — |

## What makes this significant

- **Resolves high-z merger SFR efficiency at >30× prior pair statistics:** Expands Cosmic-Noon spectroscopic pair statistics from `N = 2,351` (`1,327` with `ΔV < 1,000 km/s`; Shah et al. 2022) to **78,099 unique pairs** with homogeneous space-based imaging and spectroscopy, demonstrating clean `~8.5-Gyr` damping of total-SED merger starburst efficiency even under a strict common completeness floor (`17.5–50 kpc`: `1.28× → 1.04×`, `6.2σ`, and `3.7σ` internal to Euclid DR1-Foundation).
- **Space-based Cosmic-Noon N2-index depression audited to DR1-Foundation standards:** Establishes a `−0.066` to `−0.079 dex` N2 depression (`r₀ ≈ 52 kpc`, PP04-equivalent `Δlog(O/H) ≈ −0.038` to `−0.045 dex`) strictly on single-grism RGS `212/252` measurements, surviving `qual == 212`, `Hα SNR ≥ 10`, `det_quality_flag = 0`, `Ha_broad` AGN exclusion, and both sides of the `z = 1.08` grism transition, while candidly flagging blended-line (`R ≳ 480`) and ionization caveats for JWST/NIRSpec and VLT/MOONS follow-up.
- **Concentration-dependent starburst dichotomy:** Compact/high-`n` galaxies (`n_ser > 2.5`) show roughly twice the logarithmic sSFR offset of disk-like systems (`n_ser < 1.5`; `+0.108` vs. `+0.053 dex`, `1.28×` vs. `1.13×`), surviving 3D `(z, M_*, n_ser)` matching and consistent with wet-compaction scenarios.
- **Actionable calibration warnings for Euclid DR1-Foundation science:** Documents both the need to filter `spe_line_qual_gf in {212, 252}` (to remove `281/282` unreliable rows and multi-grism duplicates) and the `−0.086 dex` close-pair slitless continuum-overlap bias in raw `EW(Hα)`.

## Reproducing this finding

1. **Instant offline verification** (verifies committed `results.json` and prints audited summaries):

```bash
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py
```

2. **Regenerate publication vector figures and compile the 7-page `paper.pdf`:**

```bash
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/make_figures.py
pdflatex -output-directory=findings/code/euclid-dr1-cosmic-noon-merger-physics \
  findings/code/euclid-dr1-cosmic-noon-merger-physics/paper.tex
```

3. **Full end-to-end public-archive recomputation** (downloads all 1,065,438 Euclid DR1-Foundation galaxies with official quality columns, 155,275 SDSS Legacy/MPA-JHU galaxies, and 526,014 direct NISP line measurements with `spe_line_qual_gf` and DI fluxes, then recomputes all tables, quality audits, and `results.json`):

```bash
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/fetch_catalogs.py --cache-dir /tmp/euclid_mergers
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py --cache-dir /tmp/euclid_mergers --export-line-targets
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/fetch_catalogs.py --cache-dir /tmp/euclid_mergers --fetch-lines
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py --cache-dir /tmp/euclid_mergers --recompute
```
