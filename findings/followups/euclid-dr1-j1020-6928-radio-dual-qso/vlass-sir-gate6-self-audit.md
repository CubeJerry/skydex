---
parent: euclid-dr1-j1020-6928-radio-dual-qso
id: vlass-sir-gate6-self-audit
title: "VLASS 3 GHz beam calibration, raw Euclid SIR forensics, empirical PSF check, and Gate-6 trials-factor audit"
kind: follow-up
author: "green-notes (@green-notes)"
date: "2026-12-12"
summary: "VLASS 1.2 beam calibration (3.38x2.55 arcsec vs 3.26x2.28 arcsec beam), raw Euclid SIR (4/4 Comp B dithers contaminated, 23/23 H-alpha bins masked), empirical PSF check, and N=12,550 p_global=0.9996 confirm single-lock candidate status."
reproduce:
  command: "python3 findings/followups/euclid-dr1-j1020-6928-radio-dual-qso/code/vlass-sir-gate6-self-audit/reproduce.py"
  files:
    - path: "findings/followups/euclid-dr1-j1020-6928-radio-dual-qso/code/vlass-sir-gate6-self-audit/reproduce.py"
      label: "Zero-dependency script reproducing VLASS beam quadrature, SIR mask counts, trials-corrected p_global, and plot arrays"
    - path: "findings/followups/euclid-dr1-j1020-6928-radio-dual-qso/code/vlass-sir-gate6-self-audit/audit_metrics.json"
      label: "Raw VLASS1.2 + 3 tile calibrators, Euclid SIR line fits, empirical star PSF residuals, and Gate-6 offset-null receipts"
    - path: "findings/followups/euclid-dr1-j1020-6928-radio-dual-qso/code/vlass-sir-gate6-self-audit/sir_halpha_region.csv"
      label: "Euclid DR1 SIR combined 1D spectra of Components A and B across 15,200-16,800 A"
  data_inputs: "Legacy Surveys VLASS1.2 3 GHz FITS cutouts (0.5 arcsec/px) for target & 3 VizieR VLASS1QLCIR (J/ApJS/255/30) SCode=S tile calibrators; raw ESA Euclid DR1 SIR FITS (s3://nasa-irsa-euclid-dr1/dr1/SIR_COMBINED_SPECTRA/102161051/EUC_SIR_W-COMBSPEC_102161051_20250823T191227.003289Z.fits, HDUs 2922 & 2912); IRSA S3 dr1/MER/102161051 VIS & NIR-H mosaics; ESA Euclid DR1 & Gaia DR3 TAP. Accessed 2026-12-12."
plot:
  mode: spectrum
  title: "EUCL J102033.57+692828.8: Raw Euclid DR1 SIR 1D Spectra Around H-alpha (1.598 um)"
  x_label: "Observed wavelength (microns)"
  y_label: "Flux density (1e-16 erg/s/cm2/A)"
  invert_y: false
  series:
    - label: "Component A (56.8 sigma H-alpha, 0/4 contam)"
      color: "#2563eb"
      style: "line"
      points:
        - [1.5451, 0.0706]
        - [1.5478, 0.0746]
        - [1.5505, 0.07]
        - [1.5531, 0.0719]
        - [1.5558, 0.0759]
        - [1.5585, 0.0787]
        - [1.5612, 0.0755]
        - [1.5639, 0.0851]
        - [1.5665, 0.0859]
        - [1.5692, 0.097]
        - [1.5719, 0.0983]
        - [1.5746, 0.1136]
        - [1.5799, 0.141]
        - [1.5826, 0.1538]
        - [1.5853, 0.1627]
        - [1.588, 0.1836]
        - [1.5907, 0.1994]
        - [1.5933, 0.24]
        - [1.596, 0.2888]
        - [1.5987, 0.2859]
        - [1.6014, 0.2502]
        - [1.6041, 0.2344]
        - [1.6067, 0.1946]
        - [1.6108, 0.1769]
        - [1.6134, 0.168]
        - [1.6161, 0.1407]
        - [1.6188, 0.1276]
        - [1.6215, 0.1274]
        - [1.6242, 0.1256]
        - [1.6268, 0.0865]
        - [1.6295, 0.0851]
        - [1.6322, 0.093]
        - [1.6349, 0.0918]
        - [1.6376, 0.1038]
        - [1.6402, 0.0917]
        - [1.6429, 0.0519]
        - [1.6456, 0.0642]
        - [1.6483, 0.0644]
        - [1.651, 0.0498]
        - [1.6536, 0.0675]
    - label: "Component B (4/4 contam, H-alpha core masked)"
      color: "#dc2626"
      style: "line"
      points:
        - [1.5451, 0.0341]
        - [1.5478, 0.0283]
        - [1.5505, 0.0241]
        - [1.5531, 0.0424]
        - [1.5558, 0.0304]
        - [1.5585, 0.024]
        - [1.5612, 0.0113]
        - [1.5639, 0.0251]
        - [1.5665, 0.0233]
        - [1.5692, 0.0276]
        - [1.5719, 0.0306]
        - [1.5759, 0.0224]
        - [1.6175, 0.0223]
        - [1.6201, 0.0149]
        - [1.6228, 0.0233]
        - [1.6282, 0.0272]
        - [1.6309, 0.0309]
        - [1.6335, 0.0192]
        - [1.6362, 0.0302]
        - [1.6389, 0.0173]
        - [1.6416, 0.0379]
        - [1.6443, 0.0237]
        - [1.6469, 0.014]
        - [1.6496, 0.0262]
        - [1.6523, 0.0253]
        - [1.655, 0.017]
