---
id: gaia-dr4-ztf18abcvvmg-low-states
name: The Star That Keeps Going Dark
short_description: A faint star that has faded about a hundredfold three times since 2010, for a year or more each time
subtitle: Gaia DR4 4157697328037149440 = ZTF18abcvvmg · 4.5–4.9 mag colourless fades in 2010–11, 2019–21 and from late 2025 · candidate VY Sculptoris-type cataclysmic variable behind dust
claim: Gaia DR4 4157697328037149440 (= ZTF18abcvvmg), normally G 16.2, faded by 4.5–4.9 mag with almost no change of colour in 2010–11 and in 2019–21 and was at least 3 mag down again in early 2026; it is a candidate cataclysmic variable of the VY Sculptoris (nova-like, low-state) type seen through about 2 mag (in G) of interstellar dust, and no variable-star catalogue or registry that was reached lists it under any type. The ZTF alert stream had already flagged it as a variable source, with no catalogue classification. There is no spectrum; a rarer reading, an ordinary star repeatedly hidden by an opaque screen, is given about one chance in ten (a judgment).
claim_type: 'candidate: classification and long-term behaviour of a source that alert streams flag as variable (no prior report found)'
status: candidate
kind: variable-star candidate (cataclysmic variable, VY Scl-type low states)
moving: false
discoverer: Ashar Ahmed Fazal (@asharahmed1)
discovered_date: '2026-12-11'
viewer: data-plot
images:
  cutout: findings/assets/gaia-dr4-ztf18abcvvmg-low-states/cutout.webp
  cutout_label: Pan-STARRS stack 2009–2014 (i, r, g as red, green, blue) · N up, E left · star at centre; its colour is not physical (it varied between exposures)
  fov_arcsec: 50
  scale_label: 50″ across · 200 px of 0.25″ enlarged to 512 px
  survey: auto
  blink_surveys: []
coords:
  ra_deg: 273.61762
  dec_deg: -9.711
  epoch_mjd: 57388.0
identifiers:
- Gaia DR4 4157697328037149440
- Gaia DR3 4157697328037149440
- ZTF18abcvvmg
- 2MASS J18142823-0942394
summary_rows:
- label: three fades
  value: 2010–11, 2019–21, and under way in early 2026
  dim: about 4.7 mag down in Pan-STARRS g and i (2011), 4.9 in ZTF r and 4.6 in Gaia G (2019), 3.0–3.9 or not seen at all in every ZTF alert of Feb–Mar 2026
- label: colour
  value: 'almost none: d(BP−RP)/dG = +0.05 ± 0.03'
  dim: interstellar-type dust would give +0.53 · Pan-STARRS g and i equally deep in 2011 · the 3.4 µm light vanished too (at least 2 mag down)
- label: normal state
  value: G 16.24, BP−RP 1.49, 660 pc; flickers by 0.1 mag within two days
  dim: parallax 1.520 ± 0.048 mas · RUWE 1.00 · scatter 0.11 mag between Gaia transits less than 2 days apart, against errors of about 0.01
- label: dust
  value: E(BP−RP) ≈ 1.2 in front of it, from 25 neighbouring stars
  dim: 'with that removed: (BP−RP)₀ ≈ 0.3, M_G ≈ 4.9: blue and about 2 mag fainter than a main-sequence star of that colour, where nova-like variables lie'
- label: reading
  value: VY Scl-type cataclysmic variable, about 4 in 5; occulted ordinary star, about 1 in 10
  dim: both figures are judgments, not computed · a known class of variable, not a new kind of object
- label: known?
  value: ZTF alerts since 2018 (62), no classification; Gaia DR4 flags it VARIABLE
  dim: not in VSX, SIMBAD, TNS or the Gaia DR4 science alerts within 5″ · an automatic broker classifier favours 'CV/Nova'
- label: would settle it
  value: one low-resolution spectrum
  dim: emission lines of hydrogen and helium for a cataclysmic variable; an ordinary K-star spectrum otherwise
