---
id: euclid-dr1-desi-quenching-pathways
name: Euclid DR1-Foundation × DESI DR1 Multiwavelength Structure & Conditional Bar Incidence
batch_count: 16437
short_description: "Euclid DR1-Foundation×DESI DR1 galaxies show radial VIS/NIR size-ratio gradients & conditional bar invariance"
subtitle: 16,437 Euclid DR1-Foundation × DESI DR1 BGS galaxies (12,879 genuine spec; 8,835 z < 0.30 clean) · 10k halo-clustered bootstrap · 4,745 face-on disks · 513 SDSS DR18 pairs
claim: Across 16,437 Euclid DR1-Foundation (0.16″ VIS + NISP YJH single-Sérsic profiles and Zoobot vote fractions) × DESI DR1 BGS galaxies—anchored strictly on genuine spectroscopic redshifts (Z_ASSIGNED_FLAG ∈ {0, −1}, z < 0.30, N = 8,835), exact Planck 2018 R_200m, 1:1 caliper matching without replacement (max |SMD| ≤ 0.036), and 10,000-iteration host-halo-clustered bootstraps—quiescent satellites in M_200m ≥ 10¹³ M☉/h halos (N = 868 pairs, 385 halos) show smaller R_VIS/R_NIR (1.1844 vs. 1.2186, Δ_med = −0.0311 ± 0.0065, p_halo = 1.80e-6), lower VIS Sérsic concentration (Δ_mean n_VIS = −0.285 ± 0.067, p_halo = 2.41e-5; formal Sat × Qui interaction β₃ = −0.215, p_CR1 = 4.83e-3), and larger NIR single-Sérsic radii (Δ_mean R_NIR = +0.324 ± 0.095 kpc, p_halo = 6.95e-4) than isolated centrals, concentrated in quenched featured disks (f_feat > 0.5) where fixing R_NIR and n_NIR in 5D matching exposes a residual optical contraction (Δ_mean R_VIS = −0.219 ± 0.064 kpc, p_halo = 5.64e-4; Δ_med R_VIS/R_NIR = −0.0470, p_Holm = 5.50e-6), with a positive within-halo r_p/R_200m radial gradient (Spearman p = 1.26e-3, CR1 slope p = 2.12e-3; star-forming null p = 0.64) and independent SDSS DR18 confirmation (N = 513 pairs, R_50,g/R_50,i p_halo = 3.90e-3, fracDeV_r p_halo = 1.03e-4). Independently, across 4,745 strict-spec face-on disks, an unadjusted +4.56 ± 1.10 pp satellite excess in Zoobot strong-bar vote fraction (p_CR1 = 3.49e-5) collapses to +1.24 ± 1.07 pp (p_CR1 = 0.247; TOST equivalence within ±5 pp at p = 2.14e-4 and ±3 pp at p = 0.049) after full-morphology, surface-brightness, color, and quiescence conditioning, confirming conditional bar invariance at 0.16″ space resolution.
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
- label: primary size-ratio
  value: Δ(R_VIS/R_NIR) = −0.0311 (p = 1.8e-6)
  dim: 868 strict-spec pairs (385 halos, 1:1 w/o repl., max |SMD|=0.012)
- label: 5D residual ΔR_VIS
  value: −0.219 ± 0.064 kpc (p = 5.6e-4)
  dim: 189 5D NIR-matched Q featured disks · Δ(R_V/R_N) = −0.0470 (p_Holm=5.5e-6)
- label: Sat × Qui interaction
  value: n_VIS β₃ = −0.215 (p = 4.8e-3)
  dim: CR1 halo-clustered · Q featured-disk R_V/R_N β₃ = −0.0312 (p=0.024)
- label: radial r_p/R_200m
  value: 1.172 → 1.203 → 1.232 field
  dim: Q featured disks within-sat CR1 p = 2.1e-3 (SF flat p = 0.64)
- label: SDSS DR18 check
  value: R_50,g/R_50,i p = 3.9e-3 · fracDeV 1.0e-4
  dim: 513 strict-spec pairs (217 halos) · R_50,i +0.134 kpc, R_50,g null
- label: bar TOST invariance
  value: +4.56 pp raw → +1.24 pp adj (p=0.25)
  dim: 4,745 disks · full morph+color ctrl · TOST ±5 pp p=2.1e-4, ±3 pp p=0.049
