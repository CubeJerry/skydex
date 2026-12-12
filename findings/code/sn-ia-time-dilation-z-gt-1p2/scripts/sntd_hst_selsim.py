"""Step 2 selection test: could a universe with little or no time dilation pass the Pantheon+ selection and
still give b near 1 in our measurement?

For each true exponent b_true, a parent population of Type Ia supernovae is placed at the redshift, epochs, filters
and noise of each of the 19 Pantheon+ HST supernovae at z > 1.2 (stretch x1 ~ N(0,1), colour c ~ N(0,0.1), brightness
following the brighter-slower and brighter-bluer relations around the real supernova's brightness).  Light curves
are generated with the time axis stretched by (1+z)**b_true.  Each is then
  1. fitted with the SALT3 model ASSUMING standard time dilation (free date, amplitude, x1, c), as a cosmology
     pipeline would, and kept only if |x1| < 3, |c| < 0.3, sigma(x1) < 1.5 and the fit is acceptable
     (chi2 probability > 0.001) -- the Pantheon+-style cuts, which also stand in for a photometric classifier that
     assumes time-dilated Type Ia templates;
  2. if it passes, measured with the Step-2 method against DES references simulated with the same b_true.
-> results/sn_time/hst_selection_sim.csv, hst_selection_sim.json
"""
import json
import os
import re
import subprocess
import sys
import numpy as np
import pandas as pd
from multiprocessing import Pool
from scipy.optimize import least_squares
from scipy.stats import chi2 as chi2dist
from sntd_common import DATA, OUT
from sntd_sim import Salt3Bands, ALPHA, BETA
import sntd_hst_fit as H

NDRAW = int(sys.argv[1]) if len(sys.argv) > 1 else 40
BTRUE = [0.0, 0.25, 0.5, 0.75, 1.0]
G = {}


def setup():
    ph = pd.read_csv(os.path.join(OUT, "hst_phot.csv"))
    pp = pd.read_csv(os.path.join(DATA, "pantheon", "Pantheon+SH0ES.dat"), sep=r"\s+")
    pp = pp[pp.zHEL > 1.2]; pp = pp.set_index(pp.CID.str.lower())
    d = os.path.join(DATA, "pantheon"); files = {}; path = None
    for line in open(os.path.join(d, "kcor_PS1_HST_ADAMRECAL.input")):
        if line.startswith("FILTPATH:"):
            path = line.split()[1].split("/")[-1]
        if line.startswith("FILTER:"):
            p = line.split(); name = re.sub(r"-[A-Z]$", "", p[1].rsplit("/", 1)[0])
            files[name if len(name) > 1 else p[2].replace(".dat", "")] = os.path.join(d, "filters", path + "__" + p[2])
    filt = sorted(ph["filter"].unique()); bands = []
    for f in filt:
        a = np.loadtxt(files[f], comments="#", usecols=(0, 1)); a = a[np.argsort(a[:, 0])]
        bands.append((a[:, 0], a[:, 1]))
    G.update(ph=ph[ph.sn.str.lower().isin(pp.index)], pp=pp, S=Salt3Bands(bands), filt=filt,
             cal=float(np.mean(np.load(os.path.join(OUT, "sim_calibration.npy")))))


def model(z, t0, x0, x1, c, t, fidx, b=1.0):
    S = G["S"]
    cv = S.curves(z, x1, c)
    ph = (t - t0) / (1 + z) ** b
    out = np.zeros(len(t))
    for k in np.unique(fidx):
        m = fidx == k
        out[m] = G["cal"] * x0 * np.interp(ph[m], S.pg, cv[k], left=0.0)
    return out


def salt_fit(z, t, f, e, fidx, t0_guess):
    """SALT3 fit assuming (1+z) time dilation. Returns x1, c, their errors, chi2, dof."""
    best = None
    for x1s in (-2.5, -1.0, 0.0, 1.0, 2.5):
        for dt in (-8.0, 0.0, 8.0):
            def resid(p):
                m1 = model(z, p[0], 1.0, p[1], p[2], t, fidx)
                a = max(np.sum(m1 * f / e ** 2) / max(np.sum(m1 * m1 / e ** 2), 1e-300), 0.0)
                return (f - a * m1) / e
            try:
                r = least_squares(resid, [t0_guess + dt, x1s, 0.0], bounds=([t0_guess - 60, -6, -1], [t0_guess + 60, 6, 1.5]),
                                  x_scale=[3.0, 0.5, 0.1], diff_step=[1e-5, 1e-2, 1e-2])
            except Exception:
                continue
            if best is None or r.cost < best.cost:
                best = r
    if best is None:
        return None
    dof = len(t) - 4
    try:
        cov = np.linalg.inv(best.jac.T @ best.jac)
        ex1, ec, et0 = np.sqrt(cov[1, 1]), np.sqrt(cov[2, 2]), np.sqrt(cov[0, 0])
    except np.linalg.LinAlgError:
        ex1 = ec = et0 = np.inf
    return dict(t0=best.x[0], x1=best.x[1], c=best.x[2], ex1=ex1, ec=ec, et0=et0, chi2=2 * best.cost, dof=dof)


