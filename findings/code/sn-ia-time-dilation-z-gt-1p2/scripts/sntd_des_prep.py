"""Reduce the DES-SN5YR FITS light curves to one compact file: results/sn_time/des_lc.npz.

Kept: every candidate with a spectroscopic redshift 0.01 < z < 1.3 that is either a spectroscopically
confirmed Type Ia (SNTYPE = 1), or has SuperNNova P(Ia) > 0.5, or is in the DES cosmology sample (Dovekie).
SALT quantities (x1, c, PKMJD) are stored for control tests only; they assume (1+z) time dilation and are
never used to measure a width.
"""
import os
import numpy as np
import pandas as pd
from astropy.io import fits
from sntd_common import DATA, OUT, DES_BANDS

d = os.path.join(DATA, "des")
H = fits.open(os.path.join(d, "DES-SN5YR_DES_HEAD.FITS.gz"))[1].data
P = fits.open(os.path.join(d, "DES-SN5YR_DES_PHOT.FITS.gz"))[1].data
snid = np.array([int(s) for s in H["SNID"]])
cl = pd.read_csv(os.path.join(d, "DES_classification.csv"))
cl.columns = ["SNID", "P"]
pm = dict(zip(cl.SNID, cl.P))
prob = np.array([pm.get(s, np.nan) for s in snid])
meta = pd.read_csv(os.path.join(d, "DES-Dovekie_Metadata.csv"), sep=r"\s+", comment="#")
meta = meta[meta.IDSURVEY == 10].copy()
meta["CID"] = meta.CID.astype(int)
meta = meta.set_index("CID")
indov = np.array([s in meta.index for s in snid])
z = np.asarray(H["REDSHIFT_FINAL"], float)
zhel = np.asarray(H["REDSHIFT_HELIO"], float)
hostz = np.asarray(H["HOSTGAL_SPECZ"], float)
sntype = np.asarray(H["SNTYPE"], int)
keep = (zhel > 0.01) & (zhel < 1.3) & ((sntype == 1) | (prob > 0.5) | indov)
idx = np.where(keep)[0]
print("kept", len(idx), "spec Ia", (sntype[idx] == 1).sum(), "P>0.5", (prob[idx] > 0.5).sum(), "cosmology", indov[idx].sum())

bmap = {b: k for k, b in enumerate(DES_BANDS)}
pb = np.array([bmap.get(str(b).strip(), -1) for b in P["BAND"]], dtype=np.int8)
mjd = np.asarray(P["MJD"], float); fl = np.asarray(P["FLUXCAL"], float); er = np.asarray(P["FLUXCALERR"], float)
flag = np.asarray(P["PHOTFLAG"], int)
good = (mjd > 0) & (pb >= 0) & (er > 0) & np.isfinite(fl) & ((flag & 1016) == 0)
i0 = H["PTROBS_MIN"] - 1; i1 = H["PTROBS_MAX"]
om, ob, of, oe, p0, p1 = [], [], [], [], [], []
n = 0
for k in idx:
    s = slice(i0[k], i1[k])
    g = good[s]
    o = np.argsort(mjd[s][g], kind="stable")
    om.append(mjd[s][g][o]); ob.append(pb[s][g][o]); of.append(fl[s][g][o]); oe.append(er[s][g][o])
    p0.append(n); n += g.sum(); p1.append(n)
x1 = np.array([meta.x1.get(s, np.nan) for s in snid[idx]])
col = np.array([meta.c.get(s, np.nan) for s in snid[idx]])
pk = np.array([meta.PKMJD.get(s, np.nan) for s in snid[idx]])
np.savez_compressed(os.path.join(OUT, "des_lc.npz"), snid=snid[idx], z=zhel[idx], zcmb=z[idx], hostz=hostz[idx],
                    sntype=sntype[idx], prob=prob[idx], cosmo=indov[idx], salt_x1=x1, salt_c=col, salt_pkmjd=pk,
                    mwebv=np.asarray(H["MWEBV"], float)[idx], p0=np.array(p0), p1=np.array(p1),
                    pmjd=np.concatenate(om), pband=np.concatenate(ob), pflux=np.concatenate(of).astype(np.float32),
                    perr=np.concatenate(oe).astype(np.float32))
print("points", n, "rejected by flag", (~good & (mjd > 0)).sum())
