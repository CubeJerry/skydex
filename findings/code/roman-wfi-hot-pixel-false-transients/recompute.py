"""Recompute the numbers quoted in the entry from the attached tables (Python 3, standard library only).

Run from the repository root:  python3 findings/code/roman-wfi-hot-pixel-false-transients/recompute.py
"""
import csv
import math
import os
import statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))


def rows(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


cat = rows("catalog.csv")
conv = {(r["detector"], r["filter"]): (float(r["mjysr_per_dn_s"]), float(r["pixel_area_sr"])) for r in rows("conversion_factors.csv")}
hist = rows("pixel_rate_history.csv")
se = rows("single_exposure_detections.csv")
tw = rows("twin_positions.csv")

print("1. Colour of a constant count rate, F158 - F184 = 2.5 log10(conv_F184 / conv_F158)")
for c in cat:
    d = c["detector"]
    pred = 2.5 * math.log10(conv[(d, "F184")][0] / conv[(d, "F158")][0])
    assert abs(pred - float(c["predicted_f158_minus_f184"])) < 2e-3
    print(f"   case {c['case']} {d}: predicted {pred:.3f}, observed {c['observed_f158_minus_f184_29oct']}  ({c['attribution']})")

print("2. Detector position in the three exposures of 29 Oct")
for c in cat:
    s = [r for r in se if r["case"] == c["case"] and int(r["visit"]) == 9001]
    hit = [r for r in s if r["matched"] == "True"]
    if len(hit) >= 2:
        sx = st.pstdev(float(r["x_psf"]) for r in hit)
        sy = st.pstdev(float(r["y_psf"]) for r in hit)
        mv = max(math.hypot(float(a["pred_x"]) - float(b["pred_x"]), float(a["pred_y"]) - float(b["pred_y"])) for a in s for b in s)
        print(f"   case {c['case']}: {len(hit)} of {len(s)} detected; scatter {math.hypot(sx, sy):.3f} px; a sky-fixed source would move {mv:.2f} px; flags {sorted(set(r['imflags'] for r in hit))}")
    else:
        print(f"   case {c['case']}: {len(hit)} of {len(s)} detected; flags {sorted(set(r['imflags'] for r in hit))}")
allhit = [r for r in se if r["matched"] == "True"]
print(f"   all matched single-exposure detections: {len(allhit)}; with HOT or WARM set: {sum(1 for r in allhit if int(float(r['imflags'])) & (2048 | 4096))}")

print("3. Catalogue flux of 29 Oct as a count rate, against the pixel's own excess")
for c in cat:
    k, area = conv[(c["detector"], "F158")]
    njy = 3631e9 * 10 ** (-0.4 * float(c["f158_mag_29oct"]))
    rate = njy / (k * 1e6 * area * 1e9)
    print(f"   case {c['case']}: F158 {c['f158_mag_29oct']} = {njy:.0f} nJy = {rate:.2f} DN/s; pixel reads {c['pixel_excess_dn_s_29oct_f184_exposure']} DN/s above neighbours")

print("4. Pixel level per period (median of plotted measurements; the 28 Nov exposures are left out)")
per = (("to 22 Sep", 0, 22), ("28 Sep-20 Oct", 26, 49.5), ("22 Oct-18 Nov", 51, 79), ("from 29 Nov", 89, 999))
for c in cat:
    h = [r for r in hist if r["case"] == c["case"] and r["plotted"] == "True"]
    out = []
    for name, a, b in per:
        v = [float(r["excess_dn_s"]) for r in h if a <= float(r["days_since_2026_09_01"]) < b]
        out.append(f"{name}: {st.median(v):.2f} (n={len(v)})" if v else f"{name}: n/a")
    print(f"   case {c['case']} {c['detector']} ({c['pixel_x']}, {c['pixel_y']}): " + "; ".join(out))
print(f"   plotted measurements: {sum(1 for r in hist if r['plotted'] == 'True')} of {len(hist)}")

print("5. Twins after the roll change")
n7 = sum(1 for c in cat if c["twin_mag_07nov"])
n1 = sum(1 for c in cat if c["twin_mag_01dec"])
print(f"   twin within 4 px of the prediction on 7 Nov: {n7} of {len(cat)}; on 1 Dec: {n1} of {len(cat)}")
for c in cat:
    t = [r for r in tw if r["case"] == c["case"] and r["visit"] == "12003001001001" and r["exposure"] == "1"][0]
    before = [t["catalogue_14oct"], t["catalogue_29oct"], t["catalogue_06nov"]]
    s = [r for r in tw if r["case"] == c["case"] and r["visit"] == "09001001001001" and r["exposure"] == "1"][0]
    after = [s["catalogue_07nov"], s["catalogue_01dec"]]
    print(f"   case {c['case']}: twin {c['twin_distance_arcsec']} arcsec away; at the twin spot before the roll: {before}; at the original spot after the roll: {after}; "
          f"twin 7 Nov {c['twin_mag_07nov'] or 'none'} ({c['twin_offset_px_07nov'] or '-'} px), 1 Dec {c['twin_mag_01dec'] or 'none'}")
    assert all(b.startswith("none") for b in before) and all(a.startswith("none") for a in after)
c2 = [c for c in cat if c["case"] == "2"][0]
c3 = [c for c in cat if c["case"] == "3"][0]
print(f"   case 2: pixel {c2['pixel_level_22oct_18nov']} -> {c2['pixel_level_from_29nov']} DN/s predicts {2.5 * math.log10(float(c2['pixel_level_22oct_18nov']) / float(c2['pixel_level_from_29nov'])):+.2f} mag; twin changed {float(c2['twin_mag_01dec']) - float(c2['twin_mag_07nov']):+.2f} mag")
print(f"   case 3: pixel {c3['pixel_level_22oct_18nov']} -> {c3['pixel_level_from_29nov']} DN/s predicts {2.5 * math.log10(float(c3['pixel_level_22oct_18nov']) / float(c3['pixel_level_from_29nov'])):+.2f} mag; twin changed {float(c3['twin_mag_01dec']) - float(c3['twin_mag_07nov']):+.2f} mag")

print("6. The same pixels at the other pointings of the 29 Oct visit (exposures 4-12)")
n_pos = n_none = 0
for c in cat:
    seen = {}
    for r in tw:
        if r["case"] == c["case"] and r["visit"] == "09001001001001" and int(r["exposure"]) > 3:
            seen.setdefault((int(r["exposure"]) - 1) // 3, []).append(r["catalogue_29oct"])
    for g, v in sorted(seen.items()):
        n_pos += 1
        n_none += all(x.startswith("none") for x in v)
    print(f"   case {c['case']}: {len(seen)} other pointings tabulated; catalogue of 29 Oct there: {sorted(set(x for v in seen.values() for x in v))}")
print(f"   positions tabulated: {n_pos}; with nothing within 4 px: {n_none}")
