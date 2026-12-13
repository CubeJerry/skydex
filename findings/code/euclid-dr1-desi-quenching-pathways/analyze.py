#!/usr/bin/env python3
"""
Single-source-of-truth analysis script for:
  "Environmental Signatures in Multiwavelength Galaxy Structure and Conditional
   Bar Incidence Across Euclid DR1-Foundation x DESI DR1"
  (Skydex ID: euclid-dr1-desi-quenching-pathways)

Computes every quoted statistic from the Euclid DR1-Foundation x DESI DR1 BGS
Groups x SDSS DR18 cross-match:
  - Primary sample strictly filtered to genuine spectroscopic redshifts
    (DESI Z_ASSIGNED_FLAG in {0, -1}) and z < 0.30 (DESI group reliability ceiling),
    plus full-catalog sensitivity check (all flags, z < 0.35).
  - Exact cosmological R_200m matching DESI BGS Groups (M_200m in M_sun/h,
    Planck 2018 flat LCDM Om = 0.315192).
  - 1:1 nearest-neighbor caliper matching WITHOUT replacement with full covariate
    balance diagnostics (per-covariate SMD, max |SMD|, variance ratios).
  - 10,000-iteration host-halo-clustered bootstrap (resampling entire IGRP halos)
    for medians and means, plus CR1 cluster-robust OLS standard errors.
  - Explicit individual-radius decomposition (R_VIS, R_NIR, R_VIS/R_NIR) in both
    4D-matched and 5D PSF/NIR-matched samples (establishing residual Delta R_VIS).
  - Formal Satellite x Quiescent interaction models (beta_3) with CR1 halo SEs.
  - Holm-Bonferroni multiple-testing adjustment for secondary test families.
  - Full-morphology galactic bar model (Zoobot strong-bar vote fraction f_bar,strong)
    with explicit Simpson's-paradox decomposition and TOST equivalence bounds.
  - Independent SDSS DR18 ground-based confirmation and disjoint splits.

Usage:
  # Full rebuild from fetched master CSV (produced by fetch_catalogs.py):
  python3 findings/code/euclid-dr1-desi-quenching-pathways/analyze.py \
      --input ./euclid_desi_cache/euclid_desi_sdss_master.csv

  # Offline verification of committed results.json and flagship_galaxies.csv:
  python3 findings/code/euclid-dr1-desi-quenching-pathways/analyze.py --verify
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import pathlib
from typing import Any

import numpy as np
import pandas as pd
from scipy import stats
from scipy.spatial import cKDTree

HERE = pathlib.Path(__file__).resolve().parent
SEED = 20261213
N_BOOT = 10_000

# Planck 2018 flat LCDM matching DESI DR1 BGS Groups (M_halo = M_200m in M_sun/h)
OMEGA_M = 0.315192
H_PLANCK = 0.6736
RHO_CRIT_0_H2 = 2.77536627e11  # M_sun h^2 Mpc^-3
# Exact comoving R_200m [Mpc/h] = (3 M_200m / (4 pi * 200 * Omega_m * rho_crit,0))^(1/3)
R200M_NORM_MPCH = (3.0e12 / (4.0 * math.pi * 200.0 * OMEGA_M * RHO_CRIT_0_H2)) ** (1.0 / 3.0)


def zfrac(df: pd.DataFrame, num_cols: list[str], den_cols: list[str]) -> np.ndarray:
    num = sum(pd.to_numeric(df[c], errors="coerce") for c in num_cols)
    den = sum(pd.to_numeric(df[c], errors="coerce") for c in den_cols)
    return np.where(den > 0, num / den, np.nan)


def holm_bonferroni(p_dict: dict[str, float]) -> dict[str, float]:
    """Return Holm-Bonferroni adjusted p-values preserving dictionary keys."""
    items = sorted(p_dict.items(), key=lambda kv: kv[1])
    m = len(items)
    adj: dict[str, float] = {}
    running_max = 0.0
    for rank, (k, p) in enumerate(items):
        p_adj = min(1.0, max(running_max, p * (m - rank)))
        running_max = p_adj
        adj[k] = float(f"{p_adj:.3e}")
    return adj


def halo_cluster_bootstrap_1d(
    values: np.ndarray,
    halos: np.ndarray,
    rng: np.random.Generator,
    n_boot: int = N_BOOT,
) -> dict[str, Any]:
    """
    Vectorized host-halo-clustered bootstrap (resampling unique halos with replacement)
    for both median and mean. Exact for weighted medians via sorted cumulative weights.
    """
    v = np.asarray(values, dtype=float)
    h = np.asarray(halos)
    ok = np.isfinite(v)
    v, h = v[ok], h[ok]
    n = len(v)
    if n < 5:
        return {"n": int(n), "n_halos": 0}

    _, inv = np.unique(h, return_inverse=True)
    g = int(inv.max()) + 1
    probs = np.full(g, 1.0 / g)

    # Halo sums & counts for instant vectorized means
    h_sum = np.bincount(inv, weights=v, minlength=g)
    h_cnt = np.bincount(inv, minlength=g).astype(float)

    # Sort observations once for fast weighted-median computation
    order = np.argsort(v)
    v_s = v[order]
    inv_s = inv[order]

    bmeans = np.empty(n_boot, dtype=float)
    bmeds = np.empty(n_boot, dtype=float)
    chunk = 500
    for start in range(0, n_boot, chunk):
        sz = min(chunk, n_boot - start)
        w_h = rng.multinomial(g, probs, size=sz)  # (sz, g)
        tot_n = w_h @ h_cnt
        bmeans[start : start + sz] = (w_h @ h_sum) / tot_n

        # Pair weights in sorted value order: (sz, n)
        w_p = w_h[:, inv_s]
        cw = np.cumsum(w_p, axis=1)
        half = 0.5 * tot_n[:, None]
        # Lower and upper median indices for exact weighted median
        idx_lo = np.argmax(cw >= half, axis=1)
        idx_hi = np.argmax(cw > half, axis=1)
        bmeds[start : start + sz] = 0.5 * (v_s[idx_lo] + v_s[idx_hi])

    med = float(np.median(v))
    mu = float(np.mean(v))
    se_med = float(np.std(bmeds, ddof=1))
    se_mu = float(np.std(bmeans, ddof=1))
    lo_med, hi_med = np.percentile(bmeds, [2.5, 97.5])
    lo_mu, hi_mu = np.percentile(bmeans, [2.5, 97.5])
    z_med = med / se_med if se_med > 0 else 0.0
    z_mu = mu / se_mu if se_mu > 0 else 0.0
    p_med = float(2.0 * stats.norm.sf(abs(z_med)))
    p_mu = float(2.0 * stats.norm.sf(abs(z_mu)))
    # Two-sided empirical bootstrap sign p-value (bounded below by 2/(n_boot+1))
    p_emp_med = float(2.0 * (min(np.sum(bmeds <= 0), np.sum(bmeds >= 0)) + 1) / (n_boot + 1))

    return {
        "n": int(n),
        "n_halos": int(g),
        "median": round(med, 5),
        "median_se_halo": round(se_med, 5),
        "median_ci95_halo": [round(float(lo_med), 5), round(float(hi_med), 5)],
        "median_z_halo": round(float(z_med), 2),
        "median_p_halo": float(f"{p_med:.3e}"),
        "median_p_emp": float(f"{min(1.0, p_emp_med):.3e}"),
        "mean": round(mu, 5),
        "mean_se_halo": round(se_mu, 5),
        "mean_ci95_halo": [round(float(lo_mu), 5), round(float(hi_mu), 5)],
        "mean_z_halo": round(float(z_mu), 2),
        "mean_p_halo": float(f"{p_mu:.3e}"),
    }


def ols_cr1(
    sub: pd.DataFrame,
    y_col: str,
    x_cols: list[str],
    cluster_col: str = "IGRP",
    standardize_cols: list[str] | None = None,
) -> dict[str, Any]:
    """
    OLS with Cameron-Miller CR1 cluster-robust variance estimator (clustered on host halo IGRP).
    Variables in standardize_cols (default: all x_cols) are z-scored; others stay on natural scale.
    """
    req = list(dict.fromkeys([y_col, cluster_col] + x_cols))
    d = sub[req].replace([np.inf, -np.inf], np.nan).dropna().copy()
    n = len(d)
    y = d[y_col].values.astype(float)
    std_set = set(x_cols if standardize_cols is None else standardize_cols)

    cols_mat = [np.ones(n)]
    names = ["intercept"]
    for c in x_cols:
        v = d[c].values.astype(float)
        if c in std_set:
            v = (v - v.mean()) / v.std()
        cols_mat.append(v)
        names.append(c)
    X = np.column_stack(cols_mat)
    k = X.shape[1]

    xtx_inv = np.linalg.inv(X.T @ X)
    beta = xtx_inv @ (X.T @ y)
    resid = y - X @ beta

    # Conventional OLS SE for comparison
    s2 = float(np.sum(resid ** 2) / (n - k))
    se_ols = np.sqrt(np.diag(s2 * xtx_inv))

    # CR1 cluster-robust sandwich covariance
    _, inv = np.unique(d[cluster_col].values, return_inverse=True)
    g = int(inv.max()) + 1
    scores = X * resid[:, None]  # (n, k)
    u_g = np.zeros((g, k), dtype=float)
    np.add.at(u_g, inv, scores)
    meat = u_g.T @ u_g
    scale = (g / (g - 1.0)) * ((n - 1.0) / (n - k))
    cov_cr1 = scale * (xtx_inv @ meat @ xtx_inv)
    se_cr1 = np.sqrt(np.diag(cov_cr1))

    t_cr1 = beta / se_cr1
    p_cr1 = 2.0 * stats.t.sf(np.abs(t_cr1), df=max(g - 1, 1))

    out: dict[str, Any] = {"n": int(n), "n_halos": int(g), "y": y_col, "terms": {}}
    for nm, b, sc, so, tc, pc in zip(names, beta, se_cr1, se_ols, t_cr1, p_cr1):
        out["terms"][nm] = {
            "beta": round(float(b), 6),
            "se_cr1": round(float(sc), 6),
            "se_ols": round(float(so), 6),
            "t_cr1": round(float(tc), 3),
            "p_cr1": float(f"{pc:.3e}"),
        }
    return out


def match_1to1_without_replacement(
    tr_df: pd.DataFrame,
    ct_df: pd.DataFrame,
    cols_m: list[str],
    max_d: float = 0.5,
    k_cand: int = 25,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Greedy distance-sorted 1:1 nearest-neighbor caliper matching WITHOUT replacement
    on standardized covariates. Returns (treat_idx, ctrl_idx, dist).
    """
    both = pd.concat([tr_df[cols_m], ct_df[cols_m]], axis=0)
    mu = both.mean().values
    sd = both.std().values
    x_tr = (tr_df[cols_m].values - mu) / sd
    x_ct = (ct_df[cols_m].values - mu) / sd

    k = min(k_cand, len(ct_df))
    tree = cKDTree(x_ct)
    dists, idxs = tree.query(x_tr, k=k)
    if k == 1:
        dists = dists[:, None]
        idxs = idxs[:, None]

    # Collect all candidate pairs inside caliper, sort by Euclidean distance
    ti_grid = np.repeat(np.arange(len(tr_df)), k)
    ci_flat = idxs.ravel()
    d_flat = dists.ravel()
    ok = d_flat < max_d
    ti_cand, ci_cand, d_cand = ti_grid[ok], ci_flat[ok], d_flat[ok]
    order = np.argsort(d_cand)

    used_t = np.zeros(len(tr_df), dtype=bool)
    used_c = np.zeros(len(ct_df), dtype=bool)
    t_out, c_out, d_out = [], [], []
    for idx_o in order:
        ti = int(ti_cand[idx_o])
        ci = int(ci_cand[idx_o])
        if not used_t[ti] and not used_c[ci]:
            used_t[ti] = True
            used_c[ci] = True
            t_out.append(ti)
            c_out.append(ci)
            d_out.append(float(d_cand[idx_o]))
    return np.array(t_out, dtype=int), np.array(c_out, dtype=int), np.array(d_out, dtype=float)