viewer_data:
  export_pill: three 4–5 mag colourless fades in 16 years · Pan-STARRS + Gaia + ZTF
  plot:
    mode: timeseries
    x_label: Year
    y_label: Magnitudes below normal (per band)
    invert_y: true
    legend_pos: bottom-left
    series:
    - label: Pan-STARRS g r i z y
      color: '#b45309'
      style: points
      points:
      - [2009.489, 0.272, 0.005]
      - [2010.24, 0.388, 0.012]
      - [2010.24, 0.624, 0.017]
      - [2010.423, 1.13, 0.005]
      - [2010.423, 0.983, 0.005]
      - [2010.429, 0.859, 0.006]
      - [2010.429, 0.911, 0.007]
      - [2010.442, 1.393, 0.014]
      - [2010.442, 1.167, 0.012]
      - [2010.669, 4.065, 0.069]
      - [2011.291, 3.187, 0.044]
      - [2011.389, 4.669, 0.081]
      - [2011.406, 4.653, 0.124]
      - [2011.518, 1.39, 0.008]
      - [2011.616, 0.191, 0.008]
      - [2011.616, 0.254, 0.008]
      - [2011.641, -0.041, 0.004]
      - [2011.687, -0.043, 0.003]
      - [2012.258, 0.014, 0.007]
      - [2012.288, 0.0, 0.006]
      - [2012.304, 0.075, 0.004]
      - [2012.438, 0.03, 0.003]
      - [2012.454, -0.057, 0.006]
      - [2012.454, 0.104, 0.006]
      - [2012.588, -0.047, 0.004]
      - [2012.602, -0.003, 0.004]
      - [2012.602, -0.057, 0.004]
      - [2012.741, -0.026, 0.006]
      - [2012.741, -0.143, 0.005]
      - [2012.749, 0.079, 0.017]
      - [2012.749, -0.062, 0.012]
      - [2013.268, -0.022, 0.008]
      - [2013.44, 0.0, 0.007]
      - [2013.446, 0.147, 0.007]
      - [2013.446, 0.003, 0.004]
      - [2013.451, -0.089, 0.006]
      - [2013.451, -0.042, 0.006]
      - [2013.467, 0.005, 0.003]
      - [2013.664, -0.053, 0.004]
      - [2014.39, 0.017, 0.003]
      - [2014.729, 0.017, 0.003]
    - label: SkyMapper g r i z
      color: '#0e9f6e'
      style: points
      points:
      - [2014.21, 0.017, 0.021]
      - [2014.21, -0.018, 0.058]
      - [2014.21, 0.006, 0.036]
      - [2014.21, 0.075, 0.028]
      - [2014.462, -0.006, 0.018]
      - [2014.462, -0.011, 0.019]
      - [2014.462, 0.017, 0.016]
      - [2014.462, 0.084, 0.022]
      - [2015.51, 0.0, 0.007]
      - [2015.51, -0.011, 0.011]
      - [2015.51, 0.011, 0.014]
      - [2015.51, -0.034, 0.011]
      - [2015.543, -0.211, 0.013]
      - [2018.424, 0.377, 0.025]
      - [2018.424, 0.428, 0.041]
      - [2018.424, 0.577, 0.035]
    - label: Gaia G
      color: '#2563eb'
      style: points
      points:
      - [2014.704, -0.071]
      - [2014.798, -0.052]
      - [2014.798, -0.133]
      - [2015.147, 0.021]
      - [2015.148, -0.083]
      - [2015.289, 0.095]
      - [2015.683, 0.087]
      - [2015.683, 0.156]
      - [2015.76, 0.0]
      - [2015.825, -0.095]
      - [2016.175, -0.056]
      - [2016.256, 0.044]
      - [2016.315, 0.205]
      - [2016.801, 0.359]
      - [2016.85, 0.045]
      - [2016.85, 0.174]
      - [2017.203, 0.261]
      - [2017.297, -0.173]
      - [2017.297, 0.013]
      - [2017.34, 0.359]
      - [2017.34, 0.229]
      - [2017.34, 0.251]
      - [2017.608, 0.372]
      - [2017.608, 0.424]
      - [2017.635, 0.238]
      - [2017.635, 0.207]
      - [2017.636, 0.215]
      - [2017.741, 0.432]
      - [2017.849, 0.392]
      - [2017.85, 0.639]
      - [2017.85, 0.509]
      - [2017.85, 0.609]
      - [2017.85, 0.418]
      - [2017.851, 0.425]
      - [2017.864, 0.293]
      - [2017.865, 0.468]
      - [2017.865, 0.474]
      - [2017.865, 0.321]
      - [2017.866, 0.637]
      - [2017.866, 0.404]
      - [2017.866, 0.548]
      - [2018.101, 0.458]
      - [2018.101, 0.506]
      - [2018.101, 0.459]
      - [2018.102, 0.592]
      - [2018.232, 0.466]
      - [2018.232, 0.172]
      - [2018.343, 0.686]
      - [2018.344, 0.648]
      - [2018.344, 0.343]
      - [2018.344, 0.716]
      - [2018.345, 0.556]
      - [2018.345, 0.281]
      - [2018.356, 0.635]
      - [2018.356, 0.423]
      - [2018.356, 0.82]
      - [2018.357, 0.628]
      - [2018.357, 0.757]
      - [2018.357, 0.537]
      - [2018.358, 0.694]
      - [2018.629, 0.559]
      - [2018.63, 0.597]
      - [2018.679, 0.94]
      - [2019.121, 4.568]
      - [2019.176, 4.391]
      - [2019.26, 4.426]
      - [2019.631, 2.082]
      - [2019.631, 2.034]
      - [2019.688, 2.028]
      - [2019.688, 2.174]
      - [2019.773, 2.652]
    - label: ZTF g
      color: '#059669'
      style: points
      points:
      - [2018.237, 0.275, 0.036]
      - [2018.239, 0.307, 0.036]
      - [2018.248, 0.468, 0.038]
      - [2018.251, 0.349, 0.036]
      - [2018.308, 0.339, 0.036]
      - [2018.319, 0.267, 0.036]
      - [2018.324, 0.627, 0.04]
      - [2018.382, 0.815, 0.042]
      - [2018.384, 0.768, 0.042]
      - [2018.393, 0.519, 0.038]
      - [2018.434, 0.645, 0.04]
      - [2018.436, 0.498, 0.038]
      - [2018.439, 0.907, 0.044]
      - [2018.442, 0.568, 0.039]
      - [2018.445, 0.965, 0.045]
      - [2018.45, 0.906, 0.044]
      - [2018.458, 0.79, 0.042]
      - [2018.464, 0.753, 0.041]
      - [2018.469, 0.769, 0.042]
      - [2018.472, 0.679, 0.04]
      - [2018.475, 0.792, 0.042]
      - [2018.477, 0.639, 0.04]
      - [2018.483, 0.856, 0.043]
      - [2018.505, 1.018, 0.046]
      - [2018.508, 1.142, 0.048]
      - [2018.51, 1.158, 0.049]
      - [2018.516, 0.968, 0.045]
      - [2018.554, 0.897, 0.044]
      - [2018.584, 1.087, 0.047]
      - [2018.59, 1.026, 0.046]
      - [2018.619, 0.761, 0.042]
      - [2018.69, 0.946, 0.045]
      - [2018.74, 1.189, 0.049]
      - [2021.489, 3.449, 0.138]
      - [2022.62, 0.002, 0.018]
      - [2023.408, -0.344, 0.017]
      - [2024.235, 0.579, 0.039]
      - [2024.448, 0.459, 0.021]
    - label: ZTF r
      color: '#d9541e'
      style: points
      points:
      - [2018.272, 0.493, 0.021]
      - [2018.272, 0.709, 0.022]
      - [2018.349, 0.615, 0.022]
      - [2018.352, 0.403, 0.021]
      - [2018.357, 0.544, 0.022]
      - [2018.376, 0.477, 0.021]
      - [2018.379, 0.736, 0.023]
      - [2018.382, 0.631, 0.022]
      - [2018.385, 0.864, 0.023]
      - [2018.392, 0.559, 0.022]
      - [2018.431, 0.718, 0.022]
      - [2018.434, 0.776, 0.023]
      - [2018.436, 0.745, 0.023]
      - [2018.439, 0.689, 0.022]
      - [2018.442, 0.801, 0.023]
      - [2018.447, 0.739, 0.023]
      - [2018.45, 0.857, 0.023]
      - [2018.453, 0.765, 0.023]
      - [2018.455, 0.652, 0.022]
      - [2018.461, 0.839, 0.023]
      - [2018.472, 0.674, 0.022]
      - [2018.475, 0.488, 0.021]
      - [2018.477, 0.509, 0.021]
      - [2018.491, 0.716, 0.022]
      - [2018.507, 1.02, 0.025]
      - [2018.51, 1.101, 0.025]
      - [2018.516, 0.905, 0.024]
      - [2018.554, 0.92, 0.024]
      - [2018.59, 0.834, 0.023]
      - [2018.595, 0.915, 0.024]
      - [2018.62, 0.947, 0.024]
      - [2018.628, 0.699, 0.022]
      - [2018.674, 1.012, 0.024]
      - [2018.69, 1.037, 0.025]
      - [2018.693, 1.166, 0.026]
      - [2019.25, 4.879, 0.207]
      - [2019.777, 2.443, 0.047]
      - [2019.854, 2.004, 0.037]
      - [2019.854, 2.042, 0.037]
      - [2019.859, 1.911, 0.035]
      - [2019.859, 1.936, 0.036]
      - [2019.859, 2.085, 0.038]
      - [2019.87, 1.963, 0.036]
      - [2019.87, 1.934, 0.035]
      - [2019.87, 1.828, 0.034]
      - [2019.87, 1.989, 0.036]
      - [2019.876, 1.641, 0.031]
      - [2019.876, 1.721, 0.032]
      - [2019.876, 1.673, 0.031]
      - [2022.469, 0.02, 0.018]
      - [2022.535, -0.036, 0.018]
      - [2022.537, 0.269, 0.019]
      - [2022.598, 0.0, 0.018]
      - [2022.663, -0.051, 0.019]
      - [2022.663, -0.003, 0.018]
      - [2022.737, -0.194, 0.019]
      - [2022.737, -0.092, 0.018]
      - [2022.742, 0.057, 0.02]
      - [2022.742, 0.073, 0.018]
      - [2022.745, 0.156, 0.019]
      - [2022.745, 0.276, 0.021]
      - [2023.323, 0.012, 0.018]
      - [2023.326, -0.151, 0.017]
      - [2023.406, -0.233, 0.017]
      - [2024.112, 0.415, 0.022]
      - [2025.082, 0.37, 0.021]
      - [2025.084, 0.452, 0.02]
      - [2025.084, 0.424, 0.02]
      - [2025.084, 0.276, 0.019]
      - [2025.087, 0.467, 0.021]
      - [2025.087, 0.543, 0.021]
      - [2025.09, 0.383, 0.02]
      - [2025.09, 0.294, 0.019]
      - [2025.09, 0.305, 0.02]
      - [2025.095, 0.554, 0.023]
      - [2025.095, 0.492, 0.023]
      - [2025.095, 0.521, 0.023]
    - label: ZTF alerts r (to 2026-03-10)
      color: '#7c3aed'
      style: points
      points:
      - [2018.507, 1.09, 0.023]
      - [2018.51, 1.184, 0.049]
      - [2018.516, 0.966, 0.031]
      - [2018.554, 0.937, 0.014]
      - [2018.595, 0.967, 0.019]
      - [2018.62, 0.989, 0.021]
      - [2018.674, 1.077, 0.031]
      - [2018.69, 1.103, 0.011]
      - [2018.693, 1.28, 0.024]
      - [2019.777, 2.862, 0.274]
      - [2025.082, 0.527, 0.016]
      - [2025.082, 0.43, 0.022]
      - [2025.087, 0.449, 0.015]
      - [2026.051, 3.619, 0.651]
      - [2026.067, 3.839, 0.687]
      - [2026.086, 3.12, 0.37]
      - [2026.086, 3.536, 0.659]
      - [2026.086, 3.798, 0.655]
      - [2026.122, 3.272, 0.391]
      - [2026.163, 3.889, 0.471]
      - [2026.177, 3.739, 0.342]
      - [2026.179, 2.997, 0.321]
      - [2026.182, 3.19, 0.496]
    - label: unWISE W1 (3.4 µm), detected
      color: '#111111'
      style: points
      points:
      - [2010.227, 0.266, 0.014]
      - [2017.231, 0.002, 0.012]
    - label: 'unWISE W1 not detected: at least this far down (estimated limit)'
      color: '#9ca3af'
      style: points
      points:
      - [2010.726, 2.08]
      - [2019.229, 2.344]
      - [2019.678, 2.324]
      - [2020.679, 2.242]
