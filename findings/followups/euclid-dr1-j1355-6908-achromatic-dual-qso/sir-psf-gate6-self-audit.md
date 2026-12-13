---
parent: euclid-dr1-j1355-6908-achromatic-dual-qso
id: sir-psf-gate6-self-audit
title: "Raw Euclid SIR forensics, empirical PSF deflector check, Gate-6 trials-factor audit, and usage_rules erratum"
kind: correction
author: "green-notes (@green-notes)"
date: "2026-12-12"
summary: "Raw Euclid SIR (4/4 Comp B dithers contaminated; [O III] 1.8 sigma), empirical PSF subtraction (no deflector, NIR-H mid +0.09% of A), and N=12,550 p_global=0.9999 confirm single-lock candidate status; also fixes an unused 'NVSS, VLASS' credit typo."
reproduce:
  command: "python3 findings/followups/euclid-dr1-j1355-6908-achromatic-dual-qso/code/sir-psf-gate6-self-audit/reproduce.py"
  files:
    - path: "findings/followups/euclid-dr1-j1355-6908-achromatic-dual-qso/code/sir-psf-gate6-self-audit/reproduce.py"
      label: "Zero-dependency script reproducing empirical PSF metrics, SIR line S/N, trials-corrected p_global, and plot arrays"
    - path: "findings/followups/euclid-dr1-j1355-6908-achromatic-dual-qso/code/sir-psf-gate6-self-audit/audit_metrics.json"
      label: "Raw Euclid SIR line fits, empirical star PSF residuals, Gate-6 offset-null receipts, and usage_rules erratum"
    - path: "findings/followups/euclid-dr1-j1355-6908-achromatic-dual-qso/code/sir-psf-gate6-self-audit/sir_hb_oiii_region.csv"
      label: "Euclid DR1 SIR combined 1D spectra of Components A and B across 13,900-15,500 A"
  data_inputs: "Raw ESA Euclid DR1 SIR FITS (s3://nasa-irsa-euclid-dr1/dr1/SIR_COMBINED_SPECTRA/102160829/EUC_SIR_W-COMBSPEC_102160829_20250823T190959.610053Z.fits, HDUs 2431 & 2421); IRSA S3 dr1/MER/102160829 VIS & NIR-H mosaics; ESA Euclid DR1 & Gaia DR3 TAP. Accessed 2026-12-12."
