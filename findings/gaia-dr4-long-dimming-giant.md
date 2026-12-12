---
id: gaia-dr4-long-dimming-giant
name: The Long Dimming of a Red Giant
short_description: A distant red giant that was dim by two magnitudes in every colour for years, then returned to full light by 2019
subtitle: Gaia DR4 5834715721684869120 · G 17.3 → 15.2 between 2015 and 2019, colourless · dim since at least 2010 in the infrared · candidate long-duration dimming event
claim: Gaia DR4 5834715721684869120, a red giant about 4–5 kpc away, was 2.1 mag fainter than normal in 2014–2015, recovered without any change of colour by 2019 and has stayed bright since; infrared data suggest it was already dim in early 2010, so this is a candidate long-duration dimming event lasting at least nine years, of which only the way out was observed, and whose cause (a companion's disc crossing the star, or the star's own circumbinary dust) is not established. Gaia DR4 itself flags the source as variable without a secure class.
claim_type: 'candidate: new characterisation of a star that Gaia DR4 flags as variable (no prior report found)'
status: candidate
kind: variable-star candidate (long-duration dimming of a giant)
moving: false
discoverer: Ashar Ahmed Fazal (@asharahmed1)
discovered_date: '2026-12-11'
viewer: data-plot
images:
  cutout: findings/assets/gaia-dr4-long-dimming-giant/cutout.webp
  cutout_label: DECaPS2 colour image (DECam, taken while the star was bright again) from the Legacy Surveys viewer · N up, E left · the star is at the centre
  fov_arcsec: 40
  scale_label: 40″ across · 200 px of 0.2″ enlarged to 512 px
  survey: auto
  blink_surveys: []
coords:
  ra_deg: 241.08788
  dec_deg: -59.32328
  epoch_mjd: 57204.0
identifiers:
- Gaia DR4 5834715721684869120
- Gaia DR3 5834715721684869120
- 2MASS J16042110-5919237
- CWISE J160421.11-591923.7
- SMSS J160421.10-591923.7
summary_rows:
- label: optical recovery
  value: Gaia G 17.34 → 15.23 (2.1 mag) from 2015.0 to 2019.8
  dim: '78 Gaia transits · near minimum in 2014.6–2015.3, fast rise through 2015–16, slow to 2019 · SkyMapper: still bright in 2021'
- label: colour
  value: 'none: d(BP−RP)/dG = -0.01 ± 0.01 over 2.1 mag'
  dim: SkyMapper same-night depths g 1.9, r 2.0, i 2.1, z 2.1 mag · dust that reddens like interstellar dust is excluded
- label: how long
  value: 'dim in early 2010 (infrared), fully out by 2019: at least nine years'
  dim: unWISE W1 13.22 (2010.17) and 13.59 (2014.18) against a 2010–2018 mean of 12.63 · the 2010 point rests on blended infrared photometry · bright in 2000 (2MASS, inferred)
- label: the star
  value: red giant, about 5050 K, 4.2 kpc (Gaia DR4 parameters)
  dim: parallax 0.18 ± 0.03 mas · RUWE 1.05, no orbit solution · Galactic latitude −5.1° · neighbours 4.1″ and 5.5″ away constant to 0.02 and 0.04 mag
- label: warm dust
  value: W1−W2 = 1.06 (CatWISE)
  dim: dust at several hundred kelvin in the system; the two stars nearby have W1−W2 ≈ −0.1
- label: two readings
  value: a companion's disc crossing the giant, or the giant's own circumbinary dust
  dim: about 50% (judgment) that it is one of these two uncommon classes; a spectrum is needed
- label: known?
  value: 'Gaia DR4: flagged VARIABLE, best class ''R CrB'' at 0.20 · not in VSX, SIMBAD, TNS or the Gaia alerts'
  dim: checked 2026-12-11 UTC; see known check
