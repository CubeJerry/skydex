---
id: sn-ia-time-dilation-z-gt-1p2
name: Slow-Motion Supernovae from 9 to 11 Billion Years Ago
short_description: Fifteen far-off Hubble supernovae play out in slow motion, stretched as much as an expanding universe predicts
subtitle: 'Cosmological time dilation at 1.2 < z < 2.3 from light-curve widths of 15 HST Type Ia supernovae: b = 1.08 ± 0.06 ± 0.06 · candidate measurement'
claim: The observer-frame light-curve widths of 15 Hubble Space Telescope Type Ia supernovae at z = 1.23–2.26, compared at matched rest wavelength with Dark Energy Survey supernovae at z ≈ 0.2–0.5, scale as (1+z)^b with b = 1.075 ± 0.058 (stat) ± 0.060 (sys), and b = 1.013 ± 0.085 (stat) for the seven with secure spectroscopic redshifts and both rise and decline observed (z ≤ 1.91); this is a candidate measurement from public photometry, not independently confirmed, and no published fit of the exponent restricted to z > 1.2 was found in the sources searched.
claim_type: new measurement (extends a known effect to higher redshift; candidate)
status: candidate
kind: cosmology / time-dilation measurement
moving: false
discoverer: Ashar Ahmed Fazal (@asharahmed1)
discovered_date: '2026-12-11'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  figure: null
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Pantheon+ CID SCP06H5
- Pantheon+ CID Lancaster
- Pantheon+ CID Aphrodite
- Pantheon+ CID SCP05D6
- Pantheon+ CID washington
- Pantheon+ CID Borg
- Pantheon+ CID SCP06G4
- Pantheon+ CID SCP06K0
- Pantheon+ CID carter
- Pantheon+ CID Primo
- Pantheon+ CID rutledge
- Pantheon+ CID geta
- Pantheon+ CID stone
- Pantheon+ CID wilson
- Pantheon+ CID colfax
summary_rows:
- label: exponent, 15 supernovae
  value: b = 1.075 ± 0.058 (stat) ± 0.060 (sys)
  dim: width ∝ (1+z)^b · 1 = standard time dilation, 0 = none · z = 1.23–2.26, median 1.42 · 13σ from 0 with errors in quadrature
- label: cleanest subset
  value: b = 1.013 ± 0.085 (stat) from 7 supernovae
  dim: secure spectroscopic redshift, rise and decline both observed, z = 1.24–1.91 · the measurement with secure redshifts ends at z = 1.91
- label: DES alone, same method
  value: b = 0.993 ± 0.039 ± 0.045
  dim: '1,292 supernovae at z = 0.07–0.99 · DES + HST combined: 1.018 ± 0.032 ± 0.049 (1,307 supernovae)'
- label: does the method respond?
  value: true exponent 1, 0.5, 0 → returns 0.997, 0.496, 0.026
  dim: 'real DES light curves with every date compressed by (1+z)^δ, pipeline unchanged · simulated HST data sets: 0.06 ± 0.11 for b = 0, 1.00 ± 0.05 for b = 1'
- label: selection
  value: a universe without time dilation cannot fill this sample (0.4% pass)
  dim: the supernovae were selected with fits that assume time dilation; simulated pull +0.04 if the true b were 0.9, in the systematic error
- label: what is and is not new
  value: an explicit, template-free exponent above z = 1.2, with its validation
  dim: 'not a new fact about these supernovae: their normal SALT stretches in Pantheon+ already implied b ≈ 1'
- label: earlier work
  value: published width tests reach z ≈ 0.8 and z ≈ 1.1
  dim: Goldhaber et al. 2001; White et al. 2024 · one unrefereed 2026 draft fits a pooled exponent over z = 0.10–2.28 with HST objects included (see known check) · ADS full text not searched
- label: data
  value: Pantheon+ HST photometry · DES-SN5YR light curves
  dim: 'public GitHub releases, retrieved 2026-12-11 · no single sky position: 15 supernovae in several HST fields'
