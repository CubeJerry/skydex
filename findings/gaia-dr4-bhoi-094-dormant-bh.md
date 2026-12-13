---
id: gaia-dr4-bhoi-094-dormant-bh
name: Gaia-BHOI-094 in Ruprecht 79
short_description: A giant in a young star cluster orbiting something unseen of about 4 or more solar masses; black hole or impostor
subtitle: Gaia DR4 5308892530675338752 = TYC 8585-1045-1 · 186.2-day orbit · open cluster Ruprecht 79, 3.6–3.8 kpc · candidate dormant black hole with a live stripped-star alternative
claim: 'Gaia-BHOI-094, graded "uncertain" in the Gaia DR4 black-hole table, is a candidate dormant black hole: the A-type giant is a member of the open cluster Ruprecht 79, its 186.2-day orbit is confirmed by an archival 2023 VLT/GIRAFFE velocity and by a refit of the Gaia epoch data, and no hot or luminous companion is seen in UV, blue or He I light; but a weak ellipsoidal-like signal in Gaia photometry points to a low-mass (about 2–3 solar-mass) visible star, so an LB-1-like impostor (stripped donor plus a hidden rejuvenated B star) fits nearly as well (dark preferred by only Δχ² ≈ 3). If the companion is dark it weighs about 6–10 solar masses.'
claim_type: 'candidate: independent assessment of a published Gaia DR4 black-hole candidate (graded uncertain by the Gaia Collaboration)'
status: candidate
kind: black-hole-candidate (dormant, astrometric + spectroscopic binary)
moving: false
discoverer: Ashar Ahmed Fazal (@asharahmed1)
discovered_date: '2026-12-13'
viewer: data-plot
images:
  cutout: findings/assets/gaia-dr4-bhoi-094-dormant-bh/cutout.webp
  cutout_label: DECaPS2 colour image (DECam) from the Legacy Surveys viewer · N up, E left · BHOI-094 (G 11.7, saturated) at the centre, in the open cluster Ruprecht 79
  fov_arcsec: 60
  scale_label: 60″ across · 240 px of 0.25″ enlarged to 512 px
  survey: auto
coords:
  ra_deg: 145.192197
  dec_deg: -53.820405
  epoch_mjd: 51544.5
identifiers:
- Gaia-BHOI-094
- Gaia DR4 5308892530675338752
- Gaia DR3 5308892530675338752
- TYC 8585-1045-1
summary_rows:
- label: orbit
  value: P = 186.2 d, circular (e = 0.003), i ≈ 79°
  dim: Gaia DR4 AstroSpectroSB1; K = 58.2 ± 2.2 km/s; the Gaia epoch astrometry alone recovers P = 186.3 d
- label: unseen mass
  value: at least 4.0 M☉ for any visible-star mass
  dim: f(M)/sin³i = 4.00 M☉ from K and i (no distance needed)
- label: if dark
  value: about 6–10 M☉
  dim: 10.1 [9.3–11.2] for the cluster-age primary mass 5.9 M☉; 6.2 in the best joint dark model (primary ≈ 3 M☉)
- label: independent RV
  value: VLT/GIRAFFE 2023-12-09 = 73.6 km/s on the orbit
  dim: DR4 orbit predicts 73.8 (O−C −0.2 km/s), four years after the Gaia baseline
- label: cluster
  value: member of Ruprecht 79 (Hunt & Reffert 2023, P = 1.0)
  dim: binary γ 28.3 vs cluster 29.4–31.5 km/s · orbital distance 3.79 vs cluster 3.62 kpc
- label: the catch
  value: ellipsoidal-like signal 1.7–2.0 mmag at P/2
  dim: implies a 2–3 M☉ visible star; an LB-1-like impostor fits almost as well (Δχ² ≈ 3)
- label: decisive test
  value: one blue spectrum, S/N ≥ 100 (He I 4471), before June 2027
  dim: plus RVs near 2027-03-13 (−30 km/s) and 2027-12-18 (+86 km/s)
