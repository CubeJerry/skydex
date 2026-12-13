---
id: gaia-dr4-kirkwood-yarkovsky-spin-shadows
name: Kirkwood-Gap Yarkovsky Spin Shadows
batch_count: 53481
short_description: 53,481 Gaia DR4 asteroid spins trace a 28σ sawtooth across Kirkwood gaps, measuring stochastic YORP and NEA bias
subtitle: 53,481 Gaia DR4 spins · 36,081 non-family BG · 14,710 ground-based models · 24,347 NEOWISE diameters
claim: >-
  Across 53,481 AstDyS-matched Gaia DR4 asteroid spin poles (36,081 pure non-family background after removing all
  117 AstDyS families; 22,438 in a 3D super-halo-excised void), diurnal Yarkovsky drift into absorbing Kirkwood
  mean-motion resonances imprints a four-period inverted spin-dipole sawtooth wave (prograde-rich interior to every
  opaque gap, retrograde-rich exterior — opposite in sign to collisional family V-shapes). Stacking the 3:1, 5:2, 7:3,
  and 2:1 gaps yields a +25.75 ± 0.89% prograde cliff across the pure background (62.62% vs. 36.87%, +27.82σ,
  p = 7.43e-172; +28.73% at +23.57σ for 96.5%-pure flags==0 models; +26.51% at +25.29σ inside the super-halo void).
  Unbinned 4-cavity maximum-likelihood estimation measures an exponential shadow length λ_s = 0.0434 AU (95% CI
  0.0395–0.0481 AU; Δ2lnL = 1,092.6 vs. flat null; +205.9, p = 1.09e-46 vs. linear ramp), matched to 0.0001 AU by
  13,635 independent ground-based multi-survey background models (Ďurech & Hanuš 2026: λ_s = 0.0433 AU, +22.99σ) and
  replicated in strictly 0%-Gaia multi-survey (+3.63σ) and pure ATLAS (+2.75σ) subsets. The cliff vanishes for
  near-equatorial poles (|β| < 15° null: −3.07 ± 4.07%, −0.75σ) and transparent high-order MMRs (7:2, 9:4, 11:5:
  −0.42 ± 1.15%, −0.36σ), detects partial opacity at 8:3 (+5.34σ), exhibits the predicted non-monotonic Yarkovsky–YORP
  turnover in NEOWISE diameters at D_peak = 11.39 km (p = 6.53e-8 vs. constant λ; τ_flip(5 km) ≈ 0.9 Gyr ≈ 10–20× static
  YORP without family ages), and reveals a 68.6% retrograde injection bias at the 3:1 hatch (74.0% total NEA budget).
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
- label: 4-cavity MLE
  value: 'λ_s = 0.0434 AU (Δ2lnL = 1,093)'
  dim: '95% CI [0.040, 0.048] · +205.9 vs. linear (p = 1.1e-46)'
- label: ground-based
  value: 'Ďurech+26: λ_s = 0.0433 AU (+23σ)'
  dim: '0%-Gaia multi-survey +3.6σ · pure ATLAS +2.8σ'
- label: YORP turnover
  value: 'D_peak = 11.39 km (p = 6.5e-8)'
  dim: '23,622 NEOWISE · τ_flip(5 km) ≈ 0.9 Gyr (10–20× YORP)'
- label: resonance map
  value: '4 opaque · 8:3 semi (+5.3σ)'
  dim: '3 transparent MMRs null −0.42% · |β|<15° null −3.1%'
- label: NEA spin budget
  value: '74.0% retrograde (3:1 = 68.6%)'
  dim: '92,465 AstDyS H≤15 walls · matches La Spina+04 (69±6%)'