viewer_data:
  export_pill: 'Euclid DR1-Foundation × DESI DR1 strict-spec: radial R_VIS/R_NIR gradient (p = 1.3e-3), 5D ΔR_VIS contraction (−0.22 kpc), & bar TOST invariance'
  plot:
    mode: scatter
    x_label: Exact Halo-Centric Radius r_p / R_200m (M_200m ≥ 10¹³ M☉/h; Field = 1.25)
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
      text: Isolated Q featured-disk ref (1.232)
      align: left
      color: '#c2410c'
    - x: 0.52
      y: 1.139
      text: Star-forming disk null (p = 0.64)
      align: center
      color: '#0284c7'
    - x: 1.25
      y: 1.209
      text: Isolated field centrals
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
    - label: Star-forming disks (radially flat p = 0.64)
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
    label: Compiled 6-page research manuscript (two-column PDF with individual-radius decomposition and synthesis figures)
  - path: findings/code/euclid-dr1-desi-quenching-pathways/paper.tex
    label: Standalone 6-page LaTeX manuscript (builds paper.pdf via pdflatex)
  - path: findings/code/euclid-dr1-desi-quenching-pathways/make_figures.py
    label: Publication vector figure generator (produces fig_radius_decomposition.pdf and fig_quenching_pathways.pdf from results.json)
  - path: findings/code/euclid-dr1-desi-quenching-pathways/fetch_catalogs.py
    label: End-to-end ESA Euclid DR1-Foundation TAP + DESI DR1 BGS Groups (with Z_ASSIGNED_FLAG & strict d5_spec) + SDSS DR18 fetcher
  - path: findings/code/euclid-dr1-desi-quenching-pathways/analyze.py
    label: Single-source-of-truth strict-spec 1:1 without-replacement matching, 10k halo-clustered bootstrap, CR1 interaction, Holm & TOST script
  - path: findings/code/euclid-dr1-desi-quenching-pathways/results.json
    label: Exact computed outputs, covariate SMD/VR balance diagnostics, and 10,000-iteration host-halo-clustered confidence intervals
  - path: findings/code/euclid-dr1-desi-quenching-pathways/flagship_galaxies.csv
    label: Ten verified strictly spectroscopic (Z_ASSIGNED_FLAG = 0) benchmark galaxies across all four regimes
  - path: findings/code/euclid-dr1-desi-quenching-pathways/README.md
    label: Companion directory guide and full public-archive reproduction instructions
  repo: null
  data_inputs: Public ESA Euclid DR1-Foundation TAP (dr1.mosaic_product, dr1.mer_catalogue_wide_survey, dr1.mer_morphology_wide_survey; released 2026-11-12), DESI DR1 Bright Galaxy Survey Group Catalog v1.0 (bgs-groups-dr1-v1.0.fits, 2,229,741 objects / 1,792,376 genuine spectroscopic redshifts), and SDSS DR18 SkyServer (Galaxy table).
credit:
  observed_by: ESA Euclid Mission (DR1-Foundation VIS + NISP), Dark Energy Spectroscopic Instrument (DESI DR1), Sloan Digital Sky Survey (SDSS DR18)
  measured_by: ESA Euclid SGS MER/Zoobot morphology pipeline, DESI DR1 BGS Groups team, SDSS DR18 photometric pipeline
  found_by: Jerry Jiaheng Chen (@CubeJerry)
data:
  survey: ESA Euclid DR1-Foundation Wide Survey, DESI DR1 Bright Galaxy Survey, SDSS DR18
  release: Euclid DR1-Foundation (Nov 2026), DESI DR1 (2025), SDSS DR18
  usage_rules: Public archive catalogs only; no proprietary pixels or embargoed data products.
known_check:
  date: '2026-12-13'
  sources:
  - arXiv search ("Euclid" AND "DESI" morphology / quenching / bars / Sersic / satellite)
  - Quilley et al. (2026, A&A) — Euclid Q1 VIS/NISP Sérsic radius ratios vs. Sérsic index, magnitude, and redshift (no DESI spectroscopic halo/radial environmental conditioning)
  - Euclid Collaboration (2026, arXiv:2610.08999) — Euclid Q1 photo-z quenching study (63 deg², no DESI spectroscopic halos or R_VIS/R_NIR radial profiles)
  - Chacón, Cervantes Sodi & Jaffé (2026, MNRAS, Dec 2026) — ground-based SDSS bar likelihood conditional on stellar mass, morphology, and environment (this work provides an independent 0.16″ space-based Euclid DR1-Foundation × DESI DR1 validation with full-morphology controls and TOST equivalence bounds)
  - All 751 existing Skydex entries (zero prior Euclid DR1-Foundation × DESI DR1 cross-survey entries)
  result: No prior Euclid DR1-Foundation × DESI DR1 spectroscopic halo-clustered study of conditional optical-to-NIR structural gradients, 5D NIR-controlled residual R_VIS contraction, or 0.16″ space-based TOST-bounded conditional bar invariance found as of 2026-12-13.
reported_to: not yet
---

## Evidence

