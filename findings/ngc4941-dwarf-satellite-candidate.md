---
id: ngc4941-dwarf-satellite-candidate
name: "NGC4941-106: Dwarf Satellite Candidate of NGC 4941"
short_description: "A faint, diffuse dwarf galaxy whose discarded DESI spectrum puts it beside the spiral NGC 4941"
subtitle: "Hα at cz ≈ 1400 km/s in one DESI DR1 exposure · +270 km/s from NGC 4941 at 98 kpc projected · r_e 5.1″ (≈ 270 pc) · M_V ≈ −11.4 · candidate"
claim: "The low-surface-brightness galaxy NGC4941-106 (RA 196.07209, Dec −5.17595; r_e 5.1″, μ_eff,g 24.6 mag/arcsec²) shows Hα emission at cz ≈ 1400 km/s in its only public DESI DR1 spectrum (tile 22152, petal 5, fibre 2775, exposure 120458; redshift flagged unusable by the DESI pipeline), +270 km/s from NGC 4941 at 98 kpc in projection, which makes it a likely satellite of NGC 4941 (M_V ≈ −11.4, r_e ≈ 270 pc at 15 Mpc); this is a candidate resting on a single exposure and needs a second spectrum."
claim_type: new discovery (redshift and host association for a galaxy previously listed only as an unclassified automated detection)
status: candidate
kind: dwarf galaxy / satellite candidate
moving: false
discoverer: "Ashar Ahmed Fazal (@asharahmed1)"
discovered_date: "2026-12-13"
viewer: data-plot
images:
  cutout: findings/assets/ngc4941-dwarf-satellite-candidate/cutout.webp
  cutout_label: "DESI Legacy Imaging Surveys DR10 g/r/z colour · N up, E left · 0.125″ per pixel"
  fov_arcsec: 64
  scale_label: "64″ across ≈ 4.7 kpc at 15 Mpc · DESI fibre (1.5″) placed 0.09″ from the galaxy's centre"
coords:
  ra_deg: 196.07209
  dec_deg: -5.17595
  epoch_mjd: null
identifiers:
  - "NGC4941-106 (this search)"
  - "DESI DR1 TARGETID 39627661282116300"
  - "DESI DR1 tile 22152 petal 5 fibre 2775 exposure 120458"
  - "Yang et al. 2025 (J/A+A/696/A130) catalogue 5: raw YOLO-DG detection, 0.06″"
summary_rows:
  - label: line
    value: "emission at 6595.32 Å, LSF matched-filter S/N 6.5 in the single exposure"
    dim: "flux 6.1 × 10⁻¹⁷ erg s⁻¹ cm⁻² · same filter at 1,114 other sky-clean pixels of the fibre: sd 1.02, maximum 3.3"
  - label: redshift
    value: "cz ≈ 1400 km/s if Hα (1402 km/s from the line centre)"
    dim: "Hβ +3.7σ, [SII] 6718 +2.6σ, [SII] 6733 +1.4 to +2.0σ, [OII] 3726 +2.7σ at the same velocity · [NII] 6584 absent (+0.1 to +0.3σ)"
  - label: host
    value: "NGC 4941, cz 1132 km/s · Δv ≈ +270 km/s · 98 kpc projected"
    dim: "host distance 15 Mpc (Tully–Fisher median, about ±20%)"
  - label: galaxy
    value: "r_e 5.1″ · g 19.76 · g−r 0.46 · μ_eff,g 24.61 mag/arcsec²"
    dim: "Legacy Surveys DR10 Tractor exponential model, b/a 0.53 · at 15 Mpc: M_V ≈ −11.4, r_e ≈ 270 pc"
  - label: artefact tests
    value: "2D CCD profile · sky fibres · line width vs LSF · noise trials · other identifications: all passed"
    dim: "not a cosmic ray (16-pixel PSF-shaped trace, χ² LSF line 8.6 vs 1-px spike 28.5), not sky (0 of 51 sky fibres, sits in a sky trough)"
  - label: caveat
    value: "one 1,288 s exposure; Hβ stronger than expected"
    dim: "measured Hβ 5.3 ± 1.4 vs Case-B Hα/2.86 = 2.0 (2.3σ high), so part of the Hβ signal is probably noise · second spectrum needed"
  - label: literature
    value: "no redshift, distance or host link found"
    dim: "only a raw YOLO-DG detection in Yang et al. 2025 catalogue 5 · not in Paudel+2023, Zhang+2025, Karachentsev+2025 · HyperLEDA and ADS full text not checked"
  - label: rest of the search
    value: "28 candidates around 20 spirals at 13–24 Mpc"
    dim: "4 more plausible new ones without distances (#3, #4, #7, #8) · 2 already published (#1, #2) · 2 shown to be background (#16, #24) · see below"
