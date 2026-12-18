---
id: grb-251002a-tess-prompt-optical-flash
name: GRB 251002A (TESS Prompt Optical Flash)
short_description: "Unreported +193σ TESS prompt flash (T_AB ≤ 12.20) from z = 2.178 GRB 251002A, 3 min before first ground follow-up"
claim: "Archival TESS Sector 97 200-s full-frame images contain a previously unreported +192.8σ prompt optical flash and 31-minute afterglow from the SVOM/Fermi long gamma-ray burst GRB 251002A (z = 2.178), reaching duty-cycle-corrected T_AB ≤ 12.20 (T_AB,0 ≤ 12.11 dereddened; rest-frame 247.5 nm νLν ≥ 6.82 × 10⁴⁸ erg/s) during [−131.3, +68.7 s]—two full exposures earlier than the first ground follow-up and 1.9–2.9× brighter than an unbroken early power-law decay (α = 1.18 ± 0.04)."
claim_type: precovery
kind: gamma-ray-burst-prompt-flash
uat:
  - Gamma-ray bursts
  - Optical bursts
  - Transient detection
  - Time domain astronomy
moving: false
discoverer: "CubeJerry (@CubeJerry)"
discovered_date: "2026-12-18"
viewer: data-plot
images:
  cutouts:
    - src: findings/assets/grb-251002a-tess-prompt-optical-flash/grb251002a_during.webp
      label: "During T₀ · [−131, +69 s] (+192.8σ)"
      crosshair: [0.515, 0.472]
    - src: findings/assets/grb-251002a-tess-prompt-optical-flash/grb251002a_before.webp
      label: "Before T₀ · −36 to −3 min"
      crosshair: [0.515, 0.472]
    - src: findings/assets/grb-251002a-tess-prompt-optical-flash/grb251002a_after.webp
      label: "After T₀ · +58 to +144 min"
      crosshair: [0.515, 0.472]
  fov_arcsec: 315
  scale_label: "5.25′ (15×15 TESS px)"
coords:
  ra_deg: 13.908125
  dec_deg: -5.566778
  epoch_mjd: 60950.84365
identifiers:
  - GRB 251002A
  - SVOM sb25100211
  - Fermi bn251002844
summary_rows:
  - label: redshift
    value: "z = 2.178"
    dim: "d_L = 17.67 Gpc"
  - label: prompt brightness
    value: "T_AB ≤ 12.20"
    dim: "≤ 12.11 dered ([0, +68.7 s])"
  - label: detection SNR
    value: "+192.8σ"
    dim: "3×3 ap (1px +181.9σ)"
  - label: rest-frame NUV νLν
    value: "≥ 6.82 × 10⁴⁸ erg/s"
    dim: "≥ 7.40 × 10⁴⁸ dered (247.5 nm)"
  - label: early decay index
    value: "α = 1.18 ± 0.04"
    dim: "bin-integrated [69–2069 s]"
  - label: prompt excess
    value: "1.9–2.9×"
    dim: "above unbroken t^(−1.18)"
  - label: WCS astrometry
    value: "1.10″ offset"
    dim: "0.055 TESS px to Swift-XRT"
  - label: quiet-sky null max
    value: "+3.53σ"
    dim: "N = 1,526 frames (std 0.97)"
viewer_data:
  plot:
    mode: scatter
    x_label: "Time Since Fermi GBM T₀ (s)"
    y_label: "AB Magnitude (uncorrected for A_T = 0.089)"
    invert_y: true
    x_log: true
    highlight_x: 186
    series:
      - label: "TESS S97 200-s FFI (duty-corr T₀ + decay)"
        color: "#38bdf8"
        points:
          - [34.3, 12.20, 0.04]
          - [168.7, 14.91, 0.04]
          - [368.7, 16.24, 0.09]
          - [568.7, 16.58, 0.12]
          - [768.7, 17.14, 0.19]
          - [968.7, 17.34, 0.22]
          - [1168.7, 17.29, 0.21]
          - [1368.7, 17.44, 0.24]
          - [1868.7, 17.96, 0.20]
      - label: "TESS S97 raw 200-s T₀ avg"
        color: "#94a3b8"
        points:
          - [34.3, 13.36, 0.03]
      - label: "BOOTES-6 & SVOM/VT (GCNs 42061, 42066)"
        color: "#fbbf24"
        points:
          - [211.0, 15.47, 0.03]
          - [299.0, 15.79, 0.03]
          - [387.0, 16.16, 0.05]
          - [390.0, 16.24, 0.01]
      - label: "LCO / FRAM / SAO / LAST / GOTO / VLT (GCNs)"
        color: "#34d399"
        points:
          - [1248.0, 17.55, 0.03]
          - [1410.0, 17.80, 0.20]
          - [1501.0, 17.58, 0.02]
          - [1980.0, 18.53, 0.05]
          - [17280.0, 19.87, 0.31]
          - [31212.0, 20.74, 0.12]
