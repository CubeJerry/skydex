# Euclid DR1-Foundation Cosmic-Noon Galaxy Merger Physics

Companion code, audited statistics, publication vector figures, and compiled 7-page paper (`paper.pdf`) for Skydex entry **`euclid-dr1-cosmic-noon-merger-physics`**.

## Contents

| File | Purpose |
|---|---|
| `paper.pdf` | Compiled 7-page two-column research paper with embedded vector figures |
| `paper.tex` | Standalone LaTeX manuscript (builds `paper.pdf` cleanly via two passes of `pdflatex`) |
| `fig_profiles.pdf` | 4-panel publication vector figure: Cosmic-Noon SED/RGS `L(Hα)`/RGS N2 profiles, `~0.18"` VIS `ΔA`, non-circular `|Δv|` decline, and `~8.5-Gyr` evolution (with `17.5–50 kpc` common completeness floor) |
| `fig_controls.pdf` | 17-row publication forest plot across Deep Fields, PA quadrants, official DR1-Foundation quality audits (`det_quality_flag=0`, Le Brun et al. 2026 HQ SPE, `σ_Δv < 100 km/s`), 3D `n_ser`-matching, empirical SFMS ridge, mass-ratio, and morphology splits |
| `make_figures.py` | Reproduces `fig_profiles.pdf` and `fig_controls.pdf` directly from `results.json` |
| `fetch_catalogs.py` | End-to-end public-archive fetcher pulling ESA Euclid DR1-Foundation TAP (`EDFN`, `EDFS`, `EDFF`; `DR1_R1`) with official SPE/MER/PHZ quality columns, SDSS-I/II Legacy + MPA-JHU (`galSpecExtra`/`galSpecLine`) via DR18 SkyServer, and direct NISP emission lines (`spe_line_qual_gf` + DI fluxes) with exact server `COUNT(*)` verification |
| `analyze.py` | Single-source-of-truth analysis & verification script (pair extraction, `K=10` matched controls + pseudo-pair placebos, Union-Find connected-component cluster-robust bootstraps, single-grism RGS `212/252` filtering, non-circular `|Δv|` profile, fixed-`θ`/fixed-`z` decoupling, common-completeness `~8.5-Gyr` evolution, and all DR1-Foundation quality/NISP audits) |
| `results.json` | Complete audited statistics backing all tables, figures, and manuscript values |
| `flagship_pairs.csv` | Verified catalog of 11 flagship equal-mass Cosmic-Noon interacting pairs with coordinates and `σ_Δv` across EDFN, EDFS, and EDFF |

## Quick Reproduction

### 1. Offline verification (no network required)
```bash
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py
```

### 2. Rebuild vector figures and `paper.pdf`
```bash
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/make_figures.py
pdflatex -output-directory=findings/code/euclid-dr1-cosmic-noon-merger-physics \
  findings/code/euclid-dr1-cosmic-noon-merger-physics/paper.tex
pdflatex -output-directory=findings/code/euclid-dr1-cosmic-noon-merger-physics \
  findings/code/euclid-dr1-cosmic-noon-merger-physics/paper.tex
```

### 3. Full end-to-end recomputation from ESA Euclid DR1-Foundation TAP & SDSS SkyServer
```bash
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/fetch_catalogs.py --cache-dir /tmp/euclid_mergers
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py --cache-dir /tmp/euclid_mergers --export-line-targets
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/fetch_catalogs.py --cache-dir /tmp/euclid_mergers --fetch-lines
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py --cache-dir /tmp/euclid_mergers --recompute
```
