"""Stage 1: Gaussian-process width of every DES supernova in every band (observer frame). -> results/sn_time/des_gp.csv

Usage: sntd_des_gp.py [input npz] [output csv]
"""
import os
import sys
import numpy as np
import pandas as pd
from multiprocessing import Pool
from sntd_common import DES, OUT, LAM, DES_BANDS, BandModel
from sntd_width import measure_gp, KEYS

inp = sys.argv[1] if len(sys.argv) > 1 else os.path.join(OUT, "des_lc.npz")
outp = sys.argv[2] if len(sys.argv) > 2 else os.path.join(OUT, "des_gp.csv")
D = None


def init():
    global D
    D = DES(inp)


def work(i):
    rows = []
    for b in range(4):
        t, f, e = D.lc(i, b)
        r = measure_gp(t, f.astype(float), e.astype(float), rng=np.random.default_rng(1000 * i + b))
        r.update(i=i, snid=int(D.snid[i]), band=b, z=float(D.z[i]))
        rows.append(r)
    return rows


if __name__ == "__main__":
    init()
    with Pool(12, initializer=init) as p:
        res = p.map(work, range(D.n), chunksize=20)
    df = pd.DataFrame([r for rr in res for r in rr])
    df["lam_rest"] = LAM[df.band.values] / (1 + df.z.values)
    # expected S/N of a standard Type Ia at this redshift, band and noise level (independent of this supernova's own brightness)
    df["snr_exp"] = BandModel().fstd(df.band.values, df.z.values) / (df.fpk / df.snr)
    df = df[["i", "snid", "band", "z", "lam_rest", "snr_exp"] + KEYS]
    df.to_csv(outp, index=False, float_format="%.5g")
    print(len(df), "rows;", np.isfinite(df.fwhm).sum(), "with a width")
