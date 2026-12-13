---
id: gaia-dr4-kirkwood-yarkovsky-spin-shadows
name: Kirkwood-Gap Yarkovsky Spin Shadows
batch_count: 53481
short_description: 53,481 Gaia DR4 asteroid spins trace a Kirkwood-gap sawtooth wave, blindly recovering 5 MMRs and spin coherence
subtitle: 53,481 Gaia DR4 spins · 36,081 pure BG · 13,909 unique multi-survey/ground models · 24,347 NEOWISE diameters
claim: >-
  Across 53,481 AstDyS-matched Gaia DR4 asteroid spin poles (36,081 pure non-family background after removing all
  117 AstDyS families; 22,438 in a 3D super-halo-excised void; spin sense classified strictly from signed
  spin_period, as Gaia DR4 stores positive pole_lat and encodes retrograde rotation via spin_period < 0 with a 180°
  pole_lon shift), diurnal Yarkovsky drift into absorbing dynamical sinks — the inner-edge ν₆ secular resonance and
  the four major Jovian Kirkwood-gap mean-motion resonances (3:1, 5:2, 7:3, 2:1) — imprints a four-period inverted
  spin-dipole sawtooth wave (prograde-rich interior to every opaque sink, retrograde-rich exterior — opposite in
  sign to collisional family V-shapes). Stacking the 3:1, 5:2, 7:3, and 2:1 gaps yields a +25.75 ± 0.89% prograde
  cliff across the pure background (62.62% vs. 36.87%, nominal pooled-proportion +27.82σ, Fisher p = 7.43e-172;
  +28.73% at +23.57σ for zero-flag models; +26.51% at +25.29σ inside the super-halo void), while a
  dependence-preserving 0.04 AU spatial block-permutation test independently rejects random resonance alignment
  (1/2,000 exceedances, p_block = 0.0010). A blind step-detector scan with no resonance positions supplied
  rediscovers 3:1 (+15.1σ), 5:2 (+13.6σ), 7:3 (+12.1σ), 2:1 (+9.2σ), and 8:3 (+5.7σ) within ≤ 0.006 AU — all five
  showing 0/2,000 exceedances (p_MC = 0.0005, null max 4.38σ conditional on an 11-covariate quality-aware smooth
  null with independent draws) — while 7:2, 9:4, and 11:5 return null (−0.42 ± 1.15%, −0.36σ). Unbinned 4-cavity
  MLE gives empirical exponential boundary length λ_s = 0.0434 AU (95% CI: 0.0398–0.0478 AU individual,
  0.0348–0.0552 AU 0.02 AU block-bootstrap; raw Δ2lnL = 1,092.6 vs. flat null; +805.1 over the 11-covariate
  baseline; +205.9 vs. linear ramp), matched to 0.0001 AU by 13,635 independently processed multi-survey models
  incorporating Gaia DR3 photometry (Ďurech & Hanuš 2026: λ_s = 0.0433 AU, +22.99σ) and confirmed in genuinely
  Gaia-independent ground-based controls (zero-Gaia subset N = 484: +3.73σ; pure ATLAS N = 1,075: +2.75σ; 13,909
  unique external BG models across both catalogs with 801 shared). Out-of-fold reference-conditioned asymmetric
  reliability deconvolution (5-fold CV Brier = 0.0677, skill +0.150; s^ref = 90.67%, c^ref = 91.99%) boosts Δ2lnL
  to 1,368.6 (+238.2 vs. linear), recovering A_exp = 0.965 (A_wall = 0.911 in 5:2–7:3), Boltzmann A_B = 0.990, and
  λ_Y = 0.0365 AU. The cliff obeys orbit-averaged |⟨cos ε⟩_Ω| ≈ sin(pole_lat) cos i_p inside quality-matched bins
  (−6.7% → +47.6%; qualitatively unchanged under pole_lat2) and peaks non-monotonically with strictly fitted
  NEOWISE diameter ('D' in FIT_CODE, N = 23,622) at D_peak = 11.39 km (95% CI: 9.34–13.90 km individual,
  5.82–16.97 km 0.02 AU block-bootstrap; Δ2lnL = +29.20 vs. constant λ_s, 0/500 exceedances in a non-nested
  parametric bootstrap, p_boot = 0.0020; stable under 5-pt Gauss-Hermite EIV: 11.27 km). Forward-fitting a
  deterministic Strang-splitting 4-cavity-width finite-age 1D PDE calibration (converged to −0.14 km at doubled
  grid resolution nx = 400) improves the 2D likelihood by Δ2lnL = +9.86 (+10.64 with cavity-width-specific
  g_M(x, L_k)) with zero extra parameters, yielding a transport-model-conditional crossover D_cross = 20.86 km
  (17.30–26.95 km individual, 12.10–28.53 km 0.02 AU block-bootstrap; 19.21–21.97 km drift/width envelope; 16.52 km
  direct single-speed PDE) and effective population-level coherence τ_coh(5 km) = 0.26 [0.15, 0.38] Gyr
  (0.14–0.77 Gyr block-bootstrap; 0.23–0.30 Gyr calibration envelope; up to 0.41 Gyr direct PDE; D²-extrapolated
  τ_coh(1 km) = 6.2–15.0 Myr vs. uncalibrated 23.3–51.6 Myr). Finally, an unfactorized individual-asteroid NEOWISE
  (|⟨cos ε⟩_Ω|/D) boundary-flux proxy reveals a 65.2%–67.9% retrograde asymmetry across the two-sided 3:1 walls
  under equal crossing efficiency.
claim_type: new discovery
status: candidate
kind: asteroid-yarkovsky-spin-shadows
moving: false
discoverer: Jerry Jiaheng Chen (@CubeJerry)
discovered_date: '2026-12-13'
viewer: data-plot
identifiers:
- 'Kirkwood 3:1 MMR (2.502 AU)'
- 'Kirkwood 5:2 MMR (2.825 AU)'
- 'Kirkwood 7:3 MMR (2.958 AU)'
- 'Kirkwood 2:1 MMR (3.278 AU)'
- 'Main Belt nu6 Secular Resonance (2.150 AU)'
summary_rows:
- label: sawtooth cliff
  value: '+25.75 ± 0.89% (nom. +27.8σ)'
  dim: '36,081 pure BG (117 families cut) · block-perm p = 0.0010'
- label: blind recovery
  value: '5 MMRs (global p_MC = 0.0005)'
  dim: '3:1, 5:2, 7:3, 2:1, 8:3 · 0/2,000 exceedances (11-cov null max 4.38σ)'
- label: 4-cavity MLE
  value: 'λ_s = 0.0434 AU (Δ2lnL = 1,093)'
  dim: 'OOF asym deconv Δ2lnL = 1,369 · block CI 0.0348–0.0552 AU · A_B = 0.990'
- label: external checks
  value: 'Ďurech+26: λ_s = 0.0433 AU (+23σ)'
  dim: '13,909 uniq. ext. BG · 0%-Gaia (N=484) +3.7σ · pure ATLAS (N=1,075) +2.8σ'
- label: size coherence
  value: 'D_pk = 11.4 km · D_cross = 20.9 km'
  dim: 'M0 boot 0/500 (p=0.002) · nx=400 conv. −0.14 km · τ_coh(5 km) = 0.26 Gyr'
- label: 3:1 wall flux
  value: '65.2%–67.9% retrograde proxy'
  dim: 'Direct unfactorized Σ(|⟨cos ε⟩_Ω|/D) · D≥5 km & H≤15 walls (ν₆ N/A)'