viewer_data:
  export_pill: '53,481 DR4 asteroid spins: 28σ Kirkwood-gap Yarkovsky sawtooth (λ_s = 0.043 AU, D_peak = 11.4 km)'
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
    label: Vector PDF Figure 2 (diurnal cos ε law, NEOWISE D turnover, adversarial forest controls)
  - path: findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/make_figures.py
    label: Publication vector figure generator (rebuilds both PDF figures from results.json)
  - path: findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/fetch_catalogs.py
    label: End-to-end ESA Gaia DR4 TAP + AstDyS + IRSA NEOWISE + Zenodo + VizieR archive fetcher
  - path: findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/analyze.py
    label: Single-source-of-truth Boltzmann/2D MLE, blind scan, purity calibration & NEA budget script
  - path: findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/results.json
    label: Exact audited statistical outputs and 300-iteration bootstrap 95% confidence intervals
  - path: findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/resonance_summary.csv
    label: Machine-readable 9-resonance dynamical opacity spectrum table
  - path: findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/README.md
    label: Companion directory guide and LaTeX / archive reproduction instructions
  repo: null
  data_inputs: Public ESA Gaia DR4 TAP (gaiadr4.sso_source, 55,539 spin inversions), AstDyS-2 proper elements & 117 asteroid families (all.syn, all.famrec), NASA/IPAC IRSA NEOWISE thermal-IR diameters (neowisesbpropv2), Zenodo 22812438 (Ďurech & Hanuš 2026 multi-survey convex lightcurve models), and VizieR J/A+A/643/A59 (Ďurech et al. 2020 pure ATLAS models).
credit:
  observed_by: ESA Gaia Mission (DR4), NASA NEOWISE, ATLAS, Pan-STARRS, ZTF, and ground-based lightcurve observers
  measured_by: ESA Gaia DPAC (CU4 SSO inversion pipeline), AstDyS-2 (Milani et al. 2014), NEOWISE (Masiero et al. 2011), Ďurech & Hanuš (2026), Ďurech et al. (2020)
  found_by: Jerry Jiaheng Chen (@CubeJerry)
data:
  survey: ESA Gaia DR4, AstDyS-2, NASA NEOWISE, Multi-Survey Lightcurve Inversion (DAMIT/Zenodo), ATLAS
  release: Gaia DR4 (December 2026), AstDyS-2 synthetic proper elements, NEOWISE SBProp v2, Zenodo 22812438 (2026), VizieR J/A+A/643/A59 (2020)
  usage_rules: Public archive catalogs; no proprietary pixels or restricted products.
known_check:
  date: '2026-12-13'
  sources:
  - Cellino, Galluccio, Muinonen, Tanga et al. (2026, arXiv:2612.05482v2, Section 4.4) — qualitative spin-vs-a scatter plot for validation only; no family removal, no background Kirkwood dipole, no opacity spectrum, no Boltzmann/YORP modeling
  - Gaia Collaboration / Spoto et al. (2026, arXiv:2612.04578v1) — orbital distributions of 4 asteroid families only; no spin poles or background Kirkwood analysis
  - Ďurech & Hanuš (2026, arXiv:2610.06082v1) — 21,758 multi-survey spin models; full-text check confirms 0 mentions of Kirkwood gaps, 3:1/5:2/7:3/2:1 spin cliffs, or spin shadows
  - Bertinelli, Zhou & Tanga (2026, A&A 707, A135, arXiv:2601.12972) — collisional family-only YORP obliquity evolution (does not analyze non-family background or Kirkwood-gap shadows)
  - OpenAlex & Google Scholar searches ("Kirkwood" "spin shadow" / "sawtooth" "Yarkovsky" / "prograde fraction" "3:1" "5:2" "7:3") and full audit of all 745 existing Skydex findings
  result: No prior detection of belt-wide non-family Kirkwood-gap Yarkovsky spin shadows, nine-resonance dynamical opacity spectrum, family-age-independent 2D (a_p, D) stochastic-YORP turnover, or AstDyS-weighted 3:1 retrograde NEA spin-injection asymmetry found as of 2026-12-13.
reported_to: not yet
---

## Evidence