reproduce:
  command: python3 findings/code/gaia-dr4-ztf18abcvvmg-low-states/recompute.py
  files:
  - path: findings/code/gaia-dr4-ztf18abcvvmg-low-states/recompute.py
    label: Recomputes event depths, the colour slope and the absolute magnitude under both dust values (standard library only)
  - path: findings/code/gaia-dr4-ztf18abcvvmg-low-states/lightcurve_all.csv
    label: 'All photometry 2000–2026 in one table: survey, band, year, magnitude, limit flag, quality flag, magnitudes below normal'
  - path: findings/code/gaia-dr4-ztf18abcvvmg-low-states/gaia_epoch_photometry.csv
    label: 'Gaia DR4 epoch photometry: 71 transits, G, BP, RP'
  - path: findings/code/gaia-dr4-ztf18abcvvmg-low-states/measured_numbers.csv
    label: Every measured number from the analysis, with notes
  - path: findings/code/gaia-dr4-ztf18abcvvmg-low-states/sightline_reddening_neighbours.csv
    label: Reddening of neighbouring stars within 6′, used for the dust in front of the star
  - path: findings/code/gaia-dr4-ztf18abcvvmg-low-states/comparison_table.csv
    label: Known long, deep dimming events and VY Scl stars for comparison (literature values, not re-derived)
  - path: findings/code/gaia-dr4-ztf18abcvvmg-low-states/known_check_log.csv
    label: 'Known-object look-ups with status: today''s (with test queries) and the first run''s'
  - path: findings/code/gaia-dr4-ztf18abcvvmg-low-states/README.md
    label: Data sources and column definitions
  repo: null
  data_inputs: ESA Gaia archive, Gaia DR4 (gaia_source, epoch photometry, variability and astrophysical-parameter tables, on-board detections) for source 4157697328037149440 and neighbours; Pan-STARRS1 DR2 detections (MAST); ZTF public light curves (IRSA) and the public ZTF alert stream through the ALeRCE broker; SkyMapper DR4; UKIDSS GPS; 2MASS; CatWISE2020 and the unWISE time-domain catalogue.