We cross-matched the North Galactic Cap wide-survey overlap between ESA **Euclid DR1-Foundation** (released 12 November 2026, ~1,900 deg²; `dr1.mer_catalogue_wide_survey` joined to `dr1.mer_morphology_wide_survey`, providing 0.16″ VIS optical and NISP YJH near-infrared single-Sérsic light-profile fits and Zoobot Dirichlet vote fractions) and the **DESI DR1 Bright Galaxy Survey** group catalog (`bgs-groups-dr1-v1.0.fits`, 2,229,741 objects, of which 1,792,376 / 80.4% have genuine spectroscopy with `Z_ASSIGNED_FLAG ∈ {0, −1}`). Across 51 occupied sky tiles (`RA ∈ [133.0°, 195.3°]`, `Dec ∈ [63.7°, 74.9°]`), we recover **16,437** matches (`median sep = 0.041″`, 95th percentile `0.267″`, 99.8% Zoobot completeness), of which **12,879 (78.4%)** carry genuine DESI spectroscopy (`Z_ASSIGNED_FLAG = 0`), plus **8,032** independent **SDSS DR18** cross-matches (`4,584` within our primary spectroscopic sample).

Because DESI BGS Hybrid Nearest Neighbor (HNN) redshift assignments have ~50% per-object accuracy and DESI group properties become less reliable above `z = 0.30`, **all primary analyses restrict strictly to genuine spectroscopy (`Z_ASSIGNED_FLAG ∈ {0, −1}`) and `0.01 < z < 0.30`** (`N = 8,835` structural clean; `N = 4,745` face-on featured disks), with 3D fifth-nearest-neighbor distance `d₅,spec` computed exclusively against the 1,792,376 genuine-spectroscopy DESI galaxies, exact Planck 2018 cosmological `R_200m` (`Ω_m = 0.315192`, `R_200m,comov = 0.2390 (M_200m / 10¹² M☉ h⁻¹)^(1/3) h⁻¹ Mpc`), **1:1 nearest-neighbor caliper matching without replacement** (`max |SMD| ≤ 0.036`, variance ratios `0.97–1.06`), **10,000-iteration host-halo-clustered bootstraps** (resampling entire `IGRP` halos), Cameron–Miller CR1 halo-clustered OLS SEs, and Holm–Bonferroni correction across secondary test families.

### Primary Finding 1: Environmental Signatures in Multiwavelength Galaxy Structure

1. **4D-matched strict-spec divergence (`N = 868` quiescent pairs across `385` host halos; `max |SMD| = 0.0123`):** Comparing massive-halo satellites (`M_200m ≥ 10¹³ M☉/h`) against isolated centrals (`N_sat = 0`) matched on `(log M_*, z, g−r, b/a_NIR)` without replacement establishes both pre-declared primary endpoints:
   - **Smaller optical-to-NIR effective-radius ratio:** `R_VIS / R_NIR = 1.1844` (Sat) vs. `1.2186` (Iso); `Δ_med = −0.0311 ± 0.0065` (**`z_halo = −4.78, p_halo = 1.80 × 10⁻⁶`**; `Δ_mean = −0.0354 ± 0.0088, p_halo = 5.24 × 10⁻⁵`).
   - **Lower VIS single-Sérsic concentration:** `n_VIS = 3.226` vs. `3.626`; `Δ_mean = −0.285 ± 0.067` (**`z_halo = −4.22, p_halo = 2.41 × 10⁻⁵`**; `Δ_med = −0.210 ± 0.086, p_halo = 0.014`).
   - **Individual-radius decomposition (`R_VIS` vs. `R_NIR`):** In the 4D match, satellites have significantly larger NIR single-Sérsic effective radii (`Δ_mean R_NIR = +0.324 ± 0.095 kpc, p_halo = 6.95 × 10⁻⁴`; medians `3.61` vs. `3.25 kpc`), while `R_VIS` shows a smaller marginal shift (`Δ_mean = +0.229 ± 0.122 kpc, p_halo = 0.060`). Full-catalog sensitivity checks (`N = 1,462` pairs, `575` halos, all flags, `z < 0.35`) reproduce the same shifts (`Δ_med(R_VIS/R_NIR) = −0.0330, p_halo = 4.10 × 10⁻⁹`; `Δ_mean n_VIS = −0.219, p_halo = 5.55 × 10⁻⁵`).
2. **Morphological localization in quenched featured disks (`f_feat > 0.5`) & null controls:**
   - **Quenched featured disks (`N = 285` pairs, `188` halos):** `Δ_med(R_VIS/R_NIR) = −0.0444 ± 0.0130` (`p_halo = 6.29 × 10⁻⁴`, **`p_Holm = 3.15 × 10⁻³`**), `Δ_mean n_VIS = −0.264 ± 0.087` (`p_Holm = 0.010`), `Δ_mean n_NIR = −0.314 ± 0.108` (`p_halo = 3.47 × 10⁻³`), and `Δ_mean R_NIR = +0.381 ± 0.125 kpc` (`p_halo = 2.27 × 10⁻³`; `Δ_mean R_VIS = +0.179 ± 0.149 kpc, p_halo = 0.23`).
   - **Quenched smooth ETGs (`f_feat < 0.3`, `N = 290` pairs, `200` halos):** Insignificant under halo clustering (`Δ_med(R_VIS/R_NIR) = −0.0225 ± 0.0150, p_halo = 0.134, p_Holm = 0.267`; `Δ_mean R_NIR p_halo = 0.28`).
   - **Quenched group centrals (`N_sat ≥ 1`, `N = 308` pairs, `308` halos):** Strictly null in both `R_VIS / R_NIR` (`Δ_med = −0.0065 ± 0.0100, p_halo = 0.515`) and `n_VIS` (`Δ_mean = +0.030 ± 0.107, p_halo = 0.778`), confirming the structural difference is specific to satellites rather than host halo mass alone.
