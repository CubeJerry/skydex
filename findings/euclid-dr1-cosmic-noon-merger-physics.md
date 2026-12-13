---
id: euclid-dr1-cosmic-noon-merger-physics
name: Euclid DR1-Foundation Cosmic-Noon Galaxy Merger Physics
batch_count: 78099
short_description: 78,099 Euclid DR1-Foundation Cosmic-Noon pairs show damped SF, excess VIS asymmetry & N2 depression
subtitle: 1,065,438 Euclid DR1-Foundation galaxies (EDFN, EDFS, EDFF) · 78,099 Cosmic-Noon major pairs · 526,014 NISP line rows · 155,275 SDSS Legacy/MPA-JHU comparison
claim: Across 1,065,438 photo-z vetted spectroscopic galaxies in all three Euclid DR1-Foundation Deep Fields (DR1_R1, released
  12 November 2026; 52.7 deg² designed / 76.8 deg² ≥1-pass Deep Survey area; verified 1:1 unique object_id after spe_rank = 0;
  yielding 78,099 unique Cosmic-Noon 0.85 ≤ z ≤ 1.85 star-forming major pairs, 134,569 pair galaxies in 63,968 connected components
  vs. 205,761 velocity-offset nulls, plus 526,014 NISP line rows across 142,886 unique galaxies and an overlap-audited 155,275-galaxy
  SDSS-I/II Legacy + MPA-JHU local comparison), spectroscopically selected close pairs at 12–25 kpc exhibit a statistically significant,
  separation-dependent enhancement in PHZ SED star formation (Δlog sSFR = +0.0649 ± 0.0085 dex or 1.16× vs. null, +7.7σ / two-way +7.6σ;
  K = 10 controls; +14.3σ across 163 matched 4D cells) and ~0.18" VIS optical asymmetry (ΔA = +0.0394 ± 0.0054 above identical-θ projected
  nulls, +7.4σ / two-way +7.3σ; descriptive r₀ = 16.2 kpc), while fractional close-pair star-formation enhancement declines monotonically
  purely internal to slitless Euclid DR1-Foundation under a common 17.5–50 kpc floor (9.5 ≤ log M_* ≤ 11.0), from 1.21× (+0.082 dex, z = 0.71)
  → 1.08× (+0.032 dex, z = 1.08) → 1.04× (+0.019 dex, z = 1.57; 3.8σ across 3.1 Gyr), confirmed under a unified empirical (z, M_*) SFMS
  selection (1.17× → 1.08× → 1.04×, 3.35σ) and extending provisionally across ~8.5 Gyr to the multi-plate-overlap-audited SDSS Legacy/MPA-JHU
  benchmark (1.25× / +0.098 dex in overlaps). Accompanying single-grism RGS (spe_line_qual_gf in {212, 252}; K = 3 nearest matched controls)
  observed Δlog L(Hα) (+0.0761 dex or 1.19× vs. null, +8.1σ; direct-integration +11.9σ) and N2-index depression (Δlog([NII]/Hα) = −0.0794
  ± 0.0183 dex vs. null, −4.3σ; close−wide −0.0510 dex, −4.7σ; PP04-equivalent ≈ −0.038 to −0.045 dex, surviving qual == 212 at −5.0σ,
  spe_z_rel > 0.05 at −4.9σ, joint complex SNR ≥ 8 at −4.6σ, marginal individual F([NII])/σ_F ≥ 2 at −5.3σ and ≥ 3 at −3.9σ, Ha_broad AGN
  exclusion at −4.8σ, θ ≥ 4" at −4.0σ, and both sides of z = 1.08) provide promising, instrumentally uncalibrated indications of ionized-gas
  and abundance changes pending synthetic slitless injection-recovery of wavelength-aligned overlap (with detectable N2 sky-PA heterogeneity,
  Cochran Q = 9.15, p = 0.027).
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
  value: Δlog sSFR = +0.0649 dex (1.16×, +7.7σ)
  dim: 12–25 kpc vs. null · K=10 · 2,000-boot & two-way +7.6σ · r₀ = 37.1 kpc
- label: ~0.18" VIS asymmetry
  value: ΔA = +0.0394 ± 0.0054 (+7.4σ)
  dim: K=10 · phys +0.0602 vs. null +0.0208 · two-way +7.3σ · r₀ = 16.2 kpc
- label: RGS observed L(Hα)
  value: Δlog L(Hα) = +0.0761 dex (1.19×, +8.1σ)
  dim: RGS 212/252 · K=3 controls · DI +11.9σ · overlap-uncalibrated
- label: RGS N2 depression
  value: Δlog([NII]/Hα) = −0.0794 dex (−4.3σ)
  dim: K=3 · qual==212 −5.0σ · marginal F/σ≥3 −3.9σ · PA Q=9.15 (p=0.027)
- label: internal Euclid evo
  value: 1.21× (z=0.71) → 1.04× (z=1.57) [17.5–50 kpc]
  dim: 3.8σ decline · unified SFMS 1.17×→1.04× (3.35σ) · SDSS 1.25× provisional
- label: audits & controls
  value: Gap-free |Δv| + 4D ATT + spe_z_rel>0.05
  dim: 51,760 edges (27,043 pairs) · 163 4D cells +14.3σ (80.4%>0) · 95.2% z_rel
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
      text: RGS 212/252 N2 depression (−4.3σ)
      align: left
      color: '#7c3aed'
    - x: 135.0
      y: 0.008
      text: Small-amplitude velocity-offset null
      align: center
      color: '#64748b'
    series:
    - label: PHZ SED Δlog sSFR desc. fit (r₀=37.1 kpc)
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
    - label: RGS 212/252 Δlog([NII]/Hα) desc. fit (r₀=51.6 kpc)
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
    - label: Euclid DR1-F PHZ SED Δlog sSFR (N=134,569)
      color: '#0ea5e9'
      style: points
      points:
      - [20.47, 0.0603, 0.0038]
      - [36.90, 0.0467, 0.0023]
      - [72.61, 0.0315, 0.0019]
      - [137.12, 0.0226, 0.0017]
      - [227.99, 0.0212, 0.0014]
    - label: NISP RGS Δlog L(Hα) (N=26,683)
      color: '#0d9488'
      style: points
      points:
      - [20.47, 0.0689, 0.0040]
      - [36.90, 0.0530, 0.0037]
      - [72.61, 0.0312, 0.0047]
      - [137.12, 0.0156, 0.0045]
      - [227.99, 0.0126, 0.0039]
    - label: NISP RGS Δlog([NII]/Hα) (N=23,233)
      color: '#7c3aed'
      style: points
      points:
      - [20.47, -0.0662, 0.0072]
      - [36.90, -0.0537, 0.0067]
      - [72.61, -0.0277, 0.0085]
      - [137.12, -0.0155, 0.0088]
      - [227.99, -0.0151, 0.0081]
    - label: ~0.18" VIS ΔA phys−null (N=134,517)
      color: '#ef4444'
      style: points
      points:
      - [20.47, 0.0394, 0.0054]
      - [36.90, 0.0234, 0.0025]
      - [72.61, 0.0167, 0.0015]
      - [137.12, 0.0119, 0.0012]
      - [227.99, 0.0095, 0.0010]
    - label: Velocity-offset null PHZ SED (N=205,761)
      color: '#94a3b8'
      style: points
      points:
      - [20.47, -0.0046, 0.0076]
      - [36.90, -0.0094, 0.0033]
      - [72.61, -0.0048, 0.0016]
      - [137.12, -0.0026, 0.0011]
      - [227.99, -0.0010, 0.0009]
reproduce:
  command: python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py
  files:
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/paper.pdf
    label: Compiled 8-page research paper (two-column PDF with vector figures)
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/paper.tex
    label: Standalone 8-page two-column LaTeX manuscript (builds paper.pdf via pdflatex)
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/fetch_catalogs.py
    label: Reproducible ESA Euclid DR1-Foundation TAP + SDSS Legacy/MPA-JHU (with plate/tile) + NISP quality-flag fetcher
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py
    label: Single-source-of-truth analysis script (2,000-iter bootstraps, two-way twin-reuse SEs, all-edge |Δv|, 4D cells, SDSS overlap & NISP audits)
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/make_figures.py
    label: Publication vector figure generator (fig_profiles.pdf, fig_controls.pdf)
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/results.json
    label: Complete machine-readable audited statistics, quality audits, and evolution tables
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/flagship_pairs.csv
    label: Flagship Cosmic-Noon equal-mass interacting pairs across EDFN, EDFS, and EDFF
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/fig_profiles.pdf
    label: Vector 4-panel figure (radial profiles, VIS asymmetry, all-edge |Δv|, internal Euclid + SDSS overlap evolution)
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/fig_controls.pdf
    label: Vector 19-row forest plot across Deep Fields, PA quadrants, 4D cells, Euclid quality audits, and morphology splits
  - path: findings/code/euclid-dr1-cosmic-noon-merger-physics/README.md
    label: Reproduction guide and archive provenance
---

## Overview

In the local universe (z ≲ 0.1), spectroscopic close galaxy pairs in the Sloan Digital Sky Survey (SDSS) display ~1.4–2× enhancements in star-formation rate (SFR) at projected physical separations r_p ≲ 30 kpc alongside nuclear gas-phase metallicity depressions of Δlog(O/H) ≈ −0.05 dex (Ellison et al. 2008; Scudder et al. 2012; Patton et al. 2013). Idealized high-resolution simulations of gas-rich, turbulent disks (Fensch et al. 2017) and cosmological hydrodynamic simulations (Patton et al. 2020) motivate a weaker fractional SFR boost at Cosmic Noon (z ~ 1–2) even while gravitational torques continue to disturb morphologies and drive lower-metallicity gas inward (Torrey et al. 2012; Bustamante et al. 2020). Until now, the largest spectroscopic pair study spanning 0.5 < z < 3.0 (Shah et al. 2022) compiled 2,351 massive major pairs (1,327 with ΔV < 1,000 km/s) across COSMOS and CANDELS, lacking homogeneous space-based emission-line spectroscopy to probe ionized Hα, [NII]/Hα, and ~0.18" optical morphology simultaneously.

Using **Euclid Data Release 1 Foundation** (`data_set_release = DR1_R1`, released 12 November 2026; Aussel et al. 2026; Le Brun et al. 2026; complete DR1 follows in June 2027), we analyze **1,065,438** untruncated, photo-z vetted spectroscopic galaxies across all three Euclid Deep Fields (EDFN, EDFS, EDFF; 52.7 deg² designed Deep Survey area and 76.8 deg² covered by ≥1 pass in DR1-Foundation; Tereno et al. 2026), **526,014** direct NISP emission-line measurements (142,886 unique galaxies out of 152,657 targeted), and a plate-overlap-audited **155,275-galaxy** SDSS-I/II Legacy + MPA-JHU local comparison (0.03 ≤ z ≤ 0.12). This yields **78,099 unique Cosmic-Noon (0.85 ≤ z ≤ 1.85) star-forming-selected major galaxy pairs** (134,569 pair galaxies in 63,968 Union-Find connected components; secondary-to-primary mass ratio 0.25 ≤ q ≤ 1, angular floor θ ≥ 2.0" > 11.1 effective 0.18" VIS PSF FWHMs, |Δv| < 500 km/s) contrasted against **205,761 identical-θ velocity-offset projected nulls** (3,000 ≤ |Δv| < 15,000 km/s) and matched isolated controls (K = 10 for PHZ SED sSFR and VIS asymmetry; K = 3 nearest matched twins for NISP emission lines).

A compiled 8-page research paper (`paper.pdf`) and standalone LaTeX source (`paper.tex`) are included alongside all reproduction scripts and machine-readable tables.

---

## 1. Archive Provenance, Source-ID Uniqueness, Redshift Calibration, and Two-Way Inference

1. **Euclid DR1-Foundation Deep Survey (N = 1,065,438) & 1:1 `object_id` Audit:** Retrieved via adaptive RA/Dec tiling from ESA Euclid TAP (`eas.esac.esa.int`), joining `spectro_z_spe_galaxy_candidates_deep`, `spectro_z_spe_classification_deep`, `spectro_z_spe_quality_deep`, `mer_catalogue_deep_survey`, `mer_morphology_deep_survey`, `phz_photo_z_deep_survey`, and `phz_physical_parameters_deep_survey` with exact server-side `COUNT(*)` verification: **EDFN 357,995** (20.0 deg² designed / 30.6 deg² ≥1-pass; median 20 dithers), **EDFS 672,449** (22.7 / 33.0 deg²; median 26 dithers), and **EDFF 34,994** (10.0 / 13.2 deg²; median 3 dithers). While `spectro_z` tables can contain multiple ranked solutions per `object_id` (895,609 raw rows for 181,672 unique `object_id`s in a 2° × 2° EDFN TAP audit patch), restricting to `spe_rank = 0` yields **exact 1:1 uniqueness** (181,672 / 181,672 in the test patch; zero duplicate `object_id`s across all 357,995 EDFN, 672,449 EDFS, and 34,994 EDFF records). Base selection uses `spe_rank = 0`, `spe_z_prob > 0.99`, `|z_ph − z_spe| / (1 + z_spe) < 0.15`, `extended_prob > 0.9`, and 9.0 ≤ log(M_* / M_sun) ≤ 11.8. Because the IRSA tutorial's ~98% spectroscopic correctness uses `spe_z_rel > 0.05` and the PHZ 95% interval rather than a fixed 0.15 offset, we explicitly audit `spe_z_rel > 0.05` on both pair members (**95.2% retained**, preserving all four diagnostics) alongside `|Δz_ph|/(1+z) < 0.05` and an author-defined stringent SPE subset (Section 5).
2. **Direct NISP Emission-Line Funnel, K = 3 Controls, & Shared-SNR Audit (526,014 rows → 142,886 unique galaxies):** From `dr1.spectro_line_features_spe_line_features_deep` (`spe_rank = 0`, `spe_line_snr_gf >= 3`, `spe_line_flux_gf > 0`), we fetched Gaussian-fit (GF) and direct-integration (DI) fluxes, flux errors, equivalent widths, observed (non-dust-corrected) luminosities, and official 3-digit quality flags (`spe_line_qual_gf`; Le Brun et al. 2026 Appendix D) for 152,657 targeted galaxies (100% of 12–25 kpc Cosmic-Noon major pairs/nulls plus uniform seeded draws across 25–280 kpc and their **K = 3 nearest matched isolated twins**, plus all 4,514 `Ha_broad` broad-line AGN). Thus PHZ SED sSFR and VIS asymmetry use **K = 10** matched isolated controls, whereas all NISP RGS emission-line offsets use the **K = 3** nearest matched isolated controls (explicitly placebo-validated below). Of these 152,657 targets, 142,886 have line-table entries (526,014 total transition/grism rows). Filtering strictly to **homogeneous single-grism RGS good/acceptable fits (`spe_line_qual_gf` in {212, 252} and `spe_line_flag = 0`)** — removing unreliable (`281/282`) and multi-grism duplicate rows — yields **26,683** unique Hα and **23,233** unique [NII]/Hα physical pair-galaxy measurements. Crucially, our audit confirms that **100.0% of all 112,081 matched RGS Hα + [NII] galaxies share an identical `spe_line_snr_gf`** (the joint blended-complex SNR; Le Brun et al. 2026), whereas marginal individual flux significances `F/σ_F = spe_line_flux_gf / spe_line_flux_err_gf` are distinct (49.8% have `F([NII])/σ_F ≥ 2` and 30.0% have `≥ 3`).
3. **SDSS-I/II Legacy + MPA-JHU Local Comparison (N = 155,275):** Retrieved via the SDSS DR18 SkyServer (Almeida et al. 2023) joining `SpecObj` (including `plate` and `tile` for our 55" fibre-collision audit), `galSpecExtra`, and `galSpecLine` (NGC: RA 140°–230°, Dec 5°–45°, 0.03 ≤ z ≤ 0.12, 1:1 unique `specObjID`). 155,274/155,275 spectra belong to the SDSS-I/II Legacy Survey paired with MPA-JHU DR7/DR8 total aperture-corrected sSFRs (combining 3"-fibre emission with photometric aperture corrections; Kauffmann et al. 2003; Brinchmann et al. 2004; Tremonti et al. 2004) and 3"-fibre Hα fluxes. Because Euclid PHZ uses broadband SED fitting while SDSS uses MPA-JHU aperture-corrected sSFR — and because SDSS has 55" fibre collisions — our primary evolutionary conclusions rest internally on slitless Euclid DR1-Foundation, with the overlap-audited SDSS benchmark framed as a provisional ~8.5-Gyr local extension.
4. **Empirical Redshift Precision, DESI Calibration, & Probabilistic Pair Boundary:** External Euclid DR1 Deep Field validation against DESI reports empirical scatter `σ_{Δz/(1+z)} ≈ 3.2 × 10⁻⁴` (~96 km/s per galaxy, or **σ_{Δv,emp} ≈ 136 km/s** pairwise; Le Brun et al. 2026). Our catalog's formal propagated per-galaxy `c * z_err / (1 + z)` has median 54.9 km/s (EDFN), 76.7 km/s (EDFS), and 74.3 km/s (EDFF), giving a formal median pairwise uncertainty **σ_{Δv,formal} = 100.0 km/s** (10th–90th percentile 54.0–184.8 km/s), implying an average calibration factor **f_cal = σ_{Δv,emp} / σ_{Δv,formal} ≈ 1.36**. Thus the `|Δv| < 500 km/s` boundary corresponds to **5.0σ formal (3.7σ DESI-calibrated) at the median** and **2.7σ formal (2.0σ DESI-calibrated) at the 90th percentile**, naturally broadening sub-100 km/s bins and contributing to the 500–1,000 km/s wing below. Requiring both pair members to be star-forming at 12–50 kpc, normalized pair density per km/s in `|Δv| < 500 km/s` (13,502 unique SF–SF major pairs) exceeds 3,000–6,000 km/s (2,421 pairs) by **33.5:1** and 3,000–15,000 km/s (8,030 pairs) by **40.4:1**.
5. **Conditional Exchangeability, 2,000-Iteration Component Bootstraps, and Two-Way Control-Reuse Covariance Correction:** Matched pseudo-pair placebos (5,000 isolated galaxies matched to other isolated twins excluding self) verify zero control bias: the sample-weighted **pooled Euclid Cosmic-Noon PHZ SED placebo (K = 10) is −0.0005 ± 0.0033 dex** (individual fields: −0.0005 ± 0.0045 EDFN, −0.0003 ± 0.0044 EDFS, −0.0058 ± 0.0046 EDFF; SDSS +0.0017 ± 0.0040), and the **K = 3 NISP RGS placebos are +0.0016 ± 0.0041 dex (N = 5,000)** for L(Hα) and **−0.0021 ± 0.0083 dex (N = 4,383)** for N2. Because 24.7% of Cosmic-Noon pair galaxies have ≥2 candidate neighbors (forming multi-galaxy groups up to size 9 across 63,968 Union-Find connected components), all primary uncertainties use **2,000-iteration connected-component bootstraps**. To additionally capture cross-component covariance from reused isolated control twins (median reuse 2× in EDFN, 4× in EDFS, 1× in EDFF), we apply a **two-way control-reuse covariance correction** across all K = 10 twins (`SE_2way² = SE_comp² + (σ_c² / (N² K²)) * Σ_m (u_m² − Σ_g u_{m,g}²)`, assuming independent, homoscedastic control residuals): twin reuse inflates SEs by only **0.8%–6.1%** (1.008× at 12–25 kpc to 1.061× at 175–280 kpc), leaving every detection virtually unchanged.

---

## 2. Four Complementary Diagnostics at Cosmic Noon (0.85 ≤ z ≤ 1.85)

| r_p bin (kpc) | Median r_p | N_gal (N_comp) / N_null | PHZ SED Δlog sSFR Phys (Null) | PHZ SED Phys−Null (z / z_2way) | ~0.18" VIS ΔA Phys (Null) | VIS ΔA Phys−Null (z / z_2way) | NISP RGS Δlog L(Hα) Phys−Null (z) | NISP RGS Δlog([NII]/Hα) Phys−Null (z) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **12–25** | 20.5 | 7,464 (3,772) / 1,765 | +0.0603 (−0.0046) | **+0.0649 ± 0.0085 (+7.7σ / +7.6σ)** | +0.0602 (+0.0208) | **+0.0394 ± 0.0054 (+7.4σ / +7.3σ)** | **+0.0761 ± 0.0094 (+8.1σ)** | **−0.0794 ± 0.0183 (−4.3σ)** |
| **25–50** | 36.9 | 18,641 (9,477) / 8,973 | +0.0467 (−0.0094) | **+0.0561 ± 0.0040 (+14.1σ / +13.9σ)** | +0.0296 (+0.0062) | **+0.0234 ± 0.0025 (+9.4σ / +9.2σ)** | **+0.0614 ± 0.0063 (+9.8σ)** | **−0.0592 ± 0.0129 (−4.6σ)** |
| **50–100** | 72.6 | 27,174 (14,198) / 29,818 | +0.0315 (−0.0048) | **+0.0363 ± 0.0025 (+14.7σ / +14.2σ)** | +0.0177 (+0.0010) | **+0.0167 ± 0.0015 (+11.0σ / +10.6σ)** | **+0.0366 ± 0.0052 (+7.0σ)** | **−0.0262 ± 0.0099 (−2.6σ)** |
| **100–175** | 137.1 | 33,829 (18,129) / 64,778 | +0.0226 (−0.0026) | **+0.0252 ± 0.0020 (+12.6σ / +11.9σ)** | +0.0136 (+0.0016) | **+0.0119 ± 0.0012 (+10.0σ / +9.5σ)** | **+0.0193 ± 0.0048 (+4.0σ)** | −0.0141 ± 0.0093 (−1.5σ) |
| **175–280** | 228.0 | 47,461 (26,260) / 100,427 | +0.0212 (−0.0010) | **+0.0222 ± 0.0016 (+13.8σ / +12.8σ)** | +0.0115 (+0.0020) | **+0.0095 ± 0.0010 (+9.6σ / +8.9σ)** | **+0.0134 ± 0.0042 (+3.2σ)** | −0.0177 ± 0.0084 (−2.1σ) |

*Note: PHZ SED Δlog sSFR and VIS ΔA use K = 10 matched isolated controls; single-grism RGS (`spe_line_qual_gf` in {212, 252}) Δlog L(Hα) and Δlog([NII]/Hα) use the K = 3 nearest matched isolated controls (physical pair counts per bin: N = 6,037, 6,703, 4,421, 4,358, 5,164 for Δlog L(Hα) and N = 5,252, 5,817, 3,912, 3,794, 4,458 for Δlog([NII]/Hα)). Because r₀ is unidentified under H₀: A₀ = 0 (Davies 1987) and observations are clustered, descriptive exponential profile fits (r₀ = 37.1 kpc for PHZ SED, 50.6 kpc / HT-weighted 50.8 kpc for RGS L(Hα), 51.6 kpc / HT-weighted 40.6 kpc for RGS N2, and 16.2 kpc for VIS ΔA) are reported without nominal Wilks χ² p-values; all formal hypothesis testing uses our 2,000-iteration cluster bootstraps and two-way control-reuse SEs.*

Key takeaways across the four diagnostics:
- **PHZ SED Δlog sSFR & ~0.18" VIS Optical Asymmetry (Primary Diagnostics, K = 10):** PHZ SED sSFR rises monotonically to 1.16× (+0.0649 ± 0.0085 dex, +7.7σ / two-way +7.6σ vs. null) at 12–25 kpc, while subtracting the identical-θ velocity-offset null's +0.0208 projected aperture wing isolates a physical optical asymmetry excess of **+0.0394 ± 0.0054 (+7.4σ / two-way +7.3σ)** at 12–25 kpc, consistent with interaction-induced morphological disturbance.
- **Observed NISP RGS Δlog L(Hα) (K = 3 Controls, Uncalibrated for Wavelength-Aligned Overlap):** Shows a broadly similar separation-dependent boost (differing from PHZ SED by 0.0003–0.0086 dex across bins, with appreciable divergence at wide r_p), reaching 1.19× (+0.0761 dex, +8.1σ; close−wide +0.0563, +10.1σ). As an alternative extraction-method check (noting Le Brun et al. 2026's ~15% DI continuum-oversubtraction offset relative to GF), direct-integration fluxes yield **+0.0634 ± 0.0053 dex (+11.9σ, N = 5,917)** close−wide (+0.0742 ± 0.0091, +8.2σ vs. null). Neither dust-corrected nor calibrated against wavelength-aligned slitless overlap via injection-recovery, it remains a promising complementary signature.
- **NISP RGS N2-Index Depression (K = 3 Controls, Provisional):** Flat across 100–280 kpc (−0.0151 to −0.0155 dex), then declining sharply inside 100 kpc to −0.0537 dex (−4.6σ vs. null) at 25–50 kpc and −0.0662 dex (−0.0794 ± 0.0183 dex vs. null, −4.3σ; close−wide −0.0510 ± 0.0109 dex, −4.7σ) at 12–25 kpc, while [NII] luminosity alone remains flat (+0.015 ± 0.011 dex, +1.4σ). Under Pettini & Pagel (2004), this corresponds to a PP04-equivalent shift of ≈ −0.038 to −0.045 dex — a promising, instrumentally uncalibrated indication of gas-phase abundance changes pending synthetic slitless injection-recovery (Section 5).
- **Slitless EW(Hα) Continuum-Overlap Diagnostic:** Raw RGS Δlog EW(Hα) in the velocity-offset null drops to −0.0859 ± 0.0132 dex at 12–25 kpc (with PA-quadrant variation −0.025 to −0.060 dex at r_p < 50 kpc), directly quantifying slitless continuum overlap; first-order null subtraction recovers +0.0988 ± 0.0146 dex (+6.8σ).

---

## 3. Gap-Free All-Candidate-Edge Velocity Profile & 4D Matched-Cell Tests

- **Gap-Free All-Candidate-Edge Velocity Profile (r_p = 12–50 kpc, ZERO minimum-|Δv| bias):** Retaining *every* directed major-mass-ratio candidate edge from a star-forming Cosmic-Noon galaxy inside 12–50 kpc (θ ≥ 2.0") across a complete gap-free tiling of 0 ≤ |Δv| < 15,000 km/s yields **51,760 directed edges (27,043 undirected pairs)** (pairs with one SF member contribute 1 directed edge while SF–SF pairs contribute 2, reconciling cleanly with the symmetric SF–SF clustering counts in Section 1). Subtracting the 3,000–15,000 km/s chance baseline (Δlog sSFR = +0.0005, ΔA = +0.0160):

| |Δv| bin (km/s) | N_directed | N_undirected | N_comp | Formal med σ_Δv (km/s) | Δlog sSFR minus chance (dex) | VIS ΔA minus chance |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **0–100** | 10,465 | 5,321 | 5,195 | 82.2 | **+0.0542 ± 0.0039 (+14.0σ)** | **+0.0202 (+7.8σ)** |
| **100–250** | 10,474 | 5,347 | 5,150 | 87.5 | **+0.0496 ± 0.0039 (+12.8σ)** | **+0.0205 (+7.9σ)** |
| **250–500** | 6,686 | 3,455 | 3,310 | 99.7 | **+0.0471 ± 0.0048 (+9.9σ)** | **+0.0321 (+10.6σ)** |
| **500–1,000** | 2,920 | 1,546 | 1,468 | 124.4 | **+0.0254 ± 0.0071 (+3.6σ)** | **+0.0280 (+6.4σ)** |
| **1,000–2,500** | 2,895 | 1,544 | 1,474 | 125.6 | −0.0053 ± 0.0069 (−0.8σ) | +0.0119 (+2.8σ) |
| **2,500–3,000** | 1,001 | 541 | 521 | 117.7 | +0.0119 ± 0.0113 (+1.1σ) | +0.0155 (+2.3σ) |
| **3,000–15,000** *(baseline)* | 17,319 | 9,289 | 8,568 | 115.4 | 0.0000 ± 0.0035 (ref) | 0.0000 (ref) |
| **Total (gap-free 0–15,000)** | **51,760** | **27,043** | — | — | — | — |

  The 500–1,000 km/s wing (+3.6σ sSFR, +6.4σ ΔA) is consistent with massive-group encounters and DESI-calibrated ~136 km/s pairwise redshift scatter spilling across 500 km/s; restricting to formal σ_Δv < 100 km/s preserves the same monotonic decline to the chance floor.
- **Matched 4D (θ, z, log M_*, q) Cell-by-Cell Paired Test:** Because log r_p = log θ + log D_A(z), narrow-z slopes cannot separate physical and angular scale independently while fixed-θ bins mix redshifts. Partitioning physical pairs and projected nulls into fine 4D cells (Δθ = 1", Δz = 0.20, Δlog M_* = 0.50, q ≶ 0.50; ≥3 phys and ≥3 null per cell) across θ ∈ [2", 6") yields **163 matched cells** (25,605 physical vs. 10,434 null). Adopting the **physical-count-weighted ATT** as primary estimand yields **Δlog sSFR = +0.0585 ± 0.0041 dex (+14.3σ)** (cell-level median **+0.0573 dex**, IQR **[+0.0221, +0.0976]**, **80.4% positive**; precision-weighted IVW sensitivity **+0.0523 ± 0.0033, +15.8σ**) and **ΔA = +0.0282 ± 0.0026 (+10.8σ)** (median **+0.0254**, IQR **[+0.0040, +0.0415]**, **77.3% positive**; IVW sensitivity **+0.0280 ± 0.0024, +11.7σ**), declining to +0.0265 (+12.3σ, 78.3% positive) and +0.0125 (+9.8σ, 70.1% positive) across 235 matched cells in θ ∈ [10", 20"). Fixed-θ bins and fixed-z (Δz = 0.05 FE) slopes (β_phys = −0.0338, −13.3σ vs. β_null = +0.0085, +3.0σ) confirm the excess at matched geometry.

---

## 4. Primary Internal Euclid Cosmic Evolution & SDSS 55" Fibre-Collision Audit

Matched stellar mass (9.5 ≤ log M_* ≤ 11.0, star-forming major pairs), separating homogeneous slitless Euclid evolution (zero fibre collisions, PHZ SED — under both primary SF cuts and a **unified empirical (z, M_*) SFMS ridge**) from the provisional overlap-audited SDSS Legacy/MPA-JHU local comparison:

| Survey / Epoch (sSFR / SFMS Method) | z_med | Lookback (Gyr) | r_p floor (kpc) | N_25 / N_{17.5–50} (pair gals) | Wide 175–280 kpc (dex vs. iso) | Close−Wide (12–25 − W) | Common-Floor (17.5–50 − W) | Obs. Δlog L(Hα) (12–25 − W)* |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Euclid DR1-F (0.30–0.85, PHZ SED)** | 0.706 | 6.34 | 14.3 | 343 / 1,020 | +0.0395 ± 0.0097 | +0.0553 ± 0.0235 (1.14×, +14%) | **+0.0823 ± 0.0164 (1.21×, +21%)** | — |
| **Euclid DR1-F (0.85–1.35, PHZ SED)** | 1.085 | 8.04 | 16.3 | 3,023 / 10,560 | +0.0199 ± 0.0023 | +0.0301 ± 0.0076 (1.07×, +7%) | **+0.0321 ± 0.0043 (1.08×, +8%)** | +0.0741 ± 0.0093 (1.19×) |
| **Euclid DR1-F (1.35–1.85, PHZ SED)** | 1.571 | 9.43 | 16.9 | 2,939 / 9,733 | +0.0206 ± 0.0021 | +0.0423 ± 0.0056 (1.10×, +10%) | **+0.0186 ± 0.0036 (1.04×, +4%)** | +0.0485 ± 0.0085 (1.12×) |
| **Euclid DR1-F Unified SFMS (0.30–0.85)** | 0.713 | 6.38 | 14.3 | 323 / 972 | +0.0074 ± 0.0092 | +0.0465 ± 0.0235 (1.11×, +11%) | **+0.0698 ± 0.0150 (1.17×, +17%)** | — |
| **Euclid DR1-F Unified SFMS (0.85–1.35)** | 1.086 | 8.04 | 16.3 | 2,872 / 10,057 | +0.0080 ± 0.0021 | +0.0319 ± 0.0062 (1.08×, +8%) | **+0.0335 ± 0.0036 (1.08×, +8%)** | — |
| **Euclid DR1-F Unified SFMS (1.35–1.85)** | 1.574 | 9.44 | 16.9 | 2,856 / 9,403 | +0.0135 ± 0.0017 | +0.0378 ± 0.0049 (1.09×, +9%) | **+0.0184 ± 0.0030 (1.04×, +4%)** | — |
| *SDSS Full NGC (0.03–0.12, MPA-JHU)* | 0.073 | 0.97 | 6.9 | 205 / 608 | −0.0200 ± 0.0044 | +0.1346 ± 0.0253 (1.36×, +36%) | +0.1084 ± 0.0144 (1.28×, +28%) | +0.2474 ± 0.0352 (1.77×) |
| *SDSS Strict Overlap (n_plates ≥ 2)* | 0.073 | 0.97 | 6.9 | 173 / 506 | −0.0162 ± 0.0058 | **+0.1135 ± 0.0279 (1.30×, +30%)** | **+0.0979 ± 0.0168 (1.25×, +25%)** | +0.2150 ± 0.0395 (1.64×) |

*\*SDSS Hα uses 3" nuclear fibres (~4.1 kpc at z = 0.073) while Euclid NISP integrates full-galaxy light; cross-survey L(Hα) comparison is suggestive rather than aperture-matched.*

- **Primary Internal Euclid Evolution (3.8σ hard cuts; 3.35σ unified empirical SFMS):** Under the common-completeness 17.5–50 kpc bin (100% accessible above θ ≥ 2.0" at every redshift since max[2" × D_A(z)] = 17.0 kpc), slitless Euclid DR1-Foundation PHZ SED enhancement declines monotonically from **1.21× (+0.0823 dex)** at z = 0.71 through **1.08× (+0.0321 dex)** at z = 1.08 to **1.04× (+0.0186 dex)** at z = 1.57 (**3.8σ purely internal decline**; accompanied by a 2.0σ internal RGS L(Hα) decline and persistent VIS ΔA_25 = +0.055, +0.054, +0.036). Crucially, applying a **single unified empirical (z, M_*) SFMS ridge cut (`Δlog sSFR_MS > −0.50`)** across all three Euclid epochs preserves the exact same monotonic internal decline: **1.17× (+0.0698) → 1.08× (+0.0335) → 1.04× (+0.0184 dex)** (**3.35σ overall**, and **3.2σ** purely inside Cosmic Noon from z = 1.09 to 1.57).
- **SDSS 55" Fibre-Collision Distinct-Plate & Overlap Audit:** In SDSS Legacy, 100.0% of 12–25 kpc pairs and 90.5% of 17.5–50 kpc pairs have θ < 55" (vs. 0.0% of wide pairs). Pair-level `plate` checks verify that **100.0% of recovered θ < 55" pairs** (**145/145** unique pairs in 12–25 kpc and **404/445 = 90.8%** in 17.5–50 kpc) were observed on **distinct spectroscopic plates (`plate_1 != plate_2`)**. Mapping all 772 NGC plates (1.49° radius), 60.2% (93,417/155,275) of NGC galaxies lie in geometric multi-plate overlaps (`n_plates ≥ 2`), rising to 84.9% (12–25 kpc) and 83.2% (17.5–50 kpc) vs. 60.9% for wide pairs, while wide 175–280 kpc pairs show zero overlap-vs-non-overlap population bias (Δ = −0.0041 ± 0.0094, −0.4σ). Re-extracting close pairs, wide pairs, and isolated controls strictly inside multi-plate overlaps (`n_plates ≥ 2`) preserves **+0.1135 ± 0.0279 dex (1.30×, +4.1σ, N = 173)** at 12–25 kpc and **+0.0979 ± 0.0168 dex (1.25×, +5.8σ, N = 506)** at 17.5–50 kpc (a 4.6σ decline to z = 1.57 across 8.46 Gyr), while zero-collision θ ≥ 55" pairs (50–100 minus wide) yield +0.0279 ± 0.0103 (+2.7σ, N = 1,255). However, geometric plate overlap does not by itself establish uniform spectroscopic pair-recovery completeness without the photometric target parent, Legacy tiling assignment, and released-plate masks; combined with the PHZ-SED vs. MPA-JHU methodology difference, this overlap-only SDSS result characterizes the spectroscopically recovered overlap subset and serves as a provisional local extension of our primary internal Euclid trend.

---

## 5. Euclid Quality Audits, NISP Line Controls, and Morphology Scaling

- **Euclid SPE/MER/PHZ Quality Audits (r_p < 50 kpc):**
  - `spe_z_rel > 0.05` on **both pair members** (**95.2% retained**, N = 25,082): Δlog sSFR = **+0.0569 (+15.4σ)**, ΔA = **+0.0308 (+13.7σ)**, RGS L(Hα) 12–25 − W = **+0.0538 (+9.4σ)**, RGS N2 12–25 − W = **−0.0543 (−4.9σ)** (phys−null −0.0785, −4.4σ).
  - Clean SPE+MER+PHZ flags (`spe_class='galaxy'`, `error_flags=0`, `det_quality_flag=0`, `phz_flags=0` on both members; N = 8,621): Δlog sSFR = **+0.0437 (+7.6σ)**, ΔA = **+0.0147 (+4.5σ)**, N2 close−wide = **−0.0723 (−3.7σ, N = 1,425)**, and a weaker observed L(Hα) excess (12–25 − W: **+0.0185 ± 0.0091, +2.0σ**; phys−null +0.0207 ± 0.0164, +1.3σ, N = 1,642).
  - **Author-defined stringent SPE-quality subset** (`spe_z_prob ≥ 0.999`, `spe_z_rel ≥ 0.5`, `spe_npix > 800`, `spe_n_dith_med ≥ 15`, `|Δz_ph|/(1+z) < 0.05` on both members; N = 868, distinct from the IRSA `phz_95_int` HQ cut): retains the sSFR boost (**+0.0647 ± 0.0224, +2.9σ**), while lacking sample size to independently establish ΔA (+0.0115 ± 0.0134, +0.9σ) or N2 (−0.0335 ± 0.0526, −0.6σ, N = 361).
  - Tight velocity error `σ_{Δv,formal} < 100 km/s & |Δv| < 300 km/s` (N = 14,060): Δlog sSFR = **+0.0488 (+9.3σ)**, ΔA = **+0.0230 (+6.7σ)**.
  - Empirical (z, M_*) SFMS ridge selection (> ridge − 0.50 dex): Δlog sSFR = **+0.0472 (+15.8σ)**, ΔA = **+0.0301 (+13.1σ)**.
- **NISP Line-Quality, Joint-SNR vs. Marginal Individual F([NII])/σ_F, Wide-θ, PA Heterogeneity, Grism-Split, & AGN Audits:**
  - Strict `spe_line_qual_gf == 212` ("Good measure" only; N = 5,239): L(Hα) **+0.0561 (+10.0σ)** and N2 **−0.0531 (−5.0σ)** close−wide (−0.0799, −4.4σ vs. null).
  - Joint Hα+[NII] complex `spe_line_snr_gf ≥ 8` (N = 3,008): N2 = **−0.0612 (−4.6σ)**; `≥ 10` (N = 1,989): **−0.0643 (−4.3σ)**.
  - **Marginal individual line-flux significance `F/σ_F = spe_line_flux_gf / spe_line_flux_err_gf`:** `F(Hα)/σ_F ≥ 5 & F([NII])/σ_F ≥ 2` yields N2(12–50 − W) = **−0.0414 ± 0.0078 (−5.3σ, N = 3,324)** and phys−null **−0.0359 ± 0.0086 (−4.2σ)**; `F([NII])/σ_F ≥ 3` still yields **−0.0379 ± 0.0097 (−3.9σ, N = 1,859)**, 12–25 − W **−0.0352 (−3.0σ, N = 842)**, and phys−null **−0.0300 (−2.6σ)**. Note that `F([NII])/σ_F` is a marginal parameter significance; because blended Gaussian fits correlate F([NII]) and F(Hα), the full ratio variance `Var[log10(F_N/F_H)]` depends on the unpublished joint-fit covariance `Cov(F_N, F_H)`.
  - Wide angular floors: N2(12–50, phys−null) = **−0.0642 (−5.1σ)** at θ ≥ 3" and **−0.0608 (−4.0σ; close−wide −0.0344, −3.1σ, N = 3,749)** at θ ≥ 4".
  - Across the z = 1.08 BGS+RGS / RGS-only grism transition: both z < 1.08 (**−0.0716, −3.4σ**) and z ≥ 1.08 (**−0.0365, −3.4σ**) confirm N2 depression and L(Hα) enhancement (+5.3σ and +8.6σ).
  - Excluding all 4,514 `Ha_broad` AGN leaves N2 = **−0.0510 (−4.8σ)**; additionally removing doublet-corrected AGN-like ratios (`log(2/3 * [NII]_cat / Hα) > −0.10`) leaves **−0.0442 (−4.1σ)**.
  - **Uncalibrated Slitless Systematics:** Across the four 45° sky-PA quadrants, all four N2 values are negative (−0.051, −0.036, −0.121, −0.064), but Cochran's heterogeneity test yields **Q = 9.15 (df = 3, p = 0.027)** — statistically detectable sky-PA variation motivating future tests against per-exposure NISP grism dispersion angles. Moreover, because `|Δv| < 500 km/s` shifts Hα by only 2–3 nm (comparable to one NISP resolution element) whereas the 3,000–15,000 km/s null shifts lines by 12–19 nm, projected nulls do not reproduce wavelength-aligned spectral overlap for either L(Hα) or N2. Synthetic slitless injection-recovery and higher-resolution slit/IFU spectroscopy are therefore required before treating either NISP diagnostic as instrumentally calibrated.
- **Deep Fields, PA Isotropy, Angular Floors, and Concentration Scaling:** EDFN (+6.8σ / +3.5σ) and EDFS (+14.9σ / +13.2σ) replicate cleanly, while shallower EDFF (median 3 dithers, N = 276) agrees in sign (+0.089, +2.7σ; ΔA +0.033, +1.9σ). Pair PAs across 13,873 unique pairs are isotropic (χ² = 9.34, p = 0.096). Compact high-n_ser galaxies (n_ser > 2.5, N = 3,638) show approximately twice the logarithmic sSFR offset of disk-like galaxies (n_ser < 1.5, N = 18,515): **+0.1082 ± 0.0120 dex (1.28×, +9.0σ)** vs. **+0.0530 ± 0.0039 dex (1.13×, +13.7σ)** (surviving 3D (z, M_*, n_ser)-matched controls at +0.1096 vs. +0.0560 dex).

---

## 6. Flagship Cosmic-Noon Equal-Mass Interacting Pairs

Six representative close equal-mass Cosmic-Noon pairs across EDFN, EDFS, and EDFF (full 11-pair catalog in `flagship_pairs.csv`; priority targets for direct VIS cutout inspection):

| Field | Euclid DR1-F object_id_1 / object_id_2 | z_1 / z_2 | θ (") | r_p (kpc) | |Δv| ± σ_Δv (km/s) | log M_{*,1/2} | A_1 (ΔA_1) | Δlog sSFR_1 | log L_Hα (Δlog L_Hα) | Δlog([NII]/Hα)_1 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| EDFN | `2715311483641234854` / `2715324184641229382` | 1.1897 / 1.1899 | 2.80 | 23.2 | 30 ± 43 | 10.13 / 10.18 | 0.864 (+0.541) | +0.32 | 43.02 (+0.74) | — |
| EDFN | `2686988461652803402` / `2686987025652794753` | 1.1114 / 1.1118 | 3.12 | 25.6 | 60 ± 58 | 10.45 / 10.70 | 0.554 (+0.250) | +0.48 | 42.45 (+0.38) | −0.18 |
| EDFS | `-632215376486167160` / `-632226533486166147` | 1.5165 / 1.5175 | 2.68 | 22.7 | 120 ± 81 | 10.00 / 9.76 | 1.226 (+0.883) | +0.45 | 42.21 (+0.29) | −0.14 |
| EDFS | `-576252298483253366` / `-576260863483254885` | 1.3388 / 1.3377 | 2.12 | 17.8 | 150 ± 139 | 10.12 / 9.87 | 1.141 (+0.813) | +0.57 | 42.60 (+0.73) | +0.16 |
| EDFF | `-519879006277389509` / `-519872406277388395` | 0.9331 / 0.9324 | 2.14 | 16.8 | 120 ± 94 | 10.18 / 10.50 | 0.867 (+0.549) | +0.27 | 42.47 (+0.44) | +0.45 |
| EDFF | `-529086077277866308` / `-529092325277867654` | 1.0453 / 1.0443 | 2.05 | 16.6 | 150 ± 96 | 10.03 / 10.13 | 0.545 (+0.155) | +0.27 | 42.52 (−0.16) | — |

---

## 7. Reproduction

```bash
# 1. Inspect committed audited results offline (zero network required)
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py

# 2. Regenerate both publication vector figures directly from results.json
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/make_figures.py

# 3. Full end-to-end archive reproduction from ESA Euclid DR1-Foundation TAP + SDSS SkyServer
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/fetch_catalogs.py --cache-dir ./cache
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py --cache-dir ./cache --export-line-targets
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/fetch_catalogs.py --cache-dir ./cache --fetch-lines
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py --cache-dir ./cache --recompute
```