credit:
  observed_by: ESA Gaia (DR4; DPAC); Pan-STARRS1; Zwicky Transient Facility (public survey and alert stream, served by IRSA and the ALeRCE broker); SkyMapper; UKIDSS; 2MASS; NASA WISE/NEOWISE
  measured_by: Ashar Ahmed Fazal, with Claude (Anthropic) as AI research assistant
  found_by: "Ashar Ahmed Fazal (@asharahmed1; X: x.com/asharahmedpy)"
data:
  survey: Gaia DR4 epoch photometry; Pan-STARRS1 DR2; ZTF public data and alerts; SkyMapper DR4; unWISE time-domain catalogue
  release: Public archives read on 2026-12-11; last public ZTF alert for this source 2026-03-10
  usage_rules: Public archive data. Acknowledge ESA/Gaia/DPAC, Pan-STARRS1, ZTF (and IRSA, ALeRCE), SkyMapper, UKIDSS, 2MASS and WISE/NEOWISE.
known_check:
  date: '2026-12-11'
  sources:
  - 'AAVSO VSX, its own API (2′ cone) and the VizieR copy (30″), 2026-12-11 23:27 UTC: REACHED both; nothing within 5″; nearest entry 12.9″ away (Gaia DR3 4157697323724952064, type L, a different star); test queries returned ASASSN-V J091307.01-703148.3'
  - 'SIMBAD TAP (CfA mirror), 30″: REACHED; nothing within 5″; nearest 2MASS J18142841-0942270 (long-period variable candidate) at 12.9″, the same neighbouring star; test query returned SN 2018kxz'
  - 'ZTF alerts through ALeRCE, 15″: REACHED: ZTF18abcvvmg at 0.0″, 62 alerts since June 2018, no class assigned in the object record. Its automatic classifiers (read 2026-12-11): image-stamp classifier ''variable star'' (0.73–1.00); light-curve classifiers disagree (CV/Nova 0.93 in the newest forced-photometry classifier and 0.20–0.56 in four others; YSO, LPV and ''periodic'' in older ones)'
  - 'Transient Name Server, public position search, 30″, 23:28 UTC: REACHED, no object; test queries for a known object returned it (2 of 2); first run (2026-12-11, 60″): no object'
  - 'Gaia DR4 science alerts: local copy of the DR4 alerts table (10,856 alerts): no alert for this source_id and none within 60″. Gaia alerts website: FAILED (no connection, three attempts on 2026-12-11)'
  - 'Gaia DR4 variability tables (2026-12-11): REACHED: phot_variable_flag VARIABLE, best class ''SOLARLIKE'' (score 1.00); rows in the rotation-modulation, short-timescale and unsupervised tables; the multi-class classifier assigns no best class (its cataclysmic-variable score is 0.001). No row in the eclipsing-binary, young-star, long-period, microlensing, flare, planetary-transit or compact-companion tables'
  - 'FAILED on 2026-12-11: Fink broker (no connection), ANTARES (HTTP 500), Lasair (requires a login; not used), the ASAS-SN, ATLAS and ZTF variable-star catalogues on VizieR, ROSAT and XMM slew catalogues. REACHED with no source at the position: SNAD, Chandra CSC2, XMM DR13, GALEX, LAMOST DR7'
  - 'NOT SEARCHED: ASAS-SN Sky Patrol and ATLAS forced photometry, photographic plates, catalogues of cataclysmic variables other than VSX, the journal literature beyond web searches for the ZTF name and coordinates (2026-12-11, nothing found) and the checker''s exact-designation query'
  - 'Skydex: 432 findings at repository commit 95cd53f (2026-12-11T21:53:29Z): no shared identifier, no finding within 10′'
  - 'Skydex checker scripts/check_finding.py (same commit), run 2026-12-11 23:41 UTC, no hard failure. Internal skydex dedup: CLEAR; SIMBAD (host / object class): UNAVAILABLE (SIMBAD timeout/error: HTTP Error 404: Not Found); Gaia DR3 (all-sky star / blend): HOST_CATALOGUED (Gaia DR3 4157697328037149440 (G=16.24) @ 0.0"); Gaia DR3 & DR4 NSS orbits: CLEAR; AAVSO VSX (variable stars): UNAVAILABLE (VizieR VSX timeout/error: HTTP Error 404: Not Found); ALeRCE / ZTF (transients/alerts): MATCH_FOUND (ZTF18abcvvmg (stellar, ndet=62) @ 0.0"); NED (extragalactic / lenses / AGN): MATCH_FOUND (2MASS J18142823-0942394 (Extragalactic) @ 0.2"); Literature (OpenAlex / arXiv): CLEAR. NED''s entry at 0.2″ is the 2MASS point source itself, with no object type (NED position query, 2026-12-11 23:33 UTC: REACHED), not a galaxy identification. Where this run shows SIMBAD as unavailable, the separate SIMBAD query listed above was reached'
  result: 'No catalogue or registry that was reached gives this source a type, and no report of its fades was found. It is not unknown as a variable: the ZTF alert stream has carried it since 2018 as ZTF18abcvvmg with no classification, an automatic broker classifier favours ''CV/Nova'', and Gaia DR4 flags it VARIABLE (best class ''SOLARLIKE''). What is offered is the sixteen-year light curve with three low states, the dust argument and the candidate classification. Several services could not be reached and are listed as failed, which is not the same as a non-match; dedicated cataclysmic-variable lists other than VSX were not searched.'