3. **5D NIR-controlled matching exposes genuine residual optical (`R_VIS`) contraction:** Matching simultaneously on `(log M_*, z, log R_NIR [″], n_NIR, g−r)` without replacement removes NIR denominator differences (`R_NIR` matched at `4.01` vs. `4.14 kpc, p_halo = 0.274`). In **5D-matched quenched featured disks (`N = 189` pairs, `145` halos, `max |SMD| = 0.0355`)**, satellites still exhibit a highly significant **optical radius contraction**: `R_VIS = 4.83` vs. `5.01 kpc`, **`Δ_mean = −0.219 ± 0.064 kpc` (`z_halo = −3.45, p_halo = 5.64 × 10⁻⁴, p_Holm = 1.13 × 10⁻³`)** and `Δ_med = −0.146 ± 0.044 kpc` (`p_halo = 8.83 × 10⁻⁴`), yielding **`Δ_med(R_VIS/R_NIR) = −0.0470 ± 0.0097` (`z_halo = −4.83, p_halo = 1.38 × 10⁻⁶, p_Holm = 5.50 × 10⁻⁶`)**.
4. **Formal `Satellite × Quiescent` interaction test (`β₃`, CR1 halo-clustered SEs):** Because star-forming disk satellites already show a mild `R_VIS / R_NIR` shift (`4D Δ_med = −0.0141 ± 0.0072, p_halo = 0.049, p_Holm = 0.147`), we fit formal interaction models (`N = 7,532`, `6,638` halos):
   - **`n_VIS`:** Satellite effect in star-forming galaxies is null (`β₁ = +0.031 ± 0.053, p_CR1 = 0.557`), while **`Sat × Qui` `β₃ = −0.215 ± 0.076` (`t_CR1 = −2.82, p_CR1 = 4.83 × 10⁻³`)** (and `−0.239 ± 0.095, p_CR1 = 0.0119` inside featured disks) — establishing that the Sérsic concentration split turns on upon quenching.
   - **`R_VIS / R_NIR`:** Inside featured disks (`N = 5,121`, `4,755` halos), the shift begins mildly in star-forming satellites (`β₁ = −0.0163 ± 0.0075, p_CR1 = 0.030`) and deepens significantly upon quenching (**`β₃ = −0.0312 ± 0.0137, t_CR1 = −2.27, p_CR1 = 0.0235`**). Pooled across all morphologies including smooth ETGs, `β₃ = −0.0116 ± 0.0104` (`p_CR1 = 0.268`).
5. **Within-satellite exact `r_p / R_200m` radial gradient and multi-member halo-mass slope (`10.0 ≤ log M_* < 11.0`, `0.02 < z < 0.30`):**
   - **Within-halo radial profile (`< R_200m`, `M_200m ≥ 10¹³ M☉/h`):** Quenched featured disks (`N = 338`, `213` halos) rise from `1.1724 ± 0.0107` (`< 0.25 R_200m`) and `1.1726 ± 0.0101` (`0.25–0.50`) to `1.2027 ± 0.0136` (`0.50–1.00`) and `1.2317 ± 0.0051` (isolated central ref): within-satellite Spearman **`ρ = +0.1747, p = 1.26 × 10⁻³`** and CR1 OLS slope on `log₁₀(r_p/R_200m)` controlling for `log M_*` and `z` is **`β = +0.0750 ± 0.0241` (`t_CR1 = +3.11, p_CR1 = 2.12 × 10⁻³`)**. All quenched satellites (`N = 854`, `391` halos) show `ρ = +0.1030, p = 2.58 × 10⁻³`, while star-forming disk satellites (`N = 228`, `182` halos) remain flat (`ρ = −0.0309, p = 0.643`; CR1 `p = 0.383`).
   - **Within-satellite halo-mass slope (excluding `N_sat = 0` singletons whose DESI halo masses are less constrained):** Across multi-member satellite-hosting halos (`M_200m ≥ 10¹² M☉/h`, `N = 1,143`), `R_VIS / R_NIR` declines from `1.2149 ± 0.0079` (poor groups `12–13`) → `1.1904 ± 0.0062` (rich groups `13–13.8`) → `1.1831 ± 0.0070` (clusters `≥ 13.8`), CR1 slope **`β = −0.0270 ± 0.0084` per dex (`t_CR1 = −3.21, p_CR1 = 1.40 × 10⁻³`)**.
