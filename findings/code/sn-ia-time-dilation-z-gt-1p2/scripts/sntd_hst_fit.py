"""Step 2: widths of the HST Type Ia supernovae (Pantheon+ photometry) relative to DES references at matched
rest wavelength.

For every HST supernova all usable bands are fitted together:
      F_f(t) = A_f * R_f( (t - T0) / w_f ),      w_f = ((1+z)/(1+z_ref,f)) ** q
R_f is the DES reference light curve (observer frame of the DES supernovae, binned median) for the DES band whose
supernovae at z_ref,f show the same rest wavelength as HST band f does at z.  Free: one date T0, one exponent q
for the supernova, one amplitude per band.  q is that supernova's own estimate of b (it also contains the
supernova's intrinsic stretch); nothing about q is assumed.
DES reference times are counted from each reference supernova's own peak in its band nearest rest-frame 4400 A,
so that the relative timing of the bands is carried by the data.

Usage: sntd_hst_fit.py [hst_phot.csv] [des_lc.npz] [des_gp.csv] [out.csv]
"""
import json
import os
import sys
import numpy as np
import pandas as pd
from sntd_common import DES, OUT, LAM
from sntd_ref import RefLib, ref_curve

TOL = 0.04
LAM_LO, LAM_HI = 3000.0, 7200.0


def build_library(lc, gp, refsnr=15.0, boot=-1):
    D = DES(lc); g = pd.read_csv(gp)
    if boot >= 0:       # bootstrap over DES reference supernovae
        pick = np.random.default_rng(boot).integers(0, D.n, D.n)
        mult = np.bincount(pick, minlength=D.n)
        g = g.loc[g.index.repeat(mult[g.i.values])]
    samp = (g.nnear >= 3) & (g.gapnear < 16) & np.isfinite(g.tpk) & (g.t_first < g.tpk - 10) & (g.t_last > g.tpk + 15)
    ref = g[samp & (g.snr_exp > refsnr) & (g.snr > 5) & (g.e_tpk < 3) & np.isfinite(g.fwhm)].copy()
    # common origin: peak date in the band nearest rest-frame 4400 A (must lie within 3740-5060 A)
    ref["dB"] = np.abs(np.log(ref.lam_rest / 4400.0))
    origin = ref[ref.dB < 0.14].sort_values("dB").groupby("i").first().tpk
    ref = ref[ref.i.isin(origin.index)]
    tau, yy = [], []
    for r in ref.itertuples():
        t, f, e = D.lc(r.i, r.band)
        m = (t > origin[r.i] - 60) & (t < origin[r.i] + 150)
        tau.append(t[m] - origin[r.i]); yy.append(f[m] / r.fpk)
    return RefLib(ref.i.values, ref.band.values, LAM[ref.band.values], ref.z.values, tau, yy)


