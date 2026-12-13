"""Check the published Roman position files and derive descriptive sky motion.

Run with Python 3.10+ from any directory. No network or third-party packages.
This audits the supplied observations. It does not solve for distance.
"""
import csv
import hashlib
import io
import math
from datetime import datetime
from pathlib import Path

root = Path(__file__).resolve().parent


def table(filename):
    with (root / filename).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def linear(x, y):
    mean = sum(y) / len(y)
    slope = sum(a*(b-mean) for a, b in zip(x, y)) / sum(a*a for a in x)
    return slope, [b-mean-slope*a for a, b in zip(x, y)]


def check(record):
    name = record["candidate"]
    raw = (root / (name + ".psv")).read_bytes()
    if hashlib.sha256(raw).hexdigest() != record["ades_sha256"]:
        raise ValueError(name + " ADES hash mismatch")
    lines = (line for line in io.StringIO(raw.decode()) if "|" in line)
    points = list(csv.DictReader(lines, delimiter="|"))
    rows = table(name + ".csv")
    if len(points) != int(record["positions"]):
        raise ValueError(name + " position count")
    for r, b in zip(rows, points, strict=True):
        mjd = 40587 + datetime.fromisoformat(b["obsTime"].replace("Z","+00:00")).timestamp()/86400
        if (abs(mjd-float(r["mjd_utc"]))*86400 > 0.01
                or abs(float(r["ra_deg"])-float(b["ra"])) > 1e-7
                or abs(float(r["dec_deg"])-float(b["dec"])) > 1e-7
                or b["trkSub"] != record["trkSub"] or b["stn"] != "289"):
            raise ValueError(name + " disagreement at " + b["obsTime"])
    print(name, len(rows), "positions, ADES verified")
    # Split observations separated by more than half a day. The slopes are
    # simple unweighted local diagnostics, independent of the orbit examples.
    chunks = [[]]
    for r in sorted(rows, key=lambda row: float(row["mjd_utc"])):
        if chunks[-1] and float(r["mjd_utc"])-float(chunks[-1][-1]["mjd_utc"]) > 0.5:
            chunks.append([])
        chunks[-1].append(r)
    for group in chunks:
        t = [float(r["mjd_utc"]) for r in group]
        if len(t) < 2:
            continue
        h = [24*(v-sum(t)/len(t)) for v in t]
        dec = [float(r["dec_deg"]) for r in group]
        proj = math.cos(math.radians(sum(dec)/len(dec)))
        east = [3600*proj*(float(r["ra_deg"])-float(group[0]["ra_deg"])) for r in group]
        north = [3600*(v-dec[0]) for v in dec]
        u, dx = linear(h, east)
        v, dy = linear(h, north)
        rms = 1000*math.sqrt(sum(a*a+b*b for a,b in zip(dx,dy))/len(h))
        print(f"  MJD {t[0]:.6f}, {len(t)} positions over {h[-1]-h[0]:.4f} hours,"
              f" east {u:+.4f}, north {v:+.4f} arcsec/h, linear RMS {rms:.2f} mas")
    # At fixed flux and unit phase, reflected-light diameter scales as
    # heliocentric distance times observer distance divided by sqrt(albedo).
    d04 = float(record["D04_km"])
    for p in (0.25, 0.10, 0.04):
        print(f"  p={p:.2f}, example diameter {d04*math.sqrt(0.04/p):.2f} km")


for item in table("catalog.csv"):
    check(item)
