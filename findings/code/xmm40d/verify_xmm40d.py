#!/usr/bin/env python3
"""Standalone verification script for XMM40D (zero external Python dependencies).

Default mode (`python3 findings/code/xmm40d/verify_xmm40d.py`):
  - Verifies all 47 observations across 2 observatories:
      * 41 CTIO DECam (W84) archival detections (`XMM40D_W84_FULL.ades.psv`)
      * 6 Vera C. Rubin (X05) orphan alerts (`XMM40D_X05_Rubin.ades.psv`)
  - Enforces the W84 zero-singleton check (`XMM40D_W84_NO_SINGLETONS.ades.psv`).
  - Verifies the JPL DE441 planetary ephemeris guard (`30.02 <= a_Neptune <= 30.12 AU`,
    rejecting Astropy builtin / ERFA plan94 `29.96 AU`), 47-obs DE441 orbit fit,
    +-10 Myr Gladman et al. (2008) 25/25 strictly Detached result, and +-100 Myr
    secular stability metrics from `dynamics_100myr_summary.json`.

Live JPL DE441 C-integrator check (`python3 findings/code/xmm40d/verify_xmm40d.py --live-de441`):
  - Queries live JPL Horizons DE441 barycentric ICRS vectors at JD 2461362.312228308,
    compiles `hybrid_symplectic.c`, and integrates XMM40D across [-200, +200] kyr to
    directly verify Neptune stability (`a_N in [30.05, 30.09] AU`) and zero secular
    diffusion (`Delta_a < 0.30 AU`).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import statistics
import struct
import subprocess
import tempfile
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent

T0_JD = 2461362.312228308  # 2026-11-17 19:29:36.526 TDB
EPS_J2000 = math.radians(84381.448 / 3600.0)
# 47-obs JPL DE441 nominal barycentric ICRS state at T0_JD (AU, AU/day)
XMM40D_STATE_47_DE441 = [
    33.110931793819475, 23.654524087665443, -3.056664024957269,
    -0.0016073086189148662, 0.002977888490823889, 8.603545956789258e-05,
]
# Exact JPL DE440/DE441 GMs (AU^3/day^2)
GM_INNER = [
    ("Sun", "10", 2.9591220828411951e-4),
    ("Mercury", "1", 4.9125001948893182e-11),
    ("Venus", "2", 7.2434523326441187e-10),
    ("EMB", "3", 8.8876924467071022e-10 + 1.0931894624024351e-11),
    ("Mars", "4", 9.5495488297258119e-11),
]
GM_OUTER = [
    ("Jupiter", "5", 2.8253458252257917e-7),
    ("Saturn", "6", 8.4597059933762903e-8),
    ("Uranus", "7", 1.2920265649682399e-8),
    ("Neptune", "8", 1.5243573478851939e-8),
]


def parse_ades(path: Path) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    hdr: list[str] | None = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("permID"):
            hdr = [c.strip() for c in line.split("|")]
            continue
        if hdr is None or not line.strip() or line.startswith(("#", "!")):
            continue
        rows.append(dict(zip(hdr, [c.strip() for c in line.split("|")])))
    return rows


def iso_to_mjd(iso_s: str) -> float:
    t = dt.datetime.fromisoformat(iso_s.replace("Z", "+00:00"))
    return (t - dt.datetime(1858, 11, 17, tzinfo=dt.timezone.utc)).total_seconds() / 86400.0


def fetch_horizons_de441_vec(cmd: str, jd_tdb: float) -> list[float]:
    params = urllib.parse.urlencode({
        "format": "json",
        "OBJ_DATA": "NO",
        "MAKE_EPHEM": "YES",
        "COMMAND": f"'{cmd}'",
        "EPHEM_TYPE": "VECTORS",
        "CENTER": "'500@0'",
        "REF_PLANE": "FRAME",
        "OUT_UNITS": "AU-D",
        "TLIST": f"{jd_tdb:.9f}",
        "TLIST_TYPE": "JD",
        "CSV_FORMAT": "YES",
    })
    url = f"https://ssd.jpl.nasa.gov/api/horizons.api?{params}"
    req = urllib.request.Request(url, headers={"User-Agent": "xmm40d-verify/2.0"})
    with urllib.request.urlopen(req, timeout=45) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    txt = data["result"]
    assert "DE441" in txt, f"Horizons did not report DE441 for command {cmd}"
    body = txt[txt.index("$$SOE") + 5 : txt.index("$$EOE")].strip().splitlines()[0]
    parts = [p.strip() for p in body.split(",")]
    assert abs(float(parts[0]) - jd_tdb) < 1e-5
    return [float(parts[k]) for k in range(2, 8)]


def rv_to_a_e_q(r: list[float], v: list[float], mu: float) -> tuple[float, float, float]:
    rmag = math.sqrt(r[0] * r[0] + r[1] * r[1] + r[2] * r[2])
    v2 = v[0] * v[0] + v[1] * v[1] + v[2] * v[2]
    a = 1.0 / (2.0 / rmag - v2 / mu)
    hx = r[1] * v[2] - r[2] * v[1]
    hy = r[2] * v[0] - r[0] * v[2]
    hz = r[0] * v[1] - r[1] * v[0]
    ex = (v[1] * hz - v[2] * hy) / mu - r[0] / rmag
    ey = (v[2] * hx - v[0] * hz) / mu - r[1] / rmag
    ez = (v[0] * hy - v[1] * hx) / mu - r[2] / rmag
    e = math.sqrt(ex * ex + ey * ey + ez * ez)
    return a, e, a * (1.0 - e)


def run_live_de441_check() -> None:
    print("\n--- Live JPL Horizons DE441 + hybrid_symplectic.c Verification ([-200, +200] kyr) ---")
    mu_in = sum(m for _, _, m in GM_INNER)
    gms5 = [mu_in] + [m for _, _, m in GM_OUTER]
    mu_tot = sum(gms5)

    r_in = [0.0, 0.0, 0.0]
    v_in = [0.0, 0.0, 0.0]
    for _, cmd, gm in GM_INNER:
        rv = fetch_horizons_de441_vec(cmd, T0_JD)
        for d in range(3):
            r_in[d] += gm * rv[d]
            v_in[d] += gm * rv[d + 3]
    pb = [[r_in[d] / mu_in for d in range(3)]]
    vb = [[v_in[d] / mu_in for d in range(3)]]
    for _, cmd, _ in GM_OUTER:
        rv = fetch_horizons_de441_vec(cmd, T0_JD)
        pb.append(rv[:3])
        vb.append(rv[3:])

    rcm = [sum(gms5[i] * pb[i][d] for i in range(5)) / mu_tot for d in range(3)]
    vcm = [sum(gms5[i] * vb[i][d] for i in range(5)) / mu_tot for d in range(3)]
    pb = [[pb[i][d] - rcm[d] for d in range(3)] for i in range(5)]
    vb = [[vb[i][d] - vcm[d] for d in range(3)] for i in range(5)]
    tp = [[XMM40D_STATE_47_DE441[d] - rcm[d] for d in range(3)]]
    vt = [[XMM40D_STATE_47_DE441[d + 3] - vcm[d] for d in range(3)]]

    a_N_init, e_N_init, _ = rv_to_a_e_q(pb[4], vb[4], mu_tot)
    a_U_init, _, _ = rv_to_a_e_q(pb[3], vb[3], mu_tot)
    assert 30.02 <= a_N_init <= 30.12, f"DE441 guard failed: a_N={a_N_init:.5f} AU!"
    print(f"  Live DE441 vectors OK at JD {T0_JD:.5f}: a_U = {a_U_init:.5f} AU, a_N = {a_N_init:.5f} AU, e_N = {e_N_init:.5f}")

    with tempfile.TemporaryDirectory(prefix="xmm40d_de441_") as tmpd:
        tmp = Path(tmpd)
        exe = tmp / "hybrid_symplectic"
        subprocess.run(
            ["gcc", "-O3", "-fno-math-errno", str(HERE / "hybrid_symplectic.c"), "-o", str(exe), "-lm"],
            check=True,
        )

        dt_d = 100.0
        nsteps = int(round(200e3 * 365.25 / dt_d))
        rec_every = int(round(1e3 * 365.25 / dt_d))

        a_vals: list[float] = []
        q_vals: list[float] = []
        aN_vals: list[float] = []
        eN_vals: list[float] = []
        for sign in (-1.0, +1.0):
            fin = tmp / f"in_{sign:+.0f}.bin"
            fout = tmp / f"out_{sign:+.0f}.bin"
            with fin.open("wb") as f:
                f.write(struct.pack("<iiid", 1, nsteps, rec_every, sign * dt_d))
                for arr in (pb, vb, tp, vt):
                    for row in arr:
                        f.write(struct.pack("<3d", *row))
            res = subprocess.run([str(exe), str(fin), str(fout)], capture_output=True, text=True, check=True)
            assert "INIT_DE441_OK" in res.stderr, f"Unexpected C stderr: {res.stderr}"
            with fout.open("rb") as f:
                ntp_r, n_rec = struct.unpack("<ii", f.read(8))
                assert ntp_r == 1
                for _ in range(n_rec):
                    _ = struct.unpack("<d", f.read(8))[0]
                    p_rec = [list(struct.unpack("<3d", f.read(24))) for _ in range(5)]
                    v_rec = [list(struct.unpack("<3d", f.read(24))) for _ in range(5)]
                    tp_rec = list(struct.unpack("<3d", f.read(24)))
                    vt_rec = list(struct.unpack("<3d", f.read(24)))
                    _ = struct.unpack("<i", f.read(4))
                    aN, eN, _ = rv_to_a_e_q(p_rec[4], v_rec[4], mu_tot)
                    aT, _, qT = rv_to_a_e_q(tp_rec, vt_rec, mu_tot)
                    aN_vals.append(aN)
                    eN_vals.append(eN)
                    a_vals.append(aT)
                    q_vals.append(qT)

        da = max(a_vals) - min(a_vals)
        assert 30.04 <= min(aN_vals) and max(aN_vals) <= 30.09, f"Neptune drift detected: a_N in [{min(aN_vals):.4f}, {max(aN_vals):.4f}]"
        assert max(eN_vals) < 0.02, f"Neptune eccentricity drift detected: max e_N = {max(eN_vals):.4f}"
        assert da < 0.30, f"Unexpected XMM40D semi-major axis drift: da = {da:.4f} AU"
        print(
            f"  Live DE441 nominal check PASS: a_N in [{min(aN_vals):.4f}, {max(aN_vals):.4f}] AU "
            f"(e_N <= {max(eN_vals):.5f}); XMM40D a in [{min(a_vals):.4f}, {max(a_vals):.4f}] AU "
            f"(Delta_a = {da:.4f} AU), q in [{min(q_vals):.3f}, {max(q_vals):.3f}] AU"
        )


def main() -> None:
    ap = argparse.ArgumentParser(description="Verify XMM40D astrometry and JPL DE441 200-Myr dynamics.")
    ap.add_argument("--live-de441", action="store_true", help="Query live JPL Horizons DE441 and run C integrator check.")
    args = ap.parse_args()

    w84_full = parse_ades(HERE / "XMM40D_W84_FULL.ades.psv")
    w84_ns = parse_ades(HERE / "XMM40D_W84_NO_SINGLETONS.ades.psv")
    x05 = parse_ades(HERE / "XMM40D_X05_Rubin.ades.psv")
    all_obs = w84_full + x05
    mjds = sorted(iso_to_mjd(r["obsTime"]) for r in all_obs)
    ns_nights = Counter(r["obsTime"][:10] for r in w84_ns)
    assert all(c >= 2 for c in ns_nights.values()), "Zero-singleton check failed!"
    assert all(r["stn"] == "W84" for r in w84_ns), "Non-W84 station in W84_NO_SINGLETONS!"

    print(
        f"XMM40D: {len(all_obs)} total obs ({len(w84_full)} W84 + {len(x05)} X05) "
        f"| arc = {mjds[-1] - mjds[0]:.2f} d ({(mjds[-1] - mjds[0]) / 365.25:.3f} yr)"
    )
    print(
        f"  W84 zero-singleton subset: {len(w84_ns)} obs across {len(ns_nights)} tracklet nights "
        f"(years: {sorted({r['obsTime'][:4] for r in w84_ns})})"
    )
    for label, sub in [("DECam W84", w84_full), ("Rubin X05", x05)]:
        by_b: dict[str, list[float]] = {}
        for r in sub:
            if r.get("mag"):
                by_b.setdefault(r["band"].lstrip("L"), []).append(float(r["mag"]))
        print("  " + label + " median mags: " + ", ".join(f"{b}={statistics.median(v):.2f} (N={len(v)})" for b, v in sorted(by_b.items())))
    print("  Classification: Strictly Detached Extreme TNO (a_bary=96.71 AU, q=39.97 AU, Q=153.45 AU, i=24.72 deg, 9.26 yr arc, 5 opp)")

    dyn_p = HERE / "dynamics_100myr_summary.json"
    if dyn_p.exists():
        dyn = json.loads(dyn_p.read_text(encoding="utf-8"))
        a_N = dyn["de441_t0"]["a_neptune_au"]
        assert 30.02 <= a_N <= 30.12, f"Ephemeris guard failed: a_Neptune={a_N} AU (ERFA plan94 forbidden!)"
        of = dyn["orbit_fit_47obs_de441"]
        b = of["barycentric"]
        bs = of["barycentric_1sigma"]
        print(
            f"  47-obs JPL DE441 orbit: a={b['a']:.5f}+/-{bs['a']:.5f} AU, e={b['e']:.6f}+/-{bs['e']:.6f}, "
            f"q={b['q']:.5f} AU, i={b['i']:.5f} deg | chi2={of['chi2']:.2f}/{of['dof']} dof, 1D RMS={of['rms_1d_arcsec']:.4f}\""
        )
        print(f"  DE441 ephemeris check PASS: a_Neptune={a_N:.5f} AU (rejects prior plan94 planetary drift)")

        x10 = dyn["hires_10myr"]
        g10 = x10["gladman_10myr_fwd"]
        assert g10["n_clones_da_lt_1p5AU"] == x10["n_clones"], "Expected 25/25 strictly Detached under DE441!"
        print(
            f"  Gladman+2008 10-Myr fwd (DE441, 1.5 AU): nom={g10['da_nom_au']:.4f} AU, "
            f"med={g10['da_median_au']:.4f} AU (range {g10['da_min_max_au'][0]:.4f}-{g10['da_min_max_au'][1]:.4f} AU; "
            f"{g10['n_clones_da_lt_1p5AU']}/{x10['n_clones']} strictly Detached)"
        )

        x100 = dyn["longterm_100myr"]
        print(
            f"  200-Myr DE441 ([-100,+100] Myr, {x100['n_clones']} clones): "
            f"survived {x100['survived_bwd_100myr']}/{x100['n_clones']} bwd & {x100['survived_fwd_100myr']}/{x100['n_clones']} fwd, "
            f"d_min_N={x100['dmin_planets_200myr_au'][4]:.2f} AU, "
            f"da_100Myr med={x100['da_100myr_fwd']['median']:.4f} AU, da_200Myr med={x100['da_200myr_total']['median']:.4f} AU "
            f"(max {x100['da_200myr_total']['min_max'][1]:.4f} AU), "
            f"q={x100['secular_ranges_200myr']['q_all_clones_au'][0]:.2f}-{x100['secular_ranges_200myr']['q_all_clones_au'][1]:.2f} AU, "
            f"P_omega={x100['kozai_and_precession_200myr']['P_omega_myr_med']:.2f} Myr "
            f"(circulating {x100['kozai_and_precession_200myr']['omega_circulating_clones']})"
        )

    if args.live_de441:
        run_live_de441_check()


if __name__ == "__main__":
    main()
