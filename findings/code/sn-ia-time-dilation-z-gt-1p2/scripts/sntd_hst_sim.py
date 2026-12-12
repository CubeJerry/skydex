"""Simulated HST photometry for the 19 Pantheon+ supernovae at z > 1.2: SALT3 model with each supernova's
Pantheon+ parameters, evaluated through the HST filter curves at the real epochs with the real errors, with the
time axis stretched by (1+z)**b_inj.  Usage: sntd_hst_sim.py b_inj seed out.csv
"""
import os
import re
import sys
import numpy as np
import pandas as pd
from sntd_common import DATA, OUT
from sntd_sim import Salt3Bands


def simulate(b_inj, seed, out=None):
    ph = pd.read_csv(os.path.join(OUT, "hst_phot.csv"))
    pp = pd.read_csv(os.path.join(DATA, "pantheon", "Pantheon+SH0ES.dat"), sep=r"\s+")
    pp = pp[pp.zHEL > 1.2].set_index(pp[pp.zHEL > 1.2].CID.str.lower())
    d = os.path.join(DATA, "pantheon")
    files = {}
    path = None
    for line in open(os.path.join(d, "kcor_PS1_HST_ADAMRECAL.input")):
        if line.startswith("FILTPATH:"):
            path = line.split()[1].split("/")[-1]
        if line.startswith("FILTER:"):
            p = line.split()
            name = re.sub(r"-[A-Z]$", "", p[1].rsplit("/", 1)[0])
            files[name if len(name) > 1 else p[2].replace(".dat", "")] = os.path.join(d, "filters", path + "__" + p[2])
    filt = sorted(ph["filter"].unique())
    bands = []
    for f in filt:
        a = np.loadtxt(files[f], comments="#", usecols=(0, 1)); a = a[np.argsort(a[:, 0])]
        bands.append((a[:, 0], a[:, 1]))
    S = Salt3Bands(bands)
    cal = float(np.mean(np.load(os.path.join(OUT, "sim_calibration.npy"))))
    rng = np.random.default_rng(seed)
    rows = []
    for sn, p in ph.groupby("sn"):
        if sn.lower() not in pp.index:
            continue
        r = pp.loc[sn.lower()]
        z = p.z.iloc[0]
        cv = S.curves(z, r.x1, r.c)
        phase = (p.mjd.values - r.PKMJD) / (1 + z) ** b_inj
        mod = np.array([cal * r.x0 * S.flux(filt.index(f), cv, np.array([x]))[0] for f, x in zip(p["filter"], phase)])
        q = p.copy()
        q["model"] = mod
        q["flux"] = mod + rng.standard_normal(len(p)) * p.err.values
        rows.append(q)
    df = pd.concat(rows)
    if out:
        df.to_csv(out, index=False, float_format="%.6g")
    return df


if __name__ == "__main__":
    df = simulate(float(sys.argv[1]), int(sys.argv[2]), sys.argv[3])
    ph = pd.read_csv(os.path.join(OUT, "hst_phot.csv"))
    m = df.merge(ph, on=["sn", "mjd", "flt"], suffixes=("", "_real"))
    big = m[m.model > 3 * m.err]
    print(len(df.sn.unique()), "supernovae; median real/model flux where model S/N > 3: %.2f" % np.median(big.flux_real / big.model))
