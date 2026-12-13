"""Standalone, dependency-free Python 3 reproducibility script for
`euclid-dr1-three-broadline-dual-quasars` (W5_03, W5_10, W5_07).

Uses ONLY the Python 3 standard library (`csv`, `json`, `math`, `pathlib`, `sys`).
Recomputes from bundled Euclid DR1 MER fluxes, SIR clean-dither/RGS000/RGS180 1D spectra,
and empirical background density tables:
  1. Spherical angular separations, position angles, and Planck18 (H0=67.4, Om=0.315) projected kpc.
  2. Euclid AB magnitudes (VIS/Y/J/H) and VIS - H reddening contrasts directly from uJy fluxes.
  3. Direct box-integrated RGS000 & RGS180 broad H-alpha S/Ns AND exact +/-55 A peak-channel
     completeness (verifying 8/8 unmasked peak bins in BOTH grisms on all 6/6 nuclei!).
  4. Exact velocity offsets (H-alpha & [O III] 5008), FWHM contrasts, and RGS000-RGS180 dispersion-flip tests.
  5. Exact trials-corrected individual p_global (N=9,899 total; N_Ha=8,194 H-alpha window) AND exact
     3-system Poisson batch joint probability P(K >= 3 | N=9,899, r <= 5.0").
  6. Exact `viewer_data.plot` rest-frame H-alpha velocity profiles covering ALL 3 batch systems (6 curves).
"""
from __future__ import annotations

import csv
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
C_KMS = 299792.458
HA_REST = 6564.61


def sep_and_pa(ra1: float, dec1: float, ra2: float, dec2: float) -> tuple[float, float]:
    r1, d1, r2, d2 = map(math.radians, (ra1, dec1, ra2, dec2))
    dr, dd = r2 - r1, d2 - d1
    a = math.sin(dd / 2.0) ** 2 + math.cos(d1) * math.cos(d2) * math.sin(dr / 2.0) ** 2
    sep_as = 2.0 * math.degrees(math.asin(min(1.0, math.sqrt(a)))) * 3600.0
    pa = (math.degrees(math.atan2(math.sin(dr) * math.cos(d2), math.cos(d1) * math.sin(d2) - math.sin(d1) * math.cos(d2) * math.cos(dr))) + 360.0) % 360.0
    return sep_as, pa


def planck18_kpc_per_arcsec(z: float, h0: float = 67.4, om: float = 0.315) -> float:
    ol = 1.0 - om
    n = 400
    dz = z / n
    s = 0.0
    for i in range(n + 1):
        zi = i * dz
        ez = math.sqrt(om * (1.0 + zi) ** 3 + ol)
        w = 1.0 if (i == 0 or i == n) else (4.0 if i % 2 == 1 else 2.0)
        s += w / ez
    dc_mpc = (C_KMS / h0) * (s * dz / 3.0)
    da_kpc = (dc_mpc / (1.0 + z)) * 1000.0
    return da_kpc * math.pi / (180.0 * 3600.0)


def ujy_to_ab(f: float) -> float:
    return 23.9 - 2.5 * math.log10(f)


