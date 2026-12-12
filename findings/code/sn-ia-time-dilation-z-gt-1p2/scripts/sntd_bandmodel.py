"""Band bookkeeping for DES that does not involve the time axis. -> results/sn_time/des_bandmodel.npz

 lam_mean[4]   : mean wavelength of each DECam band (filter x atmosphere curve)
 zgrid         : redshift grid
 leff[4, nz]   : photon-weighted effective wavelength of each band for the SALT3 Type Ia spectrum at maximum
                 (used only as a systematic variant of the wavelength matching)
 fstd[4, nz]   : peak FLUXCAL of a standard Type Ia (x1 = 0, c = 0) at redshift z, from the SALT3 spectrum and
                 the Hubble relation of the z < 0.4 DES supernovae.  Used only to define a selection that does
                 not depend on how bright an individual supernova happened to be (the "expected S/N").
"""
import os
import numpy as np
from astropy.cosmology import FlatLambdaCDM
from sntd_common import DES, OUT
from sntd_sim import Salt3Bands, load_decam, load_x0, calibrate, ALPHA, BETA

S = Salt3Bands(); lam, T = load_decam(); D = DES()
x0 = load_x0(D)
idx = np.where(np.isfinite(D.salt_x1) & np.isfinite(x0))[0]
cal_file = os.path.join(OUT, "sim_calibration.npy")
cal = np.load(cal_file) if os.path.exists(cal_file) else calibrate(D, S, idx)[0]
cosmo = FlatLambdaCDM(H0=70, Om0=0.315)
near = idx[D.z[idx] < 0.4]
M = np.median(-2.5 * np.log10(x0[near]) - cosmo.distmod(D.zcmb[near]).value + ALPHA * D.salt_x1[near] - BETA * D.salt_c[near])
zg = np.linspace(0.01, 1.35, 135)
k0 = int(np.argmin(np.abs(S.ph)))
leff = np.zeros((4, len(zg))); fstd = np.zeros((4, len(zg)))
for j, z in enumerate(zg):
    cv = S.curves(z, 0.0, 0.0)
    x0s = 10 ** (-0.4 * (cosmo.distmod(z).value + M))
    wo = S.wv * (1 + z); sed = S.M0[k0]
    for b in range(4):
        Tb = np.interp(wo, lam, T[b], left=0, right=0)
        leff[b, j] = np.trapezoid(wo * Tb * sed * wo, wo) / max(np.trapezoid(Tb * sed * wo, wo), 1e-300)
        fstd[b, j] = cal[b] * x0s * cv[b].max()
lam_mean = np.array([np.trapezoid(lam * t, lam) / np.trapezoid(t, lam) for t in T])
np.savez(os.path.join(OUT, "des_bandmodel.npz"), lam_mean=lam_mean, zgrid=zg, leff=leff, fstd=fstd, M=M)
print("mean wavelengths", lam_mean.round(0), "M", M)
for z in (0.2, 0.5, 0.8, 1.1):
    j = np.argmin(np.abs(zg - z)); print(z, "leff", leff[:, j].round(0), "fstd", fstd[:, j].round(1))
