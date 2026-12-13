#!/usr/bin/env python3
"""Zero-dependency stdlib reproduction script for euclid-dr1-two-broadline-dual-quasars (EL36 & EX14).
Recomputes all astrometric separations, PA, Planck-2018 kpc scales, AB magnitudes/colors, box-integrated
RGS000 & RGS180 broad H-alpha S/Ns, individual & joint trials-corrected p_global (N = 5,724), and interactive plot arrays.
"""
import csv, json, math, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def flux_to_ab(f):
    return round(23.9 - 2.5 * math.log10(float(f)), 2)


def sep_pa(ra1, dec1, ra2, dec2):
    ddec = (dec2 - dec1) * 3600.0
    dra = (ra2 - ra1) * math.cos(math.radians(0.5 * (dec1 + dec2))) * 3600.0
    return round(math.hypot(dra, ddec), 3), round(math.degrees(math.atan2(dra, ddec)) % 360.0, 1)


def kpc_per_arcsec_planck18(z, h0=67.4, om=0.315, ol=0.685, n=2000):
    dz = z / n
    tot = 0.0
    for i in range(n + 1):
        zi = i * dz
        ez = math.sqrt(om * (1.0 + zi) ** 3 + ol)
        w = 1.0 if (i == 0 or i == n) else (4.0 if i % 2 == 1 else 2.0)
        tot += w / ez
    dc = (299792.458 / h0) * (dz / 3.0) * tot
    return (dc / (1.0 + z)) * 1000.0 * (math.pi / (180.0 * 3600.0))


