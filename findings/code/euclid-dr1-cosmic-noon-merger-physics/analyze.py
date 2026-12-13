#!/usr/bin/env python3
"""
Single-source-of-truth analysis script for:
  "Damped Merger Starbursts, Enhanced Optical Asymmetry, and N2-Index Depression
   at Cosmic Noon: 78,099 Spectroscopic Close Galaxy Pairs Across 1.06 Million
   Euclid DR1-Foundation Galaxies and the SDSS Legacy/MPA-JHU Local Benchmark"
  (Skydex ID: euclid-dr1-cosmic-noon-merger-physics)

Implements:
  1. Redshift-space spectroscopic pair identification across EDFN, EDFS, EDFF
     (Euclid DR1-Foundation, N = 1,065,438) and NGC (SDSS-I/II Legacy + MPA-JHU
     galSpecExtra/galSpecLine via DR18 SkyServer, N = 155,275) with strict angular
     floor (theta >= 2.0" in Euclid, >11.1 effective 0.18" VIS PSF FWHMs; >= 5.0"
     in SDSS) and major-pair mass ratio 0.25 <= q <= 1 (|Delta log M_*| <= 0.602).
  2. Unbiased K=10 exact (field, z, logM) matched star-forming-selected isolated
     twin controls (mean-vs-mean + median-vs-median cross-check) and matched
     pseudo-pair conditional-exchangeability placebo verification.
  3. Identical-theta velocity-offset projected nulls (3,000 <= |dv| < 15,000 km/s)
     and connected-component cluster-robust bootstraps (500 iterations over Union-Find
     connected components of the galaxy-pair graph) plus multiplicity & twin-reuse audits.
  4. Direct NISP slitless spectroscopy filtered strictly to official Euclid
     DR1-Foundation single-grism RGS Gaussian fits (spe_line_qual_gf IN {212, 252};
     Le Brun et al. 2026 Appendix D), eliminating unreliable (281/282) and mixed-grism
     entries, with dedicated audits for:
       - strict spe_line_qual_gf == 212 ("Good measure")
       - high-SNR (Ha >= 10; Ha >= 8 & [NII] >= 5)
       - split across the z = 1.08 BGS+RGS / RGS-only transition
       - Direct-Integration (DI) luminosity cross-check
       - Ha_broad AGN & high-N2 exclusion
       - Horvitz-Thompson inclusion-probability weighted unbinned MLE
       - EW(Halpha) PA-quadrant dependence check
  5. Official Euclid DR1-Foundation spectroscopic & detection quality audits:
       - clean SPE+MER+PHZ (spe_class='galaxy', error_flags=0, det_quality_flag=0, phz_flags=0)
       - Le Brun et al. (2026) high-quality cut (spe_z_prob>=0.999, spe_z_rel>=0.5,
         spe_npix>800, spe_n_dith_med>=12, |z_ph-z|/(1+z)<0.05)
       - per-pair propagated velocity error sigma_dv < 100 km/s & |dv| < 300 km/s
       - empirically fitted (z, logM) main-sequence selection check
  6. Non-circular minimum-|dv| velocity turn-off profile (0 to 15,000 km/s, built
     independently of any 500 km/s cut), collinearity-free fixed-theta & fixed-z
     decoupling tests, and ~8.5-Gyr cosmic evolution (including a common-completeness
     r_p in [17.5, 50) kpc floor across all redshift epochs).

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
DV_BINS = [(0.0, 100.0), (100.0, 250.0), (250.0, 500.0), (500.0, 1000.0), (1000.0, 2500.0), (3000.0, 15000.0)]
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
    n_boot: int = 500,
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
        idx = rng.integers(0, n_cl, size=(n_boot, n_cl))
        boots = cl_sums[idx].sum(axis=1) / lengths[idx].sum(axis=1)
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

        # Multiplicity count per galaxy among edges passing edge_mask
        uniq_g, cnt_g = np.unique(g_arr, return_counts=True)
        mult_map = dict(zip(uniq_g.tolist(), cnt_g.tolist()))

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

    # A. Primary physical pairs (|dv| < 500, r_p in [12, 280), theta >= theta_min, 0.10 <= q <= 1)
    m_phys = (dv_d < DV_PHYS_MAX) & (rp_m_d >= 12.0) & (rp_m_d < 280.0) & (sep_d >= theta_min) & (dm_d <= DMASS_MINOR_MAX) & sf_edge
    phys_df = build_nearest(m_phys, rp_m_d, rp_m_d, "physical")

    # B. NON-CIRCULAR velocity-profile parent sample: ALL close major pairs (r_p in [12, 50) kpc,
    #    |dv| < 15,000 km/s), selecting each galaxy's MINIMUM-|dv| neighbor with ZERO 500 km/s rule!
    m_vel = (
        (rp_m_d >= 12.0)
        & (rp_m_d < 50.0)
        & (sep_d >= theta_min)
        & (dm_d <= DMASS_MAJOR_MAX)
        & (dv_d < DV_NULL_HI)
        & sf_edge
    )
    vel_df = build_nearest(m_vel, dv_d, rp_m_d, "vel_profile")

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
        sub["ctrl_oid_0"] = df["object_id"].values[c_global[:, 0]]
        sub["ctrl_oid_1"] = df["object_id"].values[c_global[:, 1]]
        sub["ctrl_oid_2"] = df["object_id"].values[c_global[:, 2]]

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

    # Redshift-space pair clustering contrast at r_p in [12, 50) kpc (0-500 vs 3000-6000 km/s per km/s)
    if not is_sdss:
        m_c_base = (rp_mid >= 12.0) & (rp_mid < 50.0) & (sep_as >= theta_min) & (dmass <= DMASS_MAJOR_MAX) & (z[i] >= 0.85) & (z[j] >= 0.85) & is_sf[i] & is_sf[j]
        n_0_500 = int(np.sum(m_c_base & (dv < 500.0)))
        n_3k_6k = int(np.sum(m_c_base & (dv >= 3000.0) & (dv < 6000.0)))
        diag["clustering_contrast_12_50"] = {
            "n_pairs_0_500": n_0_500,
            "n_pairs_3000_6000": n_3k_6k,
            "density_ratio_per_kms": round((n_0_500 / 500.0) / max(n_3k_6k / 3000.0, 1e-9), 2),
        }
    return p_out, v_out, n_out, diag


def attach_euclid_lines(
    df: pd.DataFrame,
    lines_df: pd.DataFrame,
    qual_codes: tuple[int, ...] = (212, 252),
    ha_snr_min: float = 3.0,
    nii_snr_min: float = 3.0,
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
    Homoscedastic Gaussian working-likelihood MLE of y(r_p) = A0 * exp(-r_p / r0) + c0
    vs. constant baseline (df = 2 nominal Wilks chi2 comparison) and zero baseline (df = 3).
    Optionally supports Horvitz-Thompson inclusion-probability weights for stratified samples.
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
        # Normalize weights to sum to n (effective sample size preserved)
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
    pval = float(chi2.sf(max(d2lnl, 0.0), df=2))
    rss_zero = float(np.sum(w * (yv ** 2)))
    d2lnl_zero = float(wsum * math.log(rss_zero / max(rss_exp, 1e-18)))
    pval_zero = float(chi2.sf(max(d2lnl_zero, 0.0), df=3))
    return {
        "n": int(n),
        "A0": round(float(a0), 5),
        "r0_kpc": round(float(r0), 2),
        "c0": round(float(c0), 5),
        "d2lnL_vs_const": round(d2lnl, 2),
        "p_vs_const": pval,
        "d2lnL_vs_zero": round(d2lnl_zero, 2),
        "p_vs_zero": pval_zero,
    }


def fixed_z_fe_slope(df: pd.DataFrame, col: str, z_step: float = 0.05) -> dict[str, Any]:
    """
    Collinearity-free within-redshift-slice slope of y vs log10(r_p) with fine
    redshift fixed effects (dz = 0.05), using connected-component cluster-robust SE.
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
    # Cluster-robust sandwich variance over connected components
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


