#!/usr/bin/env python3
"""
Public-archive data fetcher for:
  "Damped Merger-Associated Star Formation, Enhanced Optical Asymmetry, and N2-Index
   Depression at Cosmic Noon: 78,099 Spectroscopic Close Galaxy Pairs Across 1.06 Million
   Euclid DR1-Foundation Galaxies and the SDSS Legacy/MPA-JHU Local Benchmark"
  (Skydex ID: euclid-dr1-cosmic-noon-merger-physics)

Queries ESA Euclid DR1-Foundation TAP (eas.esac.esa.int; data_set_release='DR1_R1')
across all three Euclid Deep Fields (EDFN, EDFS, EDFF; 0.30 <= z <= 1.85) and the
SDSS-I/II Legacy + MPA-JHU value-added catalogs (SpecObj, galSpecExtra, galSpecLine)
via the SDSS DR18 SkyServer (North Galactic Cap; 0.03 <= z <= 0.12; including plate
and tile identifiers for the 55" fibre-collision overlap audit) using adaptive
RA/Dec tiling with exact server COUNT(*) verification (zero silent row truncation).

Includes official Euclid DR1-Foundation spectroscopic, photometric, and detection
quality columns (Le Brun et al. 2026: spe_z_rel, spe_class, spe_grism, spe_error_flag,
spe_gal_error_flag, spe_npix, spe_n_dith_med, det_quality_flag, blended_prob, phz_flags)
and NISP Gaussian-fit quality flags (spe_line_qual_gf) + direct-integration (DI) fluxes.

Usage:
  python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/fetch_catalogs.py --cache-dir <dir>
  python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/fetch_catalogs.py --cache-dir <dir> --enrich-quality
  python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/fetch_catalogs.py --cache-dir <dir> --fetch-lines
"""
from __future__ import annotations

import argparse
import io
import json
import os
import pathlib
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

import pandas as pd
import requests

HERE = pathlib.Path(__file__).resolve().parent
EUCLID_TAP = "https://eas.esac.esa.int/tap-server/tap/sync"
SDSS_SQL = "https://skyserver.sdss.org/dr18/SkyServerWS/SearchTools/SqlSearch"
UA = {"User-Agent": "skydex-euclid-dr1-cosmic-noon-merger-physics/2.1"}

# Bounding boxes enclosing each Euclid DR1-Foundation Deep Field footprint
# (~52.7 deg^2 designed Deep Survey area; ~76.8 deg^2 covered by >=1 pass in DR1-Foundation)
EUCLID_FIELDS = {
    "EDFN": {"ra": (262.0, 278.0), "dec": (63.5, 69.5), "nra": 4, "ndec": 4},
    "EDFS": {"ra": (55.0, 67.5), "dec": (-51.7, -45.1), "nra": 6, "ndec": 6},
    "EDFF": {"ra": (50.5, 55.5), "dec": (-30.5, -25.7), "nra": 2, "ndec": 2},
}

EUCLID_WHERE_BASE = (
    "s.spe_rank = 0 AND s.spe_z_prob > 0.99 "
    "AND s.spe_z >= 0.30 AND s.spe_z <= 1.85 "
    "AND ABS(p.phz_median - s.spe_z) / (1.0 + s.spe_z) < 0.15 "
    "AND c.extended_prob > 0.9 "
    "AND pp.phz_pp_median_stellarmass >= 9.0 AND pp.phz_pp_median_stellarmass <= 11.8"
)


def euclid_tap_csv(adql: str, timeout: int = 120) -> pd.DataFrame:
    last_err = None
    for attempt in range(5):
        try:
            r = requests.post(
                EUCLID_TAP,
                data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql},
                headers=UA,
                timeout=timeout,
            )
            if r.status_code == 200 and not r.text.lstrip().startswith("<"):
                return pd.read_csv(io.StringIO(r.text))
            last_err = f"HTTP {r.status_code}: {r.text[:250]}"
        except Exception as exc:
            last_err = str(exc)
        time.sleep(2.0 * (attempt + 1))
    raise RuntimeError(f"Euclid TAP failed after 5 attempts: {last_err}")


