---
id: roman-wfi-hot-pixel-false-transients
name: Six Phantom Transients in Roman's Deep Field
short_description: Six supernova-like sources in Roman's deep-field catalogues are hot detector pixels; four tests expose them
subtitle: Roman WFI commissioning programme 1084, F158, romancal 1.2.0 · five confirmed HOT/WARM pixels on detectors WFI04, WFI10, WFI11 and one likely case on WFI01 · a characterisation of documented pipeline behaviour, not a new kind of object
claim: 'Six supernova-like transient candidates from our own search of the Roman WFI deep field of commissioning programme 1084 (F158 magnitudes 25.1–26.0, point-like, catalogue flags clean, present on 29 October and 6 November 2026 and absent before and after) are not on the sky: five are single detector pixels flagged HOT or WARM in the exposure-level products that are nevertheless used in the Level 3 coadds, and the sixth is likely the same kind of artefact but is not confirmed. Four measurable signatures separate such sources from real transients: a fixed detector position while the sky position dithers, a colour equal to the ratio of the flux-conversion factors, HOT/WARM bits in the single-exposure catalogues, and a twin source at the sky position the same pixel points to after the telescope roll changed. That HOT and WARM pixels are not excluded from the coadds follows from the published pipeline defaults, so this is a characterisation of documented behaviour and not a discovery of a fault; it has not been reviewed by the instrument team.'
claim_type: 'data-quality characterisation: six false transient candidates of our own search traced to detector pixels (documented pipeline behaviour; no new astronomical object)'
status: candidate
kind: instrument-artefact characterisation (false transients from hot and warm detector pixels)
moving: false
batch_count: 6
discoverer: Ashar Ahmed Fazal (@asharahmed1)
discovered_date: '2026-12-10'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/roman-wfi-hot-pixel-false-transients/during.webp
    label: Roman WFI F158 coadd (Level 3), sky cell 261p72x38y66 · 29 Oct 2026 · present at centre, F158 25.6 · case 4, detector WFI10 pixel (2465, 1116)
  - src: findings/assets/roman-wfi-hot-pixel-false-transients/before.webp
    label: Roman WFI F158 coadd (Level 3), sky cell 261p72x38y66 · 14 Oct 2026 · absent · case 4, detector WFI10 pixel (2465, 1116)
  - src: findings/assets/roman-wfi-hot-pixel-false-transients/after.webp
    label: Roman WFI F158 coadd (Level 3), sky cell 261p72x38y66 · 1 Dec 2026 · absent · case 4, detector WFI10 pixel (2465, 1116)
  fov_arcsec: 6.7
  scale_label: 6.7″ across · 121 coadd pixels of 0.055″ enlarged to 512 px · N up, E left to within the tilt of the sky cell (checked against the catalogued offset from the galaxy 0.95″ to the east)
  survey: auto
  blink_surveys: []
coords:
  ra_deg: 264.068613
  dec_deg: 73.113613
  epoch_mjd: 61342.53
identifiers:
- Roman WFI programme 1084, visit 09001001001001, F158
- WFI04 pixel (2559, 1858)
- WFI04 pixel (2545, 1560)
- WFI11 pixel (2223, 1789)
- WFI10 pixel (2465, 1116)
- WFI10 pixel (809, 1136)
- WFI01 pixel (1499, 1620) (likely, not confirmed)
summary_rows:
- label: what was seen
  value: six point sources, F158 25.1–26.0, that appear and vanish within 48 days
  dim: 'absent 14 Oct (5σ limits 27.9–28.1), present 29 Oct and 6 Nov, absent 1 Dec · the sixth: present 14 and 29 Oct only · is_extended false, image_flags 0 (read back for four of the six)'
- label: 'test 1: detector position'
  value: fixed to 0.04–0.08 px while the sky position moves 0.74 px
  dim: three dithered exposures of 29 Oct, cases 1, 2 and 4 · cases 3 and 5 are detected in only one of the three exposures, so the test does not apply to them
- label: 'test 2: colour'
  value: F158 − F184 = 0.49–0.62, as a constant count rate gives (0.46–0.51)
  dim: 'predicted from the header conversion factors alone · the likely case gives 0.33 against 0.47 · a weak test by itself: many real sources have this colour'
- label: 'test 3: flags'
  value: HOT (2048) or WARM (4096) on every single-exposure detection
  dim: 13 detections of the five confirmed cases (11 on 29 Oct, 2 on 7 Nov) · the same sources carry image_flags 0 in the coadd catalogue, because Level 3 products carry no pixel flags