def summarize_rp_bins(
    phys: pd.DataFrame,
    null: pd.DataFrame,
    cols: list[str],
    bins: list[tuple[float, float]] = RP_BINS,
) -> list[dict[str, Any]]:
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
            bp = clustered_bootstrap_ci(sp[col].values, sp["comp_uid"].values, stat="mean", n_boot=500, seed=42)
            bn = clustered_bootstrap_ci(sn[col].values, sn["comp_uid"].values, stat="mean", n_boot=500, seed=43)
            dd = bp["est"] - bn["est"] if (np.isfinite(bp["est"]) and np.isfinite(bn["est"])) else float("nan")
            dd_se = math.hypot(bp["se"], bn["se"]) if (np.isfinite(bp["se"]) and np.isfinite(bn["se"])) else float("nan")
            dd_z = dd / dd_se if (np.isfinite(dd_se) and dd_se > 0) else float("nan")

            med_col = f"{col}_med" if f"{col}_med" in sp.columns else col
            med_p = float(np.nanmedian(sp[med_col].values)) if np.isfinite(sp[med_col].values).sum() >= 5 else float("nan")
            med_n = float(np.nanmedian(sn[med_col].values)) if np.isfinite(sn[med_col].values).sum() >= 5 else float("nan")
            rec[col] = {
                "phys_mean": round(bp["est"], 5) if np.isfinite(bp["est"]) else None,
                "phys_se": round(bp["se"], 5) if np.isfinite(bp["se"]) else None,
                "phys_ci95": [round(bp["ci_lo"], 5), round(bp["ci_hi"], 5)] if np.isfinite(bp["ci_lo"]) else None,
                "phys_med": round(med_p, 5) if np.isfinite(med_p) else None,
                "phys_n": bp["n"],
                "phys_clusters": bp["n_clusters"],
                "null_mean": round(bn["est"], 5) if np.isfinite(bn["est"]) else None,
                "null_se": round(bn["se"], 5) if np.isfinite(bn["se"]) else None,
                "null_med": round(med_n, 5) if np.isfinite(med_n) else None,
                "null_n": bn["n"],
                "diff_phys_minus_null": round(dd, 5) if np.isfinite(dd) else None,
                "diff_se": round(dd_se, 5) if np.isfinite(dd_se) else None,
                "diff_z": round(dd_z, 2) if np.isfinite(dd_z) else None,
            }
        rows.append(rec)
    return rows


