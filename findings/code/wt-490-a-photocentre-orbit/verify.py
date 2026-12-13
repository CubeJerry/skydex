#!/usr/bin/env python3
"""Offline verification for WT 490 A (Gaia DR4 6098960006792082432)."""
import csv
import json
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent

def rms(vals):
    return math.sqrt(sum(v * v for v in vals) / len(vals))

def main():
    fits = json.loads((HERE / "fits.json").read_text())
    f77 = fits["77"]
    print(
        f"Full 75/77 weighted fit: P={f77['period_d']:.2f} d, e={f77['ecc']:.3f}, "
        f"a0={f77['campbell']['a0_mas']:.2f} mas, i={f77['campbell']['inc_deg']:.1f} deg, "
        f"plx={f77['parallax_mas']:.3f}+/-{f77['parallax_err_mas']:.3f} mas"
    )
    print(
        f"Thiele-Innes (mas): A={f77['ti']['A']:.3f}, B={f77['ti']['B']:.3f}, "
        f"F={f77['ti']['F']:.3f}, G={f77['ti']['G']:.3f}"
    )

    with (HERE / "transits.csv").open() as f:
        transits = list(csv.DictReader(f))
    t55_last = float(transits[54]["day_from_J2017.5_TCB"])
    test_gap30 = [r for r in transits[55:] if float(r["day_from_J2017.5_TCB"]) >= t55_last + 30.0]
    first_gap = float(test_gap30[0]["day_from_J2017.5_TCB"]) - t55_last
    for col, label in [
        ("orbit55_mas", "Orbit"),
        ("single55_mas", "Single-star"),
        ("accel55_mas", "Acceleration"),
        ("scan55_mas", "Scan-angle 2nd harm"),
    ]:
        err = [float(r["along_scan_mas"]) - float(r[col]) for r in test_gap30]
        print(f"55-visit -> {len(test_gap30)} test visits (>={first_gap:.1f} d gap) {label:20s}: RMS = {rms(err):.2f} mas")

    with (HERE / "robustness.csv").open() as f:
        rob = list(csv.DictReader(f))
    omits = [r for r in rob if r["choice"].startswith("omit_")]
    p_lo, p_hi = min(float(r["P"]) for r in omits), max(float(r["P"]) for r in omits)
    a_lo, a_hi = min(float(r["a0"]) for r in omits), max(float(r["a0"]) for r in omits)
    print(f"8-block leave-one-out sensitivity: P={p_lo:.1f}-{p_hi:.1f} d, a0={a_lo:.2f}-{a_hi:.2f} mas")

    with (HERE / "forecast.csv").open() as f:
        fc = {r["date_TCB_00h"]: r for r in csv.DictReader(f)}
    y28 = fc["2028-04-15"]
    print(
        f"2027-04-15 -> 2028-04-15 forecast (A rel. B): "
        f"orbit=({float(y28['orbit_east_mas']):+.2f} E, {float(y28['orbit_north_mas']):+.2f} N) mas vs "
        f"baseline=({float(y28['baseline_east_mas']):+.2f} E, {float(y28['baseline_north_mas']):+.2f} N) mas"
    )
    bw = json.loads((HERE / "blind_wild.json").read_text())
    e_lo, e_med, e_hi = [v[0] for v in bw["2028_minus_2027_with_2mas_per_epoch"]]
    n_lo, n_med, n_hi = [v[1] for v in bw["2028_minus_2027_with_2mas_per_epoch"]]
    print(
        f"Blind wild bootstrap (n={bw['n']}, +2 mas/epoch): "
        f"P=[{bw['P_percentiles'][0]:.1f}, {bw['P_percentiles'][1]:.1f}, {bw['P_percentiles'][2]:.1f}] d; "
        f"2028-2027 dE=[{e_lo:.1f}, {e_med:.1f}, {e_hi:.1f}], dN=[{n_lo:.1f}, {n_med:.1f}, {n_hi:.1f}] mas"
    )

if __name__ == "__main__":
    main()
