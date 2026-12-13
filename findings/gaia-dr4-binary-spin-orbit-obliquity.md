---
id: gaia-dr4-binary-spin-orbit-obliquity
name: Gaia DR4 Binary Spin–Orbit Obliquity
batch_count: 29959
short_description: '29,959 Gaia DR4 hot binaries: circular pairs align above Kraft Break (8.5°), eccentric orbits randomize (ΔBIC = −275)'
subtitle: 29,959 pure-astrometric hot binaries (0.3–6 AU) · 3,059 APOGEE/GALAH/Glebocki checks · 3.6× prior-free Roche breakup test
claim: >-
  Across 29,959 all-sky pure-astrometric Gaia DR4 Orbital binaries above 6,200 K (19,449 Above-Kraft-Break core
  stars at T_eff ≥ 6,800 K, a ≈ 0.3–6 AU where main-sequence equilibrium tidal realignment timescales exceed 10¹⁴–10¹⁹ yr),
  population-level 3D axial spin–orbit alignment is tight at low eccentricity and randomizes toward isotropy at high
  eccentricity. Because v_broad ∝ sin(i_*) is invariant under (ψ, λ) → (π − ψ, π − λ) and pure astrometry carries an
  ascending-node sign ambiguity, the data constrain the axial obliquity ψ_ax = arccos|cos ψ| ∈ [0°, 90°]: antipodal
  Watson ⟨ψ_ax⟩ rises monotonically from 8.5° (e < 0.10, N = 2,839, Δ2lnL = 491.6, r_part = +0.295) to 54.9°
  (e ≥ 0.72, N = 871, isotropic limit 57.3°, Δ2lnL = 0.7, r_part = −0.032), while the directional vMF parameterization
  rises from 8.5° [4.7°, 12.0°] to 68.8° [52.4°, 90.0°]; Keplerian RV_amp stays strongly positive (+0.406 → +0.282) and
  ascending-node null sin(2Ω) stays dead zero (+0.009, p = 0.41). Unbinned full-sample model selection shows an
  eccentricity-dependent aligned + isotropic population mixture (aligned core ψ_0 ≲ 4°, logistic isotropic fraction
  rising smoothly from ~11.5% at e = 0 through 50% at e_50 = 0.326 to 75% at e = 0.50) beats isotropy by
  Δ2lnL = 1,915.1, constant obliquity by 706.6 (p = 3.8e-154), and smooth exponential concentration decay by +284.5
  (ΔBIC = −274.6). 4D decoupling confirms eccentricity (sin i × e: −11.69σ) rather than separation (sin i × log10 a:
  −1.51σ, null) drives obliquity, persisting at wide periastra q = a(1 − e) ≥ 1.0 AU (p = 1.5e-143 at e < 0.25 vs.
  null p = 0.46 at e ≥ 0.50) and high-precision eccentricities σ_e < 0.03 (p = 6.9e-121). Independently confirmed by a
  v_eq-prior-free centrifugal Roche breakup test (14.2% vs. 4.4% face-on violators, OR = 3.59×, Fisher p = 3.5e-5),
  3,059 unique matches across three ground spectrographs (APOGEE DR17, GALAH DR4, Glebocki+2005; e < 0.25 p = 6.85e-16
  → e ≥ 0.50 null, plus exact matched-star Gaia/APOGEE reconciliation on N = 738 identical stars), and elevated
  eccentricities in 923 bound resolved triples (p = 4.0e-6 vs. isolated & optical_pair nulls).
claim_type: new discovery
status: candidate
kind: binary-spin-orbit-obliquity
moving: false
discoverer: Jerry Jiaheng Chen (@CubeJerry)
discovered_date: '2026-12-12'
viewer: data-plot
identifiers:
- Gaia DR4 2867212625125183488
- Gaia DR4 2901809686206692352
- Gaia DR4 532660851920804352
- Gaia DR4 167633471214955776
- Gaia DR4 227911206912461056
- Gaia DR4 3223940372368397184
summary_rows:
- label: population mixing
  value: Δ2lnL = 1,915.1 vs. iso
  dim: 2-pop mixing beats smooth exp by +284.5 (ΔBIC = −274.6)
- label: axial obliquity
  value: 8.5° (e<0.10) → 68.8° (e≥0.72)
  dim: 19,449 hot Orbital stars (≥6,800 K) · Watson 8.5°→54.9° · e₅₀=0.326
- label: 4D & tidal checks
  value: sin i × e = −11.69σ (p = 1.4e-31)
  dim: sin i × log10(a) null (p=0.13) · holds at q≥1 AU & σ_e<0.03
- label: breakup test
  value: 14.2% vs 4.4% (OR = 3.59×)
  dim: v_eq-prior-free, Fisher p=3.5e-5 (sin i<0.40) · ψ_min ≥ 17°–33°
- label: 3 ground surveys
  value: 'e<0.25: ρ = +0.215 (p = 6.9e-16)'
  dim: '3,059 unique hot (APOGEE/GALAH/Glebocki) · matched N=738: +0.276'
- label: triple & nulls
  value: Triples med e = 0.317 (p = 4.0e-6)
  dim: optical_pair 0.287 (p=0.38) · node sin 2Ω = +0.009 (p=0.41)
