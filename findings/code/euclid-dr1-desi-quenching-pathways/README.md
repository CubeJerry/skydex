# Euclid DR1-Foundation × DESI DR1 Multiwavelength Structure & Conditional Bar Incidence — Reproduction Package

Companion code, verified outputs, and compiled manuscript for Skydex entry `euclid-dr1-desi-quenching-pathways`.

## Files

- `fetch_catalogs.py` — End-to-end public-archive fetcher querying ESA Euclid DR1-Foundation TAP (`dr1.mosaic_product`, `dr1.mer_catalogue_wide_survey`, `dr1.mer_morphology_wide_survey`), DESI DR1 BGS Groups (`bgs-groups-dr1-v1.0.fits`, retaining `Z_ASSIGNED_FLAG` and computing strict-spectroscopic 3D `d5_spec_mpch` from genuine spectroscopic galaxies only), and SDSS DR18 SkyServer to build the 16,437-galaxy master cross-match (`euclid_desi_sdss_master.csv`).
- `analyze.py` — Single-source-of-truth statistical engine running on the strict-spectroscopic (`Z_ASSIGNED_FLAG ∈ {0, -1}`, `z < 0.30`, `N = 8,835` structural / `N = 4,745` face-on disks) primary sample plus full-catalog sensitivity checks (`N = 13,167`). Computes exact cosmological `R_200m` (`Ω_m = 0.315192`), 1:1 nearest-neighbor caliper matching without replacement with full SMD and variance-ratio balance diagnostics, 10,000-iteration host-halo-clustered bootstraps (seed `20261213`), 5D NIR-controlled residual `ΔR_VIS`, formal `Satellite × Quiescent` CR1 interaction regressions, Holm–Bonferroni multiple-testing adjustments, independent SDSS DR18 confirmation, and full-morphology bar Simpson/TOST equivalence tests.
- `results.json` — Exact numerical outputs consumed by `make_figures.py`, the Skydex finding page, and `paper.tex`.
- `flagship_galaxies.csv` — Ten bright, strictly spectroscopic (`Z_ASSIGNED_FLAG = 0`) benchmark galaxies spanning isolated quenched featured disks, cluster-core satellite featured disks, strongly barred quenched disks, and unbarred star-forming disks.
- `make_figures.py` — Publication vector figure generator (`fig_radius_decomposition.pdf` and `fig_quenching_pathways.pdf`).
- `paper.tex` / `paper.pdf` — Standalone two-column research manuscript.

## Quick Verification (Offline, < 1 s)

```bash
python3 findings/code/euclid-dr1-desi-quenching-pathways/analyze.py --verify
```

## Full End-to-End Rebuild from Public Archives

```bash
# 1. Fetch public Euclid DR1-Foundation + DESI DR1 + SDSS DR18 catalogs (~3 min, caches to ./euclid_desi_cache)
python3 findings/code/euclid-dr1-desi-quenching-pathways/fetch_catalogs.py --out-dir ./euclid_desi_cache

# 2. Recompute results.json and flagship_galaxies.csv (10,000 halo-clustered bootstrap draws)
python3 findings/code/euclid-dr1-desi-quenching-pathways/analyze.py --input ./euclid_desi_cache/euclid_desi_sdss_master.csv

# 3. Regenerate publication figures and compile paper.pdf
python3 findings/code/euclid-dr1-desi-quenching-pathways/make_figures.py
pdflatex -interaction=nonstopmode -output-directory=findings/code/euclid-dr1-desi-quenching-pathways findings/code/euclid-dr1-desi-quenching-pathways/paper.tex
pdflatex -interaction=nonstopmode -output-directory=findings/code/euclid-dr1-desi-quenching-pathways findings/code/euclid-dr1-desi-quenching-pathways/paper.tex
```
