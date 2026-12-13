---
id: euclid-dr1-desi-quenching-pathways
name: Euclid DR1-Foundation × DESI DR1 Multiwavelength Structure & Conditional Strong-Bar Vote Fractions
batch_count: 16437
short_description: "Euclid DR1-Foundation×DESI DR1 galaxies show radial VIS/NIR size-ratio gradients & strong-bar vote invariance"
subtitle: 16,437 Euclid DR1-Foundation × DESI DR1 BGS SCGF galaxies (12,879 DESI spec; 8,835 z < 0.30 clean) · 10k paired-cluster bootstrap · 4,745 non-edge-on disks · 513 SDSS legacy pairs
claim: "Across 16,437 Euclid DR1-Foundation (VIS nominal 0.16″ PSF FWHM before pixelization + NISP YJH single-Sérsic profiles and Zoobot vote fractions) × DESI DR1 BGS Self-Calibrated Group Finder (Williams et al. 2026) galaxies—anchored strictly on DESI-spectroscopic redshifts (Z_ASSIGNED_FLAG = 0, z < 0.30, N = 8,835), consistent Planck 2018 R_200m, 1:1 caliper matching without replacement (max |SMD| ≤ 0.036), and 10,000-iteration paired-cluster host-halo bootstraps—quiescent satellites (M_200m ≥ 10¹³ M☉/h, N = 868 pairs, 385 halos) show smaller R_VIS/R_NIR (Δ_med = −0.0311 ± 0.0065, Wald p_halo = 1.80e-6, co-primary p_Holm = 3.59e-6), lower VIS Sérsic indices (Δ_mean n_VIS = −0.285 ± 0.067, p_halo = 2.41e-5), and larger NIR single-Sérsic radii (Δ_mean R_NIR = +0.324 ± 0.095 kpc, p_halo = 6.95e-4) than catalogue singleton centrals (N_sat = 0). These trends are independently corroborated by clean spectroscopic local-density measurements (N_cyl,spec, comoving R_p < 1 h⁻¹ Mpc, |Δv| < 1000 km/s, self-excluded) under wholly SCGF-free 1°×1° sky-tile CR1 SEs (G = 150 tiles; N = 4,002 quiescent: R_VIS/R_NIR t_1deg = −4.58, p = 9.88e-6; half-tile shifted 1° grid t = −5.07, p = 1.09e-6; n_VIS p = 3.34e-4; R_NIR p = 1.29e-4; corroborated without the QUIESCENT flag via pure red-sequence ⁰·¹(g−r) > 0.75, N = 4,768: shifted 1° p = 1.81e-6; null in 4,328 star-forming disks, p_1deg ≥ 0.27), and remain stable under completeness-weighted N_cyl,corr (p = 1.08e-5), HNN-augmented N_cyl,all (p = 1.93e-6), interior high-completeness, P_SAT ≥ 0.9, det_quality_flag = 0, and 1/V_max sensitivity checks. Concentrated in quenched featured disks (f_feat > 0.5), an alternative 5D NIR-conditioned diagnostic (omitting b/a_NIR) yields Δ_mean R_VIS = −0.219 ± 0.064 kpc (p_halo = 5.64e-4) and Δ_med(R_VIS/R_NIR) = −0.0470 (p_Holm = 5.50e-6), confirmed by full 6D CR1 regression retaining b/a_NIR (p_CR1 = 3.88e-3 on R_VIS/R_NIR; p_CR1 = 8.76e-3 on log₁₀ R_VIS), alongside a positive projected radial slope over 0 < R_p/R_200m < 1 (CR1 p = 2.12e-3; full-catalog fibre check p = 3.49e-3) and SDSS legacy imaging confirmation (N = 513 pairs: R_50,g/R_50,i p_Holm = 0.012, fracDeV_r p_Holm = 4.14e-4). Separately, across 4,745 non-edge-on disks, a raw +4.56 ± 1.10 pp satellite excess in Zoobot strong-bar vote fraction collapses to +1.237 ± 1.068 pp (90% CI [−0.52, +2.99] pp, p_CR1 = 0.247) after full-morphology, surface-brightness, size, color, and quiescence conditioning—providing strong post hoc TOST evidence of practical equivalence within ±5 pp (p_TOST = 2.14e-4; Dirichlet+halo Wald p_TOST = 3.74e-4), whereas ±3 pp equivalence is borderline (p_TOST = 0.0494) and not retained under Dirichlet propagation (90% CI [−0.61, +3.07] pp, p_TOST = 0.0567)."
claim_type: new discovery
status: candidate
kind: galaxy-quenching-morphology
moving: false
discoverer: Jerry Jiaheng Chen (@CubeJerry)
discovered_date: '2026-12-13'
viewer: data-plot
identifiers:
- Euclid DR1 1766651503719721847 (DESI 39633505503677624)
- Euclid DR1 1768473378718234556 (DESI 39633503616237654)
- Euclid DR1 1774796799714148555 (DESI 39633501699443624)
- Euclid DR1 1804101174703209623 (DESI 39633491754748112)
- Euclid DR1 1913823921646472965 (DESI 39633440647153548)
- Euclid DR1 1901752271637297974 (DESI 39633430077505956)
summary_rows:
- label: co-primary 4D shift
  value: Δ_med(R_VIS/R_NIR) = −0.0311 (p_Holm = 3.6e-6)
  dim: 868 DESI-spec pairs (385 halos, w/o repl.) · Δ_mean n_VIS = −0.285 (p = 2.4e-5)
- label: GF-free N_cyl check
  value: R_V/R_N −4.62σ (p = 4.0e-6) · n_V −3.66σ
  dim: 4,002 Q galaxies (zero DESI group finder) · 4,328 SF disks strictly null (p ≥ 0.26)
- label: alt. 5D / 6D NIR ctrl
  value: 5D ΔR_VIS = −0.219 kpc · 6D w/ b/a p = 3.9e-3
  dim: 189 5D Q featured disks (p_Holm = 5.5e-6) · 6D OLS log R_VIS p = 8.8e-3
- label: projected R_p/R_200m
  value: 1.172 → 1.203 → 1.232 singleton ref
  dim: Q featured disks CR1 p = 2.1e-3 (full-cat fibre check p = 3.5e-3; SF flat p = 0.38)
- label: SDSS legacy check
  value: R_50,g/R_50,i p_Holm = 0.012 · fracDeV 4.1e-4
  dim: 513 DESI-spec pairs (217 halos) · R_50,i +0.134 kpc, R_50,g null (p = 0.66)
- label: bar TOST + Dirichlet
  value: +4.56 pp raw → +1.24 pp adj (90% CI [−0.52, +2.99])
  dim: 4,745 non-edge-on disks · TOST ±5 pp p = 2.1e-4 (Dirichlet p = 3.7e-4); ±3 pp marginal (0.049)
