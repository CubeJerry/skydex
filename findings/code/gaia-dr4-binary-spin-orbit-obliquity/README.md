# Gaia DR4 Binary Spin–Orbit Obliquity (`gaia-dr4-binary-spin-orbit-obliquity`)

Companion reproducible code, audited datasets, and compiled 6-page ApJ-Letters-style research paper for the Skydex finding **A Population-Level Measurement of Stellar Spin–Orbit Axial Alignment in 29,959 Gaia DR4 Astrometric Binaries: Eccentricity-Dependent Randomization Above the Kraft Break**.

## Files in This Directory

| File | Description |
|---|---|
| `paper.pdf` | Compiled 6-page two-column research paper (ApJ-Letters style) |
| `paper.tex` | Standalone LaTeX manuscript (builds `paper.pdf` via `pdflatex`) |
| `fetch_catalogs.py` | Deterministic ESA Gaia DR4 TAP + VizieR CfA public-archive fetcher (primary-key `source_id` slicing, 0% truncation) |
| `analyze.py` | Single-source-of-truth analysis script: exact quantile-mapped 3D vMF & antipodal Watson axial MLEs, exact `brentq` 95% CIs, continuous model selection, 4D decoupling, wide-periastron & σ_e robustness checks, matched-star Gaia/APOGEE reconciliation, `v_eq`-prior-free Roche breakup test, triple excitation test, 3-survey ground confirmation, and `--verify-ground` offline mode |
| `make_figures.py` | Generates publication vector PDFs (`fig_obliquity.pdf`, `fig_controls.pdf`) directly from `results.json` |
| `results.json` | Exact computed statistics, 3D axial/vMF obliquities, 95% CIs, model-comparison likelihoods, injection–recovery checks, robustness checks, and null controls |
| `ground_validation.csv` | Compact table of all 3,623 ground-based spectroscopic `v sin i` binary matches (APOGEE DR17, GALAH DR4, Glebocki+2005; 3,059 unique hot binaries + 362 below-Kraft cool MS controls) |
| `flagship_systems.csv` | Curated bright flagship systems (4 `v_eq`-prior-free high-e Roche breakup-misaligned binaries + 6 APOGEE-confirmed circular aligned benchmarks) |

## Instant Offline Verification (< 1 s, No Archive Download Required)

Verify all three independent ground-based spectrograph confirmations (APOGEE DR17, GALAH DR4, Glebocki+2005) directly from the committed `ground_validation.csv` and display the audited `results.json` headline metrics:

```bash
python3 findings/code/gaia-dr4-binary-spin-orbit-obliquity/analyze.py --verify-ground
```

## Full End-to-End Rebuild From Public Archives

Requires Python 3.10+ (`numpy`, `scipy`, `requests`, `matplotlib`) and `pdflatex`:

```bash
# 1. Fetch all 8 public catalogs from ESA Gaia DR4 TAP & VizieR CfA into ./data/
python3 findings/code/gaia-dr4-binary-spin-orbit-obliquity/fetch_catalogs.py

# 2. Recompute all statistics, 3D obliquity MLEs, ground tables, and flagships
python3 findings/code/gaia-dr4-binary-spin-orbit-obliquity/analyze.py

# 3. Regenerate publication vector figures from results.json
python3 findings/code/gaia-dr4-binary-spin-orbit-obliquity/make_figures.py

# 4. Compile paper.pdf
cd findings/code/gaia-dr4-binary-spin-orbit-obliquity
pdflatex paper.tex && pdflatex paper.tex
```

## Key Verified Headlines (`results.json`)

- **All-sky pure-astrometric sample:** 31,917 raw → **29,959** clean hot MS pure `Orbital` binaries (`T_eff ≥ 6,200 K`, `log g > 3.7`, `σ_i < 8°`, zero double-lined flags) → **19,449** Above-Kraft-Break core (`T_eff ≥ 6,800 K`).
- **Monotonic 3D axial obliquity law:** Antipodal Watson `⟨ψ_ax⟩` rises from **8.5°** (`e < 0.10`, Δ2lnL = 491.6, `r_part = +0.295`) to **54.9°** (`e ≥ 0.72`, isotropic limit `57.3°`, Δ2lnL = 0.7, `r_part = −0.032`); directional vMF `⟨ψ⟩` rises from **8.5° [4.7°, 12.0°]** to **68.8° [52.4°, 90.0°]**, while Keplerian `RV_amp` stays positive (`+0.406 → +0.282`) and `sin(2Ω)` stays flat (`+0.009`, `p = 0.41`).
- **Eccentricity-dependent population mixing:** Aligned core (`ψ_0 ≲ 4°`, boundary-limited upper bound) + isotropic component rising smoothly from `~11.5%` at `e = 0` through `50%` at `e_50 = 0.326` (`w = 0.160`) to `75%` at `e = 0.50` beats isotropy by **Δ(2 ln L) = 1,915.1**, constant obliquity by **706.6 (`p = 3.8 × 10⁻¹⁵⁴`)**, and smooth exponential decay by **+284.5 (ΔBIC = −274.6)**.
- **4D decoupling & tidal/eccentricity robustness:** `sin i × e` gives `z = −11.69σ` (`p = 1.4 × 10⁻³¹`), while `sin i × log10(a_AU)` is `−1.51σ` (`p = 0.13`, scale-invariant across `0.3–6 AU`). The law persists unchanged at wide periastra `q = a(1 − e) ≥ 1.0 AU` (`p = 1.5 × 10⁻¹⁴³` at `e < 0.25` → null `p = 0.46` at `e ≥ 0.50`) and high-precision eccentricities `σ_e < 0.03` (`p = 6.9 × 10⁻¹²¹` → `+0.052`).
- **`v_eq`-prior-free Roche breakup test (`sin i < 0.40`):** Aligned-breakup violators jump **3.59×** from **4.42% (14/317)** at `e < 0.25` to **14.23% (38/267)** at `e ≥ 0.25` (Fisher `p = 3.5 × 10⁻⁵`; `12.64%` at `e ≥ 0.50`, `p = 0.0097`).
- **Independent 3-telescope ground confirmation (`N = 3,059` unique hot):** Combined `e < 0.25`: `ρ = +0.2146` (`p = 6.85 × 10⁻¹⁶`) collapsing to null at `e ≥ 0.50` (`ρ = +0.053`, `p = 0.184`; APOGEE+Glebocki 3D MLE = `90.0°` exact isotropy). Exact matched-star comparison (`N = 738` identical `≥ 6,800 K`, `e < 0.25` stars) gives `ρ = +0.3635` (Gaia) vs. `+0.2759` (APOGEE), reconciling APOGEE's broader parametric width (`43.8°` vs. `15.1°`) as H-band scatter and the `96 km/s` cap.