reported_to: not yet (AAVSO VSX would be the natural register for a new variable; nothing has been submitted)
---

A **candidate**. The fades are well measured; what the object is rests on indirect arguments, because there is no spectrum.

## Evidence

**How it was found.** In a search of Gaia DR4's per-source photometric statistics for deep, one-way or dip-like changes (bright state G < 17, range of at least 2 mag, smooth light curve), followed by a look at every public survey of the position.

**The fades are real and on the star.** Four surveys with different telescopes record them (Pan-STARRS, Gaia, ZTF, and the infrared WISE satellite). Gaia's on-board detections at minimum (G > 18, 8 transits) sit within 0.17″ of the catalogue position (median 0.10″; bright-state median 0.09″). The nearest Gaia sources, 3.95″ and 5.56″ away, are 4 mag fainter and constant (rms 0.05 and 0.07 mag). RUWE is 1.00 and there is no orbit solution.

**Event A, 2010–11 (Pan-STARRS).** 0.4–0.6 mag down in y at 2010.24, about 1 mag down in g, r, i at 2010.42–2010.44, then 4.1 mag down in z at 2010.67, and 3.2 (z), 4.7 (i) and 4.7 (g) mag down at 2011.29–2011.41; 1.4 mag down in r at 2011.52 and back to normal at 2011.64. unWISE: W1 13.76 at 2010.23, not detected (fainter than about 15.6) at 2010.73.