Diurnal Yarkovsky thermal recoil drives prograde asteroids outward (`da/dt > 0`) and retrograde asteroids inward (`da/dt < 0`). Inside each inter-resonance cavity `[a_L, a_R]` bounded by absorbing Kirkwood mean-motion resonances (MMRs), steady-state 1D advection–spin-flip Boltzmann transport predicts an **inverted spin dipole** opposite in sign to collisional asteroid family V-shapes: because no prograde bodies can emerge rightward from the empty left gap (`n_+(a_L) = 0`) and no retrograde bodies can emerge leftward from the empty right gap (`n_-(a_R) = 0`), every opaque resonance casts a prograde excess immediately interior (`a_p < a_res`) and a retrograde excess immediately exterior (`a_p > a_res`). Across the Main Belt, this generates a four-period sawtooth wave in prograde spin fraction `f_pro(a_p)` whose spatial decay length directly encodes the YORP spin-reorientation timescale independent of collisional family ages.

1. **100% untruncated Gaia DR4 pull & live sign-convention calibration:** Pulling all **55,539** spin-pole inversions from `gaiadr4.sso_source` (`spin_period IS NOT NULL`, verified 100.0% complete against exact `SELECT COUNT(*) = 55,539` via two `number_mp` slices) and cross-matching against AstDyS-2 synthetic proper elements (`all.syn`, 1,152,208 asteroids) and 117 dynamical families (`all.famrec`) yields **53,481** Main Belt asteroids: `17,400` family members and **36,081 pure non-family background (BG)** asteroids (**19,613** clean `phot_inversion_flags == 0`). Live calibration on the Eos (`N = 2,329`: 24.5% prograde interior vs. 65.8% exterior) and Koronis (`N = 1,213`: 40.9% vs. 71.0%) families confirms standard V-shape polarity (`spin_period > 0` = prograde, ecliptic latitude `β > 0`).
2. **Empirical spin-sense purity calibration against ground-based convex lightcurve inversions (`N = 15,946`):** Cross-matching Gaia DR4 against unambiguous models in Ďurech & Hanuš (2026, Zenodo `22812438`) yields **91.26%** overall sign agreement (purity `q = 2 p_agree − 1 = 0.8253`), rising to **96.49%** (`N = 9,125`) for `phot_inversion_flags == 0` versus `84.27%` (`N = 6,821`) for `flags > 0`. Critically, `flags == 0` retains **93.4–97.8%** accuracy across every absolute magnitude bin (`95.10%` even at `H = 14.5–18.5`), and agrees at **95.35%** (`N = 43`) against strictly zero-Gaia multi-survey models and **90.35%** (`N = 518`) against pure ground-based ATLAS models (Ďurech et al. 2020, VizieR `J/A+A/643/A59`).
3. **27.8σ belt-wide inverted spin-dipole sawtooth across the pure non-family background:** Stacking the four major absorbing Kirkwood gaps (`3:1, 5:2, 7:3, 2:1`; symmetric windows `±0.08, 0.07, 0.06, 0.12 AU` excluding `±0.005 AU` cores):
   - **All Main Belt (`N = 53,481`):** `f_pro = 60.96%` (`6,575 / 10,785`) interior vs. `36.69%` (`3,092 / 8,428`) exterior → **Δf_pro = +24.28 ± 0.70% (+33.40σ, Fisher p = 7.23 × 10⁻²⁴⁷)**.
   - **Pure non-family background (`N = 36,081`, all 117 AstDyS families removed):** `f_pro = 62.62%` (`4,367 / 6,974`) vs. `36.87%` (`1,844 / 5,002`) → **Δf_pro = +25.75 ± 0.89% (+27.82σ, p = 7.43 × 10⁻¹⁷²)**.
   - **Clean `flags == 0` background (`N = 19,613`):** `66.04%` vs. `37.31%` → **Δf_pro = +28.73 ± 1.18% (+23.57σ, p = 1.54 × 10⁻¹²³)**.
   - **Super-halo family-free void (`N = 22,438`, stripping 18 generous 3D `(a_p, e_p, sin i_p)` boxes around major & ghost families):** `63.64%` vs. `37.12%` → **Δf_pro = +26.51 ± 1.01% (+25.29σ, p = 1.59 × 10⁻¹⁴²)**. Removing families *increases* the cliff because family V-shapes carry the opposite dipole sign.
   - **One-sided inner `ν₆` secular resonance edge (`2.14–2.20 AU`, `N = 979` BG):** **29.01% prograde / 70.99% retrograde** (`z = −13.14σ`).