6. **PSF/size checks, disjoint splits, and independent SDSS DR18 confirmation:** Large well-resolved galaxies (`R_NIR > 1.0″`, `>2×` NISP PSF) retain the shift (`Δ = −0.0230 ± 0.0074, p_halo = 1.98 × 10⁻³`, 292 satellite halos); 5/6 disjoint sky/redshift/mass splits pass Holm–Bonferroni significance individually (`p_Holm ≤ 0.014`), and the small Sky East tile (`N = 45`) shares the same sign (`−0.052 ± 0.044`). Independent ground-based **SDSS DR18** photometry (`N = 513` strict-spec pairs, `217` halos, zero Euclid pixels) confirms lower `R_50,g / R_50,i` (`Δ_mean = −0.0251 ± 0.0087, p_halo = 3.90 × 10⁻³`, Wilcoxon `p = 2.62 × 10⁻³`), lower `fracDeV_r` (`Δ_mean = −0.0563 ± 0.0145, p_halo = 1.03 × 10⁻⁴`), and larger red Petrosian radius `R_50,i` (`Δ_mean = +0.134 ± 0.055 kpc, p_halo = 0.014`) with unchanged `R_50,g` (`+0.030 ± 0.068 kpc, p_halo = 0.66`).

### Primary Finding 2: Independent Space-Based Validation of Conditional Bar Invariance

Across **4,745 strict-spectroscopic face-on featured disks** (`4,437` host halos, `z < 0.30`), we explicitly demonstrate the Simpson's-paradox structure behind raw environmental bar trends and validate Chacón, Cervantes Sodi & Jaffé (2026) at 0.16″ space resolution:
- **Unadjusted environmental association (`Sat M_200m ≥ 10¹³` vs. `Iso`, `N = 4,163`):** Satellites show Zoobot strong-bar vote fraction `f_bar,strong = 18.41%` vs. `13.85%` in isolated centrals — a raw **`+4.56 ± 1.10 pp` excess (`t_CR1 = +4.14, p_CR1 = 3.49 × 10⁻⁵`)**, accompanied by a 3× jump in quiescent fraction (`14.2% → 43.4%`).
- **Full-morphology adjusted model & TOST equivalence:** Controlling simultaneously for bulge prominence (`f_bnone`, `f_bdom`), spiral structure (`f_spir`), optical/NIR Sérsic indices (`n_VIS, n_NIR`), angular Kron size (`log R_Kron`), VIS surface brightness (`μ_VIS`), axis ratio (`b/a_NIR`), color (`g−r`), quiescence, `log M_*`, `z`, and strict-spec `log d₅,spec` collapses the satellite effect to **`+1.24 ± 1.07 pp` (`t_CR1 = +1.16, p_CR1 = 0.247`)**, passing **TOST equivalence** within `±5 pp` (**`p_TOST = 2.14 × 10⁻⁴`**) and `±3 pp` (`p_TOST = 0.0494`). Across all 4,745 disks, the all-satellite effect is `+1.43 ± 0.77 pp` (`p_CR1 = 0.062`; TOST `±5 pp p = 2.02 × 10⁻⁶`, `±3 pp p = 0.022`) and `log d₅,spec` is null (`t_CR1 = −1.22, p_CR1 = 0.223`).
- **Joint morphology and color/quenching predictors:** Consistent with Chacón et al. (2026), intrinsic morphology and surface brightness strongly predict `f_bar,strong` (`f_bnone t_CR1 = +7.72`, `log R_Kron −7.09`, `μ_VIS +6.16`, `f_bdom +5.28`, `f_spir +5.20`), while rest-frame color (`g−r`: **`t_CR1 = +6.06, p = 1.44 × 10⁻⁹`**; independent SDSS `u−r` across `N = 2,459` disks: `ρ = +0.122, p = 1.38 × 10⁻⁹`) and quiescence (`t_CR1 = +2.72, p = 6.52 × 10⁻³`) retain strong independent associations even within narrow bulge and spiral strata (`moderate/dominant bulge`: `g−r t_CR1 = +6.23, p = 5.24 × 10⁻¹⁰`; `strong spirals`: `t_CR1 = +3.95, p = 7.82 × 10⁻⁵`; `weak/no spirals`: `t_CR1 = +4.98, p = 8.16 × 10⁻⁷`), with satellite status null in every stratum (`p_CR1 ≥ 0.078`).

## Measured

### Strict-spec 1:1 without-replacement matched comparisons (10,000-iteration host-halo-clustered bootstrap)