viewer_data:
  export_pill: b = 1.08 ± 0.06 ± 0.06 · 15 HST supernovae · z = 1.23–2.26
  plot:
    mode: scatter
    x_label: 1 + z
    y_label: Observer-frame light-curve width relative to z = 0
    legend_pos: top-left
    series:
    - label: HST, secure spectroscopic redshift (10) · width relative to DES supernovae of the same rest wavelength × (1+z_ref)^0.99 · 1σ measurement errors
      color: '#d9541e'
      style: points
      points:
      - [2.231, 2.1355, 0.343]
      - [2.235, 2.0465, 0.1488]
      - [2.3, 2.4695, 0.2146]
      - [2.315, 2.3434, 0.1494]
      - [2.34, 2.7863, 0.1713]
      - [2.35, 2.6292, 0.2066]
      - [2.415, 2.7195, 0.4137]
      - [2.55, 2.4616, 0.123]
      - [2.614, 2.9829, 0.368]
      - [2.914, 2.5421, 0.3657]
    - label: HST, photometric or low-precision redshift (5)
      color: '#f59e0b'
      style: points
      points:
      - [2.33, 2.4428, 0.2162]
      - [2.54, 3.0447, 0.3137]
      - [2.7, 2.9305, 0.2303]
      - [2.8, 2.7459, 0.2344]
      - [3.26, 3.4783, 0.4249]
    - label: DES, mean in redshift bins (979 supernovae; error of the mean)
      color: '#0e3d7e'
      style: points
      points:
      - [1.1578, 1.1289, 0.0233]
      - [1.2568, 1.2553, 0.0134]
      - [1.351, 1.3724, 0.0106]
      - [1.4494, 1.4713, 0.0117]
      - [1.5359, 1.5697, 0.02]
      - [1.6462, 1.6684, 0.0174]
      - [1.7678, 1.8079, 0.0216]
    - label: 'reference line, not data: b = 1 (standard time dilation)'
      color: '#111111'
      style: line
      dashed: true
      points:
      - [1.05, 1.05]
      - [3.4, 3.4]
    - label: 'reference line, not data: b = 0 (no time dilation)'
      color: '#888888'
      style: line
      dashed: true
      points:
      - [1.05, 1.0]
      - [3.4, 1.0]
reproduce:
  command: python3 findings/code/sn-ia-time-dilation-z-gt-1p2/recompute.py
  files:
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/recompute.py
    label: Recomputes the exponent, subsets, systematic sum, combination and the plotted points from the tables below (standard library only)
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/hst_per_object.csv
    label: 'The 19 HST supernovae at z > 1.2: redshift and its source, bands, width ratio, per-object exponent, which 15 are measurable and why 4 are not'
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/note_summary.json
    label: 'Stored numbers of the full analysis: exponents, systematic terms, simulation calibration, validation tests'
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/des_width_persn.csv
    label: 'DES supernovae behind the binned points of the plot (979 rows: ln width relative to z = 0, redshift)'
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/known_check_log.csv
    label: 'Literature check: every source with status (reached, failed, not searched) and result, 2026-12-11 UTC'
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/research_note.pdf
    label: Two-page research note of 2026-12-11 (draft) with the figure, tables and limitations
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/note_archive_README.txt
    label: Public inputs, run order and column definitions for the analysis scripts
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/README.md
    label: What is in this folder and what differs from the note's archive
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/scripts/sntd_common.py
    label: Shared constants and tools
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/scripts/sntd_fetch.py
    label: Download of the public DES and SALT3 files
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/scripts/sntd_fetch_step23.py
    label: Download of the Pantheon+ HST photometry
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/scripts/sntd_des_prep.py
    label: Compact DES light curves
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/scripts/sntd_sim.py
    label: Simulated light curves on the real epochs with an injected exponent
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/scripts/sntd_bandmodel.py
    label: Filter mean wavelengths and standard-supernova peak fluxes
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/scripts/sntd_width.py
    label: Gaussian-process width of a light curve
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/scripts/sntd_des_gp.py
    label: Peak and width of every DES supernova-band
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/scripts/sntd_ref.py
    label: Matched-rest-wavelength reference and width ratio
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/scripts/sntd_hst_prep.py
    label: HST photometry table and filter wavelengths
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/scripts/sntd_hst_fit.py
    label: Per-supernova fit of the HST light curves against DES references
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/scripts/sntd_hst_sim.py
    label: Simulated HST data sets
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/scripts/sntd_step2.py
    label: Exponent, bootstrap, reference bootstrap
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/scripts/sntd_step2_restricted.py
    label: Secure-redshift and coverage subsets
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/scripts/sntd_hst_selsim.py
    label: Selection simulation
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/scripts/sntd_note_table.py
    label: Builds the two tables attached here
  - path: findings/code/sn-ia-time-dilation-z-gt-1p2/scripts/sntd_note_pdf.py
    label: Builds the note and its figure
  repo: null
  data_inputs: 'Pantheon+ (github.com/PantheonPlusSH0ES/DataRelease, main branch retrieved 2026-12-11): Pantheon+_Data/1_DATA/photometry/PS1_HST_COMBINED_TEXT_DS17, 4_DISTANCES_AND_COVAR/Pantheon+SH0ES.dat, 2_CALIBRATION filter curves. DES-SN5YR (github.com/des-science/DES-SN5YR, main branch retrieved 2026-12-11; original release doi:10.5281/zenodo.12720778): 0_DATA/DES-SN5YR_DES light curves, classification, metadata and the SALT3.DOVEKIE model. About 75 MB in all.'