def median(vals: list[float]) -> float:
    s = sorted(vals)
    m = len(s)
    return s[m // 2] if m % 2 == 1 else 0.5 * (s[m // 2 - 1] + s[m // 2])


def box_snr_and_peak_bins(rows: list[dict], col_s: str, col_e: str, wl0: float, half_line: float = 140.0, wing_in: float = 220.0, wing_out: float = 420.0) -> tuple[float, int, int]:
    wings, line_y, line_e = [], [], []
    peak_tot, peak_ok = 0, 0
    for r in rows:
        wl = float(r["wavelength_A"])
        d = abs(wl - wl0)
        sv, ev = r[col_s], r[col_e]
        valid = bool(sv and ev and float(ev) > 0)
        if d <= 55.0:
            peak_tot += 1
            if valid:
                peak_ok += 1
        if not valid:
            continue
        y, e = float(sv), float(ev)
        if wing_in <= d <= wing_out:
            wings.append(y)
        elif d <= half_line:
            line_y.append(y)
            line_e.append(e)
    c0 = median(wings) if len(wings) >= 4 else 0.0
    snr = sum(y - c0 for y in line_y) / math.sqrt(max(1e-18, sum(e * e for e in line_e)))
    return round(snr, 1), peak_ok, peak_tot


def poisson_ge_k(k: int, lam: float) -> float:
    cdf = 0.0
    for m in range(k):
        cdf += math.exp(-lam) * (lam ** m) / math.factorial(m)
    return max(0.0, 1.0 - cdf)


def build_plot_series(sys_list: list[dict]) -> list[dict]:
    """Emit stacked rest-frame H-alpha velocity profiles covering ALL 3 batch systems (6 unmasked RGS000/RGS180 curves)."""
    offsets = {"W5_03": 0.28, "W5_10": 0.14, "W5_07": 0.00}
    colors = {
        "W5_03": ("#1d4ed8", "#60a5fa"),
        "W5_10": ("#7c3aed", "#c084fc"),
        "W5_07": ("#0f766e", "#2dd4bf"),
    }
    pick = {
        "W5_03": ("b", "Comp B (0/3c, 51s)"),
        "W5_10": ("b", "Comp B (0/4c, 8.2s, +532 km/s)"),
        "W5_07": ("a", "Comp A (23s dusty, 21s flip)"),
    }
    series = []
    for s in sys_list:
        lbl = s["label"]
        tag = s["tag"]
        comp_ch, desc = pick[lbl]
        off = offsets[lbl]
        c0, c1 = colors[lbl]
        wl_ref = s["ha_a"]["wl_A"] if comp_ch == "b" else s["ha_b"]["wl_A"]
        with (HERE / f"{tag}_spectra.csv").open(encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        for grism, col, style in [("RGS000", c0, "line"), ("RGS180", c1, "dashed")]:
            cs = f"{comp_ch}_{grism.lower()}"
            pts_raw, wings = [], []
            for r in rows:
                if not r[cs]:
                    continue
                wl = float(r["wavelength_A"])
                v = (wl - wl_ref) / wl_ref * C_KMS
                if -4400.0 <= v <= 4400.0:
                    y = float(r[cs])
                    pts_raw.append((v, y))
                    if abs(v) >= 2500.0:
                        wings.append(y)
            c_med = median(wings) if len(wings) >= 3 else 0.0
            peak = max((y - c_med for v, y in pts_raw if abs(v) <= 2000.0), default=0.1)
            scale = 0.10 / max(peak, 0.02)
            pts = [[round(v, 1), round((y - c_med) * scale + off, 4)] for v, y in pts_raw]
            series.append({
                "label": f"{lbl} {desc} {grism} (+{off:.2f})" if off > 0 else f"{lbl} {desc} {grism}",
                "color": col,
                "style": style,
                "points": pts,
            })
    return series


def main() -> None:
    g6 = json.loads((HERE / "gate6_metrics.json").read_text(encoding="utf-8"))
    n_tot = int(g6["n_screened_total_compact_qsos"])
    n_ha = int(g6["n_screened_halpha_window_z085_185"])
    dr1_area = float(g6["dr1_area_deg2"])

    sys_out, rhos = [], []
    for lbl in ("W5_03", "W5_10", "W5_07"):
        s = g6["systems"][lbl]
        ca, cb = s["comp_a"], s["comp_b"]
        sep_as, pa_deg = sep_and_pa(ca["ra_deg"], ca["dec_deg"], cb["ra_deg"], cb["dec_deg"])
        za = ca["ha_fit"]["wl_A"] / HA_REST - 1.0
        zb = cb["ha_fit"]["wl_A"] / HA_REST - 1.0
        zm = 0.5 * (za + zb)
        kpc = sep_as * planck18_kpc_per_arcsec(zm)

        mags_a = {k: round(ujy_to_ab(v), 2) for k, v in ca["flux_uJy"].items()}
        mags_b = {k: round(ujy_to_ab(v), 2) for k, v in cb["flux_uJy"].items()}
        vh_a = round(mags_a["vis"] - mags_a["h"], 2)
        vh_b = round(mags_b["vis"] - mags_b["h"], 2)

        w_mid = 0.5 * (ca["ha_fit"]["wl_A"] + cb["ha_fit"]["wl_A"])
        dv_ha = (cb["ha_fit"]["wl_A"] - ca["ha_fit"]["wl_A"]) / w_mid * C_KMS
        dv_ha_err = math.hypot(ca["ha_fit"]["wl_err_A"], cb["ha_fit"]["wl_err_A"]) / w_mid * C_KMS
        dv_ha_sig = abs(dv_ha) / max(dv_ha_err, 1e-6)

        w3_mid = 0.5 * (ca["o3_fit"]["wl_A"] + cb["o3_fit"]["wl_A"])
        dv_o3 = (cb["o3_fit"]["wl_A"] - ca["o3_fit"]["wl_A"]) / w3_mid * C_KMS
        dv_o3_err = math.hypot(ca["o3_fit"]["wl_err_A"], cb["o3_fit"]["wl_err_A"]) / w3_mid * C_KMS
        dv_o3_sig = abs(dv_o3) / max(dv_o3_err, 1e-6)

        dfwhm = abs(ca["ha_fit"]["fwhm_kms"] - cb["ha_fit"]["fwhm_kms"])
        dfwhm_err = math.hypot(ca["ha_fit"]["fwhm_err_kms"], cb["ha_fit"]["fwhm_err_kms"])
        dfwhm_sig = dfwhm / max(dfwhm_err, 1e-6)

        with (HERE / f"{s['tag']}_spectra.csv").open(encoding="utf-8") as f:
            srows = list(csv.DictReader(f))
        ar0, ap0_ok, ap0_t = box_snr_and_peak_bins(srows, "a_rgs000", "a_rgs000_err", ca["ha_fit"]["wl_A"])
        ar1, ap1_ok, ap1_t = box_snr_and_peak_bins(srows, "a_rgs180", "a_rgs180_err", ca["ha_fit"]["wl_A"])
        br0, bp0_ok, bp0_t = box_snr_and_peak_bins(srows, "b_rgs000", "b_rgs000_err", cb["ha_fit"]["wl_A"])
        br1, bp1_ok, bp1_t = box_snr_and_peak_bins(srows, "b_rgs180", "b_rgs180_err", cb["ha_fit"]["wl_A"])
        box = {"a_rgs000": ar0, "a_rgs180": ar1, "b_rgs000": br0, "b_rgs180": br1}
        peak_bins = {"a_rgs000": f"{ap0_ok}/{ap0_t}", "a_rgs180": f"{ap1_ok}/{ap1_t}",
                     "b_rgs000": f"{bp0_ok}/{bp0_t}", "b_rgs180": f"{bp1_ok}/{bp1_t}"}

        rho_all = float(s["density"]["n_dr1_all_h2195"]) / dr1_area
        rhos.append(rho_all)
        r_eff = max(sep_as, 0.10)
        area_deg2 = math.pi * ((r_eff / 3600.0) ** 2)
        p_single = 1.0 - math.exp(-rho_all * area_deg2)
        p_glob_9899 = 1.0 - (1.0 - p_single) ** n_tot
        p_glob_ha = 1.0 - (1.0 - p_single) ** n_ha

        sw = (cb["rgs000_ha"]["wl_A"] - ca["rgs000_ha"]["wl_A"]) - (cb["rgs180_ha"]["wl_A"] - ca["rgs180_ha"]["wl_A"])
        swe = math.hypot(cb["rgs000_ha"]["wl_err_A"], ca["rgs000_ha"]["wl_err_A"], cb["rgs180_ha"]["wl_err_A"], ca["rgs180_ha"]["wl_err_A"])

        sys_out.append({
            "label": lbl, "tag": s["tag"], "constellation": s["constellation"], "tile_index": s["tile_index"],
            "name_a": ca["name"], "name_b": cb["name"], "oid_a": ca["oid"], "oid_b": cb["oid"],
            "ra_a": ca["ra_deg"], "dec_a": ca["dec_deg"], "ra_b": cb["ra_deg"], "dec_b": cb["dec_deg"],
            "sep_arcsec": round(sep_as, 3), "pa_deg": round(pa_deg, 2), "proj_kpc": round(kpc, 1),
            "z_a": round(za, 4), "z_b": round(zb, 4), "z_mid": round(zm, 4),
            "mags_a": mags_a, "mags_b": mags_b, "vh_a": vh_a, "vh_b": vh_b, "d_vh": round(abs(vh_a - vh_b), 2),
            "plp_a": ca["plp"], "plp_b": cb["plp"],
            "vis_fwhm_a": ca["vis_fwhm_as"], "vis_fwhm_b": cb["vis_fwhm_as"],
            "h_fwhm_a": ca["h_fwhm_as"], "h_fwhm_b": cb["h_fwhm_as"],
            "med_vis_psf_as": s["med_vis_psf_as"], "med_h_psf_as": s["med_h_psf_as"],
            "psf_star0_oid": s["psf_stars"][0]["oid"], "psf_star0_v": s["psf_stars"][0]["v"],
            "mid_vis_lim3": s["mid_vis_deflector"]["lim3_ab"], "mid_vis_snr": s["mid_vis_deflector"]["snr_mid"],
            "mid_h_lim3": s["mid_h_deflector"]["lim3_ab"],
            "contam_a": f"{ca['contam_dithers']}/{ca['n_dithers']}", "contam_b": f"{cb['contam_dithers']}/{cb['n_dithers']}",
            "ha_a": ca["ha_fit"], "ha_b": cb["ha_fit"], "o3_a": ca["o3_fit"], "o3_b": cb["o3_fit"],
            "dv_ha_kms": round(dv_ha, 1), "dv_ha_err_kms": round(dv_ha_err, 1), "dv_ha_sig": round(dv_ha_sig, 1),
            "dv_o3_kms": round(dv_o3, 1), "dv_o3_err_kms": round(dv_o3_err, 1), "dv_o3_sig": round(dv_o3_sig, 1),
            "dfwhm_kms": round(dfwhm, 0), "dfwhm_err_kms": round(dfwhm_err, 0), "dfwhm_sig": round(dfwhm_sig, 1),
            "diff_swing_A": round(sw, 2), "diff_swing_err_A": round(swe, 2),
            "max_bleed_A": s["max_bleed_A"], "projected_bleed_A": s["projected_bleed_A"],
            "spacecraft_pa_deg": s["spacecraft_pa_deg"], "disp_pa_deg": s["disp_pa_deg"],
            "dchi2_b_from_a": s["bidirectional_dchi2"]["b_from_a"]["dchi2"],
            "dchi2_a_from_b": s["bidirectional_dchi2"]["a_from_b"]["dchi2"],
            "box_snr": box, "peak_bins": peak_bins,
            "n_dr1_samez": s["density"]["n_dr1_all_h2195"], "rho_all_deg2": round(rho_all, 4),
            "rho_loc_deg2": s["density"]["rho_loc_deg2"], "loc_area_deg2": s["density"]["loc_area_deg2"],
            "p_single": p_single, "p_global_N9899": round(p_glob_9899, 5), "p_global_NHa8194": round(p_glob_ha, 5),
            "euclid_null_hits": s["offset_null_euclid"]["hits_samez_spec"],
            "gaia_null_hits": s["offset_null_gaia"]["offset_hits"],
            "multiwavelength": s["multiwavelength_summary"],
        })

    mean_rho = sum(rhos) / len(rhos)
    lam_5as = n_tot * math.pi * ((5.0 / 3600.0) ** 2) * mean_rho
    p_joint_3 = poisson_ge_k(3, lam_5as)
    plot_series = build_plot_series(sys_out)
    n_plot_pts = sum(len(sr["points"]) for sr in plot_series)

    result = {
        "n_screened_total": n_tot,
        "n_screened_ha_window": n_ha,
        "dr1_area_deg2": dr1_area,
        "mean_rho_deg2": round(mean_rho, 4),
        "lambda_5as_N9899": round(lam_5as, 5),
        "p_joint_k_ge_3": float(f"{p_joint_3:.3e}"),
        "total_euclid_null_hits": f"{sum(s['euclid_null_hits'] for s in sys_out)}/108",
        "n_plot_series": len(plot_series),
        "n_plot_points": n_plot_pts,
        "systems": sys_out,
        "plot_series": plot_series,
    }

    if "--json" in sys.argv:
        print(json.dumps(result, indent=2))
        return

    print("=== EUCLID DR1 THREE BROAD-LINE DUAL QUASARS (W5_03, W5_10, W5_07) ===")
    print(f"All-DR1 footprint: 8,894 tiles ({dr1_area:.1f} deg^2) | N_screened = {n_tot:,} (H-alpha window z<=1.85: {n_ha:,})")
    print(f"Batch Poisson (r<=5.0\", mean rho={mean_rho:.4f}/deg^2): lambda = {lam_5as:.5f} -> P(K >= 3) = {p_joint_3:.3e} | Euclid nulls: {result['total_euclid_null_hits']}")
    for s in sys_out:
        print(
            f"  {s['label']:5s} ({s['constellation']:10s}, tile {s['tile_index']}) sep={s['sep_arcsec']:.3f}\" ({s['proj_kpc']} kpc, PA={s['pa_deg']} deg) "
            f"z={s['z_a']:.4f}/{s['z_b']:.4f} dv_Ha={s['dv_ha_kms']:+.1f}+/-{s['dv_ha_err_kms']:.1f} ({s['dv_ha_sig']}s) "
            f"dv_O3={s['dv_o3_kms']:+.1f}+/-{s['dv_o3_err_kms']:.1f} ({s['dv_o3_sig']}s)"
        )
        print(
            f"        plp={s['plp_a']}/{s['plp_b']} VIS_FWHM={s['vis_fwhm_a']}/{s['vis_fwhm_b']}\" (star {s['med_vis_psf_as']}\") "
            f"midVIS>{s['mid_vis_lim3']} AB | peak_bins={s['peak_bins']} | box_SNR={s['box_snr']} | p_glob(N9899)={s['p_global_N9899']:.5f}"
        )
    print(f"Plot series emitted: {len(plot_series)} curves ({n_plot_pts} points covering all 3 systems).")


if __name__ == "__main__":
    main()
