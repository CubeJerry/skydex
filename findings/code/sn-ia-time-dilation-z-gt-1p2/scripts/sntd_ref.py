"""Matched-rest-wavelength reference light curves and the width of a target relative to its reference.

The idea is that of White et al. 2024: a supernova at redshift z seen in a band of wavelength lam_f shows rest
wavelength lam_f/(1+z); other supernovae seen in a band lam_r show the same rest wavelength if
1+z_ref = (1+z) lam_r/lam_f.  Their normalised photometry, pooled, is the reference; the target is fitted with
that shape, free in amplitude, date of peak and width.

Here the reference is kept in the observer frame of the reference supernovae (it is NOT divided by
1+z_ref), it comes from a DIFFERENT band than the target, and one reference band is used at a time.  The fitted
width is then a pure ratio  W_target / W_reference  whose expectation is
((1+z)/(1+z_ref))**b = (lam_f/lam_r)**b : no value of b is assumed anywhere.
(Docstring shortened for this copy; the code is unchanged.)
"""
import numpy as np

EDGES = np.concatenate([np.arange(-60, -30, 6.0), np.arange(-30, 60, 2.0), np.arange(60, 150.1, 6.0)])


class RefLib:
    """Pool of normalised reference points. One entry per (supernova, band)."""

    def __init__(self, sn, band, lam_obs, z, tau, y):
        # sn, band, lam_obs, z: per entry; tau, y: lists of arrays (days from that entry's time origin; flux / peak flux)
        self.sn = np.asarray(sn); self.band = np.asarray(band); self.z = np.asarray(z, float)
        self.l1z = np.log1p(self.z)
        self.lnrest = np.log(np.asarray(lam_obs, float)) - self.l1z
        n = np.array([len(a) for a in tau])
        self.p1 = np.cumsum(n); self.p0 = self.p1 - n
        self.tau = np.concatenate(tau); self.y = np.concatenate(y)

    def members(self, lnrest, band, tol, exclude_sn=None):
        """Entries of `band` whose rest wavelength is within tol (in ln) of the target's."""
        m = (self.band == band) & (np.abs(self.lnrest - lnrest) < tol)
        if exclude_sn is not None:
            m &= self.sn != exclude_sn
        return np.where(m)[0]

    def pool(self, idx, scale=None):
        sel = np.concatenate([np.arange(self.p0[k], self.p1[k]) for k in idx]) if len(idx) else np.array([], int)
        tau = self.tau[sel]
        if scale is not None:
            tau = tau * np.repeat(scale, self.p1[idx] - self.p0[idx])
        return tau, self.y[sel]


def ref_curve(tau, y, edges=EDGES, nmin=5):
    """Binned median curve (bin centres at the mean time of the points in each bin)."""
    k = np.digitize(tau, edges) - 1
    ok = (k >= 0) & (k < len(edges) - 1)
    k, tau, y = k[ok], tau[ok], y[ok]
    o = np.lexsort((y, k)); k, tau, y = k[o], tau[o], y[o]
    cnt = np.bincount(k, minlength=len(edges) - 1)
    start = np.concatenate([[0], np.cumsum(cnt)[:-1]])
    good = cnt >= nmin
    med = np.full(len(cnt), np.nan); tm = np.full(len(cnt), np.nan)
    gi = np.where(good)[0]
    lo = start[gi] + (cnt[gi] - 1) // 2; hi = start[gi] + cnt[gi] // 2
    med[gi] = 0.5 * (y[lo] + y[hi])
    s = np.bincount(k, weights=tau, minlength=len(cnt))
    tm[good] = s[good] / cnt[good]
    return tm[good], med[good], cnt


def _chi2_grid(t, f, e, rt, ry, lnw, t0):
    """chi2 over a grid of ln(width) x t0 with the amplitude solved analytically. Returns chi2[nw, nt0], amp."""
    w = np.exp(lnw)[:, None, None]
    tau = (t[None, None, :] - t0[None, :, None]) / w
    m = np.interp(tau, rt, ry)
    iv = 1 / e ** 2
    smm = (m * m * iv).sum(-1); smf = (m * f * iv).sum(-1)
    A = np.where(smm > 0, smf / np.maximum(smm, 1e-300), 0)
    A = np.clip(A, 0, None)
    chi = ((f - A[..., None] * m) ** 2 * iv).sum(-1)
    return chi, A


def fit_width(t, f, e, rt, ry, t_init, lnw_lo=-0.75, lnw_hi=0.75, dt0=15.0, prior=None):
    """Fit F(t) = A * R((t - t0)/w). Returns dict(lnw, e_lnw, t0, A, chi2, n) or None.

    The width error is the half-width of the Delta chi2 = 1 interval of the profile over t0 and A,
    inflated by sqrt(chi2/dof) when that exceeds 1.
    """
    if len(t) < 4 or len(rt) < 8:
        return None
    lnw = np.linspace(lnw_lo, lnw_hi, 61)
    t0 = t_init + np.linspace(-dt0, dt0, 41)
    chi, A = _chi2_grid(t, f, e, rt, ry, lnw, t0)
    i, j = np.unravel_index(np.argmin(chi), chi.shape)
    # refine twice on finer local grids
    cw, ct, sw, st = lnw[i], t0[j], lnw[1] - lnw[0], t0[1] - t0[0]
    for _ in range(2):
        lw2 = cw + np.linspace(-1.5 * sw, 1.5 * sw, 13); t2 = ct + np.linspace(-1.5 * st, 1.5 * st, 13)
        c2, A2 = _chi2_grid(t, f, e, rt, ry, lw2, t2)
        i2, j2 = np.unravel_index(np.argmin(c2), c2.shape)
        cw, ct, sw, st = lw2[i2], t2[j2], lw2[1] - lw2[0], t2[1] - t2[0]
    best = c2[i2, j2]; amp = A2[i2, j2]
    if amp <= 0:
        return None
    edge = (cw <= lnw_lo + 0.02) or (cw >= lnw_hi - 0.02) or abs(ct - t_init) > dt0 - 0.5
    # profile in ln w
    prof = chi.min(1)
    dof = max(len(t) - 3, 1)
    scale = max(1.0, best / dof)
    target = best + scale
    lo = hi = np.nan
    fine = np.linspace(lnw_lo, lnw_hi, 601)
    pf = np.interp(fine, lnw, prof)
    k = int(np.argmin(np.abs(fine - cw)))
    a = k
    while a > 0 and pf[a] < target:
        a -= 1
    b = k
    while b < len(fine) - 1 and pf[b] < target:
        b += 1
    err = 0.5 * (fine[b] - fine[a])
    if a == 0 or b == len(fine) - 1:
        edge = True
    return dict(lnw=cw, e_lnw=max(err, 0.5 * (lnw[1] - lnw[0]) / 3), t0=ct, A=amp, chi2=best, n=len(t), edge=edge)
