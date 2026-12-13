#!/usr/bin/env python3
"""Recompute the numbers quoted for Gaia DR4 BHOI-094 from the attached tables.

Standard library only.  Run from the repository root:
    python3 findings/code/gaia-dr4-bhoi-094-dormant-bh/recompute.py

Inputs (same folder):
  dr4_orbits.csv   Gaia DR4 bh_two_body_orbit rows for BHOI-094 and BHOI-059 (exact archive values)
  rv_bhoi094.csv   22 valid Gaia DR4 RVS epoch RVs + the 2023-12-09 VLT/GIRAFFE RV
  cluster_m1.csv   primary-mass estimates for BHOI-094 used below

Prints: K_pred (dark companion), R = K_RV/K_pred, the spectroscopic and astrometric mass functions, the companion
mass for each primary mass, the RV residuals (incl. the GIRAFFE O-C) and the 2027 RV extremes used in the
follow-up plan.
"""
import csv
import datetime
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
AU_KMS = 4.740470446          # 1 au/yr in km/s
FM_CONST = 1.0361e-7          # f(M) [Msun] = FM_CONST * (1-e^2)^1.5 * K[km/s]^3 * P[d]
REF_EPOCH_MJD = 57936.375     # Gaia DR4 t_periastron is counted from 2017.5 (TCB)


def read(name):
    with open(os.path.join(HERE, name)) as f:
        return list(csv.DictReader(f))


def fl(x):
    return float(x) if x not in ("", None) else float("nan")


def kepler_rv(t, P, e, tp, w, K, g):
    M = 2 * math.pi * (t - tp) / P
    E = M
    for _ in range(60):
        E -= (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
    nu = 2 * math.atan2(math.sqrt(1 + e) * math.sin(E / 2), math.sqrt(1 - e) * math.cos(E / 2))
    return g + K * (math.cos(nu + w) + e * math.cos(w))


def k_pred(a0, plx, bias, inc, P, e):
    """Dark-companion RV semi-amplitude of the primary from the photocentre orbit (a0 = a1 if the companion is dark)."""
    a1_au = a0 / (plx - bias)
    return 2 * math.pi * a1_au * abs(math.sin(math.radians(inc))) / (P / 365.25) / math.sqrt(1 - e * e) * AU_KMS


def m2_from(f_over_sin3i, m1):
    """Solve M2^3/(M1+M2)^2 = f/sin^3 i for M2 (bisection)."""
    lo, hi = 1e-3, 500.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if mid ** 3 / (m1 + mid) ** 2 < f_over_sin3i:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def pct(xs, q):
    xs = sorted(xs)
    return xs[int(q * (len(xs) - 1))]


orb = {r["bhoi"]: r for r in read("dr4_orbits.csv")}
random.seed(1)

# ------------------------------------------------------------------ BHOI-094
o = orb["BHOI-094"]
P, e, inc = fl(o["period"]), fl(o["eccentricity"]), fl(o["inclination"])
a0, plx, bias = fl(o["semi_major_axis"]), fl(o["parallax"]), fl(o["tentative_parallax_bias"])
K, eK, gam = fl(o["semi_amplitude_primary"]), fl(o["semi_amplitude_primary_error"]), fl(o["center_of_mass_velocity"])
tp, w = fl(o["t_periastron"]) + REF_EPOCH_MJD, math.radians(fl(o["arg_periastron"]))
sin3 = math.sin(math.radians(inc)) ** 3

Kp = k_pred(a0, plx, bias, inc, P, e)
f_spec = FM_CONST * (1 - e * e) ** 1.5 * K ** 3 * P
f_astro = (a0 / (plx - bias)) ** 3 / (P / 365.25) ** 2
print("=== BHOI-094 (Gaia DR4 5308892530675338752, TYC 8585-1045-1) ===")
print(f"DR4 orbit: P = {P:.2f} d, e = {e:.3f}, i = {inc:.1f} deg, K = {K:.1f} +- {eK:.1f} km/s, gamma = {gam:.1f} km/s")
print(f"distance from orbital parallax (bias-corrected): {1 / (plx - bias):.2f} kpc")
print(f"spectroscopic f(M) = {f_spec:.2f} Msun; f(M)/sin^3 i = {f_spec / sin3:.2f} (DR4 mass_function_spectro {fl(o['mass_function_spectro']):.2f})")
print(f"astrometric f_a = (a0/plx)^3/P^2 = {f_astro:.3f} Msun (DR4 mass_function_astro {fl(o['mass_function_astro']):.3f})")
print(f"minimum companion mass (M1 -> 0) = {f_spec / sin3:.2f} Msun")

# Monte Carlo over the DR4 errors for R = K/K_pred
Rs = []
for _ in range(20000):
    a = random.gauss(a0, fl(o["semi_major_axis_error"]))
    p_ = random.gauss(plx, fl(o["parallax_error"]))
    i_ = random.gauss(inc, fl(o["inclination_error"]))
    k_ = random.gauss(K, eK)
    Rs.append(k_ / k_pred(a, p_, bias, i_, P, e))
print(f"K_pred (dark) = {Kp:.1f} km/s;  R = K/K_pred = {K / Kp:.3f}  [16-84%: {pct(Rs, .16):.2f}-{pct(Rs, .84):.2f}]")
d_cl = 3.623  # kpc, Ruprecht 79 (Hunt & Reffert 2023)
Kp_cl = 2 * math.pi * a0 * d_cl * math.sin(math.radians(inc)) / (P / 365.25) / math.sqrt(1 - e * e) * AU_KMS
print(f"at the cluster distance {d_cl} kpc: K_pred = {Kp_cl:.1f}, R = {K / Kp_cl:.2f}")

print("companion mass from K and i (no parallax needed):")
for r in read("cluster_m1.csv"):
    m1 = fl(r["M1_msun"])
    print(f"  M1 = {m1:4.1f} Msun ({r['basis']}): M2 = {m2_from(f_spec / sin3, m1):5.2f} Msun"
          f"   [from a0 instead: {m2_from(f_astro, m1):5.2f}]")

rv = read("rv_bhoi094.csv")
chi2, n = 0.0, 0
for r in rv:
    t, v, ev = fl(r["mjd"]), fl(r["rv_kms"]), fl(r["rv_err_kms"])
    m = kepler_rv(t, P, e, tp, w, K, gam)
    if r["source"].startswith("Gaia"):
        chi2 += ((v - m) / ev) ** 2
        n += 1
    else:
        print(f"GIRAFFE {r['mjd']}: RV = {v:.2f} km/s, DR4 orbit predicts {m:.2f} km/s, O-C = {v - m:+.2f} km/s")
print(f"Gaia RVS epochs vs DR4 orbit: chi2 = {chi2:.1f} for {n} epochs")
print("BHOI-094 predicted RV extremes in 2027 (DR4 orbit; local minima and maxima, half-day grid):")
grid = [61406.0 + 0.5 * k for k in range(731)]          # 2027-01-01 .. 2028-01-01
vals = [kepler_rv(t, P, e, tp, w, K, gam) for t in grid]
for k in range(1, len(grid) - 1):
    if (vals[k] - vals[k - 1]) * (vals[k + 1] - vals[k]) < 0:
        day = datetime.date(1858, 11, 17) + datetime.timedelta(days=int(grid[k]))
        print(f"  {day}: {vals[k]:+.0f} km/s ({'max' if vals[k] > gam else 'min'})")