reproduce:
  command: python3 findings/code/grb-251002a-tess-prompt-optical-flash/reproduce_grb251002a.py
  files:
    - path: findings/code/grb-251002a-tess-prompt-optical-flash/reproduce_grb251002a.py
      label: Bin-integrated power-law fit, duty-cycle correction, νLν, and k-corrected E_iso
    - path: findings/code/grb-251002a-tess-prompt-optical-flash/grb251002a_tess_200s.csv
      label: Strap-subtracted TESS Sector 97 200-s FFI light curve (−1131 to +3669 s)
    - path: findings/code/grb-251002a-tess-prompt-optical-flash/grb251002a_gcn_photometry.csv
      label: Compiled contemporaneous GCN optical/NIR follow-up photometry
  data_inputs: "MAST TESSCut Sector 97 (Cam 1 CCD 4) 15x15 cutout at RA=13.908125, Dec=-5.566778 (https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=13.908125&dec=-5.566778&y=15&x=15&sector=97); Gaia DR3 calibration stamp (25x25); NASA GCN Archive for GRB 251002A (GCNs 42060-42173)."
credit:
  observed_by: "NASA Transiting Exoplanet Survey Satellite (TESS) Mission, Sector 97; SVOM, Fermi GBM, Swift, BOOTES-6, LCO, FRAM-ORM, SAO RAS, LAST, GOTO, and VLT/X-shooter teams"
  measured_by: "CubeJerry (@CubeJerry)"
  found_by: "CubeJerry (@CubeJerry)"
data:
  survey: "TESS Full-Frame Images (200-s cadence, Sector 97, Camera 1 CCD 4)"
  release: "MAST TESS Sector 97 FFI (TESSCut public archive)"
  usage_rules: "Public NASA/MAST archival data; cutouts and derived photometry freely redistributable with mission acknowledgment."
known_check:
  date: "2026-12-18"
  sources:
    - "NASA GCN Circulars Archive (gcn.nasa.gov/circulars/events/grb-251002a, through GCN 42173)"
    - "ADS / arXiv (including Jayaraman et al. 2024, 2025 arXiv:2507.06285)"
    - "ESA Gaia DR3 TAP (0 stars G < 19.5 within 25 arcsec)"
    - "IMCCE SkyBoT at MJD 60950.84365 (0 asteroids within 115 arcsec)"
    - "SIMBAD / NED / macrogrants/skydex main branch"
  result: "No prior TESS detection or optical precovery reported for GRB 251002A anywhere in GCN Circulars, arXiv/ADS, or Skydex. (Archival screening also recovered GRB 250502A in TESS Sector 91, which was excluded because Jayaraman et al. already reported it in GCN 40459.)"
reported_to: "not yet"
---

## Plain-language summary
While screening archival space-telescope images for gamma-ray burst counterparts, we found a bright, previously unreported optical flash from the distant cosmic explosion GRB 251002A (redshift z = 2.178, roughly 10.7 billion years ago) captured by NASA's TESS spacecraft right as the gamma rays hit Earth. Because TESS was already staring at that patch of sky continuously, it recorded the explosion three minutes before the fastest robotic ground telescope could slew onto target, revealing a brief prompt or reverse-shock flash at least 1.9–2.9× brighter than the subsequent afterglow decay.

## Introduction
Prompt optical flashes simultaneous with gamma-ray emission are among the rarest probes of relativistic jet magnetization and reverse-shock physics in long gamma-ray bursts (GRBs), because ground-based follow-up typically begins minutes after trigger. GRB 251002A triggered Fermi GBM at 20:14:51.01 UTC on 2025 October 2 (T90 ≈ 26 s, 10–1000 keV fluence 4.6 × 10⁻⁶ erg/cm², GCN 42093) and SVOM/ECLAIRs at 20:14:54 UTC (GCN 42060), with a VLT/X-shooter redshift of z = 2.178 (GCN 42076), yet no TESS observation had been reported across the entire GRB 251002A GCN archive (through GCN 42173).

## Methods
We extracted the public MAST TESSCut Sector 97 (Camera 1, CCD 4, 200-s cadence) 15×15-pixel FFI cutout centered on the Swift-XRT/SVOM-VT position (RA = 13.908125°, Dec = −5.566778°). Because CCD columns 1360–1361 lie on a TESS backside-illuminated strap, we subtracted a per-frame 2D linear sky plane, a per-column outer-row strap profile, and a pre-trigger median reference image, then recomputed exact target barycentric times (removing a −2.524 s TESSCut CCD-center TIMECORR offset) and calibrated the 3×3-pixel aperture zero point empirically against three isolated Gaia DR3 stars in a 25×25 stamp (ZP_AB,3×3 = 20.709 ± 0.034 mag; PSF concentration matches the calibrators at f3/f5 = 0.794 vs. 0.785). As null and contaminant controls, we measured 1,526 quiet-sky frames (background ≤ 250 e⁻/s) over 4.72 days outside the burst window (max +3.53σ, min −3.62σ, std 0.97; full sub-orbit 1,818-frame max +7.39σ) and verified zero Gaia DR3 stars (G < 19.5) within 25″ and zero SkyBoT asteroids within 115″ at trigger epoch.

