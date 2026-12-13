#!/usr/bin/env python3
"""Deterministic, dependency-free reproduction script for CWISE J042312.71-430948.4
(Gaia DR4 4839381854199347328 / Euclid DR1 -658029685431635110):
recomputes all SPHEREx DR1 Level-2 spectral bins, aperture growth, Pass 1 vs Pass 2 steadiness,
Euclid DR1 SIR 1.20-1.86 um H2O steam-band SNR, 2-component vs 3-component SED chi-squared
(WD + ultracool companion + circumbinary dust), Gate-6 trials-corrected p_global, and plot series.
"""
from __future__ import annotations

import csv
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

H_P = 6.62607015e-34
C_L = 2.99792458e8
K_B = 1.380649e-23
PC_M = 3.08567758e16
RJUP_M = 7.1492e7

SPX_BINS = [
    (0.75, 1.11), (1.11, 1.64), (1.64, 2.42),
    (2.42, 3.15), (3.15, 3.82), (3.82, 4.42), (4.42, 5.02),
]


def planck_nu(wl_um: float, temp_k: float) -> float:
    nu = C_L / (wl_um * 1e-6)
    x = min(max((H_P * nu) / (K_B * temp_k), 1e-9), 500.0)
    return (2.0 * H_P * (nu ** 3) / (C_L ** 2)) / math.expm1(x)


def solve_nnls_small(cols: list[list[float]], y: list[float]) -> list[float]:
    """Exact non-negative weighted least squares for 2 or 3 basis columns (stdlib only)."""
    k = len(cols)
    # Try full unconstrained normal equations; clamp negative coords and refit active subset
    def solve_subset(active: list[int]) -> list[float]:
        m = len(active)
        if m == 0:
            return [0.0] * k
        A = [[sum(cols[active[i]][n] * cols[active[j]][n] for n in range(len(y))) for j in range(m)] for i in range(m)]
        b = [sum(cols[active[i]][n] * y[n] for n in range(len(y))) for i in range(m)]
        # Gaussian elimination with partial pivoting
        aug = [A[i] + [b[i]] for i in range(m)]
        for p in range(m):
            piv = max(range(p, m), key=lambda r: abs(aug[r][p]))
            aug[p], aug[piv] = aug[piv], aug[p]
            if abs(aug[p][p]) < 1e-30:
                return [0.0] * k
            for r in range(p + 1, m):
                fac = aug[r][p] / aug[p][p]
                for c in range(p, m + 1):
                    aug[r][c] -= fac * aug[p][c]
        x = [0.0] * m
        for i in range(m - 1, -1, -1):
            x[i] = (aug[i][m] - sum(aug[i][j] * x[j] for j in range(i + 1, m))) / aug[i][i]
        out = [0.0] * k
        for idx, val in zip(active, x):
            out[idx] = val
        return out

    best_c = [0.0] * k
    best_rss = sum(v * v for v in y)
    # Enumerate all non-empty subsets (at most 7 subsets for k<=3!)
    for mask in range(1, 1 << k):
        act = [i for i in range(k) if (mask >> i) & 1]
        cand = solve_subset(act)
        if any(v < 0.0 for v in cand):
            continue
        rss = sum((y[n] - sum(cand[i] * cols[i][n] for i in range(k))) ** 2 for n in range(len(y)))
        if rss < best_rss:
            best_rss = rss
            best_c = cand
    return best_c


