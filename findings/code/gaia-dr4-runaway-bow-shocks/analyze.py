#!/usr/bin/env python3
"""
Reproducible statistical & control verification for:
  "TYC 9025-1369-1 (LS 3332) & 14 Gaia DR4 Runaway Bow Shocks:
   3D LSR-Inverted AllWISE 22-micron Discovery and Mach-Number Turn-On"
  (Skydex ID: gaia-dr4-runaway-bow-shocks)

Reads population_scan.csv (1,462 scanned Gaia DR4 stars: 670 supersonic OB/WR,
492 subsonic/walkaway OB, 300 supersonic windless G/K dwarfs) and catalog.csv
(15 red-team-verified bow shocks) to reproduce all circular V-tests, binomial
upstream/downstream contrasts, local-sky stratified permutations, Galactic
rotation-curve ablations, Mach turn-on bins, and Fisher exact null contrasts.

Usage:
  python3 findings/code/gaia-dr4-runaway-bow-shocks/analyze.py
"""
from __future__ import annotations

import csv
import json
import math
import pathlib

import numpy as np
from scipy import stats

HERE = pathlib.Path(__file__).resolve().parent

# Exact Hipparcos/Gaia ICRS -> Galactic orthogonal rotation matrix (Liu+2011 / ESA Gaia DR4)
A_GAL = np.array([
    [-0.0548755604162154, -0.8734370902348850, -0.4838350155487132],
    [ 0.4941094278755837, -0.4448296299600112,  0.7469822444972189],
    [-0.8676661490190047, -0.1980763734312015,  0.4559837761750669],
], dtype=float)
K_PM = 4.740470463533349


def lsr_tan_velocity_vec(
    ra_deg: np.ndarray,
    dec_deg: np.ndarray,
    plx_mas: np.ndarray,
    pmra: np.ndarray,
    pmdec: np.ndarray,
    r0_kpc: float = 8.178,
    v0_kms: float = 232.8,
    u_sun: float = 11.1,
    v_sun: float = 12.24,
    w_sun: float = 7.25,
) -> tuple[np.ndarray, np.ndarray]:
    """Exact 2D sky-plane peculiar velocity removing 3D Galactic differential rotation + solar reflex."""
    ra = np.deg2rad(ra_deg)
    dec = np.deg2rad(dec_deg)
    d = 1.0 / plx_mas
    ca, sa = np.cos(ra), np.sin(ra)
    cd, sd = np.cos(dec), np.sin(dec)
    r_icrs = np.vstack([cd * ca, cd * sa, sd])
    p_icrs = np.vstack([-sa, ca, np.zeros_like(ra)])
    q_icrs = np.vstack([-sd * ca, -sd * sa, cd])
    r_gal = A_GAL @ r_icrs
    p_gal = A_GAL @ p_icrs
    q_gal = A_GAL @ q_icrs
    v_obs_gal = (K_PM * d) * (pmra * p_gal + pmdec * q_gal)
    x_gc = r0_kpc - d * r_gal[0]
    y_gc = d * r_gal[1]
    r_gc = np.hypot(x_gc, y_gc)
    sin_phi = y_gc / np.maximum(r_gc, 1e-6)
    cos_phi = x_gc / np.maximum(r_gc, 1e-6)
    v_exp_gal = np.vstack([
        v0_kms * sin_phi - u_sun,
        v0_kms * cos_phi - (v0_kms + v_sun),
        np.full_like(ra, -w_sun),
    ])
    v_pec_gal = v_obs_gal - v_exp_gal
    v_ra = np.sum(v_pec_gal * p_gal, axis=0)
    v_dec = np.sum(v_pec_gal * q_gal, axis=0)
    v_tan = np.hypot(v_ra, v_dec)
    pa_lsr = (np.rad2deg(np.arctan2(v_ra, v_dec)) + 360.0) % 360.0
    return v_tan, pa_lsr


def v_test(dpa_deg: np.ndarray) -> tuple[float, float, float]:
    """Rayleigh / Durand-Greenwood V-test for alignment with predicted direction 0 deg."""
    n = len(dpa_deg)
    if n == 0:
        return 0.0, 0.0, 1.0
    mc = float(np.mean(np.cos(np.deg2rad(dpa_deg))))
    u = math.sqrt(2.0 * n) * mc
    return mc, u, float(stats.norm.sf(u))