viewer_data:
  export_pill: "Hα at cz ≈ 1400 km/s · +270 km/s from NGC 4941 · one DESI exposure"
  plot:
    mode: spectrum
    x_label: "Observed vacuum wavelength (Å), DESI exposure 120458, r camera, fibre 2775"
    y_label: "Flux (10⁻¹⁷ erg s⁻¹ cm⁻² Å⁻¹)"
    x_min: 6560
    x_max: 6640
    y_ref: 0.0
    highlight_x: 6595.32
    legend_pos: top-right
    annotations:
      - x: 6595.32
        y: 4.3
        text: "Hα at cz ≈ 1400 km/s"
        align: left
      - x: 6585.27
        y: -1.6
        text: "[NII] 6584 expected at 6616 Å: not detected"
        align: left
    series:
      - label: "NGC4941-106 · single 1,288 s DESI DR1 exposure · calibrated flux ± 1σ · 2 pipeline-masked pixels at 6617 Å omitted"
        color: "#2563eb"
        style: points
        points:
          - [6560.0, 1.059, 0.627]
          - [6560.8, 1.374, 0.626]
          - [6561.6, 0.337, 0.594]
          - [6562.4, 0.661, 0.577]
          - [6563.2, -0.035, 0.640]
          - [6564.0, -0.639, 0.963]
          - [6564.8, -0.539, 1.027]
          - [6565.6, 1.145, 1.208]
          - [6566.4, 1.514, 0.977]
          - [6567.2, 0.086, 0.623]
          - [6568.0, 0.190, 0.604]
          - [6568.8, 1.101, 0.596]
          - [6569.6, 0.649, 0.621]
          - [6570.4, 1.092, 0.691]
          - [6571.2, -0.564, 0.759]
          - [6572.0, 1.651, 0.737]
          - [6572.8, 0.764, 0.658]
          - [6573.6, 1.502, 0.645]
          - [6574.4, 1.090, 0.608]
          - [6575.2, 0.090, 0.582]
          - [6576.0, -0.325, 0.593]
          - [6576.8, 0.792, 0.614]
          - [6577.6, 1.241, 0.635]
          - [6578.4, 1.263, 0.894]
          - [6579.2, 0.199, 1.120]
          - [6580.0, 1.012, 1.068]
          - [6580.8, 1.351, 1.089]
          - [6581.6, 0.171, 0.668]
          - [6582.4, 0.051, 0.598]
          - [6583.2, 0.520, 0.614]
          - [6584.0, 0.882, 0.630]
          - [6584.8, 0.607, 0.632]
          - [6585.6, 0.390, 0.622]
          - [6586.4, 1.136, 0.626]
          - [6587.2, 0.270, 0.611]
          - [6588.0, -0.432, 0.600]
          - [6588.8, 1.245, 0.615]
          - [6589.6, 0.422, 0.616]
          - [6590.4, 0.542, 0.611]
          - [6591.2, 0.646, 0.614]
          - [6592.0, -0.131, 0.619]
          - [6592.8, 0.072, 0.620]
          - [6593.6, -0.216, 0.634]
          - [6594.4, 2.352, 0.630]
          - [6595.2, 3.446, 0.624]
          - [6596.0, 2.787, 0.624]
          - [6596.8, 0.484, 0.647]
          - [6597.6, 0.651, 0.678]
          - [6598.4, 0.473, 0.733]
          - [6599.2, 1.238, 0.787]
          - [6600.0, 0.028, 0.720]
          - [6600.8, 0.669, 0.681]
          - [6601.6, -0.042, 0.644]
          - [6602.4, -0.782, 0.586]
          - [6603.2, 0.189, 0.575]
          - [6604.0, 0.368, 0.586]
          - [6604.8, -0.069, 0.599]
          - [6605.6, 0.818, 0.692]
          - [6606.4, -0.681, 0.809]
          - [6607.2, 0.379, 0.785]
          - [6608.0, 1.900, 0.665]
          - [6608.8, 0.682, 0.596]
          - [6609.6, 0.532, 0.565]
          - [6610.4, 0.291, 0.568]
          - [6611.2, -0.257, 0.576]
          - [6612.0, 0.146, 0.587]
          - [6612.8, 0.640, 0.583]
          - [6613.6, -1.014, 0.563]
          - [6614.4, -0.187, 0.567]
          - [6615.2, 0.521, 0.582]
          - [6616.0, 0.482, 0.857]
          - [6618.4, 0.217, 0.726]
          - [6619.2, -0.333, 0.564]
          - [6620.0, -0.073, 0.583]
          - [6620.8, 0.772, 0.574]
          - [6621.6, -0.333, 0.565]
          - [6622.4, 0.427, 0.583]
          - [6623.2, 0.125, 0.586]
          - [6624.0, 0.181, 0.580]
          - [6624.8, 0.956, 0.585]
          - [6625.6, -0.109, 0.576]
          - [6626.4, 0.771, 0.577]
          - [6627.2, 0.270, 0.587]
          - [6628.0, -0.252, 0.571]
          - [6628.8, -0.112, 0.585]
          - [6629.6, -0.146, 0.656]
          - [6630.4, 1.347, 0.714]
          - [6631.2, 1.154, 0.659]
          - [6632.0, -0.160, 0.608]
          - [6632.8, 0.604, 0.628]
          - [6633.6, 1.292, 0.659]
          - [6634.4, -0.188, 0.648]
          - [6635.2, 0.841, 0.660]
          - [6636.0, -0.349, 0.713]
          - [6636.8, 0.405, 0.732]
          - [6637.6, 0.665, 0.693]
          - [6638.4, -0.115, 0.637]
          - [6639.2, 0.132, 0.623]
          - [6640.0, 1.177, 0.616]
