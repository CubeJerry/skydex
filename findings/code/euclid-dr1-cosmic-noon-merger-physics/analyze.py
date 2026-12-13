#!/usr/bin/env python3
"""
Single-source-of-truth analysis script for:
  "Damped Merger Starbursts Despite Violent Tidal Distortion at Cosmic Noon:
   3D Spectroscopic Close Galaxy Pairs Across 1.06 Million Euclid DR1 Galaxies
   and the SDSS DR18 Low-Redshift Benchmark"
  (Skydex ID: euclid-dr1-cosmic-noon-merger-physics)

Implements:
  1. 3D spectroscopic pair identification across EDFN, EDFS, EDFF (Euclid DR1,
     N = 1,065,438) and NGC (SDSS DR18, N = 155,275) with strict angular-separation
     safety floor (theta >= 2.0" in Euclid, >12.5 VIS PSF FWHMs; >= 5.0" in SDSS).
  2. Unbiased K=10 exact (field, z, logM) matched Star-Forming Main-Sequence (SFMS)
     isolated twin-control offsets (mean-vs-mean eliminating skewness bias, plus
     robust median-vs-median cross-check) for physical pairs (|dv| < 500 km/s) and
     physically-isolated velocity-offset nulls (3,000 <= |dv| < 15,000 km/s at
     identical angular separation theta).
  3. Independent direct NISP slitless spectroscopic verification (rest-frame Halpha
     equivalent width EW(Halpha), Halpha luminosity L(Halpha), and [NII]/Halpha
     metallicity/ionization ratio) on the exact same pairs, nulls, and matched twins.
  4. Unbinned Gaussian MLE exponential-decay fits, 2D physical-vs-angular (r_p vs
     theta) decoupling, virial |dv| velocity turn-off curve (0 to 15,000 km/s),
     pair position-angle isotropy audit, 3-hemisphere independent replication
     (EDFN vs EDFS vs EDFF), strict |phz-z|/(1+z) < 0.05 & (z, logM, n_ser)
     morphology-matched control audits, mass-ratio & stellar-mass scaling,
     unrestricted all-galaxy sensitivity check, and 10-Gyr cosmic evolution
     (z = 0.08 -> 0.65 -> 1.10 -> 1.55) anchored directly to SDSS DR18.
  5. Pair-clustered bootstrap (500 iterations) standard errors and 95% CIs.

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
THETA_MIN_EUCLID = 2.0        # > 12.5 Euclid VIS PSF FWHMs (0.16")
THETA_MIN_SDSS = 5.0          # Clean resolved separation in SDSS
DV_PHYS_MAX = 500.0           # km/s, primary physical pair window
DV_ISO_EXCLUSION = 1500.0     # km/s, exclusion window for isolated controls & null hosts
DV_NULL_LO = 3000.0           # km/s, velocity-offset null lower bound
DV_NULL_HI = 15000.0          # km/s, velocity-offset null upper bound
RP_ISO_EXCLUSION = 300.0      # kpc, isolation radius
DMASS_MAJOR_MAX = 0.60206     # 1:4 mass ratio (log10(4) = 0.602)
DMASS_MINOR_MAX = 1.0         # 1:10 mass ratio
K_CTRL = 10                   # matched isolated twins per galaxy

# Star-Forming Main-Sequence (SFMS) log(sSFR/yr^-1) thresholds by epoch
SF_CUT_SDSS = -10.8           # z = 0.03-0.12 (~51% of mass-selected SDSS)
SF_CUT_EUCLID_IZ = -10.3      # z = 0.30-0.85
SF_CUT_EUCLID_CN = -10.0      # z = 0.85-1.85 (~93% of Euclid Cosmic Noon)

RP_BINS = [(12.0, 25.0), (25.0, 50.0), (50.0, 100.0), (100.0, 175.0), (175.0, 280.0)]
DV_BINS = [(0.0, 100.0), (100.0, 250.0), (250.0, 500.0), (500.0, 1000.0), (1000.0, 2500.0), (3000.0, 15000.0)]


def build_da_interp() -> tuple[np.ndarray, np.ndarray]:
    """Flat LCDM (H0=70, Om=0.3, OL=0.7) angular-diameter scale in kpc/arcsec."""
    z_grid = np.linspace(0.0, 2.5, 5001)
    hz = 70.0 * np.sqrt(0.3 * (1.0 + z_grid) ** 3 + 0.7)
    dc_mpc = np.cumsum(np.r_[0.0, 0.5 * (C_KMS / hz[:-1] + C_KMS / hz[1:]) * np.diff(z_grid)])
    da_kpc_per_as = (dc_mpc / (1.0 + z_grid)) * 1000.0 / 206264.806247
    return z_grid, da_kpc_per_as


Z_GRID, DA_GRID = build_da_interp()


def da_kpc_per_arcsec(z: np.ndarray) -> np.ndarray:
    return np.interp(z, Z_GRID, DA_GRID)


def safe_nanmean(arr: np.ndarray, axis: int = 1) -> np.ndarray:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return np.nanmean(arr, axis=axis)


def safe_nanmedian(arr: np.ndarray, axis: int = 1) -> np.ndarray:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return np.nanmedian(arr, axis=axis)


def clustered_bootstrap_ci(
    vals: np.ndarray,
    cluster_ids: np.ndarray,
    stat: str = "mean",
    n_boot: int = 500,
    seed: int = 42,
) -> dict[str, Any]:
    """Pair-clustered bootstrap mean/median, SE, and 95% CI."""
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
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    For one contiguous sky field:
      - Use ALL galaxies to define strict physical isolation (no neighbor within
        300 kpc, |dv|<1500 km/s, |dlogM|<=1.0, and no projected blend within 8" [Euclid] / 20" [SDSS]).
      - When sf_only=True, restrict pair galaxies AND the isolated twin-control pool to
        Star-Forming Main-Sequence (SFMS) galaxies using epoch-matched sSFR cuts.
      - Match every physical-pair, velocity-profile, and velocity-offset-null galaxy
        to K=10 isolated twins in (z, logM) [or (z, logM, log10 n_ser) when match_nser=True].
      - Compute UNBIASED mean-vs-mean offsets (val - mean(twins)) and median-vs-median offsets.
    """
    df = df.reset_index(drop=True).copy()
    if "ssfr" not in df.columns:
        df["ssfr"] = df["log_sfr"] - df["logm"]
    if (not is_sdss) and (dphz_max is not None):
        dphz = np.abs(df["phz_median"].values - df["z"].values) / (1.0 + df["z"].values)
        df = df[dphz < dphz_max].reset_index(drop=True)

    z = df["z"].values.astype(float)
    ra = df["ra"].values.astype(float)
    dec = df["dec"].values.astype(float)
    logm = df["logm"].values.astype(float)
    ssfr = df["ssfr"].values.astype(float)
    da = da_kpc_per_arcsec(z)

    theta_min = THETA_MIN_SDSS if is_sdss else THETA_MIN_EUCLID

    # Epoch-matched Star-Forming Main-Sequence mask
    if is_sdss:
        is_sf = ssfr > SF_CUT_SDSS
    else:
        is_sf = np.where(z >= 0.85, ssfr > SF_CUT_EUCLID_CN, ssfr > SF_CUT_EUCLID_IZ)

    # Exact 3D unit-sphere chord KDTree
    ra_r, dec_r = np.deg2rad(ra), np.deg2rad(dec)
    xyz = np.column_stack([np.cos(dec_r) * np.cos(ra_r), np.cos(dec_r) * np.sin(ra_r), np.sin(dec_r)])
    tree = cKDTree(xyz)

    max_theta_as = 310.0 / float(np.min(da))
    max_chord = 2.0 * math.sin(0.5 * math.radians(max_theta_as / 3600.0))
    pairs = tree.query_pairs(r=max_chord, output_type="ndarray")
    if len(pairs) == 0:
        return pd.DataFrame(), pd.DataFrame(), pd.DataFrame()

    i = pairs[:, 0]
    j = pairs[:, 1]
    cos_d = np.cos(0.5 * (dec_r[i] + dec_r[j]))
    dra_as = (ra[j] - ra[i]) * cos_d * 3600.0
    ddec_as = (dec[j] - dec[i]) * 3600.0
    sep_as = np.hypot(dra_as, ddec_as)
    pa_deg = np.rad2deg(np.arctan2(dra_as, ddec_as)) % 180.0
    z_mean = 0.5 * (z[i] + z[j])
    dv = C_KMS * np.abs(z[j] - z[i]) / (1.0 + z_mean)
    rp_i = sep_as * da[i]
    rp_j = sep_as * da[j]
    rp_mid = sep_as * 0.5 * (da[i] + da[j])
    dmass = np.abs(logm[j] - logm[i])

    # Strict isolation mask computed using ALL galaxies (SF + quiescent)
    has_phys_nbr = np.zeros(len(df), dtype=bool)
    m_iso_phys = (dv < DV_ISO_EXCLUSION) & (rp_mid < RP_ISO_EXCLUSION) & (dmass <= DMASS_MINOR_MAX)
    has_phys_nbr[i[m_iso_phys]] = True
    has_phys_nbr[j[m_iso_phys]] = True

    has_phys500_maj = np.zeros(len(df), dtype=bool)
    m_p500 = (dv < DV_PHYS_MAX) & (rp_mid < 280.0) & (dmass <= DMASS_MAJOR_MAX)
    has_phys500_maj[i[m_p500]] = True
    has_phys500_maj[j[m_p500]] = True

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
    rp_d = np.concatenate([rp_i, rp_j])
    rp_m_d = np.concatenate([rp_mid, rp_mid])
    dm_d = np.concatenate([dmass, dmass])
    pair_uid_base = np.arange(len(pairs), dtype=np.int64)
    puid_d = np.concatenate([pair_uid_base, pair_uid_base])

    sf_edge = is_sf[ii] if sf_only else np.ones(len(ii), dtype=bool)
    if match_nser and "n_ser" in df.columns:
        sf_edge = sf_edge & np.isfinite(df["n_ser"].values[ii]) & (df["n_ser"].values[ii] > 0.05)

    def build_nearest(edge_mask: np.ndarray, r_arr_full: np.ndarray, sample_tag: str) -> pd.DataFrame:
        idx_e = np.where(edge_mask)[0]
        if len(idx_e) == 0:
            return pd.DataFrame()
        g_arr = ii[idx_e]
        r_arr = r_arr_full[idx_e]
        order = np.lexsort((r_arr, g_arr))
        g_s = g_arr[order]
        first = np.r_[True, g_s[1:] != g_s[:-1]]
        pick = idx_e[order[first]]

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
        out["nbr_logm"] = logm[n_idx]
        out["sep_as"] = sep_d[pick]
        out["pa_deg"] = pa_d[pick]
        out["rp_kpc"] = r_arr_full[pick]
        out["dv_kms"] = dv_d[pick]
        out["dlogm"] = dm_d[pick]
        out["is_major"] = dm_d[pick] <= DMASS_MAJOR_MAX
        tag_mid = "_null_" if sample_tag == "vel_null" else "_"
        out["pair_uid"] = field_name + tag_mid + puid_d[pick].astype(str)
        return out

    # A. Primary physical pairs (|dv| < 500, r_p in [12, 280), theta >= theta_min, |dlogM| <= 1.0)
    m_phys = (dv_d < DV_PHYS_MAX) & (rp_m_d >= 12.0) & (rp_m_d < 280.0) & (sep_d >= theta_min) & (dm_d <= DMASS_MINOR_MAX) & sf_edge
    phys_df = build_nearest(m_phys, rp_m_d, "physical")

    # B. Virial velocity profile sample: close major pairs (r_p in [12, 50) kpc, |dv| < 15,000)
    #    For |dv| >= 500 km/s, exclude galaxies that also have a true |dv|<500 major neighbor
    m_vel = (
        (rp_m_d >= 12.0)
        & (rp_m_d < 50.0)
        & (sep_d >= theta_min)
        & (dm_d <= DMASS_MAJOR_MAX)
        & (dv_d < DV_NULL_HI)
        & sf_edge
        & ((dv_d < DV_PHYS_MAX) | (~has_phys500_maj[ii]))
    )
    vel_df = build_nearest(m_vel, rp_m_d, "vel_profile")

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
    null_df = build_nearest(m_null, rp_d, "vel_null")

    morph_cols = [c for c in ["asymmetry", "gini", "moment_20", "concentration", "smoothness", "n_ser", "q_vis", "r_vis"] if c in df.columns]
    track_cols = ["ssfr", "log_sfr"] + morph_cols

    def attach_controls(sub: pd.DataFrame) -> pd.DataFrame:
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

        for col in track_cols:
            arr = df[col].values.astype(float)
            ctrl_vals = arr[c_global]
            ctrl_mean = safe_nanmean(ctrl_vals, axis=1)
            ctrl_med = safe_nanmedian(ctrl_vals, axis=1)
            sub[f"ctrl_{col}"] = ctrl_mean
            sub[f"d_{col}"] = sub[col].values.astype(float) - ctrl_mean
            sub[f"d_{col}_med"] = sub[col].values.astype(float) - ctrl_med

        # Starburst excess (>3x = +0.477 dex above matched twin mean sSFR)
        sub["is_sb3x"] = (sub["d_ssfr"] > 0.477121).astype(float)
        ctrl_sb3x = safe_nanmean(((ssfr[c_global] - sub["ctrl_ssfr"].values[:, None]) > 0.477121).astype(float), axis=1)
        sub["d_sb3x"] = sub["is_sb3x"] - ctrl_sb3x

        # SDSS direct spectroscopic Halpha EW, Halpha luminosity & BPT AGN if present
        if is_sdss and "h_alpha_eqw" in df.columns:
            # In SDSS galSpecLine, emission Halpha EW is negative -> flip sign & convert to rest frame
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

    return attach_controls(phys_df), attach_controls(vel_df), attach_controls(null_df)


