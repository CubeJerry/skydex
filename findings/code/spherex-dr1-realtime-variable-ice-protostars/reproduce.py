"""Zero-network, stdlib-only reproduction script for:
Two Real-Time Variable Solid-Ice Protostars Across Rosette and Vela
(NASA SPHEREx DR1 Pass 1 -> Pass 2 + 14-yr AllWISE/NEOWISE-R + 5 Same-Field Controls).

Usage:
    python3 findings/code/spherex-dr1-realtime-variable-ice-protostars/reproduce.py
    python3 findings/code/spherex-dr1-realtime-variable-ice-protostars/reproduce.py --json
"""
from __future__ import annotations

import csv
import json
import math
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _f(v: str) -> float:
    try:
        return float(v) if v not in ("", None, "nan", "NaN") else math.nan
    except ValueError:
        return math.nan


def robust_wm(rows: list[dict], fk: str = "f13", ek: str = "e13") -> tuple[float, float, int]:
    pts = [
        (r[fk], r[ek])
        for r in rows
        if r.get("bad_pix", 0) == 0 and math.isfinite(r[fk]) and math.isfinite(r[ek]) and r[ek] > 0
    ]
    if not pts:
        return math.nan, math.nan, 0
    vals = [p[0] for p in pts]
    errs = [p[1] for p in pts]
    if len(vals) >= 4:
        med = statistics.median(vals)
        mad = max(1.4826 * statistics.median([abs(v - med) for v in vals]), statistics.median(errs))
        kept = [(v, e) for v, e in pts if abs(v - med) <= 4.0 * mad]
        if len(kept) >= 2:
            vals = [p[0] for p in kept]
            errs = [p[1] for p in kept]
    etot = [math.hypot(e, 0.02 * abs(v)) for v, e in zip(vals, errs)]
    w = [1.0 / (e * e) for e in etot]
    sw = sum(w)
    return sum(wi * v for wi, v in zip(w, vals)) / sw, 1.0 / math.sqrt(sw), len(vals)


def measure_ices(rows: list[dict], fk: str = "f13", ek: str = "e13") -> dict:
    def ice_band(c1_lo: float, c1_hi: float, i_lo: float, i_hi: float, c2_lo: float, c2_hi: float, lam_c: float) -> dict:
        f1, e1, _ = robust_wm([r for r in rows if c1_lo <= r["wl"] <= c1_hi], fk, ek)
        f2, e2, _ = robust_wm([r for r in rows if c2_lo <= r["wl"] <= c2_hi], fk, ek)
        fi, ei, ni = robust_wm([r for r in rows if i_lo <= r["wl"] <= i_hi], fk, ek)
        if not (math.isfinite(f1) and math.isfinite(f2) and math.isfinite(fi)) or min(f1, f2, fi) <= 0:
            return {"tau": None, "tau_err": None, "snr_drop": None, "n_ice": ni}
        w1 = 0.5 * (c1_lo + c1_hi)
        w2 = 0.5 * (c2_lo + c2_hi)
        frac = (lam_c - w1) / (w2 - w1)
        fc = math.exp((1.0 - frac) * math.log(f1) + frac * math.log(f2))
        ec = fc * math.hypot((1.0 - frac) * e1 / f1, frac * e2 / f2)
        tau = -math.log(max(fi / fc, 1e-4))
        tau_err = math.hypot(ei / fi, ec / fc)
        snr_drop = (fc - fi) / math.hypot(ec, ei)
        return {
            "tau": round(tau, 3), "tau_err": round(tau_err, 3), "snr_drop": round(snr_drop, 2),
            "f_cont_mjy": round(fc / 1000.0, 3), "f_ice_mjy": round(fi / 1000.0, 3), "n_ice": ni,
        }

    return {
        "co2_4p27": ice_band(3.85, 4.10, 4.21, 4.33, 4.42, 4.60, 4.27),
        "h2o_3p05": ice_band(2.45, 2.75, 2.95, 3.16, 3.55, 3.85, 3.05),
    }