| Population / Control | N_pair | N_halo | max \|SMD\| | Δ_med(R_VIS/R_NIR) [p_halo] | Δ_mean n_VIS [p_halo] | Δ_mean R_NIR kpc [p_halo] | Δ_mean R_VIS kpc [p_halo] | p_Holm |
|---|---:|---:|---:|---|---|---|---|---|
| **Quiescent ALL (4D, primary)** | 868 | 385 | 0.012 | −0.0311 ± 0.0065 [1.80e-6] | −0.285 ± 0.067 [2.41e-5] | +0.324 ± 0.095 [6.95e-4] | +0.229 ± 0.122 [6.00e-2] | Primary |
| **Q Featured Disks (`f_feat > 0.5`)** | 285 | 188 | 0.022 | −0.0444 ± 0.0130 [6.29e-4] | −0.264 ± 0.087 [2.52e-3] | +0.381 ± 0.125 [2.27e-3] | +0.179 ± 0.149 [2.30e-1] | 3.15e-3 |
| **Q Smooth ETGs (`f_feat < 0.3`)** | 290 | 200 | 0.022 | −0.0225 ± 0.0150 [1.34e-1] | −0.143 ± 0.119 [2.30e-1] | +0.216 ± 0.200 [2.81e-1] | +0.261 ± 0.237 [2.70e-1] | 2.67e-1 |
| **Star-Forming Disks (4D)** | 295 | 212 | 0.015 | −0.0141 ± 0.0072 [4.89e-2] | −0.101 ± 0.064 [1.15e-1] | +0.126 ± 0.124 [3.08e-1] | +0.076 ± 0.137 [5.79e-1] | 1.47e-1 |
| *Control:* Q Group Centrals | 308 | 308 | 0.033 | −0.0065 ± 0.0100 [5.15e-1] | +0.030 ± 0.107 [7.78e-1] | +0.185 ± 0.228 [4.17e-1] | +0.249 ± 0.231 [2.81e-1] | 5.15e-1 |
| *5D NIR-ctrl:* Q ALL | 718 | 347 | 0.024 | −0.0273 ± 0.0072 [1.59e-4] | −0.051 ± 0.035 [1.51e-1] | +0.008 ± 0.016 [5.99e-1] | −0.054 ± 0.037 [1.50e-1] | 4.77e-4 |
| *5D NIR-ctrl:* Q Featured Disks | 189 | 145 | 0.036 | −0.0470 ± 0.0097 [1.38e-6] | −0.031 ± 0.050 [5.33e-1] | −0.052 ± 0.034 [1.22e-1] | −0.219 ± 0.064 [5.64e-4] | 5.50e-6 |
| *5D NIR-ctrl:* SF Disks | 264 | 201 | 0.032 | −0.0155 ± 0.0065 [1.73e-2] | +0.012 ± 0.023 [5.92e-1] | −0.030 ± 0.022 [1.66e-1] | −0.132 ± 0.055 [1.71e-2] | 1.73e-2 |
| *SDSS DR18 (indep.):* Q ALL | 513 | 217 | 0.024 | R_50,g/R_50,i Δ_mean = −0.0251 [3.90e-3] | fracDeV_r −0.0563 [1.03e-4] | R_50,i +0.134 kpc [1.44e-2] | R_50,g +0.030 kpc [6.62e-1] | — |

### Exact `r_p / R_200m` radial profile and satellite-hosting halo-mass trend (`10.0 ≤ log M_* < 11.0`, `0.02 < z < 0.30`)

| Regime / Bin | N | N_halo | Median R_VIS / R_NIR ± SE_halo | Median n_VIS | Median R_NIR (kpc) | Mean log M_* |
|---|---:|---:|---:|---:|---:|---:|
| Q Featured Disk Sat: `r_p / R_200m ∈ [0.00, 0.25)` | 90 | 80 | 1.1724 ± 0.0107 | 2.35 | 4.07 | 10.525 |
| Q Featured Disk Sat: `r_p / R_200m ∈ [0.25, 0.50)` | 108 | 90 | 1.1726 ± 0.0101 | 2.01 | 4.24 | 10.556 |
| Q Featured Disk Sat: `r_p / R_200m ∈ [0.50, 1.00)` | 140 | 103 | 1.2027 ± 0.0136 | 2.39 | 3.77 | 10.528 |
| *Ref:* Q Featured Disk Isolated Central (`N_sat = 0`) | 712 | 712 | 1.2317 ± 0.0051 | 2.43 | 4.27 | 10.622 |
| Q ALL Poor Group Sat (`12.0–13.0`, multi-member) | 289 | 276 | 1.2149 ± 0.0079 | 3.27 | 2.87 | 10.431 |
| Q ALL Rich Group Sat (`13.0–13.8`, multi-member) | 491 | 310 | 1.1904 ± 0.0062 | 3.14 | 3.61 | 10.526 |
| Q ALL Cluster Sat (`≥ 13.8`, multi-member) | 363 | 81 | 1.1831 ± 0.0070 | 3.17 | 3.54 | 10.521 |
| *Ref:* Q ALL Isolated Singleton (`N_sat = 0`) | 1,868 | 1,868 | 1.2229 ± 0.0035 | 3.57 | 3.71 | 10.585 |
| *Ref:* Q ALL Group Central (`N_sat ≥ 1`) | 234 | 234 | 1.2051 ± 0.0102 | 3.88 | 4.31 | 10.701 |