viewer_data:
  export_pill: 2.1 mag colourless recovery · dim ≥ 9 years · Gaia + SkyMapper + WISE
  plot:
    mode: timeseries
    x_label: Year
    y_label: Magnitude (each band on its own zero point)
    invert_y: true
    legend_pos: bottom-right
    series:
    - label: Gaia G, 78 transits
      color: '#2563eb'
      style: points
      points:
      - [2015.024, 17.247]
      - [2015.024, 17.258]
      - [2015.159, 17.336]
      - [2015.16, 17.344]
      - [2015.252, 17.236]
      - [2015.252, 17.241]
      - [2015.309, 17.231]
      - [2015.309, 17.22]
      - [2015.309, 17.22]
      - [2015.497, 17.055]
      - [2015.497, 17.042]
      - [2015.497, 17.05]
      - [2015.498, 17.044]
      - [2015.498, 17.045]
      - [2015.498, 17.04]
      - [2015.529, 17.009]
      - [2015.529, 17.018]
      - [2015.53, 17.018]
      - [2015.53, 17.008]
      - [2015.53, 17.019]
      - [2015.647, 16.869]
      - [2015.647, 16.858]
      - [2015.743, 16.771]
      - [2015.792, 16.731]
      - [2016.049, 16.294]
      - [2016.095, 16.203]
      - [2016.095, 16.197]
      - [2016.189, 16.083]
      - [2016.298, 15.915]
      - [2016.299, 15.909]
      - [2016.299, 15.905]
      - [2016.3, 15.906]
      - [2016.335, 15.985]
      - [2016.335, 15.985]
      - [2016.335, 15.986]
      - [2016.336, 15.985]
      - [2016.337, 15.987]
      - [2016.524, 16.006]
      - [2016.524, 16.012]
      - [2016.58, 15.921]
      - [2016.58, 15.588]
      - [2016.781, 15.88]
      - [2016.781, 15.812]
      - [2016.818, 15.951]
      - [2016.818, 15.953]
      - [2017.075, 15.82]
      - [2017.132, 15.833]
      - [2017.132, 15.833]
      - [2017.219, 15.749]
      - [2017.553, 15.7]
      - [2017.553, 15.698]
      - [2017.554, 15.74]
      - [2017.624, 15.861]
      - [2017.82, 15.646]
      - [2017.82, 15.644]
      - [2017.821, 15.641]
      - [2017.841, 15.566]
      - [2017.841, 15.566]
      - [2018.102, 15.675]
      - [2018.171, 15.696]
      - [2018.249, 15.636]
      - [2018.585, 15.53]
      - [2018.664, 15.465]
      - [2018.737, 15.348]
      - [2019.002, 15.248]
      - [2019.002, 15.251]
      - [2019.002, 15.25]
      - [2019.019, 15.254]
      - [2019.019, 15.253]
      - [2019.02, 15.253]
      - [2019.02, 15.251]
      - [2019.131, 15.297]
      - [2019.21, 15.252]
      - [2019.21, 15.252]
      - [2019.723, 15.275]
      - [2019.723, 15.273]
      - [2019.792, 15.233]
      - [2019.792, 15.233]
    - label: SkyMapper g ± 1σ
      color: '#0e9f6e'
      style: points
      points:
      - [2015.237, 17.808, 0.204]
      - [2016.244, 16.782, 0.04]
      - [2018.328, 16.25, 0.021]
      - [2019.253, 15.91, 0.024]
      - [2019.256, 15.917, 0.017]
      - [2019.258, 15.939, 0.029]
      - [2020.375, 16.087, 0.023]
      - [2021.312, 16.198, 0.028]
    - label: SkyMapper r ± 1σ
      color: '#d9541e'
      style: points
      points:
      - [2014.601, 17.634, 0.142]
      - [2015.237, 17.188, 0.114]
      - [2016.244, 15.992, 0.044]
      - [2018.328, 15.512, 0.046]
      - [2019.253, 15.181, 0.022]
      - [2019.256, 15.188, 0.021]
      - [2019.258, 15.201, 0.018]
      - [2020.375, 15.35, 0.014]
      - [2021.312, 15.384, 0.036]
    - label: SkyMapper z ± 1σ
      color: '#7c3aed'
      style: points
      points:
      - [2014.587, 16.67, 0.099]
      - [2015.237, 16.424, 0.028]
      - [2016.244, 15.142, 0.016]
      - [2017.205, 14.816, 0.034]
      - [2018.328, 14.544, 0.025]
      - [2019.253, 14.305, 0.014]
      - [2019.262, 14.346, 0.015]
      - [2019.466, 14.345, 0.039]
      - [2019.617, 14.37, 0.015]
      - [2021.312, 14.425, 0.031]
      - [2021.484, 14.365, 0.008]
      - [2021.708, 14.319, 0.018]
    - label: unWISE W1 (3.4 µm), blended; its 2010–2018 mean is 12.63, so these are faint-state points
      color: '#111111'
      style: points
      points:
      - [2010.17, 13.218, 0.006]
      - [2014.175, 13.588, 0.01]
    - label: 2MASS J, 2000-02-23 ± 1σ
      color: '#b45309'
      style: points
      points:
      - [2000.146, 13.423, 0.031]
