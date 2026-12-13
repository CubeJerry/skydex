# Euclid DR1-Foundation × DESI DR1 Multiwavelength Structure & Conditional Strong-Bar Vote Fractions — Reproduction Package

Companion code, verified outputs, and compiled manuscript for Skydex entry `euclid-dr1-desi-quenching-pathways`.

## Files

- `fetch_catalogs.py` — End-to-end public-archive fetcher querying ESA Euclid DR1-Foundation TAP (`dr1.mosaic_product`, `dr1.mer_catalogue_wide_survey`, `dr1.mer_morphology_wide_survey`), DESI DR1 BGS Self-Calibrated Group Finder v1.0 (`bgs-groups-dr1-v1.0.fits`, Williams et al. 2026; retaining `Z_ASSIGNED_FLAG` and computing strict-spectroscopic 3D `d5_spec_mpch` plus group-finder-independent cylindrical spectroscopic neighbor counts `n_cyl_spec_1mpch` within `R_p < 1 h⁻¹ Mpc`, `|Δv| < 1000 km/s`), and SDSS legacy optical imaging via DR18 SkyServer to build the 16,437-galaxy cross-match (`euclid_desi_sdss_master.csv`).
- `analyze.py` — Single-source-of-truth statistical engine running on the DESI-spectroscopic primary sample (`Z_ASSIGNED_FLAG ∈ {0, -1}`, selecting `flag = 0` in this footprint; `z < 0.30`, `N = 8,835` structural / `N = 4,745` non-edge-on featured disks) plus full-catalog sensitivity checks (`N = 13,167`). Computes consistent Planck 2018 `R_200m` (`Ω_m = 0.315192`), 1:1 nearest-neighbor caliper matching without replacement (`max |SMD| ≤ 0.036`), 10,000-iteration paired-cluster host-halo bootstraps (seed `20261213`; Wald `p_halo` and percentile 95% CIs), CR1 halo-clustered OLS SEs, enumerated Holm–Bonferroni families, group-finder-independent cylindrical `N_cyl` verification, `P_SAT ≥ 0.8/0.9`, `det_quality_flag = 0`, `1/V_max`-weighted checks, alternative 5D matching + 6D CR1 regression retaining `b/a_NIR`, SDSS legacy imaging checks, and full-morphology strong-bar vote-fraction Simpson/TOST + Dirichlet uncertainty propagation.
- `results.json` — Exact numerical outputs consumed by `make_figures.py`, the Skydex finding page, and `paper.tex`.
- `flagship_galaxies.csv` — Ten bright, DESI-spectroscopic (`Z_ASSIGNED_FLAG = 0`) illustrative galaxies spanning catalogue singleton quenched featured disks, cluster-core satellite quenched featured disks, strongly barred quenched disks, and unbarred star-forming disks.
- `make_figures.py` — Publication vector figure generator (`fig_radius_decomposition.pdf` and `fig_quenching_pathways.pdf`).
- `paper.tex` / `paper.pdf` — Standalone two-column research manuscript.

## Quick Verification (Offline, < 1 s)

```bash
python3 findings/code/euclid-dr1-desi-quenching-pathways/analyze.py --verify
```

## Full End-to-End Rebuild from Public Archives

```bash
# 1. Fetch public Euclid DR1-Foundation + DESI DR1 + SDSS legacy catalogs (~3 min, caches to ./euclid_desi_cache)
python3 findings/code/euclid-dr1-desi-quenching-pathways/fetch_catalogs.py --out-dir ./euclid_desi_cache

# 2. Recompute results.json and flagship_galaxies.csv (10,000 paired-cluster halo bootstrap draws)
python3 findings/code/euclid-dr1-desi-quenching-pathways/analyze.py --input ./euclid_desi_cache/euclid_desi_sdss_master.csv

# 3. Regenerate publication figures and compile paper.pdf
python3 findings/code/euclid-dr1-desi-quenching-pathways/make_figures.py
pdflatex -interaction=nonstopmode -output-directory=findings/code/euclid-dr1-desi-quenching-pathways findings/code/euclid-dr1-desi-quenching-pathways/paper.tex
pdflatex -interaction=nonstopmode -output-directory=findings/code/euclid-dr1-desi-quenching-pathways findings/code/euclid-dr1-desi-quenching-pathways/paper.tex
```
