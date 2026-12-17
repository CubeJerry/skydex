---
id: gaia-dr4-sdss-dr19-dissolved-cluster-audit
name: "Price-Jones+ (2020) PJ01–PJ21 Audit & All-Sky DR4 Limits"
short_description: "Gaia DR4 + SDSS-V DR19 refute all 21 Price-Jones+ (2020) dissolved clusters and set all-sky 10D tomography limits"
claim: "Independent ESA Gaia DR4 6D astrometry and SDSS-V DR19 physical-line spectroscopy (ASPCAP and The Payne) across 356–360 matched stars refute all 21 Price-Jones et al. (2020) dissolved birth-cluster candidates (PJ01–PJ21): their discovery [Fe/H] and age scatters sit 4.2x and 3.5x below single-star measurement errors, inflate 3.5x–7.3x in DR19, collapse to 0/18 BH-FDR (min q = 0.473; [C/N] = 0.995x, 0/18) once Kiel (Teff, log g) Simpson's paradox and 1.82x SNR selection bias are controlled against 413,025 unique DR19 giants, and match random (dist, |b|)-matched field giants in Gaia DR4 3D actions (Lz = 373.8 vs real open clusters 8.8 kpc km/s; 0/21 BH-FDR; 0/21 orbit convergence). Complementary all-sky Gaia DR4 + DR19 time-reversed tomography (1.16M clean stars, 0–1500 pc) blindly recovers 30+ known clusters/streams while finding 0 uncatalogued dissolved clusters."
claim_type: null-result
kind: dissolved-cluster-audit-and-limits
uat:
  - "Open star clusters"
  - "Galactic archaeology"
  - "Chemical abundances"
  - "Stellar kinematics"
moving: false
hunt: gaia-stellar-common-origins

discoverer: "@CubeJerry"
discovered_date: "2026-12-17"

viewer: figure

images:
  figure: "findings/assets/gaia-dr4-sdss-dr19-dissolved-cluster-audit/figure.webp"
  figure_caption: "Top-left (A): Intra-cluster [Fe/H] sMAD across four pipelines for PJ01–PJ21 versus 7 deduplicated real open clusters, showing DR16 astroNN variance collapse (0.008 dex, 4.2x below the 0.030 dex single-star error) blowing up 2.4x in DR16 ASPCAP M_H, 3.5x in SDSS-V DR19 ASPCAP, and 7.3x in DR19 The Payne, with 3/21 clusters flagged at the DR19 grid edge. Top-right (B): 6-tier anti-confounding chemical ladder (413,025 unique DR19 giants) showing held-out 5-element homogeneity (O, Ca, Cr, Co, Ce) and age-clock [C/N] collapsing monotonically to 0/18 BH-FDR and 0.995x once Kiel (Teff, log g) Simpson's paradox and 1.82x SNR selection bias are removed, while real open clusters remain compressed in [C/N] (0.66x). Bottom-left (C): Gaia DR4 Lz vs Jz sMAD showing a 42x chasm between real open clusters (8.8 kpc km/s) and PJ01–PJ21 (373.8 kpc km/s, error floor 17.5 kpc km/s), which overlap 6D-KNN (dist, |b|)-matched field giants (0/21 BH-FDR). Bottom-right (D): All-sky 200–1500 pc ApChem 10D tomography synthetic injection completeness (63–97% at 60 Myr) and multi-sweep null ledger (0 novel dissolved clusters)."

batch_count: 21

summary_rows:
  - label: PJ01–PJ21 chemistry
    value: "0 / 18 BH-FDR (3 flagged)"
    dim: "DR16→DR19 [Fe/H] blowup 3.5× (The Payne 7.3×); [C/N] 0.995× vs OCs 0.66×"
  - label: PJ01–PJ21 DR4 actions
    value: "0 / 21 BH-FDR (42× OCs)"
    dim: "Lz sMAD 373.8 (err 17.5) vs OCs 8.8 kpc km/s; 0/21 converge <0.5 kpc"
  - label: confounding removed
    value: "Kiel + SNR + |b| + AVR"
    dim: "SNR alone shrinks HLD5 0.71×; 6D-KNN field reproduces JR vs age (ρ=+0.48)"
  - label: all-sky 10D tomography
    value: "0 novel (1.16M stars)"
    dim: "200–1500 pc ApChem: 0 past / 0 fut / 17 known OCs (63–97% @ 60 Myr)"