def main() -> None:
    meta = json.loads((HERE / "controls_and_gate6.json").read_text(encoding="utf-8"))
    tgt = meta["target"]
    euc = meta["euclid_astrometry"]
    g6 = meta["gate6_statistics"]
    d_pc = tgt["dist_pc"]

    # 1. SPHEREx DR1 Level-2 binning, aperture check, and Pass 1 vs Pass 2 check
    def _f(v: str) -> float:
        try:
            return float(v) if v not in ("", None) else math.nan
        except ValueError:
            return math.nan

    l2_rows = []
    with open(HERE / "spherex_l2_spectrum.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            l2_rows.append({
                "mjd": _f(r["mjd"]),
                "wl": _f(r["wl_um"]),
                "f13": _f(r["flux13_ujy"]),
                "e13": _f(r["err13_ujy"]),
                "f16": _f(r["flux16_ujy"]),
                "e16": _f(r["err16_ujy"]),
                "f20": _f(r["flux20_ujy"]),
                "e20": _f(r["err20_ujy"]),
            })

    def wmean(rows: list[dict], fk: str, ek: str) -> tuple[float, float, int]:
        valid = [r for r in rows if math.isfinite(r[fk]) and math.isfinite(r[ek]) and r[ek] > 0]
        if not valid:
            return 0.0, 999.0, 0
        w = [1.0 / (r[ek] ** 2) for r in valid]
        sw = sum(w)
        return sum(wi * r[fk] for wi, r in zip(w, valid)) / sw, 1.0 / math.sqrt(sw), len(valid)

    spx_bins = []
    for lo, hi in SPX_BINS:
        sub = [r for r in l2_rows if lo <= r["wl"] < hi]
        fm, em, n = wmean(sub, "f13", "e13")
        spx_bins.append({
            "wl_lo": lo, "wl_hi": hi, "wl_mid": round(0.5 * (lo + hi), 3),
            "n": n, "flux_ujy": round(fm, 2), "err_ujy": round(em, 2), "snr": round(fm / em, 2),
        })

    # Aperture growth across 3.8-5.0 um
    sub_w2 = [r for r in l2_rows if 3.80 <= r["wl"] <= 5.02]
    ap_r83 = wmean(sub_w2, "f13", "e13")
    ap_r101 = wmean(sub_w2, "f16", "e16")
    ap_r129 = wmean(sub_w2, "f20", "e20")

    # Pass 1 vs Pass 2 across 3.5-5.0 um
    mjds = [r["mjd"] for r in l2_rows]
    mid_mjd = 0.5 * (min(mjds) + max(mjds))
    sub_35 = [r for r in l2_rows if 3.50 <= r["wl"] <= 5.02]
    p1 = wmean([r for r in sub_35 if r["mjd"] < mid_mjd], "f13", "e13")
    p2 = wmean([r for r in sub_35 if r["mjd"] >= mid_mjd], "f13", "e13")

    # 2. Euclid DR1 SIR 1.20-1.86 um H2O steam-band SNR (Q > 0.5, NDITH >= 2)
    sir_rows = []
    with open(HERE / "euclid_sir_1d.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            q = float(r["quality"])
            nd = int(r["ndith"])
            if q > 0.5 and nd >= 2:
                sir_rows.append({"wl": float(r["wl_um"]), "s": float(r["signal"]), "e": float(r["err"])})

    def sir_band(lo: float, hi: float) -> tuple[float, float, int]:
        sub = [r for r in sir_rows if lo <= r["wl"] <= hi and r["e"] > 0]
        w = [1.0 / (r["e"] ** 2) for r in sub]
        sw = sum(w)
        return sum(wi * r["s"] for wi, r in zip(w, sub)) / sw, 1.0 / math.sqrt(sw), len(sub)

    jp, ejp, nj = sir_band(1.23, 1.32)
    h2o1, eh2o1, nw1 = sir_band(1.34, 1.40)
    hp, ehp, nh = sir_band(1.50, 1.62)
    h2o2, eh2o2, nw2 = sir_band(1.75, 1.84)
    snr_h2o_137 = (0.5 * (jp + hp) - h2o1) / math.hypot(eh2o1, 0.5 * math.hypot(ejp, ehp))
    snr_h2o_180 = (hp - h2o2) / math.hypot(ehp, eh2o2)

    # 3. Multiband SED (DES + Euclid + SPHEREx + CatWISE) 2-component vs 3-component fit
    sed_pts = []
    with open(HERE / "multiband_sed.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            sed_pts.append({
                "band": r["band"], "wl_um": float(r["wl_um"]), "mag_sys": r["mag_sys"],
                "mag": float(r["mag"]), "mag_err": float(r["mag_err"]),
                "flux_ujy": float(r["flux_ujy"]), "err_ujy": float(r["err_ujy"]),
                "use": int(r["use_in_fit"]),
            })

    fit_w = [p["wl_um"] for p in sed_pts if p["use"] == 1] + [b["wl_mid"] for b in spx_bins]
    fit_f = [p["flux_ujy"] for p in sed_pts if p["use"] == 1] + [b["flux_ujy"] for b in spx_bins]
    fit_e = [p["err_ujy"] for p in sed_pts if p["use"] == 1] + [max(b["err_ujy"], 0.05 * abs(b["flux_ujy"])) for b in spx_bins]

    # Bare WD (T=7903 K)
    b_bare = [planck_nu(w, tgt["gf21_teff_h_k"]) for w in fit_w]
    c_bare = solve_nnls_small([[b / e for b, e in zip(b_bare, fit_e)]], [f / e for f, e in zip(fit_f, fit_e)])
    chi2_bare = sum(((f - c_bare[0] * b) / e) ** 2 for f, b, e in zip(fit_f, b_bare, fit_e))

    # Best 2-comp (WD + Companion only) vs Best 3-comp (WD + Companion + Circumbinary Dust!)
    best_2 = (1e12, 0, 0, [0.0, 0.0])
    best_3 = (1e12, 0, 0, 0, [0.0, 0.0, 0.0])
    y_norm = [f / e for f, e in zip(fit_f, fit_e)]
    for twd in (8000, 10000, 12000, 15000):
        b1 = [planck_nu(w, float(twd)) for w in fit_w]
        c1n = [b / e for b, e in zip(b1, fit_e)]
        for tc in range(1800, 3201, 200):
            b2 = [planck_nu(w, float(tc)) for w in fit_w]
            c2n = [b / e for b, e in zip(b2, fit_e)]
            coef2 = solve_nnls_small([c1n, c2n], y_norm)
            chi2_2 = sum(((f - coef2[0] * x1 - coef2[1] * x2) / e) ** 2 for f, x1, x2, e in zip(fit_f, b1, b2, fit_e))
            if chi2_2 < best_2[0]:
                best_2 = (chi2_2, twd, tc, coef2)
            for td in range(450, 1151, 50):
                b3 = [planck_nu(w, float(td)) for w in fit_w]
                c3n = [b / e for b, e in zip(b3, fit_e)]
                coef3 = solve_nnls_small([c1n, c2n, c3n], y_norm)
                chi2_3 = sum(((f - coef3[0] * x1 - coef3[1] * x2 - coef3[2] * x3) / e) ** 2 for f, x1, x2, x3, e in zip(fit_f, b1, b2, b3, fit_e))
                if chi2_3 < best_3[0]:
                    best_3 = (chi2_3, twd, tc, td, coef3)

    r_comp_rjup = (d_pc * PC_M) * math.sqrt(best_3[4][1] * 1e-32 / math.pi) / RJUP_M
    r_dust_rjup = (d_pc * PC_M) * math.sqrt(best_3[4][2] * 1e-32 / math.pi) / RJUP_M

    # Absolute Vega magnitudes of J and H at d = 357.1 pc (AB->Vega: J_Vega = J_AB - 0.938, H_Vega = H_AB - 1.379)
    dm = 5.0 * math.log10(d_pc / 10.0)
    m_j_abs = (20.267 - 0.938) - dm
    m_h_abs = (20.343 - 1.379) - dm
    m_w2_abs = 15.465 - dm

    # 4. Gate-6 exact trials-corrected p_global (exact CatWISE 2-sigma 1D 0.251" & 2D quadrature 0.353" floors!)
    rho = g6["catwise_1deg_density_deg2"]
    n_tr = g6["n_trials_euclid_clean_wds"]
    p_s_cw = -math.expm1(-rho * math.pi * (g6["r_eff_cw_2sigma_as"] / 3600.0) ** 2)
    p_g_cw = -math.expm1(n_tr * math.log1p(-p_s_cw))
    p_s_cw2d = -math.expm1(-rho * math.pi * (g6["r_eff_cw_2sigma_2d_as"] / 3600.0) ** 2)
    p_g_cw2d = -math.expm1(n_tr * math.log1p(-p_s_cw2d))
    p_s_euc = -math.expm1(-rho * math.pi * (g6["r_eff_euclid_space_as"] / 3600.0) ** 2)
    p_g_euc = -math.expm1(n_tr * math.log1p(-p_s_euc))

    # Euclid PM prediction over 2017.5 -> 2025.611
    dt_euc = euc["epoch_yr"] - tgt["epoch_g4_yr"]
    pred_dra = tgt["pmra_masyr"] * dt_euc
    pred_ddec = tgt["pmdec_masyr"] * dt_euc

    # Build viewer_data.plot series
    wl_grid = [round(0.45 + i * (4.55 / 60.0), 3) for i in range(61)]
    mod3_pts = []
    mod2_pts = []
    for w in wl_grid:
        f3 = best_3[4][0] * planck_nu(w, float(best_3[1])) + best_3[4][1] * planck_nu(w, float(best_3[2])) + best_3[4][2] * planck_nu(w, float(best_3[3]))
        f2 = best_2[3][0] * planck_nu(w, float(best_2[1])) + best_2[3][1] * planck_nu(w, float(best_2[2]))
        mod3_pts.append([w, round(f3, 2)])
        mod2_pts.append([w, round(f2, 2)])

    out = {
        "spherex": {
            "n_frames": len(l2_rows),
            "bins": spx_bins,
            "w2_r83_ujy": round(ap_r83[0], 2), "w2_r83_err": round(ap_r83[1], 2), "w2_r83_snr": round(ap_r83[0] / ap_r83[1], 2),
            "w2_r101_ujy": round(ap_r101[0], 2), "w2_r129_ujy": round(ap_r129[0], 2),
            "pass1_35_50_ujy": round(p1[0], 2), "pass1_err": round(p1[1], 2), "pass1_n": p1[2],
            "pass2_35_50_ujy": round(p2[0], 2), "pass2_err": round(p2[1], 2), "pass2_n": p2[2],
        },
        "euclid_sir": {
            "n_clean_hiq": len(sir_rows),
            "snr_h2o_137": round(snr_h2o_137, 1),
            "snr_h2o_180": round(snr_h2o_180, 1),
            "m_j_abs_vega": round(m_j_abs, 2),
            "m_h_abs_vega": round(m_h_abs, 2),
            "m_w2_abs_vega": round(m_w2_abs, 2),
            "pred_pm_mas": [round(pred_dra, 1), round(pred_ddec, 1)],
        },
        "sed_model": {
            "n_pts": len(fit_w),
            "chi2_bare_wd": round(chi2_bare, 1),
            "chi2_2comp_wd_companion": round(best_2[0], 1),
            "chi2_3comp_wd_comp_dust": round(best_3[0], 1),
            "dchi2_dust_over_2comp": round(best_2[0] - best_3[0], 1),
            "t_wd_k": best_3[1],
            "t_comp_k": best_3[2],
            "r_comp_rjup": round(r_comp_rjup, 2),
            "t_dust_k": best_3[3],
            "r_dust_rjup": round(r_dust_rjup, 2),
        },
        "gate6": {
            "n_trials": n_tr,
            "rho_deg2": rho,
            "p_single_cw_2sigma": float(f"{p_s_cw:.3e}"),
            "p_global_cw_2sigma": round(p_g_cw, 6),
            "p_global_cw_2sigma_2d": round(p_g_cw2d, 6),
            "p_global_euclid_005": round(p_g_euc, 6),
        },
        "plot": {
            "mode": "spectrum",
            "title": "CWISE J042312.71-430948.4: DES + Euclid DR1 + SPHEREx DR1 + CatWISE2020 SED",
            "x_label": "Wavelength (µm)",
            "y_label": "Flux density Fν (µJy)",
            "invert_y": False,
            "x_min": 0.4,
            "x_max": 5.15,
            "y_min": 0,
            "y_max": 165,
            "legend_pos": "top-left",
            "annotations": [
                {"x": 1.38, "y": 46, "text": "Euclid SIR: H2O steam (15.7σ, 29.4σ)", "align": "center", "color": "#2563eb"},
                {"x": 4.25, "y": 148, "text": "600 K dust excess (Δχ²=+506)", "align": "center", "color": "#dc2626"},
            ],
            "series": [
                {"label": "SPHEREx DR1 L2 (205 frames, r=8.3 arcsec)", "color": "#dc2626", "style": "points", "points": [[b["wl_mid"], b["flux_ujy"], b["err_ujy"]] for b in spx_bins]},
                {"label": "Euclid DR1 VIS/Y/J/H (0.1 arcsec/px)", "color": "#2563eb", "style": "points", "points": [[p["wl_um"], p["flux_ujy"], p["err_ujy"]] for p in sed_pts if p["band"].startswith("Euclid_")]},
                {"label": "DES g/r/i/z optical", "color": "#0f766e", "style": "points", "points": [[p["wl_um"], p["flux_ujy"], p["err_ujy"]] for p in sed_pts if p["band"].startswith("DES_")]},
                {"label": "CatWISE2020 W1 & W2", "color": "#d97706", "style": "points", "points": [[p["wl_um"], p["flux_ujy"], p["err_ujy"]] for p in sed_pts if p["band"].startswith("CatWISE_")]},
                {"label": f"WD + companion + {best_3[3]} K dust (χ²={best_3[0]:.1f})", "color": "#111827", "style": "line", "points": mod3_pts},
                {"label": f"WD + companion only (χ²={best_2[0]:.1f})", "color": "#6b7280", "style": "line", "points": mod2_pts},
            ],
        },
    }

    if "--json" in sys.argv:
        print(json.dumps(out, indent=2))
        return

    s = out["spherex"]; er = out["euclid_sir"]; m = out["sed_model"]; g = out["gate6"]
    print(f"SPHEREx L2 ({s['n_frames']} frames): 3.8-5.0 um r8.3={s['w2_r83_ujy']} +/- {s['w2_r83_err']} uJy ({s['w2_r83_snr']}sig), r10.1={s['w2_r101_ujy']}, r12.9={s['w2_r129_ujy']}")
    print(f"  Pass 1 ({s['pass1_n']}): {s['pass1_35_50_ujy']} +/- {s['pass1_err']} uJy | Pass 2 ({s['pass2_n']}): {s['pass2_35_50_ujy']} +/- {s['pass2_err']} uJy")
    print(f"Euclid SIR ({er['n_clean_hiq']} hi-Q ch): H2O(1.37um)={er['snr_h2o_137']}sig, H2O(1.80um)={er['snr_h2o_180']}sig | M_J={er['m_j_abs_vega']}, M_H={er['m_h_abs_vega']}, M_W2={er['m_w2_abs_vega']}")
    print(f"SED Model ({m['n_pts']} pts): 3-comp chi2={m['chi2_3comp_wd_comp_dust']} (T_dust={m['t_dust_k']}K, R_eff={m['r_dust_rjup']} R_Jup) vs 2-comp chi2={m['chi2_2comp_wd_companion']} (dchi2=+{m['dchi2_dust_over_2comp']})")
    print(f"Gate 6 p_global (N={g['n_trials']}, rho={g['rho_deg2']}/deg2): CW_2sig(0.251 arcsec)={g['p_global_cw_2sigma']}, CW_2sig_2D(0.353 arcsec)={g['p_global_cw_2sigma_2d']}, Euclid(0.05 arcsec)={g['p_global_euclid_005']}")


if __name__ == "__main__":
    main()