viewer_data:
  export_pill: '53,481 DR4 spins: Kirkwood sawtooth (nom. +27.8σ, p_block=0.001, D_pk=11.4 km)'
  plot:
    mode: scatter
    x_label: Proper Semi-Major Axis a_p (AU)
    y_label: Prograde Spin Fraction f_pro (%)
    x_log: false
    x_min: 2.13
    x_max: 3.42
    y_min: 12.0
    y_max: 96.0
    y_ref: 50.0
    legend_pos: bottom-right
    highlight_x:
    - 2.825
    - 2.958
    highlight_label: 'PRISTINE CAVITY (5:2 → 7:3)'
    annotations:
    - x: 2.18
      y: 83.0
      text: 'ν₆ edge (71% retro)'
      align: left
      color: '#dc2626'
    - x: 2.502
      y: 91.0
      text: '3:1 (+14.6σ)'
      align: center
      color: '#0f172a'
    - x: 2.825
      y: 91.0
      text: '5:2 (+13.3σ)'
      align: center
      color: '#0f172a'
    - x: 2.958
      y: 86.0
      text: '7:3 (+12.0σ)'
      align: center
      color: '#0f172a'
    - x: 3.278
      y: 91.0
      text: '2:1 (+9.2σ)'
      align: center
      color: '#0f172a'
    series:
    - label: 4-cavity MLE sawtooth (λ_s=0.0434 AU, Δ2lnL=1,093)
      color: '#0284c7'
      style: line
      points:
      - [2.154, 17.62]
      - [2.1805, 32.4]
      - [2.2069, 40.44]
      - [2.2334, 44.84]
      - [2.2598, 47.27]
      - [2.2863, 48.67]
      - [2.3128, 49.58]
      - [2.3392, 50.34]
      - [2.3657, 51.25]
      - [2.3922, 52.65]
      - [2.4186, 55.08]
      - [2.4451, 59.48]
      - [2.4715, 67.52]
      - [2.498, 82.3]
      - [2.506, 17.63]
      - [2.5302, 31.49]
      - [2.5545, 39.44]
      - [2.5787, 44.02]
      - [2.6029, 46.71]
      - [2.6272, 48.35]
      - [2.6514, 49.47]
      - [2.6756, 50.45]
      - [2.6998, 51.57]
      - [2.7241, 53.21]
      - [2.7483, 55.9]
      - [2.7725, 60.48]
      - [2.7968, 68.43]
      - [2.821, 82.29]
      - [2.829, 19.42]
      - [2.8469, 31.26]
      - [2.8647, 39.89]
      - [2.8826, 46.78]
      - [2.9004, 53.14]
      - [2.9183, 60.03]
      - [2.9361, 68.66]
      - [2.954, 80.5]
      - [2.962, 17.63]
      - [2.986, 31.39]
      - [3.01, 39.33]
      - [3.034, 43.93]
      - [3.058, 46.64]
      - [3.082, 48.31]
      - [3.106, 49.46]
      - [3.13, 50.46]
      - [3.154, 51.61]
      - [3.178, 53.28]
      - [3.202, 55.99]
      - [3.226, 60.59]
      - [3.25, 68.53]
      - [3.274, 82.29]
    - label: Gaia DR4 pure background (N=36,081, 117 families cut)
      color: '#0ea5e9'
      style: points
      points:
      - [2.1582, 25.61, 2.57]
      - [2.1879, 30.43, 1.75]
      - [2.2167, 42.78, 1.59]
      - [2.2462, 52.05, 1.3]
      - [2.2746, 51.7, 1.29]
      - [2.305, 49.72, 1.33]
      - [2.3351, 45.09, 1.34]
      - [2.3649, 46.74, 1.44]
      - [2.395, 50.63, 1.45]
      - [2.4242, 55.65, 1.46]
      - [2.4532, 59.88, 1.73]
      - [2.4783, 71.35, 2.44]
      - [2.5233, 27.45, 1.96]
      - [2.5464, 38.48, 1.26]
      - [2.5741, 45.54, 1.32]
      - [2.6051, 44.81, 1.37]
      - [2.6346, 50.69, 1.34]
      - [2.6643, 55.74, 1.43]
      - [2.694, 55.66, 1.52]
      - [2.7265, 47.94, 1.43]
      - [2.7537, 55.95, 1.4]
      - [2.783, 65.02, 1.66]
      - [2.8065, 68.71, 2.7]
      - [2.8477, 28.89, 2.55]
      - [2.8751, 38.14, 2.66]
      - [2.9072, 54.64, 2.92]
      - [2.9362, 64.72, 2.65]
      - [2.97, 29.92, 2.38]
      - [2.9947, 33.13, 1.83]
      - [3.0282, 48.6, 2.03]
      - [3.0555, 43.62, 1.65]
      - [3.0862, 44.44, 1.47]
      - [3.1153, 40.18, 1.36]
      - [3.1464, 47.26, 1.38]
      - [3.1741, 54.19, 1.36]
      - [3.204, 68.06, 1.49]
      - [3.2302, 77.48, 1.9]
      - [3.274, 78.38, 6.77]
      - [3.3906, 47.44, 3.26]
    - label: Ďurech & Hanuš (2026) multi-survey BG (N=13,635)
      color: '#f59e0b'
      style: points
      points:
      - [2.1773, 19.21, 2.96]
      - [2.2127, 45.47, 2.19]
      - [2.2507, 63.31, 1.61]
      - [2.2889, 57.28, 1.7]
      - [2.3299, 44.3, 1.77]
      - [2.3695, 51.91, 1.85]
      - [2.4097, 63.56, 1.82]
      - [2.4477, 73.92, 2.15]
      - [2.4773, 89.66, 2.83]
      - [2.536, 28.53, 2.4]
      - [2.5693, 54.79, 2.06]
      - [2.6114, 51.36, 2.0]
      - [2.6513, 61.81, 1.87]
      - [2.689, 68.83, 1.97]
      - [2.732, 47.61, 1.99]
      - [2.7665, 70.03, 1.86]
      - [2.8003, 90.6, 1.91]
      - [2.8528, 18.87, 3.1]
      - [2.8875, 54.35, 4.24]
      - [2.9305, 77.64, 3.28]
      - [2.9762, 20.0, 3.21]
      - [3.0087, 44.15, 3.05]
      - [3.0498, 48.48, 2.52]
      - [3.0916, 42.1, 2.12]
      - [3.1311, 49.77, 1.97]
      - [3.1687, 58.23, 1.82]
      - [3.2072, 82.12, 1.8]
      - [3.2362, 98.72, 1.27]
      - [3.3911, 52.73, 4.76]
    - label: Diurnal null |β| < 15° (cos ε → 0)
      color: '#94a3b8'
      style: points
      points:
      - [2.1977, 46.15, 4.89]
      - [2.2702, 48.84, 3.81]
      - [2.3486, 47.19, 3.74]
      - [2.4249, 47.22, 4.16]
      - [2.5274, 42.11, 5.07]
      - [2.5877, 58.6, 3.36]
      - [2.6689, 55.56, 3.8]
      - [2.7503, 53.16, 3.97]
      - [2.8079, 54.35, 7.34]
      - [2.9146, 59.57, 7.16]
      - [2.9946, 44.07, 6.46]
      - [3.0758, 46.15, 4.89]
      - [3.1546, 48.72, 4.0]
      - [3.2143, 50.0, 6.15]
reproduce:
  command: python3 findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/analyze.py --verify-live
  files:
  - path: findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/paper.pdf
    label: Compiled 9-page research paper (ApJ-Letters / PSJ style PDF)
  - path: findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/paper.tex
    label: Standalone LaTeX manuscript (builds paper.pdf via pdflatex)
  - path: findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/fig_sawtooth.pdf
    label: Vector PDF Figure 1 (4-cavity sawtooth wave and blind resonance cliff scan)
  - path: findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/fig_physics.pdf
    label: Vector PDF Figure 2 (secular |⟨cos ε⟩_Ω| scaling, NEOWISE D turnover, adversarial controls)
  - path: findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/make_figures.py
    label: Publication vector figure generator (rebuilds both PDF figures from results.json)
  - path: findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/fetch_catalogs.py
    label: End-to-end ESA Gaia DR4 TAP + AstDyS + IRSA NEOWISE + Zenodo + VizieR archive fetcher
  - path: findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/analyze.py
    label: Single-source-of-truth MLE, null sim, block-perm/boot, OOF reliability-MLE, EIV & PDE script
  - path: findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/results.json
    label: Exact audited outputs, individual & spatial block CIs, M0 boot, PDE convergence & replenishment
  - path: findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/resonance_summary.csv
    label: Machine-readable 9-resonance empirical spin-filtering spectrum table
  - path: findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/README.md
    label: Companion directory guide and LaTeX / archive reproduction instructions
  repo: null
  data_inputs: "Public ESA Gaia DR4 TAP (gaiadr4.sso_source, 55,539 spin inversions: 55,510 numbered + 29 unnumbered SSO entries), AstDyS-2 proper elements, absolute magnitudes H & 117 asteroid families (all.syn, all.famrec), NASA/IPAC IRSA NEOWISE thermal-IR fitted diameters (neowisesbpropv2, 'D' in FIT_CODE, 0/168,281 rows removed), Zenodo 22812438 (Ďurech & Hanuš 2026 results.txt, 21,758 multi-survey full-spin convex models combining ground surveys + Gaia DR3), and VizieR J/A+A/643/A59 (Ďurech et al. 2020 pure ATLAS models)."