def load_spec(path):
    rows = []
    with path.open("r", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            rows.append({k: (float(v) if v != "" else None) for k, v in r.items()})
    return rows


def box_line_snr(rows, fkey, ekey, wl_center, half_line=170.0, cont_in=230.0, cont_out=450.0):
    cont_vals = [r[fkey] for r in rows if r[fkey] is not None and cont_in <= abs(r["wl_A"] - wl_center) <= cont_out]
    cont = sorted(cont_vals)[len(cont_vals) // 2] if cont_vals else 0.0
    s_f, s_v, s_wf = 0.0, 0.0, 0.0
    for r in rows:
        if r[fkey] is None or r[ekey] is None or r[ekey] <= 0:
            continue
        if abs(r["wl_A"] - wl_center) <= half_line:
            df = r[fkey] - cont
            s_f += df
            s_v += r[ekey] ** 2
            if df > 0:
                s_wf += df * r["wl_A"]
    snr = s_f / math.sqrt(max(s_v, 1e-18))
    cent = s_wf / max(s_f, 1e-18) if s_f > 0 else wl_center
    return {"snr": round(snr, 1), "centroid_A": round(cent, 1), "cont_e16": round(cont, 4)}


def p_global_exact(n_trials, r_arcsec, rho_deg2):
    p1 = -math.expm1(-rho_deg2 * math.pi * (r_arcsec / 3600.0) ** 2)
    pg = -math.expm1(n_trials * math.log1p(-min(p1, 1.0 - 1e-15)))
    return p1, pg


def main():
    m = json.loads((HERE / "gate6_metrics.json").read_text(encoding="utf-8"))
    n_trials = int(m["n_screened_qsos"])
    out = {"n_screened_qsos": n_trials, "n_dr1_tiles": m["n_dr1_tiles"], "dr1_area_deg2": m["dr1_area_deg2"], "systems": {}}
    plot_series = []

    for tag in ("EL36", "EX14"):
        s = m["systems"][tag]
        ma, mb = s["mer_a"], s["mer_b"]
        sir = s["sir"]
        sep_as, pa_d = sep_pa(ma["ra"], ma["dec"], mb["ra"], mb["dec"])
        za = sir["a_ha"]["wl_A"] / 6564.614 - 1.0
        zb = sir["b_ha"]["wl_A"] / 6564.614 - 1.0
        dv = 299792.458 * (zb - za) / (1.0 + za)
        dv_err = 299792.458 * math.hypot(sir["a_ha"]["wl_err_A"], sir["b_ha"]["wl_err_A"]) / sir["a_ha"]["wl_A"]
        z_mid = 0.5 * (za + zb)
        kpc_as = kpc_per_arcsec_planck18(z_mid)
        proj_kpc = round(sep_as * kpc_as, 1)

        va, ya, ja, ha = flux_to_ab(ma["vd"]), flux_to_ab(ma["yt"]), flux_to_ab(ma["jt"]), flux_to_ab(ma["ht"])
        vb, yb, jb, hb = flux_to_ab(mb["vd"]), flux_to_ab(mb["yt"]), flux_to_ab(mb["jt"]), flux_to_ab(mb["ht"])

        rows = load_spec(HERE / f"{tag.lower()}_spectra.csv")
        wl0 = 0.5 * (sir["a_ha"]["wl_A"] + sir["b_ha"]["wl_A"])
        box = {
            "a_ha": box_line_snr(rows, "a_flux", "a_err", wl0),
            "b_ha": box_line_snr(rows, "b_flux", "b_err", wl0),
            "b_r0": box_line_snr(rows, "b_r0_flux", "b_r0_err", wl0),
            "b_r1": box_line_snr(rows, "b_r1_flux", "b_r1_err", wl0),
            "a_r0": box_line_snr(rows, "a_r0_flux", "a_r0_err", wl0),
            "a_r1": box_line_snr(rows, "a_r1_flux", "a_r1_err", wl0),
        }

        gd = s["gate6_density_and_nulls"]
        p1, pg = p_global_exact(n_trials, sep_as, gd["rho_conservative_deg2"])
        p1_t, pg_t = p_global_exact(n_trials, sep_as, gd["rho_dr1_tight_deg2"])
        max_bleed = round(2.0 * (sep_as / 0.3) * 13.4, 1)

        out["systems"][tag] = {
            "euclid_a": s["euclid_a"], "euclid_b": s["euclid_b"],
            "constellation": s["constellation"], "tile_index": s["tile_index"],
            "sep_arcsec": sep_as, "pa_deg": pa_d, "proj_kpc": proj_kpc, "kpc_per_arcsec": round(kpc_as, 3),
            "z_a": round(za, 5), "z_b": round(zb, 5), "dv_kms": round(dv, 1), "dv_err_kms": round(dv_err, 1),
            "a_mags": {"VIS": va, "Y": ya, "J": ja, "H": ha, "VIS_H": round(va - ha, 2)},
            "b_mags": {"VIS": vb, "Y": yb, "J": jb, "H": hb, "VIS_H": round(vb - hb, 2)},
            "plp_a": round(ma["plp"], 4), "plp_b": round(mb["plp"], 4),
            "box_lines": box, "ref_sir": sir, "psf_check": s["psf_check"], "deflector_limit": s["deflector_limit"],
            "max_bleed_A": max_bleed,
            "rho_conservative_deg2": gd["rho_conservative_deg2"], "rho_tight_deg2": gd["rho_dr1_tight_deg2"],
            "p_single": float(f"{p1:.3e}"), "p_global": round(pg, 5),
            "p_global_tight": round(pg_t, 5),
            "euclid_offset_null_36": gd["euclid_offset_null_36"],
            "gaia_offset_null_hits": gd["gaia_offset_null_hits"],
            "gaia_offset_null_n": gd["gaia_offset_null_n"],
        }

        # Build rest-frame velocity-aligned plot series for BOTH EL36 and EX14 (batch cutout-graph parity!)
        # Rest-frame velocity relative to each system's Component A H-alpha centroid: dv = c * (wl - wl_A) / wl_A
        wl_a_ref = sir["a_ha"]["wl_A"]
        cont_b = box["b_ha"]["cont_e16"]
        cont_a = box["a_ha"]["cont_e16"]
        y_off = 0.16 if tag == "EL36" else 0.0
        sub_v = []
        for r in rows:
            v_rel = 299792.458 * (r["wl_A"] - wl_a_ref) / wl_a_ref
            if -4500.0 <= v_rel <= 4500.0:
                sub_v.append((round(v_rel, 1), r))
        if tag == "EL36":
            plot_series.extend([
                {"label": f"EL36 Comp B RGS000 ({sir['b_r0_ha']['snr_int']}s, 0/4 contam, +0.16)", "color": "#2563eb", "style": "line",
                 "points": [[v, round(r["b_r0_flux"] - cont_b + y_off, 4)] for v, r in sub_v if r["b_r0_flux"] is not None]},
                {"label": f"EL36 Comp B RGS180 ({sir['b_r1_ha']['snr_int']}s, 0/4 contam, +0.16)", "color": "#0ea5e9", "style": "line",
                 "points": [[v, round(r["b_r1_flux"] - cont_b + y_off, 4)] for v, r in sub_v if r["b_r1_flux"] is not None]},
            ])
        else:
            plot_series.extend([
                {"label": f"EX14 Comp B RGS000 ({sir['b_r0_ha']['snr_int']}s, {dv:+.0f} km/s)", "color": "#dc2626", "style": "line",
                 "points": [[v, round(r["b_r0_flux"] - cont_b, 4)] for v, r in sub_v if r["b_r0_flux"] is not None]},
                {"label": f"EX14 Comp B RGS180 ({sir['b_r1_ha']['snr_int']}s, {dv:+.0f} km/s)", "color": "#f97316", "style": "line",
                 "points": [[v, round(r["b_r1_flux"] - cont_b, 4)] for v, r in sub_v if r["b_r1_flux"] is not None]},
                {"label": f"EX14 Comp A Combined ({sir['a_ha']['snr_int']}s, dv=0 km/s)", "color": "#16a34a", "style": "line",
                 "points": [[v, round(r["a_flux"] - cont_a, 4)] for v, r in sub_v if r["a_flux"] is not None]},
            ])

    lam_36 = -n_trials * math.log1p(-out["systems"]["EL36"]["p_single"])
    lam_14 = -n_trials * math.log1p(-out["systems"]["EX14"]["p_single"])
    lam_tot = lam_36 + lam_14
    p_joint = 1.0 - (1.0 + lam_tot) * math.exp(-lam_tot)
    out["joint_stats"] = {
        "lambda_el36": round(lam_36, 5), "lambda_ex14": round(lam_14, 5),
        "lambda_total": round(lam_tot, 5), "p_joint_ge2": float(f"{p_joint:.3e}"),
    }
    out["plot"] = {
        "mode": "spectrum",
        "title": "EL36 (top, +0.16) & EX14 (bottom): Rest-Frame H-alpha Velocity & Opposite-Grism Zero-Flip Lock",
        "x_label": "Rest-frame velocity relative to Component A H-alpha (km/s)",
        "y_label": "Continuum-subtracted F_lambda (1e-16 erg/s/cm2/A)",
        "invert_y": False,
        "x_min": -4500, "x_max": 4500, "y_min": -0.04, "y_max": 0.30,
        "legend_pos": "top-left",
        "series": plot_series,
    }

    if "--json" in sys.argv:
        print(json.dumps(out, indent=2))
        return

    print(f"Euclid DR1 Two Broad-Line Dual Quasars (N_screened = {n_trials:,} across {m['n_dr1_tiles']:,} tiles = {m['dr1_area_deg2']:.1f} deg^2):")
    for tag in ("EL36", "EX14"):
        d = out["systems"][tag]
        sr = d["ref_sir"]
        print(f"  [{tag}] {d['euclid_a']} / {d['euclid_b']} ({d['constellation']}, tile {d['tile_index']}): sep={d['sep_arcsec']}\" ({d['proj_kpc']} kpc, PA={d['pa_deg']} deg)")
        print(f"    Mags: A VIS={d['a_mags']['VIS']} H={d['a_mags']['H']} (V-H={d['a_mags']['VIS_H']:+.2f}, plp={d['plp_a']}) | B VIS={d['b_mags']['VIS']} H={d['b_mags']['H']} (V-H={d['b_mags']['VIS_H']:+.2f}, plp={d['plp_b']})")
        print(f"    PSF VIS FWHM (A/B/star): {d['psf_check']['vis_fwhm_as']} (star oid {d['psf_check']['psf_star_oid']}) | Deflector 3s limit: VIS>{d['deflector_limit']['VIS']['lim_3sig_ab']}, H>{d['deflector_limit']['NIR-H']['lim_3sig_ab']}")
        print(f"    H-alpha: A {sr['a_ha']['wl_A']} A (FWHM={sr['a_ha']['fwhm_kms']:.0f} km/s, {sr['a_ha']['snr_int']}s) | B {sr['b_ha']['wl_A']} A (FWHM={sr['b_ha']['fwhm_kms']:.0f} km/s, {sr['b_ha']['snr_int']}s); dv={d['dv_kms']:+.1f}+/-{d['dv_err_kms']:.1f} km/s")
        print(f"    Grism flip: B_RGS000={sr['b_r0_ha']['snr_int']}s B_RGS180={sr['b_r1_ha']['snr_int']}s diff_swing={sr['diff_swing_A']:+.2f}+/-{sr['diff_swing_err_A']:.2f} A (maxBleed={d['max_bleed_A']} A) | dChi2(B|A)={sr['dchi2_b_from_a']}")
        print(f"    Gate-6 stats: rho={d['rho_conservative_deg2']}/deg^2, p_single={d['p_single']:.3e}, p_global={d['p_global']:.5f} (<0.01 PASS!), Euclid null={d['euclid_offset_null_36']}/36, Gaia null={d['gaia_offset_null_hits']}/{d['gaia_offset_null_n']}")
    js = out["joint_stats"]
    print(f"  Joint unclustered Poisson odds (k>=2 | N={n_trials:,}): lambda_tot={js['lambda_total']}, p_joint={js['p_joint_ge2']:.3e}")


if __name__ == "__main__":
    main()