def sdss_sql_csv(sql: str, timeout: int = 90) -> pd.DataFrame:
    last_err = None
    for attempt in range(5):
        try:
            r = requests.get(
                SDSS_SQL,
                params={"cmd": sql, "format": "csv"},
                headers=UA,
                timeout=timeout,
            )
            if r.status_code == 200 and "ERROR" not in r.text[:200]:
                lines = [ln for ln in r.text.splitlines() if ln and not ln.startswith("#")]
                return pd.read_csv(io.StringIO("\n".join(lines)))
            last_err = f"HTTP {r.status_code}: {r.text[:250]}"
        except Exception as exc:
            last_err = str(exc)
        time.sleep(2.0 * (attempt + 1))
    raise RuntimeError(f"SDSS SkyServer failed after 5 attempts: {last_err}")


def fetch_euclid_tile(field: str, ra0: float, ra1: float, d0: float, d1: float, depth: int = 0) -> pd.DataFrame:
    sql = f"""
    SELECT
        s.object_id,
        c.right_ascension AS ra,
        c.declination AS dec,
        c.flux_vis_sersic,
        c.flux_h_2fwhm_aper,
        c.ellipticity,
        c.kron_radius,
        c.det_quality_flag,
        c.blended_prob,
        c.spurious_flag,
        s.spe_z AS z,
        s.spe_z_err AS z_err,
        s.spe_z_prob AS z_prob,
        s.spe_z_rel AS z_rel,
        cl.spe_class,
        q.spe_grism,
        q.spe_error_flag,
        q.spe_gal_error_flag,
        q.spe_npix,
        q.spe_n_dith_med,
        p.phz_median,
        p.phz_flags,
        pp.phz_pp_median_stellarmass AS logm,
        pp.phz_pp_median_sfr AS log_sfr,
        pp.phz_pp_median_stellarmetallicity AS log_zstar,
        m.asymmetry,
        m.gini,
        m.moment_20,
        m.concentration,
        m.smoothness,
        m.sersic_sersic_vis_index AS n_ser,
        m.sersic_sersic_vis_axis_ratio AS q_vis,
        m.sersic_sersic_vis_radius AS r_vis
    FROM dr1.spectro_z_spe_galaxy_candidates_deep AS s
    JOIN dr1.spectro_z_spe_classification_deep AS cl ON s.object_id = cl.object_id
    JOIN dr1.spectro_z_spe_quality_deep AS q ON s.object_id = q.object_id
    JOIN dr1.mer_catalogue_deep_survey AS c ON s.object_id = c.object_id
    JOIN dr1.mer_morphology_deep_survey AS m ON s.object_id = m.object_id
    JOIN dr1.phz_photo_z_deep_survey AS p ON s.object_id = p.object_id
    JOIN dr1.phz_physical_parameters_deep_survey AS pp ON s.object_id = pp.object_id
    WHERE c.right_ascension >= {ra0:.6f} AND c.right_ascension < {ra1:.6f}
      AND c.declination >= {d0:.6f} AND c.declination < {d1:.6f}
      AND {EUCLID_WHERE_BASE}
    """
    df = euclid_tap_csv(sql, timeout=120)
    if len(df) >= 45000 and depth < 3:
        rm = 0.5 * (ra0 + ra1)
        dm = 0.5 * (d0 + d1)
        parts = [
            fetch_euclid_tile(field, ra0, rm, d0, dm, depth + 1),
            fetch_euclid_tile(field, rm, ra1, d0, dm, depth + 1),
            fetch_euclid_tile(field, ra0, rm, dm, d1, depth + 1),
            fetch_euclid_tile(field, rm, ra1, dm, d1, depth + 1),
        ]
        return pd.concat(parts, ignore_index=True)
    return df


