#!/usr/bin/env python3
"""Recompute the numbers quoted for Gaia DR4 4157697328037149440 (ZTF18abcvvmg) from the attached tables (standard library only).

    python3 findings/code/gaia-dr4-ztf18abcvvmg-low-states/recompute.py

  lightcurve_all.csv          every measurement used: survey, band, year, mag, err, is_limit (True = not detected, fainter than mag),
                              good (survey quality flag passed), normal (median of the quiet stretches in that band), below_normal = mag - normal
  gaia_epoch_photometry.csv   71 Gaia transits (year, G, BP, RP)
"""
import csv
import math
import os
import random
import statistics

HERE = os.path.dirname(os.path.abspath(__file__))


def read(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def ols(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    sxx = sum((a - mx) ** 2 for a in x)
    b = sum((a - mx) * (c - my) for a, c in zip(x, y)) / sxx
    return b, my - b * mx


def main():
    L = read("lightcurve_all.csv")
    for r in L:
        r["year"] = float(r["year"]); r["mag"] = float(r["mag"])
        r["lim"] = r["is_limit"] == "True"; r["ok"] = r["good"] == "True"
        r["dn"] = float(r["below_normal"]) if r["below_normal"] else None
    print("normal level per band (as stored):")
    seen = {}
    for r in L:
        if r["normal"]:
            seen[(r["survey"], r["band"])] = float(r["normal"])
    print("  " + "; ".join(f"{s} {b} {v:.2f}" for (s, b), v in sorted(seen.items())))
    ev = (("A", 2010.2, 2011.6), ("B", 2018.7, 2022.4), ("C", 2025.9, 2026.3))
    for name, t0, t1 in ev:
        k = [r for r in L if t0 <= r["year"] <= t1 and r["dn"] is not None and r["ok"] and r["survey"] != "unWISE (time-domain)"]
        det = [r for r in k if not r["lim"]]
        lim = [r for r in k if r["lim"]]
        deep = max(det, key=lambda r: r["dn"])
        print(f"event {name} ({t0}-{t1}): {len(det)} detections, {len(lim)} non-detections; deepest detection {deep['dn']:.2f} mag below normal "
              f"({deep['survey']} {deep['band']}, {deep['year']:.2f}); detections 3 mag or more down: {sum(r['dn'] >= 3 for r in det)}, "
              f"spanning {min((r['year'] for r in det if r['dn'] >= 3), default=float('nan')):.2f}-{max((r['year'] for r in det if r['dn'] >= 3), default=float('nan')):.2f}")
    for name, t0, t1 in (("2010.67 and 2011.29-2011.41", 2010.6, 2011.45),):
        for b in "griz":
            v = [r["dn"] for r in L if r["survey"] == "Pan-STARRS" and r["band"] == b and r["ok"] and t0 < r["year"] < t1]
            if v:
                print(f"  Pan-STARRS {b} depth, {name}: median {statistics.median(v):.2f} ({len(v)} points)")
    al = [r for r in L if r["survey"] == "ZTF alerts"]
    late = [r for r in al if r["year"] > 2026.04]
    print(f"ZTF alerts: {len(al)} rows, last {max(r['year'] for r in al):.3f}; after 2026.04: {len(late)} rows, "
          f"detections {sum(not r['lim'] for r in late)} (all {min(r['dn'] for r in late if not r['lim']):.1f} mag or more below normal), non-detections {sum(r['lim'] for r in late)}")
    w = [r for r in L if r["survey"] == "unWISE (time-domain)" and r["band"] == "W1"]
    print("unWISE W1: " + "; ".join(f"{r['year']:.2f} {'>' if r['lim'] else ''}{r['mag']:.2f}" for r in w))
    gap = sorted(r["year"] for r in L if 2019.9 < r["year"] < 2022.6 and r["survey"] != "unWISE (time-domain)")
    print(f"optical measurements between 2019.9 and 2022.4: {sum(y < 2022.4 for y in gap)} (at " + ", ".join(f"{y:.2f}" for y in gap if y < 2022.4) + f"); first back at normal: {min(y for y in gap if y > 2022.4):.2f}")

    g = [r for r in read("gaia_epoch_photometry.csv") if r["BP"] and r["RP"]]
    x = [float(r["G"]) for r in g if 16 < float(r["G"]) < 19]
    y = [float(r["BP"]) - float(r["RP"]) for r in g if 16 < float(r["G"]) < 19]
    b, a = ols(x, y)
    rng = random.Random(1)
    bs = []
    for _ in range(2000):
        idx = [rng.randrange(len(x)) for _ in x]
        if len(set(x[i] for i in idx)) > 2:
            bs.append(ols([x[i] for i in idx], [y[i] for i in idx])[0])
    print(f"Gaia colour slope, 16 < G < 19: d(BP-RP)/dG = {b:+.3f} +/- {statistics.pstdev(bs):.3f} (bootstrap), {len(x)} transits with both colours; "
          f"ordinary dust would give +0.53")
    faint = [(float(r["G"]), float(r["BP"]) - float(r["RP"])) for r in g if 18.2 <= float(r["G"]) <= 18.9]
    bright = [float(r["BP"]) - float(r["RP"]) for r in g if float(r["G"]) < 16.5]
    print(f"  BP-RP at G 18.2-18.9 (late 2019): {statistics.mean(c for _, c in faint):.2f} ({len(faint)} transits); at G < 16.5: {statistics.mean(bright):.2f} (rms {statistics.pstdev(bright):.3f})")
    d, plx = 1000 / 1.520, 1.520
    for lab, e in (("Gaia's own single-star fit", 0.41), ("dust measured on 25 neighbouring stars at 500-900 pc", 1.19)):
        ag = 1.89 * e
        print(f"with E(BP-RP) = {e} ({lab}): A_G = {ag:.2f}, (BP-RP)0 = {1.488 - e:.2f}, M_G = {16.24 - 5 * math.log10(d / 10) - ag:.1f}")


if __name__ == "__main__":
    main()