- label: 'test 4: twin after roll'
  value: a new source within 1 px of the predicted spot, 90–370″ away, for 5 of 6
  dim: 7 Nov, roll changed by 26° · nothing at those spots before the roll, nothing at the original spots after it · the sixth has its twin on 1 Dec only
- label: pixels
  value: WFI04 (2559, 1858), (2545, 1560) · WFI11 (2223, 1789) · WFI10 (2465, 1116), (809, 1136)
  dim: 'zero-based (x, y) in the Level 2 science array · they switch level across the gaps of 23–27 Sep, 20–22 Oct and 18–28 Nov · WFI01 (1499, 1620): likely, not confirmed'
- label: already known?
  value: the cause is documented; the consequence is not on the known-issues pages
  dim: 'handbook: only DO_NOT_USE pixels are left out of mosaics, and HOT/WARM are not in that class · open pipeline issue: Level 3 files carry no pixel flags'
viewer_data:
  export_pill: six detector pixels that switch on and off across observing gaps · DN/s above their neighbours
  plot:
    mode: timeseries
    x_label: Days since 2026-09-01 (UT)
    y_label: Pixel count rate above its row neighbours (DN/s)
    invert_y: false
    legend_pos: top-left
    y_ref: 0
    series:
    - label: WFI04 (2559, 1858)
      color: '#d9541e'
      style: points
      points:
      - [14.348, 0.685, 0.048]
      - [19.412, 0.683, 0.093]
      - [20.465, 0.476, 0.089]
      - [21.258, 0.679, 0.367]
      - [21.265, 0.728, 0.478]
      - [27.811, 0.074, 0.112]
      - [27.999, -0.053, 0.098]
      - [28.237, -0.082, 0.022]
      - [34.631, 0.044, 0.026]
      - [37.495, 0.004, 0.042]
      - [39.56, 0.056, 0.023]
      - [43.241, -0.075, 0.023]
      - [43.871, -0.028, 0.114]
      - [44.604, 0.072, 0.075]
      - [46.624, 0.093, 0.025]
      - [47.275, -0.011, 0.115]
      - [47.386, 0.123, 0.095]
      - [48.97, 0.224, 0.175]
      - [48.975, 0.314, 0.176]
      - [51.236, 3.475, 0.14]
      - [51.256, 3.143, 0.133]
      - [52.297, 3.068, 0.097]
      - [52.641, 3.37, 0.26]
      - [53.602, 3.172, 0.062]
      - [53.961, 2.654, 0.045]
      - [54.14, 4.003, 0.055]
      - [55.924, 3.168, 0.03]
      - [56.024, 4.905, 0.04]
      - [57.901, 3.875, 0.072]
      - [58.578, 3.478, 0.023]
      - [59.413, 3.397, 0.092]
      - [61.425, 2.327, 0.056]
      - [66.167, 3.147, 0.024]
      - [70.898, 2.852, 0.041]
      - [75.456, 3.363, 0.088]
      - [78.815, 2.435, 0.093]
      - [78.885, 2.201, 0.086]
      - [88.789, 1.017, 0.128]
      - [88.945, 0.525, 0.122]
      - [89.79, 0.004, 0.08]
      - [91.207, -0.09, 0.024]
      - [97.038, 0.026, 0.026]
    - label: WFI04 (2545, 1560) · shown ÷ 10 (reads 20–27 DN/s when on)
      color: '#7c3aed'
      style: points
      points:
      - [14.348, 0.449, 0.005]
      - [19.412, 0.382, 0.009]
      - [20.465, 0.45, 0.009]
      - [21.258, 0.515, 0.037]
      - [21.265, 0.508, 0.048]
      - [27.811, -0.035, 0.011]
      - [27.999, -0.04, 0.01]
      - [28.237, -0.058, 0.002]
      - [34.631, 0.088, 0.003]
      - [37.495, -0.004, 0.004]
      - [39.56, 0.035, 0.002]
      - [43.241, -0.001, 0.002]
      - [43.871, -0.03, 0.011]
      - [44.604, -0.022, 0.008]
      - [46.624, -0.016, 0.003]
      - [47.275, 0.079, 0.011]
      - [47.386, 0.072, 0.01]
      - [48.97, -0.032, 0.018]
      - [48.975, 0.036, 0.018]
      - [51.236, 2.654, 0.014]
      - [51.256, 2.74, 0.013]
      - [52.297, 2.215, 0.01]
      - [52.641, 2.324, 0.026]
      - [53.602, 2.499, 0.006]
      - [53.961, 2.233, 0.004]
      - [54.14, 1.959, 0.006]
      - [55.924, 2.333, 0.003]
      - [56.024, 2.372, 0.004]
      - [57.901, 2.375, 0.007]
      - [58.578, 2.263, 0.002]
      - [59.413, 2.552, 0.009]
      - [61.425, 2.144, 0.006]
      - [66.167, 2.363, 0.002]
      - [70.898, 2.516, 0.004]
      - [75.456, 2.261, 0.009]
      - [78.885, 2.489, 0.009]
      - [88.789, 4.255, 0.013]
      - [88.945, 2.645, 0.012]
      - [89.79, 1.212, 0.008]
      - [91.207, 1.134, 0.002]
      - [97.038, 1.147, 0.003]
    - label: WFI11 (2223, 1789)
      color: '#0e9f6e'
      style: points
      points:
      - [14.348, 0.088, 0.046]
      - [19.412, 0.037, 0.087]
      - [20.465, -0.061, 0.081]
      - [21.258, -0.064, 0.47]
      - [27.811, 0.074, 0.104]
      - [27.999, 0.054, 0.08]
      - [28.237, 0.059, 0.022]
      - [34.631, 0.141, 0.026]
      - [37.495, 0.0, 0.038]
      - [39.56, -0.007, 0.023]
      - [43.241, -0.019, 0.022]
      - [43.871, 0.513, 0.094]
      - [44.604, 0.091, 0.072]
      - [46.624, 0.051, 0.024]
      - [47.275, 0.072, 0.105]
      - [47.386, -0.039, 0.085]
      - [48.97, 0.339, 0.173]
      - [48.975, -0.201, 0.155]
      - [51.236, 1.603, 0.107]
      - [51.256, 1.443, 0.109]
      - [52.297, 1.285, 0.149]
      - [52.641, 1.718, 0.194]
      - [53.602, 1.727, 0.057]
      - [53.961, 1.672, 0.04]
      - [54.14, 1.273, 0.052]
      - [55.924, 1.582, 0.048]
      - [56.024, 1.594, 0.03]
      - [57.901, 1.27, 0.068]
      - [58.578, 1.438, 0.022]
      - [59.413, 0.882, 0.082]
      - [61.425, 1.449, 0.052]
      - [66.167, 1.218, 0.022]
      - [70.898, 1.46, 0.044]
      - [75.456, 1.389, 0.081]
      - [78.815, 1.589, 0.083]
      - [78.885, 1.217, 0.076]
      - [88.789, 5.669, 0.113]
      - [88.945, 4.217, 0.108]
      - [89.79, 3.163, 0.071]
      - [91.207, 3.267, 0.022]
      - [97.038, 3.028, 0.023]
    - label: WFI10 (2465, 1116)
      color: '#2563eb'
      style: points
      points:
      - [14.348, 1.341, 0.045]
      - [19.412, 1.165, 0.085]
      - [20.465, 1.335, 0.081]
      - [21.258, 1.671, 0.382]
      - [21.265, 1.769, 0.477]
      - [27.811, 0.068, 0.106]
      - [27.999, -0.071, 0.089]
      - [28.237, -0.059, 0.021]
      - [34.631, -0.093, 0.023]
      - [37.495, -0.114, 0.047]
      - [39.56, -0.039, 0.02]
      - [43.241, -0.018, 0.02]
      - [43.871, 0.03, 0.099]
      - [44.604, -0.044, 0.066]
      - [46.624, 0.087, 0.023]
      - [47.275, -0.232, 0.108]
      - [47.386, -0.081, 0.09]
      - [48.97, -0.055, 0.163]
      - [48.975, -0.234, 0.16]
      - [51.236, 0.163, 0.115]
      - [51.256, 0.078, 0.11]
      - [52.297, 0.379, 0.083]
      - [52.641, 1.039, 0.194]
      - [53.602, 1.116, 0.054]
      - [53.961, 0.992, 0.038]
      - [54.14, 0.883, 0.05]
      - [55.924, 1.034, 0.04]
      - [56.024, 1.056, 0.032]
      - [57.901, 1.074, 0.065]
      - [58.578, 0.92, 0.02]
      - [59.413, 1.07, 0.081]
      - [61.425, 0.991, 0.049]
      - [66.167, 0.235, 0.02]
      - [70.898, 0.272, 0.022]
      - [75.456, 0.187, 0.078]
      - [78.815, 0.057, 0.082]
      - [78.885, 0.368, 0.08]
      - [88.789, 2.64, 0.113]
      - [88.945, 0.404, 0.11]
      - [89.79, -0.32, 0.071]
      - [91.207, 0.655, 0.022]
    - label: WFI10 (809, 1136)
      color: '#b45309'
      style: points
      points:
      - [14.348, -1.02, 0.045]
      - [19.412, -0.971, 0.085]
      - [20.465, -0.928, 0.081]
      - [21.258, -0.96, 0.382]
      - [21.265, -0.161, 0.477]
      - [27.811, -0.246, 0.106]
      - [27.999, -0.117, 0.089]
      - [28.237, -0.024, 0.021]
      - [34.631, -0.093, 0.023]
      - [37.495, -0.095, 0.047]
      - [39.56, -0.064, 0.02]
      - [43.241, -0.109, 0.02]
      - [43.871, -0.009, 0.099]
      - [44.604, -0.341, 0.066]
      - [46.624, -0.079, 0.023]
      - [47.275, 1.001, 0.108]
      - [47.386, -0.116, 0.09]
      - [48.97, 0.233, 0.163]
      - [48.975, -0.055, 0.16]
      - [51.236, 0.634, 0.115]
      - [51.256, 1.571, 0.11]
      - [52.297, 0.679, 0.083]
      - [52.641, 1.067, 0.194]
      - [53.602, 1.235, 0.054]
      - [53.961, 1.247, 0.038]
      - [54.14, 1.184, 0.05]
      - [55.924, 1.502, 0.04]
      - [56.024, 1.308, 0.032]
      - [57.901, 1.157, 0.065]
      - [58.578, 1.272, 0.02]
      - [59.413, 1.039, 0.081]
      - [61.425, 1.101, 0.049]
      - [66.167, 1.212, 0.02]
      - [70.898, 1.158, 0.022]
      - [75.456, 1.16, 0.078]
      - [78.815, 0.994, 0.082]
      - [78.885, 0.934, 0.08]
      - [88.789, 6.801, 0.113]
      - [88.945, 2.694, 0.11]
      - [89.79, 0.277, 0.071]
      - [91.207, 0.33, 0.022]
      - [97.038, 0.174, 0.036]
    - label: 'WFI01 (1499, 1620) · likely, not confirmed: no excess at this pixel in these exposures'
      color: '#6b7280'
      style: points
      points:
      - [14.348, -0.092, 0.046]
      - [34.631, -0.087, 0.023]
      - [37.495, -0.056, 0.038]
      - [39.56, -0.062, 0.02]
      - [43.241, -0.053, 0.02]
      - [44.604, 0.115, 0.063]
      - [46.624, -0.078, 0.022]
      - [52.297, 0.001, 0.09]
      - [52.641, -0.044, 0.29]
      - [53.602, -0.104, 0.052]
      - [53.961, -0.087, 0.036]
      - [54.14, -0.052, 0.048]
      - [55.924, -0.078, 0.028]
      - [56.024, -0.014, 0.026]
      - [57.901, 0.085, 0.067]
      - [58.578, -0.075, 0.019]
      - [61.425, -0.115, 0.047]
      - [66.167, -0.052, 0.019]
      - [70.898, -0.105, 0.023]
      - [91.207, -0.063, 0.021]
      - [97.038, -0.021, 0.024]