viewer_data:
  export_pill: 186-day orbit · ≥ 4 M☉ unseen · Ruprecht 79 member · impostor not excluded
  plot:
    mode: phase
    x_label: Orbital phase (Gaia DR4 orbit, P = 186.2 d)
    y_label: Radial velocity (km/s)
    legend_pos: bottom-right
    series:
    - label: 'Coeval luminous companion would need K = 81 km/s (excluded)'
      color: '#d9541e'
      style: line
      dashed: true
      points:
      - [0.0, -39.5]
      - [0.0125, -42.8]
      - [0.025, -45.6]
      - [0.0375, -48.0]
      - [0.05, -49.9]
      - [0.0625, -51.3]
      - [0.075, -52.2]
      - [0.0875, -52.7]
      - [0.1, -52.6]
      - [0.1125, -52.0]
      - [0.125, -50.9]
      - [0.1375, -49.3]
      - [0.15, -47.3]
      - [0.1625, -44.8]
      - [0.175, -41.8]
      - [0.1875, -38.4]
      - [0.2, -34.6]
      - [0.2125, -30.4]
      - [0.225, -25.8]
      - [0.2375, -20.9]
      - [0.25, -15.8]
      - [0.2625, -10.3]
      - [0.275, -4.6]
      - [0.2875, 1.3]
      - [0.3, 7.3]
      - [0.3125, 13.5]
      - [0.325, 19.8]
      - [0.3375, 26.1]
      - [0.35, 32.4]
      - [0.3625, 38.7]
      - [0.375, 44.9]
      - [0.3875, 51.1]
      - [0.4, 57.0]
      - [0.4125, 62.8]
      - [0.425, 68.4]
      - [0.4375, 73.8]
      - [0.45, 78.8]
      - [0.4625, 83.6]
      - [0.475, 88.0]
      - [0.4875, 92.0]
      - [0.5, 95.7]
      - [0.5125, 98.9]
      - [0.525, 101.8]
      - [0.5375, 104.1]
      - [0.55, 106.0]
      - [0.5625, 107.4]
      - [0.575, 108.4]
      - [0.5875, 108.8]
      - [0.6, 108.8]
      - [0.6125, 108.2]
      - [0.625, 107.2]
      - [0.6375, 105.7]
      - [0.65, 103.7]
      - [0.6625, 101.2]
      - [0.675, 98.3]
      - [0.6875, 95.0]
      - [0.7, 91.3]
      - [0.7125, 87.1]
      - [0.725, 82.6]
      - [0.7375, 77.8]
      - [0.75, 72.6]
      - [0.7625, 67.2]
      - [0.775, 61.5]
      - [0.7875, 55.7]
      - [0.8, 49.6]
      - [0.8125, 43.4]
      - [0.825, 37.1]
      - [0.8375, 30.8]
      - [0.85, 24.4]
      - [0.8625, 18.1]
      - [0.875, 11.8]
      - [0.8875, 5.6]
      - [0.9, -0.4]
      - [0.9125, -6.3]
      - [0.925, -11.9]
      - [0.9375, -17.3]
      - [0.95, -22.5]
      - [0.9625, -27.3]
      - [0.975, -31.7]
      - [0.9875, -35.8]
      - [1.0, -39.5]
    - label: 'Dark companion, from the photocentre orbit: K = 53.1 km/s'
      color: '#2563eb'
      style: line
      points:
      - [0.0, -16.3]
      - [0.0125, -18.5]
      - [0.025, -20.4]
      - [0.0375, -21.9]
      - [0.05, -23.2]
      - [0.0625, -24.1]
      - [0.075, -24.7]
      - [0.0875, -25.0]
      - [0.1, -24.9]
      - [0.1125, -24.5]
      - [0.125, -23.8]
      - [0.1375, -22.8]
      - [0.15, -21.4]
      - [0.1625, -19.8]
      - [0.175, -17.8]
      - [0.1875, -15.6]
      - [0.2, -13.1]
      - [0.2125, -10.3]
      - [0.225, -7.3]
      - [0.2375, -4.1]
      - [0.25, -0.7]
      - [0.2625, 2.9]
      - [0.275, 6.6]
      - [0.2875, 10.5]
      - [0.3, 14.5]
      - [0.3125, 18.6]
      - [0.325, 22.7]
      - [0.3375, 26.8]
      - [0.35, 31.0]
      - [0.3625, 35.1]
      - [0.375, 39.2]
      - [0.3875, 43.3]
      - [0.4, 47.2]
      - [0.4125, 51.0]
      - [0.425, 54.7]
      - [0.4375, 58.2]
      - [0.45, 61.5]
      - [0.4625, 64.7]
      - [0.475, 67.6]
      - [0.4875, 70.2]
      - [0.5, 72.6]
      - [0.5125, 74.8]
      - [0.525, 76.6]
      - [0.5375, 78.2]
      - [0.55, 79.4]
      - [0.5625, 80.3]
      - [0.575, 81.0]
      - [0.5875, 81.3]
      - [0.6, 81.2]
      - [0.6125, 80.9]
      - [0.625, 80.2]
      - [0.6375, 79.2]
      - [0.65, 77.9]
      - [0.6625, 76.3]
      - [0.675, 74.4]
      - [0.6875, 72.2]
      - [0.7, 69.7]
      - [0.7125, 67.0]
      - [0.725, 64.0]
      - [0.7375, 60.8]
      - [0.75, 57.5]
      - [0.7625, 53.9]
      - [0.775, 50.2]
      - [0.7875, 46.3]
      - [0.8, 42.3]
      - [0.8125, 38.2]
      - [0.825, 34.1]
      - [0.8375, 29.9]
      - [0.85, 25.7]
      - [0.8625, 21.6]
      - [0.875, 17.4]
      - [0.8875, 13.4]
      - [0.9, 9.4]
      - [0.9125, 5.5]
      - [0.925, 1.8]
      - [0.9375, -1.7]
      - [0.95, -5.1]
      - [0.9625, -8.3]
      - [0.975, -11.2]
      - [0.9875, -13.9]
      - [1.0, -16.3]
    - label: 'Gaia DR4 orbit: K = 58.2 km/s'
      color: '#94a3b8'
      style: line
      dashed: true
      points:
      - [0.0, -20.6]
      - [0.0125, -22.9]
      - [0.025, -25.0]
      - [0.0375, -26.7]
      - [0.05, -28.1]
      - [0.0625, -29.1]
      - [0.075, -29.7]
      - [0.0875, -30.0]
      - [0.1, -30.0]
      - [0.1125, -29.6]
      - [0.125, -28.8]
      - [0.1375, -27.7]
      - [0.15, -26.2]
      - [0.1625, -24.4]
      - [0.175, -22.2]
      - [0.1875, -19.8]
      - [0.2, -17.0]
      - [0.2125, -14.0]
      - [0.225, -10.7]
      - [0.2375, -7.2]
      - [0.25, -3.5]
      - [0.2625, 0.5]
      - [0.275, 4.6]
      - [0.2875, 8.8]
      - [0.3, 13.2]
      - [0.3125, 17.6]
      - [0.325, 22.1]
      - [0.3375, 26.7]
      - [0.35, 31.3]
      - [0.3625, 35.8]
      - [0.375, 40.3]
      - [0.3875, 44.7]
      - [0.4, 49.0]
      - [0.4125, 53.2]
      - [0.425, 57.2]
      - [0.4375, 61.1]
      - [0.45, 64.7]
      - [0.4625, 68.1]
      - [0.475, 71.3]
      - [0.4875, 74.2]
      - [0.5, 76.8]
      - [0.5125, 79.2]
      - [0.525, 81.2]
      - [0.5375, 82.9]
      - [0.55, 84.3]
      - [0.5625, 85.3]
      - [0.575, 86.0]
      - [0.5875, 86.3]
      - [0.6, 86.3]
      - [0.6125, 85.9]
      - [0.625, 85.1]
      - [0.6375, 84.1]
      - [0.65, 82.6]
      - [0.6625, 80.8]
      - [0.675, 78.8]
      - [0.6875, 76.4]
      - [0.7, 73.7]
      - [0.7125, 70.7]
      - [0.725, 67.4]
      - [0.7375, 63.9]
      - [0.75, 60.2]
      - [0.7625, 56.3]
      - [0.775, 52.2]
      - [0.7875, 48.0]
      - [0.8, 43.6]
      - [0.8125, 39.2]
      - [0.825, 34.7]
      - [0.8375, 30.1]
      - [0.85, 25.5]
      - [0.8625, 20.9]
      - [0.875, 16.4]
      - [0.8875, 12.0]
      - [0.9, 7.6]
      - [0.9125, 3.4]
      - [0.925, -0.7]
      - [0.9375, -4.6]
      - [0.95, -8.3]
      - [0.9625, -11.8]
      - [0.975, -15.0]
      - [0.9875, -17.9]
      - [1.0, -20.6]
    - label: 'Gaia DR4 RVS epochs (22), ± 1σ'
      color: '#111111'
      style: points
      points:
      - [0.8794, 15.16, 2.06]
      - [0.8792, 14.62, 1.62]
      - [0.2602, 0.28, 1.37]
      - [0.6008, 84.39, 1.85]
      - [0.1978, -17.95, 2.75]
      - [0.624, 86.67, 1.66]
      - [0.2211, -12.49, 2.51]
      - [0.5646, 87.86, 3.66]
      - [0.7877, 47.66, 1.65]
      - [0.4206, 55.44, 1.24]
      - [0.421, 55.87, 1.41]
      - [0.6458, 79.78, 2.64]
      - [0.9396, -5.11, 2.1]
      - [0.8159, 39.93, 1.72]
      - [0.9957, -20.92, 5.34]
      - [0.9602, -11.78, 1.99]
      - [0.501, 78.15, 1.16]
      - [0.5014, 75.22, 2.12]
      - [0.6446, 84.01, 1.8]
      - [0.5086, 78.13, 1.47]
      - [0.8384, 28.68, 1.43]
      - [0.0156, -22.78, 1.98]
    - label: 'VLT/GIRAFFE 2023-12-09, four years after Gaia'
      color: '#e11d48'
      style: points
      points:
      - [0.6994, 73.59, 0.35]