reproduce:
  command: python3 findings/code/gaia-dr4-long-dimming-giant/recompute.py
  files:
  - path: findings/code/gaia-dr4-long-dimming-giant/recompute.py
    label: Recomputes the amplitude, the colour slope, the neighbours' scatter and the SkyMapper depths (standard library only)
  - path: findings/code/gaia-dr4-long-dimming-giant/gaia_epoch_photometry.csv
    label: 'Gaia DR4 epoch photometry of the star: 78 transits, G, BP, RP'
  - path: findings/code/gaia-dr4-long-dimming-giant/gaia_neighbours.csv
    label: Gaia G of the two neighbours 4.1″ and 5.5″ away on the same transits
  - path: findings/code/gaia-dr4-long-dimming-giant/skymapper_epochs.csv
    label: SkyMapper DR4 single-image photometry, 2014–2021 (u, v, g, r, i, z)
  - path: findings/code/gaia-dr4-long-dimming-giant/other_epochs.csv
    label: 2MASS (2000), time-domain unWISE W1 (2010, 2014), CatWISE means
  - path: findings/code/gaia-dr4-long-dimming-giant/known_check_log.csv
    label: 'Known-object look-ups with status: today''s (with test queries) and the first run''s'
  - path: findings/code/gaia-dr4-long-dimming-giant/README.md
    label: Data sources and column definitions
  repo: null
  data_inputs: 'ESA Gaia archive, Gaia DR4: gaia_source, epoch photometry and variability tables for source 5834715721684869120 and two neighbours; all_source_photometry for the selection. SkyMapper DR4 (dr4.photometry joined to dr4.images, 3.6″ cone). 2MASS PSC, CatWISE2020 and the unWISE time-domain catalogue at the position. DECaPS2 cutout from the Legacy Surveys viewer.'
credit:
  observed_by: 'ESA Gaia (DR4; DPAC); SkyMapper Southern Survey DR4; 2MASS; NASA WISE/NEOWISE (CatWISE2020 and the unWISE time-domain catalogue); image: DECaPS2 (DECam)'
  measured_by: Ashar Ahmed Fazal, with Claude (Anthropic) as AI research assistant
  found_by: "Ashar Ahmed Fazal (@asharahmed1; X: x.com/asharahmedpy)"
data:
  survey: Gaia DR4 epoch photometry; SkyMapper DR4; 2MASS; CatWISE2020 and unWISE time-domain catalogue
  release: Public archives read on 2026-12-11
  usage_rules: Public archive data. Acknowledge ESA/Gaia/DPAC, SkyMapper, 2MASS, WISE/NEOWISE and DECaPS2 / the Legacy Surveys viewer for the cutout.
