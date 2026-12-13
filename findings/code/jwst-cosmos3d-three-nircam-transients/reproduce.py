#!/usr/bin/env python3
"""
Zero-network, Python-3-stdlib reproducibility script for:
  JWST J100111.95+022508.3 + 2 (Three 2025-2026 JWST NIRCam COSMOS-3D Extragalactic Transients)

Reads only the attached local CSV/JSON tables in this directory and deterministically computes:
  1. Multi-epoch aperture photometry & flux-change significance for all 3 transients
  2. Registered pixel-difference 36-control empirical null statistics per epoch-pair
  3. Individual calibrated L2 (*_cal.fits) split-half fluxes & chip-demeaned zero-motion limits
  4. Planck blackbody T_dust fit (for JWST J100111.95+022508.3), flat-LCDM luminosity distances,
     projected host offsets, and rest-frame absolute magnitudes
  5. Look-elsewhere trials-corrected p_global with mandatory 0.15" (>= 2 sigma) astrometric floor
  6. Exact viewer_data.plot series JSON matching draft_finding.md with zero drift
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
C_KM_S = 299792.458
H0 = 70.0
OM = 0.3
OL = 0.7
H_PLANCK = 6.62607015e-34
K_BOLTZ = 1.380649e-23
C_LIGHT = 2.99792458e8
PC_M = 3.085677581e16
L_SUN_W = 3.828e26


def read_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def luminosity_distance_mpc(z: float, n_steps: int = 2000) -> float:
    if z <= 0.0:
        return 0.0
    dz = z / n_steps
    acc = 0.0
    for i in range(n_steps):
        zi = (i + 0.5) * dz
        ez = math.sqrt(OM * (1.0 + zi) ** 3 + OL)
        acc += dz / ez
    dc = (C_KM_S / H0) * acc
    return dc * (1.0 + z)


def angular_diameter_kpc_per_arcsec(z: float) -> float:
    dl = luminosity_distance_mpc(z)
    da_mpc = dl / ((1.0 + z) ** 2)
    return da_mpc * 1000.0 / 206264.806247


def flux_njy_to_ab(f_njy: float) -> float | None:
    if f_njy <= 0.0:
        return None
    return -2.5 * math.log10(f_njy * 1e-9 / 3631.0)


def fit_planck_fnu(waves_um: list[float], fluxes_njy: list[float], errs_njy: list[float]) -> dict[str, float]:
    """Grid-search exact blackbody F_nu(lambda; T_obs) = A * nu^3 / (exp(h*nu/(k*T)) - 1) minimizing chi2."""
    best = None
    for t_int in range(400, 6001, 5):
        T = float(t_int)
        model_unit = []
        for w_um in waves_um:
            nu = C_LIGHT / (w_um * 1e-6)
            x = (H_PLANCK * nu) / (K_BOLTZ * T)
            bnu = (nu ** 3) / (math.exp(min(x, 500.0)) - 1.0)
            model_unit.append(bnu)
        # Optimal linear scale A
        num = sum(m * f / (e * e) for m, f, e in zip(model_unit, fluxes_njy, errs_njy))
        den = sum((m / e) ** 2 for m, e in zip(model_unit, errs_njy))
        A = num / den
        chi2 = sum(((f - A * m) / e) ** 2 for m, f, e in zip(model_unit, fluxes_njy, errs_njy))
        if best is None or chi2 < best["chi2"]:
            # Bolometric flux F_bol = int F_nu dnu = A * (2*k^4*T^4*pi^4 / (15*h^3))?
            # Since F_nu_njy = A * nu^3 / (exp(h*nu/kT) - 1),
            # int_0^inf F_nu_SI dnu = (A * 1e-35) * (k*T/h)^4 * (pi^4 / 15)  [1 nJy = 1e-35 W m^-2 Hz^-1]
            # Wait: int_0^inf x^3 / (e^x - 1) dx = pi^4 / 15!
            f_bol_w_m2 = (A * 1e-35) * ((K_BOLTZ * T / H_PLANCK) ** 4) * (math.pi ** 4 / 15.0)
            best = {
                "T_obs_K": round(T, 1),
                "chi2": round(chi2, 2),
                "f_bol_erg_s_cm2": f_bol_w_m2 * 1e3,  # 1 W/m^2 = 1e3 erg/s/cm^2
                "pred_njy": [round(A * m, 1) for m in model_unit],
            }
    return best


def compute_all() -> dict:
    cat = read_csv("catalog.csv")
    phot = read_csv("photometry_epochs.csv")
    l2 = read_csv("l2_dithers.csv")
    pdiff = read_csv("pixel_diff_controls.csv")
    g6 = json.loads((HERE / "gate6_audit_data.json").read_text(encoding="utf-8"))

    # 1. Pixel-difference control summaries per pair
    pairs = {}
    by_pk: dict[str, list[dict[str, str]]] = {}
    for row in pdiff:
        by_pk.setdefault(row["pair_key"], []).append(row)
    for pk, rows in by_pk.items():
        targ = [r for r in rows if r["role"] == "target"][0]
        ctrls = [r for r in rows if r["role"] == "control"]
        dms = [float(r["dm_022_mag"]) for r in ctrls if r["dm_022_mag"] != ""]
        snrs = [float(r["snr_diff_022"]) for r in ctrls]
        med_dm = statistics.median(dms)
        mad_dm = statistics.median([abs(x - med_dm) for x in dms]) * 1.4826
        med_s = statistics.median(snrs)
        emp_snr_rms = statistics.median([abs(x - med_s) for x in snrs]) * 1.4826
        fp_strict = sum(
            1 for r in ctrls
            if abs(float(r["snr_diff_022"])) >= 5.0
            and r["dm_022_mag"] != "" and abs(float(r["dm_022_mag"])) >= 0.35
            and r["dm_045_mag"] != "" and abs(float(r["dm_045_mag"])) >= 0.25
        )
        pairs[pk] = {
            "meta": g6["pair_metadata"][pk],
            "n_controls": len(ctrls),
            "med_dm_022": round(med_dm, 4),
            "mad_dm_022": round(mad_dm, 4),
            "max_abs_dm_022": round(max(abs(x) for x in dms), 4),
            "emp_snr_rms": round(emp_snr_rms, 2),
            "fp_strict": fp_strict,
            "target_emp_sigma_022": round(float(targ["snr_diff_022"]) / max(emp_snr_rms, 1.0), 2),
        }

    # 2. L2 dither split-half & chip-demeaned motion per object
    l2_summary = {}
    by_obj_l2: dict[str, list[dict[str, str]]] = {}
    for r in l2:
        by_obj_l2.setdefault(r["object_id"], []).append(r)
    for oid, rows in by_obj_l2.items():
        t0 = min(float(r["mjd_avg"]) for r in rows)
        span_hr = (max(float(r["mjd_avg"]) for r in rows) - t0) * 24.0
        by_flt: dict[str, list[dict[str, str]]] = {}
        by_det: dict[str, list[dict[str, str]]] = {}
        for r in rows:
            by_flt.setdefault(r["filter"], []).append(r)
            by_det.setdefault(r["detector"], []).append(r)
        flt_stats = {}
        for flt, frows in sorted(by_flt.items()):
            frows_s = sorted(frows, key=lambda x: float(x["mjd_avg"]))
            fs = [float(x["flux_njy"]) for x in frows_s]
            mid = max(1, len(fs) // 2)
            flt_stats[flt] = {
                "n_exp": len(fs),
                "half1_med_njy": round(statistics.median(fs[:mid]), 1),
                "half2_med_njy": round(statistics.median(fs[mid:]), 1),
                "min_snr": round(min(float(x["snr"]) for x in frows_s), 1),
                "med_fwhm_as": round(statistics.median([float(x["fwhm_arcsec"]) for x in frows_s]), 4),
            }
        # Chip-demeaned velocity fit (removes constant inter-chip WCS offset)
        td, xd, yd = [], [], []
        n_chips = 0
        for det, drows in by_det.items():
            if len(drows) >= 2:
                n_chips += 1
                ts = [(float(r["mjd_avg"]) - t0) * 24.0 for r in drows]
                xs = [float(r["dra_mas"]) for r in drows]
                ys = [float(r["ddec_mas"]) for r in drows]
                mt, mx, my = statistics.mean(ts), statistics.mean(xs), statistics.mean(ys)
                td.extend([t - mt for t in ts])
                xd.extend([x - mx for x in xs])
                yd.extend([y - my for y in ys])
        denom = sum(t * t for t in td)
        vx = sum(t * x for t, x in zip(td, xd)) / denom
        vy = sum(t * y for t, y in zip(td, yd)) / denom
        dof = max(1, len(td) - n_chips - 1)
        sx = math.sqrt(sum((x - vx * t) ** 2 for t, x in zip(td, xd)) / dof / denom)
        sy = math.sqrt(sum((y - vy * t) ** 2 for t, y in zip(td, yd)) / dof / denom)
        v_tot = math.hypot(vx, vy)
        ev_tot = math.hypot(sx, sy)
        v_3sig = v_tot + 3.0 * ev_tot
        d_kepler_au = (148900.0 / max(v_3sig, 0.1)) ** (2.0 / 3.0)
        l2_summary[oid] = {
            "n_exp": len(rows),
            "n_detectors": len(by_det),
            "detectors": sorted(by_det.keys()),
            "span_hr": round(span_hr, 3),
            "v_ra_mas_hr": round(vx, 2),
            "ev_ra_mas_hr": round(sx, 2),
            "v_dec_mas_hr": round(vy, 2),
            "ev_dec_mas_hr": round(sy, 2),
            "v_3sig_upper_mas_hr": round(v_3sig, 2),
            "d_min_kepler_au": round(d_kepler_au, 0),
            "by_filter": flt_stats,
        }

    # 3. Physical inferences per object (flat LCDM H0=70, Om=0.3, Ol=0.7)
    phys = {}
    # J100111+0225 (SN06)
    j1 = "JWST J100111.95+022508.3"
    j1_pk = {r["filter"]: (float(r["flux_r022_njy"]), float(r["err_r022_njy"])) for r in phot if r["object_id"] == j1 and r["date_utc"].startswith("2025")}
    # Fit single 3-band blackbody (with 5% calibration floor) AND 2-band F200W-F356W warm-dust color temperature
    bb_waves = [1.154, 1.989, 3.563]
    bb_fluxes = [j1_pk["F115W"][0], j1_pk["F200W"][0], j1_pk["F356W"][0]]
    bb_errs = [max(j1_pk[f][1], 0.05 * j1_pk[f][0]) for f in ("F115W", "F200W", "F356W")]
    bb = fit_planck_fnu(bb_waves, bb_fluxes, bb_errs)
    bb_lw = fit_planck_fnu([1.989, 3.563], [j1_pk["F200W"][0], j1_pk["F356W"][0]], [bb_errs[1], bb_errs[2]])
    z1 = g6["objects"][j1]["host_z"]
    dl1 = luminosity_distance_mpc(z1)
    dm1 = 5.0 * math.log10(dl1 * 1e6 / 10.0)
    kpc1 = angular_diameter_kpc_per_arcsec(z1) * g6["objects"][j1]["host_sep_as"]
    l_bol_erg_s = bb_lw["f_bol_erg_s_cm2"] * 4.0 * math.pi * ((dl1 * 1e6 * PC_M * 100.0) ** 2)
    m_f115_1 = flux_njy_to_ab(j1_pk["F115W"][0])
    m_f200_1 = flux_njy_to_ab(j1_pk["F200W"][0])
    m_f356_1 = flux_njy_to_ab(j1_pk["F356W"][0])
    phys[j1] = {
        "z_assumed": z1,
        "dl_mpc": round(dl1, 1),
        "dist_mod_mag": round(dm1, 2),
        "projected_host_offset_kpc": round(kpc1, 2),
        "color_f115_minus_f356_mag": round(m_f115_1 - m_f356_1, 3),
        "color_f200_minus_f356_mag": round(m_f200_1 - m_f356_1, 3),
        "T_bb_3band_obs_K": bb["T_obs_K"],
        "T_bb_3band_rest_K": round(bb["T_obs_K"] * (1.0 + z1), 0),
        "bb_3band_chi2_5pct": bb["chi2"],
        "T_dust_obs_K": bb_lw["T_obs_K"],
        "T_dust_rest_K": round(bb_lw["T_obs_K"] * (1.0 + z1), 0),
        "L_bol_ir_erg_s": float(f"{l_bol_erg_s:.3e}"),
        "M_abs_obsF356W_approx": round(m_f356_1 - dm1 + 2.5 * math.log10(1.0 + z1), 2),
        "M_abs_obsF115W_approx": round(m_f115_1 - dm1 + 2.5 * math.log10(1.0 + z1), 2),
    }

    # J100039+0211 (C3D_INT_VAR01) — excess transient flux from 2025 - 2026 fade!
    j2 = "JWST J100039.53+021106.0"
    z2 = g6["objects"][j2]["host_z"]
    dl2 = luminosity_distance_mpc(z2)
    dm2 = 5.0 * math.log10(dl2 * 1e6 / 10.0)
    df115_2 = -g6["pair_metadata"]["C3D_INT_VAR01_FADE_F115W"]["target_df_022"]
    df200_2 = -g6["pair_metadata"]["C3D_INT_VAR01_FADE_F200W"]["target_df_022"]
    df356_2 = -g6["pair_metadata"]["C3D_INT_VAR01_FADE_F356W"]["target_df_022"]
    m_ex_115_2 = flux_njy_to_ab(df115_2)
    m_ex_200_2 = flux_njy_to_ab(df200_2)
    m_ex_356_2 = flux_njy_to_ab(df356_2)
    # Achromatic centroid lock across F115W, F200W, F356W diff peaks
    def sep_as(r1, d1, r2, d2):
        return math.hypot((r1 - r2) * math.cos(math.radians(0.5 * (d1 + d2))), d1 - d2) * 3600.0
    p115 = g6["pair_metadata"]["C3D_INT_VAR01_FADE_F115W"]
    p200 = g6["pair_metadata"]["C3D_INT_VAR01_FADE_F200W"]
    p356 = g6["pair_metadata"]["C3D_INT_VAR01_FADE_F356W"]
    phys[j2] = {
        "z_assumed": z2,
        "dl_mpc": round(dl2, 1),
        "dist_mod_mag": round(dm2, 2),
        "excess_flux_2025_minus_2026_njy": {"F115W": round(df115_2, 1), "F200W": round(df200_2, 1), "F356W": round(df356_2, 1)},
        "excess_mag_ab": {"F115W": round(m_ex_115_2, 3), "F200W": round(m_ex_200_2, 3), "F356W": round(m_ex_356_2, 3)},
        "M_abs_excess_F115W": round(m_ex_115_2 - dm2 + 2.5 * math.log10(1.0 + z2), 2),
        "M_abs_excess_F200W": round(m_ex_200_2 - dm2 + 2.5 * math.log10(1.0 + z2), 2),
        "diff_centroid_sep_f115_f200_mas": round(sep_as(p115["diff_peak_ra"], p115["diff_peak_dec"], p200["diff_peak_ra"], p200["diff_peak_dec"]) * 1000.0, 1),
        "diff_centroid_sep_f115_f356_mas": round(sep_as(p115["diff_peak_ra"], p115["diff_peak_dec"], p356["diff_peak_ra"], p356["diff_peak_dec"]) * 1000.0, 1),
        "baseline_return_f115_diff_2026o27_vs_2023_njy": round(437.0 - 443.7, 1),
    }

    # J100034+0203 (SN15)
    j3 = "JWST J100034.09+020349.2"
    z3 = g6["objects"][j3]["host_z"]
    dl3 = luminosity_distance_mpc(z3)
    dm3 = 5.0 * math.log10(dl3 * 1e6 / 10.0)
    df115_3 = g6["pair_metadata"]["SN15_F115W"]["target_df_022"]
    m_ex_115_3 = flux_njy_to_ab(df115_3)
    # Interpolated 2023 SED at F200W (1.989 um between 1.501 and 2.776) and F356W (3.563 um between 2.776 and 4.421)
    j3_pre = {r["filter"]: float(r["flux_r022_njy"]) for r in phot if r["object_id"] == j3 and r["date_utc"].startswith("2023")}
    j3_pk = {r["filter"]: float(r["flux_r022_njy"]) for r in phot if r["object_id"] == j3 and r["date_utc"].startswith("2025")}
    f200_interp = j3_pre["F150W"] + (j3_pre["F277W"] - j3_pre["F150W"]) * (1.989 - 1.501) / (2.776 - 1.501)
    f356_interp = j3_pre["F277W"] + (j3_pre["F444W"] - j3_pre["F277W"]) * (3.563 - 2.776) / (4.421 - 2.776)
    phys[j3] = {
        "z_assumed_farmer": z3,
        "dl_mpc": round(dl3, 1),
        "dist_mod_mag": round(dm3, 2),
        "excess_f115w_njy": round(df115_3, 1),
        "excess_f115w_mag_ab": round(m_ex_115_3, 3),
        "interp_2023_f200w_njy": round(f200_interp, 1),
        "excess_f200w_est_njy": round(j3_pk["F200W"] - f200_interp, 1),
        "interp_2023_f356w_njy": round(f356_interp, 1),
        "excess_f356w_est_njy": round(j3_pk["F356W"] - f356_interp, 1),
        "M_abs_excess_F115W_at_z081": round(m_ex_115_3 - dm3 + 2.5 * math.log10(1.0 + z3), 2),
    }

    # 4. Gate-6 trials-corrected p_global with mandatory 0.15" (>= 2 sigma) astrometric floor
    sd = g6["scan_denominator"]
    r_eff_as = sd["astrometric_floor_arcsec"]  # 0.15" (15x larger than JWST's 0.010" registration RMS)
    area_cone_deg2 = math.pi * ((r_eff_as / 3600.0) ** 2)
    p_pair_coinc = 1.0 - math.exp(-sd["single_band_artifact_density_per_deg2"] * area_cone_deg2)
    p_triple_single = p_pair_coinc ** 2
    p_global_c3d = 1.0 - (1.0 - p_triple_single) ** sd["cosmos3d_total_trials"]
    p_global_all = 1.0 - (1.0 - p_triple_single) ** sd["all_jwst_fields_total_trials"]
    p_global_stats = {
        "r_eff_arcsec": r_eff_as,
        "single_band_artifact_density_per_deg2": sd["single_band_artifact_density_per_deg2"],
        "p_pair_coincidence": float(f"{p_pair_coinc:.4e}"),
        "p_triple_single": float(f"{p_triple_single:.4e}"),
        "n_trials_cosmos3d": sd["cosmos3d_total_trials"],
        "p_global_cosmos3d": float(f"{p_global_c3d:.4e}"),
        "n_trials_all_jwst": sd["all_jwst_fields_total_trials"],
        "p_global_all_jwst": float(f"{p_global_all:.4e}"),
        "pass_threshold_001": p_global_all < 0.01,
    }

    # 5. Viewer plot series (batch cutout-graph parity: ALL 3 transients plotted!)
    def pts_for(oid: str, date_prefix: str, mosaic_substr: str | None = None) -> list[list[float]]:
        sel = [
            r for r in phot
            if r["object_id"] == oid and r["date_utc"].startswith(date_prefix)
            and (mosaic_substr is None or mosaic_substr in r["mosaic_fn"])
        ]
        sel.sort(key=lambda r: float(r["wavelength_um"]))
        return [[round(float(r["wavelength_um"]), 3), round(float(r["flux_r022_njy"]), 1)] for r in sel]

    viewer_plot = {
        "mode": "sed",
        "title": "Multi-Epoch JWST NIRCam SEDs (r=0.22 arcsec Aperture Flux) for All 3 COSMOS-3D Transients",
        "x_label": "Observed Filter Effective Wavelength (um)",
        "y_label": "Aperture Flux Density (nJy, r=0.22 arcsec)",
        "invert_y": False,
        "x_min": 0.95,
        "x_max": 4.65,
        "y_min": -80,
        "y_max": 4500,
        "legend_pos": "top-left",
        "series": [
            {"label": "J100111+0225 Peak (2025-12, ultra-red)", "color": "#ef4444", "style": "line", "points": pts_for(j1, "2025")},
            {"label": "J100111+0225 Pre (2024-01, empty sky)", "color": "#fca5a5", "style": "line", "points": pts_for(j1, "2024")},
            {"label": "J100039+0211 Peak (2025-04)", "color": "#3b82f6", "style": "line", "points": pts_for(j2, "2025")},
            {"label": "J100039+0211 Pre (2023-04)", "color": "#93c5fd", "style": "line", "points": pts_for(j2, "2023")},
            {"label": "J100039+0211 Fade (2026-05 o028)", "color": "#1d4ed8", "style": "line", "points": pts_for(j2, "2026", "o028")},
            {"label": "J100034+0203 Peak (2025-05, 2.8x)", "color": "#10b981", "style": "line", "points": pts_for(j3, "2025")},
            {"label": "J100034+0203 Pre (2023-04)", "color": "#6ee7b7", "style": "line", "points": pts_for(j3, "2023")},
        ],
    }

    return {
        "n_objects": len(cat),
        "n_phot_rows": len(phot),
        "n_l2_dithers": len(l2),
        "n_pixel_diff_rows": len(pdiff),
        "pixel_diff_pairs": pairs,
        "l2_summary": l2_summary,
        "physics": phys,
        "p_global": p_global_stats,
        "viewer_plot": viewer_plot,
        "gate6_meta": g6,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Reproduce all numbers for the 3 COSMOS-3D JWST NIRCam transients")
    ap.add_argument("--json", action="store_true", help="Emit full machine-readable JSON")
    args = ap.parse_args()
    res = compute_all()
    if args.json:
        print(json.dumps(res, indent=2))
        return 0
    print("=== JWST COSMOS-3D Three NIRCam Transients: Deterministic Verification ===")
    print(f"Loaded {res['n_objects']} transients | {res['n_phot_rows']} L3 epoch-filter measurements | {res['n_l2_dithers']} L2 dithers | {res['n_pixel_diff_rows']} pixel-diff rows")
    pg = res["p_global"]
    print(f"Trials-corrected p_global (r_eff={pg['r_eff_arcsec']}\", N_C3D={pg['n_trials_cosmos3d']:,}, N_all={pg['n_trials_all_jwst']:,}): p_C3D={pg['p_global_cosmos3d']:.3e}, p_all={pg['p_global_all_jwst']:.3e} (PASS={pg['pass_threshold_001']})")
    print("\n--- Registered Pixel-Difference & 36-Control Null Audit ---")
    for pk, p in res["pixel_diff_pairs"].items():
        m = p["meta"]
        print(f"  {pk:26s} | diff_022={m['target_df_022']:+7.1f}+/-{m['target_ed_022']:4.1f} nJy ({m['target_snr_diff_022']:+6.1f}s formal, {p['target_emp_sigma_022']:+5.1f}s emp) | ctrls(n={p['n_controls']}): med_dm={p['med_dm_022']:+.4f}, mad_dm={p['mad_dm_022']:.4f}, fp_strict={p['fp_strict']}/{p['n_controls']}")
    print("\n--- Individual L2 Calibrated Dither Split-Half & Zero-Motion Limits ---")
    for oid, s in res["l2_summary"].items():
        print(f"  {oid}: {s['n_exp']} dithers across {s['n_detectors']} chips ({s['span_hr']} hr) | v=({s['v_ra_mas_hr']:+.2f}+/-{s['ev_ra_mas_hr']:.2f}, {s['v_dec_mas_hr']:+.2f}+/-{s['ev_dec_mas_hr']:.2f}) mas/hr | 3sig<{s['v_3sig_upper_mas_hr']} mas/hr (d_Kep>{s['d_min_kepler_au']:.0f} AU)")
    print("\n--- Physical Inferences ---")
    for oid, ph in res["physics"].items():
        print(f"  {oid}: {json.dumps(ph)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