def attach_euclid_lines(df: pd.DataFrame, lines_df: pd.DataFrame) -> pd.DataFrame:
    """
    Attach direct NISP Halpha rest-frame EW, Halpha luminosity, and [NII]/Halpha
    ratio using the verified Euclid DR1 sign convention (spe_line_ew_gf < 0 for
    emission; -99.0 sentinel excluded; SNR >= 3.0 and flux > 0).
    """
    if len(lines_df) == 0 or len(df) == 0:
        return df
    df = df.copy()
    ld = lines_df[(lines_df["spe_line_snr_gf"] >= 3.0) & (lines_df["spe_line_flux_gf"] > 0)].copy()
    ld = ld.sort_values("spe_line_snr_gf", ascending=False).drop_duplicates(["object_id", "spe_line_name"])

    def line_map(name: str, col: str) -> dict[int, float]:
        sub = ld[ld["spe_line_name"] == name]
        return dict(zip(sub["object_id"].astype(np.int64), sub[col].astype(float)))

    ha_ew_raw = line_map("Halpha", "spe_line_ew_gf")
    ha_lum = line_map("Halpha", "spe_line_lum_gf")
    ha_flux = line_map("Halpha", "spe_line_flux_gf")
    nii_flux = line_map("NII6585", "spe_line_flux_gf")

    oids = df["object_id"].astype(np.int64).values
    z_arr = df["z"].values.astype(float)
    c0 = df["ctrl_oid_0"].astype(np.int64).values
    c1 = df["ctrl_oid_1"].astype(np.int64).values
    c2 = df["ctrl_oid_2"].astype(np.int64).values

    def map_ha_ew_rest(arr: np.ndarray, z_ref: np.ndarray) -> np.ndarray:
        out = np.full(len(arr), np.nan)
        for k, oid in enumerate(arr):
            v = ha_ew_raw.get(int(oid), np.nan)
            # Verified Euclid DR1 convention: emission EW is NEGATIVE; -99 is sentinel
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
                out[k] = math.log10(a / b)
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

    df["log_nii_ha"] = map_ratio(nii_flux, ha_flux, oids)
    c_nh = np.column_stack([map_ratio(nii_flux, ha_flux, c0), map_ratio(nii_flux, ha_flux, c1), map_ratio(nii_flux, ha_flux, c2)])
    df["ctrl_log_nii_ha"] = safe_nanmean(c_nh, axis=1)
    df["d_log_nii_ha"] = df["log_nii_ha"] - df["ctrl_log_nii_ha"]
    return df