4. **Blind step-detector rediscovery (zero resonance locations supplied):** Scanning a two-sided step statistic `z(a_p)` (`±0.05 AU`; `±0.09 AU` near 2:1) across `2.20–3.31 AU` on the Gaia BG recovers every major Kirkwood gap automatically above `+4σ`: **3:1** (`2.496 AU`, offset `−0.006 AU`, `+15.10σ`), **5:2** (`2.824 AU`, `−0.001 AU`, `+13.56σ`), **7:3** (`2.958 AU`, `0.000 AU`, `+12.09σ`), **8:3** (`2.702 AU`, `−0.003 AU`, `+5.66σ`), plus **2:1** (`3.278 AU`, `+9.20σ`, `Δf_pro = +52.2%`).
5. **Independent cross-instrument & strictly zero-Gaia replication:**
   - **Ďurech & Hanuš (2026) multi-survey BG (`N = 13,635`):** `L = 74.24%` vs. `R = 38.03%` → **Δf_pro = +36.21 ± 1.52% (+22.99σ, p = 2.29 × 10⁻¹¹⁶)**; 4-cavity unbinned MLE gives **λ_s = 0.0433 AU (95% CI: 0.0411–0.0471 AU)**, agreeing with Gaia DR4 (`λ_s = 0.0434 AU`) to **0.0001 AU**.
   - **Strictly zero-Gaia multi-survey BG (`rms_Gaia_G == 0`, `N = 485`):** `66.07%` vs. `28.21%` → **Δf_pro = +37.87 ± 9.59% (+3.63σ, p = 3.70 × 10⁻⁴)**.
   - **Pure ground-based ATLAS BG (Ďurech+2020, 0% Gaia photometry, `N = 1,075`):** `78.35%` vs. `64.75%` → **Δf_pro = +13.60 ± 5.02% (+2.75σ, p = 8.62 × 10⁻³)**.
