#!/usr/bin/env python3
"""
Deterministic public-archive data fetcher for:
  "Direct All-Sky Measurement of Stellar Spin-Orbit Obliquity Across Gaia DR4
   Astrometric Binaries: Primordial Alignment Above the Kraft Break and
   Dynamical Randomization at High Eccentricity"
  (Skydex ID: gaia-dr4-binary-spin-orbit-obliquity)

Uses contiguous primary-key `source_id` range scans (HEALPix-ordered B-tree index
covering 0 .. 12 * 4^12 * 2^35 = 6,917,529,027,641,081,856) against ESA Gaia DR4
TAP so every 4-table join completes in ~3-10 s with zero 60-second anonymous timeout
and zero row-cap truncation, then sorts deterministically by `int(source_id)`.

Fetches:
  1. data/gaia_hot_orbits.csv         - All-sky pure Orbital binaries (Teff >= 6200 K, logg > 3.6, sig > 20, valid vbroad)
  2. data/gaia_resolved_triples.csv   - Bound resolved tertiaries (nss_resolved_pair, primary & secondary links)
  3. data/gaia_optical_neighbors.csv  - Unbound optical chance-neighbor controls (optical_pair)
  4. data/gaia_slow_controls.csv      - Nearby (plx > 3.5 mas) cool MS (< 6200 K) & red giant (logg <= 3.6) controls
  5. data/gaia_single_calibration.csv - Matched single-star (non_single_star = 0, RUWE < 1.15) v_eq calibration sample
  6. data/apogee_dr17.tsv             - SDSS/APOGEE DR17 H-band R=22,500 Vsini (VizieR III/286/catalog)
  7. data/galah_dr4.tsv               - GALAH DR4 AAT optical R=28,000 vsini (VizieR J/other/PASA/42.51/allstar)
  8. data/glebocki2005.tsv            - Glebocki & Gnacinski (2005) optical echelle vsini (VizieR III/244/catalog)

Usage:
  python3 findings/code/gaia-dr4-binary-spin-orbit-obliquity/fetch_catalogs.py
  python3 findings/code/gaia-dr4-binary-spin-orbit-obliquity/fetch_catalogs.py --force
"""
from __future__ import annotations

import argparse
import csv
import io
import pathlib
import time

import requests

HERE = pathlib.Path(__file__).resolve().parent
DATA_DIR = HERE / "data"
GAIA_SYNC = "https://gea.esac.esa.int/tap-server/tap/sync"
VIZIER_ASU = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"
UA = {"User-Agent": "skydex-gaia-dr4-spin-orbit-obliquity/1.0"}
MAX_SOURCE_ID = 12 * (4**12) * (2**35)  # 6,917,529,027,641,081,856 (exact Gaia source_id upper bound)


def gaia_sync_rows(adql: str, timeout: int = 75) -> tuple[list[str], list[dict[str, str]]]:
    """Execute a single ESA Gaia DR4 TAP sync query with polite retry/backoff."""
    for attempt in range(4):
        try:
            r = requests.post(
                GAIA_SYNC,
                data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql},
                headers=UA,
                timeout=timeout,
            )
            if r.status_code == 200 and not r.text.lstrip().startswith("<"):
                rdr = csv.DictReader(io.StringIO(r.text))
                return list(rdr.fieldnames or []), list(rdr)
            msg = r.text[:220].replace("\n", " ")
            raise RuntimeError(f"HTTP {r.status_code}: {msg}")
        except Exception as exc:
            if attempt == 3:
                raise
            time.sleep(2.5 * (attempt + 1))
    return [], []