viewer_data:
  export_pill: '29,959 DR4 hot binaries: aligned above Kraft Break (8.5°) → 2-pop mixing (e₅₀ = 0.33, ΔBIC = −275)'
  plot:
    mode: scatter
    x_label: Orbital Eccentricity e
    y_label: Mean 3D Spin–Orbit Obliquity ⟨ψ⟩ (deg, vMF)
    x_log: false
    x_min: 0.0
    x_max: 0.86
    y_min: 0.0
    y_max: 96.0
    y_ref: 90.0
    legend_pos: bottom-right
    highlight_x:
    - 0.55
    - 0.86
    highlight_label: DYNAMICAL RANDOMIZATION ZONE (e ≥ 0.55)
    annotations:
    - x: 0.08
      y: 23.0
      text: Aligned core (ψ₀ ≲ 4°)
      align: left
      color: '#0284c7'
    - x: 0.34
      y: 55.0
      text: 2-pop. mixing (e₅₀ = 0.33, ΔBIC = −275)
      align: center
      color: '#7c3aed'
    - x: 0.70
      y: 93.0
      text: 3D Isotropy (90°) + Ground e ≥ 0.50
      align: center
      color: '#059669'
    series:
    - label: 2-pop. mixture MLE (ψ₀≲4°, e₅₀=0.33)
      color: '#7c3aed'
      style: line
      points:
      - [0.00, 13.27]
      - [0.05, 16.38]
      - [0.10, 20.26]
      - [0.15, 24.93]
      - [0.20, 30.39]
      - [0.25, 36.52]
      - [0.30, 43.11]
      - [0.35, 49.86]
      - [0.40, 56.46]
      - [0.45, 62.62]
      - [0.50, 68.11]
      - [0.55, 72.81]
      - [0.60, 76.72]
      - [0.65, 79.86]
      - [0.70, 82.34]
      - [0.75, 84.26]
      - [0.80, 85.72]
      - [0.85, 86.83]
    - label: Smooth exp. MLE (κ₀=69.5, e_c=0.127)
      color: '#0369a1'
      style: line
      points:
      - [0.00, 8.63]
      - [0.05, 10.52]
      - [0.10, 12.83]
      - [0.15, 15.66]
      - [0.20, 19.13]
      - [0.25, 23.40]
      - [0.30, 28.71]
      - [0.35, 35.37]
      - [0.40, 43.67]
      - [0.45, 53.23]
      - [0.50, 62.63]
      - [0.55, 70.54]
      - [0.60, 76.54]
      - [0.65, 80.81]
      - [0.70, 83.77]
      - [0.75, 85.79]
      - [0.80, 87.16]
      - [0.85, 88.08]
    - label: Gaia DR4 vMF MLE (N=19,449, ±1σ)
      color: '#0284c7'
      style: points
      points:
      - [0.058, 8.54, 1.85]
      - [0.151, 15.60, 1.65]
      - [0.246, 28.93, 1.64]
      - [0.346, 37.94, 2.30]
      - [0.446, 48.86, 3.12]
      - [0.547, 54.40, 4.16]
      - [0.656, 57.50, 5.88]
      - [0.785, 68.78, 9.60]
    - label: APOGEE+Glebocki Ground MLE (N=2,019)
      color: '#059669'
      style: points
      points:
      - [0.12, 42.36, 4.60]
      - [0.62, 90.00, 9.56]
    - label: Matched single-star prior check (N=2,215)
      color: '#64748b'
      style: points
      points:
      - [0.075, 30.45]
      - [0.225, 32.80]
      - [0.375, 50.90]
      - [0.525, 62.01]
      - [0.725, 82.48]
reproduce:
  command: python3 findings/code/gaia-dr4-binary-spin-orbit-obliquity/analyze.py --verify-ground
  files:
  - path: findings/code/gaia-dr4-binary-spin-orbit-obliquity/paper.pdf
    label: Compiled 6-page research paper (ApJ-Letters style PDF)
  - path: findings/code/gaia-dr4-binary-spin-orbit-obliquity/paper.tex
    label: Standalone 6-page ApJ-Letters-style LaTeX manuscript (builds paper.pdf via pdflatex)
  - path: findings/code/gaia-dr4-binary-spin-orbit-obliquity/fetch_catalogs.py
    label: Deterministic ESA Gaia DR4 TAP + VizieR CfA public-archive fetcher (0% truncation)
  - path: findings/code/gaia-dr4-binary-spin-orbit-obliquity/analyze.py
    label: Single-source-of-truth quantile-mapped 3D vMF/Watson MLE, 4D decoupling, breakup proof & --verify-ground script
  - path: findings/code/gaia-dr4-binary-spin-orbit-obliquity/make_figures.py
    label: Publication vector figure generator (produces fig_obliquity.pdf and fig_controls.pdf from results.json)
  - path: findings/code/gaia-dr4-binary-spin-orbit-obliquity/fig_obliquity.pdf
    label: Vector Figure 1 (direct spin–orbit projection and 8-bin 3D obliquity law with controls)
  - path: findings/code/gaia-dr4-binary-spin-orbit-obliquity/fig_controls.pdf
    label: Vector Figure 2 (3-telescope & SB2-free forest plot and prior-free Roche breakup test)
  - path: findings/code/gaia-dr4-binary-spin-orbit-obliquity/results.json
    label: Exact computed statistics, brentq 95% CIs, continuous model comparisons, robustness checks, and injection–recovery tests
  - path: findings/code/gaia-dr4-binary-spin-orbit-obliquity/ground_validation.csv
    label: Compact 3,623-row table of APOGEE DR17, GALAH DR4, and Glebocki+2005 ground v sin i matches
  - path: findings/code/gaia-dr4-binary-spin-orbit-obliquity/flagship_systems.csv
    label: Curated bright high-e breakup-misaligned flagships and APOGEE-confirmed circular benchmarks
  - path: findings/code/gaia-dr4-binary-spin-orbit-obliquity/README.md
    label: Companion directory guide and full end-to-end reproduction instructions
  repo: null
  data_inputs: Public ESA Gaia DR4 TAP (gaiadr4.nss_two_body_orbit, all_source_rvs, ap_rvs, nss_masses, nss_resolved_pair, optical_pair, gaia_source) and VizieR CfA catalogs III/286/catalog (APOGEE DR17), J/other/PASA/42.51/allstar (GALAH DR4), and III/244/catalog (Glebocki & Gnacinski 2005).
