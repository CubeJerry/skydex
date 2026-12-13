---
id: gaia-dr4-kirkwood-yarkovsky-spin-shadows
name: Kirkwood-Gap Yarkovsky Spin Shadows
batch_count: 53481
short_description: 53,481 Gaia DR4 asteroid spins trace a 28σ Kirkwood-gap sawtooth wave, blindly recovering 5 MMRs and spin coherence
subtitle: 53,481 Gaia DR4 spins · 36,081 pure BG · 14,710 multi-survey/ground models · 24,347 NEOWISE diameters
claim: >-
  Across 53,481 AstDyS-matched Gaia DR4 asteroid spin poles (36,081 pure non-family background after removing all
  117 AstDyS families; 22,438 in a 3D super-halo-excised void), diurnal Yarkovsky drift into absorbing Kirkwood
  mean-motion resonances imprints a four-period inverted spin-dipole sawtooth wave (prograde-rich interior to every
  opaque gap, retrograde-rich exterior — opposite in sign to collisional family V-shapes). Stacking the 3:1, 5:2, 7:3,
  and 2:1 gaps yields a +25.75 ± 0.89% prograde cliff across the pure background (62.62% vs. 36.87%, +27.82σ,
  p = 7.43e-172; +28.73% at +23.57σ for zero-flag models; +26.51% at +25.29σ inside the super-halo void). A blind
  step-detector scan with no resonance positions supplied rediscovers 3:1 (+15.1σ), 5:2 (+13.6σ), 7:3 (+12.1σ),
  2:1 (+9.2σ), and 8:3 (+5.7σ) within ≤ 0.006 AU — all five exceeding the maximum noise spike (4.85σ) across 1,000
  full-belt smooth-null permutations (global p_perm < 0.001) — while 7:2, 9:4, and 11:5 return null (−0.42 ± 1.15%,
  −0.36σ). Unbinned 4-cavity MLE gives empirical exponential boundary length λ_s = 0.0434 AU (95% CI 0.0395–0.0481 AU;
  Δ2lnL = 1,092.6 vs. flat null; +825.6 over a smooth 7-covariate baseline; +205.9 vs. linear ramp), matched to
  0.0001 AU by 13,635 independently processed multi-survey models (Ďurech & Hanuš 2026: λ_s = 0.0433 AU, +22.99σ) and
  confirmed in genuinely Gaia-independent ground-based controls (0%-Gaia multi-survey +3.63σ; pure ATLAS +2.75σ).
  Per-asteroid purity deconvolution recovers near-complete wall contrast (A_true = 0.966–0.990) and Boltzmann
  λ_Y = 0.0366 AU (matching Ďurech+2026's 0.0370 AU). Evaluated against secular orbit-averaged obliquity
  |⟨cos ε⟩_Ω| = sin|β| cos i_p, the cliff vanishes below 0.25 and climbs to +47.6% even inside quality-matched
  (flags==0, N_transits ≥ 40) bins. Joint 2D (a_p, D) NEOWISE modeling (N = 23,622) detects a non-monotonic diameter
  turnover at D_peak = 11.39 km (p = 6.53e-8 vs. constant λ; +18.84 vs. power law), constraining population-level
  spin-polarity coherence τ_coh(5 km) ≈ 0.9 Gyr (mean flip interval τ_flip = 2 τ_coh ≈ 1.7 Gyr under symmetric Markov
  flips) without family ages, while NEOWISE (|⟨cos ε⟩_Ω|/D) flux weighting reveals a 63.0%–67.4% retrograde boundary
  asymmetry across the 3:1 resonance walls under equal crossing efficiency.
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
  value: '+25.75 ± 0.89% (+27.8σ)'
  dim: '36,081 pure BG (117 families cut) · p = 7.4e-172'
- label: blind recovery
  value: '5 MMRs (global p_perm < 0.001)'
  dim: '3:1, 5:2, 7:3, 2:1, 8:3 · null max 4.85σ (1,000 trials)'
- label: 4-cavity MLE
  value: 'λ_s = 0.0434 AU (Δ2lnL = 1,093)'
  dim: '+825.6 over 7-cov baseline · deconv λ_Y = 0.0366 AU'
- label: external checks
  value: 'Ďurech+26: λ_s = 0.0433 AU (+23σ)'
  dim: '0%-Gaia multi-survey +3.6σ · pure ATLAS +2.8σ'
- label: size coherence
  value: 'D_peak = 11.39 km (p = 6.5e-8)'
  dim: '23,622 NEOWISE · τ_coh(5 km) ≈ 0.9 Gyr (τ_flip ≈ 1.7 Gyr)'
- label: 3:1 wall flux
  value: '63.0%–67.4% retrograde flux'
  dim: 'NEOWISE (|⟨cos ε⟩_Ω|/D) weighted · D≥5 km & H≤15 walls'
viewer_data:
  export_pill: '53,481 DR4 asteroid spins: 28σ Kirkwood-gap sawtooth (global p < 0.001, D_peak = 11.4 km)'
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
    label: Compiled 6-page research paper (ApJ-Letters / PSJ style PDF)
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
    label: Single-source-of-truth MLE, 1,000-trial permutation, purity-MLE, finite-age MC & wall-flux script
  - path: findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/results.json
    label: Exact audited statistical outputs, 300-iter bootstrap CIs, permutation & MC calibration
  - path: findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/resonance_summary.csv
    label: Machine-readable 9-resonance empirical spin-filtering spectrum table
  - path: findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/README.md
    label: Companion directory guide and LaTeX / archive reproduction instructions
  repo: null
  data_inputs: "Public ESA Gaia DR4 TAP (gaiadr4.sso_source, 55,539 spin inversions: 55,510 numbered + 29 unnumbered), AstDyS-2 proper elements & 117 asteroid families (all.syn, all.famrec), NASA/IPAC IRSA NEOWISE thermal-IR diameters (neowisesbpropv2), Zenodo 22812438 (Ďurech & Hanuš 2026 multi-survey convex lightcurve models combining ground surveys + Gaia DR3), and VizieR J/A+A/643/A59 (Ďurech et al. 2020 pure ATLAS models)."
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
  - Cellino, Galluccio, Muinonen, Tanga et al. (2026, arXiv:2612.05482v2, Section 4.4) — qualitative spin-vs-a scatter plot for validation only; no family removal, no background Kirkwood dipole, no blind scan, no transport modeling
  - Gaia Collaboration / Spoto et al. (2026, arXiv:2612.04578v1) — orbital distributions of 4 asteroid families only; no spin-shadow analysis
  - Ďurech & Hanuš (2026, arXiv:2610.06082v1) — 21,758 multi-survey spin models; full-text check confirms 0 mentions of Kirkwood gaps, 3:1/5:2/7:3/2:1 spin cliffs, or spin shadows
  - Bertinelli, Zhou & Tanga (2026, A&A 707, A135, arXiv:2601.12972) — collisional family-only YORP obliquity evolution
  - OpenAlex & Google Scholar searches ("Kirkwood" "spin shadow" / "sawtooth" "Yarkovsky" / "prograde fraction" "3:1" "5:2" "7:3") and full audit of all 750 existing Skydex findings
  result: No prior detection of belt-wide non-family Kirkwood-gap Yarkovsky spin shadows, blind resonance recovery from spin directions, nine-resonance empirical spin-filtering spectrum, family-independent 2D (a_p, D) spin-coherence turnover, or NEOWISE flux-weighted 3:1 retrograde wall asymmetry found as of 2026-12-13.
reported_to: not yet
---

## Evidence

Diurnal Yarkovsky thermal recoil drives prograde asteroids outward (`da/dt > 0`) and retrograde asteroids inward (`da/dt < 0`). Inside each inter-resonance cavity `[a_L, a_R]` bounded by absorbing Kirkwood mean-motion resonances (MMRs), steady-state 1D two-stream advection–reorientation transport predicts a population-level **inverted spin dipole** opposite in sign to collisional asteroid family V-shapes: because no prograde bodies emerge rightward from an empty left gap (`n_+(a_L) = 0`) and no retrograde bodies emerge leftward from an empty right gap (`n_-(a_R) = 0`), every opaque resonance casts a prograde excess immediately interior (`a_p < a_res`) and a retrograde excess immediately exterior (`a_p > a_res`). Across the Main Belt, this produces a four-period sawtooth wave in prograde spin fraction `f_pro(a_p)` whose spatial width encodes the size-dependent persistence of Yarkovsky spin polarity without depending on collisional family ages.

1. **100% untruncated Gaia DR4 pull & sample reconciliation:** Pulling all **55,539** spin-pole inversions from `gaiadr4.sso_source` (`spin_period IS NOT NULL`, verified 100.0% complete against exact `SELECT COUNT(*) = 55,539` via two `number_mp` slices) recovers all **55,510** accepted numbered-asteroid inversions documented by DPAC (Cellino et al. 2026) plus **29** unnumbered objects. Cross-matching against AstDyS-2 proper elements (`all.syn`, 1,152,208 bodies) and 117 dynamical families (`all.famrec`) yields **53,481** Main Belt asteroids: `17,400` family members and **36,081 pure non-family background (BG)** bodies (**19,613** clean `phot_inversion_flags == 0`; **34,684** inside the four inter-resonance cavities `[2.150, 3.278] AU` outside `±0.003 AU` wall margins). Live TAP verification on Eos (`N = 2,329`: 24.5% vs. 65.8% prograde) and Koronis (`N = 1,213`: 40.9% vs. 71.0%) confirms standard V-shape polarity (`spin_period > 0` = prograde, `β > 0`).
2. **Per-asteroid spin-sense purity model (`N = 15,946`):** Official DPAC validation notes 92% period accuracy and 56% pole agreement within 20° against DAMIT, whereas our observable depends only on spin *sense* (`sign β`). Cross-matching Gaia DR4 against unambiguous models in Ďurech & Hanuš (2026, Zenodo `22812438`) yields **91.26%** overall sign agreement (**96.49%** for `flags == 0`, `N = 9,125`; `84.27%` for `flags > 0`; `95.10%` at `H = 14.5–18.5` for `flags == 0`), while strictly zero-Gaia controls confirm **95.35%** (`N = 43`, Ďurech+2026 `flags == 0`) and **90.35%** (`N = 518`, pure ATLAS Ďurech+2020 `flags == 0`). Fitting a logistic purity model `P_i(correct | sin|β|, flags, ln(1 + N_transits), H, b/a)` (median BG purity `q_i = 2 P_i − 1 = 0.832`) allows us to propagate exact per-asteroid purity directly into both the obliquity tests and the 4-cavity likelihood.
3. **27.8σ belt-wide inverted spin-dipole sawtooth across the pure non-family background:** In `0.03 AU` bins immediately adjacent to the gap walls, `f_pro` drops from `71.4% → 27.5%` across `3:1`, `68.7% → 28.9%` across `5:2`, `64.7% → 29.9%` across `7:3`, and `78.4% → 18.6%` across `2:1` (`3.28–3.37 AU`), while the inner `ν₆` edge (`2.14–2.20 AU`, `N = 979`) is **29.01% prograde / 70.99% retrograde (`z = −13.14σ`)**. Stacking the four major Kirkwood gaps (`3:1, 5:2, 7:3, 2:1`; windows `±0.08, 0.07, 0.06, 0.12 AU` excluding `±0.005 AU` cores):
   - **All Main Belt (`N = 53,481`):** `60.96%` (`6,575 / 10,785`) vs. `36.69%` (`3,092 / 8,428`) → **Δf_pro = +24.28 ± 0.70% (+33.40σ, Fisher p = 7.23 × 10⁻²⁴⁷)**.
   - **Pure non-family BG (`N = 36,081`, 117 families removed):** `62.62%` (`4,367 / 6,974`) vs. `36.87%` (`1,844 / 5,002`) → **Δf_pro = +25.75 ± 0.89% (+27.82σ, p = 7.43 × 10⁻¹⁷²)**.
   - **Clean `flags == 0` BG (`N = 19,613`):** `66.04%` vs. `37.31%` → **Δf_pro = +28.73 ± 1.18% (+23.57σ, p = 1.54 × 10⁻¹²³)**.
   - **Super-halo family-free void (`N = 22,438`, stripping 18 generous 3D `(a_p, e_p, sin i_p)` family halo boxes):** `63.64%` vs. `37.12%` → **Δf_pro = +26.51 ± 1.01% (+25.29σ, p = 1.59 × 10⁻¹⁴²)**.
4. **Blind rediscovery with 1,000-trial global look-elsewhere calibration & smooth-baseline control:** Scanning a two-sided step detector `z(a_p)` (`±0.05 AU`; `±0.09 AU` above `3.22 AU`) across `2.20–3.31 AU` with no resonance positions supplied locks onto **3:1** (`2.496 AU`, offset `−0.006 AU`, `+15.10σ`), **5:2** (`2.824 AU`, `−0.001 AU`, `+13.56σ`), **7:3** (`2.958 AU`, `0.000 AU`, `+12.09σ`), **2:1** (`+9.20σ`), and **8:3** (`2.702 AU`, `−0.003 AU`, `+5.66σ`). Running the entire blind scan across **1,000 simulated catalogs** generated under a smooth 7-covariate non-resonant baseline `f_0(a_p, a_p², a_p³, e_p, sin i_p, H, |β|)` yields null `max z` median `2.43`, 95th percentile `3.41`, 99th percentile `3.87`, and absolute maximum `4.85`: all five detected resonances show **0 / 1,000 exceedances (global p_perm < 0.001)**. Adding the single 4-cavity shadow feature on top of the flexible 7-covariate smooth baseline improves the unbinned log-likelihood by **Δ(2 ln L) = +825.62**.
5. **Independently processed multi-survey replication & genuinely Gaia-independent ground-based controls:**
   - **Ďurech & Hanuš (2026) multi-survey BG (`N = 13,635`; combines ground surveys + Gaia DR3):** `74.24%` vs. `38.03%` → **Δf_pro = +36.21 ± 1.52% (+22.99σ, p = 2.29 × 10⁻¹¹⁶)**; 4-cavity MLE gives **λ_s = 0.0433 AU (95% CI: 0.0411–0.0471 AU)**, matching Gaia DR4 (`0.0434 AU`) to **0.0001 AU**.
   - **Genuinely Gaia-independent ground-based controls:** Strictly zero-Gaia multi-survey BG (`rms_Gaia_G == 0`, `N = 485`) yields **Δf_pro = +37.87 ± 9.59% (+3.63σ, p = 3.70 × 10⁻⁴)**; pure ground-based ATLAS BG (Ďurech et al. 2020, 0% Gaia photometry, `N = 1,075`) yields **Δf_pro = +13.60 ± 5.02% (+2.75σ, p = 8.62 × 10⁻³)**.
6. **Secular orbit-averaged `|⟨cos ε⟩_Ω| = sin|β| cos i_p` test (decoupled from inversion quality):** Instantaneous obliquity satisfies `cos ε = sin β cos i + cos β sin i sin(Ω − λ)`; because ascending nodes `Ω` circulate uniformly over ~10⁵ yr, the Gyr secular Yarkovsky drift factor is strictly `⟨cos ε⟩_Ω = sin β cos i_p`. Across `|⟨cos ε⟩_Ω|` bins `[0, 0.25) → [0.25, 0.50) → [0.50, 0.70) → [0.70, 0.85) → [0.85, 0.95) → [0.95, 1.0]`, the stacked cliff climbs monotonically from `−2.7 ± 4.1%` to `+33.9 ± 1.5%` raw, from `−9.7 ± 14.6%` to **`+42.1 ± 1.9%`** purity-deconvolved (`Δ / q`), and from `−6.7 ± 8.5%` to **`+47.6 ± 2.6%` (`+49.5%` deconvolved)** inside a strictly quality-matched high-SNR subset (`flags == 0` AND `N_transits ≥ 40`), ruling out latitude-dependent inversion quality as the cause. Unambiguous Ďurech+2026 BG models independently confirm the near-equatorial null (`|β| < 15°`: `−5.5 ± 9.0%`, `−0.60σ`).
7. **2D `(a_p, D)` size-dependent coherence turnover & finite-age 1D Monte Carlo calibration:** Combining finite drift horizon `t_age⁻¹` with two-state spin-polarity decorrelation rate `τ_coh(D)⁻¹ ≡ 2γ ∝ D⁻²` (where `τ_coh = τ_flip / 2`) and `v_Y(D) ∝ D⁻¹` gives `λ(D) = λ_peak · 2(D / D_peak) / [1 + (D / D_peak)²]`. Unbinned 2D MLE on all NEOWISE-matched Gaia BG bodies (`N = 23,622`) detects **D_peak = 11.39 km (95% CI: 9.56–13.71 km)** and **λ_peak = 0.0627 AU (0.0556–0.0726 AU)**, beating constant `λ` by **Δ(2 ln L) = +29.20 (`p = 6.53 × 10⁻⁸`, 5.4σ)** and a monotonic power law `λ ∝ D^β` by **+18.84** (`flags == 0`, `N = 12,983`: `D_peak = 11.09 km [9.07, 13.46]`, `λ_peak = 0.0685 AU`, `+19.21` vs. constant). The small-`D` decline holds at fixed apparent magnitude `G_opp` (`[16.5, 17.5)`: `+44.7%` at `5.5–14 km` vs. `+34.2%` at `<5.5 km`; `[17.5, 18.5)`: `+32.9%` vs. `+27.4%`) and recurs in Ďurech+2026. Direct time-dependent 1D Monte Carlo cavity simulations (`t_age = 4.5 Gyr`, `L = 0.33 AU`, `N = 50,000`, `τ_coh = 3.5 (D/10 km)² Gyr`) reproduce the factor-of-two `λ_s / λ_Y` ratio at 3 km (`0.0429` vs. `0.0208 AU`), the peak `λ_s = 0.058–0.066 AU` near `D = 8–11.4 km`, and strong exponential preference over steady-state Boltzmann at large `D` (`Δ2lnL = +342` to `+552`).
8. **Orthogonal dynamical, compositional, and null controls:** Full-strength shadows persist across high-inclination (`sin i_p ≥ 0.22`: `+22.70%`, `+13.52σ`; `sin i_p ≥ 0.28`: `+22.89%`, `+7.32σ`) and high-eccentricity (`e_p ≥ 0.20`: `+28.83%`, `+12.32σ`) orbits, and equally in C-type (`+28.59%`, `+13.19σ`) and S-type (`+34.13%`, `+10.90σ`) bodies at `5–15 km`. High-order `7:2, 9:4, 11:5` MMRs return a stacked null of **−0.42 ± 1.15% (−0.36σ)**, and mid-zone fake cuts (`2.33, 2.66, 2.89, 3.12 AU`) yield the expected negative jump (**−7.90 ± 1.03%**, `−7.66σ`).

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

### Four-cavity unbinned transport MLE & purity-deconvolved replication (300-iter bootstrap 95% CIs)

- **Empirical exponential boundary-layer profile** `f_pro(a_p) = f_0 + (A / 2) · [exp(−(a_R − a_p) / λ_s) − exp(−(a_p − a_L) / λ_s)]`:
  - **Gaia BG all (`N = 34,684`):** `λ_s = 0.0434 AU` (95% CI: `0.0395–0.0481 AU`), `A = 0.710` (`0.653–0.777`), `Δ(2 ln L) = 1,092.57` vs. flat null, `+825.62` on top of a smooth 7-covariate baseline, `+205.88` (`p = 1.09 × 10⁻⁴⁶`) vs. linear ramp.
  - **Gaia BG purity-deconvolved (`p_obs = 0.5 + q_i · (f_true − 0.5)`, `N = 34,684`):** **`A_true = 0.966`**, **`λ_s = 0.0462 AU`**.
  - **Gaia BG `flags == 0` (`N = 19,000`):** `λ_s = 0.0469 AU` (`0.0418–0.0522 AU`), `A = 0.779`, `Δ(2 ln L) = 809.48` (`+122.93` vs. linear).
  - **Super-Halo Void (`N = 21,077`):** `λ_s = 0.0503 AU` (`0.0447–0.0573 AU`), `A = 0.646`, `Δ(2 ln L) = 774.13`.
  - **Ďurech & Hanuš (2026) multi-survey BG (`N = 13,165`):** `λ_s = 0.0433 AU` (`0.0411–0.0471 AU`), `A = 0.990`, `Δ(2 ln L) = 880.82` (`+273.44` vs. linear).
- **Steady-state 1D Boltzmann PDE** `f_pro(u) = f_0 + (A / 2) · u / [1 + (A L / (4 λ_Y)) · (1 − u²)]` (exact solution for boundary contrast `q(±1)/m(±1) = ±A`, `λ_Y = v_Y τ_coh = v_Y / (2γ)`):
  - **Gaia BG all:** `λ_Y = 0.0214 AU` (`0.0185–0.0250 AU`), `A = 0.819`, `Δ(2 ln L) = 1,055.47` (`+168.78` vs. linear).
  - **Gaia BG purity-deconvolved (`N = 34,684`):** **`A_true = 0.990`**, **`λ_Y = 0.0366 AU`** — matching **Ďurech+2026 BG (`λ_Y = 0.0370 AU`)** to `0.0004 AU`.
- **Per-cavity expansion (`flags == 0` Gaia BG) & C/S contrast:** Inner (`ν₆ → 3:1`): `0.0372 AU`; Middle (`3:1 → 5:2`): `0.0394 AU`; Pristine (`5:2 → 7:3`): `0.0963 AU`; Outer (`7:3 → 2:1`): `0.0844 AU`. Matched Middle-Belt `D = 5–12 km`: dark C-complex (`p_V < 0.09`, `N = 1,684`) `λ_s = 0.0605 AU` vs. S-complex (`p_V > 0.16`, `N = 939`) `0.0489 AU`.

### Binned NEOWISE diameter scaling (`flags == 0` Gaia BG, N = 13,350)

| NEOWISE D (km) | Median D (km) | N_bin | Stacked Δf_pro (%) | z | Single-bin λ_s (AU) |
|---|---:|---:|---:|---:|---:|
| 25–500 | 43.3 | 692 | +21.3 ± 6.1 | +3.40σ | 0.0288 |
| 15–25 | 18.0 | 716 | +29.8 ± 6.4 | +4.47σ | 0.0642 |
| 10–15 | 11.6 | 1,542 | +32.5 ± 4.2 | +7.53σ | **0.1104** |
| 7–10 | 8.2 | 2,497 | +35.3 ± 3.3 | +10.30σ | 0.0596 |
| 5–7 | 6.0 | 2,536 | +34.7 ± 3.1 | +10.60σ | 0.0472 |
| 3.5–5 | 4.2 | 2,565 | +30.9 ± 3.3 | +8.91σ | 0.0519 |
| 1–3.5 | 2.8 | 2,802 | +28.5 ± 3.7 | +7.45σ | 0.0392 |

### Flux-weighted resonance wall asymmetries (equal-crossing boundary estimate)

| Escape Hatch | AstDyS H≤15 N_L / N_R | Gaia Wall f_pro^L / f_ret^R (%) | H≤15 Count f_ret (%) | H≤15 Flux (⟨cos ε⟩/D) f_ret (%) | NEOWISE D≥5 km N_L / N_R | D≥5 km Flux (⟨cos ε⟩/D) f_ret (%) |
|---|---:|---:|---:|---:|---:|---:|
| **ν₆** | 0 / 1,072 | 0.0 / 69.5 | 100.0 | 100.0 | 0 / 147 | **100.0%** |
| **3:1** | 1,802 / 3,561 | 63.5 / 63.7 | 66.5 | 67.4 | 502 / 736 | **63.0%** |
| **5:2** | 4,356 / 2,152 | 65.5 / 67.2 | 33.7 | 32.9 | 2,007 / 870 | **31.7%** |
| **7:3** | 1,943 / 5,002 | 63.1 / 70.0 | 74.1 | 77.4 | 782 / 2,213 | **77.5%** |
| **2:1** | 4,637 / 112 | 72.8 / 80.7 | 2.6 | 2.4 | 3,800 / 109 | **2.8%** |

## Inferred

1. **Family-independent constraint on spin-polarity coherence:** Under our consistent two-state decorrelation convention (`τ_coh ≡ (2γ)⁻¹ = τ_flip / 2`), setting `τ_coh(D_peak) ≈ t_age ≈ 4.5 Gyr` at `D_peak = 11.1–11.4 km` constrains the population-level effective spin-polarity coherence time `τ_coh(D) ≈ 0.9 Gyr × (D / 5 km)² ≈ 35–37 Myr × (D / 1 km)²` (corresponding to a mean waiting time between full polarity reversals `τ_flip = 2 τ_coh ≈ 1.7 Gyr` at 5 km / ~70 Myr at 1 km under symmetric Markov flips), while `λ_peak = 0.0627–0.0685 AU` matches our finite-age 1D Monte Carlo peak (`0.058–0.066 AU`). Because background asteroids experience a combination of stochastic YORP (Statler 2009; Bottke et al. 2015), deterministic YORP obliquity evolution, collisional spin reorientation, and finite collisional residence times, `τ_coh(D)` directly constrains the net persistence of Yarkovsky drift polarity independently of family ages; its ~10–20× enhancement over static-YORP timescales (`2–4 Myr` at 1 km; Vokrouhlický et al. 2015) is quantitatively consistent with strong stochastic-YORP deceleration plus collisional resets.
2. **Empirical spin-filtering tomography of Jovian resonances:** Background spin shadows reconstruct the belt's resonant boundaries blindly from rotation directions alone (global `p_perm < 0.001` for 3:1, 5:2, 7:3, 2:1, and 8:3) while returning null across 7:2, 9:4, and 11:5. Converting these empirical spin-filtering contrasts into exact physical crossing/ejection probabilities (accounting for Granvik et al. 2018 dynamical complexes) is a direct target for matched Yarkovsky N-body experiments.
3. **Asymmetric wall fluxes feeding NEA escape hatches:** Even after weighting by albedo-unbiased NEOWISE Yarkovsky flux (`|⟨cos ε⟩_Ω| / D` for complete `D ≥ 5 km` walls) as well as `H ≤ 15` walls, the **3:1 resonance** exhibits a **63.0%–67.4% retrograde boundary-flux asymmetry** under equal crossing efficiency (driven by the ~2× denser Middle Belt exterior wall), proving that two-sided MMRs do not feed symmetric 50/50 spin fluxes into NEO delivery channels. Translating these wall asymmetries into a global NEA retrograde fraction (cf. `69 ± 6%` in La Spina et al. 2004) requires coupling them to magnitude-dependent source-complex weights (Granvik et al. 2018 Table 4) and full N-body delivery efficiencies.

## Confidence

High (computed). The pure non-family background signal reaches **+27.82σ (`p = 7.43 × 10⁻¹⁷²`, `Δ(2 ln L) = 1,092.6`)**, survives regressing out a smooth 7-covariate baseline (`+825.62`) and stripping 18 generous 3D family super-halos (`+25.29σ`), passes a 1,000-trial global look-elsewhere permutation test (`global p_perm < 0.001` for all five blindly recovered MMRs), replicates to `0.0001 AU` in `λ_s` across 13,635 independently processed multi-survey models (`+22.99σ`) and `0.0004 AU` in purity-deconvolved `λ_Y`, is confirmed in genuinely Gaia-independent ground-based catalogs (`0%`-Gaia multi-survey `+3.63σ`; pure ATLAS `+2.75σ`), obeys the secular `|⟨cos ε⟩_Ω| = sin|β| cos i_p` law inside quality-matched (`flags == 0, N_transits ≥ 40`) bins, returns null on transparent high-order MMRs (`−0.36σ`), and matches finite-age 1D transport Monte Carlo calibration in both `D_peak = 11.4 km` (`p = 6.53 × 10⁻⁸`) and `λ_peak = 0.063–0.069 AU`.

## Left out

- **Gaia DR4 matching attrition:** Of `55,539` total `gaiadr4.sso_source` spin inversions (`55,510` numbered matching official DPAC counts + `29` unnumbered), `2,029` numbered objects lie outside the AstDyS Main Belt proper-element table (`all.syn`: Trojans, Hildas, Hungarias, Mars-crossers, NEAs), leaving `53,481` Main Belt asteroids (`17,400` in 117 AstDyS families + `36,081` pure non-family BG).
- **4-cavity MLE boundary margins:** Excludes asteroids outside `[2.150, 3.278] AU` (e.g., Cybeles beyond 2:1) and within `±0.003 AU` of resonance walls (`N = 34,684` of `36,081` BG; `19,000` of `19,613` `flags == 0`).
- **NEOWISE & external subsets:** `24,347` of `36,081` Gaia BG asteroids (`23,622` inside the 4 cavities) have NEOWISE diameters. External catalogs use only unambiguous-hemisphere convex models (all pole solutions sharing the same sign of `β`: `13,635` BG in Ďurech+2026, `485` strictly 0%-Gaia, and `1,075` pure ATLAS in Ďurech+2020).

## Open questions

1. Can matched Yarkovsky-enabled N-body integrations across all nine MMRs convert our empirical spin-filtering spectrum (especially the intermediate `+10.0%` / `+20.8%` 8:3 cliff) into exact physical transmission and removal probabilities?
2. Can coupling our NEOWISE flux-weighted wall asymmetries (`3:1: 63%–67%`, `5:2: 32%–34%`, `2:1: 2%–3%`) to magnitude-dependent Granvik et al. (2018) source-complex delivery efficiencies produce a testable prediction of how the NEA retrograde fraction varies with absolute magnitude `H`?
3. Will Rubin Observatory LSST lightcurve inversions extending down to `D ≈ 0.5–1.5 km` track the small-`D` coherence decline down to NEA progenitor sizes and separate stochastic-YORP, collisional-reset, and rotational-fission contributions to `τ_coh(D)`?

## Reproduce

Verify the live 55,539-row ESA Gaia DR4 TAP count, Eos/Koronis Yarkovsky polarity check, and audited `results.json` summary (`requests` required for live TAP check):

```bash
python3 findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/analyze.py --verify-live
```

To re-download all five public archives (~235 MB local cache kept outside git), recompute every statistic, 300-iteration bootstrap CI, 1,000-trial global permutation test, purity-deconvolved MLE, and finite-age Monte Carlo calibration, regenerate both publication vector figures, and compile the 6-page LaTeX paper (`numpy`, `scipy`, `requests`, `matplotlib`, `pdflatex`):

```bash
python3 findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/fetch_catalogs.py
python3 findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/analyze.py
python3 findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/make_figures.py
cd findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows && pdflatex paper.tex && pdflatex paper.tex
```

## Corrections

- 2026-12-13: Initial verified submission prepared for Skydex; refined prior to PR to add 1,000-trial global look-elsewhere permutation calibration, smooth 7-covariate baseline control, per-asteroid purity-deconvolved 4-cavity MLE, secular orbit-averaged `|⟨cos ε⟩_Ω|` quality-matched verification, finite-age 1D transport Monte Carlo calibration, consistent `τ_coh = (2γ)⁻¹ = τ_flip / 2` convention, and NEOWISE flux-weighted wall asymmetries.