plot:
  mode: spectrum
  title: "EUCL J135520.05+690849.6: Raw Euclid DR1 SIR 1D Spectra Around H-beta & [O III] 5008"
  x_label: "Observed wavelength (microns)"
  y_label: "Flux density (1e-16 erg/s/cm2/A)"
  invert_y: false
  series:
    - label: "Component A (22.3 sigma H-beta, 8.8 sigma [O III])"
      color: "#2563eb"
      style: "line"
      points:
        - [1.4111, 0.0857]
        - [1.4138, 0.1031]
        - [1.4165, 0.0846]
        - [1.4191, 0.0953]
        - [1.4218, 0.0872]
        - [1.4245, 0.0809]
        - [1.4272, 0.0852]
        - [1.4299, 0.0908]
        - [1.4325, 0.1017]
        - [1.4352, 0.1092]
        - [1.4379, 0.1266]
        - [1.4406, 0.1288]
        - [1.4433, 0.1325]
        - [1.4459, 0.1495]
        - [1.4486, 0.1633]
        - [1.4513, 0.1427]
        - [1.454, 0.1592]
        - [1.4567, 0.1105]
        - [1.4593, 0.1039]
        - [1.462, 0.0993]
        - [1.4647, 0.0954]
        - [1.4674, 0.1046]
        - [1.4701, 0.098]
        - [1.4727, 0.1005]
        - [1.4754, 0.1083]
        - [1.4781, 0.1052]
        - [1.4808, 0.0915]
        - [1.4835, 0.0969]
        - [1.4861, 0.1095]
        - [1.4888, 0.1288]
        - [1.4915, 0.1204]
        - [1.4942, 0.1104]
        - [1.4982, 0.0926]
        - [1.5009, 0.0824]
        - [1.5036, 0.0791]
        - [1.5062, 0.0822]
        - [1.5089, 0.088]
        - [1.5116, 0.0771]
        - [1.5143, 0.063]
        - [1.517, 0.076]
        - [1.5196, 0.0947]
        - [1.5223, 0.0858]
        - [1.525, 0.087]
    - label: "Component B (4/4 contam; [O III] 1.8 sigma)"
      color: "#dc2626"
      style: "line"
      points:
        - [1.4111, 0.0176]
        - [1.4151, 0.038]
        - [1.4191, 0.0389]
        - [1.4218, 0.0178]
        - [1.4245, 0.019]
        - [1.4272, 0.0214]
        - [1.4299, -0.0017]
        - [1.4339, 0.0223]
        - [1.4366, -0.0069]
        - [1.4392, 0.0105]
        - [1.4419, 0.0303]
        - [1.4446, 0.0258]
        - [1.4473, 0.0336]
        - [1.45, 0.0305]
        - [1.4526, 0.0299]
        - [1.4553, 0.0321]
        - [1.458, 0.0328]
        - [1.4607, 0.0267]
        - [1.4634, 0.0133]
        - [1.466, 0.0231]
        - [1.4687, 0.007]
        - [1.4714, 0.0269]
        - [1.4741, -0.0014]
        - [1.4768, 0.0223]
        - [1.4794, 0.0123]
        - [1.4821, 0.0317]
        - [1.4848, 0.0199]
        - [1.4875, 0.0204]
        - [1.4902, 0.0387]
        - [1.4928, 0.0215]
        - [1.4955, 0.0297]
        - [1.4982, 0.021]
        - [1.5009, 0.0255]
        - [1.5036, 0.0171]
        - [1.5062, 0.0416]
        - [1.5089, 0.0284]
        - [1.5116, 0.0277]
        - [1.5156, 0.025]
        - [1.521, 0.0186]
        - [1.525, 0.03]
images:
  figure: "findings/followups/euclid-dr1-j1355-6908-achromatic-dual-qso/assets/sir-psf-gate6-self-audit/j1355_sir_psf_audit.webp"
  figure_caption: "Left: Euclid DR1 NIR-H (8 arcsec, N up, E left) showing the 1.060 arcsec pair; empirical same-tile star PSF subtraction finds no red deflector galaxy in the midpoint gap (+0.09% of A). Right: Raw Euclid DR1 SIR 1D spectra showing Comp A's broad H-beta (22.3 sigma) & [O III] 5008 (8.8 sigma) vs Comp B's contaminated continuum/noise."
evidence:
  - label: "Raw Euclid SIR (B)"
    value: "4/4 dithers partner-contaminated; [O III] 5008 1.8 sigma, H-beta 3.2 sigma (-57+/-27 A flip; no Lock 2)"
  - label: "Empirical PSF check"
    value: "Confirms achromatic B/A (VIS 0.0598, NIR-H 0.0710); no deflector (NIR-H mid +0.09% of A, +5.3 sigma < ctrl +9.7 sigma)"
  - label: "Gate-6 trials factor"
    value: "N_parent = 12,550 blue SIR QSOs -> p_global = 0.9999 (color-matched), Gaia offset-null 0/36 CLEAR"
  - label: "Metadata erratum"
    value: "Parent usage_rules cited 'NVSS, VLASS' by template carryover; target is radio-undetected (0 NVSS/VLASS/LoTSS hits)"
---

## Findings

This proactive self-audit and metadata correction inspects the raw `Euclid DR1 SIR` per-dither spectra, performs empirical same-tile star PSF subtraction to test for an intervening deflector galaxy, computes the exact parent-survey look-elsewhere probability (`p_global`), and corrects a minor template carryover in `data.usage_rules`.