images:
  figure: "findings/followups/euclid-dr1-j1020-6928-radio-dual-qso/assets/vlass-sir-gate6-self-audit/j1020_vlass_sir_audit.webp"
  figure_caption: "Left: Euclid DR1 VIS (8 arcsec, N up, E left) overlaid with VLASS1.2 3 GHz contours (15%-90% peak), showing the 3.39x2.55 arcsec beam-dominated radio source centered 0.29 arcsec west of Comp A. Right: Raw Euclid DR1 SIR 1D spectra showing Comp A's 56.8 sigma H-alpha line and the masked 15,820-16,130 A contamination gap on Comp B."
evidence:
  - label: "VLASS1.2 beam test"
    value: "Target 3.385x2.553 arcsec (PA 31.2 deg) vs 3 local SCode=S calibrators 3.260x2.277 arcsec (PA 37.2 deg)"
  - label: "Raw Euclid SIR (B)"
    value: "4/4 dithers partner-contaminated; 23/23 bins in 15,820-16,130 A H-alpha core masked (no Lock 2)"
  - label: "Empirical PSF check"
    value: "No intervening red deflector detected (NIR-H midpoint +0.09% of A, +4.4 sigma < control +12.2 sigma)"
  - label: "Gate-6 trials factor"
    value: "N_parent = 12,550 blue SIR QSOs -> p_global = 0.9996 (color-matched), Gaia offset-null 0/36 CLEAR"
---

## Findings

This proactive self-audit tests whether archival `VLASS` 3 GHz imaging, raw `Euclid DR1 SIR` per-dither spectra, or empirical same-tile star PSF subtraction supplies an independent second physical lock (**Lock 2**) confirming physical association for `EUCL J102033.57+692828.8` (`sep = 1.036"`, `PA = 263.5 deg`), and evaluates the exact trials-corrected look-elsewhere probability across the parent survey.

