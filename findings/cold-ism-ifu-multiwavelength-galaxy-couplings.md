---
id: cold-ism-ifu-multiwavelength-galaxy-couplings
name: "IFU & Cold-ISM Multi-Wavelength Couplings"
batch_count: null
short_description: "IFU and Herschel FIR resolve Mid-IR–radio coupling and map cold-ISM & X-ray links"
claim: "Across 1,338 pre-registered cross-wavelength information tests (307 full-CV stratified permutation nulls and an 8-vector independent adversarial audit) spanning MaNGA DR17 IFU (N=10,065), HI-MaNGA DR3 (N=5,480 detections + upper limits), LOFAR LoTSS DR2 (144 MHz), Herschel H-ATLAS DR2 NGP (N=5,921), GAMA DR4 21-band FUV–500 μm (N=163,966), and eROSITA-DE DR2 eRASS:3 (N=1,246), we resolve the apparent Mid-IR↔144 MHz coupling into an 82–98% 3″-fiber outer-disk aperture illusion (84% PID redundancy) plus a surviving star-forming disk core that is 89–93% mediated by Herschel 160–250 μm bolometric dust and strengthens edge-on (falsifying Porter et al. 2026), while mapping orthogonal HI 21-cm, high-SNR cold-dust temperature, and 3-channel eRASS:3 AGN couplings missed by MAGPHYS."
claim_type: new discovery
kind: multiwavelength-galaxy-information-audit
uat:
  - Spectral energy distribution
  - Interstellar dust
  - Extragalactic radio sources
  - X-ray active galactic nuclei
moving: false
hunt: multiwavelength-galaxy-connections

discoverer: "Jerry Jiaheng Chen (@CubeJerry)"
discovered_date: "2026-12-17"

viewer: data-plot

images:
  cutout: "findings/assets/cold-ism-ifu-multiwavelength-galaxy-couplings/summary_plate.webp"
  cutout_label: "Audited 4-panel synthesis · MaNGA IFU, H-ATLAS, GAMA, eRASS:3"
  crosshair: false
  figure: null
  figure_caption: null

coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null

identifiers:
  - "SDSS-IV MaNGA DR17 Pipe3D/DAPall (N=10,065)"
  - "HI-MaNGA DR3 (N=5,480 clean det+UL)"
  - "Herschel H-ATLAS DR2 NGP x LoTSS DR2 (N=5,921)"
  - "GAMA DR4 21-band LAMBDAR FUV-500um (N=34,703 FIR)"
  - "eROSITA-DE DR2 eRASS:3 x GAMA (N=1,246 LS10)"

summary_rows:
  - label: ifu aperture
    value: "−82% to −98% collapse (All LoTSS → NULL)"
    dim: "AllWISE z=−0.4, rev. −97.6% · matched dZ=13 swap −48% · SF core 0.102–0.113 (z≥5.8)"
  - label: fir mediation
    value: "89–93% of Mid-IR→144 MHz mediated"
    dim: "Herschel 160–250 μm peak (0.39–0.42) · BROJA U_MidIR=0.000 b · N=5,921 cens. z=0.6"
  - label: inclination
    value: "Edge-on surge 2–25× (falsifies Porter+26)"
    dim: "1:1 (z,M*,R50) matched · H-ATLAS face-on FIR_cold = 0.176 b (15× Mid-IR)"
  - label: hi & t_dust
    value: "IFU→HI +0.109 (z=20.7) · Mid-IR→F100/250 +0.299"
    dim: "21 Radio↔HI & 15 Dust+Z→HI PID tests NULL · SNR≥5 flips PACS Berkson collider"
  - label: erass:3 & sed
    value: "OptSpec/Mid-IR/UV 0.14–0.17 · FIR NULL"
    dim: "N=1,246+25.8k ctrl · (Mid-IR,UV) S=0.048 b · MAGPHYS leaks X-ray across 5 families"
  - label: audit & nulls
    value: "1,338 tests · 307 CV perms · 8 attacks"
    dim: "Shifted-sky FMR 0.00–0.78% · 1 Berkson claim killed & 1 bundle claim downgraded"