reproduce:
  command: "python3 findings/code/gaia-dr4-sdss-dr19-dissolved-cluster-audit/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-sdss-dr19-dissolved-cluster-audit/reproduce.py
      label: Pure-stdlib verification script recomputing all medians, blowups, BH-FDR counts, and limits
    - path: findings/code/gaia-dr4-sdss-dr19-dissolved-cluster-audit/pj2020_audit_21clusters.csv
      label: Complete per-cluster audit table for all 21 Price-Jones et al. (2020) candidates (PJ01–PJ21)
    - path: findings/code/gaia-dr4-sdss-dr19-dissolved-cluster-audit/benchmark_open_clusters.csv
      label: Deduplicated positive-control benchmarks across 7 real open clusters in DR19 and Gaia DR4
    - path: findings/code/gaia-dr4-sdss-dr19-dissolved-cluster-audit/chemical_ladder_6tier.csv
      label: 6-tier anti-confounding chemical ladder (T1 unstratified through T4b 11D-KNN + SNR)
    - path: findings/code/gaia-dr4-sdss-dr19-dissolved-cluster-audit/action_ladder_gaia_dr4.csv
      label: 4D, 6D (+dist, |b|), and 12D Gaia DR4 3D orbital-action controls and KS/FDR tests
    - path: findings/code/gaia-dr4-sdss-dr19-dissolved-cluster-audit/fullsky_tomography_limits.csv
      label: All-sky Gaia DR4 + SDSS-V DR19 tomography, action-tube, and escaper null ledger
    - path: findings/code/gaia-dr4-sdss-dr19-dissolved-cluster-audit/summary.json
      label: Machine-readable summary of all headline audit statistics and synthetic completeness grid
  repo: null
  data_inputs: "Zenodo 3909859 (Price-Jones et al. 2020 DBSCAN catalog, 360 stars); SDSS-V DR19 Astra 0.6.0 ASPCAP (413,025 deduplicated clean giants) & The Payne via SDSS SkyServer DR19; ESA Gaia DR4 gaia_source, ap_rvs, ap_chem, and dr3_neighbourhood via ESA TAP; 11 known cluster/corona/stream catalogs (Hunt & Reffert 2024, Vaher et al. 2023, Kounkel et al. 2020, Meingast et al. 2021, Coronado et al. 2022, Furnkranz et al. 2024, Cantat-Gaudin et al. 2020)."

credit:
  observed_by: "ESA Gaia Mission (Data Release 4) & SDSS-V Milky Way Mapper / APOGEE (Data Release 19)"
  measured_by: "@CubeJerry (AI-assisted analysis and independent adversarial audit; not human peer-reviewed)"
  found_by: "@CubeJerry (AI-assisted analysis; not human peer-reviewed)"

data:
  survey: "ESA Gaia DR4 + SDSS-V DR19 APOGEE"
  release: "Gaia DR4 (gaia_source, ap_rvs, ap_chem) & SDSS-V DR19 Astra 0.6.0 (ASPCAP, The Payne)"
  usage_rules: "Public ESA Gaia DR4, SDSS-V DR19, and Zenodo 3909859 archival datasets; cite ESA/Gaia/DPAC, SDSS-V, Price-Jones et al. (2020), and Hunt & Reffert (2024)."

known_check:
  date: "2026-12-17"
  sources:
    - "Price-Jones et al. (2020, arXiv:2004.04263; Zenodo 3909859) — 21 candidate dissolved clusters (PJ01–PJ21)"
    - "Cheng, Price-Jones & Bovy (2020, arXiv:2010.09721) — DR16 spectral forward-modeling follow-up"
    - "Vaher et al. (2023, arXiv:2310.02441), Hunt & Reffert (2024), Kounkel et al. (2020), Meingast et al. (2021)"
    - "arXiv API (2020–2026) — 0 prior SDSS-V DR19 + Gaia DR4 anti-confounding audits of PJ01–PJ21"
    - "Skydex internal catalog (only 1 prior hunt submission: gaia-dr4-9d-chemodynamical-cluster-traceback / HD 278427, independently recovered as a control)"
  result: "First independent Gaia DR4 + SDSS-V DR19 (ASPCAP & The Payne) anti-confounding audit of all 21 Price-Jones et al. (2020) clusters and first completeness-calibrated full-sky Gaia DR4 10D tomography limits beyond 200 pc; zero overlap with PR #2014's NGC 752 / Hyades escaper claims."

