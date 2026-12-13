#!/usr/bin/env python3
"""Offline verification for TIC 256563947 (Gaia DR4 2247356107380923776)."""
import csv
import math
import pathlib
import statistics

HERE = pathlib.Path(__file__).resolve().parent

def main():
    with (HERE / "minima.csv").open() as f:
        minima = list(csv.DictReader(f))
    prim = [r for r in minima if r["family"] == "I"]
    sec = [r for r in minima if r["family"] == "II"]
    xs = [float(r["cycle"]) for r in prim]
    ys = [float(r["BJD_TDB"]) for r in prim]
    mx, my = statistics.mean(xs), statistics.mean(ys)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    intercept = my - slope * mx
    oc_min = [abs((y - (intercept + slope * x)) * 1440.0) for x, y in zip(xs, ys)]
    rms_min = math.sqrt(sum(v * v for v in oc_min) / len(oc_min))

    with (HERE / "ztf_exposures.csv").open() as f:
        ztf = list(csv.DictReader(f))
    nights = set(r["MJD_day"] for r in ztf)
    hw15_I, hw15_II = 0.31758, 0.26879
    hw6_I, hw6_II = 2.8 * 0.01881172, 2.8 * 0.00194575

    def tally(hw1, hw2, col1, col2, chi_max=None):
        dip_nights, hit_nights, hit_I, hit_II, sampled_nights = set(), set(), set(), set(), set()
        for r in ztf:
            chi = float(r["chi"])
            if chi_max is not None and chi >= chi_max:
                continue
            d = r["MJD_day"]
            dmag = float(r["dmag"])
            in1 = abs(float(r[col1])) <= hw1
            in2 = abs(float(r[col2])) <= hw2
            if in1 or in2:
                sampled_nights.add(d)
            if dmag > 0.10:
                dip_nights.add(d)
                if in1 or in2:
                    hit_nights.add(d)
                if in1:
                    hit_I.add(d)
                if in2:
                    hit_II.add(d)
        return len(sampled_nights), len(hit_nights), len(dip_nights), len(hit_I), len(hit_II)

    t15_all = tally(hw15_I, hw15_II, "t15_I_d", "t15_II_d")
    t15_chi3 = tally(hw15_I, hw15_II, "t15_I_d", "t15_II_d", chi_max=3.0)
    t6_pub = tally(hw6_I, hw6_II, "t6_I_d", "t6_II_d")
    t6_same_w = tally(hw15_I, hw15_II, "t6_I_d", "t6_II_d")

    with (HERE / "gaia_epochs.csv").open() as f:
        gaia = list(csv.DictReader(f))
    gaia_dips = [r for r in gaia if float(r["delta_G"]) > 0.05]
    gaia_dips_in_15 = [
        r for r in gaia_dips
        if abs(float(r["t15_I_d"])) <= hw15_I or abs(float(r["t15_II_d"])) <= hw15_II
    ]

    with (HERE / "forecasts.csv").open() as f:
        fc = list(csv.DictReader(f))
    out15_I = [r for r in fc if r["family"] == "1" and r["out15"] == "1"]
    out15_II = [r for r in fc if r["family"] == "2" and r["out15"] == "1"]
    dip_out15_I = sum(1 for r in out15_I if float(r["best_case_min_SAP"]) < 0.90)
    dip_out15_II = sum(1 for r in out15_II if float(r["best_case_min_SAP"]) < 0.90)

    print(f"TESS primary minima: {len(prim)}, secondary minima: {len(sec)}")
    print(f"Linear TESS period: {slope:.6f} d, T0(BJD_TDB): {intercept:.5f}, RMS O-C: {rms_min:.2f} min")
    print(f"ZTF catflags=0 exposures: {len(ztf)} across {len(nights)} UTC dates")
    print(f"Frozen TESS 15.681 d on ZTF (>0.10 mag): {t15_all[1]}/{t15_all[2]} dates ({t15_all[3]} I, {t15_all[4]} II) in {t15_all[0]} sampled dates")
    print(f"Frozen TESS 15.681 d on ZTF (chi<3):     {t15_chi3[1]}/{t15_chi3[2]} dates")
    print(f"Gaia 6.044 d published widths on ZTF:    {t6_pub[1]}/{t6_pub[2]} dates in {t6_pub[0]} sampled dates")
    print(f"Gaia 6.044 d w/ TESS widths on ZTF:      {t6_same_w[1]}/{t6_same_w[2]} dates in {t6_same_w[0]} sampled dates")
    print(f"Gaia G dips (>0.05 mag): {len(gaia_dips)} total, {len(gaia_dips_in_15)}/{len(gaia_dips)} inside 15.681 d windows")
    print(f"TESS SAP dips (<0.90) inside Gaia 6.044 d cores outside 15.681 d masks: {dip_out15_I}/{len(out15_I)} I, {dip_out15_II}/{len(out15_II)} II")

if __name__ == "__main__":
    main()