def matched_pair_battery(
    sub_df: pd.DataFrame,
    cols_m: list[str],
    target_cols: list[str],
    treat_mask: pd.Series,
    ctrl_mask: pd.Series,
    rng: np.random.Generator,
    max_d: float = 0.5,
    n_boot: int = N_BOOT,
) -> dict[str, Any]:
    """
    1:1 caliper matching WITHOUT replacement + host-halo-clustered bootstrap (resampling
    entire treated host halos IGRP) + comprehensive SMD & variance-ratio balance diagnostics.
    """
    req = list(dict.fromkeys(cols_m + target_cols + ["IGRP"]))
    d = sub_df.dropna(subset=req).copy()
    tr = d[treat_mask.loc[d.index]].reset_index(drop=True)
    ct = d[ctrl_mask.loc[d.index]].reset_index(drop=True)
    if len(tr) < 20 or len(ct) < 20:
        return {"n_matched": 0, "n_host_halos": 0}

    ti, ci, dists = match_1to1_without_replacement(tr, ct, cols_m, max_d=max_d)
    if len(ti) < 20:
        return {"n_matched": int(len(ti)), "n_host_halos": 0}

    t_ok = tr.iloc[ti].reset_index(drop=True)
    c_ok = ct.iloc[ci].reset_index(drop=True)
    halos = t_ok["IGRP"].values
    n_halos = int(len(np.unique(halos)))

    # Covariate balance: delta_mean, Standardized Mean Difference (SMD), Variance Ratio (VR)
    balance: dict[str, Any] = {}
    smds = []
    vrs = []
    for c in cols_m:
        vt = t_ok[c].values.astype(float)
        vc = c_ok[c].values.astype(float)
        var_t = float(np.var(vt, ddof=1))
        var_c = float(np.var(vc, ddof=1))
        pooled_sd = math.sqrt(0.5 * (var_t + var_c)) if (var_t + var_c) > 0 else 1.0
        smd = float((np.mean(vt) - np.mean(vc)) / pooled_sd)
        vr = float(var_t / var_c) if var_c > 0 else 1.0
        smds.append(abs(smd))
        vrs.append(vr)
        balance[c] = {
            "delta_mean": round(float(np.mean(vt) - np.mean(vc)), 5),
            "smd": round(smd, 4),
            "variance_ratio": round(vr, 4),
        }

    metrics: dict[str, Any] = {}
    for col in target_cols:
        v_t = t_ok[col].values.astype(float)
        v_c = c_ok[col].values.astype(float)
        diff = v_t - v_c
        bt = halo_cluster_bootstrap_1d(v_t, halos, rng, n_boot=n_boot)
        bc = halo_cluster_bootstrap_1d(v_c, halos, rng, n_boot=n_boot)
        bd = halo_cluster_bootstrap_1d(diff, halos, rng, n_boot=n_boot)
        t_stat, t_p = stats.ttest_1samp(diff, 0.0)
        w_stat, w_p = stats.wilcoxon(diff)
        metrics[col] = {
            "treat_median": bt["median"],
            "treat_se_halo": bt["median_se_halo"],
            "treat_ci95_halo": bt["median_ci95_halo"],
            "treat_mean": bt["mean"],
            "ctrl_median": bc["median"],
            "ctrl_se_halo": bc["median_se_halo"],
            "ctrl_ci95_halo": bc["median_ci95_halo"],
            "ctrl_mean": bc["mean"],
            "delta_median": bd["median"],
            "delta_median_se_halo": bd["median_se_halo"],
            "delta_median_ci95_halo": bd["median_ci95_halo"],
            "delta_median_z_halo": bd["median_z_halo"],
            "delta_median_p_halo": bd["median_p_halo"],
            "delta_mean": bd["mean"],
            "delta_mean_se_halo": bd["mean_se_halo"],
            "delta_mean_ci95_halo": bd["mean_ci95_halo"],
            "delta_mean_z_halo": bd["mean_z_halo"],
            "delta_mean_p_halo": bd["mean_p_halo"],
            "paired_t_stat": round(float(t_stat), 3),
            "paired_t_p": float(f"{t_p:.3e}"),
            "wilcoxon_p": float(f"{w_p:.3e}"),
        }

    return {
        "n_matched": int(len(t_ok)),
        "n_host_halos": n_halos,
        "without_replacement": True,
        "match_cols": cols_m,
        "caliper_euclidean_sd": max_d,
        "median_pair_distance_sd": round(float(np.median(dists)), 4),
        "max_abs_smd": round(float(max(smds)), 4),
        "variance_ratio_range": [round(float(min(vrs)), 4), round(float(max(vrs)), 4)],
        "covariate_balance": balance,
        "metrics": metrics,
    }


def tost_equivalence(beta: float, se: float, bound: float, df: int) -> dict[str, Any]:
    """Two One-Sided Tests (TOST) for equivalence within [-bound, +bound], plus 90% CI."""
    t_lo = (beta - (-bound)) / se
    t_hi = (bound - beta) / se
    p_lo = float(stats.t.sf(t_lo, df=df))
    p_hi = float(stats.t.sf(t_hi, df=df))
    p_tost = max(p_lo, p_hi)
    t90 = float(stats.t.ppf(0.95, df=df))
    return {
        "bound": bound,
        "ci90": [round(beta - t90 * se, 6), round(beta + t90 * se, 6)],
        "p_tost": float(f"{p_tost:.3e}"),
        "equivalent_at_0p05": bool(p_tost < 0.05),
    }


def prepare_dataframe(csv_path: pathlib.Path) -> pd.DataFrame:
    df = pd.read_csv(csv_path, low_memory=False)
    extra: dict[str, Any] = {}
    if "f_feat" not in df.columns:
        extra["f_feat"] = zfrac(df, ["smooth_or_featured_featured_or_disk"], ["smooth_or_featured_featured_or_disk", "smooth_or_featured_smooth"])
    if "f_face" not in df.columns:
        extra["f_face"] = zfrac(df, ["disk_edge_on_no"], ["disk_edge_on_no", "disk_edge_on_yes"])
    if "f_bstr" not in df.columns:
        extra["f_bstr"] = zfrac(df, ["bar_strong"], ["bar_strong", "bar_weak", "bar_no"])
    if "f_bany" not in df.columns:
        extra["f_bany"] = zfrac(df, ["bar_strong", "bar_weak"], ["bar_strong", "bar_weak", "bar_no"])
    if "f_spir" not in df.columns:
        extra["f_spir"] = zfrac(df, ["has_spiral_arms_yes"], ["has_spiral_arms_yes", "has_spiral_arms_no"])
    if "f_bdom" not in df.columns:
        extra["f_bdom"] = zfrac(
            df,
            ["bulge_size_large", "bulge_size_dominant"],
            ["bulge_size_none", "bulge_size_small", "bulge_size_moderate", "bulge_size_large", "bulge_size_dominant"],
        )
    if "f_bnone" not in df.columns:
        extra["f_bnone"] = zfrac(
            df,
            ["bulge_size_none", "bulge_size_small"],
            ["bulge_size_none", "bulge_size_small", "bulge_size_moderate", "bulge_size_large", "bulge_size_dominant"],
        )
    if extra:
        df = pd.concat([df, pd.DataFrame(extra)], axis=1)

    num_cols = [
        "RA", "DEC", "Z", "Z_ASSIGNED_FLAG", "LOGMSTAR", "M_HALO", "N_SAT", "P_SAT", "VMAX", "G_R",
        "ABS_MAG_R", "APP_MAG_R", "r_comov_mpch", "d5_3d_mpch", "d5_spec_mpch",
        "n_cyl_spec_1mpch", "n_cyl_all_1mpch", "f_spec_local_0p5deg", "n_ang_all_0p5deg",
        "match_sep_arcsec", "kron_radius", "flux_vis_sersic", "det_quality_flag",
        "bar_strong", "bar_weak", "bar_no",
        "sersic_sersic_vis_index", "sersic_sersic_vis_index_err",
        "sersic_sersic_nir_index", "sersic_sersic_nir_index_err",
        "sersic_sersic_vis_axis_ratio", "sersic_sersic_nir_axis_ratio",
        "sersic_sersic_vis_radius", "sersic_sersic_nir_radius",
        "f_feat", "f_face", "f_bstr", "f_bany", "f_spir", "f_bdom", "f_bnone",
        "sdss_petroR50_g", "sdss_petroR50_r", "sdss_petroR50_i", "sdss_petroR50_z",
        "sdss_fracDeV_r", "sdss_modelMag_u", "sdss_modelMag_r",
    ]
    for c in num_cols:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")

    qui = df["QUIESCENT"].astype(str).str.lower() == "true"
    is_sat = df["IS_SAT"].astype(str).str.lower() == "true"
    is_spec = df["Z_ASSIGNED_FLAG"].isin([0, -1]) if "Z_ASSIGNED_FLAG" in df.columns else pd.Series(True, index=df.index)
    log_mhalo = np.log10(np.maximum(df["M_HALO"], 1.0))
    r_ratio = df["sersic_sersic_vis_radius"] / df["sersic_sersic_nir_radius"]
    log_r_ratio = np.log10(np.where((r_ratio > 0.1) & (r_ratio < 10.0), r_ratio, np.nan))
    log_kron = np.log10(np.maximum(df["kron_radius"], 1e-3))

    d5_primary = df["d5_spec_mpch"] if "d5_spec_mpch" in df.columns else df["d5_3d_mpch"]
    log_d5_spec = np.log10(np.maximum(d5_primary, 0.05))
    log_d5_all = np.log10(np.maximum(df["d5_3d_mpch"], 0.05))

    # Angular diameter distance in kpc (Planck 2018 h = 0.6736)
    da_kpc = (df["r_comov_mpch"] / H_PLANCK) / (1.0 + df["Z"]) * 1000.0
    arcsec_to_kpc = math.radians(1.0 / 3600.0) * da_kpc
    r_vis_kpc = df["sersic_sersic_vis_radius"] * arcsec_to_kpc
    r_nir_kpc = df["sersic_sersic_nir_radius"] * arcsec_to_kpc

    # VIS effective surface-brightness proxy (mag / arcsec^2 up to constant zeropoint)
    vis_sb_flux = df["flux_vis_sersic"] / (2.0 * math.pi * np.maximum(df["sersic_sersic_vis_radius"], 0.05) ** 2)
    mu_vis_proxy = -2.5 * np.log10(np.maximum(vis_sb_flux, 1e-6))

    # Exact comoving projected separation r_p [Mpc/h] and exact comoving R_200m [Mpc/h]
    # Note: r_p,comov / R_200m,comov == r_p,phys / R_200m,phys identically (1+z and h cancel)
    if "cen_ra" in df.columns and "cen_dec" in df.columns:
        cen_ra = pd.to_numeric(df["cen_ra"], errors="coerce")
        cen_dec = pd.to_numeric(df["cen_dec"], errors="coerce")
        dra = (df["RA"] - cen_ra) * np.cos(np.radians(0.5 * (df["DEC"] + cen_dec)))
        ddec = df["DEC"] - cen_dec
        rp_comov_mpch = np.radians(np.hypot(dra, ddec)) * df["r_comov_mpch"]
        r200m_comov_mpch = R200M_NORM_MPCH * (np.maximum(df["M_HALO"], 1e10) / 1e12) ** (1.0 / 3.0)
        rp_over_r200m = np.where(is_sat, rp_comov_mpch / r200m_comov_mpch, np.nan)
    else:
        rp_over_r200m = np.full(len(df), np.nan)

    tile_1deg = np.floor(df["RA"]).astype("Int64") * 1000 + np.floor(df["DEC"] + 90.0).astype("Int64")
    tile_1deg_shifted = np.floor(df["RA"] + 0.5).astype("Int64") * 1000 + np.floor(df["DEC"] + 90.5).astype("Int64")
    tile_2deg = np.floor(df["RA"] / 2.0).astype("Int64") * 1000 + np.floor((df["DEC"] + 90.0) / 2.0).astype("Int64")

    derived = pd.DataFrame({
        "f_not_edge": df["f_face"],
        "tile_1deg": tile_1deg.astype(float),
        "tile_1deg_shifted": tile_1deg_shifted.astype(float),
        "tile_2deg": tile_2deg.astype(float),
        "qui_b": qui,
        "is_sat_b": is_sat,
        "is_spec_b": is_spec,
        "qui_num": qui.astype(float),
        "is_sat_num": is_sat.astype(float),
        "log_mhalo_c": log_mhalo,
        "r_ratio_c": r_ratio,
        "log_r_ratio_c": log_r_ratio,
        "log_kron_c": log_kron,
        "log_d5_spec_c": log_d5_spec,
        "log_d5_all_c": log_d5_all,
        "r_vis_kpc_c": r_vis_kpc,
        "r_nir_kpc_c": r_nir_kpc,
        "log_r_vis_kpc_c": np.log10(np.maximum(r_vis_kpc, 0.05)),
        "log_r_nir_kpc_c": np.log10(np.maximum(r_nir_kpc, 0.05)),
        "log_rnir_arcsec_c": np.log10(np.maximum(df["sersic_sersic_nir_radius"], 1e-3)),
        "dn_c": df["sersic_sersic_nir_index"] - df["sersic_sersic_vis_index"],
        "mu_vis_proxy_c": mu_vis_proxy,
        "rp_over_r200m_c": rp_over_r200m,
        "sdss_rg_ri_c": df["sdss_petroR50_g"] / df["sdss_petroR50_i"],
        "sdss_r50_g_kpc_c": df["sdss_petroR50_g"] * arcsec_to_kpc,
        "sdss_r50_r_kpc_c": df["sdss_petroR50_r"] * arcsec_to_kpc,
        "sdss_r50_i_kpc_c": df["sdss_petroR50_i"] * arcsec_to_kpc,
        "sdss_ur_c": df["sdss_modelMag_u"] - df["sdss_modelMag_r"],
    })

    overlap = [c for c in derived.columns if c in df.columns]
    if overlap:
        df = df.drop(columns=overlap)
    return pd.concat([df, derived], axis=1).copy()