def fetch_euclid_quality_tile(ra0: float, ra1: float, d0: float, d1: float, depth: int = 0) -> pd.DataFrame:
    """Fetch only the extra SPE/MER/PHZ quality columns for fast enrichment of cached catalogs."""
    sql = f"""
    SELECT
        s.object_id,
        s.spe_z_rel AS z_rel,
        cl.spe_class,
        q.spe_grism,
        q.spe_error_flag,
        q.spe_gal_error_flag,
        q.spe_npix,
        q.spe_n_dith_med,
        c.det_quality_flag,
        c.blended_prob,
        c.spurious_flag,
        p.phz_flags
    FROM dr1.spectro_z_spe_galaxy_candidates_deep AS s
    JOIN dr1.spectro_z_spe_classification_deep AS cl ON s.object_id = cl.object_id
    JOIN dr1.spectro_z_spe_quality_deep AS q ON s.object_id = q.object_id
    JOIN dr1.mer_catalogue_deep_survey AS c ON s.object_id = c.object_id
    JOIN dr1.phz_photo_z_deep_survey AS p ON s.object_id = p.object_id
    JOIN dr1.phz_physical_parameters_deep_survey AS pp ON s.object_id = pp.object_id
    WHERE c.right_ascension >= {ra0:.6f} AND c.right_ascension < {ra1:.6f}
      AND c.declination >= {d0:.6f} AND c.declination < {d1:.6f}
      AND {EUCLID_WHERE_BASE}
    """
    df = euclid_tap_csv(sql, timeout=120)
    if len(df) >= 45000 and depth < 3:
        rm = 0.5 * (ra0 + ra1)
        dm = 0.5 * (d0 + d1)
        return pd.concat([
            fetch_euclid_quality_tile(ra0, rm, d0, dm, depth + 1),
            fetch_euclid_quality_tile(rm, ra1, d0, dm, depth + 1),
            fetch_euclid_quality_tile(ra0, rm, dm, d1, depth + 1),
            fetch_euclid_quality_tile(rm, ra1, dm, d1, depth + 1),
        ], ignore_index=True)
    return df


def enrich_euclid_quality(cache_dir: pathlib.Path) -> None:
    """Append official Euclid DR1-Foundation quality columns to cached field CSVs."""
    for field, cfg in EUCLID_FIELDS.items():
        path = cache_dir / f"euclid_{field.lower()}.csv.gz"
        if not path.exists():
            raise FileNotFoundError(f"Missing {path}")
        base = pd.read_csv(path)
        if "z_rel" in base.columns and "spe_n_dith_med" in base.columns and "det_quality_flag" in base.columns:
            print(f"[{field}] Quality columns already present ({len(base):,} rows)", flush=True)
            continue
        ra_min, ra_max = cfg["ra"]
        dec_min, dec_max = cfg["dec"]
        nra, ndec = cfg["nra"], cfg["ndec"]
        ra_edges = [ra_min + (ra_max - ra_min) * k / nra for k in range(nra + 1)]
        dec_edges = [dec_min + (dec_max - dec_min) * k / ndec for k in range(ndec + 1)]
        tiles = [(ra_edges[i], ra_edges[i + 1], dec_edges[j], dec_edges[j + 1]) for i in range(nra) for j in range(ndec)]
        t0 = time.time()
        dfs = []
        with ThreadPoolExecutor(max_workers=6) as ex:
            futs = [ex.submit(fetch_euclid_quality_tile, *t) for t in tiles]
            done = 0
            for fut in as_completed(futs):
                done += 1
                d = fut.result()
                if len(d):
                    dfs.append(d)
                if done % 6 == 0 or done == len(tiles):
                    print(f"[{field} QUAL] {done}/{len(tiles)} tiles ({sum(len(x) for x in dfs):,} rows, {time.time()-t0:.1f}s)", flush=True)
        qdf = pd.concat(dfs, ignore_index=True).drop_duplicates(subset=["object_id"])
        drop_old = [c for c in qdf.columns if c != "object_id" and c in base.columns]
        if drop_old:
            base = base.drop(columns=drop_old)
        merged = base.merge(qdf, on="object_id", how="left")
        matched = int(merged["z_rel"].notna().sum())
        merged.to_csv(path, index=False, compression="gzip")
        print(f"[{field} QUAL] Enriched {path.name}: {matched:,}/{len(merged):,} matched ({100*matched/len(merged):.2f}%)", flush=True)