reproduce:
  command: python3 findings/code/roman-wfi-hot-pixel-false-transients/recompute.py
  files:
  - path: findings/code/roman-wfi-hot-pixel-false-transients/recompute.py
    label: Recomputes the predicted colour, the position scatter, the pixel levels per period and the twin counts (standard library only)
  - path: findings/code/roman-wfi-hot-pixel-false-transients/catalog.csv
    label: 'The six cases: sky position, detector pixel, flags, magnitudes per visit, twin position and magnitudes, colours, pixel levels'
  - path: findings/code/roman-wfi-hot-pixel-false-transients/pixel_rate_history.csv
    label: Count rate of each of the six pixels above its neighbours in 44–45 sky exposures, 15 Sep to 7 Dec 2026 (the plotted points are marked)
  - path: findings/code/roman-wfi-hot-pixel-false-transients/single_exposure_detections.csv
    label: Single-exposure catalogue detections at the predicted detector positions, with flags and shape measures
  - path: findings/code/roman-wfi-hot-pixel-false-transients/twin_positions.csv
    label: Sky position each pixel points to in every exposure of five visits, and the coadd-catalogue source found there
  - path: findings/code/roman-wfi-hot-pixel-false-transients/conversion_factors.csv
    label: Flux conversion factors and pixel areas from the exposure headers, used for the colour prediction
  - path: findings/code/roman-wfi-hot-pixel-false-transients/known_check_log.csv
    label: Documentation pages, pipeline issues and searches consulted, with status
  - path: findings/code/roman-wfi-hot-pixel-false-transients/README.md
    label: Data sources, definitions and column descriptions
  repo: null
  data_inputs: 'Public Roman WFI commissioning products on the MAST cloud archive, read by range requests: programme 1084 Level 4 coadd catalogues and Level 3 coadds (F158, F184; romancal 1.2.0), Level 2 single-exposure catalogues, calibrated exposures and WCS files of visits 08002001001001, 09001001001001, 10003001001001, 12003001001001 and 13002001002001; rows of Level 2 calibrated sky exposures of 19 commissioning programmes (15 Sep to 7 Dec 2026) for the pixel histories.'
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope, Wide Field Instrument (commissioning programmes; products of the Science Operations Center at STScI, served by MAST)
  measured_by: Ashar Ahmed Fazal, with Claude (Anthropic) as AI research assistant
  found_by: 'Ashar Ahmed Fazal (@asharahmed1; X: x.com/asharahmedpy)'
