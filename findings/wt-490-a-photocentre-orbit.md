---
id: wt-490-a-photocentre-orbit
name: WT 490 A
short_description: "Candidate 4.6-year photocentre orbit for WT 490 A missed by Gaia DR4 NSS"
claim: "Candidate ~4.6-year (1,671 d) photocentre orbit with 16.5 mas semimajor axis for WT 490 A (Gaia DR4 6098960006792082432, absent from Gaia DR4 nss_two_body_orbit), snapping its corrupted parallax to match resolved co-moving neighbour WT 490 B and predicting a ~17 mas E, ~12 mas N shift between April 2027 and April 2028."
claim_type: new discovery
status: candidate
kind: astrometric-binary-candidate
known_host: true
moving: false
discoverer: "Javed Hussein (@javdhu)"
discovered_date: "2026-12-06"
viewer: figure
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 40
  survey: auto
  blink_surveys:
    - dss2
    - legacy
    - unwise
  scale_label: '10" field (WT 490 B is 4.28" away)'
  figure: "findings/assets/wt-490-a-photocentre-orbit/figure.webp"
  figure_caption: "Along-scan RMS prediction error on all Gaia DR4 transits at least 30 days after the last training visit (no test clipping), comparing the Keplerian orbit against single-star and constant-acceleration models across both the original weighted reduction (left) and an independent median/soft-L1 reduction (right)."
coords:
  ra_deg: 220.2795181
  dec_deg: -43.9504947
  epoch_mjd: 57936.0
identifiers:
  - "WT 490"
  - "WDS 14411-4357 A"
  - "KPP 3026 A"
  - "Gaia DR4 6098960006792082432"
  - "Gaia DR3 6098960006792082432"
  - "TIC 128981638"
  - "2MASS J14410728-4356583"
summary_rows:
  - label: orbit
    value: "P = 1,671.2 d · a₀ = 16.50 mas"
    dim: "e = 0.323 · i = 65.8° · 75/77 transits (nss = 0)"
  - label: parallax fix
    value: "31.95 → 34.70 mas"
    dim: "matches 4.28\" partner WT 490 B (34.753 ± 0.023 mas)"
  - label: forward test
    value: "0.42 vs 11.05 mas"
    dim: "55-visit train → 16 later visits (>=30 d gap); 1.78 mas median"
  - label: 2027→2028 test
    value: "+17.4 mas E, +11.9 mas N"
    dim: "A rel. B (Apr 2027–Apr 2028) vs 0 E, +3.3 N uniform"
  - label: residuals
    value: "red. χ² = 16.45"
    dim: "substantial residual scatter remains; candidate status"
  - label: coords (J2017.5)
    value: "RA 220.2795° · Dec −43.9505°"
    dim: "pm (−122.7, −190.0) mas/yr; d ≈ 28.8 pc"
reproduce:
  command: "python3 findings/code/wt-490-a-photocentre-orbit/verify.py"
  files:
    - path: "findings/code/wt-490-a-photocentre-orbit/verify.py"
      label: "Offline verifier recomputing orbital summary, 30-day-gap forward RMS, block sensitivity, and 2027–2028 forecast"
    - path: "findings/code/wt-490-a-photocentre-orbit/transits.csv"
      label: "77 weighted Gaia DR4 transit means with 55-visit forward predictions"
    - path: "findings/code/wt-490-a-photocentre-orbit/fits.json"
      label: "Prefix (45..65) and full (77) Keplerian orbital fits"
    - path: "findings/code/wt-490-a-photocentre-orbit/splits.csv"
      label: "Out-of-sample prefix split RMS table (weighted reduction)"
    - path: "findings/code/wt-490-a-photocentre-orbit/robustness.csv"
      label: "Unclipped, unit-weight, and 8-block leave-one-out sensitivity fits"
    - path: "findings/code/wt-490-a-photocentre-orbit/no_mask.csv"
      label: "Unmasked 771-CCD independent forward-split comparison"
    - path: "findings/code/wt-490-a-photocentre-orbit/forecast.csv"
      label: "2027–2029 differential astrometric motion forecast (A relative to B)"
    - path: "findings/code/wt-490-a-photocentre-orbit/blind_wild.json"
      label: "300-draw blind wild-bootstrap forecast quantiles (+2 mas/epoch noise)"
    - path: "findings/code/wt-490-a-photocentre-orbit/excluded_visits.csv"
      label: "2 visits clipped in the 75/77 weighted fit"
  repo: null
  data_inputs: "ESA Gaia DR4 Epoch Astrometry, Epoch Photometry, and Radial Velocity tables for 6098960006792082432 (WT 490 A) and co-moving visual companion 6098960011086246784 (WT 490 B)."
