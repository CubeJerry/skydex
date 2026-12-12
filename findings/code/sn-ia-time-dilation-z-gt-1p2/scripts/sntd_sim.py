"""Simulated DES Type Ia light curves on the real cadence, noise and selection, with an injected exponent b.

For every supernova of the DES cosmology sample (those with a public SALT3 fit) the SALT3 model
(des-science/DES-SN5YR, 2_LCFIT_MODEL/SALT3.DOVEKIE) is evaluated with that supernova's own fitted
brightness, stretch x1, colour and date of peak, at the real observation dates, and Gaussian noise equal to the
real flux errors is added. Wavelengths are redshifted by (1+z) as usual; the time axis is stretched by
(1+z)**b_inj, with b_inj chosen freely (0 = no time dilation, 1 = standard).

Usage: sntd_sim.py b_inj seed out.npz [x1mode]
   x1mode: real (default) | shuffle (x1 permuted among supernovae: removes any x1-redshift trend)
           | nicolas (x1 permuted, then shifted by the redshift drift of the mean stretch of Nicolas et al. 2021)
           | drift (adds the Nicolas et al. 2021-like drift: dx1 = 0.5*(z-0.5), about 3% in width per unit z)
           | parent (stretch, colour drawn from the z < 0.4 supernovae, brightness from the Hubble relation with
                     the brighter-slower and brighter-bluer relations and 0.1 mag scatter; no selection)
           | malmquist (as parent, but a draw is kept only if it is detected, S/N > 5 in two bands, on that
                     slot's real cadence and noise: the flux limit then favours bright, slow supernovae at high z)
"""
import gzip
import os
import sys
import numpy as np
from sntd_common import DES, DATA, OUT, DES_BANDS

B_WAVE, V_WAVE = 4302.57, 5428.55
ALPHA, BETA = 0.169, 3.14     # DES-Dovekie nuisance parameters (4_DISTANCES_COVMAT/README.md)


def load_salt3():
    d = os.path.join(DATA, "salt3")
    a = np.loadtxt(gzip.open(os.path.join(d, "salt3_template_0.dat.gz")))
    b = np.loadtxt(gzip.open(os.path.join(d, "salt3_template_1.dat.gz")))
    ph = np.unique(a[:, 0]); wv = np.unique(a[:, 1])
    M0 = a[:, 2].reshape(len(ph), len(wv)); M1 = b[:, 2].reshape(len(ph), len(wv))
    cl = np.loadtxt(gzip.open(os.path.join(d, "salt3_color_correction.dat.gz")), max_rows=6)
    coef = cl[1:1 + int(cl[0])]
    return ph, wv, M0, M1, coef


def colour_law(wv, coef, lo=2800.0, hi=8000.0):
    """SALT colour law P(l): 0 at B, 1 at V; linear extrapolation outside [lo, hi]."""
    alpha = 1 - coef.sum()
    pc = np.concatenate([[0, alpha], coef])           # P(l) = alpha*l + sum coef_i l^(i+1)
    dpc = pc[1:] * np.arange(1, len(pc))
    l = (wv - B_WAVE) / (V_WAVE - B_WAVE)
    ll, lh = (lo - B_WAVE) / (V_WAVE - B_WAVE), (hi - B_WAVE) / (V_WAVE - B_WAVE)
    P = np.polyval(pc[::-1], np.clip(l, ll, lh))
    P = np.where(l < ll, P + np.polyval(dpc[::-1], ll) * (l - ll), P)
    P = np.where(l > lh, P + np.polyval(dpc[::-1], lh) * (l - lh), P)
    return P


def load_decam():
    a = np.loadtxt(os.path.join(DATA, "white2024", "DECamData.txt"))
    return a[:, 0], [a[:, 1 + k] * a[:, 6] for k in range(4)]


class Salt3Bands:
    """Synthetic band fluxes of the SALT3 model for arbitrary band curves (wave, transmission)."""

    def __init__(self, bands=None):
        self.ph, self.wv, self.M0, self.M1, self.coef = load_salt3()
        if bands is None:
            lam, T = load_decam()
            bands = [(lam, t) for t in T]
        self.bands = bands
        self.P = colour_law(self.wv, self.coef)
        self.pg = np.arange(-20.0, 140.01, 0.5)

    def curves(self, z, x1, c):
        """Flux per unit x0 in each band on the phase grid self.pg (SN-frame days from B maximum)."""
        sed = (self.M0 + x1 * self.M1) * 10 ** (0.4 * c * self.P)[None, :]
        wo = self.wv * (1 + z)
        dw = np.gradient(wo)
        out = []
        for lam, T in self.bands:
            Tb = np.interp(wo, lam, T, left=0, right=0)
            norm = np.trapezoid(T / lam, lam)
            y = (sed * (Tb * wo * dw)[None, :]).sum(1) / (1 + z) / norm
            y = np.clip(y, 0, None)
            # beyond +50 d the model ends: continue with the exponential decline of the last 10 days
            k50, k40 = len(self.ph) - 1, np.searchsorted(self.ph, self.ph[-1] - 10)
            rate = np.log(max(y[k40], 1e-30) / max(y[k50], 1e-30)) / 10.0
            rate = np.clip(rate, 0.005, 0.1)
            full = np.interp(self.pg, self.ph, y)
            late = self.pg > self.ph[-1]
            full[late] = y[k50] * np.exp(-rate * (self.pg[late] - self.ph[-1]))
            out.append(full)
        return np.array(out)

    def flux(self, band, curves, phase):
        return np.interp(phase, self.pg, curves[band], left=0.0)