known_check:
  date: '2026-12-11'
  sources:
  - 'AAVSO VSX, its own API (2′ cone) and the VizieR copy (30″), 2026-12-11 23:27 UTC: REACHED both; nothing within 30″; nearest VSX object 54.8″ away (a different Gaia DR3 eclipsing binary); test queries returned ASASSN-V J091307.01-703148.3'
  - 'SIMBAD TAP (CfA mirror), 30″: REACHED; no object within 30″; test query returned SN 2018kxz'
  - 'ZTF alerts through ALeRCE, 15″: REACHED, none (ZTF does not observe this far south, so this is not a test)'
  - 'Transient Name Server, public position search, 30″, 23:28 UTC: REACHED, no object; test queries for a known object returned it (2 of 2); first run (2026-12-11, 60″): no object'
  - 'Gaia DR4 science alerts: the archive query FAILED on 2026-12-11 (HTTP 400, twice); the copy of the DR4 alerts table held locally (10,856 alerts) has no alert for this source_id and none within 20′'
  - 'Gaia DR4 variability tables (2026-12-11): REACHED: phot_variable_flag VARIABLE; one row in the classifier table (highest score ''R CrB'', 0.20) and one in the unsupervised table; no row in the long-period-variable, eclipsing-binary, young-star, microlensing, rotation, short-timescale, flare, planetary-transit or compact-companion tables. vari_summary: FAILED (HTTP 408)'
  - 'Not covered or no entry (2026-12-11): VVV, VPHAS+, GLIMPSE, APASS, Pan-STARRS, ZTF. NOT SEARCHED: ASAS-SN, OGLE, DECam single epochs, the literature beyond the checker''s exact-designation query'
  - 'Skydex: 432 findings at repository commit 95cd53f (2026-12-11T21:53:29Z): no shared identifier, no finding within 60″; other long-dimming entries exist for different stars'
  - 'Skydex checker scripts/check_finding.py (same commit), run 2026-12-11 23:33 UTC, no hard failure. Internal skydex dedup: CLEAR; SIMBAD (host / object class): CLEAR; Gaia DR3 (all-sky star / blend): HOST_CATALOGUED (Gaia DR3 5834715721684869120 (G=16.56) @ 0.0"); Gaia DR3 & DR4 NSS orbits: CLEAR; AAVSO VSX (variable stars): CLEAR; ALeRCE / ZTF (transients/alerts): CLEAR; NED (extragalactic / lenses / AGN): MATCH_FOUND (2MASS J16042110-5919237 (Extragalactic) @ 0.1"); Literature (OpenAlex / arXiv): CLEAR. NED''s entry at 0.1″ is the 2MASS point source itself, with no object type (NED position query, 2026-12-11 23:33 UTC: REACHED), not a galaxy identification'
  result: 'No catalogue or registry that was reached lists this star as a known variable of any named type, and no report of its dimming was found. It is not unknown as a variable: Gaia DR4 flags it VARIABLE and its classifier''s best guess is R CrB at a score of 0.20. What is offered here is the multi-survey light curve, the absence of colour change, the infrared evidence that the dimming was already under way in 2010, and the two candidate readings. ASAS-SN, OGLE and the journal literature were not searched; a failed look-up is recorded as failed, never as a non-match.'
reported_to: not yet
---

A **candidate**. One star, seen recovering from a deep, colourless dimming; the start of the dimming was not observed and there is no spectrum.

## Evidence

**How it was found.** A search of Gaia DR4's per-source photometric statistics (`gaiadr4.all_source_photometry`) for large, smooth, one-way brightness changes: bright state G < 17, 5th-to-95th percentile range of at least 2 mag, Abbe value below 0.2, at least 200 CCD observations. In the 296 sky tiles scanned near the Galactic plane, 2,316 sources passed, among them 49 published Gaia alerts; of ten known slow rises and fades used as a test, six pass the thresholds (the other four change by less than 2 mag or never get brighter than G 17). After removing long-period variables, eclipsing binaries, blended sources and anything with a SIMBAD object within 3″, 234 remained; this star was the clearest one-way rise among those examined.

