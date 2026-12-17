---
id: jwst-roman-4track-z14-frontier-audit
name: "Four-Track JWST & Roman F213 z > 14.44 Frontier Audit"
short_description: "De-confounded z > 14.44 galaxy null across 2026 JWST & Roman F213"
claim: "A pre-registered, four-track archival search beyond prior Skydex z > 14.44 sweeps — spanning 16,637 strictly new 2026 JWST NIRSpec PRISM spectra, 63 medium-band/HLSP JWST fields (496.1 arcmin² strictly new delensed sky closing the z = 14.44–16.0 partial-F200W blind spot), 18.78 arcmin² of 2026 ultra-deep MIRI plus 12 unsearched VENUS clusters (142.8 arcmin² stratified cluster plane), and the first NASA Roman deep F213 search (P1060+P1061, 0.7936 deg² = 2,857.0 arcmin² multi-BOXGAP verified at z = 15.2–17.5) — yields 0 novel vetted z > 14.44 galaxies, sets unified FlatΛCDM (H₀ = 70, Ωₘ = 0.3) crowding- and L2-calibrated 95% CL UVLF limits free of Simpson's paradox, and exposes five empirical impostor mechanisms including Roman BOXGAP9×SUB2 persistence (90.2% of L3 triggers), a BEACON DR2 SW chip-gap catalog bug, a 17.8σ moving Galactic brown dwarf (MACS0416-BD1), and a 9.5σ vanishing lensed IR transient (CANUCS macs0417_clu_1120252)."
claim_type: null-result
kind: high-redshift-galaxy-frontier
uat:
  - High-redshift galaxies
  - Lyman-break galaxies
  - Luminosity function
  - James Webb Space Telescope
moving: false
hunt: redshift-frontier-z14

discoverer: "CubeJerry (@CubeJerry)"
discovered_date: "2026-12-17"

viewer: data-plot

identifiers:
  - "CANUCS-3214552"
  - "SJ0615-3584"
  - "CANUCS macs0417_clu_1120252"
  - "MACS0416-BD1"
  - "EMBER jw07076-o005_s000033664"

summary_rows:
  - label: new sky (disjoint)
    value: "2,857.0 arcmin² Roman F213 · 496.1 JWST src · 142.8 VENUS clu"
    dim: "0% overlap with prior Skydex z > 14 nulls; +18.78 arcmin² 2026 MIRI & 805.1 arcmin² DJA MB re-mine"
  - label: 2026 PRISM scan
    value: "16,637 strictly new spectra (16,195 valid)"
    dim: "12,667 DJA v4.6 delta + 3,970 Sep–Dec 2026 MAST L3; 0 / 16,195 sign-inverted null triggers"
  - label: calibrated Φ₉₅
    value: "< 1.25×10⁻⁶ (z=15.2–17.5, M=−23) · < 3.71×10⁻⁶ (z=16–20, M=−21)"
    dim: "Mpc⁻³ mag⁻¹ (H₀=70, Ωₘ=0.3, N_new=0); z=14.44–16.0 M=−20.5 < 9.34×10⁻⁶ (2.14× MoM-z14)"
  - label: impostor kills
    value: "BOXGAP9×SUB2 (90.2%) · BEACON SW gaps (14/44) · BD1 (17.8σ PM)"
    dim: "Plus 9.49σ vanishing transient macs0417_clu_1120252 & zero-sum LW dipole macs1149_ncf_5211777"

