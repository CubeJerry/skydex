#!/usr/bin/env python3
"""Zero-dependency reproduction script for the PR #617 VLASS + SIR + Gate-6 self-audit follow-up."""
import csv, json, math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def p_global_poisson(n_trials, r_arcsec, bg_deg2):
    p1 = -math.expm1(-bg_deg2 * math.pi * (r_arcsec / 3600.0) ** 2)
    pg = -math.expm1(n_trials * math.log1p(-min(p1, 1.0 - 1e-15)))
    return p1, pg


def main():
    m = json.loads((HERE / "audit_metrics.json").read_text(encoding="utf-8"))
    with (HERE / "sir_halpha_region.csv").open("r", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    # Compute calibrated VLASS1.2 deconvolved axes against median of 3 SCode=S tile calibrators
    cals = m["vlass12_beam_calibrators"]
    bmaj = sorted(c["fwhm_vlass12"][0] for c in cals)[len(cals) // 2]
    bmin = sorted(c["fwhm_vlass12"][1] for c in cals)[len(cals) // 2]
    bpa = sorted(c["pa_en_deg"] for c in cals)[len(cals) // 2]
    tmaj, tmin = m["vlass12_target"]["fwhm_arcsec"]
    dc_maj = round(math.sqrt(max(0.0, tmaj ** 2 - bmaj ** 2)), 2)
    dc_min = round(math.sqrt(max(0.0, tmin ** 2 - bmin ** 2)), 2)

    p1_col, pg_col = p_global_poisson(m["n_parent_03m"], m["sep_arcsec"], m["local_6x6_density_deg2"]["color_matched"])
    p1_all, pg_all = p_global_poisson(m["n_parent_03m"], m["sep_arcsec"], m["local_6x6_density_deg2"]["all_color_vis_le_22p7"])

    # Count masked bins on Comp B in core H-alpha window (15820-16130 A)
    ha_core = [r for r in rows if 15820.0 <= float(r["wavelength_A"]) <= 16130.0]
    n_b_masked = sum(1 for r in ha_core if int(r["mask_B"]) != 0)

    # Compact downsampled plot points (every 2nd unmasked bin in 15450-16550 A for clean rendering)
    pts_a = [[round(float(r["wavelength_A"]) / 1e4, 4), round(float(r["sig_A_e16"]), 4)]
             for r in rows if int(r["mask_A"]) == 0 and 15450.0 <= float(r["wavelength_A"]) <= 16550.0][::2]
    pts_b = [[round(float(r["wavelength_A"]) / 1e4, 4), round(float(r["sig_B_e16"]), 4)]
             for r in rows if int(r["mask_B"]) == 0 and 15450.0 <= float(r["wavelength_A"]) <= 16550.0][::2]

    out = {
        "n_parent_03m": m["n_parent_03m"],
        "vlass12_beam_median_arcsec": [round(bmaj, 3), round(bmin, 3)],
        "vlass12_beam_pa_deg": round(bpa, 1),
        "vlass12_target_fwhm_arcsec": [tmaj, tmin],
        "vlass12_target_pa_deg": m["vlass12_target"]["pa_en_deg"],
        "vlass12_deconv_quadrature_arcsec": [dc_maj, dc_min],
        "vlass12_centroid_offset_A_arcsec": m["vlass12_target"]["sep_A"],
        "vlass12_dra_from_A_arcsec": m["vlass12_target"]["dra_A"],
        "sir_b_ha_core_masked_bins": f"{n_b_masked}/{len(ha_core)}",
        "psf_star_oid": m["emp_psf_deflector"]["psf_star_oid"],
        "emp_psf_h_mid_snr": m["emp_psf_deflector"]["bands"]["NIR-H"]["midpoint_resid_snr"],
        "emp_psf_h_mid_pct_A": m["emp_psf_deflector"]["bands"]["NIR-H"]["f_mid_over_A_pct"],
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