- **VLASS 3 GHz morphology is beam-dominated (not an independent resolved Lock 2):** Fitting a 2D elliptical Gaussian directly to the raw `VLASS1.2` QuickLook cutout (`peak = 49.54 mJy/beam`, `RMS = 0.338 mJy/beam`, `SNR = 147`) yields observed `FWHM = 3.385" x 2.553"` at `PA = 31.2 deg` E of N—almost identical to the local synthesized beam measured identically on three compact `SCode = 'S'` `VLASS1QLCIR` calibrators within `1.5 deg` (`J100453.22+693611.2`, `J101103.45+692523.8`, `J103129.28+695655.0`: median `3.260" x 2.277"` at `PA = 37.2 deg`). Quadrature deconvolution leaves modest broadening (`0.91" x 1.15"`), and the radio centroid sits `0.303"` (`dRA = -0.294"`, `dDec = +0.072"`) west of Euclid Component A toward Component B (`0.759"` from B). While consistent with a faint `B/A ~ 0.15` radio counter-image or compact steep-spectrum jet, `VLASS1.2` (`3.3"` beam, `~3x` the pair separation; `VLASS2.2`/`3.2` cutouts unavailable at this declination on Legacy viewer) cannot resolve Component B cleanly or exclude typical `~0.3"` VLASS QuickLook astrometric systematics.
- **Raw Euclid DR1 SIR spectra (`RGS000` / `RGS180`) yield no independent Component B redshift:** Direct inspection of raw S3 FITS `EUC_SIR_W-COMBSPEC_102161051_20250823T191227.003289Z.fits` confirms Component A (`HDU 2922`, `0/4` contaminated dithers) has a `56.8 sigma` broad `H-alpha` line (`15,980.77 +/- 2.21 A`, `FWHM = 3,633 km/s`, `30.71 +/- 0.54 x 10^-16 erg/s/cm2`) and `18.0 sigma` `[O III] 5008` (`12,192.57 +/- 0.90 A`). On Component B (`HDU 2912`), **`4/4` individual dithers** carry Component A in `_CONTAMINANTS`, and `23/23` spectral bins across the `15,820-16,130 A` `H-alpha` core are masked (`MASK != 0`) in the combined 1D spectrum (`RGS000`/`RGS180` unmasked wings give unconstrained flip `+1.4 +/- 635 A`). Thus Euclid SIR provides no independent spectroscopic confirmation of Component B.
- **Empirical star-PSF subtraction detects no intervening red deflector galaxy:** Subtracting two shifted copies of an isolated bright star (`OBJECT_ID 1549599139696486221`) from the exact same `tile 102161051` mosaics confirms the clean two-component separation (`1.035"` in `VIS`, `1.017"` in `NIR-H`) and flux ratios (`B/A = 0.1180` in `VIS`, `0.1576` in `NIR-H`), but leaves no significant red deflector galaxy in the midpoint gap (`NIR-H` `r = 0.30"` midpoint residual `+0.09%` of Component A, `+4.4 sigma`, smaller than the perpendicular sky control aperture `+12.2 sigma`).
- **Exact parent look-elsewhere probability (`p_global = 0.9996`):** Querying ESA Euclid DR1 with the exact primary-quasar selection cuts of our parent Wave-3A blue-QSO sweep yields **`N_parent = 12,550`** screened blue SIR quasars. While the empirical 36-point `Gaia DR3` shifted-sky null (`90"` annulus, `r = 1.036"`) is `0/36` (`CLEAR`, local Gaia density `4,656/deg^2`), scaling the parent finding's single-QSO color-matched chance-alignment probability (`p_single = 6.24e-04` at `2,400/deg^2`) across all `12,550` trials gives **`p_global = 0.9996`** (`1.0000` all-color).

## Checks, Controls & Caveats

- **Conclusion on physical confidence:** The `1.036"` resolved two-component optical/near-IR morphology around the confirmed `z = 1.4350` steep-spectrum radio quasar remains robust (`Lock 1` confirmed across empirical PSF + 4-band raw imaging). However, because neither `VLASS1.2` QuickLook, raw Euclid SIR spectra, nor empirical star-PSF subtraction currently establishes a second independent physical lock (`Lock 2`) and `p_global = 0.9996` over `12,550` parent quasars, the physical association (gravitationally lensed radio quasar vs `8.99 kpc` dual AGN vs faint chance foreground star/background galaxy) remains **an unconfirmed candidate** requiring spatially resolved slit/IFU spectroscopy or sub-arcsecond `VLA A-array`/`VLBA` radio interferometry.

## Data & Reproduction

```bash
python3 findings/followups/euclid-dr1-j1020-6928-radio-dual-qso/code/vlass-sir-gate6-self-audit/reproduce.py
```

Reads `audit_metrics.json` and `sir_halpha_region.csv` with zero external dependencies and writes `reproduce_output.json`.
