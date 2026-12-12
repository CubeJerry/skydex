#!/usr/bin/env python3
"""Recompute the headline numbers of the entry from the attached tables (Python 3 standard library only).

    python3 findings/code/sn-ia-time-dilation-z-gt-1p2/recompute.py            # numbers
    python3 findings/code/sn-ia-time-dilation-z-gt-1p2/recompute.py --points   # the plotted points

Reads, from its own folder:
  hst_per_object.csv     one row per HST supernova (per-object exponent q, its error, the lever arm)
  note_summary.json      stored results of the full analysis (simulation calibration, systematic terms, DES result)
  des_width_persn.csv    one row per DES supernova: ln(width relative to z = 0) and redshift (for the plot only)

What this script does and does not check.  It redoes the last step: the weighted mean of the per-object
exponents, the calibration on simulations, the subsets, the systematic sum and the DES + HST combination.
It does NOT refit any light curve; that needs the public photometry and the scripts in scripts/.
The per-object values in the CSV are rounded to three decimals, so results agree with the stored ones to
about 0.002, not exactly.
"""
import csv
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SIG_LNW = 0.10          # intrinsic scatter of ln(width) per supernova, as in the analysis


def rows():
    out = []
    with open(os.path.join(HERE, "hst_per_object.csv"), newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            for k in ("z", "z_err", "z_reference", "expected_ratio_b1", "width_ratio", "width_ratio_err", "exponent_q", "exponent_q_err"):
                r[k] = float(r[k])
            for k in ("secure_redshift", "measurable", "coverage_sample"):
                r[k] = r[k] == "True"
            out.append(r)
    return out


def mean_b(rs):
    """Weighted mean of q with weights 1/(e_q^2 + (0.10/lever)^2), lever = ln[(1+z)/(1+z_ref)]."""
    sw = swq = 0.0
    for r in rs:
        lever = math.log(r["expected_ratio_b1"])
        w = 1.0 / (r["exponent_q_err"] ** 2 + (SIG_LNW / lever) ** 2)
        sw += w
        swq += w * r["exponent_q"]
    return swq / sw, 1.0 / math.sqrt(sw)


def des_bins():
    """Mean ln(width) of the DES supernovae in the redshift bins of the note's Figure 1."""
    x, y = [], []
    with open(os.path.join(HERE, "des_width_persn.csv"), newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            x.append(1.0 + float(r["z"]))
            y.append(float(r["lnw"]))
    edges = [1.07, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.86]
    out = []
    for a, b in zip(edges[:-1], edges[1:]):
        k = [i for i in range(len(x)) if a <= x[i] < b]
        if len(k) < 8:
            continue
        mx = math.exp(sum(math.log(x[i]) for i in k) / len(k))
        my = sum(y[i] for i in k) / len(k)
        sd = math.sqrt(sum((y[i] - my) ** 2 for i in k) / (len(k) - 1))
        me = sd / math.sqrt(len(k))
        # error bar: half the distance between exp(my + me) and exp(my - me)
        out.append((mx, math.exp(my), 0.5 * (math.exp(my + me) - math.exp(my - me)), len(k)))
    return out, len(x)


def main():
    S = json.load(open(os.path.join(HERE, "note_summary.json"), encoding="utf-8"))
    sim = S["validation"]["hst_sim"]
    slope = sim["b1"] - sim["b0"]

    def cal(b):
        return (b - sim["b0"]) / slope

    rs = rows()
    m = [r for r in rs if r["measurable"]]
    sets = [
        ("HST, all measurable", m, S["hst_all"]),
        ("HST, secure redshift", [r for r in m if r["secure_redshift"]], S["hst_secure"]),
        ("HST, secure redshift and coverage", [r for r in m if r["coverage_sample"]], S["hst_secure_coverage"]),
        ("HST, z > 1.5", [r for r in m if r["z"] > 1.5], S["hst_z_gt_1p5"]),
    ]
    if "--points" in sys.argv:
        bD = S["des"]["b"]
        for sec in (True, False):
            print("HST,", "secure redshift" if sec else "photometric or low-precision redshift")
            for r in m:
                if r["secure_redshift"] == sec:
                    f = (1 + r["z_reference"]) ** bD
                    print(f"  - [{1 + r['z']:.4f}, {f * r['width_ratio']:.4f}, {f * r['width_ratio_err']:.4f}]   # {r['name']}")
        bins, n = des_bins()
        print(f"DES, mean in redshift bins ({n} supernovae)")
        for mx, my, me, k in bins:
            print(f"  - [{mx:.4f}, {my:.4f}, {me:.4f}]   # {k} supernovae")
        return
    print(f"{len(rs)} supernovae in the table, {len(m)} measurable")
    print(f"simulation calibration: b = 0 returns {sim['b0']:.3f} ± {sim['b0_sd']:.3f}, b = 1 returns {sim['b1']:.3f} ± {sim['b1_sd']:.3f}")
    print(f"{'sample':38s} {'N':>3s} {'raw':>7s} {'b':>7s} {'stat':>7s}   stored b, stat")
    for name, sel, st in sets:
        b, e = mean_b(sel)
        print(f"{name:38s} {len(sel):3d} {b:7.3f} {cal(b):7.3f} {e / slope:7.3f}   {st['b']:.3f}, {st['stat']:.3f}")
    sys_terms = S["hst_all"]["sys_terms"]
    tot = math.sqrt(sum(v * v for v in sys_terms.values()))
    print("\nsystematic terms (HST):")
    for k, v in sys_terms.items():
        print(f"  {v:.3f}  {k}")
    print(f"  quadrature sum {tot:.3f}   (stored {S['hst_all']['sys']:.3f})")
    b, e = mean_b(m)
    bh, sh = cal(b), e / slope
    total = math.hypot(sh, tot)
    print(f"\nHST: b = {bh:.3f} ± {sh:.3f} (stat) ± {tot:.3f} (sys); total ± {total:.3f}; {bh / total:.1f} sigma from b = 0, {(bh - 1) / total:+.1f} sigma from b = 1")
    d = S["des"]
    wd, wh = 1 / d["stat"] ** 2, 1 / sh ** 2
    bc = (wd * d["b"] + wh * bh) / (wd + wh)
    sc = 1 / math.sqrt(wd + wh)
    sysc = (wd * d["sys"] + wh * tot) / (wd + wh)
    print(f"DES alone (stored, not recomputed here): b = {d['b']:.3f} ± {d['stat']:.3f} ± {d['sys']:.3f}, N = {d['n']}")
    print(f"DES + HST: b = {bc:.3f} ± {sc:.3f} (stat) ± {sysc:.3f} (sys)   (stored {S['combined']['b']:.3f} ± {S['combined']['stat']:.3f} ± {S['combined']['sys']:.3f})")
    v = S["validation"]["injected_real_des"]
    print("injected exponent on real DES light curves (stored): " + ", ".join(f"compress by (1+z)^{k} -> {x:.3f}" for k, x in v.items()))


if __name__ == "__main__":
    main()