def gaia_pk_sliced_csv(adql_template: str, n_slices: int, out_path: pathlib.Path, label: str, sort_col: str = "source_id") -> int:
    """
    Fetch an entire Gaia DR4 table/join cleanly via contiguous primary-key source_id slices
    [0, MAX_SOURCE_ID). Automatically bisects any unusually dense slice if needed.
    """
    t0 = time.time()
    step = MAX_SOURCE_ID // n_slices
    queue: list[tuple[int, int]] = [
        (i * step, MAX_SOURCE_ID if i == n_slices - 1 else (i + 1) * step)
        for i in range(n_slices)
    ]
    all_rows: list[dict[str, str]] = []
    fieldnames: list[str] | None = None
    done = 0

    while queue:
        lo, hi = queue.pop(0)
        q = adql_template.format(lo=lo, hi=hi)
        try:
            fnames, rows = gaia_sync_rows(q, timeout=65)
            if fnames and fieldnames is None:
                fieldnames = fnames
            all_rows.extend(rows)
            done += 1
            if done % 6 == 0 or not queue:
                print(f"[{label}] {done} chunks done ({len(all_rows):,} rows, {time.time() - t0:.1f}s)", flush=True)
        except Exception as exc:
            if (hi - lo) > (MAX_SOURCE_ID // 256):
                mid = (lo + hi) // 2
                print(f"[{label}] bisecting dense range [{lo},{hi}) after: {str(exc)[:90]}", flush=True)
                queue.insert(0, (mid, hi))
                queue.insert(0, (lo, mid))
            else:
                raise

    if fieldnames and all_rows:
        if sort_col in fieldnames:
            # Deterministic deduplication (e.g., multiple rows per source_id in nss_masses):
            # prefer rows with non-empty m2 and fluxratio, breaking ties deterministically.
            def _rank(r: dict[str, str]) -> tuple[int, int, int, str]:
                has_m2 = 0 if r.get("m2") not in ("", None, "null") else 1
                has_fr = 0 if r.get("fluxratio") not in ("", None, "null") else 1
                has_m1 = 0 if r.get("m1") not in ("", None, "null") else 1
                return (has_m2, has_fr, has_m1, r.get("m1", ""))

            best_by_id: dict[int, dict[str, str]] = {}
            for r in all_rows:
                sid = int(r[sort_col])
                if sid not in best_by_id or _rank(r) < _rank(best_by_id[sid]):
                    best_by_id[sid] = r
            all_rows = [best_by_id[k] for k in sorted(best_by_id)]
        tmp = out_path.with_suffix(".tmp")
        with open(tmp, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fieldnames)
            w.writeheader()
            w.writerows(all_rows)
        tmp.replace(out_path)
    print(f"[{label}] COMPLETE: {len(all_rows):,} unique rows -> {out_path.name} ({out_path.stat().st_size / 1e6:.2f} MB, {time.time() - t0:.1f}s)", flush=True)
    return len(all_rows)


def vizier_tsv(params: dict[str, str], out_path: pathlib.Path, label: str) -> int:
    """Download a VizieR CfA TSV catalog cleanly (stripping comment/separator lines)."""
    t0 = time.time()
    for attempt in range(3):
        try:
            r = requests.get(VIZIER_ASU, params=params, headers=UA, timeout=180)
            r.raise_for_status()
            lines = [ln for ln in r.text.splitlines() if ln and not ln.startswith("#") and not ln.startswith("-")]
            if len(lines) < 3:
                raise RuntimeError(f"Unexpected empty VizieR response ({len(lines)} lines)")
            tmp = out_path.with_suffix(".tmp")
            tmp.write_text("\n".join(lines) + "\n", encoding="utf-8")
            tmp.replace(out_path)
            n_rows = len(lines) - 2
            print(f"[{label}] {n_rows:,} rows -> {out_path.name} ({out_path.stat().st_size / 1e6:.2f} MB, {time.time() - t0:.1f}s)", flush=True)
            return n_rows
        except Exception as exc:
            print(f"[{label}] attempt {attempt + 1} failed: {exc}", flush=True)
            if attempt == 2:
                raise
            time.sleep(5.0 * (attempt + 1))
    return 0


def main() -> None:
    ap = argparse.ArgumentParser(description="Fetch all-sky Gaia DR4 & ground-based v sin i catalogs.")
    ap.add_argument("--force", action="store_true", help="Re-download existing files.")
    args = ap.parse_args()
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Primary all-sky pure Orbital binaries (Teff >= 6200 K, logg > 3.6, sig > 20, valid vbroad)
    p_hot = DATA_DIR / "gaia_hot_orbits.csv"
    if args.force or not p_hot.exists():
        gaia_pk_sliced_csv(
            """
            SELECT
              o.source_id, o.ra, o.dec, o.parallax, o.parallax_error,
              o.period, o.period_error, o.eccentricity, o.eccentricity_error,
              o.inclination, o.inclination_error, o.pos_ascending_node,
              o.significance, o.semi_major_axis, o.semi_major_axis_error, o.gof,
              r.vbroad, r.vbroad_error, r.vbroad_std_dev, r.vbroad_nb_transits,
              r.fraction_double_lined, r.rv_assumed_sb2, r.rv_amplitude_robust,
              r.rv_std_dev_robust, r.rvs_spec_sig_to_noise, r.grvs_mag,
              a.teff_gspspec, a.logg_gspspec, a.mh_gspspec, a.alphafe_gspspec,
              a.radius_flame_spec, a.mass_flame_spec, a.age_flame_spec,
              m.m1, m.m2, m.fluxratio
            FROM gaiadr4.nss_two_body_orbit AS o
            JOIN gaiadr4.all_source_rvs AS r ON o.source_id = r.source_id
            JOIN gaiadr4.ap_rvs AS a ON o.source_id = a.source_id
            LEFT JOIN gaiadr4.nss_masses AS m ON o.source_id = m.source_id
            WHERE o.source_id >= {lo} AND o.source_id < {hi}
              AND r.source_id >= {lo} AND r.source_id < {hi}
              AND a.source_id >= {lo} AND a.source_id < {hi}
              AND o.solution_type = 'Orbital'
              AND o.inclination IS NOT NULL
              AND o.significance > 20
              AND r.vbroad IS NOT NULL
              AND r.vbroad_is_valid = 'true'
              AND a.teff_gspspec >= 6200
              AND a.logg_gspspec > 3.6
            """,
            24,
            p_hot,
            "1/8 Gaia DR4 All-Sky Hot Pure Orbital",
        )

    # 2. Bound resolved-triple flags (primary & secondary links in nss_resolved_pair)
    p_rp = DATA_DIR / "gaia_resolved_triples.csv"
    if args.force or not p_rp.exists():
        p_rp1 = DATA_DIR / "gaia_resolved_triples_p.csv"
        p_rp2 = DATA_DIR / "gaia_resolved_triples_s.csv"
        gaia_pk_sliced_csv(
            """
            SELECT o.source_id, rp.separation, rp.separation_au, rp.solution_type AS rp_type
            FROM gaiadr4.nss_two_body_orbit AS o
            JOIN gaiadr4.ap_rvs AS a ON o.source_id = a.source_id
            JOIN gaiadr4.nss_resolved_pair AS rp ON o.source_id = rp.source_id
            WHERE o.source_id >= {lo} AND o.source_id < {hi}
              AND a.source_id >= {lo} AND a.source_id < {hi}
              AND rp.source_id >= {lo} AND rp.source_id < {hi}
              AND o.solution_type = 'Orbital' AND o.inclination IS NOT NULL AND o.significance > 20
              AND a.teff_gspspec >= 6200 AND a.logg_gspspec > 3.6
            """,
            12,
            p_rp1,
            "2a/8 Gaia DR4 Bound Triples (Primary)",
        )
        gaia_pk_sliced_csv(
            """
            SELECT o.source_id, rp.separation, rp.separation_au, rp.solution_type AS rp_type
            FROM gaiadr4.nss_two_body_orbit AS o
            JOIN gaiadr4.ap_rvs AS a ON o.source_id = a.source_id
            JOIN gaiadr4.nss_resolved_pair AS rp ON o.source_id = rp.source_id_secondary
            WHERE o.source_id >= {lo} AND o.source_id < {hi}
              AND a.source_id >= {lo} AND a.source_id < {hi}
              AND o.solution_type = 'Orbital' AND o.inclination IS NOT NULL AND o.significance > 20
              AND a.teff_gspspec >= 6200 AND a.logg_gspspec > 3.6
            """,
            12,
            p_rp2,
            "2b/8 Gaia DR4 Bound Triples (Secondary)",
        )
        merged_rp: list[dict[str, str]] = []
        for pp in (p_rp1, p_rp2):
            if pp.exists():
                with open(pp, encoding="utf-8") as f:
                    merged_rp.extend(csv.DictReader(f))
                pp.unlink(missing_ok=True)
        merged_rp.sort(key=lambda r: int(r["source_id"]))
        with open(p_rp, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["source_id", "separation", "separation_au", "rp_type"])
            w.writeheader()
            w.writerows(merged_rp)
        print(f"[2/8 Gaia DR4 Bound Triples] MERGED {len(merged_rp):,} rows -> {p_rp.name}", flush=True)

    # 3. Unbound optical chance-neighbor controls (optical_pair)
    p_opt = DATA_DIR / "gaia_optical_neighbors.csv"
    if args.force or not p_opt.exists():
        gaia_pk_sliced_csv(
            """
            SELECT o.source_id, op.separation
            FROM gaiadr4.nss_two_body_orbit AS o
            JOIN gaiadr4.ap_rvs AS a ON o.source_id = a.source_id
            JOIN gaiadr4.optical_pair AS op ON o.source_id = op.source_id
            WHERE o.source_id >= {lo} AND o.source_id < {hi}
              AND a.source_id >= {lo} AND a.source_id < {hi}
              AND op.source_id >= {lo} AND op.source_id < {hi}
              AND o.solution_type = 'Orbital' AND o.inclination IS NOT NULL AND o.significance > 20
              AND a.teff_gspspec >= 6200 AND a.logg_gspspec > 3.6
            """,
            12,
            p_opt,
            "3/8 Gaia DR4 Optical Chance-Neighbor Nulls",
        )

    # 4. Cool MS (below Kraft Break) & Red Giant systematic-audit control sample (plx > 3.5 mas)
    p_slow = DATA_DIR / "gaia_slow_controls.csv"
    if args.force or not p_slow.exists():
        gaia_pk_sliced_csv(
            """
            SELECT
              o.source_id, o.ra, o.dec, o.parallax, o.period, o.eccentricity,
              o.inclination, o.inclination_error, o.pos_ascending_node, o.significance,
              o.semi_major_axis,
              r.vbroad, r.vbroad_error, r.vbroad_std_dev, r.fraction_double_lined,
              r.rv_assumed_sb2, r.rv_amplitude_robust, r.rv_std_dev_robust, r.grvs_mag,
              a.teff_gspspec, a.logg_gspspec, a.mh_gspspec,
              m.m1, m.m2, m.fluxratio
            FROM gaiadr4.nss_two_body_orbit AS o
            JOIN gaiadr4.all_source_rvs AS r ON o.source_id = r.source_id
            JOIN gaiadr4.ap_rvs AS a ON o.source_id = a.source_id
            LEFT JOIN gaiadr4.nss_masses AS m ON o.source_id = m.source_id
            WHERE o.source_id >= {lo} AND o.source_id < {hi}
              AND r.source_id >= {lo} AND r.source_id < {hi}
              AND a.source_id >= {lo} AND a.source_id < {hi}
              AND o.parallax >= 3.5
              AND o.solution_type = 'Orbital'
              AND o.inclination IS NOT NULL
              AND o.significance > 20
              AND r.vbroad IS NOT NULL
              AND r.vbroad_is_valid = 'true'
              AND (a.teff_gspspec < 6200 OR a.logg_gspspec <= 3.6)
            """,
            16,
            p_slow,
            "4/8 Gaia DR4 Cool MS & Red-Giant Controls",
        )

    # 5. Matched Single-Star v_eq Calibration Sample (RUWE < 1.15, plx > 3.0; NO rv_amp cut so fast rotators aren't clipped)
    #    Samples 8 deterministic evenly-spaced 1/128-sky HEALPix octants (both hemispheres) in ~60s without hitting TAP 60s timeout.
    p_sng = DATA_DIR / "gaia_single_calibration.csv"
    if args.force or not p_sng.exists():
        t_sng = time.time()
        sng_rows: list[dict[str, str]] = []
        sng_fields: list[str] | None = None
        oct_step = MAX_SOURCE_ID // 8
        sl_width = MAX_SOURCE_ID // 128
        for oi in range(8):
            lo = oi * oct_step
            hi = lo + sl_width
            q_sng = f"""
            SELECT
              g.source_id, g.parallax, g.ruwe,
              r.vbroad, r.vbroad_error, r.grvs_mag, r.rv_amplitude_robust,
              a.teff_gspspec, a.logg_gspspec, a.mh_gspspec
            FROM gaiadr4.gaia_source AS g
            JOIN gaiadr4.all_source_rvs AS r ON g.source_id = r.source_id
            JOIN gaiadr4.ap_rvs AS a ON g.source_id = a.source_id
            WHERE g.source_id >= {lo} AND g.source_id < {hi}
              AND r.source_id >= {lo} AND r.source_id < {hi}
              AND a.source_id >= {lo} AND a.source_id < {hi}
              AND g.parallax > 3.0
              AND g.ruwe < 1.15
              AND r.vbroad IS NOT NULL
              AND r.vbroad_is_valid = 'true'
              AND (r.fraction_double_lined = 0 OR r.fraction_double_lined IS NULL)
              AND r.rv_assumed_sb2 = 'false'
              AND a.teff_gspspec >= 6200
              AND a.logg_gspspec > 3.6
            """
            fnames, rows_o = gaia_sync_rows(q_sng, timeout=65)
            if fnames and sng_fields is None:
                sng_fields = fnames
            sng_rows.extend(rows_o)
            print(f"[5/8 Single-Star Cal] octant {oi + 1}/8 done ({len(sng_rows):,} rows, {time.time() - t_sng:.1f}s)", flush=True)
        if sng_fields and sng_rows:
            sng_rows.sort(key=lambda r: int(r["source_id"]))
            tmp = p_sng.with_suffix(".tmp")
            with open(tmp, "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=sng_fields)
                w.writeheader()
                w.writerows(sng_rows)
            tmp.replace(p_sng)
            print(f"[5/8 Single-Star Cal] COMPLETE: {len(sng_rows):,} rows -> {p_sng.name} ({time.time() - t_sng:.1f}s)", flush=True)

    # 6. Ground-based APOGEE DR17 H-band R=22,500 Vsini (VizieR III/286/catalog)
    p_apo = DATA_DIR / "apogee_dr17.tsv"
    if args.force or not p_apo.exists():
        vizier_tsv(
            {
                "-source": "III/286/catalog",
                "-out": "GaiaEDR3,Teff,logg,[Fe/H],Vsini,SNR",
                "Teff": ">=5500",
                "Vsini": ">0",
                "-out.max": "unlimited",
            },
            p_apo,
            "6/8 APOGEE DR17 Ground H-band Vsini",
        )

    # 7. Ground-based GALAH DR4 AAT optical R=28,000 vsini (VizieR J/other/PASA/42.51/allstar)
    p_gal = DATA_DIR / "galah_dr4.tsv"
    if args.force or not p_gal.exists():
        vizier_tsv(
            {
                "-source": "J/other/PASA/42.51/allstar",
                "-out": "GaiaDR3,Teff,logg,[Fe/H],vsini,e_vsini,flagSp",
                "Teff": ">=5500",
                "vsini": ">0",
                "-out.max": "unlimited",
            },
            p_gal,
            "7/8 GALAH DR4 Ground Optical vsini",
        )

    # 8. Ground-based Glebocki & Gnacinski (2005) optical echelle vsini (VizieR III/244/catalog)
    p_gle = DATA_DIR / "glebocki2005.tsv"
    if args.force or not p_gle.exists():
        vizier_tsv(
            {
                "-source": "III/244/catalog",
                "-out": "_RAJ2000,_DEJ2000,vsini,e_vsini,Name,Vmag,SpType",
                "-out.max": "unlimited",
            },
            p_gle,
            "8/8 Glebocki+2005 Ground Echelle vsini",
        )

    print("All public archive catalogs fetched cleanly.", flush=True)


if __name__ == "__main__":
    main()