credit:
  observed_by: 'Hubble Space Telescope supernova programmes as compiled in Pantheon+ (Scolnic et al. 2022; Brout et al. 2022; original samples: Riess et al. 2004, 2007, 2018; Suzuki et al. 2012; Rodney et al. 2014; Graur et al. 2014) and the Dark Energy Survey supernova programme (DES-SN5YR: Sánchez et al. 2024; Vincenzi et al. 2024; DES Collaboration 2024)'
  measured_by: Ashar Ahmed Fazal, with Claude (Anthropic) as AI research assistant
  found_by: "Ashar Ahmed Fazal (@asharahmed1; X: x.com/asharahmedpy)"
data:
  survey: Pantheon+ photometry of HST-discovered Type Ia supernovae; DES-SN5YR light curves (reference set)
  release: Public GitHub data releases of both collaborations, main branches retrieved 2026-12-11
  usage_rules: Public data releases; cite the Pantheon+ and DES-SN5YR papers and the original HST samples. Licence files of the two repositories were not read. No images are shown.
known_check:
  date: '2026-12-11'
  sources:
  - 'This is a measurement, not an object: the check is a literature search. Searched on 2026-12-11 (documented in the project): arXiv abstracts through the arXiv API; INSPIRE-HEP and OpenAlex lists of papers citing White et al. 2024 (17 and 23) and Lewis & Brewer 2023 (24); two INSPIRE full-text queries; four web searches; the text (first 100,000 characters, through ar5iv) of Riess et al. 2001, 2004, 2007, 2018, Rodney et al. 2012, 2014 and Jones et al. 2013: REACHED'
  - 'Repeated on 2026-12-11 21:59 UTC (2026-12-12 local time): arXiv API, abstracts with ''time dilation'' and supernova(e): REACHED, 46 entries, none newer than the earlier list, none a width test above z = 1.2'
  - 'INSPIRE-HEP API, papers citing White et al. 2024: first query FAILED (malformed by me, returned the whole database); repeated by record number: REACHED, 17 records, unchanged'
  - 'OpenAlex API, works since 2026-06-01 matching ''time dilation'' supernova light curve width: REACHED (25 of 163 read by title); one relevant item, an unrefereed Zenodo draft (doi:10.5281/zenodo.20582205, dated 2026-06-07), then read in full'
  - 'NASA ADS full text: NOT SEARCHED (needs an account token). Journals outside arXiv: NOT SEARCHED. Not read: Rubin et al. 2013, Suzuki et al. 2012, Graur et al. 2014, Rodney et al. 2015, and the last parts of the long papers'
  - 'Skydex: 432 findings and their follow-ups at repository commit 95cd53f (2026-12-11): none mentions time dilation; no shared identifier'
  result: 'No published fit of the time-dilation exponent from supernova light-curve widths restricted to z > 1.2 was found. Published width tests reach z ≈ 0.8 (Goldhaber et al. 2001) and z ≈ 1.1 (White et al. 2024, the highest-redshift published width test found); Dhawan et al. 2024 note spectral ages consistent with time dilation for one lensed supernova at z = 1.95, without an exponent. One unrefereed draft (Zenodo, doi:10.5281/zenodo.20582205) uses the same public Pantheon+ photometry, HST objects included, in a pooled fit over z = 0.10–2.28 (median 0.46) with an observed-frame width metric and no rest-wavelength matching; it gives no exponent for z > 1.2 alone and describes its own result (a candidate b = 3/2 with survey intercepts) as not a detection. A search that cannot see ADS full text or journals outside arXiv cannot prove absence: ''not found'' is the claim. A failed query is recorded as failed, never as ''nothing found''.'