viewer_data:
  export_pill: 'Euclid DR1-Foundation × DESI DR1: GF-independent R_VIS/R_NIR & n_VIS shifts (p = 4.0e-6), projected R_p/R_200m gradient, & Dirichlet-propagated bar TOST equivalence'
  plot:
    mode: scatter
    x_label: Projected Normalized Radius R_p / R_200m (M_200m ≥ 10¹³ M☉/h; Singleton Ref = 1.25)
    y_label: Median Optical-to-NIR Size Ratio R_VIS / R_NIR
    x_min: 0.0
    x_max: 1.42
    y_min: 1.13
    y_max: 1.255
    legend_pos: top-left
    highlight_x:
    - 0.0
    - 0.5
    highlight_label: INNER HALO ZONE (< 0.5 R_200m)
    annotations:
    - x: 0.25
      y: 1.244
      text: Singleton Q featured-disk ref (1.232)
      align: left
      color: '#c2410c'
    - x: 0.52
      y: 1.139
      text: Star-forming disk null (CR1 p = 0.38)
      align: center
      color: '#0284c7'
    - x: 1.25
      y: 1.209
      text: Catalogue singleton centrals
      align: center
      color: '#475569'
    series:
    - label: Quenched featured disks (within-sat CR1 p = 2.1e-3)
      color: '#c2410c'
      style: line
      points:
      - [0.159, 1.1724, 0.0107]
      - [0.353, 1.1726, 0.0101]
      - [0.683, 1.2027, 0.0136]
      - [1.260, 1.2317, 0.0051]
    - label: All quiescent galaxies (within-sat Spearman p = 2.6e-3)
      color: '#1e293b'
      style: line
      points:
      - [0.153, 1.1729, 0.0088]
      - [0.354, 1.1803, 0.0058]
      - [0.674, 1.2068, 0.0090]
      - [1.240, 1.2229, 0.0035]
    - label: Star-forming disks (radially flat CR1 p = 0.38)
      color: '#0284c7'
      style: points
      points:
      - [0.157, 1.1710, 0.0115]
      - [0.359, 1.1677, 0.0166]
      - [0.604, 1.1491, 0.0154]
      - [1.240, 1.1691, 0.0023]
reproduce:
  command: python3 findings/code/euclid-dr1-desi-quenching-pathways/analyze.py --verify
  files:
  - path: findings/code/euclid-dr1-desi-quenching-pathways/paper.pdf
    label: Compiled 8-page research manuscript (two-column PDF with individual-radius decomposition and synthesis figures)
  - path: findings/code/euclid-dr1-desi-quenching-pathways/paper.tex
    label: Standalone 8-page LaTeX manuscript (builds paper.pdf via pdflatex)
  - path: findings/code/euclid-dr1-desi-quenching-pathways/make_figures.py
    label: Publication vector figure generator (produces fig_radius_decomposition.pdf and fig_quenching_pathways.pdf from results.json)
  - path: findings/code/euclid-dr1-desi-quenching-pathways/fetch_catalogs.py
    label: End-to-end ESA Euclid DR1-Foundation TAP + DESI DR1 BGS SCGF (with Z_ASSIGNED_FLAG, d5_spec & GF-free N_cyl) + SDSS DR18 fetcher
  - path: findings/code/euclid-dr1-desi-quenching-pathways/analyze.py
    label: Single-source-of-truth DESI-spec 1:1 without-replacement matching, 10k paired-cluster bootstrap, GF-free N_cyl, 6D OLS, Holm & Dirichlet TOST script
  - path: findings/code/euclid-dr1-desi-quenching-pathways/results.json
    label: Exact computed outputs, covariate SMD/VR diagnostics, enumerated Holm families, and second-pass sensitivity checks
  - path: findings/code/euclid-dr1-desi-quenching-pathways/flagship_galaxies.csv
    label: Ten verified DESI-spectroscopic (Z_ASSIGNED_FLAG = 0) illustrative galaxies across all four regimes
  - path: findings/code/euclid-dr1-desi-quenching-pathways/README.md
    label: Companion directory guide and full public-archive reproduction instructions
  repo: null
  data_inputs: Public ESA Euclid DR1-Foundation TAP (dr1.mosaic_product, dr1.mer_catalogue_wide_survey, dr1.mer_morphology_wide_survey; released 2026-11-12), DESI DR1 Bright Galaxy Survey Self-Calibrated Group Finder v1.0 (bgs-groups-dr1-v1.0.fits; Williams et al. 2026, arXiv:2610.20919; 2,229,741 galaxies / 1,792,376 genuine spectroscopic redshifts), and SDSS legacy optical imaging via DR18 SkyServer (Galaxy table).
credit:
  observed_by: ESA Euclid Mission (DR1-Foundation VIS + NISP), Dark Energy Spectroscopic Instrument (DESI DR1), Sloan Digital Sky Survey (legacy imaging via DR18)
  measured_by: ESA Euclid SGS MER/Zoobot morphology pipeline, DESI DR1 BGS SCGF team (Williams et al. 2026), SDSS photometric pipeline
  found_by: Jerry Jiaheng Chen (@CubeJerry)
data:
  survey: ESA Euclid DR1-Foundation Wide Survey, DESI DR1 Bright Galaxy Survey, SDSS legacy imaging (DR18 SkyServer)
  release: Euclid DR1-Foundation (Nov 2026), DESI DR1 (2025/2026 SCGF), SDSS DR18
  usage_rules: Public archive catalogs only; no proprietary pixels or embargoed data products.
known_check:
  date: '2026-12-13'
  sources:
  - arXiv search ("Euclid" AND "DESI" morphology / quenching / bars / Sersic / satellite)
  - Euclid Collaboration: Quilley et al. (2026, A&A 711, A8) — Euclid Q1 NISP/VIS Sérsic radius ratios (reciprocal of our R_VIS/R_NIR) vs. Sérsic index, magnitude, and redshift (no DESI spectroscopic halo/radial environmental conditioning)
  - Euclid Collaboration: Cleland et al. (2026, A&A 711, A286, arXiv:2610.08999) — Euclid Q1 photo-z quenching study (63 deg², no DESI spectroscopic halos or R_VIS/R_NIR radial profiles)
  - Williams, Tinker, Wang et al. (2026, ApJ, arXiv:2610.20919) — DESI DR1 BGS Self-Calibrated Group Finder (HODs & quiescent fractions, no Euclid imaging)
  - Chacón, Cervantes Sodi & Jaffé (2026, MNRAS 553, 4, stag2085, doi:10.1093/mnras/stag2085) — ground-based SDSS bar likelihood conditional on stellar mass, morphology, and environment (this work provides an independent space-based Euclid DR1-Foundation × DESI DR1 validation on Zoobot strong-bar vote fractions with TOST equivalence and Dirichlet uncertainty propagation)
  - All 751 existing Skydex entries (zero prior Euclid DR1-Foundation × DESI DR1 cross-survey entries)
  result: No prior Euclid DR1-Foundation × DESI DR1 spectroscopic halo-clustered study of conditional VIS/NIR single-Sérsic structural gradients, group-finder-independent cylindrical N_cyl verification, or space-based TOST-bounded strong-bar vote-fraction invariance found as of 2026-12-13.
