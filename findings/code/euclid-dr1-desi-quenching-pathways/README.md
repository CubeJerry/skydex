# Euclid DR1 × DESI DR1 Quenching Pathways & Bar Invariance — Reproduction Package

Companion code, verified outputs, and compiled manuscript for Skydex entry `euclid-dr1-desi-quenching-pathways`.

## Files

- `fetch_catalogs.py` — End-to-end public-archive fetcher querying ESA Euclid DR1 TAP (`dr1.mosaic_product`, `dr1.mer_catalogue_wide_survey`, `dr1.mer_morphology_wide_survey`), DESI DR1 BGS Groups (`bgs-groups-dr1-v1.0.fits`), and SDSS DR18 SkyServer to build the 16,437-galaxy master cross-match (`euclid_desi_sdss_master.csv`).
- `analyze.py` — Single-source-of-truth statistical engine computing all 4D/5D nearest-neighbor matched-pair tests, 500-iteration seeded bootstrap 95% confidence intervals (seed `20261213`), group-centric `r_p / R_200` radial profiles, host halo-mass ladders, 6,920-disk galactic bar census, multivariate OLS regressions, independent SDSS DR18 confirmation, and disjoint sky/redshift/mass splits.
- `results.json` — Exact numerical outputs consumed by `make_figures.py`, the Skydex finding page, and `paper.tex`.
- `flagship_galaxies.csv` — Ten bright benchmark galaxies spanning isolated compacted S0s, cluster-core stripped satellite S0s, strongly barred quenched S0s, and unbarred star-forming disks.
- `make_figures.py` — Publication four-panel vector figure generator (`fig_quenching_pathways.pdf`).
- `paper.tex` / `paper.pdf` — Standalone two-column ApJ-Letters-style research manuscript.

## Quick Verification (Offline, < 1 s)

```bash
python3 findings/code/euclid-dr1-desi-quenching-pathways/analyze.py --verify
```

## Full End-to-End Rebuild from Public Archives

```bash
# 1. Fetch public Euclid DR1 + DESI DR1 + SDSS DR18 catalogs (~3 min, caches to ./euclid_desi_cache)
python3 findings/code/euclid-dr1-desi-quenching-pathways/fetch_catalogs.py --out-dir ./euclid_desi_cache

# 2. Recompute results.json and flagship_galaxies.csv
python3 findings/code/euclid-dr1-desi-quenching-pathways/analyze.py --input ./euclid_desi_cache/euclid_desi_sdss_master.csv

# 3. Regenerate publication figure and compile paper.pdf
python3 findings/code/euclid-dr1-desi-quenching-pathways/make_figures.py
pdflatex -interaction=nonstopmode -output-directory=findings/code/euclid-dr1-desi-quenching-pathways findings/code/euclid-dr1-desi-quenching-pathways/paper.tex
pdflatex -interaction=nonstopmode -output-directory=findings/code/euclid-dr1-desi-quenching-pathways findings/code/euclid-dr1-desi-quenching-pathways/paper.tex
```
