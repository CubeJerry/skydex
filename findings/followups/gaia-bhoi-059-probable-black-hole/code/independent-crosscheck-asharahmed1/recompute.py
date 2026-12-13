#!/usr/bin/env python3
"""Recompute the Gaia-BHOI-059 numbers quoted in this follow-up.  Standard library only.

Run from the repository root:
    python3 findings/followups/gaia-bhoi-059-probable-black-hole/code/independent-crosscheck-asharahmed1/recompute.py

Inputs (same folder):
  dr4_orbit.csv   Gaia DR4 bh_two_body_orbit row (exact archive values)
  rv_bhoi059.csv  14 HERMES RVs (Gaia Collaboration, Mazeh et al. 2026, Table 2) + LAMOST (Qi et al.) + SDSS-V (An et al.)

Prints: the dark-companion K_pred, the astrometric mass function, K fitted to the HERMES RVs with the orbit shape
fixed, R = K/K_pred with a Monte Carlo range, the companion masses, the residuals of the two extra epochs, and
the 2027 dark/luminous predictions around periastron.
"""
import csv
import datetime
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
AU_KMS = 4.740470446
FM_CONST = 1.0361e-7          # f(M) [Msun] = FM_CONST * (1-e^2)^1.5 * K^3 [km/s] * P [d]
REF_EPOCH_MJD = 57936.375     # DR4 t_periastron is counted from 2017.5
R_LUM = 3.92                  # R the least-luminous luminous companion would need (coeval single star or pair)


def read(name):
    with open(os.path.join(HERE, name)) as f:
        return list(csv.DictReader(f))


def kepler_rv(t, P, e, tp, w, K, g):
    M = 2 * math.pi * (t - tp) / P
    E = M
    for _ in range(60):
        E -= (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
    nu = 2 * math.atan2(math.sqrt(1 + e) * math.sin(E / 2), math.sqrt(1 - e) * math.cos(E / 2))
    return g + K * (math.cos(nu + w) + e * math.cos(w))


def k_pred(a0, plx, bias, inc, P, e):
    return 2 * math.pi * (a0 / (plx - bias)) * abs(math.sin(math.radians(inc))) / (P / 365.25) / math.sqrt(1 - e * e) * AU_KMS


def m2_from(f, m1):
    lo, hi = 1e-3, 500.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if mid ** 3 / (m1 + mid) ** 2 < f else (lo, mid)
    return 0.5 * (lo + hi)


o = read("dr4_orbit.csv")[0]
fl = lambda k: float(o[k])
P, e, inc = fl("period"), fl("eccentricity"), fl("inclination")
a0, plx, bias = fl("semi_major_axis"), fl("parallax"), fl("tentative_parallax_bias")
tp = fl("t_periastron") + REF_EPOCH_MJD
# Astrometry alone cannot tell (omega, Omega) from (omega+180, Omega+180); only the +180 branch fits the RVs.
w = math.radians(fl("arg_periastron") + 180.0)
Kp = k_pred(a0, plx, bias, inc, P, e)
f_a = (a0 / (plx - bias)) ** 3 / (P / 365.25) ** 2
print(f"DR4 orbit: P = {P:.2f} d, e = {e:.3f}, i = {inc:.1f} deg, distance {1 / (plx - bias):.2f} kpc")
print(f"K_pred (dark) = {Kp:.1f} km/s; f_a = {f_a:.3f} Msun (DR4 mass_function_astro {fl('mass_function_astro'):.3f})")
print(f"M2 if dark (from a0): M1 = 4.2 -> {m2_from(f_a, 4.2):.2f} Msun; M1 = 3.9 -> {m2_from(f_a, 3.9):.2f}; M1 = 4.6 -> {m2_from(f_a, 4.6):.2f}")

rows = read("rv_bhoi059.csv")
her = [r for r in rows if r["source"].startswith("HERMES")]
S00 = S01 = S11 = b0 = b1 = 0.0
for r in her:
    t, v, ev = float(r["mjd"]), float(r["rv_kms"]), float(r["rv_err_kms"])
    x, wt = kepler_rv(t, P, e, tp, w, 1.0, 0.0), 1 / ev ** 2
    S00 += wt; S01 += wt * x; S11 += wt * x * x; b0 += wt * v; b1 += wt * x * v
det = S00 * S11 - S01 ** 2
g = (S11 * b0 - S01 * b1) / det
K = (S00 * b1 - S01 * b0) / det
chi2 = sum(((float(r["rv_kms"]) - kepler_rv(float(r["mjd"]), P, e, tp, w, K, g)) / float(r["rv_err_kms"])) ** 2 for r in her)
dof = len(her) - 2
eK = math.sqrt(S00 / det) * math.sqrt(max(1.0, chi2 / dof))
random.seed(1)
Rs = sorted(random.gauss(K, eK) / k_pred(random.gauss(a0, fl("semi_major_axis_error")), random.gauss(plx, fl("parallax_error")),
                                          bias, random.gauss(inc, fl("inclination_error")), P, e) for _ in range(20000))
mR = sum(Rs) / len(Rs)
sR = math.sqrt(sum((x - mR) ** 2 for x in Rs) / len(Rs))
print(f"HERMES ({len(her)} RVs), P/e/omega/T fixed to DR4: K = {K:.1f} +- {eK:.1f} km/s, gamma = {g:.1f} km/s, chi2 = {chi2:.1f}/{dof}")
print(f"R = K/K_pred = {K / Kp:.2f} +- {sR:.2f} (16-84%: {Rs[3200]:.2f}-{Rs[16800]:.2f}); luminous companion would need R ~ {R_LUM}")
print(f"M2 from K (M1 = 4.2): {m2_from(FM_CONST * (1 - e * e) ** 1.5 * K ** 3 * P / math.sin(math.radians(inc)) ** 3, 4.2):.1f} Msun")
for r in rows:
    if not r["source"].startswith("HERMES"):
        t, v = float(r["mjd"]), float(r["rv_kms"])
        print(f"{r['source'][:22]}: RV {v:+.1f}, dark model {kepler_rv(t, P, e, tp, w, Kp, g):+.1f} km/s")

print("2027 predictions (gamma from the HERMES fit):")
for k in range(0, 365):
    t = 61406.0 + k
    day = datetime.date(1858, 11, 17) + datetime.timedelta(days=int(t))
    if day.isoformat() in ("2027-05-04", "2027-07-10", "2027-09-22", "2027-09-23"):
        print(f"  {day}: dark {kepler_rv(t, P, e, tp, w, Kp, g):+.0f} km/s, luminous {kepler_rv(t, P, e, tp, w, R_LUM * Kp, g):+.0f} km/s")
for n in range(-1, 3):
    tper = tp + P * (math.floor((61406.0 - tp) / P) + n)
    if 61406.0 <= tper < 61771.0:
        print(f"  periastron: {datetime.date(1858, 11, 17) + datetime.timedelta(days=round(tper))}")