viewer_data:
  export_pill: "MaNGA IFU + Herschel H-ATLAS + GAMA + eRASS:3: 82–98% 3″-fiber collapse, 89–93% 160–250 μm FIR mediation, Porter+26 falsification & 5-family MAGPHYS X-ray audit"
  plot:
    mode: scatter
    x_label: "Dust Wavelength λ (μm, log scale)"
    y_label: "Residual Variance Explained R²_resid → 144 MHz Radio"
    x_log: true
    x_min: 2.5
    x_max: 650.0
    y_min: -0.05
    y_max: 0.52
    y_ref: 0.0
    highlight_x:
      - 140.0
      - 280.0
    highlight_label: "160–250 μm BOLOMETRIC DUST PEAK"
    annotations:
      - x: 160.0
        y: 0.485
        text: "Bolometric dust peak (P160 0.421, S250 0.392)"
        align: center
        color: "#0f766e"
      - x: 11.6
        y: 0.042
        text: "Mid-IR collapses post-IFU (0.013) & post-FIR (0.015)"
        align: left
        color: "#b91c1c"
    series:
      - label: "H-ATLAS Full B1 | Z3_opt (SNR ≥ 3.5 matched, N=983)"
        color: "#0f766e"
        style: line+points
        points:
          - [11.6, 0.3083, 0.0614]
          - [22.1, 0.0912, 0.0634]
          - [100.0, 0.3638, 0.0615]
          - [160.0, 0.4208, 0.0583]
          - [250.0, 0.3920, 0.0632]
          - [350.0, 0.3193, 0.0639]
      - label: "H-ATLAS Pure SFG | Z3_opt (Common all-band, N=1,358)"
        color: "#0369a1"
        style: line+points
        points:
          - [3.4, 0.1031, 0.0488]
          - [4.6, 0.0967, 0.0590]
          - [11.6, 0.1869, 0.0563]
          - [22.1, 0.0767, 0.0295]
          - [100.0, 0.2061, 0.0511]
          - [160.0, 0.1982, 0.0479]
          - [250.0, 0.3344, 0.0427]
          - [350.0, 0.2050, 0.0479]
          - [500.0, 0.0861, 0.0421]
      - label: "MaNGA Pure SFG | Z5_IFU surviving core (N=718)"
        color: "#d97706"
        style: points
        points:
          - [11.6, 0.0761, 0.0501]
      - label: "H-ATLAS Full B1 Mid-IR | Z3+FIR (N=2,954, NULL z=+0.5)"
        color: "#b91c1c"
        style: points
        points:
          - [11.6, 0.0152, 0.0150]
      - label: "MaNGA All LoTSS Mid-IR | Z5_IFU (N=1,963, NULL z=−0.4)"
        color: "#1e293b"
        style: points
        points:
          - [11.6, 0.0130, 0.0442]

reproduce:
  command: "python3 findings/code/cold-ism-ifu-multiwavelength-galaxy-couplings/verify_results.py"
  files:
    - path: "findings/code/cold-ism-ifu-multiwavelength-galaxy-couplings/verify_results.py"
      label: "Zero-network pure-stdlib verification script checking all headlines, mediation bounds, and audit controls"
    - path: "findings/code/cold-ism-ifu-multiwavelength-galaxy-couplings/audited_results.json"
      label: "Single-source-of-truth post-audit numerical results across Experiments A & B and Attacks 1–8"
    - path: "findings/code/cold-ism-ifu-multiwavelength-galaxy-couplings/summary_table.csv"
      label: "Compact 25-row machine-readable catalog of flagship discoveries, null controls, and stress tests"
    - path: "findings/code/cold-ism-ifu-multiwavelength-galaxy-couplings/info_engine.py"
      label: "NaN-safe 5-fold CV predictability, multivariate CondGCMI, exact BROJA PID, and censoring engine (with --self-test)"
    - path: "findings/code/cold-ism-ifu-multiwavelength-galaxy-couplings/README.md"
      label: "Public archive query manifest and end-to-end reproduction instructions"
  repo: null
  data_inputs: "SDSS-IV MaNGA DR17 (Pipe3D v3.1.1, DRPall v3.1.1, DAPall v3.1.1-3.1.0, HI-MaNGA DR3, GEMA 2.0.2, DL Morph 1.1.1), SDSS DR8 MPA-JHU, AllWISE & LS DR9 forced unWISE (NOIRLab Data Lab), LOFAR LoTSS DR2 (Classifications_ABD_v1.2 & ASTRON TAP footprint), Herschel H-ATLAS DR2 NGP (v1.4), GAMA DR4 (LambdarCatv01, SpecObjv27, GaussFitSimplev05, SersicCatSDSSv09, MagPhysv06, ProSpectv03, G3C v10, StellarMassesLambdarv24), and MPE eROSITA-DE DR2 eRASS:3 Main Release (Dec 2026)."

credit:
  observed_by: "SDSS-IV MaNGA, Green Bank Telescope / Arecibo (HI-MaNGA & ALFALFA), LOFAR (LoTSS DR2), Herschel Space Observatory (H-ATLAS), Anglo-Australian Telescope (GAMA), WISE, GALEX, and SRG/eROSITA-DE (eRASS:3)"
  measured_by: "MaNGA Pipe3D/DAP, HI-MaNGA DR3, LoTSS DR2, H-ATLAS DR2, GAMA DR4 LAMBDAR/MAGPHYS/ProSpect/G3C, and eROSITA-DE DR2 catalog teams"
  found_by: "Jerry Jiaheng Chen (@CubeJerry)"