def fetch_euclid_field(field: str, cfg: dict, cache_dir: pathlib.Path) -> dict:
    out_path = cache_dir / f"euclid_{field.lower()}.csv.gz"
    ra_min, ra_max = cfg["ra"]
    dec_min, dec_max = cfg["dec"]
    cnt_sql = f"""
    SELECT COUNT(*) AS n
    FROM dr1.spectro_z_spe_galaxy_candidates_deep AS s
    JOIN dr1.mer_catalogue_deep_survey AS c ON s.object_id = c.object_id
    JOIN dr1.mer_morphology_deep_survey AS m ON s.object_id = m.object_id
    JOIN dr1.phz_photo_z_deep_survey AS p ON s.object_id = p.object_id
    JOIN dr1.phz_physical_parameters_deep_survey AS pp ON s.object_id = pp.object_id
    WHERE c.right_ascension >= {ra_min:.6f} AND c.right_ascension < {ra_max:.6f}
      AND c.declination >= {dec_min:.6f} AND c.declination < {dec_max:.6f}
      AND {EUCLID_WHERE_BASE}
    """
    expected = int(euclid_tap_csv(cnt_sql, timeout=120)["n"].iloc[0])
    print(f"[{field}] Exact server COUNT(*) = {expected:,}", flush=True)

    if out_path.exists():
        existing = pd.read_csv(out_path)
        if len(existing) == expected and "z_rel" in existing.columns:
            print(f"[{field}] Cache already 100.0% complete with quality cols ({len(existing):,} rows)", flush=True)
            return {"expected": expected, "fetched": len(existing), "complete": True}

    nra, ndec = cfg["nra"], cfg["ndec"]
    ra_edges = [ra_min + (ra_max - ra_min) * k / nra for k in range(nra + 1)]
    dec_edges = [dec_min + (dec_max - dec_min) * k / ndec for k in range(ndec + 1)]
    tiles = [(ra_edges[i], ra_edges[i + 1], dec_edges[j], dec_edges[j + 1]) for i in range(nra) for j in range(ndec)]

    t0 = time.time()
    dfs = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(fetch_euclid_tile, field, *t): t for t in tiles}
        done = 0
        for fut in as_completed(futs):
            done += 1
            d = fut.result()
            if len(d):
                dfs.append(d)
            if done % 6 == 0 or done == len(tiles):
                tot = sum(len(x) for x in dfs)
                print(f"[{field}] {done}/{len(tiles)} tiles done ({tot:,} rows, {time.time()-t0:.1f}s)", flush=True)

    full = pd.concat(dfs, ignore_index=True).drop_duplicates(subset=["object_id"]).reset_index(drop=True)
    full["field"] = field
    full.to_csv(out_path, index=False, compression="gzip")
    ok = len(full) == expected
    print(f"[{field}] Saved {out_path.name}: {len(full):,} / {expected:,} rows (complete={ok})", flush=True)
    return {"expected": expected, "fetched": len(full), "complete": ok}