**Event B, 2018–21 (Gaia, ZTF).** A slow slide from 2016.8, 0.7–1.0 mag down through 2018; Gaia G 20.80 at 2019.12 (4.6 mag down, three transits to 2019.26), ZTF r 4.9 mag down at 2019.25; a partial recovery to 2.0–2.6 mag down at 2019.63–2019.77, where the Gaia series ends; a single ZTF g point 3.4 mag down at 2021.49; normal at 2022.47. W1 not detected at 2019.23, 2019.68 and 2020.68.

**Event C, from late 2025 (ZTF alerts).** About 0.5 mag down through 2024.1–2025.1, 0.8 down at 2025.76, and in all 35 alerts between mid-January and 2026-03-10 either 3.0–3.9 mag down (10) or missing altogether from the image (25). Nothing public after 2026-03-10: the present state is unknown.

**No colour change.** Gaia: d(BP−RP)/dG = +0.046 ± 0.030 for 16 < G < 19 (66 transits), where dust like that between the stars would give +0.53. In late 2019 the mean BP−RP is 1.58 (5 transits at G 18.2–18.9) against 1.50 when bright; such dust would have made it about 2.6. Pan-STARRS: g and i equally deep (4.65 and 4.67 mag) in mid-2011. The 3.4 µm light disappears as well, and never brightens.