reproduce:
  command: python3 findings/code/ngc4941-dwarf-satellite-candidate/line_snr.py
  files:
    - path: findings/code/ngc4941-dwarf-satellite-candidate/line_snr.py
      label: "Recomputes the LSF width, line S/N, look-elsewhere test, line centre/width/flux, cz, spike vs line χ², and [NII]/[SII] S/N (standard library only)"
    - path: findings/code/ngc4941-dwarf-satellite-candidate/fibre2775_r5_120458.csv
      label: "Fibre 2775, exposure 120458, DESI r camera 5760–7620 Å: flux, inverse variance, mask, sky model, petal-median sky, resolution-matrix diagonals"
  repo: null
  data_inputs: "DESI DR1 (public): exposure 120458 (night 20220127, tile 22152, petal 5), cframe-r5-00120458, sframe-r5-00120458, sky-r5-00120458 from data.desi.lbl.gov/public/dr1/spectro/redux/iron/exposures/20220127/00120458/ and preproc-r5-00120458 from .../iron/preproc/20220127/00120458/; redshift catalogue desi_dr1.zpix on NOIRLab Data Lab. Imaging: Legacy Surveys DR10 Tractor catalogue (ls_dr10.tractor) and the viewer's jpeg-cutout service."
credit:
  observed_by: "DESI collaboration (Mayall 4-m telescope, DR1 spectrum); DESI Legacy Imaging Surveys DR10 (DECam imaging); GALEX (UV); FAST/FASHI (HI)"
  measured_by: "Ashar Ahmed Fazal, with Claude (Anthropic) as AI research assistant"
  found_by: "Ashar Ahmed Fazal (@asharahmed1; X: x.com/asharahmedpy)"
data:
  survey: "DESI Legacy Imaging Surveys DR10 (imaging, Tractor catalogue); DESI DR1 (spectrum); GALEX (UV); FAST All Sky HI survey, FASHI (HI)"
  release: "Legacy Surveys DR10; DESI Data Release 1 (iron reduction); GALEX GR6/7 via MAST; FASHI first catalogue; all read in December 2026"
  usage_rules: "All public data with no proprietary period. Legacy Surveys and DESI data are used under their public acknowledgement policies."