def calibrate(D, S, idx):
    """Per-band factor that puts model flux (x0 from the metadata) on the FLUXCAL scale, from the real data near peak."""
    x0 = load_x0(D)
    num = [[] for _ in range(4)]
    for i in idx:
        cv = S.curves(D.z[i], D.salt_x1[i], D.salt_c[i])
        for b in range(4):
            t, f, e = D.lc(i, b)
            p = (t - D.salt_pkmjd[i]) / (1 + D.z[i])
            m = (p > -8) & (p < 20) & (f / e > 8)
            if m.sum() >= 3:
                mod = x0[i] * S.flux(b, cv, p[m])
                if np.all(mod > 0):
                    num[b].append(np.median(f[m] / mod))
    return np.array([np.median(n) for n in num]), [np.std(np.log(n)) for n in num], [len(n) for n in num]


def load_x0(D):
    import pandas as pd
    meta = pd.read_csv(os.path.join(DATA, "des", "DES-Dovekie_Metadata.csv"), sep=r"\s+", comment="#")
    meta = meta[meta.IDSURVEY == 10]
    m = dict(zip(meta.CID.astype(int), meta.x0))
    return np.array([m.get(int(s), np.nan) for s in D.snid])


def simulate(b_inj, seed, out, x1mode="real", sample=None):
    D = DES()
    S = Salt3Bands()
    rng = np.random.default_rng(seed)
    x0 = load_x0(D)
    idx = np.where(np.isfinite(D.salt_x1) & np.isfinite(x0))[0]
    cal_file = os.path.join(OUT, "sim_calibration.npy")
    if os.path.exists(cal_file):
        cal = np.load(cal_file)
    else:
        cal, sd, n = calibrate(D, S, idx)
        print("calibration factors", cal, "scatter(ln)", sd, "n", n)
        np.save(cal_file, cal)
    x1 = D.salt_x1[idx].copy()
    col = D.salt_c[idx].copy()
    x0s = x0[idx].copy()
    if x1mode == "shuffle":
        x1 = rng.permutation(x1)
    elif x1mode == "drift":
        x1 = rng.permutation(x1) + 0.5 * (D.z[idx] - 0.5)
    elif x1mode == "nicolas":
        # Nicolas et al. 2021 (A&A 649, A74): the share of young progenitors, and with it the mean stretch, rises with z
        zz = D.z[idx]
        delta = 1 / ((1 + zz) ** -2.8 / 0.87 + 1)
        mean_x1 = delta * 0.37 + (1 - delta) * (0.51 * 0.37 + 0.49 * -1.22)
        x1 = rng.permutation(x1) + (mean_x1 - mean_x1.mean())
    pop = x1mode in ("parent", "malmquist")
    if pop:
        from astropy.cosmology import FlatLambdaCDM
        mu = FlatLambdaCDM(H0=70, Om0=0.315).distmod(D.zcmb[idx]).value
        M = np.median(-2.5 * np.log10(x0s) - mu + ALPHA * x1 - BETA * col)
        near = np.where(D.z[idx] < 0.4)[0]
    flux = D.pflux.copy()
    ntry = np.ones(len(idx), int)
    for k, i in enumerate(idx):
        s = slice(D.p0[i], D.p1[i])
        t = D.pmjd[s]; bb = D.pband[s]; e = D.perr[s]
        p = (t - D.salt_pkmjd[i]) / (1 + D.z[i]) ** b_inj
        for attempt in range(200):
            if pop:
                j = rng.choice(near)
                x1[k], col[k] = D.salt_x1[idx][j], D.salt_c[idx][j]
                x0s[k] = 10 ** (-0.4 * (mu[k] + M - ALPHA * x1[k] + BETA * col[k] + 0.1 * rng.standard_normal()))
            cv = S.curves(D.z[i], x1[k], col[k])
            mod = np.zeros(len(t))
            for b in range(4):
                m = bb == b
                mod[m] = cal[b] * x0s[k] * S.flux(b, cv, p[m])
            if x1mode != "malmquist":
                break
            if sum(np.any(mod[bb == b] / e[bb == b] > 5) for b in range(4)) >= 2:
                break
        ntry[k] = attempt + 1
        flux[s] = mod + rng.standard_normal(len(t)) * e
    if x1mode == "malmquist":
        hz = D.z[idx] > 0.7
        print("malmquist: mean tries at z>0.7: %.2f; mean x1 z<0.4 %.3f, z>0.7 %.3f" % (ntry[hz].mean(), x1[~hz & (D.z[idx] < 0.4)].mean(), x1[hz].mean()))
    keep = np.zeros(D.n, bool); keep[idx] = True
    # write only the simulated supernovae, same layout as des_lc.npz
    p0, p1, n = [], [], 0
    sel = []
    for i in idx:
        sel.append(np.arange(D.p0[i], D.p1[i])); p0.append(n); n += D.p1[i] - D.p0[i]; p1.append(n)
    sel = np.concatenate(sel)
    np.savez_compressed(out, snid=D.snid[idx], z=D.z[idx], zcmb=D.zcmb[idx], hostz=D.hostz[idx], sntype=D.sntype[idx],
                        prob=D.prob[idx], cosmo=D.cosmo[idx], salt_x1=x1, salt_c=col,
                        salt_pkmjd=D.salt_pkmjd[idx], mwebv=D.mwebv[idx], p0=np.array(p0), p1=np.array(p1),
                        pmjd=D.pmjd[sel], pband=D.pband[sel], pflux=flux[sel].astype(np.float32), perr=D.perr[sel])


if __name__ == "__main__":
    simulate(float(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else "real")