data:
  survey: Roman WFI commissioning data, programme 1084 (deep field) and sky exposures of other commissioning programmes
  release: Public commissioning products as reprocessed with romancal 1.2.0 (file dates to 2026-12-07), read 2026-12-10 and 2026-12-11
  usage_rules: Public data from MAST. Acknowledge NASA, the Roman project and STScI/MAST as their citation guidelines ask.
known_check:
  date: '2026-12-12'
  sources:
  - 'STScI Roman known-issues pages (overview; WFI exposure-level data products; accessing Roman data) and the commissioning data considerations page, first published 2026-12-08, read 2026-12-12 00:26 UTC: REACHED, four pages; the words ''hot'' and ''warm'' do not occur on any of them. The nearest item is ''Limited Data Quality Flags'': ''The current set of flags is limited and does not always fully characterize the affected pixels. However, the DO_NOT_USE flag identifies all behaviors deemed unrecoverable.'''
  - 'Roman data handbook, ''Data Quality Information'' and ''Mosaic Pipeline'' pages (same hour): REACHED. They document the cause: hot and warm pixels are flagged from dark-current analysis; ''Currently, dead pixels, RC and Inverse RC pixels, telegraph pixels, and open/adjacent to open pixels have an additional DO_NOT_USE flag'' (hot and warm are not in that list); ''only pixels without the DO_NOT_USE flag are included in the output mosaic co-added product''; the resample default is good_bits = ~DO_NOT_USE; users are told they may inspect the context array and the Level 2 flags of the contributing exposures. Neither page says that such pixels can appear as point sources in the catalogues'
  - 'romancal issue tracker on GitHub (public, read anonymously 2026-12-12 00:24 UTC): REACHED. Issue #2482, ''Support propagating DQ flags from L2 to L3 images'' (opened 2026-09-30, still open): ''Our L3 files do not currently have any DQ flags.'' Pull request #2599, ''DQ Flag Propagation'' (merged 2026-12-07): adds an optional resample argument naming flags to carry into Level 3; nothing is carried by default. Issue #2312, ''Only use DO_NOT_USE in skymatch?'' (May 2026, closed): about which flags the sky-matching step uses. None of the three mentions hot or warm pixels. 8 keyword searches of the tracker (hot/warm pixel with resample, mosaic, outlier detection, catalog; good_bits; DO_NOT_USE) returned no issue or pull request about hot or warm pixels entering mosaics or catalogues'
  - 'arXiv (API, three queries on Roman, Wide Field Instrument or romancal with ''hot pixel''): REACHED, no results'
  - 'Skydex: 461 findings at repository commit f296c94 (2026-12-12T00:04:52Z): none has this artefact as its subject; 8 entries mention hot or warm pixels in passing, without pixel positions or these tests; none of the 401 findings with coordinates lies within 30″ of the six positions or of the six twin positions'
  - 'NOT SEARCHED: the Roman help desk (tickets are not public), the project''s internal issue tracker, conference talks and instrument team reports, the romancal source code beyond the defaults quoted above'
  - 'Skydex checker scripts/check_finding.py (same commit), run 2026-12-12 00:41 UTC at the position of case 4, no hard failure. Internal skydex dedup: CLEAR; SIMBAD (host / object class): UNAVAILABLE; Gaia DR3 (all-sky star / blend): CLEAR; AAVSO VSX (variable stars): CLEAR; ALeRCE / ZTF (transients/alerts): CLEAR; NED (extragalactic / lenses / AGN): CLEAR; Literature (OpenAlex / arXiv): SKIPPED. These position look-ups say nothing about a detector artefact; they are listed because the checker runs them'
  result: 'This is a characterisation, not a discovery of unknown behaviour. The documentation states the two facts that cause it (hot and warm pixels are flagged but not excluded; mosaics leave out only DO_NOT_USE pixels), and an open pipeline issue states that Level 3 products carry no pixel flags. What was not found stated in any source reached is the consequence shown here: that such pixels survive into the Level 3 mosaics and Level 4 catalogues as point-like sources with clean flags, and that when the pixels change level they imitate transients. The known-issues pages do not list it. The pixel positions, the four tests and the dates on which the pixels switched are our measurements. Sources that are not public were not searched, so the instrument team may well know all of this.'
