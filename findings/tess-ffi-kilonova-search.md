---
id: tess-ffi-kilonova-search
name: Archival TESS FFI Kilonova Search (O4 GWs, Short GRBs, and Nearby Galaxies)
batch_count: null
short_description: "Multi-pronged TESS FFI kilonova search: O4 GW and short-GRB limits, 467 nearby galaxy-sectors, and calibrated null"
claim: "A calibrated multi-pronged TESS Full-Frame Image difference-imaging search across LVK O4 neutron-star mergers, 2018–2026 short GRBs, ZTF/MIT-TESS transients, and 467 Primary Mission massive galaxy-sectors (D ≤ 45 Mpc) finds zero uncatalogued kilonovae, places first TESS optical limits on S250818k/GW230518/GW230529 (median T > 18.5–19.5 mag), and measures an empirical blind AT 2017gfo recovery horizon of D₅₀ = 21 Mpc (vs. 58 Mpc for known-t₀ triggers), yielding R₉₀ < 1.05 × 10⁶ Gpc⁻³ yr⁻¹."
claim_type: null-result
kind: kilonova-search
uat:
  - Transient detection
  - Gravitational wave sources
  - Gamma-ray bursts
  - Neutron stars
moving: false
hunt: kilonovae-in-tess

discoverer: "CubeJerry (@CubeJerry)"
discovered_date: "2026-12-18"

viewer: data-plot

images:
  cutout: findings/assets/tess-ffi-kilonova-search/cutout_mosaic.webp
  cutout_label: "TESSCut 15×15 px (5.25′) FFI DIA benchmarks: Before / During / After"
  crosshair: false
  fov_arcsec: 315
  scale_label: "5.25′ (15×15 TESS px)"

coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null

identifiers:
  - S250818k
  - GW230518
  - GW230529
  - GRB 230307A
  - GRB 251002A

summary_rows:
  - label: surviving kilonovae
    value: "0"
    dim: "9 raw DIA triggers + 41 MIT hits vetted"
  - label: O4 GW hosts searched
    value: "212 live"
    dim: "S250818k (153), GW230529 (47), GW230518 (12)"
  - label: S250818k depth (D ≤ 100 Mpc)
    value: "T > 19.43"
    dim: "54/54 hosts; median M_T > −15.04 (3σ)"
  - label: blind S1–S26 sweep
    value: "467 / 474"
    dim: "299 galaxies, 13.70 gal-yr searchable, 0/284 null hits"
  - label: AT 2017gfo horizon (D₅₀)
    value: "58 vs. 21 Mpc"
    dim: "known-t₀ S95 vs. blind S1–S26 massive hosts"
  - label: blind 90% CL rate limit
    value: "< 1.05 × 10⁶"
    dim: "Gpc⁻³ yr⁻¹ (0.040 yr⁻¹ per 10¹⁰ M☉)"

viewer_data:
  plot:
    mode: scatter
    x_label: "Injected Kilonova Distance (Mpc)"
    y_label: "End-to-End Pixel-Level Recovery Efficiency (%)"
    y_ref: 50
    series:
      - label: "Known-t₀ O4 GW S95 (1× AT 2017gfo, M = −15.85)"
        color: "#38bdf8"
        points:
          - [40, 70.6]
          - [60, 47.1]
          - [80, 23.5]
          - [100, 0.0]
          - [130, 0.0]
          - [160, 0.0]
      - label: "Known-t₀ O4 GW S95 (2× Bright, M = −16.60)"
        color: "#34d399"
        points:
          - [40, 76.5]
          - [60, 70.6]
          - [80, 52.9]
          - [100, 35.3]
          - [130, 5.9]
          - [160, 0.0]
      - label: "Known-t₀ O4 GW S95 (4× Bright, M = −17.35)"
        color: "#fbbf24"
        points:
          - [40, 82.4]
          - [60, 76.5]
          - [80, 70.6]
          - [100, 52.9]
          - [130, 41.2]
          - [160, 23.5]
      - label: "Blind S1–S26 Massive Hosts (1× AT 2017gfo, on-core)"
        color: "#f43f5e"
        points:
          - [15, 75.0]
          - [25, 35.0]
          - [35, 25.0]
          - [45, 15.0]
          - [60, 0.0]
      - label: "Blind S1–S26 Massive Hosts (2× Bright, on-core)"
        color: "#fb7185"
        points:
          - [15, 90.0]
          - [25, 55.0]
          - [35, 45.0]
          - [45, 25.0]
          - [60, 5.0]