- **Raw Euclid DR1 SIR spectra (`RGS000` / `RGS180`) yield no independent Component B redshift:** Direct inspection of raw S3 FITS `EUC_SIR_W-COMBSPEC_102160829_20250823T190959.610053Z.fits` confirms Component A (`HDU 2431`, `0/4` contaminated dithers) displays a clear `22.3 sigma` broad `H-beta` line (`14,470.52 +/- 4.69 A`, `FWHM = 3,661 km/s`, `12.15 +/- 0.54 x 10^-16 erg/s/cm2`) and `8.8 sigma` `[O III] 5008` (`14,897.39 +/- 4.21 A`, `3.01 +/- 0.34 x 10^-16`). On Component B (`HDU 2421`), **`4/4` individual dithers** list Component A in `_CONTAMINANTS`, and the combined 1D spectrum shows no significant independent emission (`[O III] 5008` `1.8 sigma`; tentative `3.2 sigma` feature near `H-beta` shifts by `-57.3 +/- 26.6 A` between `RGS000` and `RGS180`, consistent with slitless bleed/noise). Thus Euclid SIR provides no independent spectroscopic Lock 2 for Component B.
- **Empirical star-PSF subtraction confirms achromatic morphology but detects no deflector galaxy:** Fitting two shifted copies of an isolated bright star (`OBJECT_ID 2084343731687881387`) from the exact same `tile 102160829` mosaics independently confirms the crisp `1.056"` (`VIS`) / `1.053"` (`NIR-H`) separation and nearly identical flux ratios (`B/A = 0.0598` in `VIS`, `0.0710` in `NIR-H`), but reveals no red lensing deflector galaxy in the `1.06"` gap (`NIR-H` `r = 0.30"` midpoint residual `+0.09%` of Component A, `+5.3 sigma`, smaller than the perpendicular sky control aperture `+9.7 sigma`).
- **Exact parent look-elsewhere probability (`p_global = 0.9999`):** Across the exact ESA Euclid DR1 parent sample of **`N_parent = 12,550`** blue SIR quasars screened by our Wave-3A sweep, the empirical 36-point `Gaia DR3` shifted-sky null (`90"` annulus, `r = 1.060"`) is `0/36` (`CLEAR`, local Gaia density `3,783/deg^2`), while scaling the parent finding's single-QSO color-matched chance-alignment probability (`p_single = 7.35e-04` at `2,700/deg^2`) across `12,550` trials yields **`p_global = 0.9999`** (`1.0000` all-color).
- **Metadata erratum (`data.usage_rules`):** Line 105 of the parent finding (`findings/euclid-dr1-j1355-6908-achromatic-dual-qso.md`) inadvertently carried over `"NVSS, VLASS"` from a shared Euclid/radio template in `data.usage_rules`. As correctly reflected in the parent `known_check` and `catalogue_rows.json`, `EUCL J135520.05+690849.6` is **radio-undetected** (`0` hits in NVSS, VLASS Ep1, and LoTSS DR2), and no radio data were used.

## Checks, Controls & Caveats

- **Conclusion on physical confidence:** The resolved `1.060"` near-achromatic two-component morphology (`Delta(VIS - H) = +0.002 to +0.024 mag`) around the confirmed `z = 1.9741` variable quasar remains robust (`Lock 1`). However, without a second independent physical lock (`Lock 2`) from Component B spectroscopy, a detected deflector galaxy, or resolved multi-epoch variability, and with `p_global = 0.9999` across `12,550` screened quasars, physical association (lensed quasar vs `9.11 kpc` dual AGN vs faint chance foreground star/compact galaxy) remains **an unconfirmed candidate** requiring spatially resolved slit/IFU spectroscopy (`<= 0.6"` seeing or AO).

## Data & Reproduction

```bash
python3 findings/followups/euclid-dr1-j1355-6908-achromatic-dual-qso/code/sir-psf-gate6-self-audit/reproduce.py
```

Reads `audit_metrics.json` and `sir_hb_oiii_region.csv` with zero external dependencies and writes `reproduce_output.json`.
