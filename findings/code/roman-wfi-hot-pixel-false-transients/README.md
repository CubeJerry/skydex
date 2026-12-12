# Supporting files: roman-wfi-hot-pixel-false-transients

Six false transient candidates of our own search in Roman WFI commissioning programme 1084, traced to detector pixels. All data are public (MAST).

| File | Content |
|---|---|
| `catalog.csv` | One row per case. `search_label` is our internal label. `pixel_x`, `pixel_y`: zero-based detector pixel (x along the row), as addressed in the Level 2 science array `data[y, x]`. `attribution`: confirmed, or likely and not confirmed. `exposure_catalogue_image_flags_29oct`: flag values on the single-exposure detections (2048 HOT, 4096 WARM). `detector_position_scatter_px`: rms scatter of the measured detector position over the three exposures of 29 Oct (x and y in quadrature). `predicted_sky_fixed_shift_px`: largest shift, between those exposures, of the detector position a source fixed on the sky would have. `f158_mag_*`: PSF magnitude (AB) of the coadd-catalogue source within 4 px of the position, blank if none. `twin_*`: the sky position the same pixel points to in exposure 1 of visit 12003001001001 (7 Nov, new roll), its distance from the original position, and the coadd-catalogue source found there on 7 Nov and 1 Dec with its offset in coadd pixels. `predicted_f158_minus_f184` = 2.5 log10(conversion factor F184 / conversion factor F158). `catalogue_flux_as_rate_dn_s_29oct`: the 29 Oct catalogue flux divided by (conversion factor x pixel area). `pixel_excess_dn_s_29oct_f184_exposure`: the pixel's rate above its neighbours in one F184 exposure of that day. `pixel_level_*`: medians of the usable measurements in four periods. `search_*`: columns from our search table. |
| `pixel_rate_history.csv` | For each pixel and each sky exposure read: `excess_dn_s` = pixel minus the median of its row neighbours (2 to 4, or 3 to 20, pixels away) in the Level 2 calibrated image; `brightest_neighbour_excess_dn_s`; `row_noise_dn_s` (robust scatter of the rows read); `passed_neighbour_test` (False when an adjacent pixel carries more than 25% of the excess or the pixel has no value); `plotted` (passed the test and row noise below 0.5 DN/s). In the entry's plot the values of WFI04 (2545, 1560) are divided by 10. |
| `single_exposure_detections.csv` | Single-exposure catalogue sources nearest the predicted detector position in visits 09001 (29 Oct) and 12003 (7 Nov): `matched` (within 2 px), position, magnitude, signal-to-noise, `fwhm` and `sharp` as given in the catalogue, flags, and the same shape measures for stars of the exposure. |
| `twin_positions.csv` | For each case and each exposure of five visits: the sky position the pixel points to, its distance from the original position, the sky cell and cell pixel, and the coadd-catalogue source there in each of the five visits (`mag@offset`, or `none<4px`). |
| `conversion_factors.csv` | Flux conversion factor (MJy/sr per DN/s) and pixel area (sr) per detector and filter, from the exposure headers. |
| `known_check_log.csv` | Documentation pages, pipeline issues and searches consulted, with time (UTC) and status. |
| `recompute.py` | Recomputes the quoted numbers from these tables. |

The level changes are quoted for periods separated by gaps in the exposure list: 23-27 Sep, 20-22 Oct and 18-28 Nov 2026.

The analysis code was written and run with an AI coding assistant under the author's direction.
