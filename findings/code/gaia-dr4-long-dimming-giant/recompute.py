#!/usr/bin/env python3
"""Recompute the numbers quoted for Gaia DR4 5834715721684869120 from the attached tables (standard library only).

    python3 findings/code/gaia-dr4-long-dimming-giant/recompute.py

  gaia_epoch_photometry.csv   78 Gaia transits of the star (year, G, BP, RP)
  gaia_neighbours.csv         the two Gaia sources 4.1 and 5.5 arcsec away, same transits
  skymapper_epochs.csv        SkyMapper DR4 single-image photometry (filter, MJD, year, magnitude, error)
  other_epochs.csv            2MASS (2000) and time-domain unWISE W1 (2010, 2014), CatWISE means
"""
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def read(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    g = read("gaia_epoch_photometry.csv")
    G = [float(r["G"]) for r in g]
    yr = [float(r["year"]) for r in g]
    print(f"Gaia: {len(g)} transits, {min(yr):.2f} to {max(yr):.2f}; G from {max(G):.2f} (faintest) to {min(G):.2f} (brightest): {max(G) - min(G):.2f} mag")
    first = [x for x, y in zip(G, yr) if y < 2015.3]
    last = [x for x, y in zip(G, yr) if y > 2019.0]
    print(f"  before 2015.3: G {min(first):.2f}-{max(first):.2f} ({len(first)} transits); after 2019.0: G {min(last):.2f}-{max(last):.2f} ({len(last)} transits)")
    m = [(float(r["G"]), float(r["BP"]) - float(r["RP"])) for r in g if r["BP"] and r["RP"]]
    n = len(m)
    mx = sum(a for a, _ in m) / n
    my = sum(b for _, b in m) / n
    sxx = sum((a - mx) ** 2 for a, _ in m)
    slope = sum((a - mx) * (b - my) for a, b in m) / sxx
    res = [b - my - slope * (a - mx) for a, b in m]
    err = math.sqrt(sum(r * r for r in res) / (n - 2) / sxx)
    print(f"  colour: d(BP-RP)/dG = {slope:+.3f} +/- {err:.3f} from {n} transits with both colours; mean BP-RP {my:.2f}, scatter about the line {math.sqrt(sum(r * r for r in res) / (n - 2)):.2f}")
    for name in sorted({r["designation"] for r in read("gaia_neighbours.csv")}):
        v = [float(r["G"]) for r in read("gaia_neighbours.csv") if r["designation"] == name]
        mu = sum(v) / len(v)
        print(f"  neighbour {name}: {len(v)} transits, mean G {mu:.2f}, rms {math.sqrt(sum((x - mu) ** 2 for x in v) / (len(v) - 1)):.3f}")
    s = read("skymapper_epochs.csv")
    print("SkyMapper, same-night depth: 2015-03-28 (MJD 57109.7) minus 2019-04-03 (MJD 58576.7)")
    for b in "griz":
        a = [r for r in s if r["filter"] == b and abs(float(r["mjd"]) - 57109.73) < 0.5]
        c = [r for r in s if r["filter"] == b and abs(float(r["mjd"]) - 58576.75) < 0.5]
        d = float(a[0]["mag"]) - float(c[0]["mag"])
        e = math.hypot(float(a[0]["err"]), float(c[0]["err"]))
        print(f"  {b}: {float(a[0]['mag']):.2f} -> {float(c[0]['mag']):.2f}   depth {d:.2f} +/- {e:.2f}")
    for b in "griz":
        v = [(float(r["year"]), float(r["mag"])) for r in s if r["filter"] == b]
        late = [x for y, x in v if y > 2019.0]
        print(f"  {b}: {len(v)} images {min(y for y, _ in v):.2f}-{max(y for y, _ in v):.2f}; after 2019.0 range {min(late):.2f}-{max(late):.2f}")
    for r in read("other_epochs.csv"):
        print(f"{r['survey']:26s} {r['band']:3s} {r['year']:>9s}  {r['mag']} +/- {r['err']}   {r['note']}")


if __name__ == "__main__":
    main()