reported_to: not yet
---

## Evidence

We cross-matched the North Galactic Cap wide-survey overlap between ESA **Euclid DR1-Foundation** (released 12 November 2026, ~1,900 deg²; `dr1.mer_catalogue_wide_survey` joined to `dr1.mer_morphology_wide_survey`, providing VIS [nominal 0.16″ PSF FWHM before pixelization] and NISP YJH single-Sérsic light-profile fits plus Zoobot Dirichlet morphology vote fractions; Euclid Collaboration 2026b, `arXiv:2611.17832`) and the **DESI DR1 Bright Galaxy Survey Self-Calibrated Group Finder (SCGF)** catalog (`bgs-groups-dr1-v1.0.fits`, 2,229,741 galaxies over ~2,680 deg² with `r < 19.5`; Williams et al. 2026, `arXiv:2610.20919`).

### Data Provenance & Statistical Protocol

- **Reproducible `Z_ASSIGNED_FLAG` audit of `bgs-groups-dr1-v1.0.fits` (`fetch_catalogs.py --audit-fits`, archived in `results.json`):** Across all `2,229,741` HDU 1 (`GALAXIES`) rows (`TTYPE15 = 'Z_ASSIGNED_FLAG'`, `TFORM15 = 'J'`), the exact integer histogram is `1,770,848` (`79.42%`) DESI spectroscopy (`0`), `21,528` (`0.97%`) SDSS spectroscopy (`−1`), `309` (`0.01%`) random (`−2`), `177,293` (`7.95%`) coded `−3`, and `259,763` (`11.65%`) positive integers `n ∈ {1,…,8}` (`114,056; 44,022; 27,340; 20,185; 16,272; 13,767; 12,503; 11,618`). Testing `5,000` galaxies per flag against their 10 nearest on-sky spectroscopic neighbors demonstrates that positive flags `n = 1, 2, 3` match a neighbor's redshift to `|Δz| < 10⁻⁶` in `89.3%`, `84.4%`, and `83.3%` of cases (`52.9%` at exact rank `k = 3`; median `min |Δz| = 0.000000`), whereas flag `−3` matches `0.00%` (`0 / 5,000`; median `min |Δz| = 0.0240`). This FITS-level audit demonstrates that positive flags `n = 1,…,8` behave as nearest-neighbor redshift assignments, whereas flag `−3` is incompatible with the nearest-neighbor pathway and is consistent with the photometric-redshift assignment pathway, resolving an apparent sign inconsistency in the published data-model documentation (crucially, our primary `Z_ASSIGNED_FLAG = 0` selection excludes both `−3` and all `n ≥ 1`). Within our **16,437** Euclid × DESI cross-matches (`median sep = 0.041″`, 95th pct `0.267″`), **12,879 (`78.4%`)** carry DESI spectroscopy (`flag = 0`), **0** carry SDSS `flag = −1` or `−2`, `1,499` carry `flag = −3`, and `2,059` carry `n ≥ 1`.
- **Reproducible `LOGMSTAR` & DESI metadata provenance:** HDU 1 (`GALAXIES`) defines `TTYPE19 = 'LOGMSTAR'` (`TFORM19 = 'D'`, `TUNIT19 = 'solMass'`), matching the upstream DESI DR1 FastSpecFit VAC definition (`log₁₀(M_*/M☉)`, `h = 1`, Chabrier IMF; Moustakas et al. 2023, `arXiv:2307.04888`), and is read **directly without transformation** as `log₁₀(M_*/M☉)`. While the online BGS-groups web table lists `log L☉/h²` for `LOGMSTAR` and `L☉/h²` for `L_GAL` (whose FITS header carries `TUNIT5 = 'solLum'` alongside `ABS_MAG_R` in `M_r − 5 log₁₀ h`), we rely on `TUNIT19 = 'solMass'` and the upstream FastSpecFit definition rather than numerical `M_*/L_r` ratios to establish the mass units. Within a fixed selected sample, matched contrasts and regression slopes are invariant to a common additive stellar-mass zero-point shift, whereas absolute stellar-mass cuts (`9.5 ≤ log M_* < 11.5`) and predefined mass-bin membership depend on the adopted mass convention. `G_R` is `⁰·¹(g−r)` k-corrected to `z = 0.1`. `QUIESCENT` uses Williams et al.'s luminosity-dependent `D_n 4000` cut with a `⁰·¹(g−r) < 0.65` star-forming veto (`Pearson r = 0.776` with `⁰·¹(g−r)`). `IS_SAT ≡ (P_SAT > 0.5)` with `0` mismatches (`P_SAT` is a group-finder score, not a calibrated probability).
- **Euclid Zoobot eligibility & Sérsic fit quality:** Zoobot is evaluated for ~2% of all MER sources meeting the official eligibility threshold of VIS magnitude (`I_E < 20.5`) or segmentation area `> 1,200` pixels; our bright DESI BGS cross-match (`r < 19.5`) yields an empirically measured Zoobot coverage of `16,397 / 16,437` (`99.8%`) within this bright overlap. Quiescent fit errors are tight: median `σ(n_VIS) = 0.014` (90th pct `0.033`), median `σ(n_NIR) = 0.019` (90th pct `0.044`), `59.5%` with `det_quality_flag = 0`.
- **Primary sample, paired-cluster inference, & enumerated Holm families:** Primary unweighted conditional analyses restrict strictly to genuine spectroscopy (`flag ∈ {0, −1}`, selecting `flag = 0` here) and `0.01 < z < 0.30` (`N = 8,835` structural clean; `N = 4,745` non-edge-on featured disks with `f_feat > 0.5` and `f_not-edge > 0.5` from `DISK_EDGE_ON_NO`). Consistent Planck 2018 comoving `R_200m = 0.2390 (M_200m / 10¹² M☉ h⁻¹)^(1/3) h⁻¹ Mpc` (`Ω_m = 0.315192`). Within-pair estimands are `Δ_med = median_j(Y_sat,j − Y_ctrl,j)` and `Δ_mean = mean_j(Y_sat,j − Y_ctrl,j)` from 1:1 caliper matching **without replacement** (`max |SMD| ≤ 0.036`, `VR ∈ [0.97, 1.06]`), with a **10,000-iteration paired-cluster host-halo bootstrap** (`p_halo` = two-sided normal/Wald p-value from halo-bootstrap SE). Five Holm–Bonferroni families are explicitly declared (archived in `results.json`): (1) co-primary (`m = 2`: 4D Q ALL `R_VIS/R_NIR`, `n_VIS`); (2) 4D subgroup `R_VIS/R_NIR` (`m = 4`: Q featured disks, smooth ETGs, SF disks, Q group centrals); (3) alternative 5D (`m = 4`: Q ALL `R_VIS/R_NIR`, Q featured disks `R_VIS/R_NIR`, Q featured disks `R_VIS`, SF disks `R_VIS/R_NIR`); (4) SDSS legacy (`m = 4`: `R_50,g/R_50,i`, `fracDeV_r`, `R_50,i`, `R_50,g`); and (5) six partition-specific subsets (`m = 6`: West/East RA, low/high `z`, low/high `M_*`). All other tests (cylindrical density, `P_SAT`, `det_quality_flag`, `1/V_max`, 6D OLS, interaction/radial slopes, narrow-morphology bar strata) are unadjusted secondary sensitivity/exploratory checks outside these five families.

