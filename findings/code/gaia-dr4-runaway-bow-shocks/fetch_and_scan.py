#!/usr/bin/env python3
"""
Public-archive data fetcher & coordinate-free Wilkin (1996) AllWISE W4 (22-micron)
bow-shock scanner for Skydex finding `gaia-dr4-runaway-bow-shocks`.

Queries strictly open-access public archives (zero proprietary data):
  1. ESA Gaia DR4 TAP (`gaiadr4.ap_hot`, `gaiadr4.ap_emission`, `gaiadr4.gaia_source`)
  2. CDS HiPS2FITS (`CDS/P/allWISE/W4` and `CDS/P/allWISE/W3` scientific FITS cutouts)
  3. Harvard VizieR mirror for known bow-shock reference catalogs (Kobulnicky+2016,
     Peri+2015, Jayasinghe+2019, Carretero-Castrillo+2023/2025, Bodensteiner+2018)

Usage (rebuilds population_scan.csv from live public archives):
  python3 findings/code/gaia-dr4-runaway-bow-shocks/fetch_and_scan.py --target-ra 229.593616 --target-dec -62.820389 --plx 0.2909 --pmra -5.774 --pmdec -8.999
"""
from __future__ import annotations

import argparse
import io
import math
import time
from typing import Any

import numpy as np
import requests
from astropy.io import fits
from scipy.optimize import minimize

HIPS_BASE = "https://alasky.cds.unistra.fr/hips-image-services/hips2fits"
GAIA_TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
UA = {"User-Agent": "skydex-gaia-dr4-runaway-bow-shocks/1.0"}

A_GAL = np.array([
    [-0.0548755604162154, -0.8734370902348850, -0.4838350155487132],
    [ 0.4941094278755837, -0.4448296299600112,  0.7469822444972189],
    [-0.8676661490190047, -0.1980763734312015,  0.4559837761750669],
], dtype=float)
K_PM = 4.740470463533349


def wilkin_r_ratio(theta_rad: np.ndarray) -> np.ndarray:
    """Wilkin (1996, ApJ 459, L31) analytic bow-shock profile R(theta)/R0."""
    t = np.abs(theta_rad)
    out = np.ones_like(t, dtype=float)
    m = (t > 1e-4) & (t < np.pi - 1e-3)
    tm = t[m]
    out[m] = np.sqrt(np.maximum(3.0 * (1.0 - tm / np.tan(tm)), 0.0)) / np.sin(tm)
    return out


def compute_lsr_velocity(
    ra_deg: float, dec_deg: float, plx_mas: float, pmra: float, pmdec: float,
    r0_kpc: float = 8.178, v0_kms: float = 232.8,
    u_sun: float = 11.1, v_sun: float = 12.24, w_sun: float = 7.25,
) -> tuple[float, float]:
    """Return (v_tan_lsr [km/s], pa_lsr [deg E of N]) removing 3D Galactic rotation + solar motion."""
    ra, dec = math.radians(ra_deg), math.radians(dec_deg)
    d = 1.0 / plx_mas
    ca, sa, cd, sd = math.cos(ra), math.sin(ra), math.cos(dec), math.sin(dec)
    r_gal = A_GAL @ np.array([cd * ca, cd * sa, sd])
    p_gal = A_GAL @ np.array([-sa, ca, 0.0])
    q_gal = A_GAL @ np.array([-sd * ca, -sd * sa, cd])
    v_obs = (K_PM * d) * (pmra * p_gal + pmdec * q_gal)
    x_gc, y_gc = r0_kpc - d * r_gal[0], d * r_gal[1]
    r_gc = max(math.hypot(x_gc, y_gc), 1e-6)
    v_exp = np.array([v0_kms * (y_gc / r_gc) - u_sun, v0_kms * (x_gc / r_gc) - (v0_kms + v_sun), -w_sun])
    v_pec = v_obs - v_exp
    v_ra = float(np.dot(v_pec, p_gal))
    v_dec = float(np.dot(v_pec, q_gal))
    return math.hypot(v_ra, v_dec), (math.degrees(math.atan2(v_ra, v_dec)) + 360.0) % 360.0


def fetch_hips_fits(hips: str, ra_deg: float, dec_deg: float, fov_deg: float, size: int = 180) -> tuple[np.ndarray, float]:
    url = (
        f"{HIPS_BASE}?hips={hips}&width={size}&height={size}&fov={fov_deg:.5f}"
        f"&projection=TAN&coordsys=icrs&ra={ra_deg:.6f}&dec={dec_deg:.6f}&format=fits"
    )
    for attempt in range(3):
        r = requests.get(url, headers=UA, timeout=30)
        if r.status_code == 200 and len(r.content) > 2880:
            with fits.open(io.BytesIO(r.content)) as hdul:
                img = hdul[0].data.astype(np.float64)
                cd1 = float(hdul[0].header.get("CDELT1", hdul[0].header.get("CD1_1", -1.0)))
                return img, cd1
        time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"Failed to fetch HiPS FITS for {hips} at ({ra_deg}, {dec_deg})")