reported_to: not yet (the Roman Help Desk at STScI would be the route; nothing has been submitted)
---

A **data-quality finding about our own false alarms**. Nothing here is a new object in the sky. The six sources below came out of our own transient search looking like supernova candidates, and five of them are certainly, the sixth probably, detector pixels. The entry is published so that others searching the same public data can recognise the pattern.

## Evidence

**How they were found.** A search of the public Level 4 coadd catalogues of Roman commissioning programme 1084 (a deep field observed repeatedly from 1 October to 7 December 2026) for compact F158 sources that are absent in early visits, present in the middle and absent again. The search was run in two passes. After automatic cuts (image edges, diffraction spikes, blends, flagged sources) the first pass left 197 candidates, among which case 4 was ranked 18th; the other five come from a second, wider pass that kept 13. All six also passed a check in the coadd pixels themselves (a point-like difference source of 12–21σ in five; an extended residual in case 2). Case 4 lies 0.95″ from a 24.7 mag galaxy and looked like a supernova with a host.

**What made them convincing.** In the coadd catalogue of 29 October each is a point source (is_extended false) of F158 25.1–26.0 with image_flags = 0, read back from our stored catalogue extracts for cases 1, 2, 3 and 6; for cases 4 and 5 this rests on the search itself, which drops flagged sources. Five are absent on 14 October to 5σ limits of 27.9–28.1, present on 29 October and 6 November, and absent on 1 December; case 6 is present on 14 and 29 October and absent from 6 November. The three images attached show case 4 on 29 October (at the centre, 0.95″ west of the galaxy), on 14 October and on 1 December. Other point-like specks in those images also differ from date to date; they were not examined.

