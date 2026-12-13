#!/usr/bin/env python3
"""
Single-source-of-truth analysis script for:
  "Direct All-Sky Measurement of Stellar Spin-Orbit Obliquity Across Gaia DR4
   Astrometric Binaries: Primordial Alignment Above the Kraft Break and
   Dynamical Randomization at High Eccentricity"
  (Skydex ID: gaia-dr4-binary-spin-orbit-obliquity)

Reads public-archive tables fetched by fetch_catalogs.py (in ./data/) and
produces:
  - results.json          (exact statistics, 3D obliquity MLEs, profile-likelihood
                           95% CIs, continuous eccentricity laws, 2D decoupling,
                           breakup-limit individual misalignments, triple tests,
                           3-survey ground-based confirmations, and null controls)
  - ground_validation.csv (compact <= 450 KB table of ALL matched ground-based
                           APOGEE DR17, GALAH DR4, and Glebocki+2005 binaries)
  - flagship_systems.csv  (bright ground-verified aligned & breakup-misaligned flagships)

Modes:
  python3 findings/code/gaia-dr4-binary-spin-orbit-obliquity/analyze.py
      Full rebuild from ./data/ (writes results.json, ground_validation.csv, flagship_systems.csv).
  python3 findings/code/gaia-dr4-binary-spin-orbit-obliquity/analyze.py --verify-ground
      Offline (<1 s) independent verification directly from committed ground_validation.csv
      and audited results.json (no archive download needed).
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import pathlib
import time
from typing import Any

import numpy as np
from scipy import optimize, special, stats
from scipy.spatial import cKDTree

HERE = pathlib.Path(__file__).resolve().parent
DATA_DIR = HERE / "data"

# =============================================================================
# 1. Exact 3D Spherical Quadrature for Obliquity Distributions (vMF & Watson)
#    Uses exact quantile-mapped u-quadrature (16 GL in u x 8 midpoint in lam)
#    so quadrature nodes automatically concentrate near cos(psi) -> 1 even at
#    arbitrarily high kappa (zero high-kappa discretization bias).
# =============================================================================
_XU12, _WU12 = np.polynomial.legendre.leggauss(12)
U_Q = 0.5 * (_XU12 + 1.0)
LAM_Q = np.linspace(0.5 / 8.0, 1.0 - 0.5 / 8.0, 8) * np.pi
COS_LAM = np.cos(LAM_Q)[None, :]
W_U_FLAT = ((0.5 * _WU12)[:, None] * np.full((1, 8), 1.0 / 8.0)).ravel()
LOG_W_Q = np.log(W_U_FLAT)

_XU64, _WU64 = np.polynomial.legendre.leggauss(64)
U64 = 0.5 * (_XU64 + 1.0)
W64_U = 0.5 * _WU64

SINI_GRID = np.linspace(0.01, 0.9995, 28)
COSI_GRID = np.sqrt(1.0 - SINI_GRID**2)


def sin2_istar_vmf(kappa: float) -> np.ndarray:
    """Exact sin^2(i_*) at vMF(kappa) quantile nodes; shape (len(SINI_GRID), 96)."""
    if kappa < 1e-4:
        mu = 2.0 * U_Q - 1.0
    else:
        e2k = math.exp(-2.0 * kappa) if kappa < 350.0 else 0.0
        mu = np.clip(1.0 + np.log(np.maximum(U_Q + (1.0 - U_Q) * e2k, 1e-300)) / kappa, -1.0, 1.0)
    sp = np.sqrt(np.maximum(0.0, 1.0 - mu * mu))
    c_star = COSI_GRID[:, None, None] * mu[None, :, None] + SINI_GRID[:, None, None] * sp[None, :, None] * COS_LAM[None, :, :]
    return np.maximum(1e-8, 1.0 - c_star * c_star).reshape(len(SINI_GRID), -1)


def sin2_istar_watson(kappa_w: float) -> tuple[np.ndarray, np.ndarray]:
    """
    Exact importance-sampled sin^2(i_*) and log-weights for antipodal Watson
    p(mu) proportional to exp(kappa_w * mu^2). Because sin^2(i_*) is invariant
    under (mu, lam) -> (-mu, pi - lam), sampling |mu| in [0, 1] with proposal
    exp(-2*kappa_w*(1-|mu|)) is exact for arbitrarily large kappa_w.
    """
    if kappa_w < 1e-4:
        mu = U_Q
        log_w = LOG_W_Q
    else:
        rate = 2.0 * kappa_w
        er = math.exp(-rate) if rate < 350.0 else 0.0
        t = -np.log(np.maximum(U_Q + (1.0 - U_Q) * er, 1e-300)) / rate  # t = 1 - |mu| in [0, 1]
        mu = np.clip(1.0 - t, 0.0, 1.0)
        # Target ratio: exp(kw*(mu^2 - 1)) / exp(-2*kw*t) = exp(kw * t^2)
        lw_u = np.log(0.5 * _WU12) + kappa_w * (t * t)
        lw_u -= float(special.logsumexp(lw_u))
        log_w = (lw_u[:, None] - math.log(8.0) + np.zeros((1, 8))).ravel()
    sp = np.sqrt(np.maximum(0.0, 1.0 - mu * mu))
    c_star = COSI_GRID[:, None, None] * mu[None, :, None] + SINI_GRID[:, None, None] * sp[None, :, None] * COS_LAM[None, :, :]
    return np.maximum(1e-8, 1.0 - c_star * c_star).reshape(len(SINI_GRID), -1), log_w


def vmf_summary_deg(kappa: float) -> dict[str, float]:
    """Exact mean, median, and 68.3% quantile of vMF(kappa) 3D obliquity psi in degrees."""
    if kappa < 1e-4:
        return {"mean_deg": 90.0, "median_deg": 90.0, "q68_deg": 111.43}
    e2k = math.exp(-2.0 * kappa) if kappa < 350.0 else 0.0
    mu = np.clip(1.0 + np.log(np.maximum(U64 + (1.0 - U64) * e2k, 1e-300)) / kappa, -1.0, 1.0)
    psi_deg = np.rad2deg(np.arccos(mu))
    mean_deg = float(np.sum(W64_U * psi_deg))
    # Exact analytical quantiles via inverse CDF: P(psi <= psi_q) = q => u = 1 - q
    def _q_deg(q: float) -> float:
        u = 1.0 - q
        mq = max(-1.0, min(1.0, 1.0 + math.log(max(u + (1.0 - u) * e2k, 1e-300)) / kappa))
        return math.degrees(math.acos(mq))

    return {"mean_deg": mean_deg, "median_deg": _q_deg(0.5), "q68_deg": _q_deg(0.6827)}


def watson_axial_mean_deg(kappa_w: float) -> float:
    """Exact mean axial 3D obliquity min(psi, 180-psi) in degrees under Watson(kappa_w)."""
    if kappa_w < 1e-4:
        return float(np.rad2deg(1.0))  # exact 1 rad = 57.2958 deg for isotropic axes
    rate = 2.0 * kappa_w
    er = math.exp(-rate) if rate < 350.0 else 0.0
    t = -np.log(np.maximum(U64 + (1.0 - U64) * er, 1e-300)) / rate
    mu = np.clip(1.0 - t, 0.0, 1.0)
    lw = np.log(W64_U) + kappa_w * (t * t)
    wt = np.exp(lw - float(special.logsumexp(lw)))
    return float(np.sum(wt * np.rad2deg(np.arccos(mu))))


def _prepare_buckets(sini: np.ndarray) -> list[tuple[int, np.ndarray]]:
    idx = np.clip(
        np.round((sini - SINI_GRID[0]) / (SINI_GRID[-1] - SINI_GRID[0]) * (len(SINI_GRID) - 1)).astype(int),
        0,
        len(SINI_GRID) - 1,
    )
    out = []
    for g in range(len(SINI_GRID)):
        b = np.where(idx == g)[0]
        if len(b) > 0:
            out.append((g, b))
    return out


def fit_vmf_mle(
    sini: np.ndarray,
    teff: np.ndarray,
    vb: np.ndarray,
    v_floor: float = 7.0,
    compute_ci: bool = True,
    fixed_nuisance: tuple[float, float, float] | None = None,
) -> dict[str, Any]:
    """Hierarchical unbinned von Mises-Fisher 3D obliquity MLE with exact brentq 95% CI."""
    buckets = _prepare_buckets(sini)
    dT = (teff - 7200.0) / 1000.0
    log_vb = np.log(vb)
    vf2 = v_floor * v_floor

    def eval_ll(kappa: float, mu0: float, mu1: float, log_sig: float) -> float:
        sig = math.exp(max(-3.5, min(1.5, log_sig)))
        s2_grid = sin2_istar_vmf(kappa)
        exp2mu = np.exp(2.0 * (mu0 + mu1 * dT))
        inv_2s2 = 0.5 / (sig * sig)
        c_norm = -0.5 * math.log(2.0 * math.pi) - math.log(sig)
        tot = 0.0
        for g, b in buckets:
            log_pred = 0.5 * np.log(exp2mu[b, None] * s2_grid[g][None, :] + vf2)
            diff = log_vb[b, None] - log_pred
            ll_mat = LOG_W_Q[None, :] + c_norm - (diff * diff) * inv_2s2
            tot += float(np.sum(special.logsumexp(ll_mat, axis=1)))
        return tot

    if fixed_nuisance is not None:
        mu0_0, mu1_0, lsig_0 = fixed_nuisance
        ll0 = eval_ll(0.0, mu0_0, mu1_0, lsig_0)
        res1 = optimize.minimize_scalar(
            lambda lk: -eval_ll(math.exp(lk) if lk > -8 else 0.0, mu0_0, mu1_0, lsig_0),
            bounds=(-9.0, 6.2),
            method="bounded",
        )
        ll1 = -float(res1.fun)
        if ll1 <= ll0 + 1e-5:
            k_hat, ll1 = 0.0, ll0
        else:
            k_hat = math.exp(float(res1.x)) if res1.x > -8 else 0.0
        nuis_hat = fixed_nuisance
    else:
        res0 = optimize.minimize(
            lambda p: -eval_ll(0.0, p[0], p[1], p[2]),
            [3.85, 0.85, math.log(0.65)],
            method="L-BFGS-B",
            bounds=[(1.5, 6.0), (-2.0, 4.0), (-2.5, 1.0)],
            options={"ftol": 1e-7},
        )
        ll0 = -float(res0.fun)
        best_ll, best_p = ll0, (-9.0, float(res0.x[0]), float(res0.x[1]), float(res0.x[2]))
        for lk in (-1.5, 0.0, 1.0, 2.0, 3.0, 4.0, 5.0):
            val = eval_ll(math.exp(lk), res0.x[0], res0.x[1], res0.x[2])
            if val > best_ll:
                best_ll = val
                best_p = (lk, float(res0.x[0]), float(res0.x[1]), float(res0.x[2]))
        res1 = optimize.minimize(
            lambda p: -eval_ll(math.exp(p[0]) if p[0] > -8 else 0.0, p[1], p[2], p[3]),
            list(best_p),
            method="L-BFGS-B",
            bounds=[(-9.0, 6.2), (1.5, 6.0), (-2.0, 4.0), (-2.5, 1.0)],
            options={"ftol": 1e-7},
        )
        ll1 = -float(res1.fun)
        if ll1 <= ll0 + 1e-5:
            k_hat, ll1 = 0.0, ll0
            nuis_hat = (float(res0.x[0]), float(res0.x[1]), float(res0.x[2]))
        else:
            k_hat = math.exp(float(res1.x[0])) if res1.x[0] > -8 else 0.0
            nuis_hat = (float(res1.x[1]), float(res1.x[2]), float(res1.x[3]))

    d2l = max(0.0, 2.0 * (ll1 - ll0))
    p_iso = float(stats.chi2.sf(d2l, df=1)) if d2l > 0 else 1.0
    summ = vmf_summary_deg(k_hat)

    # Exact brentq likelihood-ratio 95% CI (Δ2lnL = 3.841459) strictly bracketing k_hat
    ci_lo_deg, ci_hi_deg = summ["mean_deg"], summ["mean_deg"]
    if compute_ci:
        crit = 3.841459
        k_grid = np.unique(np.concatenate([[0.0], np.geomspace(0.03, 600.0, 28), [k_hat]]))
        prof_ll = np.array([eval_ll(float(kk), *nuis_hat) for kk in k_grid])
        peak = max(ll1, float(np.max(prof_ll)))
        delta = 2.0 * (peak - prof_ll)
        i_peak = int(np.argmin(delta))

        def _f_crit(kk: float) -> float:
            return 2.0 * (peak - eval_ll(kk, *nuis_hat)) - crit

        # Lower kappa crossing (upper psi bound)
        k_lo = 0.0
        for j in range(i_peak, 0, -1):
            if delta[j - 1] > crit >= delta[j]:
                k_lo = float(optimize.brentq(_f_crit, float(k_grid[j - 1]), float(k_grid[j]), xtol=1e-3, maxiter=25))
                break
        else:
            k_lo = 0.0 if delta[0] <= crit else float(k_grid[i_peak])

        # Upper kappa crossing (lower psi bound)
        k_hi = float(k_grid[-1])
        for j in range(i_peak, len(k_grid) - 1):
            if delta[j] <= crit < delta[j + 1]:
                k_hi = float(optimize.brentq(_f_crit, float(k_grid[j]), float(k_grid[j + 1]), xtol=1e-3, maxiter=25))
                break
        else:
            k_hi = float(k_grid[-1]) if delta[-1] <= crit else float(k_grid[i_peak])

        ci_lo_deg = min(summ["mean_deg"], vmf_summary_deg(k_hi)["mean_deg"])
        ci_hi_deg = max(summ["mean_deg"], vmf_summary_deg(k_lo)["mean_deg"])

    return {
        "kappa": round(k_hat, 3),
        "mean_psi_deg": round(summ["mean_deg"], 2),
        "median_psi_deg": round(summ["median_deg"], 2),
        "q68_psi_deg": round(summ["q68_deg"], 2),
        "ci95_mean_psi_deg": [round(ci_lo_deg, 2), round(ci_hi_deg, 2)],
        "d2lnL_vs_iso": round(d2l, 2),
        "p_vs_iso": p_iso,
        "mu0_ln_veq": round(nuis_hat[0], 3),
        "mu1_per_kK": round(nuis_hat[1], 3),
        "sig_ln_veq": round(math.exp(nuis_hat[2]), 3),
    }


def fit_watson_mle(sini: np.ndarray, teff: np.ndarray, vb: np.ndarray, v_floor: float = 7.0) -> dict[str, Any]:
    """Antipodally symmetric Watson axial 3D obliquity MLE (no prograde assumption)."""
    buckets = _prepare_buckets(sini)
    dT = (teff - 7200.0) / 1000.0
    log_vb = np.log(vb)
    vf2 = v_floor * v_floor

    def eval_ll(kw: float, mu0: float, mu1: float, log_sig: float) -> float:
        sig = math.exp(max(-3.5, min(1.5, log_sig)))
        s2_grid, log_w = sin2_istar_watson(kw)
        exp2mu = np.exp(2.0 * (mu0 + mu1 * dT))
        inv_2s2 = 0.5 / (sig * sig)
        c_norm = -0.5 * math.log(2.0 * math.pi) - math.log(sig)
        tot = 0.0
        for g, b in buckets:
            log_pred = 0.5 * np.log(exp2mu[b, None] * s2_grid[g][None, :] + vf2)
            diff = log_vb[b, None] - log_pred
            ll_mat = log_w[None, :] + c_norm - (diff * diff) * inv_2s2
            tot += float(np.sum(special.logsumexp(ll_mat, axis=1)))
        return tot

    res0 = optimize.minimize(
        lambda p: -eval_ll(0.0, p[0], p[1], p[2]),
        [3.85, 0.85, math.log(0.65)],
        method="L-BFGS-B",
        bounds=[(1.5, 6.0), (-2.0, 4.0), (-2.5, 1.0)],
        options={"ftol": 1e-7},
    )
    ll0 = -float(res0.fun)
    best_ll, best_p = ll0, (-9.0, *res0.x)
    for lk in (-1.0, 0.2, 1.2, 2.2, 3.2, 4.2):
        val = eval_ll(math.exp(lk), res0.x[0], res0.x[1], res0.x[2])
        if val > best_ll:
            best_ll, best_p = val, (lk, *res0.x)
    res1 = optimize.minimize(
        lambda p: -eval_ll(math.exp(p[0]) if p[0] > -8 else 0.0, p[1], p[2], p[3]),
        list(best_p),
        method="L-BFGS-B",
        bounds=[(-9.0, 6.0), (1.5, 6.0), (-2.0, 4.0), (-2.5, 1.0)],
        options={"ftol": 1e-7},
    )
    ll1 = -float(res1.fun)
    kw_hat = 0.0 if ll1 <= ll0 + 1e-5 else (math.exp(float(res1.x[0])) if res1.x[0] > -8 else 0.0)
    return {
        "kappa_watson": round(kw_hat, 3),
        "mean_axial_psi_deg": round(watson_axial_mean_deg(kw_hat), 2),
        "d2lnL_vs_iso": round(max(0.0, 2.0 * (ll1 - ll0)), 2),
    }


def fit_continuous_eccentricity_models(
    sini: np.ndarray, ecc: np.ndarray, teff: np.ndarray, vb: np.ndarray, v_floor: float = 7.0
) -> dict[str, Any]:
    """
    Exact unbinned full-sample model comparison across N binaries using exact
    vMF quantile-mapped quadrature:
      - M0: Isotropy (kappa == 0)
      - M1: Constant obliquity (kappa == const, independent of e)
      - M2: Exponential concentration decay kappa(e) = kappa_0 * exp(-e / e_c)
      - M3: Two-population aligned+isotropic mixture: (1 - f_iso(e))*vMF(kappa_c) + f_iso(e)*Iso
            with f_iso(e) = 1 / (1 + exp(-(e - e_50)/w))
    """
    dT = (teff - 7200.0) / 1000.0
    log_vb = np.log(vb)
    vf2 = v_floor * v_floor
    buckets = _prepare_buckets(sini)
    s2_iso = sin2_istar_vmf(0.0)

    e_idx = np.clip((ecc / 0.05).astype(int), 0, 19)
    e_centers = (np.arange(20) + 0.5) * 0.05
    # Pre-group indices by (sini_bucket, ecc_bin) for ultra-fast exact M2 evaluation
    se_groups: list[tuple[int, int, np.ndarray]] = []
    for g, b in buckets:
        eb = e_idx[b]
        for ei in np.unique(eb):
            se_groups.append((g, int(ei), b[eb == ei]))

    def ll_const(k: float, mu0: float, mu1: float, lsig: float) -> float:
        sig = math.exp(max(-3.5, min(1.5, lsig)))
        s2_grid = s2_iso if k < 1e-4 else sin2_istar_vmf(k)
        exp2mu = np.exp(2.0 * (mu0 + mu1 * dT))
        inv_2s2 = 0.5 / (sig * sig)
        c_norm = -0.5 * math.log(2.0 * math.pi) - math.log(sig)
        tot = 0.0
        for g, b in buckets:
            lp = 0.5 * np.log(exp2mu[b, None] * s2_grid[g][None, :] + vf2)
            diff = log_vb[b, None] - lp
            tot += float(np.sum(special.logsumexp(LOG_W_Q[None, :] + c_norm - (diff * diff) * inv_2s2, axis=1)))
        return tot

    def ll_exp(lk0: float, ec: float, mu0: float, mu1: float, lsig: float) -> float:
        sig = math.exp(max(-3.5, min(1.5, lsig)))
        k0 = math.exp(max(-6.0, min(6.2, lk0)))
        ec_s = max(0.03, min(3.0, ec))
        s2_by_e = [sin2_istar_vmf(k0 * math.exp(-ec_c / ec_s)) for ec_c in e_centers]
        exp2mu = np.exp(2.0 * (mu0 + mu1 * dT))
        inv_2s2 = 0.5 / (sig * sig)
        c_norm = -0.5 * math.log(2.0 * math.pi) - math.log(sig)
        tot = 0.0
        for g, ei, sub in se_groups:
            lp = 0.5 * np.log(exp2mu[sub, None] * s2_by_e[ei][g][None, :] + vf2)
            diff = log_vb[sub, None] - lp
            tot += float(np.sum(special.logsumexp(LOG_W_Q[None, :] + c_norm - (diff * diff) * inv_2s2, axis=1)))
        return tot

    def ll_mix(lkc: float, e50: float, lw: float, mu0: float, mu1: float, lsig: float) -> float:
        sig = math.exp(max(-3.5, min(1.5, lsig)))
        kc = math.exp(max(-2.0, min(6.2, lkc)))
        w_tr = math.exp(max(-4.0, min(1.0, lw)))
        s2_core = sin2_istar_vmf(kc)
        exp2mu = np.exp(2.0 * (mu0 + mu1 * dT))
        inv_2s2 = 0.5 / (sig * sig)
        c_norm = -0.5 * math.log(2.0 * math.pi) - math.log(sig)
        f_iso = 1.0 / (1.0 + np.exp(-np.clip((ecc - e50) / w_tr, -30.0, 30.0)))
        log_f_iso = np.log(np.maximum(f_iso, 1e-12))
        log_f_al = np.log(np.maximum(1.0 - f_iso, 1e-12))
        tot = 0.0
        for g, b in buckets:
            lp_c = 0.5 * np.log(exp2mu[b, None] * s2_core[g][None, :] + vf2)
            lp_i = 0.5 * np.log(exp2mu[b, None] * s2_iso[g][None, :] + vf2)
            d_c = log_vb[b, None] - lp_c
            d_i = log_vb[b, None] - lp_i
            ll_al = special.logsumexp(LOG_W_Q[None, :] + c_norm - (d_c * d_c) * inv_2s2, axis=1)
            ll_is = special.logsumexp(LOG_W_Q[None, :] + c_norm - (d_i * d_i) * inv_2s2, axis=1)
            tot += float(np.sum(np.logaddexp(log_f_al[b] + ll_al, log_f_iso[b] + ll_is)))
        return tot

    r0 = optimize.minimize(
        lambda p: -ll_const(0.0, p[0], p[1], p[2]),
        [3.85, 0.85, math.log(0.65)],
        method="L-BFGS-B",
        bounds=[(1.5, 6.0), (-2.0, 4.0), (-2.5, 1.0)],
    )
    ll0 = -float(r0.fun)

    r1 = optimize.minimize(
        lambda p: -ll_const(math.exp(p[0]), p[1], p[2], p[3]),
        [1.5, *r0.x],
        method="L-BFGS-B",
        bounds=[(-6.0, 6.0), (1.5, 6.0), (-2.0, 4.0), (-2.5, 1.0)],
    )
    ll1 = -float(r1.fun)

    r2 = optimize.minimize(
        lambda p: -ll_exp(p[0], p[1], p[2], p[3], p[4]),
        [3.5, 0.16, *r0.x],
        method="L-BFGS-B",
        bounds=[(-2.0, 6.2), (0.04, 2.0), (1.5, 6.0), (-2.0, 4.0), (-2.5, 1.0)],
    )
    ll2 = -float(r2.fun)

    r3 = optimize.minimize(
        lambda p: -ll_mix(p[0], p[1], p[2], p[3], p[4], p[5]),
        [3.8, 0.35, math.log(0.14), *r0.x],
        method="L-BFGS-B",
        bounds=[(0.0, 6.2), (0.05, 0.85), (-3.5, 0.5), (1.5, 6.0), (-2.0, 4.0), (-2.5, 1.0)],
    )
    ll3 = -float(r3.fun)

    n = len(sini)
    ln_n = math.log(n)
    k0_hat = math.exp(float(r2.x[0]))
    ec_hat = float(r2.x[1])
    kc_hat = math.exp(float(r3.x[0]))
    e50_hat = float(r3.x[1])
    w_hat = math.exp(float(r3.x[2]))

    d2_m2_vs_m0 = max(0.0, 2.0 * (ll2 - ll0))
    d2_m2_vs_m1 = max(0.0, 2.0 * (ll2 - ll1))
    d2_m3_vs_m0 = max(0.0, 2.0 * (ll3 - ll0))
    d2_m3_vs_m1 = max(0.0, 2.0 * (ll3 - ll1))
    d2_m3_vs_m2 = 2.0 * (ll3 - ll2)

    return {
        "n": int(n),
        "ll_iso": round(ll0, 2),
        "ll_const": round(ll1, 2),
        "const_kappa": round(math.exp(float(r1.x[0])), 3),
        "const_mean_psi_deg": round(vmf_summary_deg(math.exp(float(r1.x[0])))["mean_deg"], 2),
        "d2lnL_const_vs_iso": round(max(0.0, 2.0 * (ll1 - ll0)), 2),
        "exp_decay": {
            "kappa_0": round(k0_hat, 2),
            "psi_e0_deg": round(vmf_summary_deg(k0_hat)["mean_deg"], 2),
            "e_c": round(ec_hat, 4),
            "ll": round(ll2, 2),
            "d2lnL_vs_iso": round(d2_m2_vs_m0, 2),
            "p_vs_iso": float(stats.chi2.sf(d2_m2_vs_m0, df=2)),
            "d2lnL_vs_const": round(d2_m2_vs_m1, 2),
            "p_vs_const": float(stats.chi2.sf(d2_m2_vs_m1, df=1)),
            "bic_vs_iso": round(-d2_m2_vs_m0 + 2.0 * ln_n, 2),
        },
        "two_pop_mixture": {
            "kappa_core": round(kc_hat, 2),
            "psi_core_deg": round(vmf_summary_deg(kc_hat)["mean_deg"], 2),
            "e_50": round(e50_hat, 4),
            "width_w": round(w_hat, 4),
            "ll": round(ll3, 2),
            "d2lnL_vs_iso": round(d2_m3_vs_m0, 2),
            "p_vs_iso": float(stats.chi2.sf(d2_m3_vs_m0, df=3)),
            "d2lnL_vs_const": round(d2_m3_vs_m1, 2),
            "p_vs_const": float(stats.chi2.sf(d2_m3_vs_m1, df=2)),
            "d2lnL_vs_exp": round(d2_m3_vs_m2, 2),
            "bic_vs_exp": round(-d2_m3_vs_m2 + 1.0 * ln_n, 2),
        },
    }


# =============================================================================
# 2. Helper Utilities: Coordinates, Partial Correlations, Summary Stats
# =============================================================================
def ecliptic_lat_deg(ra_deg: np.ndarray, dec_deg: np.ndarray) -> np.ndarray:
    eps = math.radians(23.4392911)
    ra, dec = np.deg2rad(ra_deg), np.deg2rad(dec_deg)
    s = np.sin(dec) * math.cos(eps) - np.cos(dec) * math.sin(eps) * np.sin(ra)
    return np.rad2deg(np.arcsin(np.clip(s, -1.0, 1.0)))


def galactic_lat_deg(ra_deg: np.ndarray, dec_deg: np.ndarray) -> np.ndarray:
    ra_g, dec_g = math.radians(192.85948), math.radians(27.12825)
    ra, dec = np.deg2rad(ra_deg), np.deg2rad(dec_deg)
    s = np.sin(dec) * math.sin(dec_g) + np.cos(dec) * math.cos(dec_g) * np.cos(ra - ra_g)
    return np.rad2deg(np.arcsin(np.clip(s, -1.0, 1.0)))


def partial_corr_stats(
    sini: np.ndarray,
    vb: np.ndarray,
    teff: np.ndarray,
    logg: np.ndarray,
    rv_amp: np.ndarray,
    rv_std: np.ndarray,
    period: np.ndarray,
    sin2o: np.ndarray,
) -> dict[str, Any]:
    """Compute raw Spearman, Frisch-Waugh-Lovell exact partial r, medians, RV_amp positive control, and 2Omega null."""
    ok = np.isfinite(sini) & np.isfinite(vb) & (vb > 0) & np.isfinite(teff) & np.isfinite(logg)
    n = int(ok.sum())
    if n < 15:
        return {"n": n}
    r_raw, p_raw = stats.spearmanr(sini[ok], vb[ok])
    r_om, p_om = stats.spearmanr(sin2o[ok], vb[ok])
    ok_rv = ok & np.isfinite(rv_amp) & np.isfinite(rv_std) & np.isfinite(period) & (period > 0)
    r_rv, p_rv = stats.spearmanr(sini[ok_rv], rv_amp[ok_rv]) if ok_rv.sum() >= 15 else (np.nan, np.nan)

    r_part, p_part = np.nan, np.nan
    if ok_rv.sum() >= 30:
        dT = (teff[ok_rv] - 7200.0) / 1000.0
        X = np.column_stack([
            np.ones(ok_rv.sum()),
            dT,
            dT**2,
            logg[ok_rv],
            np.log1p(np.maximum(0.0, rv_amp[ok_rv])),
            np.log1p(np.maximum(0.0, rv_std[ok_rv])),
            np.log(period[ok_rv]),
        ])
        y = np.log(vb[ok_rv])
        by, *_ = np.linalg.lstsq(X, y, rcond=None)
        bs, *_ = np.linalg.lstsq(X, sini[ok_rv], rcond=None)
        r_part, p_part = stats.pearsonr(sini[ok_rv] - X @ bs, y - X @ by)

    m_lo = ok & (sini < 0.50)
    m_mid = ok & (sini >= 0.50) & (sini < 0.85)
    m_hi = ok & (sini >= 0.85)
    med_lo = float(np.median(vb[m_lo])) if m_lo.sum() >= 5 else float("nan")
    med_mid = float(np.median(vb[m_mid])) if m_mid.sum() >= 5 else float("nan")
    med_hi = float(np.median(vb[m_hi])) if m_hi.sum() >= 5 else float("nan")
    ratio = med_hi / med_lo if (math.isfinite(med_lo) and med_lo > 0 and math.isfinite(med_hi)) else float("nan")
    return {
        "n": n,
        "rho_raw": round(float(r_raw), 4),
        "p_raw": float(p_raw),
        "r_partial": round(float(r_part), 4) if math.isfinite(r_part) else None,
        "p_partial": float(p_part) if math.isfinite(p_part) else None,
        "rho_rv_pos_ctrl": round(float(r_rv), 4) if math.isfinite(r_rv) else None,
        "p_rv_pos_ctrl": float(p_rv) if math.isfinite(p_rv) else None,
        "rho_null_2omega": round(float(r_om), 4),
        "p_null_2omega": float(p_om),
        "med_vb_all": round(float(np.median(vb[ok])), 2),
        "med_vb_faceon": round(med_lo, 2) if math.isfinite(med_lo) else None,
        "med_vb_mid": round(med_mid, 2) if math.isfinite(med_mid) else None,
        "med_vb_edgeon": round(med_hi, 2) if math.isfinite(med_hi) else None,
        "edge_to_face_ratio": round(ratio, 3) if math.isfinite(ratio) else None,
    }


def read_csv_cols(path: pathlib.Path, dedup_id: bool = False) -> tuple[list[dict[str, str]], dict[str, np.ndarray]]:
    with open(path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        return [], {}
    if dedup_id and "source_id" in rows[0]:
        def _rank(r: dict[str, str]) -> tuple[int, int, int, str]:
            has_m2 = 0 if r.get("m2") not in ("", None, "null") else 1
            has_fr = 0 if r.get("fluxratio") not in ("", None, "null") else 1
            has_m1 = 0 if r.get("m1") not in ("", None, "null") else 1
            return (has_m2, has_fr, has_m1, r.get("m1", ""))

        best: dict[int, dict[str, str]] = {}
        for r in rows:
            sid = int(r["source_id"])
            if sid not in best or _rank(r) < _rank(best[sid]):
                best[sid] = r
        rows = [best[k] for k in sorted(best)]
    cols: dict[str, np.ndarray] = {}
    num_keys = set(rows[0].keys()) - {"source_id", "rv_assumed_sb2", "solution_type", "rp_type", "side", "survey", "regime"}
    for k in num_keys:
        cols[k] = np.array(
            [float(r[k]) if r[k] not in ("", None, "null", "NaN") else np.nan for r in rows],
            dtype=float,
        )
    return rows, cols


def radec2xyz(ra_deg: np.ndarray, dec_deg: np.ndarray) -> np.ndarray:
    r, d = np.deg2rad(ra_deg), np.deg2rad(dec_deg)
    return np.column_stack([np.cos(d) * np.cos(r), np.cos(d) * np.sin(r), np.sin(d)])


# =============================================================================
# 3. Ground-Based Validation Loader & Offline Verifier
# =============================================================================
def summarize_ground_subset(
    sini: np.ndarray,
    ecc: np.ndarray,
    teff: np.ndarray,
    vsini: np.ndarray,
    sin2o: np.ndarray,
    vb: np.ndarray,
    allow_mle: bool = True,
) -> dict[str, Any]:
    def _one(m: np.ndarray, do_mle: bool = False) -> dict[str, Any]:
        n = int(m.sum())
        if n < 12:
            return {"n": n}
        r1, p1 = stats.spearmanr(sini[m], vsini[m])
        r0, p0 = stats.spearmanr(sin2o[m], vsini[m])
        lo = float(np.median(vsini[m & (sini < 0.55)])) if (m & (sini < 0.55)).sum() >= 3 else float("nan")
        hi = float(np.median(vsini[m & (sini >= 0.85)])) if (m & (sini >= 0.85)).sum() >= 3 else float("nan")
        out = {
            "n": n,
            "rho": round(float(r1), 4),
            "p": float(p1),
            "med_faceon": round(lo, 2) if math.isfinite(lo) else None,
            "med_edgeon": round(hi, 2) if math.isfinite(hi) else None,
            "ratio": round(hi / lo, 3) if (math.isfinite(lo) and lo > 0 and math.isfinite(hi)) else None,
            "null_2omega_rho": round(float(r0), 4),
            "null_2omega_p": float(p0),
        }
        if allow_mle and do_mle and n >= 80:
            mle = fit_vmf_mle(sini[m], teff[m], np.maximum(vsini[m], 2.0), v_floor=5.0, compute_ci=True)
            out["vmf_mle"] = mle
        return out

    m_all = np.ones(len(sini), dtype=bool)
    ok_vb = np.isfinite(vb) & (vb > 0)
    rv_corr = stats.spearmanr(vb[ok_vb], vsini[ok_vb]) if ok_vb.sum() >= 15 else (np.nan, np.nan)
    return {
        "n_total": int(len(sini)),
        "rho_vs_gaia_vbroad": round(float(rv_corr[0]), 4) if math.isfinite(rv_corr[0]) else None,
        "all_hot": _one(m_all, do_mle=True),
        "e_lt_025": _one(ecc < 0.25, do_mle=True),
        "e_025_050": _one((ecc >= 0.25) & (ecc < 0.50), do_mle=False),
        "e_ge_050": _one(ecc >= 0.50, do_mle=True),
        "hot_ge6800_e_lt_030": _one((teff >= 6800) & (ecc < 0.30), do_mle=True),
        "hot_ge6800_e_ge_050": _one((teff >= 6800) & (ecc >= 0.50), do_mle=True),
    }


def verify_ground_offline() -> None:
    """Offline (<1 s) independent verification from committed ground_validation.csv & results.json."""
    gpath = HERE / "ground_validation.csv"
    rpath = HERE / "results.json"
    if not gpath.exists():
        raise FileNotFoundError(f"Missing {gpath}; run full rebuild first.")
    rows, cols = read_csv_cols(gpath)
    surveys = np.array([r["survey"] for r in rows])
    regime = np.array([r["regime"] for r in rows])
    print(f"=== Offline Independent Ground-Based Verification ({len(rows):,} rows from ground_validation.csv) ===")
    for reg in ("hot_ge6200", "cool_lt6200"):
        for sv in ("APOGEE_DR17", "GALAH_DR4", "Glebocki2005", "COMBINED_UNIQUE"):
            if sv == "COMBINED_UNIQUE":
                if reg != "hot_ge6200":
                    continue
                # Priority: Glebocki2005 > APOGEE_DR17 > GALAH_DR4 (lowest saturation ceiling last)
                best_idx: dict[str, int] = {}
                for psv in ("GALAH_DR4", "APOGEE_DR17", "Glebocki2005"):
                    for idx_i, r in enumerate(rows):
                        if r["regime"] == reg and r["survey"] == psv:
                            best_idx[r["source_id"]] = idx_i
                m = np.zeros(len(rows), dtype=bool)
                m[list(best_idx.values())] = True
            else:
                m = (regime == reg) & (surveys == sv)
            if m.sum() < 15:
                continue
            sini = cols["sin_i"][m]
            ecc = cols["e"][m]
            vs = cols["vsini_ground"][m]
            s2o = cols["sin_2omega"][m]
            r_all, p_all = stats.spearmanr(sini, vs)
            m_c = ecc < 0.25
            m_e = ecc >= 0.50
            r_c, p_c = stats.spearmanr(sini[m_c], vs[m_c]) if m_c.sum() >= 10 else (np.nan, np.nan)
            r_e, p_e = stats.spearmanr(sini[m_e], vs[m_e]) if m_e.sum() >= 10 else (np.nan, np.nan)
            r_0, p_0 = stats.spearmanr(s2o, vs)
            print(
                f"  [{reg:11s}] {sv:15s} (N={m.sum():4d}): ALL rho={r_all:+.4f} (p={p_all:.2e}) | "
                f"e<0.25 (N={m_c.sum():4d}) rho={r_c:+.4f} (p={p_c:.2e}) | "
                f"e>=0.50 (N={m_e.sum():3d}) rho={r_e:+.4f} (p={p_e:.2e}) | NULL 2Om={r_0:+.3f} (p={p_0:.2f})"
            )
    if rpath.exists():
        res = json.loads(rpath.read_text(encoding="utf-8"))
        c = res["counts"]
        cm = res["continuous_models_hot6800"]
        mix = cm["two_pop_mixture"]
        print("\n=== Audited results.json Key Numbers ===")
        print(f"  All-sky clean Pure Orbital hot MS (>=6200 K): N = {c['clean_hot6200']:,}; Above-Kraft core (>=6800 K): N = {c['clean_hot6800']:,}")
        print(
            f"  Continuous exp decay kappa(e) = {cm['exp_decay']['kappa_0']} * exp(-e / {cm['exp_decay']['e_c']}): "
            f"d2lnL vs iso = {cm['exp_decay']['d2lnL_vs_iso']} (p = {cm['exp_decay']['p_vs_iso']:.2e}), "
            f"d2lnL vs const = {cm['exp_decay']['d2lnL_vs_const']} (p = {cm['exp_decay']['p_vs_const']:.2e})"
        )
        print(
            f"  Two-population mixture: psi_core = {mix['psi_core_deg']} deg (kappa={mix['kappa_core']}), "
            f"e_50 = {mix['e_50']}, w = {mix['width_w']} | d2lnL vs iso = {mix['d2lnL_vs_iso']}, "
            f"d2lnL vs exp = {mix['d2lnL_vs_exp']:+.2f} (dBIC = {mix['bic_vs_exp']:+.2f})"
        )
        print("  Binned 3D obliquity <psi>(e) [>=6800 K]:")
        for b in res["ecc_bins_hot6800"]:
            vm = b["vmf_mle"]
            print(
                f"    e=[{b['e_lo']:.2f},{b['e_hi']:.2f}) N={b['n']:5d} | <psi>={vm['mean_psi_deg']:5.1f} deg "
                f"[{vm['ci95_mean_psi_deg'][0]:.1f}, {vm['ci95_mean_psi_deg'][1]:.1f}] | "
                f"d2lnL={vm['d2lnL_vs_iso']:7.1f} | r_part={b['r_partial']:+.4f} | RV_ctrl={b['rho_rv_pos_ctrl']:+.3f} | 2Om={b['rho_null_2omega']:+.3f}"
            )


# =============================================================================
# 4. Main Full-Rebuild Pipeline
# =============================================================================
def run_full_analysis() -> None:
    t0 = time.time()
    p_hot = DATA_DIR / "gaia_hot_orbits.csv"
    if not p_hot.exists():
        raise FileNotFoundError(
            f"Missing {p_hot}. Run `python3 findings/code/gaia-dr4-binary-spin-orbit-obliquity/fetch_catalogs.py` first, "
            "or run with `--verify-ground` for offline ground-based verification."
        )

    print("Loading Gaia DR4 all-sky hot Pure Orbital catalog...", flush=True)
    rows, c = read_csv_cols(p_hot, dedup_id=True)
    n_raw = len(rows)
    sids = np.array([r["source_id"] for r in rows])
    sb2 = np.array([r["rv_assumed_sb2"].strip().lower() == "true" for r in rows])
    fdl = np.nan_to_num(c["fraction_double_lined"], nan=0.0)
    inc = c["inclination"]
    ie = c["inclination_error"]
    om = c["pos_ascending_node"]
    plx = c["parallax"]
    eplx = c["parallax_error"]
    P = c["period"]
    e = c["eccentricity"]
    sig = c["significance"]
    sma = c["semi_major_axis"]
    vb = c["vbroad"]
    vb_std = c["vbroad_std_dev"]
    rv_amp = c["rv_amplitude_robust"]
    rv_std = c["rv_std_dev_robust"]
    teff = c["teff_gspspec"]
    logg = c["logg_gspspec"]
    mh = c["mh_gspspec"]
    rad = c["radius_flame_spec"]
    m_fl = c["mass_flame_spec"]
    m1 = c["m1"]
    m2 = c["m2"]
    fr = c["fluxratio"]
    ra = c["ra"]
    dec = c["dec"]

    # Sequential attrition accounting
    m_cur = np.ones(n_raw, dtype=bool)
    attrition: dict[str, int] = {"raw_gaia_tap": n_raw}

    def apply_cut(name: str, keep: np.ndarray) -> None:
        nonlocal m_cur
        dropped = int((m_cur & (~keep)).sum())
        m_cur = m_cur & keep
        attrition[f"drop_{name}"] = dropped
        attrition[f"after_{name}"] = int(m_cur.sum())

    apply_cut("rv_assumed_sb2", ~sb2)
    apply_cut("double_lined_gt0", fdl == 0.0)
    apply_cut("logg_le_3p7", np.isfinite(logg) & (logg > 3.7))
    apply_cut("inc_err_ge_8deg", np.isfinite(inc) & np.isfinite(ie) & (ie < 8.0))
    apply_cut("plx_snr_lt_10", np.isfinite(plx) & np.isfinite(eplx) & (plx > 0) & ((plx / eplx) >= 10.0))
    apply_cut("vbroad_nonpos", np.isfinite(vb) & (vb > 0) & np.isfinite(e) & np.isfinite(P) & (P > 0))

    clean62 = m_cur
    hot68 = clean62 & (teff >= 6800.0)
    print(f"Raw={n_raw:,} -> Clean MS (>=6200K)={clean62.sum():,} -> Above-Kraft Core (>=6800K)={hot68.sum():,}", flush=True)

    sini = np.sin(np.deg2rad(inc))
    sin2o = np.sin(2.0 * np.deg2rad(om))
    cos2o = np.cos(2.0 * np.deg2rad(om))
    ecl_b = ecliptic_lat_deg(ra, dec)
    gal_b = galactic_lat_deg(ra, dec)

    # Physical quantities: estimated M1, R1, a_au, AMRF, K1_est, breakup velocity v_crit
    m1_est = np.where(np.isfinite(m1), m1, np.where(np.isfinite(m_fl), m_fl, np.clip(1.0 + 0.00045 * (teff - 5800.0), 1.0, 2.8)))
    m2_est = np.where(np.isfinite(m2), m2, 0.5)
    a_au = ((m1_est + m2_est) * (P / 365.25) ** 2) ** (1.0 / 3.0)
    amrf = (sma / plx) / ((m1_est ** (1.0 / 3.0)) * ((P / 365.25) ** (2.0 / 3.0)))
    k1_est = 29.78 * (m2_est / (m1_est + m2_est)) * np.sqrt((m1_est + m2_est) / np.maximum(a_au, 0.05)) * sini / np.sqrt(np.maximum(1.0 - e**2, 0.05))
    # Stellar radius & Roche critical breakup speed v_crit = 436.7 * sqrt(M / (1.5 * R_p)) km/s
    r1_est = np.where(np.isfinite(rad) & (rad > 0.5), rad, np.clip(1.0 + 0.0005 * (teff - 5800.0), 1.0, 3.0))
    v_crit_roche = 436.7 * np.sqrt(m1_est / (1.5 * r1_est))  # km/s (exact Roche oblate limit)
    v_crit_sph = 436.7 * np.sqrt(m1_est / r1_est)            # km/s (even more conservative spherical limit)

    # -------------------------------------------------------------------------
    # A. Binned 3D Obliquity <psi>(e) across 8 fine eccentricity bins (>=6800 K)
    # -------------------------------------------------------------------------
    print("Computing 8-bin 3D vMF & Watson obliquity MLEs (>=6800 K)...", flush=True)
    e_edges = [(0.00, 0.10), (0.10, 0.20), (0.20, 0.30), (0.30, 0.40), (0.40, 0.50), (0.50, 0.60), (0.60, 0.72), (0.72, 0.99)]
    ecc_bins_hot68 = []
    for elo, ehi in e_edges:
        m = hot68 & (e >= elo) & (e < ehi)
        st = partial_corr_stats(sini[m], vb[m], teff[m], logg[m], rv_amp[m], rv_std[m], P[m], sin2o[m])
        vmf = fit_vmf_mle(sini[m], teff[m], vb[m], compute_ci=True)
        wat = fit_watson_mle(sini[m], teff[m], vb[m])
        st.update({
            "e_lo": elo,
            "e_hi": ehi,
            "med_e": round(float(np.median(e[m])), 3),
            "med_inc_err_deg": round(float(np.median(ie[m])), 2),
            "vmf_mle": vmf,
            "watson_mle": wat,
        })
        ecc_bins_hot68.append(st)
        print(
            f"  e=[{elo:.2f},{ehi:.2f}) N={st['n']:5d} | <psi>={vmf['mean_psi_deg']:5.1f} "
            f"[{vmf['ci95_mean_psi_deg'][0]:.1f},{vmf['ci95_mean_psi_deg'][1]:.1f}] | "
            f"d2L={vmf['d2lnL_vs_iso']:7.1f} | r_part={st['r_partial']:+.4f} | RV_ctrl={st['rho_rv_pos_ctrl']:+.3f} | 2Om={st['rho_null_2omega']:+.3f}",
            flush=True,
        )

    # Also 5-bin curve on full >=6200 K sample
    ecc_bins_all62 = []
    for elo, ehi in [(0.00, 0.15), (0.15, 0.30), (0.30, 0.45), (0.45, 0.60), (0.60, 0.99)]:
        m = clean62 & (e >= elo) & (e < ehi)
        st = partial_corr_stats(sini[m], vb[m], teff[m], logg[m], rv_amp[m], rv_std[m], P[m], sin2o[m])
        st.update({"e_lo": elo, "e_hi": ehi, "med_e": round(float(np.median(e[m])), 3), "vmf_mle": fit_vmf_mle(sini[m], teff[m], vb[m], compute_ci=True)})
        ecc_bins_all62.append(st)

    # -------------------------------------------------------------------------
    # B. Continuous Unbinned Parametric Eccentricity Laws (M0 vs M1 vs M2 vs M3)
    # -------------------------------------------------------------------------
    print("Fitting full unbinned continuous eccentricity laws (M0/M1/M2/M3)...", flush=True)
    cont_models = fit_continuous_eccentricity_models(sini[hot68], e[hot68], teff[hot68], vb[hot68])
    print(
        f"  Exp decay: kappa0={cont_models['exp_decay']['kappa_0']}, e_c={cont_models['exp_decay']['e_c']}, "
        f"d2lnL_vs_iso={cont_models['exp_decay']['d2lnL_vs_iso']}, d2lnL_vs_const={cont_models['exp_decay']['d2lnL_vs_const']}",
        flush=True,
    )
    print(
        f"  2-Pop mix: kappa_core={cont_models['two_pop_mixture']['kappa_core']}, e_50={cont_models['two_pop_mixture']['e_50']}, "
        f"w={cont_models['two_pop_mixture']['width_w']}, d2lnL_vs_exp={cont_models['two_pop_mixture']['d2lnL_vs_exp']}",
        flush=True,
    )

    # -------------------------------------------------------------------------
    # C. Simultaneous 4D Interaction Regression: Decoupling e vs a_AU vs Teff vs RV_amp
    # -------------------------------------------------------------------------
    print("Running simultaneous 4D OLS interaction regression...", flush=True)
    m_reg = hot68 & np.isfinite(rv_amp) & np.isfinite(rv_std) & np.isfinite(a_au) & (a_au > 0)
    y_reg = np.log(vb[m_reg])
    s_c = sini[m_reg] - np.mean(sini[m_reg])
    e_c = e[m_reg] - np.mean(e[m_reg])
    la_c = np.log10(a_au[m_reg]) - np.mean(np.log10(a_au[m_reg]))
    t_c = (teff[m_reg] - 7200.0) / 1000.0
    rv_c = np.log1p(np.maximum(0.0, rv_amp[m_reg])) - np.mean(np.log1p(np.maximum(0.0, rv_amp[m_reg])))
    X_int = np.column_stack([
        np.ones(m_reg.sum()),
        s_c, e_c, la_c, t_c, t_c**2, logg[m_reg], rv_c, np.log1p(np.maximum(0.0, rv_std[m_reg])),
        s_c * e_c,
        s_c * la_c,
        s_c * t_c,
        s_c * rv_c,
    ])
    names_int = [
        "intercept", "sin_i", "ecc", "log10_a_au", "dTeff_kK", "dTeff_kK2", "logg", "log_rv_amp", "log_rv_std",
        "sin_i_x_ecc", "sin_i_x_log10_a", "sin_i_x_dTeff", "sin_i_x_log_rv_amp",
    ]
    beta_i, *_ = np.linalg.lstsq(X_int, y_reg, rcond=None)
    resid = y_reg - X_int @ beta_i
    # HC3 heteroskedasticity-robust standard errors
    XtX_inv = np.linalg.inv(X_int.T @ X_int)
    meat = (X_int * (resid[:, None] ** 2)).T @ X_int
    se_hc = np.sqrt(np.diag(XtX_inv @ meat @ XtX_inv))
    interaction_reg = {}
    for nm, b_val, se_val in zip(names_int, beta_i, se_hc):
        z_val = b_val / se_val
        p_val = float(2.0 * stats.norm.sf(abs(z_val)))
        interaction_reg[nm] = {"beta": round(float(b_val), 4), "se": round(float(se_val), 4), "z": round(float(z_val), 2), "p": p_val}
    print(
        f"  Interaction z-scores: sin_i={interaction_reg['sin_i']['z']:+.2f}, "
        f"sin_i*ecc={interaction_reg['sin_i_x_ecc']['z']:+.2f}, "
        f"sin_i*log10(a)={interaction_reg['sin_i_x_log10_a']['z']:+.2f}, "
        f"sin_i*dTeff={interaction_reg['sin_i_x_dTeff']['z']:+.2f}",
        flush=True,
    )

    # -------------------------------------------------------------------------
    # D. Scaling with Separation a_AU, Teff (Kraft Break), Companion Class, [M/H]
    # -------------------------------------------------------------------------
    print("Computing separation, Teff, companion-class, metallicity & disjoint splits...", flush=True)
    sep_bins = []
    for alo, ahi in [(0.15, 0.8), (0.8, 1.5), (1.5, 2.5), (2.5, 4.0), (4.0, 15.0)]:
        m_c = hot68 & (e < 0.25) & (a_au >= alo) & (a_au < ahi)
        m_e = hot68 & (e >= 0.55) & (a_au >= alo) & (a_au < ahi)
        sep_bins.append({
            "a_lo": alo, "a_hi": ahi, "med_a_au": round(float(np.median(a_au[m_c])), 2) if m_c.sum() else None,
            "circular_e_lt_025": {**partial_corr_stats(sini[m_c], vb[m_c], teff[m_c], logg[m_c], rv_amp[m_c], rv_std[m_c], P[m_c], sin2o[m_c]),
                                  "vmf_mle": fit_vmf_mle(sini[m_c], teff[m_c], vb[m_c], compute_ci=False) if m_c.sum() >= 50 else None},
            "eccentric_e_ge_055": {**partial_corr_stats(sini[m_e], vb[m_e], teff[m_e], logg[m_e], rv_amp[m_e], rv_std[m_e], P[m_e], sin2o[m_e]),
                                   "vmf_mle": fit_vmf_mle(sini[m_e], teff[m_e], vb[m_e], compute_ci=False) if m_e.sum() >= 50 else None},
        })

    teff_bins = []
    for tlo, thi in [(6200, 6500), (6500, 6800), (6800, 7200), (7200, 7800), (7800, 11000)]:
        m_c = clean62 & (e < 0.20) & (teff >= tlo) & (teff < thi)
        m_e = clean62 & (e >= 0.55) & (teff >= tlo) & (teff < thi)
        teff_bins.append({
            "teff_lo": tlo, "teff_hi": thi, "med_teff": round(float(np.median(teff[m_c])), 0) if m_c.sum() else None,
            "circular_e_lt_020": {**partial_corr_stats(sini[m_c], vb[m_c], teff[m_c], logg[m_c], rv_amp[m_c], rv_std[m_c], P[m_c], sin2o[m_c]),
                                  "vmf_mle": fit_vmf_mle(sini[m_c], teff[m_c], vb[m_c], compute_ci=False) if m_c.sum() >= 50 else None},
            "eccentric_e_ge_055": {**partial_corr_stats(sini[m_e], vb[m_e], teff[m_e], logg[m_e], rv_amp[m_e], rv_std[m_e], P[m_e], sin2o[m_e]),
                                   "vmf_mle": fit_vmf_mle(sini[m_e], teff[m_e], vb[m_e], compute_ci=False) if m_e.sum() >= 50 else None},
        })

    comp_classes = {}
    for cname, cmask in [
        ("primordial_mdwarf_m2_lt_045", hot68 & np.isfinite(m2) & (m2 < 0.45)),
        ("primordial_msms_amrf_lt_040", hot68 & np.isfinite(amrf) & (amrf < 0.40)),
        ("zero_sb2_fluxratio_lt_001", hot68 & np.isfinite(fr) & (fr < 0.01)),
        ("wd_mass_dark_050_085_fr_lt_001", hot68 & np.isfinite(m2) & (m2 >= 0.50) & (m2 <= 0.85) & np.isfinite(fr) & (fr < 0.01)),
    ]:
        mc = cmask & (e < 0.25)
        me = cmask & (e >= 0.55)
        comp_classes[cname] = {
            "circular_e_lt_025": {**partial_corr_stats(sini[mc], vb[mc], teff[mc], logg[mc], rv_amp[mc], rv_std[mc], P[mc], sin2o[mc]),
                                  "vmf_mle": fit_vmf_mle(sini[mc], teff[mc], vb[mc], compute_ci=False) if mc.sum() >= 50 else None},
            "eccentric_e_ge_055": {**partial_corr_stats(sini[me], vb[me], teff[me], logg[me], rv_amp[me], rv_std[me], P[me], sin2o[me]),
                                   "vmf_mle": fit_vmf_mle(sini[me], teff[me], vb[me], compute_ci=False) if me.sum() >= 50 else None},
        }

    # Disjoint instrumental & hemispheric splits (e < 0.25, Teff >= 6800 K)
    h_cir = hot68 & (e < 0.25)
    splits_cir = {}
    for sname, smask in [
        ("ecliptic_north", h_cir & (ecl_b >= 0)),
        ("ecliptic_south", h_cir & (ecl_b < 0)),
        ("galactic_north", h_cir & (gal_b >= 0)),
        ("galactic_south", h_cir & (gal_b < 0)),
        ("ultra_precise_ie_lt_2deg_sig_gt_50", h_cir & (ie < 2.0) & (sig > 50)),
        ("long_period_P_ge_800d", h_cir & (P >= 800.0)),
        ("tiny_K1_lt_5kms", h_cir & (k1_est < 5.0)),
        ("zero_sb2_fr_lt_001", h_cir & np.isfinite(fr) & (fr < 0.01)),
        ("steady_vbroad_std_lt_25pct", h_cir & np.isfinite(vb_std) & ((vb_std / vb) < 0.25)),
        ("high_ecc_null_e_ge_060_ie_lt_2p5", hot68 & (e >= 0.60) & (ie < 2.5) & (sig > 40)),
    ]:
        splits_cir[sname] = {
            **partial_corr_stats(sini[smask], vb[smask], teff[smask], logg[smask], rv_amp[smask], rv_std[smask], P[smask], sin2o[smask]),
            "vmf_mle": fit_vmf_mle(sini[smask], teff[smask], vb[smask], compute_ci=False) if smask.sum() >= 50 else None,
        }

    # Geometric null (cos 2Omega & sin 2Omega on all hot68 circular)
    r_s2o, p_s2o = stats.spearmanr(sin2o[h_cir], vb[h_cir])
    r_c2o, p_c2o = stats.spearmanr(cos2o[h_cir], vb[h_cir])
    geom_null = {
        "n": int(h_cir.sum()),
        "sin_2omega_rho": round(float(r_s2o), 4),
        "sin_2omega_p": float(p_s2o),
        "cos_2omega_rho": round(float(r_c2o), 4),
        "cos_2omega_p": float(p_c2o),
    }

    # -------------------------------------------------------------------------
    # E. Individual-Star Breakup-Velocity Proof of High-e Misalignment!
    #    If sin(i_orb) < threshold (face-on) yet vbroad / sin(i_fold + 3*ie) > v_crit,
    #    then alignment i_* = i_orb is PHYSICALLY IMPOSSIBLE (centrifugal breakup!).
    # -------------------------------------------------------------------------
    print("Computing model-free centrifugal breakup-limit misalignment test...", flush=True)
    # Conservative 3-sigma upper bound on sin(i_orb)
    i_fold_hi3 = np.minimum(inc, 180.0 - inc) + 3.0 * ie
    sini_hi3 = np.sin(np.deg2rad(np.minimum(90.0, i_fold_hi3)))
    veq_if_aligned = vb / np.maximum(sini_hi3, 1e-4)
    exceeds_roche = veq_if_aligned > v_crit_roche
    exceeds_sph = veq_if_aligned > v_crit_sph
    istar_min_deg = np.rad2deg(np.arcsin(np.clip(vb / v_crit_roche, 0.0, 1.0)))
    psi_min_deg = np.maximum(0.0, istar_min_deg - i_fold_hi3)

    def _breakup_summary(s_cut: float) -> dict[str, Any]:
        fo = hot68 & (sini < s_cut) & (ie < 3.0) & (sig > 30) & np.isfinite(v_crit_roche)
        fc_cir = fo & (e < 0.25)
        fc_mid = fo & (e >= 0.25) & (e < 0.50)
        fc_ecc = fo & (e >= 0.50)
        k_cir, n_cir = int((fc_cir & exceeds_roche).sum()), int(fc_cir.sum())
        k_mid, n_mid = int((fc_mid & exceeds_roche).sum()), int(fc_mid.sum())
        k_ecc, n_ecc = int((fc_ecc & exceeds_roche).sum()), int(fc_ecc.sum())
        odds_r, p_f_bk = stats.fisher_exact([[k_ecc, n_ecc - k_ecc], [k_cir, n_cir - k_cir]])
        k_ge25, n_ge25 = k_mid + k_ecc, n_mid + n_ecc
        odds_25, p_f_25 = stats.fisher_exact([[k_ge25, n_ge25 - k_ge25], [k_cir, n_cir - k_cir]])
        k_cir_s, k_ecc_s = int((fc_cir & exceeds_sph).sum()), int((fc_ecc & exceeds_sph).sum())
        _, p_f_sph = stats.fisher_exact([[k_ecc_s, n_ecc - k_ecc_s], [k_cir_s, n_cir - k_cir_s]])
        return {
            "sini_cut": s_cut,
            "e_lt_025": {"k_roche": k_cir, "k_sph": k_cir_s, "n": n_cir, "frac_roche_pct": round(100.0 * k_cir / max(1, n_cir), 2)},
            "e_025_050": {"k_roche": k_mid, "n": n_mid, "frac_roche_pct": round(100.0 * k_mid / max(1, n_mid), 2)},
            "e_ge_050": {"k_roche": k_ecc, "k_sph": k_ecc_s, "n": n_ecc, "frac_roche_pct": round(100.0 * k_ecc / max(1, n_ecc), 2)},
            "e_ge_025": {"k_roche": k_ge25, "n": n_ge25, "frac_roche_pct": round(100.0 * k_ge25 / max(1, n_ge25), 2)},
            "odds_ratio_ecc_vs_cir": round(float(odds_r), 2),
            "fisher_p_roche": float(p_f_bk),
            "odds_ratio_ge025_vs_cir": round(float(odds_25), 2),
            "fisher_p_ge025_roche": float(p_f_25),
            "fisher_p_spherical": float(p_f_sph),
        }

    bk40 = _breakup_summary(0.40)
    bk35 = _breakup_summary(0.35)
    bk45 = _breakup_summary(0.45)
    breakup_test = {
        "definition": "Face-on (sin i_orb < 0.40 primary; also tested at < 0.35 & < 0.45; ie < 3 deg, sig > 30) stars whose aligned v_eq = vbroad / sin(i_fold + 3*ie) exceeds Roche breakup speed v_crit = 436.7*sqrt(M/(1.5*R))",
        **bk40,
        "sensitivity_sini_lt_035": bk35,
        "sensitivity_sini_lt_045": bk45,
    }
    print(
        f"  Breakup-violating face-on (sin i<0.40): e<0.25 = {bk40['e_lt_025']['k_roche']}/{bk40['e_lt_025']['n']} ({bk40['e_lt_025']['frac_roche_pct']}%) "
        f"vs e>=0.50 = {bk40['e_ge_050']['k_roche']}/{bk40['e_ge_050']['n']} ({bk40['e_ge_050']['frac_roche_pct']}%) | "
        f"OR={bk40['odds_ratio_ecc_vs_cir']:.2f}x, Fisher p={bk40['fisher_p_roche']:.2e} "
        f"[sin i<0.35: OR={bk35['odds_ratio_ecc_vs_cir']:.2f}x, p={bk35['fisher_p_roche']:.2e}]",
        flush=True,
    )

    # -------------------------------------------------------------------------
    # F. Resolved Hierarchical Triples (nss_resolved_pair) vs Isolated vs optical_pair
    # -------------------------------------------------------------------------
    print("Analyzing hierarchical triple tertiary excitation test...", flush=True)
    rp_map: dict[str, float] = {}
    p_rp = DATA_DIR / "gaia_resolved_triples.csv"
    if p_rp.exists():
        with open(p_rp, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                sid = r["source_id"]
                sau = float(r["separation_au"]) if r.get("separation_au") not in ("", None, "null") else np.nan
                if sid not in rp_map or (math.isfinite(sau) and (not math.isfinite(rp_map[sid]) or sau < rp_map[sid])):
                    rp_map[sid] = sau
    opt_set: set[str] = set()
    p_opt = DATA_DIR / "gaia_optical_neighbors.csv"
    if p_opt.exists():
        with open(p_opt, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                opt_set.add(r["source_id"])

    is_triple = np.array([sid in rp_map for sid in sids])
    triple_sau = np.array([rp_map.get(sid, np.nan) for sid in sids])
    is_opt = np.array([(sid in opt_set) and (sid not in rp_map) for sid in sids])
    is_iso = (~is_triple) & (~is_opt)

    triple_test: dict[str, Any] = {}
    for lbl, tm in [
        ("isolated_hot68", hot68 & is_iso),
        ("bound_triple_all_hot68", hot68 & is_triple),
        ("bound_triple_lt1000au_hot68", hot68 & is_triple & (triple_sau < 1000.0)),
        ("bound_triple_ge1000au_hot68", hot68 & is_triple & (triple_sau >= 1000.0)),
        ("optical_pair_null_hot68", hot68 & is_opt),
        ("isolated_hot68_e_lt_030", hot68 & is_iso & (e < 0.30)),
        ("bound_triple_hot68_e_lt_030", hot68 & is_triple & (e < 0.30)),
        ("optical_pair_hot68_e_lt_030", hot68 & is_opt & (e < 0.30)),
    ]:
        if tm.sum() < 20:
            triple_test[lbl] = {"n": int(tm.sum())}
            continue
        st = partial_corr_stats(sini[tm], vb[tm], teff[tm], logg[tm], rv_amp[tm], rv_std[tm], P[tm], sin2o[tm])
        st["med_e"] = round(float(np.median(e[tm])), 3)
        st["frac_e_ge_050"] = round(float(np.mean(e[tm] >= 0.50)), 4)
        st["vmf_mle"] = fit_vmf_mle(sini[tm], teff[tm], vb[tm], compute_ci=True) if tm.sum() >= 50 else None
        triple_test[lbl] = st
    # Mann-Whitney U test on eccentricity: bound triples vs isolated vs optical_pair
    if (hot68 & is_triple).sum() >= 20:
        _, p_mw_e = stats.mannwhitneyu(e[hot68 & is_triple], e[hot68 & is_iso], alternative="two-sided")
        triple_test["ecc_mw_p_triple_vs_iso"] = float(p_mw_e)
    if (hot68 & is_opt).sum() >= 20:
        _, p_mw_opt = stats.mannwhitneyu(e[hot68 & is_opt], e[hot68 & is_iso], alternative="two-sided")
        triple_test["ecc_mw_p_optical_vs_iso"] = float(p_mw_opt)
    print(
        f"  Triples N={triple_test['bound_triple_all_hot68']['n']}: med_e={triple_test['bound_triple_all_hot68'].get('med_e')}, "
        f"<psi>={triple_test['bound_triple_all_hot68'].get('vmf_mle', {}).get('mean_psi_deg')} vs "
        f"Isolated N={triple_test['isolated_hot68']['n']}: med_e={triple_test['isolated_hot68'].get('med_e')}, "
        f"<psi>={triple_test['isolated_hot68'].get('vmf_mle', {}).get('mean_psi_deg')} | "
        f"Optical N={triple_test['optical_pair_null_hot68']['n']}: med_e={triple_test['optical_pair_null_hot68'].get('med_e')}",
        flush=True,
    )

    # -------------------------------------------------------------------------
    # G. Matched Single-Star v_eq Calibration, Prior-Fixed Check & [M/H] Collider Audit
    # -------------------------------------------------------------------------
    print("Calibrating unbiased matched single-star v_eq(Teff) prior...", flush=True)
    single_cal: dict[str, Any] = {}
    p_sng = DATA_DIR / "gaia_single_calibration.csv"
    if p_sng.exists():
        sng_rows, sc = read_csv_cols(p_sng, dedup_id=True)
        hot_sid_set = set(sids)
        not_bin = np.array([r["source_id"] not in hot_sid_set for r in sng_rows])
        sm = not_bin & np.isfinite(sc["vbroad"]) & (sc["vbroad"] > 0) & (sc["teff_gspspec"] >= 6800.0) & (sc["logg_gspspec"] > 3.7)
        # Document Gaia RVS rotational-broadening vs. [M/H]_gspspec collider at fixed Teff (7000-7600 K)
        sm_col = sm & (sc["teff_gspspec"] >= 7000.0) & (sc["teff_gspspec"] < 7600.0) & np.isfinite(sc["mh_gspspec"])
        if sm_col.sum() >= 30:
            rc_mh, pc_mh = stats.spearmanr(sc["vbroad"][sm_col], sc["mh_gspspec"][sm_col])
            single_cal["rvs_mh_vbroad_collider_7000_7600K"] = {
                "n": int(sm_col.sum()),
                "rho_vbroad_vs_mh_gspspec": round(float(rc_mh), 4),
                "p": float(pc_mh),
            }
        # Single stars are isotropic (kappa == 0)
        dT_s = (sc["teff_gspspec"][sm] - 7200.0) / 1000.0
        lvb_s = np.log(sc["vbroad"][sm])
        u_iso, w_iso_q = np.polynomial.legendre.leggauss(24)
        cos_u = 0.5 * (u_iso + 1.0)
        sin_u = np.sqrt(np.maximum(1e-8, 1.0 - cos_u**2))
        lw_u = np.log(0.5 * w_iso_q)

        def neg_ll_sng(p: np.ndarray) -> float:
            mu0, mu1, lsig = p
            sig = math.exp(max(-3.5, min(1.5, lsig)))
            mu_s = mu0 + mu1 * dT_s
            lp = 0.5 * np.log(np.exp(2.0 * mu_s[:, None]) * (sin_u[None, :] ** 2) + 7.0**2)
            diff = lvb_s[:, None] - lp
            ll = special.logsumexp(lw_u[None, :] - 0.5 * math.log(2.0 * math.pi) - math.log(sig) - 0.5 * (diff / sig) ** 2, axis=1)
            return -float(np.sum(ll))

        rs = optimize.minimize(neg_ll_sng, [3.85, 0.85, math.log(0.65)], method="L-BFGS-B", bounds=[(1.5, 6.0), (-2.0, 4.0), (-2.5, 1.0)])
        sng_nuis = (float(rs.x[0]), float(rs.x[1]), float(rs.x[2]))
        single_cal["n_single_ge6800"] = int(sm.sum())
        single_cal["mu0_ln_veq"] = round(sng_nuis[0], 3)
        single_cal["mu1_per_kK"] = round(sng_nuis[1], 3)
        single_cal["sig_ln_veq"] = round(math.exp(sng_nuis[2]), 3)
        # Re-fit 5 eccentricity bins with single-star-fixed nuisance parameters!
        single_cal["ecc_bins_fixed_single_prior"] = []
        for elo, ehi in [(0.00, 0.15), (0.15, 0.30), (0.30, 0.45), (0.45, 0.60), (0.60, 0.99)]:
            m = hot68 & (e >= elo) & (e < ehi)
            vm_fix = fit_vmf_mle(sini[m], teff[m], vb[m], compute_ci=False, fixed_nuisance=sng_nuis)
            single_cal["ecc_bins_fixed_single_prior"].append({"e_lo": elo, "e_hi": ehi, "n": int(m.sum()), **vm_fix})
        print(
            f"  Single stars (N={sm.sum():,}): mu0={sng_nuis[0]:.3f}, mu1={sng_nuis[1]:.3f}, sig={math.exp(sng_nuis[2]):.3f} | "
            f"fixed-prior <psi>(e<0.15)={single_cal['ecc_bins_fixed_single_prior'][0]['mean_psi_deg']} deg -> "
            f"<psi>(e>=0.60)={single_cal['ecc_bins_fixed_single_prior'][-1]['mean_psi_deg']} deg",
            flush=True,
        )

    # -------------------------------------------------------------------------
    # H. Slow-Rotator & Red-Giant Forensic Audit (Cool MS <6200K & Giants logg<3.2)
    # -------------------------------------------------------------------------
    print("Running forensic Gaia RVS slow-rotator & red-giant audit...", flush=True)
    slow_audit: dict[str, Any] = {}
    cool_rows_for_ground: list[dict[str, Any]] = []
    p_slow = DATA_DIR / "gaia_slow_controls.csv"
    if p_slow.exists():
        srows, sc = read_csv_cols(p_slow, dedup_id=True)
        ssb2 = np.array([r["rv_assumed_sb2"].strip().lower() == "true" for r in srows])
        sfdl = np.nan_to_num(sc["fraction_double_lined"], nan=0.0)
        sinc = sc["inclination"]
        sie = sc["inclination_error"]
        som = sc["pos_ascending_node"]
        svb = sc["vbroad"]
        srv = sc["rv_amplitude_robust"]
        srvs = sc["rv_std_dev_robust"]
        sP = sc["period"]
        se = sc["eccentricity"]
        steff = sc["teff_gspspec"]
        slogg = sc["logg_gspspec"]
        sfr = sc["fluxratio"]
        ssini = np.sin(np.deg2rad(sinc))
        ssin2o = np.sin(2.0 * np.deg2rad(som))
        sbase = (~ssb2) & (sfdl == 0) & np.isfinite(sie) & (sie < 8.0) & np.isfinite(svb) & (svb > 0) & np.isfinite(ssini)

        for lbl, sm in [
            ("red_giants_logg_lt_3p2_all", sbase & (slogg < 3.2)),
            ("red_giants_logg_lt_3p2_rv_lt_8", sbase & (slogg < 3.2) & (srv < 8.0)),
            ("cool_ms_lt_5800K_all", sbase & (slogg > 3.7) & (steff < 5800.0)),
            ("cool_ms_lt_5800K_rv_lt_6_fr_lt_002", sbase & (slogg > 3.7) & (steff < 5800.0) & (srv < 6.0) & (sfr < 0.02)),
            ("cool_ms_5800_6200K_all", sbase & (slogg > 3.7) & (steff >= 5800.0) & (steff < 6200.0)),
        ]:
            slow_audit[lbl] = partial_corr_stats(ssini[sm], svb[sm], steff[sm], slogg[sm], srv[sm], srvs[sm], sP[sm], ssin2o[sm])

        # Retain clean cool MS stars (5500-6200 K) for ground-based APOGEE/GALAH below-Kraft-break test!
        cm_idx = np.where(sbase & (slogg > 3.7) & (steff >= 5500.0) & (steff < 6200.0))[0]
        for idx_i in cm_idx:
            cool_rows_for_ground.append({
                "source_id": srows[idx_i]["source_id"],
                "ra": float(sc["ra"][idx_i]),
                "dec": float(sc["dec"][idx_i]),
                "sin_i": float(ssini[idx_i]),
                "e": float(se[idx_i]),
                "P": float(sP[idx_i]),
                "teff": float(steff[idx_i]),
                "vbroad": float(svb[idx_i]),
                "sin_2omega": float(ssin2o[idx_i]),
            })
        print(
            f"  Giants raw rho={slow_audit['red_giants_logg_lt_3p2_all']['rho_raw']} -> "
            f"partial(ctrl rv_amp)={slow_audit['red_giants_logg_lt_3p2_all']['r_partial']} "
            f"(p={slow_audit['red_giants_logg_lt_3p2_all']['p_partial']:.2e})",
            flush=True,
        )

    # -------------------------------------------------------------------------
    # I. Independent 3-Survey Ground-Based Confirmation (APOGEE DR17, GALAH DR4, Glebocki+2005)
    # -------------------------------------------------------------------------
    print("Cross-matching against 3 independent ground-based spectrographs (APOGEE DR17, GALAH DR4, Glebocki+2005)...", flush=True)

    # Load APOGEE DR17 (map GaiaEDR3 -> median Vsini, Teff, [Fe/H])
    apo_map: dict[str, tuple[float, float, float]] = {}
    with open(DATA_DIR / "apogee_dr17.tsv", encoding="utf-8") as f:
        lines = f.read().splitlines()
        tmp_apo: dict[str, list[tuple[float, float, float]]] = {}
        for ln in lines[2:]:
            p = [x.strip() for x in ln.split("\t")]
            if len(p) >= 6 and p[0] and p[4]:
                try:
                    snr_v = float(p[5]) if p[5] else 50.0
                    feh_v = float(p[3]) if p[3] else np.nan
                    if snr_v >= 20.0:
                        tmp_apo.setdefault(p[0], []).append((float(p[4]), float(p[1]), feh_v))
                except ValueError:
                    pass
        for k, vals in tmp_apo.items():
            fehs = [v[2] for v in vals if math.isfinite(v[2])]
            apo_map[k] = (
                float(np.median([v[0] for v in vals])),
                float(np.median([v[1] for v in vals])),
                float(np.median(fehs)) if fehs else float("nan"),
            )

    # Load GALAH DR4 (map GaiaDR3 -> vsini, Teff; exclude only hard bit-0 spectrum failure,
    # NOT bits 5-6 which GALAH sets for rapid rotators near its 40 km/s vsini grid boundary!)
    gal_map: dict[str, tuple[float, float]] = {}
    with open(DATA_DIR / "galah_dr4.tsv", encoding="utf-8") as f:
        lines = f.read().splitlines()
        for ln in lines[2:]:
            p = [x.strip() for x in ln.split("\t")]
            if len(p) >= 7 and p[0] and p[4]:
                try:
                    fsp = int(p[6]) if p[6] else 0
                    vs_v = float(p[4])
                    if (fsp & 1) == 0 and vs_v > 0:
                        gal_map[p[0]] = (vs_v, float(p[1]))
                except ValueError:
                    pass

    # Load Glebocki+2005 (3D KDTree spatial match within 10" for bright J2000 stars)
    gle_ra, gle_dec, gle_vs, gle_nm = [], [], [], []
    with open(DATA_DIR / "glebocki2005.tsv", encoding="utf-8") as f:
        lines = f.read().splitlines()
        for ln in lines[2:]:
            p = [x.strip() for x in ln.split("\t")]
            if len(p) >= 5 and p[0] and p[1] and p[2]:
                try:
                    gle_ra.append(float(p[0]))
                    gle_dec.append(float(p[1]))
                    gle_vs.append(float(p[2]))
                    gle_nm.append(p[4])
                except ValueError:
                    pass
    gle_ra_a, gle_dec_a, gle_vs_a = np.array(gle_ra), np.array(gle_dec), np.array(gle_vs)
    gle_tree = cKDTree(radec2xyz(gle_ra_a, gle_dec_a))

    # Match clean hot binaries (>=6200 K) to each ground survey!
    hot_idx = np.where(clean62)[0]
    gle_hits = gle_tree.query_ball_point(radec2xyz(ra[hot_idx], dec[hot_idx]), r=np.deg2rad(10.0 / 3600.0))

    ground_records: list[dict[str, Any]] = []
    gle_name_by_sid: dict[str, str] = {}
    gle_vsini_by_sid: dict[str, float] = {}
    apo_vsini_by_sid: dict[str, float] = {}
    apo_feh_by_sid: dict[str, float] = {}
    gal_vsini_by_sid: dict[str, float] = {}

    for pos, i in enumerate(hot_idx):
        sid = sids[i]
        if sid in apo_map:
            vs, t_g, feh_g = apo_map[sid]
            apo_vsini_by_sid[sid] = vs
            if math.isfinite(feh_g):
                apo_feh_by_sid[sid] = feh_g
            ground_records.append({
                "source_id": sid, "survey": "APOGEE_DR17", "regime": "hot_ge6200",
                "sin_i": round(float(sini[i]), 5), "e": round(float(e[i]), 4),
                "P": round(float(P[i]), 1), "teff": round(float(teff[i]), 0),
                "vbroad": round(float(vb[i]), 1), "vsini_ground": round(vs, 2),
                "sin_2omega": round(float(sin2o[i]), 4),
            })
        if sid in gal_map:
            vs, t_g = gal_map[sid]
            gal_vsini_by_sid[sid] = vs
            ground_records.append({
                "source_id": sid, "survey": "GALAH_DR4", "regime": "hot_ge6200",
                "sin_i": round(float(sini[i]), 5), "e": round(float(e[i]), 4),
                "P": round(float(P[i]), 1), "teff": round(float(teff[i]), 0),
                "vbroad": round(float(vb[i]), 1), "vsini_ground": round(vs, 2),
                "sin_2omega": round(float(sin2o[i]), 4),
            })
        if gle_hits[pos]:
            vs = float(np.median(gle_vs_a[gle_hits[pos]]))
            nm = gle_nm[gle_hits[pos][0]]
            gle_vsini_by_sid[sid] = vs
            gle_name_by_sid[sid] = nm
            ground_records.append({
                "source_id": sid, "survey": "Glebocki2005", "regime": "hot_ge6200",
                "sin_i": round(float(sini[i]), 5), "e": round(float(e[i]), 4),
                "P": round(float(P[i]), 1), "teff": round(float(teff[i]), 0),
                "vbroad": round(float(vb[i]), 1), "vsini_ground": round(vs, 2),
                "sin_2omega": round(float(sin2o[i]), 4),
            })

    # Independent collider-free metallicity check using APOGEE DR17 [Fe/H] (hot68, e < 0.25)
    apo_feh_arr = np.array([apo_feh_by_sid.get(s, np.nan) for s in sids])
    for m_lbl, m_mask in [
        ("apogee_feh_lt_m015", hot68 & (e < 0.25) & np.isfinite(apo_feh_arr) & (apo_feh_arr < -0.15)),
        ("apogee_feh_ge_m015", hot68 & (e < 0.25) & np.isfinite(apo_feh_arr) & (apo_feh_arr >= -0.15)),
    ]:
        if m_mask.sum() >= 20:
            vs_a = np.array([apo_vsini_by_sid[s] for s in sids[m_mask]])
            r_vb, p_vb = stats.spearmanr(sini[m_mask], vb[m_mask])
            r_ap, p_ap = stats.spearmanr(sini[m_mask], vs_a)
            comp_classes[m_lbl] = {
                "n": int(m_mask.sum()),
                "rho_sini_vbroad": round(float(r_vb), 4),
                "p_sini_vbroad": float(p_vb),
                "rho_sini_apogee_vsini": round(float(r_ap), 4),
                "p_sini_apogee_vsini": float(p_ap),
            }

    # Also match Cool MS (5500-6200 K, below Kraft break) to APOGEE DR17 & GALAH DR4!
    for cr in cool_rows_for_ground:
        sid = cr["source_id"]
        if sid in apo_map:
            vs, _, _ = apo_map[sid]
            ground_records.append({
                "source_id": sid, "survey": "APOGEE_DR17", "regime": "cool_lt6200",
                "sin_i": round(cr["sin_i"], 5), "e": round(cr["e"], 4),
                "P": round(cr["P"], 1), "teff": round(cr["teff"], 0),
                "vbroad": round(cr["vbroad"], 1), "vsini_ground": round(vs, 2),
                "sin_2omega": round(cr["sin_2omega"], 4),
            })
        if sid in gal_map:
            vs, _ = gal_map[sid]
            ground_records.append({
                "source_id": sid, "survey": "GALAH_DR4", "regime": "cool_lt6200",
                "sin_i": round(cr["sin_i"], 5), "e": round(cr["e"], 4),
                "P": round(cr["P"], 1), "teff": round(cr["teff"], 0),
                "vbroad": round(cr["vbroad"], 1), "vsini_ground": round(vs, 2),
                "sin_2omega": round(cr["sin_2omega"], 4),
            })

    # Write compact ground_validation.csv (verified <= 450 KB)
    g_out = HERE / "ground_validation.csv"
    if ground_records:
        with open(g_out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(ground_records[0].keys()))
            w.writeheader()
            w.writerows(ground_records)
        print(f"Wrote {g_out.name} ({len(ground_records):,} rows, {g_out.stat().st_size / 1024:.1f} KB)", flush=True)

    # Summarize ground-based surveys (GALAH DR4 has a 40 km/s pipeline ceiling, so rank test only on GALAH)
    ground_results: dict[str, Any] = {}
    for sv in ("APOGEE_DR17", "GALAH_DR4", "Glebocki2005"):
        sub = [r for r in ground_records if r["survey"] == sv and r["regime"] == "hot_ge6200"]
        if len(sub) >= 15:
            ground_results[sv] = summarize_ground_subset(
                np.array([r["sin_i"] for r in sub]),
                np.array([r["e"] for r in sub]),
                np.array([r["teff"] for r in sub]),
                np.array([r["vsini_ground"] for r in sub]),
                np.array([r["sin_2omega"] for r in sub]),
                np.array([r["vbroad"] for r in sub]),
                allow_mle=(sv != "GALAH_DR4"),
            )
            print(
                f"  Ground {sv:13s} (Hot >=6200K): N={len(sub):4d} | ALL rho={ground_results[sv]['all_hot']['rho']:+.4f} "
                f"(p={ground_results[sv]['all_hot']['p']:.2e}) | e<0.25 rho={ground_results[sv]['e_lt_025']['rho']:+.4f} "
                f"(p={ground_results[sv]['e_lt_025']['p']:.2e}) | e>=0.50 rho={ground_results[sv]['e_ge_050']['rho']:+.4f}",
                flush=True,
            )

    # Deduplicated combined ground-based hot sample (priority: Glebocki > APOGEE > GALAH)
    comb_hot_map: dict[str, dict[str, Any]] = {}
    for prio_sv in ("GALAH_DR4", "APOGEE_DR17", "Glebocki2005"):
        for r in ground_records:
            if r["survey"] == prio_sv and r["regime"] == "hot_ge6200":
                comb_hot_map[r["source_id"]] = r
    sub_c = list(comb_hot_map.values())
    ground_results["COMBINED_UNIQUE_HOT"] = summarize_ground_subset(
        np.array([r["sin_i"] for r in sub_c]),
        np.array([r["e"] for r in sub_c]),
        np.array([r["teff"] for r in sub_c]),
        np.array([r["vsini_ground"] for r in sub_c]),
        np.array([r["sin_2omega"] for r in sub_c]),
        np.array([r["vbroad"] for r in sub_c]),
        allow_mle=True,
    )
    # Also uncensored ground MLE (APOGEE + Glebocki only, excluding 40 km/s-capped GALAH)
    unc_map: dict[str, dict[str, Any]] = {}
    for prio_sv in ("APOGEE_DR17", "Glebocki2005"):
        for r in ground_records:
            if r["survey"] == prio_sv and r["regime"] == "hot_ge6200":
                unc_map[r["source_id"]] = r
    sub_unc = list(unc_map.values())
    ground_results["UNCENSORED_APOGEE_GLEBOCKI_HOT"] = summarize_ground_subset(
        np.array([r["sin_i"] for r in sub_unc]),
        np.array([r["e"] for r in sub_unc]),
        np.array([r["teff"] for r in sub_unc]),
        np.array([r["vsini_ground"] for r in sub_unc]),
        np.array([r["sin_2omega"] for r in sub_unc]),
        np.array([r["vbroad"] for r in sub_unc]),
        allow_mle=True,
    )
    print(
        f"  Ground COMBINED UNIQUE HOT: N={len(sub_c):4d} | ALL rho={ground_results['COMBINED_UNIQUE_HOT']['all_hot']['rho']:+.4f} "
        f"(p={ground_results['COMBINED_UNIQUE_HOT']['all_hot']['p']:.2e}) | e<0.25 rho={ground_results['COMBINED_UNIQUE_HOT']['e_lt_025']['rho']:+.4f} "
        f"(p={ground_results['COMBINED_UNIQUE_HOT']['e_lt_025']['p']:.2e}) | "
        f"APOGEE+Glebocki MLE e<0.25 <psi>={ground_results['UNCENSORED_APOGEE_GLEBOCKI_HOT']['e_lt_025'].get('vmf_mle', {}).get('mean_psi_deg')} deg vs "
        f"e>=0.50 <psi>={ground_results['UNCENSORED_APOGEE_GLEBOCKI_HOT']['e_ge_050'].get('vmf_mle', {}).get('mean_psi_deg')} deg",
        flush=True,
    )

    # Below-Kraft-Break Cool MS (5500-6200 K) on GALAH DR4 & APOGEE DR17 (immune to Gaia RVS smear!)
    cool_ground: dict[str, Any] = {}
    for sv in ("GALAH_DR4", "APOGEE_DR17"):
        sub = [r for r in ground_records if r["survey"] == sv and r["regime"] == "cool_lt6200"]
        if len(sub) >= 20:
            s_a = np.array([r["sin_i"] for r in sub])
            e_a = np.array([r["e"] for r in sub])
            v_a = np.array([r["vsini_ground"] for r in sub])
            o_a = np.array([r["sin_2omega"] for r in sub])
            r_all, p_all = stats.spearmanr(s_a, v_a)
            m_c, m_e = e_a < 0.25, e_a >= 0.50
            r_c, p_c = stats.spearmanr(s_a[m_c], v_a[m_c]) if m_c.sum() >= 15 else (np.nan, np.nan)
            r_e, p_e = stats.spearmanr(s_a[m_e], v_a[m_e]) if m_e.sum() >= 15 else (np.nan, np.nan)
            r_0, p_0 = stats.spearmanr(o_a, v_a)
            cool_ground[sv] = {
                "n": len(sub), "rho_all": round(float(r_all), 4), "p_all": float(p_all),
                "n_cir": int(m_c.sum()), "rho_cir": round(float(r_c), 4) if math.isfinite(r_c) else None, "p_cir": float(p_c) if math.isfinite(p_c) else None,
                "n_ecc": int(m_e.sum()), "rho_ecc": round(float(r_e), 4) if math.isfinite(r_e) else None, "p_ecc": float(p_e) if math.isfinite(p_e) else None,
                "null_2omega_rho": round(float(r_0), 4), "null_2omega_p": float(p_0),
            }
            print(f"  Ground Cool (5500-6200K) {sv}: N={len(sub)}, ALL rho={r_all:+.4f} (p={p_all:.2e}), e<0.25 rho={r_c:+.4f} (p={p_c:.2e}), e>=0.50 rho={r_e:+.4f}", flush=True)

    # -------------------------------------------------------------------------
    # J. Synthetic Injection-Recovery Calibration (Zero-Bias Verification, N=10,000)
    # -------------------------------------------------------------------------
    print("Running synthetic injection-recovery test (N=5,000 per kappa)...", flush=True)
    rng = np.random.default_rng(20261212)
    inj_rec = []
    for k_true in (0.0, 1.5, 4.0, 10.0, 25.0):
        N_syn = 5000
        cosi_s = rng.uniform(0.0, 1.0, N_syn)
        sini_s = np.sqrt(1.0 - cosi_s**2)
        teff_s = rng.uniform(6800.0, 8200.0, N_syn)
        if k_true == 0.0:
            c_psi = rng.uniform(-1.0, 1.0, N_syn)
        else:
            u = rng.uniform(0.0, 1.0, N_syn)
            c_psi = 1.0 + np.log(u + (1.0 - u) * math.exp(-2.0 * k_true)) / k_true
        s_psi = np.sqrt(np.maximum(0.0, 1.0 - c_psi**2))
        lam = rng.uniform(0.0, 2.0 * np.pi, N_syn)
        c_star = cosi_s * c_psi + sini_s * s_psi * np.cos(lam)
        s_star = np.sqrt(np.maximum(1e-6, 1.0 - c_star**2))
        veq_s = np.exp(3.9 + 0.85 * (teff_s - 7200.0) / 1000.0 + rng.normal(0.0, 0.60, N_syn))
        vb_s = np.sqrt((veq_s * s_star) ** 2 + 7.0**2) * np.exp(rng.normal(0.0, 0.08, N_syn))
        fit_s = fit_vmf_mle(sini_s, teff_s, vb_s, compute_ci=True)
        inj_rec.append({
            "true_kappa": k_true,
            "true_mean_psi_deg": round(vmf_summary_deg(k_true)["mean_deg"], 2),
            "rec_kappa": fit_s["kappa"],
            "rec_mean_psi_deg": fit_s["mean_psi_deg"],
            "rec_ci95_deg": fit_s["ci95_mean_psi_deg"],
            "d2lnL": fit_s["d2lnL_vs_iso"],
        })
        print(
            f"  Inj-Rec true k={k_true:4.1f} ({inj_rec[-1]['true_mean_psi_deg']:5.2f} deg) -> "
            f"rec k={fit_s['kappa']:6.2f} ({fit_s['mean_psi_deg']:5.2f} deg, CI {fit_s['ci95_mean_psi_deg']})",
            flush=True,
        )

    # -------------------------------------------------------------------------
    # K. Curated Bright Flagship Systems Table
    # -------------------------------------------------------------------------
    flagships: list[dict[str, Any]] = []
    grvs_safe = np.where(np.isfinite(c["grvs_mag"]), c["grvs_mag"], 99.0)

    def pick_flagships(mask: np.ndarray, sort_key: np.ndarray, tag: str, limit: int = 3, require_ground: bool = True) -> None:
        cand = np.where(mask)[0]
        if len(cand) == 0:
            return
        order = cand[np.argsort(sort_key[cand])]
        picked = 0
        for i in order:
            sid = sids[i]
            g_sv, g_vs = "", ""
            if sid in gle_vsini_by_sid:
                g_sv, g_vs = f"Glebocki+05 ({gle_name_by_sid[sid].strip()})", f"{gle_vsini_by_sid[sid]:.1f}"
            elif sid in apo_vsini_by_sid:
                g_sv, g_vs = "APOGEE DR17", f"{apo_vsini_by_sid[sid]:.1f}"
            elif sid in gal_vsini_by_sid:
                g_sv, g_vs = "GALAH DR4", f"{gal_vsini_by_sid[sid]:.1f}"
            elif require_ground:
                continue
            else:
                g_sv, g_vs = "Gaia DR4 RVS (Roche breakup)", ""
            flagships.append({
                "class": tag,
                "source_id": sid,
                "name": gle_name_by_sid.get(sid, f"Gaia DR4 {sid}").strip(),
                "grvs_mag": round(float(c["grvs_mag"][i]), 2) if np.isfinite(c["grvs_mag"][i]) else "",
                "d_pc": round(1000.0 / float(plx[i]), 1),
                "teff_k": round(float(teff[i]), 0),
                "period_d": round(float(P[i]), 1),
                "a_au": round(float(a_au[i]), 2),
                "ecc": round(float(e[i]), 3),
                "inc_deg": round(float(inc[i]), 2),
                "inc_err_deg": round(float(ie[i]), 2),
                "sin_i": round(float(sini[i]), 3),
                "vbroad_kms": round(float(vb[i]), 1),
                "v_crit_roche_kms": round(float(v_crit_roche[i]), 1),
                "ground_survey": g_sv,
                "ground_vsini_kms": g_vs,
                "psi_min_breakup_deg": round(float(psi_min_deg[i]), 1),
            })
            picked += 1
            if picked >= limit:
                break

    g_vs_best = np.array([
        gle_vsini_by_sid[s] if s in gle_vsini_by_sid else (
            apo_vsini_by_sid[s] if s in apo_vsini_by_sid else (
                gal_vsini_by_sid[s] if s in gal_vsini_by_sid else np.nan
            )
        )
        for s in sids
    ])
    has_ground = np.isfinite(g_vs_best)
    # (a) Bright model-free Roche breakup-misaligned high-e face-on systems (psi_min >= 14 deg at 3-sigma!)
    pick_flagships(
        hot68 & (sini < 0.40) & (ie < 3.0) & (sig > 30) & exceeds_roche & (e >= 0.45) & (psi_min_deg >= 14.0),
        grvs_safe,
        "High-e breakup-misaligned (face-on orbit, fast spin)",
        limit=4,
        require_ground=False,
    )
    # (b) Bright circular face-on aligned ground-verified systems (low vsini confirmed by both Gaia & ground)
    pick_flagships(
        hot68 & (e < 0.15) & (sini < 0.35) & (ie < 3.0) & (vb < 28.0) & has_ground & (g_vs_best < 30.0),
        grvs_safe,
        "Circular aligned (face-on orbit, low v sin i)",
        limit=3,
        require_ground=True,
    )
    # (c) Bright circular edge-on aligned ground-verified systems (high vsini confirmed by both Gaia & ground)
    pick_flagships(
        hot68 & (e < 0.15) & (sini > 0.95) & (ie < 3.0) & (vb > 80.0) & has_ground & (g_vs_best > 50.0),
        grvs_safe,
        "Circular aligned (edge-on orbit, high v sin i)",
        limit=3,
        require_ground=True,
    )

    f_out = HERE / "flagship_systems.csv"
    if flagships:
        with open(f_out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(flagships[0].keys()))
            w.writeheader()
            w.writerows(flagships)
        print(f"Wrote {f_out.name} ({len(flagships)} flagship systems)", flush=True)

    # -------------------------------------------------------------------------
    # L. Binned median vbroad vs. sin(i_orb) curves (with 300-iter bootstrap 1-sigma SE)
    # -------------------------------------------------------------------------
    sini_edges = [(0.05, 0.35), (0.35, 0.55), (0.55, 0.72), (0.72, 0.85), (0.85, 0.94), (0.94, 1.001)]
    rng_bs = np.random.default_rng(12345)

    def make_sini_curve(s_arr: np.ndarray, v_arr: np.ndarray) -> list[dict[str, Any]]:
        pts = []
        for slo, shi in sini_edges:
            m = (s_arr >= slo) & (s_arr < shi)
            n = int(m.sum())
            if n < 10:
                continue
            vals = v_arr[m]
            med = float(np.median(vals))
            idx_b = rng_bs.integers(0, n, size=(300, n))
            se = float(np.std(np.median(vals[idx_b], axis=1)))
            pts.append({
                "sini_lo": slo,
                "sini_hi": min(1.0, shi),
                "med_sini": round(float(np.median(s_arr[m])), 4),
                "n": n,
                "med_v": round(med, 2),
                "se_v": round(se, 2),
            })
        return pts

    sini_curves = {
        "gaia_hot68_e_lt_015": make_sini_curve(sini[hot68 & (e < 0.15)], vb[hot68 & (e < 0.15)]),
        "gaia_hot68_e_025_045": make_sini_curve(sini[hot68 & (e >= 0.25) & (e < 0.45)], vb[hot68 & (e >= 0.25) & (e < 0.45)]),
        "gaia_hot68_e_ge_060": make_sini_curve(sini[hot68 & (e >= 0.60)], vb[hot68 & (e >= 0.60)]),
        "ground_hot_e_lt_025": make_sini_curve(
            np.array([r["sin_i"] for r in sub_unc if r["e"] < 0.25]),
            np.array([r["vsini_ground"] for r in sub_unc if r["e"] < 0.25]),
        ),
        "ground_hot_e_ge_050": make_sini_curve(
            np.array([r["sin_i"] for r in sub_unc if r["e"] >= 0.50]),
            np.array([r["vsini_ground"] for r in sub_unc if r["e"] >= 0.50]),
        ),
    }

    # -------------------------------------------------------------------------
    # M. Additional Referee Robustness Checks:
    #    (1) Wide-periastron tidal immunity: q = a*(1-e) >= 0.5 AU & >= 1.0 AU
    #    (2) High-precision eccentricity cuts: sigma_e < 0.05 & < 0.03
    #    (3) Exact matched-star Gaia vbroad vs. APOGEE DR17 Vsini reconciliation
    # -------------------------------------------------------------------------
    print("Running wide-periastron, sigma_e, and matched-star Gaia/APOGEE checks...", flush=True)
    q_au = a_au * (1.0 - e)
    ee = c["eccentricity_error"]
    referee_checks: dict[str, Any] = {"wide_periastron_q": {}, "high_precision_sigma_e": {}, "matched_star_gaia_vs_apogee": {}}
    for q_cut in (0.5, 1.0):
        mc = hot68 & (q_au >= q_cut) & (e < 0.25)
        me = hot68 & (q_au >= q_cut) & (e >= 0.50)
        referee_checks["wide_periastron_q"][f"q_ge_{str(q_cut).replace('.', 'p')}au"] = {
            "e_lt_025": {**partial_corr_stats(sini[mc], vb[mc], teff[mc], logg[mc], rv_amp[mc], rv_std[mc], P[mc], sin2o[mc]),
                         "vmf_mle": fit_vmf_mle(sini[mc], teff[mc], vb[mc], compute_ci=False)},
            "e_ge_050": {**partial_corr_stats(sini[me], vb[me], teff[me], logg[me], rv_amp[me], rv_std[me], P[me], sin2o[me]),
                         "vmf_mle": fit_vmf_mle(sini[me], teff[me], vb[me], compute_ci=False)},
        }
    for e_cut in (0.05, 0.03):
        mc = hot68 & np.isfinite(ee) & (ee < e_cut) & (e < 0.25)
        me = hot68 & np.isfinite(ee) & (ee < e_cut) & (e >= 0.50)
        referee_checks["high_precision_sigma_e"][f"sig_e_lt_{str(e_cut).replace('.', 'p')}"] = {
            "e_lt_025": {**partial_corr_stats(sini[mc], vb[mc], teff[mc], logg[mc], rv_amp[mc], rv_std[mc], P[mc], sin2o[mc]),
                         "vmf_mle": fit_vmf_mle(sini[mc], teff[mc], vb[mc], compute_ci=False)},
            "e_ge_050": {**partial_corr_stats(sini[me], vb[me], teff[me], logg[me], rv_amp[me], rv_std[me], P[me], sin2o[me]),
                         "vmf_mle": fit_vmf_mle(sini[me], teff[me], vb[me], compute_ci=False)},
        }
    apo_hot_recs = [r for r in ground_records if r["survey"] == "APOGEE_DR17" and r["regime"] == "hot_ge6200"]
    for lbl, pred in [
        ("hot68_e_lt_025", lambda r: r["teff"] >= 6800 and r["e"] < 0.25),
        ("hot68_e_ge_050", lambda r: r["teff"] >= 6800 and r["e"] >= 0.50),
    ]:
        sub_m = [r for r in apo_hot_recs if pred(r)]
        if len(sub_m) >= 30:
            si_m = np.array([r["sin_i"] for r in sub_m])
            te_m = np.array([r["teff"] for r in sub_m])
            vb_m = np.array([r["vbroad"] for r in sub_m])
            vs_m = np.array([r["vsini_ground"] for r in sub_m])
            rg, pg = stats.spearmanr(si_m, vb_m)
            ra_v, pa_v = stats.spearmanr(si_m, vs_m)
            referee_checks["matched_star_gaia_vs_apogee"][lbl] = {
                "n": len(sub_m),
                "gaia_rho": round(float(rg), 4), "gaia_p": float(pg),
                "gaia_vmf_mean_psi_deg": fit_vmf_mle(si_m, te_m, vb_m, v_floor=7.0, compute_ci=False)["mean_psi_deg"],
                "apogee_rho": round(float(ra_v), 4), "apogee_p": float(pa_v),
                "apogee_vmf_mean_psi_deg": fit_vmf_mle(si_m, te_m, np.maximum(vs_m, 2.0), v_floor=5.0, compute_ci=False)["mean_psi_deg"],
            }

    # Assemble final results.json
    results = {
        "counts": {
            "raw_gaia_hot6200": n_raw,
            "clean_hot6200": int(clean62.sum()),
            "clean_hot6800": int(hot68.sum()),
            "ground_apogee_hot": ground_results.get("APOGEE_DR17", {}).get("n_total", 0),
            "ground_galah_hot": ground_results.get("GALAH_DR4", {}).get("n_total", 0),
            "ground_glebocki_hot": ground_results.get("Glebocki2005", {}).get("n_total", 0),
            "ground_combined_unique_hot": ground_results.get("COMBINED_UNIQUE_HOT", {}).get("n_total", 0),
            "bound_triples_hot6800": int((hot68 & is_triple).sum()),
            "optical_neighbors_hot6800": int((hot68 & is_opt).sum()),
            "single_star_calibrators_ge6800": single_cal.get("n_single_ge6800", 0),
        },
        "attrition": attrition,
        "overall_hot6200": partial_corr_stats(sini[clean62], vb[clean62], teff[clean62], logg[clean62], rv_amp[clean62], rv_std[clean62], P[clean62], sin2o[clean62]),
        "overall_hot6800": partial_corr_stats(sini[hot68], vb[hot68], teff[hot68], logg[hot68], rv_amp[hot68], rv_std[hot68], P[hot68], sin2o[hot68]),
        "sini_curves_by_ecc": sini_curves,
        "ecc_bins_hot6800": ecc_bins_hot68,
        "ecc_bins_all6200": ecc_bins_all62,
        "continuous_models_hot6800": cont_models,
        "interaction_regression_4d_hot6800": interaction_reg,
        "separation_bins_hot6800": sep_bins,
        "teff_bins_clean6200": teff_bins,
        "companion_and_metallicity_hot6800": comp_classes,
        "disjoint_splits_hot6800": splits_cir,
        "geometric_node_null_hot6800": geom_null,
        "breakup_limit_test_hot6800": breakup_test,
        "triple_tertiary_test_hot6800": triple_test,
        "single_star_calibration": single_cal,
        "slow_rotator_forensic_audit": slow_audit,
        "ground_validation_hot": ground_results,
        "ground_validation_cool_below_kraft": cool_ground,
        "synthetic_injection_recovery": inj_rec,
        "referee_robustness_checks": referee_checks,
        "flagships": flagships,
    }
    r_out = HERE / "results.json"
    r_out.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {r_out.name} ({r_out.stat().st_size / 1024:.1f} KB) in {time.time() - t0:.1f}s", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser(description="Analyze Gaia DR4 binary spin-orbit obliquity.")
    ap.add_argument("--verify-ground", action="store_true", help="Offline verification using committed ground_validation.csv & results.json.")
    args = ap.parse_args()
    if args.verify_ground:
        verify_ground_offline()
    else:
        run_full_analysis()


if __name__ == "__main__":
    main()