known_check:
  date: "2026-12-13"
  sources:
    - "SIMBAD (CfA mirror) and NED cones of 90″: no entry within 6″ (no galaxy, no redshift); the nearest NED entry, WISEA J130416.83-051035.7 at 7.4″ (also returned by scripts/check_finding.py), has no redshift and is probably the compact DR10 source 7.5″ away that has a DESI z = 1.23, not this galaxy"
    - "VizieR (CfA) cones: Paudel, Yoon & Yu 2023 (ApJS 265, 57; J/ApJS/265/57): nothing within 60″; Yang et al. 2025 (A&A 696, A130; J/A+A/696/A130): present only in catalogue 5, the raw list of all YOLO-DG detections, 0.06″ away, with no classification, redshift or host; not in their catalogue 1 of Local Volume dwarf candidates"
    - "VizieR all-catalogue cones, SMUDGes DR9, DES LSBG (Tanoglidis+21), MATLAS, ELVES, UNGC: no match"
    - "Zhang, Ye, Wu & Zaritsky 2025 (ApJS 278, 18; machine-readable table, 113,616 rows): not present, nearest entry 89″ away; 35 entries within 1°, so the field is covered"
    - "Karachentsev et al. 2025 (arXiv:2501.07912) and the Karachentsev series: not listed"
    - "68 papers read in full text and searched for every coordinate format (Karachentsev series, MATLAS, ELVES, ID-MAGE, LIGHTS, SMUDGes, DES LSB, Euclid Q1/DR1, SAGA, WALLABY and others); a positive control (Dw 1253-0613) was recovered: no match"
    - "Spectroscopic archives (SDSS DR17, 2dFGRS, 6dFGS, LAMOST DR4/5/7, WiggleZ, 2SLAQ, 2QZ): no spectrum; DESI DR1: only this target (pipeline z = 1.19, ZWARN = 4) and a z = 1.23 galaxy 7.5″ away"
    - "NOT CHECKED: HyperLEDA (not reachable from outside its institute network); ADS full-text search (needs a token)"
  result: "No source found gives NGC4941-106 a redshift, a distance or an association with NGC 4941. It was detected before, as an unclassified automated detection in Yang et al. 2025 (catalogue 5), and that earlier detection is credited here. What is new is the redshift and the satellite association. A catalogue not searched (HyperLEDA, ADS full text) could still hold it."
reported_to: "not yet"
---

NGC4941-106 is a **candidate** satellite. Its redshift comes from one line in one exposure. A second spectrum is needed before the association can be called confirmed.

## Evidence

**How it was found.** A search for low-surface-brightness dwarfs around 20 spiral galaxies at 13–24 Mpc used the DESI Legacy Imaging Surveys DR10 Tractor catalogue: extended sources with r_e ≥ 4″ and μ_eff,g between 24.3 and 26.6 mag/arcsec², followed by mask cuts, removal of catalogued objects and by-eye vetting. NGC4941-106 is a faint, smooth, elongated diffuse galaxy 98 kpc in projection from NGC 4941. It was ranked 10th of 28 on looks alone.

**The spectrum.** DESI placed a Bright Galaxy Survey fibre on it: tile 22152, petal 5, fibre 2775, exposure 120458 (night 2022-01-27, 1,288 s). This is the only DESI DR1 exposure of the target. The fibre sits 0.09″ from the galaxy's Tractor centre. The DESI pipeline gave z = 1.19 with ZWARN = 4, so the redshift was flagged unusable. A new analysis of the calibrated single-exposure spectrum finds one emission line at 6595.32 Å with LSF matched-filter S/N 6.5. Read as Hα, it gives cz = 1402 km/s. NGC 4941 is at 1132 km/s.

**Artefact tests**, all passed:
- *Pipeline pixels.* The line covers three pixels (3.7, 5.5 and 4.5σ) with mask 0, normal inverse variance and CHI2PIX 0.75, 0.60 and 0.45. The median for the same pixels across the 500 fibres is 0.79. The pipeline did flag two cosmic-ray-like hits elsewhere in this fibre (6617 and 6672 Å), so cosmic-ray rejection was working on this spectrum.
- *2D CCD image.* On the raw r5 CCD frame there is an excess of 176 e⁻ (5.7σ) at the trace position, above the scaled median of 41 neighbouring fibres. It is spread over about 16 pixels, and the brightest pixel holds only 14%. Its cross-dispersion profile (0.43, 0.98, 1.00, 0.30) matches this fibre's own sky and continuum profile (0.63, 1.00, 0.86, 0.30). A cosmic ray would put hundreds of electrons into one to three pixels.
- *Sky.* The line falls in a trough of the sky spectrum. The nearest strong OH line is 3.9 Å away, about 2.5 LSF widths. At this pixel the 51 sky fibres average S/N +0.02 (sd 0.73), and none of the 480 fibres on the petal reaches the target's S/N; only two science fibres reach 3.
- *Width.* The instrumental LSF from the resolution matrix has σ = 0.83 pixels (FWHM 1.55 Å, 71 km/s). A Gaussian fit to the line gives σ = 0.91 ± 0.20 pixels, the width of an unresolved line. χ² over 17 pixels: no line 51.1, LSF-shaped line 8.6, two-pixel boxcar 15.5, one-pixel spike 28.5.
- *Noise trials.* The same matched filter at 1,114 other sky-clean pixels of this fibre has sd 1.02 and a maximum of 3.3. None reaches 6.5.
- *Other identifications.* [OIII] 5007 at z = 0.317 would need Hβ, [OIII] 4959 and Hα, and all three are absent (0.3, −0.3 and 0.0σ). [OII] at z = 0.77 lacks its 3726 Å partner (0.45σ). Lyα at z = 4.4 would need a continuum break, which is not seen. [NII] or [SII] would need their companion lines, which are missing. Hα at 1402 km/s is supported at the same velocity by Hβ (+3.7σ), [SII] 6718 (+2.6σ), [SII] 6733 (+1.4 to +2.0σ) and [OII] 3726 (+2.7σ). [NII] 6584 is absent, as expected for a low-metallicity dwarf.
- *Redshift scan.* A χ²(z) scan of the coadded spectrum with the redrock galaxy PCA templates prefers a ±600 km/s window around the host velocity over every other such window between z = 0.012 and 0.58, by Δχ² ≈ 22.
- *Contamination.* The nearest other Tractor source is a PSF source with r = 25.1, 1.76″ away. It is too faint to supply a line of 6 × 10⁻¹⁷ erg s⁻¹ cm⁻². The DR10 residual image shows no compact knot at the fibre position (+3.0σ in g, −0.8σ in r and z, against 200 apertures placed on the galaxy body).