**Test 1: the source stays on one detector pixel.** The visit of 29 October has three dithered exposures at each pointing, shifted by less than 0.1″. In the single-exposure catalogues, cases 1, 2 and 4 are detected in all three, and their detector positions agree to 0.04–0.08 px (rms), while the position a fixed point on the sky would take moves by 0.74 px between the exposures. Cases 3 and 5 are detected in only one of the three exposures, so this test says nothing for them. Because the dithers are smaller than a pixel, these three exposures put the same detector pixel on the same spot of sky. The coadd-catalogue magnitudes equal the single-exposure ones (case 1: 25.19 against 25.11, 25.16 and 25.38), so the stack was not diluted by clean pixels from other exposures at that spot.

**Test 2: the colour is that of a constant count rate.** A pixel that delivers the same counts per second whatever the filter turns into different fluxes only through the flux-conversion factors in the headers. That predicts F158 − F184 = 0.46–0.51 depending on the detector. Observed on 29 October: 0.49, 0.51, 0.55, 0.57 and 0.62 for the five confirmed cases, and 0.33 for case 6. The agreement is within about 0.1 mag for four and 0.16 mag for case 2. This test is weak when used alone, since many real sources have such a colour.

**Test 3: the single-exposure catalogues flag them.** All 13 single-exposure detections of the five confirmed cases that we read (11 on 29 October, 2 on 7 November) carry image_flags 2048 (HOT), 4096 (WARM) or both. The coadd catalogue shows 0 for the same sources.

**Test 4: the artefact follows the pixel, not the sky.** On 7 November the field was observed at a roll angle 26° different. Sending each pixel through that visit's pointing solution predicts a new sky position 90–370″ from the original. For five of the six, the 7 November catalogue has a new point source within 1.0 px of the prediction (F158 24.9–26.8) where the catalogues of 14 October, 29 October and 6 November have nothing within 4 px; and at the six original positions the 7 November and 1 December catalogues have nothing, although the pixels were still elevated on 7 November and two of them on 1 December. For case 6 there is no twin on 7 November but there is one on 1 December, 0.4 px from the prediction. By my estimate a chance match within 1 px is of order 1 in 1,000 per position (a few thousand catalogue sources per sky cell of roughly 5,000 × 5,000 px).

**Where the artefact does not appear.** The visit of 29 October has four pointings, 205–290″ apart, of three exposures each. At the other pointings the same pixels point at 15 further sky positions that we tabulated; the catalogue of that visit has nothing within 4 px at 14 of them, and at the fifteenth a 27.3 mag source that is also there on other dates. On 1 December the still-elevated pixel of case 2 has, besides its twin of 26.02, a much fainter source (27.56, 0.5 px from the prediction) at one of its three other pointings. So a hot pixel reaches the catalogue at full strength only at some positions. My reading is that those are the positions where no other exposure contributes, so that every input comes from the hot pixel and the outlier step has nothing to compare it with; the coverage maps of the coadds were not read, so this is not verified.

