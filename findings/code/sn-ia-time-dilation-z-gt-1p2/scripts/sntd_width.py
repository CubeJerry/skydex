"""Model-independent width of one light curve in one band, in observer days (no redshift is used anywhere here).

measure_gp(t, f, e): Gaussian-process fit; returns the time of peak, the peak flux, the times at which the curve
rises through and falls back to half of peak, and sampling diagnostics. Uncertainties come from posterior draws.
"""
import numpy as np
from sntd_common import gp_fit, half_width

KEYS = ["tpk", "fpk", "tr", "tf", "fwhm", "e_tpk", "e_lnfpk", "e_lnfwhm", "e_lnrise", "e_lnfall", "L", "snr", "npt",
        "nin", "gap", "pre", "post", "fracok", "t_first", "t_last", "nnear", "gapnear"]
KAPPA = 0.9   # GP length scale = KAPPA x the light curve's own measured width (iterated), so the smoothing scales with the curve


def measure_gp(t, f, e, nsamp=60, rng=None, step=1.0, kappa=KAPPA, window=(110.0, 160.0), lmax=90.0, t0=None):
    out = dict.fromkeys(KEYS, np.nan)
    out["npt"] = len(t)
    if len(t) < 6:
        return out
    # coarse location of the peak: best 3-point running S/N-weighted mean
    o = np.argsort(t); t = t[o]; f = f[o]; e = e[o]
    w = 1 / e ** 2
    k = np.convolve(f * w, np.ones(3), "same") / np.convolve(w, np.ones(3), "same")
    s = k * np.sqrt(np.convolve(w, np.ones(3), "same"))
    j = int(np.argmax(np.where(s > 4, k, -np.inf))) if np.any(s > 4) else int(np.argmax(s))
    t0 = t[j] if t0 is None else t0
    m = (t > t0 - window[0]) & (t < t0 + window[1])
    if m.sum() < 6:
        return out
    tt, ff, ee = t[m], f[m], e[m]
    step = max(step, (tt.max() - tt.min()) / 450.0)
    tg = np.arange(tt.min(), tt.max() + step, step)
    if len(tg) < 20:
        return out
    # first pass: length scale by marginal likelihood; then tie the length to the measured width and iterate
    mu, L, draws = gp_fit(tt, ff, ee, tg=tg, lengths=tuple(x for x in (6, 9, 13, 18, 25, 35, 50, 70, 100, 140, 200) if x <= max(lmax, 70)))
    tpk, fpk, tr, tf = half_width(tg, mu)
    if kappa and np.isfinite(tr + tf):
        for _ in range(8):
            Ln = float(np.clip(kappa * (tf - tr), 5.0, lmax))
            if abs(Ln - L) < 0.3:
                break
            L = Ln
            mu, _, _ = gp_fit(tt, ff, ee, lengths=(L,), tg=tg)
            tpk, fpk, tr, tf = half_width(tg, mu)
            if not np.isfinite(tr + tf):
                break
    if nsamp and np.isfinite(tpk):
        mu, _, draws = gp_fit(tt, ff, ee, lengths=(L,), tg=tg, nsamp=nsamp, rng=rng)
    out.update(tpk=tpk, fpk=fpk, tr=tr, tf=tf, L=L, t_first=tt.min(), t_last=tt.max())
    if not np.isfinite(tpk):
        return out
    out["snr"] = fpk / np.median(ee)
    near = (tt > tpk - 15) & (tt < tpk + 25)          # sampling near peak in fixed observer days (not tied to the width)
    out["nnear"] = near.sum()
    tn = tt[(tt > tpk - 40) & (tt < tpk + 60)]
    lo = tn[tn <= tpk - 15].max() if np.any(tn <= tpk - 15) else tpk - 40
    hi = tn[tn >= tpk + 25].min() if np.any(tn >= tpk + 25) else tpk + 60
    out["gapnear"] = np.max(np.diff(np.concatenate([[lo], tt[near], [hi]])))
    if not (np.isfinite(tr) and np.isfinite(tf)):
        return out
    fw = tf - tr
    out["fwhm"] = fw
    inside = (tt >= tr) & (tt <= tf)
    out["nin"] = inside.sum()
    edges = np.concatenate([[tr], tt[inside], [tf]])
    out["gap"] = np.max(np.diff(edges)) / fw
    out["pre"] = np.sum(tt < tr)      # points before the half-rise time (baseline is sampled)
    out["post"] = np.sum(tt > tf)     # points after the half-fall time
    if draws is not None:
        r = np.array([half_width(tg, y) for y in draws])
        ok = np.isfinite(r).all(1) & (np.abs(r[:, 0] - tpk) < fw)
        out["fracok"] = ok.mean()
        if ok.sum() >= 10:
            r = r[ok]
            out["e_tpk"] = np.std(r[:, 0])
            out["e_lnfpk"] = np.std(np.log(r[:, 1]))
            out["e_lnfwhm"] = np.std(np.log(r[:, 3] - r[:, 2]))
            out["e_lnrise"] = np.std(np.log(np.clip(r[:, 0] - r[:, 2], 0.3, None)))
            out["e_lnfall"] = np.std(np.log(np.clip(r[:, 3] - r[:, 0], 0.3, None)))
    return out