![GRB 251002A TESS Sector 97 before/during/after cutouts, 200-s prompt light curve with ground/SVOM follow-up, and 1,526-frame quiet-sky null control.](assets/grb-251002a-tess-prompt-optical-flash/grb251002a_flash_and_controls.webp)

## Results
TESS detected GRB 251002A at +192.8σ (3×3 aperture: 870.1 ± 4.5 e⁻/s; single peak pixel +181.9σ) in the 200-s exposure spanning [−131.3, +68.7 s] around Fermi GBM T₀, followed by nine consecutive ≥3σ detections out to +31.1 min and a +5.6σ late stack at +1869 s. The 3-frame stacked centroid agrees with the Swift-XRT/SVOM-VT coordinates to 1.10″ (0.055 TESS pixels), and TESS at +368.7 s (T_AB = 16.24 ± 0.09) matches contemporaneous SVOM/VT (VT_R = 16.24 ± 0.01 at +390 s, GCN 42061) and BOOTES-6 (16.16 ± 0.05 at +387 s, GCN 42066) directly. Restricting the prompt flux to the 68.7 s active post-trigger interval yields a strict peak upper limit of T_AB ≤ 12.20 (T_AB,0 ≤ 12.11 after Galactic extinction A_T = 0.089 mag from Schlafly & Finkbeiner 2011; F_ν ≥ 47.9 mJy observed, ≥ 52.0 mJy dereddened), corresponding to rest-frame NUV (247.5 nm) monochromatic luminosity νLν ≥ 6.82 × 10⁴⁸ erg/s (≥ 7.40 × 10⁴⁸ erg/s dereddened) alongside k-corrected 1–10,000 keV E_iso = 5.65 × 10⁵² erg (CPL) or 6.83 × 10⁵² erg (Band). Fitting an exact exposure-bin-integrated power law over the ten post-T₀ exposures ([68.7, 2068.7 s]) eliminates finite-bin bias and yields α = 1.176 ± 0.036 (χ²/dof = 14.36/8); integrating this unbroken decay back to the Fermi peak (t_on = 7.9 s) or T90 window (t_on = 15 s) underpredicts the prompt bin by 1.93× to 2.91×, establishing a bright prompt optical or reverse-shock component before the light curve flattens to α ≈ 0.75 toward GOTO and VLT (+8.67 hr).

| Quantity | Value | Notes |
|---|---|---|
| Prompt bin [−131.3, +68.7 s] | 870.1 ± 4.5 e⁻/s (+192.8σ) | Raw 200-s avg T_AB = 13.36 ± 0.03 |
| Active [0, +68.7 s] peak bound | T_AB ≤ 12.20 (≤ 12.11 dered) | F_ν ≥ 47.9 mJy (52.0 mJy dered; A_T = 0.089) |
| Rest-frame NUV νLν (247.5 nm) | ≥ 6.82 × 10⁴⁸ erg/s | ≥ 7.40 × 10⁴⁸ erg/s dered (Planck18, z = 2.178) |
| Bin-integrated decay [69–2069 s] | α = 1.176 ± 0.036 | χ²/dof = 14.36/8; prompt excess 1.93–2.91× |
| Simultaneous +369 s anchor | T_AB = 16.24 ± 0.09 | Matches SVOM/VT 16.24 ± 0.01 & BOOTES-6 16.16 ± 0.05 |
| Astrometric / null controls | 1.10″ WCS offset; +3.53σ max null | 0.055 px; 1,526 quiet-sky frames (std 0.97) |

## Discussion
The reported prompt brightness (T_AB ≤ 12.20) is strictly a lower bound on the true instantaneous peak because the 200-s exposure averages over 68.7 s post-trigger and TESS onboard cosmic-ray mitigation (CRBLKSZ = 10, clipping the highest and lowest of ten 2-s sub-integrations) can attenuate any 4–15 s spike by an additional 0.05–0.44 mag; furthermore, host-galaxy dust extinction at z = 2.178 is uncorrected. During the same archival screen of TESS-overlapping Swift/SVOM bursts we also recovered GRB 250502A in Sector 91, which we omit from this claim because Jayaraman et al. already reported it in GCN 40459. Joint broadband modeling combining this TESS prompt fluence with the Fermi GBM / SVOM-ECLAIRs time-resolved gamma-ray light curve and Swift-XRT/VLT afterglow SED will decisively distinguish an internal-shock prompt optical flash from a magnetized reverse shock.