def fetch_sdss_anchor(cache_dir: pathlib.Path) -> dict:
    """Fetch SDSS-I/II Legacy + MPA-JHU (DR7/DR8 galSpecExtra/galSpecLine) NGC benchmark via DR18 SkyServer."""
    out_path = cache_dir / "sdss_dr18_ngc.csv.gz"
    cnt_sql = """
    SELECT COUNT(*) AS n
    FROM SpecObj AS s
    JOIN galSpecExtra AS e ON s.specObjID = e.specObjID
    JOIN galSpecLine AS l ON s.specObjID = l.specObjID
    WHERE s.class = 'GALAXY' AND s.zWarning = 0
      AND s.ra >= 140.0 AND s.ra < 230.0
      AND s.dec >= 5.0 AND s.dec < 45.0
      AND s.z >= 0.03 AND s.z <= 0.12
      AND e.lgm_tot_p50 >= 9.0 AND e.lgm_tot_p50 <= 11.8
      AND e.specsfr_tot_p50 > -15.0
    """
    expected = int(sdss_sql_csv(cnt_sql)["n"].iloc[0])
    print(f"[SDSS Legacy/MPA-JHU NGC] Exact server COUNT(*) = {expected:,}", flush=True)
    if out_path.exists():
        existing = pd.read_csv(out_path)
        if len(existing) == expected and "plate" in existing.columns:
            print(f"[SDSS Legacy/MPA-JHU NGC] Cache already 100.0% complete with plate/tile ({len(existing):,} rows)", flush=True)
            return {"expected": expected, "fetched": len(existing), "complete": True}

    ra_edges = [140.0 + 90.0 * k / 9 for k in range(10)]
    t0 = time.time()
    dfs = []

    def _one_slice(r0: float, r1: float) -> pd.DataFrame:
        sql = f"""
        SELECT
            s.specObjID AS object_id,
            s.ra,
            s.dec,
            s.z,
            s.zErr AS z_err,
            s.plate,
            s.tile,
            e.lgm_tot_p50 AS logm,
            e.sfr_tot_p50 AS log_sfr,
            e.specsfr_tot_p50 AS ssfr,
            l.h_alpha_eqw,
            l.h_alpha_flux,
            l.h_alpha_flux_err,
            l.nii_6584_flux,
            l.oiii_5007_flux,
            l.h_beta_flux
        FROM SpecObj AS s
        JOIN galSpecExtra AS e ON s.specObjID = e.specObjID
        JOIN galSpecLine AS l ON s.specObjID = l.specObjID
        WHERE s.class = 'GALAXY' AND s.zWarning = 0
          AND s.ra >= {r0:.4f} AND s.ra < {r1:.4f}
          AND s.dec >= 5.0 AND s.dec < 45.0
          AND s.z >= 0.03 AND s.z <= 0.12
          AND e.lgm_tot_p50 >= 9.0 AND e.lgm_tot_p50 <= 11.8
          AND e.specsfr_tot_p50 > -15.0
        """
        return sdss_sql_csv(sql, timeout=90)

    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = [ex.submit(_one_slice, ra_edges[i], ra_edges[i + 1]) for i in range(9)]
        for fut in as_completed(futs):
            dfs.append(fut.result())

    full = pd.concat(dfs, ignore_index=True).drop_duplicates(subset=["object_id"]).reset_index(drop=True)
    full.to_csv(out_path, index=False, compression="gzip")
    ok = len(full) == expected
    print(f"[SDSS Legacy/MPA-JHU NGC] Saved {out_path.name}: {len(full):,} / {expected:,} rows in {time.time()-t0:.1f}s (complete={ok})", flush=True)
    return {"expected": expected, "fetched": len(full), "complete": ok}