def student_t_two_tailed_p(t_abs: float, df: int) -> float:
    """Exact stdlib Student-t two-tailed p-value via numerical Simpson integration of t-PDF."""
    c = math.gamma(0.5 * (df + 1)) / (math.sqrt(df * math.pi) * math.gamma(0.5 * df))
    n = 400
    a, b = 0.0, 1.0 / max(t_abs, 1e-9)
    h = (b - a) / n
    def g(u: float) -> float:
        if u <= 0.0:
            return 0.0
        x = 1.0 / u
        return c * ((1.0 + (x * x) / df) ** (-0.5 * (df + 1))) / (u * u)
    s = g(a) + g(b)
    for i in range(1, n):
        s += (4.0 if i % 2 == 1 else 2.0) * g(a + i * h)
    return min(1.0, max(0.0, 2.0 * s * h / 3.0))


def matched_pass_shift(rows: list[dict], p1: list[float], p2: list[float], fk: str = "f13", ek: str = "e13") -> dict:
    s1 = [r for r in rows if p1[0] - 1.0 <= r["mjd"] <= p1[1] + 1.0]
    s2 = [r for r in rows if p2[0] - 1.0 <= r["mjd"] <= p2[1] + 1.0]
    ratios, errs_r, bins = [], [], []
    wl0 = 2.0
    while wl0 <= 4.79:
        if not ((2.90 <= wl0 <= 3.15) or (4.15 <= wl0 <= 4.30)):
            f1, e1, n1 = robust_wm([r for r in s1 if wl0 <= r["wl"] < wl0 + 0.25], fk, ek)
            f2, e2, n2 = robust_wm([r for r in s2 if wl0 <= r["wl"] < wl0 + 0.25], fk, ek)
            if n1 >= 1 and n2 >= 1 and f1 > 100.0 and f2 > 100.0:
                rat = (f2 - f1) / f1
                erat = math.hypot(e2 / f1, f2 * e1 / (f1 * f1))
                ratios.append(rat)
                errs_r.append(erat)
                bins.append({
                    "wl": round(wl0 + 0.125, 3),
                    "f1_mjy": round(f1 / 1000.0, 3),
                    "f2_mjy": round(f2 / 1000.0, 3),
                    "pct": round(rat * 100.0, 2),
                })
        wl0 = round(wl0 + 0.25, 4)
    w = [1.0 / (e * e) for e in errs_r]
    sw = sum(w)
    m_rat = sum(wi * r for wi, r in zip(w, ratios)) / sw
    e_rat = 1.0 / math.sqrt(sw)
    mean_r = sum(ratios) / len(ratios)
    var_r = sum((r - mean_r) ** 2 for r in ratios) / max(len(ratios) - 1, 1)
    emp_err = math.sqrt(var_r / len(ratios)) if len(ratios) >= 3 else e_rat
    cons_err = max(e_rat, emp_err)
    snr_c = m_rat / max(cons_err, 1e-6)
    p_single = student_t_two_tailed_p(abs(snr_c), max(len(ratios) - 1, 1))
    return {
        "shift_pct": round(m_rat * 100.0, 2),
        "err_formal_pct": round(e_rat * 100.0, 2),
        "err_conservative_pct": round(cons_err * 100.0, 2),
        "snr_conservative": round(snr_c, 2),
        "median_bin_pct": round(statistics.median(ratios) * 100.0, 2),
        "n_bins": len(ratios),
        "p_single_t": float(f"{p_single:.3e}"),
        "bins": bins,
    }


def neowise_stats(rows: list[dict]) -> dict:
    s = sorted(rows, key=lambda r: r["mjd"])
    visits = []
    cur = [s[0]]
    for r in s[1:]:
        if r["mjd"] - cur[-1]["mjd"] > 40.0:
            if len(cur) >= 3:
                visits.append((
                    statistics.median([x["mjd"] for x in cur]),
                    statistics.median([x["w1"] for x in cur]),
                    statistics.median([x["w2"] for x in cur]),
                ))
            cur = [r]
        else:
            cur.append(r)
    if len(cur) >= 3:
        visits.append((
            statistics.median([x["mjd"] for x in cur]),
            statistics.median([x["w1"] for x in cur]),
            statistics.median([x["w2"] for x in cur]),
        ))
    w1s = [v[1] for v in visits]
    w2s = [v[2] for v in visits]
    m1 = sum(w1s) / len(w1s)
    m2 = sum(w2s) / len(w2s)
    num = sum((a - m1) * (b - m2) for a, b in zip(w1s, w2s))
    den = math.sqrt(sum((a - m1) ** 2 for a in w1s) * sum((b - m2) ** 2 for b in w2s))
    return {
        "n_frames": len(s),
        "n_visits": len(visits),
        "dw1_mag": round(max(w1s) - min(w1s), 3),
        "dw2_mag": round(max(w2s) - min(w2s), 3),
        "w1_min": round(min(w1s), 3), "w1_max": round(max(w1s), 3),
        "w2_min": round(min(w2s), 3), "w2_max": round(max(w2s), 3),
        "corr_w1_w2": round(num / max(den, 1e-9), 3),
    }