def fit_exponential_profile(rp: np.ndarray, y: np.ndarray) -> dict[str, Any]:
    """Unbinned Gaussian MLE of y(r_p) = A0 * exp(-r_p / r0) + c0 vs. constant null and zero null."""
    ok = np.isfinite(rp) & np.isfinite(y)
    r = rp[ok]
    yv = y[ok]
    n = len(r)
    if n < 30:
        return {"n": int(n)}

    c_null = float(np.mean(yv))
    rss_null = float(np.sum((yv - c_null) ** 2))

    def neg2ll(params):
        a0, log_r0, c0 = params
        r0 = math.exp(log_r0)
        pred = a0 * np.exp(-r / r0) + c0
        rss = float(np.sum((yv - pred) ** 2))
        return n * math.log(max(rss / n, 1e-18))

    best = None
    for a_init in [0.03, 0.08, 0.20, -0.02]:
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
    rss_exp = float(np.sum((yv - (a0 * np.exp(-r / r0) + c0)) ** 2))
    d2lnl = float(n * math.log(rss_null / max(rss_exp, 1e-18)))
    pval = float(chi2.sf(max(d2lnl, 0.0), df=2))
    rss_zero = float(np.sum(yv ** 2))
    d2lnl_zero = float(n * math.log(rss_zero / max(rss_exp, 1e-18)))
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


def ols_2d_decoupling(rp: np.ndarray, theta: np.ndarray, y: np.ndarray) -> dict[str, Any]:
    """2D linear regression y = b0 + b_phys * log10(r_p/kpc) + b_ang * log10(theta/arcsec)."""
    ok = np.isfinite(rp) & np.isfinite(theta) & np.isfinite(y) & (rp > 0) & (theta > 0)
    x1 = np.log10(rp[ok])
    x2 = np.log10(theta[ok])
    yv = y[ok]
    n = len(yv)
    if n < 30:
        return {"n": int(n)}
    X = np.column_stack([np.ones(n), x1, x2])
    beta, _, _, _ = np.linalg.lstsq(X, yv, rcond=None)
    resid = yv - X @ beta
    s2 = float(np.sum(resid ** 2) / (n - 3))
    cov = s2 * np.linalg.inv(X.T @ X)
    se = np.sqrt(np.diag(cov))
    return {
        "n": int(n),
        "b0": round(float(beta[0]), 5),
        "b_phys": round(float(beta[1]), 5),
        "se_phys": round(float(se[1]), 5),
        "z_phys": round(float(beta[1] / se[1]), 2),
        "b_ang": round(float(beta[2]), 5),
        "se_ang": round(float(se[2]), 5),
        "z_ang": round(float(beta[2] / se[2]), 2),
    }


def ols_3d_decoupling(rp: np.ndarray, theta: np.ndarray, z: np.ndarray, y: np.ndarray) -> dict[str, Any]:
    """3D linear regression y = b0 + b_phys * log10(r_p/kpc) + b_ang * log10(theta/arcsec) + b_z * z."""
    ok = np.isfinite(rp) & np.isfinite(theta) & np.isfinite(z) & np.isfinite(y) & (rp > 0) & (theta > 0)
    n = int(ok.sum())
    if n < 30:
        return {"n": n}
    X = np.column_stack([np.ones(n), np.log10(rp[ok]), np.log10(theta[ok]), z[ok]])
    yv = y[ok]
    beta, _, _, _ = np.linalg.lstsq(X, yv, rcond=None)
    resid = yv - X @ beta
    s2 = float(np.sum(resid ** 2) / (n - 4))
    cov = s2 * np.linalg.inv(X.T @ X)
    se = np.sqrt(np.diag(cov))
    return {
        "n": n,
        "b0": round(float(beta[0]), 5),
        "b_phys": round(float(beta[1]), 5),
        "se_phys": round(float(se[1]), 5),
        "z_phys": round(float(beta[1] / se[1]), 2),
        "b_ang": round(float(beta[2]), 5),
        "se_ang": round(float(se[2]), 5),
        "z_ang": round(float(beta[2] / se[2]), 2),
        "b_z": round(float(beta[3]), 5),
        "se_z": round(float(se[3]), 5),
        "z_z": round(float(beta[3] / se[3]), 2),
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
            "n_null": int(len(sn)),
            "z_med": round(float(sp["z"].median()), 3) if len(sp) else None,
            "logm_med": round(float(sp["logm"].median()), 3) if len(sp) else None,
            "ctrl_dm_med": round(float(sp["ctrl_dm_med"].median()), 4) if len(sp) else None,
            "ctrl_dz_med": round(float(sp["ctrl_dz_med"].median()), 4) if len(sp) else None,
        }
        for col in cols:
            if col not in phys.columns:
                continue
            bp = clustered_bootstrap_ci(sp[col].values, sp["pair_uid"].values, stat="mean", n_boot=500, seed=42)
            bn = clustered_bootstrap_ci(sn[col].values, sn["pair_uid"].values, stat="mean", n_boot=500, seed=43)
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
    bp = clustered_bootstrap_ci(sp[col].values, sp["pair_uid"].values, stat="mean", n_boot=n_boot, seed=seed)
    bn = clustered_bootstrap_ci(sn[col].values, sn["pair_uid"].values, stat="mean", n_boot=n_boot, seed=seed + 1)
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
        "n_null": bn["n"],
    }


