#!/usr/bin/env python3
"""
Standalone reproduction script for the TESS Sector 97 prompt optical flash
precovery of GRB 251002A (z = 2.178).

Reads the committed strap-subtracted 200-s TESS FFI photometry table
(`grb251002a_tess_200s.csv`) and compiled GCN optical/NIR follow-up table
(`grb251002a_gcn_photometry.csv`) in this directory and reproduces:
  1. Prompt exposure duty-cycle correction ([0, +68.7 s] post Fermi GBM T0)
     and Galactic-extinction-corrected (A_T = 0.089 mag) upper limits on peak mag.
  2. Exact exposure-bin-integrated power-law fit over [68.7, 2068.7 s] (10 frames)
     avoiding Jensen's inequality bias, and prompt/reverse-shock excess ratios.
  3. Rest-frame NUV (lambda_rest = 247.5 nm) monochromatic luminosity lower bound
     (Planck18 cosmology) and k-corrected 1-10,000 keV E_iso from Fermi GBM
     (GCN 42093).
  4. Late 4-frame TESS stack ([1468.7, 2268.7 s]) and cross-check against
     simultaneous BOOTES-6 (GCN 42066) and SVOM/VT (GCN 42061) photometry.

Raw FFI pixels (15x15 cutout, Sector 97 Cam 1 CCD 4) are publicly available via:
  MAST TESSCut: ra=13.908125, dec=-5.566778, size=15, sector=97
  (https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=13.908125&dec=-5.566778&y=15&x=15&sector=97)
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

import numpy as np
from scipy.optimize import curve_fit

HERE = Path(__file__).resolve().parent

# Empirical 3x3 aperture AB zero point calibrated on 3 isolated Gaia DR3 stars
# in the 25x25 Sector 97 Cam 1 CCD 4 stamp (ZP_Vega = 20.279 +/- 0.034; +0.43 AB).
ZP_AB_3X3 = 20.709
ZP_ERR = 0.034

# GRB 251002A redshift (VLT/X-shooter, GCN 42076) and Planck18 luminosity distance
Z_GRB = 2.178
DL_MPC_PLANCK18 = 17673.4  # Mpc (H0=67.66, Om0=0.30966)
MPC_TO_CM = 3.085677581491367e24
LAMBDA_TESS_NM = 786.5  # TESS pivot wavelength (nm)
C_M_S = 2.99792458e8

# Galactic dust extinction along (RA=13.908125, Dec=-5.566778):
# Schlafly & Finkbeiner (2011) E(B-V) = 0.0446 mag -> A_TESS ~ 2.00 * E(B-V) = 0.089 mag
EBV_GAL = 0.0446
A_TESS_GAL = 0.089


def load_tess_table() -> list[dict[str, float]]:
    rows: list[dict[str, float]] = []
    with (HERE / "grb251002a_tess_200s.csv").open(newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            parsed: dict[str, float] = {}
            for k, v in r.items():
                parsed[k] = float(v) if v != "" else math.nan
            rows.append(parsed)
    return rows


def load_gcn_table() -> list[dict[str, str]]:
    with (HERE / "grb251002a_gcn_photometry.csv").open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def exact_k_corrected_eiso() -> tuple[float, float]:
    """Compute k-corrected rest-frame 1-10,000 keV E_iso from Fermi GBM GCN 42093."""
    # Verbatim GCN 42093 (Smith, Mukherjee & Meegan, Fermi GBM):
    #   T90 ~ 26 s (50-300 keV), 10-1000 keV fluence = (4.6 +/- 0.2)e-6 erg/cm^2
    #   CPL fit (T0-6.9 to T0+14.6 s): alpha = -0.88 +/- 0.07, E_peak = 180 +/- 10 keV
    #   Band fit: alpha = -0.7 +/- 0.1, beta = -2.2 +/- 0.1, E_peak = 140 +/- 20 keV
    fluence_obs = 4.6e-6

    def integrate_cpl(e_lo: float, e_hi: float, alpha_g: float = -0.88, ep: float = 180.0, n: int = 20000) -> float:
        e0 = ep / (2.0 + alpha_g)
        ee = np.geomspace(e_lo, e_hi, n)
        ef_e = ee * (ee**alpha_g) * np.exp(-ee / e0)
        return float(np.trapezoid(ef_e, ee))

    def integrate_band(
        e_lo: float, e_hi: float, alpha_g: float = -0.7, beta_g: float = -2.2, ep: float = 140.0, n: int = 20000
    ) -> float:
        e0 = ep / (2.0 + alpha_g)
        eb = (alpha_g - beta_g) * e0
        ee = np.geomspace(e_lo, e_hi, n)
        n_e = np.where(
            ee < eb,
            (ee / 100.0) ** alpha_g * np.exp(-ee / e0),
            ((eb / 100.0) ** (alpha_g - beta_g)) * np.exp(beta_g - alpha_g) * (ee / 100.0) ** beta_g,
        )
        return float(np.trapezoid(ee * n_e, ee))

    k_cpl = integrate_cpl(1.0 / (1.0 + Z_GRB), 1e4 / (1.0 + Z_GRB)) / integrate_cpl(10.0, 1000.0)
    k_band = integrate_band(1.0 / (1.0 + Z_GRB), 1e4 / (1.0 + Z_GRB)) / integrate_band(10.0, 1000.0)
    dl_cm = DL_MPC_PLANCK18 * MPC_TO_CM
    prefac = 4.0 * math.pi * (dl_cm**2) * fluence_obs / (1.0 + Z_GRB)
    return prefac * k_cpl, prefac * k_band


def main() -> None:
    tess = load_tess_table()
    gcn = load_gcn_table()

    # 1. Prompt frame (peak SNR frame straddling Fermi GBM T0)
    peak = max(tess, key=lambda r: r["snr_3x3"])
    t_act = peak["dt_end_s"]  # 68.7 s post Fermi GBM T0
    flux_pk = peak["flux_3x3_es"]
    m_raw = peak["T_AB"]
    m_act = m_raw - 2.5 * math.log10(200.0 / t_act)
    m_act_dered = m_act - A_TESS_GAL

    # Monochromatic rest-frame NUV luminosity nu * L_nu at lambda_rest = 786.5 / 3.178 = 247.5 nm
    dl_cm = DL_MPC_PLANCK18 * MPC_TO_CM
    nu_obs = C_M_S / (LAMBDA_TESS_NM * 1e-9)
    fnu_obs_jy = 3631.0 * 10.0 ** (-0.4 * m_act)
    fnu_dered_jy = 3631.0 * 10.0 ** (-0.4 * m_act_dered)
    nu_lnu_obs = 4.0 * math.pi * (dl_cm**2) * (fnu_obs_jy * 1e-23) * nu_obs
    nu_lnu_dered = 4.0 * math.pi * (dl_cm**2) * (fnu_dered_jy * 1e-23) * nu_obs

    print("=== GRB 251002A (TESS Sector 97, Cam 1 CCD 4) Reproduction ===")
    print(f"Prompt exposure: [{peak['dt_start_s']:.1f}, +{peak['dt_end_s']:.1f}] s around Fermi GBM T0")
    print(f"  3x3 flux = {flux_pk:.2f} +/- {peak['flux_err_es']:.2f} e-/s (+{peak['snr_3x3']:.2f} sigma; 1px +{peak['snr_1px']:.2f} sigma)")
    print(f"  Raw 200-s average: T_AB = {m_raw:.3f} +/- {peak['T_AB_tot_err']:.3f}")
    print(f"  Duty-cycle corrected [0, +{t_act:.1f} s]: T_AB <= {m_act:.2f} (F_nu >= {fnu_obs_jy*1e3:.1f} mJy)")
    print(f"  Galactic-extinction corrected (A_T={A_TESS_GAL:.3f}): T_AB,0 <= {m_act_dered:.2f} (F_nu,0 >= {fnu_dered_jy*1e3:.1f} mJy)")
    print(f"  Rest-frame NUV ({LAMBDA_TESS_NM/(1+Z_GRB):.1f} nm) nu*L_nu >= {nu_lnu_obs:.2e} erg/s ({nu_lnu_dered:.2e} erg/s dered)")

    # 2. Exact exposure-bin-integrated power-law fit over [68.7, 2068.7 s] (10 consecutive post-T0 frames)
    fit_rows = [r for r in tess if r["dt_start_s"] > 50.0 and r["dt_end_s"] <= 2100.0]
    t1 = np.array([r["dt_start_s"] for r in fit_rows], dtype=float)
    t2 = np.array([r["dt_end_s"] for r in fit_rows], dtype=float)
    y = np.array([r["flux_3x3_es"] for r in fit_rows], dtype=float)
    yerr = np.array([r["flux_err_es"] for r in fit_rows], dtype=float)

    def bin_integrated_pl(_idx: np.ndarray, f100: float, alpha: float) -> np.ndarray:
        if abs(alpha - 1.0) < 1e-5:
            return f100 * 100.0 * np.log(t2 / t1) / (t2 - t1)
        return f100 * (100.0**alpha) * (t2 ** (1.0 - alpha) - t1 ** (1.0 - alpha)) / ((1.0 - alpha) * (t2 - t1))

    popt, pcov = curve_fit(bin_integrated_pl, np.arange(len(y)), y, sigma=yerr, absolute_sigma=True, p0=[320.0, 1.2])
    perr = np.sqrt(np.diag(pcov))
    f100_fit, alpha_fit = float(popt[0]), float(popt[1])
    pred = bin_integrated_pl(np.arange(len(y)), f100_fit, alpha_fit)
    chi2 = float(np.sum(((y - pred) / yerr) ** 2))
    dof = len(y) - 2

    print(f"\nExact bin-integrated power-law fit ([{t1[0]:.1f}, {t2[-1]:.1f}] s, N={len(y)} frames):")
    print(f"  alpha = {alpha_fit:.3f} +/- {perr[1]:.3f} | F_100s = {f100_fit:.1f} +/- {perr[0]:.1f} e-/s | chi2/dof = {chi2:.2f}/{dof}")
    for t_on in (7.9, 10.0, 15.0):
        f_pred = f100_fit * (100.0**alpha_fit) * (t_act ** (1.0 - alpha_fit) - t_on ** (1.0 - alpha_fit)) / ((1.0 - alpha_fit) * 200.0)
        print(f"  Prompt excess vs unbroken t^(-{alpha_fit:.2f}) from t_on={t_on:4.1f} s: pred={f_pred:.1f} vs obs={flux_pk:.1f} e-/s -> {flux_pk / f_pred:.2f}x")

    # 3. Late 4-frame stack [1468.7, 2268.7 s]
    late_rows = [r for r in tess if 1500.0 <= r["dt_mid_s"] <= 2200.0]
    f_late = float(np.mean([r["flux_3x3_es"] for r in late_rows]))
    e_late = late_rows[0]["flux_err_es"] / math.sqrt(len(late_rows))
    m_late = ZP_AB_3X3 - 2.5 * math.log10(f_late)
    me_late = math.hypot(1.0857 * e_late / f_late, ZP_ERR)
    t_late_mid = float(np.mean([r["dt_mid_s"] for r in late_rows]))
    print(f"\nLate 4-frame stack ([1468.7, 2268.7] s, mid +{t_late_mid:.0f} s): {f_late:.2f} +/- {e_late:.2f} e-/s (+{f_late/e_late:.1f} sigma) -> T_AB = {m_late:.2f} +/- {me_late:.2f}")

    # 4. Cross-check against contemporaneous SVOM/VT and BOOTES-6
    f_369 = next(r for r in tess if abs(r["dt_mid_s"] - 368.7) < 5.0)
    svom_vt = next(r for r in gcn if r["facility"] == "SVOM/VT")
    b6_387 = next(r for r in gcn if r["facility"] == "BOOTES-6" and abs(float(r["dt_mid_s"]) - 387.0) < 5.0)
    print("\nSimultaneous photometric anchor check (~+370-390 s):")
    print(f"  TESS S97 (+368.7 s): T_AB = {f_369['T_AB']:.2f} +/- {f_369['T_AB_tot_err']:.2f}")
    print(f"  SVOM/VT  (+390.0 s): VT_R = {float(svom_vt['mag_ab']):.2f} +/- {float(svom_vt['mag_err']):.2f} (GCN 42061)")
    print(f"  BOOTES-6 (+387.0 s): G_AB = {float(b6_387['mag_ab']):.2f} +/- {float(b6_387['mag_err']):.2f} (GCN 42066)")

    # 5. Rest-frame 1-10,000 keV E_iso
    eiso_cpl, eiso_band = exact_k_corrected_eiso()
    print(f"\nK-corrected E_iso (1-10,000 keV rest, Fermi GBM GCN 42093):")
    print(f"  CPL  (alpha=-0.88, E_p=180 keV):            {eiso_cpl:.2e} erg")
    print(f"  Band (alpha=-0.7, beta=-2.2, E_p=140 keV):  {eiso_band:.2e} erg")


if __name__ == "__main__":
    main()