reproduce:
  command: python3 findings/code/gaia-dr4-bhoi-094-dormant-bh/recompute.py
  files:
  - path: findings/code/gaia-dr4-bhoi-094-dormant-bh/recompute.py
    label: Recomputes the mass functions, K_pred, R, the companion mass for each primary mass, the GIRAFFE O−C and the 2027 RV extremes (standard library only)
  - path: findings/code/gaia-dr4-bhoi-094-dormant-bh/dr4_orbits.csv
    label: Gaia DR4 bh_two_body_orbit rows (exact archive values) for BHOI-094 and BHOI-059
  - path: findings/code/gaia-dr4-bhoi-094-dormant-bh/rv_bhoi094.csv
    label: 22 valid Gaia DR4 RVS epoch velocities and the 2023-12-09 VLT/GIRAFFE velocity
  - path: findings/code/gaia-dr4-bhoi-094-dormant-bh/cluster_m1.csv
    label: Primary-mass estimates used (cluster age, single-star isochrone, ellipsoidal amplitude)
  - path: findings/code/gaia-dr4-bhoi-094-dormant-bh/README.md
    label: Data sources, column definitions and what the script does not redo
  repo: null
  data_inputs: 'Gaia DR4 (ESA archive TAP: bh_two_body_orbit, gaia_source, astrophysical parameters; Gaia@AIP TAP: rvs_epoch_parameters_single, vari_summary; DR4 bulk "Golden sample" epoch astrometry and photometry, range-read). ESO Science Archive ADP spectra of programme 112.25ES.001 (FLAMES-GIRAFFE HR15/HR18/HR21). Hunt & Reffert (2023) cluster catalogue. SkyMapper DR4, Swift/UVOT and XRT (HEASARC), eRASS1, TESS (MAST), PARSEC isochrones. DECaPS2 cutout from the Legacy Surveys viewer.'