viewer_data:
  plot:
    mode: scatter
    x_label: "M_UV (AB mag; H0 = 70, Om0 = 0.3)"
    y_label: "log10 Phi_95 (Mpc^-3 mag^-1)"
    x_min: -24.3
    x_max: -18.7
    y_min: -6.4
    y_max: -3.1
    x_log: false
    y_log: false
    annotations:
      - x: -20.5
        y: -5.36
        text: "MoM-z14 (z=14.44)"
        color: "#111827"
        align: "left"
      - x: -23.0
        y: -5.90
        text: "Roman F213 (z=15.2-17.5)"
        color: "#b91c1c"
        align: "left"
      - x: -21.5
        y: -5.56
        text: "JWST z=16-20"
        color: "#047857"
        align: "right"
    series:
      - label: "Roman F213 z=15.2-17.5 (0.79 deg², L2-vet)"
        style: "line+points"
        color: "#b91c1c"
        points:
          - [-24.0, -6.114]
          - [-23.5, -6.049]
          - [-23.0, -5.903]
          - [-22.5, -5.600]
          - [-22.25, -5.357]
          - [-22.0, -5.031]
          - [-21.75, -4.595]
          - [-21.5, -4.010]
      - label: "JWST MB+HLSP z=14.44-16.0 (63 fld, crowd)"
        style: "line+points"
        color: "#1d4ed8"
        points:
          - [-22.5, -5.465]
          - [-22.0, -5.387]
          - [-21.5, -5.304]
          - [-21.0, -5.190]
          - [-20.5, -5.030]
          - [-20.0, -4.835]
          - [-19.5, -4.596]
          - [-19.0, -4.254]
      - label: "JWST MB+HLSP z=16-20 (63 fld, crowd)"
        style: "line+points"
        dashed: true
        color: "#047857"
        points:
          - [-22.5, -5.724]
          - [-22.0, -5.653]
          - [-21.5, -5.564]
          - [-21.0, -5.430]
          - [-20.5, -5.242]
          - [-20.0, -5.014]
          - [-19.5, -4.746]
          - [-19.0, -4.386]
      - label: "2026 MIRI z=20-35 (18.8 arcmin², strat)"
        style: "line+points"
        dashed: true
        color: "#d97706"
        points:
          - [-24.0, -4.321]
          - [-23.5, -4.276]
          - [-23.0, -4.225]
          - [-22.5, -4.121]
          - [-22.0, -3.844]
          - [-21.5, -3.265]
      - label: "MoM-z14 z~14.5 anchor (Naidu+26)"
        style: "points"
        color: "#111827"
        points:
          - [-20.5, -5.36, 0.41]

reproduce:
  command: "python3 findings/code/jwst-roman-4track-z14-frontier-audit/reproduce_audit.py"
  files:
    - path: findings/code/jwst-roman-4track-z14-frontier-audit/reproduce_audit.py
      label: Cosmology, sky-ledger, and 95% CL UVLF verification + figure builder
    - path: findings/code/jwst-roman-4track-z14-frontier-audit/audited_truth_table.json
      label: Single-source-of-truth audited tables, sky ledger, funnels, and red-team corrections
    - path: findings/code/jwst-roman-4track-z14-frontier-audit/sed_vetter.py
      label: Multi-band SED engine (z=10-30, extended z=0.05-10 dusty/EELG/LRD, 250-2400 K L/T/Y dwarfs)
    - path: findings/code/jwst-roman-4track-z14-frontier-audit/uvlf_stratified_limits.csv
      label: Stratified FlatΛCDM(70, 0.3) V_eff, cumulative n₉₅, and 1-mag Φ₉₅ limits
    - path: findings/code/jwst-roman-4track-z14-frontier-audit/track_dispositions_summary.csv
      label: Audited benchmark controls, borderline refutations, and forensic impostor receipts
  repo: null
  data_inputs: "DJA NIRSpec v4.6 delta vs v4.4 & JADES DR4 v1.2; MAST public JWST S3 (GO-10005/9263/7076/8317/8204/5324 PRISM; GO-10202/6511/1283/7078/5578/4586/9263/5105 MIRI; GO-7814/8559/7404 MB; GO-6882 VENUS); BEACON DR2 & CANUCS DR1 HLSPs; DJA v7 catalogs; NASA Roman S3 P1060 & P1061 L2/L3/L4."

credit:
  observed_by: "JWST (DJA, JADES, BEACON GO-3990, CANUCS/Technicolor GTO-1208/GO-3362, VENUS GO-6882, MINERVA GO-7814, EGS GO-8559, MIRAGE GO-10202, MIDIS-2 GO-6511, NEXUS GO-5105/9263, EMBER GO-7076, GO-7404/7078/5578/4586/10005) & NASA Roman Space Telescope (P1060, P1061)"
  measured_by: "CubeJerry (@CubeJerry)"
  found_by: "CubeJerry (@CubeJerry)"

data:
  survey: "JWST NIRSpec/NIRCam/MIRI (2025–Dec 2026) & NASA Roman WFI (P1060, P1061)"
  release: "DJA NIRSpec v4.6, JADES DR4 v1.2, BEACON DR2, CANUCS DR1, DJA v7.2–v7.5, MAST public JWST S3 & Roman L2/L3/L4 (to 2026-12-17)"
  usage_rules: "All inputs are public STScI/MAST, DJA, and STScI HLSP archival releases."

