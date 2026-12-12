#!/usr/bin/env python3
"""Recompute the numbers quoted in the entry from the attached tables (Python 3 standard library only).

    python3 findings/code/gaia-dr4-unlisted-transients/recompute.py

  catalog.csv              every candidate with its registry status; 'counted' marks the batch members
  clean_list_compact.csv   the 3,866 sources of the clean list: mean G, Gaia alert name (if published), whether a
                           light curve was rebuilt, whether it passed as a real transient, date of first detection
  lead_gaia_epoch_photometry.csv   the lead object's eight Gaia transits

It checks the counting rule, the miss-rate table (by magnitude and by era) and the lead object's rise and decline.
It does not rebuild any light curve from the Gaia archive.
"""
import csv
import datetime as dt
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def read(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    cat = read("catalog.csv")
    rule = [r for r in cat if r["reg_tns"] == "none" and r["tier"] in ("A", "B")]
    dropped = [r for r in rule if r["why_not_counted"].startswith("dropped")]
    ok = [r for r in rule if not r["why_not_counted"].startswith("dropped")]
    counted = [r for r in cat if r["counted"] == "yes"]
    assert {r["designation"] for r in ok} == {r["designation"] for r in counted}
    print(f"catalogue rows: {len(cat)}")
    print(f"pass the counting rule (TNS reached with no match within 5 arcsec, and tier A or B): {len(rule)}; dropped as doubtful at the re-check: {len(dropped)}")
    for r in dropped:
        print(f"  {r['designation']} (tier {r['tier']}): {r['why_not_counted']}")
    re10 = [r for r in counted if r.get("tns_recheck_10as")]
    print(f"counted members in the later 10-arcsec TNS re-check: {len(re10)}; none within 10 arcsec: {sum('none within 10' in r['tns_recheck_10as'] for r in re10)}")
    for r in re10:
        if "none within 10" not in r["tns_recheck_10as"]:
            print(f"  {r['designation']}: {r['tns_recheck_10as']} (Gaia window {r['date_first']} to {r['date_last']})")
    print(f"counted: {len(counted)}"
          f"  = A {sum(r['tier'] == 'A' for r in counted)} + B {sum(r['tier'] == 'B' for r in counted)}")
    print(f"  of which the lead object, reinstated by hand: {sum(r['list'].startswith('lead') for r in counted)}")
    why = {}
    for r in cat:
        if r["counted"] != "yes":
            why[r["why_not_counted"]] = why.get(r["why_not_counted"], 0) + 1
    for k, v in sorted(why.items(), key=lambda kv: -kv[1]):
        print(f"not counted: {v:4d}  {k}")
    for reg in [k for k in cat[0] if k.startswith("reg_")]:
        vals = [r[reg] for r in counted]
        print(f"  {reg:28s} none: {vals.count('none'):3d}   not reached: {vals.count('not reached'):3d}   other: {len(vals) - vals.count('none') - vals.count('not reached')}")

    cl = read("clean_list_compact.csv")
    P = 22 / 25
    print("\nShare of real transients that had a published Gaia alert (clean list)")
    print("mean G      alerts  others  measured  real share  with alert  without")
    for lo, hi in [(0, 17.5), (17.5, 18), (18, 18.5), (18.5, 19), (19, 19.5), (0, 19.5)]:
        k = [r for r in cl if lo <= float(r["raw_g_mean_mag"]) < hi]
        A = sum(r["gaia_alert"] != "" for r in k)
        oth = [r for r in k if r["gaia_alert"] == ""]
        mea = [r for r in oth if r["measured"] == "1"]
        rs = sum(r["real_transient"] == "1" for r in mea) / len(mea)
        f = P * A / (P * A + len(oth) * rs)
        print(f"{lo:>4g}-{hi:<5g} {A:7d} {len(oth):7d} {len(mea):9d} {rs:11.3f} {f:11.3f} {1 - f:8.3f}")
    oth = [r for r in cl if r["gaia_alert"] == ""]
    scale = len(oth) / sum(r["measured"] == "1" for r in oth)
    print(f"\nBy era (others scaled by {scale:.3f} for the sources not measured)")
    for lab, ya, yb in [("2014-2015", 2014, 2015), ("2016", 2016, 2016), ("2017-2019", 2017, 2019)]:
        A = sum(r["gaia_alert"] != "" and ya <= 2000 + int(r["gaia_alert"][4:6]) <= yb for r in cl)
        R = sum(r["real_transient"] == "1" and r["date_first"] != "" and ya <= int(r["date_first"][:4]) <= yb for r in oth)
        f = P * A / (P * A + R * scale)
        print(f"{lab:10s} alerts {A:5d}   real transients without alert (measured) {R:4d}   with alert {f:.3f}   without {1 - f:.3f}")

    ep = read("lead_gaia_epoch_photometry.csv")
    vis = {}
    for r in ep:
        vis.setdefault(r["date"], []).append((float(r["t"]), float(r["g"])))
    days = sorted((sum(t for t, _ in v) / len(v), sum(g for _, g in v) / len(v), d) for d, v in vis.items())
    t0 = days[0][0]
    print("\nLead object, Gaia G per visit (mean of the transits of that date)")
    for t, g, d in days:
        print(f"  {d}  day {t - t0:6.1f}  G {g:.3f}")
    (ta, ga, _), (tb, gb, _), (tc, gc, _), _, (te, ge, _) = days
    print(f"  rise {ga - gb:.2f} mag in {tb - ta:.1f} days; fade {(gc - gb) / (tc - tb) * 100:.2f} mag per 100 days to day {tc - t0:.0f}, then {(ge - gc) / (te - tc) * 100:.1f} mag per 100 days")


if __name__ == "__main__":
    main()