reproduce:
  command: python3 findings/code/tess-ffi-kilonova-search/reproduce_summary.py
  files:
    - path: findings/code/tess-ffi-kilonova-search/reproduce_summary.py
      label: Master statistics, exposure, and 90% CL rate-limit reproduction script
    - path: findings/code/tess-ffi-kilonova-search/tess_dia_engine.py
      label: Orbit-split TESSCut FFI difference-imaging and AT 2017gfo matched-filter engine
    - path: findings/code/tess-ffi-kilonova-search/blind_s1_s26_results.csv
      label: Complete Primary Mission S1–S26 blind search ledger (474 galaxy-sector pairs)
    - path: findings/code/tess-ffi-kilonova-search/blind_sector_exposure.csv
      label: Cadence-verified per-sector searchable t₀ exposure (Sectors 1–26)
    - path: findings/code/tess-ffi-kilonova-search/o4_gw_sgrb_results.csv
      label: Multi-messenger O4 GW and Fermi short-GRB 3σ host limits (275 live hosts)
    - path: findings/code/tess-ffi-kilonova-search/swift_grb_results.csv
      label: Archival TESS FFI search ledger for 42 unique Swift GRBs (2018–2026)
    - path: findings/code/tess-ffi-kilonova-search/injection_calibration.csv
      label: Unbiased pixel-level AT 2017gfo injection-recovery efficiency table
  repo: null
  data_inputs: "Public MAST TESSCut FFIs (Sectors 1–97), HECATE v1.1 galaxy catalog (D ≤ 150 Mpc), GraceDB/GWOSC O4 skymaps, Fermi GBM & Swift BAT/XRT GRB tables, ZTF ALeRCE/BTS, MIT TessTransients (S1–S92), Gaia DR3, SDSS DR16, VSX, SIMBAD, NED, and SkyBoT."

credit:
  observed_by: "TESS Mission (NASA/MIT/STScI MAST); LVK Collaboration; Swift; Fermi GBM; ZTF"
  measured_by: "CubeJerry (@CubeJerry)"
  found_by: "CubeJerry (@CubeJerry)"

data:
  survey: "TESS Full-Frame Images (FFIs) via MAST TESSCut"
  release: "TESS Cycles 1–8 (Sectors 1–97, public MAST archive)"
  usage_rules: "Public NASA/MAST archival data; no proprietary cutouts or embargoed alerts."

known_check:
  date: "2026-12-18"
  sources:
    - "Skydex existing findings ledger (0 prior kilonovae-in-tess entries)"
    - "GraceDB / GWOSC O4 public alerts & Bilby/Bayestar skymaps"
    - "NASA Swift GRB table & Fermi GBM Burst Catalog (2018–2026)"
    - "ZTF ALeRCE, ZTF BTS, MIT TessTransients (S1–S92), TNS, VSX, Gaia DR3, SDSS DR16, SIMBAD, NED, SkyBoT"
  result: "Zero uncatalogued kilonovae survived multi-survey vetting; all known GRB/SN/CV contaminants identified and separated, including a previously unreported +157σ TESS 200-s prompt optical flash from GRB 251002A."

reported_to: "not yet"
---

## Plain-language summary
Neutron-star mergers produce brief, fading glows called kilonovae, yet only one has ever been seen alongside gravitational waves. We searched eight years of raw TESS full-frame images across gravitational-wave sky maps, short gamma-ray bursts, transient catalogs, and 467 nearby massive galaxy observations—finding zero hidden kilonovae while empirically measuring TESS's true detection reach.

## Introduction
Extending Mo et al. (2023) into TESS Cycles 1–8 (Sectors 1–97), we tested whether kilonovae hide in raw Full-Frame Images (FFIs). Because the public TEQUILA Sector 1 catalog has a 99th-percentile depth floor of T = 16.08 mag and misses 18/18 known Sector 1 supernovae (including SN 2018fhw), sensitive kilonova searches require custom pixel-level difference imaging on MAST TESSCut cutouts.

## Methods
Our orbit-split 15×15 pixel difference-imaging pipeline (`tess_dia_engine.py`) removes 2D quadratic backgrounds, detector straps, and outer-field jitter before running an AT 2017gfo matched filter (M = −15.85 at 0.6 d, ZP = 20.44), 2D point-source/anti-dipole cuts, flux-inverted asymmetry checks, and displaced-sky null controls at (11, 11). Crucially, TESS Cycle 5–8 6.5-day sub-orbits have 0.220-day downlink gaps that 0.6-day splitters merge into spurious dipoles; splitting at 0.15 d with linear-ramp detrending removed them. We executed four pre-registered prongs: (1) known-t₀ searches of LVK O4 neutron-star mergers (`S250818k`, `GW230518`, `GW230529`), 42 Swift GRBs, and 5 localized Fermi short GRBs; (2) a blind Primary Mission (S1–S26) sweep of 474 HECATE galaxy-sectors (D ≤ 45 Mpc, log M* ≥ 10, |b| ≥ 15°); (3) a ZTF (ALeRCE/BTS) and MIT `TessTransients` (21,109 TNS entries, S1–S92) rescue; and (4) unbiased pixel-level AT 2017gfo injections into raw FITS cubes prior to reduction.