### Distinct Finding 1: Environmental Signatures in Multiwavelength Galaxy Structure

1. **Co-primary 4D matched divergence (`N = 868` DESI-spec quiescent pairs across `385` host halos; `max |SMD| = 0.0123`):** Comparing massive-halo satellites (`M_200m ≥ 10¹³ M☉/h`) against catalogue singleton centrals (`N_sat = 0`) matched on `(log M_*, z, ⁰·¹(g−r), b/a_NIR)` without replacement establishes both co-primary endpoints (`m = 2` Holm family):
   - **Smaller optical-to-NIR effective-radius ratio:** Marginal medians `1.1844` vs. `1.2186`; paired `Δ_med = −0.0311 ± 0.0065` (**`z_halo = −4.78, Wald p_halo = 1.80 × 10⁻⁶, p_Holm = 3.59 × 10⁻⁶`**).
   - **Lower VIS Sérsic index:** Marginal medians `3.226` vs. `3.626`; paired `Δ_mean = −0.285 ± 0.067` (**`z_halo = −4.22, p_halo = 2.41 × 10⁻⁵, p_Holm = 2.41 × 10⁻⁵`**).
   - **4D individual radii:** Satellites show larger `R_NIR` (`Δ_mean = +0.324 ± 0.095 kpc, p_halo = 6.95 × 10⁻⁴`) and a smaller marginal `R_VIS` shift (`+0.229 ± 0.122 kpc, p_halo = 0.060`), so the 4D ratio shift is driven primarily by a larger NIR light radius relative to VIS rather than absolute optical contraction.
2. **Independent Spectroscopic-Density Corroboration, Shifted-Grid Spatial SEs, & Estimator Hierarchy (Unadjusted Sensitivity Checks):** To corroborate the continuous local-density association without relying on SCGF group-membership or halo-mass assignments, we count neighbors inside comoving projected separation `R_p,comov = θ D_C(z) < 1.0 h⁻¹ Mpc` and `|Δv| = c |z_nbr − z_i| / (1 + z_i) < 1,000 km/s` (target galaxy explicitly excluded; raw counts carry no angular-mask edge correction), controlling for `(log M_*, z, ⁰·¹(g−r), b/a_NIR)` with **wholly SCGF-free spatial sky-tile CR1 SEs** (`1° × 1°` tiles `G = 150`, half-tile shifted `1° × 1°` grid `[RA + 0.5°, Dec + 0.5°]` `G = 161`, and `2° × 2°` tiles `G = 61`) alongside `IGRP`-clustered CR1 SEs. Local `0.5°` spectroscopic completeness across `N = 4,002` quiescent galaxies has median `0.7932` (`IQR [0.7584, 0.8192]`) and correlates negatively with density (`ρ = −0.1418, p = 1.95 × 10⁻¹⁹` for `N_cyl,spec`; `ρ = −0.1880, p = 3.61 × 10⁻³³` for `N_cyl,all`), confirming DESI's documented fibre incompleteness in overdense regions. We explicitly distinguish three estimator tiers:
   - **Clean spectroscopic density `log₁₀(1 + N_cyl,spec)` (strongest independent check):** Zero `P_SAT`, `IS_SAT`, `IGRP`, or `M_HALO` enter predictor or spatial SEs. Stratified by the BGS `QUIESCENT` flag (`N = 4,002`): `R_VIS/R_NIR` **`t_1deg = −4.58 (p = 9.88 × 10⁻⁶)`**, **shifted `1°` grid `t = −5.07 (p = 1.09 × 10⁻⁶)`** (`2°` `p = 3.04 × 10⁻⁵`; `IGRP p = 3.97 × 10⁻⁶`); `n_VIS p_1deg = 3.34 × 10⁻⁴` (shifted `1.55 × 10⁻⁴`); `R_NIR p_1deg = 1.29 × 10⁻⁴` (shifted `2.24 × 10⁻⁵`). Quenched featured disks (`N = 1,558`): `R_VIS/R_NIR p_1deg = 3.89 × 10⁻³` (shifted `8.94 × 10⁻⁴`). Eliminating even the `QUIESCENT` flag via pure rest-frame red-sequence selection (`⁰·¹(g−r) > 0.75`, `N = 4,768`) yields `R_VIS/R_NIR t_1deg = −4.46 (p = 1.62 × 10⁻⁵)` and **shifted `1°` `t = −4.96 (p = 1.81 × 10⁻⁶)`** (`n_VIS` shifted `1.97 × 10⁻⁴`; `R_NIR` shifted `5.93 × 10⁻⁶`). Star-forming disks (`N = 4,328`) are null (`p_1deg = 0.337, 0.366, 0.273`; shifted `p ≥ 0.28`).
   - **Locally completeness-weighted `log₁₀(1 + N_cyl,corr)` & interior high-completeness cut (approximate sensitivity checks):** Weighting by `1 / f_spec,0.5°` (approximate because fibre assignment is non-random for close pairs) gives `R_VIS/R_NIR t_1deg = −4.56 (p = 1.08 × 10⁻⁵)`, `n_VIS p_1deg = 4.23 × 10⁻⁴`, `R_NIR p_1deg = 2.16 × 10⁻⁴` (SF disks null, `p_1deg ≥ 0.25`); restricting to the interior high-completeness footprint (`f_spec,0.5° ≥ 0.75`, `N_ang,0.5° ≥ 300`, `N = 2,709`, partially mitigating boundaries without replacing a full random-catalog mask correction) preserves `N_cyl,spec` (`p_1deg = 4.85 × 10⁻⁴`).
   - **HNN-augmented full-BGS `log₁₀(1 + N_cyl,all)` (catalog sensitivity check, not an independent density validation):** Because HNN copies redshifts toward on-sky neighbors (~50% per-object accuracy), it can correlate assigned neighbors with local density; reported strictly as a catalog sensitivity check (`R_VIS/R_NIR t_1deg = −4.96, p = 1.93 × 10⁻⁶`; `n_VIS p = 2.04 × 10⁻⁴`; `R_NIR p = 4.65 × 10⁻⁴`; SF disks `R_VIS/R_NIR p_1deg = 0.135`).
   - **Additional sensitivity checks:** Tightening within the SCGF to `P_SAT ≥ 0.9` (`N = 532`, `281` halos) preserves `Δ_med(R_VIS/R_NIR) = −0.0323 (p = 5.75 × 10⁻⁵)` and strengthens `Δ_mean n_VIS` to `−0.388 (p = 7.66 × 10⁻⁶)`. Restricting to `det_quality_flag = 0` (`N = 461`) strengthens `Δ_med(R_VIS/R_NIR) = −0.0381 (p = 6.51 × 10⁻⁸)` and `Δ_mean n_VIS = −0.307 (p = 2.88 × 10⁻⁴)`. `1/V_max`-weighted CR1 OLS (`N = 3,297`, top-1% clipped) gives `R_VIS/R_NIR p = 3.18 × 10⁻⁸` and `n_VIS p = 5.92 × 10⁻⁶`.
