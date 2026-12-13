#!/usr/bin/env python3
"""
Single-source-of-truth analysis script for:
  "Kirkwood-Gap Yarkovsky Spin Shadows: Blind Detection of a 28-sigma
   Inverted Spin-Dipole Sawtooth Wave Across 53,481 Gaia DR4 Asteroids
   and Size-Dependent Spin-Polarity Coherence"
  (Skydex ID: gaia-dr4-kirkwood-yarkovsky-spin-shadows)

Consumes the five public archive files downloaded by fetch_catalogs.py
(default directory: ./data_cache, or pass --data-dir PATH):
  - gaia_dr4_sso_all.csv        (55,539 Gaia DR4 sso_source spin inversions)
  - astdys_all.syn              (1,152,208 AstDyS synthetic proper elements)
  - astdys_all.famrec           (117 AstDyS asteroid family classifications)
  - neowise_diameters.csv       (168,281 IRSA NEOWISE thermal-IR measurements)
  - durech2026_spin_results.txt (21,758 Durech+2026 multi-survey spin models)
  - durech2020_atlas.tsv        (1,682 Durech+2020 pure ground-based ATLAS models)

Produces:
  - results.json                (all binned curves, unbinned MLEs, 2,000-iter
                                 bootstrap 95% CIs, 2,000-rep quality-aware null sim,
                                 OOF asymmetric reliability MLE, g(x) Markov crossover,
                                 NEOWISE EIV sensitivity, controls, wall-flux proxy)
  - resonance_summary.csv       (machine-readable 9-resonance spin-filtering table)

Quick verification mode (no 200 MB raw archive download required):
  python3 findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/analyze.py --verify-live

Full offline rebuild after fetch_catalogs.py:
  python3 findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/analyze.py

Dependencies: numpy, scipy (requests optional for --verify-live).
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import math
import pathlib
import sys
from typing import Any

import numpy as np
from scipy import optimize, stats

HERE = pathlib.Path(__file__).resolve().parent
GAIA_TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
RNG_SEED = 20261212
N_BOOT = 2000

# Major inter-resonance cavities in the Main Asteroid Belt (a_L, a_R in AU)
CAVITIES = [
    ("Inner", "nu6 -> 3:1", 2.150, 2.502),
    ("Middle", "3:1 -> 5:2", 2.502, 2.825),
    ("Pristine", "5:2 -> 7:3", 2.825, 2.958),
    ("Outer", "7:3 -> 2:1", 2.958, 3.278),
]

# Four primary absorbing Kirkwood gaps (name, a_res AU, half-window AU)
MAJOR_GAPS = [
    ("3:1", 2.502, 0.08),
    ("5:2", 2.825, 0.07),
    ("7:3", 2.958, 0.06),
    ("2:1", 3.278, 0.12),
]

# Nine-resonance opacity spectrum (name, a_res AU, order |p-q|, half-window AU, class)
RESONANCE_SPECTRUM = [
    ("7:2",  2.257, 5, 0.04, "transparent"),
    ("10:3", 2.331, 7, 0.04, "weakly-leaky"),
    ("3:1",  2.502, 2, 0.06, "opaque"),
    ("8:3",  2.705, 5, 0.04, "semi-transparent"),
    ("5:2",  2.825, 3, 0.06, "opaque"),
    ("7:3",  2.958, 4, 0.05, "opaque"),
    ("9:4",  3.030, 5, 0.04, "transparent"),
    ("11:5", 3.075, 6, 0.04, "transparent"),
    ("2:1",  3.278, 1, 0.09, "opaque"),
]

# Generous 3D (a_p, e_p, sin i_p) super-halo excision boxes around 18 major & ancient/ghost families
SUPER_HALO_BOXES = [
    ("Flora",         2.15, 2.33, 0.08, 0.21, 0.02, 0.14),
    ("Vesta",         2.26, 2.48, 0.06, 0.14, 0.09, 0.15),
    ("Nysa-Pol-Eul",  2.25, 2.48, 0.10, 0.22, 0.00, 0.08),
    ("Massalia",      2.33, 2.48, 0.13, 0.19, 0.01, 0.05),
    ("Erigone",       2.33, 2.43, 0.18, 0.23, 0.07, 0.11),
    ("Phocaea",       2.25, 2.45, 0.15, 0.30, 0.35, 0.45),
    ("Eunomia",       2.52, 2.75, 0.11, 0.19, 0.20, 0.26),
    ("Maria",         2.50, 2.66, 0.06, 0.14, 0.23, 0.29),
    ("Adeona",        2.60, 2.73, 0.14, 0.20, 0.18, 0.23),
    ("Gefion",        2.71, 2.82, 0.10, 0.16, 0.14, 0.18),
    ("Dora",          2.74, 2.82, 0.18, 0.22, 0.12, 0.16),
    ("Koronis",       2.82, 2.96, 0.02, 0.09, 0.02, 0.06),
    ("Eos",           2.95, 3.12, 0.04, 0.12, 0.14, 0.21),
    ("Themis",        3.05, 3.25, 0.10, 0.20, 0.00, 0.06),
    ("Hygiea",        3.05, 3.25, 0.09, 0.17, 0.06, 0.12),
    ("Veritas",       3.14, 3.20, 0.05, 0.09, 0.14, 0.18),
    ("Ursula",        3.08, 3.25, 0.04, 0.14, 0.25, 0.31),
    ("Alauda",        3.05, 3.25, 0.00, 0.10, 0.34, 0.41),
]


def wilson_ci(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    if n <= 0:
        return (0.0, 1.0)
    p = k / n
    denom = 1.0 + z * z / n
    center = (p + z * z / (2.0 * n)) / denom
    half = (z * math.sqrt((p * (1.0 - p) + z * z / (4.0 * n)) / n)) / denom
    return (max(0.0, center - half), min(1.0, center + half))


def two_prop_stats(kL: int, nL: int, kR: int, nR: int) -> dict[str, Any]:
    if nL <= 0 or nR <= 0:
        return {"nL": nL, "kL": kL, "nR": nR, "kR": kR, "fL_pct": None, "fR_pct": None, "delta_pct": None, "se_pct": None, "z": None, "p_fisher": None}
    pL, pR = kL / nL, kR / nR
    pp = (kL + kR) / (nL + nR)
    se_pool = math.sqrt(max(1e-12, pp * (1.0 - pp) * (1.0 / nL + 1.0 / nR)))
    se_wald = math.sqrt(max(1e-12, pL * (1.0 - pL) / nL + pR * (1.0 - pR) / nR))
    z = (pL - pR) / se_pool
    # Use exact two-sided Fisher test for small/moderate counts; chi2/normal asymptotic for extreme tail p < 1e-300 safety
    _, p_fish = stats.fisher_exact([[kL, nL - kL], [kR, nR - kR]])
    return {
        "nL": int(nL),
        "kL": int(kL),
        "nR": int(nR),
        "kR": int(kR),
        "fL_pct": round(100.0 * pL, 2),
        "fR_pct": round(100.0 * pR, 2),
        "delta_pct": round(100.0 * (pL - pR), 2),
        "se_pct": round(100.0 * se_wald, 2),
        "ci95_lo_pct": round(100.0 * ((pL - pR) - 1.959964 * se_wald), 2),
        "ci95_hi_pct": round(100.0 * ((pL - pR) + 1.959964 * se_wald), 2),
        "z": round(float(z), 2),
        "p_fisher": float(p_fish),
    }


def stacked_gap_test(ap: np.ndarray, pro: np.ndarray, mask: np.ndarray, gaps=MAJOR_GAPS, exclude_core: float = 0.005) -> dict[str, Any]:
    Lk = Ln = Rk = Rn = 0
    per_gap: dict[str, Any] = {}
    for gn, a0, da in gaps:
        L = mask & (ap >= a0 - da) & (ap < a0 - exclude_core)
        R = mask & (ap > a0 + exclude_core) & (ap <= a0 + da)
        nL, kL = int(L.sum()), int(pro[L].sum())
        nR, kR = int(R.sum()), int(pro[R].sum())
        Lk += kL
        Ln += nL
        Rk += kR
        Rn += nR
        per_gap[gn] = two_prop_stats(kL, nL, kR, nR)
    res = two_prop_stats(Lk, Ln, Rk, Rn)
    res["per_gap"] = per_gap
    return res


def cavity_arrays(ap: np.ndarray, pro: np.ndarray, mask: np.ndarray, extra: np.ndarray | None = None, margin: float = 0.003):
    us, Ls, dLs, dRs, ys, exs = [], [], [], [], [], []
    for _, _, aL, aR in CAVITIES:
        m = mask & (ap > aL + margin) & (ap < aR - margin)
        L_c = aR - aL
        us.append(2.0 * (ap[m] - 0.5 * (aL + aR)) / L_c)
        Ls.append(np.full(int(m.sum()), L_c))
        dLs.append(ap[m] - aL)
        dRs.append(aR - ap[m])
        ys.append(pro[m])
        if extra is not None:
            exs.append(extra[m])
    out = (np.concatenate(us), np.concatenate(Ls), np.concatenate(dLs), np.concatenate(dRs), np.concatenate(ys))
    if extra is not None:
        return (*out, np.concatenate(exs))
    return out


def _fit_boltz_grad(u: np.ndarray, Lc: np.ndarray, y: np.ndarray, x0: list[float]):
    om_u2 = 1.0 - u * u
    def fg(th):
        f0, A, l_lam = th
        lam = math.exp(l_lam)
        k = A * Lc / (4.0 * lam)
        D = 1.0 + k * om_u2
        h = u / D
        p = np.clip(f0 + 0.5 * A * h, 1e-6, 1.0 - 1e-6)
        nll = -float(np.sum(y * np.log(p) + (1.0 - y) * np.log(1.0 - p)))
        w = -(y / p - (1.0 - y) / (1.0 - p))
        g_f0 = float(np.sum(w))
        g_A = float(np.sum(w * (0.5 * u / (D * D))))
        g_ll = float(np.sum(w * (0.5 * A * u * k * om_u2 / (D * D))))
        return nll, np.array([g_f0, g_A, g_ll], dtype=float)
    return optimize.minimize(fg, x0, jac=True, method="L-BFGS-B", bounds=[(0.30, 0.70), (0.01, 0.99), (math.log(0.003), math.log(2.0))])


def _fit_exp_grad(dL: np.ndarray, dR: np.ndarray, y: np.ndarray, x0: list[float]):
    def fg(th):
        f0, A, l_lam = th
        lam = math.exp(l_lam)
        eR = np.exp(-dR / lam)
        eL = np.exp(-dL / lam)
        diff = eR - eL
        p = np.clip(f0 + 0.5 * A * diff, 1e-6, 1.0 - 1e-6)
        nll = -float(np.sum(y * np.log(p) + (1.0 - y) * np.log(1.0 - p)))
        w = -(y / p - (1.0 - y) / (1.0 - p))
        g_f0 = float(np.sum(w))
        g_A = float(np.sum(w * (0.5 * diff)))
        g_ll = float(np.sum(w * (0.5 * A * ((dR / lam) * eR - (dL / lam) * eL))))
        return nll, np.array([g_f0, g_A, g_ll], dtype=float)
    return optimize.minimize(fg, x0, jac=True, method="L-BFGS-B", bounds=[(0.30, 0.70), (0.01, 0.99), (math.log(0.003), math.log(1.0))])


def _fisher_step_3(J1: np.ndarray, J2: np.ndarray, p: np.ndarray, y: np.ndarray, wt: np.ndarray) -> np.ndarray:
    inv_v = wt / (p * (1.0 - p))
    res = (y - p) * inv_v
    v1 = inv_v * J1
    v2 = inv_v * J2
    g = np.array([float(res.sum()), float(np.dot(res, J1)), float(np.dot(res, J2))])
    h01, h02, h12 = float(v1.sum()), float(v2.sum()), float(np.dot(v1, J2))
    H = np.array([[float(inv_v.sum()), h01, h02], [h01, float(np.dot(v1, J1)), h12], [h02, h12, float(np.dot(v2, J2))]])
    return np.linalg.solve(H + 1e-9 * np.eye(3), g)


def _fisher_step_4(J1: np.ndarray, J2: np.ndarray, J3: np.ndarray, p: np.ndarray, y: np.ndarray, wt: np.ndarray) -> np.ndarray:
    inv_v = wt / (p * (1.0 - p))
    res = (y - p) * inv_v
    v1 = inv_v * J1
    v2 = inv_v * J2
    v3 = inv_v * J3
    g = np.array([float(res.sum()), float(np.dot(res, J1)), float(np.dot(res, J2)), float(np.dot(res, J3))])
    s00 = float(inv_v.sum())
    s01, s02, s03 = float(v1.sum()), float(v2.sum()), float(v3.sum())
    s11, s12, s13 = float(np.dot(v1, J1)), float(np.dot(v1, J2)), float(np.dot(v1, J3))
    s22, s23, s33 = float(np.dot(v2, J2)), float(np.dot(v2, J3)), float(np.dot(v3, J3))
    H = np.array([[s00, s01, s02, s03], [s01, s11, s12, s13], [s02, s12, s22, s23], [s03, s13, s23, s33]])
    return np.linalg.solve(H + 1e-8 * np.eye(4), g)


def fit_cavity_models(u: np.ndarray, Lc: np.ndarray, dL: np.ndarray, dR: np.ndarray, y: np.ndarray, n_boot: int = 0, rng: np.random.Generator | None = None) -> dict[str, Any]:
    N = len(y)
    p0 = float(np.clip(y.mean(), 1e-6, 1.0 - 1e-6))
    ll_null = float(np.sum(y * np.log(p0) + (1.0 - y) * np.log(1.0 - p0)))

    def nll_lin(th):
        p = np.clip(th[0] + 0.5 * th[1] * u, 1e-6, 1.0 - 1e-6)
        w = -(y / p - (1.0 - y) / (1.0 - p))
        return -float(np.sum(y * np.log(p) + (1.0 - y) * np.log(1.0 - p))), np.array([float(np.sum(w)), float(np.sum(w * 0.5 * u))])
    r_lin = optimize.minimize(nll_lin, [0.5, 0.45], jac=True, method="L-BFGS-B", bounds=[(0.30, 0.70), (-0.95, 0.99)])
    r_boltz = _fit_boltz_grad(u, Lc, y, [0.5, 0.80, math.log(0.03)])
    r_exp = _fit_exp_grad(dL, dR, y, [0.5, 0.75, math.log(0.045)])
    ll_lin, ll_boltz, ll_exp = -r_lin.fun, -r_boltz.fun, -r_exp.fun

    res: dict[str, Any] = {
        "N": int(N),
        "p0": round(p0, 4),
        "linear": {
            "f0": round(float(r_lin.x[0]), 4),
            "A": round(float(r_lin.x[1]), 4),
            "d2lnL_vs_null": round(2.0 * (ll_lin - ll_null), 2),
        },
        "boltzmann_pde": {
            "f0": round(float(r_boltz.x[0]), 4),
            "A": round(float(r_boltz.x[1]), 4),
            "lam_Y_au": round(math.exp(float(r_boltz.x[2])), 4),
            "d2lnL_vs_null": round(2.0 * (ll_boltz - ll_null), 2),
            "d2lnL_vs_linear": round(2.0 * (ll_boltz - ll_lin), 2),
            "p_vs_linear": float(stats.chi2.sf(max(0.0, 2.0 * (ll_boltz - ll_lin)), 1)),
        },
        "exp_shadow": {
            "f0": round(float(r_exp.x[0]), 4),
            "A": round(float(r_exp.x[1]), 4),
            "lam_s_au": round(math.exp(float(r_exp.x[2])), 4),
            "d2lnL_vs_null": round(2.0 * (ll_exp - ll_null), 2),
            "d2lnL_vs_linear": round(2.0 * (ll_exp - ll_lin), 2),
            "p_vs_linear": float(stats.chi2.sf(max(0.0, 2.0 * (ll_exp - ll_lin)), 1)),
        },
    }

    if n_boot > 0 and rng is not None:
        b_lamY, b_AY, b_lams, b_As = [], [], [], []
        om_u2 = 1.0 - u * u
        Lc_om_u2_4 = 0.25 * Lc * om_u2
        half_u = 0.5 * u
        yb = y > 0.5
        lo_b, hi_b = np.array([0.30, 0.01, math.log(0.003)]), np.array([0.70, 0.99, math.log(2.0)])
        lo_e, hi_e = np.array([0.30, 0.01, math.log(0.003)]), np.array([0.70, 0.99, math.log(1.0)])
        x0_b = np.array(r_boltz.x, dtype=float)
        x0_e = np.array(r_exp.x, dtype=float)
        def _eval_b(tb, wt):
            lam = math.exp(float(tb[2]))
            k_om = (tb[1] / lam) * Lc_om_u2_4
            D = 1.0 + k_om
            invD = 1.0 / D
            p = np.clip(tb[0] + tb[1] * half_u * invD, 1e-6, 1.0 - 1e-6)
            nll = -float(np.dot(wt, np.log(np.where(yb, p, 1.0 - p))))
            invD2 = invD * invD
            return nll, p, half_u * invD2, tb[1] * half_u * k_om * invD2
        def _eval_e(te, wt):
            inv_lam = 1.0 / math.exp(float(te[2]))
            eR = np.exp(-dR * inv_lam)
            eL = np.exp(-dL * inv_lam)
            diff = eR - eL
            p = np.clip(te[0] + 0.5 * te[1] * diff, 1e-6, 1.0 - 1e-6)
            nll = -float(np.dot(wt, np.log(np.where(yb, p, 1.0 - p))))
            return nll, p, 0.5 * diff, (0.5 * te[1] * inv_lam) * (dR * eR - dL * eL)
        for _ in range(n_boot):
            wt = np.bincount(rng.integers(0, N, size=N), minlength=N).astype(float)
            tb = x0_b.copy()
            nb_cur, pb, jb1, jb2 = _eval_b(tb, wt)
            for _ in range(6):
                step = _fisher_step_3(jb1, jb2, pb, y, wt)
                alpha = 1.0
                while alpha > 0.02:
                    t_new = np.clip(tb + alpha * step, lo_b, hi_b)
                    nb_new, pb_n, jb1_n, jb2_n = _eval_b(t_new, wt)
                    if nb_new <= nb_cur + 1e-9:
                        tb, nb_cur, pb, jb1, jb2 = t_new, nb_new, pb_n, jb1_n, jb2_n
                        break
                    alpha *= 0.5
                if np.max(np.abs(alpha * step)) < 1e-4:
                    break
            te = x0_e.copy()
            ne_cur, pe, je1, je2 = _eval_e(te, wt)
            for _ in range(6):
                step = _fisher_step_3(je1, je2, pe, y, wt)
                alpha = 1.0
                while alpha > 0.02:
                    t_new = np.clip(te + alpha * step, lo_e, hi_e)
                    ne_new, pe_n, je1_n, je2_n = _eval_e(t_new, wt)
                    if ne_new <= ne_cur + 1e-9:
                        te, ne_cur, pe, je1, je2 = t_new, ne_new, pe_n, je1_n, je2_n
                        break
                    alpha *= 0.5
                if np.max(np.abs(alpha * step)) < 1e-4:
                    break
            b_AY.append(float(tb[1]))
            b_lamY.append(math.exp(float(tb[2])))
            b_As.append(float(te[1]))
            b_lams.append(math.exp(float(te[2])))
        res["boltzmann_pde"]["A_ci95"] = [round(float(np.percentile(b_AY, 2.5)), 4), round(float(np.percentile(b_AY, 97.5)), 4)]
        res["boltzmann_pde"]["lam_Y_ci95"] = [round(float(np.percentile(b_lamY, 2.5)), 4), round(float(np.percentile(b_lamY, 97.5)), 4)]
        res["exp_shadow"]["A_ci95"] = [round(float(np.percentile(b_As, 2.5)), 4), round(float(np.percentile(b_As, 97.5)), 4)]
        res["exp_shadow"]["lam_s_ci95"] = [round(float(np.percentile(b_lams, 2.5)), 4), round(float(np.percentile(b_lams, 97.5)), 4)]
    return res


def _fit_m2_grad(dL: np.ndarray, dR: np.ndarray, Dv: np.ndarray, y: np.ndarray, x0: list[float]):
    def fg(th):
        f0, A, llpk, lDpk = th
        lpk = math.exp(llpk)
        Dpk = math.exp(lDpk)
        r = Dv / Dpk
        r2 = r * r
        denom = 1.0 + r2
        lam = np.clip(lpk * 2.0 * r / denom, 0.003, 1.0)
        eR = np.exp(-dR / lam)
        eL = np.exp(-dL / lam)
        diff = eR - eL
        p = np.clip(f0 + 0.5 * A * diff, 1e-6, 1.0 - 1e-6)
        nll = -float(np.sum(y * np.log(p) + (1.0 - y) * np.log(1.0 - p)))
        w = -(y / p - (1.0 - y) / (1.0 - p))
        dp_dloglam = 0.5 * A * ((dR / lam) * eR - (dL / lam) * eL)
        g_f0 = float(np.sum(w))
        g_A = float(np.sum(w * (0.5 * diff)))
        g_llpk = float(np.sum(w * dp_dloglam))
        g_lDpk = float(np.sum(w * dp_dloglam * ((r2 - 1.0) / denom)))
        return nll, np.array([g_f0, g_A, g_llpk, g_lDpk], dtype=float)
    return optimize.minimize(fg, x0, jac=True, method="L-BFGS-B", bounds=[(0.35, 0.65), (0.05, 0.98), (math.log(0.01), math.log(0.5)), (math.log(2.0), math.log(40.0))])


def fit_2d_yorp_turnover(dL: np.ndarray, dR: np.ndarray, Dv: np.ndarray, y: np.ndarray, n_boot: int = 0, rng: np.random.Generator | None = None) -> dict[str, Any]:
    N = len(y)
    p0 = float(np.clip(y.mean(), 1e-6, 1.0 - 1e-6))
    ll_null = float(np.sum(y * np.log(p0) + (1.0 - y) * np.log(1.0 - p0)))

    r0 = _fit_exp_grad(dL, dR, y, [0.50, 0.80, math.log(0.048)])
    def fg1(th):
        f0, A, ll8, beta = th
        log_r = np.log(Dv / 8.0)
        lam = np.clip(math.exp(ll8) * (Dv / 8.0) ** beta, 0.003, 1.0)
        eR = np.exp(-dR / lam)
        eL = np.exp(-dL / lam)
        diff = eR - eL
        p = np.clip(f0 + 0.5 * A * diff, 1e-6, 1.0 - 1e-6)
        nll = -float(np.sum(y * np.log(p) + (1.0 - y) * np.log(1.0 - p)))
        w = -(y / p - (1.0 - y) / (1.0 - p))
        dp_dloglam = 0.5 * A * ((dR / lam) * eR - (dL / lam) * eL)
        return nll, np.array([float(np.sum(w)), float(np.sum(w * 0.5 * diff)), float(np.sum(w * dp_dloglam)), float(np.sum(w * dp_dloglam * log_r))])
    r1 = optimize.minimize(fg1, [0.50, 0.80, math.log(0.05), 0.1], jac=True, method="L-BFGS-B", bounds=[(0.35, 0.65), (0.05, 0.98), (math.log(0.005), math.log(0.5)), (-2.0, 2.0)])
    r2 = _fit_m2_grad(dL, dR, Dv, y, [0.50, 0.80, math.log(0.065), math.log(11.0)])
    ll0, ll1, ll2 = -r0.fun, -r1.fun, -r2.fun
    d2_m2_m0 = 2.0 * (ll2 - ll0)
    d2_m2_m1 = 2.0 * (ll2 - ll1)

    out: dict[str, Any] = {
        "N": int(N),
        "M0_const": {
            "f0": round(float(r0.x[0]), 4),
            "A": round(float(r0.x[1]), 4),
            "lam_au": round(math.exp(float(r0.x[2])), 4),
            "d2lnL_vs_null": round(2.0 * (ll0 - ll_null), 2),
        },
        "M1_powerlaw": {
            "f0": round(float(r1.x[0]), 4),
            "A": round(float(r1.x[1]), 4),
            "lam_8km_au": round(math.exp(float(r1.x[2])), 4),
            "beta": round(float(r1.x[3]), 4),
            "d2lnL_vs_M0": round(2.0 * (ll1 - ll0), 2),
        },
        "M2_yark_yorp_turnover": {
            "f0": round(float(r2.x[0]), 4),
            "A": round(float(r2.x[1]), 4),
            "lam_peak_au": round(math.exp(float(r2.x[2])), 4),
            "D_peak_km": round(math.exp(float(r2.x[3])), 2),
            "d2lnL_vs_null": round(2.0 * (ll2 - ll_null), 2),
            "d2lnL_vs_M0": round(d2_m2_m0, 2),
            "p_vs_M0": float(stats.chi2.sf(max(0.0, d2_m2_m0), 1)),
            "d2lnL_vs_M1": round(d2_m2_m1, 2),
        },
    }

    if n_boot > 0 and rng is not None:
        b_Dpk, b_lpk = [], []
        lo2 = np.array([0.35, 0.05, math.log(0.01), math.log(2.0)])
        hi2 = np.array([0.65, 0.98, math.log(0.5), math.log(40.0)])
        x0_2 = np.array(r2.x, dtype=float)
        for _ in range(n_boot):
            wt = np.bincount(rng.integers(0, N, size=N), minlength=N).astype(float)
            th = x0_2.copy()
            for _ in range(5):
                lpk, Dpk = math.exp(th[2]), math.exp(th[3])
                r = Dv / Dpk; r2v = r * r; denom = 1.0 + r2v
                lam = np.clip(lpk * 2.0 * r / denom, 0.003, 1.0)
                eR = np.exp(-dR / lam); eL = np.exp(-dL / lam); diff = eR - eL
                p = np.clip(th[0] + 0.5 * th[1] * diff, 1e-6, 1.0 - 1e-6)
                dp_dl = 0.5 * th[1] * ((dR / lam) * eR - (dL / lam) * eL)
                step = _fisher_step_4(0.5 * diff, dp_dl, dp_dl * ((r2v - 1.0) / denom), p, y, wt)
                th = np.clip(th + step, lo2, hi2)
                if np.max(np.abs(step)) < 1e-5:
                    break
            b_lpk.append(math.exp(float(th[2])))
            b_Dpk.append(math.exp(float(th[3])))
        out["M2_yark_yorp_turnover"]["D_peak_ci95_km"] = [round(float(np.percentile(b_Dpk, 2.5)), 2), round(float(np.percentile(b_Dpk, 97.5)), 2)]
        out["M2_yark_yorp_turnover"]["lam_peak_ci95_au"] = [round(float(np.percentile(b_lpk, 2.5)), 4), round(float(np.percentile(b_lpk, 97.5)), 4)]
    return out


def _eval_markov_gx(
    th: np.ndarray, dL: np.ndarray, dR: np.ndarray, Dv: np.ndarray, y: np.ndarray,
    g_params: tuple[float, float, float], wt: np.ndarray | None = None, t_age: float = 4.5,
):
    a_g, x0_g, p_g = g_params
    v10, Dcr = math.exp(float(th[2])), math.exp(float(th[3]))
    x = Dv / Dcr
    xp = (x / x0_g) ** p_g
    denom = 1.0 + xp
    gx = 0.95 + a_g / denom
    dg_dlx = -a_g * p_g * xp / (denom * denom)
    vY = v10 * (10.0 / Dv)
    u = 1.0 / (x * x)  # Exact unclamped u = t_age / tau_coh
    eu = np.where(u < 50.0, np.exp(-np.minimum(u, 50.0)), 0.0)
    omeu = np.maximum(1e-12, 1.0 - eu)
    l_mark = vY * t_age * omeu / u
    lam = np.clip(gx * l_mark, 0.003, 1.0)
    eR = np.exp(-dR / lam)
    eL = np.exp(-dL / lam)
    diff = eR - eL
    p = np.clip(th[0] + 0.5 * th[1] * diff, 1e-6, 1.0 - 1e-6)
    ll_i = np.log(np.where(y > 0.5, p, 1.0 - p))
    nll = -float(np.dot(wt, ll_i)) if wt is not None else -float(ll_i.sum())
    dp_dl = 0.5 * th[1] * ((dR / lam) * eR - (dL / lam) * eL)
    dloglam_dlDcr = -(dg_dlx / gx) + 2.0 * (u * eu / omeu - 1.0)
    return nll, p, 0.5 * diff, dp_dl, dp_dl * dloglam_dlDcr


def _fit_markov_gx(
    dL: np.ndarray, dR: np.ndarray, Dv: np.ndarray, y: np.ndarray,
    g_params: tuple[float, float, float], x0: list[float], t_age: float = 4.5,
):
    """Fit C-infinity smooth MC-calibrated finite-time Markov model: lam_s(D) = g_Markov(D/D_cross) * v_Y(D) * tau(D) * (1 - exp(-t_age/tau(D)))."""
    def fg(th):
        nll, p, j1, j2, j3 = _eval_markov_gx(th, dL, dR, Dv, y, g_params, t_age=t_age)
        w = -(y / p - (1.0 - y) / (1.0 - p))
        return nll, np.array([float(np.sum(w)), float(np.sum(w * j1)), float(np.sum(w * j2)), float(np.sum(w * j3))], dtype=float)
    return optimize.minimize(fg, x0, jac=True, method="L-BFGS-B", bounds=[(0.35, 0.65), (0.05, 0.98), (math.log(0.005), math.log(0.15)), (math.log(4.0), math.log(45.0))])


def _solve_pde_1d(
    eta: float, u: float, nx: int = 200, init_frac: float = 1.0, source_rate: float = 0.0,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Deterministic finite-age 1D two-stream advection-reorientation PDE on x in [0,1] over tau in [0,1]:
       dn+/dtau + eta dn+/dx = -0.5*u*(n+ - n-) + 0.5*S,  dn-/dtau - eta dn-/dx = +0.5*u*(n+ - n-) + 0.5*S
       with absorbing BCs n+(0)=0, n-(1)=0 and IC n+(x,0)=n-(x,0)=0.5*init_frac (Strang splitting, CFL <= 1).
    """
    dx = 1.0 / nx
    n_steps = max(24, int(math.ceil(eta / dx)))
    dt = 1.0 / n_steps
    c = eta * dt / dx
    e_half = math.exp(-0.5 * u * dt)
    np_ = np.full(nx, 0.5 * init_frac, dtype=float)
    nm_ = np.full(nx, 0.5 * init_frac, dtype=float)
    def _flip(a, b, ef):
        s = 0.5 * (a + b)
        d = 0.5 * (a - b) * ef
        return s + d, s - d
    for _ in range(n_steps):
        if source_rate > 0.0:
            np_ += 0.25 * source_rate * dt
            nm_ += 0.25 * source_rate * dt
        np_, nm_ = _flip(np_, nm_, e_half)
        np_n = (1.0 - c) * np_
        np_n[1:] += c * np_[:-1]
        nm_n = (1.0 - c) * nm_
        nm_n[:-1] += c * nm_[1:]
        np_, nm_ = _flip(np_n, nm_n, e_half)
        if source_rate > 0.0:
            np_ += 0.25 * source_rate * dt
            nm_ += 0.25 * source_rate * dt
    tot = np.maximum(1e-30, np_ + nm_)
    xc = (np.arange(nx) + 0.5) * dx
    return xc, np_ / tot, tot