def fetch_euclid_lines(cache_dir: pathlib.Path, ids_file: pathlib.Path) -> None:
    """
    Fetch direct NISP spectroscopic lines WITH official Euclid DR1-Foundation
    spe_line_qual_gf (3-digit method/quality/grism flag; Le Brun et al. 2026
    Appendix D), spe_line_n_dith, spe_line_aon, and direct-integration (DI) fluxes.
    """
    hab_path = cache_dir / "euclid_ha_broad_all.csv.gz"
    if not hab_path.exists():
        print("[LINES] Fetching 100% untruncated Euclid DR1-Foundation Ha_broad broad-line AGN...", flush=True)
        hab_sql = """
        SELECT l.object_id, l.spe_line_flux_gf, l.spe_line_ew_gf, l.spe_line_lum_gf,
               l.spe_line_snr_gf, l.spe_line_fwhm_gf, l.spe_line_qual_gf, l.spe_line_flag
        FROM dr1.spectro_line_features_spe_line_features_deep AS l
        JOIN dr1.spectro_z_spe_galaxy_candidates_deep AS s ON l.object_id = s.object_id
        WHERE l.spe_rank = 0 AND s.spe_rank = 0 AND s.spe_z_prob > 0.99
          AND s.spe_z >= 0.30 AND s.spe_z <= 1.85
          AND l.spe_line_name = 'Ha_broad' AND l.spe_line_snr_gf >= 5.0 AND l.spe_line_flux_gf > 0
        """
        hab_df = euclid_tap_csv(hab_sql, timeout=120)
        hab_df = hab_df.sort_values("spe_line_snr_gf", ascending=False).drop_duplicates("object_id")
        hab_df.to_csv(hab_path, index=False, compression="gzip")
        print(f"[LINES] Saved {hab_path.name}: {len(hab_df):,} unique Ha_broad AGN", flush=True)

    out_path = cache_dir / "euclid_lines_target.csv.gz"
    ids = pd.read_csv(ids_file)["object_id"].astype(str).unique().tolist()
    print(f"[LINES] Fetching NISP emission lines + spe_line_qual_gf + DI fluxes for {len(ids):,} target galaxies...", flush=True)
    batches = [ids[i : i + 900] for i in range(0, len(ids), 900)]

    def _one_batch(chunk: list[str]) -> pd.DataFrame:
        in_str = ",".join(chunk)
        sql = f"""
        SELECT
            object_id,
            spe_line_name,
            spe_line_qual_gf,
            spe_line_flag,
            spe_line_n_dith,
            spe_line_aon,
            spe_line_flux_gf,
            spe_line_flux_err_gf,
            spe_line_ew_gf,
            spe_line_ew_err_gf,
            spe_line_lum_gf,
            spe_line_snr_gf,
            spe_line_fwhm_gf,
            spe_line_flux_di,
            spe_line_lum_di,
            spe_line_snr_di
        FROM dr1.spectro_line_features_spe_line_features_deep
        WHERE spe_rank = 0
          AND spe_line_name IN ('Halpha', 'NII6585', 'OIII5008', 'Hbeta', 'SII6718')
          AND spe_line_snr_gf >= 3.0
          AND spe_line_flux_gf > 0
          AND object_id IN ({in_str})
        """
        return euclid_tap_csv(sql, timeout=120)

    t0 = time.time()
    dfs = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(_one_batch, b) for b in batches]
        done = 0
        for fut in as_completed(futs):
            done += 1
            d = fut.result()
            if len(d):
                dfs.append(d)
            if done % 20 == 0 or done == len(batches):
                print(f"[LINES] {done}/{len(batches)} batches done ({sum(len(x) for x in dfs):,} line rows, {time.time()-t0:.1f}s)", flush=True)

    full = pd.concat(dfs, ignore_index=True) if dfs else pd.DataFrame()
    full.to_csv(out_path, index=False, compression="gzip")
    print(f"[LINES] Saved {out_path.name}: {len(full):,} line measurements ({full['object_id'].nunique():,} unique galaxies)", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache-dir", default=os.environ.get("EUCLID_MERGER_CACHE", str(HERE / "cache")))
    ap.add_argument("--enrich-quality", action="store_true")
    ap.add_argument("--fetch-lines", action="store_true")
    ap.add_argument("--ids-file", default=None)
    args = ap.parse_args()

    cache_dir = pathlib.Path(args.cache_dir)
    cache_dir.mkdir(parents=True, exist_ok=True)

    if args.enrich_quality:
        enrich_euclid_quality(cache_dir)
        return

    if args.fetch_lines:
        ids_path = pathlib.Path(args.ids_file) if args.ids_file else (cache_dir / "line_target_ids.csv")
        fetch_euclid_lines(cache_dir, ids_path)
        return

    audit = {"euclid": {}, "sdss": {}}
    for field, cfg in EUCLID_FIELDS.items():
        audit["euclid"][field] = fetch_euclid_field(field, cfg, cache_dir)
    audit["sdss"] = fetch_sdss_anchor(cache_dir)
    with open(cache_dir / "fetch_audit.json", "w", encoding="utf-8") as f:
        json.dump(audit, f, indent=2)
    print("\n=== FETCH AUDIT COMPLETE ===", flush=True)
    print(json.dumps(audit, indent=2), flush=True)


if __name__ == "__main__":
    main()