reported_to: not yet (no clearing house applies to a measurement; a two-page research note was sent to one researcher in the field for comment on 2026-12-11, no reply yet)
---

This is a **candidate measurement**, made once, by one analysis, from public photometry. It has not been repeated by anyone else.

**What it says in plain words.** A supernova at redshift z should take (1+z) times longer to brighten and fade, as seen from Earth, than the same explosion nearby. Writing the observed duration as (1+z)^b, standard time dilation is b = 1 and no time dilation is b = 0. For fifteen Hubble supernovae whose light left them roughly 9 to 11 billion years ago, b = 1.08 ± 0.06 ± 0.06.

**What is not new.** The normal SALT stretches of these supernovae in Pantheon+ already implied b ≈ 1. What is added here is an explicit exponent, measured without a supernova template, together with tests of whether the method could have returned something else.

## Evidence

**Data.** The 19 supernovae with z > 1.2 in the Pantheon+ distance table, with their HST photometry (flux against observer date). Fifteen have a measurable width. The reference set is DES-SN5YR: 2,946 candidates with a spectroscopic redshift 0.01 < z < 1.3 that are spectroscopically confirmed Type Ia, or have SuperNNova P(Ia) > 0.5, or belong to the DES cosmology sample. A SALT3 model is used for simulations and for a signal-to-noise selection, never to measure a width.

**Method.** A supernova at redshift z seen through a filter of mean wavelength λ shows rest wavelength λ/(1+z); supernovae seen through another filter λ_r show the same rest wavelength at 1 + z_ref = (1+z) λ_r/λ. The DES photometry at matched rest wavelength (within ±4%; at least 10 supernovae), each light curve scaled to its own peak and counted from its own date of peak, is pooled into a median curve that stays in the observer frame of the DES supernovae. Each HST supernova is fitted in all usable bands (rest 3000–7200 Å) at once with that shape, with one date, one exponent q and one amplitude per band. The DES references lie at z_ref ≈ 0.2–0.5, so the lever arm (1+z)/(1+z_ref) is 1.7–2.4. b is the mean of q weighted by measurement error plus an intrinsic scatter of 0.10 in ln(width), then calibrated on simulated HST data sets.

**Does the method respond to the true exponent?** These are the controls that can fail.
- *Injected exponent on real DES light curves.* Every date of every real light curve is compressed by (1+z)^δ about a fixed date and the unchanged pipeline is run. If the real exponent is 1, the transformed data have exponent 1 − δ. For δ = 0, 0.5, 1 the pipeline returns **0.997, 0.496, 0.026** (expected 1, 0.5, 0; formal errors 0.013). No supernova model is involved.
- *Simulations* (SALT3 on the real epochs and errors, time axis stretched by (1+z)^b): DES returns 0.03 ± 0.03 for b = 0 and 1.00 ± 0.03 for b = 1 (20 data sets each); HST returns 0.06 ± 0.11 and 1.00 ± 0.05 (30 each). The method cannot return 1 by construction.
- *A redshift shuffle is not a usable control for this method*, and it does not collapse the result: with redshifts shuffled among the real DES supernovae this method returns 1.06 ± 0.06. All the leverage comes from comparing filters, and redder filters show wider light curves whatever redshift label is attached, because Type Ia supernovae are intrinsically slower at redder wavelengths. A simulated universe without time dilation gives 0.01 with true redshifts and 0.63 with shuffled ones. The injected-exponent test above is the control that can fail; it was added as a follow-up check after the shuffle result was understood, not planned beforehand.

**Could selection have produced b ≈ 1?** The HST supernovae entered Pantheon+ through light-curve fits that assume time dilation. In a simulation, 1,140 objects per case were drawn on the real HST epochs, filters and noise with the time axis stretched by (1+z)^b_true, fitted with SALT3 assuming standard time dilation, and kept only if |x1| < 3, |c| < 0.3, σ(x1) < 1.5 and fit probability > 0.001. Survivors were measured with the method above.

| True b | Pass the cuts | b measured from survivors | Mean fitted x1 of survivors |
|---|---|---|---|
| 0 | 0.4% | too few to measure | -2.5 |
| 0.25 | 3% | 0.53 | -2.5 |
| 0.5 | 21% | 0.58 | -2.4 |
| 0.75 | 66% | 0.84 | -1.7 |
| 1 | 85% | 1.00 | -0.1 |
| Real 19 | | 1.07 (raw) | +0.09 (spread 1.08) |

