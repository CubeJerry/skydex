#!/usr/bin/env python3
"""
Single-source-of-truth analysis script for:
  "Damped Merger-Associated Star Formation, Enhanced Optical Asymmetry, and N2-Index
   Depression at Cosmic Noon: 78,099 Spectroscopic Close Galaxy Pairs Across 1.06 Million
   Euclid DR1-Foundation Galaxies and the SDSS Legacy/MPA-JHU Local Benchmark"
  (Skydex ID: euclid-dr1-cosmic-noon-merger-physics)

Implements:
  1. Redshift-space spectroscopic pair identification across EDFN, EDFS, EDFF
     (Euclid DR1-Foundation, N = 1,065,438; ~52.7 deg^2 designed / ~76.8 deg^2 >=1-pass
     Deep Survey area; verified 1:1 unique object_id after spe_rank = 0) and NGC
     (SDSS-I/II Legacy + MPA-JHU galSpecExtra/galSpecLine via DR18 SkyServer, N = 155,275)
     with strict angular floor (theta >= 2.0" in Euclid, >11.1 effective 0.18" VIS PSF
     FWHMs; >= 5.0" in SDSS) and major-pair mass ratio 0.25 <= q <= 1 (|Delta log M_*| <= 0.602).
  2. Unbiased K=10 exact (field, z, logM) matched star-forming-selected isolated
     twin controls (mean-vs-mean + median-vs-median cross-check) and matched
     pseudo-pair conditional-exchangeability placebo verification.
  3. Identical-theta velocity-offset projected nulls (3,000 <= |dv| < 15,000 km/s),
     2,000-iteration connected-component cluster-robust bootstraps over Union-Find
     connected components, AND exact two-way cluster-aware SEs accounting for BOTH
     pair connected components and cross-component isolated-twin reuse across all K=10 twins.
  4. Direct NISP slitless spectroscopy filtered strictly to official Euclid
     DR1-Foundation single-grism RGS Gaussian fits (spe_line_qual_gf IN {212, 252};
     Le Brun et al. 2026 Appendix D), eliminating unreliable (281/282) and mixed-grism
     entries, with dedicated audits for:
       - strict spe_line_qual_gf == 212 ("Good measure")
       - joint Halpha+[NII] complex SNR (spe_line_snr_gf >= 8 and >= 10)
       - TRUE individual line flux significance F([NII])/sigma_F([NII]) >= 2 and >= 3
         (explicitly auditing the shared-SNR behavior of spe_line_snr_gf)
       - N2 angular-separation (theta >= 3", >= 4") and PA-quadrant diagnostics
       - split across the z = 1.08 BGS+RGS / RGS-only transition
       - Direct-Integration (DI) alternative extraction-method check
       - Ha_broad AGN & doublet-corrected high-N2 exclusion
       - Horvitz-Thompson inclusion-probability weighted descriptive exponential fits
  5. Official Euclid DR1-Foundation spectroscopic & detection quality audits:
       - baseline spe_z_rel > 0.05 on both pair members (~95.8% retention)
       - clean SPE+MER+PHZ (spe_class='galaxy', error_flags=0, det_quality_flag=0, phz_flags=0)
       - author-defined stringent SPE-quality subset (spe_z_prob>=0.999, spe_z_rel>=0.5,
         spe_npix>800, spe_n_dith_med>=15, |z_ph-z|/(1+z)<0.05 on both members)
       - per-pair propagated velocity error sigma_dv < 100 km/s & |dv| < 300 km/s
       - empirically fitted (z, logM) main-sequence selection check
  6. Unbiased ALL-candidate-edge line-of-sight velocity profile (0 to 15,000 km/s,
     retaining every projected major-mass-ratio candidate without minimum-|dv| order-statistic
     bias, plus a low-error sigma_dv < 100 km/s subset), fixed-angular-scale & matched
     (theta, z, M_*, q) cell-by-cell robustness tests, primary internal Euclid cosmic
     evolution (z = 0.71 -> 1.08 -> 1.57 at a common r_p in [17.5, 50) kpc floor), and an
     SDSS 55" fibre-collision plate-overlap audit for the provisional ~8.5-Gyr local anchor.

Usage:
  # Inspect/verify committed results.json offline:
  python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py

  # Export deterministic target IDs for direct NISP emission-line fetch:
  python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py --cache-dir <dir> --export-line-targets

  # Full end-to-end recomputation from downloaded catalogs:
  python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/analyze.py --cache-dir <dir> --recompute
"""
from __future__ import annotations

import argparse
import json
import math
import pathlib
import sys
import warnings
from typing import Any

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.spatial import cKDTree
from scipy.stats import chi2

HERE = pathlib.Path(__file__).resolve().parent
C_KMS = 299792.458

# Pre-registered analysis constants
THETA_MIN_EUCLID = 2.0        # > 11.1 effective 0.18" Euclid VIS PSF FWHMs
THETA_MIN_SDSS = 5.0          # Clean resolved separation in SDSS
DV_PHYS_MAX = 500.0           # km/s, primary physical pair window
DV_ISO_EXCLUSION = 1500.0     # km/s, exclusion window for isolated controls & null hosts
DV_NULL_LO = 3000.0           # km/s, velocity-offset null lower bound
DV_NULL_HI = 15000.0          # km/s, velocity-offset null upper bound
RP_ISO_EXCLUSION = 300.0      # kpc, isolation radius
DMASS_MAJOR_MAX = 0.60206     # 0.25 <= q <= 1 (log10(4) = 0.60206)
DMASS_MINOR_MAX = 1.0         # 0.10 <= q < 0.25
K_CTRL = 10                   # matched isolated twins per galaxy

# Star-forming-selected log(sSFR/yr^-1) thresholds by epoch
SF_CUT_SDSS = -10.8           # z = 0.03-0.12 (~51% of mass-selected SDSS)
SF_CUT_EUCLID_IZ = -10.3      # z = 0.30-0.85
SF_CUT_EUCLID_CN = -10.0      # z = 0.85-1.85 (~93% of Euclid Cosmic Noon)

RP_BINS = [(12.0, 25.0), (25.0, 50.0), (50.0, 100.0), (100.0, 175.0), (175.0, 280.0)]
DV_BINS = [(0.0, 100.0), (100.0, 250.0), (250.0, 500.0), (500.0, 1000.0), (1000.0, 2500.0), (2500.0, 3000.0), (3000.0, 15000.0)]
THETA_BINS = [(2.0, 3.0), (3.0, 4.0), (4.0, 6.0), (6.0, 10.0), (10.0, 20.0)]