def run_full_analysis(cache_dir: pathlib.Path, export_lines_only: bool = False) -> None:
    print("=== LOADING UNTRUNCATED EUCLID DR1 (1.065M) & SDSS DR18 (155K) CATALOGS ===", flush=True)
    eu_fields = {}
    for fname in ["EDFN", "EDFS", "EDFF"]:
        p = cache_dir / f"euclid_{fname.lower()}.csv.gz"
        if not p.exists():
            raise FileNotFoundError(f"Missing {p}; run fetch_catalogs.py first.")
        eu_fields[fname] = pd.read_csv(p)
        print(f"  Loaded {fname}: {len(eu_fields[fname]):,} galaxies", flush=True)

    sdss_df = pd.read_csv(cache_dir / "sdss_dr18_ngc.csv.gz")
    print(f"  Loaded SDSS DR18 NGC: {len(sdss_df):,} galaxies", flush=True)

    # Primary SFMS-matched pipeline across all 3 Euclid Deep Fields
    phys_l, vel_l, null_l = [], [], []
    for fname, df_f in eu_fields.items():
        pf, vf, nf = extract_field_pairs_and_controls(df_f, fname, is_sdss=False, sf_only=True)
        print(f"  [{fname} SFMS] phys={len(pf):,}, vel={len(vf):,}, null={len(nf):,}", flush=True)
        phys_l.append(pf)
        vel_l.append(vf)
        null_l.append(nf)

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
        # Deterministic stratified spectroscopic sample across all 5 r_p bins inside NISP Halpha window (0.90 <= z <= 1.80)
        # 100% of ultra-close [12, 25) kpc pairs + seeded high-N samples across [25, 280) kpc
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
        target_ids = pd.unique(
            np.concatenate([
                sp_all["object_id"].values,
                sp_all["ctrl_oid_0"].values,
                sp_all["ctrl_oid_1"].values,
                sp_all["ctrl_oid_2"].values,
                sn_all["object_id"].values,
                sn_all["ctrl_oid_0"].values,
                sn_all["ctrl_oid_1"].values,
                sn_all["ctrl_oid_2"].values,
            ])
        )
        out_ids = cache_dir / "line_target_ids.csv"
        pd.DataFrame({"object_id": target_ids}).to_csv(out_ids, index=False)
        print(f"Exported {len(target_ids):,} deterministic unique target IDs (100% of 12-25 kpc + stratified 25-280 kpc) to {out_ids}", flush=True)
        return

    # Attach direct NISP emission lines if downloaded
    lines_path = cache_dir / "euclid_lines_target.csv.gz"
    has_lines = lines_path.exists()
    if has_lines:
        lines_df = pd.read_csv(lines_path)
        print(f"Loaded direct NISP emission lines: {len(lines_df):,} measurements", flush=True)
        cn_phys_maj = attach_euclid_lines(cn_phys_maj, lines_df)
        cn_null_maj = attach_euclid_lines(cn_null_maj, lines_df)
    else:
        print("Note: euclid_lines_target.csv.gz not present; skipping direct NISP line columns.", flush=True)

    # SDSS DR18 NGC low-z SFMS-matched benchmark (identical pipeline!)
    sdss_phys, sdss_vel, sdss_null = extract_field_pairs_and_controls(sdss_df, "SDSS_NGC", is_sdss=True, sf_only=True)
    sdss_phys_maj = sdss_phys[sdss_phys["is_major"]].copy()
    sdss_null_maj = sdss_null[sdss_null["is_major"]].copy()
    print(f"  [SDSS_NGC SFMS] phys_maj={len(sdss_phys_maj):,}, null_maj={len(sdss_null_maj):,}", flush=True)

    eu_cols = ["d_ssfr", "d_asymmetry", "d_gini", "d_moment_20", "d_concentration", "d_n_ser", "d_r_vis", "d_sb3x"]
    if has_lines:
        eu_cols += ["d_log_ha_ew", "d_log_ha_lum", "d_log_nii_ha"]

    results: dict[str, Any] = {
        "meta": {
            "euclid_total_galaxies": int(sum(len(d) for d in eu_fields.values())),
            "euclid_by_field": {k: int(len(v)) for k, v in eu_fields.items()},
            "euclid_cosmic_noon_galaxies": int(sum(int((v["z"] >= 0.85).sum()) for v in eu_fields.values())),
            "euclid_interm_z_galaxies": int(sum(int((v["z"] < 0.85).sum()) for v in eu_fields.values())),
            "sdss_total_galaxies": int(len(sdss_df)),
            "cn_sf_major_phys_galaxies": int(len(cn_phys_maj)),
            "cn_sf_major_phys_unique_pairs": int(cn_phys_maj["pair_uid"].nunique()),
            "cn_sf_major_null_galaxies": int(len(cn_null_maj)),
            "iz_sf_major_phys_galaxies": int(len(iz_phys_maj)),
            "sdss_sf_major_phys_galaxies": int(len(sdss_phys_maj)),
            "sdss_sf_major_null_galaxies": int(len(sdss_null_maj)),
            "theta_min_euclid_arcsec": THETA_MIN_EUCLID,
            "theta_min_sdss_arcsec": THETA_MIN_SDSS,
            "dv_phys_max_kms": DV_PHYS_MAX,
            "dv_null_kms": [DV_NULL_LO, DV_NULL_HI],
            "sf_cuts_log_ssfr": {"sdss": SF_CUT_SDSS, "euclid_iz": SF_CUT_EUCLID_IZ, "euclid_cn": SF_CUT_EUCLID_CN},
        }
    }

    # 1. Cosmic-Noon SFMS Major-Pair r_p Profile
    print("\n=== 1. COSMIC-NOON (0.85 <= z <= 1.85) SFMS MAJOR PAIRS vs VELOCITY-OFFSET NULL ===", flush=True)
    results["cosmic_noon_rp_profile"] = summarize_rp_bins(cn_phys_maj, cn_null_maj, eu_cols)
    for row in results["cosmic_noon_rp_profile"]:
        s = row["d_ssfr"]
        a = row["d_asymmetry"]
        he = row.get("d_log_ha_ew")
        nh = row.get("d_log_nii_ha")
        msg = (
            f"  [{row['rp_lo']:3.0f},{row['rp_hi']:3.0f}) N={row['n_phys']:5d}v{row['n_null']:6d} | "
            f"sSFR p={s['phys_mean']:+.4f} n={s['null_mean']:+.4f} Δ={s['diff_phys_minus_null']:+.4f} ({s['diff_z']:+.1f}σ) | "
            f"Asym p={a['phys_mean']:+.4f} n={a['null_mean']:+.4f} Δ={a['diff_phys_minus_null']:+.4f} ({a['diff_z']:+.1f}σ)"
        )
        if he and he["diff_phys_minus_null"] is not None:
            msg += f" | HaEW(N={he['phys_n']}) Δ={he['diff_phys_minus_null']:+.4f} ({he['diff_z']:+.1f}σ)"
        if nh and nh["diff_phys_minus_null"] is not None:
            msg += f" | [NII]/Ha Δ={nh['diff_phys_minus_null']:+.4f} ({nh['diff_z']:+.1f}σ)"
        print(msg, flush=True)

    # Close-minus-Wide self-referenced excess (removes any 2-halo environment offset!)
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
        results["cosmic_noon_close_minus_wide"]["nii_ha_12_25_minus_175_280"] = diff_stats(c12, w280, "d_log_nii_ha", seed=108)

    # 2. Unbinned Exponential Decay MLE Fits
    print("\n=== 2. UNBINNED MLE EXPONENTIAL DECAY FITS ===", flush=True)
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
        results["mle_fits"]["cn_d_ha_ew_phys"] = fit_exponential_profile(cn_phys_maj["rp_kpc"].values, cn_phys_maj["d_log_ha_ew"].values)
        results["mle_fits"]["cn_d_ha_ew_null"] = fit_exponential_profile(cn_null_maj["rp_kpc"].values, cn_null_maj["d_log_ha_ew"].values)
        results["mle_fits"]["cn_d_ha_lum_phys"] = fit_exponential_profile(cn_phys_maj["rp_kpc"].values, cn_phys_maj["d_log_ha_lum"].values)
        results["mle_fits"]["cn_d_ha_lum_null"] = fit_exponential_profile(cn_null_maj["rp_kpc"].values, cn_null_maj["d_log_ha_lum"].values)
        results["mle_fits"]["cn_d_nii_ha_phys"] = fit_exponential_profile(cn_phys_maj["rp_kpc"].values, cn_phys_maj["d_log_nii_ha"].values)
        results["mle_fits"]["cn_d_nii_ha_null"] = fit_exponential_profile(cn_null_maj["rp_kpc"].values, cn_null_maj["d_log_nii_ha"].values)
    for k, v in results["mle_fits"].items():
        print(f"  {k:22s}: A0={v.get('A0')} r0={v.get('r0_kpc')}kpc c0={v.get('c0')} | d2lnL_const={v.get('d2lnL_vs_const')} (p={v.get('p_vs_const'):.2e}) | d2lnL_zero={v.get('d2lnL_vs_zero')}", flush=True)

    # 3. 2D & 3D (z-controlled) Physical (r_p) vs Angular (theta) Decoupling across full Euclid z=[0.30, 1.85]
    print("\n=== 3. 2D & 3D PHYSICAL r_p vs ANGULAR theta DECOUPLING (z=0.30-1.85) ===", flush=True)
    all_eu_maj = eu_phys[eu_phys["is_major"]].copy()
    all_eu_null_maj = eu_null[eu_null["is_major"]].copy()
    results["decoupling_2d"] = {
        "d_ssfr_phys": ols_2d_decoupling(all_eu_maj["rp_kpc"].values, all_eu_maj["sep_as"].values, all_eu_maj["d_ssfr"].values),
        "d_ssfr_null": ols_2d_decoupling(all_eu_null_maj["rp_kpc"].values, all_eu_null_maj["sep_as"].values, all_eu_null_maj["d_ssfr"].values),
        "d_asymmetry_phys": ols_2d_decoupling(all_eu_maj["rp_kpc"].values, all_eu_maj["sep_as"].values, all_eu_maj["d_asymmetry"].values),
        "d_asymmetry_null": ols_2d_decoupling(all_eu_null_maj["rp_kpc"].values, all_eu_null_maj["sep_as"].values, all_eu_null_maj["d_asymmetry"].values),
    }
    results["decoupling_3d_zctrl"] = {
        "d_ssfr_phys": ols_3d_decoupling(all_eu_maj["rp_kpc"].values, all_eu_maj["sep_as"].values, all_eu_maj["z"].values, all_eu_maj["d_ssfr"].values),
        "d_ssfr_null": ols_3d_decoupling(all_eu_null_maj["rp_kpc"].values, all_eu_null_maj["sep_as"].values, all_eu_null_maj["z"].values, all_eu_null_maj["d_ssfr"].values),
        "d_asymmetry_phys": ols_3d_decoupling(all_eu_maj["rp_kpc"].values, all_eu_maj["sep_as"].values, all_eu_maj["z"].values, all_eu_maj["d_asymmetry"].values),
    }
    for k, v in results["decoupling_3d_zctrl"].items():
        print(f"  3D {k:18s}: b_phys={v.get('b_phys')} ({v.get('z_phys')}σ) vs b_ang={v.get('b_ang')} ({v.get('z_ang')}σ) vs b_z={v.get('b_z')} ({v.get('z_z')}σ)", flush=True)

    # 4. Virial Velocity Profile |dv| at close separation r_p in [12, 50) kpc
    print("\n=== 4. VIRIAL VELOCITY PROFILE |dv| AT r_p in [12, 50) kpc (COSMIC NOON SFMS) ===", flush=True)
    cn_vel = eu_vel[eu_vel["z"] >= 0.85].copy()
    vel_rows = []
    for v0, v1 in DV_BINS:
        sv = cn_vel[(cn_vel["dv_kms"] >= v0) & (cn_vel["dv_kms"] < v1)]
        bs = clustered_bootstrap_ci(sv["d_ssfr"].values, sv["pair_uid"].values, n_boot=500, seed=50)
        ba = clustered_bootstrap_ci(sv["d_asymmetry"].values, sv["pair_uid"].values, n_boot=500, seed=51)
        row = {
            "dv_lo": v0,
            "dv_hi": v1,
            "dv_med": round(float(sv["dv_kms"].median()), 1) if len(sv) else None,
            "n": int(len(sv)),
            "d_ssfr_mean": round(bs["est"], 5) if np.isfinite(bs["est"]) else None,
            "d_ssfr_se": round(bs["se"], 5) if np.isfinite(bs["se"]) else None,
            "d_ssfr_z": round(bs["est"] / bs["se"], 2) if (np.isfinite(bs["se"]) and bs["se"] > 0) else None,
            "d_asym_mean": round(ba["est"], 5) if np.isfinite(ba["est"]) else None,
            "d_asym_se": round(ba["se"], 5) if np.isfinite(ba["se"]) else None,
            "d_asym_z": round(ba["est"] / ba["se"], 2) if (np.isfinite(ba["se"]) and ba["se"] > 0) else None,
        }
        vel_rows.append(row)
        print(f"  |dv| [{v0:5.0f},{v1:5.0f}) N={row['n']:5d} | d_sSFR={row['d_ssfr_mean']:+.4f}±{row['d_ssfr_se']:.4f} ({row['d_ssfr_z']:+.1f}σ) | d_Asym={row['d_asym_mean']:+.4f}±{row['d_asym_se']:.4f} ({row['d_asym_z']:+.1f}σ)", flush=True)
    results["virial_velocity_profile"] = vel_rows

    # 5. Three Independent Sky Hemispheres (EDFN vs EDFS vs EDFF)
    print("\n=== 5. THREE INDEPENDENT SKY HEMISPHERES (Cosmic Noon SFMS, r_p < 50 kpc) ===", flush=True)
    hemi = {}
    for fname in ["EDFN", "EDFS", "EDFF"]:
        sp = cn_phys_maj[(cn_phys_maj["field"] == fname) & (cn_phys_maj["rp_kpc"] < 50.0)]
        sn = cn_null_maj[(cn_null_maj["field"] == fname) & (cn_null_maj["rp_kpc"] < 50.0)]
        sw = cn_phys_maj[(cn_phys_maj["field"] == fname) & (cn_phys_maj["rp_kpc"] >= 175.0)]
        ds = diff_stats(sp, sn, "d_ssfr", seed=60)
        da_ = diff_stats(sp, sn, "d_asymmetry", seed=62)
        dcw = diff_stats(sp, sw, "d_ssfr", seed=64)
        hemi[fname] = {
            "n_phys": int(len(sp)),
            "n_null": int(len(sn)),
            "d_ssfr": ds,
            "d_ssfr_close_minus_wide": dcw,
            "d_asymmetry": da_,
        }
        print(
            f"  {fname}: N={len(sp):5d} vs {len(sn):4d} | ΔsSFR(p-n)={ds['diff']:+.4f}±{ds['se']:.4f} ({ds['z']:+.1f}σ) | "
            f"ΔsSFR(close-wide)={dcw['diff']:+.4f} ({dcw['z']:+.1f}σ) | ΔAsym={da_['diff']:+.4f}±{da_['se']:.4f} ({da_['z']:+.1f}σ)",
            flush=True,
        )
    results["hemisphere_splits"] = hemi

    # 6. Pair Position-Angle Isotropy & Grism-Axis Immunity Check
    print("\n=== 6. PAIR POSITION-ANGLE ISOTROPY & GRISM-AXIS IMMUNITY (r_p < 50 kpc) ===", flush=True)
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
        pa_quads.append({"pa_range": [p0, p1], "n_phys": int(len(sq_p)), "d_ssfr": ds, "d_asymmetry": da_})
        print(f"  PA [{p0:3d},{p1:3d})° N={len(sq_p):4d} | ΔsSFR={ds['diff']:+.4f}±{ds['se']:.4f} ({ds['z']:+.1f}σ) | ΔAsym={da_['diff']:+.4f}±{da_['se']:.4f} ({da_['z']:+.1f}σ)", flush=True)
    results["pa_isotropy"] = {
        "n_unique_pairs": int(len(close_cn_u)),
        "counts_30deg_bins": [int(x) for x in pa_counts],
        "chi2_uniform_5dof": round(pa_chi2, 2),
        "p_uniform": round(pa_p, 4),
        "quadrant_signals": pa_quads,
    }

    # 7. 10-Gyr Cosmic Evolution (Matched Mass 9.5 <= logM <= 11.0, SFMS-Matched!)
    print("\n=== 7. 10-GYR COSMIC EVOLUTION (SFMS, Matched 9.5 <= logM <= 11.0, Major 1:4) ===", flush=True)
    results["sdss_rp_profile"] = summarize_rp_bins(sdss_phys_maj, sdss_null_maj, ["d_ssfr", "d_log_ha_lum", "d_log_ha_ew", "d_log_nii_ha", "d_bpt_agn", "d_sb3x"])
    results["interm_z_rp_profile"] = summarize_rp_bins(iz_phys_maj, iz_null_maj, ["d_ssfr", "d_asymmetry", "d_sb3x"])

    cosmic_bins = [
        ("SDSS DR18 (z=0.03-0.12)", 0.03, 0.12, sdss_phys_maj, sdss_null_maj),
        ("Euclid DR1 (z=0.30-0.85)", 0.30, 0.85, iz_phys_maj, iz_null_maj),
        ("Euclid DR1 (z=0.85-1.35)", 0.85, 1.35, cn_phys_maj[cn_phys_maj["z"] < 1.35], cn_null_maj[cn_null_maj["z"] < 1.35]),
        ("Euclid DR1 (z=1.35-1.85)", 1.35, 1.85, cn_phys_maj[cn_phys_maj["z"] >= 1.35], cn_null_maj[cn_null_maj["z"] >= 1.35]),
    ]
    evo = []
    for label, z0, z1, sp_all, sn_all in cosmic_bins:
        sp_m = sp_all[sp_all["logm"].between(9.5, 11.0)]
        sn_m = sn_all[sn_all["logm"].between(9.5, 11.0)]
        p25 = sp_m[sp_m["rp_kpc"].between(12, 25, inclusive="left")]
        n25 = sn_m[sn_m["rp_kpc"].between(12, 25, inclusive="left")]
        p50 = sp_m[sp_m["rp_kpc"].between(12, 50, inclusive="left")]
        n50 = sn_m[sn_m["rp_kpc"].between(12, 50, inclusive="left")]
        pw = sp_m[sp_m["rp_kpc"].between(175, 280, inclusive="left")]

        ds25_pn = diff_stats(p25, n25, "d_ssfr", seed=80)
        ds25_cw = diff_stats(p25, pw, "d_ssfr", seed=81)
        ds50_pn = diff_stats(p50, n50, "d_ssfr", seed=82)
        ds50_cw = diff_stats(p50, pw, "d_ssfr", seed=83)
        b_p25 = clustered_bootstrap_ci(p25["d_ssfr"].values, p25["pair_uid"].values, seed=84)
        b_p50 = clustered_bootstrap_ci(p50["d_ssfr"].values, p50["pair_uid"].values, seed=85)
        b_pw = clustered_bootstrap_ci(pw["d_ssfr"].values, pw["pair_uid"].values, seed=86)

        rec: dict[str, Any] = {
            "epoch": label,
            "z_lo": z0,
            "z_hi": z1,
            "z_med": round(float(p50["z"].median()), 3) if len(p50) else None,
            "n_phys_25": int(len(p25)),
            "n_phys_50": int(len(p50)),
            "n_phys_wide": int(len(pw)),
            "d_ssfr_25_phys": round(b_p25["est"], 4),
            "d_ssfr_25_phys_se": round(b_p25["se"], 4),
            "d_ssfr_50_phys": round(b_p50["est"], 4),
            "d_ssfr_50_phys_se": round(b_p50["se"], 4),
            "d_ssfr_wide_phys": round(b_pw["est"], 4),
            "d_ssfr_wide_phys_se": round(b_pw["se"], 4),
            "d_ssfr_25_minus_wide": ds25_cw,
            "d_ssfr_50_minus_wide": ds50_cw,
            "d_ssfr_25_minus_null": ds25_pn,
            "d_ssfr_50_minus_null": ds50_pn,
            "sfr_factor_25_cw": round(10.0 ** ds25_cw["diff"], 3) if ds25_cw["diff"] is not None else None,
            "sfr_factor_50_cw": round(10.0 ** ds50_cw["diff"], 3) if ds50_cw["diff"] is not None else None,
            "sfr_factor_25_phys": round(10.0 ** b_p25["est"], 3) if np.isfinite(b_p25["est"]) else None,
        }
        if "d_asymmetry" in sp_m.columns:
            rec["d_asym_50_minus_null"] = diff_stats(p50, n50, "d_asymmetry", seed=87)
            rec["d_asym_25_minus_null"] = diff_stats(p25, n25, "d_asymmetry", seed=88)
        if "d_log_ha_lum" in sp_m.columns and np.isfinite(p25["d_log_ha_lum"].values).sum() >= 20:
            rec["d_ha_lum_25_minus_wide"] = diff_stats(p25, pw, "d_log_ha_lum", seed=189)
            rec["d_ha_lum_50_minus_wide"] = diff_stats(p50, pw, "d_log_ha_lum", seed=190)
            rec["d_ha_lum_25_minus_null"] = diff_stats(p25, n25, "d_log_ha_lum", seed=191)
            b_hl25 = clustered_bootstrap_ci(p25["d_log_ha_lum"].values, p25["pair_uid"].values, seed=192)
            rec["d_ha_lum_25_phys"] = round(b_hl25["est"], 4)
            rec["d_ha_lum_25_phys_se"] = round(b_hl25["se"], 4)
            rec["ha_lum_factor_25_cw"] = round(10.0 ** rec["d_ha_lum_25_minus_wide"]["diff"], 3) if rec["d_ha_lum_25_minus_wide"]["diff"] is not None else None
        if "d_log_ha_ew" in sp_m.columns and np.isfinite(p25["d_log_ha_ew"].values).sum() >= 20:
            rec["d_ha_ew_25_minus_wide"] = diff_stats(p25, pw, "d_log_ha_ew", seed=89)
            rec["d_ha_ew_50_minus_wide"] = diff_stats(p50, pw, "d_log_ha_ew", seed=90)
            rec["d_ha_ew_25_minus_null"] = diff_stats(p25, n25, "d_log_ha_ew", seed=91)
            rec["d_ha_ew_50_minus_null"] = diff_stats(p50, n50, "d_log_ha_ew", seed=92)
            b_h25 = clustered_bootstrap_ci(p25["d_log_ha_ew"].values, p25["pair_uid"].values, seed=93)
            rec["d_ha_ew_25_phys"] = round(b_h25["est"], 4)
            rec["d_ha_ew_25_phys_se"] = round(b_h25["se"], 4)
            rec["ha_ew_factor_25_cw"] = round(10.0 ** rec["d_ha_ew_25_minus_wide"]["diff"], 3) if rec["d_ha_ew_25_minus_wide"]["diff"] is not None else None
        if "d_log_nii_ha" in sp_m.columns and np.isfinite(p25["d_log_nii_ha"].values).sum() >= 20:
            rec["d_nii_ha_25_minus_wide"] = diff_stats(p25, pw, "d_log_nii_ha", seed=194)
            rec["d_nii_ha_25_minus_null"] = diff_stats(p25, n25, "d_log_nii_ha", seed=195)
        evo.append(rec)
        ha_str = ""
        if "d_ha_lum_25_minus_wide" in rec and rec["d_ha_lum_25_minus_wide"]["diff"] is not None:
            hl = rec["d_ha_lum_25_minus_wide"]
            ha_str = f" | L(Ha)(25-W)={hl['diff']:+.4f}±{hl['se']:.4f} ({10**hl['diff']:.2f}x, {hl['z']:+.1f}σ)"
        print(
            f"  {label:26s} z={rec['z_med']:.2f} (N25={rec['n_phys_25']:4d}, N50={rec['n_phys_50']:5d}): "
            f"sSFR_25={rec['d_ssfr_25_phys']:+.4f} wide={rec['d_ssfr_wide_phys']:+.4f} | "
            f"(25-W)={ds25_cw['diff']:+.4f}±{ds25_cw['se']:.4f} ({rec['sfr_factor_25_cw']:.2f}x, {ds25_cw['z']:+.1f}σ) | "
            f"(50-W)={ds50_cw['diff']:+.4f}±{ds50_cw['se']:.4f} ({rec['sfr_factor_50_cw']:.2f}x){ha_str}",
            flush=True,
        )
    results["cosmic_evolution"] = evo

    # 8. Mass-Ratio, Stellar-Mass, and Morphology (n_ser) Scaling
    print("\n=== 8. MASS-RATIO, STELLAR-MASS & MORPHOLOGY SCALING (Cosmic Noon SFMS, r_p < 50 kpc) ===", flush=True)
    scaling = {}
    splits = [
        ("Major 1:1-1:2 (dlogM<=0.30)", cn_phys_maj[(cn_phys_maj["dlogm"] <= 0.30) & (cn_phys_maj["rp_kpc"] < 50)], cn_null_maj[(cn_null_maj["dlogm"] <= 0.30) & (cn_null_maj["rp_kpc"] < 50)]),
        ("Major 1:2-1:4 (0.30-0.60)", cn_phys_maj[(cn_phys_maj["dlogm"] > 0.30) & (cn_phys_maj["rp_kpc"] < 50)], cn_null_maj[(cn_null_maj["dlogm"] > 0.30) & (cn_null_maj["rp_kpc"] < 50)]),
        ("Minor 1:4-1:10 (0.60-1.00)", cn_phys_min[cn_phys_min["rp_kpc"] < 50], cn_null_min[cn_null_min["rp_kpc"] < 50]),
        ("Low Mass (logM 9.0-9.7)", cn_phys_maj[(cn_phys_maj["logm"] < 9.7) & (cn_phys_maj["rp_kpc"] < 50)], cn_null_maj[(cn_null_maj["logm"] < 9.7) & (cn_null_maj["rp_kpc"] < 50)]),
        ("Mid Mass (logM 9.7-10.3)", cn_phys_maj[(cn_phys_maj["logm"].between(9.7, 10.3)) & (cn_phys_maj["rp_kpc"] < 50)], cn_null_maj[(cn_null_maj["logm"].between(9.7, 10.3)) & (cn_null_maj["rp_kpc"] < 50)]),
        ("High Mass (logM >= 10.3)", cn_phys_maj[(cn_phys_maj["logm"] >= 10.3) & (cn_phys_maj["rp_kpc"] < 50)], cn_null_maj[(cn_null_maj["logm"] >= 10.3) & (cn_null_maj["rp_kpc"] < 50)]),
        ("Pure Disks (n_ser < 1.5)", cn_phys_maj[(cn_phys_maj["n_ser"] < 1.5) & (cn_phys_maj["rp_kpc"] < 50)], cn_null_maj[(cn_null_maj["n_ser"] < 1.5) & (cn_null_maj["rp_kpc"] < 50)]),
        ("Intermediate (1.5<=n_ser<=2.5)", cn_phys_maj[(cn_phys_maj["n_ser"].between(1.5, 2.5)) & (cn_phys_maj["rp_kpc"] < 50)], cn_null_maj[(cn_null_maj["n_ser"].between(1.5, 2.5)) & (cn_null_maj["rp_kpc"] < 50)]),
        ("Bulge/Compact (n_ser > 2.5)", cn_phys_maj[(cn_phys_maj["n_ser"] > 2.5) & (cn_phys_maj["rp_kpc"] < 50)], cn_null_maj[(cn_null_maj["n_ser"] > 2.5) & (cn_null_maj["rp_kpc"] < 50)]),
    ]
    for label, sp, sn in splits:
        ds = diff_stats(sp, sn, "d_ssfr", n_boot=400, seed=94)
        da_ = diff_stats(sp, sn, "d_asymmetry", n_boot=400, seed=96)
        scaling[label] = {"n_phys": int(len(sp)), "n_null": int(len(sn)), "d_ssfr": ds, "d_asymmetry": da_}
        print(f"  {label:30s} N={len(sp):5d} | ΔsSFR={ds['diff']:+.4f}±{ds['se']:.4f} ({ds['z']:+.1f}σ) | ΔAsym={da_['diff']:+.4f}±{da_['se']:.4f} ({da_['z']:+.1f}σ)", flush=True)
    results["mass_ratio_morphology_scaling"] = scaling

    # 9. Sensitivity & Systematic Audits
    print("\n=== 9. SYSTEMATIC ROBUSTNESS AUDITS (Cosmic Noon, r_p < 50 kpc) ===", flush=True)
    audits: dict[str, Any] = {}
    for th in [2.0, 3.0, 4.0]:
        sp = cn_phys_maj[(cn_phys_maj["rp_kpc"] < 50.0) & (cn_phys_maj["sep_as"] >= th)]
        sn = cn_null_maj[(cn_null_maj["rp_kpc"] < 50.0) & (cn_null_maj["sep_as"] >= th)]
        audits[f"theta_ge_{th:.1f}"] = {"d_ssfr": diff_stats(sp, sn, "d_ssfr", 400, 110), "d_asymmetry": diff_stats(sp, sn, "d_asymmetry", 400, 112)}
        print(f"  theta >= {th:.1f}\": N={len(sp):5d} | ΔsSFR={audits[f'theta_ge_{th:.1f}']['d_ssfr']['diff']:+.4f} ({audits[f'theta_ge_{th:.1f}']['d_ssfr']['z']:+.1f}σ) | ΔAsym={audits[f'theta_ge_{th:.1f}']['d_asymmetry']['diff']:+.4f} ({audits[f'theta_ge_{th:.1f}']['d_asymmetry']['z']:+.1f}σ)", flush=True)

    # Strict |phz - z| / (1 + z) < 0.05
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
    print(f"  Strict |phz-z|/(1+z)<0.05: N={len(p_str[p_str['rp_kpc']<50]):5d} | ΔsSFR={audits['strict_dphz_0p05_lt50']['d_ssfr']['diff']:+.4f} ({audits['strict_dphz_0p05_lt50']['d_ssfr']['z']:+.1f}σ) | close-wide={audits['strict_dphz_0p05_lt50']['d_ssfr_close_minus_wide']['diff']:+.4f} | ΔAsym={audits['strict_dphz_0p05_lt50']['d_asymmetry']['diff']:+.4f}", flush=True)

    # 3D (z, logM, n_ser) morphology-matched controls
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
    print(f"  3D (z,logM,n_ser)-matched: ΔsSFR={audits['morph_matched_3d_lt50']['d_ssfr']['diff']:+.4f} ({audits['morph_matched_3d_lt50']['d_ssfr']['z']:+.1f}σ) | Disks={audits['morph_matched_3d_lt50']['d_ssfr_disks_lt1p5']['diff']:+.4f} | Bulges={audits['morph_matched_3d_lt50']['d_ssfr_bulges_gt2p5']['diff']:+.4f} | ΔAsym={audits['morph_matched_3d_lt50']['d_asymmetry']['diff']:+.4f}", flush=True)

    # High-SNR spectroscopic line audit (Halpha SNR >= 8, [NII]6585 SNR >= 5)
    if has_lines:
        ld_hi = lines_df[
            ((lines_df["spe_line_name"] == "Halpha") & (lines_df["spe_line_snr_gf"] >= 8.0) & (lines_df["spe_line_flux_gf"] > 0))
            | ((lines_df["spe_line_name"] == "NII6585") & (lines_df["spe_line_snr_gf"] >= 5.0) & (lines_df["spe_line_flux_gf"] > 0))
        ].copy()
        p_hi = attach_euclid_lines(cn_phys_maj[["object_id", "z", "rp_kpc", "pair_uid", "ctrl_oid_0", "ctrl_oid_1", "ctrl_oid_2"]], ld_hi)
        n_hi = attach_euclid_lines(cn_null_maj[["object_id", "z", "rp_kpc", "pair_uid", "ctrl_oid_0", "ctrl_oid_1", "ctrl_oid_2"]], ld_hi)
        audits["high_snr_lines_ha8_nii5"] = {
            "d_ha_lum_12_25_minus_wide": diff_stats(p_hi[p_hi["rp_kpc"] < 25], p_hi[p_hi["rp_kpc"] >= 175], "d_log_ha_lum", 400, 122),
            "d_nii_ha_12_25_minus_wide": diff_stats(p_hi[p_hi["rp_kpc"] < 25], p_hi[p_hi["rp_kpc"] >= 175], "d_log_nii_ha", 400, 123),
            "d_nii_ha_12_25_minus_null": diff_stats(p_hi[p_hi["rp_kpc"] < 25], n_hi[n_hi["rp_kpc"] < 25], "d_log_nii_ha", 400, 124),
            "d_nii_ha_12_50_minus_wide": diff_stats(p_hi[p_hi["rp_kpc"] < 50], p_hi[p_hi["rp_kpc"] >= 175], "d_log_nii_ha", 400, 125),
        }
        hi_nh = audits["high_snr_lines_ha8_nii5"]["d_nii_ha_12_25_minus_wide"]
        hi_hl = audits["high_snr_lines_ha8_nii5"]["d_ha_lum_12_25_minus_wide"]
        print(f"  High-SNR (Ha>=8, NII>=5): L(Ha)(12-25 vs wide)={hi_hl['diff']:+.4f} ({hi_hl['z']:+.1f}σ) | [NII]/Ha(12-25 vs wide)={hi_nh['diff']:+.4f} ({hi_nh['z']:+.1f}σ, N={hi_nh['n_phys']})", flush=True)
    results["systematic_audits"] = audits

    # 10. Export verified flagship Cosmic-Noon close pairs (across EDFN, EDFS, EDFF!)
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
    print("=== Euclid DR1 Cosmic-Noon Merger Physics — Audited Results ===")
    print(f"Euclid DR1 clean spec-z galaxies: {m['euclid_total_galaxies']:,} ({m['euclid_by_field']})")
    print(f"SDSS DR18 NGC benchmark galaxies: {m['sdss_total_galaxies']:,}")
    print(f"Cosmic-Noon SFMS major pair gals: {m['cn_sf_major_phys_galaxies']:,} ({m['cn_sf_major_phys_unique_pairs']:,} unique pairs)")
    print("\nCosmic-Noon r_p profile (Physical - Velocity-Offset Null):")
    for row in res["cosmic_noon_rp_profile"]:
        s = row["d_ssfr"]
        a = row["d_asymmetry"]
        he = row.get("d_log_ha_ew")
        ha_txt = f" | ΔHaEW={he['diff_phys_minus_null']:+.4f} ({he['diff_z']:+.1f}σ)" if (he and he.get("diff_phys_minus_null") is not None) else ""
        print(f"  [{row['rp_lo']:3.0f},{row['rp_hi']:3.0f}) kpc (N={row['n_phys']:5d}): ΔsSFR={s['diff_phys_minus_null']:+.4f}±{s['diff_se']:.4f} ({s['diff_z']:+.1f}σ) | ΔAsym={a['diff_phys_minus_null']:+.4f}±{a['diff_se']:.4f} ({a['diff_z']:+.1f}σ){ha_txt}")
    print("\n10-Gyr Cosmic Evolution (SFMS, 9.5 <= logM <= 11.0, Close 12-25 minus Wide 175-280 kpc):")
    for e in res["cosmic_evolution"]:
        cw = e["d_ssfr_25_minus_wide"]
        print(f"  {e['epoch']:26s} (z={e['z_med']:.2f}): ΔsSFR(25-W)={cw['diff']:+.4f}±{cw['se']:.4f} ({e['sfr_factor_25_cw']:.2f}x, {cw['z']:+.1f}σ)")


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