known_check:
  date: "2026-12-17"
  sources:
    - "Skydex prior submissions jwst-38-fields-z14-frontier-null & jwst-dja-roman-p1084-z14-frontier-null"
    - "52-object 2024–2026 arXiv z > 14.44 literature catalog (incl. MoM-z14 arXiv:2505.11263, CANUCS-3214552 arXiv:2507.03124, SJ0615-3584 arXiv:2612.02562, JADES DR5, GLIMPSE, MIDIS, PANORAMIC)"
    - "SIMBAD, NED, Gaia DR3, Legacy Survey DR10, DES DR2, CatWISE2020, unWISE, Spitzer SEIP"
  result: "0% spatial overlap with prior Skydex z > 14 nulls on all strictly new sky categories; 0 novel vetted z > 14.44 galaxies; verified prior status of CANUCS-3214552, SJ0615-3584, and serendipitous refutations MACS0416-BD1 and CANUCS macs0417_clu_1120252."

reported_to: "not yet"
---

## Plain-language summary
We searched four unmined 2026 James Webb and NASA Roman archives — 16,637 new Webb spectra, medium-band and deep mid-infrared surveys, 12 unsearched lensing clusters, and Roman's first deep 2.13-micron fields — for galaxies beyond z = 14.44 (MoM-z14). No new galaxy survived all impostor tests, yielding bias-corrected abundance limits and exposing five instrumental and Milky Way traps, including a moving brown dwarf and a vanishing infrared transient.

