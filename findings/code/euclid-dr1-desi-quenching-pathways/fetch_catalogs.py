#!/usr/bin/env python3
"""
Public-archive data fetcher for:
  "Environmental Signatures in Multiwavelength Galaxy Structure and Conditional
   Bar Incidence Across Euclid DR1-Foundation x DESI DR1"
  (Skydex ID: euclid-dr1-desi-quenching-pathways)

Downloads public DESI DR1 BGS Groups (bgs-groups-dr1-v1.0.fits), queries ESA
Euclid DR1-Foundation TAP (dr1.mosaic_product, dr1.mer_catalogue_wide_survey,
dr1.mer_morphology_wide_survey) across all occupied North Galactic Cap sky tiles,
cross-matches within 2.0 arcsec, retains DESI Z_ASSIGNED_FLAG, computes 3D
comoving local density d5_spec_mpch strictly from genuine spectroscopic galaxies
(Z_ASSIGNED_FLAG in {0, -1}) alongside the full-catalog d5_3d_mpch, and queries
SDSS DR18 SkyServer for independent ground-based multi-band radii and colors.

Usage:
  python3 findings/code/euclid-dr1-desi-quenching-pathways/fetch_catalogs.py --out-dir ./euclid_desi_cache
  python3 findings/code/euclid-dr1-desi-quenching-pathways/analyze.py --input ./euclid_desi_cache/euclid_desi_sdss_master.csv

Dependencies: numpy, pandas, scipy, requests, astropy.
"""
from __future__ import annotations

import argparse
import csv
import io
import math
import pathlib
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

import numpy as np
import pandas as pd
import requests
from astropy.io import fits
from scipy.integrate import quad
from scipy.spatial import cKDTree

EUCLID_TAP = "https://eas.esac.esa.int/tap-server/tap/sync"
DESI_BGS_GROUPS_URL = (
    "https://data.desi.lbl.gov/public/dr1/vac/dr1/bgs-groups/v1.0/bgs-groups-dr1-v1.0.fits"
)
SDSS_SQL = "https://skyserver.sdss.org/dr18/SkyServerWS/SearchTools/SqlSearch"
UA = {"User-Agent": "skydex-euclid-dr1-desi-quenching-pathways/1.0"}

EUCLID_COLS = """
  c.object_id, c.right_ascension, c.declination, c.flux_vis_sersic, c.flux_vis_2fwhm_aper,
  c.flux_h_sersic, c.flux_y_sersic, c.flux_j_sersic, c.point_like_prob, c.det_quality_flag,
  c.ellipticity, c.position_angle, c.kron_radius,
  m.bar_strong, m.bar_weak, m.bar_no,
  m.sersic_angle, m.sersic_angle_err,
  m.sersic_sersic_vis_index, m.sersic_sersic_vis_index_err,
  m.sersic_sersic_vis_axis_ratio, m.sersic_sersic_vis_radius,
  m.sersic_sersic_nir_index, m.sersic_sersic_nir_index_err,
  m.sersic_sersic_nir_axis_ratio, m.sersic_sersic_nir_radius,
  m.disk_sersic_angle, m.disk_sersic_disk_axis_ratio, m.disk_sersic_disk_radius,
  m.disk_sersic_sersic_index, m.disk_sersic_sersic_radius,
  m.smooth_or_featured_featured_or_disk, m.smooth_or_featured_smooth,
  m.disk_edge_on_no, m.disk_edge_on_yes,
  m.has_spiral_arms_yes, m.has_spiral_arms_no,
  m.spiral_winding_tight, m.spiral_winding_medium, m.spiral_winding_loose,
  m.spiral_arm_count_1, m.spiral_arm_count_2, m.spiral_arm_count_3, m.spiral_arm_count_4,
  m.bulge_size_none, m.bulge_size_small, m.bulge_size_moderate, m.bulge_size_large, m.bulge_size_dominant,
  m.merging_none, m.merging_minor_disturbance, m.merging_major_disturbance, m.merging_merger,
  m.major_merger, m.asymmetry, m.concentration, m.gini, m.moment_20, m.smoothness, m.etg_or_ltg, m.t_type
"""