def build_cosmo_interp() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Flat LCDM (H0=70, Om=0.3, OL=0.7): angular scale (kpc/arcsec) and lookback time (Gyr)."""
    z_grid = np.linspace(0.0, 2.5, 5001)
    ez = np.sqrt(0.3 * (1.0 + z_grid) ** 3 + 0.7)
    hz = 70.0 * ez
    dc_mpc = np.cumsum(np.r_[0.0, 0.5 * (C_KMS / hz[:-1] + C_KMS / hz[1:]) * np.diff(z_grid)])
    da_kpc_per_as = (dc_mpc / (1.0 + z_grid)) * 1000.0 / 206264.806247
    # t_H = 1/H0 in Gyr: 3.08567758e19 km / 70 km/s / (365.25*86400*1e9 s/Gyr) = 13.96846 Gyr
    t_h_gyr = 3.08567758149e19 / 70.0 / (365.25 * 86400.0 * 1e9)
    dt_dz = t_h_gyr / ((1.0 + z_grid) * ez)
    tlb_gyr = np.cumsum(np.r_[0.0, 0.5 * (dt_dz[:-1] + dt_dz[1:]) * np.diff(z_grid)])
    return z_grid, da_kpc_per_as, tlb_gyr


Z_GRID, DA_GRID, TLB_GRID = build_cosmo_interp()


def da_kpc_per_arcsec(z: np.ndarray) -> np.ndarray:
    return np.interp(z, Z_GRID, DA_GRID)


def lookback_gyr(z: float) -> float:
    return float(np.interp(z, Z_GRID, TLB_GRID))


def safe_nanmean(arr: np.ndarray, axis: int = 1) -> np.ndarray:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return np.nanmean(arr, axis=axis)


def safe_nanmedian(arr: np.ndarray, axis: int = 1) -> np.ndarray:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return np.nanmedian(arr, axis=axis)


def assign_connected_components(
    g_ids: np.ndarray,
    n_ids: np.ndarray,
    prefix: str,
) -> np.ndarray:
    """
    Assign each directed edge (g_id -> n_id) to its Union-Find connected component
    in the galaxy-pair graph so galaxies shared across multiple pairs are always
    resampled together during bootstrapping.
    """
    parent: dict[int, int] = {}

    def find(x: int) -> int:
        r = x
        while parent[r] != r:
            r = parent[r]
        while parent[x] != r:
            nxt = parent[x]
            parent[x] = r
            x = nxt
        return r

    for a, b in zip(g_ids.tolist(), n_ids.tolist()):
        if a not in parent:
            parent[a] = a
        if b not in parent:
            parent[b] = b
        ra, rb = find(a), find(b)
        if ra != rb:
            if ra < rb:
                parent[rb] = ra
            else:
                parent[ra] = rb

    roots = [f"{prefix}{find(a)}" for a in g_ids.tolist()]
    return np.array(roots, dtype=object)


def clustered_bootstrap_ci(
    vals: np.ndarray,
    cluster_ids: np.ndarray,
    stat: str = "mean",
    n_boot: int = 2000,
    seed: int = 42,
) -> dict[str, Any]:
    """Connected-component cluster-robust bootstrap mean/median, SE, and 95% CI."""
    ok = np.isfinite(vals)
    v = vals[ok]
    c = cluster_ids[ok]
    if len(v) < 5:
        return {"est": float("nan"), "se": float("nan"), "ci_lo": float("nan"), "ci_hi": float("nan"), "n": int(len(v)), "n_clusters": 0}
    uniq_c, inv = np.unique(c, return_inverse=True)
    n_cl = len(uniq_c)
    order = np.argsort(inv)
    v_ord = v[order]
    inv_ord = inv[order]
    starts = np.searchsorted(inv_ord, np.arange(n_cl))
    ends = np.r_[starts[1:], len(v_ord)]
    lengths = ends - starts

    rng = np.random.default_rng(seed)
    est = float(np.mean(v)) if stat == "mean" else float(np.median(v))

    if stat == "mean":
        cl_sums = np.add.reduceat(v_ord, starts)
        boots = np.empty(n_boot, dtype=float)
        step = 250
        for b0 in range(0, n_boot, step):
            b1 = min(b0 + step, n_boot)
            idx = rng.integers(0, n_cl, size=(b1 - b0, n_cl))
            boots[b0:b1] = cl_sums[idx].sum(axis=1) / lengths[idx].sum(axis=1)
    else:
        boots = np.empty(n_boot, dtype=float)
        for b in range(n_boot):
            pick = rng.integers(0, n_cl, size=n_cl)
            sampled = np.concatenate([v_ord[starts[k] : ends[k]] for k in pick])
            boots[b] = float(np.median(sampled))
    return {
        "est": est,
        "se": float(np.std(boots, ddof=1)),
        "ci_lo": float(np.percentile(boots, 2.5)),
        "ci_hi": float(np.percentile(boots, 97.5)),
        "n": int(len(v)),
        "n_clusters": int(n_cl),
    }


def two_way_twin_reuse_se(
    vals: np.ndarray,
    comp_ids: np.ndarray,
    ctrl_matrix: np.ndarray,
    comp_boot_se: float,
    ctrl_resid_var: float | None = None,
) -> tuple[float, float]:
    """
    Two-way control-reuse covariance correction accounting for BOTH pair connected
    components (via comp_boot_se) AND cross-component reuse of isolated control twins
    across all K controls under independent, homoscedastic control residuals:
      Var(y_bar) = Var_comp + (1 / (N^2 K^2)) * sum_m (u_m^2 - sum_g u_{m,g}^2) * sigma_c^2
    where u_m is total usage of control m in the bin, u_{m,g} is usage within component g,
    and sigma_c^2 is either supplied directly from the empirical isolated control residual
    variance or approximated as Var(y) / (1 + 1/K).
    Returns (se_twoway, inflation_ratio).
    """
    ok = np.isfinite(vals)
    v = vals[ok]
    n = len(v)
    if n < 10 or not np.isfinite(comp_boot_se) or comp_boot_se <= 0:
        return comp_boot_se, 1.0
    cm = ctrl_matrix[ok]
    k_ctrl = cm.shape[1]
    c_flat = cm.ravel()
    _, g_inv = np.unique(comp_ids[ok], return_inverse=True)
    g_rep = np.repeat(g_inv, k_ctrl)

    _, u_tot = np.unique(c_flat, return_counts=True)
    sum_u2 = float(np.sum(u_tot.astype(np.float64) ** 2))

    _, ctrl_inv = np.unique(c_flat, return_inverse=True)
    pair_key = g_rep.astype(np.int64) * (len(u_tot) + 1) + ctrl_inv.astype(np.int64)
    _, u_cg = np.unique(pair_key, return_counts=True)
    sum_ucg2 = float(np.sum(u_cg.astype(np.float64) ** 2))

    cross_reuse = max(sum_u2 - sum_ucg2, 0.0)
    sigma_c2 = ctrl_resid_var if (ctrl_resid_var is not None and np.isfinite(ctrl_resid_var) and ctrl_resid_var > 0) else (float(np.var(v, ddof=1)) / (1.0 + 1.0 / k_ctrl))
    var_cross = (cross_reuse / ((float(n) * float(k_ctrl)) ** 2)) * sigma_c2
    se_tw = math.sqrt(comp_boot_se ** 2 + var_cross)
    return se_tw, (se_tw / comp_boot_se)


def extract_field_pairs_and_controls(
    df: pd.DataFrame,
    field_name: str,
    is_sdss: bool = False,
    sf_only: bool = True,
    match_nser: bool = False,
    dphz_max: float | None = None,
    empirical_sfms: bool = False,
    return_diagnostics: bool = False,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame] | tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, dict[str, Any]]:
    """
    For one contiguous sky field:
      - Use ALL galaxies to define strict physical isolation (no neighbor within
        300 kpc, |dv|<1500 km/s, |dlogM|<=1.0, and no projected blend within 8" [Euclid] / 20" [SDSS]).
      - When sf_only=True, restrict pair galaxies AND the isolated twin-control pool to
        star-forming-selected galaxies using epoch-matched sSFR cuts (or an empirically
        fitted (z, logM) main sequence ridge - 0.5 dex when empirical_sfms=True).
      - Build a NON-CIRCULAR velocity-profile sample (r_p in [12, 50) kpc, |dv| < 15,000 km/s)
        by selecting each galaxy's minimum-|dv| major neighbor independently of 500 km/s.
      - Match every pair, velocity-profile, and velocity-offset-null galaxy to K=10
        isolated twins in (z, logM) [or (z, logM, log10 n_ser)].
      - Assign connected-component cluster IDs (comp_uid) via Union-Find over galaxy IDs.
    """
    df = df.reset_index(drop=True).copy()
    if "ssfr" not in df.columns:
        df["ssfr"] = df["log_sfr"] - df["logm"]
    if (not is_sdss) and (dphz_max is not None):
        dphz = np.abs(df["phz_median"].values - df["z"].values) / (1.0 + df["z"].values)
        df = df[dphz < dphz_max].reset_index(drop=True)

    z = df["z"].values.astype(float)
    z_err = df["z_err"].values.astype(float) if "z_err" in df.columns else np.full(len(df), np.nan)
    ra = df["ra"].values.astype(float)
    dec = df["dec"].values.astype(float)
    logm = df["logm"].values.astype(float)
    ssfr = df["ssfr"].values.astype(float)
    da = da_kpc_per_arcsec(z)
    theta_min = THETA_MIN_SDSS if is_sdss else THETA_MIN_EUCLID

    if empirical_sfms and not is_sdss:
        # Fit empirical median log(sSFR) ridge in (z, logM) cells and keep > ridge - 0.50 dex
        z_bin = np.floor((z - 0.30) / 0.15).astype(int)
        m_bin = np.floor((logm - 9.0) / 0.25).astype(int)
        cell = z_bin * 100 + m_bin
        tmp = pd.DataFrame({"cell": cell, "ssfr": ssfr})
        ridge = tmp.groupby("cell")["ssfr"].transform("median").values
        is_sf = ssfr > (ridge - 0.50)
    elif is_sdss:
        is_sf = ssfr > SF_CUT_SDSS
    else:
        is_sf = np.where(z >= 0.85, ssfr > SF_CUT_EUCLID_CN, ssfr > SF_CUT_EUCLID_IZ)

    ra_r, dec_r = np.deg2rad(ra), np.deg2rad(dec)
    xyz = np.column_stack([np.cos(dec_r) * np.cos(ra_r), np.cos(dec_r) * np.sin(ra_r), np.sin(dec_r)])
    tree = cKDTree(xyz)

    max_theta_as = 310.0 / float(np.min(da))
    max_chord = 2.0 * math.sin(0.5 * math.radians(max_theta_as / 3600.0))
    pairs = tree.query_pairs(r=max_chord, output_type="ndarray")
    if len(pairs) == 0:
        empty = (pd.DataFrame(), pd.DataFrame(), pd.DataFrame())
        return (*empty, {}) if return_diagnostics else empty

    i = pairs[:, 0]
    j = pairs[:, 1]
    cos_d = np.cos(0.5 * (dec_r[i] + dec_r[j]))
    dra_as = (ra[j] - ra[i]) * cos_d * 3600.0
    ddec_as = (dec[j] - dec[i]) * 3600.0
    sep_as = np.hypot(dra_as, ddec_as)
    pa_deg = np.rad2deg(np.arctan2(dra_as, ddec_as)) % 180.0
    z_mean = 0.5 * (z[i] + z[j])
    dv = C_KMS * np.abs(z[j] - z[i]) / (1.0 + z_mean)
    sigma_dv = C_KMS * np.hypot(z_err[i], z_err[j]) / (1.0 + z_mean)
    rp_i = sep_as * da[i]
    rp_j = sep_as * da[j]
    rp_mid = sep_as * 0.5 * (da[i] + da[j])
    dmass = np.abs(logm[j] - logm[i])

    # Strict isolation mask computed using ALL galaxies (SF + quiescent)
    has_phys_nbr = np.zeros(len(df), dtype=bool)
    m_iso_phys = (dv < DV_ISO_EXCLUSION) & (rp_mid < RP_ISO_EXCLUSION) & (dmass <= DMASS_MINOR_MAX)
    has_phys_nbr[i[m_iso_phys]] = True
    has_phys_nbr[j[m_iso_phys]] = True

    has_proj_blend = np.zeros(len(df), dtype=bool)
    blend_cut = 20.0 if is_sdss else 8.0
    m_blend = sep_as < blend_cut
    has_proj_blend[i[m_blend]] = True
    has_proj_blend[j[m_blend]] = True

    iso_mask = (~has_phys_nbr) & (~has_proj_blend)
    if sf_only:
        iso_mask = iso_mask & is_sf
    if match_nser and "n_ser" in df.columns:
        iso_mask = iso_mask & np.isfinite(df["n_ser"].values) & (df["n_ser"].values > 0.05)
    iso_idx = np.where(iso_mask)[0]

    dz_scale = 0.008 if is_sdss else 0.03
    dm_scale = 0.08
    dz_tol = 0.015 if is_sdss else 0.05
    dm_tol = 0.12

    if match_nser and "n_ser" in df.columns:
        log_nser_all = np.log10(np.clip(df["n_ser"].values.astype(float), 0.1, 10.0))
        ctrl_coords = np.column_stack([z[iso_idx] / dz_scale, logm[iso_idx] / dm_scale, log_nser_all[iso_idx] / 0.12])
    else:
        log_nser_all = None
        ctrl_coords = np.column_stack([z[iso_idx] / dz_scale, logm[iso_idx] / dm_scale])
    ctrl_tree = cKDTree(ctrl_coords)

    # Symmetrized directed pair arrays
    ii = np.concatenate([i, j])
    jj = np.concatenate([j, i])
    sep_d = np.concatenate([sep_as, sep_as])
    pa_d = np.concatenate([pa_deg, pa_deg])
    dv_d = np.concatenate([dv, dv])
    sdv_d = np.concatenate([sigma_dv, sigma_dv])
    rp_d = np.concatenate([rp_i, rp_j])
    rp_m_d = np.concatenate([rp_mid, rp_mid])
    dm_d = np.concatenate([dmass, dmass])
    pair_uid_base = np.arange(len(pairs), dtype=np.int64)
    puid_d = np.concatenate([pair_uid_base, pair_uid_base])

    sf_edge = is_sf[ii] if sf_only else np.ones(len(ii), dtype=bool)
    if match_nser and "n_ser" in df.columns:
        sf_edge = sf_edge & np.isfinite(df["n_ser"].values[ii]) & (df["n_ser"].values[ii] > 0.05)

    def _assemble_edge_df(pick: np.ndarray, rp_arr_full: np.ndarray, sample_tag: str, mult_map: dict[int, int]) -> pd.DataFrame:
        g_idx = ii[pick]
        n_idx = jj[pick]
        out = df.iloc[g_idx].copy().reset_index(drop=True)
        out["sample"] = sample_tag
        out["field"] = field_name
        out["gal_idx"] = g_idx
        out["nbr_idx"] = n_idx
        out["nbr_object_id"] = df["object_id"].values[n_idx]
        out["nbr_ra"] = ra[n_idx]
        out["nbr_dec"] = dec[n_idx]
        out["nbr_z"] = z[n_idx]
        out["nbr_z_err"] = z_err[n_idx]
        out["nbr_logm"] = logm[n_idx]
        out["sep_as"] = sep_d[pick]
        out["pa_deg"] = pa_d[pick]
        out["rp_kpc"] = rp_arr_full[pick]
        out["dv_kms"] = dv_d[pick]
        out["sigma_dv_kms"] = sdv_d[pick]
        out["dlogm"] = dm_d[pick]
        out["is_major"] = dm_d[pick] <= DMASS_MAJOR_MAX
        out["n_nbr_candidates"] = [mult_map[int(g)] for g in g_idx]
        if "z_rel" in df.columns:
            out["nbr_z_rel"] = df["z_rel"].values[n_idx]
        if "z_prob" in df.columns:
            out["nbr_z_prob"] = df["z_prob"].values[n_idx]
        if "spe_n_dith_med" in df.columns:
            out["nbr_n_dith_med"] = df["spe_n_dith_med"].values[n_idx]
        if "spe_npix" in df.columns:
            out["nbr_npix"] = df["spe_npix"].values[n_idx]
        if "det_quality_flag" in df.columns:
            out["nbr_det_quality_flag"] = df["det_quality_flag"].values[n_idx]
        if "spe_class" in df.columns:
            out["nbr_spe_class"] = df["spe_class"].values[n_idx]
        if "spe_error_flag" in df.columns:
            out["nbr_spe_error_flag"] = df["spe_error_flag"].values[n_idx]
        if "spe_gal_error_flag" in df.columns:
            out["nbr_spe_gal_error_flag"] = df["spe_gal_error_flag"].values[n_idx]
        if "phz_flags" in df.columns:
            out["nbr_phz_flags"] = df["phz_flags"].values[n_idx]
        if "phz_median" in df.columns:
            out["nbr_phz_median"] = df["phz_median"].values[n_idx]

        tag_mid = "_null_" if sample_tag == "vel_null" else ("_vel_" if sample_tag == "vel_profile" else "_")
        out["pair_uid"] = field_name + tag_mid + puid_d[pick].astype(str)
        out["comp_uid"] = assign_connected_components(
            out["object_id"].astype(np.int64).values,
            out["nbr_object_id"].astype(np.int64).values,
            prefix=f"{field_name}{tag_mid}c",
        )
        return out

    def build_nearest(edge_mask: np.ndarray, rank_arr_full: np.ndarray, rp_arr_full: np.ndarray, sample_tag: str) -> pd.DataFrame:
        idx_e = np.where(edge_mask)[0]
        if len(idx_e) == 0:
            return pd.DataFrame()
        g_arr = ii[idx_e]
        k_arr = rank_arr_full[idx_e]
        order = np.lexsort((k_arr, g_arr))
        g_s = g_arr[order]
        first = np.r_[True, g_s[1:] != g_s[:-1]]
        pick = idx_e[order[first]]
        uniq_g, cnt_g = np.unique(g_arr, return_counts=True)
        mult_map = dict(zip(uniq_g.tolist(), cnt_g.tolist()))
        return _assemble_edge_df(pick, rp_arr_full, sample_tag, mult_map)

    def build_all_edges(edge_mask: np.ndarray, rp_arr_full: np.ndarray, sample_tag: str) -> pd.DataFrame:
        """Retain EVERY candidate edge without minimum-|dv| selection (eliminating order-statistic bias)."""
        idx_e = np.where(edge_mask)[0]
        if len(idx_e) == 0:
            return pd.DataFrame()
        g_arr = ii[idx_e]
        uniq_g, cnt_g = np.unique(g_arr, return_counts=True)
        mult_map = dict(zip(uniq_g.tolist(), cnt_g.tolist()))
        return _assemble_edge_df(idx_e, rp_arr_full, sample_tag, mult_map)

    # A. Primary physical pairs (|dv| < 500, r_p in [12, 280), theta >= theta_min, 0.10 <= q <= 1)
    m_phys = (dv_d < DV_PHYS_MAX) & (rp_m_d >= 12.0) & (rp_m_d < 280.0) & (sep_d >= theta_min) & (dm_d <= DMASS_MINOR_MAX) & sf_edge
    phys_df = build_nearest(m_phys, rp_m_d, rp_m_d, "physical")

    # B. UNBIASED ALL-CANDIDATE-EDGE velocity-profile parent sample: EVERY projected major-mass-ratio
    #    candidate pair (r_p in [12, 50) kpc, 0.25 <= q <= 1, theta >= theta_min, |dv| < 15,000 km/s),
    #    retaining multiple neighbors per galaxy (no min-|dv| order-statistic selection bias!).
    m_vel = (
        (rp_m_d >= 12.0)
        & (rp_m_d < 50.0)
        & (sep_d >= theta_min)
        & (dm_d <= DMASS_MAJOR_MAX)
        & (dv_d < DV_NULL_HI)
        & sf_edge
    )
    vel_df = build_all_edges(m_vel, rp_m_d, "vel_profile")

    # C. Velocity-offset projected null: physically isolated galaxy with chance neighbor in 3,000-15,000 km/s
    m_null = (
        (~has_phys_nbr[ii])
        & (dv_d >= DV_NULL_LO)
        & (dv_d < DV_NULL_HI)
        & (rp_d >= 12.0)
        & (rp_d < 280.0)
        & (sep_d >= theta_min)
        & (dm_d <= DMASS_MINOR_MAX)
        & sf_edge
    )
    null_df = build_nearest(m_null, rp_d, rp_d, "vel_null")

    morph_cols = [c for c in ["asymmetry", "gini", "moment_20", "concentration", "smoothness", "n_ser", "q_vis", "r_vis"] if c in df.columns]
    track_cols = ["ssfr", "log_sfr"] + morph_cols
    ctrl_reuse_counts: dict[str, Any] = {}

    def attach_controls(sub: pd.DataFrame, record_reuse: bool = False) -> pd.DataFrame:
        if len(sub) == 0:
            return sub
        if match_nser and log_nser_all is not None:
            q_pts = np.column_stack([
                sub["z"].values / dz_scale,
                sub["logm"].values / dm_scale,
                log_nser_all[sub["gal_idx"].values] / 0.12,
            ])
        else:
            q_pts = np.column_stack([sub["z"].values / dz_scale, sub["logm"].values / dm_scale])
        _, c_pos = ctrl_tree.query(q_pts, k=K_CTRL)
        c_global = iso_idx[c_pos]

        dz_max = np.max(np.abs(z[c_global] - sub["z"].values[:, None]), axis=1)
        dm_max = np.max(np.abs(logm[c_global] - sub["logm"].values[:, None]), axis=1)
        sub["ctrl_ok"] = (dz_max <= dz_tol) & (dm_max <= dm_tol)
        sub["ctrl_dz_med"] = np.median(z[c_global] - sub["z"].values[:, None], axis=1)
        sub["ctrl_dm_med"] = np.median(logm[c_global] - sub["logm"].values[:, None], axis=1)
        oids_all = df["object_id"].values
        for kc in range(K_CTRL):
            sub[f"ctrl_oid_{kc}"] = oids_all[c_global[:, kc]]

        if record_reuse:
            ok_cg = c_global[sub["ctrl_ok"].values & (sub["z"].values >= 0.85) & sub["is_major"].values]
            if len(ok_cg):
                uniq_c, cnt_c = np.unique(ok_cg.ravel(), return_counts=True)
                ctrl_reuse_counts["n_unique_iso_twins_used"] = int(len(uniq_c))
                ctrl_reuse_counts["n_total_iso_pool_cn"] = int(np.sum(z[iso_idx] >= 0.85))
                ctrl_reuse_counts["twin_reuse_median"] = float(np.median(cnt_c))
                ctrl_reuse_counts["twin_reuse_p90"] = float(np.percentile(cnt_c, 90))
                ctrl_reuse_counts["twin_reuse_max"] = int(np.max(cnt_c))

        for col in track_cols:
            arr = df[col].values.astype(float)
            ctrl_vals = arr[c_global]
            ctrl_mean = safe_nanmean(ctrl_vals, axis=1)
            ctrl_med = safe_nanmedian(ctrl_vals, axis=1)
            sub[f"ctrl_{col}"] = ctrl_mean
            sub[f"d_{col}"] = sub[col].values.astype(float) - ctrl_mean
            sub[f"d_{col}_med"] = sub[col].values.astype(float) - ctrl_med

        sub["is_sb3x"] = (sub["d_ssfr"] > 0.477121).astype(float)
        ctrl_sb3x = safe_nanmean(((ssfr[c_global] - sub["ctrl_ssfr"].values[:, None]) > 0.477121).astype(float), axis=1)
        sub["d_sb3x"] = sub["is_sb3x"] - ctrl_sb3x

        if is_sdss and "h_alpha_eqw" in df.columns:
            ha_ew_all = -df["h_alpha_eqw"].values.astype(float) / (1.0 + z)
            ha_log = np.where(ha_ew_all > 1.0, np.log10(np.clip(ha_ew_all, 1.0, None)), np.nan)
            sub["log_ha_ew"] = ha_log[sub["gal_idx"].values]
            sub["ctrl_log_ha_ew"] = safe_nanmean(ha_log[c_global], axis=1)
            sub["d_log_ha_ew"] = sub["log_ha_ew"] - sub["ctrl_log_ha_ew"]
            sub["d_log_ha_ew_med"] = sub["log_ha_ew"] - safe_nanmedian(ha_log[c_global], axis=1)

            ha_f = df["h_alpha_flux"].values.astype(float)
            dl_mpc = (da * 206264.806247 / 1000.0) * (1.0 + z) ** 2
            ha_lum_log = np.where(ha_f > 0, np.log10(np.clip(ha_f, 1e-30, None)) + 2.0 * np.log10(dl_mpc), np.nan)
            sub["log_ha_lum"] = ha_lum_log[sub["gal_idx"].values]
            sub["ctrl_log_ha_lum"] = safe_nanmean(ha_lum_log[c_global], axis=1)
            sub["d_log_ha_lum"] = sub["log_ha_lum"] - sub["ctrl_log_ha_lum"]
            sub["d_log_ha_lum_med"] = sub["log_ha_lum"] - safe_nanmedian(ha_lum_log[c_global], axis=1)

            nii_f = df["nii_6584_flux"].values.astype(float)
            oiii_f = df["oiii_5007_flux"].values.astype(float)
            hb_f = df["h_beta_flux"].values.astype(float)
            with np.errstate(divide="ignore", invalid="ignore"):
                x_bpt = np.log10(nii_f / ha_f)
                y_bpt = np.log10(oiii_f / hb_f)
            valid_nh = (ha_f > 0) & (nii_f > 0) & np.isfinite(x_bpt)
            log_nh = np.where(valid_nh, x_bpt, np.nan)
            sub["log_nii_ha"] = log_nh[sub["gal_idx"].values]
            sub["d_log_nii_ha"] = sub["log_nii_ha"] - safe_nanmean(log_nh[c_global], axis=1)

            valid_bpt = valid_nh & (oiii_f > 0) & (hb_f > 0) & np.isfinite(y_bpt)
            is_agn_all = np.where(valid_bpt, ((x_bpt >= 0.05) | (y_bpt > 0.61 / (x_bpt - 0.05) + 1.30)).astype(float), np.nan)
            sub["is_bpt_agn"] = is_agn_all[sub["gal_idx"].values]
            sub["d_bpt_agn"] = sub["is_bpt_agn"] - safe_nanmean(is_agn_all[c_global], axis=1)

        return sub[sub["ctrl_ok"]].reset_index(drop=True)

    p_out = attach_controls(phys_df, record_reuse=return_diagnostics)
    v_out = attach_controls(vel_df, record_reuse=False)
    n_out = attach_controls(null_df, record_reuse=False)

    if not return_diagnostics:
        return p_out, v_out, n_out

    # Matched pseudo-pair placebo test on isolated SFMS galaxies (excluding self)
    diag: dict[str, Any] = {"ctrl_reuse": ctrl_reuse_counts}
    iso_cn = iso_idx[z[iso_idx] >= 0.85] if not is_sdss else iso_idx
    if len(iso_cn) >= 100:
        rng = np.random.default_rng(123)
        n_pick = min(5000, len(iso_cn))
        pick_iso = rng.choice(iso_cn, size=n_pick, replace=False)
        q_pl = np.column_stack([z[pick_iso] / dz_scale, logm[pick_iso] / dm_scale])
        _, c_pos_pl = ctrl_tree.query(q_pl, k=K_CTRL + 1)
        # Drop self (first neighbor)
        c_pl = iso_idx[c_pos_pl[:, 1 : K_CTRL + 1]]
        pl_dssfr = ssfr[pick_iso] - safe_nanmean(ssfr[c_pl], axis=1)
        diag["placebo_d_ssfr_mean"] = round(float(np.nanmean(pl_dssfr)), 5)
        diag["placebo_d_ssfr_se"] = round(float(np.nanstd(pl_dssfr, ddof=1) / math.sqrt(np.isfinite(pl_dssfr).sum())), 5)
        if "asymmetry" in df.columns:
            asym_arr = df["asymmetry"].values.astype(float)
            pl_da = asym_arr[pick_iso] - safe_nanmean(asym_arr[c_pl], axis=1)
            diag["placebo_d_asym_mean"] = round(float(np.nanmean(pl_da)), 5)
            diag["placebo_d_asym_se"] = round(float(np.nanstd(pl_da, ddof=1) / math.sqrt(np.isfinite(pl_da).sum())), 5)
        diag["placebo_n"] = int(n_pick)

    # All-candidate-edge redshift-space pair clustering contrast at r_p in [12, 50) kpc
    if not is_sdss:
        m_c_base = (rp_mid >= 12.0) & (rp_mid < 50.0) & (sep_as >= theta_min) & (dmass <= DMASS_MAJOR_MAX) & (z[i] >= 0.85) & (z[j] >= 0.85) & is_sf[i] & is_sf[j]
        n_0_500 = int(np.sum(m_c_base & (dv < 500.0)))
        n_3k_6k = int(np.sum(m_c_base & (dv >= 3000.0) & (dv < 6000.0)))
        n_3k_15k = int(np.sum(m_c_base & (dv >= 3000.0) & (dv < 15000.0)))
        diag["clustering_contrast_12_50"] = {
            "n_pairs_0_500": n_0_500,
            "n_pairs_3000_6000": n_3k_6k,
            "n_pairs_3000_15000": n_3k_15k,
            "density_ratio_per_kms_vs_3k_6k": round((n_0_500 / 500.0) / max(n_3k_6k / 3000.0, 1e-9), 2),
            "density_ratio_per_kms_vs_3k_15k": round((n_0_500 / 500.0) / max(n_3k_15k / 12000.0, 1e-9), 2),
        }
    return p_out, v_out, n_out, diag


def attach_euclid_lines(
    df: pd.DataFrame,
    lines_df: pd.DataFrame,
    qual_codes: tuple[int, ...] = (212, 252),
    ha_snr_min: float = 3.0,
    nii_snr_min: float = 3.0,
    ha_f_sig_min: float | None = None,
    nii_f_sig_min: float | None = None,
    exclude_oids: set[int] | None = None,
    max_log_nii_ha: float | None = None,
) -> pd.DataFrame:
    """
    Attach direct NISP Halpha rest-frame EW, observed Halpha luminosity (GF and DI),
    observed [NII] luminosity, and [NII]/Halpha ratio using official Euclid DR1-Foundation
    spe_line_qual_gf filtering (Le Brun et al. 2026 Appendix D):
      - Default qual_codes=(212, 252): homogeneous single-grism RGS Gaussian fits
        marked 'Good measure' (212) or 'Acceptable' (252), excluding unreliable
        (281/282) and cross-grism duplicates.
      - Note: spe_line_snr_gf is the SHARED joint Halpha+[NII] complex SNR (identical
        for both lines across 100.0% of matched RGS rows). Optional ha_f_sig_min and
        nii_f_sig_min filter on TRUE individual spe_line_flux_gf / spe_line_flux_err_gf.
      - Emission spe_line_ew_gf is negative in Euclid DR1 (-99.0 sentinel excluded).
    """
    if len(lines_df) == 0 or len(df) == 0:
        return df
    df = df.copy()
    ld = lines_df[(lines_df["spe_line_flux_gf"] > 0) & (lines_df["spe_line_flag"] == 0)].copy()
    if "spe_line_qual_gf" in ld.columns and qual_codes:
        ld = ld[ld["spe_line_qual_gf"].isin(qual_codes)]
    if exclude_oids:
        ld = ld[~ld["object_id"].isin(exclude_oids)]

    # Quality preference: prefer 212 ('Good') over 252 ('Acceptable'), then highest SNR
    if "spe_line_qual_gf" in ld.columns:
        ld["_qpref"] = (ld["spe_line_qual_gf"] == 212).astype(int)
        ld = ld.sort_values(["_qpref", "spe_line_snr_gf"], ascending=[False, False])
    else:
        ld = ld.sort_values("spe_line_snr_gf", ascending=False)
    ld = ld.drop_duplicates(["object_id", "spe_line_name"])

    ha_sub = ld[(ld["spe_line_name"] == "Halpha") & (ld["spe_line_snr_gf"] >= ha_snr_min)]
    nii_sub = ld[(ld["spe_line_name"] == "NII6585") & (ld["spe_line_snr_gf"] >= nii_snr_min)]
    if ha_f_sig_min is not None and "spe_line_flux_err_gf" in ha_sub.columns:
        ha_sub = ha_sub[(ha_sub["spe_line_flux_err_gf"] > 0) & ((ha_sub["spe_line_flux_gf"] / ha_sub["spe_line_flux_err_gf"]) >= ha_f_sig_min)]
    if nii_f_sig_min is not None and "spe_line_flux_err_gf" in nii_sub.columns:
        nii_sub = nii_sub[(nii_sub["spe_line_flux_err_gf"] > 0) & ((nii_sub["spe_line_flux_gf"] / nii_sub["spe_line_flux_err_gf"]) >= nii_f_sig_min)]

    def to_map(sub: pd.DataFrame, col: str) -> dict[int, float]:
        if col not in sub.columns:
            return {}
        return dict(zip(sub["object_id"].astype(np.int64), sub[col].astype(float)))

    ha_ew_raw = to_map(ha_sub, "spe_line_ew_gf")
    ha_lum = to_map(ha_sub, "spe_line_lum_gf")
    ha_lum_di = to_map(ha_sub[ha_sub.get("spe_line_snr_di", pd.Series(0, index=ha_sub.index)) >= ha_snr_min], "spe_line_lum_di") if "spe_line_lum_di" in ha_sub.columns else {}
    ha_flux = to_map(ha_sub, "spe_line_flux_gf")
    nii_flux = to_map(nii_sub, "spe_line_flux_gf")
    nii_lum = to_map(nii_sub, "spe_line_lum_gf")

    oids = df["object_id"].astype(np.int64).values
    z_arr = df["z"].values.astype(float)
    c0 = df["ctrl_oid_0"].astype(np.int64).values
    c1 = df["ctrl_oid_1"].astype(np.int64).values
    c2 = df["ctrl_oid_2"].astype(np.int64).values

    def map_ha_ew_rest(arr: np.ndarray, z_ref: np.ndarray) -> np.ndarray:
        out = np.full(len(arr), np.nan)
        for k, oid in enumerate(arr):
            v = ha_ew_raw.get(int(oid), np.nan)
            if np.isfinite(v) and v != -99.0 and (-v) > 1.0:
                ew_rest = (-v) / (1.0 + z_ref[k])
                if ew_rest > 1.0:
                    out[k] = math.log10(ew_rest)
        return out

    def map_log_pos(dmap: dict[int, float], arr: np.ndarray, floor: float) -> np.ndarray:
        out = np.full(len(arr), np.nan)
        for k, oid in enumerate(arr):
            v = dmap.get(int(oid), np.nan)
            if np.isfinite(v) and v > floor:
                out[k] = math.log10(v)
        return out

    def map_ratio(m_num: dict[int, float], m_den: dict[int, float], arr: np.ndarray) -> np.ndarray:
        out = np.full(len(arr), np.nan)
        for k, oid in enumerate(arr):
            a = m_num.get(int(oid), np.nan)
            b = m_den.get(int(oid), np.nan)
            if np.isfinite(a) and np.isfinite(b) and a > 0 and b > 0:
                val = math.log10(a / b)
                if max_log_nii_ha is None or val <= max_log_nii_ha:
                    out[k] = val
        return out

    df["log_ha_ew"] = map_ha_ew_rest(oids, z_arr)
    c_ew = np.column_stack([map_ha_ew_rest(c0, z_arr), map_ha_ew_rest(c1, z_arr), map_ha_ew_rest(c2, z_arr)])
    df["ctrl_log_ha_ew"] = safe_nanmean(c_ew, axis=1)
    df["d_log_ha_ew"] = df["log_ha_ew"] - df["ctrl_log_ha_ew"]
    df["d_log_ha_ew_med"] = df["log_ha_ew"] - safe_nanmedian(c_ew, axis=1)

    df["log_ha_lum"] = map_log_pos(ha_lum, oids, 1e38)
    c_lum = np.column_stack([map_log_pos(ha_lum, c0, 1e38), map_log_pos(ha_lum, c1, 1e38), map_log_pos(ha_lum, c2, 1e38)])
    df["ctrl_log_ha_lum"] = safe_nanmean(c_lum, axis=1)
    df["d_log_ha_lum"] = df["log_ha_lum"] - df["ctrl_log_ha_lum"]
    df["d_log_ha_lum_med"] = df["log_ha_lum"] - safe_nanmedian(c_lum, axis=1)

    if ha_lum_di:
        df["log_ha_lum_di"] = map_log_pos(ha_lum_di, oids, 1e38)
        c_ldi = np.column_stack([map_log_pos(ha_lum_di, c0, 1e38), map_log_pos(ha_lum_di, c1, 1e38), map_log_pos(ha_lum_di, c2, 1e38)])
        df["d_log_ha_lum_di"] = df["log_ha_lum_di"] - safe_nanmean(c_ldi, axis=1)

    df["log_nii_lum"] = map_log_pos(nii_lum, oids, 1e37)
    c_nlum = np.column_stack([map_log_pos(nii_lum, c0, 1e37), map_log_pos(nii_lum, c1, 1e37), map_log_pos(nii_lum, c2, 1e37)])
    df["d_log_nii_lum"] = df["log_nii_lum"] - safe_nanmean(c_nlum, axis=1)

    df["log_nii_ha"] = map_ratio(nii_flux, ha_flux, oids)
    c_nh = np.column_stack([map_ratio(nii_flux, ha_flux, c0), map_ratio(nii_flux, ha_flux, c1), map_ratio(nii_flux, ha_flux, c2)])
    df["ctrl_log_nii_ha"] = safe_nanmean(c_nh, axis=1)
    df["d_log_nii_ha"] = df["log_nii_ha"] - df["ctrl_log_nii_ha"]
    return df


def fit_exponential_profile(rp: np.ndarray, y: np.ndarray, weights: np.ndarray | None = None) -> dict[str, Any]:
    """
    Descriptive unbinned least-squares / Gaussian working-likelihood fit of
    y(r_p) = A0 * exp(-r_p / r0) + c0 vs. a constant baseline.
    Because r0 is unidentified under the null hypothesis A0 = 0 (Davies 1987) and
    observations are correlated across shared galaxies/controls, nominal Wilks
    chi2 p-values are deliberately omitted; formal inference uses 2,000-iteration
    cluster-robust bootstraps and two-way twin-reuse SEs.
    """
    ok = np.isfinite(rp) & np.isfinite(y)
    if weights is not None:
        ok = ok & np.isfinite(weights) & (weights > 0)
    r = rp[ok]
    yv = y[ok]
    n = len(r)
    if n < 30:
        return {"n": int(n)}

    if weights is None:
        w = np.ones(n, dtype=float)
    else:
        w_raw = weights[ok].astype(float)
        w = w_raw * (n / np.sum(w_raw))

    wsum = float(np.sum(w))
    c_null = float(np.sum(w * yv) / wsum)
    rss_null = float(np.sum(w * (yv - c_null) ** 2))

    def neg2ll(params):
        a0, log_r0, c0 = params
        r0 = math.exp(log_r0)
        pred = a0 * np.exp(-r / r0) + c0
        rss = float(np.sum(w * (yv - pred) ** 2))
        return wsum * math.log(max(rss / wsum, 1e-18))

    best = None
    for a_init in [0.03, 0.08, 0.20, -0.04]:
        for r0_init in [20.0, 45.0, 90.0]:
            res = minimize(
                neg2ll,
                x0=[a_init, math.log(r0_init), c_null],
                bounds=[(-2.0, 2.0), (math.log(5.0), math.log(300.0)), (-2.0, 2.0)],
                method="L-BFGS-B",
            )
            if best is None or res.fun < best.fun:
                best = res
    a0, log_r0, c0 = best.x
    r0 = math.exp(log_r0)
    rss_exp = float(np.sum(w * (yv - (a0 * np.exp(-r / r0) + c0)) ** 2))
    d2lnl = float(wsum * math.log(rss_null / max(rss_exp, 1e-18)))
    return {
        "n": int(n),
        "A0": round(float(a0), 5),
        "r0_kpc": round(float(r0), 2),
        "c0": round(float(c0), 5),
        "d2lnL_vs_const_descriptive": round(d2lnl, 2),
    }


def fixed_z_fe_slope(df: pd.DataFrame, col: str, z_step: float = 0.05) -> dict[str, Any]:
    """
    Within-redshift-slice slope of y vs log10(r_p) with fine redshift fixed effects
    (dz = 0.05), using connected-component cluster-robust SE.
    Note: within a narrow z slice, log(r_p) = log(theta) + const, so this tests the
    physical vs. velocity-offset null radial gradient at matched redshift.
    """
    ok = np.isfinite(df[col].values) & np.isfinite(df["rp_kpc"].values) & (df["rp_kpc"].values > 0)
    sub = df[ok].copy()
    if len(sub) < 100:
        return {"n": int(len(sub))}
    zbin = np.floor(sub["z"].values / z_step).astype(int)
    x = np.log10(sub["rp_kpc"].values)
    y = sub[col].values.astype(float)
    tmp = pd.DataFrame({"zb": zbin, "x": x, "y": y, "c": sub["comp_uid"].values})
    tmp["xd"] = tmp["x"] - tmp.groupby("zb")["x"].transform("mean")
    tmp["yd"] = tmp["y"] - tmp.groupby("zb")["y"].transform("mean")
    sxx = float(np.sum(tmp["xd"].values ** 2))
    beta = float(np.sum(tmp["xd"].values * tmp["yd"].values) / sxx)
    resid = tmp["yd"].values - beta * tmp["xd"].values
    tmp["score"] = tmp["xd"].values * resid
    cl_scores = tmp.groupby("c")["score"].sum().values
    se = math.sqrt(float(np.sum(cl_scores ** 2))) / sxx
    return {
        "n": int(len(sub)),
        "n_clusters": int(len(cl_scores)),
        "beta_log_rp": round(beta, 5),
        "se_cluster": round(se, 5),
        "z_cluster": round(beta / se, 2) if se > 0 else None,
    }


def matched_4d_cell_test(
    phys: pd.DataFrame,
    null: pd.DataFrame,
    col: str,
    theta_lo: float,
    theta_hi: float,
    min_per_cell: int = 3,
) -> dict[str, Any]:
    """
    Paired physical-minus-null difference evaluated strictly within matched 4D
    (theta, z, logM, q) cells, pooling across cells with both physical-count weights
    and inverse-variance weights (using component-cluster-adjusted cell variances).
    """
    if col not in phys.columns or col not in null.columns:
        return {"n_cells": 0}
    sp = phys[(phys["sep_as"] >= theta_lo) & (phys["sep_as"] < theta_hi) & np.isfinite(phys[col].values)].copy()
    sn = null[(null["sep_as"] >= theta_lo) & (null["sep_as"] < theta_hi) & np.isfinite(null[col].values)].copy()
    if len(sp) < 20 or len(sn) < 20:
        return {"n_cells": 0}

    def make_cell_key(d: pd.DataFrame) -> np.ndarray:
        th_b = np.floor(d["sep_as"].values / 1.0).astype(int) if theta_hi <= 6.5 else np.floor(d["sep_as"].values / 2.0).astype(int)
        z_b = np.floor((d["z"].values - 0.85) / 0.20).astype(int)
        m_b = np.floor((d["logm"].values - 9.0) / 0.50).astype(int)
        q_b = (d["dlogm"].values <= 0.30103).astype(int)
        return th_b * 100000 + z_b * 1000 + m_b * 10 + q_b

    sp["_cell"] = make_cell_key(sp)
    sn["_cell"] = make_cell_key(sn)

    gp = sp.groupby("_cell")
    gn = sn.groupby("_cell")
    common = sorted(set(gp.groups.keys()) & set(gn.groups.keys()))

    diffs, vars_c, w_n = [], [], []
    n_p_tot, n_n_tot = 0, 0
    for c in common:
        dp = gp.get_group(c)
        dn = gn.get_group(c)
        if len(dp) < min_per_cell or len(dn) < min_per_cell:
            continue
        vp = dp[col].values.astype(float)
        vn = dn[col].values.astype(float)
        # Cluster-adjusted cell variance using connected-component count
        nc_p = max(int(dp["comp_uid"].nunique()), 2)
        nc_n = max(int(dn["comp_uid"].nunique()), 2)
        var_p = float(np.var(vp, ddof=1)) / nc_p
        var_n = float(np.var(vn, ddof=1)) / nc_n
        v_tot = var_p + var_n
        if not np.isfinite(v_tot) or v_tot <= 0:
            continue
        diffs.append(float(np.mean(vp) - np.mean(vn)))
        vars_c.append(v_tot)
        w_n.append(float(len(dp)))
        n_p_tot += len(dp)
        n_n_tot += len(dn)

    if not diffs:
        return {"n_cells": 0}
    d_arr = np.array(diffs)
    v_arr = np.array(vars_c)
    wn_arr = np.array(w_n)

    # Inverse-variance weighted pooled estimate
    w_iv = 1.0 / v_arr
    est_iv = float(np.sum(w_iv * d_arr) / np.sum(w_iv))
    se_iv = math.sqrt(1.0 / float(np.sum(w_iv)))

    # Physical-count weighted pooled estimate
    est_nw = float(np.sum(wn_arr * d_arr) / np.sum(wn_arr))
    se_nw = math.sqrt(float(np.sum((wn_arr ** 2) * v_arr)) / (float(np.sum(wn_arr)) ** 2))

    return {
        "theta_range": [theta_lo, theta_hi],
        "n_cells": int(len(diffs)),
        "n_phys_matched": int(n_p_tot),
        "n_null_matched": int(n_n_tot),
        "primary_estimand": "physical_count_weighted_ATT",
        "diff_nweighted": round(est_nw, 5),
        "se_nweighted": round(se_nw, 5),
        "z_nweighted": round(est_nw / se_nw, 2) if se_nw > 0 else None,
        "diff_ivw_sensitivity": round(est_iv, 5),
        "se_ivw_sensitivity": round(se_iv, 5),
        "z_ivw_sensitivity": round(est_iv / se_iv, 2) if se_iv > 0 else None,
        "cell_diff_median": round(float(np.median(d_arr)), 5),
        "cell_diff_iqr": [round(float(np.percentile(d_arr, 25)), 5), round(float(np.percentile(d_arr, 75)), 5)],
        "frac_cells_positive": round(float((d_arr > 0).mean()), 4),
    }


def run_sdss_fibre_collision_audit(
    sdss_df: pd.DataFrame,
    sdss_phys_maj: pd.DataFrame,
) -> dict[str, Any]:
    """
    Audit the SDSS-I/II Legacy 55" spectrograph fibre-collision selection effect
    using plate centers (1.49 deg radius) to identify multi-plate overlap regions
    (n_plates >= 2), verify pair-level distinct-plate assignments (plate_1 != plate_2),
    test overlap vs. non-overlap wide baselines, and re-extract SDSS close/wide pairs
    & isolated controls strictly within overlap regions.
    """
    if "plate" not in sdss_df.columns:
        return {"available": False}
    plates = sdss_df.groupby("plate").agg(ra_c=("ra", "median"), dec_c=("dec", "median")).reset_index()
    pr_rad, pd_rad = np.deg2rad(plates["ra_c"].values), np.deg2rad(plates["dec_c"].values)
    p_xyz = np.column_stack([np.cos(pd_rad) * np.cos(pr_rad), np.cos(pd_rad) * np.sin(pr_rad), np.sin(pd_rad)])
    p_tree = cKDTree(p_xyz)

    gr_rad, gd_rad = np.deg2rad(sdss_df["ra"].values), np.deg2rad(sdss_df["dec"].values)
    g_xyz = np.column_stack([np.cos(gd_rad) * np.cos(gr_rad), np.cos(gd_rad) * np.sin(gr_rad), np.sin(gd_rad)])
    plate_chord = 2.0 * math.sin(0.5 * math.radians(1.49))
    n_plates = np.array([len(x) for x in p_tree.query_ball_point(g_xyz, r=plate_chord)], dtype=int)
    in_ovl = n_plates >= 2
    ovl_map = dict(zip(sdss_df["object_id"].astype(np.int64), in_ovl))
    plate_map = dict(zip(sdss_df["object_id"].astype(np.int64), sdss_df["plate"].values))

    pm = sdss_phys_maj[sdss_phys_maj["logm"].between(9.5, 11.0)].copy()
    pm["in_ovl"] = pm["object_id"].astype(np.int64).map(ovl_map).fillna(False).values
    pm["plate_1"] = pm["object_id"].astype(np.int64).map(plate_map).values
    pm["plate_2"] = pm["nbr_object_id"].astype(np.int64).map(plate_map).values
    pm["distinct_plate"] = pm["plate_1"] != pm["plate_2"]

    bin_diag = []
    for r0, r1 in [(12.0, 25.0), (17.5, 50.0), (50.0, 100.0), (175.0, 280.0)]:
        b = pm[(pm["rp_kpc"] >= r0) & (pm["rp_kpc"] < r1)]
        bu = b.drop_duplicates("pair_uid")
        bu_lt55 = bu[bu["sep_as"] < 55.0]
        bin_diag.append({
            "rp_bin": [r0, r1],
            "n_gal": int(len(b)),
            "n_unique_pairs": int(len(bu)),
            "frac_theta_lt_55as": round(float((b["sep_as"] < 55.0).mean()), 4) if len(b) else None,
            "frac_in_overlap": round(float(b["in_ovl"].mean()), 4) if len(b) else None,
            "n_distinct_plate_pairs": int(bu["distinct_plate"].sum()) if len(bu) else 0,
            "frac_distinct_plate_pairs": round(float(bu["distinct_plate"].mean()), 4) if len(bu) else None,
            "frac_distinct_plate_lt55as": round(float(bu_lt55["distinct_plate"].mean()), 4) if len(bu_lt55) else None,
        })

    # Wide 175-280 kpc overlap vs. non-overlap population check
    w_ovl = pm[(pm["rp_kpc"] >= 175.0) & (pm["rp_kpc"] < 280.0) & pm["in_ovl"]]
    w_non = pm[(pm["rp_kpc"] >= 175.0) & (pm["rp_kpc"] < 280.0) & (~pm["in_ovl"])]
    wide_ovl_vs_non = diff_stats(w_ovl, w_non, "d_ssfr", n_boot=2000, seed=301)

    # Zero-collision theta >= 55" test (50-100 minus wide 175-280)
    p50_nc = pm[(pm["rp_kpc"] >= 50.0) & (pm["rp_kpc"] < 100.0) & (pm["sep_as"] >= 55.0)]
    pw_nc = pm[(pm["rp_kpc"] >= 175.0) & (pm["rp_kpc"] < 280.0) & (pm["sep_as"] >= 55.0)]
    no_coll_50_100 = diff_stats(p50_nc, pw_nc, "d_ssfr", n_boot=2000, seed=302)

    # Strict overlap-only SDSS re-extraction (close, wide, AND isolated controls restricted to n_plates >= 2)
    ovl_phys, _, ovl_null = extract_field_pairs_and_controls(
        sdss_df[in_ovl].reset_index(drop=True), "SDSS_OVL", is_sdss=True, sf_only=True
    )
    op = ovl_phys[ovl_phys["is_major"] & ovl_phys["logm"].between(9.5, 11.0)].copy()
    op25 = op[op["rp_kpc"].between(12.0, 25.0, inclusive="left")]
    opcc = op[op["rp_kpc"].between(17.5, 50.0, inclusive="left")]
    op50 = op[op["rp_kpc"].between(12.0, 50.0, inclusive="left")]
    opw = op[op["rp_kpc"].between(175.0, 280.0, inclusive="left")]

    ovl_25_cw = diff_stats(op25, opw, "d_ssfr", n_boot=2000, seed=303)
    ovl_cc_cw = diff_stats(opcc, opw, "d_ssfr", n_boot=2000, seed=304)
    ovl_50_cw = diff_stats(op50, opw, "d_ssfr", n_boot=2000, seed=305)
    ovl_ha_25_cw = diff_stats(op25, opw, "d_log_ha_lum", n_boot=2000, seed=306)

    return {
        "available": True,
        "n_unique_plates": int(len(plates)),
        "plate_radius_deg": 1.49,
        "n_galaxies_in_overlap": int(in_ovl.sum()),
        "frac_galaxies_in_overlap": round(float(in_ovl.mean()), 4),
        "bin_collision_exposure": bin_diag,
        "wide_175_280_overlap_vs_nonoverlap_d_ssfr": wide_ovl_vs_non,
        "zero_collision_theta_ge_55as_50_100_minus_wide": no_coll_50_100,
        "strict_overlap_only_reextraction": {
            "d_ssfr_12_25_minus_wide": ovl_25_cw,
            "sfr_factor_12_25_cw": round(10.0 ** ovl_25_cw["diff"], 3) if ovl_25_cw["diff"] is not None else None,
            "d_ssfr_17p5_50_minus_wide": ovl_cc_cw,
            "sfr_factor_17p5_50_cw": round(10.0 ** ovl_cc_cw["diff"], 3) if ovl_cc_cw["diff"] is not None else None,
            "d_ssfr_12_50_minus_wide": ovl_50_cw,
            "d_ha_lum_12_25_minus_wide": ovl_ha_25_cw,
        },
    }


def summarize_rp_bins(
    phys: pd.DataFrame,
    null: pd.DataFrame,
    cols: list[str],
    bins: list[tuple[float, float]] = RP_BINS,
    n_boot: int = 2000,
) -> list[dict[str, Any]]:
    ctrl_cols_10 = [f"ctrl_oid_{k}" for k in range(K_CTRL)]
    has_10 = all(c in phys.columns for c in ctrl_cols_10)
    ctrl_cols_3 = ["ctrl_oid_0", "ctrl_oid_1", "ctrl_oid_2"]
    has_3 = all(c in phys.columns for c in ctrl_cols_3)

    rows = []
    for r0, r1 in bins:
        sp = phys[(phys["rp_kpc"] >= r0) & (phys["rp_kpc"] < r1)]
        sn = null[(null["rp_kpc"] >= r0) & (null["rp_kpc"] < r1)]
        rec: dict[str, Any] = {
            "rp_lo": r0,
            "rp_hi": r1,
            "rp_med": round(float(sp["rp_kpc"].median()), 2) if len(sp) else None,
            "n_phys": int(len(sp)),
            "n_phys_pairs": int(sp["pair_uid"].nunique()) if len(sp) else 0,
            "n_phys_components": int(sp["comp_uid"].nunique()) if len(sp) else 0,
            "n_null": int(len(sn)),
            "z_med": round(float(sp["z"].median()), 3) if len(sp) else None,
            "logm_med": round(float(sp["logm"].median()), 3) if len(sp) else None,
            "ctrl_dm_med": round(float(sp["ctrl_dm_med"].median()), 4) if len(sp) else None,
            "ctrl_dz_med": round(float(sp["ctrl_dz_med"].median()), 4) if len(sp) else None,
        }
        for col in cols:
            if col not in phys.columns:
                continue
            bp = clustered_bootstrap_ci(sp[col].values, sp["comp_uid"].values, stat="mean", n_boot=n_boot, seed=42)
            bn = clustered_bootstrap_ci(sn[col].values, sn["comp_uid"].values, stat="mean", n_boot=n_boot, seed=43)

            # Exact two-way cluster-aware SE (components + cross-component reused isolated twins)
            is_line_col = col.startswith("d_log_ha") or col.startswith("d_log_nii")
            use_cols = ctrl_cols_3 if (is_line_col and has_3) else (ctrl_cols_10 if has_10 else None)
            if use_cols is not None and len(sp) >= 10 and len(sn) >= 10:
                se_p_tw, inf_p = two_way_twin_reuse_se(sp[col].values, sp["comp_uid"].values, sp[use_cols].values.astype(np.int64), bp["se"])
                se_n_tw, inf_n = two_way_twin_reuse_se(sn[col].values, sn["comp_uid"].values, sn[use_cols].values.astype(np.int64), bn["se"])
            else:
                se_p_tw, inf_p = bp["se"], 1.0
                se_n_tw, inf_n = bn["se"], 1.0

            dd = bp["est"] - bn["est"] if (np.isfinite(bp["est"]) and np.isfinite(bn["est"])) else float("nan")
            dd_se = math.hypot(bp["se"], bn["se"]) if (np.isfinite(bp["se"]) and np.isfinite(bn["se"])) else float("nan")
            dd_z = dd / dd_se if (np.isfinite(dd_se) and dd_se > 0) else float("nan")
            dd_se_tw = math.hypot(se_p_tw, se_n_tw) if (np.isfinite(se_p_tw) and np.isfinite(se_n_tw)) else float("nan")
            dd_z_tw = dd / dd_se_tw if (np.isfinite(dd_se_tw) and dd_se_tw > 0) else float("nan")

            med_col = f"{col}_med" if f"{col}_med" in sp.columns else col
            med_p = float(np.nanmedian(sp[med_col].values)) if np.isfinite(sp[med_col].values).sum() >= 5 else float("nan")
            med_n = float(np.nanmedian(sn[med_col].values)) if np.isfinite(sn[med_col].values).sum() >= 5 else float("nan")
            rec[col] = {
                "phys_mean": round(bp["est"], 5) if np.isfinite(bp["est"]) else None,
                "phys_se": round(bp["se"], 5) if np.isfinite(bp["se"]) else None,
                "phys_se_twoway": round(se_p_tw, 5) if np.isfinite(se_p_tw) else None,
                "phys_se_twoway_inflation": round(inf_p, 4) if np.isfinite(inf_p) else None,
                "phys_ci95": [round(bp["ci_lo"], 5), round(bp["ci_hi"], 5)] if np.isfinite(bp["ci_lo"]) else None,
                "phys_med": round(med_p, 5) if np.isfinite(med_p) else None,
                "phys_n": bp["n"],
                "phys_clusters": bp["n_clusters"],
                "null_mean": round(bn["est"], 5) if np.isfinite(bn["est"]) else None,
                "null_se": round(bn["se"], 5) if np.isfinite(bn["se"]) else None,
                "null_se_twoway": round(se_n_tw, 5) if np.isfinite(se_n_tw) else None,
                "null_med": round(med_n, 5) if np.isfinite(med_n) else None,
                "null_n": bn["n"],
                "diff_phys_minus_null": round(dd, 5) if np.isfinite(dd) else None,
                "diff_se": round(dd_se, 5) if np.isfinite(dd_se) else None,
                "diff_z": round(dd_z, 2) if np.isfinite(dd_z) else None,
                "diff_se_twoway": round(dd_se_tw, 5) if np.isfinite(dd_se_tw) else None,
                "diff_z_twoway": round(dd_z_tw, 2) if np.isfinite(dd_z_tw) else None,
            }
        rows.append(rec)
    return rows


def diff_stats(sp: pd.DataFrame, sn: pd.DataFrame, col: str, n_boot: int = 2000, seed: int = 42) -> dict[str, Any]:
    bp = clustered_bootstrap_ci(sp[col].values, sp["comp_uid"].values, stat="mean", n_boot=n_boot, seed=seed)
    bn = clustered_bootstrap_ci(sn[col].values, sn["comp_uid"].values, stat="mean", n_boot=n_boot, seed=seed + 1)
    dd = bp["est"] - bn["est"] if (np.isfinite(bp["est"]) and np.isfinite(bn["est"])) else float("nan")
    se = math.hypot(bp["se"], bn["se"]) if (np.isfinite(bp["se"]) and np.isfinite(bn["se"])) else float("nan")
    z = dd / se if (np.isfinite(se) and se > 0) else float("nan")
    return {
        "phys": round(bp["est"], 5) if np.isfinite(bp["est"]) else None,
        "phys_se": round(bp["se"], 5) if np.isfinite(bp["se"]) else None,
        "null": round(bn["est"], 5) if np.isfinite(bn["est"]) else None,
        "null_se": round(bn["se"], 5) if np.isfinite(bn["se"]) else None,
        "diff": round(dd, 5) if np.isfinite(dd) else None,
        "se": round(se, 5) if np.isfinite(se) else None,
        "z": round(z, 2) if np.isfinite(z) else None,
        "n_phys": bp["n"],
        "n_phys_clusters": bp["n_clusters"],
        "n_null": bn["n"],
    }


def run_full_analysis(cache_dir: pathlib.Path, export_lines_only: bool = False) -> None:
    print("=== LOADING EUCLID DR1-FOUNDATION (1.065M) & SDSS LEGACY/MPA-JHU (155K) CATALOGS ===", flush=True)
    eu_fields = {}
    for fname in ["EDFN", "EDFS", "EDFF"]:
        p = cache_dir / f"euclid_{fname.lower()}.csv.gz"
        if not p.exists():
            raise FileNotFoundError(f"Missing {p}; run fetch_catalogs.py first.")
        eu_fields[fname] = pd.read_csv(p)
        print(f"  Loaded {fname}: {len(eu_fields[fname]):,} galaxies (cols={len(eu_fields[fname].columns)})", flush=True)

    sdss_df = pd.read_csv(cache_dir / "sdss_dr18_ngc.csv.gz")
    print(f"  Loaded SDSS Legacy/MPA-JHU NGC: {len(sdss_df):,} galaxies", flush=True)

    # Primary SF-selected pipeline across all 3 Euclid Deep Fields
    phys_l, vel_l, null_l, field_diags = [], [], [], {}
    for fname, df_f in eu_fields.items():
        pf, vf, nf, diag = extract_field_pairs_and_controls(df_f, fname, is_sdss=False, sf_only=True, return_diagnostics=True)
        print(f"  [{fname} SF] phys={len(pf):,}, vel={len(vf):,}, null={len(nf):,} | placebo={diag.get('placebo_d_ssfr_mean')}", flush=True)
        phys_l.append(pf)
        vel_l.append(vf)
        null_l.append(nf)
        field_diags[fname] = diag

    eu_phys = pd.concat(phys_l, ignore_index=True)
    eu_vel = pd.concat(vel_l, ignore_index=True)
    eu_null = pd.concat(null_l, ignore_index=True)

    cn_phys_maj = eu_phys[(eu_phys["z"] >= 0.85) & (eu_phys["is_major"])].copy()
    cn_null_maj = eu_null[(eu_null["z"] >= 0.85) & (eu_null["is_major"])].copy()
    cn_phys_min = eu_phys[(eu_phys["z"] >= 0.85) & (~eu_phys["is_major"])].copy()
    cn_null_min = eu_null[(eu_null["z"] >= 0.85) & (~eu_null["is_major"])].copy()
    iz_phys_maj = eu_phys[(eu_phys["z"] < 0.85) & (eu_phys["is_major"])].copy()
    iz_null_maj = eu_null[(eu_null["z"] < 0.85) & (eu_null["is_major"])].copy()

    if export_lines_only:
        cap_phys = {(12, 25): 999999, (25, 50): 7500, (50, 100): 5000, (100, 175): 5000, (175, 280): 6000}
        cap_null = {(12, 25): 999999, (25, 50): 4000, (50, 100): 3500, (100, 175): 3500, (175, 280): 4000}
        p_ha = cn_phys_maj[(cn_phys_maj["z"] >= 0.90) & (cn_phys_maj["z"] <= 1.80)].sort_values("object_id")
        n_ha = cn_null_maj[(cn_null_maj["z"] >= 0.90) & (cn_null_maj["z"] <= 1.80)].sort_values("object_id")
        sel_p, sel_n = [], []
        for r0, r1 in RP_BINS:
            sp = p_ha[(p_ha["rp_kpc"] >= r0) & (p_ha["rp_kpc"] < r1)]
            sn = n_ha[(n_ha["rp_kpc"] >= r0) & (n_ha["rp_kpc"] < r1)]
            kp = cap_phys[(int(r0), int(r1))]
            kn = cap_null[(int(r0), int(r1))]
            sel_p.append(sp if len(sp) <= kp else sp.sample(n=kp, random_state=42))
            sel_n.append(sn if len(sn) <= kn else sn.sample(n=kn, random_state=42))
        sp_all = pd.concat(sel_p, ignore_index=True)
        sn_all = pd.concat(sel_n, ignore_index=True)
        target_ids = pd.unique(np.concatenate([
            sp_all["object_id"].values, sp_all["ctrl_oid_0"].values, sp_all["ctrl_oid_1"].values, sp_all["ctrl_oid_2"].values,
            sn_all["object_id"].values, sn_all["ctrl_oid_0"].values, sn_all["ctrl_oid_1"].values, sn_all["ctrl_oid_2"].values,
        ]))
        out_ids = cache_dir / "line_target_ids.csv"
        pd.DataFrame({"object_id": target_ids}).to_csv(out_ids, index=False)
        print(f"Exported {len(target_ids):,} unique target IDs to {out_ids}", flush=True)
        return

    # Attach direct NISP emission lines filtered strictly to official RGS good/acceptable flags (212, 252)
    lines_path = cache_dir / "euclid_lines_target.csv.gz"
    hab_path = cache_dir / "euclid_ha_broad_all.csv.gz"
    has_lines = lines_path.exists()
    hab_oids: set[int] = set()
    if hab_path.exists():
        hab_df = pd.read_csv(hab_path)
        hab_oids = set(hab_df["object_id"].astype(np.int64).tolist())

    line_meta: dict[str, Any] = {}
    if has_lines:
        lines_df = pd.read_csv(lines_path)
        ids_path_check = cache_dir / "line_target_ids.csv"
        n_targeted = int(len(pd.read_csv(ids_path_check))) if ids_path_check.exists() else 152657
        print(f"Loaded direct NISP emission lines: {len(lines_df):,} rows ({lines_df['object_id'].nunique():,} unique galaxies out of {n_targeted:,} targeted)", flush=True)
        # Verify shared joint-complex spe_line_snr_gf vs individual flux/flux_err
        rgs_ld = lines_df[(lines_df["spe_line_flux_gf"] > 0) & (lines_df["spe_line_flag"] == 0) & (lines_df["spe_line_qual_gf"].isin([212, 252]))]
        ha_chk = rgs_ld[rgs_ld["spe_line_name"] == "Halpha"].drop_duplicates("object_id")[["object_id", "spe_line_snr_gf", "spe_line_flux_gf", "spe_line_flux_err_gf"]]
        nii_chk = rgs_ld[rgs_ld["spe_line_name"] == "NII6585"].drop_duplicates("object_id")[["object_id", "spe_line_snr_gf", "spe_line_flux_gf", "spe_line_flux_err_gf"]]
        m_chk = ha_chk.merge(nii_chk, on="object_id", suffixes=("_ha", "_nii"))
        frac_same_snr = float((np.abs(m_chk["spe_line_snr_gf_ha"] - m_chk["spe_line_snr_gf_nii"]) < 1e-6).mean()) if len(m_chk) else None
        nii_fsig = m_chk["spe_line_flux_gf_nii"] / m_chk["spe_line_flux_err_gf_nii"]

        if "spe_line_qual_gf" in lines_df.columns:
            ha_q = lines_df[lines_df["spe_line_name"] == "Halpha"]["spe_line_qual_gf"].value_counts().to_dict()
            nii_q = lines_df[lines_df["spe_line_name"] == "NII6585"]["spe_line_qual_gf"].value_counts().to_dict()
            line_meta = {
                "n_targeted_galaxies": n_targeted,
                "total_line_rows_fetched": int(len(lines_df)),
                "unique_galaxies_with_lines": int(lines_df["object_id"].nunique()),
                "rgs_good_acceptable_codes": [212, 252],
                "n_unique_rgs_ha_nii_matched": int(len(m_chk)),
                "frac_identical_ha_nii_complex_snr": round(frac_same_snr, 5) if frac_same_snr is not None else None,
                "nii_individual_f_over_err_quantiles": {
                    "p25": round(float(np.nanpercentile(nii_fsig, 25)), 2),
                    "p50": round(float(np.nanpercentile(nii_fsig, 50)), 2),
                    "p75": round(float(np.nanpercentile(nii_fsig, 75)), 2),
                    "p90": round(float(np.nanpercentile(nii_fsig, 90)), 2),
                    "frac_ge_2": round(float((nii_fsig >= 2.0).mean()), 4),
                    "frac_ge_3": round(float((nii_fsig >= 3.0).mean()), 4),
                },
                "halpha_qual_counts": {str(k): int(v) for k, v in ha_q.items()},
                "nii_qual_counts": {str(k): int(v) for k, v in nii_q.items()},
                "ha_broad_agn_catalog_n": int(len(hab_oids)),
            }
        cn_phys_maj = attach_euclid_lines(cn_phys_maj, lines_df, qual_codes=(212, 252), ha_snr_min=3.0, nii_snr_min=3.0)
        cn_null_maj = attach_euclid_lines(cn_null_maj, lines_df, qual_codes=(212, 252), ha_snr_min=3.0, nii_snr_min=3.0)
        line_meta["n_cn_phys_pair_galaxies_rgs_ha"] = int(np.isfinite(cn_phys_maj["d_log_ha_lum"].values).sum())
        line_meta["n_cn_phys_pair_galaxies_rgs_n2"] = int(np.isfinite(cn_phys_maj["d_log_nii_ha"].values).sum())

        # Compute exact Horvitz-Thompson stratum inclusion probabilities for weighted descriptive fits
        p_ha_pop = cn_phys_maj[(cn_phys_maj["z"] >= 0.90) & (cn_phys_maj["z"] <= 1.80)]
        stratum_w = np.ones(len(cn_phys_maj), dtype=float)
        stratum_info = []
        for r0, r1 in RP_BINS:
            m_bin = (cn_phys_maj["rp_kpc"] >= r0) & (cn_phys_maj["rp_kpc"] < r1)
            n_pop = int(((p_ha_pop["rp_kpc"] >= r0) & (p_ha_pop["rp_kpc"] < r1)).sum())
            n_obs = int((m_bin & np.isfinite(cn_phys_maj["d_log_ha_lum"])).sum())
            p_inc = min(1.0, n_obs / max(n_pop, 1))
            stratum_w[m_bin.values] = 1.0 / max(p_inc, 1e-6)
            stratum_info.append({"bin": [r0, r1], "n_pop_ha_window": n_pop, "n_rgs_ha": n_obs, "inclusion_prob": round(p_inc, 4)})
        cn_phys_maj["ht_weight"] = stratum_w
        line_meta["stratum_inclusion"] = stratum_info

    # SDSS Legacy + MPA-JHU NGC low-z SF-selected benchmark
    sdss_phys, sdss_vel, sdss_null, sdss_diag = extract_field_pairs_and_controls(
        sdss_df, "SDSS_NGC", is_sdss=True, sf_only=True, return_diagnostics=True
    )
    sdss_phys_maj = sdss_phys[sdss_phys["is_major"]].copy()
    sdss_null_maj = sdss_null[sdss_null["is_major"]].copy()
    print(f"  [SDSS Legacy/MPA-JHU SF] phys_maj={len(sdss_phys_maj):,}, null_maj={len(sdss_null_maj):,}", flush=True)

    # SDSS 55" fibre-collision plate-overlap audit
    print("\n=== SDSS 55\" FIBRE-COLLISION & PLATE-OVERLAP AUDIT ===", flush=True)
    sdss_fc_audit = run_sdss_fibre_collision_audit(sdss_df, sdss_phys_maj)
    if sdss_fc_audit.get("available"):
        ovl_res = sdss_fc_audit["strict_overlap_only_reextraction"]
        print(
            f"  Overlap frac={sdss_fc_audit['frac_galaxies_in_overlap']:.4f} ({sdss_fc_audit['n_unique_plates']} plates) | "
            f"Wide Ovl-NonOvl={sdss_fc_audit['wide_175_280_overlap_vs_nonoverlap_d_ssfr']['diff']:+.4f} ({sdss_fc_audit['wide_175_280_overlap_vs_nonoverlap_d_ssfr']['z']:+.1f}σ) | "
            f"Strict Overlap-Only (12-25-W)={ovl_res['d_ssfr_12_25_minus_wide']['diff']:+.4f} ({ovl_res['d_ssfr_12_25_minus_wide']['z']:+.1f}σ, {ovl_res['sfr_factor_12_25_cw']:.2f}x) | "
            f"(17.5-50-W)={ovl_res['d_ssfr_17p5_50_minus_wide']['diff']:+.4f} ({ovl_res['d_ssfr_17p5_50_minus_wide']['z']:+.1f}σ, {ovl_res['sfr_factor_17p5_50_cw']:.2f}x)",
            flush=True,
        )

    # Redshift error, quality flags, and object_id 1:1 uniqueness diagnostics
    z_err_stats = {}
    oid_uniqueness = {}
    for fname, df_f in eu_fields.items():
        oid_uniqueness[fname] = {
            "n_rows": int(len(df_f)),
            "n_unique_object_id": int(df_f["object_id"].nunique()),
            "is_strictly_1_to_1": bool(len(df_f) == df_f["object_id"].nunique()),
        }
        cn_f = df_f[df_f["z"] >= 0.85]
        dz_kms = C_KMS * cn_f["z_err"].values / (1.0 + cn_f["z"].values)
        z_err_stats[fname] = {
            "n_cn": int(len(cn_f)),
            "c_zerr_p10_kms": round(float(np.nanpercentile(dz_kms, 10)), 1),
            "c_zerr_p50_kms": round(float(np.nanpercentile(dz_kms, 50)), 1),
            "c_zerr_p90_kms": round(float(np.nanpercentile(dz_kms, 90)), 1),
            "n_dith_med_p50": round(float(np.nanmedian(cn_f["spe_n_dith_med"].values)), 1) if "spe_n_dith_med" in cn_f.columns else None,
            "frac_z_rel_gt_0p05": round(float((cn_f["z_rel"].values > 0.05).mean()), 4) if "z_rel" in cn_f.columns else None,
            "frac_z_rel_ge_0p5": round(float((cn_f["z_rel"].values >= 0.5).mean()), 4) if "z_rel" in cn_f.columns else None,
            "frac_n_dith_ge_15": round(float((cn_f["spe_n_dith_med"].values >= 15).mean()), 4) if "spe_n_dith_med" in cn_f.columns else None,
            "frac_det_qual_0": round(float((cn_f["det_quality_flag"].values == 0).mean()), 4) if "det_quality_flag" in cn_f.columns else None,
            "frac_spe_class_gal": round(float((cn_f["spe_class"].values == "galaxy").mean()), 4) if "spe_class" in cn_f.columns else None,
        }
    oid_uniqueness["SDSS_NGC"] = {
        "n_rows": int(len(sdss_df)),
        "n_unique_object_id": int(sdss_df["object_id"].nunique()),
        "is_strictly_1_to_1": bool(len(sdss_df) == sdss_df["object_id"].nunique()),
    }

    # Aggregate all-candidate-edge clustering contrast across all 3 fields
    tot_0_500 = sum(field_diags[f]["clustering_contrast_12_50"]["n_pairs_0_500"] for f in ["EDFN", "EDFS", "EDFF"])
    tot_3k_6k = sum(field_diags[f]["clustering_contrast_12_50"]["n_pairs_3000_6000"] for f in ["EDFN", "EDFS", "EDFF"])
    tot_3k_15k = sum(field_diags[f]["clustering_contrast_12_50"]["n_pairs_3000_15000"] for f in ["EDFN", "EDFS", "EDFF"])

    # Multiplicity & component-size diagnostics on Cosmic-Noon major pairs
    comp_sizes = cn_phys_maj.groupby("comp_uid").size().values
    pair_sizes = cn_phys_maj.groupby("pair_uid").size().values
    sdv_cn = cn_phys_maj["sigma_dv_kms"].values

    eu_cols = ["d_ssfr", "d_asymmetry", "d_gini", "d_moment_20", "d_concentration", "d_n_ser", "d_r_vis", "d_sb3x"]
    if has_lines:
        eu_cols += ["d_log_ha_ew", "d_log_ha_lum", "d_log_ha_lum_di", "d_log_nii_lum", "d_log_nii_ha"]

    # Sample-weighted pooled Euclid Cosmic-Noon matched pseudo-pair placebo
    _f_w = {k: z_err_stats[k]["n_cn"] for k in ["EDFN", "EDFS", "EDFF"]}
    _w_tot = sum(_f_w.values())
    pooled_eu_placebo_mean = sum(_f_w[k] * field_diags[k]["placebo_d_ssfr_mean"] for k in _f_w) / _w_tot
    pooled_eu_placebo_se = math.sqrt(sum((_f_w[k] / _w_tot) ** 2 * (field_diags[k]["placebo_d_ssfr_se"] ** 2) for k in _f_w))

    results: dict[str, Any] = {
        "meta": {
            "euclid_release": "Euclid DR1-Foundation (DR1_R1, released 12 November 2026)",
            "deep_survey_area_deg2": {
                "designed_total": 52.7,
                "designed_by_field": {"EDFN": 20.0, "EDFS": 22.7, "EDFF": 10.0},
                "covered_ge1_pass_total": 76.8,
                "covered_ge1_pass_by_field": {"EDFN": 30.6, "EDFS": 33.0, "EDFF": 13.2},
            },
            "sdss_provenance": "SDSS-I/II Legacy Survey spectroscopy + MPA-JHU DR7/DR8 galSpecExtra/galSpecLine via SDSS DR18 SkyServer",
            "sfr_methodologies": {
                "euclid": "PHZ-derived SED sSFR (NNPZ physical parameters)",
                "sdss": "MPA-JHU total aperture-corrected sSFR (fibre emission + photometric aperture correction)",
            },
            "control_counts_by_diagnostic": {
                "phz_sed_ssfr": 10,
                "vis_asymmetry": 10,
                "nisp_rgs_ha_lum": 3,
                "nisp_rgs_ha_ew": 3,
                "nisp_rgs_n2": 3,
            },
            "vis_psf_fwhm_arcsec": 0.18,
            "bootstrap_iterations_primary": 2000,
            "euclid_total_galaxies": int(sum(len(d) for d in eu_fields.values())),
            "euclid_by_field": {k: int(len(v)) for k, v in eu_fields.items()},
            "object_id_uniqueness_audit": oid_uniqueness,
            "euclid_cosmic_noon_galaxies": int(sum(int((v["z"] >= 0.85).sum()) for v in eu_fields.values())),
            "euclid_interm_z_galaxies": int(sum(int((v["z"] < 0.85).sum()) for v in eu_fields.values())),
            "sdss_total_galaxies": int(len(sdss_df)),
            "cn_sf_major_phys_galaxies": int(len(cn_phys_maj)),
            "cn_sf_major_phys_unique_pairs": int(cn_phys_maj["pair_uid"].nunique()),
            "cn_sf_major_phys_connected_components": int(cn_phys_maj["comp_uid"].nunique()),
            "cn_sf_major_null_galaxies": int(len(cn_null_maj)),
            "iz_sf_major_phys_galaxies": int(len(iz_phys_maj)),
            "sdss_sf_major_phys_galaxies": int(len(sdss_phys_maj)),
            "sdss_sf_major_null_galaxies": int(len(sdss_null_maj)),
            "theta_min_euclid_arcsec": THETA_MIN_EUCLID,
            "theta_min_sdss_arcsec": THETA_MIN_SDSS,
            "dv_phys_max_kms": DV_PHYS_MAX,
            "dv_null_kms": [DV_NULL_LO, DV_NULL_HI],
            "major_pair_q_range": [0.25, 1.0],
            "sf_cuts_log_ssfr": {"sdss": SF_CUT_SDSS, "euclid_iz": SF_CUT_EUCLID_IZ, "euclid_cn": SF_CUT_EUCLID_CN},
            "pairwise_sigma_dv_kms": {
                "formal_p10": round(float(np.nanpercentile(sdv_cn, 10)), 1),
                "formal_p50": round(float(np.nanpercentile(sdv_cn, 50)), 1),
                "formal_p90": round(float(np.nanpercentile(sdv_cn, 90)), 1),
                "p10": round(float(np.nanpercentile(sdv_cn, 10)), 1),
                "p50": round(float(np.nanpercentile(sdv_cn, 50)), 1),
                "p90": round(float(np.nanpercentile(sdv_cn, 90)), 1),
                "boundary_500_over_formal_p50": round(500.0 / float(np.nanpercentile(sdv_cn, 50)), 2),
                "boundary_500_over_formal_p90": round(500.0 / float(np.nanpercentile(sdv_cn, 90)), 2),
                "empirical_desi_per_gal_kms": 96.0,
                "empirical_desi_pairwise_kms": 135.8,
                "f_cal_empirical_over_formal_p50": round(135.8 / float(np.nanpercentile(sdv_cn, 50)), 2),
                "boundary_500_over_empirical_p50": round(500.0 / 135.8, 2),
                "boundary_500_over_empirical_p90": round(500.0 / (float(np.nanpercentile(sdv_cn, 90)) * (135.8 / float(np.nanpercentile(sdv_cn, 50)))), 2),
            },
            "graph_dependence": {
                "frac_pairs_with_2_members": round(float((pair_sizes == 2).mean()), 4),
                "frac_pairs_with_1_member_only": round(float((pair_sizes == 1).mean()), 4),
                "frac_galaxies_with_ge2_candidates": round(float((cn_phys_maj["n_nbr_candidates"].values >= 2).mean()), 4),
                "component_size_max": int(np.max(comp_sizes)),
                "frac_components_size_gt2": round(float((comp_sizes > 2).mean()), 4),
                "pooled_euclid_cn_placebo_d_ssfr": {"mean": round(pooled_eu_placebo_mean, 5), "se": round(pooled_eu_placebo_se, 5)},
                "field_ctrl_reuse_and_placebo": field_diags,
                "sdss_placebo": sdss_diag,
            },
            "clustering_contrast_12_50_all_edges": {
                "n_pairs_0_500": int(tot_0_500),
                "n_pairs_3000_6000": int(tot_3k_6k),
                "n_pairs_3000_15000": int(tot_3k_15k),
                "density_ratio_per_kms_vs_3k_6k": round((tot_0_500 / 500.0) / max(tot_3k_6k / 3000.0, 1e-9), 2),
                "density_ratio_per_kms_vs_3k_15k": round((tot_0_500 / 500.0) / max(tot_3k_15k / 12000.0, 1e-9), 2),
            },
            "field_quality_summary": z_err_stats,
            "line_catalog_summary": line_meta,
        }
    }
    results["sdss_fibre_collision_audit"] = sdss_fc_audit

    # 1. Cosmic-Noon Major-Pair r_p Profile (2,000-iter component bootstrap + two-way control-reuse correction)
    print("\n=== 1. COSMIC-NOON (0.85 <= z <= 1.85) SF MAJOR PAIRS vs VELOCITY-OFFSET NULL (2,000 BOOTS + TWO-WAY SE) ===", flush=True)
    results["cosmic_noon_rp_profile"] = summarize_rp_bins(cn_phys_maj, cn_null_maj, eu_cols, n_boot=2000)
    for row in results["cosmic_noon_rp_profile"]:
        s = row["d_ssfr"]
        a = row["d_asymmetry"]
        hl = row.get("d_log_ha_lum")
        nh = row.get("d_log_nii_ha")
        msg = (
            f"  [{row['rp_lo']:3.0f},{row['rp_hi']:3.0f}) N={row['n_phys']:5d} ({row['n_phys_components']:5d} comp) | "
            f"sSFR Δ={s['diff_phys_minus_null']:+.4f} ({s['diff_z']:+.1f}σ; 2way {s['diff_z_twoway']:+.1f}σ, inf={s['phys_se_twoway_inflation']:.3f}x) | "
            f"Asym Δ={a['diff_phys_minus_null']:+.4f} ({a['diff_z']:+.1f}σ; 2way {a['diff_z_twoway']:+.1f}σ)"
        )
        if hl and hl["diff_phys_minus_null"] is not None:
            msg += f" | L(Ha) Δ={hl['diff_phys_minus_null']:+.4f} ({hl['diff_z']:+.1f}σ)"
        if nh and nh["diff_phys_minus_null"] is not None:
            msg += f" | N2 Δ={nh['diff_phys_minus_null']:+.4f} ({nh['diff_z']:+.1f}σ)"
        print(msg, flush=True)

    c12 = cn_phys_maj[(cn_phys_maj["rp_kpc"] >= 12) & (cn_phys_maj["rp_kpc"] < 25)]
    c50 = cn_phys_maj[(cn_phys_maj["rp_kpc"] >= 12) & (cn_phys_maj["rp_kpc"] < 50)]
    w280 = cn_phys_maj[(cn_phys_maj["rp_kpc"] >= 175) & (cn_phys_maj["rp_kpc"] < 280)]
    results["cosmic_noon_close_minus_wide"] = {
        "ssfr_12_25_minus_175_280": diff_stats(c12, w280, "d_ssfr", n_boot=2000, seed=101),
        "ssfr_12_50_minus_175_280": diff_stats(c50, w280, "d_ssfr", n_boot=2000, seed=102),
        "asym_12_25_minus_175_280": diff_stats(c12, w280, "d_asymmetry", n_boot=2000, seed=103),
        "asym_12_50_minus_175_280": diff_stats(c50, w280, "d_asymmetry", n_boot=2000, seed=104),
    }
    di_canonical_cw = None
    di_canonical_pn = None
    if has_lines:
        di_canonical_cw = diff_stats(c12, w280, "d_log_ha_lum_di", n_boot=2000, seed=117)
        di_canonical_pn = diff_stats(c12, cn_null_maj[cn_null_maj["rp_kpc"] < 25], "d_log_ha_lum_di", n_boot=2000, seed=119)
        results["cosmic_noon_close_minus_wide"]["ha_ew_12_25_minus_175_280"] = diff_stats(c12, w280, "d_log_ha_ew", n_boot=2000, seed=105)
        results["cosmic_noon_close_minus_wide"]["ha_ew_12_50_minus_175_280"] = diff_stats(c50, w280, "d_log_ha_ew", n_boot=2000, seed=106)
        results["cosmic_noon_close_minus_wide"]["ha_lum_12_25_minus_175_280"] = diff_stats(c12, w280, "d_log_ha_lum", n_boot=2000, seed=107)
        results["cosmic_noon_close_minus_wide"]["ha_lum_di_12_25_minus_175_280"] = di_canonical_cw
        results["cosmic_noon_close_minus_wide"]["nii_lum_12_25_minus_175_280"] = diff_stats(c12, w280, "d_log_nii_lum", n_boot=2000, seed=118)
        results["cosmic_noon_close_minus_wide"]["nii_ha_12_25_minus_175_280"] = diff_stats(c12, w280, "d_log_nii_ha", n_boot=2000, seed=108)

    # 2. Descriptive Unbinned Exponential Profile Fits (no nominal Wilks p-values due to Davies 1987)
    print("\n=== 2. DESCRIPTIVE UNBINNED EXPONENTIAL PROFILE FITS (+ HT-WEIGHTED NISP) ===", flush=True)
    results["mle_fits"] = {
        "cn_d_ssfr_phys": fit_exponential_profile(cn_phys_maj["rp_kpc"].values, cn_phys_maj["d_ssfr"].values),
        "cn_d_ssfr_null": fit_exponential_profile(cn_null_maj["rp_kpc"].values, cn_null_maj["d_ssfr"].values),
        "cn_d_asymmetry_phys": fit_exponential_profile(cn_phys_maj["rp_kpc"].values, cn_phys_maj["d_asymmetry"].values),
        "cn_d_asymmetry_null": fit_exponential_profile(cn_null_maj["rp_kpc"].values, cn_null_maj["d_asymmetry"].values),
        "sdss_d_ssfr_phys": fit_exponential_profile(sdss_phys_maj["rp_kpc"].values, sdss_phys_maj["d_ssfr"].values),
        "sdss_d_ha_ew_phys": fit_exponential_profile(sdss_phys_maj["rp_kpc"].values, sdss_phys_maj["d_log_ha_ew"].values),
        "sdss_d_ha_lum_phys": fit_exponential_profile(sdss_phys_maj["rp_kpc"].values, sdss_phys_maj["d_log_ha_lum"].values),
    }
    if has_lines:
        ht_w = cn_phys_maj["ht_weight"].values
        results["mle_fits"]["cn_d_ha_ew_phys"] = fit_exponential_profile(cn_phys_maj["rp_kpc"].values, cn_phys_maj["d_log_ha_ew"].values)
        results["mle_fits"]["cn_d_ha_ew_null"] = fit_exponential_profile(cn_null_maj["rp_kpc"].values, cn_null_maj["d_log_ha_ew"].values)
        results["mle_fits"]["cn_d_ha_lum_phys"] = fit_exponential_profile(cn_phys_maj["rp_kpc"].values, cn_phys_maj["d_log_ha_lum"].values)
        results["mle_fits"]["cn_d_ha_lum_phys_htw"] = fit_exponential_profile(cn_phys_maj["rp_kpc"].values, cn_phys_maj["d_log_ha_lum"].values, weights=ht_w)
        results["mle_fits"]["cn_d_ha_lum_null"] = fit_exponential_profile(cn_null_maj["rp_kpc"].values, cn_null_maj["d_log_ha_lum"].values)
        results["mle_fits"]["cn_d_nii_ha_phys"] = fit_exponential_profile(cn_phys_maj["rp_kpc"].values, cn_phys_maj["d_log_nii_ha"].values)
        results["mle_fits"]["cn_d_nii_ha_phys_htw"] = fit_exponential_profile(cn_phys_maj["rp_kpc"].values, cn_phys_maj["d_log_nii_ha"].values, weights=ht_w)
        results["mle_fits"]["cn_d_nii_ha_null"] = fit_exponential_profile(cn_null_maj["rp_kpc"].values, cn_null_maj["d_log_nii_ha"].values)
    for k, v in results["mle_fits"].items():
        if "A0" in v:
            print(f"  {k:24s}: A0={v['A0']:+.4f} r0={v['r0_kpc']:5.1f}kpc c0={v['c0']:+.4f} | d2lnL_desc={v['d2lnL_vs_const_descriptive']:6.1f}", flush=True)

    # 3. Fixed-Angular-Scale, Redshift-Stratified, & Matched 4D (theta, z, M_*, q) Robustness Tests
    print("\n=== 3. FIXED-ANGULAR-SCALE, REDSHIFT-STRATIFIED & MATCHED 4D (theta,z,M,q) ROBUSTNESS TESTS ===", flush=True)
    theta_rows = []
    for t0, t1 in THETA_BINS:
        sp = cn_phys_maj[(cn_phys_maj["sep_as"] >= t0) & (cn_phys_maj["sep_as"] < t1)]
        sn = cn_null_maj[(cn_null_maj["sep_as"] >= t0) & (cn_null_maj["sep_as"] < t1)]
        ds = diff_stats(sp, sn, "d_ssfr", n_boot=2000, seed=130)
        da_ = diff_stats(sp, sn, "d_asymmetry", n_boot=2000, seed=131)
        rec = {"theta_lo": t0, "theta_hi": t1, "rp_med": round(float(sp["rp_kpc"].median()), 1) if len(sp) else None, "d_ssfr": ds, "d_asymmetry": da_}
        if has_lines:
            rec["d_log_ha_lum"] = diff_stats(sp, sn, "d_log_ha_lum", n_boot=1000, seed=132)
            rec["d_log_nii_ha"] = diff_stats(sp, sn, "d_log_nii_ha", n_boot=1000, seed=133)
        theta_rows.append(rec)
        print(f"  theta [{t0:4.1f}\",{t1:4.1f}\") (rp~{rec['rp_med']:5.1f} kpc) | ΔsSFR={ds['diff']:+.4f} ({ds['z']:+.1f}σ) | ΔAsym={da_['diff']:+.4f} ({da_['z']:+.1f}σ)", flush=True)

    fe_phys_ssfr = fixed_z_fe_slope(cn_phys_maj, "d_ssfr", z_step=0.05)
    fe_null_ssfr = fixed_z_fe_slope(cn_null_maj, "d_ssfr", z_step=0.05)
    fe_phys_asym = fixed_z_fe_slope(cn_phys_maj, "d_asymmetry", z_step=0.05)
    fe_null_asym = fixed_z_fe_slope(cn_null_maj, "d_asymmetry", z_step=0.05)

    m4d_close_ssfr = matched_4d_cell_test(cn_phys_maj, cn_null_maj, "d_ssfr", 2.0, 6.0)
    m4d_close_asym = matched_4d_cell_test(cn_phys_maj, cn_null_maj, "d_asymmetry", 2.0, 6.0)
    m4d_wide_ssfr = matched_4d_cell_test(cn_phys_maj, cn_null_maj, "d_ssfr", 10.0, 20.0)
    m4d_wide_asym = matched_4d_cell_test(cn_phys_maj, cn_null_maj, "d_asymmetry", 10.0, 20.0)
    print(f"  Matched 4D (θ,z,M,q) cells [2\",6\"): ATT ΔsSFR={m4d_close_ssfr['diff_nweighted']:+.4f}±{m4d_close_ssfr['se_nweighted']:.4f} ({m4d_close_ssfr['z_nweighted']:+.1f}σ, {m4d_close_ssfr['n_cells']} cells, med={m4d_close_ssfr['cell_diff_median']:+.4f}, {100*m4d_close_ssfr['frac_cells_positive']:.1f}%>0) | ΔAsym={m4d_close_asym['diff_nweighted']:+.4f} ({m4d_close_asym['z_nweighted']:+.1f}σ)", flush=True)
    print(f"  Fixed-z FE slope (dz=0.05): sSFR phys={fe_phys_ssfr['beta_log_rp']:+.4f} ({fe_phys_ssfr['z_cluster']:+.1f}σ) vs null={fe_null_ssfr['beta_log_rp']:+.4f} ({fe_null_ssfr['z_cluster']:+.1f}σ)", flush=True)

    results["angular_and_redshift_stratified_tests"] = {
        "fixed_theta_bins": theta_rows,
        "matched_4d_theta_z_m_q_cells": {
            "close_2_6as_d_ssfr": m4d_close_ssfr,
            "close_2_6as_d_asymmetry": m4d_close_asym,
            "wide_10_20as_d_ssfr": m4d_wide_ssfr,
            "wide_10_20as_d_asymmetry": m4d_wide_asym,
        },
        "fixed_z_fe_slopes": {
            "d_ssfr_phys": fe_phys_ssfr,
            "d_ssfr_null": fe_null_ssfr,
            "d_asymmetry_phys": fe_phys_asym,
            "d_asymmetry_null": fe_null_asym,
        },
    }

    # 4. Unbiased ALL-Candidate-Edge Line-of-Sight Velocity Profile |dv| at r_p in [12, 50) kpc
    #    Complete gap-free tiling of [0, 15,000) km/s with BOTH directed edges and undirected pairs!
    print("\n=== 4. UNBIASED ALL-CANDIDATE-EDGE LINE-OF-SIGHT VELOCITY PROFILE |dv| (r_p=12-50 kpc, GAP-FREE 0-15,000 km/s) ===", flush=True)
    cn_vel = eu_vel[eu_vel["z"] >= 0.85].copy()
    sv_chance = cn_vel[(cn_vel["dv_kms"] >= 3000.0) & (cn_vel["dv_kms"] < 15000.0)]
    bs_ch = clustered_bootstrap_ci(sv_chance["d_ssfr"].values, sv_chance["comp_uid"].values, n_boot=2000, seed=55)
    ba_ch = clustered_bootstrap_ci(sv_chance["d_asymmetry"].values, sv_chance["comp_uid"].values, n_boot=2000, seed=56)

    vel_rows = []
    vel_rows_low_err = []
    for v0, v1 in DV_BINS:
        sv = cn_vel[(cn_vel["dv_kms"] >= v0) & (cn_vel["dv_kms"] < v1)]
        bs = clustered_bootstrap_ci(sv["d_ssfr"].values, sv["comp_uid"].values, n_boot=2000, seed=50)
        ba = clustered_bootstrap_ci(sv["d_asymmetry"].values, sv["comp_uid"].values, n_boot=2000, seed=51)
        ds_vc = bs["est"] - bs_ch["est"]
        ds_vc_se = math.hypot(bs["se"], bs_ch["se"])
        da_vc = ba["est"] - ba_ch["est"]
        da_vc_se = math.hypot(ba["se"], ba_ch["se"])
        row = {
            "dv_lo": v0,
            "dv_hi": v1,
            "dv_med": round(float(sv["dv_kms"].median()), 1) if len(sv) else None,
            "sigma_dv_med": round(float(sv["sigma_dv_kms"].median()), 1) if len(sv) else None,
            "n_edges": int(len(sv)),
            "n_undirected_pairs": int(sv["pair_uid"].nunique()) if len(sv) else 0,
            "n_unique_galaxies": int(sv["object_id"].nunique()) if len(sv) else 0,
            "n_clusters": bs["n_clusters"],
            "d_ssfr_mean": round(bs["est"], 5) if np.isfinite(bs["est"]) else None,
            "d_ssfr_se": round(bs["se"], 5) if np.isfinite(bs["se"]) else None,
            "d_ssfr_z": round(bs["est"] / bs["se"], 2) if (np.isfinite(bs["se"]) and bs["se"] > 0) else None,
            "d_ssfr_minus_chance": round(ds_vc, 5) if np.isfinite(ds_vc) else None,
            "d_ssfr_minus_chance_se": round(ds_vc_se, 5) if np.isfinite(ds_vc_se) else None,
            "d_ssfr_minus_chance_z": round(ds_vc / ds_vc_se, 2) if (np.isfinite(ds_vc_se) and ds_vc_se > 0) else None,
            "d_asym_mean": round(ba["est"], 5) if np.isfinite(ba["est"]) else None,
            "d_asym_se": round(ba["se"], 5) if np.isfinite(ba["se"]) else None,
            "d_asym_z": round(ba["est"] / ba["se"], 2) if (np.isfinite(ba["se"]) and ba["se"] > 0) else None,
            "d_asym_minus_chance": round(da_vc, 5) if np.isfinite(da_vc) else None,
            "d_asym_minus_chance_se": round(da_vc_se, 5) if np.isfinite(da_vc_se) else None,
            "d_asym_minus_chance_z": round(da_vc / da_vc_se, 2) if (np.isfinite(da_vc_se) and da_vc_se > 0) else None,
        }
        vel_rows.append(row)
        print(
            f"  |dv| [{v0:5.0f},{v1:5.0f}) N_dir={row['n_edges']:5d} N_undir={row['n_undirected_pairs']:5d} ({row['n_clusters']:5d} comp) | "
            f"sSFR={row['d_ssfr_mean']:+.4f} (vs ch={row['d_ssfr_minus_chance']:+.4f}, {row['d_ssfr_minus_chance_z']:+.1f}σ) | "
            f"Asym={row['d_asym_mean']:+.4f} (vs ch={row['d_asym_minus_chance']:+.4f}, {row['d_asym_minus_chance_z']:+.1f}σ)",
            flush=True,
        )

        sv_le = sv[sv["sigma_dv_kms"] < 100.0]
        bs_le = clustered_bootstrap_ci(sv_le["d_ssfr"].values, sv_le["comp_uid"].values, n_boot=1000, seed=52)
        ba_le = clustered_bootstrap_ci(sv_le["d_asymmetry"].values, sv_le["comp_uid"].values, n_boot=1000, seed=53)
        vel_rows_low_err.append({
            "dv_lo": v0,
            "dv_hi": v1,
            "n_edges": int(len(sv_le)),
            "n_undirected_pairs": int(sv_le["pair_uid"].nunique()) if len(sv_le) else 0,
            "sigma_dv_med": round(float(sv_le["sigma_dv_kms"].median()), 1) if len(sv_le) else None,
            "d_ssfr_mean": round(bs_le["est"], 5) if np.isfinite(bs_le["est"]) else None,
            "d_ssfr_se": round(bs_le["se"], 5) if np.isfinite(bs_le["se"]) else None,
            "d_asym_mean": round(ba_le["est"], 5) if np.isfinite(ba_le["est"]) else None,
            "d_asym_se": round(ba_le["se"], 5) if np.isfinite(ba_le["se"]) else None,
        })
    results["velocity_profile"] = vel_rows
    results["velocity_profile_sigma_dv_lt100"] = vel_rows_low_err

    # 5. Three Independent Sky Fields (EDFN vs EDFS vs EDFF)
    print("\n=== 5. THREE DEEP FIELDS (Cosmic Noon SF, r_p < 50 kpc) ===", flush=True)
    hemi = {}
    for fname in ["EDFN", "EDFS", "EDFF"]:
        sp = cn_phys_maj[(cn_phys_maj["field"] == fname) & (cn_phys_maj["rp_kpc"] < 50.0)]
        sn = cn_null_maj[(cn_null_maj["field"] == fname) & (cn_null_maj["rp_kpc"] < 50.0)]
        sw = cn_phys_maj[(cn_phys_maj["field"] == fname) & (cn_phys_maj["rp_kpc"] >= 175.0)]
        ds = diff_stats(sp, sn, "d_ssfr", n_boot=2000, seed=60)
        da_ = diff_stats(sp, sn, "d_asymmetry", n_boot=2000, seed=62)
        dcw = diff_stats(sp, sw, "d_ssfr", n_boot=2000, seed=64)
        hemi[fname] = {"n_phys": int(len(sp)), "n_null": int(len(sn)), "d_ssfr": ds, "d_ssfr_close_minus_wide": dcw, "d_asymmetry": da_}
        print(f"  {fname}: N={len(sp):5d} | ΔsSFR={ds['diff']:+.4f}±{ds['se']:.4f} ({ds['z']:+.1f}σ) | ΔAsym={da_['diff']:+.4f}±{da_['se']:.4f} ({da_['z']:+.1f}σ)", flush=True)
    results["hemisphere_splits"] = hemi

    # 6. Pair Position-Angle Isotropy (+ EW(Halpha), L(Halpha), and N2 PA-quadrant Cochran Q heterogeneity test!)
    print("\n=== 6. PAIR POSITION-ANGLE ISOTROPY (r_p < 50 kpc) ===", flush=True)
    close_cn_u = cn_phys_maj[cn_phys_maj["rp_kpc"] < 50.0].drop_duplicates(subset=["pair_uid"])
    pa_counts, _ = np.histogram(close_cn_u["pa_deg"].values, bins=np.linspace(0, 180, 7))
    exp_cnt = len(close_cn_u) / 6.0
    pa_chi2 = float(np.sum((pa_counts - exp_cnt) ** 2 / exp_cnt))
    pa_p = float(chi2.sf(pa_chi2, df=5))
    pa_quads = []
    close_p = cn_phys_maj[cn_phys_maj["rp_kpc"] < 50.0]
    close_n = cn_null_maj[cn_null_maj["rp_kpc"] < 50.0]
    for p0, p1 in [(0, 45), (45, 90), (90, 135), (135, 180)]:
        sq_p = close_p[(close_p["pa_deg"] >= p0) & (close_p["pa_deg"] < p1)]
        sq_n = close_n[(close_n["pa_deg"] >= p0) & (close_n["pa_deg"] < p1)]
        ds = diff_stats(sq_p, sq_n, "d_ssfr", n_boot=1000, seed=70)
        da_ = diff_stats(sq_p, sq_n, "d_asymmetry", n_boot=1000, seed=72)
        qrec = {"pa_range": [p0, p1], "n_phys": int(len(sq_p)), "d_ssfr": ds, "d_asymmetry": da_}
        if has_lines:
            qrec["d_log_ha_ew_null_only"] = clustered_bootstrap_ci(sq_n["d_log_ha_ew"].values, sq_n["comp_uid"].values, n_boot=1000, seed=74)
            qrec["d_log_ha_lum"] = diff_stats(sq_p, sq_n, "d_log_ha_lum", n_boot=1000, seed=75)
            qrec["d_log_nii_ha"] = diff_stats(sq_p, sq_n, "d_log_nii_ha", n_boot=1000, seed=76)
        pa_quads.append(qrec)
        n2_str = f" | ΔN2={qrec['d_log_nii_ha']['diff']:+.4f} ({qrec['d_log_nii_ha']['z']:+.1f}σ)" if has_lines else ""
        print(f"  PA [{p0:3d},{p1:3d})° N={len(sq_p):4d} | ΔsSFR={ds['diff']:+.4f} ({ds['z']:+.1f}σ) | ΔAsym={da_['diff']:+.4f} ({da_['z']:+.1f}σ){n2_str}", flush=True)

    n2_het = None
    if has_lines:
        q_v = np.array([q["d_log_nii_ha"]["diff"] for q in pa_quads], dtype=float)
        q_s = np.array([q["d_log_nii_ha"]["se"] for q in pa_quads], dtype=float)
        q_w = 1.0 / (q_s ** 2)
        q_mu = float(np.sum(q_w * q_v) / np.sum(q_w))
        q_stat = float(np.sum(q_w * (q_v - q_mu) ** 2))
        q_p = float(chi2.sf(q_stat, df=3))
        n2_het = {"cochran_q_3dof": round(q_stat, 2), "p_value": round(q_p, 4), "ivw_mean": round(q_mu, 5)}
        print(f"  PA-quadrant N2 heterogeneity: Cochran Q={q_stat:.2f} (df=3, p={q_p:.4f})", flush=True)

    results["pa_isotropy"] = {
        "n_unique_pairs": int(len(close_cn_u)),
        "counts_30deg_bins": [int(x) for x in pa_counts],
        "chi2_uniform_5dof": round(pa_chi2, 2),
        "p_uniform": round(pa_p, 4),
        "quadrant_signals": pa_quads,
        "n2_pa_heterogeneity": n2_het,
    }

    # 7. Primary Internal Euclid Cosmic Evolution (z=0.71 -> 1.57) + Provisional SDSS Local Benchmark (~8.5 Gyr)
    print("\n=== 7. COSMIC EVOLUTION: PRIMARY INTERNAL EUCLID (z=0.71->1.57) + PROVISIONAL SDSS ANCHOR ===", flush=True)
    results["sdss_rp_profile"] = summarize_rp_bins(sdss_phys_maj, sdss_null_maj, ["d_ssfr", "d_log_ha_lum", "d_log_ha_ew", "d_log_nii_ha", "d_bpt_agn", "d_sb3x"], n_boot=2000)
    results["interm_z_rp_profile"] = summarize_rp_bins(iz_phys_maj, iz_null_maj, ["d_ssfr", "d_asymmetry", "d_sb3x"], n_boot=2000)

    cosmic_bins = [
        ("SDSS Legacy/MPA-JHU (0.03-0.12)", 0.03, 0.12, sdss_phys_maj, sdss_null_maj, THETA_MIN_SDSS),
        ("Euclid DR1-F (0.30-0.85)", 0.30, 0.85, iz_phys_maj, iz_null_maj, THETA_MIN_EUCLID),
        ("Euclid DR1-F (0.85-1.35)", 0.85, 1.35, cn_phys_maj[cn_phys_maj["z"] < 1.35], cn_null_maj[cn_null_maj["z"] < 1.35], THETA_MIN_EUCLID),
        ("Euclid DR1-F (1.35-1.85)", 1.35, 1.85, cn_phys_maj[cn_phys_maj["z"] >= 1.35], cn_null_maj[cn_null_maj["z"] >= 1.35], THETA_MIN_EUCLID),
    ]
    evo = []
    for label, z0, z1, sp_all, sn_all, th_min in cosmic_bins:
        sp_m = sp_all[sp_all["logm"].between(9.5, 11.0)]
        sn_m = sn_all[sn_all["logm"].between(9.5, 11.0)]
        p25 = sp_m[sp_m["rp_kpc"].between(12, 25, inclusive="left")]
        n25 = sn_m[sn_m["rp_kpc"].between(12, 25, inclusive="left")]
        p50 = sp_m[sp_m["rp_kpc"].between(12, 50, inclusive="left")]
        n50 = sn_m[sn_m["rp_kpc"].between(12, 50, inclusive="left")]
        p_cc = sp_m[sp_m["rp_kpc"].between(17.5, 50, inclusive="left")]
        pw = sp_m[sp_m["rp_kpc"].between(175, 280, inclusive="left")]

        ds25_pn = diff_stats(p25, n25, "d_ssfr", n_boot=2000, seed=80)
        ds25_cw = diff_stats(p25, pw, "d_ssfr", n_boot=2000, seed=81)
        ds50_pn = diff_stats(p50, n50, "d_ssfr", n_boot=2000, seed=82)
        ds50_cw = diff_stats(p50, pw, "d_ssfr", n_boot=2000, seed=83)
        dscc_cw = diff_stats(p_cc, pw, "d_ssfr", n_boot=2000, seed=183)
        b_p25 = clustered_bootstrap_ci(p25["d_ssfr"].values, p25["comp_uid"].values, n_boot=2000, seed=84)
        b_p50 = clustered_bootstrap_ci(p50["d_ssfr"].values, p50["comp_uid"].values, n_boot=2000, seed=85)
        b_pw = clustered_bootstrap_ci(pw["d_ssfr"].values, pw["comp_uid"].values, n_boot=2000, seed=86)

        z_med = float(p50["z"].median()) if len(p50) else float("nan")
        rp_floor_med = float(th_min * da_kpc_per_arcsec(np.array([z_med]))[0]) if np.isfinite(z_med) else float("nan")

        rec: dict[str, Any] = {
            "epoch": label,
            "z_lo": z0,
            "z_hi": z1,
            "z_med": round(z_med, 3),
            "lookback_gyr": round(lookback_gyr(z_med), 2),
            "rp_floor_at_zmed_kpc": round(rp_floor_med, 2),
            "rp_med_in_12_25_kpc": round(float(p25["rp_kpc"].median()), 2) if len(p25) else None,
            "rp_med_in_17p5_50_kpc": round(float(p_cc["rp_kpc"].median()), 2) if len(p_cc) else None,
            "n_gal_25": int(len(p25)),
            "n_gal_50": int(len(p50)),
            "n_gal_17p5_50": int(len(p_cc)),
            "n_gal_wide": int(len(pw)),
            "d_ssfr_25_phys": round(b_p25["est"], 4),
            "d_ssfr_25_phys_se": round(b_p25["se"], 4),
            "d_ssfr_50_phys": round(b_p50["est"], 4),
            "d_ssfr_50_phys_se": round(b_p50["se"], 4),
            "d_ssfr_wide_phys": round(b_pw["est"], 4),
            "d_ssfr_wide_phys_se": round(b_pw["se"], 4),
            "d_ssfr_25_minus_wide": ds25_cw,
            "d_ssfr_50_minus_wide": ds50_cw,
            "d_ssfr_17p5_50_minus_wide": dscc_cw,
            "d_ssfr_25_minus_null": ds25_pn,
            "d_ssfr_50_minus_null": ds50_pn,
            "sfr_factor_25_cw": round(10.0 ** ds25_cw["diff"], 3) if ds25_cw["diff"] is not None else None,
            "sfr_excess_above_1_25_cw": round(10.0 ** ds25_cw["diff"] - 1.0, 3) if ds25_cw["diff"] is not None else None,
            "sfr_factor_50_cw": round(10.0 ** ds50_cw["diff"], 3) if ds50_cw["diff"] is not None else None,
            "sfr_factor_17p5_50_cw": round(10.0 ** dscc_cw["diff"], 3) if dscc_cw["diff"] is not None else None,
            "sfr_excess_above_1_17p5_50_cw": round(10.0 ** dscc_cw["diff"] - 1.0, 3) if dscc_cw["diff"] is not None else None,
        }
        if "d_asymmetry" in sp_m.columns:
            rec["d_asym_50_minus_null"] = diff_stats(p50, n50, "d_asymmetry", n_boot=2000, seed=87)
            rec["d_asym_25_minus_null"] = diff_stats(p25, n25, "d_asymmetry", n_boot=2000, seed=88)
        if "d_log_ha_lum" in sp_m.columns and np.isfinite(p25["d_log_ha_lum"].values).sum() >= 20:
            rec["d_ha_lum_25_minus_wide"] = diff_stats(p25, pw, "d_log_ha_lum", n_boot=2000, seed=189)
            rec["d_ha_lum_50_minus_wide"] = diff_stats(p50, pw, "d_log_ha_lum", n_boot=2000, seed=190)
            rec["d_ha_lum_17p5_50_minus_wide"] = diff_stats(p_cc, pw, "d_log_ha_lum", n_boot=2000, seed=196)
            rec["d_ha_lum_25_minus_null"] = diff_stats(p25, n25, "d_log_ha_lum", n_boot=2000, seed=191)
            rec["ha_lum_factor_25_cw"] = round(10.0 ** rec["d_ha_lum_25_minus_wide"]["diff"], 3) if rec["d_ha_lum_25_minus_wide"]["diff"] is not None else None
        if "d_log_nii_ha" in sp_m.columns and np.isfinite(p25["d_log_nii_ha"].values).sum() >= 20:
            rec["d_nii_ha_25_minus_wide"] = diff_stats(p25, pw, "d_log_nii_ha", n_boot=2000, seed=194)
            rec["d_nii_ha_25_minus_null"] = diff_stats(p25, n25, "d_log_nii_ha", n_boot=2000, seed=195)
        evo.append(rec)
        print(
            f"  {label:32s} z={rec['z_med']:.3f} (t_LB={rec['lookback_gyr']:.2f}Gyr, floor={rec['rp_floor_at_zmed_kpc']:.1f}kpc): "
            f"(12-25-W)={ds25_cw['diff']:+.4f} ({rec['sfr_factor_25_cw']:.2f}x) | "
            f"(17.5-50-W)={dscc_cw['diff']:+.4f}±{dscc_cw['se']:.4f} ({rec['sfr_factor_17p5_50_cw']:.2f}x, {dscc_cw['z']:+.1f}σ)",
            flush=True,
        )
    results["cosmic_evolution"] = evo

    # 8. Mass-Ratio (q = M_sec / M_prim), Stellar-Mass, and Morphology (n_ser) Scaling
    print("\n=== 8. MASS-RATIO, STELLAR-MASS & MORPHOLOGY SCALING (Cosmic Noon SF, r_p < 50 kpc) ===", flush=True)
    scaling = {}
    splits = [
        ("Major 0.50<=q<=1.00 (dlogM<=0.30)", cn_phys_maj[(cn_phys_maj["dlogm"] <= 0.30) & (cn_phys_maj["rp_kpc"] < 50)], cn_null_maj[(cn_null_maj["dlogm"] <= 0.30) & (cn_null_maj["rp_kpc"] < 50)]),
        ("Major 0.25<=q<0.50 (0.30-0.60)", cn_phys_maj[(cn_phys_maj["dlogm"] > 0.30) & (cn_phys_maj["rp_kpc"] < 50)], cn_null_maj[(cn_null_maj["dlogm"] > 0.30) & (cn_null_maj["rp_kpc"] < 50)]),
        ("Minor 0.10<=q<0.25 (0.60-1.00)", cn_phys_min[cn_phys_min["rp_kpc"] < 50], cn_null_min[cn_null_min["rp_kpc"] < 50]),
        ("Low Mass (logM 9.0-9.7)", cn_phys_maj[(cn_phys_maj["logm"] < 9.7) & (cn_phys_maj["rp_kpc"] < 50)], cn_null_maj[(cn_null_maj["logm"] < 9.7) & (cn_null_maj["rp_kpc"] < 50)]),
        ("Mid Mass (logM 9.7-10.3)", cn_phys_maj[(cn_phys_maj["logm"].between(9.7, 10.3)) & (cn_phys_maj["rp_kpc"] < 50)], cn_null_maj[(cn_null_maj["logm"].between(9.7, 10.3)) & (cn_null_maj["rp_kpc"] < 50)]),
        ("High Mass (logM >= 10.3)", cn_phys_maj[(cn_phys_maj["logm"] >= 10.3) & (cn_phys_maj["rp_kpc"] < 50)], cn_null_maj[(cn_null_maj["logm"] >= 10.3) & (cn_null_maj["rp_kpc"] < 50)]),
        ("Disk-like (n_ser < 1.5)", cn_phys_maj[(cn_phys_maj["n_ser"] < 1.5) & (cn_phys_maj["rp_kpc"] < 50)], cn_null_maj[(cn_null_maj["n_ser"] < 1.5) & (cn_null_maj["rp_kpc"] < 50)]),
        ("Intermediate (1.5<=n_ser<=2.5)", cn_phys_maj[(cn_phys_maj["n_ser"].between(1.5, 2.5)) & (cn_phys_maj["rp_kpc"] < 50)], cn_null_maj[(cn_null_maj["n_ser"].between(1.5, 2.5)) & (cn_null_maj["rp_kpc"] < 50)]),
        ("Compact/High-n (n_ser > 2.5)", cn_phys_maj[(cn_phys_maj["n_ser"] > 2.5) & (cn_phys_maj["rp_kpc"] < 50)], cn_null_maj[(cn_null_maj["n_ser"] > 2.5) & (cn_null_maj["rp_kpc"] < 50)]),
    ]
    for label, sp, sn in splits:
        ds = diff_stats(sp, sn, "d_ssfr", n_boot=1000, seed=94)
        da_ = diff_stats(sp, sn, "d_asymmetry", n_boot=1000, seed=96)
        scaling[label] = {"n_phys": int(len(sp)), "n_null": int(len(sn)), "d_ssfr": ds, "d_asymmetry": da_}
        print(f"  {label:34s} N={len(sp):5d} | ΔsSFR={ds['diff']:+.4f}±{ds['se']:.4f} ({ds['z']:+.1f}σ) | ΔAsym={da_['diff']:+.4f}±{da_['se']:.4f} ({da_['z']:+.1f}σ)", flush=True)
    results["mass_ratio_morphology_scaling"] = scaling

    # 9. Comprehensive Systematic & Official Euclid DR1-Foundation Quality Audits
    print("\n=== 9. SYSTEMATIC & OFFICIAL EUCLID DR1-FOUNDATION QUALITY AUDITS ===", flush=True)
    audits: dict[str, Any] = {}

    # 9a. Angular floors (including N2 wide-theta checks!)
    for th in [2.0, 3.0, 4.0]:
        sp = cn_phys_maj[(cn_phys_maj["rp_kpc"] < 50.0) & (cn_phys_maj["sep_as"] >= th)]
        sn = cn_null_maj[(cn_null_maj["rp_kpc"] < 50.0) & (cn_null_maj["sep_as"] >= th)]
        sw_th = cn_phys_maj[(cn_phys_maj["rp_kpc"] >= 175.0) & (cn_phys_maj["sep_as"] >= th)]
        rec_th = {
            "d_ssfr": diff_stats(sp, sn, "d_ssfr", 1000, 110),
            "d_asymmetry": diff_stats(sp, sn, "d_asymmetry", 1000, 112),
        }
        if has_lines:
            rec_th["d_nii_ha_12_50_pn"] = diff_stats(sp, sn, "d_log_nii_ha", 1000, 113)
            rec_th["d_nii_ha_12_50_cw"] = diff_stats(sp, sw_th, "d_log_nii_ha", 1000, 114)
        audits[f"theta_ge_{th:.1f}"] = rec_th
        n2_s = f" | ΔN2(p-n)={rec_th['d_nii_ha_12_50_pn']['diff']:+.4f} ({rec_th['d_nii_ha_12_50_pn']['z']:+.1f}σ)" if has_lines else ""
        print(f"  theta >= {th:.1f}\": N={len(sp):5d} | ΔsSFR={rec_th['d_ssfr']['diff']:+.4f} ({rec_th['d_ssfr']['z']:+.1f}σ) | ΔAsym={rec_th['d_asymmetry']['diff']:+.4f} ({rec_th['d_asymmetry']['z']:+.1f}σ){n2_s}", flush=True)

    # 9b. Baseline IRSA reliability cut spe_z_rel > 0.05 on BOTH pair members
    if "z_rel" in cn_phys_maj.columns:
        p_zr = cn_phys_maj[(cn_phys_maj["z_rel"] > 0.05) & (cn_phys_maj["nbr_z_rel"] > 0.05)]
        n_zr = cn_null_maj[(cn_null_maj["z_rel"] > 0.05) & (cn_null_maj["nbr_z_rel"] > 0.05)]
        audits["spe_z_rel_gt_0p05_both_members"] = {
            "frac_retained_cn_phys": round(float(len(p_zr) / max(len(cn_phys_maj), 1)), 4),
            "d_ssfr_lt50_pn": diff_stats(p_zr[p_zr["rp_kpc"] < 50], n_zr[n_zr["rp_kpc"] < 50], "d_ssfr", 2000, 198),
            "d_asymmetry_lt50_pn": diff_stats(p_zr[p_zr["rp_kpc"] < 50], n_zr[n_zr["rp_kpc"] < 50], "d_asymmetry", 2000, 199),
            "d_ha_lum_12_25_cw": diff_stats(p_zr[p_zr["rp_kpc"] < 25], p_zr[p_zr["rp_kpc"] >= 175], "d_log_ha_lum", 2000, 200) if has_lines else None,
            "d_nii_ha_12_25_cw": diff_stats(p_zr[p_zr["rp_kpc"] < 25], p_zr[p_zr["rp_kpc"] >= 175], "d_log_nii_ha", 2000, 205) if has_lines else None,
            "d_nii_ha_12_25_pn": diff_stats(p_zr[p_zr["rp_kpc"] < 25], n_zr[n_zr["rp_kpc"] < 25], "d_log_nii_ha", 2000, 206) if has_lines else None,
        }
        zr_s = audits["spe_z_rel_gt_0p05_both_members"]["d_ssfr_lt50_pn"]
        zr_a = audits["spe_z_rel_gt_0p05_both_members"]["d_asymmetry_lt50_pn"]
        print(f"  spe_z_rel > 0.05 (both members, {100*audits['spe_z_rel_gt_0p05_both_members']['frac_retained_cn_phys']:.1f}% retained): N={zr_s['n_phys']:5d} | ΔsSFR={zr_s['diff']:+.4f} ({zr_s['z']:+.1f}σ) | ΔAsym={zr_a['diff']:+.4f} ({zr_a['z']:+.1f}σ)", flush=True)

        # 9c. Clean SPE+MER+PHZ flags (spe_class='galaxy', error_flags=0, det_quality_flag=0, phz_flags=0) on BOTH pair members
        def clean_flags_mask(d: pd.DataFrame) -> np.ndarray:
            return (
                (d["spe_class"] == "galaxy") & (d["nbr_spe_class"] == "galaxy")
                & (d["spe_error_flag"] == 0) & (d["nbr_spe_error_flag"] == 0)
                & (d["spe_gal_error_flag"] == 0) & (d["nbr_spe_gal_error_flag"] == 0)
                & (d["det_quality_flag"] == 0) & (d["nbr_det_quality_flag"] == 0)
                & (d["phz_flags"] == 0) & (d["nbr_phz_flags"] == 0)
            ).values

        p_cl = cn_phys_maj[clean_flags_mask(cn_phys_maj)]
        n_cl = cn_null_maj[clean_flags_mask(cn_null_maj)]
        audits["clean_spe_mer_phz_flags_lt50"] = {
            "d_ssfr": diff_stats(p_cl[p_cl["rp_kpc"] < 50], n_cl[n_cl["rp_kpc"] < 50], "d_ssfr", 1000, 201),
            "d_asymmetry": diff_stats(p_cl[p_cl["rp_kpc"] < 50], n_cl[n_cl["rp_kpc"] < 50], "d_asymmetry", 1000, 202),
            "d_ha_lum_12_25_cw": diff_stats(p_cl[p_cl["rp_kpc"] < 25], p_cl[p_cl["rp_kpc"] >= 175], "d_log_ha_lum", 1000, 203) if has_lines else None,
            "d_ha_lum_12_25_pn": diff_stats(p_cl[p_cl["rp_kpc"] < 25], n_cl[n_cl["rp_kpc"] < 25], "d_log_ha_lum", 1000, 207) if has_lines else None,
            "d_nii_ha_12_25_cw": diff_stats(p_cl[p_cl["rp_kpc"] < 25], p_cl[p_cl["rp_kpc"] >= 175], "d_log_nii_ha", 1000, 204) if has_lines else None,
        }
        print(f"  Clean SPE+MER+PHZ (det_flag=0): N={len(p_cl[p_cl['rp_kpc']<50]):5d} | ΔsSFR={audits['clean_spe_mer_phz_flags_lt50']['d_ssfr']['diff']:+.4f} ({audits['clean_spe_mer_phz_flags_lt50']['d_ssfr']['z']:+.1f}σ) | ΔAsym={audits['clean_spe_mer_phz_flags_lt50']['d_asymmetry']['diff']:+.4f}", flush=True)

        # 9d. Author-defined stringent SPE-quality subset on BOTH pair members:
        #     spe_z_prob >= 0.999, spe_z_rel >= 0.5, spe_npix > 800, spe_n_dith_med >= 15, |z_ph-z|/(1+z) < 0.05
        #     (explicitly labeled as an author-defined stringent subset, distinct from the PHZ 95%-interval HQ cut)
        def stringent_spe_mask(d: pd.DataFrame) -> np.ndarray:
            dphz1 = np.abs(d["phz_median"].values - d["z"].values) / (1.0 + d["z"].values)
            dphz2 = np.abs(d["nbr_phz_median"].values - d["nbr_z"].values) / (1.0 + d["nbr_z"].values)
            return (
                (d["spe_class"] == "galaxy") & (d["nbr_spe_class"] == "galaxy")
                & (d["spe_error_flag"] == 0) & (d["nbr_spe_error_flag"] == 0)
                & (d["z_prob"] >= 0.999) & (d["nbr_z_prob"] >= 0.999)
                & (d["z_rel"] >= 0.5) & (d["nbr_z_rel"] >= 0.5)
                & (d["spe_npix"] > 800) & (d["nbr_npix"] > 800)
                & (d["spe_n_dith_med"] >= 15) & (d["nbr_n_dith_med"] >= 15)
                & (dphz1 < 0.05) & (dphz2 < 0.05)
            ).values

        p_hq = cn_phys_maj[stringent_spe_mask(cn_phys_maj)]
        n_hq = cn_null_maj[stringent_spe_mask(cn_null_maj)]
        audits["author_stringent_spe_subset"] = {
            "criteria": "spe_class='galaxy', spe_error_flag=0, spe_z_prob>=0.999, spe_z_rel>=0.5, spe_npix>800, spe_n_dith_med>=15, |z_ph-z|/(1+z)<0.05 on BOTH pair members",
            "d_ssfr_lt50_pn": diff_stats(p_hq[p_hq["rp_kpc"] < 50], n_hq[n_hq["rp_kpc"] < 50], "d_ssfr", 2000, 210),
            "d_ssfr_lt50_cw": diff_stats(p_hq[p_hq["rp_kpc"] < 50], p_hq[p_hq["rp_kpc"] >= 175], "d_ssfr", 2000, 211),
            "d_asymmetry_lt50_pn": diff_stats(p_hq[p_hq["rp_kpc"] < 50], n_hq[n_hq["rp_kpc"] < 50], "d_asymmetry", 2000, 212),
            "d_ha_lum_12_25_cw": diff_stats(p_hq[p_hq["rp_kpc"] < 25], p_hq[p_hq["rp_kpc"] >= 175], "d_log_ha_lum", 2000, 213) if has_lines else None,
            "d_nii_ha_12_25_cw": diff_stats(p_hq[p_hq["rp_kpc"] < 25], p_hq[p_hq["rp_kpc"] >= 175], "d_log_nii_ha", 2000, 214) if has_lines else None,
            "d_nii_ha_12_50_cw": diff_stats(p_hq[p_hq["rp_kpc"] < 50], p_hq[p_hq["rp_kpc"] >= 175], "d_log_nii_ha", 2000, 215) if has_lines else None,
        }
        hq_s = audits["author_stringent_spe_subset"]["d_ssfr_lt50_pn"]
        hq_a = audits["author_stringent_spe_subset"]["d_asymmetry_lt50_pn"]
        hq_n = audits["author_stringent_spe_subset"]["d_nii_ha_12_50_cw"]
        print(f"  Author stringent SPE (z_rel>=0.5, d>=15, p>=0.999, dphz<0.05): N={hq_s['n_phys']:4d} | ΔsSFR={hq_s['diff']:+.4f} ({hq_s['z']:+.1f}σ) | ΔAsym={hq_a['diff']:+.4f} ({hq_a['z']:+.1f}σ) | N2(12-50-W)={hq_n['diff'] if hq_n else None}", flush=True)

        # 9e. Tight propagated velocity error sigma_dv < 100 km/s & |dv| < 300 km/s
        p_sv = cn_phys_maj[(cn_phys_maj["sigma_dv_kms"] < 100.0) & (cn_phys_maj["dv_kms"] < 300.0)]
        n_sv = cn_null_maj[cn_null_maj["sigma_dv_kms"] < 100.0]
        audits["tight_sigma_dv_lt100_dv_lt300"] = {
            "d_ssfr_lt50_pn": diff_stats(p_sv[p_sv["rp_kpc"] < 50], n_sv[n_sv["rp_kpc"] < 50], "d_ssfr", 1000, 220),
            "d_asymmetry_lt50_pn": diff_stats(p_sv[p_sv["rp_kpc"] < 50], n_sv[n_sv["rp_kpc"] < 50], "d_asymmetry", 1000, 221),
            "d_ha_lum_12_25_cw": diff_stats(p_sv[p_sv["rp_kpc"] < 25], p_sv[p_sv["rp_kpc"] >= 175], "d_log_ha_lum", 1000, 222) if has_lines else None,
            "d_nii_ha_12_25_cw": diff_stats(p_sv[p_sv["rp_kpc"] < 25], p_sv[p_sv["rp_kpc"] >= 175], "d_log_nii_ha", 1000, 223) if has_lines else None,
        }
        sv_s = audits["tight_sigma_dv_lt100_dv_lt300"]["d_ssfr_lt50_pn"]
        print(f"  Tight σ_Δv<100 & |Δv|<300 km/s: N={sv_s['n_phys']:5d} | ΔsSFR={sv_s['diff']:+.4f} ({sv_s['z']:+.1f}σ)", flush=True)

    # 9f. Strict |phz - z| / (1 + z) < 0.05 (re-matched)
    p_str_l, n_str_l = [], []
    for fname, df_f in eu_fields.items():
        pf, _, nf = extract_field_pairs_and_controls(df_f, fname, is_sdss=False, sf_only=True, dphz_max=0.05)
        p_str_l.append(pf[(pf["z"] >= 0.85) & (pf["is_major"])])
        n_str_l.append(nf[(nf["z"] >= 0.85) & (nf["is_major"])])
    p_str = pd.concat(p_str_l, ignore_index=True)
    n_str = pd.concat(n_str_l, ignore_index=True)
    audits["strict_dphz_0p05_lt50"] = {
        "d_ssfr": diff_stats(p_str[p_str["rp_kpc"] < 50], n_str[n_str["rp_kpc"] < 50], "d_ssfr", 1000, 114),
        "d_ssfr_close_minus_wide": diff_stats(p_str[p_str["rp_kpc"] < 50], p_str[p_str["rp_kpc"] >= 175], "d_ssfr", 1000, 115),
        "d_asymmetry": diff_stats(p_str[p_str["rp_kpc"] < 50], n_str[n_str["rp_kpc"] < 50], "d_asymmetry", 1000, 116),
    }
    print(f"  Strict |phz-z|/(1+z)<0.05: N={len(p_str[p_str['rp_kpc']<50]):5d} | ΔsSFR={audits['strict_dphz_0p05_lt50']['d_ssfr']['diff']:+.4f} ({audits['strict_dphz_0p05_lt50']['d_ssfr']['z']:+.1f}σ)", flush=True)

    # 9g. 3D (z, logM, n_ser) morphology-matched controls
    p_m3_l, n_m3_l = [], []
    for fname, df_f in eu_fields.items():
        pf, _, nf = extract_field_pairs_and_controls(df_f, fname, is_sdss=False, sf_only=True, match_nser=True)
        p_m3_l.append(pf[(pf["z"] >= 0.85) & (pf["is_major"])])
        n_m3_l.append(nf[(nf["z"] >= 0.85) & (nf["is_major"])])
    p_m3 = pd.concat(p_m3_l, ignore_index=True)
    n_m3 = pd.concat(n_m3_l, ignore_index=True)
    audits["morph_matched_3d_lt50"] = {
        "d_ssfr": diff_stats(p_m3[p_m3["rp_kpc"] < 50], n_m3[n_m3["rp_kpc"] < 50], "d_ssfr", 1000, 118),
        "d_ssfr_disks_lt1p5": diff_stats(p_m3[(p_m3["rp_kpc"] < 50) & (p_m3["n_ser"] < 1.5)], n_m3[(n_m3["rp_kpc"] < 50) & (n_m3["n_ser"] < 1.5)], "d_ssfr", 1000, 119),
        "d_ssfr_bulges_gt2p5": diff_stats(p_m3[(p_m3["rp_kpc"] < 50) & (p_m3["n_ser"] > 2.5)], n_m3[(n_m3["rp_kpc"] < 50) & (n_m3["n_ser"] > 2.5)], "d_ssfr", 1000, 120),
        "d_asymmetry": diff_stats(p_m3[p_m3["rp_kpc"] < 50], n_m3[n_m3["rp_kpc"] < 50], "d_asymmetry", 1000, 121),
    }
    print(f"  3D (z,logM,n_ser)-matched: ΔsSFR={audits['morph_matched_3d_lt50']['d_ssfr']['diff']:+.4f} ({audits['morph_matched_3d_lt50']['d_ssfr']['z']:+.1f}σ) | Disks={audits['morph_matched_3d_lt50']['d_ssfr_disks_lt1p5']['diff']:+.4f} | Compact={audits['morph_matched_3d_lt50']['d_ssfr_bulges_gt2p5']['diff']:+.4f}", flush=True)

    # 9h. Empirical fitted (z, logM) SFMS ridge (Δlog sSFR_MS > -0.50): global audit + unified internal Euclid evolution!
    p_ms_all_l, n_ms_all_l = [], []
    for fname, df_f in eu_fields.items():
        pf, _, nf = extract_field_pairs_and_controls(df_f, fname, is_sdss=False, sf_only=True, empirical_sfms=True)
        p_ms_all_l.append(pf[pf["is_major"]])
        n_ms_all_l.append(nf[nf["is_major"]])
    p_ms_all = pd.concat(p_ms_all_l, ignore_index=True)
    n_ms_all = pd.concat(n_ms_all_l, ignore_index=True)
    p_ms = p_ms_all[p_ms_all["z"] >= 0.85]
    n_ms = n_ms_all[n_ms_all["z"] >= 0.85]
    audits["empirical_sfms_ridge_lt50"] = {
        "d_ssfr": diff_stats(p_ms[p_ms["rp_kpc"] < 50], n_ms[n_ms["rp_kpc"] < 50], "d_ssfr", 1000, 230),
        "d_asymmetry": diff_stats(p_ms[p_ms["rp_kpc"] < 50], n_ms[n_ms["rp_kpc"] < 50], "d_asymmetry", 1000, 231),
    }
    print(f"  Empirical (z,M) SFMS ridge: ΔsSFR={audits['empirical_sfms_ridge_lt50']['d_ssfr']['diff']:+.4f} ({audits['empirical_sfms_ridge_lt50']['d_ssfr']['z']:+.1f}σ)", flush=True)

    # Unified empirical-SFMS internal Euclid evolution (9.5 <= logM <= 11.0 across 0.30-0.85, 0.85-1.35, 1.35-1.85)
    p_ms_m = p_ms_all[p_ms_all["logm"].between(9.5, 11.0)]
    evo_ms = []
    for lbl_ms, z0_ms, z1_ms in [("Euclid DR1-F (0.30-0.85)", 0.30, 0.85), ("Euclid DR1-F (0.85-1.35)", 0.85, 1.35), ("Euclid DR1-F (1.35-1.85)", 1.35, 1.85)]:
        sp_e = p_ms_m[(p_ms_m["z"] >= z0_ms) & (p_ms_m["z"] < z1_ms if z1_ms < 1.85 else p_ms_m["z"] <= z1_ms)]
        p25_e = sp_e[sp_e["rp_kpc"].between(12, 25, inclusive="left")]
        pcc_e = sp_e[sp_e["rp_kpc"].between(17.5, 50, inclusive="left")]
        pw_e = sp_e[sp_e["rp_kpc"].between(175, 280, inclusive="left")]
        d25_e = diff_stats(p25_e, pw_e, "d_ssfr", n_boot=2000, seed=281)
        dcc_e = diff_stats(pcc_e, pw_e, "d_ssfr", n_boot=2000, seed=283)
        z_med_e = float(pcc_e["z"].median()) if len(pcc_e) else float("nan")
        evo_ms.append({
            "epoch": lbl_ms,
            "z_med": round(z_med_e, 3),
            "lookback_gyr": round(lookback_gyr(z_med_e), 2),
            "n_gal_17p5_50": int(len(pcc_e)),
            "d_ssfr_25_minus_wide": d25_e,
            "d_ssfr_17p5_50_minus_wide": dcc_e,
            "sfr_factor_17p5_50_cw": round(10.0 ** dcc_e["diff"], 3) if dcc_e["diff"] is not None else None,
        })
    results["cosmic_evolution_empirical_sfms"] = evo_ms
    dz_ms = (evo_ms[0]["d_ssfr_17p5_50_minus_wide"]["diff"] - evo_ms[2]["d_ssfr_17p5_50_minus_wide"]["diff"]) / math.hypot(
        evo_ms[0]["d_ssfr_17p5_50_minus_wide"]["se"], evo_ms[2]["d_ssfr_17p5_50_minus_wide"]["se"]
    )
    print(f"  Unified empirical-SFMS Euclid evolution (17.5-50-W): {evo_ms[0]['d_ssfr_17p5_50_minus_wide']['diff']:+.4f} -> {evo_ms[1]['d_ssfr_17p5_50_minus_wide']['diff']:+.4f} -> {evo_ms[2]['d_ssfr_17p5_50_minus_wide']['diff']:+.4f} ({dz_ms:.2f}σ decline)", flush=True)

    # 9i. Deep NISP Emission-Line Quality, Complex-SNR, TRUE Individual F([NII])/sigma_F, Grism-Split, DI, and AGN Audits
    if has_lines:
        base_cols = ["object_id", "z", "rp_kpc", "pair_uid", "comp_uid", "ctrl_oid_0", "ctrl_oid_1", "ctrl_oid_2"]
        # (i) Strict RGS Good Measure ONLY (spe_line_qual_gf == 212)
        p_212 = attach_euclid_lines(cn_phys_maj[base_cols], lines_df, qual_codes=(212,), ha_snr_min=3.0, nii_snr_min=3.0)
        n_212 = attach_euclid_lines(cn_null_maj[base_cols], lines_df, qual_codes=(212,), ha_snr_min=3.0, nii_snr_min=3.0)
        audits["nisp_rgs_qual212_only"] = {
            "d_ha_lum_12_25_pn": diff_stats(p_212[p_212["rp_kpc"] < 25], n_212[n_212["rp_kpc"] < 25], "d_log_ha_lum", 1000, 240),
            "d_ha_lum_12_25_cw": diff_stats(p_212[p_212["rp_kpc"] < 25], p_212[p_212["rp_kpc"] >= 175], "d_log_ha_lum", 1000, 241),
            "d_nii_ha_12_25_pn": diff_stats(p_212[p_212["rp_kpc"] < 25], n_212[n_212["rp_kpc"] < 25], "d_log_nii_ha", 1000, 242),
            "d_nii_ha_12_25_cw": diff_stats(p_212[p_212["rp_kpc"] < 25], p_212[p_212["rp_kpc"] >= 175], "d_log_nii_ha", 1000, 243),
        }

        # (ii) Joint Halpha+[NII] complex SNR (spe_line_snr_gf >= 8 and >= 10; shared across both lines)
        p_hi = attach_euclid_lines(cn_phys_maj[base_cols], lines_df, qual_codes=(212, 252), ha_snr_min=8.0, nii_snr_min=8.0)
        n_hi = attach_euclid_lines(cn_null_maj[base_cols], lines_df, qual_codes=(212, 252), ha_snr_min=8.0, nii_snr_min=8.0)
        p_h10 = attach_euclid_lines(cn_phys_maj[base_cols], lines_df, qual_codes=(212, 252), ha_snr_min=10.0, nii_snr_min=10.0)
        audits["joint_complex_snr_rgs_lines"] = {
            "complex_snr8_ha_lum_12_25_cw": diff_stats(p_hi[p_hi["rp_kpc"] < 25], p_hi[p_hi["rp_kpc"] >= 175], "d_log_ha_lum", 1000, 122),
            "complex_snr8_nii_ha_12_25_cw": diff_stats(p_hi[p_hi["rp_kpc"] < 25], p_hi[p_hi["rp_kpc"] >= 175], "d_log_nii_ha", 1000, 123),
            "complex_snr8_nii_ha_12_25_pn": diff_stats(p_hi[p_hi["rp_kpc"] < 25], n_hi[n_hi["rp_kpc"] < 25], "d_log_nii_ha", 1000, 124),
            "complex_snr8_nii_ha_12_50_cw": diff_stats(p_hi[p_hi["rp_kpc"] < 50], p_hi[p_hi["rp_kpc"] >= 175], "d_log_nii_ha", 1000, 125),
            "complex_snr10_ha_lum_12_25_cw": diff_stats(p_h10[p_h10["rp_kpc"] < 25], p_h10[p_h10["rp_kpc"] >= 175], "d_log_ha_lum", 1000, 126),
            "complex_snr10_nii_ha_12_25_cw": diff_stats(p_h10[p_h10["rp_kpc"] < 25], p_h10[p_h10["rp_kpc"] >= 175], "d_log_nii_ha", 1000, 127),
        }

        # (iii) TRUE individual line flux significance F/sigma_F (spe_line_flux_gf / spe_line_flux_err_gf)
        p_ind2 = attach_euclid_lines(cn_phys_maj[base_cols], lines_df, qual_codes=(212, 252), ha_f_sig_min=5.0, nii_f_sig_min=2.0)
        n_ind2 = attach_euclid_lines(cn_null_maj[base_cols], lines_df, qual_codes=(212, 252), ha_f_sig_min=5.0, nii_f_sig_min=2.0)
        p_ind3 = attach_euclid_lines(cn_phys_maj[base_cols], lines_df, qual_codes=(212, 252), ha_f_sig_min=5.0, nii_f_sig_min=3.0)
        n_ind3 = attach_euclid_lines(cn_null_maj[base_cols], lines_df, qual_codes=(212, 252), ha_f_sig_min=5.0, nii_f_sig_min=3.0)
        audits["individual_nii_flux_sig_rgs_lines"] = {
            "ha5_nii2_12_25_cw": diff_stats(p_ind2[p_ind2["rp_kpc"] < 25], p_ind2[p_ind2["rp_kpc"] >= 175], "d_log_nii_ha", 2000, 270),
            "ha5_nii2_12_50_cw": diff_stats(p_ind2[p_ind2["rp_kpc"] < 50], p_ind2[p_ind2["rp_kpc"] >= 175], "d_log_nii_ha", 2000, 271),
            "ha5_nii2_12_50_pn": diff_stats(p_ind2[p_ind2["rp_kpc"] < 50], n_ind2[n_ind2["rp_kpc"] < 50], "d_log_nii_ha", 2000, 272),
            "ha5_nii3_12_25_cw": diff_stats(p_ind3[p_ind3["rp_kpc"] < 25], p_ind3[p_ind3["rp_kpc"] >= 175], "d_log_nii_ha", 2000, 273),
            "ha5_nii3_12_50_cw": diff_stats(p_ind3[p_ind3["rp_kpc"] < 50], p_ind3[p_ind3["rp_kpc"] >= 175], "d_log_nii_ha", 2000, 274),
            "ha5_nii3_12_50_pn": diff_stats(p_ind3[p_ind3["rp_kpc"] < 50], n_ind3[n_ind3["rp_kpc"] < 50], "d_log_nii_ha", 2000, 275),
        }

        # (iv) Split across the z = 1.08 BGS+RGS / RGS-only grism transition (homogeneous RGS 212/252)
        p_zlo = cn_phys_maj[(cn_phys_maj["z"] >= 0.85) & (cn_phys_maj["z"] < 1.08)]
        n_zlo = cn_null_maj[(cn_null_maj["z"] >= 0.85) & (cn_null_maj["z"] < 1.08)]
        p_zhi = cn_phys_maj[(cn_phys_maj["z"] >= 1.08) & (cn_phys_maj["z"] <= 1.85)]
        n_zhi = cn_null_maj[(cn_null_maj["z"] >= 1.08) & (cn_null_maj["z"] <= 1.85)]
        audits["grism_transition_z1p08_split"] = {
            "z_lt_1p08_ha_lum_12_50_cw": diff_stats(p_zlo[p_zlo["rp_kpc"] < 50], p_zlo[p_zlo["rp_kpc"] >= 175], "d_log_ha_lum", 1000, 250),
            "z_lt_1p08_ha_lum_12_25_pn": diff_stats(p_zlo[p_zlo["rp_kpc"] < 25], n_zlo[n_zlo["rp_kpc"] < 25], "d_log_ha_lum", 1000, 251),
            "z_lt_1p08_nii_ha_12_50_cw": diff_stats(p_zlo[p_zlo["rp_kpc"] < 50], p_zlo[p_zlo["rp_kpc"] >= 175], "d_log_nii_ha", 1000, 252),
            "z_ge_1p08_ha_lum_12_50_cw": diff_stats(p_zhi[p_zhi["rp_kpc"] < 50], p_zhi[p_zhi["rp_kpc"] >= 175], "d_log_ha_lum", 1000, 253),
            "z_ge_1p08_ha_lum_12_25_pn": diff_stats(p_zhi[p_zhi["rp_kpc"] < 25], n_zhi[n_zhi["rp_kpc"] < 25], "d_log_ha_lum", 1000, 254),
            "z_ge_1p08_nii_ha_12_50_cw": diff_stats(p_zhi[p_zhi["rp_kpc"] < 50], p_zhi[p_zhi["rp_kpc"] >= 175], "d_log_nii_ha", 1000, 255),
            "z_ge_1p08_nii_ha_12_25_pn": diff_stats(p_zhi[p_zhi["rp_kpc"] < 25], n_zhi[n_zhi["rp_kpc"] < 25], "d_log_nii_ha", 1000, 256),
        }

        # (v) Broad-line AGN (Ha_broad) & doublet-corrected AGN N2 (log(2/3*[NII]_cat/Ha) > -0.10, raw > +0.076) exclusion audit
        p_nob = attach_euclid_lines(cn_phys_maj[base_cols], lines_df, qual_codes=(212, 252), ha_snr_min=3.0, nii_snr_min=3.0, exclude_oids=hab_oids, max_log_nii_ha=None)
        n_nob = attach_euclid_lines(cn_null_maj[base_cols], lines_df, qual_codes=(212, 252), ha_snr_min=3.0, nii_snr_min=3.0, exclude_oids=hab_oids, max_log_nii_ha=None)
        p_noagn = attach_euclid_lines(cn_phys_maj[base_cols], lines_df, qual_codes=(212, 252), ha_snr_min=3.0, nii_snr_min=3.0, exclude_oids=hab_oids, max_log_nii_ha=0.076)
        n_noagn = attach_euclid_lines(cn_null_maj[base_cols], lines_df, qual_codes=(212, 252), ha_snr_min=3.0, nii_snr_min=3.0, exclude_oids=hab_oids, max_log_nii_ha=0.076)
        audits["agn_and_high_n2_excluded"] = {
            "ha_broad_only_nii_ha_12_25_cw": diff_stats(p_nob[p_nob["rp_kpc"] < 25], p_nob[p_nob["rp_kpc"] >= 175], "d_log_nii_ha", 1000, 260),
            "ha_broad_only_nii_ha_12_25_pn": diff_stats(p_nob[p_nob["rp_kpc"] < 25], n_nob[n_nob["rp_kpc"] < 25], "d_log_nii_ha", 1000, 261),
            "d_nii_ha_12_25_cw": diff_stats(p_noagn[p_noagn["rp_kpc"] < 25], p_noagn[p_noagn["rp_kpc"] >= 175], "d_log_nii_ha", 1000, 260),
            "d_nii_ha_12_25_pn": diff_stats(p_noagn[p_noagn["rp_kpc"] < 25], n_noagn[n_noagn["rp_kpc"] < 25], "d_log_nii_ha", 1000, 261),
            "d_ha_lum_12_25_cw": diff_stats(p_noagn[p_noagn["rp_kpc"] < 25], p_noagn[p_noagn["rp_kpc"] >= 175], "d_log_ha_lum", 1000, 262),
        }

        # (vi) Direct-Integration (DI) Halpha luminosity alternative extraction check (SINGLE canonical bootstrap)
        audits["nisp_direct_integration_ha_lum"] = {
            "d_ha_lum_di_12_25_pn": di_canonical_pn,
            "d_ha_lum_di_12_25_cw": di_canonical_cw,
        }

        # (vii) K=3 NISP matched pseudo-pair placebo on isolated Cosmic-Noon RGS galaxies (excluding self)
        iso_line_oids = set(
            np.concatenate([
                cn_phys_maj[["ctrl_oid_0", "ctrl_oid_1", "ctrl_oid_2"]].values.ravel(),
                cn_null_maj[["ctrl_oid_0", "ctrl_oid_1", "ctrl_oid_2"]].values.ravel(),
            ]).astype(np.int64)
        )
        eu_iso_all = pd.concat(
            [df_f[(df_f["z"] >= 0.85) & (df_f["object_id"].isin(iso_line_oids))][["object_id", "z", "logm"]] for df_f in eu_fields.values()],
            ignore_index=True,
        ).drop_duplicates("object_id")
        ld_pl = lines_df[(lines_df["spe_line_flux_gf"] > 0) & (lines_df["spe_line_flag"] == 0) & (lines_df["spe_line_qual_gf"].isin((212, 252)))].copy()
        ld_pl["_qpref"] = (ld_pl["spe_line_qual_gf"] == 212).astype(int)
        ld_pl = ld_pl.sort_values(["_qpref", "spe_line_snr_gf"], ascending=[False, False]).drop_duplicates(["object_id", "spe_line_name"])
        ha_pl = ld_pl[(ld_pl["spe_line_name"] == "Halpha") & (ld_pl["spe_line_snr_gf"] >= 3.0) & (ld_pl["spe_line_lum_gf"] > 1e38)]
        n2_pl = ld_pl[(ld_pl["spe_line_name"] == "NII6585") & (ld_pl["spe_line_snr_gf"] >= 3.0)]
        eu_iso_ha = eu_iso_all.merge(ha_pl[["object_id", "spe_line_flux_gf", "spe_line_lum_gf"]], on="object_id", how="inner")
        eu_iso_ha["log_ha_lum"] = np.log10(eu_iso_ha["spe_line_lum_gf"].values)
        eu_iso_ha = eu_iso_ha.merge(n2_pl[["object_id", "spe_line_flux_gf"]].rename(columns={"spe_line_flux_gf": "nii_f"}), on="object_id", how="left")
        eu_iso_ha["log_n2"] = np.where(eu_iso_ha["nii_f"] > 0, np.log10(eu_iso_ha["nii_f"] / eu_iso_ha["spe_line_flux_gf"]), np.nan)
        nisp_pl_res = {}
        if len(eu_iso_ha) >= 100:
            rng_pl = np.random.default_rng(123)
            n_pick_pl = min(5000, len(eu_iso_ha))
            pick_pl = rng_pl.choice(len(eu_iso_ha), size=n_pick_pl, replace=False)
            q_all_pl = np.column_stack([eu_iso_ha["z"].values / 0.025, eu_iso_ha["logm"].values / 0.12])
            _, c_idx_pl = cKDTree(q_all_pl).query(q_all_pl[pick_pl], k=4)
            c3_pl = c_idx_pl[:, 1:4]
            d_ha_pl = eu_iso_ha["log_ha_lum"].values[pick_pl] - safe_nanmean(eu_iso_ha["log_ha_lum"].values[c3_pl], axis=1)
            d_n2_pl = eu_iso_ha["log_n2"].values[pick_pl] - safe_nanmean(eu_iso_ha["log_n2"].values[c3_pl], axis=1)
            m_ha_pl, m_n2_pl = np.isfinite(d_ha_pl), np.isfinite(d_n2_pl)
            nisp_pl_res = {
                "k_ctrl": 3,
                "n_ha": int(m_ha_pl.sum()),
                "d_log_ha_lum_mean": round(float(np.mean(d_ha_pl[m_ha_pl])), 5),
                "d_log_ha_lum_se": round(float(np.std(d_ha_pl[m_ha_pl], ddof=1) / math.sqrt(m_ha_pl.sum())), 5),
                "n_n2": int(m_n2_pl.sum()),
                "d_log_nii_ha_mean": round(float(np.mean(d_n2_pl[m_n2_pl])), 5),
                "d_log_nii_ha_se": round(float(np.std(d_n2_pl[m_n2_pl], ddof=1) / math.sqrt(m_n2_pl.sum())), 5),
            }
        audits["nisp_k3_matched_placebo"] = nisp_pl_res

        q212_nh = audits["nisp_rgs_qual212_only"]["d_nii_ha_12_25_cw"]
        hi_nh = audits["joint_complex_snr_rgs_lines"]["complex_snr8_nii_ha_12_25_cw"]
        ind2_nh = audits["individual_nii_flux_sig_rgs_lines"]["ha5_nii2_12_50_cw"]
        ind3_nh = audits["individual_nii_flux_sig_rgs_lines"]["ha5_nii3_12_50_cw"]
        zlo_nh = audits["grism_transition_z1p08_split"]["z_lt_1p08_nii_ha_12_50_cw"]
        zhi_nh = audits["grism_transition_z1p08_split"]["z_ge_1p08_nii_ha_12_50_cw"]
        na_nh = audits["agn_and_high_n2_excluded"]["d_nii_ha_12_25_cw"]
        di_hl = audits["nisp_direct_integration_ha_lum"]["d_ha_lum_di_12_25_cw"]
        print(f"  NISP RGS qual==212 only: N2(12-25-W)={q212_nh['diff']:+.4f} ({q212_nh['z']:+.1f}σ, N={q212_nh['n_phys']})", flush=True)
        print(f"  NISP Joint Complex SNR>=8 (212/252): N2(12-25-W)={hi_nh['diff']:+.4f} ({hi_nh['z']:+.1f}σ, N={hi_nh['n_phys']})", flush=True)
        print(f"  NISP TRUE Individual F([NII])/σ>=2 (12-50-W): {ind2_nh['diff']:+.4f} ({ind2_nh['z']:+.1f}σ, N={ind2_nh['n_phys']}) | >=3: {ind3_nh['diff']:+.4f} ({ind3_nh['z']:+.1f}σ, N={ind3_nh['n_phys']})", flush=True)
        print(f"  NISP z<1.08 vs z>=1.08 N2(12-50-W): {zlo_nh['diff']:+.4f} ({zlo_nh['z']:+.1f}σ) vs {zhi_nh['diff']:+.4f} ({zhi_nh['z']:+.1f}σ)", flush=True)
        print(f"  NISP AGN & high-N2 excluded: N2(12-25-W)={na_nh['diff']:+.4f} ({na_nh['z']:+.1f}σ)", flush=True)
        print(f"  NISP Direct-Integration L(Ha) (12-25-W, canonical): {di_hl['diff']:+.4f} ({di_hl['z']:+.1f}σ, N={di_hl['n_phys']})", flush=True)
        if nisp_pl_res:
            print(f"  NISP K=3 matched placebo: L(Ha)={nisp_pl_res['d_log_ha_lum_mean']:+.5f}±{nisp_pl_res['d_log_ha_lum_se']:.5f} (N={nisp_pl_res['n_ha']}) | N2={nisp_pl_res['d_log_nii_ha_mean']:+.5f}±{nisp_pl_res['d_log_nii_ha_se']:.5f} (N={nisp_pl_res['n_n2']})", flush=True)

    results["systematic_audits"] = audits

    # 10. Export verified flagship Cosmic-Noon close pairs (across EDFN, EDFS, EDFF)
    flag_pool = cn_phys_maj[
        (cn_phys_maj["rp_kpc"].between(14.0, 32.0))
        & (cn_phys_maj["dv_kms"] < 200.0)
        & (cn_phys_maj["dlogm"] < 0.35)
        & (cn_phys_maj["logm"] > 10.0)
        & (cn_phys_maj["asymmetry"] > 0.50)
        & (cn_phys_maj["d_ssfr"] > 0.25)
    ].copy()
    if has_lines and "d_log_ha_lum" in flag_pool.columns:
        flag_pool["has_ha_boost"] = (np.isfinite(flag_pool["d_log_ha_lum"].values) & (flag_pool["d_log_ha_lum"].values > 0.15)).astype(int)
        flag_pool = flag_pool.sort_values(["field", "has_ha_boost", "d_asymmetry"], ascending=[True, False, False])
    else:
        flag_pool = flag_pool.sort_values(["field", "d_asymmetry"], ascending=[True, False])
    flag_pool = flag_pool.drop_duplicates(subset=["pair_uid"])

    flag_rows = []
    for fn in ["EDFN", "EDFS", "EDFF"]:
        for _, r in flag_pool[flag_pool["field"] == fn].head(4).iterrows():
            flag_rows.append({
                "field": fn,
                "object_id_1": int(r["object_id"]),
                "object_id_2": int(r["nbr_object_id"]),
                "ra_1_deg": round(float(r["ra"]), 6),
                "dec_1_deg": round(float(r["dec"]), 6),
                "ra_2_deg": round(float(r["nbr_ra"]), 6),
                "dec_2_deg": round(float(r["nbr_dec"]), 6),
                "z_1": round(float(r["z"]), 4),
                "z_2": round(float(r["nbr_z"]), 4),
                "sep_arcsec": round(float(r["sep_as"]), 2),
                "rp_kpc": round(float(r["rp_kpc"]), 1),
                "dv_kms": round(float(r["dv_kms"]), 1),
                "sigma_dv_kms": round(float(r["sigma_dv_kms"]), 1) if np.isfinite(r["sigma_dv_kms"]) else "",
                "logM_1": round(float(r["logm"]), 2),
                "logM_2": round(float(r["nbr_logm"]), 2),
                "asymmetry_1": round(float(r["asymmetry"]), 3),
                "d_asymmetry_1": round(float(r["d_asymmetry"]), 3),
                "log_sSFR_1": round(float(r["ssfr"]), 2),
                "d_log_sSFR_1": round(float(r["d_ssfr"]), 2),
                "log_ha_lum_1": round(float(r["log_ha_lum"]), 2) if ("log_ha_lum" in r and np.isfinite(r["log_ha_lum"])) else "",
                "d_log_ha_lum_1": round(float(r["d_log_ha_lum"]), 2) if ("d_log_ha_lum" in r and np.isfinite(r["d_log_ha_lum"])) else "",
                "d_log_nii_ha_1": round(float(r["d_log_nii_ha"]), 2) if ("d_log_nii_ha" in r and np.isfinite(r["d_log_nii_ha"])) else "",
            })
    flag_df = pd.DataFrame(flag_rows)
    flag_df.to_csv(HERE / "flagship_pairs.csv", index=False)
    print(f"\nSaved {len(flag_df)} flagship Cosmic-Noon interacting pairs to flagship_pairs.csv", flush=True)

    with open(HERE / "results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    print(f"Saved complete audited statistics to {HERE / 'results.json'}", flush=True)


def print_offline_summary() -> None:
    res_path = HERE / "results.json"
    if not res_path.exists():
        print("results.json not yet generated. Run with --cache-dir <dir> --recompute.", file=sys.stderr)
        sys.exit(1)
    res = json.loads(res_path.read_text(encoding="utf-8"))
    m = res["meta"]
    print("=== Euclid DR1-Foundation Cosmic-Noon Merger Physics — Audited Results ===")
    print(f"Euclid DR1-Foundation galaxies: {m['euclid_total_galaxies']:,} ({m['euclid_by_field']})")
    print(f"SDSS Legacy/MPA-JHU benchmark:  {m['sdss_total_galaxies']:,}")
    print(f"Cosmic-Noon SF major pair gals: {m['cn_sf_major_phys_galaxies']:,} ({m['cn_sf_major_phys_unique_pairs']:,} unique pairs, {m['cn_sf_major_phys_connected_components']:,} connected components)")
    print(f"Median pairwise sigma_dv:       {m['pairwise_sigma_dv_kms']['p50']} km/s (p10={m['pairwise_sigma_dv_kms']['p10']}, p90={m['pairwise_sigma_dv_kms']['p90']})")
    print("\nCosmic-Noon r_p profile (Physical - Velocity-Offset Null; RGS qual 212/252 lines):")
    for row in res["cosmic_noon_rp_profile"]:
        s = row["d_ssfr"]
        a = row["d_asymmetry"]
        hl = row.get("d_log_ha_lum")
        nh = row.get("d_log_nii_ha")
        extra = ""
        if hl and hl.get("diff_phys_minus_null") is not None:
            extra += f" | ΔL(Ha)={hl['diff_phys_minus_null']:+.4f} ({hl['diff_z']:+.1f}σ)"
        if nh and nh.get("diff_phys_minus_null") is not None:
            extra += f" | ΔN2={nh['diff_phys_minus_null']:+.4f} ({nh['diff_z']:+.1f}σ)"
        print(f"  [{row['rp_lo']:3.0f},{row['rp_hi']:3.0f}) kpc (N={row['n_phys']:5d}): ΔsSFR={s['diff_phys_minus_null']:+.4f}±{s['diff_se']:.4f} ({s['diff_z']:+.1f}σ) | ΔAsym={a['diff_phys_minus_null']:+.4f}±{a['diff_se']:.4f} ({a['diff_z']:+.1f}σ){extra}")
    print("\n~8.5-Gyr Cosmic Evolution (SF, 9.5 <= logM <= 11.0, Close minus Wide 175-280 kpc):")
    for e in res["cosmic_evolution"]:
        cw = e["d_ssfr_25_minus_wide"]
        cc = e["d_ssfr_17p5_50_minus_wide"]
        print(f"  {e['epoch']:32s} (z={e['z_med']:.3f}, t_LB={e['lookback_gyr']:.2f} Gyr): (12-25-W)={cw['diff']:+.4f} ({e['sfr_factor_25_cw']:.2f}x) | (17.5-50-W)={cc['diff']:+.4f} ({e['sfr_factor_17p5_50_cw']:.2f}x)")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache-dir", default=None)
    ap.add_argument("--export-line-targets", action="store_true")
    ap.add_argument("--recompute", action="store_true")
    args = ap.parse_args()
    if args.export_line_targets or args.recompute:
        if not args.cache_dir:
            raise ValueError("--cache-dir is required for --export-line-targets / --recompute")
        run_full_analysis(pathlib.Path(args.cache_dir), export_lines_only=args.export_line_targets)
    else:
        print_offline_summary()


if __name__ == "__main__":
    main()