## Introduction
The spectroscopic frontier remains `MoM-z14` (z_spec = 14.44 ± 0.02; [arXiv:2505.11263](https://arxiv.org/abs/2505.11263)). Prior Skydex nulls ([/jwst-38-fields-z14-frontier-null](/jwst-38-fields-z14-frontier-null), [/jwst-dja-roman-p1084-z14-frontier-null](/jwst-dja-roman-p1084-z14-frontier-null)) missed four frontiers: post-v4.4 2026 PRISM spectroscopy, the z = 14.44–16.0 partial-F200W/medium-band gap where F200W−F277W ≥ 1.5 cuts miss MoM-z14 and CANUCS-3214552, 2026 deep MIRI plus unsearched VENUS clusters, and Roman F213 (1.95–2.30 μm), breaking F184's z = 15.45 wall.

## Methods
We pre-registered a 7-gate protocol across four disjoint tracks: **Track 1** blind-scanned raw 1D/2D arrays of 16,637 new 2026 PRISM spectra (12,667 DJA v4.6 delta + 3,970 Sep–Dec MAST L3; 16,195 valid) and 5,190 JADES DR4 rows with a −1×flux null; **Track 2** screened 1,649,833 sources in 63 valid JWST fields (43 BEACON DR2, 10 CANUCS DR1, 10 DJA v7) using F150W-drop/partial-F200W cuts, an extended z = 0.05–10 dusty/EELG/LRD plus 250–2400 K L/T/Y dwarf SED fitter, and pixel vetting of all 112/112 novel survivors (1,298 cutouts; 174 from 2026 overlays); **Track 3** pixel-mined 7 deep 2026 MIRI×NIRCam fields (18.78 arcmin² dedup; LW+MIRI and MIRI-first z = 20–35) plus 12 unsearched VENUS clusters (142.84 arcmin² img-plane) with −1×SCI controls and Stage-2 dithers; and **Track 4** executed the first Family-L Roman F213 search in P1060 and P1061 (937,794 L4 sources, 2,857.0 arcmin² = 0.7936 deg² masked N_bg ≥ 2 area), vetting all 143/143 L3 survivors in raw L2 `*_cal.asdf` frames with 14,400 real-pixel PSF injections. An independent red-team audit removed every overlap, unified volumes on FlatΛCDM (H₀ = 70, Ωₘ = 0.3), enforced crowding and lensing stratification against Simpson's paradox, and locked all numbers in [reproduce_audit.py](https://github.com/macrogrants/skydex/blob/main/findings/code/jwst-roman-4track-z14-frontier-audit/reproduce_audit.py).

## Results
Zero novel vetted z > 14.44 galaxies survive (`N_new = 0`). Track 1 blindly recovered MoM-z14 (Δχ² = +66.4) and JADES-GS-z14-0/1 (+586/+134) while crushing six negative controls (CEERS-93316 −7,186, UDS_56824 −310, Bullet-BD1/2) with 0/16,195 −1×flux triggers; Track 2 recovered MoM-z14, JADES-GS-z14-0, and CANUCS-3214552 in batch screening while killing CEERS-93316 (Δχ² = −95.5 with 2026 GO-8559 medium bands), UDS_56824, and Capotauro; Track 3B recovered SJ0615-3584 via custom BCG high-pass subtraction (0.026", F277W = +5.97σ; standard pipeline yields 0 due to ICL); and Track 4 recovered 525 ultra-red F158−F213 ≥ 1.5 controls.

| Track | Scope | z Shell | Ref M_UV | V_eff (Mpc³) | Φ₉₅ (Mpc⁻³ mag⁻¹) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| T1 PRISM | 16,195 new (0 neg) | 14.6–22 | m≤28.0 | 80–91% (≥10ks) | 0 novel |
| T2 MB+HLSP | 496.1 new+805.1 DJA | 14.44–16 | −20.5/−21.0 | 313k/469k | <9.34e−6/<6.46e−6 |
| T2 MB+HLSP | 496.1 new+805.1 DJA | 16–20 | −21.0/−20.5 | 807k/507k | <3.71e−6/<5.73e−6 |
| T3A MIRI | 18.78 arcmin² strat | 20–35 | −23.0/−22.0 | 51.1k/20.2k | <5.96e−5/<1.43e−4 |
| T3B VENUS12 | 142.84 img (57–79 src) | 16–20 | −21.0 cons. | 86.0k | <3.49e−5 |
| T4 Roman | 2,857.0 arcmin² F213 | 15.2–17.5 | −23.0/−22.5 | 2.47M/1.12M | <1.25e−6/<2.51e−6 |

![Four-track de-confounded z > 14.44 UVLF bounds, 2026 PRISM completeness, stratified disjoint sky ledger, and empirical impostor-destruction mechanisms.](findings/assets/jwst-roman-4track-z14-frontier-audit/frontier_audit_4panel.webp)

Forensic vetting uncovered five impostor mechanisms (attached CSV): Roman `BOXGAP9×SUB2` 0.5–3 px sub-dithers let persistence pass `romancal 1.2.0` and odd/even splits, whereas primary BOXGAP grouping (>12 px or distinct SCA) kills 129/143 (90.2%) L3 triggers and local-sky/L2 checks kill all 14 remainder; BEACON DR2 `flag_use == 0` retains 14/44 LW sources off SW chip edges with bogus F200W errors; apparent z = 30.0 `MACS0416-BD1` (F444W = 39.4σ) is a Galactic T/Y dwarf moving 28.2 mas/yr (17.81σ over 2.995 yr); apparent z = 15.4 `CANUCS macs0417_clu_1120252` (3.47′ from SN Athena) vanished in 2026 GO-6882 (9.49σ fade); and `CANUCS macs1149_ncf_5211777` (z = 22.0) is a zero-sum LW dipole (−11.3σ crater 0.209" away), while EMBER `jw07076-o005_s000033664` is a z ≈ 4.5 post-starburst (+3.55σ 3-row 2D blue trace).

## Discussion
With crowding and stratification enforced, our z = 14.44–16.0 M_UV = −20.5 bound (Φ₉₅ < 9.34×10⁻⁶ Mpc⁻³ mag⁻¹, 2.14× MoM-z14; strict Δχ² ≥ 9 floor < 1.38×10⁻⁵) does not rule out a flat MoM-z14 population, whereas >1× MoM-z14 excesses at M_UV ≤ −21.0 in z = 16–20 (< 3.71×10⁻⁶) and hyper-luminous M_UV ≤ −22.5 galaxies in z = 15.2–17.5 (Roman F213 < 2.51×10⁻⁶) are ruled out. Red-team caveats: total-population bounds at z = 14.44–16.0, M_UV ≥ −19.5 require Gehrels N_tot = 1 (4.744/V_eff) for CANUCS-3214552; Track 3A MIRI (5σ ≈ 25.5–26.9 AB) probes only M_UV ≤ −21.5 and does not test faint MIDIS candidates; and `JOF 55733` stays spectroscopically inconclusive due to GO-5997 slit contamination (+0.80" neighbor DJA 8902; target row +0.47σ blue). Deep NIRSpec PRISM follow-up of `SJ0615-3584`, `CANUCS-3214552`, and `PAN-z16-1`, plus Roman HLWAS F213 mosaics, is the decisive next test.

## Open questions
- Will deep NIRSpec PRISM spectroscopy of `SJ0615-3584`, `CANUCS-3214552`, and `PAN-z16-1` break z = 14.44?
- What are the physical natures of vanishing IR transient `CANUCS macs0417_clu_1120252` and proper-motion dwarf `MACS0416-BD1`?

## Corrections
- 2026-12-17: Initial submission incorporating all 13 independent red-team audit corrections (`audited_truth_table.json`).
