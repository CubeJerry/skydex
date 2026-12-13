# Euclid DR1-Foundation Cosmic-Noon Galaxy Merger Physics

Reproducible code, audited statistics, publication vector figures, and standalone LaTeX/PDF research paper for Skydex entry `euclid-dr1-cosmic-noon-merger-physics`:

> **Damped Merger-Associated Star Formation, Enhanced Optical Asymmetry, and N2-Index Depression at Cosmic Noon: 78,099 Spectroscopic Close Galaxy Pairs in *Euclid* DR1-Foundation**
> Jerry Jiaheng Chen (`@CubeJerry`) — December 13, 2026

## Package Contents

- `paper.pdf` / `paper.tex` — Compiled 8-page two-column research manuscript and standalone LaTeX source.
- `fetch_catalogs.py` — Adaptive-tiled public-archive fetcher with exact server `COUNT(*)` verification for:
  - ESA *Euclid* DR1-Foundation TAP (`eas.esac.esa.int`, `data_set_release = DR1_R1`, released 12 November 2026): EDFN (`357,995`), EDFS (`672,449`), and EDFF (`34,994`) (`1,065,438` total galaxies across `52.7 deg²` designed / `76.8 deg²` ≥1-pass Deep Survey area; verified 1:1 unique `object_id` after `spe_rank = 0`), including SPE/MER/PHZ quality flags (`spe_z_rel`, `spe_class`, `spe_error_flag`, `spe_npix`, `spe_n_dith_med`, `det_quality_flag`, `phz_flags`).
  - Direct NISP emission lines (`dr1.spectro_line_features_spe_line_features_deep`, `526,014` rows across `142,886` unique galaxies out of `152,657` targeted, including `spe_line_qual_gf`, `spe_line_flux_err_gf`, and direct-integration fluxes) plus all `4,514` `Ha_broad` AGN.
  - SDSS-I/II Legacy + MPA-JHU local comparison (`SpecObj` with `plate`/`tile`, `galSpecExtra`, `galSpecLine` via SDSS DR18 SkyServer; `155,275` NGC galaxies, `0.03 <= z <= 0.12`).
- `analyze.py` — Single-source-of-truth analysis script implementing:
  - Redshift-space pair extraction (`θ >= 2.0"`, `0.25 <= q <= 1`, `|Δv| < 500 km/s`), matched isolated twin controls (`K=10` for PHZ SED sSFR & VIS asymmetry; `K=3` nearest twins for NISP emission lines) + matched pseudo-pair placebos (pooled Euclid PHZ `−0.0005 ± 0.0033` dex; NISP `K=3` `+0.0016` and `−0.0021` dex), DESI empirical redshift-error calibration (`f_cal = 1.36`), and identical-`θ` velocity-offset projected nulls (`3,000 <= |Δv| < 15,000 km/s`).
  - `2,000`-iteration Union-Find connected-component bootstraps (`63,968` components) and a two-way control-reuse covariance correction across `K=10` isolated twins (`0.8%–6.1%` SE inflation).
  - Single-grism RGS (`spe_line_qual_gf` in `{212, 252}`) line filtering, joint complex SNR vs. marginal individual `F([NII])/σ_F([NII])` (`>= 2`, `>= 3`) audits, wide-`θ` / PA-quadrant N2 Cochran `Q` heterogeneity test (`Q = 9.15, p = 0.027`), `z = 1.08` grism-transition split, `Ha_broad` + high-N2 AGN exclusion, and direct-integration (`DI`) extraction check.
  - Gap-free all-candidate-edge velocity profile (`51,760` directed edges / `27,043` undirected pairs across all 7 bins from `0` to `15,000 km/s`, no minimum-`|Δv|` order-statistic bias), matched 4D `(θ, z, log M_*, q)` cell-by-cell primary ATT contrasts (`163` cells, `80.4%` positive), primary internal *Euclid* evolution (`z = 0.71 → 1.57` under common `17.5–50 kpc` floor, confirmed under unified empirical `(z, M_*)` SFMS ridge at `3.35σ`), and SDSS `55"` fibre-collision distinct-plate (`plate_1 != plate_2`) & multi-plate-overlap (`n_plates >= 2`) audit.
- `make_figures.py` — Generates `fig_profiles.pdf` and `fig_controls.pdf` directly from `results.json`.
- `results.json` — Complete machine-readable audited statistics.
- `flagship_pairs.csv` — 11 flagship equal-mass Cosmic-Noon interacting pairs across EDFN, EDFS, and EDFF.

## Quick Start

```bash
# Offline verification of committed audited statistics
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py

# Regenerate vector figures from results.json
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/make_figures.py

# Recompile paper.pdf
(cd findings/code/euclid-dr1-cosmic-noon-merger-physics && pdflatex paper.tex && pdflatex paper.tex && pdflatex paper.tex)

# Full archive re-download & end-to-end recomputation
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/fetch_catalogs.py --cache-dir ./cache
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py --cache-dir ./cache --export-line-targets
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/fetch_catalogs.py --cache-dir ./cache --fetch-lines
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py --cache-dir ./cache --recompute
```