6. **Diurnal Yarkovsky `cos ε ≈ sin |β|` scaling & equatorial null:** Because diurnal Yarkovsky drift scales as `da/dt ∝ cos ε`, near-equatorial poles (`|β| < 15°`) cannot drift coherently. They return a dead-flat null in both **Gaia DR4 BG (`Δf_pro = −3.07 ± 4.07%`, `−0.75σ`)** and **Ďurech+2026 BG (`−5.50 ± 8.95%`, `−0.60σ`)**, then climb linearly with `sin |β|` to **`+33.51 ± 1.43%` (`+21.91σ`, `+37.2%` purity-deconvolved)** at `75°–90°` in Gaia and **`+42.40 ± 2.50%` (`+15.18σ`)** at `60°–75°` in Ďurech+2026. Simultaneously, the belt-wide mean prograde fraction shifts from `57.3%` (Gaia) / `70.0%` (Ďurech+26) at `|β| = 30°–45°` (prograde `s₆` Slivan-state capture) down to `44.1%` / `38.5%` at `75°–90°` (unimpeded retrograde YORP sink).
7. **2D `(a_p, D)` Stochastic-YORP turnover with NEOWISE diameters (decoupled from brightness):** Combining age-limited Yarkovsky drift (`∝ 1/D` at large `D`) with YORP spin-flip drift (`∝ D` at small `D`) predicts a non-monotonic shadow-length peak `λ(D) = λ_peak · 2(D / D_peak) / [1 + (D / D_peak)²]`. Unbinned 2D MLE on all NEOWISE-matched Gaia BG bodies (`N = 23,622`) detects **D_peak = 11.39 km (95% CI: 9.56–13.71 km)** and **λ_peak = 0.0627 AU (0.0556–0.0726 AU)**, beating constant `λ` by **Δ(2 ln L) = +29.20 (`p = 6.53 × 10⁻⁸`, 5.4σ)** and a monotonic power law `λ ∝ D^β` by **+18.84**. Clean `flags == 0` NEOWISE BG (`N = 12,983`) recovers identical parameters: **D_peak = 11.09 km (9.07–13.46 km)**, **λ_peak = 0.0685 AU (0.0590–0.0800 AU)**, `Δ(2 ln L) = +19.21` (`p = 1.17 × 10⁻⁵`) vs. constant and `+16.22` vs. power law. Decoupling size from apparent opposition magnitude `G_opp = H + 5 log₁₀[a_p(a_p − 1)]` confirms the turnover at fixed brightness (`G_opp ∈ [16.5, 17.5)`, `N = 4,679`: `D = 5.5–14 km` yields `+44.7 ± 3.3%` vs. `D < 5.5 km` `+34.2 ± 3.7%`; `G_opp ∈ [17.5, 18.5)`, `N = 5,052`: `+32.9 ± 3.5%` vs. `+27.4 ± 3.1%`), and Ďurech+2026 shows the identical peak.
8. **Orthogonal dynamical, compositional, and null controls:** The stacked cliff remains full-strength across high-inclination (`sin i_p ≥ 0.22`: `+22.70%`, `+13.52σ`; `sin i_p ≥ 0.28`: `+22.89%`, `+7.32σ`) and high-eccentricity (`e_p ≥ 0.20`: `+28.83%`, `+12.32σ`) orbits, and across both C-complex (`p_V < 0.09`, `D = 5–15 km`: `+28.59%`, `+13.19σ`) and S-complex (`p_V > 0.16`, `D = 5–15 km`: `+34.13%`, `+10.90σ`) bodies. Transparent high-order MMRs (`7:2, 9:4, 11:5`) return a stacked null of **−0.42 ± 1.15% (−0.36σ)**, while fake cuts placed at cavity midpoints (`2.33, 2.66, 2.89, 3.12 AU`) yield the expected negative jump (**−7.90 ± 1.03%**, `−7.66σ`) from the positive intra-cavity slope.

## Measured

### Nine-resonance dynamical opacity spectrum (pure non-family background)

| MMR | a_res (AU) | Order | Class | Gaia BG f_pro^L (%) | Gaia BG f_pro^R (%) | Δf_pro BG (%) | z_BG | Δf_pro Void (%) | Δf_pro Ďurech+26 (%) |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| **2:1** | 3.278 | 1 | Opaque | 70.8 (1,561) | 18.6 (70) | +52.2 ± 4.8 | +9.20σ | +52.5 | +60.9 |
| **7:3** | 2.958 | 4 | Opaque | 63.1 (479) | 29.8 (916) | +33.2 ± 2.7 | +11.98σ | +33.9 | +53.3 |
| **5:2** | 2.825 | 3 | Opaque | 65.5 (1,286) | 32.8 (595) | +32.7 ± 2.3 | +13.26σ | +33.9 | +53.7 |
| **3:1** | 2.502 | 2 | Opaque | 63.5 (1,088) | 36.3 (2,087) | +27.2 ± 1.8 | +14.63σ | +29.5 | +41.9 |
| **8:3** | 2.705 | 5 | Semi-transparent | 58.0 (1,356) | 47.9 (1,471) | +10.0 ± 1.9 | +5.34σ | +9.7 | +20.8 |
| **10:3** | 2.331 | 7 | Weakly leaky | 49.4 (1,674) | 45.0 (1,543) | +4.4 ± 1.8 | +2.51σ | −5.1 | +7.7 |
| **7:2** | 2.257 | 5 | Transparent | 50.9 (1,591) | 52.2 (1,794) | −1.3 ± 1.7 | −0.77σ | +1.7 | +4.6 |
| **9:4** | 3.030 | 5 | Transparent | 39.7 (703) | 44.1 (1,065) | −4.4 ± 2.4 | −1.85σ | −2.6 | −8.2 |
| **11:5** | 3.075 | 6 | Transparent | 43.6 (1,057) | 41.6 (1,439) | +2.0 ± 2.0 | +0.99σ | +3.4 | +8.3 |