def fit_sn(ph, LIB, tol=TOL, q_grid=np.arange(-1.5, 3.5001, 0.025), nmc=80, seed=0, pool_lever=False):
    """ph: photometry of one supernova (columns mjd, flux, err, lam_obs, filter, z). Returns dict or None."""
    z = ph.z.iloc[0]
    bands = []
    for flt, p in ph.groupby("filter"):
        lam_rest = p.lam_obs.iloc[0] / (1 + z)
        if not (LAM_LO < lam_rest < LAM_HI):
            continue
        best = None
        for rb in range(4):
            idx = LIB.members(np.log(lam_rest), rb, tol)
            if len(idx) >= 10 and (best is None or len(idx) > len(best[1])):
                best = (rb, idx)
        if best is None:
            continue
        pt, py = LIB.pool(best[1])
        rt, ry, cnt = ref_curve(pt, py)
        if len(rt) < 20:
            continue
        # lever arm ln((1+z)/(1+z_ref)) for an exact rest-wavelength match = ln(lam_HST / lam_DES);
        # pool_lever=True uses the mean redshift of the pooled reference supernovae instead (systematic variant)
        d_exact = np.log(p.lam_obs.iloc[0] / LAM[best[0]]); d_pool = np.log1p(z) - LIB.l1z[best[1]].mean()
        bands.append(dict(flt=flt, t=p.mjd.values, f=p.flux.values, e=p.err.values, rt=rt, ry=ry, rb=best[0],
                          nref=len(best[1]), delta=d_pool if pool_lever else d_exact, lam_rest=lam_rest))
    if not bands:
        return None
    # seed for the date of peak: brightest S/N-weighted epoch among the bands used
    allt = np.concatenate([b["t"] for b in bands]); alls = np.concatenate([b["f"] / b["e"] for b in bands])
    tseed = allt[np.argmax(alls)]
    for b in bands:
        m = (b["t"] > tseed - 150) & (b["t"] < tseed + 300)
        b["t"], b["f"], b["e"] = b["t"][m], b["f"][m], b["e"][m]
    bands = [b for b in bands if len(b["t"]) >= 1]
    npts = sum(len(b["t"]) for b in bands)
    T0 = tseed + np.arange(-45.0, 45.01, 1.0)
    # model values on the grid, per band (reused for the Monte Carlo errors)
    M = []
    for b in bands:
        w = np.exp(q_grid * b["delta"])[:, None, None]
        M.append(np.interp((b["t"][None, None, :] - T0[None, :, None]) / w, b["rt"], b["ry"]))

    def chi2(fluxes):
        chi = np.zeros((len(q_grid), len(T0)))
        for b, m, f in zip(bands, M, fluxes):
            iv = 1 / b["e"] ** 2
            smm = (m * m * iv).sum(-1); smf = (m * f * iv).sum(-1)
            A = np.clip(np.where(smm > 0, smf / np.maximum(smm, 1e-300), 0), 0, None)
            chi += ((f - A[..., None] * m) ** 2 * iv).sum(-1)
        return chi

    chi = chi2([b["f"] for b in bands])
    i, j = np.unravel_index(np.argmin(chi), chi.shape)
    qbest, Tbest, best = q_grid[i], T0[j], chi[i, j]
    npar = 2 + len(bands)
    dof = npts - npar
    prof = chi.min(1)
    scale = max(1.0, best / dof) if dof > 0 else np.inf
    inside = np.where(prof < best + scale)[0]
    lo, hi = (q_grid[inside.min()], q_grid[inside.max()]) if len(inside) else (np.nan, np.nan)
    edge = len(inside) == 0 or inside.min() == 0 or inside.max() == len(q_grid) - 1 or j in (0, len(T0) - 1)
    wts = np.array([len(b["t"]) for b in bands], float)
    dbar = float(np.sum(wts * [b["delta"] for b in bands]) / wts.sum())
    zref = float(np.expm1(np.log1p(z) - dbar))
    # how the points sit around the fitted peak (in units of the fitted width): is the width constrained at all?
    ph_all = np.concatenate([(b["t"] - Tbest) / np.exp(qbest * b["delta"]) for b in bands])
    sn_all = np.concatenate([b["f"] / b["e"] for b in bands])
    det = sn_all > 3
    # per-band peak date and peak flux implied by the best fit (used only to draw the stacked light curves)
    bandfit = []
    for b in bands:
        w = np.exp(qbest * b["delta"])
        m = np.interp((b["t"] - Tbest) / w, b["rt"], b["ry"])
        iv = 1 / b["e"] ** 2
        A = max(float((m * b["f"] * iv).sum() / max((m * m * iv).sum(), 1e-300)), 0.0)
        kpk = int(np.argmax(b["ry"]))
        bandfit.append(dict(flt=b["flt"], lam_rest=float(b["lam_rest"]), tpk=float(Tbest + w * b["rt"][kpk]), fpk=A * float(b["ry"][kpk]),
                            n=int(len(b["t"]))))
    # Monte Carlo error: refit with the fluxes redrawn within their errors (errors inflated by sqrt(chi2/dof) if > 1)
    e_mc = np.nan
    if dof > 0 and nmc:
        rng = np.random.default_rng(seed)
        infl = np.sqrt(scale)
        qs = []
        for _ in range(nmc):
            c = chi2([b["f"] + infl * b["e"] * rng.standard_normal(len(b["f"])) for b in bands])
            qs.append(q_grid[np.unravel_index(np.argmin(c), c.shape)[0]])
        e_mc = 0.5 * (np.percentile(qs, 84) - np.percentile(qs, 16))
    return dict(z=z, q=qbest, e_q=max(0.5 * (hi - lo), e_mc, 0.0125) if dof > 0 else np.nan, e_q_prof=0.5 * (hi - lo), e_q_mc=e_mc, T0=Tbest, chi2=best, npts=npts, nbands=len(bands), dof=dof,
                delta=dbar, zref=zref, edge=bool(edge), ndet=int(det.sum()),
                n_rise=int((det & (ph_all < -3)).sum()), n_fall=int((det & (ph_all > 10)).sum()), bandfit=json.dumps(bandfit),
                bands=";".join(f"{b['flt'].replace('WFC3_IR_', '').replace('ACS_WFC_', '').replace('_ACS', '').replace('_NIC2', '(NIC2)')}"
                               f":{len(b['t'])}pt>DES-{'griz'[b['rb']]}@z{np.expm1(np.log1p(z) - b['delta']):.2f}" for b in bands))


def main(phot, lc, gp, out, boot=-1, nmc=80, pool_lever=False, tol=TOL):
    LIB = build_library(lc, gp, boot=boot)
    ph = pd.read_csv(phot)
    rows = []
    for sn, p in ph.groupby("sn"):
        r = fit_sn(p, LIB, nmc=nmc, pool_lever=pool_lever, tol=tol)
        if r is None:
            r = dict(z=p.z.iloc[0], q=np.nan, npts=0, nbands=0, dof=-9, edge=True)
        r["sn"] = sn
        rows.append(r)
    df = pd.DataFrame(rows).sort_values("z")
    if out:
        df.to_csv(out, index=False, float_format="%.5g")
    return df


if __name__ == "__main__":
    a = sys.argv[1:]
    df = main(a[0] if a else os.path.join(OUT, "hst_phot.csv"), a[1] if len(a) > 1 else os.path.join(OUT, "des_lc.npz"),
              a[2] if len(a) > 2 else os.path.join(OUT, "des_gp.csv"), a[3] if len(a) > 3 else os.path.join(OUT, "hst_fit.csv"))
    pd.set_option("display.width", 250)
    print(df[["sn", "z", "q", "e_q", "npts", "nbands", "dof", "chi2", "delta", "zref", "ndet", "n_rise", "n_fall", "edge", "e_q_prof", "e_q_mc"]].to_string())