def run_full_analysis(csv_path: pathlib.Path) -> dict[str, Any]:
    rng = np.random.default_rng(SEED)
    df = prepare_dataframe(csv_path)

    # Primary strict-spectroscopic masks (Z_ASSIGNED_FLAG in {0, -1}, z < 0.30)
    sc = (
        df["is_spec_b"]
        & (df["Z"] > 0.01) & (df["Z"] < 0.30)
        & (df["r_ratio_c"] > 0.3) & (df["r_ratio_c"] < 3.0)
        & (df["sersic_sersic_nir_radius"] > 0.3)
        & (df["LOGMSTAR"] >= 9.5) & (df["LOGMSTAR"] < 11.5)
    )
    # Full-catalog sensitivity mask (including HNN/photo-z, z < 0.35)
    sc_all = (
        (df["Z"] > 0.01) & (df["Z"] < 0.35)
        & (df["r_ratio_c"] > 0.3) & (df["r_ratio_c"] < 3.0)
        & (df["sersic_sersic_nir_radius"] > 0.3)
        & (df["LOGMSTAR"] >= 9.5) & (df["LOGMSTAR"] < 11.5)
    )
    fd = (
        df["is_spec_b"]
        & (df["Z"] > 0.01) & (df["Z"] < 0.30)
        & (df["f_feat"] > 0.5) & (df["f_face"] > 0.5)
        & df["f_bstr"].notna()
        & (df["LOGMSTAR"] >= 9.5) & (df["LOGMSTAR"] < 11.5)
    )

    sat_m = df["is_sat_b"] & (df["log_mhalo_c"] >= 13.0)
    iso_m = (~df["is_sat_b"]) & (df["N_SAT"] == 0)
    gc_m = (~df["is_sat_b"]) & (df["N_SAT"] >= 1)

    cols4 = ["LOGMSTAR", "Z", "G_R", "sersic_sersic_nir_axis_ratio"]
    cols5 = ["LOGMSTAR", "Z", "log_rnir_arcsec_c", "sersic_sersic_nir_index", "G_R"]
    tcols = [
        "r_ratio_c", "r_vis_kpc_c", "r_nir_kpc_c",
        "sersic_sersic_vis_index", "sersic_sersic_nir_index", "dn_c",
    ]

    zflag_s = df["Z_ASSIGNED_FLAG"]
    zflag_breakdown = {
        "flag_0_desi_spec": int((zflag_s == 0).sum()),
        "flag_neg1_sdss_spec": int((zflag_s == -1).sum()),
        "flag_neg2_random": int((zflag_s == -2).sum()),
        "flag_neg3_photoz_fits": int((zflag_s == -3).sum()),
        "flag_pos_hnn_total": int((zflag_s >= 1).sum()),
        "flag_pos_3_3rd_neighbor": int((zflag_s == 3).sum()),
    }
    q_sc_df = df[sc & df["qui_b"]]
    sersic_qual = {
        "vis_index_err_median": round(float(q_sc_df["sersic_sersic_vis_index_err"].median()), 4),
        "vis_index_err_p90": round(float(q_sc_df["sersic_sersic_vis_index_err"].quantile(0.90)), 4),
        "nir_index_err_median": round(float(q_sc_df["sersic_sersic_nir_index_err"].median()), 4),
        "nir_index_err_p90": round(float(q_sc_df["sersic_sersic_nir_index_err"].quantile(0.90)), 4),
        "det_quality_flag_0_frac": round(float((q_sc_df["det_quality_flag"] == 0).mean()), 4),
    }

    results: dict[str, Any] = {
        "metadata": {
            "finding_id": "euclid-dr1-desi-quenching-pathways",
            "euclid_release": "Euclid DR1-Foundation (released 2026-11-12, ~1,900 deg^2)",
            "desi_release": "DESI DR1 BGS Self-Calibrated Group Finder v1.0 (bgs-groups-dr1-v1.0.fits; Williams et al. 2026)",
            "logmstar_provenance": "DESI DR1 FastSpecFit VAC stellar mass (FITS TUNIT19='solMass', Chabrier IMF)",
            "color_convention": "0.1(g-r): k-corrected to z=0.1",
            "estimand_weighting": "unweighted conditional on observed flux-limited BGS x Euclid matched sample (1/V_max sensitivity reported)",
            "cosmology": {
                "model": "Planck 2018 flat LCDM",
                "omega_m": OMEGA_M,
                "h": H_PLANCK,
                "r200m_norm_comov_mpch_at_1e12": round(R200M_NORM_MPCH, 5),
            },
            "seed": SEED,
            "n_bootstrap": N_BOOT,
            "bootstrap_method": "paired-cluster host-halo bootstrap (resampling unique treated IGRP halos with replacement, carrying all matched pairs intact); p_halo is the two-sided normal/Wald p-value from the halo-bootstrap SE",
            "matching_method": "1:1 nearest-neighbor caliper matching WITHOUT replacement",
            "n_total_matched": int(len(df)),
            "n_genuine_spec": int(df["is_spec_b"].sum()),
            "frac_genuine_spec": round(float(df["is_spec_b"].mean()), 4),
            "z_assigned_flag_full_breakdown": zflag_breakdown,
            "quiescent_gr_pearson_r": round(float(np.corrcoef(df.loc[sc, "qui_num"], df.loc[sc, "G_R"])[0, 1]), 4),
            "sersic_fit_quality": sersic_qual,
            "n_zoobot_valid": int(df["f_bstr"].notna().sum()),
            "n_structural_strict_spec": int(sc.sum()),
            "n_structural_full_catalog": int(sc_all.sum()),
            "n_non_edge_on_disks_strict_spec": int(fd.sum()),
            "n_sdss_matched_total": int(df["sdss_fracDeV_r"].notna().sum()),
            "n_sdss_matched_strict_spec": int((sc & df["sdss_fracDeV_r"].notna()).sum()),
            "median_match_sep_arcsec": round(float(df["match_sep_arcsec"].median()), 4),
            "p95_match_sep_arcsec": round(float(df["match_sep_arcsec"].quantile(0.95)), 4),
            "ra_range_deg": [round(float(df["RA"].min()), 2), round(float(df["RA"].max()), 2)],
            "dec_range_deg": [round(float(df["DEC"].min()), 2), round(float(df["DEC"].max()), 2)],
            "z_median_strict_spec": round(float(df.loc[sc, "Z"].median()), 4),
        }
    }

    print("1. Running 4D matched-pair battery (strict spec z<0.30, 1:1 without replacement, 10k halo boot)...", flush=True)
    results["matched_4d_strict_spec"] = {
        "quiescent_all": matched_pair_battery(df[sc & df["qui_b"]], cols4, tcols, sat_m, iso_m, rng),
        "quiescent_featured_disks": matched_pair_battery(df[sc & df["qui_b"] & (df["f_feat"] > 0.5)], cols4, tcols, sat_m, iso_m, rng),
        "quiescent_smooth_etg": matched_pair_battery(df[sc & df["qui_b"] & (df["f_feat"] < 0.3)], cols4, tcols, sat_m, iso_m, rng),
        "star_forming_disks": matched_pair_battery(df[sc & (~df["qui_b"]) & (df["f_feat"] > 0.5)], cols4, tcols, sat_m, iso_m, rng),
        "control_group_centrals_vs_iso": matched_pair_battery(
            df[sc & df["qui_b"]], cols4, ["r_ratio_c", "r_vis_kpc_c", "r_nir_kpc_c", "sersic_sersic_vis_index"], gc_m, iso_m, rng
        ),
    }

    # Sensitivity check on full catalog (including non-spectroscopic HNN/photo-z, z<0.35, without replacement + halo boot)
    results["matched_4d_full_catalog_sensitivity"] = {
        "quiescent_all": matched_pair_battery(df[sc_all & df["qui_b"]], cols4, ["r_ratio_c", "r_vis_kpc_c", "r_nir_kpc_c", "sersic_sersic_vis_index"], sat_m, iso_m, rng),
        "quiescent_featured_disks": matched_pair_battery(df[sc_all & df["qui_b"] & (df["f_feat"] > 0.5)], cols4, ["r_ratio_c", "r_vis_kpc_c", "r_nir_kpc_c", "sersic_sersic_vis_index"], sat_m, iso_m, rng),
    }

    print("2. Running alternative 5D NIR-conditioned matching diagnostic (omitting b/a_NIR)...", flush=True)
    results["matched_5d_nir_controlled"] = {
        "quiescent_all": matched_pair_battery(df[sc & df["qui_b"]], cols5, ["r_ratio_c", "r_vis_kpc_c", "r_nir_kpc_c", "sersic_sersic_vis_index"], sat_m, iso_m, rng, max_d=0.6),
        "quiescent_featured_disks": matched_pair_battery(df[sc & df["qui_b"] & (df["f_feat"] > 0.5)], cols5, ["r_ratio_c", "r_vis_kpc_c", "r_nir_kpc_c", "sersic_sersic_vis_index"], sat_m, iso_m, rng, max_d=0.6),
        "star_forming_disks": matched_pair_battery(df[sc & (~df["qui_b"]) & (df["f_feat"] > 0.5)], cols5, ["r_ratio_c", "r_vis_kpc_c", "r_nir_kpc_c", "sersic_sersic_vis_index"], sat_m, iso_m, rng, max_d=0.6),
    }

    print("3. Running formal Satellite x Quiescent interaction models (CR1 halo-clustered SEs)...", flush=True)
    int_df = df[sc & (sat_m | iso_m)].copy()
    int_df["sat_b"] = sat_m.loc[int_df.index].astype(float)
    int_df["sat_x_qui"] = int_df["sat_b"] * int_df["qui_num"]
    int_x = ["sat_b", "qui_num", "sat_x_qui", "LOGMSTAR", "Z", "sersic_sersic_nir_axis_ratio", "f_feat"]
    int_std = ["LOGMSTAR", "Z", "sersic_sersic_nir_axis_ratio", "f_feat"]
    interactions: dict[str, Any] = {}
    for yk, ycol in [
        ("r_ratio", "r_ratio_c"),
        ("n_vis", "sersic_sersic_vis_index"),
        ("log_r_nir_kpc", "log_r_nir_kpc_c"),
        ("log_r_vis_kpc", "log_r_vis_kpc_c"),
    ]:
        interactions[yk] = ols_cr1(int_df, ycol, int_x, cluster_col="IGRP", standardize_cols=int_std)

    int_fd = int_df[int_df["f_feat"] > 0.5].copy()
    interactions["featured_disks_r_ratio"] = ols_cr1(
        int_fd, "r_ratio_c", ["sat_b", "qui_num", "sat_x_qui", "LOGMSTAR", "Z", "sersic_sersic_nir_axis_ratio"],
        cluster_col="IGRP", standardize_cols=["LOGMSTAR", "Z", "sersic_sersic_nir_axis_ratio"],
    )
    interactions["featured_disks_n_vis"] = ols_cr1(
        int_fd, "sersic_sersic_vis_index", ["sat_b", "qui_num", "sat_x_qui", "LOGMSTAR", "Z", "sersic_sersic_nir_axis_ratio"],
        cluster_col="IGRP", standardize_cols=["LOGMSTAR", "Z", "sersic_sersic_nir_axis_ratio"],
    )
    results["interaction_sat_x_qui"] = interactions

    print("4. Running projected R_p/R_200m radial profiles and multi-member halo-mass trends...", flush=True)
    rad_bins = [(0.0, 0.25), (0.25, 0.50), (0.50, 1.00), (1.00, 2.50)]
    radial_profiles: dict[str, Any] = {}
    for key, base_m in [
        ("quiescent_all", sc & df["qui_b"]),
        ("quiescent_featured_disks", sc & df["qui_b"] & (df["f_feat"] > 0.5)),
        ("star_forming_disks", sc & (~df["qui_b"]) & (df["f_feat"] > 0.5)),
    ]:
        sel = base_m & (df["LOGMSTAR"] >= 10.0) & (df["LOGMSTAR"] < 11.0) & (df["Z"] > 0.02) & (df["Z"] < 0.30)
        qs = df[sel & df["is_sat_b"] & (df["log_mhalo_c"] >= 13.0) & df["rp_over_r200m_c"].notna()].copy()
        bins_out = []
        for rlo, rhi in rad_bins:
            b = qs[(qs["rp_over_r200m_c"] >= rlo) & (qs["rp_over_r200m_c"] < rhi)]
            if len(b) >= 10:
                br = halo_cluster_bootstrap_1d(b["r_ratio_c"].values, b["IGRP"].values, rng)
                bn = halo_cluster_bootstrap_1d(b["sersic_sersic_vis_index"].values, b["IGRP"].values, rng)
                brv = halo_cluster_bootstrap_1d(b["r_vis_kpc_c"].values, b["IGRP"].values, rng)
                brn = halo_cluster_bootstrap_1d(b["r_nir_kpc_c"].values, b["IGRP"].values, rng)
                bins_out.append({
                    "r_lo": rlo, "r_hi": rhi,
                    "r_med": round(float(b["rp_over_r200m_c"].median()), 3),
                    "n": int(len(b)),
                    "n_halos": br["n_halos"],
                    "r_ratio_med": br["median"], "r_ratio_se_halo": br["median_se_halo"],
                    "r_ratio_ci95_halo": br["median_ci95_halo"],
                    "n_vis_med": round(bn["median"], 3), "n_vis_se_halo": round(bn["median_se_halo"], 3),
                    "r_vis_kpc_med": round(brv["median"], 2), "r_nir_kpc_med": round(brn["median"], 2),
                    "mean_logmstar": round(float(b["LOGMSTAR"].mean()), 3),
                })
        qs_in = qs[qs["rp_over_r200m_c"] < 1.0].copy()
        sp_r, sp_p = stats.spearmanr(qs_in["rp_over_r200m_c"], qs_in["r_ratio_c"])
        qs_in["log_rpr200m"] = np.log10(np.maximum(qs_in["rp_over_r200m_c"], 0.02))
        rad_ols = ols_cr1(
            qs_in, "r_ratio_c", ["log_rpr200m", "LOGMSTAR", "Z"],
            cluster_col="IGRP", standardize_cols=["LOGMSTAR", "Z"],
        )
        iso_ref = df[sel & iso_m]
        bir = halo_cluster_bootstrap_1d(iso_ref["r_ratio_c"].values, iso_ref["IGRP"].values, rng)
        bin_ = halo_cluster_bootstrap_1d(iso_ref["sersic_sersic_vis_index"].values, iso_ref["IGRP"].values, rng)
        radial_profiles[key] = {
            "bins": bins_out,
            "within_r200m_n": int(len(qs_in)),
            "within_r200m_n_halos": int(qs_in["IGRP"].nunique()),
            "sat_spearman_rho_lt_1r200m": round(float(sp_r), 4),
            "sat_spearman_p_lt_1r200m": float(f"{sp_p:.3e}"),
            "sat_ols_log_rp_r200m_cr1": rad_ols["terms"]["log_rpr200m"],
            "isolated_central_ref": {
                "n": int(len(iso_ref)),
                "r_ratio_med": bir["median"], "r_ratio_se_halo": bir["median_se_halo"],
                "r_ratio_ci95_halo": bir["median_ci95_halo"],
                "n_vis_med": round(bin_["median"], 3), "n_vis_se_halo": round(bin_["median_se_halo"], 3),
                "r_vis_kpc_med": round(float(iso_ref["r_vis_kpc_c"].median()), 2),
                "r_nir_kpc_med": round(float(iso_ref["r_nir_kpc_c"].median()), 2),
                "mean_logmstar": round(float(iso_ref["LOGMSTAR"].mean()), 3),
            },
        }
    results["radial_profiles_rp_r200m"] = radial_profiles

    q10 = df[sc & df["qui_b"] & (df["LOGMSTAR"] >= 10.0) & (df["LOGMSTAR"] < 11.0) & (df["Z"] > 0.02) & (df["Z"] < 0.30)].copy()
    sat_halo_bins = []
    for lbl, m in [
        ("Poor Group Sat (12.0-13.0)", q10["is_sat_b"] & (q10["log_mhalo_c"] >= 12.0) & (q10["log_mhalo_c"] < 13.0)),
        ("Rich Group Sat (13.0-13.8)", q10["is_sat_b"] & (q10["log_mhalo_c"] >= 13.0) & (q10["log_mhalo_c"] < 13.8)),
        ("Cluster Sat (>=13.8)", q10["is_sat_b"] & (q10["log_mhalo_c"] >= 13.8)),
    ]:
        b = q10[m]
        br = halo_cluster_bootstrap_1d(b["r_ratio_c"].values, b["IGRP"].values, rng)
        bn = halo_cluster_bootstrap_1d(b["sersic_sersic_vis_index"].values, b["IGRP"].values, rng)
        sat_halo_bins.append({
            "bin": lbl, "n": int(len(b)), "n_halos": br["n_halos"],
            "r_ratio_med": br["median"], "r_ratio_se_halo": br["median_se_halo"],
            "r_ratio_ci95_halo": br["median_ci95_halo"],
            "n_vis_med": round(bn["median"], 3), "n_vis_se_halo": round(bn["median_se_halo"], 3),
            "r_vis_kpc_med": round(float(b["r_vis_kpc_c"].median()), 2),
            "r_nir_kpc_med": round(float(b["r_nir_kpc_c"].median()), 2),
            "mean_logmstar": round(float(b["LOGMSTAR"].mean()), 3),
        })
    q10_sats = q10[q10["is_sat_b"] & (q10["log_mhalo_c"] >= 12.0)]
    sat_mh_ols = ols_cr1(q10_sats, "r_ratio_c", ["log_mhalo_c", "LOGMSTAR", "Z"], cluster_col="IGRP", standardize_cols=["LOGMSTAR", "Z"])
    central_refs = []
    for lbl, m in [
        ("Catalogue Singleton Central (N_sat=0)", (~q10["is_sat_b"]) & (q10["N_SAT"] == 0)),
        ("Group Central (N_sat>=1)", (~q10["is_sat_b"]) & (q10["N_SAT"] >= 1)),
    ]:
        b = q10[m]
        br = halo_cluster_bootstrap_1d(b["r_ratio_c"].values, b["IGRP"].values, rng)
        bn = halo_cluster_bootstrap_1d(b["sersic_sersic_vis_index"].values, b["IGRP"].values, rng)
        central_refs.append({
            "bin": lbl, "n": int(len(b)), "n_halos": br["n_halos"],
            "r_ratio_med": br["median"], "r_ratio_se_halo": br["median_se_halo"],
            "r_ratio_ci95_halo": br["median_ci95_halo"],
            "n_vis_med": round(bn["median"], 3), "n_vis_se_halo": round(bn["median_se_halo"], 3),
            "r_vis_kpc_med": round(float(b["r_vis_kpc_c"].median()), 2),
            "r_nir_kpc_med": round(float(b["r_nir_kpc_c"].median()), 2),
            "mean_logmstar": round(float(b["LOGMSTAR"].mean()), 3),
        })
    results["halo_environment_quiescent"] = {
        "satellite_hosting_halos": sat_halo_bins,
        "within_satellite_mhalo_slope_cr1": sat_mh_ols["terms"]["log_mhalo_c"],
        "central_references": central_refs,
    }

    print("5. Running large angular-size check, SDSS legacy imaging check, and partition subsets...", flush=True)
    large_size = []
    for rcut in [1.0, 1.5, 2.0]:
        sub = df[sc & df["qui_b"] & (df["sersic_sersic_nir_radius"] > rcut) & (df["LOGMSTAR"] >= 10.0) & (df["LOGMSTAR"] < 11.2)]
        sub_iso = sub[iso_m.loc[sub.index]]
        sub_sat = sub[sat_m.loc[sub.index]]
        bi = halo_cluster_bootstrap_1d(sub_iso["r_ratio_c"].values, sub_iso["IGRP"].values, rng)
        bs = halo_cluster_bootstrap_1d(sub_sat["r_ratio_c"].values, sub_sat["IGRP"].values, rng)
        diff_se = math.hypot(bi["median_se_halo"], bs["median_se_halo"])
        delta = bs["median"] - bi["median"]
        z_h = delta / diff_se if diff_se > 0 else 0.0
        p_h = float(2.0 * stats.norm.sf(abs(z_h)))
        large_size.append({
            "r_nir_min_arcsec": rcut,
            "n_iso": bi["n"], "med_iso": bi["median"], "se_iso_halo": bi["median_se_halo"],
            "n_sat": bs["n"], "n_sat_halos": bs["n_halos"], "med_sat": bs["median"], "se_sat_halo": bs["median_se_halo"],
            "delta": round(delta, 4), "se_delta_halo": round(diff_se, 4),
            "z_halo": round(z_h, 2), "p_halo": float(f"{p_h:.3e}"),
        })
    results["large_angular_size_check"] = large_size

    sdss_ok = (
        sc & df["qui_b"] & df["sdss_fracDeV_r"].notna()
        & (df["sdss_petroR50_r"] > 0.3) & (df["sdss_rg_ri_c"] > 0.3) & (df["sdss_rg_ri_c"] < 3.0)
    )
    results["sdss_dr18_confirmation"] = {
        "quiescent_3d_matched_strict_spec": matched_pair_battery(
            df[sdss_ok],
            ["LOGMSTAR", "Z", "G_R"],
            ["sdss_rg_ri_c", "sdss_r50_g_kpc_c", "sdss_r50_i_kpc_c", "sdss_fracDeV_r", "r_ratio_c", "sersic_sersic_vis_index"],
            sat_m, iso_m, rng,
        )
    }

    splits = {}
    for key, extra_m in [
        ("sky_west_ra_lt_190", df["RA"] < 190.0),
        ("sky_east_ra_ge_190", df["RA"] >= 190.0),
        ("low_z_lt_0p15", df["Z"] < 0.15),
        ("high_z_0p15_0p30", (df["Z"] >= 0.15) & (df["Z"] < 0.30)),
        ("mass_9p8_10p5", (df["LOGMSTAR"] >= 9.8) & (df["LOGMSTAR"] < 10.5)),
        ("mass_10p5_11p2", (df["LOGMSTAR"] >= 10.5) & (df["LOGMSTAR"] < 11.2)),
    ]:
        splits[key] = matched_pair_battery(
            df[sc & df["qui_b"] & extra_m], cols4,
            ["r_ratio_c", "r_vis_kpc_c", "r_nir_kpc_c", "sersic_sersic_vis_index"],
            sat_m, iso_m, rng,
        )
    results["disjoint_splits"] = splits

    # Explicitly enumerated Holm-Bonferroni multiple-testing families
    co_primary_raw = {
        "4d_quiescent_all_r_ratio_median": results["matched_4d_strict_spec"]["quiescent_all"]["metrics"]["r_ratio_c"]["delta_median_p_halo"],
        "4d_quiescent_all_n_vis_mean": results["matched_4d_strict_spec"]["quiescent_all"]["metrics"]["sersic_sersic_vis_index"]["delta_mean_p_halo"],
    }
    sec_4d_subgroups_r_ratio_raw = {
        "quiescent_featured_disks_r_ratio": results["matched_4d_strict_spec"]["quiescent_featured_disks"]["metrics"]["r_ratio_c"]["delta_median_p_halo"],
        "quiescent_smooth_etg_r_ratio": results["matched_4d_strict_spec"]["quiescent_smooth_etg"]["metrics"]["r_ratio_c"]["delta_median_p_halo"],
        "star_forming_disks_r_ratio": results["matched_4d_strict_spec"]["star_forming_disks"]["metrics"]["r_ratio_c"]["delta_median_p_halo"],
        "group_centrals_vs_iso_r_ratio": results["matched_4d_strict_spec"]["control_group_centrals_vs_iso"]["metrics"]["r_ratio_c"]["delta_median_p_halo"],
    }
    sec_5d_raw = {
        "5d_quiescent_all_r_ratio": results["matched_5d_nir_controlled"]["quiescent_all"]["metrics"]["r_ratio_c"]["delta_median_p_halo"],
        "5d_quiescent_featured_disks_r_ratio": results["matched_5d_nir_controlled"]["quiescent_featured_disks"]["metrics"]["r_ratio_c"]["delta_median_p_halo"],
        "5d_quiescent_featured_disks_r_vis_kpc": results["matched_5d_nir_controlled"]["quiescent_featured_disks"]["metrics"]["r_vis_kpc_c"]["delta_mean_p_halo"],
        "5d_star_forming_disks_r_ratio": results["matched_5d_nir_controlled"]["star_forming_disks"]["metrics"]["r_ratio_c"]["delta_median_p_halo"],
    }
    sdss_m = results["sdss_dr18_confirmation"]["quiescent_3d_matched_strict_spec"]["metrics"]
    sdss_raw = {
        "sdss_rg_ri_mean": sdss_m["sdss_rg_ri_c"]["delta_mean_p_halo"],
        "sdss_fracdev_mean": sdss_m["sdss_fracDeV_r"]["delta_mean_p_halo"],
        "sdss_r50_i_mean": sdss_m["sdss_r50_i_kpc_c"]["delta_mean_p_halo"],
        "sdss_r50_g_mean": sdss_m["sdss_r50_g_kpc_c"]["delta_mean_p_halo"],
    }
    sec_splits_raw = {
        k: v["metrics"]["r_ratio_c"]["delta_median_p_halo"] for k, v in splits.items()
    }
    results["multiple_testing_holm"] = {
        "co_primary_family_m2": {"raw": co_primary_raw, "holm": holm_bonferroni(co_primary_raw)},
        "secondary_4d_r_ratio_family_m4": {"raw": sec_4d_subgroups_r_ratio_raw, "holm": holm_bonferroni(sec_4d_subgroups_r_ratio_raw)},
        "secondary_5d_family_m4": {"raw": sec_5d_raw, "holm": holm_bonferroni(sec_5d_raw)},
        "sdss_legacy_family_m4": {"raw": sdss_raw, "holm": holm_bonferroni(sdss_raw)},
        "subset_partitions_family_m6": {"raw": sec_splits_raw, "holm": holm_bonferroni(sec_splits_raw)},
    }

    print("6. Running full-morphology strong-bar vote-fraction census, Simpson decomposition, and TOST equivalence...", flush=True)
    fd_df = df[fd].copy()
    bar_mass_bins = []
    for mlo, mhi in [(9.5, 10.0), (10.0, 10.4), (10.4, 10.8), (10.8, 11.2), (11.2, 11.5)]:
        m = (fd_df["LOGMSTAR"] >= mlo) & (fd_df["LOGMSTAR"] < mhi)
        sf = fd_df[m & (~fd_df["qui_b"])]
        qu = fd_df[m & fd_df["qui_b"]]
        if len(sf) >= 15 and len(qu) >= 15:
            bsf = halo_cluster_bootstrap_1d(sf["f_bstr"].values, sf["IGRP"].values, rng)
            bqu = halo_cluster_bootstrap_1d(qu["f_bstr"].values, qu["IGRP"].values, rng)
            p_str = float(stats.mannwhitneyu(sf["f_bstr"], qu["f_bstr"]).pvalue)
            bar_mass_bins.append({
                "m_lo": mlo, "m_hi": mhi, "m_mid": round(0.5 * (mlo + mhi), 2),
                "n_sf": int(len(sf)), "sf_f_bar_strong": round(bsf["mean"], 4), "sf_se_halo": round(bsf["mean_se_halo"], 4),
                "n_q": int(len(qu)), "q_f_bar_strong": round(bqu["mean"], 4), "q_se_halo": round(bqu["mean_se_halo"], 4),
                "delta_q_minus_sf": round(bqu["mean"] - bsf["mean"], 4),
                "p_mw": float(f"{p_str:.3e}"),
            })

    fd_sub = fd_df[sat_m.loc[fd_df.index] | iso_m.loc[fd_df.index]].copy()
    fd_sub["sat13"] = sat_m.loc[fd_sub.index].astype(float)
    unadj_sat13 = ols_cr1(fd_sub, "f_bstr", ["sat13"], cluster_col="IGRP", standardize_cols=[])
    full_morph_cols = [
        "G_R", "qui_num", "LOGMSTAR", "Z", "log_d5_spec_c",
        "f_bdom", "f_bnone", "f_spir",
        "sersic_sersic_vis_index", "sersic_sersic_nir_index",
        "log_kron_c", "mu_vis_proxy_c", "sersic_sersic_nir_axis_ratio",
    ]
    adj_sat13 = ols_cr1(
        fd_sub, "f_bstr", ["sat13"] + full_morph_cols,
        cluster_col="IGRP", standardize_cols=[c for c in full_morph_cols if c != "qui_num"],
    )
    adj_all_sat = ols_cr1(
        fd_df, "f_bstr", ["is_sat_num"] + full_morph_cols,
        cluster_col="IGRP", standardize_cols=[c for c in full_morph_cols if c != "qui_num"],
    )
    narrow_morph: dict[str, Any] = {}
    for nk, nm in [
        ("bulge_free_small", fd_df["f_bnone"] > 0.5),
        ("bulge_moderate_dominant", fd_df["f_bnone"] <= 0.5),
        ("strong_spirals", fd_df["f_spir"] > 0.6),
        ("weak_or_no_spirals", fd_df["f_spir"] <= 0.6),
    ]:
        sub_n = fd_df[nm]
        m_n = ols_cr1(
            sub_n, "f_bstr", ["is_sat_num", "G_R", "qui_num", "LOGMSTAR", "Z", "log_d5_spec_c", "log_kron_c", "mu_vis_proxy_c"],
            cluster_col="IGRP", standardize_cols=["G_R", "LOGMSTAR", "Z", "log_d5_spec_c", "log_kron_c", "mu_vis_proxy_c"],
        )
        narrow_morph[nk] = {
            "n": m_n["n"],
            "n_halos": m_n["n_halos"],
            "G_R": m_n["terms"]["G_R"],
            "qui_num": m_n["terms"]["qui_num"],
            "is_sat_num": m_n["terms"]["is_sat_num"],
        }

    fd_sdss = fd_df[(fd_df["sdss_ur_c"] > 0.5) & (fd_df["sdss_ur_c"] < 4.5)]
    r_ur, p_ur = stats.spearmanr(fd_sdss["sdss_ur_c"], fd_sdss["f_bstr"])
    sdss_ur_bins = []
    for ulo, uhi in [(1.0, 1.8), (1.8, 2.2), (2.2, 2.6), (2.6, 3.5)]:
        b = fd_sdss[(fd_sdss["sdss_ur_c"] >= ulo) & (fd_sdss["sdss_ur_c"] < uhi)]
        if len(b) >= 15:
            bb = halo_cluster_bootstrap_1d(b["f_bstr"].values, b["IGRP"].values, rng)
            sdss_ur_bins.append({
                "ur_lo": ulo, "ur_hi": uhi, "n": int(len(b)),
                "f_bar_strong": round(bb["mean"], 4), "se_halo": round(bb["mean_se_halo"], 4),
            })

    b_sat13_adj = adj_sat13["terms"]["sat13"]
    b_allsat_adj = adj_all_sat["terms"]["is_sat_num"]
    results["bar_census_strict_spec"] = {
        "n_non_edge_on_disks": int(len(fd_df)),
        "n_excluded_intermediate_for_extreme_env": int(len(fd_df) - len(fd_sub)),
        "n_host_halos": int(fd_df["IGRP"].nunique()),
        "by_mass_and_quenching": bar_mass_bins,
        "simpson_decomposition_sat13_vs_iso": {
            "n": unadj_sat13["n"],
            "n_halos": unadj_sat13["n_halos"],
            "iso_mean_f_bar_strong": round(float(fd_sub.loc[fd_sub["sat13"] == 0, "f_bstr"].mean()), 4),
            "sat13_mean_f_bar_strong": round(float(fd_sub.loc[fd_sub["sat13"] == 1, "f_bstr"].mean()), 4),
            "iso_quiescent_frac": round(float(fd_sub.loc[fd_sub["sat13"] == 0, "qui_b"].mean()), 4),
            "sat13_quiescent_frac": round(float(fd_sub.loc[fd_sub["sat13"] == 1, "qui_b"].mean()), 4),
            "unadjusted_sat13_cr1": unadj_sat13["terms"]["sat13"],
            "adjusted_full_morphology_sat13_cr1": b_sat13_adj,
            "tost_5pp": tost_equivalence(b_sat13_adj["beta"], b_sat13_adj["se_cr1"], 0.05, adj_sat13["n_halos"] - 1),
            "tost_3pp": tost_equivalence(b_sat13_adj["beta"], b_sat13_adj["se_cr1"], 0.03, adj_sat13["n_halos"] - 1),
        },
        "ols_full_morphology_all_disks_cr1": adj_all_sat,
        "all_sat_tost_5pp": tost_equivalence(b_allsat_adj["beta"], b_allsat_adj["se_cr1"], 0.05, adj_all_sat["n_halos"] - 1),
        "all_sat_tost_3pp": tost_equivalence(b_allsat_adj["beta"], b_allsat_adj["se_cr1"], 0.03, adj_all_sat["n_halos"] - 1),
        "within_narrow_morphology": narrow_morph,
        "sdss_ur_confirmation": {
            "n": int(len(fd_sdss)),
            "spearman_rho": round(float(r_ur), 4),
            "spearman_p": float(f"{p_ur:.3e}"),
            "bins": sdss_ur_bins,
        },
    }

    results["ols_r_ratio_cr1"] = {
        "quiescent_all": ols_cr1(
            df[sc & df["qui_b"]], "log_r_ratio_c",
            ["is_sat_num", "log_d5_spec_c", "LOGMSTAR", "Z", "log_kron_c", "sersic_sersic_nir_axis_ratio", "G_R"],
            cluster_col="IGRP",
        ),
        "star_forming_disks": ols_cr1(
            df[sc & (~df["qui_b"]) & (df["f_feat"] > 0.5)], "log_r_ratio_c",
            ["is_sat_num", "log_d5_spec_c", "LOGMSTAR", "Z", "log_kron_c", "sersic_sersic_nir_axis_ratio", "G_R"],
            cluster_col="IGRP",
        ),
    }

    # 7. Second-pass sensitivity checks (separate RNG stream to keep primary blocks bit-identical)
    print("7. Running second-pass sensitivity checks (GF-independent N_cyl, P_SAT, 6D OLS, det_flag=0, Dirichlet, 1/Vmax)...", flush=True)
    rng_sens = np.random.default_rng(SEED + 1)
    sens: dict[str, Any] = {}

    # (a) Independent spectroscopic-density corroboration: cylindrical neighbor count N_cyl
    # Reports BOTH 100% SCGF-free spatial sky-tile CR1 SEs (1x1 deg and 2x2 deg tiles) and
    # IGRP-clustered CR1 SEs (accounting for residual within-group covariance), plus
    # fibre-completeness checks (N_cyl_all including HNN/photo-z, completeness-weighted N_cyl_corr,
    # and interior high-completeness footprint cut).
    if "n_cyl_spec_1mpch" in df.columns:
        gf_indep: dict[str, Any] = {
            "boundary_handling": "Raw cylindrical counts inside the NGC BGS footprint without angular mask edge correction; mitigated via interior high-completeness sensitivity check (f_spec_local_0p5deg >= 0.75 and N_ang_0p5deg >= 300).",
        }
        has_comp = all(c in df.columns for c in ["n_cyl_all_1mpch", "f_spec_local_0p5deg", "n_ang_all_0p5deg"])
        if has_comp:
            q_comp = df[sc & df["qui_b"]].dropna(subset=["n_cyl_spec_1mpch", "n_cyl_all_1mpch", "f_spec_local_0p5deg"])
            rho_spec_f, p_spec_f = stats.spearmanr(q_comp["n_cyl_spec_1mpch"], q_comp["f_spec_local_0p5deg"])
            rho_all_f, p_all_f = stats.spearmanr(q_comp["n_cyl_all_1mpch"], q_comp["f_spec_local_0p5deg"])
            gf_indep["local_fibre_completeness_0p5deg_quiescent"] = {
                "n": int(len(q_comp)),
                "f_spec_median": round(float(q_comp["f_spec_local_0p5deg"].median()), 4),
                "f_spec_iqr": [
                    round(float(q_comp["f_spec_local_0p5deg"].quantile(0.25)), 4),
                    round(float(q_comp["f_spec_local_0p5deg"].quantile(0.75)), 4),
                ],
                "f_spec_p5": round(float(q_comp["f_spec_local_0p5deg"].quantile(0.05)), 4),
                "spearman_ncyl_spec_vs_fspec": round(float(rho_spec_f), 4),
                "spearman_ncyl_spec_vs_fspec_p": float(f"{p_spec_f:.3e}"),
                "spearman_ncyl_all_vs_fspec": round(float(rho_all_f), 4),
                "spearman_ncyl_all_vs_fspec_p": float(f"{p_all_f:.3e}"),
                "median_ncyl_spec": round(float(q_comp["n_cyl_spec_1mpch"].median()), 1),
                "median_ncyl_all": round(float(q_comp["n_cyl_all_1mpch"].median()), 1),
            }

        subsets = [
            ("quiescent_all", sc & df["qui_b"]),
            ("red_sequence_gr_gt_0p75_no_quiescent_flag", sc & (df["G_R"] > 0.75)),
            ("quiescent_featured_disks", sc & df["qui_b"] & (df["f_feat"] > 0.5)),
            ("star_forming_disks", sc & (~df["qui_b"]) & (df["f_feat"] > 0.5)),
        ]
        if has_comp:
            subsets.append((
                "quiescent_all_interior_high_completeness",
                sc & df["qui_b"] & (df["f_spec_local_0p5deg"] >= 0.75) & (df["n_ang_all_0p5deg"] >= 300),
            ))

        for gk, gm in subsets:
            sub_g = df[gm].copy()
            sub_g["log_ncyl"] = np.log10(1.0 + sub_g["n_cyl_spec_1mpch"])
            entry: dict[str, Any] = {
                "n": int(len(sub_g)),
                "n_tiles_1deg": int(sub_g["tile_1deg"].nunique()),
                "n_tiles_1deg_shifted": int(sub_g["tile_1deg_shifted"].nunique()),
                "n_tiles_2deg": int(sub_g["tile_2deg"].nunique()),
                "n_igrp": int(sub_g["IGRP"].nunique()),
            }
            for yk, ycol in [("r_ratio", "r_ratio_c"), ("n_vis", "sersic_sersic_vis_index"), ("r_nir_kpc", "r_nir_kpc_c")]:
                # Keep backward-compatible IGRP-clustered fields at top level + add SCGF-free 1deg, shifted 1deg, & 2deg sky-tile CR1
                res_igrp = ols_cr1(sub_g, ycol, ["log_ncyl", "LOGMSTAR", "Z", "G_R", "sersic_sersic_nir_axis_ratio"], cluster_col="IGRP")["terms"]["log_ncyl"]
                res_t1 = ols_cr1(sub_g, ycol, ["log_ncyl", "LOGMSTAR", "Z", "G_R", "sersic_sersic_nir_axis_ratio"], cluster_col="tile_1deg")["terms"]["log_ncyl"]
                res_t1s = ols_cr1(sub_g, ycol, ["log_ncyl", "LOGMSTAR", "Z", "G_R", "sersic_sersic_nir_axis_ratio"], cluster_col="tile_1deg_shifted")["terms"]["log_ncyl"]
                res_t2 = ols_cr1(sub_g, ycol, ["log_ncyl", "LOGMSTAR", "Z", "G_R", "sersic_sersic_nir_axis_ratio"], cluster_col="tile_2deg")["terms"]["log_ncyl"]
                entry[yk] = {
                    **res_igrp,
                    "se_tile_1deg": res_t1["se_cr1"],
                    "t_tile_1deg": res_t1["t_cr1"],
                    "p_tile_1deg": res_t1["p_cr1"],
                    "se_tile_1deg_shifted": res_t1s["se_cr1"],
                    "t_tile_1deg_shifted": res_t1s["t_cr1"],
                    "p_tile_1deg_shifted": res_t1s["p_cr1"],
                    "se_tile_2deg": res_t2["se_cr1"],
                    "t_tile_2deg": res_t2["t_cr1"],
                    "p_tile_2deg": res_t2["p_cr1"],
                }
            if has_comp:
                sub_g["log_ncyl_all"] = np.log10(1.0 + sub_g["n_cyl_all_1mpch"])
                sub_g["log_ncyl_corr"] = np.log10(1.0 + sub_g["n_cyl_spec_1mpch"] / np.clip(sub_g["f_spec_local_0p5deg"], 0.2, 1.0))
                for ek, ecol in [("ncyl_all_hnn_augmented", "log_ncyl_all"), ("ncyl_completeness_weighted", "log_ncyl_corr")]:
                    e_out: dict[str, Any] = {}
                    for yk, ycol in [("r_ratio", "r_ratio_c"), ("n_vis", "sersic_sersic_vis_index"), ("r_nir_kpc", "r_nir_kpc_c")]:
                        r_t1 = ols_cr1(sub_g, ycol, [ecol, "LOGMSTAR", "Z", "G_R", "sersic_sersic_nir_axis_ratio"], cluster_col="tile_1deg")["terms"][ecol]
                        r_t1s = ols_cr1(sub_g, ycol, [ecol, "LOGMSTAR", "Z", "G_R", "sersic_sersic_nir_axis_ratio"], cluster_col="tile_1deg_shifted")["terms"][ecol]
                        r_t2 = ols_cr1(sub_g, ycol, [ecol, "LOGMSTAR", "Z", "G_R", "sersic_sersic_nir_axis_ratio"], cluster_col="tile_2deg")["terms"][ecol]
                        r_ig = ols_cr1(sub_g, ycol, [ecol, "LOGMSTAR", "Z", "G_R", "sersic_sersic_nir_axis_ratio"], cluster_col="IGRP")["terms"][ecol]
                        e_out[yk] = {
                            "beta": r_t1["beta"],
                            "se_tile_1deg": r_t1["se_cr1"],
                            "t_tile_1deg": r_t1["t_cr1"],
                            "p_tile_1deg": r_t1["p_cr1"],
                            "t_tile_1deg_shifted": r_t1s["t_cr1"],
                            "p_tile_1deg_shifted": r_t1s["p_cr1"],
                            "t_tile_2deg": r_t2["t_cr1"],
                            "p_tile_2deg": r_t2["p_cr1"],
                            "t_igrp": r_ig["t_cr1"],
                            "p_igrp": r_ig["p_cr1"],
                        }
                    entry[ek] = e_out
            gf_indep[gk] = entry
        sens["group_finder_independent_cylindrical_ols"] = gf_indep

    # Reproducible FITS header/flag/LOGMSTAR provenance if bgs_groups FITS is alongside csv_path
    for cand_fits in [csv_path.parent / "bgs-groups-dr1-v1.0.fits", csv_path.parent / "bgs_groups.fits"]:
        if cand_fits.exists():
            try:
                import fetch_catalogs as _fc
                sens["bgs_fits_provenance_audit"] = _fc.audit_bgs_fits(cand_fits)
            except Exception as exc:
                sens["bgs_fits_provenance_audit_error"] = str(exc)
            break

    # (b) P_SAT threshold sensitivity (0.8 and 0.9)
    psat_sens: dict[str, Any] = {}
    for pthr in [0.8, 0.9]:
        sat_p = df["is_sat_b"] & (df["log_mhalo_c"] >= 13.0) & (df["P_SAT"] >= pthr)
        psat_sens[f"psat_ge_{str(pthr).replace('.', 'p')}"] = matched_pair_battery(
            df[sc & df["qui_b"]], cols4, ["r_ratio_c", "sersic_sersic_vis_index", "r_nir_kpc_c"],
            sat_p, iso_m, rng_sens, n_boot=5000,
        )
    sens["psat_threshold_sensitivity"] = psat_sens

    # (c) Full 6D CR1 regression retaining b/a_NIR alongside log R_NIR and n_NIR
    six_d: dict[str, Any] = {}
    for sk, sm in [("quiescent_featured_disks", sc & df["qui_b"] & (df["f_feat"] > 0.5)), ("quiescent_all", sc & df["qui_b"])]:
        s6 = df[sm & (sat_m | iso_m)].copy()
        s6["sat13"] = sat_m.loc[s6.index].astype(float)
        o_rat = ols_cr1(
            s6, "r_ratio_c",
            ["sat13", "LOGMSTAR", "Z", "G_R", "sersic_sersic_nir_axis_ratio", "log_rnir_arcsec_c", "sersic_sersic_nir_index"],
            cluster_col="IGRP", standardize_cols=["LOGMSTAR", "Z", "G_R", "sersic_sersic_nir_axis_ratio", "log_rnir_arcsec_c", "sersic_sersic_nir_index"],
        )
        o_rvis = ols_cr1(
            s6, "log_r_vis_kpc_c",
            ["sat13", "LOGMSTAR", "Z", "G_R", "sersic_sersic_nir_axis_ratio", "log_r_nir_kpc_c", "sersic_sersic_nir_index"],
            cluster_col="IGRP", standardize_cols=["LOGMSTAR", "Z", "G_R", "sersic_sersic_nir_axis_ratio", "log_r_nir_kpc_c", "sersic_sersic_nir_index"],
        )
        six_d[sk] = {"n": o_rat["n"], "n_halos": o_rat["n_halos"], "r_ratio_sat13": o_rat["terms"]["sat13"], "log_r_vis_kpc_sat13": o_rvis["terms"]["sat13"]}
    sens["nir_conditioned_6d_ols_retaining_ba"] = six_d

    # (d) Full-catalog z<0.30 radial sensitivity (fibre-incompleteness check including HNN/photo-z)
    sc_z30_all = (df["Z"] > 0.01) & (df["Z"] < 0.30) & (df["r_ratio_c"] > 0.3) & (df["r_ratio_c"] < 3.0) & (df["sersic_sersic_nir_radius"] > 0.3) & (df["LOGMSTAR"] >= 9.5) & (df["LOGMSTAR"] < 11.5)
    rad_full: dict[str, Any] = {}
    for rk, rm in [("quiescent_all", sc_z30_all & df["qui_b"]), ("quiescent_featured_disks", sc_z30_all & df["qui_b"] & (df["f_feat"] > 0.5))]:
        sub_r = df[rm & (df["LOGMSTAR"] >= 10.0) & (df["LOGMSTAR"] < 11.0) & (df["Z"] > 0.02) & df["is_sat_b"] & (df["log_mhalo_c"] >= 13.0) & (df["rp_over_r200m_c"] < 1.0)].copy()
        sub_r["log_rpr200m"] = np.log10(np.maximum(sub_r["rp_over_r200m_c"], 0.02))
        spr, spp = stats.spearmanr(sub_r["rp_over_r200m_c"], sub_r["r_ratio_c"])
        orad = ols_cr1(sub_r, "r_ratio_c", ["log_rpr200m", "LOGMSTAR", "Z"], cluster_col="IGRP", standardize_cols=["LOGMSTAR", "Z"])
        rad_full[rk] = {
            "n": int(len(sub_r)), "n_halos": int(sub_r["IGRP"].nunique()),
            "spearman_rho": round(float(spr), 4), "spearman_p": float(f"{spp:.3e}"),
            "ols_log_rp_r200m_cr1": orad["terms"]["log_rpr200m"],
        }
    sens["full_catalog_radial_fibre_completeness_z_lt_0p30"] = rad_full

    # (e) det_quality_flag == 0 Euclid fit-quality sensitivity
    sens["det_quality_flag_0_matched_4d"] = matched_pair_battery(
        df[sc & (df["det_quality_flag"] == 0) & df["qui_b"]], cols4,
        ["r_ratio_c", "sersic_sersic_vis_index", "r_nir_kpc_c"], sat_m, iso_m, rng_sens, n_boot=5000,
    )

    # (f) Zoobot Dirichlet uncertainty propagation in bar model (1,000 halo + Beta(a_strong, a_weak+a_no) draws)
    d_bar = fd_sub[["IGRP", "bar_strong", "bar_weak", "bar_no", "sat13"] + full_morph_cols].replace([np.inf, -np.inf], np.nan).dropna().copy()
    a1 = d_bar["bar_strong"].values.astype(float)
    a2 = (d_bar["bar_weak"].values + d_bar["bar_no"].values).astype(float)
    X_b = np.column_stack(
        [np.ones(len(d_bar)), d_bar["sat13"].values]
        + [(d_bar[c].values - d_bar[c].mean()) / d_bar[c].std() if c != "qui_num" else d_bar[c].values for c in full_morph_cols]
    )
    _, inv_b = np.unique(d_bar["IGRP"].values, return_inverse=True)
    g_b = int(inv_b.max()) + 1
    b_sat_d = np.empty(1000, dtype=float)
    b_gr_d = np.empty(1000, dtype=float)
    for it in range(1000):
        w_h = rng_sens.multinomial(g_b, np.full(g_b, 1.0 / g_b))
        w = w_h[inv_b].astype(float)
        y_draw = rng_sens.beta(np.maximum(a1, 1e-3), np.maximum(a2, 1e-3))
        Xw = X_b * w[:, None]
        b_it = np.linalg.solve(X_b.T @ Xw, Xw.T @ y_draw)
        b_sat_d[it] = b_it[1]
        b_gr_d[it] = b_it[2]
    mu_sd = float(b_sat_d.mean())
    se_sd = float(b_sat_d.std(ddof=1))
    sens["bar_dirichlet_uncertainty_propagation"] = {
        "n": int(len(d_bar)),
        "n_halos": int(g_b),
        "n_draws": 1000,
        "sat13_beta": round(mu_sd, 6),
        "sat13_se_dirichlet_halo": round(se_sd, 6),
        "tost_method": "Normal/Wald TOST approximation using combined Dirichlet+halo bootstrap SE (not empirical tail probability from 1,000 draws)",
        "tost_5pp": tost_equivalence(mu_sd, se_sd, 0.05, g_b - 1),
        "tost_3pp": tost_equivalence(mu_sd, se_sd, 0.03, g_b - 1),
        "G_R_beta": round(float(b_gr_d.mean()), 6),
        "G_R_se_dirichlet_halo": round(float(b_gr_d.std(ddof=1)), 6),
        "G_R_z": round(float(b_gr_d.mean() / b_gr_d.std(ddof=1)), 2),
    }

    # (g) 1/V_max weighted sensitivity on quiescent Sat (M_200m>=10^13) vs Singleton Central
    q_vm = df[sc & df["qui_b"] & (sat_m | iso_m) & (df["VMAX"] > 0)].copy()
    q_vm["sat13"] = sat_m.loc[q_vm.index].astype(float)
    w_vm = 1.0 / q_vm["VMAX"].values
    w_vm = w_vm / np.mean(w_vm)
    # Clip extreme top 1% weights to avoid single very-low-z galaxy dominating variance
    w_vm = np.minimum(w_vm, np.quantile(w_vm, 0.99))
    w_vm = w_vm / np.mean(w_vm)
    vm_out: dict[str, Any] = {"n": int(len(q_vm)), "n_halos": int(q_vm["IGRP"].nunique())}
    X_vm = np.column_stack(
        [np.ones(len(q_vm)), q_vm["sat13"].values]
        + [(q_vm[c].values - q_vm[c].mean()) / q_vm[c].std() for c in ["LOGMSTAR", "Z", "G_R", "sersic_sersic_nir_axis_ratio"]]
    )
    _, inv_vm = np.unique(q_vm["IGRP"].values, return_inverse=True)
    g_vm = int(inv_vm.max()) + 1
    XtWX_inv = np.linalg.inv(X_vm.T @ (X_vm * w_vm[:, None]))
    for yk, ycol in [("r_ratio", "r_ratio_c"), ("n_vis", "sersic_sersic_vis_index")]:
        yv = q_vm[ycol].values.astype(float)
        bv = XtWX_inv @ (X_vm.T @ (w_vm * yv))
        rv = yv - X_vm @ bv
        sc_v = X_vm * (w_vm * rv)[:, None]
        ug = np.zeros((g_vm, X_vm.shape[1]))
        np.add.at(ug, inv_vm, sc_v)
        cov_v = (g_vm / (g_vm - 1.0)) * ((len(q_vm) - 1.0) / (len(q_vm) - X_vm.shape[1])) * (XtWX_inv @ (ug.T @ ug) @ XtWX_inv)
        sev = float(math.sqrt(cov_v[1, 1]))
        tv = float(bv[1] / sev)
        pv = float(2.0 * stats.t.sf(abs(tv), df=g_vm - 1))
        vm_out[yk] = {"beta_sat13": round(float(bv[1]), 5), "se_cr1": round(sev, 5), "t_cr1": round(tv, 2), "p_cr1": float(f"{pv:.3e}")}
    sens["vmax_weighted_sensitivity_cr1"] = vm_out

    results["second_pass_sensitivity_checks"] = sens

    # 8. Strict-spectroscopic flagship benchmark galaxies (Z_ASSIGNED_FLAG == 0)
    flagships = []
    iso_fd = df[
        sc & (df["Z_ASSIGNED_FLAG"] == 0) & df["qui_b"] & iso_m & (df["f_feat"] > 0.60) & (df["f_face"] > 0.55)
        & (df["LOGMSTAR"] >= 10.3) & (df["LOGMSTAR"] <= 10.9) & (df["Z"] < 0.22)
        & (df["r_ratio_c"] > 1.28) & (df["r_ratio_c"] < 1.55) & df["sdss_fracDeV_r"].notna()
    ].sort_values("APP_MAG_R").head(3)
    clu_fd = df[
        sc & (df["Z_ASSIGNED_FLAG"] == 0) & df["qui_b"] & df["is_sat_b"] & (df["log_mhalo_c"] >= 13.8) & (df["rp_over_r200m_c"] < 0.35)
        & (df["f_feat"] > 0.60) & (df["f_face"] > 0.55)
        & (df["LOGMSTAR"] >= 10.3) & (df["LOGMSTAR"] <= 10.9) & (df["Z"] < 0.22)
        & (df["r_ratio_c"] > 0.95) & (df["r_ratio_c"] < 1.14) & df["sdss_fracDeV_r"].notna()
    ].sort_values("APP_MAG_R").head(3)
    bar_q = df[
        fd & (df["Z_ASSIGNED_FLAG"] == 0) & df["qui_b"] & (df["f_bstr"] > 0.70) & (df["LOGMSTAR"] >= 10.3) & (df["LOGMSTAR"] <= 10.9)
        & (df["Z"] < 0.18) & df["sdss_fracDeV_r"].notna()
    ].sort_values("APP_MAG_R").head(2)
    sf_d = df[
        fd & (df["Z_ASSIGNED_FLAG"] == 0) & (~df["qui_b"]) & (df["f_bany"] < 0.20) & (df["LOGMSTAR"] >= 10.3) & (df["LOGMSTAR"] <= 10.8)
        & (df["Z"] < 0.18) & df["sdss_fracDeV_r"].notna()
    ].sort_values("APP_MAG_R").head(2)

    for tag, grp in [
        ("Catalogue singleton Q featured disk", iso_fd),
        ("Cluster-core satellite Q featured disk", clu_fd),
        ("Strongly barred Q disk", bar_q),
        ("Unbarred SF disk", sf_d),
    ]:
        for _, r in grp.iterrows():
            flagships.append({
                "archetype": tag,
                "euclid_object_id": str(r["object_id"]),
                "desi_targetid": str(int(r["TARGETID"])),
                "z_assigned_flag": int(r["Z_ASSIGNED_FLAG"]),
                "ra_deg": round(float(r["RA"]), 5),
                "dec_deg": round(float(r["DEC"]), 5),
                "z_spec": round(float(r["Z"]), 5),
                "log_mstar": round(float(r["LOGMSTAR"]), 3),
                "log_mhalo_scgf_nominal": round(float(r["log_mhalo_c"]), 2),
                "is_sat": bool(r["is_sat_b"]),
                "rp_over_r200m": round(float(r["rp_over_r200m_c"]), 3) if np.isfinite(r["rp_over_r200m_c"]) else "",
                "g_minus_r_z0p1": round(float(r["G_R"]), 3),
                "r_vis_kpc": round(float(r["r_vis_kpc_c"]), 2),
                "r_nir_kpc": round(float(r["r_nir_kpc_c"]), 2),
                "r_vis_over_r_nir": round(float(r["r_ratio_c"]), 4),
                "n_vis": round(float(r["sersic_sersic_vis_index"]), 2),
                "n_nir": round(float(r["sersic_sersic_nir_index"]), 2),
                "f_bar_strong": round(float(r["f_bstr"]), 3),
                "sdss_rg_ri": round(float(r["sdss_rg_ri_c"]), 3) if np.isfinite(r["sdss_rg_ri_c"]) else "",
            })

    with open(HERE / "flagship_galaxies.csv", "w", newline="", encoding="utf-8") as f:
        if flagships:
            w = csv.DictWriter(f, fieldnames=list(flagships[0].keys()))
            w.writeheader()
            w.writerows(flagships)

    with open(HERE / "results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print(f"Wrote {HERE / 'results.json'} and {HERE / 'flagship_galaxies.csv'} ({len(flagships)} strict-spec flagships)", flush=True)
    return results


def verify_committed() -> None:
    res_path = HERE / "results.json"
    flag_path = HERE / "flagship_galaxies.csv"
    assert res_path.exists(), f"Missing {res_path}"
    assert flag_path.exists(), f"Missing {flag_path}"
    res = json.loads(res_path.read_text(encoding="utf-8"))
    meta = res["metadata"]
    q_all = res["matched_4d_strict_spec"]["quiescent_all"]
    m5_fd = res["matched_5d_nir_controlled"]["quiescent_featured_disks"]
    inter = res["interaction_sat_x_qui"]
    sdss = res["sdss_dr18_confirmation"]["quiescent_3d_matched_strict_spec"]
    bars = res["bar_census_strict_spec"]
    simp = bars["simpson_decomposition_sat13_vs_iso"]
    prof_fd = res["radial_profiles_rp_r200m"]["quiescent_featured_disks"]
    sens = res["second_pass_sensitivity_checks"]
    gf_q = sens["group_finder_independent_cylindrical_ols"]["quiescent_all"]

    assert meta["n_total_matched"] == 16437
    assert meta["n_bootstrap"] == 10000
    assert q_all["without_replacement"] is True
    assert q_all["max_abs_smd"] < 0.05
    assert q_all["metrics"]["r_ratio_c"]["delta_median_p_halo"] < 1e-4
    assert q_all["metrics"]["sersic_sersic_vis_index"]["delta_mean_p_halo"] < 1e-4
    assert m5_fd["metrics"]["r_vis_kpc_c"]["delta_mean_p_halo"] < 5e-3
    assert inter["n_vis"]["terms"]["sat_x_qui"]["p_cr1"] < 5e-3
    assert prof_fd["sat_ols_log_rp_r200m_cr1"]["p_cr1"] < 5e-3
    assert sdss["metrics"]["sdss_rg_ri_c"]["delta_mean_p_halo"] < 1e-2
    assert sdss["metrics"]["sdss_fracDeV_r"]["delta_mean_p_halo"] < 1e-3
    assert gf_q["r_ratio"]["p_cr1"] < 1e-4
    assert gf_q["r_ratio"]["p_tile_1deg"] < 1e-4
    assert gf_q["r_ratio"]["p_tile_1deg_shifted"] < 1e-4
    assert gf_q["n_vis"]["p_tile_1deg"] < 1e-3
    assert gf_q["ncyl_all_hnn_augmented"]["r_ratio"]["p_tile_1deg"] < 1e-4
    assert sens["group_finder_independent_cylindrical_ols"]["red_sequence_gr_gt_0p75_no_quiescent_flag"]["r_ratio"]["p_tile_1deg_shifted"] < 1e-4
    assert simp["unadjusted_sat13_cr1"]["p_cr1"] < 1e-3
    assert simp["tost_5pp"]["equivalent_at_0p05"] is True
    assert sens["bar_dirichlet_uncertainty_propagation"]["tost_5pp"]["equivalent_at_0p05"] is True
    assert sens["bar_dirichlet_uncertainty_propagation"]["tost_3pp"]["equivalent_at_0p05"] is False
    assert bars["ols_full_morphology_all_disks_cr1"]["terms"]["G_R"]["p_cr1"] < 1e-6

    print("VERIFICATION PASSED (Strict-Spec, 1:1 Without Replacement, 10k Paired-Cluster Halo Bootstrap):")
    print(f"  Total overlap = {meta['n_total_matched']:,} | DESI spec (flag=0) = {meta['n_genuine_spec']:,} ({100*meta['frac_genuine_spec']:.1f}%) | Strict structural (z<0.30) = {meta['n_structural_strict_spec']:,}")
    print(f"  4D Quiescent ALL (N={q_all['n_matched']} pairs, {q_all['n_host_halos']} halos, max|SMD|={q_all['max_abs_smd']}):")
    print(f"    R_VIS/R_NIR: d_med={q_all['metrics']['r_ratio_c']['delta_median']} +/- {q_all['metrics']['r_ratio_c']['delta_median_se_halo']} (z={q_all['metrics']['r_ratio_c']['delta_median_z_halo']}, p_halo={q_all['metrics']['r_ratio_c']['delta_median_p_halo']:.2e})")
    print(f"    n_VIS:       d_mean={q_all['metrics']['sersic_sersic_vis_index']['delta_mean']} +/- {q_all['metrics']['sersic_sersic_vis_index']['delta_mean_se_halo']} (z={q_all['metrics']['sersic_sersic_vis_index']['delta_mean_z_halo']}, p_halo={q_all['metrics']['sersic_sersic_vis_index']['delta_mean_p_halo']:.2e})")
    print(f"    R_NIR (kpc): d_mean={q_all['metrics']['r_nir_kpc_c']['delta_mean']} +/- {q_all['metrics']['r_nir_kpc_c']['delta_mean_se_halo']} (p_halo={q_all['metrics']['r_nir_kpc_c']['delta_mean_p_halo']:.2e})")
    print(f"  SCGF-Free Cylindrical N_cyl,spec (Q ALL N={gf_q['n']}): 1deg t={gf_q['r_ratio']['t_tile_1deg']} (p={gf_q['r_ratio']['p_tile_1deg']:.2e}), shifted-1deg t={gf_q['r_ratio']['t_tile_1deg_shifted']} (p={gf_q['r_ratio']['p_tile_1deg_shifted']:.2e}), corr t={gf_q['ncyl_completeness_weighted']['r_ratio']['t_tile_1deg']} (p={gf_q['ncyl_completeness_weighted']['r_ratio']['p_tile_1deg']:.2e}), HNN-aug t={gf_q['ncyl_all_hnn_augmented']['r_ratio']['t_tile_1deg']} (p={gf_q['ncyl_all_hnn_augmented']['r_ratio']['p_tile_1deg']:.2e})")
    print(f"  5D NIR-Conditioned Q Featured Disks (N={m5_fd['n_matched']} pairs, {m5_fd['n_host_halos']} halos): R_VIS d_mean={m5_fd['metrics']['r_vis_kpc_c']['delta_mean']} (p={m5_fd['metrics']['r_vis_kpc_c']['delta_mean_p_halo']:.2e}); 6D OLS w/ b/a R_V/R_N p={sens['nir_conditioned_6d_ols_retaining_ba']['quiescent_featured_disks']['r_ratio_sat13']['p_cr1']:.2e}")
    print(f"  Interaction Sat x Qui (CR1 halo SE): n_VIS beta3={inter['n_vis']['terms']['sat_x_qui']['beta']:.3f} (p={inter['n_vis']['terms']['sat_x_qui']['p_cr1']:.2e}); FD R_V/R_N beta3={inter['featured_disks_r_ratio']['terms']['sat_x_qui']['beta']:.4f} (p={inter['featured_disks_r_ratio']['terms']['sat_x_qui']['p_cr1']:.2e})")
    print(f"  SDSS Legacy DR18 (N={sdss['n_matched']} pairs, {sdss['n_host_halos']} halos): R50_g/R50_i d_mean={sdss['metrics']['sdss_rg_ri_c']['delta_mean']} (p={sdss['metrics']['sdss_rg_ri_c']['delta_mean_p_halo']:.2e}); fracDeV_r p={sdss['metrics']['sdss_fracDeV_r']['delta_mean_p_halo']:.2e}")
    print(f"  Bars (N={bars['n_non_edge_on_disks']:,}): unadj={100*simp['unadjusted_sat13_cr1']['beta']:+.2f} pp (p={simp['unadjusted_sat13_cr1']['p_cr1']:.2e}) -> full-morph adj={100*simp['adjusted_full_morphology_sat13_cr1']['beta']:+.2f} pp (90% CI {simp['tost_5pp']['ci90']}, TOST +-5pp p={simp['tost_5pp']['p_tost']:.2e}, Dirichlet+Halo p={sens['bar_dirichlet_uncertainty_propagation']['tost_5pp']['p_tost']:.2e})")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", type=pathlib.Path, default=None, help="Path to euclid_desi_sdss_master.csv")
    ap.add_argument("--verify", action="store_true", help="Verify committed results.json offline")
    args = ap.parse_args()
    if args.verify or args.input is None:
        verify_committed()
    else:
        run_full_analysis(args.input)
        verify_committed()


if __name__ == "__main__":
    main()
