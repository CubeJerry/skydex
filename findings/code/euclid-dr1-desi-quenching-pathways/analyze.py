#!/usr/bin/env python3
"""
Single-source-of-truth analysis script for:
  "Two Structural Pathways to Galaxy Quenching and Environmental Bar Invariance
   Across 16,437 Euclid DR1 x DESI DR1 Galaxies"
  (Skydex ID: euclid-dr1-desi-quenching-pathways)

Computes every quoted statistic, bootstrap 95% confidence interval (500 resamples,
fixed RNG seed 20261213), 4D nearest-neighbor matched-pair tests (Wilcoxon signed-rank
+ paired t-test), multivariate OLS regressions, group-centric r_p / R_200 radial
profiles, halo-mass ladders, 7,826-disk galactic bar census, SDSS DR18 independent
ground-based confirmation, disjoint sky/redshift/mass splits, and flagship galaxy
benchmark tables.

Usage:
  # Full rebuild from fetched master CSV (produced by fetch_catalogs.py):
  python3 findings/code/euclid-dr1-desi-quenching-pathways/analyze.py --input ./euclid_desi_cache/euclid_desi_sdss_master.csv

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
N_BOOT = 500


def boot_median_ci(vals: np.ndarray, rng: np.random.Generator, n_boot: int = N_BOOT) -> tuple[float, float, float, float]:
    v = np.asarray(vals, dtype=float)
    v = v[np.isfinite(v)]
    med = float(np.median(v))
    if len(v) < 5:
        return med, float("nan"), float("nan"), float("nan")
    idx = rng.integers(0, len(v), size=(n_boot, len(v)))
    bmeds = np.median(v[idx], axis=1)
    se = float(np.std(bmeds, ddof=1))
    lo, hi = np.percentile(bmeds, [2.5, 97.5])
    return med, se, float(lo), float(hi)


def boot_mean_ci(vals: np.ndarray, rng: np.random.Generator, n_boot: int = N_BOOT) -> tuple[float, float, float, float]:
    v = np.asarray(vals, dtype=float)
    v = v[np.isfinite(v)]
    mu = float(np.mean(v))
    if len(v) < 5:
        return mu, float("nan"), float("nan"), float("nan")
    se = float(np.std(v, ddof=1) / math.sqrt(len(v)))
    idx = rng.integers(0, len(v), size=(n_boot, len(v)))
    bmeans = np.mean(v[idx], axis=1)
    lo, hi = np.percentile(bmeans, [2.5, 97.5])
    return mu, se, float(lo), float(hi)


def zfrac(df: pd.DataFrame, num_cols: list[str], den_cols: list[str]) -> np.ndarray:
    num = sum(pd.to_numeric(df[c], errors="coerce") for c in num_cols)
    den = sum(pd.to_numeric(df[c], errors="coerce") for c in den_cols)
    return np.where(den > 0, num / den, np.nan)


def ols_standardized(sub: pd.DataFrame, y_col: str, x_cols: list[str]) -> dict[str, Any]:
    d = sub[[y_col] + x_cols].replace([np.inf, -np.inf], np.nan).dropna()
    y = d[y_col].values.astype(float)
    X = np.column_stack([np.ones(len(d))] + [(d[c].values - d[c].mean()) / d[c].std() for c in x_cols])
    beta, _, _, _ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    dof = len(d) - X.shape[1]
    s2 = float(np.sum(resid ** 2) / dof)
    cov = s2 * np.linalg.inv(X.T @ X)
    se = np.sqrt(np.diag(cov))
    t = beta / se
    p = 2.0 * stats.t.sf(np.abs(t), df=dof)
    out: dict[str, Any] = {"n": int(len(d)), "y": y_col, "terms": {}}
    for name, b, s, tv, pv in zip(["intercept"] + x_cols, beta, se, t, p):
        out["terms"][name] = {
            "beta": round(float(b), 6),
            "se": round(float(s), 6),
            "t": round(float(tv), 3),
            "p": float(f"{pv:.3e}"),
        }
    return out


def matched_pair_battery(
    sub_df: pd.DataFrame,
    cols_m: list[str],
    target_cols: list[str],
    treat_mask: pd.Series,
    ctrl_mask: pd.Series,
    rng: np.random.Generator,
    max_d: float = 0.5,
) -> dict[str, Any]:
    req = list(dict.fromkeys(cols_m + target_cols))
    d = sub_df.dropna(subset=req).copy()
    tr = d[treat_mask.loc[d.index]].reset_index(drop=True)
    ct = d[ctrl_mask.loc[d.index]].reset_index(drop=True)
    if len(tr) < 20 or len(ct) < 20:
        return {"n_matched": 0}
    mu = d[cols_m].mean().values
    sd = d[cols_m].std().values
    tree = cKDTree((ct[cols_m].values - mu) / sd)
    dist, idx = tree.query((tr[cols_m].values - mu) / sd, k=1)
    ok = dist < max_d
    t_ok = tr[ok]
    c_ok = ct.iloc[idx[ok]]
    cov_balance = {
        c: round(float(t_ok[c].mean() - c_ok[c].mean()), 5) for c in cols_m
    }
    metrics: dict[str, Any] = {}
    for col in target_cols:
        v_t = t_ok[col].values.astype(float)
        v_c = c_ok[col].values.astype(float)
        diff = v_t - v_c
        med_t, se_t, lo_t, hi_t = boot_median_ci(v_t, rng)
        med_c, se_c, lo_c, hi_c = boot_median_ci(v_c, rng)
        med_d, se_d, lo_d, hi_d = boot_median_ci(diff, rng)
        t_stat, t_p = stats.ttest_1samp(diff, 0.0)
        w_stat, w_p = stats.wilcoxon(diff)
        metrics[col] = {
            "treat_median": round(med_t, 5),
            "treat_se": round(se_t, 5),
            "treat_ci95": [round(lo_t, 5), round(hi_t, 5)],
            "ctrl_median": round(med_c, 5),
            "ctrl_se": round(se_c, 5),
            "ctrl_ci95": [round(lo_c, 5), round(hi_c, 5)],
            "delta_median": round(med_d, 5),
            "delta_ci95": [round(lo_d, 5), round(hi_d, 5)],
            "delta_mean": round(float(np.mean(diff)), 5),
            "t_stat": round(float(t_stat), 3),
            "t_p": float(f"{t_p:.3e}"),
            "wilcoxon_p": float(f"{w_p:.3e}"),
            "wilcoxon_z": round(float(stats.norm.isf(w_p / 2.0) * np.sign(np.median(diff))), 2) if w_p < 1.0 else 0.0,
        }
    return {
        "n_matched": int(ok.sum()),
        "match_cols": cols_m,
        "max_mahalanobis_d": max_d,
        "covariate_balance_delta_mean": cov_balance,
        "metrics": metrics,
    }


def prepare_dataframe(csv_path: pathlib.Path) -> pd.DataFrame:
    df = pd.read_csv(csv_path, low_memory=False)
    extra: dict[str, Any] = {}
    if "f_feat" not in df.columns:
        extra["f_feat"] = zfrac(df, ["smooth_or_featured_featured_or_disk"], ["smooth_or_featured_featured_or_disk", "smooth_or_featured_smooth"])
        extra["f_face"] = zfrac(df, ["disk_edge_on_no"], ["disk_edge_on_no", "disk_edge_on_yes"])
        extra["f_bstr"] = zfrac(df, ["bar_strong"], ["bar_strong", "bar_weak", "bar_no"])
        extra["f_bany"] = zfrac(df, ["bar_strong", "bar_weak"], ["bar_strong", "bar_weak", "bar_no"])
        extra["f_spir"] = zfrac(df, ["has_spiral_arms_yes"], ["has_spiral_arms_yes", "has_spiral_arms_no"])
        extra["f_tight"] = zfrac(df, ["spiral_winding_tight"], ["spiral_winding_tight", "spiral_winding_medium", "spiral_winding_loose"])
        extra["f_bdom"] = zfrac(df, ["bulge_size_large", "bulge_size_dominant"], ["bulge_size_none", "bulge_size_small", "bulge_size_moderate", "bulge_size_large", "bulge_size_dominant"])
        extra["f_bnone"] = zfrac(df, ["bulge_size_none", "bulge_size_small"], ["bulge_size_none", "bulge_size_small", "bulge_size_moderate", "bulge_size_large", "bulge_size_dominant"])
        extra["f_merg"] = zfrac(df, ["merging_merger", "merging_major_disturbance"], ["merging_none", "merging_minor_disturbance", "merging_major_disturbance", "merging_merger"])
    if extra:
        df = pd.concat([df, pd.DataFrame(extra)], axis=1)

    num_cols = [
        "RA", "DEC", "Z", "LOGMSTAR", "M_HALO", "N_SAT", "G_R", "ABS_MAG_R", "APP_MAG_R",
        "r_comov_mpch", "d5_3d_mpch", "match_sep_arcsec", "kron_radius",
        "sersic_sersic_vis_index", "sersic_sersic_nir_index",
        "sersic_sersic_vis_axis_ratio", "sersic_sersic_nir_axis_ratio",
        "sersic_sersic_vis_radius", "sersic_sersic_nir_radius",
        "f_feat", "f_face", "f_bstr", "f_bany", "f_bdom", "f_bnone",
        "sdss_petroR50_g", "sdss_petroR50_r", "sdss_petroR50_i", "sdss_petroR50_z",
        "sdss_fracDeV_r", "sdss_modelMag_u", "sdss_modelMag_r",
    ]
    for c in num_cols:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")

    qui = df["QUIESCENT"].astype(str).str.lower() == "true"
    is_sat = df["IS_SAT"].astype(str).str.lower() == "true"
    log_mhalo = np.log10(np.maximum(df["M_HALO"], 1.0))
    r_ratio = df["sersic_sersic_vis_radius"] / df["sersic_sersic_nir_radius"]
    log_r_ratio = np.log10(np.where((r_ratio > 0.1) & (r_ratio < 10.0), r_ratio, np.nan))
    log_kron = np.log10(np.maximum(df["kron_radius"], 1e-3))
    log_d5 = np.log10(np.maximum(df["d5_3d_mpch"], 0.05))
    da_kpc = (df["r_comov_mpch"] / 0.674) / (1.0 + df["Z"]) * 1000.0
    arcsec_to_kpc = math.radians(1.0 / 3600.0) * da_kpc

    derived = pd.DataFrame({
        "qui_b": qui,
        "is_sat_b": is_sat,
        "qui_num": qui.astype(float),
        "is_sat_num": is_sat.astype(float),
        "log_mhalo_c": log_mhalo,
        "r_ratio_c": r_ratio,
        "log_r_ratio_c": log_r_ratio,
        "log_kron_c": log_kron,
        "log_d5_c": log_d5,
        "r_vis_kpc_c": df["sersic_sersic_vis_radius"] * arcsec_to_kpc,
        "r_nir_kpc_c": df["sersic_sersic_nir_radius"] * arcsec_to_kpc,
        "dn_c": df["sersic_sersic_nir_index"] - df["sersic_sersic_vis_index"],
        "sdss_rg_ri_c": df["sdss_petroR50_g"] / df["sdss_petroR50_i"],
        "sdss_r50_r_kpc_c": df["sdss_petroR50_r"] * arcsec_to_kpc,
        "sdss_r50_i_kpc_c": df["sdss_petroR50_i"] * arcsec_to_kpc,
        "sdss_ur_c": df["sdss_modelMag_u"] - df["sdss_modelMag_r"],
    })
    if "cen_ra" in df.columns and "cen_dec" in df.columns:
        dra = (df["RA"] - pd.to_numeric(df["cen_ra"], errors="coerce")) * np.cos(
            np.radians(0.5 * (df["DEC"] + pd.to_numeric(df["cen_dec"], errors="coerce")))
        )
        ddec = df["DEC"] - pd.to_numeric(df["cen_dec"], errors="coerce")
        rp_mpch = np.radians(np.hypot(dra, ddec)) * df["r_comov_mpch"]
        r200_mpch = 0.206 * (np.maximum(df["M_HALO"], 1e10) / 1e12) ** (1.0 / 3.0)
        derived["rp_over_r200_c"] = np.where(is_sat, rp_mpch / r200_mpch, np.nan)
    else:
        derived["rp_over_r200_c"] = pd.to_numeric(df.get("rp_over_r200", np.nan), errors="coerce")
    derived["log_rnir_c"] = np.log10(np.maximum(df["sersic_sersic_nir_radius"], 1e-3))

    overlap = [c for c in derived.columns if c in df.columns]
    if overlap:
        df = df.drop(columns=overlap)
    return pd.concat([df, derived], axis=1).copy()


def run_full_analysis(csv_path: pathlib.Path) -> dict[str, Any]:
    rng = np.random.default_rng(SEED)
    df = prepare_dataframe(csv_path)

    sc = (
        (df["Z"] > 0.01) & (df["Z"] < 0.35)
        & (df["r_ratio_c"] > 0.3) & (df["r_ratio_c"] < 3.0)
        & (df["sersic_sersic_nir_radius"] > 0.3)
        & (df["LOGMSTAR"] >= 9.5) & (df["LOGMSTAR"] < 11.5)
    )
    fd = (
        (df["Z"] > 0.01) & (df["Z"] < 0.35)
        & (df["f_feat"] > 0.5) & (df["f_face"] > 0.5)
        & df["f_bstr"].notna()
        & (df["LOGMSTAR"] >= 9.5) & (df["LOGMSTAR"] < 11.5)
    )

    sat_m = df["is_sat_b"] & (df["log_mhalo_c"] >= 13.0)
    iso_m = (~df["is_sat_b"]) & (df["N_SAT"] == 0)
    gc_m = (~df["is_sat_b"]) & (df["N_SAT"] >= 1)
    cols4 = ["LOGMSTAR", "Z", "G_R", "sersic_sersic_nir_axis_ratio"]
    tcols = ["r_ratio_c", "sersic_sersic_vis_index", "sersic_sersic_nir_index", "r_vis_kpc_c", "r_nir_kpc_c", "dn_c"]

    results: dict[str, Any] = {
        "metadata": {
            "finding_id": "euclid-dr1-desi-quenching-pathways",
            "seed": SEED,
            "n_bootstrap": N_BOOT,
            "n_total_matched": int(len(df)),
            "n_zoobot_valid": int(df["f_bstr"].notna().sum()),
            "n_structural_clean": int(sc.sum()),
            "n_face_on_disks": int(fd.sum()),
            "n_sdss_matched": int(df["sdss_fracDeV_r"].notna().sum()),
            "median_match_sep_arcsec": round(float(df["match_sep_arcsec"].median()), 4),
            "p95_match_sep_arcsec": round(float(df["match_sep_arcsec"].quantile(0.95)), 4),
            "ra_range_deg": [round(float(df["RA"].min()), 2), round(float(df["RA"].max()), 2)],
            "dec_range_deg": [round(float(df["DEC"].min()), 2), round(float(df["DEC"].max()), 2)],
            "z_median": round(float(df["Z"].median()), 4),
        }
    }

    # 1. Core 4D-matched pair tests (Satellite M_halo>=10^13 vs Isolated Central)
    results["matched_4d"] = {
        "quiescent_all": matched_pair_battery(df[sc & df["qui_b"]], cols4, tcols, sat_m, iso_m, rng),
        "quiescent_disks_s0": matched_pair_battery(df[sc & df["qui_b"] & (df["f_feat"] > 0.5)], cols4, tcols, sat_m, iso_m, rng),
        "quiescent_etg_smooth": matched_pair_battery(df[sc & df["qui_b"] & (df["f_feat"] < 0.3)], cols4, tcols, sat_m, iso_m, rng),
        "star_forming_disks": matched_pair_battery(df[sc & (~df["qui_b"]) & (df["f_feat"] > 0.5)], cols4, tcols, sat_m, iso_m, rng),
        "control_group_centrals_vs_iso": matched_pair_battery(df[sc & df["qui_b"]], cols4, ["r_ratio_c", "sersic_sersic_vis_index", "r_nir_kpc_c"], gc_m, iso_m, rng),
    }

    # 2. Exact 5D-matched pair test (adding angular log_rnir & n_NIR to rule out PSF/Sersic confounding)
    cols5 = ["LOGMSTAR", "Z", "log_rnir_c", "sersic_sersic_nir_index", "G_R"]
    results["matched_5d_psf_control"] = {
        "quiescent_all": matched_pair_battery(df[sc & df["qui_b"]], cols5, ["r_ratio_c"], sat_m, iso_m, rng, max_d=0.6),
        "quiescent_disks_s0": matched_pair_battery(df[sc & df["qui_b"] & (df["f_feat"] > 0.5)], cols5, ["r_ratio_c"], sat_m, iso_m, rng, max_d=0.6),
    }

    # 3. Large angular size check (R_NIR > 1.0", 1.5", 2.0")
    large_size = []
    for rcut in [1.0, 1.5, 2.0]:
        sub = df[sc & df["qui_b"] & (df["sersic_sersic_nir_radius"] > rcut) & (df["LOGMSTAR"] >= 10.0) & (df["LOGMSTAR"] < 11.2)]
        s_iso = sub[iso_m.loc[sub.index]]["r_ratio_c"].values
        s_sat = sub[sat_m.loc[sub.index]]["r_ratio_c"].values
        m_i, se_i, _, _ = boot_median_ci(s_iso, rng)
        m_s, se_s, _, _ = boot_median_ci(s_sat, rng)
        p_mw = float(stats.mannwhitneyu(s_iso, s_sat).pvalue)
        large_size.append({
            "r_nir_min_arcsec": rcut,
            "n_iso": int(len(s_iso)), "med_iso": round(m_i, 4), "se_iso": round(se_i, 4),
            "n_sat": int(len(s_sat)), "med_sat": round(m_s, 4), "se_sat": round(se_s, 4),
            "delta": round(m_s - m_i, 4), "mw_p": float(f"{p_mw:.3e}"),
        })
    results["large_angular_size_check"] = large_size

    # 4. Group-centric radial profile r_p / R_200 (10.0 <= logM* < 11.0, 0.02 < z < 0.30)
    rad_bins = [(0.0, 0.25), (0.25, 0.50), (0.50, 1.00), (1.00, 2.50)]
    radial_profiles: dict[str, Any] = {}
    for key, base_m in [
        ("quiescent_all", sc & df["qui_b"]),
        ("quiescent_s0_disks", sc & df["qui_b"] & (df["f_feat"] > 0.5)),
        ("sf_disks", sc & (~df["qui_b"]) & (df["f_feat"] > 0.5)),
    ]:
        sel = base_m & (df["LOGMSTAR"] >= 10.0) & (df["LOGMSTAR"] < 11.0) & (df["Z"] > 0.02) & (df["Z"] < 0.30)
        qs = df[sel & df["is_sat_b"] & (df["log_mhalo_c"] >= 13.0) & df["rp_over_r200_c"].notna()]
        bins_out = []
        for rlo, rhi in rad_bins:
            b = qs[(qs["rp_over_r200_c"] >= rlo) & (qs["rp_over_r200_c"] < rhi)]
            if len(b) >= 10:
                med_r, se_r, lo_r, hi_r = boot_median_ci(b["r_ratio_c"].values, rng)
                med_n, se_n, _, _ = boot_median_ci(b["sersic_sersic_vis_index"].values, rng)
                bins_out.append({
                    "r_lo": rlo, "r_hi": rhi,
                    "r_med": round(float(b["rp_over_r200_c"].median()), 3),
                    "n": int(len(b)),
                    "r_ratio_med": round(med_r, 4), "r_ratio_se": round(se_r, 4),
                    "r_ratio_ci95": [round(lo_r, 4), round(hi_r, 4)],
                    "n_vis_med": round(med_n, 3), "n_vis_se": round(se_n, 3),
                    "r_vis_kpc_med": round(float(b["r_vis_kpc_c"].median()), 2),
                    "r_nir_kpc_med": round(float(b["r_nir_kpc_c"].median()), 2),
                    "mean_logmstar": round(float(b["LOGMSTAR"].mean()), 3),
                })
        # Spearman trend of r_ratio with r_p/R_200 among satellites (< 2.5 R_200)
        qs_in = qs[qs["rp_over_r200_c"] < 2.5]
        sp_r, sp_p = stats.spearmanr(qs_in["rp_over_r200_c"], qs_in["r_ratio_c"])
        iso_ref = df[sel & iso_m]
        med_ir, se_ir, lo_ir, hi_ir = boot_median_ci(iso_ref["r_ratio_c"].values, rng)
        med_in, se_in, _, _ = boot_median_ci(iso_ref["sersic_sersic_vis_index"].values, rng)
        radial_profiles[key] = {
            "bins": bins_out,
            "sat_spearman_rho": round(float(sp_r), 4),
            "sat_spearman_p": float(f"{sp_p:.3e}"),
            "isolated_central_ref": {
                "n": int(len(iso_ref)),
                "r_ratio_med": round(med_ir, 4), "r_ratio_se": round(se_ir, 4),
                "r_ratio_ci95": [round(lo_ir, 4), round(hi_ir, 4)],
                "n_vis_med": round(med_in, 3), "n_vis_se": round(se_in, 3),
                "r_vis_kpc_med": round(float(iso_ref["r_vis_kpc_c"].median()), 2),
                "r_nir_kpc_med": round(float(iso_ref["r_nir_kpc_c"].median()), 2),
                "mean_logmstar": round(float(iso_ref["LOGMSTAR"].mean()), 3),
            },
        }
    results["radial_profiles_rp_r200"] = radial_profiles

    # 5. Halo-mass ladder at fixed logM* [10.0, 11.0), 0.02 < z < 0.30
    q10 = df[sc & df["qui_b"] & (df["LOGMSTAR"] >= 10.0) & (df["LOGMSTAR"] < 11.0) & (df["Z"] > 0.02) & (df["Z"] < 0.30)]
    halo_ladder = []
    for lbl, m in [
        ("Isolated Central (N_sat=0)", (~q10["is_sat_b"]) & (q10["N_SAT"] == 0)),
        ("Group Central (N_sat>=1)", (~q10["is_sat_b"]) & (q10["N_SAT"] >= 1)),
        ("Poor Group Sat (12.0-13.0)", q10["is_sat_b"] & (q10["log_mhalo_c"] >= 12.0) & (q10["log_mhalo_c"] < 13.0)),
        ("Rich Group Sat (13.0-13.8)", q10["is_sat_b"] & (q10["log_mhalo_c"] >= 13.0) & (q10["log_mhalo_c"] < 13.8)),
        ("Cluster Sat (>=13.8)", q10["is_sat_b"] & (q10["log_mhalo_c"] >= 13.8)),
    ]:
        b = q10[m]
        mr, ser, lor, hir = boot_median_ci(b["r_ratio_c"].values, rng)
        mn, sen, _, _ = boot_median_ci(b["sersic_sersic_vis_index"].values, rng)
        halo_ladder.append({
            "bin": lbl, "n": int(len(b)),
            "r_ratio_med": round(mr, 4), "r_ratio_se": round(ser, 4), "r_ratio_ci95": [round(lor, 4), round(hir, 4)],
            "n_vis_med": round(mn, 3), "n_vis_se": round(sen, 3),
            "r_nir_kpc_med": round(float(b["r_nir_kpc_c"].median()), 2),
            "mean_logmstar": round(float(b["LOGMSTAR"].mean()), 3),
        })
    results["halo_mass_ladder_quiescent"] = halo_ladder

    # 6. Independent Ground-Based Telescope Confirmation (SDSS DR18)
    sdss_ok = sc & df["qui_b"] & df["sdss_fracDeV_r"].notna() & (df["sdss_petroR50_r"] > 0.3) & (df["sdss_rg_ri_c"] > 0.3) & (df["sdss_rg_ri_c"] < 3.0)
    results["sdss_dr18_confirmation"] = {
        "quiescent_3d_matched": matched_pair_battery(
            df[sdss_ok],
            ["LOGMSTAR", "Z", "G_R"],
            ["sdss_rg_ri_c", "sdss_fracDeV_r", "sdss_r50_i_kpc_c", "sdss_r50_r_kpc_c", "r_ratio_c", "sersic_sersic_vis_index"],
            sat_m, iso_m, rng,
        )
    }

    # 7. Disjoint Sky, Redshift, and Stellar-Mass Replication Splits
    splits = {}
    for key, extra_m in [
        ("sky_west_ra_lt_190", df["RA"] < 190.0),
        ("sky_east_ra_ge_190", df["RA"] >= 190.0),
        ("low_z_lt_0p15", df["Z"] < 0.15),
        ("high_z_0p15_0p32", (df["Z"] >= 0.15) & (df["Z"] < 0.32)),
        ("mass_9p8_10p5", (df["LOGMSTAR"] >= 9.8) & (df["LOGMSTAR"] < 10.5)),
        ("mass_10p5_11p2", (df["LOGMSTAR"] >= 10.5) & (df["LOGMSTAR"] < 11.2)),
    ]:
        splits[key] = matched_pair_battery(df[sc & df["qui_b"] & extra_m], cols4, ["r_ratio_c", "sersic_sersic_vis_index", "r_nir_kpc_c"], sat_m, iso_m, rng)
    results["disjoint_splits"] = splits

    # 8. Galactic Bar Census (N = 7,826 Face-On Featured Disks)
    bar_mass_bins = []
    for mlo, mhi in [(9.5, 10.0), (10.0, 10.4), (10.4, 10.8), (10.8, 11.2), (11.2, 11.8)]:
        m = fd & (df["LOGMSTAR"] >= mlo) & (df["LOGMSTAR"] < mhi)
        sf = df[m & (~df["qui_b"])]
        qu = df[m & df["qui_b"]]
        if len(sf) >= 20 and len(qu) >= 20:
            sf_s, sf_se, _, _ = boot_mean_ci(sf["f_bstr"].values, rng)
            qu_s, qu_se, _, _ = boot_mean_ci(qu["f_bstr"].values, rng)
            sf_a, sf_ase, _, _ = boot_mean_ci(sf["f_bany"].values, rng)
            qu_a, qu_ase, _, _ = boot_mean_ci(qu["f_bany"].values, rng)
            p_str = float(stats.mannwhitneyu(sf["f_bstr"], qu["f_bstr"]).pvalue)
            p_any = float(stats.mannwhitneyu(sf["f_bany"], qu["f_bany"]).pvalue)
            bar_mass_bins.append({
                "m_lo": mlo, "m_hi": mhi, "m_mid": round(0.5 * (mlo + mhi), 2),
                "n_sf": int(len(sf)), "sf_bar_strong": round(sf_s, 4), "sf_bar_strong_se": round(sf_se, 4),
                "sf_bar_any": round(sf_a, 4), "sf_bar_any_se": round(sf_ase, 4),
                "n_q": int(len(qu)), "q_bar_strong": round(qu_s, 4), "q_bar_strong_se": round(qu_se, 4),
                "q_bar_any": round(qu_a, 4), "q_bar_any_se": round(qu_ase, 4),
                "p_strong": float(f"{p_str:.3e}"), "p_any": float(f"{p_any:.3e}"),
            })

    # Bar vs Environment at fixed (10.0 <= logM* < 11.2, Quenching state)
    bar_env: dict[str, Any] = {}
    for qk, qm in [("star_forming", ~df["qui_b"]), ("quiescent", df["qui_b"])]:
        sub = df[fd & qm & (df["LOGMSTAR"] >= 10.0) & (df["LOGMSTAR"] < 11.2)]
        env_bins = []
        for elbl, em in [
            ("Isolated (N_sat=0)", (~sub["is_sat_b"]) & (sub["N_SAT"] == 0)),
            ("Group (13-14)", (sub["log_mhalo_c"] >= 13.0) & (sub["log_mhalo_c"] < 14.0)),
            ("Cluster (>=14)", sub["log_mhalo_c"] >= 14.0),
            ("All Satellites", sub["is_sat_b"]),
        ]:
            b = sub[em]
            ms, ses, _, _ = boot_mean_ci(b["f_bstr"].values, rng)
            ma, sea, _, _ = boot_mean_ci(b["f_bany"].values, rng)
            env_bins.append({
                "env": elbl, "n": int(len(b)),
                "bar_strong": round(ms, 4), "bar_strong_se": round(ses, 4),
                "bar_any": round(ma, 4), "bar_any_se": round(sea, 4),
            })
        r_d5, p_d5 = stats.spearmanr(sub["log_d5_c"], sub["f_bstr"], nan_policy="omit")
        r_mh, p_mh = stats.spearmanr(sub["log_mhalo_c"], sub["f_bstr"], nan_policy="omit")
        bar_env[qk] = {
            "n_total": int(len(sub)),
            "bins": env_bins,
            "spearman_d5": {"rho": round(float(r_d5), 4), "p": float(f"{p_d5:.3e}")},
            "spearman_mhalo": {"rho": round(float(r_mh), 4), "p": float(f"{p_mh:.3e}")},
        }

    # SDSS (u-r) independent color vs Euclid bar_strong
    fd_sdss = fd & (df["sdss_ur_c"] > 0.5) & (df["sdss_ur_c"] < 4.5)
    sub_ur = df[fd_sdss]
    r_ur, p_ur = stats.spearmanr(sub_ur["sdss_ur_c"], sub_ur["f_bstr"])
    sdss_ur_bins = []
    for ulo, uhi in [(1.0, 1.8), (1.8, 2.2), (2.2, 2.6), (2.6, 3.5)]:
        b = sub_ur[(sub_ur["sdss_ur_c"] >= ulo) & (sub_ur["sdss_ur_c"] < uhi)]
        ms, ses, _, _ = boot_mean_ci(b["f_bstr"].values, rng)
        ma, sea, _, _ = boot_mean_ci(b["f_bany"].values, rng)
        sdss_ur_bins.append({
            "ur_lo": ulo, "ur_hi": uhi, "n": int(len(b)),
            "bar_strong": round(ms, 4), "bar_strong_se": round(ses, 4),
            "bar_any": round(ma, 4), "bar_any_se": round(sea, 4),
        })

    results["bar_census"] = {
        "n_face_on_disks_total": int(fd.sum()),
        "by_mass_and_quenching": bar_mass_bins,
        "by_environment_at_fixed_quenching": bar_env,
        "sdss_ur_confirmation": {
            "n": int(len(sub_ur)),
            "spearman_rho": round(float(r_ur), 4),
            "spearman_p": float(f"{p_ur:.3e}"),
            "bins": sdss_ur_bins,
        },
        "ols_all_disks_bar_strong": ols_standardized(
            df[fd], "f_bstr", ["qui_num", "G_R", "LOGMSTAR", "Z", "is_sat_num", "log_d5_c", "log_mhalo_c", "f_bdom"]
        ),
        "ols_sf_disks_bar_strong": ols_standardized(
            df[fd & (~df["qui_b"])], "f_bstr", ["G_R", "LOGMSTAR", "Z", "is_sat_num", "log_d5_c", "log_mhalo_c", "f_bdom"]
        ),
        "ols_q_disks_bar_strong": ols_standardized(
            df[fd & df["qui_b"]], "f_bstr", ["G_R", "LOGMSTAR", "Z", "is_sat_num", "log_d5_c", "log_mhalo_c", "f_bdom"]
        ),
    }

    # 9. Multivariate OLS for log(R_VIS / R_NIR) controlling for independent log_kron
    results["ols_r_ratio"] = {
        "quiescent_all": ols_standardized(
            df[sc & df["qui_b"]], "log_r_ratio_c",
            ["is_sat_num", "log_d5_c", "LOGMSTAR", "Z", "log_kron_c", "sersic_sersic_nir_axis_ratio", "G_R"],
        ),
        "sf_disks": ols_standardized(
            df[sc & (~df["qui_b"]) & (df["f_feat"] > 0.5)], "log_r_ratio_c",
            ["is_sat_num", "log_d5_c", "LOGMSTAR", "Z", "log_kron_c", "sersic_sersic_nir_axis_ratio", "G_R"],
        ),
    }

    # 10. Select clean, bright flagship benchmark galaxies across all 4 regimes!
    flagships = []
    # (a) Bright isolated compacted S0s (high R_VIS/R_NIR, high n_VIS, SDSS matched)
    iso_s0 = df[
        sc & df["qui_b"] & iso_m & (df["f_feat"] > 0.60) & (df["f_face"] > 0.55)
        & (df["LOGMSTAR"] >= 10.3) & (df["LOGMSTAR"] <= 10.9) & (df["Z"] < 0.22)
        & (df["r_ratio_c"] > 1.28) & (df["r_ratio_c"] < 1.55) & df["sdss_fracDeV_r"].notna()
    ].sort_values("APP_MAG_R").head(3)
    clu_s0 = df[
        sc & df["qui_b"] & df["is_sat_b"] & (df["log_mhalo_c"] >= 13.8) & (df["rp_over_r200_c"] < 0.35)
        & (df["f_feat"] > 0.60) & (df["f_face"] > 0.55)
        & (df["LOGMSTAR"] >= 10.3) & (df["LOGMSTAR"] <= 10.9) & (df["Z"] < 0.22)
        & (df["r_ratio_c"] > 0.95) & (df["r_ratio_c"] < 1.14) & df["sdss_fracDeV_r"].notna()
    ].sort_values("APP_MAG_R").head(3)
    bar_q = df[
        fd & df["qui_b"] & (df["f_bstr"] > 0.70) & (df["LOGMSTAR"] >= 10.3) & (df["LOGMSTAR"] <= 10.9)
        & (df["Z"] < 0.18) & df["sdss_fracDeV_r"].notna()
    ].sort_values("APP_MAG_R").head(2)
    sf_d = df[
        fd & (~df["qui_b"]) & (df["f_bany"] < 0.20) & (df["LOGMSTAR"] >= 10.3) & (df["LOGMSTAR"] <= 10.8)
        & (df["Z"] < 0.18) & df["sdss_fracDeV_r"].notna()
    ].sort_values("APP_MAG_R").head(2)

    for tag, grp in [
        ("Isolated compacted S0", iso_s0),
        ("Cluster-core satellite S0", clu_s0),
        ("Strongly barred quenched S0", bar_q),
        ("Unbarred star-forming disk", sf_d),
    ]:
        for _, r in grp.iterrows():
            flagships.append({
                "archetype": tag,
                "euclid_object_id": str(r["object_id"]),
                "desi_targetid": str(int(r["TARGETID"])),
                "ra_deg": round(float(r["RA"]), 5),
                "dec_deg": round(float(r["DEC"]), 5),
                "z_spec": round(float(r["Z"]), 5),
                "log_mstar": round(float(r["LOGMSTAR"]), 3),
                "log_mhalo": round(float(r["log_mhalo_c"]), 2),
                "is_sat": bool(r["is_sat_b"]),
                "rp_over_r200": round(float(r["rp_over_r200_c"]), 3) if np.isfinite(r["rp_over_r200_c"]) else "",
                "g_minus_r": round(float(r["G_R"]), 3),
                "r_vis_kpc": round(float(r["r_vis_kpc_c"]), 2),
                "r_nir_kpc": round(float(r["r_nir_kpc_c"]), 2),
                "r_vis_over_r_nir": round(float(r["r_ratio_c"]), 4),
                "n_vis": round(float(r["sersic_sersic_vis_index"]), 2),
                "n_nir": round(float(r["sersic_sersic_nir_index"]), 2),
                "p_bar_strong": round(float(r["f_bstr"]), 3),
                "sdss_rg_ri": round(float(r["sdss_rg_ri_c"]), 3) if np.isfinite(r["sdss_rg_ri_c"]) else "",
            })

    with open(HERE / "flagship_galaxies.csv", "w", newline="", encoding="utf-8") as f:
        if flagships:
            w = csv.DictWriter(f, fieldnames=list(flagships[0].keys()))
            w.writeheader()
            w.writerows(flagships)

    with open(HERE / "results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print(f"Wrote {HERE / 'results.json'} and {HERE / 'flagship_galaxies.csv'} ({len(flagships)} flagships)", flush=True)
    return results


def verify_committed() -> None:
    res_path = HERE / "results.json"
    flag_path = HERE / "flagship_galaxies.csv"
    assert res_path.exists(), f"Missing {res_path}"
    assert flag_path.exists(), f"Missing {flag_path}"
    res = json.loads(res_path.read_text(encoding="utf-8"))
    meta = res["metadata"]
    q_all = res["matched_4d"]["quiescent_all"]
    q_s0 = res["matched_4d"]["quiescent_disks_s0"]
    sdss = res["sdss_dr18_confirmation"]["quiescent_3d_matched"]
    bars = res["bar_census"]["ols_all_disks_bar_strong"]["terms"]
    prof_s0 = res["radial_profiles_rp_r200"]["quiescent_s0_disks"]
    vals = [b["r_ratio_med"] for b in prof_s0["bins"]] + [prof_s0["isolated_central_ref"]["r_ratio_med"]]

    assert meta["n_total_matched"] == 16437
    assert q_all["metrics"]["r_ratio_c"]["wilcoxon_p"] < 1e-8
    assert q_all["metrics"]["sersic_sersic_vis_index"]["wilcoxon_p"] < 1e-7
    assert sdss["metrics"]["sdss_rg_ri_c"]["wilcoxon_p"] < 1e-4
    assert bars["G_R"]["p"] < 1e-15
    assert bars["is_sat_num"]["p"] > 0.2
    assert bars["log_d5_c"]["p"] > 0.5
    assert all(vals[i] < vals[i + 1] for i in range(len(vals) - 1)), f"Non-monotonic S0 profile: {vals}"

    print("VERIFICATION PASSED:")
    print(f"  N_total = {meta['n_total_matched']:,} Euclid DR1 x DESI DR1 BGS galaxies (SDSS DR18: {meta['n_sdss_matched']:,})")
    print(f"  4D-matched Quiescent ALL (N={q_all['n_matched']:,}): R_VIS/R_NIR Sat={q_all['metrics']['r_ratio_c']['treat_median']:.4f} vs Iso={q_all['metrics']['r_ratio_c']['ctrl_median']:.4f} (Wilcoxon p={q_all['metrics']['r_ratio_c']['wilcoxon_p']:.2e})")
    print(f"  4D-matched Quiescent ALL n_VIS: Sat={q_all['metrics']['sersic_sersic_vis_index']['treat_median']:.3f} vs Iso={q_all['metrics']['sersic_sersic_vis_index']['ctrl_median']:.3f} (t={q_all['metrics']['sersic_sersic_vis_index']['t_stat']}, p={q_all['metrics']['sersic_sersic_vis_index']['t_p']:.2e})")
    print(f"  4D-matched Quiescent S0s (N={q_s0['n_matched']:,}): R_VIS/R_NIR Sat={q_s0['metrics']['r_ratio_c']['treat_median']:.4f} vs Iso={q_s0['metrics']['r_ratio_c']['ctrl_median']:.4f} (Wilcoxon p={q_s0['metrics']['r_ratio_c']['wilcoxon_p']:.2e})")
    print(f"  Monotonic S0 r_p/R_200 profile: {' -> '.join(f'{v:.4f}' for v in vals)}")
    print(f"  Independent SDSS DR18 (N={sdss['n_matched']:,}): petroR50 g/i Sat={sdss['metrics']['sdss_rg_ri_c']['treat_median']:.4f} vs Iso={sdss['metrics']['sdss_rg_ri_c']['ctrl_median']:.4f} (Wilcoxon p={sdss['metrics']['sdss_rg_ri_c']['wilcoxon_p']:.2e})")
    print(f"  Face-on Disk Bars (N={res['bar_census']['n_face_on_disks_total']:,}): G_R t={bars['G_R']['t']} (p={bars['G_R']['p']:.2e}), is_sat p={bars['is_sat_num']['p']:.2e}, d5 p={bars['log_d5_c']['p']:.2e}")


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