data:
  survey: "MaNGA DR17, HI-MaNGA DR3, LoTSS DR2, H-ATLAS DR2 NGP, GAMA DR4, eROSITA-DE DR2 (eRASS:3)"
  release: "Public archival releases (DR17 / DR3 / DR2 / DR4 / eRASS:3 Dec 2026)"
  usage_rules: "All input catalogs are public archival releases; derived audited tables and verification scripts are included under findings/code/."

known_check:
  date: "2026-12-17"
  sources:
    - "Skydex hunts.txt & llms.txt (1,320 findings; PR #2020 six-band-galaxy-residual-information-matrix; 0 open PRs)"
    - "Jespersen et al. 2025/2026 (arXiv:2503.03816v2, ApJ)"
    - "Porter, Moskalenko & Johannesson 2026 (arXiv:2604.21224v2)"
    - "FASHI x LoTSS HI recovery (arXiv:2611.04351), HI-MaNGA DR3 (arXiv:2502.09505), Parente et al. 2026 (arXiv:2603.04505)"
  result: "Directly extends and audits PR #2020 without duplicating it: adds four unprobed regimes (spatially resolved MaNGA IFU, HI 21-cm with 3,293 upper limits, Herschel 100–500 μm cold dust, and Dec 2026 eROSITA eRASS:3), resolves the 3″-fiber aperture confound, falsifies Porter et al. 2026, applies exact BROJA PID & censoring-aware log-likelihood gain, and audits MAGPHYS/ProSpect to 500 μm and X-rays."

reported_to: "not yet"
---

## Plain-language summary
Cross-matching four multi-wavelength galaxy ecosystems—resolved optical maps, 21-cm atomic gas, Herschel far-infrared dust, and December 2026 eROSITA X-rays—pinpoints where hidden cross-band information truly lives. Most of the reported Mid-IR–radio link is outer-disk star formation missed by 3″ single-fiber spectra, while the real star-forming core flows through 160–250 μm thermal dust and strengthens edge-on, overturning a recent geometric-projection model.