**The caveat on Hβ.** The measured Hβ flux (5.3 ± 1.4 × 10⁻¹⁷) is about 2.3σ above the Case-B expectation from Hα (Hα/2.86 = 2.0 × 10⁻¹⁷). Part of the Hβ signal is therefore probably noise, and the supporting lines should be read as consistent with the redshift rather than as independent detections. [OII] 3729 is not seen (−1.0σ).

## Measured

- Position (DR10 Tractor): RA 196.07209, Dec −5.17595 (J2000). Exponential profile, r_e 5.13″, b/a 0.53.
- DR10 photometry (extinction-corrected): g = 19.76, r = 19.30, g−r = 0.46, μ_eff,g = 24.61 mag/arcsec². Fibre magnitude r ≈ 22.9.
- GALEX NUV 22.49 ± 0.22 (GII, 1,672 s), so the galaxy has a UV detection. No FUV measurement.
- FASHI: no HI source within 3′.
- DESI line: centre 6595.32 Å (vacuum, barycentric), flux 6.1 × 10⁻¹⁷ erg s⁻¹ cm⁻², σ 0.91 ± 0.20 pixels (LSF 0.83), single-exposure S/N 6.5. Coadd-based Hα S/N 5.5. Equivalent width about 30 Å.
- Other lines at the same velocity, as single-exposure matched-filter S/N: Hβ +3.7, [OII] 3726 +2.7, [OII] 3729 −1.0, [SII] 6718 +2.6, [SII] 6733 +1.4 to +2.0, [NII] 6584 +0.1 to +0.3, [OIII] 5007 +1.5.

## Inferred

- **Velocity.** cz ≈ 1400 km/s (1390–1410 km/s across the methods used), assuming the 6595 Å line is Hα.
- **Association.** Δv ≈ +270 km/s from NGC 4941 (cz 1132 km/s) at 98 kpc in projection. Both values are typical of bound satellites of a Milky-Way-mass spiral. This is a judgment from the velocity and projected separation, not a dynamical calculation.
- **Physical size and luminosity** at the host distance of 15 Mpc (Tully–Fisher median, about ±20%): M_V ≈ −11.4 (using M_V = g − 0.59(g−r) − 0.01 − DM), r_e ≈ 270 pc (r_e × √(b/a)). Both lie on the locus of Local Volume and ELVES dwarfs.
- **Star formation.** L(Hα) in the 1.5″ fibre ≈ 1.6 × 10³⁶ erg s⁻¹ at 15 Mpc, about one modest HII region. That is plausible in a faint dIrr or dE/dIrr-transition dwarf.
- **HI.** The FASHI non-detection gives M_HI ≲ 3 × 10⁷ M☉ at 15 Mpc, which rules out only a very gas-rich dwarf.

## Confidence