### Four-cavity unbinned transport MLE (300-iteration bootstrap 95% CIs)

- **Exponential boundary-layer shadow** `f_pro(a_p) = f_0 + (A / 2) · [exp(−(a_R − a_p) / λ_s) − exp(−(a_p − a_L) / λ_s)]`:
  - **Gaia BG all (`N = 34,684`):** `λ_s = 0.0434 AU` (95% CI: `0.0395–0.0481 AU`), `A = 0.710` (`0.653–0.777`), `Δ(2 ln L) = 1,092.57` vs. flat null, `+205.88` (`p = 1.09 × 10⁻⁴⁶`) vs. linear ramp.
  - **Gaia BG `flags == 0` (`N = 19,000`):** `λ_s = 0.0469 AU` (`0.0418–0.0522 AU`), `A = 0.779`, `Δ(2 ln L) = 809.48` (`+122.93`, `p = 1.44 × 10⁻²⁸` vs. linear).
  - **Gaia BG `flags == 0, |β| ≥ 50°` (`N = 12,915`):** `λ_s = 0.0524 AU` (`0.0468–0.0598 AU`), `A = 0.826`, `Δ(2 ln L) = 741.82` (`+88.99` vs. linear).
  - **Super-Halo Void (`N = 21,077`):** `λ_s = 0.0503 AU` (`0.0447–0.0573 AU`), `A = 0.646`, `Δ(2 ln L) = 774.13` (`+75.73` vs. linear).
  - **Ďurech & Hanuš (2026) BG (`N = 13,165`):** `λ_s = 0.0433 AU` (`0.0411–0.0471 AU`), `A = 0.990`, `Δ(2 ln L) = 880.82` (`+273.44`, `p = 2.02 × 10⁻⁶¹` vs. linear).
- **Steady-state 1D Boltzmann PDE** `f_pro(u) = f_0 + (A / 2) · u / [1 + (A L / (4 λ_Y)) · (1 − u²)]`:
  - **Gaia BG all:** `λ_Y = 0.0214 AU` (`0.0185–0.0250 AU`), `A = 0.819`, `Δ(2 ln L) = 1,055.47` (`+168.78`, `p = 1.37 × 10⁻³⁸` vs. linear).
  - **Gaia BG `flags == 0`:** `λ_Y = 0.0280 AU` (`0.0233–0.0333 AU`), `A = 0.862`, `Δ(2 ln L) = 789.45`.
  - **Ďurech+2026 BG:** `λ_Y = 0.0370 AU` (`0.0328–0.0427 AU`), `Δ(2 ln L) = 811.72`.
- **Per-cavity shadow expansion (`flags == 0` Gaia BG) & C/S density contrast:**
  - Inner (`ν₆ → 3:1`): `λ_s = 0.0372 AU`; Middle (`3:1 → 5:2`): `0.0394 AU`; Pristine (`5:2 → 7:3`): `0.0963 AU`; Outer (`7:3 → 2:1`): `0.0844 AU` (reflecting larger outer-belt `D` near `D_peak` plus heliocentric YORP weakening `λ_YORP ∝ a^(+3/2)`).
  - Matched Middle-Belt `D = 5–12 km`: dark C-complex (`p_V < 0.09`, `N = 1,684`, med. `7.0 km`) gives `λ_s = 0.0605 AU` vs. rocky S-complex (`p_V > 0.16`, `N = 939`, med. `6.2 km`) `λ_s = 0.0489 AU` (~24% wider shadow in lower-density C-types).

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