## Results
Zero uncatalogued kilonovae survived. Positive controls recovered merger-GRB `GRB 230307A` (S62, +19.3σ in 6 h / +18.2σ in 200 s), short `GRB 230903A` (S69, +4.4σ at T₀ + 0.86 min), and a previously unreported +157.2σ (T = 13.10) 200-s prompt optical flash from `GRB 251002A` (S97, z = 2.178), centered within 1.33″ of the X-ray position, decaying with power-law index −1.25, and joining LAST (AB = 18.53 at +33 min) to 0.15 mag. All 7 blind triggers, 2 multi-messenger triggers (`PGC 3720506` Earth-shine wall; `NGC 3442` S22 orbit-start settling), and 41 fast MIT hits (including `AT 2023eke`, killed by an 81.51-min TESS superhump matching VSX WZ Sge CV `ASASSN-23ba`, FAP ≈ 1.6 × 10⁻¹⁰⁶) were rejected on raw FITS cubes and catalogs.

| Prong | Coverage | Median 3σ Limit or D₅₀ | Raw → Survivors |
|---|---|---|---|
| `S250818k` (S95) | 153 live hosts (54/54 ≤ 100 Mpc; 21.35% 2D) | T > 19.43 (M > −15.04 ≤ 100 Mpc) | 1 → 0 (0/153 ctrl) |
| `GW230518` (S65) | 12/12 live hosts (≤ 150 Mpc; 15.23% 2D) | T > 19.52 (post-t₀ fade MF) | 0 → 0 |
| `GW230529` (S65) | 47 live hosts (7.26% 2D) | T > 18.51 | 0 → 0 (0/47 ctrl) |
| Swift & Fermi sGRBs | 42 Swift + 63 live Fermi sGRB hosts | T > 19.20–20.24 | 1 → 0 (0/63 ctrl) |
| Blind S1–S26 | 467/474 live (299 galaxies, 13.70 gal-yr) | D₅₀ = 21.2 (1×) / 30.0 Mpc (2×) | 7 → 0 (0/284 ok ctrl) |
| ZTF + MIT Rescue | 284 unclassified nearby MIT TNS + ZTF | 41 fast MIT hits vetted | 41 → 0 |

![Archival TESS FFI kilonova search validation, contaminant rejection, multi-messenger limits, and calibrated pixel-level recovery efficiency](assets/tess-ffi-kilonova-search/validation_and_limits.webp)

From 467 live blind galaxy-sectors (3.244 × 10¹³ M☉, 13.70 gal-yr searchable), unbiased massive-host injections yield 90% CL limits of R₉₀,M* < 0.0403 yr⁻¹ (10¹⁰ M☉)⁻¹ (AT 2017gfo) and < 0.0282 yr⁻¹ (10¹⁰ M☉)⁻¹ (2× bright). Scaling by cosmic ρ* = 2.6 × 10⁸ M☉ Mpc⁻³ gives R₉₀ < 1.05 × 10⁶ Gpc⁻³ yr⁻¹ (1.26 × 10⁶ using local 10–45 Mpc HECATE ρ* = 3.14 × 10⁸) for AT 2017gfo and < 7.34 × 10⁵ Gpc⁻³ yr⁻¹ (8.85 × 10⁵ local) at 2× brightness.

## Discussion
Unbiased pixel injections show that bright massive-galaxy cores raise the 6-hour 3×3 RMS to 2.47 e⁻/s (vs. 0.91 e⁻/s in empty sky), compressing the blind zero-FP horizon to D₅₀ = 21.2 Mpc (18.8 Mpc at 2-px off-nuclear tiles due to 15×15 control-tile overlap and outer-ring self-subtraction; R₉₀ < 1.54 × 10⁶ Gpc⁻³ yr⁻¹ cosmic), versus D₅₀ = 57.5 Mpc (83.3 Mpc at 2×) for known-t₀ O4 GW triggers. Caveats include 7 MAST fetch failures in S1–S26, 183 quiet `no_valid_window` pairs whose control score was not persisted on early return, and post-trigger-only fade coverage for orbit-edge events (`GW230518`, `GRB 250821672`). Known-t₀ forced TESS difference imaging triggered by LVK O5 mergers and Rubin/LSST fast red transients on larger (≥25×25 px) stamps is the decisive next step.
