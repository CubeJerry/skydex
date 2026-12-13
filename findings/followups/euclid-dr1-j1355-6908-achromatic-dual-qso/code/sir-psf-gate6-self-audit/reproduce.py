#!/usr/bin/env python3
"""Zero-dependency reproduction script for the PR #615 SIR + empirical PSF + Gate-6 self-audit correction."""
import csv, json, math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def p_global_poisson(n_trials, r_arcsec, bg_deg2):
    p1 = -math.expm1(-bg_deg2 * math.pi * (r_arcsec / 3600.0) ** 2)
    pg = -math.expm1(n_trials * math.log1p(-min(p1, 1.0 - 1e-15)))
    return p1, pg


def main():
    m = json.loads((HERE / "audit_metrics.json").read_text(encoding="utf-8"))
    with (HERE / "sir_hb_oiii_region.csv").open("r", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    p1_col, pg_col = p_global_poisson(m["n_parent_03m"], m["sep_arcsec"], m["local_6x6_density_deg2"]["color_matched"])
    p1_all, pg_all = p_global_poisson(m["n_parent_03m"], m["sep_arcsec"], m["local_6x6_density_deg2"]["all_color_vis_le_23p2"])

    pts_a = [[round(float(r["wavelength_A"]) / 1e4, 4), round(float(r["sig_A_e16"]), 4)]
             for r in rows if int(r["mask_A"]) == 0 and 14100.0 <= float(r["wavelength_A"]) <= 15250.0][::2]
    pts_b = [[round(float(r["wavelength_A"]) / 1e4, 4), round(float(r["sig_B_e16"]), 4)]
             for r in rows if int(r["mask_B"]) == 0 and 14100.0 <= float(r["wavelength_A"]) <= 15250.0][::2]

    out = {
        "n_parent_03m": m["n_parent_03m"],
        "psf_star_oid": m["emp_psf_deflector"]["psf_star_oid"],
        "emp_psf_vis_ba": m["emp_psf_deflector"]["bands"]["VIS"]["emp_b_over_a"],
        "emp_psf_h_ba": m["emp_psf_deflector"]["bands"]["NIR-H"]["emp_b_over_a"],
        "emp_psf_h_mid_snr": m["emp_psf_deflector"]["bands"]["NIR-H"]["midpoint_resid_snr"],
        "emp_psf_h_mid_pct_A": m["emp_psf_deflector"]["bands"]["NIR-H"]["f_mid_over_A_pct"],
        "sir_a_hb_snr": m["sir_a_hbeta"]["snr_int"], "sir_a_o3_snr": m["sir_a_oiii"]["snr_int"],
        "sir_b_hb_snr": m["sir_b_hbeta"]["snr_int"], "sir_b_o3_snr": m["sir_b_oiii"]["snr_int"],
        "p_single_col": float(f"{p1_col:.3e}"), "p_global_col": round(pg_col, 4),
        "p_single_all": float(f"{p1_all:.3e}"), "p_global_all": round(pg_all, 6),
        "gaia_offset_null_hits": m["gate6_offset_null_gaia"]["offset_hits"],
        "gaia_offset_null_n": m["gate6_offset_null_gaia"]["n_offsets"],
        "plot_series": {"comp_a": pts_a, "comp_b": pts_b},
    }
    (HERE / "reproduce_output.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "plot_series"}, indent=2))


if __name__ == "__main__":
    main()