def etap(query: str, timeout: int = 120) -> list[dict[str, str]]:
    for att in range(4):
        try:
            r = requests.post(
                EUCLID_TAP,
                data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": query},
                headers=UA,
                timeout=timeout,
            )
            if r.status_code == 200 and not r.text.lstrip().startswith("<"):
                return list(csv.DictReader(io.StringIO(r.text)))
        except Exception:
            pass
        time.sleep(2.5 * (att + 1))
    raise RuntimeError("ESA Euclid DR1 TAP query failed after 4 attempts")


def unit_xyz(ra: np.ndarray, dec: np.ndarray) -> np.ndarray:
    r, d = np.radians(ra), np.radians(dec)
    return np.column_stack([np.cos(d) * np.cos(r), np.cos(d) * np.sin(r), np.sin(d)])


def download_file(url: str, dest: pathlib.Path) -> None:
    if dest.exists() and dest.stat().st_size > 1_000_000:
        print(f"Using cached {dest.name} ({dest.stat().st_size / 1e6:.1f} MB)", flush=True)
        return
    print(f"Downloading {url} -> {dest}...", flush=True)
    with requests.get(url, headers=UA, stream=True, timeout=180) as r:
        r.raise_for_status()
        with open(dest, "wb") as f:
            for chunk in r.iter_content(chunk_size=1 << 20):
                f.write(chunk)
    print(f"Downloaded {dest.name} ({dest.stat().st_size / 1e6:.1f} MB)", flush=True)