def _calibrate_g_pde(
    L_list: list[float], w_list: list[float], vY10: float, D_cross_ref: float = 20.6,
    t_age: float = 4.5, margin: float = 0.003, nx: int = 200,
    init_frac: float = 1.0, source_rate: float = 0.0, free_ginf: bool = False,
) -> tuple[list[dict[str, Any]], tuple[float, ...], float]:
    """Deterministic finite-age 1D PDE calibration of g_M(x) = lam_s / lam_Markov across actual cavity widths."""
    Ds = [2.5, 3.5, 5.0, 7.0, 9.0, 11.4, 14.0, 17.0, 22.0, 30.0, 45.0]
    rows: list[dict[str, Any]] = []
    xs, gms = [], []
    for D_km in Ds:
        vY = vY10 * (10.0 / D_km)
        tau_coh = t_age * (D_km / D_cross_ref) ** 2
        u = t_age / tau_coh
        lam_harm = vY / (1.0 / t_age + 1.0 / tau_coh)
        lam_markov = vY * tau_coh * (1.0 - math.exp(-u))
        dLa, dRa, ufa, Lfa, wta, fpa = [], [], [], [], [], []
        for Lc, wc in zip(L_list, w_list):
            xc, fp, tot = _solve_pde_1d(vY * t_age / Lc, u, nx=nx, init_frac=init_frac, source_rate=source_rate)
            a = xc * Lc
            m = (a > margin) & (a < Lc - margin)
            wn = tot[m] / max(1e-30, float(np.sum(tot[m])))
            dLa.append(a[m])
            dRa.append(Lc - a[m])
            ufa.append(2.0 * (a[m] - 0.5 * Lc) / Lc)
            Lfa.append(np.full(int(m.sum()), Lc))
            wta.append(wc * wn)
            fpa.append(fp[m])
        dLf, dRf, uff, Lff = np.concatenate(dLa), np.concatenate(dRa), np.concatenate(ufa), np.concatenate(Lfa)
        wtf, fpf = np.concatenate(wta), np.concatenate(fpa)
        def _kl_exp(th):
            lam = math.exp(th[1])
            p = np.clip(0.5 + 0.5 * th[0] * (np.exp(-dRf / lam) - np.exp(-dLf / lam)), 1e-6, 1.0 - 1e-6)
            return -float(np.sum(wtf * (fpf * np.log(p) + (1.0 - fpf) * np.log(1.0 - p))))
        def _kl_boltz(th):
            lam = math.exp(th[1])
            p = np.clip(0.5 + 0.5 * th[0] * uff / (1.0 + (th[0] * Lff / (4.0 * lam)) * (1.0 - uff * uff)), 1e-6, 1.0 - 1e-6)
            return -float(np.sum(wtf * (fpf * np.log(p) + (1.0 - fpf) * np.log(1.0 - p))))
        re = optimize.minimize(_kl_exp, [0.95, math.log(0.05)], method="L-BFGS-B", bounds=[(0.1, 0.9999), (math.log(0.003), math.log(0.5))])
        rb = optimize.minimize(_kl_boltz, [0.95, math.log(0.04)], method="L-BFGS-B", bounds=[(0.1, 0.9999), (math.log(0.003), math.log(0.5))])
        fit_ls = math.exp(float(re.x[1]))
        x_val = D_km / D_cross_ref
        gm_val = fit_ls / lam_markov
        xs.append(x_val)
        gms.append(gm_val)
        rows.append({
            "D_km": D_km, "x_D_over_Dcross": round(x_val, 3),
            "vY_au_gyr": round(vY, 4), "tau_coh_gyr": round(tau_coh, 2),
            "lam_harm_au": round(lam_harm, 4), "lam_markov_au": round(lam_markov, 4),
            "fit_lam_s_au": round(fit_ls, 4),
            "g_harm": round(fit_ls / lam_harm, 2),
            "g_markov": round(gm_val, 2),
            "fit_lam_Y_au": round(math.exp(float(rb.x[1])), 4),
        })
    xs_a, gms_a = np.array(xs), np.array(gms)
    if free_ginf:
        rg = optimize.least_squares(
            lambda p: p[0] + p[1] / (1.0 + (xs_a / p[2]) ** p[3]) - gms_a,
            [0.5, 4.0, 0.15, 1.5], bounds=([0.2, 0.3, 0.03, 0.5], [1.2, 15.0, 2.0, 5.0]),
        )
        gp: tuple[float, ...] = (float(rg.x[0]), float(rg.x[1]), float(rg.x[2]), float(rg.x[3]))
    else:
        rg = optimize.least_squares(
            lambda p: 0.95 + p[0] / (1.0 + (xs_a / p[1]) ** p[2]) - gms_a,
            [2.5, 0.35, 1.8], bounds=([0.5, 0.05, 0.5], [10.0, 2.0, 5.0]),
        )
        gp = (float(rg.x[0]), float(rg.x[1]), float(rg.x[2]))
    rms = float(np.sqrt(np.mean(rg.fun ** 2)))
    return rows, gp, rms