**Dust in front, and what is left.** Gaia's own fit, which assumes a normal single star, gives E(BP−RP) = 0.41 and needs [M/H] = −1.56. But 25 other stars within 6′ at 500–900 pc have a median E(BP−RP) of 1.19 (1.08–1.28), and 17 stars at 250–500 pc already have 0.92: the dust is in front of this star. With it removed the object has (BP−RP)₀ ≈ 0.30 and M_G ≈ 4.9, blue and about 2 mag below the main sequence at that colour. That is where nova-like cataclysmic variables in their bright state lie.

**Other pointers.** Flickering: Gaia G scatters by 0.11 mag rms (up to 0.26) within groups of transits less than two days apart, against per-transit errors of about 0.01; ZTF r scatters by 0.06 mag within a night against errors of 0.02. No infrared excess (CatWISE W1−W2 = 0.11, K−W1 = 0.18, consistent with reddening alone). Hα in Gaia's low-resolution spectra: pseudo-equivalent width −0.90 ± 0.65 nm, 1.4σ, **not a detection**.

**Weak points.** (1) No spectrum; the classification is indirect. (2) The dust argument uses neighbouring stars; a hole in the dust at this exact position would undo it. (3) Coverage is thin where it matters: the bottom of event A rests on four good Pan-STARRS epochs, and two z-band measurements one day apart in April 2011 differ by 1.5 mag (the fainter one fails the quality cut); between 2019.9 and 2022.4 there is one optical measurement, so 'faint until 2021' rests on that point and on one infrared non-detection. (4) The star was already 0.7–1.0 mag below normal for months before event B, so event boundaries are a matter of definition; the intervals quoted (about 8 and 7 years between onsets) are read from the light curve, not fitted. (5) No control sample or false-alarm rate applies to a single object.

## Measured