credit:
  observed_by: ESA Gaia Mission (DR4), NASA NEOWISE, ATLAS, Pan-STARRS, ZTF, Catalina, ASAS-SN, USNO, TESS
  measured_by: ESA Gaia DPAC (CU4 SSO inversion pipeline), AstDyS-2 (Milani et al. 2014), NEOWISE (Masiero et al. 2011), Ďurech & Hanuš (2026), Ďurech et al. (2020)
  found_by: Jerry Jiaheng Chen (@CubeJerry)
data:
  survey: ESA Gaia DR4, AstDyS-2, NASA NEOWISE, Multi-Survey Lightcurve Inversion (Zenodo), ATLAS
  release: Gaia DR4 (December 2026), AstDyS-2 synthetic proper elements, NEOWISE SBProp v2, Zenodo 22812438 (2026), VizieR J/A+A/643/A59 (2020)
  usage_rules: Public archive catalogs; no proprietary pixels or restricted products.
known_check:
  date: '2026-12-13'
  sources:
  - Cellino, Galluccio, Muinonen, Tanga et al. (2026, arXiv:2612.05482v2) — Gaia Data Release 4: Physical properties of small Solar System bodies from G, BP, and RP photometry (Section 4.4 qualitative spin-vs-a validation plot only; no family removal, no background Kirkwood dipole, no blind scan, no transport modeling)
  - Gaia Collaboration / Spoto et al. (2026, arXiv:2612.04578v1) — Gaia Data Release 4: Asteroid families as seen by Gaia (orbital distributions of asteroid families only; no spin-shadow analysis)
  - Ďurech & Hanuš (2026, arXiv:2610.06082v1) — Spins and shapes of asteroids reconstructed from photometry from surveys (full-text check confirms 0 mentions of Kirkwood gaps, 3:1/5:2/7:3/2:1 spin cliffs, or spin shadows)
  - Bertinelli, Zhou & Tanga (2026, A&A 707, A135, arXiv:2601.12972) — collisional family-only YORP obliquity evolution
  - OpenAlex & Google Scholar searches ("Kirkwood" "spin shadow" / "sawtooth" "Yarkovsky" / "prograde fraction" "3:1" "5:2" "7:3") and full audit of all 750 existing Skydex findings
  result: No prior detection of belt-wide non-family Kirkwood-gap Yarkovsky spin shadows, blind resonance recovery from spin directions, nine-resonance empirical spin-filtering spectrum, family-independent 2D (a_p, D) spin-coherence turnover, or NEOWISE boundary-flux proxy 3:1 retrograde wall asymmetry found as of 2026-12-13.
reported_to: not yet
---

## Evidence

Diurnal Yarkovsky thermal recoil drives prograde asteroids outward (`da/dt > 0`) and retrograde asteroids inward (`da/dt < 0`). Inside each inter-resonance cavity `[a_L, a_R]` bounded by absorbing dynamical sinks — the inner-edge `ν₆` secular resonance and the four major Jovian Kirkwood-gap mean-motion resonances (3:1, 5:2, 7:3, 2:1) — steady-state 1D two-stream advection–reorientation transport predicts a population-level **inverted spin dipole** opposite in sign to collisional asteroid family V-shapes: because no prograde bodies emerge rightward from an empty left sink (`n_+(a_L) = 0`) and no retrograde bodies emerge leftward from an empty right sink (`n_-(a_R) = 0`), every opaque sink casts a prograde excess immediately interior (`a_p < a_res`) and a retrograde excess immediately exterior (`a_p > a_res`). Across the Main Belt, this produces a four-period sawtooth wave in prograde spin fraction `f_pro(a_p)` whose spatial width encodes the size-dependent persistence of Yarkovsky spin polarity without depending on collisional family ages.