**It is the star, not a neighbour or an artefact.** All 79 Gaia on-board detections lie within 0.04″ of the catalogue position at every brightness. The two Gaia sources 4.1″ and 5.5″ away, measured on the same transits, are constant (rms 0.02 and 0.04 mag). RUWE is 1.05 and Gaia has no orbit solution. A second telescope saw the same thing: SkyMapper measured the star about 2 mag fainter in 2014–2015 than in 2018–2021 in every filter.

**The light curve.** Gaia G was 17.24–17.34 from 2015.02 to 2015.25, rose quickly through 2015–2016 (15.9 by 2016.3, 15.6 by 2016.6), then slowly, reaching 15.23 in 2019. SkyMapper has it near minimum in August 2014 (r 17.63 ± 0.14, z 16.67 ± 0.10) and March 2015, and at a steady bright level from 2018 to September 2021 (z 14.30–14.43).

**No colour change.** Across the whole 2.1 mag, d(BP−RP)/dG = -0.008 ± 0.013 (66 transits with both colours). SkyMapper, comparing the nights of 2015-03-28 and 2019-04-03: g 1.90 ± 0.21, r 2.01 ± 0.12, i 2.08 ± 0.02, z 2.12 ± 0.03 mag. Ordinary small-grain dust would dim the blue far more than the red; whatever hid the star was opaque or made of large grains.

**Earlier than Gaia.** The time-domain unWISE catalogue has the star at W1 = 13.22 in 2010.17 and 13.59 in 2014.17, while CatWISE's mean over 2010–2018 is 12.63; the later epochs must therefore be brighter than 12.6, and the star was already well below its bright level in early 2010. 2MASS (2000-02-23) has J = 13.42, H = 12.72, Ks = 12.49, which fits the bright state for a giant of this colour (an inference: there is no modern J measurement to compare with).

**Weak points.** (1) No control sample or false-alarm rate applies to a single hand-picked object; the argument rests on two telescopes and constant neighbours. (2) The infrared photometry is blended: a star about ten times brighter at 3.4 µm lies 8.7″ away, and unWISE assigns the target only 46% and 33% of the flux in its own pixels at the two epochs. The statement "dim since 2010" depends on that deblending being consistent; without it the observed event is the 2014.6–2019 recovery alone. (3) Only two unWISE epochs were retrieved. (4) Gaia transits carry no error bars in the table used.

## Measured

| Quantity | Value | Source |
|---|---|---|
| Position (ICRS) | 241.08788°, −59.32328° (16h04m21.1s, −59°19′24″); l = 325.39°, b = −5.15° | Gaia DR4 |
| Gaia G, faintest and brightest | 17.34 (2015.2) and 15.23 (2019.6–2019.8) | 78 transits, 2015.02–2019.79 |
| Colour slope | d(BP−RP)/dG = -0.008 ± 0.013; mean BP−RP 1.64 | Gaia epoch photometry |
| SkyMapper 2014-08 | r 17.63 ± 0.14, i 16.86 ± 0.15 and 17.05 ± 0.14, z 16.67 ± 0.10 | DR4 single images |
| SkyMapper 2015-03-28 | g 17.81 ± 0.20, r 17.19 ± 0.11, i 16.70 ± 0.02, z 16.42 ± 0.03 | |
| SkyMapper 2019-04-03 | g 15.91 ± 0.02, r 15.18 ± 0.02, i 14.62 ± 0.01, z 14.30 ± 0.01 | |
| SkyMapper 2021 | g 16.20 ± 0.03, r 15.38 ± 0.04, i 14.66–14.79, z 14.32–14.43 | last images 2021-09 |
| unWISE W1 | 13.22 (2010.17), 13.59 (2014.17) | time-domain catalogue, blended |
| CatWISE2020 | W1 = 12.634 ± 0.015, W2 = 11.577 ± 0.009 (means 2010–2018) | W1−W2 = 1.06 |
| 2MASS | J 13.423 ± 0.031, H 12.723 ± 0.031, Ks 12.490 ± 0.024 | 2000-02-23 |
| Parallax, proper motion | 0.185 ± 0.030 mas; −3.57, −5.86 mas/yr | Gaia DR4 |
| Radial velocity | −92 ± 13 km/s | Gaia DR4 |
| Neighbours | G 18.45 (rms 0.021, 79 transits) at 4.1″; G 19.46 (rms 0.037, 67 transits) at 5.5″ | Gaia DR4 |

