# Gaia-BHOI-094: attached data

All values are copied unrounded from public archives on 2026-12-13.

| File | Contents |
|---|---|
| `dr4_orbits.csv` | Gaia DR4 `gaiadr4.bh_two_body_orbit` columns for BHOI-094 (5308892530675338752) and BHOI-059 (2232326539342829056). `t_periastron` is in days from the DR4 reference epoch 2017.5 (MJD 57936.375, TCB). `tentative_parallax_bias` is subtracted from `parallax` (this reproduces DR4 `mass_function_astro` exactly). |
| `rv_bhoi094.csv` | `mjd`: for Gaia rows, `obs_time_rv` + 55197.0 (barycentric TCB); for the GIRAFFE row, the ESO ADP mid-exposure MJD. `rv_kms`, `rv_err_kms`: barycentric radial velocity and its error. The 22 Gaia rows are all `rv_validity_flag = True` epochs of `gaiadr4.rvs_epoch_parameters_single` (Gaia@AIP TAP). The GIRAFFE value is the mean of 12 lines in HR15/HR18/HR21 (programme 112.25ES.001); its error column is the line scatter (statistical error 0.1 km/s; the wavelength zero point was not independently checked). |
| `cluster_m1.csv` | Primary-mass values used to turn the mass function into a companion mass: Ruprecht 79 cluster-age isochrone (16/50/84%), single-star PARSEC fit, and the mass implied by the Gaia P/2 photometric amplitude (with and without the ESP-HS log g). |
| `recompute.py` | Standard-library script that recomputes every orbit-based number quoted in the entry from these tables. |

Not redone here (larger local scripts on public data): the epoch-astrometry refit, the ellipsoidal (P/2) analysis of Gaia epoch photometry, the Swift/UVOT calibration against field stars, the cluster-age isochrone fit and the impostor χ² grid.
