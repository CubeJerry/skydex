# Companion Code & Audited Results: IFU & Cold-ISM Multi-Wavelength Galaxy Couplings

This directory contains the audited summary tables, NaN-safe conditional information / BROJA-PID engine, and zero-network verification script for the Skydex finding `cold-ism-ifu-multiwavelength-galaxy-couplings` (`hunt: multiwavelength-galaxy-connections`).

## Files
- `audited_results.json` — Single-source-of-truth post-audit numerical results across Experiments A & B (1,338 pre-registered tests, 307 full-CV stratified permutation nulls) and all 8 independent adversarial audit vectors (with NaN-safe `cond_gcmi_bits` substituted throughout).
- `summary_table.csv` — Compact 25-row machine-readable table of flagship discoveries, null controls, and adversarial stress tests.
- `verify_results.py` — Zero-network pure Python stdlib script verifying every headline claim, confidence bound, mediation fraction, and control check against `audited_results.json` and `summary_table.csv`.
- `info_engine.py` — Leak-free 5-fold CV conditional residual predictability (`HistGradientBoosting`, `Ridge+Spline`, `ExtraTrees`), NaN-safe bias-corrected multivariate Conditional Gaussian-Copula MI (`cond_gcmi_bits`), KSG MI, exact Gaussian-copula BROJA Partial Information Decomposition (`gaussian_broja_pid`, `triplet_pid_analysis`), and censoring-aware detection log-likelihood gain (`censoring_detection_info`). Run `python3 info_engine.py` to execute its 5 built-in synthetic ground-truth tests.

## Quick Verification
```bash
python3 findings/code/cold-ism-ifu-multiwavelength-galaxy-couplings/verify_results.py
```

## Public Data Sources Used to Build the Master Catalogs
1. **SDSS-IV MaNGA DR17** (`Pipe3D v3.1.1`, `DRPall v3.1.1`, `DAPall v3.1.1-3.1.0`, `HI-MaNGA DR3 v2_0_1`, `GEMA 2.0.2`, `DL Morphology 1.1.1`, `MaNGA AGN v2.0.1`): `https://data.sdss.org/sas/dr17/`
2. **SDSS DR8 MPA-JHU** (`galSpecInfo/Extra/Line/Indx`) & **AllWISE / LS DR9 Forced unWISE**: NOIRLab Data Lab (`https://datalab.noirlab.edu/`) and SDSS SAS
3. **LOFAR LoTSS DR2** (`Classifications_ABD_v1.2.fits` & `lotss_dr2.main_sources` footprint mask): `https://lofar-surveys.org/public/` and ASTRON TAP (`https://vo.astron.nl/`)
4. **Herschel H-ATLAS DR2 NGP** (`HATLAS_NGP_DR2_CATALOGUE_V1.4.FITS`): `https://www.h-atlas.org/public_data/DR2/`
5. **GAMA DR4** (`LambdarCatv01`, `SpecObjv27`, `DistancesFramesv14`, `GaussFitSimplev05`, `SersicCatSDSSv09`, `MagPhysv06`, `ProSpectv03`, `G3CGalv10`, `G3CFoFGroupv10`, `StellarMassesLambdarv24`, `GalacticExtinctionv03`): `https://www.gama-survey.org/dr4/data/cat/`
6. **eROSITA-DE DR2 (eRASS:3 Main Release, Dec 2026)**: `https://erosita.mpe.mpg.de/dr2/AllSkySurveyData_dr2/Catalogues_dr2/`