credit:
  observed_by: 'ESA Gaia (DR4; DPAC); ESO VLT/FLAMES-GIRAFFE (programme 112.25ES.001, archival); SkyMapper DR4; Swift/UVOT and XRT; eROSITA (eRASS1); TESS; image: DECaPS2 (DECam)'
  measured_by: Ashar Ahmed Fazal, with Claude (Anthropic) as AI research assistant
  found_by: 'Candidate listed (confidence grade "uncertain") by the Gaia Collaboration (Mazeh et al. 2026, arXiv:2612.04279); its RVS orbit was checked by An et al. (arXiv:2612.09953). Cluster mass, GIRAFFE velocity, epoch-data refit, luminous-companion and impostor tests: Ashar Ahmed Fazal (@asharahmed1; X: x.com/asharahmedpy)'
data:
  survey: Gaia DR4 orbits, epoch astrometry, RVS epochs and epoch photometry; ESO archive; SkyMapper; Swift; eROSITA; TESS
  release: Gaia DR4 (December 2026); public archives read 2026-12-13
  usage_rules: Public archive data. Acknowledge ESA/Gaia/DPAC, ESO (programme 112.25ES.001), SkyMapper, Swift/HEASARC, eROSITA, TESS/MAST and DECaPS2 / the Legacy Surveys viewer.