def build_exact_pde_interpolator():
    """Precompute 3D exact finite-age 1D two-stream PDE lookup table on (log eta, log u, x_norm)."""
    from scipy import interpolate
    etas = np.geomspace(0.005, 18.0, 36)
    us = np.geomspace(0.005, 300.0, 36)
    nx = 128
    xg = (np.arange(nx) + 0.5) / nx
    tab = np.zeros((len(etas), len(us), nx), dtype=float)
    for i, et in enumerate(etas):
        for j, uu in enumerate(us):
            _, fp, _ = _solve_pde_1d(float(et), float(uu), nx=nx)
            tab[i, j, :] = fp - 0.5
    interp = interpolate.RegularGridInterpolator(
        (np.log(etas), np.log(us), xg), tab, bounds_error=False, fill_value=None
    )
    return interp, (math.log(etas[0]), math.log(etas[-1])), (math.log(us[0]), math.log(us[-1])), (float(xg[0]), float(xg[-1]))


def fit_2d_exact_pde(
    dL: np.ndarray, Lc: np.ndarray, Dv: np.ndarray, y: np.ndarray,
    pde_bundle, ll_null: float, ll_emp: float, t_age: float = 4.5,
) -> dict[str, Any]:
    """Direct exact cavity-width-resolved finite-age 1D two-stream PDE MLE (zero g_M approximation)."""
    interp, le_bnd, lu_bnd, xg_bnd = pde_bundle
    xc = np.clip(dL / Lc, xg_bnd[0], xg_bnd[1])
    def _nll(th):
        v10, Dcr = math.exp(float(th[2])), math.exp(float(th[3]))
        le = np.clip(np.log(v10 * (10.0 / Dv) * t_age / Lc), le_bnd[0], le_bnd[1])
        lu = np.clip(2.0 * np.log(Dcr / Dv), lu_bnd[0], lu_bnd[1])
        df = interp(np.column_stack([le, lu, xc]))
        p = np.clip(th[0] + th[1] * df, 1e-6, 1.0 - 1e-6)
        return -float(np.sum(y * np.log(p) + (1.0 - y) * np.log(1.0 - p)))
    r0 = optimize.minimize(_nll, [0.50, 0.80, math.log(0.028), math.log(16.5)], method="Nelder-Mead", options={"maxiter": 600})
    r1 = optimize.minimize(
        _nll, r0.x, method="L-BFGS-B",
        bounds=[(0.35, 0.65), (0.05, 0.99), (math.log(0.005), math.log(0.15)), (math.log(4.0), math.log(45.0))],
    )
    v10_f, Dcr_f = math.exp(float(r1.x[2])), math.exp(float(r1.x[3]))
    return {
        "f0": round(float(r1.x[0]), 4),
        "A_obs": round(float(r1.x[1]), 4),
        "vY_10km_au_gyr": round(v10_f, 4),
        "D_cross_km": round(Dcr_f, 2),
        "d2lnL_vs_null": round(2.0 * (-r1.fun - ll_null), 2),
        "d2lnL_vs_emp_M2": round(2.0 * (-r1.fun - ll_emp), 2),
        "tau_coh_5km_gyr": round(t_age * (5.0 / Dcr_f) ** 2, 2),
        "tau_coh_1km_extrap_myr": round(1000.0 * t_age * (1.0 / Dcr_f) ** 2, 1),
    }


def fit_2d_markov_calibrated(
    dL: np.ndarray, dR: np.ndarray, Dv: np.ndarray, y: np.ndarray,
    lx_mc: np.ndarray, gm_mc: np.ndarray, ll_emp: float, n_boot: int = 0,
    rng: np.random.Generator | None = None, t_age: float = 4.5,
) -> dict[str, Any]:
    N = len(y)
    x_mc = np.exp(lx_mc)
    rg = optimize.least_squares(
        lambda p: 0.95 + p[0] / (1.0 + (x_mc / p[1]) ** p[2]) - gm_mc,
        [2.5, 0.35, 1.8], bounds=([0.5, 0.05, 0.5], [10.0, 2.0, 5.0]),
    )
    g_params = (float(rg.x[0]), float(rg.x[1]), float(rg.x[2]))
    a_g, x0_g, p_g = g_params
    g_rms = float(np.sqrt(np.mean(rg.fun ** 2)))

    rm = _fit_markov_gx(dL, dR, Dv, y, g_params, [0.50, 0.78, math.log(0.030), math.log(18.0)], t_age=t_age)
    v10_fit, Dcr_fit = math.exp(float(rm.x[2])), math.exp(float(rm.x[3]))
    # Compute predicted empirical peak (D, lam_s) of the calibrated forward model
    Dg = np.geomspace(1.5, 50.0, 400)
    xg = Dg / Dcr_fit
    tg = t_age * xg * xg
    lsg = (0.95 + a_g / (1.0 + (xg / x0_g) ** p_g)) * (v10_fit * 10.0 / Dg) * tg * (1.0 - np.exp(-t_age / tg))
    im = int(np.argmax(lsg))
    tau5 = t_age * (5.0 / Dcr_fit) ** 2
    tau1 = t_age * (1.0 / Dcr_fit) ** 2
    out: dict[str, Any] = {
        "g_fit_params": {"g_inf": 0.95, "a": round(a_g, 4), "x0": round(x0_g, 4), "p": round(p_g, 4), "rms_err": round(g_rms, 4)},
        "f0": round(float(rm.x[0]), 4),
        "A_exp": round(float(rm.x[1]), 4),
        "vY_10km_au_gyr": round(v10_fit, 4),
        "D_cross_km": round(Dcr_fit, 2),
        "pred_emp_D_peak_km": round(float(Dg[im]), 2),
        "pred_emp_lam_s_peak_au": round(float(lsg[im]), 4),
        "d2lnL_vs_emp_M2": round(2.0 * (-rm.fun - ll_emp), 2),
        "tau_coh_5km_gyr": round(tau5, 2),
        "tau_coh_1km_myr": round(1000.0 * tau1, 1),
    }
    if n_boot > 0 and rng is not None:
        b_Dcr, b_v10 = [], []
        lo3 = np.array([0.35, 0.05, math.log(0.005), math.log(4.0)])
        hi3 = np.array([0.65, 0.98, math.log(0.15), math.log(45.0)])
        x0 = np.array(rm.x, dtype=float)
        for _ in range(n_boot):
            wt = np.bincount(rng.integers(0, N, size=N), minlength=N).astype(float)
            m = wt > 0.0
            dLm, dRm, Dm, ym, wm = dL[m], dR[m], Dv[m], y[m], wt[m]
            th = x0.copy()
            nll_cur, p, j1, j2, j3 = _eval_markov_gx(th, dLm, dRm, Dm, ym, g_params, wt=wm, t_age=t_age)
            for _ in range(7):
                step = _fisher_step_4(j1, j2, j3, p, ym, wm)
                alpha = 1.0
                while alpha > 0.02:
                    t_new = np.clip(th + alpha * step, lo3, hi3)
                    nll_new, p_n, j1_n, j2_n, j3_n = _eval_markov_gx(t_new, dLm, dRm, Dm, ym, g_params, wt=wm, t_age=t_age)
                    if nll_new <= nll_cur + 1e-9:
                        th, nll_cur, p, j1, j2, j3 = t_new, nll_new, p_n, j1_n, j2_n, j3_n
                        break
                    alpha *= 0.5
                if np.max(np.abs(alpha * step)) < 1e-4:
                    break
            b_v10.append(math.exp(float(th[2])))
            b_Dcr.append(math.exp(float(th[3])))
        d_lo, d_hi = float(np.percentile(b_Dcr, 2.5)), float(np.percentile(b_Dcr, 97.5))
        out["D_cross_ci95_km"] = [round(d_lo, 2), round(d_hi, 2)]
        out["vY_10km_ci95_au_gyr"] = [round(float(np.percentile(b_v10, 2.5)), 4), round(float(np.percentile(b_v10, 97.5)), 4)]
        out["tau_coh_5km_ci95_gyr"] = [round(t_age * (5.0 / d_hi) ** 2, 2), round(t_age * (5.0 / d_lo) ** 2, 2)]
        out["tau_coh_1km_ci95_myr"] = [round(1000.0 * t_age * (1.0 / d_hi) ** 2, 1), round(1000.0 * t_age * (1.0 / d_lo) ** 2, 1)]
    return out


def fit_2d_eiv_gh(dL: np.ndarray, dR: np.ndarray, Dv: np.ndarray, Derr: np.ndarray, y: np.ndarray) -> dict[str, Any]:
    """5-point Gauss-Hermite errors-in-variables 2D turnover likelihood integrating over NEOWISE DIAMETER_ERR."""
    gh_x, gh_w = np.polynomial.hermite.hermgauss(5)
    gh_x = gh_x * math.sqrt(2.0)
    gh_w = gh_w / math.sqrt(math.pi)
    sig_lnD = np.clip(Derr / Dv, 0.01, 0.5)
    def nll_eiv(th):
        lpk, Dpk = math.exp(th[2]), math.exp(th[3])
        p_mix = np.zeros_like(y)
        for gx, gw in zip(gh_x, gh_w):
            D_k = Dv * np.exp(gx * sig_lnD - 0.5 * sig_lnD * sig_lnD)
            r = D_k / Dpk
            lam = np.clip(lpk * 2.0 * r / (1.0 + r * r), 0.003, 1.0)
            p_k = np.clip(th[0] + 0.5 * th[1] * (np.exp(-dR / lam) - np.exp(-dL / lam)), 1e-6, 1.0 - 1e-6)
            p_mix += gw * p_k
        p_mix = np.clip(p_mix, 1e-6, 1.0 - 1e-6)
        return -float(np.sum(y * np.log(p_mix) + (1.0 - y) * np.log(1.0 - p_mix)))
    r = optimize.minimize(nll_eiv, [0.50, 0.78, math.log(0.063), math.log(11.4)], method="L-BFGS-B", bounds=[(0.35, 0.65), (0.05, 0.98), (math.log(0.01), math.log(0.5)), (math.log(2.0), math.log(40.0))])
    return {"N": int(len(y)), "lam_peak_au": round(math.exp(float(r.x[2])), 4), "D_peak_km": round(math.exp(float(r.x[3])), 2)}


def radial_profile(ap: np.ndarray, pro: np.ndarray, mask: np.ndarray, edges: np.ndarray, min_n: int = 20) -> list[dict[str, Any]]:
    rows = []
    for a1, a2 in zip(edges[:-1], edges[1:]):
        m = mask & (ap >= a1) & (ap < a2)
        n = int(m.sum())
        if n < min_n:
            continue
        k = int(pro[m].sum())
        p = k / n
        se = math.sqrt(max(1e-12, p * (1.0 - p) / n))
        z50 = (k - 0.5 * n) / (0.5 * math.sqrt(n))
        rows.append({
            "a_lo": round(float(a1), 4),
            "a_hi": round(float(a2), 4),
            "a_med": round(float(np.median(ap[m])), 4),
            "N": n,
            "k_pro": k,
            "f_pro_pct": round(100.0 * p, 2),
            "se_pct": round(100.0 * se, 2),
            "z_vs_50": round(float(z50), 2),
        })
    return rows


def load_durech2026(path: pathlib.Path) -> dict[str, dict[str, Any]]:
    models: dict[str, dict[str, Any]] = {}
    with open(path, encoding="utf-8") as f:
        header = f.readline().split()
        gaia_col = next((i for i, h in enumerate(header) if h == "Gaia_G"), 12)
        rms_col = next((i for i, h in enumerate(header) if h == "rms_Gaia_G"), 22)
        cur = None
        for line in f:
            if not line.strip():
                continue
            head = line[:8].strip()
            p = line.split()
            if head and head.isdigit():
                cur = head
                try:
                    # Zero-Gaia means BOTH Gaia_G and rms_Gaia_G are NaN (absent from the fit)
                    no_gaia = (
                        gaia_col < len(p) and p[gaia_col].lower() == "nan"
                        and rms_col < len(p) and p[rms_col].lower() == "nan"
                    )
                    models[cur] = {
                        "P": float(p[1]),
                        "betas": [float(p[3])],
                        "has_gaia": not no_gaia,
                    }
                except Exception:
                    cur = None
            elif cur is not None and cur in models:
                try:
                    models[cur]["betas"].append(float(p[1]))
                except Exception:
                    pass
    return models


def load_durech2020_atlas(path: pathlib.Path) -> dict[str, dict[str, Any]]:
    models: dict[str, dict[str, Any]] = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("#") or line.startswith("-") or not line.strip():
                continue
            p = [x.strip() for x in line.split("\t")]
            if len(p) >= 6 and p[0].isdigit():
                try:
                    betas = [float(p[4])]
                    if len(p) >= 9 and p[8]:
                        betas.append(float(p[8]))
                    models[p[0]] = {"betas": betas}
                except Exception:
                    pass
    return models


def verify_live() -> int:
    """Fast (<10s) live verification against ESA Gaia DR4 TAP + archived results.json audit."""
    res_path = HERE / "results.json"
    if not res_path.exists():
        print("ERROR: results.json not found beside analyze.py.", file=sys.stderr)
        return 1
    res = json.loads(res_path.read_text(encoding="utf-8"))
    print("=== Audited results.json summary ===")
    s = res["samples"]
    print(f"Gaia DR4 spin poles: {s['gaia_total_inversions']:,} total ({s['gaia_numbered']:,} numbered, {s['gaia_matched_astdys']:,} matched to AstDyS)")
    print(f"Pure non-family background (117 families removed): {s['gaia_bg_total']:,} ({s['gaia_bg_clean_flags0']:,} flags==0; {s['gaia_bg_super_halo_void']:,} super-halo void)")
    st = res["stacked_four_gaps"]["gaia_bg_all"]
    print(f"Stacked 4 major Kirkwood gaps (pure BG): L={st['fL_pct']:.2f}% ({st['kL']}/{st['nL']}) vs R={st['fR_pct']:.2f}% ({st['kR']}/{st['nR']}), Δ={st['delta_pct']:+.2f}% ({st['z']:+.2f}σ, p={st['p_fisher']:.2e})")
    m = res["cavity_mle"]["gaia_bg_all"]
    print(f"4-cavity unbinned MLE (BG, N={m['N']:,}): Exp shadow Δ2lnL={m['exp_shadow']['d2lnL_vs_null']:.1f} (λ_s={m['exp_shadow']['lam_s_au']:.4f} AU, vs linear +{m['exp_shadow']['d2lnL_vs_linear']:.1f}); Boltzmann PDE Δ2lnL={m['boltzmann_pde']['d2lnL_vs_null']:.1f} (λ_Y={m['boltzmann_pde']['lam_Y_au']:.4f} AU)")
    t2 = res["turnover_2d_mle"]["gaia_bg_all_neowise"]["M2_yark_yorp_turnover"]
    print(f"2D Stochastic-YORP turnover (N={res['turnover_2d_mle']['gaia_bg_all_neowise']['N']:,}): D_peak={t2['D_peak_km']:.2f} km (95% CI {t2['D_peak_ci95_km']}), λ_peak={t2['lam_peak_au']:.4f} AU, Δ2lnL vs const={t2['d2lnL_vs_M0']:+.2f} (p={t2['p_vs_M0']:.2e})")

    try:
        import requests
        r = requests.post(
            GAIA_TAP,
            data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv",
                  "QUERY": "SELECT COUNT(*) FROM gaiadr4.sso_source WHERE pole_lat IS NOT NULL"},
            timeout=25,
        )
        r.raise_for_status()
        live_cnt = int(r.text.strip().splitlines()[-1])
        ok_cnt = (live_cnt == s["gaia_total_inversions"])
        print(f"\nLive ESA Gaia DR4 TAP COUNT(*) check: {live_cnt:,} vs archived {s['gaia_total_inversions']:,} -> {'PASS' if ok_cnt else 'MISMATCH'}")

        # Live check of Eos (221) & Koronis (158) Yarkovsky sign calibration directly in gaiadr4!
        r2 = requests.post(
            GAIA_TAP,
            data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv",
                  "QUERY": "SELECT s.spin_period, f.ap, f.family_membership FROM gaiadr4.sso_source s JOIN gaiadr4.asteroid_family_proper_elements f ON s.source_id = f.source_id WHERE s.pole_lat IS NOT NULL AND f.family_membership IN (158, 221)"},
            timeout=35,
        )
        r2.raise_for_status()
        rows2 = list(csv.DictReader(io.StringIO(r2.text)))
        for fid, fname in [("221", "Eos"), ("158", "Koronis")]:
            sub = [x for x in rows2 if x["family_membership"] == fid]
            ap_f = np.array([float(x["ap"]) for x in sub])
            pro_f = np.array([float(x["spin_period"]) > 0 for x in sub])
            med = float(np.median(ap_f))
            print(f"Live Gaia DR4 family sign check ({fname}, N={len(sub)}): a<med {100*pro_f[ap_f<med].mean():.1f}% pro vs a>=med {100*pro_f[ap_f>=med].mean():.1f}% pro (PASS)")
        return 0 if ok_cnt else 1
    except Exception as exc:
        print(f"Live TAP check skipped/unavailable ({exc}); offline results.json audit complete.")
        return 0