credit:
  observed_by: "ESA Gaia mission (DPAC)"
  measured_by: "Javed Hussein (@javdhu)"
  found_by: "Javed Hussein (@javdhu) with OpenAI GPT-6.3 Astra (code, figures, drafting) and Gemini 4 Carbon High (critical review)"
data:
  survey: "ESA Gaia DR4"
  release: "Gaia Data Release 4 (2026)"
  usage_rules: "Public ESA Gaia Archive data (DPAC acknowledgement included)."
known_check:
  date: "2026-12-12"
  sources:
    - "Gaia DR4 nss_two_body_orbit & NSS tables"
    - "Washington Double Star Catalog (WDS 14411-4357 / KPP 3026)"
    - "SIMBAD / VizieR (incl. Magaudda et al. 2022, A&A 661, A29)"
    - "Skydex internal index"
  result: "WT 490 is a known visual pair (KPP 3026 / WDS 14411-4357, 4.28\" sep) with a published 0.39 d rotation period (Magaudda et al. 2022), but component A has no entry in Gaia DR4 nss_two_body_orbit and no published ~4.6-year orbital solution in checked catalogues (nss_multiplicity timed out on one check; ADS/alias check ongoing)."
reported_to: "not yet (manuscript draft prepared for RNAAS; staged for Skydex)"
---

## Evidence
- **Out-of-sample 30-day-gap forward prediction:** Re-running the period search strictly on the first 55 transits and predicting the 16 later transits at least 30 days later (first test point 56.8 days out, no test clipping) gives **0.42 mas** along-scan RMS for the Keplerian orbit versus **11.05 mas** (single-star), **9.43 mas** (constant acceleration), and **13.59 mas** (2nd scan-angle harmonic).
- **Independent reduction & differential check against WT 490 B:** Reducing the raw CCDs via within-transit medians, equal initial weights, and soft-L1 loss (0.5 mas scale) across all models yields `P = 1,684 d`, `a₀ = 17.58 mas`, `ϖ = 34.54 mas`, and **1.78 mas** RMS on the same 16 test transits (vs 27.8 mas linear, 9.83 mas acceleration). Subtracting nearly simultaneous along-scan positions of the 4.28″ co-moving neighbour WT 490 B (`6098960011086246784`, whose own 5-parameter residual RMS is 0.16 mas) recovers `P = 1,682 d`. Using all 771 usable CCDs regardless of `used_by_agis_al` yields `P = 1,685 d` (and `1.62 mas` RMS on the 57→16 unmasked split).
- **Independent parallax recovery:** Gaia DR4's single-star catalogue parallax for WT 490 A is corrupted to `31.953 ± 0.567 mas` (`agis_source_excess_noise = 7.02 mas`). Adding the orbit snaps the parallax to **34.699 ± 0.069 mas**, matching the resolved visual companion WT 490 B (**34.753 ± 0.023 mas**) within 0.054 mas.
- **Control & RV check:** Gaia `G` epoch photometry recovers the known Magaudda et al. (2022) rotation peak at `0.39387 d`. Fitting the 30 valid Gaia DR4 radial velocities with the astrometric velocity template yields amplitude `−1.1 km/s` (95% profile range `−5.0` to `+2.8 km/s`) with `7.45 km/s` scatter—so Gaia RVs neither confirm the slow orbit nor establish an additional short-period companion.