credit:
  observed_by: ESA Gaia Mission (DR4), SDSS/APOGEE-2 (DR17), AAT/HERMES (GALAH DR4), ground optical echelle observers (Glebocki+2005)
  measured_by: ESA Gaia DPAC (NSS astrometric & RVS pipelines), SDSS ASPCAP, GALAH Collaboration, Glebocki & Gnacinski (2005)
  found_by: Jerry Jiaheng Chen (@CubeJerry)
data:
  survey: ESA Gaia DR4, SDSS/APOGEE DR17, GALAH DR4, Glebocki+2005
  release: Gaia DR4 (December 2026), APOGEE DR17 (VizieR III/286), GALAH DR4 (Buder+2025), Glebocki+2005 (VizieR III/244)
  usage_rules: Public archive catalogs; zero proprietary pixels or restricted products.
known_check:
  date: '2026-12-12'
  sources:
  - arXiv & OpenAlex literature search ("Gaia DR4" spin-orbit obliquity / vbroad / Kraft Break / binary alignment, through Dec 2026)
  - Winn et al. (2010, ApJL 718, L145) & Albrecht et al. (2012, ApJ 757, 18; 2022, PASP 134, 082001) — hot-Jupiter Rossiter–McLaughlin Kraft Break obliquities (a < 0.1 AU, tidal degeneracy)
  - Justesen & Albrecht (2020, A&A 642, A212) & Marcussen & Albrecht (2022, ApJ 933, 227) — close eclipsing / spectroscopic binary obliquities (N ~ 50–100, a < 0.2 AU)
  - Hale (1994, AJ 107, 306) — 73 solar-type visual binaries (small N, below Kraft Break)
  - Survey of ~550 existing Skydex entries (distinct from gaia-dr4-wide-triple-coherence outer-to-inner orbital chirality and all individual compact-companion / eclipsing-binary entries)
  result: No prior Gaia DR4 stellar spin–orbit axial-alignment census across pure-astrometric binaries (a ≈ 0.3–6 AU), eccentricity-dependent two-population model selection, v_eq-prior-free Roche breakup obliquity test, or 3,059-star 3-survey ground confirmation found as of 2026-12-12.
reported_to: not yet
---

## Evidence

We perform a population-level statistical reconstruction of 3D stellar spin–orbit axial alignment across **29,959** all-sky pure-astrometric Gaia DR4 `Orbital` binaries (`T_eff ≥ 6,200 K`, `a ≈ 0.3–6 AU`, median `2.3 AU`; **19,449** Above-Kraft-Break core stars at `T_eff ≥ 6,800 K`):

- **Why pure astrometric `Orbital` binaries at `a ≈ 0.3–6 AU`?** At these separations (and even at wide periastra `q = a(1 − e) ≥ 1.0 AU`), main-sequence equilibrium tidal realignment timescales exceed `10¹⁴–10¹⁹ yr`, preserving post-disk obliquities and breaking the hot-Jupiter tidal degeneracy (`a < 0.05 AU`). Restricting strictly to pure `Orbital` solutions guarantees **zero radial-velocity input** in the orbital inclination `i_orb`, completely decoupling astrometric `sin(i_orb)` from spectroscopic rotation speed (`vbroad` or ground `v sin i`).
- **Axial identifiability and quantile-mapped 3D likelihood (5/5 zero-bias verified):** Because the spectroscopic observable `vbroad ∝ sin(i_*)` depends only on `sin²(i_*) = 1 − cos²(i_*)` — which is invariant under `(ψ, λ) → (π − ψ, π − λ)` — and pure astrometric orbits have an ascending-node sign ambiguity, the data cannot distinguish prograde (`ψ`) from retrograde (`π − ψ`) spin axes. What is directly constrained is the **3D axial obliquity** `ψ_ax = arccos|cos ψ| ∈ [0°, 90°]`. We marginalize `(ψ, λ)` with exact quantile-mapped `u`-quadrature (`12 × 8` nodes, eliminating high-κ discretization bias) under both the **antipodally symmetric Watson axial distribution** (primary physical parameterization, isotropic mean `57.3°`) and the **directional von Mises–Fisher (vMF) distribution** (with exact `brentq` profile-likelihood 95% CIs, isotropic mean `90.0°`). Across five synthetic populations (`N = 5,000` each), all five true mean obliquities fall squarely inside the recovered 95% CIs: `90.0° → 90.0° [71.7°, 90.0°]`, `60.2° → 65.7° [58.3°, 73.6°]`, `37.2° → 36.8° [34.1°, 39.8°]`, `23.0° → 22.2° [20.0°, 24.4°]`, and `14.4° → 13.1° [11.1°, 15.1°]`.