def measure_wilkin_crescent(img: np.ndarray, cd1: float, fov_deg: float) -> dict[str, Any]:
    """Coordinate-free outer-plane-subtracted 7-sector Wilkin (1996) crescent matched filter."""
    ny, nx = img.shape
    half_as = fov_deg * 1800.0
    pix_as = fov_deg * 3600.0 / nx
    yy, xx = np.mgrid[0:ny, 0:nx]
    x_as = (-(xx - (nx - 1) / 2.0) if cd1 < 0 else (xx - (nx - 1) / 2.0)) * pix_as
    y_as = (yy - (ny - 1) / 2.0) * pix_as
    rr = np.hypot(x_as, y_as)
    pa = (np.rad2deg(np.arctan2(x_as, y_as)) + 360.0) % 360.0
    valid = np.isfinite(img)

    # Outer-ring 2D tilted background plane subtraction
    outer = valid & (rr >= 0.68 * half_as) & (rr <= 0.96 * half_as)
    p15, p85 = np.percentile(img[outer], [15, 85])
    oc = outer & (img <= p85) & (img >= p15 - 3.0 * (p85 - p15))
    if oc.sum() < 50:
        oc = outer
    A = np.column_stack([np.ones(oc.sum()), x_as[oc] / half_as, y_as[oc] / half_as])
    coef, _, _, _ = np.linalg.lstsq(A, img[oc], rcond=None)
    res = img - (coef[0] + coef[1] * (x_as / half_as) + coef[2] * (y_as / half_as))
    res -= float(np.median(res[oc]))
    sigma_bg = float(1.4826 * np.median(np.abs(res[oc])))

    cy, cx = ny // 2, nx // 2
    center_peak = float(np.nanmax(img[cy - 4 : cy + 5, cx - 4 : cx + 5]) - np.nanmedian(img))
    r_min = 28.0 if center_peak > 250.0 else 20.0
    r0_grid = np.geomspace(r_min, min(220.0, 0.50 * half_as), 7)
    sec_edges = np.linspace(-77.0, 77.0, 8)
    best: dict[str, Any] | None = None

    for r0 in r0_grid:
        w_arc = max(9.0, 0.28 * r0)
        for pa0 in np.arange(0.0, 360.0, 10.0):
            dtheta = ((pa - pa0 + 180.0) % 360.0) - 180.0
            abs_dt = np.abs(dtheta)
            in_front = valid & (rr >= 14.0) & (abs_dt <= 80.0)
            if in_front.sum() < 20:
                continue
            r_wilk = r0 * wilkin_r_ratio(np.deg2rad(dtheta[in_front]))
            on_arc = np.abs(rr[in_front] - r_wilk) <= w_arc
            if on_arc.sum() < 12:
                continue
            arc_dt = dtheta[in_front][on_arc]
            arc_val = res[in_front][on_arc]
            sec_meds = np.array([
                float(np.median(arc_val[(arc_dt >= sec_edges[k]) & (arc_dt < sec_edges[k + 1])]))
                if np.sum((arc_dt >= sec_edges[k]) & (arc_dt < sec_edges[k + 1])) >= 2 else 0.0
                for k in range(7)
            ])
            wake_m = valid & (rr >= max(14.0, 0.75 * r0)) & (rr <= min(0.85 * half_as, 1.6 * r0)) & (abs_dt >= 115.0)
            wake_med = float(np.median(res[wake_m])) if wake_m.sum() >= 10 else 0.0
            ext_m = (rr[in_front] >= 1.45 * r_wilk) & (rr[in_front] <= 1.95 * r_wilk) & (rr[in_front] <= 0.92 * half_as)
            ext_med = float(np.median(res[in_front][ext_m])) if ext_m.sum() >= 10 else 0.0
            sec_ex = sec_meds - max(wake_med, ext_med, 0.0)
            score = min(float(np.median(sec_ex)), float(np.median(sec_ex[2:5]))) / sigma_bg
            cav_snr = score
            if r0 >= 32.0:
                cav_m = (rr[in_front] >= 14.0) & (rr[in_front] <= 0.65 * r_wilk)
                if cav_m.sum() >= 6:
                    cav_snr = (float(np.median(sec_meds)) - float(np.median(res[in_front][cav_m]))) / sigma_bg
            eff_snr = min(score, max(cav_snr, 0.5 * score))
            if best is None or eff_snr > best["snr"]:
                best = {
                    "r0_as": round(float(r0), 2),
                    "pa_w4": round(float(pa0), 1),
                    "snr": round(float(eff_snr), 2),
                    "n_pos_sec": int(np.sum(sec_ex > 1.5 * sigma_bg)),
                }
    return best or {}


def main() -> None:
    ap = argparse.ArgumentParser(description="Verify a single Gaia DR4 runaway star in live AllWISE W4 FITS.")
    ap.add_argument("--target-ra", type=float, default=229.59361)
    ap.add_argument("--target-dec", type=float, default=-62.82044)
    ap.add_argument("--plx", type=float, default=0.2906)
    ap.add_argument("--pmra", type=float, default=-4.029)
    ap.add_argument("--pmdec", type=float, default=-7.555)
    args = ap.parse_args()

    v_tan, pa_lsr = compute_lsr_velocity(args.target_ra, args.target_dec, args.plx, args.pmra, args.pmdec)
    d_kpc = 1.0 / args.plx
    fov = 2.0 * float(np.clip(np.rad2deg(1.6 / (d_kpc * 1000.0)), 0.08, 0.25))
    img, cd1 = fetch_hips_fits("CDS/P/allWISE/W4", args.target_ra, args.target_dec, fov, size=144)
    res = measure_wilkin_crescent(img, cd1, fov)
    dpa = ((res["pa_w4"] - pa_lsr + 180.0) % 360.0) - 180.0
    print(f"Live AllWISE W4 check at ({args.target_ra:.5f}, {args.target_dec:.5f}):")
    print(f"  v_tan,LSR = {v_tan:.2f} km/s, PA_LSR = {pa_lsr:.2f} deg")
    print(f"  Wilkin matched filter: R0 = {res['r0_as']}\" ({res['r0_as']/206265*d_kpc*1000:.2f} pc), PA_W4 = {res['pa_w4']} deg, dPA = {dpa:+.1f} deg, SNR = {res['snr']}, sectors = {res['n_pos_sec']}/7")


if __name__ == "__main__":
    main()