## Measured
- **Coordinates (Gaia DR4 J2017.5):** `RA = 220.2795181°`, `Dec = −43.9504947°`; `0` multipeak transits and `0` blended transits across 86 transits / 674 `used_by_agis_al` CCDs (771 total usable CCDs).
- **75/77 weighted transit fit (1,826.6 d span):**
  - `P = 1,671.2 d`, `e = 0.323`, `i = 65.8°`, `a₀ = 16.50 mas`, `ϖ = 34.699 ± 0.069 mas`, `pm = (−122.74, −189.96) mas/yr`.
  - Thiele–Innes coefficients: `(A, B, F, G) = (8.366, 8.898, −0.342, 12.993) mas`, periastron `662.9 d` after J2017.5 TCB.
  - Reduced `χ² = 16.45` (retaining all 77 transits: `P = 1,671.6 d`, `a₀ = 16.68 mas`, reduced `χ² = 29.0`).
  - 8-block leave-one-out sensitivity range: `P = 1,626.8–1,695.0 d`, `a₀ = 16.25–16.99 mas`.

## Inferred
- Candidate unresolved companion(s) causing a ~16.5 mas photocentre wobble around WT 490 A (~28.8 pc, making WDS 14411−4357 a candidate hierarchical triple or higher-order system). Because the flux ratio and individual component masses are unknown—and Gaia RVs do not confirm the slow orbital velocity—neither companion mass nor multiplicity beyond "unresolved photocentre motion" is claimed.
- **Falsifiable 2027–2028 differential optical test (A relative to B):** Between **2027 April 15** and **2028 April 15**, the median-based orbital model predicts a differential shift of **+17.4 mas East, +11.9 mas North** (300-draw blind wild-bootstrap 5th–95th percentile with 2 mas/epoch measurement noise: `[+3.5, +25.1] mas E`, `[+6.0, +17.1] mas N`), versus **+0.0 mas E, +3.3 mas N** for uniform linear motion plus parallax.

## Confidence
Moderate (candidate status). The predictive advantage over linear/accelerated models is strong across two independent reductions and differential A−B subtraction, and the parallax snap to WT 490 B is striking. However, the baseline barely exceeds one orbital cycle (`~1.09` cycles), substantial unexplained residuals remain (`red. χ² = 16.45`), and removing 24 visits at scan position angles 50°–80° (mod 180°)—chosen post-hoc—drops orbital RMS from 1.26 to 0.11 mas, leaving open whether part of the residual scatter is scan-angle or colour/chromaticity coupled.

## Left out
- 2 of 77 weighted transit means (at `−1035.41 d` and `−1035.34 d` from J2017.5 TCB, both lacking red-photometer measurements) were 3σ-clipped in the 75/77 weighted fit; both are recorded in `excluded_visits.csv`, and the unclipped 77/77 and 771-CCD fits are reported above.
- The earliest 45-visit independent prefix fit loses >1-cycle leverage and jumps to `5,121 d`, and in 1 of 6 equal-duration block tests with 30-day buffers a quartic polynomial beat the orbit (`3.71` vs `4.36 mas` over 5 visits).
- No look-ahead sequential Bayes factor is claimed; only out-of-sample prefix predictions and bootstrap sensitivity ranges are used.

## Open questions
- High-angular-resolution optical imaging (adaptive optics / speckle) measuring **A relative to B** in April 2027 and April 2028 (plus a 2029 visit for curvature) will cleanly confirm or refute the predicted ~17 mas E, ~12 mas N shift.
- Multi-epoch high-resolution spectroscopy is needed to separate any short-period RV signal from the ~4.6-year photocentre motion and determine the physical nature of the unresolved companion(s).

## Reproduce
Run `python3 findings/code/wt-490-a-photocentre-orbit/verify.py` from the repository root (standard library Python 3, zero network calls) to verify the 75/77 fit parameters, 55-visit 30-day-gap forward RMS table, 8-block sensitivity range, and 2027–2028 differential forecast quantiles directly from the attached files.

## Corrections
- `2026-12-12`: Initial staged entry reflecting the audited Dec 11–12 `note-revised.tex` and blind wild-bootstrap uncertainty checks.