1. **Tight low-eccentricity axial alignment above the Kraft Break and monotonic 8-bin obliquity law (`N = 19,449`):** Circular above-Kraft binaries (`e < 0.10`, `N = 2,839`) are tightly spin–orbit aligned at **Watson `⟨ψ_ax⟩ = 8.5°`** (**vMF `⟨ψ⟩ = 8.5°`, 95% CI: 4.7°–12.0°, median 8.0°, Δ2lnL = 491.6, `r_part = +0.2953`**), with median `vbroad` scaling nearly linearly from `17.4 km/s` (`sin i < 0.35`) to `65.6 km/s` (`sin i ≥ 0.85`). Across eight eccentricity bins, Watson `⟨ψ_ax⟩` rises smoothly through `16.0°`, `28.9°`, `38.9°`, `44.5°`, `47.9°`, and `50.5°` to **`54.9°`** (isotropic limit `57.3°`) at `e ≥ 0.72` (vMF `⟨ψ⟩`: `8.5° → 15.6° → 28.9° → 37.9° → 48.9° → 54.4° → 57.5° → 68.8°`, 95% CI up to `90.0°`, Δ2lnL = 0.7, `r_part = −0.0315`, consistent with 3D isotropy).
2. **Eccentricity-dependent population mixing beats smooth exponential decay by Δ(2 ln L) = +284.45 (ΔBIC = −274.57):** Fitting four unbinned full-sample models across all `19,449` core binaries shows that a **two-population aligned + isotropic mixture** — `(1 − f_iso(e))·vMF(κ_core) + f_iso(e)·Iso`, with a tightly aligned core (`κ_core = 492.8`, hitting the optimizer upper bound and therefore constraining an upper limit `ψ_0 ≲ 4°`) and a logistic isotropic fraction rising smoothly across eccentricity (`f_iso ≈ 11.5%` at `e = 0`, `38%` at `e = 0.25`, `50%` at **`e_50 = 0.326`**, `w = 0.160`, and `75%` at `e = 0.50`) — decisively outperforms isotropy (**Δ2lnL = 1,915.09**), constant obliquity (**706.55**, `p = 3.8 × 10⁻¹⁵⁴`), and smooth exponential concentration decay (`κ_0 = 69.5, e_c = 0.127`) by **+284.45 (ΔBIC = −274.57)**. Holding the `v_eq(T_eff)` nuisance prior rigidly fixed from **2,215** unbiased nearby single stars (`RUWE < 1.15`, zero `rv_amp` cut) reproduces the identical monotonic rise (`30.5°` at `e < 0.15`, Δ2lnL = 521.8 → `82.5°` at `e ≥ 0.60`, Δ2lnL = 1.7, `p = 0.19`), illustrating that while the existence and eccentricity slope of axial alignment are model-insensitive, the absolute circular-bin width depends on the binary vs. single-star `v_eq` distribution (single A/F stars rotate ~15% faster than binary primaries).
3. **Simultaneous 4D HC3-robust decoupling, wide-periastron tidal immunity, and high-precision `σ_e` checks (`N = 19,449`):**
   - Regressing `ln(vbroad)` simultaneously on `sin i`, `e`, `log10(a_AU)`, `ΔT_eff`, `log g`, `RV_amp`, `RV_std`, and all interaction terms proves that **eccentricity** (`sin i × e`: `β = −1.286 ± 0.110`, **`z = −11.69σ`, `p = 1.4 × 10⁻³¹`**) — NOT orbital separation (`sin i × log10 a`: `β = −0.154 ± 0.102`, **`z = −1.51σ`, `p = 0.13`**, scale-invariant across `0.3–6 AU`) — controls obliquity (`sin i` main term: **`+13.45σ`, `p = 3.0 × 10⁻⁴¹`**; `sin i × ΔT_eff`: `+5.08σ`).
   - *Wide-periastron tidal check (`q = a(1 − e)`):* Restricting to binaries whose closest periastron passage stays beyond `q ≥ 0.5 AU` gives `e < 0.25` (`N = 8,636`, `r_part = +0.2818`, `p = 2.2 × 10⁻¹⁵⁷`, `⟨ψ⟩ = 16.3°`) vs. `e ≥ 0.50` (`N = 3,245`, `r_part = +0.0331`, `p = 0.059`, `⟨ψ⟩ = 60.7°`); at **`q ≥ 1.0 AU`**, `e < 0.25` (`N = 7,875`) stays **`r_part = +0.2817 (p = 1.5 × 10⁻¹⁴³, ⟨ψ⟩ = 15.8°)`** while `e ≥ 0.50` (`N = 1,739`) is a **dead null (`r_part = +0.0177, p = 0.460, ⟨ψ⟩ = 66.6°`)**, ruling out close-periastron tidal spin evolution as the driver.
   - *High-precision eccentricity check (`σ_e`):* Restricting to `σ_e < 0.05` (`e < 0.25`: `N = 7,434`, `r_part = +0.2942`, `p = 2.6 × 10⁻¹⁴⁸` → `e ≥ 0.50`: `N = 3,431`, `+0.0428`) and **`σ_e < 0.03`** (`e < 0.25`: `N = 5,373`, **`r_part = +0.3111, p = 6.9 × 10⁻¹²¹`** → `e ≥ 0.50`: `N = 2,456`, `+0.0524`) slightly *strengthens* the correlation, ruling out low-SNR Gaia DR4 eccentricity bias.