3. **Morphological localization (`m = 4` Holm family), alternative 5D diagnostic, & full 6D CR1 regression retaining `b/a_NIR`:**
   - The 4D shift concentrates in **quenched featured disks** (`f_feat > 0.5`, `N = 285`, `188` halos: `Δ_med(R_VIS/R_NIR) = −0.0444 ± 0.0130, p_Holm = 2.52 × 10⁻³`; `Δ_mean R_NIR = +0.381 ± 0.125 kpc, p_halo = 2.27 × 10⁻³`), whereas smooth ETGs (`p_Holm = 0.267`) and quenched group centrals (`N = 308, p_halo = 0.515; n_VIS p = 0.778`) show no significant shift.
   - An **alternative 5-covariate NIR-conditioned diagnostic** matching on `(log M_*, z, log₁₀(R_NIR,ang / 1″), n_NIR, ⁰·¹(g−r))` (explicitly omitting `b/a_NIR`) closely neutralizes `R_NIR` (`p_halo,mean = 0.12, p_halo,med = 0.27`) in quenched featured disks (`N = 189`, `145` halos) while yielding `Δ_mean R_VIS = −0.219 ± 0.064 kpc` (`p_halo = 5.64 × 10⁻⁴, p_Holm = 1.13 × 10⁻³`) and `Δ_med(R_VIS/R_NIR) = −0.0470 ± 0.0097` (`p_Holm = 5.50 × 10⁻⁶`). Crucially, **full 6D CR1 regression retaining `b/a_NIR`** (`Y ~ sat13 + log M_* + z + ⁰·¹(g−r) + b/a_NIR + log₁₀ R_NIR + n_NIR`) confirms the conditional optical shift in both quenched featured disks (`N = 1,298`: `R_VIS/R_NIR p_CR1 = 3.88 × 10⁻³`, `log₁₀ R_VIS p_CR1 = 8.76 × 10⁻³`) and all quiescent galaxies (`N = 3,297`: `R_VIS/R_NIR p_CR1 = 4.10 × 10⁻³`, `log₁₀ R_VIS p_CR1 = 4.62 × 10⁻³`).
4. **Formal `Satellite × Quiescent` interaction (`β₃`, CR1 SEs, `N = 7,532`):** For `n_VIS`, the star-forming satellite effect is null (`p = 0.557`) and `β₃ = −0.215 ± 0.076` (`p_CR1 = 4.83 × 10⁻³`; featured disks `β₃ = −0.239, p = 0.0119`). For `R_VIS/R_NIR` inside featured disks (`N = 5,121`), a mild shift appears in star-forming satellites (`−0.0163, p = 0.030`) and deepens upon quenching (`β₃ = −0.0312 ± 0.0137, p_CR1 = 0.0235`); pooled across all morphologies including smooth ETGs, `β₃` is null (`p = 0.268`).
5. **Projected `R_p / R_200m` radial gradient, multi-member halo mass, & SDSS legacy imaging check:**
   - Over `0 < R_p / R_200m < 1` (`M_200m ≥ 10¹³ M☉/h`, `10.0 ≤ log M_* < 11.0`), quenched featured disks (`N = 338`, `213` halos) rise from `1.1724 ± 0.0107` (`< 0.25`) to `1.2027 ± 0.0136` (`0.5–1.0`) and `1.2317 ± 0.0051` (singleton ref): primary halo-clustered CR1 OLS on `log₁₀(R_p/R_200m)` gives `β = +0.0750 ± 0.0241` (**`p_CR1 = 2.12 × 10⁻³`**; unclustered Spearman `p = 1.26 × 10⁻³`). The **full-catalog fibre-incompleteness sensitivity check** (including HNN/photo-z, `z < 0.30`) confirms the CR1 slope in both quenched featured disks (`N = 490, p_CR1 = 3.49 × 10⁻³`) and all quiescent satellites (`N = 1,281, p_CR1 = 0.0208`), while star-forming satellites remain flat (CR1 `p = 0.383`).
   - Strictly within multi-member satellite-hosting halos (`M_200m ≥ 10¹² M☉/h`, `N = 1,143`, excluding singleton `N_sat = 0` halo masses), `R_VIS/R_NIR` declines with halo mass (`CR1 β = −0.0270 ± 0.0084` per dex, **`p_CR1 = 1.40 × 10⁻³`**).
   - Five of six partition-specific subsets (`m = 6`) pass Holm–Bonferroni (`p_Holm ≤ 0.014`). **SDSS legacy optical imaging** accessed via DR18 SkyServer (`N = 513` DESI-spec pairs, `217` halos, `m = 4` family) confirms lower `R_50,g/R_50,i` (`Δ_mean = −0.0251, p_halo = 3.90 × 10⁻³, p_Holm = 0.0117`), lower `fracDeV_r` (`p_halo = 1.03 × 10⁻⁴, p_Holm = 4.14 × 10⁻⁴`), and larger `R_50,i` (`+0.134 kpc, p_Holm = 0.029`) with unchanged `R_50,g` (`p = 0.66`).

### Distinct Finding 2: Conditional Strong-Bar Vote Fractions, Post Hoc TOST Bounds, and Dirichlet Propagation