def fetch_euclid_tile(tile: tuple[float, float, float, float, int]) -> list[dict[str, str]]:
    r0, r1, d0, d1, n_desi = tile
    q = f"""
    SELECT {EUCLID_COLS}
    FROM dr1.mer_catalogue_wide_survey c
    JOIN dr1.mer_morphology_wide_survey m ON c.object_id = m.object_id
    WHERE c.right_ascension >= {r0 - 0.002} AND c.right_ascension <= {r1 + 0.002}
      AND c.declination >= {d0 - 0.002} AND c.declination <= {d1 + 0.002}
      AND c.flux_vis_sersic > 20
      AND (c.point_like_prob IS NULL OR c.point_like_prob < 0.8)
    """
    rows = etap(q, timeout=120)
    if len(rows) >= 49900:
        rm = 0.5 * (r0 + r1)
        rows = fetch_euclid_tile((r0, rm, d0, d1, n_desi // 2)) + fetch_euclid_tile(
            (rm, r1, d0, d1, n_desi // 2)
        )
    return rows


def fetch_sdss_tile(tile: tuple[int, int, int, int]) -> pd.DataFrame:
    r0, r1, d0, d1 = tile
    q = (
        "SELECT ra, dec, petroR50_g, petroR50_r, petroR50_i, petroR50_z, "
        "expRad_g, expRad_r, expRad_i, expRad_z, deVRad_g, deVRad_i, fracDeV_r, "
        "modelMag_u, modelMag_g, modelMag_r, modelMag_i "
        f"FROM Galaxy WHERE ra BETWEEN {r0} AND {r1} AND dec BETWEEN {d0} AND {d1} AND modelMag_r < 19.6"
    )
    for att in range(3):
        try:
            r = requests.get(SDSS_SQL, params={"cmd": q, "format": "csv"}, headers=UA, timeout=45)
            if r.status_code == 200 and "ra,dec" in r.text[:200]:
                lines = [ln for ln in r.text.splitlines() if not ln.startswith("#") and ln.strip()]
                return pd.read_csv(io.StringIO("\n".join(lines)))
        except Exception:
            time.sleep(2.0 * (att + 1))
    return pd.DataFrame()


def audit_bgs_fits(bgs_fits: pathlib.Path) -> dict:
    """Reproducibly audit bgs-groups-dr1-v1.0.fits HDU 1 headers, Z_ASSIGNED_FLAG, and LOGMSTAR."""
    with fits.open(bgs_fits) as hdul:
        hdr = hdul[1].header
        d = hdul[1].data
        cols_meta = {}
        for i in range(1, int(hdr.get("TFIELDS", 0)) + 1):
            name = str(hdr.get(f"TTYPE{i}", ""))
            if name in {"L_GAL", "ABS_MAG_R", "M_HALO", "Z_ASSIGNED_FLAG", "G_R", "IS_SAT", "QUIESCENT", "LOGMSTAR"}:
                cols_meta[name] = {
                    "col_index": i,
                    "TFORM": str(hdr.get(f"TFORM{i}", "")),
                    "TUNIT": str(hdr.get(f"TUNIT{i}", "")),
                }
        flags = np.asarray(d["Z_ASSIGNED_FLAG"], dtype=np.int32)
        vals, cnts = np.unique(flags, return_counts=True)
        hist = {str(int(v)): int(c) for v, c in zip(vals, cnts)}
        # Exact-redshift match test against 10 nearest on-sky spectroscopic neighbors
        z = np.asarray(d["Z"], dtype=np.float64)
        ra = np.asarray(d["RA"], dtype=np.float64)
        dec = np.asarray(d["DEC"], dtype=np.float64)
        spec_m = np.isin(flags, [0, -1])
        stree = cKDTree(unit_xyz(ra[spec_m], dec[spec_m]))
        spec_z = z[spec_m]
        nbr_proof = {}
        for tf in [1, 2, 3, -3, -2]:
            idx = np.where(flags == tf)[0][:5000]
            _, nbrs = stree.query(unit_xyz(ra[idx], dec[idx]), k=10)
            dz_mat = np.abs(spec_z[nbrs] - z[idx, None])
            min_dz = dz_mat.min(axis=1)
            entry = {
                "n_tested": int(len(idx)),
                "frac_exact_z_top10_lt_1e6": round(float((min_dz < 1e-6).mean()), 4),
                "median_min_abs_dz": round(float(np.median(min_dz)), 6),
            }
            if tf > 0:
                entry[f"frac_exact_z_at_rank_k{tf}"] = round(float((dz_mat[:, tf - 1] < 1e-6).mean()), 4)
            nbr_proof[str(tf)] = entry
        lgm = np.asarray(d["LOGMSTAR"], dtype=np.float64)
        lgal = np.asarray(d["L_GAL"], dtype=np.float64)
        absm = np.asarray(d["ABS_MAG_R"], dtype=np.float64)
        qui = np.asarray(d["QUIESCENT"], dtype=bool)
        ok = np.isfinite(lgm) & (lgm > 0) & np.isfinite(lgal) & (lgal > 0)
        ratio = lgm[ok] - np.log10(lgal[ok])
        return {
            "filename": bgs_fits.name,
            "hdu1_extname": str(hdr.get("EXTNAME", "")),
            "n_rows": int(len(flags)),
            "column_headers": cols_meta,
            "z_assigned_flag_full_histogram": hist,
            "flag_exact_z_neighbor_proof": nbr_proof,
            "logmstar_conversion_applied": "None (TTYPE19='LOGMSTAR', TUNIT19='solMass' read directly as log10(M_*/M_sun), FastSpecFit VAC Chabrier IMF, h=1)",
            "logmstar_ml_diagnostics": {
                "n_finite_positive": int(ok.sum()),
                "median_logmstar": round(float(np.median(lgm[ok])), 4),
                "median_log10_lgal": round(float(np.median(np.log10(lgal[ok]))), 4),
                "implied_M_sun_r": round(float(np.median((absm[ok] + 2.5 * np.log10(lgal[ok]))[:10000])), 4),
                "median_log_ml_all": round(float(np.median(ratio)), 4),
                "median_log_ml_sf": round(float(np.median(lgm[ok & (~qui)] - np.log10(lgal[ok & (~qui)]))), 4),
                "median_log_ml_quiescent": round(float(np.median(lgm[ok & qui] - np.log10(lgal[ok & qui]))), 4),
            },
        }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", type=pathlib.Path, default=pathlib.Path("./euclid_desi_cache"))
    ap.add_argument("--audit-fits", action="store_true", help="Print FITS header/flag/LOGMSTAR provenance JSON and exit")
    args = ap.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)

    bgs_fits = args.out_dir / "bgs-groups-dr1-v1.0.fits"
    if not bgs_fits.exists() and (args.out_dir / "bgs_groups.fits").exists():
        bgs_fits = args.out_dir / "bgs_groups.fits"
    download_file(DESI_BGS_GROUPS_URL, bgs_fits)
    if args.audit_fits:
        import json
        print(json.dumps(audit_bgs_fits(bgs_fits), indent=2))
        return

    print("1. Querying Euclid DR1 VIS mosaic footprint in North Galactic Cap...", flush=True)
    mosaics = etap(
        "SELECT DISTINCT ra, dec FROM dr1.mosaic_product "
        "WHERE filter_name = 'VIS' AND ra BETWEEN 100 AND 270 AND dec > -15",
        timeout=45,
    )
    mtree = cKDTree(
        unit_xyz(
            np.array([float(x["ra"]) for x in mosaics]),
            np.array([float(x["dec"]) for x in mosaics]),
        )
    )

    with fits.open(bgs_fits) as h:
        bgs_all = h[1].data
        dist_m, _ = mtree.query(unit_xyz(bgs_all["RA"], bgs_all["DEC"]))
        bgs = bgs_all[dist_m < np.radians(0.42)]
        cen_mask = ~bgs_all["IS_SAT"]
        cen_ra_map = dict(zip(bgs_all["IGRP"][cen_mask], bgs_all["RA"][cen_mask]))
        cen_dec_map = dict(zip(bgs_all["IGRP"][cen_mask], bgs_all["DEC"][cen_mask]))
        ngc_mask = (bgs_all["RA"] > 115) & (bgs_all["RA"] < 260) & (bgs_all["DEC"] > 35)
        ngc_ra, ngc_dec, ngc_z = bgs_all["RA"][ngc_mask], bgs_all["DEC"][ngc_mask], bgs_all["Z"][ngc_mask]
        ngc_spec_mask = ngc_mask & np.isin(bgs_all["Z_ASSIGNED_FLAG"], [0, -1])
        ngc_sra, ngc_sdec, ngc_sz = (
            bgs_all["RA"][ngc_spec_mask],
            bgs_all["DEC"][ngc_spec_mask],
            bgs_all["Z"][ngc_spec_mask],
        )

    print(f"   DESI BGS galaxies near Euclid DR1-Foundation VIS mosaics: {len(bgs):,}", flush=True)

    tiles = []
    for r0 in np.arange(math.floor(bgs["RA"].min()), math.ceil(bgs["RA"].max()), 4.0):
        for d0 in np.arange(math.floor(bgs["DEC"].min()), math.ceil(bgs["DEC"].max()), 2.5):
            n = int(((bgs["RA"] >= r0) & (bgs["RA"] < r0 + 4.0) & (bgs["DEC"] >= d0) & (bgs["DEC"] < d0 + 2.5)).sum())
            if n > 0:
                tiles.append((float(r0), float(r0 + 4.0), float(d0), float(d0 + 2.5), n))

    print(f"2. Fetching bright Euclid DR1-Foundation galaxies across {len(tiles)} sky tiles...", flush=True)
    all_euc: dict[str, dict[str, str]] = {}
    with ThreadPoolExecutor(max_workers=3) as ex:
        futs = [ex.submit(fetch_euclid_tile, t) for t in tiles]
        for k, fut in enumerate(as_completed(futs), 1):
            for row in fut.result():
                all_euc[row["object_id"]] = row
            if k % 10 == 0 or k == len(tiles):
                print(f"   Tiles {k}/{len(tiles)} | unique Euclid sources: {len(all_euc):,}", flush=True)

    euc_list = list(all_euc.values())
    etree = cKDTree(
        unit_xyz(
            np.array([float(r["right_ascension"]) for r in euc_list]),
            np.array([float(r["declination"]) for r in euc_list]),
        )
    )
    dist, idx = etree.query(unit_xyz(bgs["RA"], bgs["DEC"]))
    sep_arcsec = np.degrees(dist) * 3600.0
    hit = sep_arcsec < 2.0
    mbgs = bgs[hit]
    meuc = [euc_list[i] for i in idx[hit]]
    msep = sep_arcsec[hit]
    print(f"3. Matched DESI BGS x Euclid DR1-Foundation (<2.0\"): {len(mbgs):,} (median sep {np.median(msep):.3f}\")", flush=True)

    # Planck 2018 flat LCDM comoving distance (Om=0.315192, h=1 -> Mpc/h) matching DESI DR1 BGS Groups
    om = 0.315192
    zs = np.linspace(0.0, 0.60, 601)
    dcs = np.array([quad(lambda z: 2997.92458 / math.sqrt(om * (1.0 + z) ** 3 + (1.0 - om)), 0.0, z)[0] for z in zs])
    rg = np.interp(mbgs["Z"], zs, dcs)
    rr, dd = np.radians(mbgs["RA"]), np.radians(mbgs["DEC"])
    gxyz = np.column_stack([rg * np.cos(dd) * np.cos(rr), rg * np.cos(dd) * np.sin(rr), rg * np.sin(dd)])

    # Full-catalog 5th-nearest-neighbor distance (sensitivity check)
    nrg = np.interp(ngc_z, zs, dcs)
    nrr, ndd = np.radians(ngc_ra), np.radians(ngc_dec)
    nxyz = np.column_stack([nrg * np.cos(ndd) * np.cos(nrr), nrg * np.cos(ndd) * np.sin(nrr), nrg * np.sin(ndd)])
    dd5, _ = cKDTree(nxyz).query(gxyz, k=6)
    d5_mpch = dd5[:, 5]

    # Strict spectroscopic 5th-nearest-neighbor distance (Z_ASSIGNED_FLAG in {0, -1} only)
    srg = np.interp(ngc_sz, zs, dcs)
    srr, sdd = np.radians(ngc_sra), np.radians(ngc_sdec)
    sxyz = np.column_stack([srg * np.cos(sdd) * np.cos(srr), srg * np.cos(sdd) * np.sin(srr), srg * np.sin(sdd)])
    sdd6, _ = cKDTree(sxyz).query(gxyz, k=6)
    is_spec_m = np.isin(mbgs["Z_ASSIGNED_FLAG"], [0, -1])
    d5_spec_mpch = np.where(is_spec_m, sdd6[:, 5], sdd6[:, 4])

    # Group-finder-independent cylindrical neighbor counts (rp < 1 Mpc/h, |dv| < 1000 km/s)
    # and local 0.5-deg angular spectroscopic completeness (no mask edge correction applied)
    au_xyz = unit_xyz(ngc_ra, ngc_dec)
    gu_xyz = unit_xyz(mbgs["RA"], mbgs["DEC"])
    atree_u = cKDTree(au_xyz)
    ngc_is_spec = np.isin(bgs_all["Z_ASSIGNED_FLAG"][ngc_mask], [0, -1])

    chord_0p5 = 2.0 * math.sin(math.radians(0.5) / 2.0)
    nbrs_0p5 = atree_u.query_ball_point(gu_xyz, r=chord_0p5)
    f_spec_local = np.array([float(ngc_is_spec[ix].mean()) if len(ix) > 0 else np.nan for ix in nbrs_0p5])
    n_ang_0p5 = np.array([len(ix) for ix in nbrs_0p5], dtype=int)

    n_cyl_spec = np.zeros(len(mbgs), dtype=int)
    n_cyl_all = np.zeros(len(mbgs), dtype=int)
    ang_max = np.minimum(1.0 / np.maximum(rg, 30.0), np.radians(2.5))
    for i in range(len(mbgs)):
        if mbgs["Z"][i] <= 0.005 or mbgs["Z"][i] >= 0.35:
            continue
        idxs = atree_u.query_ball_point(gu_xyz[i], r=ang_max[i])
        if len(idxs) <= 1:
            continue
        idxs_a = np.asarray(idxs)
        dv = 299792.458 * np.abs(ngc_z[idxs_a] - mbgs["Z"][i]) / (1.0 + mbgs["Z"][i])
        rp = np.linalg.norm(au_xyz[idxs_a] - gu_xyz[i], axis=1) * rg[i]
        not_self = ~((rp < 0.002) & (dv < 10.0))
        m_cyl = not_self & (dv < 1000.0) & (rp < 1.0)
        n_cyl_all[i] = int(m_cyl.sum())
        n_cyl_spec[i] = int((m_cyl & ngc_is_spec[idxs_a]).sum())

    desi_cols = [
        "TARGETID", "RA", "DEC", "Z", "Z_ASSIGNED_FLAG", "LOGMSTAR", "M_HALO", "N_SAT", "IS_SAT", "P_SAT",
        "IGRP", "ABS_MAG_R", "APP_MAG_R", "G_R", "QUIESCENT", "L_GAL", "VMAX",
    ]
    df_desi = pd.DataFrame({c: mbgs[c] for c in desi_cols})
    df_euc = pd.DataFrame(meuc)
    df = pd.concat([df_desi, df_euc], axis=1)
    df["match_sep_arcsec"] = msep
    df["r_comov_mpch"] = rg
    df["d5_3d_mpch"] = d5_mpch
    df["d5_spec_mpch"] = d5_spec_mpch
    df["n_cyl_spec_1mpch"] = n_cyl_spec
    df["n_cyl_all_1mpch"] = n_cyl_all
    df["f_spec_local_0p5deg"] = np.round(f_spec_local, 6)
    df["n_ang_all_0p5deg"] = n_ang_0p5
    df["cen_ra"] = df["IGRP"].map(cen_ra_map)
    df["cen_dec"] = df["IGRP"].map(cen_dec_map)

    print("4. Fetching independent SDSS DR18 photometry across matched sky footprint...", flush=True)
    stiles = []
    for r0 in range(int(math.floor(df["RA"].min())), int(math.ceil(df["RA"].max())), 8):
        for d0 in range(int(math.floor(df["DEC"].min())), int(math.ceil(df["DEC"].max())), 6):
            if ((df["RA"] >= r0) & (df["RA"] < r0 + 8) & (df["DEC"] >= d0) & (df["DEC"] < d0 + 6)).sum() > 0:
                stiles.append((r0, r0 + 8, d0, d0 + 6))
    sdss_parts = []
    with ThreadPoolExecutor(max_workers=4) as ex:
        for part in ex.map(fetch_sdss_tile, stiles):
            if len(part):
                sdss_parts.append(part)
    sdss = pd.concat(sdss_parts, ignore_index=True)
    sd_dist, sd_idx = cKDTree(unit_xyz(sdss["ra"].values, sdss["dec"].values)).query(
        unit_xyz(df["RA"].values, df["DEC"].values)
    )
    sd_hit = np.degrees(sd_dist) * 3600.0 < 1.5
    print(f"   Matched SDSS DR18 (<1.5\"): {sd_hit.sum():,} / {len(df):,}", flush=True)
    for col in [
        "petroR50_g", "petroR50_r", "petroR50_i", "petroR50_z",
        "expRad_g", "expRad_i", "expRad_z", "deVRad_g", "deVRad_i",
        "fracDeV_r", "modelMag_u", "modelMag_r",
    ]:
        arr = np.full(len(df), np.nan)
        arr[sd_hit] = pd.to_numeric(sdss[col].values[sd_idx[sd_hit]], errors="coerce")
        df["sdss_" + col] = arr

    out_csv = args.out_dir / "euclid_desi_sdss_master.csv"
    df.to_csv(out_csv, index=False)
    print(f"Wrote {out_csv} ({len(df):,} rows, {out_csv.stat().st_size / 1e6:.1f} MB)", flush=True)


if __name__ == "__main__":
    main()