4. **`v_eq`-prior-free centrifugal Roche breakup test (`OR = 3.59×`, Fisher `p = 3.46 × 10⁻⁵`):** For confidently face-on orbits (`sin i_orb < 0.40`, `σ_i < 3°`, `sig > 30`), any star whose conservative 3σ-lower aligned equatorial velocity `vbroad / sin(i_fold + 3 σ_i)` exceeds Roche breakup `v_crit = 436.7 · √(M_1 / (1.5 R_1)) km/s` is physically incompatible with alignment under the adopted stellar `(M_1, R_1)` and rotational-broadening dominance (requiring no population `v_eq` prior). Breakup violators jump **3.59×** from **14 / 317 (4.42%)** at `e < 0.25` to **27 / 180 (15.00%)** at `0.25 ≤ e < 0.50` and **11 / 87 (12.64%)** at `e ≥ 0.50` (**38 / 267 = 14.23%** at `e ≥ 0.25`, Fisher `p = 3.46 × 10⁻⁵`; `e ≥ 0.50` vs. `e < 0.25`: `OR = 3.13×`, `p = 0.0097`). The excess persists at `sin i < 0.35` (`3.40%` vs. `11.11%`, `OR = 3.55×`, `p = 0.044`), `sin i < 0.45` (`4.64%` vs. `10.29%`, `p = 0.021`), and under the stricter spherical breakup limit (`p = 0.037`).
5. **Independent confirmation across three ground-based spectrographs (zero Gaia RVS used, `N = 3,059` unique hot binaries):**
   - **Combined unique ground hot (`N = 3,059`):** ALL `ρ = +0.1316 (p = 2.69 × 10⁻¹³)`; circular `e < 0.25` (`N = 1,385`): **`ρ = +0.2146 (p = 6.85 × 10⁻¹⁶)`**; eccentric `e ≥ 0.50` (`N = 642`): `ρ = +0.0526 (p = 0.184, null)`; node null `sin(2Ω)`: `+0.007 (p = 0.72)`.
   - **APOGEE DR17 H-band IR (`R = 22,500`, `N = 1,876`):** `e < 0.25` (`N = 909`): **`ρ = +0.2138 (p = 7.40 × 10⁻¹¹)`**, vMF `⟨ψ⟩ = 43.3° [35.6°, 54.7°]`; `e ≥ 0.50` (`N = 380`): **`ρ = −0.0030 (p = 0.954)`**, `⟨ψ⟩ = 90.0°` (exact isotropy). Also below the Kraft Break (`5,500–6,200 K`, `N = 212`): `ρ = +0.1584 (p = 0.021)`.
   - **GALAH DR4 AAT optical (`R = 28,000`, `N = 1,232`):** ALL `ρ = +0.1597 (p = 1.75 × 10⁻⁸)`; `e < 0.25` (`N = 518`): **`ρ = +0.2353 (p = 5.97 × 10⁻⁸)`**; Above-Kraft (`≥ 6,800 K`, `N = 353`): `ρ = +0.2964 (p = 1.36 × 10⁻⁸)` dropping to `+0.043 (p = 0.70)` at `e ≥ 0.60`.
   - **Glebocki & Gnacinski (2005) echelle (`N = 153`):** ALL **`ρ = +0.2724 (p = 6.59 × 10⁻⁴)`**.
   - **Uncensored APOGEE+Glebocki 3D MLE (`N = 2,019`) & exact matched-star Gaia–APOGEE reconciliation:** On the full APOGEE+Glebocki sample (`≥ 6,200 K`), `⟨ψ⟩ = 42.4° [34.4°, 52.5°]` at `e < 0.25` → **exact `90.0°` isotropy** at `e ≥ 0.50` (`ρ = +0.008, p = 0.87`). Restricting to the **exact same `N = 738` stars** (`T_eff ≥ 6,800 K, e < 0.25`) measured by both Gaia RVS and APOGEE DR17 yields `ρ = +0.3635 (p = 1.8 × 10⁻²⁴, ⟨ψ⟩ = 15.1°)` in Gaia vs. `ρ = +0.2759 (p = 2.3 × 10⁻¹⁴, ⟨ψ⟩ = 43.8°)` in APOGEE (and on `N = 231` identical `e ≥ 0.50` stars: `+0.142` vs. `+0.043, p = 0.52`), directly showing that APOGEE's broader parametric width reflects its `96.0 km/s` pipeline cap and larger H-band hot-star `v sin i` scatter (`ρ_Gaia,APOGEE = 0.60` vs. `0.88` for optical echelle Glebocki+2005), not an astrophysical discrepancy.
6. **Positive control, geometric nulls, companion classes, and SB2-free splits:**
   - Keplerian positive control `ρ(sin i_orb, RV_amp)` remains strongly positive across all 8 eccentricity bins (`+0.406` at `e < 0.10` through `+0.282` at `e ≥ 0.72`), proving astrometric inclinations remain accurate at high `e`.
   - Ascending-node geometric nulls (`N = 8,825`, `e < 0.25`): `sin(2Ω)` gives `ρ = +0.0088 (p = 0.41)` and `cos(2Ω)` gives `+0.0163 (p = 0.13)`.
   - Companion-class & SB2 immunity (`e < 0.25` vs. `e ≥ 0.55`): primordial M-dwarf companions (`M_2 < 0.45 M☉`, `N = 999`: `r_part = +0.228` vs. `−0.046`), primordial MS+MS (`AMRF < 0.40`, `N = 8,563`: `+0.290` vs. `+0.036`), zero-SB2 dark companions (`F_2/F_1 < 0.01`, `N = 1,677`: `+0.279, p = 2.6 × 10⁻³¹` vs. `+0.049`), WD-mass dark companions (`0.50–0.85 M☉`, `N = 673`: `+0.265` vs. `+0.129`), and collider-free APOGEE `[Fe/H]` (`< −0.15`: `ρ = +0.288, p = 0.0039`; `≥ −0.15`: `+0.355, p = 3.4 × 10⁻⁴`).
   - Disjoint splits (`e < 0.25`): Ecliptic North (`+0.275, N = 4,259`) vs. South (`+0.288, N = 4,566`); Galactic North (`+0.306`) vs. South (`+0.260`); long period `P ≥ 800 d` (`+0.300, p = 3.4 × 10⁻¹⁰⁸`); tiny reflex `K_1 < 5 km/s` (`+0.268`); ultra-precise `σ_i < 2°, sig > 50` (`+0.210, p = 3.5 × 10⁻⁴⁹`); and ultra-precise high-`e` null (`e ≥ 0.60, σ_i < 2.5°, N = 761`: **`r_part = +0.0043, p = 0.91`**).