### Zoobot strong-bar vote fraction `f_bar,strong` across stellar mass (`N = 4,745` strict-spec face-on disks)

| Stellar Mass `log₁₀(M_* / M☉)` | N_SF | SF f_bar,strong (%) | N_Q | Q f_bar,strong (%) | Δ (Q − SF, pp) | MW p |
|---|---:|---:|---:|---:|---:|---:|
| `9.5–10.0` | 1,190 | 13.5 ± 0.5 | 51 | 22.1 ± 3.4 | +8.6 | 1.08e-2 |
| `10.0–10.4` | 1,320 | 11.2 ± 0.4 | 155 | 21.3 ± 1.9 | +10.1 | 3.01e-7 |
| `10.4–10.8` | 1,014 | 13.7 ± 0.5 | 373 | 20.7 ± 1.2 | +7.0 | 3.22e-6 |
| `10.8–11.2` | 317 | 17.3 ± 1.1 | 268 | 22.1 ± 1.4 | +4.8 | 7.96e-2 |
| `11.2–11.5` | 21 | 14.6 ± 3.9 | 36 | 11.6 ± 2.2 | −3.0 | 6.85e-1 |

### Selected strictly spectroscopic (`Z_ASSIGNED_FLAG = 0`) benchmark galaxies (full 10-galaxy table in `flagship_galaxies.csv`)

| Archetype | Euclid `object_id` | DESI `TARGETID` | z_spec | log M_* | log M_200m | r_p/R_200m | R_VIS/R_NIR | R_NIR (kpc) | n_VIS | f_bar,strong | SDSS R_g/R_i |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Isolated Q featured disk | `1766651503719721847` | `39633505503677624` | 0.1414 | 10.51 | 12.14 | — | 1.284 | 4.13 | 3.69 | 0.077 | 1.103 |
| Isolated Q featured disk | `1768473378718234556` | `39633503616237654` | 0.1892 | 10.79 | 12.55 | — | 1.447 | 6.64 | 4.99 | 0.626 | 1.304 |
| Cluster-core sat. Q disk | `1774796799714148555` | `39633501699443624` | 0.1533 | 10.69 | 14.01 | 0.252 | 1.103 | 3.50 | 2.18 | 0.122 | 1.110 |
| Cluster-core sat. Q disk | `1804101174703209623` | `39633491754748112` | 0.1581 | 10.30 | 14.35 | 0.101 | 1.128 | 4.71 | 1.91 | 0.672 | 1.135 |
| Strongly barred Q disk | `1913823921646472965` | `39633440647153548` | 0.1019 | 10.44 | 11.79 | — | 1.144 | 2.28 | 4.44 | 0.760 | 1.068 |
| Unbarred SF disk | `1901752271637297974` | `39633430077505956` | 0.1800 | 10.54 | 12.27 | — | 1.115 | 8.28 | 0.90 | 0.037 | 1.043 |

## Inferred

1. **Candidate physical pathways behind the multiwavelength satellite signature (deliberately separated from the observational discovery):** Because Euclid single-Sérsic parameters trace wavelength-dependent light profiles rather than spatially resolved stellar mass, the observed combination in quenched featured-disk satellites—larger 4D `R_NIR` (`+0.38 kpc`), lower `n_VIS` and `n_NIR` (with significant `Sat × Qui` interaction in `n_VIS`), a radial `r_p / R_200m` gradient in `R_VIS / R_NIR`, and a `−0.22 kpc` residual `R_VIS` contraction once `R_NIR` and `n_NIR` are fixed—can reflect four non-exclusive physical processes: (i) different bulge–disk light ratios altering composite single-Sérsic parameters (Quilley et al. 2026); (ii) radial stellar-age and metallicity gradients differentiating inside-out quenched centrals from environmentally processed satellites; (iii) environmental differences in radial dust attenuation; and (iv) tidal redistribution / outer-disk ram-pressure fading. Decoupling these requires spatially resolved mass-to-light modeling and IFU spectroscopy.
2. **Conditional bar invariance and population-composition confounding:** The raw `+4.56 ± 1.10 pp` satellite excess in Zoobot strong-bar vote fraction is a classic Simpson's-paradox artifact caused by dense halos tripling the quiescent disk fraction (`14.2% → 43.4%`) and shifting intrinsic disk morphology. Once full morphology (`f_bnone, f_bdom, f_spir, n_VIS, n_NIR, log R_Kron, μ_VIS, b/a`) and color/quenching are controlled, any direct environmental bar shift is bounded inside `±3–5 pp` (`p_TOST = 2.14 × 10⁻⁴` at `±5 pp`), independently validating Chacón et al. (2026) at 0.16″ space resolution while confirming that both morphology and internal reddening independently track bar likelihood.