### Unbiased Main-Belt-to-NEA retrograde spin-injection budget (`AstDyS H ≤ 15.0`, N = 92,465)

| Escape Hatch | AstDyS N_L | Gaia Wall f_pro^L (%) | AstDyS N_R | Gaia Wall f_ret^R (%) | Injected f_ret (%) | Granvik+18 Weight |
|---|---:|---:|---:|---:|---:|---:|
| **ν₆** | 0 | 0.0 | 1,072 | 69.5 | **100.0%** | 0.43 |
| **3:1** | 768 | 68.0 | 1,638 | 69.7 | **68.6%** | 0.23 |
| **5:2** | 2,360 | 66.3 | 1,365 | 67.4 | **37.0%** | 0.06 |
| **7:3** | 1,532 | 65.9 | 4,011 | 73.5 | **74.5%** | 0.00 |
| **2:1** | 2,085 | 77.8 | 44 | 79.2 | **2.1%** | 0.02 |
| **Resonant hatches weighted** | — | — | — | — | **82.5%** | 0.74 |
| **Total NEA budget (+26% high-i/IMC @ 50%)** | — | — | — | — | **74.0%** | 1.00 |

## Inferred

1. **Family-age-independent measurement of stochastic YORP:** Setting the turnover crossover `τ_flip(D_peak) = t_age ≈ 4.5 Gyr` with our measured `D_peak = 11.1–11.4 km` yields `τ_flip(D) ≈ 0.9 Gyr × (D / 5 km)² ≈ 35–37 Myr × (D / 1 km)²`. Because canonical static-YORP spin-evolution times for 1 km Main Belt asteroids at `a ≈ 2.6 AU` are `2–4 Myr` (Vokrouhlický et al. 2015), this implies `τ_flip / τ_YORP ≈ 10–20` — a direct, belt-wide confirmation of stochastic-YORP deceleration (Statler 2009; Bottke et al. 2015) completely decoupled from collisional family ages. Independently, our measured vertical peak `λ_peak = 0.0627–0.0685 AU` matches the zero-free-parameter thermal prediction `(1/2) v_Y(11.4 km) · 4.5 Gyr ≈ 0.067 AU` to within ~10%.
2. **Direct dynamical opacity tomography of Jovian resonances:** Background spin shadows turn the Main Belt into a passive detector of long-term orbital stability. Orders 1–4 (`2:1, 3:1, 5:2, 7:3`) act as nearly opaque sinks; the 5th-order `8:3` resonance (`2.705 AU`) is quantitatively semi-transparent (`+10.0%` Gaia BG / `+20.8%` Ďurech+26, implying ~30–40% ejection during slow Yarkovsky crossing); and high-order `7:2, 9:4, 11:5` transmit drifting bodies without measurable shadowing.
3. **Why Near-Earth Asteroids are ~70% retrograde:** Because prograde bodies enter a two-sided resonance exclusively from its interior wall while retrograde bodies enter exclusively from its exterior wall, the Middle Belt wall exterior to `3:1` (`N_R = 1,638`) outnumbers the Inner Belt wall interior to `3:1` (`N_L = 768`) by `2.13×`. Consequently, the `3:1` escape hatch does **not** inject 50/50 spins as classically assumed — it injects **68.6% retrograde** bodies. Combining all resonant escape hatches under Granvik et al. (2018) delivery weights (`82.5%` retrograde) with ~26% high-inclination / IMC sources at 50/50 predicts **74.0% retrograde NEAs**, naturally matching the `69 ± 6%` observed excess (La Spina et al. 2004).

## Confidence