7. **Hierarchical triple tertiary excitation (`nss_resolved_pair`, `N = 923`):** Bound resolved triples in the `≥ 6,800 K` core have significantly higher inner eccentricities (`med e = 0.317`, `24.5%` at `e ≥ 0.50`; tightening to `med e = 0.362` and `31.4%` at `e ≥ 0.50` for `s_out < 1,000 AU`, `N = 220`) than isolated binaries (`N = 18,111`, `med e = 0.273`, `19.2%`, Mann–Whitney **`p = 3.97 × 10⁻⁶`**), whereas unbound `optical_pair` controls (`N = 415`) match isolated binaries (`med e = 0.287, p = 0.38`).
8. **Two forensic Gaia DR4 RVS systematic caveats uncovered for the community:**
   - *Slow-rotator `vbroad`–`RV_amp` floor coupling below 6,200 K:* In cool MS dwarfs (`< 5,800 K`, `N = 5,894`, `med vbroad = 10.9 km/s`), raw `ρ = +0.2039 (p = 2.3 × 10⁻⁵⁶)` reverses to `r_part = −0.0880` once controlling for `RV_amp` (and drops to `+0.021, p = 0.85` for low-RV dark companions with `RV_amp < 6 km/s, F_2/F_1 < 0.02`), showing why ground spectroscopy is required below the Kraft Break while hot stars (`med vbroad = 64.7 km/s >> K_1`) are completely immune.
   - *Rotational-broadening–`[M/H]_GSPSpec` collider bias:* In single stars at fixed `T_eff ∈ [7,000, 7,600) K` (`N = 751`), `vbroad` correlates strongly and negatively with `[M/H]_GSPSpec` (`ρ = −0.4162, p = 7.9 × 10⁻³³`) because rotational broadening dilutes RVS spectral lines; slicing hot-star obliquities by Gaia `mh_gspspec` conditions on the outcome variable `vbroad` (collider bias), which disappears under independent APOGEE `[Fe/H]`.

## Measured

### 8-bin 3D spin–orbit axial obliquity law (`T_eff ≥ 6,800 K`, `N = 19,449` pure `Orbital` binaries)

| Eccentricity Bin e | Median e | N | Watson Axial ⟨ψ_ax⟩ | vMF ⟨ψ⟩ | 95% Profile CI (vMF) | Δ(2 ln L) vs. Iso | Partial r | RV_amp (+ctrl) | Node sin(2Ω) (null) |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|
| [0.00, 0.10) | 0.058 | 2,839 | **8.5°** | **8.5°** | [4.7°, 12.0°] | 491.6 | +0.2953 | +0.406 | +0.035 |
| [0.10, 0.20) | 0.151 | 3,931 | **16.0°** | **15.6°** | [12.6°, 19.0°] | 550.0 | +0.2834 | +0.355 | −0.013 |
| [0.20, 0.30) | 0.246 | 3,813 | **28.9°** | **28.9°** | [25.5°, 32.0°] | 385.7 | +0.2424 | +0.307 | +0.004 |
| [0.30, 0.40) | 0.346 | 2,912 | **38.9°** | **37.9°** | [33.8°, 42.8°] | 139.6 | +0.1615 | +0.300 | +0.017 |
| [0.40, 0.50) | 0.446 | 2,167 | **44.5°** | **48.9°** | [42.6°, 54.9°] | 39.8 | +0.0992 | +0.283 | −0.009 |
| [0.50, 0.60) | 0.547 | 1,621 | **47.9°** | **54.4°** | [47.3°, 63.6°] | 15.5 | +0.0675 | +0.227 | −0.016 |
| [0.60, 0.72) | 0.656 | 1,295 | **50.5°** | **57.5°** | [48.7°, 71.8°] | 7.6 | +0.0633 | +0.182 | +0.021 |
| [0.72, 0.99) | 0.785 | 871 | **54.9°** | **68.8°** | [52.4°, 90.0°] | 0.7 | −0.0315 | +0.282 | −0.024 |

### Full-sample unbinned continuous model comparison (`N = 19,449`)

- **M0 (Isotropy, κ = 0):** `ln L = −21,921.25`.
- **M1 (Constant obliquity, κ = 4.64, ⟨ψ⟩ = 34.4°):** `ln L = −21,316.99` (Δ2lnL = 1,208.5 vs. M0).
- **M2 (Smooth exponential concentration decay `κ(e) = 69.5 · exp(−e / 0.1268)`):** `ln L = −21,105.94` (Δ2lnL = 1,630.6 vs. M0; Δ2lnL = 422.1, `p = 8.5 × 10⁻⁹⁴` vs. M1).
- **M3 (Eccentricity-dependent aligned + isotropic mixture, `ψ_0 ≲ 4°`, `e_50 = 0.326`, `w = 0.160`, `f_iso ≈ 11.5% → 75%` across `e = 0 → 0.5`):** `ln L = −20,963.71` — **Δ2lnL = 1,915.09 vs. M0**, **706.55 (`p = 3.8 × 10⁻¹⁵⁴`) vs. M1**, and **+284.45 (ΔBIC = −274.57) over smooth exponential decay M2**.