def diff_stats(sp: pd.DataFrame, sn: pd.DataFrame, col: str, n_boot: int = 500, seed: int = 42) -> dict[str, Any]:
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
        print(f"Loaded direct NISP emission lines: {len(lines_df):,} rows ({lines_df['object_id'].nunique():,} unique galaxies)", flush=True)
        if "spe_line_qual_gf" in lines_df.columns:
            ha_q = lines_df[lines_df["spe_line_name"] == "Halpha"]["spe_line_qual_gf"].value_counts().to_dict()
            nii_q = lines_df[lines_df["spe_line_name"] == "NII6585"]["spe_line_qual_gf"].value_counts().to_dict()
            line_meta = {
                "total_line_rows_fetched": int(len(lines_df)),
                "unique_galaxies_with_lines": int(lines_df["object_id"].nunique()),
                "rgs_good_acceptable_codes": [212, 252],
                "halpha_qual_counts": {str(k): int(v) for k, v in ha_q.items()},
                "nii_qual_counts": {str(k): int(v) for k, v in nii_q.items()},
                "ha_broad_agn_catalog_n": int(len(hab_oids)),
            }
        cn_phys_maj = attach_euclid_lines(cn_phys_maj, lines_df, qual_codes=(212, 252), ha_snr_min=3.0, nii_snr_min=3.0)
        cn_null_maj = attach_euclid_lines(cn_null_maj, lines_df, qual_codes=(212, 252), ha_snr_min=3.0, nii_snr_min=3.0)

        # Compute exact Horvitz-Thompson stratum inclusion probabilities for weighted unbinned MLE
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

    # Redshift error, multiplicity, and clustering-contrast diagnostics
    z_err_stats = {}
    for fname, df_f in eu_fields.items():
        cn_f = df_f[df_f["z"] >= 0.85]
        dz_kms = C_KMS * cn_f["z_err"].values / (1.0 + cn_f["z"].values)
        z_err_stats[fname] = {
            "n_cn": int(len(cn_f)),
            "c_zerr_p10_kms": round(float(np.nanpercentile(dz_kms, 10)), 1),
            "c_zerr_p50_kms": round(float(np.nanpercentile(dz_kms, 50)), 1),
            "c_zerr_p90_kms": round(float(np.nanpercentile(dz_kms, 90)), 1),
            "n_dith_med_p50": round(float(np.nanmedian(cn_f["spe_n_dith_med"].values)), 1) if "spe_n_dith_med" in cn_f.columns else None,
            "frac_z_rel_ge_0p5": round(float((cn_f["z_rel"].values >= 0.5).mean()), 4) if "z_rel" in cn_f.columns else None,
            "frac_det_qual_0": round(float((cn_f["det_quality_flag"].values == 0).mean()), 4) if "det_quality_flag" in cn_f.columns else None,
            "frac_spe_class_gal": round(float((cn_f["spe_class"].values == "galaxy").mean()), 4) if "spe_class" in cn_f.columns else None,
        }

    # Aggregate clustering contrast across all 3 fields
    tot_0_500 = sum(field_diags[f]["clustering_contrast_12_50"]["n_pairs_0_500"] for f in ["EDFN", "EDFS", "EDFF"])
    tot_3k_6k = sum(field_diags[f]["clustering_contrast_12_50"]["n_pairs_3000_6000"] for f in ["EDFN", "EDFS", "EDFF"])

    # Multiplicity & component-size diagnostics on Cosmic-Noon major pairs
    comp_sizes = cn_phys_maj.groupby("comp_uid").size().values
    pair_sizes = cn_phys_maj.groupby("pair_uid").size().values
    sdv_cn = cn_phys_maj["sigma_dv_kms"].values

    eu_cols = ["d_ssfr", "d_asymmetry", "d_gini", "d_moment_20", "d_concentration", "d_n_ser", "d_r_vis", "d_sb3x"]
    if has_lines:
        eu_cols += ["d_log_ha_ew", "d_log_ha_lum", "d_log_ha_lum_di", "d_log_nii_lum", "d_log_nii_ha"]

    results: dict[str, Any] = {
        "meta": {
            "euclid_release": "Euclid DR1-Foundation (DR1_R1, released 12 November 2026)",
            "sdss_provenance": "SDSS-I/II Legacy Survey spectroscopy + MPA-JHU DR7/DR8 galSpecExtra/galSpecLine via SDSS DR18 SkyServer",
            "vis_psf_fwhm_arcsec": 0.18,
            "euclid_total_galaxies": int(sum(len(d) for d in eu_fields.values())),
            "euclid_by_field": {k: int(len(v)) for k, v in eu_fields.items()},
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
                "p10": round(float(np.nanpercentile(sdv_cn, 10)), 1),
                "p50": round(float(np.nanpercentile(sdv_cn, 50)), 1),
                "p90": round(float(np.nanpercentile(sdv_cn, 90)), 1),
            },
            "graph_dependence": {
                "frac_pairs_with_2_members": round(float((pair_sizes == 2).mean()), 4),
                "frac_pairs_with_1_member_only": round(float((pair_sizes == 1).mean()), 4),
                "frac_galaxies_with_ge2_candidates": round(float((cn_phys_maj["n_nbr_candidates"].values >= 2).mean()), 4),
                "component_size_max": int(np.max(comp_sizes)),
                "frac_components_size_gt2": round(float((comp_sizes > 2).mean()), 4),
                "field_ctrl_reuse_and_placebo": field_diags,
                "sdss_placebo": sdss_diag,
            },
            "clustering_contrast_12_50_all": {
                "n_pairs_0_500": int(tot_0_500),
                "n_pairs_3000_6000": int(tot_3k_6k),
                "density_ratio_per_kms": round((tot_0_500 / 500.0) / max(tot_3k_6k / 3000.0, 1e-9), 2),
            },
            "field_quality_summary": z_err_stats,
            "line_catalog_summary": line_meta,
        }
    }

    # 1. Cosmic-Noon Major-Pair r_p Profile (connected-component clustered bootstrap!)
    print("\n=== 1. COSMIC-NOON (0.85 <= z <= 1.85) SF MAJOR PAIRS vs VELOCITY-OFFSET NULL (RGS 212/252 LINES) ===", flush=True)
    results["cosmic_noon_rp_profile"] = summarize_rp_bins(cn_phys_maj, cn_null_maj, eu_cols)
    for row in results["cosmic_noon_rp_profile"]:
        s = row["d_ssfr"]
        a = row["d_asymmetry"]
        hl = row.get("d_log_ha_lum")
        nh = row.get("d_log_nii_ha")
        msg = (
            f"  [{row['rp_lo']:3.0f},{row['rp_hi']:3.0f}) N={row['n_phys']:5d} ({row['n_phys_components']:5d} comp) | "
            f"sSFR p={s['phys_mean']:+.4f} n={s['null_mean']:+.4f} Δ={s['diff_phys_minus_null']:+.4f} ({s['diff_z']:+.1f}σ) | "
            f"Asym Δ={a['diff_phys_minus_null']:+.4f} ({a['diff_z']:+.1f}σ)"
        )
        if hl and hl["diff_phys_minus_null"] is not None:
            msg += f" | L(Ha)(N={hl['phys_n']}) p={hl['phys_mean']:+.4f} Δ={hl['diff_phys_minus_null']:+.4f} ({hl['diff_z']:+.1f}σ)"
        if nh and nh["diff_phys_minus_null"] is not None:
            msg += f" | N2(N={nh['phys_n']}) p={nh['phys_mean']:+.4f} Δ={nh['diff_phys_minus_null']:+.4f} ({nh['diff_z']:+.1f}σ)"
        print(msg, flush=True)

    c12 = cn_phys_maj[(cn_phys_maj["rp_kpc"] >= 12) & (cn_phys_maj["rp_kpc"] < 25)]
    c50 = cn_phys_maj[(cn_phys_maj["rp_kpc"] >= 12) & (cn_phys_maj["rp_kpc"] < 50)]
    w280 = cn_phys_maj[(cn_phys_maj["rp_kpc"] >= 175) & (cn_phys_maj["rp_kpc"] < 280)]
    results["cosmic_noon_close_minus_wide"] = {
        "ssfr_12_25_minus_175_280": diff_stats(c12, w280, "d_ssfr", seed=101),
        "ssfr_12_50_minus_175_280": diff_stats(c50, w280, "d_ssfr", seed=102),
        "asym_12_25_minus_175_280": diff_stats(c12, w280, "d_asymmetry", seed=103),
        "asym_12_50_minus_175_280": diff_stats(c50, w280, "d_asymmetry", seed=104),
    }
    if has_lines:
        results["cosmic_noon_close_minus_wide"]["ha_ew_12_25_minus_175_280"] = diff_stats(c12, w280, "d_log_ha_ew", seed=105)
        results["cosmic_noon_close_minus_wide"]["ha_ew_12_50_minus_175_280"] = diff_stats(c50, w280, "d_log_ha_ew", seed=106)
        results["cosmic_noon_close_minus_wide"]["ha_lum_12_25_minus_175_280"] = diff_stats(c12, w280, "d_log_ha_lum", seed=107)
        results["cosmic_noon_close_minus_wide"]["ha_lum_di_12_25_minus_175_280"] = diff_stats(c12, w280, "d_log_ha_lum_di", seed=117)
        results["cosmic_noon_close_minus_wide"]["nii_lum_12_25_minus_175_280"] = diff_stats(c12, w280, "d_log_nii_lum", seed=118)
        results["cosmic_noon_close_minus_wide"]["nii_ha_12_25_minus_175_280"] = diff_stats(c12, w280, "d_log_nii_ha", seed=108)

    # 2. Unbinned Gaussian Working-Likelihood Exponential Fits (+ Horvitz-Thompson weighted NISP fits)
    print("\n=== 2. UNBINNED EXPONENTIAL PROFILE FITS (WORKING LIKELIHOOD + HT-WEIGHTED NISP) ===", flush=True)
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
            print(f"  {k:24s}: A0={v['A0']:+.4f} r0={v['r0_kpc']:5.1f}kpc c0={v['c0']:+.4f} | d2lnL={v['d2lnL_vs_const']:6.1f} (p={v['p_vs_const']:.2e})", flush=True)

    # 3. Collinearity-Free Angular-vs-Physical Decoupling:
    #    (a) Identical-theta physical-minus-null contrast across angular bins
    #    (b) Fixed-z (dz=0.05 FE) cluster-robust log10(r_p) slope (phys vs null)
    print("\n=== 3. COLLINEARITY-FREE FIXED-THETA & FIXED-Z DECOUPLING ===", flush=True)
    theta_rows = []
    for t0, t1 in THETA_BINS:
        sp = cn_phys_maj[(cn_phys_maj["sep_as"] >= t0) & (cn_phys_maj["sep_as"] < t1)]
        sn = cn_null_maj[(cn_null_maj["sep_as"] >= t0) & (cn_null_maj["sep_as"] < t1)]
        ds = diff_stats(sp, sn, "d_ssfr", n_boot=400, seed=130)
        da_ = diff_stats(sp, sn, "d_asymmetry", n_boot=400, seed=131)
        rec = {"theta_lo": t0, "theta_hi": t1, "rp_med": round(float(sp["rp_kpc"].median()), 1) if len(sp) else None, "d_ssfr": ds, "d_asymmetry": da_}
        if has_lines:
            rec["d_log_ha_lum"] = diff_stats(sp, sn, "d_log_ha_lum", n_boot=400, seed=132)
            rec["d_log_nii_ha"] = diff_stats(sp, sn, "d_log_nii_ha", n_boot=400, seed=133)
        theta_rows.append(rec)
        print(f"  theta [{t0:4.1f}\",{t1:4.1f}\") (rp~{rec['rp_med']:5.1f} kpc) | ΔsSFR={ds['diff']:+.4f} ({ds['z']:+.1f}σ) | ΔAsym={da_['diff']:+.4f} ({da_['z']:+.1f}σ)", flush=True)

    fe_phys_ssfr = fixed_z_fe_slope(cn_phys_maj, "d_ssfr", z_step=0.05)
    fe_null_ssfr = fixed_z_fe_slope(cn_null_maj, "d_ssfr", z_step=0.05)
    fe_phys_asym = fixed_z_fe_slope(cn_phys_maj, "d_asymmetry", z_step=0.05)
    fe_null_asym = fixed_z_fe_slope(cn_null_maj, "d_asymmetry", z_step=0.05)
    print(f"  Fixed-z FE slope (dz=0.05): sSFR phys={fe_phys_ssfr['beta_log_rp']:+.4f} ({fe_phys_ssfr['z_cluster']:+.1f}σ) vs null={fe_null_ssfr['beta_log_rp']:+.4f} ({fe_null_ssfr['z_cluster']:+.1f}σ)", flush=True)
    results["scale_decoupling"] = {
        "fixed_theta_bins": theta_rows,
        "fixed_z_fe_slopes": {
            "d_ssfr_phys": fe_phys_ssfr,
            "d_ssfr_null": fe_null_ssfr,
            "d_asymmetry_phys": fe_phys_asym,
            "d_asymmetry_null": fe_null_asym,
        },
    }

    # 4. Non-Circular Line-of-Sight Velocity Profile |dv| at r_p in [12, 50) kpc
    print("\n=== 4. NON-CIRCULAR LINE-OF-SIGHT VELOCITY PROFILE |dv| (MINIMUM-|dv| NEIGHBOR, r_p=12-50 kpc) ===", flush=True)
    cn_vel = eu_vel[eu_vel["z"] >= 0.85].copy()
    vel_rows = []
    for v0, v1 in DV_BINS:
        sv = cn_vel[(cn_vel["dv_kms"] >= v0) & (cn_vel["dv_kms"] < v1)]
        bs = clustered_bootstrap_ci(sv["d_ssfr"].values, sv["comp_uid"].values, n_boot=500, seed=50)
        ba = clustered_bootstrap_ci(sv["d_asymmetry"].values, sv["comp_uid"].values, n_boot=500, seed=51)
        row = {
            "dv_lo": v0,
            "dv_hi": v1,
            "dv_med": round(float(sv["dv_kms"].median()), 1) if len(sv) else None,
            "sigma_dv_med": round(float(sv["sigma_dv_kms"].median()), 1) if len(sv) else None,
            "n": int(len(sv)),
            "n_clusters": bs["n_clusters"],
            "d_ssfr_mean": round(bs["est"], 5) if np.isfinite(bs["est"]) else None,
            "d_ssfr_se": round(bs["se"], 5) if np.isfinite(bs["se"]) else None,
            "d_ssfr_z": round(bs["est"] / bs["se"], 2) if (np.isfinite(bs["se"]) and bs["se"] > 0) else None,
            "d_asym_mean": round(ba["est"], 5) if np.isfinite(ba["est"]) else None,
            "d_asym_se": round(ba["se"], 5) if np.isfinite(ba["se"]) else None,
            "d_asym_z": round(ba["est"] / ba["se"], 2) if (np.isfinite(ba["se"]) and ba["se"] > 0) else None,
        }
        vel_rows.append(row)
        print(f"  |dv| [{v0:5.0f},{v1:5.0f}) N={row['n']:5d} (med σ_Δv={row['sigma_dv_med']} km/s) | d_sSFR={row['d_ssfr_mean']:+.4f}±{row['d_ssfr_se']:.4f} ({row['d_ssfr_z']:+.1f}σ) | d_Asym={row['d_asym_mean']:+.4f} ({row['d_asym_z']:+.1f}σ)", flush=True)
    results["velocity_profile"] = vel_rows

    # 5. Three Independent Sky Fields (EDFN vs EDFS vs EDFF)
    print("\n=== 5. THREE DEEP FIELDS (Cosmic Noon SF, r_p < 50 kpc) ===", flush=True)
    hemi = {}
    for fname in ["EDFN", "EDFS", "EDFF"]:
        sp = cn_phys_maj[(cn_phys_maj["field"] == fname) & (cn_phys_maj["rp_kpc"] < 50.0)]
        sn = cn_null_maj[(cn_null_maj["field"] == fname) & (cn_null_maj["rp_kpc"] < 50.0)]
        sw = cn_phys_maj[(cn_phys_maj["field"] == fname) & (cn_phys_maj["rp_kpc"] >= 175.0)]
        ds = diff_stats(sp, sn, "d_ssfr", seed=60)
        da_ = diff_stats(sp, sn, "d_asymmetry", seed=62)
        dcw = diff_stats(sp, sw, "d_ssfr", seed=64)
        hemi[fname] = {"n_phys": int(len(sp)), "n_null": int(len(sn)), "d_ssfr": ds, "d_ssfr_close_minus_wide": dcw, "d_asymmetry": da_}
        print(f"  {fname}: N={len(sp):5d} | ΔsSFR={ds['diff']:+.4f}±{ds['se']:.4f} ({ds['z']:+.1f}σ) | ΔAsym={da_['diff']:+.4f}±{da_['se']:.4f} ({da_['z']:+.1f}σ)", flush=True)
    results["hemisphere_splits"] = hemi

    # 6. Pair Position-Angle Isotropy (+ EW(Halpha) PA check!)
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
        ds = diff_stats(sq_p, sq_n, "d_ssfr", n_boot=400, seed=70)
        da_ = diff_stats(sq_p, sq_n, "d_asymmetry", n_boot=400, seed=72)
        qrec = {"pa_range": [p0, p1], "n_phys": int(len(sq_p)), "d_ssfr": ds, "d_asymmetry": da_}
        if has_lines:
            qrec["d_log_ha_ew_null_only"] = clustered_bootstrap_ci(sq_n["d_log_ha_ew"].values, sq_n["comp_uid"].values, n_boot=300, seed=74)
            qrec["d_log_ha_lum"] = diff_stats(sq_p, sq_n, "d_log_ha_lum", n_boot=300, seed=75)
        pa_quads.append(qrec)
        print(f"  PA [{p0:3d},{p1:3d})° N={len(sq_p):4d} | ΔsSFR={ds['diff']:+.4f} ({ds['z']:+.1f}σ) | ΔAsym={da_['diff']:+.4f} ({da_['z']:+.1f}σ)", flush=True)
    results["pa_isotropy"] = {
        "n_unique_pairs": int(len(close_cn_u)),
        "counts_30deg_bins": [int(x) for x in pa_counts],
        "chi2_uniform_5dof": round(pa_chi2, 2),
        "p_uniform": round(pa_p, 4),
        "quadrant_signals": pa_quads,
    }

    # 7. ~8.5-Gyr Cosmic Evolution (with exact lookback times & common completeness floor r_p >= 17.5 kpc!)
    print("\n=== 7. ~8.5-GYR COSMIC EVOLUTION (SF, Matched 9.5 <= logM <= 11.0, Common r_p>=17.5 kpc Check) ===", flush=True)
    results["sdss_rp_profile"] = summarize_rp_bins(sdss_phys_maj, sdss_null_maj, ["d_ssfr", "d_log_ha_lum", "d_log_ha_ew", "d_log_nii_ha", "d_bpt_agn", "d_sb3x"])
    results["interm_z_rp_profile"] = summarize_rp_bins(iz_phys_maj, iz_null_maj, ["d_ssfr", "d_asymmetry", "d_sb3x"])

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
        # Common completeness bin accessible at ALL redshifts (theta >= 2" => r_p,min <= 17.0 kpc)
        p_cc = sp_m[sp_m["rp_kpc"].between(17.5, 50, inclusive="left")]
        pw = sp_m[sp_m["rp_kpc"].between(175, 280, inclusive="left")]

        ds25_pn = diff_stats(p25, n25, "d_ssfr", seed=80)
        ds25_cw = diff_stats(p25, pw, "d_ssfr", seed=81)
        ds50_pn = diff_stats(p50, n50, "d_ssfr", seed=82)
        ds50_cw = diff_stats(p50, pw, "d_ssfr", seed=83)
        dscc_cw = diff_stats(p_cc, pw, "d_ssfr", seed=183)
        b_p25 = clustered_bootstrap_ci(p25["d_ssfr"].values, p25["comp_uid"].values, seed=84)
        b_p50 = clustered_bootstrap_ci(p50["d_ssfr"].values, p50["comp_uid"].values, seed=85)
        b_pw = clustered_bootstrap_ci(pw["d_ssfr"].values, pw["comp_uid"].values, seed=86)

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
            rec["d_asym_50_minus_null"] = diff_stats(p50, n50, "d_asymmetry", seed=87)
            rec["d_asym_25_minus_null"] = diff_stats(p25, n25, "d_asymmetry", seed=88)
        if "d_log_ha_lum" in sp_m.columns and np.isfinite(p25["d_log_ha_lum"].values).sum() >= 20:
            rec["d_ha_lum_25_minus_wide"] = diff_stats(p25, pw, "d_log_ha_lum", seed=189)
            rec["d_ha_lum_50_minus_wide"] = diff_stats(p50, pw, "d_log_ha_lum", seed=190)
            rec["d_ha_lum_17p5_50_minus_wide"] = diff_stats(p_cc, pw, "d_log_ha_lum", seed=196)
            rec["d_ha_lum_25_minus_null"] = diff_stats(p25, n25, "d_log_ha_lum", seed=191)
            rec["ha_lum_factor_25_cw"] = round(10.0 ** rec["d_ha_lum_25_minus_wide"]["diff"], 3) if rec["d_ha_lum_25_minus_wide"]["diff"] is not None else None
        if "d_log_nii_ha" in sp_m.columns and np.isfinite(p25["d_log_nii_ha"].values).sum() >= 20:
            rec["d_nii_ha_25_minus_wide"] = diff_stats(p25, pw, "d_log_nii_ha", seed=194)
            rec["d_nii_ha_25_minus_null"] = diff_stats(p25, n25, "d_log_nii_ha", seed=195)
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
        ds = diff_stats(sp, sn, "d_ssfr", n_boot=400, seed=94)
        da_ = diff_stats(sp, sn, "d_asymmetry", n_boot=400, seed=96)
        scaling[label] = {"n_phys": int(len(sp)), "n_null": int(len(sn)), "d_ssfr": ds, "d_asymmetry": da_}
        print(f"  {label:34s} N={len(sp):5d} | ΔsSFR={ds['diff']:+.4f}±{ds['se']:.4f} ({ds['z']:+.1f}σ) | ΔAsym={da_['diff']:+.4f}±{da_['se']:.4f} ({da_['z']:+.1f}σ)", flush=True)
    results["mass_ratio_morphology_scaling"] = scaling

    # 9. Comprehensive Systematic & Official Euclid DR1-Foundation Quality Audits
    print("\n=== 9. SYSTEMATIC & OFFICIAL EUCLID DR1-FOUNDATION QUALITY AUDITS ===", flush=True)
    audits: dict[str, Any] = {}

    # 9a. Angular floors
    for th in [2.0, 3.0, 4.0]:
        sp = cn_phys_maj[(cn_phys_maj["rp_kpc"] < 50.0) & (cn_phys_maj["sep_as"] >= th)]
        sn = cn_null_maj[(cn_null_maj["rp_kpc"] < 50.0) & (cn_null_maj["sep_as"] >= th)]
        audits[f"theta_ge_{th:.1f}"] = {"d_ssfr": diff_stats(sp, sn, "d_ssfr", 400, 110), "d_asymmetry": diff_stats(sp, sn, "d_asymmetry", 400, 112)}
        print(f"  theta >= {th:.1f}\": N={len(sp):5d} | ΔsSFR={audits[f'theta_ge_{th:.1f}']['d_ssfr']['diff']:+.4f} ({audits[f'theta_ge_{th:.1f}']['d_ssfr']['z']:+.1f}σ) | ΔAsym={audits[f'theta_ge_{th:.1f}']['d_asymmetry']['diff']:+.4f} ({audits[f'theta_ge_{th:.1f}']['d_asymmetry']['z']:+.1f}σ)", flush=True)

    # 9b. Clean SPE+MER+PHZ flags (spe_class='galaxy', error_flags=0, det_quality_flag=0, phz_flags=0) on BOTH pair members
    if "z_rel" in cn_phys_maj.columns:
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
            "d_ssfr": diff_stats(p_cl[p_cl["rp_kpc"] < 50], n_cl[n_cl["rp_kpc"] < 50], "d_ssfr", 400, 201),
            "d_asymmetry": diff_stats(p_cl[p_cl["rp_kpc"] < 50], n_cl[n_cl["rp_kpc"] < 50], "d_asymmetry", 400, 202),
            "d_ha_lum_12_25_cw": diff_stats(p_cl[p_cl["rp_kpc"] < 25], p_cl[p_cl["rp_kpc"] >= 175], "d_log_ha_lum", 400, 203) if has_lines else None,
            "d_nii_ha_12_25_cw": diff_stats(p_cl[p_cl["rp_kpc"] < 25], p_cl[p_cl["rp_kpc"] >= 175], "d_log_nii_ha", 400, 204) if has_lines else None,
        }
        print(f"  Clean SPE+MER+PHZ (det_flag=0): N={len(p_cl[p_cl['rp_kpc']<50]):5d} | ΔsSFR={audits['clean_spe_mer_phz_flags_lt50']['d_ssfr']['diff']:+.4f} ({audits['clean_spe_mer_phz_flags_lt50']['d_ssfr']['z']:+.1f}σ) | ΔAsym={audits['clean_spe_mer_phz_flags_lt50']['d_asymmetry']['diff']:+.4f}", flush=True)

        # 9c. Official Le Brun et al. (2026) high-quality SPE cut on BOTH pair members:
        #     spe_z_prob >= 0.999, spe_z_rel >= 0.5, spe_npix > 800, spe_n_dith_med >= 12, |z_ph-z|/(1+z)<0.05
        def lebrun_hq_mask(d: pd.DataFrame) -> np.ndarray:
            dphz1 = np.abs(d["phz_median"].values - d["z"].values) / (1.0 + d["z"].values)
            dphz2 = np.abs(d["nbr_phz_median"].values - d["nbr_z"].values) / (1.0 + d["nbr_z"].values)
            return (
                (d["spe_class"] == "galaxy") & (d["nbr_spe_class"] == "galaxy")
                & (d["spe_error_flag"] == 0) & (d["nbr_spe_error_flag"] == 0)
                & (d["z_prob"] >= 0.999) & (d["nbr_z_prob"] >= 0.999)
                & (d["z_rel"] >= 0.5) & (d["nbr_z_rel"] >= 0.5)
                & (d["spe_npix"] > 800) & (d["nbr_npix"] > 800)
                & (d["spe_n_dith_med"] >= 12) & (d["nbr_n_dith_med"] >= 12)
                & (dphz1 < 0.05) & (dphz2 < 0.05)
            ).values

        p_hq = cn_phys_maj[lebrun_hq_mask(cn_phys_maj)]
        n_hq = cn_null_maj[lebrun_hq_mask(cn_null_maj)]
        audits["lebrun2026_hq_spe_both_members"] = {
            "d_ssfr_lt50_pn": diff_stats(p_hq[p_hq["rp_kpc"] < 50], n_hq[n_hq["rp_kpc"] < 50], "d_ssfr", 400, 210),
            "d_ssfr_lt50_cw": diff_stats(p_hq[p_hq["rp_kpc"] < 50], p_hq[p_hq["rp_kpc"] >= 175], "d_ssfr", 400, 211),
            "d_asymmetry_lt50_pn": diff_stats(p_hq[p_hq["rp_kpc"] < 50], n_hq[n_hq["rp_kpc"] < 50], "d_asymmetry", 400, 212),
            "d_ha_lum_12_25_cw": diff_stats(p_hq[p_hq["rp_kpc"] < 25], p_hq[p_hq["rp_kpc"] >= 175], "d_log_ha_lum", 400, 213) if has_lines else None,
            "d_nii_ha_12_25_cw": diff_stats(p_hq[p_hq["rp_kpc"] < 25], p_hq[p_hq["rp_kpc"] >= 175], "d_log_nii_ha", 400, 214) if has_lines else None,
            "d_nii_ha_12_50_cw": diff_stats(p_hq[p_hq["rp_kpc"] < 50], p_hq[p_hq["rp_kpc"] >= 175], "d_log_nii_ha", 400, 215) if has_lines else None,
        }
        hq_s = audits["lebrun2026_hq_spe_both_members"]["d_ssfr_lt50_pn"]
        hq_a = audits["lebrun2026_hq_spe_both_members"]["d_asymmetry_lt50_pn"]
        hq_n = audits["lebrun2026_hq_spe_both_members"]["d_nii_ha_12_50_cw"]
        print(f"  Le Brun+26 HQ SPE (z_rel>=0.5, d>=12, p>=0.999, dphz<0.05): N={hq_s['n_phys']:4d} | ΔsSFR={hq_s['diff']:+.4f} ({hq_s['z']:+.1f}σ) | ΔAsym={hq_a['diff']:+.4f} ({hq_a['z']:+.1f}σ) | N2(12-50-W)={hq_n['diff'] if hq_n else None}", flush=True)

        # 9d. Tight propagated velocity error sigma_dv < 100 km/s & |dv| < 300 km/s
        p_sv = cn_phys_maj[(cn_phys_maj["sigma_dv_kms"] < 100.0) & (cn_phys_maj["dv_kms"] < 300.0)]
        n_sv = cn_null_maj[cn_null_maj["sigma_dv_kms"] < 100.0]
        audits["tight_sigma_dv_lt100_dv_lt300"] = {
            "d_ssfr_lt50_pn": diff_stats(p_sv[p_sv["rp_kpc"] < 50], n_sv[n_sv["rp_kpc"] < 50], "d_ssfr", 400, 220),
            "d_asymmetry_lt50_pn": diff_stats(p_sv[p_sv["rp_kpc"] < 50], n_sv[n_sv["rp_kpc"] < 50], "d_asymmetry", 400, 221),
            "d_ha_lum_12_25_cw": diff_stats(p_sv[p_sv["rp_kpc"] < 25], p_sv[p_sv["rp_kpc"] >= 175], "d_log_ha_lum", 400, 222) if has_lines else None,
            "d_nii_ha_12_25_cw": diff_stats(p_sv[p_sv["rp_kpc"] < 25], p_sv[p_sv["rp_kpc"] >= 175], "d_log_nii_ha", 400, 223) if has_lines else None,
        }
        sv_s = audits["tight_sigma_dv_lt100_dv_lt300"]["d_ssfr_lt50_pn"]
        print(f"  Tight σ_Δv<100 & |Δv|<300 km/s: N={sv_s['n_phys']:5d} | ΔsSFR={sv_s['diff']:+.4f} ({sv_s['z']:+.1f}σ)", flush=True)

    # 9e. Strict |phz - z| / (1 + z) < 0.05 (re-matched)
    p_str_l, n_str_l = [], []
    for fname, df_f in eu_fields.items():
        pf, _, nf = extract_field_pairs_and_controls(df_f, fname, is_sdss=False, sf_only=True, dphz_max=0.05)
        p_str_l.append(pf[(pf["z"] >= 0.85) & (pf["is_major"])])
        n_str_l.append(nf[(nf["z"] >= 0.85) & (nf["is_major"])])
    p_str = pd.concat(p_str_l, ignore_index=True)
    n_str = pd.concat(n_str_l, ignore_index=True)
    audits["strict_dphz_0p05_lt50"] = {
        "d_ssfr": diff_stats(p_str[p_str["rp_kpc"] < 50], n_str[n_str["rp_kpc"] < 50], "d_ssfr", 400, 114),
        "d_ssfr_close_minus_wide": diff_stats(p_str[p_str["rp_kpc"] < 50], p_str[p_str["rp_kpc"] >= 175], "d_ssfr", 400, 115),
        "d_asymmetry": diff_stats(p_str[p_str["rp_kpc"] < 50], n_str[n_str["rp_kpc"] < 50], "d_asymmetry", 400, 116),
    }
    print(f"  Strict |phz-z|/(1+z)<0.05: N={len(p_str[p_str['rp_kpc']<50]):5d} | ΔsSFR={audits['strict_dphz_0p05_lt50']['d_ssfr']['diff']:+.4f} ({audits['strict_dphz_0p05_lt50']['d_ssfr']['z']:+.1f}σ)", flush=True)

    # 9f. 3D (z, logM, n_ser) morphology-matched controls
    p_m3_l, n_m3_l = [], []
    for fname, df_f in eu_fields.items():
        pf, _, nf = extract_field_pairs_and_controls(df_f, fname, is_sdss=False, sf_only=True, match_nser=True)
        p_m3_l.append(pf[(pf["z"] >= 0.85) & (pf["is_major"])])
        n_m3_l.append(nf[(nf["z"] >= 0.85) & (nf["is_major"])])
    p_m3 = pd.concat(p_m3_l, ignore_index=True)
    n_m3 = pd.concat(n_m3_l, ignore_index=True)
    audits["morph_matched_3d_lt50"] = {
        "d_ssfr": diff_stats(p_m3[p_m3["rp_kpc"] < 50], n_m3[n_m3["rp_kpc"] < 50], "d_ssfr", 400, 118),
        "d_ssfr_disks_lt1p5": diff_stats(p_m3[(p_m3["rp_kpc"] < 50) & (p_m3["n_ser"] < 1.5)], n_m3[(n_m3["rp_kpc"] < 50) & (n_m3["n_ser"] < 1.5)], "d_ssfr", 400, 119),
        "d_ssfr_bulges_gt2p5": diff_stats(p_m3[(p_m3["rp_kpc"] < 50) & (p_m3["n_ser"] > 2.5)], n_m3[(n_m3["rp_kpc"] < 50) & (n_m3["n_ser"] > 2.5)], "d_ssfr", 400, 120),
        "d_asymmetry": diff_stats(p_m3[p_m3["rp_kpc"] < 50], n_m3[n_m3["rp_kpc"] < 50], "d_asymmetry", 400, 121),
    }
    print(f"  3D (z,logM,n_ser)-matched: ΔsSFR={audits['morph_matched_3d_lt50']['d_ssfr']['diff']:+.4f} ({audits['morph_matched_3d_lt50']['d_ssfr']['z']:+.1f}σ) | Disks={audits['morph_matched_3d_lt50']['d_ssfr_disks_lt1p5']['diff']:+.4f} | Compact={audits['morph_matched_3d_lt50']['d_ssfr_bulges_gt2p5']['diff']:+.4f}", flush=True)

    # 9g. Empirical fitted (z, logM) SFMS main-sequence ridge selection audit
    p_ms_l, n_ms_l = [], []
    for fname, df_f in eu_fields.items():
        pf, _, nf = extract_field_pairs_and_controls(df_f, fname, is_sdss=False, sf_only=True, empirical_sfms=True)
        p_ms_l.append(pf[(pf["z"] >= 0.85) & (pf["is_major"])])
        n_ms_l.append(nf[(nf["z"] >= 0.85) & (nf["is_major"])])
    p_ms = pd.concat(p_ms_l, ignore_index=True)
    n_ms = pd.concat(n_ms_l, ignore_index=True)
    audits["empirical_sfms_ridge_lt50"] = {
        "d_ssfr": diff_stats(p_ms[p_ms["rp_kpc"] < 50], n_ms[n_ms["rp_kpc"] < 50], "d_ssfr", 400, 230),
        "d_asymmetry": diff_stats(p_ms[p_ms["rp_kpc"] < 50], n_ms[n_ms["rp_kpc"] < 50], "d_asymmetry", 400, 231),
    }
    print(f"  Empirical (z,M) SFMS ridge: ΔsSFR={audits['empirical_sfms_ridge_lt50']['d_ssfr']['diff']:+.4f} ({audits['empirical_sfms_ridge_lt50']['d_ssfr']['z']:+.1f}σ)", flush=True)

    # 9h. Deep NISP Emission-Line Quality, Grism-Split (z < 1.08 vs >= 1.08), DI, High-SNR, and AGN Audits
    if has_lines:
        base_cols = ["object_id", "z", "rp_kpc", "pair_uid", "comp_uid", "ctrl_oid_0", "ctrl_oid_1", "ctrl_oid_2"]
        # (i) Strict RGS Good Measure ONLY (spe_line_qual_gf == 212)
        p_212 = attach_euclid_lines(cn_phys_maj[base_cols], lines_df, qual_codes=(212,), ha_snr_min=3.0, nii_snr_min=3.0)
        n_212 = attach_euclid_lines(cn_null_maj[base_cols], lines_df, qual_codes=(212,), ha_snr_min=3.0, nii_snr_min=3.0)
        audits["nisp_rgs_qual212_only"] = {
            "d_ha_lum_12_25_pn": diff_stats(p_212[p_212["rp_kpc"] < 25], n_212[n_212["rp_kpc"] < 25], "d_log_ha_lum", 400, 240),
            "d_ha_lum_12_25_cw": diff_stats(p_212[p_212["rp_kpc"] < 25], p_212[p_212["rp_kpc"] >= 175], "d_log_ha_lum", 400, 241),
            "d_nii_ha_12_25_pn": diff_stats(p_212[p_212["rp_kpc"] < 25], n_212[n_212["rp_kpc"] < 25], "d_log_nii_ha", 400, 242),
            "d_nii_ha_12_25_cw": diff_stats(p_212[p_212["rp_kpc"] < 25], p_212[p_212["rp_kpc"] >= 175], "d_log_nii_ha", 400, 243),
        }

        # (ii) High-SNR RGS (212/252): Ha >= 8, NII >= 5; plus Le Brun et al. Ha >= 10
        p_hi = attach_euclid_lines(cn_phys_maj[base_cols], lines_df, qual_codes=(212, 252), ha_snr_min=8.0, nii_snr_min=5.0)
        n_hi = attach_euclid_lines(cn_null_maj[base_cols], lines_df, qual_codes=(212, 252), ha_snr_min=8.0, nii_snr_min=5.0)
        p_h10 = attach_euclid_lines(cn_phys_maj[base_cols], lines_df, qual_codes=(212, 252), ha_snr_min=10.0, nii_snr_min=5.0)
        audits["high_snr_rgs_lines"] = {
            "ha8_nii5_ha_lum_12_25_cw": diff_stats(p_hi[p_hi["rp_kpc"] < 25], p_hi[p_hi["rp_kpc"] >= 175], "d_log_ha_lum", 400, 122),
            "ha8_nii5_nii_ha_12_25_cw": diff_stats(p_hi[p_hi["rp_kpc"] < 25], p_hi[p_hi["rp_kpc"] >= 175], "d_log_nii_ha", 400, 123),
            "ha8_nii5_nii_ha_12_25_pn": diff_stats(p_hi[p_hi["rp_kpc"] < 25], n_hi[n_hi["rp_kpc"] < 25], "d_log_nii_ha", 400, 124),
            "ha8_nii5_nii_ha_12_50_cw": diff_stats(p_hi[p_hi["rp_kpc"] < 50], p_hi[p_hi["rp_kpc"] >= 175], "d_log_nii_ha", 400, 125),
            "ha10_ha_lum_12_25_cw": diff_stats(p_h10[p_h10["rp_kpc"] < 25], p_h10[p_h10["rp_kpc"] >= 175], "d_log_ha_lum", 400, 126),
            "ha10_nii5_nii_ha_12_25_cw": diff_stats(p_h10[p_h10["rp_kpc"] < 25], p_h10[p_h10["rp_kpc"] >= 175], "d_log_nii_ha", 400, 127),
        }

        # (iii) Split across the z = 1.08 BGS+RGS / RGS-only grism transition (homogeneous RGS 212/252)
        p_zlo = cn_phys_maj[(cn_phys_maj["z"] >= 0.85) & (cn_phys_maj["z"] < 1.08)]
        n_zlo = cn_null_maj[(cn_null_maj["z"] >= 0.85) & (cn_null_maj["z"] < 1.08)]
        p_zhi = cn_phys_maj[(cn_phys_maj["z"] >= 1.08) & (cn_phys_maj["z"] <= 1.85)]
        n_zhi = cn_null_maj[(cn_null_maj["z"] >= 1.08) & (cn_null_maj["z"] <= 1.85)]
        audits["grism_transition_z1p08_split"] = {
            "z_lt_1p08_ha_lum_12_50_cw": diff_stats(p_zlo[p_zlo["rp_kpc"] < 50], p_zlo[p_zlo["rp_kpc"] >= 175], "d_log_ha_lum", 400, 250),
            "z_lt_1p08_ha_lum_12_25_pn": diff_stats(p_zlo[p_zlo["rp_kpc"] < 25], n_zlo[n_zlo["rp_kpc"] < 25], "d_log_ha_lum", 400, 251),
            "z_lt_1p08_nii_ha_12_50_cw": diff_stats(p_zlo[p_zlo["rp_kpc"] < 50], p_zlo[p_zlo["rp_kpc"] >= 175], "d_log_nii_ha", 400, 252),
            "z_ge_1p08_ha_lum_12_50_cw": diff_stats(p_zhi[p_zhi["rp_kpc"] < 50], p_zhi[p_zhi["rp_kpc"] >= 175], "d_log_ha_lum", 400, 253),
            "z_ge_1p08_ha_lum_12_25_pn": diff_stats(p_zhi[p_zhi["rp_kpc"] < 25], n_zhi[n_zhi["rp_kpc"] < 25], "d_log_ha_lum", 400, 254),
            "z_ge_1p08_nii_ha_12_50_cw": diff_stats(p_zhi[p_zhi["rp_kpc"] < 50], p_zhi[p_zhi["rp_kpc"] >= 175], "d_log_nii_ha", 400, 255),
            "z_ge_1p08_nii_ha_12_25_pn": diff_stats(p_zhi[p_zhi["rp_kpc"] < 25], n_zhi[n_zhi["rp_kpc"] < 25], "d_log_nii_ha", 400, 256),
        }

        # (iv) Broad-line AGN (Ha_broad) & doublet-corrected AGN N2 (log(2/3*[NII]_cat/Ha) > -0.10, raw > +0.076) exclusion audit
        p_nob = attach_euclid_lines(cn_phys_maj[base_cols], lines_df, qual_codes=(212, 252), ha_snr_min=3.0, nii_snr_min=3.0, exclude_oids=hab_oids, max_log_nii_ha=None)
        n_nob = attach_euclid_lines(cn_null_maj[base_cols], lines_df, qual_codes=(212, 252), ha_snr_min=3.0, nii_snr_min=3.0, exclude_oids=hab_oids, max_log_nii_ha=None)
        p_noagn = attach_euclid_lines(cn_phys_maj[base_cols], lines_df, qual_codes=(212, 252), ha_snr_min=3.0, nii_snr_min=3.0, exclude_oids=hab_oids, max_log_nii_ha=0.076)
        n_noagn = attach_euclid_lines(cn_null_maj[base_cols], lines_df, qual_codes=(212, 252), ha_snr_min=3.0, nii_snr_min=3.0, exclude_oids=hab_oids, max_log_nii_ha=0.076)
        audits["agn_and_high_n2_excluded"] = {
            "ha_broad_only_nii_ha_12_25_cw": diff_stats(p_nob[p_nob["rp_kpc"] < 25], p_nob[p_nob["rp_kpc"] >= 175], "d_log_nii_ha", 400, 260),
            "ha_broad_only_nii_ha_12_25_pn": diff_stats(p_nob[p_nob["rp_kpc"] < 25], n_nob[n_nob["rp_kpc"] < 25], "d_log_nii_ha", 400, 261),
            "d_nii_ha_12_25_cw": diff_stats(p_noagn[p_noagn["rp_kpc"] < 25], p_noagn[p_noagn["rp_kpc"] >= 175], "d_log_nii_ha", 400, 260),
            "d_nii_ha_12_25_pn": diff_stats(p_noagn[p_noagn["rp_kpc"] < 25], n_noagn[n_noagn["rp_kpc"] < 25], "d_log_nii_ha", 400, 261),
            "d_ha_lum_12_25_cw": diff_stats(p_noagn[p_noagn["rp_kpc"] < 25], p_noagn[p_noagn["rp_kpc"] >= 175], "d_log_ha_lum", 400, 262),
        }

        # (v) Direct-Integration (DI) Halpha luminosity check
        audits["nisp_direct_integration_ha_lum"] = {
            "d_ha_lum_di_12_25_pn": diff_stats(c12, cn_null_maj[cn_null_maj["rp_kpc"] < 25], "d_log_ha_lum_di", 400, 265),
            "d_ha_lum_di_12_25_cw": diff_stats(c12, w280, "d_log_ha_lum_di", 400, 266),
        }

        q212_nh = audits["nisp_rgs_qual212_only"]["d_nii_ha_12_25_cw"]
        hi_nh = audits["high_snr_rgs_lines"]["ha8_nii5_nii_ha_12_25_cw"]
        zlo_nh = audits["grism_transition_z1p08_split"]["z_lt_1p08_nii_ha_12_50_cw"]
        zhi_nh = audits["grism_transition_z1p08_split"]["z_ge_1p08_nii_ha_12_50_cw"]
        na_nh = audits["agn_and_high_n2_excluded"]["d_nii_ha_12_25_cw"]
        di_hl = audits["nisp_direct_integration_ha_lum"]["d_ha_lum_di_12_25_cw"]
        print(f"  NISP RGS qual==212 only: N2(12-25-W)={q212_nh['diff']:+.4f} ({q212_nh['z']:+.1f}σ, N={q212_nh['n_phys']})", flush=True)
        print(f"  NISP High-SNR (Ha>=8, NII>=5, 212/252): N2(12-25-W)={hi_nh['diff']:+.4f} ({hi_nh['z']:+.1f}σ, N={hi_nh['n_phys']})", flush=True)
        print(f"  NISP z<1.08 vs z>=1.08 N2(12-50-W): {zlo_nh['diff']:+.4f} ({zlo_nh['z']:+.1f}σ) vs {zhi_nh['diff']:+.4f} ({zhi_nh['z']:+.1f}σ)", flush=True)
        print(f"  NISP AGN & N2>-0.3 excluded: N2(12-25-W)={na_nh['diff']:+.4f} ({na_nh['z']:+.1f}σ)", flush=True)
        print(f"  NISP Direct-Integration L(Ha) (12-25-W): {di_hl['diff']:+.4f} ({di_hl['z']:+.1f}σ, N={di_hl['n_phys']})", flush=True)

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
