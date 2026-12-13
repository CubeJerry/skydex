# Gaia DR4 Binary Spin–Orbit Obliquity (`gaia-dr4-binary-spin-orbit-obliquity`)

Companion reproducible code, audited datasets, and compiled 6-page ApJ-Letters-style research paper for the Skydex finding **Direct All-Sky Measurement of Stellar Spin–Orbit Obliquity Across 29,959 Gaia DR4 Astrometric Binaries**.

## Files in This Directory

| File | Description |
|---|---|
| `paper.pdf` | Compiled 6-page two-column research paper (ApJ-Letters style) |
| `paper.tex` | Standalone LaTeX manuscript (builds `paper.pdf` via `pdflatex`) |
| `fetch_catalogs.py` | Deterministic ESA Gaia DR4 TAP + VizieR CfA public-archive fetcher (primary-key `source_id` slicing, 0% truncation) |
| `analyze.py` | Single-source-of-truth analysis script: exact quantile-mapped 3D vMF & Watson MLEs, exact `brentq` 95% CIs, continuous model selection, 4D decoupling, Roche breakup test, triple excitation test, 3-survey ground confirmation, and `--verify-ground` offline mode |
| `make_figures.py` | Generates publication vector PDFs (`fig_obliquity.pdf`, `fig_controls.pdf`) directly from `results.json` |
| `results.json` | Exact computed statistics, 3D obliquities, 95% CIs, model-comparison likelihoods, injection–recovery checks, and null controls |
| `ground_validation.csv` | Compact table of all 3,623 ground-based spectroscopic `v sin i` binary matches (APOGEE DR17, GALAH DR4, Glebocki+2005; 3,059 unique hot binaries + 362 below-Kraft cool MS controls) |
| `flagship_systems.csv` | Curated bright flagship systems (4 model-free high-e Roche breakup-misaligned binaries + 6 APOGEE-confirmed circular aligned benchmarks) |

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
- **Monotonic 3D obliquity law:** `⟨ψ⟩(e)` rises from **8.5° [4.7°, 12.0°]** (`e < 0.10`, Δ2lnL = 491.6, `r_part = +0.295`) through **37.9°** (`0.30 ≤ e < 0.40`) to **68.8° [52.4°, 90.0°]** (`e ≥ 0.72`, Δ2lnL = 0.7, `r_part = −0.032`), while Keplerian `RV_amp` stays positive (`+0.406 → +0.282`) and `sin(2Ω)` stays flat (`+0.009`, `p = 0.41`).
- **Bimodal two-population assembly:** Aligned core (`ψ_0 ≲ 4°`) + isotropic component crossing 50% at `e_50 = 0.326` (`w = 0.160`) beats isotropy by **Δ(2 ln L) = 1,915.1 (>43.7σ)**, constant obliquity by **706.6 (`p = 3.8 × 10⁻¹⁵⁴`)**, and smooth exponential decay by **+284.5 (ΔBIC = −274.6, >16.8σ)**.
- **4D decoupling:** `sin i × e` gives `z = −11.69σ` (`p = 1.4 × 10⁻³¹`), while `sin i × log10(a_AU)` is `−1.51σ` (`p = 0.13`, scale-invariant across `0.3–6 AU`).
- **Model-free Roche breakup proof (`sin i < 0.40`):** Aligned-breakup violators jump **3.59×** from **4.42% (14/317)** at `e < 0.25` to **14.23% (38/267)** at `e ≥ 0.25` (Fisher `p = 3.5 × 10⁻⁵`; `12.64%` at `e ≥ 0.50`, `p = 0.0097`).
- **Independent 3-telescope ground confirmation (`N = 3,059` unique hot):** Combined `e < 0.25`: `ρ = +0.2146` (`p = 6.85 × 10⁻¹⁶`) collapsing to null at `e ≥ 0.50` (`ρ = +0.053`, `p = 0.184`; APOGEE+Glebocki 3D MLE = `90.0°` exact isotropy).
