"""Shared paths, constants and small tools for the supernova time-dilation study (scripts/sntd_*.py)."""
import os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "results", "sn_time")
DATA = os.path.join(OUT, "data")

DES_BANDS = ["g", "r", "i", "z"]
# Band wavelengths (Angstrom). LAM: mean wavelength of the DECam filter x atmosphere curves (sntd_bandmodel.py).
# LAM_NOM: nominal band centres, kept as a variant (comment shortened for this copy; code unchanged).
LAM = np.array([4851.0, 6442.0, 7833.0, 9165.0])
LAM_NOM = np.array([4730.0, 6420.0, 7840.0, 9260.0])


class BandModel:
    """Effective wavelengths and standard-supernova peak fluxes (results/sn_time/des_bandmodel.npz)."""

    def __init__(self):
        d = np.load(os.path.join(OUT, "des_bandmodel.npz"))
        self.zg, self.leff, self._fstd = d["zgrid"], d["leff"], d["fstd"]

    def lam(self, band, z, kind="mean"):
        band = np.asarray(band, int); z = np.asarray(z, float)
        if kind == "mean":
            return LAM[band]
        if kind == "nominal":
            return LAM_NOM[band]
        out = np.zeros(z.shape)
        for b in range(4):
            m = band == b
            out[m] = np.interp(z[m], self.zg, self.leff[b])
        return out

    def fstd(self, band, z):
        band = np.asarray(band, int); z = np.asarray(z, float)
        out = np.zeros(z.shape)
        for b in range(4):
            m = band == b
            out[m] = np.interp(z[m], self.zg, self._fstd[b])
        return out


class DES:
    """Compact DES-SN5YR light curves written by sntd_des_prep.py."""

    def __init__(self, path=None):
        d = np.load(path or os.path.join(OUT, "des_lc.npz"), allow_pickle=False)
        for k in d.files:
            setattr(self, k, d[k])
        self.n = len(self.snid)

    def lc(self, i, band):
        """(mjd, flux, err) of supernova index i in band index `band` (0..3)."""
        s = slice(self.p0[i], self.p1[i])
        m = self.pband[s] == band
        return self.pmjd[s][m], self.pflux[s][m], self.perr[s][m]


def gp_fit(t, f, e, lengths=(6, 9, 13, 18, 25, 35, 50, 70), tg=None, nsamp=0, rng=None):
    """Zero-mean Gaussian-process regression with a Matern-5/2 kernel.

    The amplitude is fixed from the data (max flux squared) and the length scale is chosen per light curve by
    marginal likelihood from `lengths` (observer days); no redshift enters. Returns mean on tg, the chosen
    length and (optionally) nsamp posterior draws on tg.
    """
    t = np.asarray(t, float); f = np.asarray(f, float); e = np.asarray(e, float)
    amp2 = max(np.max(f), 3 * np.median(e)) ** 2
    dt = np.abs(t[:, None] - t[None, :])
    best = None
    for L in lengths:
        r = np.sqrt(5.0) * dt / L
        K = amp2 * (1 + r + r * r / 3) * np.exp(-r) + np.diag(e * e)
        try:
            C = np.linalg.cholesky(K)
        except np.linalg.LinAlgError:
            continue
        a = np.linalg.solve(C.T, np.linalg.solve(C, f))
        ll = -0.5 * f @ a - np.log(np.diag(C)).sum()
        if best is None or ll > best[0]:
            best = (ll, L, C, a)
    ll, L, C, a = best
    if tg is None:
        return L
    r = np.sqrt(5.0) * np.abs(tg[:, None] - t[None, :]) / L
    Ks = amp2 * (1 + r + r * r / 3) * np.exp(-r)
    mu = Ks @ a
    if not nsamp:
        return mu, L, None
    r = np.sqrt(5.0) * np.abs(tg[:, None] - tg[None, :]) / L
    Kss = amp2 * (1 + r + r * r / 3) * np.exp(-r)
    v = np.linalg.solve(C, Ks.T)
    cov = Kss - v.T @ v
    w, U = np.linalg.eigh(cov)
    w = np.clip(w, 0, None)
    rng = rng or np.random.default_rng(0)
    draws = mu[None, :] + (rng.standard_normal((nsamp, len(tg))) * np.sqrt(w)[None, :]) @ U.T
    return mu, L, draws


def half_width(tg, y):
    """Peak time, peak value, and the times of half-peak before and after peak, from a curve on grid tg.

    Returns (tpk, ypk, t_rise_half, t_fall_half); NaN where the curve does not cross half peak inside the grid.
    """
    k = int(np.argmax(y))
    ypk = y[k]
    if ypk <= 0 or k == 0 or k == len(y) - 1:
        return np.nan, np.nan, np.nan, np.nan
    # refine the peak with a parabola through three points
    d = (y[k - 1] - y[k + 1]) / (2 * (y[k - 1] - 2 * y[k] + y[k + 1]))
    tpk = tg[k] + d * (tg[1] - tg[0])
    ypk = y[k] - 0.25 * (y[k - 1] - y[k + 1]) * d
    h = 0.5 * ypk
    tr = tf = np.nan
    j = k
    while j > 0 and y[j] > h:
        j -= 1
    if y[j] <= h:
        tr = tg[j] + (h - y[j]) / (y[j + 1] - y[j]) * (tg[j + 1] - tg[j])
    j = k
    while j < len(y) - 1 and y[j] > h:
        j += 1
    if y[j] <= h:
        tf = tg[j - 1] + (h - y[j - 1]) / (y[j] - y[j - 1]) * (tg[j] - tg[j - 1])
    return tpk, ypk, tr, tf


def wls(X, y, w):
    """Weighted least squares; returns coefficients and their covariance."""
    Xw = X * w[:, None]
    A = X.T @ Xw
    cov = np.linalg.inv(A)
    return cov @ (Xw.T @ y), cov