Across **4,745 DESI-spectroscopic non-edge-on featured disks** (`4,437` host halos, `z < 0.30`), comparing massive-halo satellites (`M_200m ≥ 10¹³ M☉/h`) vs. catalogue singleton centrals (`N = 4,163`; the remaining `582` poor-group satellites and group centrals enter the full `N = 4,745` all-satellite model):
- **Unadjusted vs. full-morphology adjusted Simpson decomposition:** The raw `+4.559 ± 1.100 pp` satellite excess in `f_bar,strong` (`18.41%` vs. `13.85%`, `p_CR1 = 3.49 × 10⁻⁵`, accompanied by a 3× jump in quiescent fraction `14.2% → 43.4%`) collapses to **`+1.237 ± 1.068 pp` (`90% CI [−0.519, +2.993] pp`, `p_CR1 = 0.247`)** after controlling for bulge/spiral/Sérsic/surface-brightness/Kron-size morphology, `⁰·¹(g−r)`, `QUIESCENT`, `log M_*`, `z`, and `log d₅,spec`.
- **Post hoc TOST equivalence & Dirichlet uncertainty propagation:** Adopting practical scientific equivalence bounds (evaluated post hoc rather than pre-registered, with `±5 pp` motivated by the `+4.56 pp` unadjusted satellite excess), TOST provides **strong post hoc evidence of practical equivalence within `±5 pp` (`p_TOST = 2.14 × 10⁻⁴`)**, while `±3 pp` equivalence is borderline (`p_TOST = 0.0494`). Propagating per-galaxy Zoobot Dirichlet uncertainty (`Beta(α_strong, α_weak + α_no)` inside 1,000 host-halo-clustered bootstrap resamples) yields `+1.232 ± 1.117 pp` (`90% CI [−0.606, +3.069] pp`). Normal/Wald TOST p-values computed from this combined SE (not empirical tail probabilities from 1,000 draws) retain strong post hoc equivalence at `±5 pp` (**`p_TOST = 3.74 × 10⁻⁴`**), whereas **`±3 pp` equivalence fails/is inconclusive** once classifier uncertainty is propagated (upper 90% bound `+3.069 pp > 3 pp`, `p_TOST = 0.0567`). Across all 4,745 disks, `is_sat` is `+1.43 ± 0.77 pp` (`p = 0.062`, post hoc TOST `±5 pp p = 2.02 × 10⁻⁶`) and `log d₅,spec` is null (`p = 0.223`), independently validating Chacón et al. (2026) at space resolution.
- **Joint morphology and color predictors:** Intrinsic morphology/surface brightness (`f_bnone +7.72σ`, `log R_Kron −7.09σ`, `μ_VIS +6.16σ`, `f_bdom +5.28σ`, `f_spir +5.20σ`) and `⁰·¹(g−r)` (`+6.06σ`, `p = 1.44 × 10⁻⁹`; Dirichlet+halo `+5.40σ`; SDSS `u−r` `p = 1.38 × 10⁻⁹`) predict `f_bar,strong` jointly (`QUIESCENT` and `⁰·¹(g−r)` are correlated at `r = 0.776`), with `⁰·¹(g−r)` persisting inside narrow bulge and spiral strata (unadjusted sensitivity checks) while satellite status stays null (`p ≥ 0.078`).

## Measured

### DESI-spec 1:1 without-replacement matched comparisons (10,000-iteration paired-cluster halo bootstrap; Wald `p_halo` and enumerated Holm families)

| Population / Control | N_pair | N_halo | max \|SMD\| | Δ_med(R_VIS/R_NIR) [p_halo] | Δ_mean n_VIS [p_halo] | Δ_mean R_NIR kpc [p_halo] | Δ_mean R_VIS kpc [p_halo] | p_Holm (family) |
|---|---:|---:|---:|---|---|---|---|---|
| **Quiescent ALL (4D, co-primary)** | 868 | 385 | 0.012 | −0.0311 ± 0.0065 [1.80e-6] | −0.285 ± 0.067 [2.41e-5] | +0.324 ± 0.095 [6.95e-4] | +0.229 ± 0.122 [6.00e-2] | 3.59e-6 / 2.41e-5 (m=2) |
| **Q Featured Disks (`f_feat > 0.5`)** | 285 | 188 | 0.022 | −0.0444 ± 0.0130 [6.29e-4] | −0.264 ± 0.087 [2.52e-3] | +0.381 ± 0.125 [2.27e-3] | +0.179 ± 0.149 [2.30e-1] | 2.52e-3 (4D R_V/R_N, m=4) |
| **Q Smooth ETGs (`f_feat < 0.3`)** | 290 | 200 | 0.022 | −0.0225 ± 0.0150 [1.34e-1] | −0.143 ± 0.119 [2.30e-1] | +0.216 ± 0.200 [2.81e-1] | +0.261 ± 0.237 [2.70e-1] | 2.67e-1 (4D R_V/R_N, m=4) |
| **Star-Forming Disks (4D)** | 295 | 212 | 0.015 | −0.0141 ± 0.0072 [4.89e-2] | −0.101 ± 0.064 [1.15e-1] | +0.126 ± 0.124 [3.08e-1] | +0.076 ± 0.137 [5.79e-1] | 1.47e-1 (4D R_V/R_N, m=4) |
| *Control:* Q Group Centrals | 308 | 308 | 0.033 | −0.0065 ± 0.0100 [5.15e-1] | +0.030 ± 0.107 [7.78e-1] | +0.185 ± 0.228 [4.17e-1] | +0.249 ± 0.231 [2.81e-1] | 5.15e-1 (4D R_V/R_N, m=4) |
| *Alt. 5D (no b/a):* Q ALL | 718 | 347 | 0.024 | −0.0273 ± 0.0072 [1.59e-4] | −0.051 ± 0.035 [1.51e-1] | +0.008 ± 0.016 [5.99e-1] | −0.054 ± 0.037 [1.50e-1] | 4.77e-4 (5D, m=4) |
| *Alt. 5D (no b/a):* Q Featured Disks | 189 | 145 | 0.036 | −0.0470 ± 0.0097 [1.38e-6] | −0.031 ± 0.050 [5.33e-1] | −0.052 ± 0.034 [1.22e-1] | −0.219 ± 0.064 [5.64e-4] | 5.50e-6 / 1.13e-3 (m=4) |
| *Alt. 5D (no b/a):* SF Disks | 264 | 201 | 0.032 | −0.0155 ± 0.0065 [1.73e-2] | +0.012 ± 0.023 [5.92e-1] | −0.030 ± 0.022 [1.66e-1] | −0.132 ± 0.055 [1.71e-2] | 1.73e-2 (5D, m=4) |
| *SDSS legacy (DR18):* Q ALL | 513 | 217 | 0.024 | R_50,g/R_50,i −0.0251 [3.90e-3; p_H=0.012] | fracDeV_r −0.0563 [1.03e-4; p_H=4.14e-4] | R_50,i +0.134 kpc [0.014; p_H=0.029] | R_50,g +0.030 kpc [0.662] | SDSS family (m=4) |

### Group-finder-independent cylindrical `N_cyl` verification (`R_p < 1 h⁻¹ Mpc`, `|Δv| < 1000 km/s`; CR1 halo-clustered OLS)