A universe without time dilation cannot populate this sample. The selection does pull survivors toward 1 when the truth is lower (+0.09 at 0.75, +0.28 at 0.25, +0.004 at 1); the pull if the true value were 0.9, about 0.04, is the largest term of the systematic error. The raw measurement is 3.9σ (statistical only) above what a b = 0.75 universe gives after selection. Limits of this simulation: the SALT3 fit is this analysis's own implementation, not SNANA; the photometric classifier used for the CANDELS/CLASH objects is represented only by the fit-probability cut; the simulated DES references were not themselves passed through a selection.

**Overlap check.** Fifteen HST supernovae at 0.9 < z < 1.2, where HST and DES overlap, analysed identically, give b = 0.99 ± 0.09.

**Stability.** Bootstrap over the 15 objects: ± 0.035. Leaving out any one supernova moves b between 1.05 and 1.09. Secure redshifts only (10): 1.057 ± 0.075. z > 1.5 only (7): 1.054 ± 0.079. Requiring 6, 8 or 10 detections spanning rise and decline among the secure-redshift objects gives 1.01 in each case (8, 7 and 6 supernovae).

**About the plot.** HST points are the measured width relative to DES supernovae of the same rest wavelength, multiplied by (1+z_ref)^0.99, the stretch measured for those DES supernovae, so that both sets share one axis. DES points are means in redshift bins of the half-peak duration of each supernova divided by the width the fit assigns to its rest wavelength at z = 0; that wavelength term is fitted together with b, so in this picture the b = 0 line is not an independent alternative fit. The comparison that carries the measurement is the table below (W/W_ref against its expectation), which has no such step. The two dashed lines are reference lines, not data.

## Measured

The 15 measurable HST supernovae. W/W_ref is the observer-frame width relative to the DES reference at the same rest wavelength; the next column is its expectation for b = 1, (1+z)/(1+z_ref). Errors are measurement errors only (the larger of profile-likelihood and Monte Carlo), without intrinsic scatter. Set: S = secure redshift (quoted error ≤ 0.005); C = also in the coverage subset (at least 8 detections with S/N > 3, at least 1 more than 3 reference days before the fitted peak and at least 2 more than 10 days after it). In the band column, a trailing "n" marks NICMOS filters.

| Supernova | z | Redshift source | Set | HST bands (points) | z_ref | W/W_ref | Expected for b = 1 | Own exponent q |
|---|---|---|---|---|---|---|---|---|
| SCP06H5 | 1.231 | spectroscopic (quoted error 0.0005) | S | F110Wn(1) F775W(3) F850LP(4) | 0.277 | 1.675 ± 0.269 | 1.747 | 0.925 ± 0.287 |
| Lancaster | 1.235 | spectroscopic (quoted error 0.0005) | SC | F110Wn(2) F775W(3) F850LP(8) | 0.252 | 1.637 ± 0.119 | 1.786 | 0.850 ± 0.125 |
| Aphrodite | 1.300 | spectroscopic (quoted error 0.005) | SC | F110Wn(2) F160Wn(2) F775W(3) F850LP(9) | 0.287 | 1.922 ± 0.167 | 1.787 | 1.125 ± 0.150 |
| SCP05D6 | 1.315 | spectroscopic (quoted error 0.0005) | SC | F110Wn(4) F775W(3) F850LP(5) | 0.313 | 1.788 ± 0.114 | 1.763 | 1.025 ± 0.113 |
| washington | 1.330 | grism, ±0.02 | – | F814W(3) F125W(8) F160W(8) | 0.223 | 2.000 ± 0.177 | 1.905 | 1.075 ± 0.138 |
| Borg | 1.340 | spectroscopic (quoted error 0.005) | S | F110Wn(2) F160Wn(1) F775W(2) F850LP(8) | 0.300 | 2.147 ± 0.132 | 1.800 | 1.300 ± 0.104 |
| SCP06G4 | 1.350 | spectroscopic (quoted error 0.0005) | SC | F110Wn(3) F775W(3) F850LP(6) | 0.327 | 1.985 ± 0.156 | 1.771 | 1.200 ± 0.138 |
| SCP06K0 | 1.415 | spectroscopic (quoted error 0.0005) | S | F110Wn(4) F850LP(6) | 0.320 | 2.064 ± 0.314 | 1.829 | 1.200 ± 0.252 |
| carter | 1.540 | SN grism, ±0.04 | – | F850LP(1) F125W(8) F160W(7) | 0.304 | 2.339 ± 0.241 | 1.948 | 1.275 ± 0.154 |
| Primo | 1.550 | host spectrum | SC | F850LP(3) F125W(13) F160W(13) | 0.311 | 1.881 ± 0.094 | 1.945 | 0.950 ± 0.075 |
| rutledge | 1.614 | host grism (one line) | SC | F125W(4) F160W(6) | 0.336 | 2.237 ± 0.276 | 1.956 | 1.200 ± 0.184 |
| geta | 1.700 | photometric, ±0.04 | – | F125W(10) F160W(10) | 0.382 | 2.125 ± 0.167 | 1.954 | 1.125 ± 0.117 |
| stone | 1.800 | ±0.02; spec. or phot. (tables disagree) | – | F125W(6) F139M(1) F140W(1) F153M(1) F160W(8) | 0.415 | 1.945 ± 0.166 | 1.979 | 0.975 ± 0.125 |
| wilson | 1.914 | host spectrum | SC | F125W(6) F160W(6) | 0.352 | 1.884 ± 0.271 | 2.155 | 0.825 ± 0.188 |
| colfax | 2.260 | photometric, +0.02/−0.10 | – | F125W(9) F127M(1) F139M(1) F140W(3) F153M(1) F160W(9) | 0.343 | 2.595 ± 0.317 | 2.428 | 1.075 ± 0.138 |

