---
id: tic-256563947-period-correction
name: TIC 256563947
short_description: "15.68-day eccentric eclipsing binary correcting Gaia DR4's 6.04-day period alias"
claim: "TIC 256563947 (Gaia DR4 2247356107380923776) is an eccentric eclipsing binary with a 15.68133 d mean cycle—independently recovered in ZTF at 15.68129 d and catching 49/50 ground fading dates—correcting the 6.04398 d alias in Gaia DR4 vari_eclipsing_binary."
claim_type: confirmation
status: candidate
kind: eclipsing-binary-period-correction
known_host: true
moving: false
discoverer: "Javed Hussein (@javdhu)"
discovered_date: "2026-12-11"
viewer: figure
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 40
  survey: auto
  blink_surveys:
    - dss2
    - ps1
    - legacy
    - unwise
  scale_label: '10" field around TIC 256563947'
  figure: "findings/assets/tic-256563947-period-correction/figure.webp"
  figure_caption: "Faintest ZTF measurement per UTC date (1,036 dates total) folded on Gaia DR4's 6.044 d catalogue period (left) versus the frozen TESS 15.681 d ephemeris (right), using identical time widths. All 49/49 clean fading dates (chi < 3) fall inside the 15.681 d primary and secondary eclipse windows."
coords:
  ra_deg: 299.8352411
  dec_deg: 64.2798394
  epoch_mjd: null
identifiers:
  - "TIC 256563947"
  - "Gaia DR4 2247356107380923776"
  - "Gaia DR3 2247356107380923776"
summary_rows:
  - label: period
    value: "15.681331 d"
    dim: "ZTF blind 15.681293 d (95% 15.681147–15.681604 d)"
  - label: Gaia alias
    value: "6.043983 d"
    dim: "0/50 ZTF dips at published widths; 0/194 TESS cores dip"
  - label: ZTF match
    value: "49 / 50 dates"
    dim: "49/49 at chi < 3 (26 primary, 23 secondary)"
  - label: secondary
    value: "phase 0.3416"
    dim: "eccentric orbit; T ≈ 12.22 → 12.89 (I) / 12.46 (II)"
  - label: TESS span
    value: "35 sectors"
    dim: "52 primary + 39 secondary timings; 3.23 min O-C scatter"
  - label: coords
    value: "RA 299.8352° · Dec +64.2798°"
    dim: "nearest Gaia neighbor 12.89\" (+6.07 G mag)"
reproduce:
  command: "python3 findings/code/tic-256563947-period-correction/verify.py"
  files:
    - path: "findings/code/tic-256563947-period-correction/verify.py"
      label: "Offline period, ZTF forecast, Gaia G, and TESS null-core checker"
    - path: "findings/code/tic-256563947-period-correction/minima.csv"
      label: "91 measured TESS QLP primary & secondary minima (35 sectors)"
    - path: "findings/code/tic-256563947-period-correction/ztf_exposures.csv"
      label: "2,428 ZTF catflags=0 exposures with frozen TESS & Gaia phase offsets"
    - path: "findings/code/tic-256563947-period-correction/gaia_epochs.csv"
      label: "98 Gaia DR4 G-band epochs aligned against both clocks"
    - path: "findings/code/tic-256563947-period-correction/forecasts.csv"
      label: "218 TESS-covered Gaia 6.044 d core windows outside 15.681 d masks"
  repo: null
  data_inputs: "MIT TESS QLP SAP_FLUX (35 sectors, S14–S86, 215,202 quality=0 points), IRSA ZTF DR23/24 (2,428 catflags=0 exposures), ESA Gaia DR4 source & epoch photometry (2247356107380923776)."
credit:
  observed_by: "NASA TESS mission (MIT QLP), Zwicky Transient Facility (ZTF), ESA Gaia mission"
  measured_by: "Javed Hussein (@javdhu)"
  found_by: "Kostov et al. (2025, ApJS 279, 50, Table 2 unvetted signal) & Gaia DR4 (EB classification); period correction, multi-survey validation and host analysis by Javed Hussein (@javdhu) with OpenAI GPT-6.3 Astra & Gemini 4 Carbon High assistance"
data:
  survey: "TESS QLP, ZTF, Gaia DR4"
  release: "TESS QLP S14–S86; ZTF DR23/24; Gaia DR4 (2026)"
  usage_rules: "Public archival survey data (MAST / IRSA / ESA Gaia Archive)."
known_check:
  date: "2026-12-12"
  sources:
    - "AAVSO VSX"
    - "Villanova TESS EB Catalog"
    - "Kostov et al. (2025, ApJS 279, 50)"
    - "Gaia DR3 & DR4 vari_eclipsing_binary"
    - "Gaia DR4 nss_multiple_orbits"
    - "VizieR / SIMBAD"
    - "Skydex internal index"
  result: "Listed as an unvetted signal in Kostov et al. (2025, Table 2) and marked 'In catalog? False' on Villanova TESS EB. Gaia DR4 vari_eclipsing_binary assigns a 6.043983 d alias; absent from Gaia DR3 vari_eclipsing_binary and VSX (VSX submissions paused)."
reported_to: "not yet (AAVSO VSX submissions paused; staged for Skydex)"
---