**The pixels themselves.** The plot shows the count rate of each pixel above its row neighbours in 44–45 sky exposures of 19 commissioning programmes (228 measurements shown; see 'Left out'). Each pixel sits at one level for weeks and steps to another across a gap in the observations: 23–27 September, 20–22 October and 18–28 November 2026. The 'transients' are the middle period. Where a pixel stayed up, so did its twin: the pixel of case 2 halves between early November and 1 December (23.6 to 11.5 DN/s, 0.78 mag) and its twin fades by 0.74 mag; the pixel of case 3 rises (1.4 to 3.2 DN/s) and its twin brightens by 0.57 mag; the pixels of cases 1 and 5 return to near zero and their twins are gone on 1 December.

**Why the pipeline lets them through (from product metadata and the documentation).** The headers of the coadds record `good_bits: ~DO_NOT_USE` for the resample step and romancal 1.2.0; the handbook says hot and warm pixels are flagged but lists other classes, not these, as also receiving DO_NOT_USE; and an open pipeline issue says Level 3 files carry no pixel flags. The outlier-rejection step compares the inputs with each other; where all of them come from the same pixel they agree (see the previous paragraph for what is and is not verified).

**Weak points.** (1) Case 6 is not pinned to its pixel: no excess is measured at WFI01 (1499, 1620) in any of the 21 usable exposures, its single-exposure flags were not read, its colour is 0.14 mag off the prediction, and its twin appears only on 1 December; a neighbouring pixel reads high in exposures of 120 s or shorter. A detector origin is likely because of that twin; which pixel, and how it behaves, is not established. (2) The catalogue flux is not a fixed fraction of the pixel's excess: converted to a count rate it is 2.0, 2.1, 1.2 and 0.9 DN/s for pixels reading 3.5, 1.4, 0.9 and 1.3 DN/s on the same day, and only 1.4 DN/s for the pixel of case 2, which reads 23 DN/s. I have no explanation for the last. (3) On 6 November, while the pixel of case 4 was changing level, its colours did not match the prediction (F158 − F184 = 0.22). (4) The Level 2 flag arrays were not read; the flags come from the single-exposure catalogues. (5) The pixel of case 4 is erratic from 28 November (2.6 and 0.4 DN/s in two exposures that day, then −0.3 and 0.7) and has no twin on 1 December. (6) Only six sources were followed up in this way; how many other catalogue sources are of this kind was not counted here.

## Measured

| Case | Detector pixel (x, y), zero-based | Sky position (ICRS, deg) | F158 on 14 Oct / 29 Oct / 6 Nov / 1 Dec | Flags in single exposures, 29 Oct | Detector-position scatter | F158 − F184 observed (predicted) | Twin: distance, F158 on 7 Nov / 1 Dec | Pixel level in four periods (DN/s above neighbours) | Attribution |
|---|---|---|---|---|---|---|---|---|---|
| 1 | WFI04 (2559, 1858) | 265.02010, +73.08274 | none / 25.19 / 24.98 / none | HOT (2048), 3 of 3 | 0.06 px | 0.57 (0.46) | 367″: 24.91 / none | 0.7 → 0.1 → 3.2 → 0.0 | confirmed |
| 2 | WFI04 (2545, 1560) | 265.01659, +73.09165 | none / 25.56 / 25.35 / none | WARM (4096), 3 of 3 | 0.08 px | 0.62 (0.46) | 362″: 25.28 / 26.02 | 4.5 → −0.1 → 23.6 → 11.5 | confirmed |
| 3 | WFI11 (2223, 1789) | 264.00992, +73.23818 | none / 25.12 / 24.80 / none | WARM (4096), 1 of 3 | one detection only | 0.55 (0.47) | 216″: 25.38 / 24.81 | 0.0 → 0.1 → 1.4 → 3.2 | confirmed |
| 4 | WFI10 (2465, 1116) | 264.06861, +73.11361 | none / 25.62 / 26.34 / none | HOT (2048), 3 of 3 | 0.04 px | 0.49 (0.51) | 90″: 26.80 / none | 1.3 → −0.1 → 0.9 → 0.2 | confirmed |
| 5 | WFI10 (809, 1136) | 263.89504, +73.10896 | none / 26.03 / 26.15 / none | HOT+WARM (6144), 1 of 3 | one detection only | 0.51 (0.51) | 171″: 25.83 / none | −1.0 → −0.1 → 1.2 → 0.3 | confirmed |
| 6 | WFI01 (1499, 1620) | 264.43662, +73.10604 | 25.57 / 25.55 / none / none | not read | not tested | 0.33 (0.47) | 91″: none / 25.27 | −0.1 → −0.1 → −0.1 → 0.0 | likely, not confirmed |