z_ref is the points-weighted mean redshift of the DES references. Redshift sources for the CANDELS/CLASH objects are from Riess et al. 2018 (Table 2) and Rodney et al. 2014 (Table 3); for the GOODS and SCP objects the quoted error in the Pantheon+ file is used and the original source was not checked one by one. "stone" is listed as spectroscopic in one table of Riess et al. 2018 and as photometric in another.

| Sample | N | Redshift range | b ± stat ± sys |
|---|---|---|---|
| HST, z > 1.2, all measurable | 15 | 1.23–2.26 | 1.075 ± 0.058 ± 0.060 |
| HST, secure redshift | 10 | 1.23–1.91 | 1.057 ± 0.075 |
| HST, secure redshift and coverage | 7 | 1.24–1.91 | 1.013 ± 0.085 |
| HST, z > 1.5 | 7 | 1.54–2.26 | 1.054 ± 0.079 |
| DES alone (filter pairs at matched rest wavelength) | 1,292 | 0.07–0.99 | 0.993 ± 0.039 ± 0.045 |
| DES + HST combined | 1,307 | 0.07–2.26 | 1.018 ± 0.032 ± 0.049 |

HST subsets carry the systematic error of the full HST sample. Combination: weights from the statistical errors, systematics treated as common. The uncalibrated HST value is 1.072.

Systematic terms of the HST exponent (0.060 in quadrature):

| Term | Size |
|---|---|
| selection by a SALT fit that assumes time dilation (simulated; bias if the true b were 0.9) | 0.040 |
| HST versus DES band wavelengths (1.5% assumed) | 0.024 |
| finite DES reference sample | 0.024 |
| simulation calibration | 0.023 |
| tolerance and lever-arm definition | 0.014 |
| DES target-versus-reference offset (intercept a) | 0.011 |

## Inferred

- **The exponent itself** rests on: an intrinsic scatter of 0.10 in ln(width) per supernova (taken from the DES fits); a calibration on simulated HST data sets (which return 0.06 for b = 0 and 1.00 for b = 1); HST filter mean wavelengths accurate to 1.5% relative to DES (assumed; a 1% error in a wavelength ratio moves b by about 0.02); and Type Ia supernovae at z > 1.2 having the same intrinsic light-curve shapes at a given rest wavelength as those at z ≈ 0.2–0.5.
- **Significance against no time dilation:** 13σ with statistical and systematic errors added in quadrature (0.083); the value is 0.9σ from 1.
- **A drift of intrinsic stretch with redshift cannot be separated from b** and is not in the HST error: the drift model of Nicolas et al. (2021) would raise b by about 0.03–0.04 between z ≈ 0.3 and z ≈ 1.5. That figure is this analysis's own estimate, and the drift formula was written from memory, not checked against the paper.
- **"9 to 11 billion years ago"** in the title is the light-travel time for z = 1.23–2.26 (8.8 to 10.9 billion years) in a standard flat cosmology (Planck 2018 parameters). It plays no part in the measurement.