All of this is a judgment call. No probability was computed.
- That the 6595 Å feature is real light that entered fibre 2775: high. It passes the pixel, 2D CCD, sky, width and noise tests above.
- That the line is Hα at about 1400 km/s: likely. The weak lines agree, but each is below 4σ and Hβ is stronger than expected.
- That the galaxy is a satellite of NGC 4941: likely if the redshift holds. A chance alignment with a field dwarf at a similar velocity cannot be excluded.

## Left out

The same search produced 28 ranked candidates. Their status after the follow-up checks:

| # | ID | RA, Dec | Status |
|---|---|---|---|
| 3 | NGC1566-040 | 65.39142, −54.59843 | Plausible new dwarf, no distance. Blue irregular, detected in GALEX FUV and NUV. Appears only as a raw YOLO-DG detection (Yang+2025 catalogue 5). Not in Zhang+2025. |
| 4 | NGC3511-073 | 165.79893, −23.28220 | Plausible new dwarf, no distance. Very blue in deep GALEX. Small (r_e 4.2″), so a background star-forming galaxy remains possible. Zhang+2025 has no entries within 1° of it. |
| 7 | NGC7456-116 | 345.82026, −39.81715 | Plausible new dwarf, no distance. Blue knotty irregular, star-forming in deep GALEX. Not in Zhang+2025. |
| 8 | NGC3887-075 | 176.89998, −17.02978 | Plausible but weakest: very faint (μ_g ≈ 26.2). No spectrum, no HI coverage. Not checked against Zhang+2025. |
| 1 | NGC4941-101 | 195.90956, −5.58510 | **Already published**: Paudel, Yoon & Yu 2023 (ID 130338-053507, a nucleated dE linked to NGC 4941); also in Yang+2025 catalogue 1. |
| 2 | NGC4731-090 | 193.18625, −6.76713 | **Already listed** as a dwarf candidate in Zhang+2025 and Yang+2025 catalogue 1. A weak DESI Hα hint at cz ≈ 1440 km/s is not significant (3.1σ before look-elsewhere). |
| 16 | NGC4941-110 | 195.99571, −5.22344 | **Background**: DESI z = 0.0876 (ZWARN = 0). |
| 24 | NGC4941-102 | 195.89555, −5.63657 | **Background**: cz ≈ 3100 km/s (FASHI HI source at 3099 km/s 68″ away; DESI z = 0.0103 15″ away). |

Others: #5 NGC5248-111 is in Yang+2025 catalogue 1. #6 NGC4941-103 leans background (weak DESI preference for z ≈ 0.026, no emission lines). The remaining low-ranked objects have no distance information. None of them is claimed here. Also left out: one ranked object turned out to be Dw 1253-0613 from Karachentsev et al. 2025.

Methods tested and found not to work at these distances: surface-brightness-fluctuation distances from DR10 (fail on known dwarfs at 9–11 Mpc), DR10 photometric redshifts (give z = 0.13–0.52 for known nearby dwarfs) and HIPASS (too shallow). No HST or JWST imaging covers any candidate.

## Open questions

- A second spectrum of NGC4941-106: 30–60 minutes of long-slit spectroscopy at 6595 Å on a 4 m-class telescope would confirm or refute the Hα line and the redshift, and could measure [NII]/Hα and the HII-region metallicity.
- Deep HI (interferometric, or FAST pointed) at 1400 km/s, below the FASHI limit.
- A tip-of-the-red-giant-branch or SBF distance would need 8 m-class or space imaging.
- HyperLEDA and an ADS full-text search should be checked. A match there would change the novelty statement.
- Spectra of #3, #4, #7 and #8 would test whether they are satellites or background galaxies.

## Reproduce

`python3 findings/code/ngc4941-dwarf-satellite-candidate/line_snr.py` (Python 3, standard library only) reads `fibre2775_r5_120458.csv`, the r-camera spectrum of fibre 2775 in exposure 120458 with its resolution matrix. It prints the LSF width (σ 0.83 px), the line's matched-filter S/N (6.51), the look-elsewhere test (sd 1.02, maximum 3.31, 0 of 1,114 pixels at or above 6.51), the Gaussian centre, width and flux (6595.32 Å, 0.91 px, 6.1 × 10⁻¹⁷), cz = 1402 km/s, the χ² of line, spike and boxcar models (8.6, 28.5, 15.5 against 51.1 for no line), and the S/N at [NII] and [SII]. `--plot` prints the points plotted above. The Hβ, [OII] and [OIII] numbers come from the b camera and the coadd. They, the 2D CCD test, the sky-fibre comparison and the PCA scan were made with scripts that are not attached; the public DESI file names are listed under data inputs.

## Corrections

None yet.
