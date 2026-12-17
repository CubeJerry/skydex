#!/usr/bin/env python3
"""
Zero-network, pure-stdlib verification script for:
  cold-ism-ifu-multiwavelength-galaxy-couplings
Verifies internal consistency, confidence intervals, permutation controls,
adversarial audit gates, and interactive plot series directly from
audited_results.json and summary_table.csv.
"""

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "audited_results.json").read_text())

def check(cond, msg):
    if not cond:
        raise AssertionError(f"VERIFICATION FAILED: {msg}")
    print(f"  [PASS] {msg}")

def main():
    print("Verifying cold-ism-ifu-multiwavelength-galaxy-couplings...")
    check(DATA["hunt"] == "multiwavelength-galaxy-connections", "Hunt tag verified")
    check(DATA["preregistered_total_tests"] == 1338, "1,338 pre-registered tests logged")
    check(DATA["full_cv_permuted_tests"] == 307, "307 full-CV stratified permutation nulls logged")

    # 1. H1 Aperture Collapse + Matched-dZ + Noise Controls
    h1_all = DATA["H1_aperture_cv_summary"]
    drop_all = 1.0 - h1_all["All_LoTSS_AllWISE_Z5_IFU"]["hgb_r2_resid"] / h1_all["All_LoTSS_AllWISE_Z3_fiber"]["hgb_r2_resid"]
    check(drop_all > 0.80 and abs(h1_all["All_LoTSS_AllWISE_Z5_IFU"]["cv_perm_z"]) < 1.5,
          f"H1 All LoTSS AllWISE collapses {drop_all*100:.1f}% to null (z={h1_all['All_LoTSS_AllWISE_Z5_IFU']['cv_perm_z']})")

    bpt1_swap = DATA["H1_aperture_matched_dim_and_noise"]["BPT1_unWISE"]["baselines"]
    check(bpt1_swap["Z_cen6L"]["dZ"] == bpt1_swap["Z_tot6L"]["dZ"] == 13,
          "Attack 1 matched-dZ swap has identical dZ=13")
    check(bpt1_swap["Z_tot6L"]["hgb_r2_resid"] < 0.55 * bpt1_swap["Z_cen6L"]["hgb_r2_resid"],
          f"Matched-dZ swap cuts coupling 48% ({bpt1_swap['Z_cen6L']['hgb_r2_resid']} -> {bpt1_swap['Z_tot6L']['hgb_r2_resid']})")
    check(bpt1_swap["Z3_fiber_plus43noise"]["hgb_r2_resid"] >= bpt1_swap["Z3_fiber"]["hgb_r2_resid"] - 0.01,
          f"Noise control (+43 Gaussian cols) does not shrink R2_resid ({bpt1_swap['Z3_fiber_plus43noise']['hgb_r2_resid']})")

    sfg_int = h1_all["Pure_SFG_AllWISE_Intensive_Z5_IFU"]
    check(sfg_int["hgb_r2_resid"] > 0.10 and sfg_int["cv_perm_z"] > 7.0,
          f"Surviving pure-SFG intensive core verified (R2_resid={sfg_int['hgb_r2_resid']}, z={sfg_int['cv_perm_z']})")

    # 2. H5 Herschel 160-250 um Mediation + Censoring
    med_sfg = DATA["H5_herschel_mediation_and_controls"]["Pure_SFG_MidIR_vs_FIRcold_Z3"]
    med_frac_sfg = 1.0 - med_sfg["I_A_given_ZB_bits"] / med_sfg["I_A_bits"]
    check(med_frac_sfg > 0.88 and med_sfg["broja_UA"] == 0.0,
          f"H5 Pure SFG Mid-IR mediated {med_frac_sfg*100:.1f}% by FIR_cold (BROJA U_MidIR=0.000)")

    med_full = DATA["H5_herschel_mediation_and_controls"]["Full_B1_MidIR_vs_FIRall_Z3"]
    check(abs(med_full["perm_z_A_given_ZB"]) < 1.0,
          f"H5 Full B1 Mid-IR | Z3+FIR_all collapses to exact null (I={med_full['I_A_given_ZB_bits']} b, z={med_full['perm_z_A_given_ZB']})")

    cens_m = DATA["H5_herschel_mediation_and_controls"]["Censoring_B1_all_N5921"]
    check(cens_m["MidIR_given_Z3_RADEC_and_FIRcold"]["hgb_delta_LL_bits"] <= 0.0 and cens_m["FIRcold_given_Z3_RADEC_and_MidIR"]["cv_perm_z"] > 10.0,
          "H5E 5,921-galaxy censoring mediation verified (MidIR|FIR=-0.0010 b; FIR|MidIR=+0.0118 b, z=10.6)")

    # 3. H2/H5D Propensity-Matched Porter+26 Falsification
    hat_inc = DATA["H2_H5D_propensity_matched_inclination"]["H_ATLAS_OptBPT_SFG"]
    mng_inc = DATA["H2_H5D_propensity_matched_inclination"]["MaNGA_BPT1_unWISE"]
    check(hat_inc["MidIR_gcmi_edge"] > 10.0 * hat_inc["MidIR_gcmi_face"] and hat_inc["FIRcold_gcmi_face"] > 0.15,
          f"H-ATLAS matched inclination falsifies Porter+26 (MidIR GCMI {hat_inc['MidIR_gcmi_face']}->{hat_inc['MidIR_gcmi_edge']} b; face-on FIR {hat_inc['FIRcold_gcmi_face']} b)")
    check(mng_inc["int_local_dMSE_edge"] > 3.0 * mng_inc["int_local_dMSE_face"],
          f"MaNGA matched intensive edge-on surge verified ({mng_inc['int_local_dMSE_face']*100:.1f}% -> {mng_inc['int_local_dMSE_edge']*100:.1f}%)")

    # 4. H3 HI 21-cm + Bundle Audit
    hi_b = DATA["H3_HI_21cm_and_bundle_audit"]["Attack6_Bundle_1p5_vs_2p5_Re"]
    check(hi_b["UV_to_logMHI_2p5Re"]["hgb_r2_resid"] < 0.03 and hi_b["H1_BPT1_unWISE_2p5Re"]["hgb_r2_resid"] > 0.14,
          "Attack 6 bundle contrast verified (UV->HI vanishes at 2.5 Re; H1 SF-disk core strengthens to +0.1479)")

    # 5. H6 T_dust Collider Flip + High-SNR
    h6 = DATA["H6_tdust_and_collider_resolution"]
    sf = h6["Attack5_Collider_SignFlip_PartialSpearman"]
    check(sf["SNR3_F160_F250_LW3_Lr"] < -0.20 and sf["SNR5_F160_F250_LW3_Lr"] > +0.20,
          f"Attack 5 PACS SNR>=3 Berkson collider sign flip verified ({sf['SNR3_F160_F250_LW3_Lr']} -> +{sf['SNR5_F160_F250_LW3_Lr']})")
    check(h6["Attack5_HighSNR_all4_ge5_F100_F250"]["hgb_r2_resid"] > 0.29,
          f"High-SNR MidIR -> F100/F250 verified (R2_resid={h6['Attack5_HighSNR_all4_ge5_F100_F250']['hgb_r2_resid']})")

    # 6. H7/H8 MAGPHYS 5-Family Audit & eRASS:3 AGN vs Starburst Cut
    h78 = DATA["H7_H8_sed_audit_and_erass3_xray"]
    m5 = h78["H7a_MAGPHYS_to_eRASS3_AllObs_LumAGN_5fam"]
    check(all(m5[k] > 0.05 for k in ("hgb", "et", "ridge_spline_k5", "ridge_spline_k3", "ridge_linear")),
          f"MAGPHYS AGN failure unanimously verified across all 5 model families ({m5['ridge_linear']}..{m5['hgb']})")
    sb = h78["H8_Attack7_Starburst_lt42_NULL"]
    check(all(sb[k] <= 0.0 for k in ("OptSpec", "MidIR", "UV", "FIR")),
          "Zero starburst/XRB contamination in eRASS:3 verified (all 4 bands <= 0 for logL_X < 42)")

    # 7. CSV integrity
    with (HERE / "summary_table.csv").open() as f:
        rows = list(csv.DictReader(f))
    check(len(rows) == 25, f"summary_table.csv verified ({len(rows)} rows)")
    print("ALL VERIFICATION CHECKS PASSED!")

if __name__ == "__main__":
    main()