### Curated bright flagship systems (`flagship_systems.csv`)

| Class | Gaia DR4 `source_id` | G_RVS | d (pc) | T_eff (K) | a (AU) | e | i_orb (deg) | vbroad (km/s) | Ground / Breakup Check | ψ_min (3σ) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|
| High-e breakup-misaligned | `2867212625125183488` | 6.78 | 131.5 | 8,314 | 2.73 | 0.489 | 15.14 ± 1.60 | 212.5 | Roche `v_crit = 310.9 km/s` | **≥ 23.2°** |
| High-e breakup-misaligned | `2901809686206692352` | 7.54 | 141.3 | 9,026 | 2.83 | 0.733 | 18.23 ± 2.12 | 260.3 | Roche `v_crit = 389.6 km/s` | **≥ 17.3°** |
| High-e breakup-misaligned | `532660851920804352` | 8.30 | 227.4 | 7,320 | 2.90 | 0.746 | 166.21 ± 1.70 | 204.2 | Roche `v_crit = 260.4 km/s` | **≥ 32.8°** |
| High-e breakup-misaligned | `167633471214955776` | 9.08 | 322.0 | 7,902 | 2.67 | 0.464 | 160.02 ± 2.45 | 151.5 | Roche `v_crit = 195.4 km/s` | **≥ 23.5°** |
| Circular aligned (face-on) | `227911206912461056` | 8.09 | 231.1 | 7,957 | 3.01 | 0.084 | 8.88 ± 2.82 | 18.0 | APOGEE DR17: `26.7 km/s` | — |
| Circular aligned (face-on) | `652595167955329280` | 8.94 | 345.2 | 7,426 | 4.49 | 0.097 | 163.76 ± 2.66 | 6.6 | APOGEE DR17: `19.1 km/s` | — |
| Circular aligned (face-on) | `908056283667245440` | 9.07 | 247.3 | 7,200 | 1.59 | 0.081 | 16.86 ± 2.21 | 11.5 | APOGEE DR17: `13.8 km/s` | — |
| Circular aligned (edge-on) | `3223940372368397184` | 7.66 | 364.1 | 13,122 | 2.72 | 0.121 | 74.22 ± 1.62 | 305.7 | APOGEE DR17: `95.9 km/s` (cap) | — |
| Circular aligned (edge-on) | `4665243990028233472` | 7.82 | 273.5 | 7,753 | 3.31 | 0.075 | 74.73 ± 0.50 | 117.0 | APOGEE DR17: `96.0 km/s` (cap) | — |
| Circular aligned (edge-on) | `1331660730454572032` | 8.48 | 254.0 | 8,059 | 2.68 | 0.046 | 71.90 ± 1.24 | 87.4 | APOGEE DR17: `94.5 km/s` | — |

## Inferred

1. **Hot radiative stars above the Kraft Break retain strong spin–orbit axial alignment at low eccentricity — challenging universal primordial misalignment:** Because main-sequence equilibrium tidal realignment timescales at `a ≈ 0.3–6 AU` (and wide periastra `q ≥ 1.0 AU`) exceed `10¹⁴–10¹⁹ yr`, our tight circular-binary axial alignment (`⟨ψ_ax⟩ = 8.5°` at `e < 0.10`, invariant out to `a ≥ 4 AU`) shows that hot radiative A/F stars do *not* universally emerge with randomly oriented spin axes after star and protoplanetary-disk evolution. While AU-scale binaries and `0.05 AU` hot Jupiters are distinct evolutionary regimes, this directly constrains models that invoke intrinsic hot-star spin randomization to explain the hot-Jupiter Kraft Break obliquity transition.
2. **Orbital eccentricity is a population-level fossil of angular-momentum disturbance:** The strong model-selection preference (`Δ(2 ln L) = +284.5`, `ΔBIC = −274.6`) for an aligned + isotropic mixture over smooth exponential concentration decay shows that present-day AU-scale binaries exhibit strong eccentricity-dependent population mixing (`e_50 = 0.326`, `w = 0.160`). Physically, this phenomenology is consistent with two non-mutually-exclusive scenarios: (i) two formation pathways — **circumstellar disk fragmentation** building low-`e`, aligned binaries alongside **turbulent core fragmentation / few-body capture** producing eccentric, randomized systems; and/or (ii) a single aligned early-disk population in which a subset undergoes subsequent **dynamical or tertiary-driven Kozai–Lidov excitation** that jointly pumps eccentricity and randomizes spin–orbit axes — consistent with the elevated eccentricities of bound `nss_resolved_pair` triples (`p = 4.0 × 10⁻⁶`) and the `v_eq`-prior-free Roche breakup excess at `e ≥ 0.25` (`p = 3.5 × 10⁻⁵`).

## Confidence