SkyMapper g and r in 2021 are 0.2–0.3 mag fainter than in 2019 while i and z are within 0.1 mag; whether that is a real small change was not examined.

## Inferred

- **The star is a red giant**: Gaia DR4 gives 5050 K, log g 3.2, [M/H] −0.3, distance 4.2 kpc (5.2 kpc from the parallax alone), E(BP−RP) 0.54, hence M_G about +1 when bright. These are catalogue values derived from mean photometry of a star that varied by 2 mag, so they are less secure than they look.
- **Not an R CrB star** (the Gaia classifier's weak best guess): such a star would be about four magnitudes more luminous, and its dimmings redden.
- **Duration of at least nine years** assumes the 2010 infrared point is right and that the star was continuously dim between 2010 and 2014. Nothing measures when the dimming began; 2MASS says only that the star was bright in 2000, and that too is an inference from its colours.
- **The infrared was down as well**, by about 1.3 mag at 3.4 µm, if the bright-state W1 is near 12.3. That value is itself deduced from the CatWISE mean.
- **Warm dust:** W1−W2 = 1.06 means emission from dust at several hundred kelvin. Blending with the neighbours cannot produce it, since their W1−W2 is about −0.1.
- **Two readings.** (i) A disc around an unseen companion passed in front of the giant, as in ε Aurigae (whose disc also glows in the infrared), TYC 2505-672-1, VVV-WIT-08, Gaia17bpp or ASASSN-21co. (ii) The giant sits inside its own circumbinary dust disc, as in the post-AGB binaries of RV Tauri 'RVb' type, where the disc's edge hides the star periodically without reddening it. Both classes are uncommon: roughly ten known of the first, a few dozen of the second.

## Confidence

- That the star really was about 2 mag fainter in 2014–2015 than in 2019, in all optical bands: very high (two telescopes, constant neighbours). Judgment based on those counts.
- That the dimming had begun by early 2010: moderate; it rests on blended infrared photometry. Judgment.
- That it is one of the two uncommon classes above and not something more ordinary (an unusual dust-forming variable, or an accretion-related change): about 50%. **This figure is a judgment, not a computed probability.**
- Which of the two: open.

## Left out

- The WISE single-exposure magnitudes from the first look (they scatter by more than 2 mag and are dominated by the brighter star 8.7″ away) are not used or plotted.
- SkyMapper u and v (9 images, all from 2019 on, no faint-state counterpart) and SkyMapper i (12 images) are in the attached table but not plotted, to keep the plot readable.
- Gaia BP and RP are missing on 12 of the 78 transits.
- Not obtained: later unWISE epochs, ASAS-SN and OGLE photometry, DECam single epochs, any spectrum.

## Open questions

- **A spectrum**: an ordinary giant, a post-AGB star, emission lines? It would separate the two readings and test the Gaia parameters.
- When did the dimming start? Older southern photometry (DECam, OGLE, ASAS-SN from 2014, photographic plates) could date it.
- Radial-velocity monitoring: both readings need a binary.
- The full unWISE and NEOWISE time series, carefully deblended, would show whether the infrared followed the optical recovery.
- Is the 2019–2021 change in SkyMapper g and r real?

## Reproduce

`python3 findings/code/gaia-dr4-long-dimming-giant/recompute.py` (Python 3, standard library) reads the four attached tables and prints the amplitude, the colour slope with its error, the neighbours' scatter and the SkyMapper depths quoted above. The tables were taken from the public archives named in `README.md`; the scripts that fetched them are not in this repository.

## Corrections

None yet.