known_check:
  date: '2026-12-13'
  sources:
  - 'Gaia DR4 bh_two_body_orbit: listed as Gaia-BHOI-094, confidence_level = 2 ("uncertain"), AstroSpectroSB1 solution. This entry is an assessment of that published candidate, not a new detection'
  - 'An et al. (arXiv:2612.09953): RVS orbit listed as consistent; no black-hole claim. Qi et al. (arXiv:2612.09854): not among their LAMOST targets'
  - 'arXiv full text of 22 Gaia DR4 black-hole / compact-companion papers dated 2–11 December 2026 (including 2612.13669, 2612.10109, 2612.15890, 2612.15148, 2612.16140, 2612.16695), searched for the source id, BHOI number, TYC name and coordinates: no claim. The GAMS DR4 catalogue (arXiv:2612.15890) carries it as an ordinary row without comment'
  - 'SIMBAD (CfA mirror): TYC 8585-1045-1, only cluster-membership and uvbyβ catalogue references'
  - 'Skydex: repository commit 5cd9269a (2026-12-13): no shared identifier and no finding within 10′. Gaia-BHOI-059 has its own page (gaia-bhoi-059-probable-black-hole, by Varun Mathur)'
  - 'Skydex checker scripts/check_finding.py (commit 5cd9269a), run 2026-12-13: exit 0. Internal dedup CLEAR; SIMBAD and Gaia DR3 HOST_CATALOGUED (the star itself); Gaia DR4 BH table and NSS MATCH_FOUND (the published Gaia-BHOI-094 orbit this entry assesses); literature MATCH_FOUND = An et al. (arXiv:2612.09953), already credited; NED MATCH_FOUND = the WISE point source of the star itself with no object type; VSX, ZTF/ALeRCE, NASA Exoplanet Archive CLEAR; Gaia DR4 exoplanet table UNAVAILABLE (timeout)'
  - 'NOT REACHED: ATel (site did not respond), ADS (needs a token). RNAAS checked through an IOPscience search: no DR4 black-hole note on this star'
  result: 'A published Gaia DR4 candidate graded "uncertain". No paper or page found claims it as a black hole or as an impostor. What is new here: the cluster membership and cluster-based mass, the archival GIRAFFE velocity, the independent refit of the epoch data, the UV/He I/luminous-companion limits, and the ellipsoidal-like signal that keeps the impostor alive.'