def up_dn_test(dpa_deg: np.ndarray) -> tuple[int, int, float]:
    a = np.abs(dpa_deg)
    up = int(np.sum(a <= 45.0))
    dn = int(np.sum(a >= 135.0))
    p = float(stats.binomtest(up, up + dn, 0.5, alternative="greater").pvalue) if (up + dn) > 0 else 1.0
    return up, dn, p


def load_population() -> dict[str, list[dict]]:
    groups: dict[str, list[dict]] = {"supersonic_ob_wr": [], "slow_walkaway_ob": [], "windless_gk_null": []}
    with open(HERE / "population_scan.csv", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            for k in ("ra", "dec", "l", "b", "plx", "pmra", "pmdec", "gmag", "v_tan_lsr", "pa_lsr", "r0_as", "pa_w4", "pa_dipole", "dpa_w4", "dpa_dip", "snr"):
                row[k] = float(row[k])
            row["n_pos_sec"] = int(row["n_pos_sec"])
            row["is_known_bowshock"] = bool(int(row["is_known_bowshock"]))
            groups[row["sample"]].append(row)
    return groups


def main() -> None:
    groups = load_population()
    sup = groups["supersonic_ob_wr"]
    slow = groups["slow_walkaway_ob"]
    cool = groups["windless_gk_null"]
    print(f"Loaded population_scan.csv: supersonic={len(sup)}, slow/walkaway={len(slow)}, windless G/K={len(cool)}")

    print("\n1. Supersonic OB/WR alignment vs SNR threshold:")
    for thr in (0.0, 1.5, 2.5, 3.0, 3.5, 5.0, 8.0):
        sub = [r for r in sup if ((r["snr"] >= thr and r["n_pos_sec"] >= 4) if thr > 0 else True)]
        dpa = np.array([r["dpa_w4"] for r in sub])
        mc, u, p = v_test(dpa)
        up, dn, pud = up_dn_test(dpa)
        print(f"   SNR>={thr:3.1f} (N={len(sub):3d}): <cos dPA>={mc:+.4f} (V={u:+5.2f} sigma, p={p:.2e}) | up={up:3d} vs dn={dn:3d} (p={pud:.2e})")

    print("\n2. Pure novel population (excluding all published bow shocks):")
    for thr in (3.0, 3.5, 4.0, 5.0):
        sub = [r for r in sup if not r["is_known_bowshock"] and r["snr"] >= thr and r["n_pos_sec"] >= 4]
        dpa = np.array([r["dpa_w4"] for r in sub])
        mc, u, p = v_test(dpa)
        up, dn, pud = up_dn_test(dpa)
        print(f"   Novel SNR>={thr:3.1f} (N={len(sub):3d}): <cos dPA>={mc:+.4f} (V={u:+5.2f} sigma, p={p:.2e}) | up={up:2d} vs dn={dn:2d} (p={pud:.2e})")

    print("\n3. Galactic rotation-curve ablation (Supersonic SNR>=3.0, sec>=4/7):")
    sub3 = [r for r in sup if r["snr"] >= 3.0 and r["n_pos_sec"] >= 4]
    ra = np.array([r["ra"] for r in sub3])
    dec = np.array([r["dec"] for r in sub3])
    plx = np.array([r["plx"] for r in sub3])
    pmra = np.array([r["pmra"] for r in sub3])
    pmdec = np.array([r["pmdec"] for r in sub3])
    pa_w4 = np.array([r["pa_w4"] for r in sub3])
    for label, params in [
        ("Gravity+2019 (R0=8.178, V0=232.8)", (8.178, 232.8, 11.1, 12.24, 7.25)),
        ("Reid+2019    (R0=8.150, V0=236.0)", (8.150, 236.0, 10.6, 10.7, 7.6)),
        ("BHG2016      (R0=8.200, V0=238.0)", (8.200, 238.0, 10.0, 11.0, 7.0)),
        ("Raw heliocentric PM (no Gal rot) ", None),
    ]:
        if params is None:
            pa_m = (np.rad2deg(np.arctan2(pmra, pmdec)) + 360.0) % 360.0
        else:
            _, pa_m = lsr_tan_velocity_vec(ra, dec, plx, pmra, pmdec, *params)
        dpa = ((pa_w4 - pa_m + 180.0) % 360.0) - 180.0
        mc, u, p = v_test(dpa)
        up, dn, _ = up_dn_test(dpa)
        print(f"   {label}: <cos dPA>={mc:+.4f} (V={u:+5.2f} sigma, p={p:.2e}) | up={up} vs dn={dn}")

    print("\n4. Local-sky stratified permutation null (30 deg l x sign(b), 5,000 shuffles, SNR>=3.0):")
    rng = np.random.default_rng(99)
    obs = float(np.mean(np.cos(np.deg2rad([r["dpa_w4"] for r in sub3]))))
    strata: dict[tuple[int, int], list[int]] = {}
    for idx, r in enumerate(sub3):
        strata.setdefault((int(r["l"] // 30), 1 if r["b"] >= 0 else -1), []).append(idx)
    pa_lsr = np.array([r["pa_lsr"] for r in sub3])
    null_vals = np.empty(5000)
    for k in range(5000):
        perm = pa_lsr.copy()
        for idxs in strata.values():
            if len(idxs) > 1:
                perm[idxs] = rng.permutation(perm[idxs])
        null_vals[k] = float(np.mean(np.cos(np.deg2rad(pa_w4 - perm))))
    exc = int(np.sum(null_vals >= obs))
    z_loc = (obs - float(null_vals.mean())) / float(null_vals.std())
    print(f"   obs={obs:+.4f}, local null={null_vals.mean():+.4f} +/- {null_vals.std():.4f}, z={z_loc:+.2f} sigma, exceedances={exc}/5000")

    print("\n5. Mach / sound-speed turn-on curve (all OB/WR, SNR>=3.0, sec>=4/7):")
    ob_all = [r for r in (slow + sup) if r["snr"] >= 3.0 and r["n_pos_sec"] >= 4]
    for vlo, vhi in [(1.0, 4.5), (4.5, 8.0), (8.0, 12.0), (25.0, 35.0), (35.0, 50.0), (50.0, 80.0), (80.0, 250.0)]:
        s = [r for r in ob_all if vlo <= r["v_tan_lsr"] < vhi]
        dpa = np.array([r["dpa_w4"] for r in s])
        mc, u, p = v_test(dpa)
        up, dn, _ = up_dn_test(dpa)
        print(f"   v=[{vlo:4.1f}, {vhi:5.1f}) km/s (N={len(s):3d}): <cos dPA>={mc:+.4f} (V={u:+5.2f} sigma, p={p:.2e}) | up={up:2d} vs dn={dn:2d}")

    print("\n6. Windless supersonic G/K dwarf null control (N=300):")
    dpa_gk_all = np.array([r["dpa_w4"] for r in cool])
    mc_gk, u_gk, p_gk = v_test(dpa_gk_all)
    print(f"   Overall (N=300): <cos dPA>={mc_gk:+.4f} (V={u_gk:+5.2f} sigma, p={p_gk:.2e})")
    for thr in (3.0, 4.0, 5.0):
        n_ob = sum(1 for r in sup if r["snr"] >= thr and r["n_pos_sec"] >= 4)
        n_gk = sum(1 for r in cool if r["snr"] >= thr and r["n_pos_sec"] >= 4)
        _, p_fish = stats.fisher_exact([[n_ob, len(sup) - n_ob], [n_gk, len(cool) - n_gk]], alternative="greater")
        print(f"   Detection rate SNR>={thr:.0f}: OB/WR {n_ob}/{len(sup)} ({100*n_ob/len(sup):.1f}%) vs G/K {n_gk}/{len(cool)} ({100*n_gk/len(cool):.1f}%) -> {(n_ob/len(sup))/max(1e-6, n_gk/len(cool)):.1f}x (Fisher p={p_fish:.2e})")

    cat_rows = list(csv.DictReader(open(HERE / "catalog.csv", encoding="utf-8")))
    n_1a = sum(1 for r in cat_rows if r["tier"] == "Tier-1A")
    n_1b = sum(1 for r in cat_rows if r["tier"] == "Tier-1B")
    print(f"\n7. Verified discovery catalog: {len(cat_rows)} systems ({n_1a} Tier-1A completely uncatalogued + {n_1b} Tier-1B reclassified HII/bubble bow shocks).")


if __name__ == "__main__":
    main()