def bin_spectrum(rows: list[dict], p_bounds: list[float]) -> list[list[float]]:
    sub = [r for r in rows if r.get("bad_pix", 0) == 0 and p_bounds[0] - 1.0 <= r["mjd"] <= p_bounds[1] + 1.0]
    edges = [1.80, 2.00, 2.20, 2.40, 2.60, 2.80, 2.95, 3.16, 3.35, 3.55, 3.75, 3.95, 4.12, 4.21, 4.33, 4.45, 4.65, 4.85, 5.02]
    pts = []
    for a, b in zip(edges[:-1], edges[1:]):
        fm, em, n = robust_wm([r for r in sub if a <= r["wl"] < b], "f13", "e13")
        if n >= 1 and math.isfinite(fm) and fm > 0:
            pts.append([round(0.5 * (a + b), 3), round(fm / 1000.0, 2), round(em / 1000.0, 2)])
    return pts


def main() -> None:
    meta = json.loads((HERE / "controls_and_metadata.json").read_text(encoding="utf-8"))
    n_trials = int(meta["sweep"]["allwise_red_var_hits"])

    l2_by_key: dict[tuple[str, str, str], list[dict]] = {}
    with open(HERE / "spherex_l2_all2.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            k = (r["target"], r["role"], r["source"])
            l2_by_key.setdefault(k, []).append({
                "mjd": _f(r["mjd"]), "wl": _f(r["wl_um"]),
                "f13": _f(r["flux13_ujy"]), "e13": _f(r["err13_ujy"]),
                "f16": _f(r["flux16_ujy"]), "e16": _f(r["err16_ujy"]),
                "bad_pix": int(r.get("bad_pix", 0)),
            })

    nw_by_tgt: dict[str, list[dict]] = {}
    with open(HERE / "neowise_all2.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            nw_by_tgt.setdefault(r["target"], []).append({
                "mjd": _f(r["mjd"]), "w1": _f(r["w1mpro"]), "w2": _f(r["w2mpro"]),
            })

    out_targets = []
    plot_series = []
    palette = {
        "J063908.35+061837.5": ("#b91c1c", "#f87171", "J063908 (Rosette)"),
        "J083649.73-422441.3": ("#0f766e", "#2dd4bf", "J083649 (Vela)"),
    }

    for t in meta["targets"]:
        desig = t["desig"]
        t_rows = l2_by_key[(desig, "target", desig)]
        p1, p2 = t["passes_mjd"][0], t["passes_mjd"][1]
        p1_rows = [r for r in t_rows if p1[0] - 1.0 <= r["mjd"] <= p1[1] + 1.0]
        p2_rows = [r for r in t_rows if p2[0] - 1.0 <= r["mjd"] <= p2[1] + 1.0]

        ices_all = measure_ices(t_rows)
        ices_p1 = measure_ices(p1_rows)
        ices_p2 = measure_ices(p2_rows)
        sh_r83 = matched_pass_shift(t_rows, p1, p2, "f13", "e13")
        sh_r101 = matched_pass_shift(t_rows, p1, p2, "f16", "e16")
        p_glob = -math.expm1(n_trials * math.log1p(-min(sh_r83["p_single_t"], 1.0 - 1e-15)))

        ctrls = []
        for cm in t["controls"]:
            c_rows = l2_by_key[(desig, "control", cm["name"])]
            c_sh = matched_pass_shift(c_rows, p1, p2, "f13", "e13")
            c_ice = measure_ices(c_rows)
            ctrls.append({
                "name": cm["name"], "sep_as": cm["sep_as"], "w2_mag": cm["w2_mag"],
                "n_frames": len(c_rows),
                "shift_pct": c_sh["shift_pct"], "err_conservative_pct": c_sh["err_conservative_pct"],
                "snr_conservative": c_sh["snr_conservative"], "co2_tau": c_ice["co2_4p27"]["tau"],
            })

        nw = neowise_stats(nw_by_tgt[desig])
        p1_yr = round(1858.879 + 0.5 * (p1[0] + p1[1]) / 365.25, 2)
        p2_yr = round(1858.879 + 0.5 * (p2[0] + p2[1]) / 365.25, 2)
        n_bad = sum(1 for r in t_rows if r.get("bad_pix", 0) == 1)

        out_targets.append({
            "desig": desig, "name": t["name"], "cloud": t["cloud"],
            "ra_deg": t["ra_deg"], "dec_deg": t["dec_deg"], "l_deg": t["l_deg"], "b_deg": t["b_deg"],
            "n_l2_frames": len(t_rows), "n_bad_pix_flagged": n_bad,
            "pass1_yr": p1_yr, "pass2_yr": p2_yr,
            "ices_all": ices_all, "ices_p1": ices_p1, "ices_p2": ices_p2,
            "shift_r83": sh_r83, "shift_r101_pct": sh_r101["shift_pct"], "shift_r101_snr": sh_r101["snr_conservative"],
            "p_global_n55": float(f"{p_glob:.3e}"),
            "controls": ctrls, "neowise": nw,
            "allwise": {
                "w1": t["allwise_w1"], "w2": t["allwise_w2"], "w3": t["allwise_w3"], "w4": t["allwise_w4"],
                "w1_w2": t["allwise_w1_w2"], "w2_w3": t["allwise_w2_w3"], "w3_w4": t["allwise_w3_w4"],
            },
            "ls_fap": t["ls_fap"],
        })

        # Plot BOTH J063908 (Pass 1 & 2) AND J083649 (Pass 1 & 2) for 100% cutout-graph parity!
        c_hi, c_lo, short_nm = palette[desig]
        plot_series.append({
            "label": f"{short_nm} Pass 1 ({p1_yr:.2f})", "color": c_hi, "style": "line",
            "points": bin_spectrum(t_rows, p1),
        })
        plot_series.append({
            "label": f"{short_nm} Pass 2 ({p2_yr:.2f}, {sh_r83['shift_pct']:+.1f}%)", "color": c_lo, "style": "points",
            "points": bin_spectrum(t_rows, p2),
        })

    out = {
        "n_trials_allwise": n_trials,
        "targets": out_targets,
        "plot": {
            "mode": "spectrum",
            "title": "NASA SPHEREx DR1 Real-Time Dimming & Solid H2O/CO2 Ice Spectra (Rosette & Vela)",
            "x_label": "Wavelength (µm)",
            "y_label": "Flux density Fν (mJy)",
            "invert_y": False,
            "x_min": 1.8,
            "x_max": 5.05,
            "y_min": 0,
            "y_max": 9.8,
            "legend_pos": "top-left",
            "annotations": [
                {"x": 3.05, "y": 2.9, "text": "3.05 µm H2O ice", "align": "center", "color": "#0f766e"},
                {"x": 4.27, "y": 7.6, "text": "4.27 µm CO2 ice", "align": "center", "color": "#b91c1c"},
            ],
            "series": plot_series,
        },
    }

    if "--json" in sys.argv:
        print(json.dumps(out, indent=2))
        return

    for t in out_targets:
        sh = t["shift_r83"]; co2 = t["ices_all"]["co2_4p27"]; h2o = t["ices_all"]["h2o_3p05"]; nw = t["neowise"]
        c_str = ", ".join(f"{c['shift_pct']:+.2f}%+/-{c['err_conservative_pct']:.2f}%" for c in t["controls"])
        print(f"{t['name']} ({t['cloud']}, {t['n_l2_frames']} L2 frames, bad_pix={t['n_bad_pix_flagged']}): "
              f"P1({t['pass1_yr']})->P2({t['pass2_yr']}) = {sh['shift_pct']:+.2f}% +/- {sh['err_conservative_pct']:.2f}% ({sh['snr_conservative']}sig, r10.1={t['shift_r101_pct']:+.2f}%, p_global={t['p_global_n55']:.2e}) | "
              f"H2O tau={h2o['tau']} ({h2o['snr_drop']}sig), CO2 tau={co2['tau']} ({co2['snr_drop']}sig) | "
              f"NEOWISE dW1={nw['dw1_mag']}, dW2={nw['dw2_mag']}, r={nw['corr_w1_w2']} | Ctrls=[{c_str}]")


if __name__ == "__main__":
    main()