High (computed). The pure non-family background signal reaches **+27.82σ (`p = 7.43 × 10⁻¹⁷²`, `Δ(2 ln L) = 1,092.6`)**, rejects linear ramps at **`p = 1.09 × 10⁻⁴⁶`**, survives stripping 18 generous 3D family super-halos (`+25.29σ`), replicates to `0.0001 AU` in `λ_s` across 13,635 independent multi-survey models (`+22.99σ`) plus strictly 0%-Gaia multi-survey (`+3.63σ`) and pure ATLAS (`+2.75σ`) catalogs, obeys the exact diurnal `cos ε = sin |β|` law down to a dead-flat `|β| < 15°` null (`−0.75σ`), returns null across transparent high-order MMRs (`−0.36σ`), and self-consistently closes both the horizontal (`D_peak = 11.4 km`, `p = 6.53 × 10⁻⁸`) and vertical (`λ_peak = 0.063–0.069 AU`) predictions of Yarkovsky + stochastic-YORP transport.

## Left out

- **Gaia DR4 matching attrition:** Of `55,539` total `gaiadr4.sso_source` spin inversions (`55,510` numbered, `29` unnumbered), `2,029` numbered objects lie outside the AstDyS Main Belt proper-element table (`all.syn`: Trojans, Hildas, Hungarias, Mars-crossers, NEAs), leaving `53,481` Main Belt asteroids (`17,400` in 117 AstDyS families + `36,081` pure non-family BG).
- **4-cavity MLE boundary margins:** The 4-cavity fits exclude asteroids outside `[2.150, 3.278] AU` (e.g., Cybeles beyond 2:1) and within `±0.003 AU` of resonance walls (`N = 34,684` of `36,081` BG; `19,000` of `19,613` `flags == 0`).
- **NEOWISE & ground-based subsets:** `24,347` of `36,081` Gaia BG asteroids (`23,622` inside the 4 cavities) have NEOWISE thermal-IR diameters (`neowisesbpropv2`). Ground-based replication uses only unambiguous-hemisphere convex models (all pole solutions sharing the same sign of `β` with `|β| > 10°`, yielding `13,635` BG in Ďurech+2026 and `1,075` BG in Ďurech+2020 ATLAS).

## Open questions

1. Can full 2D `(a_p, D)` Boltzmann modeling separated by NEOWISE geometric albedo (`C/B` vs. `S/V` vs. `X/M` complexes) directly measure taxonomic differences in bulk density `ρ` and thermal inertia `Γ` via the relative shift in `(D_peak, λ_peak)`?
2. How does the semi-transparent `8:3` resonance opacity (`Δf_pro = +10.0%` Gaia / `+20.8%` Ďurech+26) vary with proper eccentricity `e_p` and diameter `D` (drift speed `da/dt`), providing a direct empirical calibration for N-body resonance-capture efficiency?
3. Will Rubin Observatory LSST lightcurve inversions extending down to `D ≈ 0.5–1.5 km` track the linear `λ(D) ∝ D` YORP-flip-limited regime all the way to the sub-kilometer NEA progenitor scale and test whether `τ_flip(D)` deviates from `D²` due to rubble-pile spin-barrier fission?

## Reproduce

Verify the live 55,539-row ESA Gaia DR4 TAP count, Eos/Koronis Yarkovsky polarity check, and audited `results.json` summary (`requests` required for live TAP check):

```bash
python3 findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/analyze.py --verify-live
```

To re-download all five public archives (~235 MB local cache kept outside git), recompute every statistic and 300-iteration bootstrap confidence interval, regenerate both publication vector figures, and compile the 6-page LaTeX paper (`numpy`, `scipy`, `requests`, `matplotlib`, `pdflatex`):

```bash
python3 findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/fetch_catalogs.py
python3 findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/analyze.py
python3 findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/make_figures.py
cd findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows && pdflatex paper.tex && pdflatex paper.tex
```

## Corrections

- 2026-12-13: Initial verified submission prepared for Skydex.