- 'none' means no catalogue source within 4 px. The four periods are: up to 22 September; 28 September to 20 October; 22 October to 18 November; from 29 November (medians of the usable exposures; n/a where there are none).
- Pixel coordinates are zero-based, x along the row and y the row number, as the pixel is addressed in the Level 2 science array (`data[y, x]`).
- Single-exposure detections of the confirmed cases have a sharpness of 1.19–1.26 (one of 13 excepted), against a median of 0.73 and a 95th percentile of 1.22 for stars in the same exposures.
- Visits: 08002001001001 (14 Oct), 09001001001001 (29 Oct), 10003001001001 (6 Nov), all at one pointing and roll 236°; 12003001001001 (7 Nov) and 13002001002001 (1 Dec) at roll 210°. Exposure time 294 s; three exposures per dither position.

## Inferred

- **Five of the six sources are produced by single detector pixels with an elevated count rate.** This follows from tests 1, 3 and 4 and the pixel histories; I regard it as established for cases 1 to 5.
- **They reach the catalogues because HOT and WARM pixels are not excluded when exposures are combined**, and are not rejected as outliers where sub-pixel dithers put the same pixel on the same sky position in every input. The first half is read from the product headers and the documentation; the second half is reasoning about the stacking, supported by the undiluted magnitudes and by the absence of the artefact at most other pointings, but not tested by reading the coverage maps or re-running the pipeline.
- **The pixels change level at the three gaps in the observing sequence.** The documentation mentions a warming of the instrument enclosure in mid-October and a later dry-out; a link between those events and the level changes is a guess.
- **Any source in these catalogues that comes from one pointing with sub-pixel dithers can be of this kind.** Whether this matters beyond programme 1084 was not examined for this entry.

## Confidence

- Cases 1 to 5 are detector artefacts: very high. For cases 1, 2 and 4 all four tests agree; for cases 3 and 5 three of the four do, plus the pixel history. A judgment based on those tests; our own first test table labelled case 5 'likely', before its pixel history was measured.
- Case 6 is a detector artefact: likely, about 3 in 4, **a judgment, not a computed probability**. Its pixel position should not be used as a mask entry.
- That the cause is the documented treatment of HOT and WARM pixels: high, but inferred from metadata and documentation.
- That this is unknown to the instrument team: no claim is made. The known-issues pages do not list it on the date read; non-public sources were not searched.

## Left out

- Measurements in exposures with a row noise above 0.5 DN/s (very short exposures and two crowded 60 s exposures) and those where a neighbouring pixel carries more than a quarter of the excess (a star on the pixel) are in the attached table, marked, and are **not plotted**. This removes every usable-looking point above 8 DN/s on the plot's scale except those of the WARM pixel of case 2, whose values are **divided by 10** in the plot so that the others remain visible; its real values are in the table.
- The exposures of 28 November, the first after the last gap, are plotted but not used for the period medians; several pixels read high and unsteady in them.
- Other sources of the same search that we set aside for other reasons (diffraction spikes, blends, image edges) are not described here.
- No statement is made about any source other than these six.
- The cut-outs show case 4 only, the one for which we stored coadd pixels at three dates.

## Open questions

- Why does the WARM pixel of case 2, at about 23 DN/s, give a catalogue source no brighter than pixels at 1–3 DN/s?
- What is the sixth case: an intermittent pixel, a neighbour of the pixel we assumed, or something else on the detector?
- How many catalogue sources in the commissioning mosaics are of this kind? A count would need the Level 2 flags of every contributing pixel, for instance through the context array of the coadds.
- Why does a hot pixel give a catalogue source at one pointing of a visit and none at the others? Reading the context arrays of the coadds would answer it.
- Do the pixels change level at the thermal events of the instrument, as the timing suggests?
- A practical check for anyone with a faint, isolated transient candidate in these data: find the detector pixel under it in each contributing exposure; if they are all the same pixel, look at the single-exposure flags and at where that pixel points in a visit with a different roll.

## Reproduce

`python3 findings/code/roman-wfi-hot-pixel-false-transients/recompute.py` (Python 3, standard library) reads the attached tables and prints the predicted colours from the conversion factors, the detector-position scatter and the shift expected for a source fixed on the sky, the catalogue fluxes expressed as count rates, the level of each pixel in the four periods, and the twin counts. The tables themselves were extracted from the public archive by range requests; the extraction scripts are not attached because they depend on a local cache, and the file names of every exposure used are in the tables.

## Corrections

None yet.