reported_to: not yet
---

A **candidate**, and an honestly two-sided one. The unseen companion is massive and dark in every band checked so far, but one photometric signal fits an impostor almost as well as a black hole. A single blue spectrum should decide it.

## Evidence

**The orbit is real.** The Gaia Collaboration (Mazeh et al. 2026) published the combined astrometric and spectroscopic orbit: P = 186.23 d, e = 0.003, i = 79.5°, K = 58.2 ± 2.2 km/s. They graded it "uncertain" under their selection rules. Three independent checks agree with it:

- The 22 valid Gaia DR4 RVS epoch velocities, fitted alone, recover P = 186.2 d, e ≈ 0 and K = 58.1 km/s (χ² = 8.4 for 22 epochs against the DR4 orbit). These epochs also went into the DR4 solution, so this is a consistency check, not new data.
- An archival VLT/FLAMES-GIRAFFE spectrum from 2023-12-09 (ESO programme 112.25ES.001, a Cepheid-reddening programme that happened to cover Ruprecht 79) gives RV = 73.59 km/s from 12 lines (scatter 0.35, statistical 0.1). The DR4 orbit predicts 73.8 km/s, so O−C = −0.2 km/s, four years after the Gaia baseline ended. This is the one truly independent velocity.
- A blind period search on the raw Gaia DR4 epoch astrometry (108 transits, from the bulk "Golden sample" files) finds P = 186.3 d. A joint refit of epoch astrometry and velocities gives i = 78.5°, e = 0.003.

**The companion is heavy.** From K and i alone, without a distance, f(M)/sin³i = 4.00 M☉. That is the companion's minimum mass even if the visible star weighed nothing.

**Cluster membership.** BHOI-094 is a member of the open cluster Ruprecht 79 (Hunt & Reffert 2023, membership probability 1.0; also Cantat-Gaudin et al. 2020). The binary's systemic velocity (28.3 km/s) matches the cluster's (29.4 ± 0.2 km/s from five DR4 members; 31.5 ± 2.3 Hunt & Reffert; 29.7 ± 0.3 Dias et al. 2021). Its peculiar motion relative to 141 members is 1.2 km/s. The orbital-parallax distance (3.79 kpc) matches the cluster's 3.62 kpc. The cluster age, log t = 7.85 [7.63–8.03], gives a primary mass of 5.9 [4.8–7.5] M☉ for a post-main-sequence star at this temperature. With that primary mass the companion is 10.1 [9.3–11.2] M☉.

**No luminous companion of the ordinary kind.** If the companion were a normal star (or pair) sharing the cluster's age, it would add light, shrink the photocentre orbit and push R = K_RV/K_pred well above 1. Here K_pred = 53.1 km/s is the dark-companion amplitude from the photocentre orbit.
- Measured R = 1.10 [1.03–1.17] from the DR4 values, and 1.12 [1.10–1.15] from the joint refit (2σ 1.05–1.20). The least-luminous coeval pair needs R ≈ 1.52, which the joint fit rejects (Δχ² = 30).
- SkyMapper u: Δu = −0.18 ± 0.13 mag, where that pair predicts −0.69.
- Swift/UVOT uvm2 (3.0 ks, 2022–23) detects the star at 17.06 ± 0.02. Calibrated against about 600 field stars in the same images, it sits on the single-star locus (excess +0.05 ± 0.44 mag).
- The GIRAFFE lines are single and narrow (v sin i ≲ 15 km/s). He I 6678 Å is absent (EW 18 ± 25 mÅ, against about 100 mÅ for the coeval pair).
- A coeval (non-rejuvenated) accretor is excluded in the combined fit (χ² ≥ 32, against 10.7 for the dark model).

