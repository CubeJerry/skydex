Supporting files for the research note
"Cosmological time dilation at 1.2 < z < 2.3 from the light-curve widths of HST Type Ia supernovae in public photometry"
Ashar Ahmed Fazal, 11 December 2026

Contents
  tables/hst_per_object.csv   one row per Pantheon+ HST supernova at z > 1.2 (19 rows; column 'measurable' marks the 15 used)
  tables/note_summary.json    the numbers quoted in the note
  figure/width_vs_redshift_note.png   Figure 1 of the note
  scripts/                    Python scripts (numpy, scipy, pandas, astropy, matplotlib); they expect to live in a folder
                              named scripts/ and write to ../results/sn_time/ relative to that folder

Columns of hst_per_object.csv
  z_reference         points-weighted mean redshift of the DES reference supernovae
  width_ratio         observer-frame width of the HST supernova divided by that of the DES reference at the same
                      rest wavelength (measurement error only in width_ratio_err)
  expected_ratio_b1   (1+z)/(1+z_reference), the expectation for standard time dilation
  exponent_q          the supernova's own exponent: ln(width_ratio)/ln(expected_ratio_b1)
  secure_redshift     quoted redshift error <= 0.005
  coverage_sample     secure redshift, >= 8 detections (S/N > 3), >= 1 before and >= 2 after the fitted peak

Public inputs (anonymous downloads, about 75 MB)
  DES-SN5YR, https://github.com/des-science/DES-SN5YR (main branch):
    0_DATA/DES-SN5YR_DES/DES-SN5YR_DES_HEAD.FITS.gz and ..._PHOT.FITS.gz
    3_CLASSIFICATION/DES_classification.csv
    4_DISTANCES_COVMAT/DES-Dovekie_Metadata.csv
    2_LCFIT_MODEL/SALT3.DOVEKIE/salt3_template_0.dat.gz, salt3_template_1.dat.gz, salt3_color_correction.dat.gz
      -> results/sn_time/data/des/ (the SALT3 files in results/sn_time/data/salt3/)
  DECam filter curves: Images/DECamData.txt from https://github.com/ryanwhite1/DES-Time-Dilation
      -> results/sn_time/data/white2024/
  Pantheon+, https://github.com/PantheonPlusSH0ES/DataRelease (main branch):
    Pantheon+_Data/1_DATA/photometry/PS1_HST_COMBINED_TEXT_DS17/ (56 files), 4_DISTANCES_AND_COVAR/Pantheon+SH0ES.dat,
    2_CALIBRATION/SNANA_kcor/kcor_PS1_HST_ADAMRECAL.input and the HST filter curves it names
      -> fetched by sntd_fetch_step23.py (give it the GitHub directory listing of PS1_HST_COMBINED_TEXT_DS17 as JSON;
         it also fetches a superluminous-supernova catalogue that this note does not use) and by sntd_hst_prep.py

Run order (from the folder that contains scripts/)
  1. python scripts/sntd_fetch.py URL OUTFILE ...            download the DES and SALT3 files listed above
  2. python scripts/sntd_fetch_step23.py LISTING.json        Pantheon+ HST photometry; then fetch kcor_PS1_HST_ADAMRECAL.input
                                                              with sntd_fetch.py into results/sn_time/data/pantheon/
  3. python scripts/sntd_des_prep.py                         compact DES light curves (results/sn_time/des_lc.npz)
  4. python scripts/sntd_sim.py 1 1 results/sn_time/sim/tmp.npz     first call also writes the flux calibration
  5. python scripts/sntd_bandmodel.py                        filter mean wavelengths, standard-supernova peak fluxes
  6. python scripts/sntd_des_gp.py                           Gaussian-process peak and width of every DES supernova-band
  7. python scripts/sntd_hst_prep.py                         HST photometry table and filter mean wavelengths
  8. python scripts/sntd_hst_fit.py                          per-supernova fit against DES references (hst_fit.csv)
  9. for b in 0 1: python scripts/sntd_sim.py $b 101 results/sn_time/sim/keep_b$b.npz malmquist
                   python scripts/sntd_des_gp.py results/sn_time/sim/keep_b$b.npz results/sn_time/sim/keep_b${b}_gp.csv
 10. python scripts/sntd_step2.py                            exponent, bootstrap, reference bootstrap, HST simulations (step2.json)
 11. python scripts/sntd_hst_selsim.py 60                    selection simulation (hst_selection_sim.json)
 12. python scripts/sntd_step2_restricted.py                 secure-redshift and coverage subsets (step2_restricted.json)
 13. python scripts/sntd_note_table.py ; python scripts/sntd_note_pdf.py     tables, figure and PDF of the note
Step 13 also reads the DES-only results (summary.json, step1_real.json, step1_dedilate.json, des_width_persn.csv),
which come from the DES analysis and are not reproduced by this archive; the scripts for that part are available on request.

Random numbers: simulations and Monte Carlo errors use fixed seeds, the bootstrap of the DES references uses seeds 0-24.
The analysis code was written and run with an AI coding assistant under the author's direction.