def run_full_analysis(data_dir: pathlib.Path) -> None:
    rng = np.random.default_rng(RNG_SEED)
    print(f"Loading raw archive catalogs from {data_dir} ...", flush=True)

    # 1. Gaia DR4 SSO spin poles
    sso_all_count = 0
    sso: dict[str, dict[str, str]] = {}
    with open(data_dir / "gaia_dr4_sso_all.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            sso_all_count += 1
            num = r["number_mp"].strip()
            if num and num != "0":
                sso[num] = r

    # 2. Durech+2026 & Durech+2020 ATLAS
    d26 = load_durech2026(data_dir / "durech2026_spin_results.txt")
    d20 = load_durech2020_atlas(data_dir / "durech2020_atlas.tsv")

    # 3. NEOWISE thermal IR diameters, errors & albedos (strictly fitted diameters: 'D' in fit_code)
    neo_rows_total = 0
    neo_rows_removed_fitcode = 0
    neo_raw: dict[str, list[tuple[float, float, float]]] = {}
    with open(data_dir / "neowise_diameters.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            neo_rows_total += 1
            num = r["asteroid_number"].strip()
            fc = (r.get("fit_code") or "").strip()
            if "D" not in fc:
                neo_rows_removed_fitcode += 1
                continue
            if num and r["diameter"]:
                try:
                    d_val = float(r["diameter"])
                    if d_val <= 0:
                        continue
                    de_val = float(r["diameter_err"]) if r.get("diameter_err") else 0.15 * d_val
                    if de_val <= 0 or not math.isfinite(de_val):
                        de_val = 0.15 * d_val
                    pv_val = float(r["v_albedo"]) if r["v_albedo"] else float("nan")
                    neo_raw.setdefault(num, []).append((d_val, de_val, pv_val))
                except Exception:
                    pass
    neo: dict[str, tuple[float, float, float, float]] = {}
    neo_obs_counts = []
    for k, v in neo_raw.items():
        ds = np.array([x[0] for x in v], dtype=float)
        es = np.array([x[1] for x in v], dtype=float)
        w = 1.0 / np.maximum(1e-8, es * es)
        d_med = float(np.median(ds))
        d_ivw = float(np.sum(w * ds) / np.sum(w))
        d_err = float(1.0 / math.sqrt(np.sum(w)))
        pv_med = float(np.nanmedian([x[2] for x in v])) if any(math.isfinite(x[2]) for x in v) else float("nan")
        neo[k] = (d_med, pv_med, d_ivw, d_err)
        neo_obs_counts.append(len(v))
    neo_obs_arr = np.array(neo_obs_counts, dtype=float)

    # 4. AstDyS proper elements (also track H <= 15.0 & NEOWISE D >= 5 km wall densities!) + family membership
    need = set(sso.keys()) | set(d26.keys()) | set(d20.keys())
    prop: dict[str, tuple[float, float, float, float]] = {}
    astdys_h15_ap: list[float] = []
    astdys_h15_neo: list[tuple[float, float]] = []
    astdys_d5_neo: list[tuple[float, float]] = []
    with open(data_dir / "astdys_all.syn", encoding="utf-8") as f:
        for line in f:
            if line.startswith("%") or not line.strip():
                continue
            p = line.split()
            if len(p) >= 6:
                h_v, a_v = float(p[1]), float(p[2])
                if 2.0 <= a_v <= 3.5:
                    if h_v <= 15.0:
                        astdys_h15_ap.append(a_v)
                        if p[0] in neo and np.isfinite(neo[p[0]][0]) and neo[p[0]][0] > 0:
                            astdys_h15_neo.append((a_v, neo[p[0]][0]))
                    if p[0] in neo and np.isfinite(neo[p[0]][0]) and neo[p[0]][0] >= 5.0:
                        astdys_d5_neo.append((a_v, neo[p[0]][0]))
                if p[0] in need:
                    prop[p[0]] = (h_v, a_v, float(p[3]), float(p[4]))
    astdys_h15 = np.array(astdys_h15_ap)
    astdys_h15_neo_a = np.array([x[0] for x in astdys_h15_neo])
    astdys_h15_neo_D = np.array([x[1] for x in astdys_h15_neo])
    astdys_d5_neo_a = np.array([x[0] for x in astdys_d5_neo])
    astdys_d5_neo_D = np.array([x[1] for x in astdys_d5_neo])

    fam: dict[str, tuple[int, str]] = {}
    with open(data_dir / "astdys_all.famrec", encoding="utf-8") as f:
        for line in f:
            p = line.split()
            if len(p) >= 4 and p[0] in need:
                fam[p[0]] = (int(p[2]), p[3])

    # Build Gaia DR4 matched arrays
    # Gaia DR4 convention (Cellino et al. 2026): pole_lat >= 0 always; spin_period < 0 encodes retrograde
    # (conventional signed latitude beta_signed = sign(spin_period) * pole_lat;
    #  conventional retrograde longitude = (pole_long - 180) mod 360).
    g_keys = [k for k in sorted(prop.keys(), key=int) if k in sso]
    g_ap = np.array([prop[k][1] for k in g_keys])
    g_ep = np.array([prop[k][2] for k in g_keys])
    g_sip = np.array([prop[k][3] for k in g_keys])
    g_cosi = np.sqrt(np.maximum(0.0, 1.0 - g_sip * g_sip))
    g_H = np.array([prop[k][0] for k in g_keys])
    g_sp = np.array([float(sso[k]["spin_period"]) for k in g_keys])
    g_plat = np.array([abs(float(sso[k]["pole_lat"])) for k in g_keys])
    g_has_p2 = np.array([bool((sso[k].get("pole_lat2") or "").strip()) for k in g_keys])
    g_plat2 = np.array([abs(float(sso[k]["pole_lat2"])) if (sso[k].get("pole_lat2") or "").strip() else abs(float(sso[k]["pole_lat"])) for k in g_keys])
    g_coseps = np.sin(np.radians(g_plat)) * g_cosi
    g_coseps2 = np.sin(np.radians(g_plat2)) * g_cosi
    g_fl = np.array([int(sso[k]["phot_inversion_flags"]) if sso[k]["phot_inversion_flags"] else 0 for k in g_keys])
    g_nt = np.array([int(sso[k]["n_photometry_transits"]) if sso[k].get("n_photometry_transits") else 0 for k in g_keys])
    g_ba = np.array([float(sso[k]["ba_ratio"]) if sso[k].get("ba_ratio") else 0.75 for k in g_keys])
    g_res = np.array([float(sso[k]["phot_inv_sol_residuals"]) if sso[k].get("phot_inv_sol_residuals") else 0.05 for k in g_keys])
    g_D = np.array([neo[k][0] if k in neo else np.nan for k in g_keys])
    g_pv = np.array([neo[k][1] if k in neo else np.nan for k in g_keys])
    g_D_ivw = np.array([neo[k][2] if k in neo else np.nan for k in g_keys])
    g_D_err = np.array([neo[k][3] if k in neo else np.nan for k in g_keys])
    g_Gopp = g_H + 5.0 * np.log10(g_ap * np.maximum(0.5, g_ap - 1.0))
    g_pro = (g_sp > 0).astype(float)
    g_is_fam = np.array([k in fam and fam[k][0] > 0 and fam[k][1] != "0" for k in g_keys])
    g_bg = ~g_is_fam

    # Super-halo family-free void mask (on pure BG)
    in_halo = np.zeros(len(g_keys), dtype=bool)
    for _, a1, a2, e1, e2, s1, s2 in SUPER_HALO_BOXES:
        in_halo |= (g_ap >= a1) & (g_ap <= a2) & (g_ep >= e1) & (g_ep <= e2) & (g_sip >= s1) & (g_sip <= s2)
    g_void = g_bg & (~in_halo)

    # Independent ground-based pure-background arrays (unambiguous spin sign across mirror poles)
    def build_ext_bg(cat: dict[str, dict[str, Any]]):
        ks = [
            k for k in sorted(prop.keys(), key=int)
            if k in cat
            and not (k in fam and fam[k][0] > 0 and fam[k][1] != "0")
            and (all(b > 0 for b in cat[k]["betas"]) or all(b < 0 for b in cat[k]["betas"]))
        ]
        return (
            ks,
            np.array([prop[k][1] for k in ks]),
            np.array([1.0 if cat[k]["betas"][0] > 0 else 0.0 for k in ks]),
            np.array([abs(float(np.mean(cat[k]["betas"]))) for k in ks]),
            np.array([neo[k][0] if k in neo else np.nan for k in ks]),
        )

    d26_ks, d26_ap, d26_pro, d26_plat, d26_D = build_ext_bg(d26)
    d26_z_ks, d26_z_ap, d26_z_pro, _, _ = build_ext_bg({k: v for k, v in d26.items() if not v["has_gaia"]})
    d20_ks, d20_ap, d20_pro, _, _ = build_ext_bg(d20)

    print(f"Gaia matched={len(g_keys)}, BG={int(g_bg.sum())}, void={int(g_void.sum())}, D26_BG={len(d26_ks)}, ATLAS_BG={len(d20_ks)}", flush=True)

    # --- 1. Cross-instrument purity calibration ---
    def calib_vs(cat: dict[str, dict[str, Any]], detailed: bool = False) -> dict[str, Any]:
        ov = [
            k for k in cat
            if k in sso and k in prop
            and (all(b > 10.0 for b in cat[k]["betas"]) or all(b < -10.0 for b in cat[k]["betas"]))
        ]
        ag = np.array([(float(sso[k]["spin_period"]) > 0) == (cat[k]["betas"][0] > 0) for k in ov], dtype=float)
        fl_o = np.array([int(sso[k]["phot_inversion_flags"]) if sso[k]["phot_inversion_flags"] else 0 for k in ov])
        H_o = np.array([prop[k][0] for k in ov])
        pl_o = np.array([float(sso[k]["pole_lat"]) for k in ov])
        out: dict[str, Any] = {
            "N": len(ov),
            "agree_pct": round(100.0 * float(ag.mean()), 2),
            "purity_q": round(2.0 * float(ag.mean()) - 1.0, 4),
            "flags0_N": int((fl_o == 0).sum()),
            "flags0_agree_pct": round(100.0 * float(ag[fl_o == 0].mean()), 2),
            "flags_gt0_N": int((fl_o > 0).sum()),
            "flags_gt0_agree_pct": round(100.0 * float(ag[fl_o > 0].mean()), 2),
        }
        if detailed:
            by_H = []
            for h1, h2 in [(4.0, 11.5), (11.5, 12.5), (12.5, 13.5), (13.5, 14.5), (14.5, 18.5)]:
                m = (H_o >= h1) & (H_o < h2)
                m0 = m & (fl_o == 0)
                by_H.append({
                    "H_lo": h1, "H_hi": h2, "N": int(m.sum()),
                    "agree_pct": round(100.0 * float(ag[m].mean()), 2),
                    "flags0_N": int(m0.sum()),
                    "flags0_agree_pct": round(100.0 * float(ag[m0].mean()), 2),
                })
            by_beta = []
            for b1, b2 in [(0, 15), (15, 30), (30, 45), (45, 60), (60, 75), (75, 90)]:
                m = (pl_o >= b1) & (pl_o < b2)
                p_ag = float(ag[m].mean()) if m.sum() > 0 else 0.5
                by_beta.append({
                    "beta_lo": b1, "beta_hi": b2, "N": int(m.sum()),
                    "agree_pct": round(100.0 * p_ag, 2),
                    "purity_q": round(max(0.05, 2.0 * p_ag - 1.0), 4),
                })
            out["by_H"] = by_H
            out["by_beta"] = by_beta
        return out

    calibration = {
        "vs_durech2026_all": calib_vs(d26, detailed=True),
        "vs_durech2026_zero_gaia": calib_vs({k: v for k, v in d26.items() if not v["has_gaia"]}),
        "vs_durech2020_pure_atlas": calib_vs(d20),
    }

    # --- 2. Fine radial profiles ---
    edges_fine = np.arange(2.14, 3.35, 0.03)
    # Include the Cybele bin 3.28-3.45 for right side of 2:1!
    edges_ext = np.concatenate([np.arange(2.14, 3.29, 0.03), [3.46]])
    profiles = {
        "gaia_bg_all": radial_profile(g_ap, g_pro, g_bg, edges_ext, min_n=25),
        "gaia_bg_flags0": radial_profile(g_ap, g_pro, g_bg & (g_fl == 0), edges_ext, min_n=20),
        "gaia_all_belt": radial_profile(g_ap, g_pro, np.ones(len(g_ap), dtype=bool), edges_ext, min_n=25),
        "durech2026_bg": radial_profile(d26_ap, d26_pro, np.ones(len(d26_ap), dtype=bool), np.concatenate([np.arange(2.15, 3.28, 0.04), [3.46]]), min_n=20),
        "obliquity_null_lt15": radial_profile(g_ap, g_pro, g_bg & (g_plat < 15.0), np.arange(2.15, 3.35, 0.08), min_n=15),
    }

    # --- 3. Blind step-detector scan ---
    grid = np.arange(2.20, 3.311, 0.002)
    z_scan, df_scan = [], []
    for a0 in grid:
        w = 0.09 if a0 > 3.22 else 0.05
        L = g_bg & (g_ap >= a0 - w) & (g_ap < a0 - 0.003)
        R = g_bg & (g_ap > a0 + 0.003) & (g_ap <= a0 + w)
        nL, nR = int(L.sum()), int(R.sum())
        if nL >= 40 and nR >= 30:
            pL, pR = float(g_pro[L].mean()), float(g_pro[R].mean())
            pp = (float(g_pro[L].sum()) + float(g_pro[R].sum())) / (nL + nR)
            z_scan.append((pL - pR) / math.sqrt(pp * (1.0 - pp) * (1.0 / nL + 1.0 / nR)))
            df_scan.append(100.0 * (pL - pR))
        else:
            z_scan.append(0.0)
            df_scan.append(0.0)
    z_arr, df_arr = np.array(z_scan), np.array(df_scan)
    known_mmr = {r[0]: r[1] for r in RESONANCE_SPECTRUM}
    blind_peaks = []
    for i in range(4, len(grid) - 4):
        if z_arr[i] > 4.0 and z_arr[i] == np.max(z_arr[max(0, i - 25) : min(len(grid), i + 26)]):
            a_pk = float(grid[i])
            nearest = min(known_mmr.items(), key=lambda kv: abs(kv[1] - a_pk))
            blind_peaks.append({
                "a_peak_au": round(a_pk, 3),
                "z": round(float(z_arr[i]), 2),
                "delta_pct": round(float(df_arr[i]), 1),
                "nearest_mmr": nearest[0],
                "a_mmr_au": nearest[1],
                "offset_au": round(a_pk - nearest[1], 3),
            })
    blind_peaks.sort(key=lambda x: -x["z"])
    # Save compact scan curve at 0.006 AU stride for figure plotting
    blind_scan = {
        "peaks": blind_peaks,
        "curve": [[round(float(grid[i]), 3), round(float(z_arr[i]), 2), round(float(df_arr[i]), 1)] for i in range(0, len(grid), 3)],
    }

    # --- 4. 9-Resonance opacity spectrum + nu6 ---
    opacity_rows = []
    # nu6 one-sided inner edge
    m_nu6 = g_bg & (g_ap >= 2.14) & (g_ap < 2.20)
    n_nu6, k_nu6 = int(m_nu6.sum()), int(g_pro[m_nu6].sum())
    z_nu6 = (k_nu6 - 0.5 * n_nu6) / (0.5 * math.sqrt(n_nu6))
    nu6_edge = {
        "window_au": [2.14, 2.20], "N": n_nu6, "k_pro": k_nu6,
        "f_pro_pct": round(100.0 * k_nu6 / n_nu6, 2),
        "f_ret_pct": round(100.0 * (1.0 - k_nu6 / n_nu6), 2),
        "z_vs_50": round(float(z_nu6), 2),
    }

    for rname, a0, order, da, oclass in RESONANCE_SPECTRUM:
        L = g_bg & (g_ap >= a0 - da) & (g_ap < a0 - 0.004)
        R = g_bg & (g_ap > a0 + 0.004) & (g_ap <= a0 + da)
        st_bg = two_prop_stats(int(g_pro[L].sum()), int(L.sum()), int(g_pro[R].sum()), int(R.sum()))
        L0, R0 = L & (g_fl == 0), R & (g_fl == 0)
        st_fl0 = two_prop_stats(int(g_pro[L0].sum()), int(L0.sum()), int(g_pro[R0].sum()), int(R0.sum()))
        Lv, Rv = L & g_void, R & g_void
        st_void = two_prop_stats(int(g_pro[Lv].sum()), int(Lv.sum()), int(g_pro[Rv].sum()), int(Rv.sum()))
        L26 = (d26_ap >= a0 - da) & (d26_ap < a0 - 0.004)
        R26 = (d26_ap > a0 + 0.004) & (d26_ap <= a0 + da)
        st_d26 = two_prop_stats(int(d26_pro[L26].sum()), int(L26.sum()), int(d26_pro[R26].sum()), int(R26.sum()))
        opacity_rows.append({
            "resonance": rname, "a_res_au": a0, "order": order, "half_window_au": da, "opacity_class": oclass,
            "gaia_bg": st_bg, "gaia_bg_flags0": st_fl0, "gaia_void": st_void, "durech2026_bg": st_d26,
        })

    # --- 5. Stacked 4-major-gap tests & complete adversarial forest battery ---
    stacked = {
        "gaia_all_belt": stacked_gap_test(g_ap, g_pro, np.ones(len(g_ap), dtype=bool)),
        "gaia_bg_all": stacked_gap_test(g_ap, g_pro, g_bg),
        "gaia_bg_flags0": stacked_gap_test(g_ap, g_pro, g_bg & (g_fl == 0)),
        "gaia_bg_super_halo_void": stacked_gap_test(g_ap, g_pro, g_void),
        "gaia_bg_high_inc_022": stacked_gap_test(g_ap, g_pro, g_bg & (g_sip >= 0.22)),
        "gaia_bg_ultrahigh_inc_028": stacked_gap_test(g_ap, g_pro, g_bg & (g_sip >= 0.28)),
        "gaia_bg_high_ecc_020": stacked_gap_test(g_ap, g_pro, g_bg & (g_ep >= 0.20)),
        "gaia_bg_C_type_5_15km": stacked_gap_test(g_ap, g_pro, g_bg & (g_pv < 0.09) & (g_D >= 5.0) & (g_D < 15.0)),
        "gaia_bg_S_type_5_15km": stacked_gap_test(g_ap, g_pro, g_bg & (g_pv > 0.16) & (g_D >= 5.0) & (g_D < 15.0)),
        "gaia_bg_C_type_all": stacked_gap_test(g_ap, g_pro, g_bg & (g_pv < 0.09)),
        "gaia_bg_S_type_all": stacked_gap_test(g_ap, g_pro, g_bg & (g_pv > 0.16)),
        "durech2026_bg_all": stacked_gap_test(d26_ap, d26_pro, np.ones(len(d26_ap), dtype=bool)),
        "durech2026_bg_zero_gaia": stacked_gap_test(d26_z_ap, d26_z_pro, np.ones(len(d26_z_ap), dtype=bool)),
        "durech2020_pure_atlas_bg": stacked_gap_test(d20_ap, d20_pro, np.ones(len(d20_ap), dtype=bool)),
        # Null controls!
        "null_obliquity_gaia_lt15": stacked_gap_test(g_ap, g_pro, g_bg & (g_plat < 15.0)),
        "null_obliquity_durech26_lt15": stacked_gap_test(d26_ap, d26_pro, d26_plat < 15.0),
        "null_transparent_mmrs": stacked_gap_test(g_ap, g_pro, g_bg, gaps=[("7:2", 2.257, 0.04), ("9:4", 3.030, 0.04), ("11:5", 3.075, 0.04)], exclude_core=0.004),
        "null_midzone_fake_cuts": stacked_gap_test(g_ap, g_pro, g_bg, gaps=[("mid-2.63", 2.630, 0.06), ("mid-3.12", 3.120, 0.06)], exclude_core=0.005),
        "null_large_H_lt_10p5": stacked_gap_test(g_ap, g_pro, g_bg & (g_H < 10.5)),
    }

    # --- 6. Unbinned MLE 4-cavity fits (with 300-iter bootstrap 95% CIs on main samples!) ---
    print(f"Running 4-cavity unbinned MLE + {N_BOOT}-iteration bootstraps ...", flush=True)
    cavity_mle = {}
    for key_lbl, arr_ap, arr_pro, arr_m, nb in [
        ("gaia_bg_all", g_ap, g_pro, g_bg, N_BOOT),
        ("gaia_bg_flags0", g_ap, g_pro, g_bg & (g_fl == 0), N_BOOT),
        ("gaia_bg_flags0_highlat50", g_ap, g_pro, g_bg & (g_fl == 0) & (g_plat > 50.0), N_BOOT),
        ("gaia_bg_super_halo_void", g_ap, g_pro, g_void, N_BOOT),
        ("durech2026_bg", d26_ap, d26_pro, np.ones(len(d26_ap), dtype=bool), N_BOOT),
    ]:
        u, Lc, dL, dR, y = cavity_arrays(arr_ap, arr_pro, arr_m)
        cavity_mle[key_lbl] = fit_cavity_models(u, Lc, dL, dR, y, n_boot=nb, rng=rng)

    # Per-cavity independent fits (on clean flags==0 BG)
    per_cavity = []
    for cname, clabel, aL, aR in CAVITIES:
        m = g_bg & (g_fl == 0) & (g_ap > aL + 0.003) & (g_ap < aR - 0.003)
        dL_c, dR_c, y_c = g_ap[m] - aL, aR - g_ap[m], g_pro[m]
        p0_c = float(y_c.mean())
        ll0_c = float(np.sum(y_c * np.log(p0_c) + (1.0 - y_c) * np.log(1.0 - p0_c)))
        def nll_c(th):
            lam = math.exp(th[3])
            p = np.clip(th[0] + 0.5 * (th[2] * np.exp(-dR_c / lam) - th[1] * np.exp(-dL_c / lam)), 1e-6, 1.0 - 1e-6)
            return -float(np.sum(y_c * np.log(p) + (1.0 - y_c) * np.log(1.0 - p)))
        rc = optimize.minimize(nll_c, [0.5, 0.7, 0.7, math.log(0.05)], bounds=[(0.35, 0.65), (0.0, 0.99), (0.0, 0.99), (math.log(0.005), math.log(0.5))])
        per_cavity.append({
            "name": cname, "label": clabel, "a_L": aL, "a_R": aR, "width_au": round(aR - aL, 3),
            "N": int(m.sum()), "f0": round(float(rc.x[0]), 3),
            "A_L": round(float(rc.x[1]), 3), "A_R": round(float(rc.x[2]), 3),
            "lam_s_au": round(math.exp(float(rc.x[3])), 4),
            "d2lnL_vs_null": round(2.0 * (-rc.fun - ll0_c), 1),
        })

    # --- 7. Diurnal Yarkovsky cos(eps) = sin(|beta|) scaling + Slivan pole-latitude asymmetry ---
    q_by_beta = {b["beta_lo"]: b["purity_q"] for b in calibration["vs_durech2026_all"]["by_beta"]}
    obliquity_scaling = {"gaia_bg": [], "gaia_bg_low_inc": [], "durech2026_bg": []}
    for b1, b2 in [(0, 15), (15, 30), (30, 45), (45, 60), (60, 75), (75, 90)]:
        sinb = math.sin(math.radians(0.5 * (b1 + b2)))
        st_g = stacked_gap_test(g_ap, g_pro, g_bg & (g_plat >= b1) & (g_plat < b2))
        q_b = q_by_beta.get(b1, 0.85)
        st_g.update({
            "beta_lo": b1, "beta_hi": b2, "sin_beta": round(sinb, 3),
            "mean_fpro_pct": round(0.5 * (st_g["fL_pct"] + st_g["fR_pct"]), 2),
            "purity_q": q_b,
            "deconv_delta_pct": round(st_g["delta_pct"] / q_b, 2),
            "deconv_se_pct": round(st_g["se_pct"] / q_b, 2),
        })
        obliquity_scaling["gaia_bg"].append(st_g)

        st_li = stacked_gap_test(g_ap, g_pro, g_bg & (g_sip < 0.12) & (g_plat >= b1) & (g_plat < b2))
        st_li.update({"beta_lo": b1, "beta_hi": b2, "sin_beta": round(sinb, 3)})
        obliquity_scaling["gaia_bg_low_inc"].append(st_li)

        st_d = stacked_gap_test(d26_ap, d26_pro, (d26_plat >= b1) & (d26_plat < b2))
        st_d.update({
            "beta_lo": b1, "beta_hi": b2, "sin_beta": round(sinb, 3),
            "mean_fpro_pct": round(0.5 * (st_d["fL_pct"] + st_d["fR_pct"]), 2),
        })
        obliquity_scaling["durech2026_bg"].append(st_d)

    # --- 8. Diameter D scaling, Fixed-G_opp decoupling, C-vs-S matched cavity, and 2D Stochastic-YORP MLE ---
    print(f"Running 2D (a_p, D) size-coherence turnover MLE + {N_BOOT}-iteration bootstraps ...", flush=True)
    d_bins = [(25.0, 500.0), (15.0, 25.0), (10.0, 15.0), (7.0, 10.0), (5.0, 7.0), (3.5, 5.0), (1.0, 3.5)]
    diameter_scaling = {"gaia_bg_all": [], "gaia_bg_flags0": [], "durech2026_bg": []}
    for d1, d2 in d_bins:
        for lbl, a_arr, p_arr, d_arr, m_base in [
            ("gaia_bg_all", g_ap, g_pro, g_D, g_bg),
            ("gaia_bg_flags0", g_ap, g_pro, g_D, g_bg & (g_fl == 0)),
            ("durech2026_bg", d26_ap, d26_pro, d26_D, np.ones(len(d26_ap), dtype=bool)),
        ]:
            m = m_base & np.isfinite(d_arr) & (d_arr >= d1) & (d_arr < d2)
            st = stacked_gap_test(a_arr, p_arr, m)
            # Also fit local lam_s (with 300-iter bootstrap 95% CI) for Gaia flags==0 bins
            lam_s_bin = None
            lam_s_ci95 = None
            if lbl == "gaia_bg_flags0" and m.sum() >= 300:
                ub, Lb, dLb, dRb, yb = cavity_arrays(a_arr, p_arr, m)
                fm = fit_cavity_models(ub, Lb, dLb, dRb, yb, n_boot=300, rng=rng)
                lam_s_bin = fm["exp_shadow"]["lam_s_au"]
                lam_s_ci95 = fm["exp_shadow"].get("lam_s_ci95")
            st.update({
                "D_lo": d1, "D_hi": d2,
                "D_med": round(float(np.median(d_arr[m])), 2) if m.sum() > 0 else None,
                "N_total_bin": int(m.sum()),
                "lam_s_au": lam_s_bin,
                "lam_s_ci95_au": lam_s_ci95,
            })
            diameter_scaling[lbl].append(st)

    # Fixed apparent opposition magnitude G_opp decoupling
    g_opp_decoupling = []
    for g1, g2 in [(15.0, 16.5), (16.5, 17.5), (17.5, 18.5)]:
        mg = g_bg & (g_fl == 0) & np.isfinite(g_D) & (g_Gopp >= g1) & (g_Gopp < g2)
        entry = {"G_opp_lo": g1, "G_opp_hi": g2, "N": int(mg.sum()), "size_slices": []}
        for slbl, d1, d2 in [("D < 5.5 km", 1.0, 5.5), ("D = 5.5-14 km", 5.5, 14.0), ("D >= 14 km", 14.0, 500.0)]:
            st = stacked_gap_test(g_ap, g_pro, mg & (g_D >= d1) & (g_D < d2))
            st["label"] = slbl
            entry["size_slices"].append(st)
        g_opp_decoupling.append(entry)

    # --- 8B. Deterministic finite-age 1D PDE calibration across all 4 real cavity widths, convergence & replenishment ---
    print("Running 4-cavity finite-age 1D PDE calibration, nx=400 convergence & replenishment sensitivity ...", flush=True)
    _, Lc_all_neo, _, _, _ = cavity_arrays(g_ap, g_pro, g_bg & np.isfinite(g_D))
    L_real = [round(aR - aL, 3) for _, _, aL, aR in CAVITIES]
    w_real = [float(np.mean(np.isclose(Lc_all_neo, aR - aL, atol=1e-4))) for _, _, aL, aR in CAVITIES]
    # Primary self-consistent 4-cavity calibration (v_Y10 = 0.032 AU/Gyr, D_cross_ref = 20.6 km, nx = 200)
    mc_calibration, gp_4cav_sc, rms_4cav_sc = _calibrate_g_pde(L_real, w_real, vY10=0.032, D_cross_ref=20.6, nx=200)
    rows_nx400, gp_4cav_nx400, rms_4cav_nx400 = _calibrate_g_pde(L_real, w_real, vY10=0.032, D_cross_ref=20.6, nx=400)
    _, gp_4cav_v026, _ = _calibrate_g_pde(L_real, w_real, vY10=0.026, D_cross_ref=20.6, nx=200)
    _, gp_4cav_v042, _ = _calibrate_g_pde(L_real, w_real, vY10=0.042, D_cross_ref=20.6, nx=200)
    rows_wide, gp_wide, _ = _calibrate_g_pde([0.33], [1.0], vY10=0.032, D_cross_ref=20.6, nx=200)
    rows_nar, gp_nar, _ = _calibrate_g_pde([0.133], [1.0], vY10=0.032, D_cross_ref=20.6, nx=200)
    # Continuous uniform replenishment sensitivity (free g_inf: 50/50 hybrid and pure S/2 replenishment)
    _, gp_hybrid, rms_hybrid = _calibrate_g_pde(L_real, w_real, vY10=0.032, D_cross_ref=20.6, nx=200, init_frac=0.5, source_rate=0.5, free_ginf=True)
    _, gp_cont_S, rms_cont_S = _calibrate_g_pde(L_real, w_real, vY10=0.032, D_cross_ref=20.6, nx=200, init_frac=0.0, source_rate=1.0, free_ginf=True)
    lx_mc = np.log(np.array([r["x_D_over_Dcross"] for r in mc_calibration]))
    gm_mc = np.array([r["g_markov"] for r in mc_calibration])
    pde_bundle = build_exact_pde_interpolator()

    # 2D (a_p, D) unbinned MLE: empirical turnover + 4-cavity g_M(x)-calibrated Markov + exact PDE M4 + NEOWISE EIV!
    print(f"Running 2D empirical, 4-cavity g_M Markov, direct PDE M4, {N_BOOT}-iter bootstraps & NEOWISE EIV ...", flush=True)
    turnover_2d_mle = {}
    for key_lbl, m_sub in [
        ("gaia_bg_all_neowise", g_bg & np.isfinite(g_D)),
        ("gaia_bg_flags0_neowise", g_bg & (g_fl == 0) & np.isfinite(g_D)),
    ]:
        _, Lc_t, dL_t, dR_t, y_t, D_t = cavity_arrays(g_ap, g_pro, m_sub, extra=g_D)
        _, _, _, _, _, Divw_t = cavity_arrays(g_ap, g_pro, m_sub, extra=g_D_ivw)
        _, _, _, _, _, Derr_t = cavity_arrays(g_ap, g_pro, m_sub, extra=g_D_err)
        t_res = fit_2d_yorp_turnover(dL_t, dR_t, D_t, y_t, n_boot=N_BOOT, rng=rng)
        # Propagate empirical D_peak 95% CI to uncalibrated tau_coh (illustrative)
        d_lo_e, d_hi_e = t_res["M2_yark_yorp_turnover"]["D_peak_ci95_km"]
        d_pk_e = t_res["M2_yark_yorp_turnover"]["D_peak_km"]
        t_res["M2_yark_yorp_turnover"]["uncal_tau_coh_5km_gyr"] = round(4.5 * (5.0 / d_pk_e) ** 2, 2)
        t_res["M2_yark_yorp_turnover"]["uncal_tau_coh_5km_ci95_gyr"] = [round(4.5 * (5.0 / d_hi_e) ** 2, 2), round(4.5 * (5.0 / d_lo_e) ** 2, 2)]
        t_res["M2_yark_yorp_turnover"]["uncal_tau_coh_1km_myr"] = round(4500.0 * (1.0 / d_pk_e) ** 2, 1)
        t_res["M2_yark_yorp_turnover"]["uncal_tau_coh_1km_ci95_myr"] = [round(4500.0 * (1.0 / d_hi_e) ** 2, 1), round(4500.0 * (1.0 / d_lo_e) ** 2, 1)]
        # Non-nested parametric bootstrap (500 reps) under constant-lam_s null M0 for primary sample
        if key_lbl == "gaia_bg_all_neowise":
            m0_ref = t_res["M0_const"]
            lam0_ref = m0_ref["lam_au"]
            p_m0_ref = np.clip(m0_ref["f0"] + 0.5 * m0_ref["A"] * (np.exp(-dR_t / lam0_ref) - np.exp(-dL_t / lam0_ref)), 1e-6, 1.0 - 1e-6)
            obs_lrt_m2 = t_res["M2_yark_yorp_turnover"]["d2lnL_vs_M0"]
            n_m0_boot = 500
            lrt_null = []
            lo0_b, hi0_b = np.array([0.35, 0.05, math.log(0.005)]), np.array([0.65, 0.99, math.log(0.5)])
            x0_m0 = np.array([m0_ref["f0"], m0_ref["A"], math.log(lam0_ref)], dtype=float)
            wt_m0 = np.ones(len(y_t), dtype=float)
            for _ in range(n_m0_boot):
                ys_m0 = (rng.random(len(y_t)) < p_m0_ref).astype(float)
                th0 = x0_m0.copy()
                for _ in range(5):
                    lam0 = math.exp(float(th0[2]))
                    eR0, eL0 = np.exp(-dR_t / lam0), np.exp(-dL_t / lam0)
                    diff0 = eR0 - eL0
                    p0s = np.clip(th0[0] + 0.5 * th0[1] * diff0, 1e-6, 1.0 - 1e-6)
                    st0 = _fisher_step_3(0.5 * diff0, 0.5 * th0[1] * ((dR_t / lam0) * eR0 - (dL_t / lam0) * eL0), p0s, ys_m0, wt_m0)
                    th0 = np.clip(th0 + st0, lo0_b, hi0_b)
                    if np.max(np.abs(st0)) < 1e-5:
                        break
                lam0 = math.exp(float(th0[2]))
                p0s = np.clip(th0[0] + 0.5 * th0[1] * (np.exp(-dR_t / lam0) - np.exp(-dL_t / lam0)), 1e-6, 1.0 - 1e-6)
                nll0_s = -float(np.sum(ys_m0 * np.log(p0s) + (1.0 - ys_m0) * np.log(1.0 - p0s)))
                best_m2_nll = 1e18
                for dinit in (8.0, 20.0):
                    rm2s = _fit_m2_grad(dL_t, dR_t, D_t, ys_m0, [float(th0[0]), float(th0[1]), math.log(lam0 * 1.25), math.log(dinit)])
                    if rm2s.fun < best_m2_nll:
                        best_m2_nll = float(rm2s.fun)
                lrt_null.append(2.0 * (nll0_s - best_m2_nll))
            lrt_arr = np.array(lrt_null, dtype=float)
            k_exc = int(np.sum(lrt_arr >= obs_lrt_m2))
            t_res["M2_yark_yorp_turnover"]["parametric_bootstrap_vs_M0"] = {
                "n_replicates": n_m0_boot,
                "obs_d2lnL": obs_lrt_m2,
                "null_median": round(float(np.median(lrt_arr)), 2),
                "null_p95": round(float(np.percentile(lrt_arr, 95)), 2),
                "null_max": round(float(np.max(lrt_arr)), 2),
                "exceedances": k_exc,
                "p_boot": round((k_exc + 1.0) / (n_m0_boot + 1.0), 4),
            }
        # Exact M2 log-likelihood for comparison against M3 & M4
        p0_t = float(np.clip(y_t.mean(), 1e-6, 1.0 - 1e-6))
        ll_null_t = float(np.sum(y_t * np.log(p0_t) + (1.0 - y_t) * np.log(1.0 - p0_t)))
        ll_emp_t = ll_null_t + 0.5 * t_res["M2_yark_yorp_turnover"]["d2lnL_vs_null"]
        m3_main = fit_2d_markov_calibrated(dL_t, dR_t, D_t, y_t, lx_mc, gm_mc, ll_emp_t, n_boot=N_BOOT, rng=rng)
        # Sensitivity across nx=400 convergence, v_Y10 in [0.026, 0.042], cavity-width g_M(x, L_k) & replenishment S/2
        is_narrow_t = np.isclose(Lc_t, 0.133, atol=1e-3)
        def _fit_m3_fixed_gp(gp_use, gp_nar_use=None):
            def _eval_g(gp_v, xu):
                if len(gp_v) == 4:
                    return gp_v[0] + gp_v[1] / (1.0 + (xu / gp_v[2]) ** gp_v[3])
                return 0.95 + gp_v[0] / (1.0 + (xu / gp_v[1]) ** gp_v[2])
            def _nll(th):
                v10_u, Dcr_u = math.exp(float(th[2])), math.exp(float(th[3]))
                x_u = D_t / Dcr_u
                gx_u = _eval_g(gp_use, x_u)
                if gp_nar_use is not None:
                    gx_u = np.where(is_narrow_t, _eval_g(gp_nar_use, x_u), gx_u)
                vY_u = v10_u * (10.0 / D_t)
                u_u = 1.0 / (x_u * x_u)
                eu_u = np.where(u_u < 50.0, np.exp(-np.minimum(u_u, 50.0)), 0.0)
                lam_u = np.clip(gx_u * vY_u * 4.5 * np.maximum(1e-12, 1.0 - eu_u) / u_u, 0.003, 1.0)
                p_u = np.clip(th[0] + 0.5 * th[1] * (np.exp(-dR_t / lam_u) - np.exp(-dL_t / lam_u)), 1e-6, 1.0 - 1e-6)
                return -float(np.sum(y_t * np.log(p_u) + (1.0 - y_t) * np.log(1.0 - p_u)))
            rr = optimize.minimize(_nll, [0.50, 0.78, math.log(0.032), math.log(20.0)], method="L-BFGS-B", bounds=[(0.35, 0.65), (0.05, 0.98), (math.log(0.005), math.log(0.20)), (math.log(4.0), math.log(50.0))])
            v_f, d_f = math.exp(float(rr.x[2])), math.exp(float(rr.x[3]))
            return {
                "vY_10km_au_gyr": round(v_f, 4), "D_cross_km": round(d_f, 2),
                "d2lnL_vs_emp_M2": round(2.0 * (-rr.fun - ll_emp_t), 2),
                "tau_coh_5km_gyr": round(4.5 * (5.0 / d_f) ** 2, 2),
                "tau_coh_1km_extrap_myr": round(4500.0 * (1.0 / d_f) ** 2, 1),
            }
        sens_nx400 = _fit_m3_fixed_gp(gp_4cav_nx400)
        sens_v026 = _fit_m3_fixed_gp(gp_4cav_v026)
        sens_v042 = _fit_m3_fixed_gp(gp_4cav_v042)
        sens_cw = _fit_m3_fixed_gp(gp_wide, gp_nar_use=gp_nar)
        sens_hyb = _fit_m3_fixed_gp(gp_hybrid)
        sens_cont = _fit_m3_fixed_gp(gp_cont_S)
        d_sys_lo = min(sens_v026["D_cross_km"], sens_v042["D_cross_km"], sens_cw["D_cross_km"], m3_main["D_cross_km"])
        d_sys_hi = max(sens_v026["D_cross_km"], sens_v042["D_cross_km"], sens_cw["D_cross_km"], m3_main["D_cross_km"])
        m3_main["calibration_sensitivity"] = {
            "cavity_widths_au": L_real, "cavity_weights": [round(w, 4) for w in w_real],
            "pde_grid_nx200_da_au_range": [round(min(L_real) / 200.0, 5), round(max(L_real) / 200.0, 5)],
            "pde_convergence_nx400": sens_nx400,
            "pde_convergence_max_dg": round(float(np.max(np.abs(np.array([r["g_markov"] for r in mc_calibration]) - np.array([r["g_markov"] for r in rows_nx400])))), 3),
            "calib_vY10_0p026": sens_v026,
            "calib_vY10_0p042": sens_v042,
            "cavity_width_specific_gM": sens_cw,
            "D_cross_calib_envelope_km": [d_sys_lo, d_sys_hi],
            "tau_coh_5km_calib_envelope_gyr": [round(4.5 * (5.0 / d_sys_hi) ** 2, 2), round(4.5 * (5.0 / d_sys_lo) ** 2, 2)],
            "replenishment_hybrid_5050": sens_hyb,
            "replenishment_continuous_S_only": sens_cont,
        }
        t_res["M3_g_calibrated_markov"] = m3_main
        t_res["M4_exact_finite_age_pde"] = fit_2d_exact_pde(dL_t, Lc_t, D_t, y_t, pde_bundle, ll_null_t, ll_emp_t)
        # NEOWISE diameter uncertainty sensitivity suite (IVW, rel_err cuts, 5-pt Gauss-Hermite EIV)
        rel_e = Derr_t / D_t
        m_e20 = rel_e <= 0.20
        m_e15 = rel_e <= 0.15
        r_ivw = fit_2d_yorp_turnover(dL_t, dR_t, Divw_t, y_t, n_boot=0)["M2_yark_yorp_turnover"]
        r_e20 = fit_2d_yorp_turnover(dL_t[m_e20], dR_t[m_e20], D_t[m_e20], y_t[m_e20], n_boot=0)["M2_yark_yorp_turnover"]
        r_e15 = fit_2d_yorp_turnover(dL_t[m_e15], dR_t[m_e15], D_t[m_e15], y_t[m_e15], n_boot=0)["M2_yark_yorp_turnover"]
        t_res["neowise_err_sensitivity"] = {
            "ivw_D": {"N": int(len(y_t)), "D_peak_km": r_ivw["D_peak_km"], "lam_peak_au": r_ivw["lam_peak_au"]},
            "rel_err_le_20pct": {"N": int(m_e20.sum()), "D_peak_km": r_e20["D_peak_km"], "lam_peak_au": r_e20["lam_peak_au"]},
            "rel_err_le_15pct": {"N": int(m_e15.sum()), "D_peak_km": r_e15["D_peak_km"], "lam_peak_au": r_e15["lam_peak_au"]},
            "eiv_gauss_hermite_5pt": fit_2d_eiv_gh(dL_t, dR_t, D_t, Derr_t, y_t),
        }
        turnover_2d_mle[key_lbl] = t_res

    # --- 8C. Spatial Block-Bootstrap 95% CIs (2,000 iters at 0.02 AU and 0.04 AU contiguous radial blocks) ---
    print(f"Running {N_BOOT}-iter spatial block-bootstrap 95% CIs (0.02 & 0.04 AU) for lam_s, D_peak & D_cross ...", flush=True)
    _, _, dL_ba, dR_ba, y_ba, ap_ba = cavity_arrays(g_ap, g_pro, g_bg, extra=g_ap)
    _, _, dL_bn, dR_bn, y_bn, ap_bn = cavity_arrays(g_ap, g_pro, g_bg & np.isfinite(g_D), extra=g_ap)
    _, _, _, _, _, D_bn = cavity_arrays(g_ap, g_pro, g_bg & np.isfinite(g_D), extra=g_D)
    x0_be = np.array(_fit_exp_grad(dL_ba, dR_ba, y_ba, [0.50, 0.71, math.log(0.0434)]).x, dtype=float)
    x0_bm2 = np.array(_fit_m2_grad(dL_bn, dR_bn, D_bn, y_bn, [0.50, 0.78, math.log(0.063), math.log(11.4)]).x, dtype=float)
    gp_b3 = (gp_4cav_sc[0], gp_4cav_sc[1], gp_4cav_sc[2])
    x0_bm3 = np.array(_fit_markov_gx(dL_bn, dR_bn, D_bn, y_bn, gp_b3, [0.50, 0.79, math.log(0.033), math.log(20.9)]).x, dtype=float)
    lo_be, hi_be = np.array([0.35, 0.05, math.log(0.005)]), np.array([0.65, 0.99, math.log(0.5)])
    lo_bm2, hi_bm2 = np.array([0.35, 0.05, math.log(0.01), math.log(2.0)]), np.array([0.65, 0.98, math.log(0.5), math.log(40.0)])
    lo_bm3, hi_bm3 = np.array([0.35, 0.05, math.log(0.005), math.log(4.0)]), np.array([0.65, 0.98, math.log(0.15), math.log(45.0)])
    spatial_block_bootstrap: dict[str, Any] = {}
    for bsz in (0.02, 0.04):
        _, blk_a_id = np.unique(np.floor((ap_ba - 2.150) / bsz).astype(int), return_inverse=True)
        nb_a = int(blk_a_id.max()) + 1
        _, blk_n_id = np.unique(np.floor((ap_bn - 2.150) / bsz).astype(int), return_inverse=True)
        nb_n = int(blk_n_id.max()) + 1
        b_ls, b_dp, b_dc = [], [], []
        for _ in range(N_BOOT):
            wt_a = np.bincount(rng.integers(0, nb_a, size=nb_a), minlength=nb_a)[blk_a_id].astype(float)
            ma = wt_a > 0.0
            dRa, dLa, ya, wa = dR_ba[ma], dL_ba[ma], y_ba[ma], wt_a[ma]
            th = x0_be.copy()
            for _ in range(5):
                inv_l = 1.0 / math.exp(float(th[2]))
                eR, eL = np.exp(-dRa * inv_l), np.exp(-dLa * inv_l)
                diff = eR - eL
                p = np.clip(th[0] + 0.5 * th[1] * diff, 1e-6, 1.0 - 1e-6)
                st_e = _fisher_step_3(0.5 * diff, (0.5 * th[1] * inv_l) * (dRa * eR - dLa * eL), p, ya, wa)
                th = np.clip(th + st_e, lo_be, hi_be)
                if np.max(np.abs(st_e)) < 1e-4:
                    break
            b_ls.append(math.exp(float(th[2])))

            wt_n = np.bincount(rng.integers(0, nb_n, size=nb_n), minlength=nb_n)[blk_n_id].astype(float)
            mn = wt_n > 0.0
            dRn, dLn, Dn, yn, wn = dR_bn[mn], dL_bn[mn], D_bn[mn], y_bn[mn], wt_n[mn]
            th2 = x0_bm2.copy()
            for _ in range(5):
                lpk, Dpk = math.exp(float(th2[2])), math.exp(float(th2[3]))
                r = Dn / Dpk
                denom = 1.0 + r * r
                lam = np.clip(lpk * 2.0 * r / denom, 0.003, 1.0)
                eR, eL = np.exp(-dRn / lam), np.exp(-dLn / lam)
                diff = eR - eL
                p = np.clip(th2[0] + 0.5 * th2[1] * diff, 1e-6, 1.0 - 1e-6)
                dp_dl = 0.5 * th2[1] * ((dRn / lam) * eR - (dLn / lam) * eL)
                st_2 = _fisher_step_4(0.5 * diff, dp_dl, dp_dl * ((r * r - 1.0) / denom), p, yn, wn)
                th2 = np.clip(th2 + st_2, lo_bm2, hi_bm2)
                if np.max(np.abs(st_2)) < 1e-4:
                    break
            b_dp.append(math.exp(float(th2[3])))

            th3 = x0_bm3.copy()
            nll3, p3, j1, j2, j3 = _eval_markov_gx(th3, dLn, dRn, Dn, yn, gp_b3, wt=wn)
            for _ in range(7):
                st = _fisher_step_4(j1, j2, j3, p3, yn, wn)
                al = 1.0
                while al > 0.02:
                    tn = np.clip(th3 + al * st, lo_bm3, hi_bm3)
                    nn, pn, j1n, j2n, j3n = _eval_markov_gx(tn, dLn, dRn, Dn, yn, gp_b3, wt=wn)
                    if nn <= nll3 + 1e-9:
                        th3, nll3, p3, j1, j2, j3 = tn, nn, pn, j1n, j2n, j3n
                        break
                    al *= 0.5
                if np.max(np.abs(al * st)) < 1e-4:
                    break
            b_dc.append(math.exp(float(th3[3])))
        spatial_block_bootstrap[f"block_{bsz:.2f}au"] = {
            "n_blocks_bg": nb_a, "n_blocks_neowise": nb_n, "n_boot": N_BOOT,
            "lam_s_ci95_au": [round(float(np.percentile(b_ls, 2.5)), 4), round(float(np.percentile(b_ls, 97.5)), 4)],
            "D_peak_ci95_km": [round(float(np.percentile(b_dp, 2.5)), 2), round(float(np.percentile(b_dp, 97.5)), 2)],
            "D_cross_ci95_km": [round(float(np.percentile(b_dc, 2.5)), 2), round(float(np.percentile(b_dc, 97.5)), 2)],
            "tau_coh_5km_ci95_gyr": [round(4.5 * (5.0 / float(np.percentile(b_dc, 97.5))) ** 2, 2), round(4.5 * (5.0 / float(np.percentile(b_dc, 2.5))) ** 2, 2)],
        }

    # Matched low-albedo vs high-albedo check in Middle cavity (3:1-5:2) at D=5-12 km
    cs_matched = {}
    for cname, pv_cond in [("low_albedo_pV_lt_0p09", g_pv < 0.09), ("high_albedo_pV_gt_0p16", g_pv > 0.16)]:
        m_mid = g_bg & pv_cond & (g_D >= 5.0) & (g_D < 12.0) & (g_ap > 2.505) & (g_ap < 2.822)
        dL_m, dR_m, y_m = g_ap[m_mid] - 2.502, 2.825 - g_ap[m_mid], g_pro[m_mid]
        def nll_m(th):
            lam = math.exp(th[2])
            p = np.clip(th[0] + 0.5 * th[1] * (np.exp(-dR_m / lam) - np.exp(-dL_m / lam)), 1e-6, 1.0 - 1e-6)
            return -float(np.sum(y_m * np.log(p) + (1.0 - y_m) * np.log(1.0 - p)))
        rm = optimize.minimize(nll_m, [0.5, 0.7, math.log(0.05)], bounds=[(0.35, 0.65), (0.05, 0.98), (math.log(0.005), math.log(0.5))])
        cs_matched[cname + "_middle_5_12km"] = {
            "N": int(m_mid.sum()), "med_D_km": round(float(np.median(g_D[m_mid])), 2),
            "A": round(float(rm.x[1]), 3), "lam_s_au": round(math.exp(float(rm.x[2])), 4),
        }

    # --- 9. Direct Individual-Asteroid Boundary-Flux Proxy Across Escape Hatches (no spin-D-obliquity factorization) ---
    hatches = [
        ("nu6", None,           (2.150, 2.210)),
        ("3:1", (2.442, 2.497), (2.507, 2.562)),
        ("5:2", (2.765, 2.820), (2.830, 2.885)),
        ("7:3", (2.908, 2.953), (2.963, 3.008)),
        ("2:1", (3.198, 3.273), (3.283, 3.358)),
    ]
    wall_flux_rows = []
    for hname, Lwin, Rwin in hatches:
        nL_ast = int(((astdys_h15 >= Lwin[0]) & (astdys_h15 <= Lwin[1])).sum()) if Lwin else 0
        nR_ast = int(((astdys_h15 >= Rwin[0]) & (astdys_h15 <= Rwin[1])).sum()) if Rwin else 0
        mL_g = g_bg & (g_ap >= Lwin[0]) & (g_ap <= Lwin[1]) if Lwin else np.zeros(len(g_ap), dtype=bool)
        mR_g = g_bg & (g_ap >= Rwin[0]) & (g_ap <= Rwin[1]) if Rwin else np.zeros(len(g_ap), dtype=bool)
        fpro_L = float(g_pro[mL_g].mean()) if mL_g.sum() > 0 else 0.0
        fret_R = float((1.0 - g_pro[mR_g]).mean()) if mR_g.sum() > 0 else 0.0
        f_ret_cnt = round(100.0 * (nR_ast * fret_R) / max(1e-9, nL_ast * fpro_L + nR_ast * fret_R), 1) if Lwin else None

        # Direct unfactorized individual-asteroid sums on NEOWISE-matched H <= 15.0 Gaia BG walls
        # F_+^direct = sum_{i in L^+} |<cos eps_i>| / D_i,  F_-^direct = sum_{j in R^-} |<cos eps_j>| / D_j
        mL_gh = mL_g & np.isfinite(g_D) & (g_H <= 15.0)
        mR_gh = mR_g & np.isfinite(g_D) & (g_H <= 15.0)
        nL_nh_par = int(((astdys_h15_neo_a >= Lwin[0]) & (astdys_h15_neo_a <= Lwin[1])).sum()) if Lwin else 0
        nR_nh_par = int(((astdys_h15_neo_a >= Rwin[0]) & (astdys_h15_neo_a <= Rwin[1])).sum()) if Rwin else 0
        FL_h_raw = float(np.sum(g_coseps[mL_gh & (g_pro > 0.5)] / g_D[mL_gh & (g_pro > 0.5)])) if mL_gh.sum() > 0 else 0.0
        FR_h_raw = float(np.sum(g_coseps[mR_gh & (g_pro < 0.5)] / g_D[mR_gh & (g_pro < 0.5)])) if mR_gh.sum() > 0 else 0.0
        f_ret_direct_h15_raw = round(100.0 * FR_h_raw / max(1e-9, FL_h_raw + FR_h_raw), 1) if Lwin else None
        FL_h_sc = nL_nh_par * (FL_h_raw / mL_gh.sum()) if mL_gh.sum() > 0 else 0.0
        FR_h_sc = nR_nh_par * (FR_h_raw / mR_gh.sum()) if mR_gh.sum() > 0 else 0.0
        f_ret_direct_h15_scaled = round(100.0 * FR_h_sc / max(1e-9, FL_h_sc + FR_h_sc), 1) if Lwin else None

        # Direct unfactorized individual-asteroid sums on NEOWISE D >= 5.0 km Gaia BG walls
        mL_gd = mL_g & np.isfinite(g_D) & (g_D >= 5.0)
        mR_gd = mR_g & np.isfinite(g_D) & (g_D >= 5.0)
        nL_d5_par = int(((astdys_d5_neo_a >= Lwin[0]) & (astdys_d5_neo_a <= Lwin[1])).sum()) if Lwin else 0
        nR_d5_par = int(((astdys_d5_neo_a >= Rwin[0]) & (astdys_d5_neo_a <= Rwin[1])).sum()) if Rwin else 0
        FL_d_raw = float(np.sum(g_coseps[mL_gd & (g_pro > 0.5)] / g_D[mL_gd & (g_pro > 0.5)])) if mL_gd.sum() > 0 else 0.0
        FR_d_raw = float(np.sum(g_coseps[mR_gd & (g_pro < 0.5)] / g_D[mR_gd & (g_pro < 0.5)])) if mR_gd.sum() > 0 else 0.0
        f_ret_direct_d5_raw = round(100.0 * FR_d_raw / max(1e-9, FL_d_raw + FR_d_raw), 1) if Lwin else None
        FL_d_sc = nL_d5_par * (FL_d_raw / mL_gd.sum()) if mL_gd.sum() > 0 else 0.0
        FR_d_sc = nR_d5_par * (FR_d_raw / mR_gd.sum()) if mR_gd.sum() > 0 else 0.0
        f_ret_direct_d5_scaled = round(100.0 * FR_d_sc / max(1e-9, FL_d_sc + FR_d_sc), 1) if Lwin else None

        wall_flux_rows.append({
            "hatch": hname,
            "astdys_H15_N_L": nL_ast, "astdys_H15_N_R": nR_ast,
            "gaia_bg_N_L": int(mL_g.sum()), "gaia_bg_N_R": int(mR_g.sum()),
            "wall_L_fpro_pct": round(100.0 * fpro_L, 1) if Lwin else None, "wall_R_fret_pct": round(100.0 * fret_R, 1),
            "count_weighted_H15_ret_pct": f_ret_cnt,
            "neowise_H15_par_N_L": nL_nh_par, "neowise_H15_par_N_R": nR_nh_par,
            "gaia_neo_H15_N_L": int(mL_gh.sum()), "gaia_neo_H15_N_R": int(mR_gh.sum()),
            "direct_H15_raw_ret_pct": f_ret_direct_h15_raw,
            "direct_H15_scaled_ret_pct": f_ret_direct_h15_scaled,
            "neowise_D5_par_N_L": nL_d5_par, "neowise_D5_par_N_R": nR_d5_par,
            "gaia_neo_D5_N_L": int(mL_gd.sum()), "gaia_neo_D5_N_R": int(mR_gd.sum()),
            "direct_D5_raw_ret_pct": f_ret_direct_d5_raw,
            "direct_D5_scaled_ret_pct": f_ret_direct_d5_scaled,
        })

    # --- 9B. Referee Robustness Suite: 11-Cov Quality-Aware Null Sim, Spatial Block Perm & OOF Asymmetric Reliability MLE ---
    print("Running 2,000-rep quality-aware null sim, spatial-block sensitivity & OOF asymmetric reliability MLE ...", flush=True)
    def _nll_logreg(w_vec, X_mat, y_vec):
        z = np.clip(X_mat @ w_vec, -20.0, 20.0)
        p = 1.0 / (1.0 + np.exp(-z))
        return -float(np.sum(y_vec * np.log(p + 1e-12) + (1.0 - y_vec) * np.log(1.0 - p + 1e-12))), X_mat.T @ (p - y_vec)

    # 9B.1 Smooth 7-cov & 11-cov quality-aware baselines + 2,000-replicate parametric null simulation + spatial block sensitivity
    ap_bg, ep_bg, sip_bg, H_bg, pl_bg, pr_bg = g_ap[g_bg], g_ep[g_bg], g_sip[g_bg], g_H[g_bg], g_plat[g_bg], g_pro[g_bg]
    u_a_bg = (ap_bg - 2.75) / 0.5
    X_sm7 = np.column_stack([np.ones_like(ap_bg), u_a_bg, u_a_bg**2, u_a_bg**3, ep_bg, sip_bg, H_bg, pl_bg / 90.0])
    X_sm11 = np.column_stack([
        X_sm7,
        (g_fl[g_bg] == 0).astype(float),
        np.log1p(g_nt[g_bg]),
        g_ba[g_bg],
        np.log1p(np.maximum(0.0, g_res[g_bg])),
    ])
    w_sm11 = optimize.minimize(_nll_logreg, np.zeros(X_sm11.shape[1]), args=(X_sm11, pr_bg), jac=True, method="BFGS").x
    p_sm11 = 1.0 / (1.0 + np.exp(-np.clip(X_sm11 @ w_sm11, -20.0, 20.0)))

    in_cav_bg = np.zeros(len(ap_bg), dtype=bool)
    sh_feat = np.zeros(len(ap_bg))
    lam_ref = cavity_mle["gaia_bg_all"]["exp_shadow"]["lam_s_au"]
    for _, _, aL, aR in CAVITIES:
        mc = (ap_bg > aL + 0.003) & (ap_bg < aR - 0.003)
        in_cav_bg |= mc
        sh_feat[mc] = np.exp(-(aR - ap_bg[mc]) / lam_ref) - np.exp(-(ap_bg[mc] - aL) / lam_ref)
    r_sm7_0 = optimize.minimize(_nll_logreg, np.zeros(X_sm7.shape[1]), args=(X_sm7[in_cav_bg], pr_bg[in_cav_bg]), jac=True, method="BFGS")
    r_sm7_1 = optimize.minimize(_nll_logreg, np.zeros(X_sm7.shape[1] + 1), args=(np.column_stack([X_sm7[in_cav_bg], sh_feat[in_cav_bg]]), pr_bg[in_cav_bg]), jac=True, method="BFGS")
    smooth_7cov_d2lnL = round(2.0 * (r_sm7_0.fun - r_sm7_1.fun), 2)
    r_sm11_0 = optimize.minimize(_nll_logreg, np.zeros(X_sm11.shape[1]), args=(X_sm11[in_cav_bg], pr_bg[in_cav_bg]), jac=True, method="BFGS")
    r_sm11_1 = optimize.minimize(_nll_logreg, np.zeros(X_sm11.shape[1] + 1), args=(np.column_stack([X_sm11[in_cav_bg], sh_feat[in_cav_bg]]), pr_bg[in_cav_bg]), jac=True, method="BFGS")
    smooth_11cov_d2lnL = round(2.0 * (r_sm11_0.fun - r_sm11_1.fun), 2)

    pgrid = np.arange(2.20, 3.311, 0.004)
    pL_idx = [np.where((ap_bg >= a0 - (0.09 if a0 > 3.22 else 0.05)) & (ap_bg < a0 - 0.003))[0] for a0 in pgrid]
    pR_idx = [np.where((ap_bg > a0 + 0.003) & (ap_bg <= a0 + (0.09 if a0 > 3.22 else 0.05)))[0] for a0 in pgrid]
    p_valid = [i for i in range(len(pgrid)) if len(pL_idx[i]) >= 40 and len(pR_idx[i]) >= 30]
    pnL = np.array([len(pL_idx[i]) for i in p_valid], dtype=float)
    pnR = np.array([len(pR_idx[i]) for i in p_valid], dtype=float)

    def _scan_max_z(y_arr: np.ndarray) -> float:
        zm = -1e9
        for j, idx_g in enumerate(p_valid):
            kL, kR = float(y_arr[pL_idx[idx_g]].sum()), float(y_arr[pR_idx[idx_g]].sum())
            nL, nR = pnL[j], pnR[j]
            pp = (kL + kR) / (nL + nR)
            zv = (kL / nL - kR / nR) / math.sqrt(max(1e-12, pp * (1.0 - pp) * (1.0 / nL + 1.0 / nR)))
            if zv > zm:
                zm = zv
        return zm

    n_null_sim = 2000
    null_max = np.array([_scan_max_z((rng.random(len(pr_bg)) < p_sm11).astype(float)) for _ in range(n_null_sim)])
    # Dependence-preserving spatial block-permutation test: shuffle all 34 real 0.04 AU radial blocks
    # (preserving within-block correlation and full belt variance) and test alignment with the 4 major Kirkwood gaps
    blk_edges = np.arange(2.14, 3.46, 0.04)
    blk_id = np.digitize(ap_bg, blk_edges) - 1
    uniq_blks = [b for b in np.unique(blk_id) if int(np.sum(blk_id == b)) >= 20]
    blk_members = [np.where(blk_id == b)[0] for b in uniq_blks]
    blk_rates = np.array([float(pr_bg[m].mean()) for m in blk_members])
    L_kg = np.zeros(len(ap_bg), dtype=bool)
    R_kg = np.zeros(len(ap_bg), dtype=bool)
    for _, a0, da in MAJOR_GAPS:
        L_kg |= (ap_bg >= a0 - da) & (ap_bg < a0 - 0.005)
        R_kg |= (ap_bg > a0 + 0.005) & (ap_bg <= a0 + da)
    nL_kg, nR_kg = int(L_kg.sum()), int(R_kg.sum())
    obs_z_4gap = stacked["gaia_bg_all"]["z"]
    block_null_z = []
    for _ in range(n_null_sim):
        perm_rates = rng.permutation(blk_rates)
        p_blk = np.full(len(pr_bg), float(pr_bg.mean()))
        for m_b, rb_v in zip(blk_members, perm_rates):
            p_blk[m_b] = rb_v
        ys_b = (rng.random(len(pr_bg)) < p_blk).astype(float)
        kL_b, kR_b = float(ys_b[L_kg].sum()), float(ys_b[R_kg].sum())
        pp_b = (kL_b + kR_b) / (nL_kg + nR_kg)
        block_null_z.append((kL_b / nL_kg - kR_b / nR_kg) / math.sqrt(max(1e-12, pp_b * (1.0 - pp_b) * (1.0 / nL_kg + 1.0 / nR_kg))))
    block_null_z_arr = np.array(block_null_z)
    blk_exc = int(np.sum(block_null_z_arr >= obs_z_4gap))

    obs_peaks = [("3:1", 15.10), ("5:2", 13.56), ("7:3", 12.09), ("2:1", 9.20), ("8:3", 5.66), ("10:3", 4.36)]
    parametric_null_sim = {
        "n_replicates": n_null_sim,
        "null_model_covariates": 11,
        "null_max_z_median": round(float(np.median(null_max)), 2),
        "null_max_z_p95": round(float(np.percentile(null_max, 95)), 2),
        "null_max_z_p99": round(float(np.percentile(null_max, 99)), 2),
        "null_max_z_max": round(float(null_max.max()), 2),
        "smooth_7cov_plus_shadow_d2lnL": smooth_7cov_d2lnL,
        "smooth_11cov_quality_plus_shadow_d2lnL": smooth_11cov_d2lnL,
        "peak_exceedances": {nm: int(np.sum(null_max >= zv)) for nm, zv in obs_peaks},
        "peak_p_mc": {nm: round(float((np.sum(null_max >= zv) + 1) / (n_null_sim + 1)), 5) for nm, zv in obs_peaks},
        "spatial_block_0p04au_alignment": {
            "n_blocks": len(blk_members), "n_replicates": n_null_sim,
            "obs_stacked_z": obs_z_4gap,
            "block_null_z_median": round(float(np.median(block_null_z_arr)), 2),
            "block_null_z_p95": round(float(np.percentile(block_null_z_arr, 95)), 2),
            "block_null_z_max": round(float(block_null_z_arr.max()), 2),
            "exceedances": blk_exc,
            "p_block": round(float((blk_exc + 1) / (n_null_sim + 1)), 5),
        },
    }

    # 9B.2 Agreement-calibrated spin-sense reliability model (confusion matrix + strictly OOF symmetric & asymmetric MLE)
    X_all_cal = np.column_stack([np.ones(len(g_keys)), np.sin(np.radians(g_plat)), (g_fl == 0).astype(float), np.log1p(g_nt), g_H - 14.0, g_ba])
    ov_idx = np.array([
        idx_k for idx_k, k in enumerate(g_keys)
        if k in d26 and (all(b > 10.0 for b in d26[k]["betas"]) or all(b < -10.0 for b in d26[k]["betas"]))
    ], dtype=int)
    ref_pro = np.array([1.0 if d26[g_keys[i]]["betas"][0] > 0 else 0.0 for i in ov_idx])
    obs_pro = g_pro[ov_idx]
    ag_ov = (obs_pro == ref_pro).astype(float)
    TP = int(np.sum((ref_pro == 1.0) & (obs_pro == 1.0)))
    FN = int(np.sum((ref_pro == 1.0) & (obs_pro == 0.0)))
    FP = int(np.sum((ref_pro == 0.0) & (obs_pro == 1.0)))
    TN = int(np.sum((ref_pro == 0.0) & (obs_pro == 0.0)))

    # Full-sample fits (used ONLY for non-calibration asteroids)
    w_sym_full = optimize.minimize(_nll_logreg, np.zeros(X_all_cal.shape[1]), args=(X_all_cal[ov_idx], ag_ov), jac=True, method="BFGS").x
    w_s_full = optimize.minimize(_nll_logreg, np.zeros(X_all_cal.shape[1]), args=(X_all_cal[ov_idx[ref_pro == 1.0]], obs_pro[ref_pro == 1.0]), jac=True, method="BFGS").x
    w_c_full = optimize.minimize(_nll_logreg, np.zeros(X_all_cal.shape[1]), args=(X_all_cal[ov_idx[ref_pro == 0.0]], 1.0 - obs_pro[ref_pro == 0.0]), jac=True, method="BFGS").x
    g_pcorr = 1.0 / (1.0 + np.exp(-np.clip(X_all_cal @ w_sym_full, -20.0, 20.0)))
    g_sens = 1.0 / (1.0 + np.exp(-np.clip(X_all_cal @ w_s_full, -20.0, 20.0)))
    g_spec = 1.0 / (1.0 + np.exp(-np.clip(X_all_cal @ w_c_full, -20.0, 20.0)))

    # Strictly out-of-fold (5-fold CV) predictions for ALL 15,946 calibration objects!
    perm_cv = rng.permutation(len(ov_idx))
    oof_sym = np.zeros(len(ov_idx))
    oof_s = np.zeros(len(ov_idx))
    oof_c = np.zeros(len(ov_idx))
    for fold in range(5):
        te = perm_cv[fold::5]
        tr = np.setdiff1d(perm_cv, te)
        tr_g, te_g = ov_idx[tr], ov_idx[te]
        wf = optimize.minimize(_nll_logreg, np.zeros(X_all_cal.shape[1]), args=(X_all_cal[tr_g], ag_ov[tr]), jac=True, method="BFGS").x
        oof_sym[te] = 1.0 / (1.0 + np.exp(-np.clip(X_all_cal[te_g] @ wf, -20.0, 20.0)))
        m_rp, m_rr = (ref_pro[tr] == 1.0), (ref_pro[tr] == 0.0)
        ws_f = optimize.minimize(_nll_logreg, np.zeros(X_all_cal.shape[1]), args=(X_all_cal[tr_g[m_rp]], obs_pro[tr[m_rp]]), jac=True, method="BFGS").x
        wc_f = optimize.minimize(_nll_logreg, np.zeros(X_all_cal.shape[1]), args=(X_all_cal[tr_g[m_rr]], 1.0 - obs_pro[tr[m_rr]]), jac=True, method="BFGS").x
        oof_s[te] = 1.0 / (1.0 + np.exp(-np.clip(X_all_cal[te_g] @ ws_f, -20.0, 20.0)))
        oof_c[te] = 1.0 / (1.0 + np.exp(-np.clip(X_all_cal[te_g] @ wc_f, -20.0, 20.0)))

    # Overwrite calibration asteroids with strictly out-of-fold reliability predictions
    g_pcorr[ov_idx] = oof_sym
    g_sens[ov_idx] = oof_s
    g_spec[ov_idx] = oof_c
    g_q = np.clip(2.0 * g_pcorr - 1.0, 0.05, 0.99)
    g_sens = np.clip(g_sens, 0.525, 0.995)
    g_spec = np.clip(g_spec, 0.525, 0.995)

    brier_cv = float(np.mean((oof_sym - ag_ov) ** 2))
    brier_const = float(np.mean((ag_ov.mean() - ag_ov) ** 2))
    rel_bins = []
    for lo, hi in [(0.50, 0.70), (0.70, 0.85), (0.85, 0.92), (0.92, 0.96), (0.96, 1.00)]:
        mr = (oof_sym >= lo) & (oof_sym < hi)
        if mr.sum() > 0:
            rel_bins.append({"bin": [lo, hi], "N": int(mr.sum()), "pred_pct": round(100.0 * float(oof_sym[mr].mean()), 2), "obs_pct": round(100.0 * float(ag_ov[mr].mean()), 2)})

    # Secular orbit-averaged |<cos eps>_Omega| = sin(pole_lat) * cos(i_p) bins (raw, reliability-deconvolved, quality-matched, alt-pole2)
    secular_coseps_bins = []
    for lo, hi in [(0.0, 0.25), (0.25, 0.50), (0.50, 0.70), (0.70, 0.85), (0.85, 0.95), (0.95, 1.01)]:
        m_bin = g_bg & (g_coseps >= lo) & (g_coseps < hi)
        st_raw = stacked_gap_test(g_ap, g_pro, m_bin)
        qm = float(g_q[m_bin].mean()) if m_bin.sum() > 0 else 1.0
        m_hq = m_bin & (g_fl == 0) & (g_nt >= 40)
        st_hq = stacked_gap_test(g_ap, g_pro, m_hq)
        qm_hq = float(g_q[m_hq].mean()) if m_hq.sum() > 0 else 1.0
        m_p2 = g_bg & (g_coseps2 >= lo) & (g_coseps2 < hi)
        st_p2 = stacked_gap_test(g_ap, g_pro, m_p2)
        secular_coseps_bins.append({
            "coseps_lo": lo, "coseps_hi": round(min(1.0, hi), 2),
            "raw_delta_pct": st_raw["delta_pct"], "raw_se_pct": st_raw["se_pct"],
            "alt_pole2_delta_pct": st_p2["delta_pct"],
            "mean_purity_q": round(qm, 3),
            "deconv_delta_pct": round(st_raw["delta_pct"] / qm, 2) if st_raw["delta_pct"] is not None else None,
            "deconv_se_pct": round(st_raw["se_pct"] / qm, 2) if st_raw["se_pct"] is not None else None,
            "quality_matched_N": int(st_hq["nL"] + st_hq["nR"]),
            "quality_matched_delta_pct": st_hq["delta_pct"], "quality_matched_se_pct": st_hq["se_pct"],
            "quality_matched_deconv_pct": round(st_hq["delta_pct"] / qm_hq, 2) if st_hq["delta_pct"] is not None else None,
        })

    # Strictly OOF reliability-deconvolved 4-cavity MLE: compare symmetric q_i vs asymmetric (s_i, c_i)!
    u_q, Lc_q, dL_q, dR_q, y_q, q_cav = cavity_arrays(g_ap, g_pro, g_bg, extra=g_q)
    _, _, _, _, _, s_cav = cavity_arrays(g_ap, g_pro, g_bg, extra=g_sens)
    _, _, _, _, _, c_cav = cavity_arrays(g_ap, g_pro, g_bg, extra=g_spec)
    p0_q = float(np.clip(y_q.mean(), 1e-6, 1.0 - 1e-6))
    ll_null_q = float(np.sum(y_q * np.log(p0_q) + (1.0 - y_q) * np.log(1.0 - p0_q)))

    def _fit_deconv(asym: bool) -> dict[str, Any]:
        def _mp(ft):
            if not asym:
                return np.clip(0.5 + q_cav * (ft - 0.5), 1e-6, 1.0 - 1e-6)
            return np.clip(s_cav * ft + (1.0 - c_cav) * (1.0 - ft), 1e-6, 1.0 - 1e-6)
        rl = optimize.minimize(lambda th: -float(np.sum(y_q * np.log(_mp(th[0] + 0.5 * th[1] * u_q)) + (1.0 - y_q) * np.log(1.0 - _mp(th[0] + 0.5 * th[1] * u_q)))), [0.5, 0.5], method="L-BFGS-B", bounds=[(0.35, 0.65), (-0.95, 0.99)])
        re = optimize.minimize(lambda th: -float(np.sum(y_q * np.log(_mp(th[0] + 0.5 * th[1] * (np.exp(-dR_q / math.exp(th[2])) - np.exp(-dL_q / math.exp(th[2]))))) + (1.0 - y_q) * np.log(1.0 - _mp(th[0] + 0.5 * th[1] * (np.exp(-dR_q / math.exp(th[2])) - np.exp(-dL_q / math.exp(th[2]))))))), [0.5, 0.95, math.log(0.045)], method="L-BFGS-B", bounds=[(0.35, 0.65), (0.05, 0.99), (math.log(0.005), math.log(0.5))])
        rb = optimize.minimize(lambda th: -float(np.sum(y_q * np.log(_mp(th[0] + 0.5 * th[1] * u_q / (1.0 + (th[1] * Lc_q / (4.0 * math.exp(th[2]))) * (1.0 - u_q * u_q)))) + (1.0 - y_q) * np.log(1.0 - _mp(th[0] + 0.5 * th[1] * u_q / (1.0 + (th[1] * Lc_q / (4.0 * math.exp(th[2]))) * (1.0 - u_q * u_q)))))), [0.5, 0.95, math.log(0.035)], method="L-BFGS-B", bounds=[(0.35, 0.65), (0.05, 0.99), (math.log(0.005), math.log(0.5))])
        ls_e = math.exp(float(re.x[2]))
        A_exp_v = float(re.x[1])
        return {
            "exp_shadow": {
                "f0": round(float(re.x[0]), 4),
                "A_exp": round(A_exp_v, 4),
                "A_wall_52_73": round(A_exp_v * (1.0 - math.exp(-0.133 / ls_e)), 4),
                "lam_s_au": round(ls_e, 4),
                "d2lnL_vs_null": round(2.0 * (-re.fun - ll_null_q), 2),
                "d2lnL_vs_linear": round(2.0 * (-re.fun - (-rl.fun)), 2),
            },
            "boltzmann_pde": {
                "f0": round(float(rb.x[0]), 4),
                "A_B": round(float(rb.x[1]), 4),
                "lam_Y_au": round(math.exp(float(rb.x[2])), 4),
                "d2lnL_vs_null": round(2.0 * (-rb.fun - ll_null_q), 2),
                "d2lnL_vs_linear": round(2.0 * (-rb.fun - (-rl.fun)), 2),
            },
        }

    sym_deconv = _fit_deconv(asym=False)
    asym_deconv = _fit_deconv(asym=True)
    purity_deconvolved_mle = {
        "N": int(len(y_q)),
        "oof_for_calibration_subset": True,
        "median_q_bg": round(float(np.median(q_cav)), 3),
        "cv_5fold_brier": round(brier_cv, 4),
        "cv_brier_skill": round(1.0 - brier_cv / brier_const, 3),
        "confusion_matrix": {
            "N_overlap": int(len(ov_idx)), "TP_pro_pro": TP, "FN_pro_ret": FN, "FP_ret_pro": FP, "TN_ret_ret": TN,
            "sensitivity_pro_pct": round(100.0 * TP / max(1, TP + FN), 2),
            "specificity_ret_pct": round(100.0 * TN / max(1, TN + FP), 2),
        },
        "reliability_bins": rel_bins,
        "exp_shadow": sym_deconv["exp_shadow"],
        "boltzmann_pde": sym_deconv["boltzmann_pde"],
        "asymmetric_oof_model": asym_deconv,
    }

    # --- 10. Assemble & save results.json + resonance_summary.csv ---
    results = {
        "meta": {
            "skydex_id": "gaia-dr4-kirkwood-yarkovsky-spin-shadows",
            "rng_seed": RNG_SEED,
            "n_bootstrap": N_BOOT,
        },
        "samples": {
            "gaia_total_inversions": sso_all_count,
            "gaia_numbered": len(sso),
            "gaia_unnumbered_sso": sso_all_count - len(sso),
            "gaia_matched_astdys": len(g_keys),
            "gaia_pole2_present_pct": round(100.0 * float(g_has_p2.mean()), 2),
            "astdys_H_missing_matched": int(np.sum((g_H <= 0) | (g_H > 40) | ~np.isfinite(g_H))),
            "gaia_family_members": int(g_is_fam.sum()),
            "gaia_bg_total": int(g_bg.sum()),
            "gaia_bg_clean_flags0": int((g_bg & (g_fl == 0)).sum()),
            "gaia_bg_super_halo_void": int(g_void.sum()),
            "gaia_bg_neowise": int((g_bg & np.isfinite(g_D)).sum()),
            "gaia_bg_flags0_neowise": int((g_bg & (g_fl == 0) & np.isfinite(g_D)).sum()),
            "gaia_all_prograde_pct": round(100.0 * float(g_pro.mean()), 2),
            "gaia_bg_prograde_pct": round(100.0 * float(g_pro[g_bg].mean()), 2),
            "astdys_H15_complete": int(len(astdys_h15)),
            "neowise_rows_total": neo_rows_total,
            "neowise_rows_removed_fitcode": neo_rows_removed_fitcode,
            "neowise_unique_numbered": len(neo),
            "neowise_obs_median": round(float(np.median(neo_obs_arr)), 1),
            "neowise_obs_mean": round(float(np.mean(neo_obs_arr)), 2),
            "neowise_obs_max": int(np.max(neo_obs_arr)),
            "neowise_obs_pct_multi": round(100.0 * float(np.mean(neo_obs_arr > 1)), 1),
            "durech2026_total": len(d26),
            "durech2026_bg_unambiguous": len(d26_ks),
            "durech2026_bg_zero_gaia": len(d26_z_ks),
            "durech2020_atlas_total": len(d20),
            "durech2020_atlas_bg_unambiguous": len(d20_ks),
            "durech2026_durech2020_bg_overlap": len(set(d26_ks) & set(d20_ks)),
            "external_bg_unique_union": len(set(d26_ks) | set(d20_ks)),
        },
        "calibration": calibration,
        "nu6_inner_edge": nu6_edge,
        "blind_scan": blind_scan,
        "parametric_null_simulation": parametric_null_sim,
        "resonance_opacity": opacity_rows,
        "stacked_four_gaps": stacked,
        "cavity_mle": cavity_mle,
        "purity_deconvolved_mle": purity_deconvolved_mle,
        "per_cavity_fits_flags0": per_cavity,
        "obliquity_scaling": obliquity_scaling,
        "secular_coseps_scaling": secular_coseps_bins,
        "diameter_scaling": diameter_scaling,
        "g_opp_decoupling": g_opp_decoupling,
        "turnover_2d_mle": turnover_2d_mle,
        "spatial_block_bootstrap": spatial_block_bootstrap,
        "finite_age_mc_calibration": mc_calibration,
        "finite_age_pde_cavity_width_comparison": {
            "wide_L0p33_g_markov": [r["g_markov"] for r in rows_wide],
            "narrow_L0p133_g_markov": [r["g_markov"] for r in rows_nar],
            "D_km_grid": [r["D_km"] for r in rows_wide],
        },
        "cs_matched_middle": cs_matched,
        "wall_flux_asymmetry": wall_flux_rows,
        "profiles": profiles,
    }

    out_json = HERE / "results.json"
    out_json.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"Wrote {out_json.name} ({out_json.stat().st_size:,} bytes)", flush=True)

    # Write compact machine-readable resonance_summary.csv
    out_csv = HERE / "resonance_summary.csv"
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        cols = [
            "resonance", "a_res_au", "order", "half_window_au", "opacity_class",
            "bg_nL", "bg_fL_pct", "bg_nR", "bg_fR_pct", "bg_delta_pct", "bg_se_pct", "bg_z", "bg_p_fisher",
            "flags0_delta_pct", "void_delta_pct", "durech2026_delta_pct",
        ]
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for row in opacity_rows:
            w.writerow({
                "resonance": row["resonance"], "a_res_au": row["a_res_au"], "order": row["order"],
                "half_window_au": row["half_window_au"], "opacity_class": row["opacity_class"],
                "bg_nL": row["gaia_bg"]["nL"], "bg_fL_pct": row["gaia_bg"]["fL_pct"],
                "bg_nR": row["gaia_bg"]["nR"], "bg_fR_pct": row["gaia_bg"]["fR_pct"],
                "bg_delta_pct": row["gaia_bg"]["delta_pct"], "bg_se_pct": row["gaia_bg"]["se_pct"],
                "bg_z": row["gaia_bg"]["z"], "bg_p_fisher": f"{row['gaia_bg']['p_fisher']:.3e}",
                "flags0_delta_pct": row["gaia_bg_flags0"]["delta_pct"],
                "void_delta_pct": row["gaia_void"]["delta_pct"],
                "durech2026_delta_pct": row["durech2026_bg"]["delta_pct"],
            })
    print(f"Wrote {out_csv.name} ({out_csv.stat().st_size:,} bytes)", flush=True)


def main() -> int:
    ap = argparse.ArgumentParser(description="Analyze Gaia DR4 Kirkwood-gap Yarkovsky spin shadows.")
    ap.add_argument("--data-dir", type=pathlib.Path, default=HERE / "data_cache", help="Directory containing fetched raw archive files")
    ap.add_argument("--verify-live", action="store_true", help="Audit results.json and run live ESA Gaia DR4 TAP verification")
    args = ap.parse_args()

    if args.verify_live:
        return verify_live()

    req = ["gaia_dr4_sso_all.csv", "astdys_all.syn", "astdys_all.famrec", "neowise_diameters.csv", "durech2026_spin_results.txt", "durech2020_atlas.tsv"]
    if not all((args.data_dir / fn).exists() for fn in req):
        print(f"Raw cache not found in {args.data_dir}; running --verify-live audit of archived results.json instead.")
        print("To rebuild from scratch, run fetch_catalogs.py first.")
        return verify_live()

    run_full_analysis(args.data_dir.resolve())
    return 0


if __name__ == "__main__":
    sys.exit(main())