1. **100% untruncated Gaia DR4 pull, sign convention & sample reconciliation:** Pulling all **55,539** spin-pole inversions from `gaiadr4.sso_source` (`spin_period IS NOT NULL`, verified 100.0% complete against exact `SELECT COUNT(*) = 55,539` via two `number_mp` slices) recovers all **55,510** accepted numbered-asteroid inversions documented by DPAC (Cellino et al. 2026) plus **29 unnumbered Solar System object (SSO) entries** (`number_mp == 0`, including natural satellites such as Triton, Himalia, Pasiphae, Carme, and Lysithea, comet C/2011 KP36, and unnumbered minor planets). Crucially, Gaia DR4 stores `pole_lat ≥ 0` in the northern ecliptic hemisphere for all solutions (`0 / 55,539` negative) and encodes retrograde rotation via `spin_period < 0` (`50.96%` of models) with `pole_lon` shifted by 180°. Our pipeline classifies rotation sense strictly from `spin_period > 0` and reconstructs signed latitude `β_signed = sign(spin_period) · pole_lat` (for any full 3D vector comparison against conventional pole catalogs, retrograde `pole_lon` is transformed back by subtracting 180° mod 360°). Cross-matching against AstDyS-2 proper elements and absolute magnitudes `H` (`all.syn`, 1,152,208 bodies; `0` missing or sentinel `H` values across all 53,481 matched objects, range `3.31–18.41`, avoiding Gaia's zero-phase `extrapolated_mag`) and 117 dynamical families (`all.famrec`) yields **53,481** Main Belt asteroids: `17,400` family members and **36,081 pure non-family background (BG)** bodies (**19,613** clean `phot_inversion_flags == 0`, where bits 0–2 mark rejection flags and bits 3–6 mark auxiliary quality flags; **34,684** inside `[2.150, 3.278] AU` outside `±0.003 AU` wall margins). Live TAP verification on Eos (`N = 2,329`: 24.5% vs. 65.8% prograde) and Koronis (`N = 1,213`: 40.9% vs. 71.0%) confirms standard V-shape polarity (`spin_period > 0` = prograde, `β_signed > 0`).
2. **Out-of-fold reference-conditioned spin-sense reliability model & full 2×2 confusion matrix (`N = 15,946`):** Official DPAC validation (Cellino et al. 2026) reports that 91% of the DAMIT cross-match has normalized spin-period magnitude difference `≤ 0.02`, 57% agrees in pole orientation within 20°, and `≤ 10%` has opposite rotation sense; our observable depends strictly on spin *sense*. Cross-matching Gaia DR4 against unambiguous full-spin convex models in the independently processed multi-survey reference catalog of Ďurech & Hanuš (2026, Zenodo `22812438`, `results.txt`, 21,758 models; incorporates Gaia DR3 photometry alongside ground surveys including ATLAS and serves as an independently processed reference catalog rather than independent physical truth) yields the full `2×2` confusion matrix `TP = 7,940` (both prograde), `FN = 817` (ref prograde, Gaia retrograde), `FP = 576` (ref retrograde, Gaia prograde), `TN = 6,613` (both retrograde): overall sign agreement is **91.26%** (**96.49%** for `flags == 0`, `N = 9,125`; `84.27%` for `flags > 0`; `95.10%` at `H = 14.5–18.5` for `flags == 0`), with a modest `1.32%` (`2.96σ`) difference between reference-conditioned prograde sensitivity (`90.67%`) and retrograde specificity (`91.99%`). Genuinely zero-Gaia controls confirm **95.35%** (`N = 43`, Ďurech+2026 `flags == 0` subset) and **90.35%** (`N = 518`, pure ATLAS Ďurech+2020 `flags == 0`). Fitting logistic reliability models for overall agreement `P_i^ref`, sensitivity `s_i^ref = P(Gaia pro | ref pro)`, and specificity `c_i^ref = P(Gaia ret | ref ret)` as functions of `(sin(pole_lat), flags, ln(1 + n_photometry_transits), H, b/a)` (converting `pole_lat` from degrees to radians before evaluating `sin`) achieves a **5-fold out-of-fold Brier score = 0.0677** (baseline `0.0797`, skill **`+0.150`**; well-calibrated across all five reliability bins: `62.1% vs. 63.5%`, `79.0% vs. 75.6%`, `89.0% vs. 85.5%`, `94.3% vs. 94.0%`, `98.3% vs. 99.2%`). Strictly **out-of-fold** (5-fold CV) predictions `(q_i^ref, s_i^ref, c_i^ref)` are assigned to all 15,946 calibration asteroids (preventing training leakage without removing reference-catalog errors or shared photometric inputs; median BG `q_i^ref = 0.832`), enabling direct comparison of symmetric (`p_obs = 0.5 + q_i^ref (f_true − 0.5)`) vs. exact asymmetric (`p_obs = s_i^ref f_true + (1 − c_i^ref)(1 − f_true)`) likelihood models.
3. **Belt-wide inverted spin-dipole sawtooth across the pure non-family background (nominal contrast vs. alignment significance):** In `0.03 AU` bins immediately adjacent to the gap walls, `f_pro` drops from `71.4% → 27.5%` across `3:1`, `68.7% → 28.9%` across `5:2`, `64.7% → 29.9%` across `7:3`, and `78.4% → 18.6%` across `2:1` (`3.28–3.37 AU`), while the inner `ν₆` secular-resonance edge (`2.14–2.20 AU`, `N = 979`) is **29.01% prograde / 70.99% retrograde (`z = −13.14σ`)**. Stacking the four major Kirkwood MMRs (`3:1, 5:2, 7:3, 2:1`; windows `±0.08, 0.07, 0.06, 0.12 AU` excluding `±0.005 AU` cores; quoting nominal pooled two-proportion `z`, distinct from the dependence-preserving spatial block-permutation alignment test below):
   - **All Main Belt (`N = 53,481`):** `60.96%` (`6,575 / 10,785`) vs. `36.69%` (`3,092 / 8,428`) → **Δf_pro = +24.28 ± 0.70% (nominal +33.40σ, Fisher p = 7.23 × 10⁻²⁴⁷)**.
   - **Pure non-family BG (`N = 36,081`, 117 families removed):** `62.62%` (`4,367 / 6,974`) vs. `36.87%` (`1,844 / 5,002`) → **Δf_pro = +25.75 ± 0.89% (nominal +27.82σ, p = 7.43 × 10⁻¹⁷²)**.
   - **Clean `flags == 0` BG (`N = 19,613`):** `66.04%` vs. `37.31%` → **Δf_pro = +28.73 ± 1.18% (nominal +23.57σ, p = 1.54 × 10⁻¹²³)**.
   - **Super-halo family-free void (`N = 22,438`, stripping 18 generous 3D `(a_p, e_p, sin i_p)` family halo boxes):** `63.64%` vs. `37.12%` → **Δf_pro = +26.51 ± 1.01% (nominal +25.29σ, p = 1.59 × 10⁻¹⁴²)**.
4. **Blind rediscovery with 11-covariate quality-aware parametric null simulation & spatial block permutation:** Scanning a two-sided step detector `z(a_p)` (`±0.05 AU`; `±0.09 AU` above `3.22 AU`) across `2.20–3.31 AU` with no resonance positions supplied locks onto **3:1** (`2.496 AU`, offset `−0.006 AU`, `+15.10σ`), **5:2** (`2.824 AU`, `−0.001 AU`, `+13.56σ`), **7:3** (`2.958 AU`, `0.000 AU`, `+12.09σ`), **2:1** (`+9.20σ`), and **8:3** (`2.702 AU`, `−0.003 AU`, `+5.66σ`). Conditioning on an **11-covariate quality-aware** smooth non-resonant logistic baseline `f_0(a_p, a_p², a_p³, e_p, sin i_p, H, pole_lat, flags==0, ln(1+n_photometry_transits), b/a, ln(1+phot_inv_sol_residuals))` and drawing independent Bernoulli spin labels across **2,000 parametric null replicates** (preserving exact asteroid coordinates and covariates and rerunning the entire blind scan on every replicate) yields null `max z` median `2.47`, 95th percentile `3.40`, 99th percentile `3.92`, and absolute maximum **`4.38`**: all five detected resonances show **0 / 2,000 exceedances (global p_MC = (k + 1)/(N + 1) = 0.0005, conditional on the smooth null and independent draws)** (`10:3` shows `1 / 2,000`, `p_MC = 0.0010`). Adding the single 4-cavity shadow feature on top of the 11-covariate quality-aware smooth baseline improves the raw unbinned log-likelihood by **Δ(2 ln L) = +805.14** (`+825.62` over the 7-covariate baseline). As a dependence-preserving nonparametric test that explicitly separates alignment significance from the nominal `+27.82σ` pooled contrast, randomly permuting all 34 contiguous `0.04 AU` radial blocks across 2,000 replicates (preserving within-block correlation and full belt variance) yields median stacked 4-gap `z = +0.46` (95th percentile `+15.28`, max `+28.25`) and only **1 / 2,000** exceedance of the observed `+27.82σ` alignment (`p_block = 0.0010`).
5. **Independently processed multi-survey replication & genuinely Gaia-independent ground-based controls (`13,909` unique external BG models):**
   - **Ďurech & Hanuš (2026) multi-survey BG (`N = 13,635` unambiguous models from `results.txt`; independently processed multi-survey catalog incorporating Gaia DR3 photometry alongside Catalina, Mt. Lemmon, Pan-STARRS, ZTF, USNO, ATLAS, ASAS-SN, and TESS, subject to minor tumbling-state caveats shared across principal-axis inversions):** `74.24%` vs. `38.03%` → **Δf_pro = +36.21 ± 1.52% (+22.99σ, p = 2.29 × 10⁻¹¹⁶)**; 4-cavity MLE gives **λ_s = 0.0433 AU (2,000-iter bootstrap 95% CI: 0.0406–0.0465 AU)**, matching Gaia DR4 (`0.0434 AU`) to **0.0001 AU**.
   - **Genuinely Gaia-independent ground-based controls:** The strictly zero-Gaia subset of Ďurech+2026 (`Gaia_G == NaN` AND `rms_Gaia_G == NaN`, `N = 484`) yields **Δf_pro = +39.07 ± 9.59% (+3.73σ, p = 3.18 × 10⁻⁴)**; the pure ground-based ATLAS catalog (Ďurech et al. 2020, 0% Gaia photometry, `N = 1,075`, sharing `801` BG objects with Ďurech+2026 for **`13,909` unique external BG models** across both catalogs) yields **Δf_pro = +13.60 ± 5.02% (+2.75σ, p = 8.62 × 10⁻³)**.
6. **Secular orbit-averaged `|⟨cos ε⟩_Ω| ≈ sin(pole_lat) cos i_p` test (quality-matched & alternate-pole verified):** Instantaneous obliquity satisfies `cos ε = sin β_signed cos i + cos β_signed sin i sin(Ω − λ_pole)`, where `λ_pole` is the conventional ecliptic pole longitude transformed consistently with `β_signed` (subtracting 180° mod 360° for retrograde Gaia solutions). Away from secular nodal resonances, approximating long-term inclination by `i_p`, uniform circulation of `Ω` over ~10⁵ yr gives the orbit-averaged approximation `⟨cos ε⟩_Ω ≈ sin β_signed cos i_p`. Because our observable depends only on this scalar orbit-averaged projection and rotation sense `sign(P_Gaia)`, it avoids requiring unique pole-longitude recovery and does not by itself establish a unique 3D spin-pole distribution. Across `|⟨cos ε⟩_Ω|` bins `[0, 0.25) → [0.25, 0.50) → [0.50, 0.70) → [0.70, 0.85) → [0.85, 0.95) → [0.95, 1.0]`, the stacked cliff climbs monotonically from `−2.7 ± 4.1%` to `+33.9 ± 1.5%` raw, from `−9.7 ± 14.6%` to **`+42.1 ± 1.9%`** reliability-deconvolved (`Δ / q^ref`), and from `−6.7 ± 8.5%` to **`+47.6 ± 2.6%` (`+49.5%` deconvolved)** inside a strictly quality-matched high-SNR subset (`flags == 0` AND `n_photometry_transits ≥ 40`), ruling out latitude-dependent inversion quality as the cause. Substituting Gaia's alternate pole `pole_lat2` for the `36.0%` of bodies having a second solution yields qualitatively unchanged scaling (`−3.1% → +12.8% → +18.2% → +20.6% → +27.1% → +34.6%`), and unambiguous Ďurech+2026 BG models independently confirm the near-equatorial null (`|β| < 15°`: `−5.5 ± 9.0%`, `−0.60σ`).
7. **2D `(a_p, D)` turnover, non-nested `M0` parametric bootstrap, NEOWISE `DIAMETER_ERR` EIV, and 4-cavity finite-age PDE convergence & replenishment sensitivity:** Auditing all `168,281` numbered rows in IRSA `neowisesbpropv2` shows **`0` rows removed** by requiring `'D' in FIT_CODE`, leaving `128,669` unique numbered asteroids (median `1.0`, mean `1.31`, max `8` epochs per object; `21.3%` multi-epoch; consolidated via median; median `DIAMETER_ERR / D = 12.9%`). Unbinned 2D MLE across all NEOWISE-matched Gaia BG bodies (`N = 23,622`) with empirical profile `λ_s(D) = λ_s,peak · 2(D / D_peak) / [1 + (D / D_peak)²]` detects **D_peak = 11.39 km (2,000-iter bootstrap 95% CI: 9.34–13.90 km individual; 5.82–16.97 km under 0.02 AU and 5.07–18.52 km under 0.04 AU spatial block-bootstrap)** and **λ_s,peak = 0.0627 AU (0.0549–0.0722 AU)**, beating constant `λ_s` (`M0`) by **Δ(2 ln L) = +29.20** and a monotonic power law `λ_s ∝ D^β` by **+18.84**. Because `M0` is non-nested inside the curved turnover `M2` (so a routine `χ²_1` Wilks tail, nominal `p = 6.53 × 10⁻⁸`, is only approximate), a **500-replicate parametric bootstrap** under `M0` refitting both `M0` and `M2` yields unclamped null `2(ln L_M2 − ln L_M0)` median `−30.27`, 95th percentile `−10.81`, and maximum `+1.16` vs. observed `+29.20` (**`0 / 500` exceedances, `p_boot = 0.0020`**), confirming the nominal `χ²_1` tail is conservative. Clean `flags == 0` NEOWISE BG (`N = 12,983`) yields `D_peak = 11.09 km [9.04, 13.80]`, `λ_s,peak = 0.0685 AU [0.0599, 0.0807]` (`+19.21` vs. constant, `+16.22` vs. power law). Propagating NEOWISE `DIAMETER_ERR` confirms full stability: inverse-variance-weighted duplicate consolidation gives `11.82 km` (`0.0636 AU`; `flags == 0`: `11.42 km`), restricting to `σ_D / D ≤ 20%` (`N = 20,702`) or `≤ 15%` (`N = 18,632`) gives `10.91 km` and `10.88 km`, and a **5-point Gauss-Hermite errors-in-variables (EIV) likelihood** integrating over per-asteroid log-diameter errors gives **`11.27 km` (`0.0625 AU`; `flags == 0`: `11.01 km, 0.0686 AU`)**. The small-`D` decline holds at fixed apparent magnitude `G_opp` (`[16.5, 17.5)`: `+44.7%` at `5.5–14 km` vs. `+34.2%` at `<5.5 km`; `[17.5, 18.5)`: `+32.9%` vs. `+27.4%`) and recurs in Ďurech+2026. To eliminate Monte Carlo sampling noise and capture all four real cavity widths (`L_k = 0.352, 0.323, 0.133, 0.320 AU`, observed NEOWISE BG weights `32.4%, 33.8%, 3.9%, 30.0%`, dimensionless drift parameter `η_k = v_Y(D) t_age / L_k`), we solve the time-dependent 1D two-stream advection–flip PDE numerically via deterministic Strang splitting over `t_age = 4.5 Gyr` using `nx = 200` spatial cells per cavity (`Δa = L_k / 200 ∈ [0.00067, 0.00176] AU`) and CFL-bounded time steps `N_t = max(24, ceil(η_k / Δx))`. For the fiducial initial-population history (`n_±(a,0) = 0.5, S = 0`) at self-consistent `v_Y(10 km) = 0.032 AU/Gyr` (`D_cross,ref = 20.6 km`), the 11-point 4-cavity-weighted `g_M(x)` decreases smoothly from `4.19` (`x = 0.121`, `2.5 km`) through `2.53` (`x = 0.243`, `5 km`) and `1.54` (`x = 0.553`, `11.4 km`) to `1.03` (`x = 1.456`, `30 km`) and `0.96` (`x = 2.184`, `45 km`), well described by `g_M(x) = 0.95 + 6.954 / [1 + (x / 0.110)^1.52]` (`rms = 0.042`; formula values at those five points: `4.17, 2.55, 1.50, 1.08, 1.02`). Refitting the 23,622 NEOWISE BG asteroids with `λ_s(D) = g_M(D / D_cross) · λ_M(D)` **improves the 2D likelihood by a further Δ(2 ln L) = +9.86 with zero extra parameters** (`+39.06` vs. constant; `+7.46` on `flags == 0`), recovering self-consistent `v_Y(10 km) = 0.0327 [0.0255, 0.0464] AU/Gyr` and transport-model-conditional crossover **`D_cross = 20.86 km`** (2,000-iter 95% CI: `17.30–26.95 km` individual; `12.10–28.53 km` `0.02 AU` and `8.81–28.81 km` `0.04 AU` spatial block-bootstrap; `flags == 0`: `19.76 [16.29, 24.78] km`), with predicted empirical peaks (`14.23 km` / `13.50 km`) in close agreement with the empirical intervals. Halving both spatial and temporal PDE steps (`nx = 400`, `Δa = L_k / 400`) changes `g_M` by at most `0.04` and shifts `D_cross` by only **`−0.14 km` (`20.72 km`, `Δ2lnL = +10.16`; `flags == 0`: `19.65 km`, `−0.11 km`)**, nearly `3×` smaller than the `−0.40 km` shift from assigning cavity-width-specific `g_M(x, L_k)` (`20.46 km`, **`+10.64`**; `flags == 0`: `20.13 km`, `+10.70`), while sweeping `v_Y(10 km) ∈ [0.026, 0.042] AU/Gyr` gives a tight calibration envelope `D_cross = 19.21–21.97 km` (`18.27–20.43 km` on `flags == 0`). Testing population-replenishment history shows that replacing `S = 0` with a 50/50 hybrid (`n_±(a,0) = 0.25` + uniform `S/2`) degrades the fit by `5.6` units (`+4.29`, `v_Y(10 km) = 0.0563`, `D_cross = 27.29 km`), while pure continuous replenishment (`n_±(a,0) = 0`, constant `S/2`) degrades it by `8.6` units (`+1.26`; `−0.26` on `flags == 0`) and forces an unphysically fast `v_Y(10 km) = 0.1134 AU/Gyr` (`D_cross = 40.78 km`). Fitting a direct cavity-width-resolved single-speed finite-age PDE (`M4`, zero `g_M` approximation) yields `D_cross = 16.52 km`, `v_Y(10 km) = 0.0285 AU/Gyr` (`flags == 0`: `15.67 km, 0.0290 AU/Gyr`) at a likelihood penalty (`Δ2lnL = −38.1 / −13.0` vs. M2) because real obliquity, thermal-inertia, density, and residence-age dispersion smooths the sharp ballistic edge of a single-speed PDE into an exponential boundary layer.
8. **Dynamical & albedo splits, two orthogonal null controls, and directional in-cavity gradient control:** Full-strength shadows persist across high-inclination (`sin i_p ≥ 0.22`: `+22.70%`, `+13.52σ`; `sin i_p ≥ 0.28`: `+22.89%`, `+7.32σ`) and high-eccentricity (`e_p ≥ 0.20`: `+28.83%`, `+12.32σ`) orbits, and equally in low-albedo (`p_V < 0.09`: `+28.59%`, `+13.19σ`) and high-albedo (`p_V > 0.16`: `+34.13%`, `+10.90σ`) populations at `5–15 km`. Two orthogonal null controls vanish as predicted — (i) near-equatorial poles (`|β_signed| < 15°`, `−3.07 ± 4.07%`, `−0.75σ`) and (ii) dynamically transparent high-order MMRs (`7:2, 9:4, 11:5`, **−0.42 ± 1.15%**, `−0.36σ`) — while (iii) a **directional in-cavity gradient control** placing cuts midway inside cavities (`2.33, 2.66, 2.89, 3.12 AU`) returns the expected inverted negative contrast (**−7.90 ± 1.03%**, `−7.66σ`), confirming the continuous positive intra-cavity slope.

## Measured

### Empirical nine-resonance spin-filtering spectrum (pure non-family background)

| MMR | a_res (AU) | Order | Empirical Regime | Gaia BG f_pro^L (%) | Gaia BG f_pro^R (%) | Δf_pro BG (%) | z_BG | Δf_pro Void (%) | Δf_pro Ďurech+26 (%) |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| **2:1** | 3.278 | 1 | Strong filter | 70.8 (1,561) | 18.6 (70) | +52.2 ± 4.8 | +9.20σ | +52.5 | +60.9 |
| **7:3** | 2.958 | 4 | Strong filter | 63.1 (479) | 29.8 (916) | +33.2 ± 2.7 | +11.98σ | +33.9 | +53.3 |
| **5:2** | 2.825 | 3 | Strong filter | 65.5 (1,286) | 32.8 (595) | +32.7 ± 2.3 | +13.26σ | +33.9 | +53.7 |
| **3:1** | 2.502 | 2 | Strong filter | 63.5 (1,088) | 36.3 (2,087) | +27.2 ± 1.8 | +14.63σ | +29.5 | +41.9 |
| **8:3** | 2.705 | 5 | Intermediate filter | 58.0 (1,356) | 47.9 (1,471) | +10.0 ± 1.9 | +5.34σ | +9.7 | +20.8 |
| **10:3** | 2.331 | 7 | Weak / void null | 49.4 (1,674) | 45.0 (1,543) | +4.4 ± 1.8 | +2.51σ | −5.1 | +7.7 |
| **7:2** | 2.257 | 5 | Null / transparent | 50.9 (1,591) | 52.2 (1,794) | −1.3 ± 1.7 | −0.77σ | +1.7 | +4.6 |
| **9:4** | 3.030 | 5 | Null / transparent | 39.7 (703) | 44.1 (1,065) | −4.4 ± 2.4 | −1.85σ | −2.6 | −8.2 |
| **11:5** | 3.075 | 6 | Null / transparent | 43.6 (1,057) | 41.6 (1,439) | +2.0 ± 2.0 | +0.99σ | +3.4 | +8.3 |

### Four-cavity unbinned transport MLE, reliability deconvolution & spatial block CIs (2,000-iter bootstraps)

- **Empirical exponential boundary-layer profile** `f_pro(a_p) = f_0 + (A_exp / 2) · [exp(−(a_R − a_p) / λ_s) − exp(−(a_p − a_L) / λ_s)]` (distinguishing the asymptotic wide-cavity amplitude `A_exp` from the finite-width wall polarization `A_wall,k = A_exp (1 − exp(−L_k / λ_s))`):
  - **Gaia BG all (`N = 34,684`):** `λ_s = 0.0434 AU` (95% CI: `0.0398–0.0478 AU` individual; `0.0348–0.0552 AU` under 57 contiguous `0.02 AU` spatial blocks; `0.0333–0.0584 AU` under 29 `0.04 AU` spatial blocks), `A_exp = 0.710` (`0.653–0.767`), raw `Δ(2 ln L) = 1,092.57` vs. flat null, `+805.14` on top of an 11-covariate quality-aware smooth baseline (`+825.62` over 7-cov), `+205.88` (`p = 1.09 × 10⁻⁴⁶`) vs. linear ramp.
  - **Gaia BG OOF symmetric reliability (`p_obs,i = 0.5 + q_i^ref · (f_true − 0.5)`, `N = 34,684`):** `A_exp = 0.965` (`A_wall,5:2-7:3 = 0.911`), `λ_s = 0.0462 AU`, `f_0 = 0.4973`, **`Δ(2 ln L) = 1,358.66`** (`+238.03` vs. linear).
  - **Gaia BG OOF asymmetric reliability (`p_obs,i = s_i^ref f_true + (1 − c_i^ref)(1 − f_true)`, `N = 34,684`):** **`A_exp = 0.965`** (`A_wall,5:2-7:3 = 0.911`), **`λ_s = 0.0462 AU`**, `f_0 = 0.4994`, **`Δ(2 ln L) = 1,368.61`** (`+238.21` vs. linear) — shifting all structural parameters by `≤ 0.0002` while removing the tiny `0.002` baseline offset.
  - **Gaia BG `flags == 0` (`N = 19,000`):** `λ_s = 0.0469 AU` (`0.0423–0.0525 AU`), `A_exp = 0.779` (`0.713–0.850`), `Δ(2 ln L) = 809.48` (`+122.93` vs. linear).
  - **Super-Halo Void (`N = 21,077`):** `λ_s = 0.0503 AU` (`0.0439–0.0579 AU`), `A_exp = 0.646` (`0.584–0.717`), `Δ(2 ln L) = 774.13`.
  - **Ďurech & Hanuš (2026) multi-survey BG (`N = 13,165`; incorporating Gaia DR3):** `λ_s = 0.0433 AU` (`0.0406–0.0465 AU`), `A_exp = 0.990` (`0.971–0.990`), `Δ(2 ln L) = 880.82` (`+273.44` vs. linear).
- **Steady-state 1D Boltzmann PDE** `f_pro(u) = 1/2 + (A_B / 2) · u / [1 + (A_B L / (4 λ_Y)) · (1 − u²)]` (exact solution for partial-transmission boundary conditions `n_+(a_L) = r n_-(a_L), n_-(a_R) = r n_+(a_R)` with physical wall polarization `A_B = (1 − r)/(1 + r)`, `J = n_+ − n_-`, and `λ_Y = v_Y τ_coh = v_Y / (2γ)`):
  - **Gaia BG all:** `λ_Y = 0.0214 AU` (`0.0186–0.0248 AU`), `A_B = 0.819`, `Δ(2 ln L) = 1,055.47` (`+168.78` vs. linear); `flags == 0`: `A_B = 0.862, λ_Y = 0.0280 AU`; Super-Halo Void: `A_B = 0.709, λ_Y = 0.0271 AU`.
  - **Gaia BG OOF reliability-deconvolved (`N = 34,684`):** **`A_B = 0.990`**, **`λ_Y = 0.0365 AU`** (asymmetric, `Δ(2 ln L) = 1,320.21`, `+189.81` vs. linear; symmetric: `0.0366 AU`, `1,310.20`) — matching **Ďurech+2026 BG (`A_B = 0.990, λ_Y = 0.0370 AU [0.0306, 0.0410]`)** to `0.0005 AU`.
- **Per-cavity expansion (`flags == 0` Gaia BG) & albedo contrast:** Inner (`ν₆ → 3:1`): `0.0372 AU`; Middle (`3:1 → 5:2`): `0.0394 AU`; Pristine (`5:2 → 7:3`): `0.0963 AU`; Outer (`7:3 → 2:1`): `0.0844 AU`. Matched Middle-Belt `D = 5–12 km`: low-albedo bodies (`p_V < 0.09`, `N = 1,684`) `λ_s = 0.0605 AU` vs. high-albedo bodies (`p_V > 0.16`, `N = 939`) `λ_s = 0.0489 AU`.

### Binned NEOWISE fitted-diameter scaling (`flags == 0` Gaia BG, N = 13,350, `'D' in FIT_CODE`)

| NEOWISE D (km) | Median D (km) | N_bin | Stacked Δf_pro (%) | z | Single-bin λ_s (AU, 95% CI) |
|---|---:|---:|---:|---:|---:|
| 25–500 | 43.3 | 692 | +21.3 ± 6.1 | +3.40σ | 0.0288 (0.0157–0.0288) |
| 15–25 | 18.0 | 716 | +29.8 ± 6.4 | +4.47σ | 0.0642 (0.0395–0.1770) |
| 10–15 | 11.6 | 1,542 | +32.5 ± 4.2 | +7.53σ | **0.1104 (0.0729–0.2040)** |
| 7–10 | 8.2 | 2,497 | +35.3 ± 3.3 | +10.30σ | 0.0596 (0.0475–0.0803) |
| 5–7 | 6.0 | 2,536 | +34.7 ± 3.1 | +10.60σ | 0.0472 (0.0373–0.0610) |
| 3.5–5 | 4.2 | 2,565 | +30.9 ± 3.3 | +8.91σ | 0.0519 (0.0374–0.0770) |
| 1–3.5 | 2.8 | 2,802 | +28.5 ± 3.7 | +7.45σ | 0.0392 (0.0305–0.0513) |

*(Note: The single-bin `10–15 km` fit has a wide asymmetric 95% CI `0.0729–0.2040 AU` due to smaller bin size `N = 1,542` and shallow-curve degeneracy; unbinned joint 2D `(a_p, D)` MLE pooling all 12,983 / 23,622 asteroids yields empirical peaks `λ_s,peak = 0.0685 [0.0599, 0.0807] AU` / `0.0627 [0.0549, 0.0722] AU`, and forward-fitting the 4-cavity finite-age PDE-calibrated Markov model beats the empirical turnover by `+7.46` / `+9.86` in `2 ln L` (`+10.70` / `+10.64` with cavity-width-specific `g_M(x, L_k)`) with zero extra parameters.)*

### Direct individual-asteroid boundary-flux proxy asymmetries (equal crossing)

Unfactorized individual-asteroid sums (no assumption of independence between spin polarity, diameter, and obliquity; restricted strictly to bodies with fitted NEOWISE thermal diameters, zero assumed-albedo conversions for `H ≤ 15`): `F_+^direct = Σ_{i ∈ L^+} |⟨cos ε_i⟩_Ω| / D_i` and `F_-^direct = Σ_{j ∈ R^-} |⟨cos ε_j⟩_Ω| / D_j`, reporting both raw matched ratios `f_ret^raw = F_-^direct / (F_+^direct + F_-^direct)` and parent-wall-count-scaled ratios `F_+^sc = (N_par,L / N_matched,L) · F_+^direct`, `F_-^sc = (N_par,R / N_matched,R) · F_-^direct`, `f_ret^sc = F_-^sc / (F_+^sc + F_-^sc)`. Because `ν₆` forms the inner edge of the belt with `N_L = 0` (no sampled interior wall to form a two-sided competition), all `ν₆` flux ratios are reported as `N/A` (retaining observed exterior-wall counts and `69.5%` retrograde exterior fraction).

| Escape Hatch | AstDyS H≤15 N_L / N_R | H≤15 Count f_ret (%) | H≤15 Direct Raw f_ret (%) | H≤15 Direct Scaled f_ret (%) | Parent NEO D≥5 N_L / N_R (Matched) | D≥5 Direct Raw f_ret (%) | D≥5 Direct Scaled f_ret (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **ν₆** | 0 / 1,072 | N/A | N/A | N/A | 0 / 147 (0 / 131) | N/A | **N/A** |
| **3:1** | 1,802 / 3,561 | 66.5 | 67.4 | 67.9 | 502 / 736 (275 / 403) | 65.2 | **65.2%** |
| **5:2** | 4,356 / 2,152 | 33.7 | 31.0 | 29.9 | 2,007 / 870 (557 / 320) | 38.8 | **32.4%** |
| **7:3** | 1,943 / 5,002 | 74.1 | 70.9 | 78.5 | 782 / 2,213 (247 / 480) | 71.3 | **78.3%** |
| **2:1** | 4,637 / 112 | 2.6 | 4.7 | 2.5 | 3,800 / 109 (918 / 49) | 5.0 | **2.7%** |

*(Parent NEOWISE `H ≤ 15` wall counts `N_par,L / N_par,R` (matched `N_matched,L / N_matched,R`): `ν₆` `0 / 809` (`0 / 590`); `3:1` `1,228 / 2,241` (`623 / 1,114`); `5:2` `2,929 / 1,332` (`874 / 418`); `7:3` `1,129 / 3,270` (`334 / 646`); `2:1` `3,442 / 92` (`956 / 49`).)*

## Inferred

1. **Transport-model-conditional constraint on effective population-level spin-polarity coherence:** While the empirical diameter turnover at `D_peak = 11.39 km` (`0 / 500` non-nested `M0` parametric bootstrap exceedances, `p_boot = 0.0020`) is model-independent, mapping it to a physical coherence timescale is conditional on the adopted 1D finite-age transport and population-history model. Under our consistent two-state decorrelation convention (`τ_coh ≡ (2γ)⁻¹ = τ_flip / 2`) and converged (`nx = 400` shift `−0.14 km`) deterministic 4-cavity finite-age PDE calibration, forward-fitting `λ_s(D) = g_M(D / D_cross) · λ_M(D)` identifies a transport-model-conditional physical crossover at **`D_cross = 20.86 km` (95% CI: 17.30–26.95 km individual; 12.10–28.53 km `0.02 AU` and 8.81–28.81 km `0.04 AU` spatial block-bootstrap; calibration envelope across `v_Y(10 km) ∈ [0.026, 0.042]` and cavity-width-specific `g_M`: `19.21–21.97 km`; `16.52 km` under the direct single-speed PDE `M4`; `flags == 0`: `19.76 [16.29, 24.78] km`, calib `18.27–20.43 km`, direct PDE `15.67 km`)**. Setting `τ_coh(D_cross) = t_age ≈ 4.5 Gyr` constrains the effective population-level spin-polarity coherence time to **`τ_coh(5 km) = 0.26 [0.15, 0.38] Gyr`** (`0.14–0.77 Gyr` `0.02 AU` and `0.14–1.45 Gyr` `0.04 AU` spatial block-bootstrap; `0.23–0.30 Gyr` drift/width envelope; `0.15 Gyr` under a disfavored 50/50 replenishment hybrid; up to `0.41 Gyr` under the direct single-speed PDE; `flags == 0`: `0.29 [0.18, 0.42] Gyr`, calib `0.27–0.34 Gyr`, direct PDE `0.46 Gyr`), corresponding under symmetric Markov flips to `τ_flip = 2 τ_coh ≈ 0.30–0.82 Gyr` at 5 km (individual / direct-PDE range). Extrapolating below the fitted NEOWISE range (`D = 2.5–45 km`) under the assumed `D²` scaling yields a model-dependent estimate **`τ_coh(1 km) = 10.3 [6.2, 15.0] Myr`** (`9.3–12.2 Myr` calib; `16.5 Myr` direct PDE; vs. uncalibrated `0.87 [0.58, 1.29] Gyr` at 5 km and `34.7 [23.3, 51.6] Myr` at 1 km). Because background asteroids experience a combination of stochastic YORP (Statler 2009; Bottke et al. 2015), deterministic YORP obliquity evolution, collisional spin reorientation, and finite collisional residence lifetimes, `τ_coh(D)` constrains net Yarkovsky drift persistence independently of family ages; the extrapolated `τ_coh(1 km) ≈ 6–17 Myr` (~3–6× static-YORP timescales of `2–4 Myr`; Vokrouhlický et al. 2015) is quantitatively consistent with stochastic-YORP deceleration plus collisional resets.
2. **Empirical spin-filtering tomography of Jovian resonances:** Background spin shadows reconstruct the belt's resonant boundaries blindly from rotation directions alone (`0 / 2,000` exceedances, global `p_MC = 0.0005` under the 11-covariate quality-aware null for 3:1, 5:2, 7:3, 2:1, and 8:3; `p_block = 0.0010` under `0.04 AU` spatial block permutation) while returning null across 7:2, 9:4, and 11:5. Converting these empirical spin-filtering contrasts into exact physical crossing/ejection probabilities (accounting for Granvik et al. 2018 dynamical complexes) is a direct target for matched Yarkovsky N-body experiments.
3. **Asymmetric boundary-flux proxy feeding NEA escape hatches:** Evaluating the unfactorized individual-asteroid NEOWISE boundary-flux proxy (`Σ |⟨cos ε_i⟩_Ω| / D_i`) across both `D ≥ 5 km` and NEOWISE-matched `H ≤ 15` walls (avoiding any assumption of spin–diameter–obliquity independence or assumed-albedo diameters, while noting that full physical drift also depends on thermal inertia, density, Bond albedo, and rotation period), the two-sided **3:1 resonance** exhibits a **65.2%–67.9% retrograde boundary-flux proxy asymmetry** under equal crossing efficiency (driven by the ~2× denser Middle Belt exterior wall), showing that two-sided MMRs do not feed symmetric 50/50 spin fluxes into NEO delivery channels. These wall asymmetries are relevant to the classical ~69% theoretical NEA retrograde expectation (`0.37 + 0.5 × 0.63 = 68.5%`, vs. `67%` observed in the La Spina et al. 2004 sample; Farnocchia et al. 2013), although a quantitative global prediction requires coupling them to magnitude-dependent source-complex weights (Granvik et al. 2018 Table 4) and full N-body delivery efficiencies.

## Confidence

High (computed). The pure non-family background four-gap contrast reaches **nominal pooled-proportion +27.82σ (`p = 7.43 × 10⁻¹⁷²`, raw `Δ(2 ln L) = 1,092.6`; `1,358.7` OOF symmetric and `1,368.6` OOF asymmetric reference-conditioned reliability-deconvolved)**, survives regressing out an 11-covariate quality-aware smooth baseline (raw `+805.14`; 7-cov `+825.62`) and stripping 18 generous 3D family super-halos (`+25.29σ`), passes a 2,000-replicate 11-covariate quality-aware parametric null simulation (`0 / 2,000` exceedances, `global p_MC = 0.0005`, null max `4.38σ` for all five blindly recovered MMRs), and independently rejects random resonance alignment under a dependence-preserving `0.04 AU` spatial block-permutation test (`1 / 2,000` exceedance, `p_block = 0.0010`). It replicates to `0.0001 AU` in `λ_s` across 13,635 independently processed multi-survey models incorporating Gaia DR3 (`+22.99σ`) and `0.0005 AU` in OOF reliability-deconvolved `λ_Y`, is confirmed in genuinely Gaia-independent ground-based controls (`0%`-Gaia multi-survey `N = 484`: `+3.73σ`; pure ATLAS `N = 1,075`: `+2.75σ`; `13,909` unique external BG models after removing `801` shared objects), obeys orbit-averaged `|⟨cos ε⟩_Ω| ≈ sin(pole_lat) cos i_p` inside quality-matched (`flags == 0, n_photometry_transits ≥ 40`) bins and remains qualitatively unchanged under `pole_lat2`, passes two orthogonal null controls (equatorial `−0.75σ`, transparent MMRs `−0.36σ`) plus a directional mid-zone gradient control (`−7.66σ`), confirms the `D_peak = 11.39 km` turnover with `0 / 500` exceedances in a non-nested `M0` parametric bootstrap (`p_boot = 0.0020`), remains invariant to NEOWISE `DIAMETER_ERR` propagation (5-pt Gauss-Hermite EIV `11.27 km`, IVW `11.82 km`, `σ_D/D ≤ 15%` `10.88 km`), preserves parameter constraints under 2,000-iteration `0.02 AU` / `0.04 AU` spatial block-bootstraps, and achieves a further `+9.86` (`+10.64` with cavity-width-specific `g_M(x, L_k)`) likelihood improvement with zero extra parameters under a numerically converged (`nx = 400` shift `−0.14 km`) deterministic 4-cavity finite-age PDE calibration.

## Left out

- **Gaia DR4 matching attrition:** Of `55,539` total `gaiadr4.sso_source` spin inversions (`55,510` numbered matching official DPAC counts + `29` unnumbered SSO entries), `2,029` numbered objects lie outside the AstDyS Main Belt proper-element table (`all.syn`: Trojans, Hildas, Hungarias, Mars-crossers, NEAs), leaving `53,481` Main Belt asteroids (`17,400` in 117 AstDyS families + `36,081` pure non-family BG; `0` missing AstDyS `H` values).
- **4-cavity MLE boundary margins:** Excludes asteroids outside `[2.150, 3.278] AU` (e.g., Cybeles beyond 2:1) and within `±0.003 AU` of resonance walls (`N = 34,684` of `36,081` BG; `19,000` of `19,613` `flags == 0`).
- **NEOWISE & external subsets:** `24,347` of `36,081` Gaia BG asteroids (`23,622` inside the 4 cavities) have genuinely fitted NEOWISE diameters (`'D' in FIT_CODE`, `0 / 168,281` rows removed; median across multi-epoch measurements, verified against IVW and 5-pt Gauss-Hermite EIV). External catalogs use only unambiguous-hemisphere convex models (all pole solutions sharing the same sign of `β`: `13,635` BG from `results.txt` in Ďurech+2026, `484` strictly 0%-Gaia subset requiring `Gaia_G == NaN` and `rms_Gaia_G == NaN`, and `1,075` pure ATLAS models in Ďurech+2020, sharing `801` objects with Ďurech+2026 for `13,909` unique external BG asteroids).

## Open questions

1. Can matched Yarkovsky-enabled N-body integrations across all nine MMRs convert our empirical spin-filtering spectrum (especially the intermediate `+10.0%` / `+20.8%` 8:3 cliff) into exact physical transmission and removal probabilities?
2. Can coupling our direct NEOWISE boundary-flux proxy wall asymmetries (`3:1: 65%–68%`, `5:2: 30%–39%`, `2:1: 2.5%–5%`) to magnitude-dependent Granvik et al. (2018) source-complex delivery efficiencies produce a testable prediction of how the NEA retrograde fraction varies with absolute magnitude `H`?
3. Will Rubin Observatory LSST lightcurve inversions extending down to `D ≈ 0.5–1.5 km` track the small-`D` coherence decline down to NEA progenitor sizes and separate stochastic-YORP, collisional-reset, and rotational-fission contributions to `τ_coh(D)`?

## Reproduce

Verify the live 55,539-row ESA Gaia DR4 TAP count, Eos/Koronis Yarkovsky polarity check, and audited `results.json` summary (`requests` required for live TAP check):

```bash
python3 findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/analyze.py --verify-live
```

To re-download all five public archives (~235 MB local cache kept outside git), recompute every statistic, 2,000-iteration individual & spatial block-bootstrap CI, 2,000-replicate 11-covariate quality-aware null simulation, `0.04 AU` spatial block-permutation test, 500-replicate non-nested `M0` parametric bootstrap, out-of-fold reference-conditioned symmetric/asymmetric reliability MLE, NEOWISE EIV sensitivity suite, deterministic 4-cavity finite-age PDE calibration (`nx = 200/400` convergence & continuous `S/2` replenishment sensitivity) & `M4` direct PDE fit, and unfactorized wall-flux proxy, regenerate both publication vector figures, and compile the 9-page LaTeX paper (`numpy`, `scipy`, `requests`, `matplotlib`, `pdflatex`):

```bash
python3 findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/fetch_catalogs.py
python3 findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/analyze.py
python3 findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/make_figures.py
cd findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows && pdflatex paper.tex && pdflatex paper.tex
```

## Corrections

- 2026-12-13: Initial verified submission prepared for Skydex; refined across five independent pre-submission peer-review audits to (i) document Gaia DR4's positive-`pole_lat`, signed-`spin_period`, and retrograde `180°` `pole_lon` convention (explicitly identifying transformed `λ_pole` in instantaneous obliquity), unnumbered SSO entries, axial identifiability of scalar `⟨cos ε⟩_Ω`, and `pole_lat2` robustness; (ii) replace single-cavity Monte Carlo calibration with a deterministic Strang-splitting 4-cavity-width finite-age 1D PDE solver (`nx = 200`, `Δa ∈ [0.00067, 0.00176] AU`), reconcile `g_M(x) = 0.95 + 6.954/[1+(x/0.110)^1.52]` (`rms = 0.042`) directly against its 11-point calibration table (`4.19, 2.53, 1.54, 1.03, 0.96`), verify grid convergence at halved resolution (`nx = 400`: `max |Δg_M| = 0.04`, `D_cross` shift `−0.14 km`), test continuous uniform replenishment (`S/2`) histories (`−5.6` to `−8.6` worse in `2 ln L`), quantify `η_k = v_Y t_age / L_k` cavity-width and `v_Y(10 km) ∈ [0.026, 0.042]` sensitivity, and add a direct single-speed PDE (`M4`); (iii) add 2,000-iteration `0.02 AU` and `0.04 AU` spatial block-bootstrap 95% CIs for `λ_s`, `D_peak`, `D_cross`, and `τ_coh(5 km)`, plus a 500-replicate non-nested `M0` parametric bootstrap (`0 / 500` exceedances, `p_boot = 0.0020`) confirming the turnover significance; (iv) replace factorized wall-flux sums with direct unfactorized individual-asteroid sums `Σ |⟨cos ε_i⟩_Ω| / D_i`, set degenerate `ν₆` (`N_L = 0`) flux fractions to `N/A`, write `F_+^sc`, `F_-^sc`, and `f_ret^sc` explicitly, and tabulate parent `D ≥ 5 km` and `H ≤ 15` wall counts; (v) cross-match Ďurech+2026 and Ďurech+2020 ATLAS BG samples (`801` shared → `13,909` unique external models) and adopt reference-conditioned notation (`s_i^ref, c_i^ref`) for out-of-fold reliability deconvolution (`Δ2lnL = 1,368.6`); and (vi) drop unqualified `28σ` from the manuscript title while separating nominal pooled-proportion `+27.82σ` from spatial block-permutation `p_block = 0.0010`, the inner `ν₆` secular resonance from Jovian MMRs, low/high-albedo splits from spectroscopic taxonomy, and directional mid-zone gradient controls from orthogonal null controls.