| Quantity | Value | Source |
|---|---|---|
| Position (ICRS) | 273.61762°, −9.71100° (18h14m28.2s, −09°42′40″) | Gaia DR4 |
| Parallax, proper motion | 1.520 ± 0.048 mas (658 pc); −2.41, −8.31 mas/yr; RUWE 1.00 | Gaia DR4 |
| Normal brightness | G 16.24; ZTF r 16.18, g 17.06; Pan-STARRS g 16.89, r 16.14, i 15.79, z 15.57, y 15.41; W1 13.49 | medians of quiet stretches |
| Bright-state colour | BP−RP = 1.49 (rms 0.04) | Gaia |
| Deepest detections | Pan-STARRS i 20.46 (4.67 down, 2011.39), g 21.54 (4.65 down, 2011.41); Gaia G 20.80 (2019.12); ZTF r 21.06 (4.88 down, 2019.25) | |
| Colour slope | d(BP−RP)/dG = +0.046 ± 0.030 (bootstrap), 66 transits, 16 < G < 19 | Gaia epoch photometry |
| unWISE W1 | 13.76 (2010.23), 13.49 (2017.23); not detected, fainter than about 15.6–15.8, at 2010.73, 2019.23, 2019.68, 2020.68 | limits are estimates from the catalogue depth |
| Near-infrared | UKIDSS 2008.41: J 14.513, H 14.047, K 13.809; 2MASS 2000.47: J 14.79, H 14.45, K 14.08 | 2MASS is 0.27–0.40 mag fainter in all bands |
| Sight-line reddening | E(BP−RP) 1.19 (1.08–1.28), 25 stars at 500–900 pc within 6′; 0.92 at 250–500 pc (17 stars) | Gaia DR4 parameters of neighbours |
| ZTF alerts | 62 since 2018-06; last public alert 2026-03-10 | ALeRCE |

## Inferred

- **Most likely a cataclysmic variable of the VY Sculptoris kind**: a white dwarf taking gas from a small companion through a bright disc; now and then the gas supply drops and the system falls 3–6 mag for weeks to years. Depth, lack of colour change, irregular recurrence, the slow slide beforehand, flickering, the blue colour and luminosity after dust correction all fit. This is a known class (dozens of such stars), so the claim is that this object belongs to it and is unlisted, not that it is a new kind of object.
- **The dust correction is an inference** from neighbours, and M_G ≈ 4.9 depends on it (A_G = 1.89 × E(BP−RP) = 2.25).
- **The alternative**, an ordinary K dwarf (which is what Gaia's own fit describes) repeatedly hidden by an opaque, colourless screen, would need the star to sit in a gap in the dust, and a screen with fuzzy edges that returns at unequal intervals for unequal lengths of time. Not excluded.
- A young star with a disc is disfavoured by the absence of infrared excess and of any star-forming cloud or co-moving group nearby; collision debris by the absence of any infrared brightening.
- The fainter 2MASS magnitudes of 2000 may be another shallow dimming or the effect of crowding; not decided.

## Confidence

- That the three fades are real and belong to this star: very high (four surveys, positions at minimum, constant neighbours). Judgment based on those checks.
- That it is a VY Scl-type cataclysmic variable: about 80%. **A judgment, not a computed probability.**
- That it is an ordinary star occulted by an opaque screen: about 10%. **A judgment.** The remainder is for something not thought of.
- That it is unlisted as a variable of any named type: true for the catalogues reached on the dates given; several were not reached.

## Left out

- 39 measurements that fail the surveys' own quality flags (Pan-STARRS psfQfPerfect ≤ 0.85, ZTF catflags ≠ 0) are in the attached table but not plotted.
- 30 ZTF alerts in which the star is missing from the image (25 of them in 2026) carry no measured magnitude; the table stores a placeholder of 20.0 for them, flagged as limits, and they are **not plotted**.
- The near-infrared points (2MASS, UKIDSS) have no 'normal level' and are not plotted.
- The first report listed a neighbour 1.25″ away; it has two Pan-STARRS g detections on one night and no Gaia or UKIDSS counterpart, and is treated as an artefact.
- Not obtained: ASAS-SN and ATLAS photometry, ZTF data after March 2026, any spectrum, any fast photometry.

## Open questions

- **A spectrum** decides it: emission lines of hydrogen and helium for a cataclysmic variable; an ordinary K-star absorption spectrum for the occultation reading.
- A night of fast photometry: flickering and an orbital period of a few hours.
- Is the third low state still going on? The field is behind the Sun until about February 2027.
- X-ray emission: the position is in the half of the sky not covered by the public eROSITA release.

## Reproduce

`python3 findings/code/gaia-dr4-ztf18abcvvmg-low-states/recompute.py` (Python 3, standard library) reads the attached light-curve tables and prints the normal levels, the depth and coverage of each event, the colour slope and the absolute magnitude under both dust values. The tables were built from the public archives named in `README.md`; the fetching scripts are not in this repository.

## Corrections

None yet.