## Introduction
Jespersen et al. (arXiv:2503.03816) showed optical spectra predict WISE Mid-IR far better than SED codes. The sole prior hunt entry (`six-band-galaxy-residual-information-matrix`, PR #2020) found post-fiber Mid-IR↔144 MHz and Mid-IR→hard X-ray links in SDSS, leaving untested 3″-fiber aperture loss, inclination projection geometry (Porter et al. 2026, arXiv:2604.21224), cold-dust mediation across the 170,000× Mid-IR–radio gap, HI 21-cm gas, Herschel 100–500 μm dust, and energy-balance SED completeness.

## Methods
We pre-registered 1,338 tests using leak-free 5-fold CV (`HistGradientBoosting`, `Ridge+Spline`, `ExtraTrees`), NaN-safe multivariate `CondGCMI`, exact BROJA PID, censoring-aware `ΔLL`, 307 full-CV `(z, M*)`-stratified permutation nulls, and `+10′` shifted-sky controls (false-match rates 0.00–0.78%). Experiment A joins 10,065 MaNGA DR17 galaxies (`Pipe3D`+`DAPall`+`DRPall`) with HI-MaNGA DR3 (5,480 clean: 2,187 detections, 3,293 upper limits), LoTSS DR2 (2,156 matches; 5,762 footprint), MPA-JHU, AllWISE, and forced LS DR9 `unWISE` along `Z2_opt → Z3_fiber → Z4_IFU → Z5_IFU`. Experiment B pairs H-ATLAS DR2 NGP × LoTSS DR2 (2,954 matches; 5,921 censoring frame) and matched-aperture GAMA DR4 FUV–500 μm (34,703 `S250`, 9,847 `P160+S250`, `MAGPHYS`, `ProSpect`, `G3C`) × eROSITA-DE DR2 eRASS:3 (1,246 LS10 matches + 25,799 controls), excluding Mid-IR/FIR SFRs from `Z2_opt`. An 8-vector adversarial referee audited every claim on the raw catalogs.

## Results
Four pre-registered discoveries survived all 8 adversarial attacks alongside sharp nulls:

| Test | Sample | R²_resid (HGB) | GCMI / Bits | CV z | Audited Finding |
|---|---|---:|---:|---:|---|
| H1a | MaNGA All LoTSS (1,963) | +0.073→+0.013 | 0.138→0.039 b | −0.4 | 82% post-IFU null (rev. −97.6%) |
| H1i | MaNGA Pure SFG int. (718) | +0.102 (+0.104 uW) | 0.083 b | +7.7 | SF core survives (2.5 Re: +0.148) |
| H5A | H-ATLAS OptBPT SFG (1,398) | 0.156→0.011 | 0.122→0.008 b | +0.5 | 93% FIR-mediated (Full B1 z=+0.5) |
| H5B | H-ATLAS SNR≥3.5 (983) | P160 0.421 / S250 0.392 | 0.405 / 0.423 b | +20.1 | 160–250 μm beats W3 (0.308) |
| A4 | Matched Edge vs Face SFG | +7.7%→+32.5% | 0.012→0.305 b | — | Falsifies Porter+26; face FIR 0.176 b |
| H3a | HI-MaNGA DR3 (2,184/5,476) | +0.109 (ΔLL +0.058) | AUC 0.903→0.922 | +20.7 | IFU unlocks HI; 21 Radio↔HI NULL |
| H6 | GAMA ≥5σ F100/F250 (569) | +0.299 (S250 +0.323) | 0.301 b (z=80) | +95.1 | VSG heating; UV/OptSpec/PID NULL |
| H7/8 | GAMA × eRASS:3 (1,246) | Opt 0.165/MIR 0.152/UV 0.142 | S=0.048 b | +11.7 | <42 SB NULL; 5-fam MAGPHYS leak |

Upgrading MaNGA from 3″ fibers to global IFU collapses galaxy-wide `Mid-IR → 144 MHz` 82–88% to null (`AllWISE` `+0.013, z = −0.4`; reverse −97.6%; forced `unWISE` −75–80% in Ridge/ET/CondGCMI), with PID confirming 84.0% outer-disk redundancy (`Δ_syn = −0.305 b, z = −18.3`). Swapping 6 central lines for the same 6 IFU lines at identical `d_Z = 13` cuts `BPT=1 unWISE` 48% (`+0.362 → +0.189`), while +43 noise columns leave it flat (`+0.370`). AGN, composites, and quiescent hosts vanish post-IFU; star-forming disks retain a core (`+0.102–0.104, z ≥ 6.4`; `2.5 R_e` `+0.148`).

In H-ATLAS × LoTSS, 160–250 μm dust beats Mid-IR 3.4–3.6× in `CondGCMI` at equalized SNR and mediates 89–93% of `Mid-IR → 144 MHz` (`BROJA U_MidIR = 0.000 b`; `Full B1` `I = 0.011 b, z = +0.5`; 5,921-galaxy censoring `Mid-IR | FIR = −0.0010 b, z = +0.6` vs. `FIR | Mid-IR = +0.0118 b, z = +10.6`), persisting with `W4 SNR ≥ 3` (85–87%) and compact `R_90 < 9″` hosts. On 1:1 `(z, M*, R_50)`-matched disks (`KS p ≥ 0.27`), edge-on opacity boosts couplings 2–25× while transparent face-on disks retain `FIR_cold = 0.176 b` (15× Mid-IR), falsifying Porter et al. (2026).

Global IFU unlocks HI 21-cm (`+0.109, z = +20.7`; censoring `ΔLL = +0.058 b`), whereas 21 `144 MHz ↔ HI` tests, 15 Dust+Z→HI PID tests, and 8700 Å `CaII_trip` EW are nulls. In GAMA, Mid-IR drives `S250` (`+0.323`) and ≥5σ `F100/F250` (`+0.299`; `W3−W4 r = +0.464`, `L_W3/L_r r = +0.180`); 23-parameter `MAGPHYS` closes thermal FIR (`−0.004`) yet misses luminous `eRASS:3` AGN (`logL_X ≥ 42`, `N = 1,120`) across all five model families (`+0.053` to `+0.141`, `z = +7.5`), where `OptSpec`, `Mid-IR`, and `UV` (`(Mid-IR, UV)` complementarity `BROJA S = 0.048 b`) exclude null starbursts (`<42`) and null cold FIR (`−0.003`).

![Adversarial audit controls: matched-dZ swap and 1.5 vs 2.5 Re bundle contrast, PACS Berkson collider sign flip on cold dust temperature, and eRASS:3 AGN purity with 5-family MAGPHYS confirmation](findings/assets/cold-ism-ifu-multiwavelength-galaxy-couplings/audit_controls.webp)

## Discussion
Our audit killed one spurious claim—negative `L_W3/L_r` vs. `F160/F250` (`r = −0.227`) proved a `P160 SNR ≥ 3` Berkson collider flipping to `+0.221 (p = 7.8×10⁻⁸)` at `SNR ≥ 5` and on forced photometry—and downgraded `UV → logM_HI | Z4_IFU` (`+0.072` at `1.5 R_e` vs. `+0.020` at `2.5 R_e`) as IFU truncation. Observational mediation cannot separate `Mid-IR → FIR → Radio` from a shared obscured starburst/B-field reservoir coupling far tighter to 160–250 μm dust and synchrotron than to PAHs; sub-arcsecond radio plus JWST/ALMA dust mapping of edge-on vs. face-on disks will disentangle optical-depth shielding from local calorimetry.