| Population (DESI spec `z < 0.30`) | N | R_VIS/R_NIR `β` (`t_CR1`, `p_CR1`) | n_VIS `β` (`t_CR1`, `p_CR1`) | R_NIR kpc `β` (`t_CR1`, `p_CR1`) |
|---|---:|---|---|---|
| **Quiescent ALL** | 4,002 | −0.0153 ± 0.0033 (−4.62, 3.97e-6) | −0.0930 ± 0.0254 (−3.66, 2.53e-4) | +0.155 ± 0.041 (+3.82, 1.36e-4) |
| **Quenched Featured Disks** | 1,558 | −0.0212 ± 0.0063 (−3.38, 7.52e-4) | −0.1089 ± 0.0362 (−3.00, 2.71e-3) | +0.152 ± 0.050 (+3.07, 2.20e-3) |
| **Star-Forming Disks** | 4,328 | −0.0020 ± 0.0020 (−0.99, 0.320) | −0.0106 ± 0.0119 (−0.90, 0.370) | +0.032 ± 0.028 (+1.13, 0.258) |

### Projected `R_p / R_200m` radial profile and multi-member halo-mass trend (`10.0 ≤ log M_* < 11.0`, `0.02 < z < 0.30`)

| Regime / Bin | N | N_halo | Median R_VIS / R_NIR ± SE_halo | Median n_VIS | Median R_NIR (kpc) | Mean log M_* |
|---|---:|---:|---:|---:|---:|---:|
| Q Featured Disk Sat: `R_p / R_200m ∈ [0.00, 0.25)` | 90 | 80 | 1.1724 ± 0.0107 | 2.35 | 4.07 | 10.525 |
| Q Featured Disk Sat: `R_p / R_200m ∈ [0.25, 0.50)` | 108 | 90 | 1.1726 ± 0.0101 | 2.01 | 4.24 | 10.556 |
| Q Featured Disk Sat: `R_p / R_200m ∈ [0.50, 1.00)` | 140 | 103 | 1.2027 ± 0.0136 | 2.39 | 3.77 | 10.528 |
| *Ref:* Q Featured Disk Singleton Central (`N_sat = 0`) | 712 | 712 | 1.2317 ± 0.0051 | 2.43 | 4.27 | 10.622 |
| Q ALL Poor Group Sat (`12.0–13.0`, multi-member) | 289 | 276 | 1.2149 ± 0.0079 | 3.27 | 2.87 | 10.431 |
| Q ALL Rich Group Sat (`13.0–13.8`, multi-member) | 491 | 310 | 1.1904 ± 0.0062 | 3.14 | 3.61 | 10.526 |
| Q ALL Cluster Sat (`≥ 13.8`, multi-member) | 363 | 81 | 1.1831 ± 0.0070 | 3.17 | 3.54 | 10.521 |
| *Ref:* Q ALL Catalogue Singleton (`N_sat = 0`) | 1,868 | 1,868 | 1.2229 ± 0.0035 | 3.57 | 3.71 | 10.585 |
| *Ref:* Q ALL Group Central (`N_sat ≥ 1`) | 234 | 234 | 1.2051 ± 0.0102 | 3.88 | 4.31 | 10.701 |

### Zoobot strong-bar vote fraction `f_bar,strong` across stellar mass (`N = 4,745` DESI-spec non-edge-on disks)

| Stellar Mass `log₁₀(M_* / M☉)` | N_SF | SF f_bar,strong (%) | N_Q | Q f_bar,strong (%) | Δ (Q − SF, pp) | MW p |
|---|---:|---:|---:|---:|---:|---:|
| `9.5–10.0` | 1,190 | 13.5 ± 0.5 | 51 | 22.1 ± 3.4 | +8.6 | 1.08e-2 |
| `10.0–10.4` | 1,320 | 11.2 ± 0.4 | 155 | 21.3 ± 1.9 | +10.1 | 3.01e-7 |
| `10.4–10.8` | 1,014 | 13.7 ± 0.5 | 373 | 20.7 ± 1.2 | +7.0 | 3.22e-6 |
| `10.8–11.2` | 317 | 17.3 ± 1.1 | 268 | 22.1 ± 1.4 | +4.8 | 7.96e-2 |
| `11.2–11.5` | 21 | 14.6 ± 3.9 | 36 | 11.6 ± 2.2 | −3.0 | 6.85e-1 |

### Illustrative DESI-spectroscopic (`Z_ASSIGNED_FLAG = 0`) galaxies (full 10-galaxy table in `flagship_galaxies.csv`; singleton nominal SCGF halo masses omitted below)

| Archetype | Euclid `object_id` | DESI `TARGETID` | z_spec | log M_* | log M_200m (nom) | R_p/R_200m | R_VIS/R_NIR | R_NIR (kpc) | n_VIS | f_bar,strong | SDSS R_g/R_i |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Singleton Q featured disk | `1766651503719721847` | `39633505503677624` | 0.1414 | 10.51 | — | — | 1.284 | 4.13 | 3.69 | 0.077 | 1.103 |
| Singleton Q featured disk | `1768473378718234556` | `39633503616237654` | 0.1892 | 10.79 | — | — | 1.447 | 6.64 | 4.99 | 0.626 | 1.304 |
| Cluster-core sat. Q disk | `1774796799714148555` | `39633501699443624` | 0.1533 | 10.69 | 14.01 | 0.252 | 1.103 | 3.50 | 2.18 | 0.122 | 1.110 |
| Cluster-core sat. Q disk | `1804101174703209623` | `39633491754748112` | 0.1581 | 10.30 | 14.35 | 0.101 | 1.128 | 4.71 | 1.91 | 0.672 | 1.135 |
| Strongly barred Q disk | `1913823921646472965` | `39633440647153548` | 0.1019 | 10.44 | — | — | 1.144 | 2.28 | 4.44 | 0.760 | 1.068 |
| Unbarred SF disk | `1901752271637297974` | `39633430077505956` | 0.1800 | 10.54 | — | — | 1.115 | 8.28 | 0.90 | 0.037 | 1.043 |

## Inferred

1. **Candidate physical pathways (deliberately separated from the observational signal):** Our 4D DESI-spec result—verified completely independently of the DESI SCGF via spectroscopic cylindrical neighbor counts `N_cyl` (`−4.6σ` on `R_VIS/R_NIR`, `−3.7σ` on `n_VIS`, `+3.8σ` on `R_NIR`, strictly null in 4,328 star-forming disks)—shows that quenched featured-disk satellites have larger 4D `R_NIR` relative to `R_VIS` and lower Sérsic indices than catalogue singleton centrals, alongside a projected `R_p / R_200m` gradient. Conditioning additionally on NIR structure (alternative 5D match and full 6D CR1 regression retaining `b/a_NIR`) shows a conditional optical-radius shift at fixed NIR light profile, though this diagnostic does not by itself prove physical optical contraction because single-Sérsic radii measure light rather than resolved stellar mass. Four distinct physical pathways can contribute: (i) bulge–disk ratio differences altering composite single-Sérsic indices and wavelength-dependent radii (Quilley et al. 2026); (ii) radial stellar-age and metallicity gradients; (iii) extended outer-disk dust attenuation suppressing extended VIS light relative to NIR (whereas centrally concentrated dust would increase, not decrease, `R_VIS/R_NIR`); and (iv) hydrodynamic gas stripping/starvation (outside-in optical fading) versus stellar tidal interactions (where tidal stripping removes outer stars while tidal heating redistributes them).
2. **Space-based validation of conditional strong-bar invariance:** The raw `+4.56 ± 1.10 pp` satellite excess in Zoobot strong-bar vote fraction `f_bar,strong` reflects population composition (tripled quiescent fraction plus morphological shifts) and collapses inside a strong `±5 pp` TOST equivalence band (`p = 2.14 × 10⁻⁴`; Dirichlet-propagated `p = 3.74 × 10⁻⁴`) once intrinsic morphology and color are controlled, independently validating Chacón et al. (2026, MNRAS 553, 4, stag2085) at space resolution.

