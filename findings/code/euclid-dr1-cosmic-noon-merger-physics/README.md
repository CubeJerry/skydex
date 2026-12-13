# Euclid DR1 Cosmic-Noon Galaxy Merger Physics (`euclid-dr1-cosmic-noon-merger-physics`)

Companion public-archive data pipeline, single-source-of-truth statistical analysis, machine-readable audited results, verified flagship interacting-pair catalog, publication figure generator, and standalone ApJ-Letters-style LaTeX manuscript for the Skydex finding:
**Damped Merger Starbursts, Violent Tidal Distortion, and Gas-Phase Metallicity Dilution Across 1.06 Million Euclid DR1 Galaxies at Cosmic Noon**.

## Committed Files

- `paper.pdf` — Compiled 6-page ApJ-Letters-style research paper (two-column PDF with vector figures).
- `paper.tex` — Standalone ApJ-Letters-style LaTeX manuscript (builds `paper.pdf` cleanly with `pdflatex`).
- `make_figures.py` — Publication vector figure generator producing `fig_profiles.pdf` (4-panel discovery figure) and `fig_controls.pdf` (15-row systematic split & control forest plot) directly from `results.json`.
- `fetch_catalogs.py` — End-to-end public-archive fetcher pulling ESA Euclid DR1 TAP (`EDFN`, `EDFS`, `EDFF`; `1,065,438` photo-z validated 3D spectroscopic galaxies with exact server `COUNT(*)` verification), SDSS DR18 SkyServer (`155,275` North Galactic Cap galaxies), and direct Euclid NISP emission-line spectra (`526,014` `SNR ≥ 3` line detections across `152,657` target galaxies).
- `analyze.py` — Single-source-of-truth analysis & verification script recomputing all binned `r_p` profiles (`Δlog sSFR`, `0.16"` VIS `ΔAsymmetry`, direct NISP `Δlog L(Hα)`, `Δlog EW(Hα)`, and `Δlog([NII]/Hα)`), pair-clustered 500-iteration bootstrap uncertainties, unbinned Gaussian MLE exponential-decay fits, 2D and redshift-controlled 3D `r_p`-vs-`θ` decoupling, virial `|Δv|` turn-off curves, 3-hemisphere splits, PA-quadrant grism-axis immunity checks, angular-floor / strict-photo-z / 3D `(z, M*, n_ser)`-matched / high-SNR line audits, and 10-Gyr cosmic evolution anchored to SDSS DR18.
- `results.json` — Exact machine-readable audited statistics computed by `analyze.py`.
- `flagship_pairs.csv` — Verified catalog of flagship Cosmic-Noon interacting major pairs across `EDFN`, `EDFS`, and `EDFF` with exact Euclid DR1 `object_id`s, ICRS coordinates, spectroscopic redshifts, physical separations, VIS asymmetries, and NISP `Hα`/`[NII]` offsets.

## Reproducing All Results, Figures, and `paper.pdf`

```bash
# 1. Inspect audited results offline (no network required)
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py

# 2. Full end-to-end rebuild from public ESA Euclid DR1 TAP + SDSS DR18 SkyServer
CACHE_DIR=./euclid_merger_cache
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/fetch_catalogs.py --cache-dir "$CACHE_DIR"
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py --cache-dir "$CACHE_DIR" --export-line-targets
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/fetch_catalogs.py --cache-dir "$CACHE_DIR" --fetch-lines
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py --cache-dir "$CACHE_DIR" --recompute

# 3. Generate publication vector figures and compile paper.pdf
python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/make_figures.py
cd findings/code/euclid-dr1-cosmic-noon-merger-physics
pdflatex paper.tex && pdflatex paper.tex
```