def one(args):
    sn, b_true, seed = args
    if not G:
        setup()
    rng = np.random.default_rng(seed)
    p = G["ph"][G["ph"].sn == sn]
    r = G["pp"].loc[sn.lower()]
    z = p.z.iloc[0]
    fidx = np.array([G["filt"].index(x) for x in p["filter"]])
    x1 = rng.normal(0, 1); c = rng.normal(0, 0.1)
    x0 = r.x0 * 10 ** (0.4 * (ALPHA * (x1 - r.x1) - BETA * (c - r.c)) - 0.4 * rng.normal(0, 0.1))
    t = p.mjd.values; e = p.err.values
    f = model(z, r.PKMJD, x0, x1, c, t, fidx, b=b_true) + rng.standard_normal(len(t)) * e
    use = np.array([np.isfinite(v) for v in f])
    # detection: at least two epochs above 5 sigma (as a transient search would require)
    detected = np.sum(f / e > 5) >= 2
    out = dict(sn=sn, z=z, b_true=b_true, seed=seed, x1_true=x1, c_true=c, detected=bool(detected))
    if not detected:
        out["passed"] = False
        return out, None
    s = salt_fit(z, t, f, e, fidx, r.PKMJD)
    if s is None:
        out["passed"] = False
        return out, None
    prob = chi2dist.sf(s["chi2"], max(s["dof"], 1))
    out.update(x1_fit=s["x1"], c_fit=s["c"], ex1=s["ex1"], chi2=s["chi2"], dof=s["dof"], fitprob=prob)
    out["passed"] = bool((abs(s["x1"]) < 3) & (abs(s["c"]) < 0.3) & (s["ex1"] < 1.5) & (prob > 0.001))
    q = p.copy(); q["flux"] = f
    return out, (q if out["passed"] else None)


if __name__ == "__main__":
    setup()
    sne = sorted(G["ph"].sn.unique())
    PY = sys.executable; HERE = os.path.dirname(os.path.abspath(__file__))
    rows = []; summary = {}
    for b_true in BTRUE:
        tag = os.path.join(OUT, "sim", f"sel_des_b{b_true}")
        if not os.path.exists(tag + "_gp.csv"):
            subprocess.run([PY, os.path.join(HERE, "sntd_sim.py"), str(b_true), "301", tag + ".npz", "malmquist"], check=True, stdout=subprocess.DEVNULL)
            subprocess.run([PY, os.path.join(HERE, "sntd_des_gp.py"), tag + ".npz", tag + "_gp.csv"], check=True, stdout=subprocess.DEVNULL)
        LIB = H.build_library(tag + ".npz", tag + "_gp.csv")
        jobs = [(sn, b_true, 100000 * int(b_true * 100) + 1000 * k + j) for k, sn in enumerate(sne) for j in range(NDRAW)]
        with Pool(10, initializer=setup) as pool:
            res = pool.map(one, jobs, chunksize=4)
        fits = []
        for o, q in res:
            if q is not None:
                r = H.fit_sn(q, LIB, nmc=12, seed=o["seed"])
                if r is not None:
                    o.update(q=r["q"], e_q=r["e_q"], delta=r["delta"], dof_w=r["dof"], edge=r["edge"])
                    o["measurable"] = bool((r["dof"] >= 2) and (not r["edge"]) and np.isfinite(r["e_q"]) and (r["e_q"] * r["delta"] < 0.25))
            rows.append(o)
        d = pd.DataFrame([o for o, _ in res])
        det = d[d.detected]; pas = d[d.passed]
        m = pas[pas.get("measurable", False) == True] if "measurable" in pas else pas.iloc[:0]
        s = dict(n_drawn=len(d), n_detected=len(det), n_passed=len(pas), pass_fraction_of_detected=len(pas) / max(len(det), 1), n_measurable=len(m))
        if len(pas):
            s.update(x1_fit_mean_passed=float(pas.x1_fit.mean()), x1_fit_sd_passed=float(pas.x1_fit.std()), x1_true_mean_passed=float(pas.x1_true.mean()))
        if len(det):
            s.update(x1_fit_median_detected=float(det.x1_fit.median()))
        if len(m) >= 3:
            w = 1 / (m.e_q ** 2 + (0.10 / m.delta) ** 2)
            s.update(b_measured=float(np.sum(w * m.q) / np.sum(w)), b_measured_err=float(1 / np.sqrt(np.sum(w))), q_median=float(m.q.median()),
                     b_measured_sd_per_15=float(np.sqrt(np.sum(w * (m.q - np.sum(w * m.q) / np.sum(w)) ** 2) / np.sum(w)) / np.sqrt(15)))
        summary[str(b_true)] = s
        print(b_true, s, flush=True)
        pd.DataFrame(rows).to_csv(os.path.join(OUT, "hst_selection_sim.csv"), index=False, float_format="%.5g")
    # the real 19 for comparison
    pp = G["pp"]
    summary["real_19"] = dict(x1_mean=float(pp.x1.mean()), x1_sd=float(pp.x1.std()), x1_min=float(pp.x1.min()), x1_max=float(pp.x1.max()))
    json.dump(summary, open(os.path.join(OUT, "hst_selection_sim.json"), "w"), indent=1)