**The catch: an ellipsoidal-like signal.** Gaia DR4 epoch photometry (about 100 transits) shows a brightness modulation at half the orbital period, with a semi-amplitude of 1.7–2.0 mmag in G and RP.
- In RP it is stronger than at every one of 1,500–2,000 trial periods. In G the false-alarm probability is about 0.02 once a slow trend is allowed.
- The brightness maxima fall at quadrature, as tidal distortion predicts (30–36° against 33°). A blind periodogram peaks at 93 d.
- A dark companion with the cluster primary mass (5.9 M☉) predicts only about 0.5 mmag. The observed amplitude implies a visible star of 2.2 [1.5–3.2] M☉, or 2.8 [1.9–4.0] M☉ when the spectroscopic log g is included. That is in about 2.5σ tension with the cluster-age mass.
- A light visible star of this kind is what an LB-1-like impostor looks like: a bloated, stripped low-mass donor orbiting a mass-gaining B star. Such an accretor is "rejuvenated", so it is much fainter than a coeval star of its mass.

**Putting every observable together** (R, SkyMapper u and v, He I, the ellipsoidal amplitude, log g, uvm2):
- The best dark-companion model has a visible star of about 3 M☉ and a 6.2 M☉ companion (χ² = 10.7).
- The best LB-1-type impostor has a 1.5–2 M☉ stripped donor plus a near-zero-age 6.2–6.8 M☉ B star carrying 10–12% of the G light (χ² = 13.3, or 14.0 with the UV point).
- **The dark companion is preferred by only Δχ² ≈ 3 (about 1.7σ).** The impostor is disfavoured, not excluded.

**Other searches came up empty.** There is no X-ray source in eRASS1 or in a 2.9 ks Swift XRT pointing (L_X ≲ 1–2 × 10³² erg/s at 3.6 kpc) and no radio source (SUMSS and others). TESS (8 sectors) and Gaia photometry show no eclipse, and none is expected for this geometry. There are no bright neighbours: G 17.9 at 7.7″, G 20.8 at 5.1″, and the Gaia blend flags are 0.

## Measured

| Quantity | Value | Source |
|---|---|---|
| Position (ICRS, J2000) | 145.192197°, −53.820405° (09h40m46.1s, −53°49′13″) | SIMBAD / Gaia |
| G, BP−RP | 11.72, 1.24 | Gaia DR4 |
| Orbit | P 186.234 ± 0.089 d, e 0.003 ± 0.010, i 79.5 ± 2.8°, a0 0.244 ± 0.010 mas | Gaia DR4 bh_two_body_orbit |
| K, γ | 58.2 ± 2.2 km/s, 28.3 km/s | Gaia DR4 |
| Parallax | 0.2037 ± 0.0072 mas (bias-corrected 0.2639 mas, 3.79 kpc) | Gaia DR4 orbit solution |
| Mass functions | spectroscopic f(M) 3.80 M☉ (f/sin³i 4.00); astrometric f_a 3.046 M☉ | recomputed, equal to DR4 |
| RVS epochs | 22 valid, 2014-11 to 2020-01, RV −22.8 to +87.9 km/s | Gaia DR4 (Gaia@AIP) |
| GIRAFFE RV | 73.59 km/s (MJD 60287.275), line scatter 0.35 km/s | ESO ADP, HR15/HR18/HR21 |
| Primary | A-type post-main-sequence giant, T_eff ≈ 8.7 kK, log g 2.57 ± 0.14 | Gaia DR4 ESP-HS |
| R = K/K_pred | 1.10 [1.03–1.17] (DR4); 1.12 [1.10–1.15] (joint refit); 1.15 at the cluster distance | this work |
| Ellipsoidal-like signal | 1.7–2.0 mmag at P/2, maximum at quadrature | Gaia DR4 epoch photometry |
| UV | uvm2 17.06 ± 0.02 (excess +0.05 ± 0.44); SkyMapper Δu −0.18 ± 0.13 | Swift/UVOT; SkyMapper DR4 |
| He I 6678 | 18 ± 25 mÅ | GIRAFFE HR18 |
| Cluster | Ruprecht 79, log t 7.85 [7.63–8.03], 3.62 kpc, RV 29.4 ± 0.2 km/s | Hunt & Reffert 2023; DR4 members |