## Evidence
- **Independent blind recovery in ZTF:** An unseeded 0.75–60 d box search across 2,428 `catflags=0` ZTF exposures (1,036 UTC nights, per-object median removed) ranks 15.68217 d first. Two-Gaussian refinement yields **15.681293 d** (conditional 95% night-bootstrap range 15.681147–15.681604 d) with secondary phase **0.34158**.
- **Frozen out-of-sample forecast on ZTF (no refit):** Counting UTC dates with at least one exposure >0.10 mag faint:
  - Frozen TESS 15.681331 d ephemeris (half-widths 0.31758 / 0.26879 d): catches **49/50** fading dates (26 primary, 23 secondary) inside 82 sampled dates. The single missed date (MJD 59449) has poor image-fit diagnostics (`chi = 6.45, 7.28`); requiring `chi < 3` yields **49/49 vs 0/49**.
  - Gaia DR4 published 6.043983 d ephemeris (±2.8 Gaussian sigma widths): catches **0/50** fading dates (3/50 even after 3× timing-error expansion; 15/50 when given the much wider TESS windows covering 236 sampled dates; 7/50 at equal allowed phase fraction).
- **Direct TESS null test of Gaia's 6.044 d windows:** Across all TESS-covered Gaia ±1σ predicted cores lying outside the 15.681 d masks, **0/112 primary** and **0/82 secondary** cores have even one SAP sample below 90% of sector median.
- **Why Gaia aliased:** Among 98 finite Gaia DR4 `G` epochs, only 4 points dip >0.05 mag (3 events). All 4 fall inside the 15.681 d windows, and the deepest dip and final pair midpoint sit 223.999 Gaia cycles apart, allowing the sparse Gaia cadence to fold a primary and secondary onto a single 6.044 d primary.
- **Sub-period and residual checks:** Extra predicted primary windows at `P/2..P/5` show no eclipses (`P/2`: 45/46, `P/3`: 50/102, `P/4`: 150/156, `P/5`: 197/204 above 0.97 normalized flux). Masking ±0.45 d around both minima leaves 189,939 SAP points with no compelling second periodic signal (6-day sinusoid power sits at the 64th local percentile).
- **Host localization:** TESS difference images in Sectors 18 and 52 favor TIC 256563947 (primary centroid offsets 2.1″ and 4.4″). All five ZTF object-ID medians sit within 0.06″ of Gaia 2247356107380923776; the nearest listed Gaia neighbor is 12.89″ away and 6.07 G mag fainter, and Gaia itself fades by 0.71 mag.

## Measured
- **Coordinates (J2000):** `RA = 299.8352411°`, `Dec = +64.2798394°` (`19h 59m 20.46s +64° 16′ 47.4″`).
- **TESS QLP (`SAP_FLUX`, 35 sectors S14–S86, 215,202 quality=0 positive points):**
  - 52 fitted primary minima + 39 usable secondary minima.
  - Linear mean period: **15.681331 d**; epoch of minimum I: **BJD_TDB 2458691.02179** (HJD_UTC 2458691.02099); primary O−C scatter: **3.23 min**.
  - Secondary minimum at phase **0.3412** (ZTF **0.34158**).
  - Approximate catalog-anchored TESS magnitudes: max ≈ 12.22, primary min ≈ 12.89, secondary min ≈ 12.46; 10%-depth duration ≈ 12.22 h (3.25% of period).
- **ZTF (`catflags=0`, ≤2″, 2,428 exposures / 1,036 UTC nights):** Primary core median `Δmag = +0.556` (180 exposures / 26 dates); secondary core median `Δmag = +0.165` (70 exposures / 32 dates).
- **Gaia DR4 (`2247356107380923776`, 98 G epochs):** Published `vari_eclipsing_binary` period `6.043983198 ± 0.000018502 d` (ref JD_TCB `2455197.5 + 2520.58523541`, phases `0.26376 / 0.97615`).

## Inferred
- Detached eccentric eclipsing binary (`EA`) with an orbital period of 15.6813 d (`e cos ω ≠ 0` implied by secondary phase `0.341`). Small primary O−C scatter (3.23 min) may reflect modest timing trends or aperture/spot effects; no third-body orbit is claimed.

## Confidence
High for the 15.6813 d period replacing the 6.044 d Gaia DR4 alias: independently recovered from ground-based ZTF without seeding, corroborated by 52 TESS primary eclipses, all 4 Gaia `G` dips, and 0/194 eclipses in the non-overlapping Gaia 6.044 d TESS cores.

## Left out
- `KSPSAP_FLUX` / `DET_FLUX` detrended TESS light curves were not used because detrending attenuates several eclipse depths; raw `SAP_FLUX` was used instead (74 points with normalized SAP > 2 excluded in the masked residual search).
- One ZTF date (MJD 59449) with `dmag > 0.10` falls outside both 15.681 d windows and is retained in the 49/50 headline tally; its exposures carry poor image-fit diagnostics (`chi = 6.45, 7.28`).
- Unresolved sub-arcsecond blends remain possible without high-angular-resolution imaging.

## Open questions
- Are the small (~3 min) primary timing residuals physical eclipse-timing variations (apsidal motion or a tertiary) or sector-to-sector systematic scatter?
- Multi-epoch radial velocities or speckle imaging would measure component masses, eccentricity, and third-light dilution.

## Reproduce
Run `python3 findings/code/tic-256563947-period-correction/verify.py` from the repository root (standard library Python 3 only, zero network calls) to recompute the linear TESS ephemeris, ZTF frozen-prediction tallies, Gaia dip alignment, and TESS null-core counts directly from the attached CSVs.

## Corrections
- `2026-12-12`: Initial staged entry compiled from the verified Dec 11–12 multi-survey audit (`VALIDATION.md` / `period/verdict.md`).