## Confidence

High (computed under strict DESI-spectroscopic filtering, paired-cluster host-halo inference, and group-finder-independent verification). Both co-primary 4D endpoints survive 1:1 matching without replacement and 10,000-iteration paired-cluster host-halo bootstrapping (`p_Holm = 3.59 × 10⁻⁶` for `R_VIS/R_NIR`; `p_Holm = 2.41 × 10⁻⁵` for `n_VIS`); purely spectroscopic cylindrical `N_cyl` confirms all three structural shifts independently of the DESI group finder (`p = 3.97 × 10⁻⁶` on `R_VIS/R_NIR`, `p = 2.53 × 10⁻⁴` on `n_VIS`, `p = 1.36 × 10⁻⁴` on `R_NIR`; null across 4,328 SF disks); `P_SAT ≥ 0.9`, `det_quality_flag = 0`, `1/V_max`-weighted CR1, full-catalog radial fibre checks, 6D CR1 regression retaining `b/a_NIR`, and SDSS legacy imaging (`fracDeV_r p_Holm = 4.14 × 10⁻⁴`, `R_50,g/R_50,i p_Holm = 0.012`) all concur. Conditional strong-bar invariance passes strong `±5 pp` TOST equivalence under both CR1 SEs (`p = 2.14 × 10⁻⁴`) and Dirichlet+halo uncertainty propagation (`p = 3.74 × 10⁻⁴`), with marginal equivalence at `±3 pp` (`p = 0.0494`).

## Left out

- **Non-spectroscopic DESI HNN/photo-z entries (`Z_ASSIGNED_FLAG ∉ {0, −1}`) and `z ≥ 0.30` in primary tests:** Excluded `3,558` non-spectroscopic entries (`1,499` `flag = −3`, `2,059` `n ≥ 1`) and `z ≥ 0.30` from primary inference, while explicitly reporting full-catalog sensitivity checks for both the 4D match (`N = 1,462` pairs) and the projected `R_p / R_200m` radial profile (`N = 490` Q featured disks, `p_CR1 = 3.49 × 10⁻³`) to address BGS fibre incompleteness.
- **3D galaxy–galaxy intrinsic alignments (IA):** Tested across `290,855` 3D spectroscopic pairs with calibrated Euclid `sersic_angle`, but 20-patch sky-jackknife covariance reduced the naive `5.7σ` pair-count significance to `1.1–2.0σ`; dropped rather than overstating significance.
- **DESIVAST VoidFinder membership:** Excluded due to Y1 mask boundary below `Dec ~ 60°` over the Euclid DR1-Foundation NGC overlap (`Dec 63.7°–74.9°`); replaced by strict-spec `d₅,spec` and group-finder-independent cylindrical `N_cyl` computed from all `1,792,376` genuine-spectroscopy BGS galaxies.

## Open questions

1. **Resolved stellar-mass vs. light profiles:** Two-component bulge+disk multi-band Euclid VIS/Y/J/H photometry paired with IFU spectroscopy (MaNGA, Hector) is needed to decouple bulge–disk ratio shifts, radial stellar-age gradients, extended dust attenuation, and mass-profile redistribution.
2. **Calibration of Zoobot strong-bar vote fractions:** Image-injection simulations and expert labels across redshift and surface brightness are needed to map Dirichlet vote fractions `f_bar,strong` onto calibrated physical bar fractions.
3. **Full Euclid DR1 (mid-2027) and DR2 × DESI DR2:** Expanding from DR1-Foundation (~1,900 deg²) to the full northern overlap will enlarge the spectroscopic sample by ~10× and allow direct `Hα`/`D_n 4000` quenching-timescale binning.

## Reproduce

- **Offline verification (`< 1 s`):**
  ```bash
  python3 findings/code/euclid-dr1-desi-quenching-pathways/analyze.py --verify
  ```
- **Full end-to-end public-archive rebuild (~3 min) and paper compilation:**
  ```bash
  python3 findings/code/euclid-dr1-desi-quenching-pathways/fetch_catalogs.py --out-dir ./euclid_desi_cache
  python3 findings/code/euclid-dr1-desi-quenching-pathways/analyze.py --input ./euclid_desi_cache/euclid_desi_sdss_master.csv
  python3 findings/code/euclid-dr1-desi-quenching-pathways/make_figures.py
  pdflatex -interaction=nonstopmode -output-directory=findings/code/euclid-dr1-desi-quenching-pathways findings/code/euclid-dr1-desi-quenching-pathways/paper.tex
  ```

## Corrections

- 2026-12-13: Initial draft.
- 2026-12-13: First-pass methodological refinement (Euclid DR1-Foundation identification, genuine-spec `z < 0.30` filtering, Planck 2018 `R_200m`, 1:1 without-replacement matching, 10k halo-clustered bootstrap, `Sat × Qui` interactions, full-morphology bar TOST).
- 2026-12-13: Second-pass audit refinement — reconciled exact `bgs-groups-dr1-v1.0.fits` `Z_ASSIGNED_FLAG` histogram (documenting `flag = −3` FITS code vs. web-table typo and `0` SDSS `−1` rows in this footprint), verified FastSpecFit `LOGMSTAR` `solMass` units and `⁰·¹(g−r)`/`QUIESCENT` correlation (`r = 0.776`), added 100% group-finder-independent spectroscopic cylindrical `N_cyl` verification (`p = 3.97 × 10⁻⁶` on `R_VIS/R_NIR`, null in 4,328 SF disks), `P_SAT ≥ 0.8/0.9`, `det_quality_flag = 0`, `1/V_max`-weighted, full-catalog radial fibre-incompleteness, 6D CR1 regression retaining `b/a_NIR`, and Zoobot Dirichlet uncertainty propagation (`p_TOST(±5 pp) = 3.74 × 10⁻⁴`); explicitly defined paired-cluster Wald `p_halo`, within-pair `Δ_med`/`Δ_mean`, enumerated Holm families (`m = 2, 4, 4, 4, 6`), and 90% TOST CIs; standardized terminology (Sérsic index, non-edge-on disks, catalogue singleton centrals, projected `R_p/R_200m`, strong-bar vote fractions) and updated Williams et al. (2026), Quilley et al. (2026), Chacón et al. (2026), and Euclid DR1 MER citations.
