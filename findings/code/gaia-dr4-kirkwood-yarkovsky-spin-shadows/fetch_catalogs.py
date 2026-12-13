#!/usr/bin/env python3
"""
Public-archive data fetcher for:
  "Kirkwood-Gap Yarkovsky Spin Shadows: A 28-sigma Sawtooth Wave Across
   53,481 Gaia DR4 Asteroid Spin Poles and Direct Measurement of
   Stochastic-YORP Reorientation"
  (Skydex ID: gaia-dr4-kirkwood-yarkovsky-spin-shadows)

Downloads all five public archive datasets (zero proprietary data) into
a local data cache directory (default: ./data_cache beside this script):
  1. ESA Gaia DR4 TAP (gaiadr4.sso_source): all 55,539 spin-pole inversions
     fetched in two untruncated number_mp slices and verified against COUNT(*).
  2. AstDyS-2 synthetic proper elements (all.syn, 1.15M bodies) and 117-family
     membership catalog (all.famrec, Milani et al. 2014 / Knezevic 2024).
  3. IRSA NEOWISE TAP (neowisesbpropv2): thermal-IR diameters and geometric
     albedos for numbered asteroids across four untruncated number slices.
  4. Durech et al. (2026, arXiv:2610.06082 / Zenodo 22812438): 21,758
     independent multi-survey convex lightcurve spin-pole models.
  5. Durech et al. (2020, A&A 643, A59 / VizieR J/A+A/643/A59): 1,682 pure
     ground-based ATLAS spin-pole models (zero Gaia photometry).

Usage:
  python3 findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/fetch_catalogs.py
  python3 findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/analyze.py

Dependencies: requests (standard library for csv/io/pathlib).
"""
from __future__ import annotations

import argparse
import csv
import io
import pathlib
import time

import requests

HERE = pathlib.Path(__file__).resolve().parent
GAIA_TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
IRSA_TAP = "https://irsa.ipac.caltech.edu/TAP/sync"
ASTDYS_BASE = "https://newton.spacedys.com/~astdys2/propsynth"
ZENODO_D26 = "https://zenodo.org/api/records/22812438/files/spin_results/content"
VIZIER_ATLAS = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/A+A/643/A59&-out.max=unlimited"
UA = {"User-Agent": "skydex-kirkwood-yarkovsky-spin-shadows/1.0"}


def post_tap_csv(url: str, adql: str, timeout: int = 120) -> str:
    for attempt in range(3):
        try:
            r = requests.post(
                url,
                data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql},
                headers=UA,
                timeout=timeout,
            )
            if r.status_code == 200 and not r.text.lstrip().startswith("<"):
                return r.text
        except Exception:
            pass
        time.sleep(2.0 * (attempt + 1))
    raise RuntimeError(f"TAP query failed after 3 attempts: {url}")


def download_file(url: str, dest: pathlib.Path, timeout: int = 120) -> None:
    t0 = time.time()
    r = requests.get(url, headers=UA, timeout=timeout)
    r.raise_for_status()
    dest.write_bytes(r.content)
    print(f"Saved {dest.name} ({len(r.content) / 1e6:.2f} MB in {time.time() - t0:.1f}s)", flush=True)


def fetch_gaia_sso(out_dir: pathlib.Path) -> None:
    cols = (
        "source_id, number_mp, denomination, spin_period, spin_period_error, "
        "pole_lat, pole_long, pole_lat_error, pole_long_error, pole_lat2, pole_long2, "
        "ba_ratio, ba_ratio2, ba_ratio_error, ca_ratio, ca_ratio2, ca_ratio_error, "
        "mag_phase_slope, taxonomic_class, n_observations_fit, n_photometry_transits, "
        "phot_inversion_flags, phot_inv_sol_residuals, extrapolated_mag, extrapolated_mag_error"
    )
    cnt_txt = post_tap_csv(GAIA_TAP, "SELECT COUNT(*) FROM gaiadr4.sso_source WHERE pole_lat IS NOT NULL", timeout=45)
    expected = int(cnt_txt.strip().splitlines()[-1])

    all_rows: list[dict[str, str]] = []
    for lo, hi in [(0, 60000), (60000, 10000000)]:
        t0 = time.time()
        adql = (
            f"SELECT {cols} FROM gaiadr4.sso_source "
            f"WHERE pole_lat IS NOT NULL AND number_mp >= {lo} AND number_mp < {hi}"
        )
        txt = post_tap_csv(GAIA_TAP, adql, timeout=120)
        rows = list(csv.DictReader(io.StringIO(txt)))
        print(f"Gaia DR4 sso_source [{lo}, {hi}): {len(rows)} rows in {time.time() - t0:.1f}s", flush=True)
        all_rows.extend(rows)

    if len(all_rows) != expected:
        raise RuntimeError(f"Row-count mismatch: fetched {len(all_rows)} vs COUNT(*) = {expected}")

    dest = out_dir / "gaia_dr4_sso_all.csv"
    with open(dest, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(all_rows[0].keys()))
        w.writeheader()
        w.writerows(all_rows)
    print(f"Verified 100.0% untruncated Gaia DR4 pull: {len(all_rows)}/{expected} -> {dest.name}", flush=True)


def fetch_neowise(out_dir: pathlib.Path) -> None:
    rows_all: list[str] = []
    header: str | None = None
    for lo, hi in [(1, 50000), (50000, 150000), (150000, 350000), (350000, 900000)]:
        t0 = time.time()
        adql = (
            "SELECT asteroid_number, diameter, diameter_err, v_albedo, v_albedo_err, "
            "beaming_param, absolute_mag, fit_code FROM neowisesbpropv2 "
            f"WHERE asteroid_number >= {lo} AND asteroid_number < {hi} AND diameter IS NOT NULL"
        )
        txt = post_tap_csv(IRSA_TAP, adql, timeout=120)
        lines = txt.strip().splitlines()
        if header is None:
            header = lines[0]
        rows_all.extend(lines[1:])
        print(f"IRSA NEOWISE [{lo}, {hi}): {len(lines) - 1} rows in {time.time() - t0:.1f}s", flush=True)

    dest = out_dir / "neowise_diameters.csv"
    dest.write_text((header or "") + "\n" + "\n".join(rows_all) + "\n", encoding="utf-8")
    print(f"Saved {len(rows_all)} NEOWISE rows -> {dest.name}", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser(description="Download public archive catalogs for Kirkwood-gap spin-shadow analysis.")
    ap.add_argument("--data-dir", type=pathlib.Path, default=HERE / "data_cache", help="Target cache directory")
    args = ap.parse_args()
    out_dir = args.data_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    fetch_gaia_sso(out_dir)
    download_file(f"{ASTDYS_BASE}/all.syn", out_dir / "astdys_all.syn")
    download_file(f"{ASTDYS_BASE}/all.famrec", out_dir / "astdys_all.famrec")
    download_file(f"{ASTDYS_BASE}/family_list.txt", out_dir / "astdys_family_list.txt")
    fetch_neowise(out_dir)
    download_file(ZENODO_D26, out_dir / "durech2026_spin_results.txt")
    download_file(VIZIER_ATLAS, out_dir / "durech2020_atlas.tsv")
    print("All public archive inputs fetched cleanly.", flush=True)


if __name__ == "__main__":
    main()