## Inferred

- **Companion mass if dark: about 6–10 M☉.** It is 10.1 [9.3–11.2] M☉ for the cluster-age primary (5.9 [4.8–7.5] M☉), 9.6 for the single-star isochrone primary (5.2 M☉) and 6.2 in the best joint model (primary ≈ 3 M☉). All of these are above any neutron-star mass. The range is driven by the primary mass, which the cluster age and the ellipsoidal signal disagree on.
- **Primary mass** is the weak link. The cluster isochrone assumes a single star evolving normally. The ellipsoidal amplitude assumes the modulation is tidal and that the Roche geometry is standard. The gravity mass, 4.3 [2.7–6.7] M☉, sits between the two.
- **No natal kick:** the near-zero eccentricity and the 1.2 km/s peculiar motion mean the companion lost ≲0.3 M☉ at collapse, if it is a black hole. The same would be true of an impostor, so this does not discriminate.

## Confidence

- That the orbit and the ≥ 4 M☉ unseen mass are real: high (three checks, one fully independent). Judgment.
- That the companion is a black hole rather than an LB-1-like impostor: **modestly favoured, not established**. The Δχ² ≈ 3 comes from a computed fit, but turning it into a probability needs priors on both populations, which I do not have. Treat "candidate" literally.

## Left out

- The DR4 XP and RVS mean spectra were retrieved but not analysed. The RVS range has no He I line.
- The N I 8680–8719 Å equivalent widths from GIRAFFE (190–305 mÅ) could test for CNO-processed (stripped) material. That needs NLTE synthesis, which was not done.
- A 2.7 c/d TESS signal of 1–2 ppt is probably contamination in the cluster field. It is not interpreted.
- ASAS-SN photometry was not used: the 15″ pixels blend the cluster core.
- No ground velocity other than the single GIRAFFE epoch exists in the public archives checked (ESO, CADC, KOA, SDSS/APOGEE, GALAH, RAVE, Gaia-ESO, LAMOST).

## Open questions

- **Blue spectrum (3700–4500 Å, S/N ≥ 100), before the field sets in June 2027.** A rejuvenated B-star accretor carrying about 10% of the light would show He I 4471 Å next to Mg II 4481 Å. A stripped donor would also show a CNO-processed (N-rich, C-poor) pattern. This is the decisive test.
- **6–8 velocities at R ≥ 15 000 (FEROS, CHIRON, HRS, GIRAFFE class), January–June 2027, plus one in December.** The DR4 orbit predicts −30 km/s on **2027-03-13** and +86 km/s on **2027-12-18** (also +86 on 2027-06-15 and −30 on 2027-09-16, when the field is poorly placed). These confirm K independently of Gaia.
- Spectral disentangling of a high-S/N series would look directly for the hidden star.
- Better photometry (TESS with a careful aperture, or ground mmag photometry) would confirm or kill the P/2 signal. That one signal carries most of the impostor case.

## Second candidate (credited to its own page): Gaia-BHOI-059

Gaia-BHOI-059 (TYC 4602-169-1) already has its own Skydex page, [gaia-bhoi-059-probable-black-hole](https://skydex.org/gaia-bhoi-059-probable-black-hole) by Varun Mathur. My independent checks of it are posted there as a follow-up. In short, the Gaia DR4 epoch astrometry refits to the published orbit, and the HERMES velocities give R ≈ 0.93. On the public data it is the stronger of the two.

## Reproduce

`python3 findings/code/gaia-dr4-bhoi-094-dormant-bh/recompute.py` (Python 3, standard library) reads the attached tables. It prints the mass functions, K_pred, R with a Monte Carlo range, the companion mass for each primary mass, the χ² of the RVS epochs, the GIRAFFE O−C and the 2027 velocity extremes quoted above. The epoch-astrometry refit, the ellipsoidal analysis, the UVOT calibration and the impostor grid were run with larger local scripts on public data that are not in this repository. Their inputs are named under `data_inputs`.

## Corrections

None yet.