## Confidence

- That the method measures the exponent and could have returned a value far from 1: **computed** (injected-exponent test on real data, simulations with b = 0 and b = 1).
- The statistical error and the listed systematic terms: **computed**, under the assumptions above. The wavelength-accuracy term (1.5%) is an assumed input.
- That nothing important is missing from the systematic budget: **judgment**. The largest risk is the selection of the sample with fits that assume time dilation; the simulation bounds it but does not remove it, and does not use the official pipeline.
- That b is close to 1 at these redshifts: high, but that was already implied by the published SALT stretches. That this particular number is right to its quoted error: moderate, a judgment. It rests on 15 objects, 7 in the cleanest subset, one above z = 2, from several HST programmes and three instruments (ACS, NICMOS, WFC3) compared with DECam.
- That no earlier fit restricted to z > 1.2 exists: not established. "Not found" in the sources listed under the known check is all that can be said.

## Left out

Four of the 19 supernovae have no measurable width ("measurable" means at least 2 degrees of freedom, best fit inside the search grid, width known to better than 25%); they are in `hst_per_object.csv` with their fitted values:
- **Thoth** (z = 1.305): no detection before peak; width and date trade off (width error 63%). Its fit gave q = 0.62 ± 1.03.
- **Inanna** (z = 1.307): 7 points in 4 bands: 1 degree of freedom. Its fit gave q = -1.10 ± 1.34.
- **Mcguire** (z = 1.357): width uncertain by 34% (limit 25%). Its fit gave q = 1.25 ± 0.58.
- **Sasquatch** (z = 1.390): no detection before peak (width error 70%). Its fit gave q = 1.15 ± 1.11.

Also left out:
- Three measurable HST supernovae at z > 1.2 that are not in the Pantheon+ distance table (vespasian, camille, Koekemoer). Adding them gives 1.05 ± 0.05 (statistical).
- The photometry folder holds three files for colfax with different redshifts (2.16, 2.26, 2.28); the one at z = 2.26, the Pantheon+ table value, is used.
- DES points with PHOTFLAG bits 8–512 set (17,217 points), dropped on the SNANA convention; DES documentation of these bits was not found.
- The scripts of the DES-only analysis are not attached; its stored result is in `note_summary.json` and its per-supernova widths in `des_width_persn.csv`.
- Supernovae with secure redshifts stop at z = 1.91: colfax (z = 2.26), the only object above z = 2, has a photometric redshift. washington, carter, geta and stone also lack a secure spectroscopic redshift; they are plotted in a separate series and excluded from the subsets marked S.

## Open questions

- Does an independent analysis with the official light-curve tools (SNANA) and the full selection chain give the same exponent and the same selection bias?
- Supernovae at z > 1.2 that were not selected with time-dilated templates, or reference light curves at matched rest wavelength from another instrument, would remove the largest systematic term.
- A spectroscopic redshift for colfax would extend the secure range above z = 2.
- A NASA ADS full-text search, and a reading of Rubin et al. 2013, Suzuki et al. 2012, Graur et al. 2014 and Rodney et al. 2015, could still turn up an earlier test. If one exists, this entry becomes a confirmation and will say so.
- The size of any drift of intrinsic light-curve width with redshift.

## Reproduce

`python3 findings/code/sn-ia-time-dilation-z-gt-1p2/recompute.py` (Python 3, standard library) reads the attached tables and prints the exponent for each sample, the systematic sum and the DES + HST combination; `--points` prints the plotted points. It redoes the final averaging and calibration only. Because the table values are rounded to three decimals it agrees with the stored numbers to about 0.002.

The full chain, from the public photometry to the tables, is in `scripts/` (Python with numpy, scipy, pandas, astropy, matplotlib); `note_archive_README.txt` lists the public input files, the run order and the random seeds. The scripts expect a folder layout of their own (a `scripts/` folder next to `results/sn_time/`). The scripts of the DES-only analysis are not included. `research_note.pdf` is the two-page note of 2026-12-11 with the figure, both tables and the limitations. `known_check_log.csv` lists every literature source with its status.

## Corrections

None yet.