reported_to: "not yet"
---

## Plain-language summary

The 21 candidate dissolved star clusters from Price-Jones et al. (2020) are widely cited as the primary benchmark for blind chemical tagging of scattered Milky Way birth siblings. Re-examining the exact same stars with ESA Gaia DR4 3D orbits and two independent SDSS-V DR19 spectroscopic pipelines shows all 21 groups are artifacts of neural-network variance collapse, stellar-gravity Simpson's paradox, signal-to-noise selection bias, and disk kinematics, while an all-sky Gaia DR4 + DR19 orbit-rewinding search of 1.16 million stars recovers 30+ known clusters and streams but zero newly dissolved clusters.

## Introduction

Strong chemical tagging seeks stars born in the same giant molecular cloud after Galactic differential rotation disperses them across kiloparsecs. Price-Jones et al. (2020, [arXiv:2004.04263](https://arxiv.org/abs/2004.04263)) applied DBSCAN (`ε = 0.02 dex`) to 8 `astroNN` APOGEE DR16 abundances and reported 21 dissolved birth-cluster candidates (`PJ01`–`PJ21`, 360 giants) without stratifying null controls on `(Teff, log g)`, spectral signal-to-noise (`SNR`), or Galactic latitude (`|b|`).

## Methods

We cross-matched Zenodo 3909859 (`360` stars) 1-to-1 to SDSS-V DR19 Astra 0.6.0 physical-line ASPCAP (`356/360`), DR19 The Payne (`360/360`), and ESA Gaia DR4 (`356/360`, median separation `0.105 mas`), benchmarked against 7 deduplicated real open clusters (`NGC 2682`/M67 `N=18`, `NGC 6791` `N=38`, `NGC 7789` `N=27`, `NGC 188` `N=19`, `NGC 6819` `N=15`, `NGC 752` `N=5`, `Ruprecht 147` `N=5`). Against `413,025` deduplicated DR19 giants (`flag_bad = False`, symmetric `*_h_flags = 0`, `N_MC = 1,000`), a 6-tier `K = 30` nearest-neighbor ladder controlled for `(Teff, log g)`, `log10(SNR)`, and all 8 tagging elements on held-out elements (`O, Ca, Cr, Co`, s-process `Ce`) and age-clock `[C/N]`, plus a fixed solar RGB/RC box (`N = 4,751`) isolating pure SNR noise scaling. Gaia DR4 Stäckel actions (`JR, Lz, Jz` in `MWPotential2014`) were audited with 5D-error propagation, parallax zero-point checks (`+0.017/+0.029 mas`), `±300 Myr` Yoshida tracebacks, and `(dist, |b|)`-matched field controls (`7,368` DR4 giants). Separately, we ran time-reversed (`−220..0` vs `+0..+220 Myr` and velocity-mirror) all-sky tomography on `647,289` (`≤500 pc`), `454,409` (`200–500 pc`), `463,531` `ApChem` (`200–1500 pc`), and `233,012` DR4 × DR19 stars.

## Results

All 21 Price-Jones et al. (2020) clusters fail four independent tests. First, `DR16 astroNN` `[Fe/H]` scaled MADs (`0.0080 dex`) sit `4.22×` below single-star `FE_H_ERR` (`0.0300 dex`), and `astroNN` ages (`sMAD 0.517 Gyr`) collapse `3.46×` below `age_total_error` (`1.770 Gyr`) in `21/21` clusters; re-measuring the same stars inflates `[Fe/H]` sMAD by `2.39×` in DR16 ASPCAP `M_H` (`0.0175`), `3.55×` in DR19 ASPCAP (`0.0246`, max `19.4×` in `PJ14`; `3.68×` across 8 elements), and `7.32×` in DR19 The Payne (`0.0507`), while flagging `93–100%` of `PJ13`, `PJ18`, and `PJ21` at the cool metal-rich grid edge. Second, `13/21` groups are compressed in `log g` (`p ≤ 0.05`, median `0.34×` vs `1/4`, `0.64×` for rich open clusters) and carry `1.82×` higher DR19 SNR (`280.7` vs `153.8`); in the solar RGB/RC box, raising SNR from `100–150` to `250–400` shrinks `HLD5` sMAD by `0.712×` from photon noise alone:

| Control Tier (`413,025` DR19 giants) | `HLD5` Ratio | `HLD5` BH `q≤0.10` (`min q`) | `HLD5` KS `p` | `[Ce/Fe]` BH | `[C/N]` (`p≤0.05`) |
|---|---:|---|---:|---:|---|
| `T1` Unstratified | `0.371×` | `18/18` (`0.002`) | `0.000` | `11/18` | `0.313×` (`13/18`) |
| `T2` PJ2020 `[Fe/H],[Mg/Fe]` only | `0.702×` | `11/18` (`0.003`) | `0.000` | `7/18` | `0.650×` (`4/18`) |
| `T3` 4D-KNN (`+Teff,log g`) | `0.814×` | `4/18` (`0.036`) | `0.000` | `0/18` | `0.922×` (`0/18`) |
| `T3b` 5D-KNN (`+Teff,log g,SNR`) | `0.871×` | **`0/18`** (`0.189`) | `0.028` | **`0/18`** | `0.977×` (`0/18`) |
| `T4` 10D-KNN (`+8 tag elems`) | `0.884×` | **`0/18`** (`0.247`) | `0.015` | **`0/18`** | `0.968×` (`1/18`) |
| `T4b` 11D-KNN (`+8 elems+SNR`) | **`0.908×`** | **`0/18`** (`0.473`) | **`0.226`** | **`0/18`** | **`0.995×`** (`0/18`) |

Real open clusters stay tight in `[C/N]` at `T3b`/`T4b` (`0.66×`–`0.67×`; `NGC 6819` `0.42×`, `p=0.015`; `NGC 6791` `0.57×`, `p=0.021`). Third, all `21/21` groups span disk-wide Gaia DR4 actions (`Lz` sMAD `373.8` vs MC error `17.5` and real open clusters `8.8 kpc km/s`, `42.3×` wider; robust to `ϖ/σ_ϖ≥10`, `astroNN` distances, and `+0.017 mas` ZP) with `0/21` converging `<0.5 kpc` over `−300..0 Myr` (past `3.50` vs future `4.29 kpc`). Matching `(dist,|b|)` (`|b|=8.1°` vs `10.9°`) yields `0/21` BH-FDR (`Lz=0.95×`, `Jz=0.87×` [6D, KS `p=0.530`] and `0.994×` [12D, KS `p=0.904`], `JR=0.94×`), while random 6D-matched field giants reproduce the `JR`-vs-age trend (`ρ=+0.484`, `p=0.026` vs PJ2020 `+0.410`, `p=0.065`) via the disk Age-Velocity-Dispersion Relation. Fourth, all-sky tomography recovers `17/17` bound clusters in `200–1500 pc` plus `Meingast 1`, `Collinder 135`, `Tuc-Hor`, `Pleiades`, `Alessi 84`, `Praesepe`, `NGC 7789`, and PR #2014's `HD 278427`, while finding `0` novel dissolved clusters (`0` past / `0` future / `0` vel-mirror at `ε=3.40`, `0/0` action tubes; `63–97%` completeness at `60 Myr`, `22–80%` at `100–160 Myr`).

## Discussion

At `T4b` (`11D+SNR`), real open clusters also lose `HLD5` contrast (`0.70–0.97×`) due to low-dimensional disk α/Fe-peak correlations, making `[C/N]`, multi-pipeline blowup, and Gaia DR4 actions the decisive discriminants. Our `200–500 pc` shell audit ran while SIMBAD CfA was offline (compensated by 11 catalogs, DR19, RAVE, and 4-potential checks showing `7/7` `|t|>100 Myr` hits were epicyclic caustics inflating `2.3–3.6×` in `McMillan17`), `900 pc` completeness dips at `N=16` (`40%` at `100 Myr`) above our `28 pc` cut, and escapers (`Δv≤6 km/s`) hit a matching future-null floor (`7` past vs `10` future in DR19). Future strong chemical tagging needs physical-line abundances, `(Teff,log g,SNR,dist,|b|)`-matched nulls, and neutron-capture (`Ba,La,Eu`) plus asteroseismic ages from 4MOST, WEAVE, and SDSS-V.