## Confidence

High (computed under strict spectroscopic filtering and host-halo-clustered uncertainty quantification). Both pre-declared primary 4D endpoints survive 1:1 matching without replacement and 10,000-iteration host-halo-clustered bootstrapping at `p_halo = 1.80 × 10⁻⁶` (`R_VIS / R_NIR`, 385 halos) and `p_halo = 2.41 × 10⁻⁵` (`n_VIS`); the 5D NIR-controlled residual `R_VIS` contraction (`p_halo = 5.64 × 10⁻⁴`, `p_Holm = 1.13 × 10⁻³`) and `R_VIS/R_NIR` shift (`p_Holm = 5.50 × 10⁻⁶`), the `Sat × Qui` `n_VIS` interaction (`p_CR1 = 4.83 × 10⁻³`), the within-satellite `r_p / R_200m` gradient (`p_CR1 = 2.12 × 10⁻³`) and multi-member halo-mass slope (`p_CR1 = 1.40 × 10⁻³`), the null quenched group-central control (`p_halo = 0.515`), and independent SDSS DR18 photometry (`R_50,g/R_50,i p_halo = 3.90 × 10⁻³`, `fracDeV_r p_halo = 1.03 × 10⁻⁴`) are mutually consistent. Conditional bar invariance is formally established via CR1 halo-clustered TOST equivalence (`±5 pp p = 2.14 × 10⁻⁴`, `±3 pp p = 0.049`).

## Left out

- **Non-spectroscopic DESI HNN/photo-z assignments and `z ≥ 0.30` in primary tests:** Excluded 3,558 non-spectroscopic HNN/assigned entries (`Z_ASSIGNED_FLAG ∉ {0, −1}`) and high-redshift galaxies above DESI's `z = 0.30` group-reliability ceiling from primary inference (retaining the `N = 13,167` full-catalog sensitivity check in `results.json`, which yields consistent results).
- **3D galaxy–galaxy intrinsic alignments (IA):** Tested across `290,855` 3D spectroscopic pairs with calibrated Euclid `sersic_angle`, but proper 20-patch sky-jackknife errors reduced the naive `5.7σ` pair-count significance to `1.1–2.0σ`; dropped rather than overstating significance.
- **DESIVAST VoidFinder membership:** Excluded due to Y1 mask boundary below `Dec ~ 60°` over the Euclid DR1-Foundation NGC overlap (`Dec 63.7°–74.9°`); replaced by strict-spec 3D `d₅,spec` computed from all 1,792,376 genuine-spectroscopy DESI BGS galaxies.

## Open questions

1. **Resolved stellar-mass vs. light profiles:** Combining two-component bulge+disk multi-band Euclid VIS/Y/J/H photometry with spatially resolved IFU age/metallicity/dust gradients (MaNGA, Hector) is needed to determine how much of the `R_VIS / R_NIR` and 5D `ΔR_VIS` signature reflects stellar-mass redistribution versus age or dust gradients.
2. **Calibration of Zoobot bar vote fractions:** Image-injection simulations and expert-labeled cross-checks across redshift and surface brightness are needed to map Zoobot Dirichlet vote fractions `f_bar,strong` onto calibrated physical bar fractions.
3. **Full Euclid DR1 (mid-2027) and DR2 × DESI DR2:** Expanding from DR1-Foundation (~1,900 deg²) to the full northern overlap will enlarge the spectroscopic sample by ~10× and enable direct `Hα`/`D_n 4000` quenching-timescale binning.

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
- 2026-12-13: Major methodological refinement — identified Euclid DR1-Foundation explicitly; filtered primary sample strictly to genuine DESI spectroscopy (`Z_ASSIGNED_FLAG ∈ {0, −1}`, `z < 0.30`) and strict-spec `d₅,spec`; corrected to exact Planck 2018 cosmological `R_200m` (`0.2390 (M_200m/10¹²)^(1/3) h⁻¹ Mpc`); upgraded to 1:1 caliper matching without replacement with full SMD/VR diagnostics, 10,000-iteration host-halo-clustered bootstrap, CR1 halo-clustered OLS SEs, and Holm–Bonferroni adjustments; decomposed `R_VIS` and `R_NIR` individually (uncovering `−0.219 kpc` residual optical contraction in 5D NIR-matched quenched featured disks); added formal `Satellite × Quiescent` interaction tests; adopted precise terminology (quenched featured disks, single-Sérsic light radii, Zoobot strong-bar vote fractions); added full-morphology bar controls, explicit Simpson decomposition, and TOST equivalence bounds citing Quilley et al. (2026) and Chacón et al. (2026).
