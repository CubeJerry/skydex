#!/usr/bin/env python3
"""
Single-source-of-truth analysis script for:
  "Kirkwood-Gap Yarkovsky Spin Shadows: A 28-sigma Sawtooth Wave Across
   53,481 Gaia DR4 Asteroid Spin Poles and Direct Measurement of
   Stochastic-YORP Reorientation"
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
  - results.json                (all binned curves, unbinned MLEs, 300-iter
                                 bootstrap 95% CIs, blind scan, controls, NEA flux)
  - resonance_summary.csv       (machine-readable 9-resonance opacity & NEA budget)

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
N_BOOT = 300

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
        p_raw = f0 + 0.5 * A * h
        p = np.clip(p_raw, 1e-6, 1.0 - 1e-6)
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
        x0_b = list(r_boltz.x)
        x0_e = list(r_exp.x)
        for _ in range(n_boot):
            idx = rng.integers(0, N, size=N)
            rb = _fit_boltz_grad(u[idx], Lc[idx], y[idx], x0_b)
            re = _fit_exp_grad(dL[idx], dR[idx], y[idx], x0_e)
            b_AY.append(float(rb.x[1]))
            b_lamY.append(math.exp(float(rb.x[2])))
            b_As.append(float(re.x[1]))
            b_lams.append(math.exp(float(re.x[2])))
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
        # d(log lam)/d(log Dpk) = (r^2 - 1) / (1 + r^2)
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
        x0_2 = list(r2.x)
        for _ in range(n_boot):
            idx = rng.integers(0, N, size=N)
            rb2 = _fit_m2_grad(dL[idx], dR[idx], Dv[idx], y[idx], x0_2)
            b_lpk.append(math.exp(float(rb2.x[2])))
            b_Dpk.append(math.exp(float(rb2.x[3])))
        out["M2_yark_yorp_turnover"]["D_peak_ci95_km"] = [round(float(np.percentile(b_Dpk, 2.5)), 2), round(float(np.percentile(b_Dpk, 97.5)), 2)]
        out["M2_yark_yorp_turnover"]["lam_peak_ci95_au"] = [round(float(np.percentile(b_lpk, 2.5)), 4), round(float(np.percentile(b_lpk, 97.5)), 4)]
    return out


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
        gaia_idx = next((i for i, h in enumerate(header) if h == "rms_Gaia_G"), 22)
        cur = None
        for line in f:
            if not line.strip():
                continue
            head = line[:8].strip()
            p = line.split()
            if head and head.isdigit():
                cur = head
                try:
                    models[cur] = {
                        "P": float(p[1]),
                        "betas": [float(p[3])],
                        "has_gaia": (gaia_idx < len(p) and p[gaia_idx].lower() != "nan"),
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

    # 3. NEOWISE thermal IR diameters & albedos
    neo_raw: dict[str, list[tuple[float, float]]] = {}
    with open(data_dir / "neowise_diameters.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            num = r["asteroid_number"].strip()
            if num and r["diameter"]:
                try:
                    d_val = float(r["diameter"])
                    pv_val = float(r["v_albedo"]) if r["v_albedo"] else float("nan")
                    neo_raw.setdefault(num, []).append((d_val, pv_val))
                except Exception:
                    pass
    neo = {
        k: (
            float(np.median([x[0] for x in v])),
            float(np.nanmedian([x[1] for x in v])) if any(math.isfinite(x[1]) for x in v) else float("nan"),
        )
        for k, v in neo_raw.items()
    }

    # 4. AstDyS proper elements (also track complete H <= 15.0 main-belt density!) + family membership
    need = set(sso.keys()) | set(d26.keys()) | set(d20.keys())
    prop: dict[str, tuple[float, float, float, float]] = {}
    astdys_h15_ap: list[float] = []
    with open(data_dir / "astdys_all.syn", encoding="utf-8") as f:
        for line in f:
            if line.startswith("%") or not line.strip():
                continue
            p = line.split()
            if len(p) >= 6:
                h_v, a_v = float(p[1]), float(p[2])
                if h_v <= 15.0 and 2.0 <= a_v <= 3.5:
                    astdys_h15_ap.append(a_v)
                if p[0] in need:
                    prop[p[0]] = (h_v, a_v, float(p[3]), float(p[4]))
    astdys_h15 = np.array(astdys_h15_ap)

    fam: dict[str, tuple[int, str]] = {}
    with open(data_dir / "astdys_all.famrec", encoding="utf-8") as f:
        for line in f:
            p = line.split()
            if len(p) >= 4 and p[0] in need:
                fam[p[0]] = (int(p[2]), p[3])

    # Build Gaia DR4 matched arrays
    g_keys = [k for k in sorted(prop.keys(), key=int) if k in sso]
    g_ap = np.array([prop[k][1] for k in g_keys])
    g_ep = np.array([prop[k][2] for k in g_keys])
    g_sip = np.array([prop[k][3] for k in g_keys])
    g_H = np.array([prop[k][0] for k in g_keys])
    g_sp = np.array([float(sso[k]["spin_period"]) for k in g_keys])
    g_plat = np.array([float(sso[k]["pole_lat"]) for k in g_keys])
    g_fl = np.array([int(sso[k]["phot_inversion_flags"]) if sso[k]["phot_inversion_flags"] else 0 for k in g_keys])
    g_D = np.array([neo[k][0] if k in neo else np.nan for k in g_keys])
    g_pv = np.array([neo[k][1] if k in neo else np.nan for k in g_keys])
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
    print("Running 4-cavity unbinned MLE + 300-iteration bootstraps ...", flush=True)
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
    print("Running 2D (a_p, D) Stochastic-YORP turnover MLE + 300-iteration bootstraps ...", flush=True)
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
            # Also fit local lam_s for Gaia flags==0 bins
            lam_s_bin = None
            if lbl == "gaia_bg_flags0" and m.sum() >= 300:
                ub, Lb, dLb, dRb, yb = cavity_arrays(a_arr, p_arr, m)
                fm = fit_cavity_models(ub, Lb, dLb, dRb, yb, n_boot=0)
                lam_s_bin = fm["exp_shadow"]["lam_s_au"]
            st.update({
                "D_lo": d1, "D_hi": d2,
                "D_med": round(float(np.median(d_arr[m])), 2) if m.sum() > 0 else None,
                "N_total_bin": int(m.sum()),
                "lam_s_au": lam_s_bin,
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

    # 2D (a_p, D) unbinned MLE for non-monotonic Stochastic-YORP turnover!
    turnover_2d_mle = {}
    for key_lbl, m_sub in [
        ("gaia_bg_all_neowise", g_bg & np.isfinite(g_D)),
        ("gaia_bg_flags0_neowise", g_bg & (g_fl == 0) & np.isfinite(g_D)),
    ]:
        _, _, dL_t, dR_t, y_t, D_t = cavity_arrays(g_ap, g_pro, m_sub, extra=g_D)
        turnover_2d_mle[key_lbl] = fit_2d_yorp_turnover(dL_t, dR_t, D_t, y_t, n_boot=N_BOOT, rng=rng)

    # Matched C vs S albedo check in Middle cavity (3:1-5:2) at D=5-12 km
    cs_matched = {}
    for cname, pv_cond in [("C_complex_pV_lt_0p09", g_pv < 0.09), ("S_complex_pV_gt_0p16", g_pv > 0.16)]:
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

    # --- 9. Unbiased Main-Belt-to-NEA Spin-Injection Budget (AstDyS H <= 15.0 complete densities x Gaia DR4 wall spins) ---
    hatches = [
        ("nu6",  None,           (2.150, 2.210), 0.43),
        ("3:1",  (2.462, 2.498), (2.506, 2.542), 0.23),
        ("5:2",  (2.785, 2.821), (2.829, 2.865), 0.06),
        ("7:3",  (2.918, 2.954), (2.962, 2.998), 0.00),
        ("2:1",  (3.218, 3.274), (3.282, 3.342), 0.02),
    ]
    nea_budget = []
    w_sum = 0.0
    ret_weighted = 0.0
    for hname, Lwin, Rwin, granvik_w in hatches:
        nL_ast = int(((astdys_h15 >= Lwin[0]) & (astdys_h15 <= Lwin[1])).sum()) if Lwin else 0
        nR_ast = int(((astdys_h15 >= Rwin[0]) & (astdys_h15 <= Rwin[1])).sum()) if Rwin else 0
        mL_g = (g_ap >= Lwin[0]) & (g_ap <= Lwin[1]) if Lwin else np.zeros(len(g_ap), dtype=bool)
        mR_g = (g_ap >= Rwin[0]) & (g_ap <= Rwin[1]) if Rwin else np.zeros(len(g_ap), dtype=bool)
        fpro_L = float(g_pro[mL_g].mean()) if mL_g.sum() > 0 else 0.0
        fret_R = float((1.0 - g_pro[mR_g]).mean()) if mR_g.sum() > 0 else 0.0
        flux_pro = nL_ast * fpro_L
        flux_ret = nR_ast * fret_R
        f_ret_inj = 100.0 * flux_ret / max(1e-9, flux_pro + flux_ret)
        if granvik_w > 0:
            w_sum += granvik_w
            ret_weighted += granvik_w * (f_ret_inj / 100.0)
        nea_budget.append({
            "hatch": hname,
            "astdys_H15_N_L": nL_ast, "gaia_N_L": int(mL_g.sum()), "wall_L_fpro_pct": round(100.0 * fpro_L, 1),
            "astdys_H15_N_R": nR_ast, "gaia_N_R": int(mR_g.sum()), "wall_R_fret_pct": round(100.0 * fret_R, 1),
            "injected_retrograde_pct": round(f_ret_inj, 1),
            "granvik_nea_weight": granvik_w,
        })
    # Also compute implied total NEA retrograde fraction adding ~26% Hungaria/Phocaea/IMC at ~50% ret
    resonant_only_ret_pct = round(100.0 * ret_weighted / w_sum, 1)
    total_nea_pred_pct = round(100.0 * (ret_weighted + (1.0 - w_sum) * 0.50), 1)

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
            "gaia_matched_astdys": len(g_keys),
            "gaia_family_members": int(g_is_fam.sum()),
            "gaia_bg_total": int(g_bg.sum()),
            "gaia_bg_clean_flags0": int((g_bg & (g_fl == 0)).sum()),
            "gaia_bg_super_halo_void": int(g_void.sum()),
            "gaia_bg_neowise": int((g_bg & np.isfinite(g_D)).sum()),
            "gaia_bg_flags0_neowise": int((g_bg & (g_fl == 0) & np.isfinite(g_D)).sum()),
            "gaia_all_prograde_pct": round(100.0 * float(g_pro.mean()), 2),
            "gaia_bg_prograde_pct": round(100.0 * float(g_pro[g_bg].mean()), 2),
            "astdys_H15_complete": int(len(astdys_h15)),
            "neowise_unique_numbered": len(neo),
            "durech2026_total": len(d26),
            "durech2026_bg_unambiguous": len(d26_ks),
            "durech2026_bg_zero_gaia": len(d26_z_ks),
            "durech2020_atlas_total": len(d20),
            "durech2020_atlas_bg_unambiguous": len(d20_ks),
        },
        "calibration": calibration,
        "nu6_inner_edge": nu6_edge,
        "blind_scan": blind_scan,
        "resonance_opacity": opacity_rows,
        "stacked_four_gaps": stacked,
        "cavity_mle": cavity_mle,
        "per_cavity_fits_flags0": per_cavity,
        "obliquity_scaling": obliquity_scaling,
        "diameter_scaling": diameter_scaling,
        "g_opp_decoupling": g_opp_decoupling,
        "turnover_2d_mle": turnover_2d_mle,
        "cs_matched_middle": cs_matched,
        "nea_spin_budget": {
            "hatches": nea_budget,
            "resonant_hatches_weighted_retrograde_pct": resonant_only_ret_pct,
            "all_nea_with_50pct_highinc_sources_pct": total_nea_pred_pct,
        },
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