High (computed). Primary unbinned population-mixing detection reaches **Δ(2 ln L) = 1,915.1** against isotropy and **+284.5 (ΔBIC = −274.6)** against smooth exponential decay; 4D decoupling isolates eccentricity at **−11.69σ** while showing separation invariance (`−1.51σ`, null); the law persists unchanged at wide periastra `q ≥ 1.0 AU` (`p = 1.5 × 10⁻¹⁴³` → null `p = 0.46`) and high-precision eccentricities `σ_e < 0.03` (`p = 6.9 × 10⁻¹²¹`); 5/5 synthetic injection–recovery tests confirm zero high-κ bias; three completely independent ground-based spectrographs (APOGEE DR17, GALAH DR4, Glebocki+2005; `N = 3,059`) confirm circular alignment at `p = 6.85 × 10⁻¹⁶` collapsing to null at `e ≥ 0.50` (with exact matched-star `N = 738` Gaia/APOGEE reconciliation); `v_eq`-prior-free Roche breakup physics confirms individual high-`e` misalignments at `p = 3.46 × 10⁻⁵`; and all five null controls (ultra-precise high-`e`, ground `e ≥ 0.50`, low-RV dark cool MS stars, `sin 2Ω`, and `cos 2Ω`) return dead null.

## Left out

- **Sequential attrition on all-sky pure `Orbital` pull (`T_eff ≥ 6,200 K`, `log g > 3.6`, `sig > 20`, `vbroad_is_valid = true`):** Starting from **31,917** unique deduplicated stars (0% TAP truncation verified against exact `COUNT(*)`), cuts removed: `0` with `rv_assumed_sb2 = true`; `36` with `fraction_double_lined > 0`; `1,274` evolved stars with `log g ≤ 3.7`; `648` with `σ_i ≥ 8°`; and `0` with `ϖ / σ_ϖ < 10` or `vbroad ≤ 0`, leaving **29,959** clean MS binaries (**19,449** at `T_eff ≥ 6,800 K`).
- **Excluded orbital solution types:** `AstroSpectroSB1` and `SB1/SB2` solutions were deliberately omitted from the primary catalog so orbital inclinations carry zero RVS spectroscopic input.
- **Ground-survey pipeline ceilings:** GALAH DR4 caps `vsini` at `40.0 km/s` (and sets `flagSp` bits 5–6 on rapid rotators, which we preserve by excluding only hard bit-0 failure `(flagSp & 1) == 0` and evaluating GALAH with exact nonparametric rank tests); APOGEE DR17 caps `Vsini` at `96.0 km/s` for the top ~5% of rapid rotators.

## Open questions

1. High-resolution optical/NIR spectroscopy (`R ≥ 50,000`) and RV/interferometric monitoring of our four bright (`G_RVS = 6.8–9.1`) Roche breakup-misaligned flagships (`Gaia DR4 2867212625125183488`, `2901809686206692352`, `532660851920804352`, `167633471214955776`) will independently validate their stellar radii/masses and `v sin i`, search for hidden wide tertiaries, and combine with TESS/PLATO rotation periods to measure individual 3D obliquities.
2. Does the crossover eccentricity `e_50 = 0.326` shift systematically with orbital separation out to `a = 10–30 AU` in Gaia DR5 (10-year astrometric baseline), bridging our `0.3–6 AU` spin–orbit transition directly into the `50–2,000 AU` wide-triple orbital coherence cascade?
3. Extending high-resolution ground `v sin i` surveys (`R > 40,000`, immune to the Gaia RVS `10 km/s` floor) across several thousand cool G/K pure-astrometric binaries (`T_eff = 4,500–6,200 K`) will test whether `e_50` is universal below the Kraft Break as well.

## Reproduce

Run instant (<1 s) offline verification of all three independent ground-based spectrograph confirmations directly from the committed `ground_validation.csv` and print the audited `results.json` summary (`numpy`, `scipy` only; no archive download needed):

```bash
python3 findings/code/gaia-dr4-binary-spin-orbit-obliquity/analyze.py --verify-ground
```

To rebuild all 8 catalogs from scratch via ESA Gaia DR4 TAP & VizieR CfA, recompute every statistic, regenerate both vector PDFs, and compile the 6-page paper (`numpy`, `scipy`, `requests`, `matplotlib`, `pdflatex`):

```bash
python3 findings/code/gaia-dr4-binary-spin-orbit-obliquity/fetch_catalogs.py
python3 findings/code/gaia-dr4-binary-spin-orbit-obliquity/analyze.py
python3 findings/code/gaia-dr4-binary-spin-orbit-obliquity/make_figures.py
cd findings/code/gaia-dr4-binary-spin-orbit-obliquity && pdflatex paper.tex && pdflatex paper.tex
```

## Corrections

- 2026-12-12: Initial verified submission to Skydex with full reproducible pipeline, 3-survey ground confirmation (`ground_validation.csv`), vector figures, and compiled 6-page research paper (`paper.pdf`).
- 2026-12-12 (refinement follow-up): Incorporated referee-grade methodological and robustness refinements across `paper.tex`/`paper.pdf`, `analyze.py`, `results.json`, `README.md`, and this finding: (1) explicitly stated the `(ψ, λ) → (π − ψ, π − λ)` axial symmetry of `sin²(i_*)` and pure-astrometric node ambiguity, making the antipodal Watson axial obliquity `⟨ψ_ax⟩` (`8.5° → 54.9°`) co-primary with vMF `⟨ψ⟩`; (2) removed Gaussian-sigma conversion (`>16.8σ`) for non-nested mixture model comparisons, reporting `Δ(2 ln L) = +284.5, ΔBIC = −274.6` and framing M3 as eccentricity-dependent population mixing consistent with both two-channel formation and post-disk dynamical/tertiary excitation; (3) tightened Roche breakup wording to "`v_eq`-prior-free"; and (4) added three quantitative robustness checks (`q = a(1 − e) ≥ 1.0 AU` tidal immunity, `σ_e < 0.03` eccentricity precision, and exact matched-star `N = 738` Gaia vs. APOGEE reconciliation).
