#!/usr/bin/env python3
"""
Generate publication vector figures (fig_profiles.pdf and fig_controls.pdf)
for paper.tex directly from results.json produced by analyze.py.

Usage:
  python3 findings/code/euclid-dr1-cosmic-noon-merger-physics/make_figures.py
"""
from __future__ import annotations

import json
import math
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent


def setup_style() -> None:
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 8.5,
        "axes.labelsize": 9.0,
        "axes.titlesize": 9.4,
        "xtick.labelsize": 8.0,
        "ytick.labelsize": 8.0,
        "legend.fontsize": 7.0,
        "axes.linewidth": 0.8,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    })


def make_fig_profiles(res: dict) -> None:
    fig, axes = plt.subplots(
        2, 2,
        figsize=(11.2, 8.0),
        gridspec_kw={"wspace": 0.28, "hspace": 0.34},
    )
    ax1, ax2, ax3, ax4 = axes.ravel()

    cn = res["cosmic_noon_rp_profile"]
    rp_med = np.array([r["rp_med"] for r in cn], dtype=float)
    r_grid = np.geomspace(12.0, 265.0, 250)

    # =========================================================================
    # Panel (a): Cosmic-Noon Multi-Probe Radial Curves (sSFR, L(Ha), [NII]/Ha)
    # =========================================================================
    ax1.axhline(0.0, color="#64748b", lw=0.9, ls="--", zorder=1)
    ax1.axvspan(12.0, 50.0, color="#eff6ff", alpha=0.75, zorder=0)
    ax1.text(24.0, 0.088, "Close-pair\ninteraction zone", ha="center", va="top",
             fontsize=6.8, color="#1d4ed8", style="italic")

    # MLE exponential curves
    m_ssfr = res["mle_fits"]["cn_d_ssfr_phys"]
    y_ssfr_fit = m_ssfr["A0"] * np.exp(-r_grid / m_ssfr["r0_kpc"]) + m_ssfr["c0"]
    ax1.plot(r_grid, y_ssfr_fit, color="#0284c7", lw=1.6, zorder=3)

    m_hal = res["mle_fits"].get("cn_d_ha_lum_phys", {})
    if "A0" in m_hal:
        y_hal_fit = m_hal["A0"] * np.exp(-r_grid / m_hal["r0_kpc"]) + m_hal["c0"]
        ax1.plot(r_grid, y_hal_fit, color="#0d9488", lw=1.4, ls="-.", zorder=3)

    m_nii = res["mle_fits"].get("cn_d_nii_ha_phys", {})
    if "A0" in m_nii:
        y_nii_fit = m_nii["A0"] * np.exp(-r_grid / m_nii["r0_kpc"]) + m_nii["c0"]
        ax1.plot(r_grid, y_nii_fit, color="#7c3aed", lw=1.4, ls=":", zorder=3)

    # Data points
    ax1.errorbar(
        rp_med * 0.96,
        [r["d_ssfr"]["phys_mean"] for r in cn],
        yerr=[r["d_ssfr"]["phys_se"] for r in cn],
        fmt="o", ms=5.0, color="#0284c7", ecolor="#0284c7", elinewidth=1.1, capsize=2.2, zorder=6,
        label=r"SED $\Delta\log\,\mathrm{sSFR}$ (phys, $N=134{,}569$)",
    )
    ax1.errorbar(
        rp_med * 1.04,
        [r["d_log_ha_lum"]["phys_mean"] for r in cn],
        yerr=[r["d_log_ha_lum"]["phys_se"] for r in cn],
        fmt="D", ms=4.5, color="#0d9488", ecolor="#0d9488", elinewidth=1.1, capsize=2.2, zorder=6,
        label=r"Direct NISP $\Delta\log\,L(\mathrm{H}\alpha)$ (phys)",
    )
    ax1.errorbar(
        rp_med,
        [r["d_log_nii_ha"]["phys_mean"] for r in cn],
        yerr=[r["d_log_nii_ha"]["phys_se"] for r in cn],
        fmt="v", ms=5.0, color="#7c3aed", ecolor="#7c3aed", elinewidth=1.1, capsize=2.2, zorder=6,
        label=r"Direct NISP $\Delta\log([\mathrm{N\,II}]/\mathrm{H}\alpha)$ (dilution)",
    )
    ax1.errorbar(
        rp_med * 1.02,
        [r["d_ssfr"]["null_mean"] for r in cn],
        yerr=[r["d_ssfr"]["null_se"] for r in cn],
        fmt="s", ms=3.8, mfc="white", mec="#64748b", ecolor="#94a3b8", elinewidth=0.9, capsize=1.8, zorder=4,
        label=r"Velocity-offset null ($3-15\times10^3\,\mathrm{km\,s^{-1}}$)",
    )
    ax1.errorbar(
        rp_med * 0.98,
        [r["d_log_nii_ha"]["null_mean"] for r in cn],
        yerr=[r["d_log_nii_ha"]["null_se"] for r in cn],
        fmt="^", ms=3.6, mfc="white", mec="#a78bfa", ecolor="#c4b5fd", elinewidth=0.9, capsize=1.6, zorder=4,
        label=r"Velocity-offset null $[\mathrm{N\,II}]/\mathrm{H}\alpha$",
    )

    ax1.set_xscale("log")
    ax1.set_xlim(12.0, 275.0)
    ax1.set_ylim(-0.125, 0.095)
    ax1.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{int(x)}"))
    ax1.xaxis.set_minor_formatter(mticker.NullFormatter())
    ax1.set_xticks([15, 25, 50, 100, 200])
    ax1.set_xlabel(r"Projected physical separation $r_p$ (kpc)")
    ax1.set_ylabel(r"Offset vs. matched isolated twins (dex)")
    ax1.set_title(r"(a) Cosmic Noon ($z=0.85-1.85$): Damped SF & Gas Dilution", fontweight="bold", pad=6)
    ax1.grid(True, which="major", ls=":", lw=0.45, color="#cbd5e1", zorder=0)
    ax1.legend(loc="lower right", frameon=True, framealpha=0.95, edgecolor="#cbd5e1", fontsize=6.4)

    # =========================================================================
    # Panel (b): 0.16" VIS Tidal Asymmetry vs Velocity-Offset Optical Null
    # =========================================================================
    ax2.axhline(0.0, color="#64748b", lw=0.9, ls="--", zorder=1)
    ax2.axvspan(12.0, 50.0, color="#fef2f2", alpha=0.70, zorder=0)

    asym_p = np.array([r["d_asymmetry"]["phys_mean"] for r in cn], dtype=float)
    asym_p_se = np.array([r["d_asymmetry"]["phys_se"] for r in cn], dtype=float)
    asym_n = np.array([r["d_asymmetry"]["null_mean"] for r in cn], dtype=float)
    asym_n_se = np.array([r["d_asymmetry"]["null_se"] for r in cn], dtype=float)
    asym_d = np.array([r["d_asymmetry"]["diff_phys_minus_null"] for r in cn], dtype=float)
    asym_d_se = np.array([r["d_asymmetry"]["diff_se"] for r in cn], dtype=float)

    m_ap = res["mle_fits"]["cn_d_asymmetry_phys"]
    y_ap_fit = m_ap["A0"] * np.exp(-r_grid / m_ap["r0_kpc"]) + m_ap["c0"]
    ax2.plot(r_grid, y_ap_fit, color="#dc2626", lw=1.6, zorder=3,
             label=rf"Physical pairs MLE ($r_0={m_ap['r0_kpc']:.1f}$ kpc, $\Delta 2\ln\mathcal{{L}}={m_ap['d2lnL_vs_const']:.0f}$)")

    ax2.fill_between(rp_med, asym_n, asym_p, color="#fca5a5", alpha=0.28, zorder=2, label="Net physical tidal distortion")
    ax2.errorbar(
        rp_med * 0.98, asym_p, yerr=asym_p_se,
        fmt="o", ms=5.0, color="#dc2626", ecolor="#dc2626", elinewidth=1.1, capsize=2.2, zorder=6,
        label=r"Physical pairs ($|\Delta v|<500\,\mathrm{km\,s^{-1}}$)",
    )
    ax2.errorbar(
        rp_med * 1.02, asym_n, yerr=asym_n_se,
        fmt="s", ms=4.2, mfc="white", mec="#475569", ecolor="#64748b", elinewidth=1.0, capsize=2.0, zorder=5,
        label=r"Velocity-offset null (identical $\theta \geq 2''$)",
    )
    ax2.errorbar(
        rp_med, asym_d, yerr=asym_d_se,
        fmt="D", ms=4.5, color="#b45309", ecolor="#b45309", elinewidth=1.1, capsize=2.2, zorder=6,
        label=r"Double-differential $\Delta A_{\rm phys} - \Delta A_{\rm null}$",
    )

    ax2.annotate(
        f"+{asym_d[0]:.3f} (+{cn[0]['d_asymmetry']['diff_z']:.1f}$\\sigma$)",
        xy=(rp_med[0], asym_d[0]), xytext=(28.0, 0.041),
        fontsize=7.3, color="#92400e", fontweight="bold",
        arrowprops={"arrowstyle": "->", "color": "#b45309", "lw": 0.9},
    )

    ax2.set_xscale("log")
    ax2.set_xlim(12.0, 275.0)
    ax2.set_ylim(-0.008, 0.076)
    ax2.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{int(x)}"))
    ax2.xaxis.set_minor_formatter(mticker.NullFormatter())
    ax2.set_xticks([15, 25, 50, 100, 200])
    ax2.set_xlabel(r"Projected physical separation $r_p$ (kpc)")
    ax2.set_ylabel(r"Euclid VIS ($0.16''$) asymmetry excess $\Delta A$")
    ax2.set_title(r"(b) Violent $0.16''$ VIS Tidal Distortion Above Optical Null", fontweight="bold", pad=6)
    ax2.grid(True, which="major", ls=":", lw=0.45, color="#cbd5e1", zorder=0)
    ax2.legend(loc="upper right", frameon=True, framealpha=0.95, edgecolor="#cbd5e1")

    # =========================================================================
    # Panel (c): Virial Velocity Turn-Off |dv| at Close Separation (12-50 kpc)
    # =========================================================================
    vel = res["virial_velocity_profile"]
    dv_x = np.array([max(v["dv_med"], 35.0) for v in vel], dtype=float)
    vs = np.array([v["d_ssfr_mean"] for v in vel], dtype=float)
    vs_se = np.array([v["d_ssfr_se"] for v in vel], dtype=float)
    va = np.array([v["d_asym_mean"] for v in vel], dtype=float)
    va_se = np.array([v["d_asym_se"] for v in vel], dtype=float)

    ax3.axhline(0.0, color="#64748b", lw=0.9, ls="--", zorder=1)
    ax3.axvline(500.0, color="#0f172a", lw=1.0, ls=":", zorder=2)
    ax3.axvspan(20.0, 500.0, color="#ecfdf5", alpha=0.65, zorder=0)
    ax3.text(125.0, -0.023, "Bound halo regime\n($|\\Delta v| < 500\\,\\mathrm{km\\,s^{-1}}$)",
             ha="center", va="bottom", fontsize=7.0, color="#065f46", style="italic")
    ax3.text(3200.0, -0.023, "Unbound chance\nprojections",
             ha="center", va="bottom", fontsize=7.0, color="#475569", style="italic")

    ax3.errorbar(
        dv_x * 0.95, vs, yerr=vs_se,
        fmt="o-", ms=5.0, lw=1.4, color="#0284c7", ecolor="#0284c7", elinewidth=1.1, capsize=2.2, zorder=5,
        label=r"$\Delta\log\,\mathrm{sSFR}$ (dex, $r_p=12-50$ kpc)",
    )
    ax3.errorbar(
        dv_x * 1.05, va, yerr=va_se,
        fmt="D-", ms=4.5, lw=1.3, color="#dc2626", ecolor="#dc2626", elinewidth=1.1, capsize=2.2, zorder=5,
        label=r"VIS $\Delta A$ (tidal asymmetry)",
    )

    ax3.set_xscale("log")
    ax3.set_xlim(25.0, 14000.0)
    ax3.set_ylim(-0.026, 0.068)
    ax3.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
    ax3.xaxis.set_minor_formatter(mticker.NullFormatter())
    ax3.set_xticks([50, 100, 250, 500, 1000, 3000, 10000])
    ax3.set_xlabel(r"Rest-frame pairwise velocity offset $|\Delta v|$ ($\mathrm{km\,s^{-1}}$)")
    ax3.set_ylabel(r"Close-pair excess vs. isolated twins")
    ax3.set_title(r"(c) Virial Velocity Turn-Off ($r_p=12-50$ kpc, $N=43{,}444$)", fontweight="bold", pad=6)
    ax3.grid(True, which="major", ls=":", lw=0.45, color="#cbd5e1", zorder=0)
    ax3.legend(loc="upper right", frameon=True, framealpha=0.95, edgecolor="#cbd5e1")

    # =========================================================================
    # Panel (d): 10-Gyr Cosmic Evolution (SDSS z=0.07 -> Euclid z=1.57)
    # =========================================================================
    evo = res["cosmic_evolution"]
    z_pts = np.array([e["z_med"] for e in evo], dtype=float)
    s25_cw = np.array([e["d_ssfr_25_minus_wide"]["diff"] for e in evo], dtype=float)
    s25_se = np.array([e["d_ssfr_25_minus_wide"]["se"] for e in evo], dtype=float)
    s50_cw = np.array([e["d_ssfr_50_minus_wide"]["diff"] for e in evo], dtype=float)
    s50_se = np.array([e["d_ssfr_50_minus_wide"]["se"] for e in evo], dtype=float)
    w_env = np.array([e["d_ssfr_wide_phys"] for e in evo], dtype=float)
    w_env_se = np.array([e["d_ssfr_wide_phys_se"] for e in evo], dtype=float)

    ax4.axhline(0.0, color="#64748b", lw=0.9, ls="--", zorder=1)
    ax4.axvspan(0.85, 1.85, color="#f5f3ff", alpha=0.65, zorder=0)
    ax4.text(1.33, -0.036, "Euclid Cosmic Noon (z = 0.85–1.85)", ha="center", va="bottom",
             fontsize=6.9, color="#5b21b6", style="italic")

    ax4.errorbar(
        z_pts - 0.015, s25_cw, yerr=s25_se,
        fmt="o-", ms=5.5, lw=1.6, color="#0284c7", ecolor="#0284c7", elinewidth=1.2, capsize=2.4, zorder=6,
        label=r"SED $\Delta\log\,\mathrm{sSFR}$ ($12-25$ minus $175-280$ kpc)",
    )
    ax4.errorbar(
        z_pts + 0.015, s50_cw, yerr=s50_se,
        fmt="s--", ms=4.5, lw=1.2, color="#0369a1", mfc="white", mec="#0369a1", ecolor="#0369a1",
        elinewidth=1.0, capsize=2.0, zorder=5,
        label=r"SED $\Delta\log\,\mathrm{sSFR}$ ($12-50$ minus $175-280$ kpc)",
    )

    # Direct spectroscopic L(Ha) across SDSS + Euclid Cosmic Noon
    z_ha, y_ha, se_ha = [], [], []
    for e in evo:
        if "d_ha_lum_25_minus_wide" in e and e["d_ha_lum_25_minus_wide"]["diff"] is not None:
            z_ha.append(e["z_med"])
            y_ha.append(e["d_ha_lum_25_minus_wide"]["diff"])
            se_ha.append(e["d_ha_lum_25_minus_wide"]["se"])
    ax4.errorbar(
        np.array(z_ha) + 0.025, y_ha, yerr=se_ha,
        fmt="D:", ms=5.0, lw=1.3, color="#0d9488", ecolor="#0d9488", elinewidth=1.1, capsize=2.2, zorder=6,
        label=r"Direct $\Delta\log\,L(\mathrm{H}\alpha)$ ($12-25$ minus wide)",
    )

    # Wide-pair environmental baseline showing SFR-density reversal!
    ax4.errorbar(
        z_pts, w_env, yerr=w_env_se,
        fmt="^-", ms=4.5, lw=1.1, color="#d97706", ecolor="#d97706", elinewidth=1.0, capsize=2.0, zorder=4,
        label=r"Wide-pair env. baseline ($175-280$ kpc vs. iso)",
    )

    ax4.set_xlim(-0.05, 1.80)
    ax4.set_ylim(-0.048, 0.305)
    ax4.set_xlabel(r"Median redshift $z$ (matched $9.5 \leq \log M_* \leq 11.0$, SFMS)")
    ax4.set_ylabel(r"Close-pair excess or wide baseline (dex)")
    ax4.set_title(r"(d) 10-Gyr Cosmic Evolution: SDSS DR18 $\to$ Euclid DR1", fontweight="bold", pad=6)
    ax4.grid(True, which="major", ls=":", lw=0.45, color="#cbd5e1", zorder=0)
    ax4.legend(loc="upper right", frameon=True, framealpha=0.95, edgecolor="#cbd5e1", fontsize=6.5)

    # Secondary right axis for linear SFR enhancement factor
    ax4_r = ax4.twinx()
    ax4_r.set_ylim(-0.048, 0.305)
    ticks_dex = [0.0, 0.0414, 0.0792, 0.1461, 0.2041, 0.2553, 0.3010]
    ax4_r.set_yticks(ticks_dex)
    ax4_r.set_yticklabels([f"{10**t:.2f}×" for t in ticks_dex], color="#475569", fontsize=7.5)
    ax4_r.set_ylabel(r"Linear enhancement factor", color="#475569")

    fig.savefig(HERE / "fig_profiles.pdf", bbox_inches="tight", dpi=300)
    plt.close(fig)
    print(f"Wrote {HERE / 'fig_profiles.pdf'}", flush=True)


def make_fig_controls(res: dict) -> None:
    fig, (axL, axR) = plt.subplots(
        1, 2,
        figsize=(11.0, 5.2),
        gridspec_kw={"width_ratios": [1.05, 1.0], "wspace": 0.14},
        sharey=True,
    )

    hemi = res["hemisphere_splits"]
    pa_q = res["pa_isotropy"]["quadrant_signals"]
    sc = res["mass_ratio_morphology_scaling"]
    au = res["systematic_audits"]
    cn = res["cosmic_noon_rp_profile"]

    # Build ordered list of (label, sSFR_dict, Asym_dict, color, marker)
    rows = [
        # Sky hemispheres
        ("EDFN (North, N=6,068)", hemi["EDFN"]["d_ssfr"], hemi["EDFN"]["d_asymmetry"], "#0284c7", "o"),
        ("EDFS (South, N=19,761)", hemi["EDFS"]["d_ssfr"], hemi["EDFS"]["d_asymmetry"], "#0284c7", "o"),
        ("EDFF (Fornax, N=276)", hemi["EDFF"]["d_ssfr"], hemi["EDFF"]["d_asymmetry"], "#0284c7", "o"),
        # PA quadrants (grism immunity)
        ("PA 0–45° (N=6,588)", pa_q[0]["d_ssfr"], pa_q[0]["d_asymmetry"], "#0d9488", "s"),
        ("PA 45–90° (N=6,679)", pa_q[1]["d_ssfr"], pa_q[1]["d_asymmetry"], "#0d9488", "s"),
        ("PA 90–135° (N=6,351)", pa_q[2]["d_ssfr"], pa_q[2]["d_asymmetry"], "#0d9488", "s"),
        ("PA 135–180° (N=6,487)", pa_q[3]["d_ssfr"], pa_q[3]["d_asymmetry"], "#0d9488", "s"),
        # Systematic controls
        (r"Angular floor $\theta \geq 3''$", au["theta_ge_3.0"]["d_ssfr"], au["theta_ge_3.0"]["d_asymmetry"], "#7c3aed", "D"),
        (r"Angular floor $\theta \geq 4''$ (>25 PSF)", au["theta_ge_4.0"]["d_ssfr"], au["theta_ge_4.0"]["d_asymmetry"], "#7c3aed", "D"),
        (r"Strict $|\Delta z_{\rm ph}|/(1+z)<0.05$", au["strict_dphz_0p05_lt50"]["d_ssfr"], au["strict_dphz_0p05_lt50"]["d_asymmetry"], "#7c3aed", "D"),
        (r"3D $(z, M_*, n_{\rm ser})$-matched", au["morph_matched_3d_lt50"]["d_ssfr"], au["morph_matched_3d_lt50"]["d_asymmetry"], "#7c3aed", "D"),
        # Physical splits (mass ratio & morphology)
        ("Major 1:1–1:2 (N=15,021)", sc["Major 1:1-1:2 (dlogM<=0.30)"]["d_ssfr"], sc["Major 1:1-1:2 (dlogM<=0.30)"]["d_asymmetry"], "#d97706", "^"),
        ("Minor 1:4–1:10 (N=8,477)", sc["Minor 1:4-1:10 (0.60-1.00)"]["d_ssfr"], sc["Minor 1:4-1:10 (0.60-1.00)"]["d_asymmetry"], "#d97706", "^"),
        (r"Pure disks ($n_{\rm ser} < 1.5$)", sc["Pure Disks (n_ser < 1.5)"]["d_ssfr"], sc["Pure Disks (n_ser < 1.5)"]["d_asymmetry"], "#dc2626", "P"),
        (r"Bulge / compact ($n_{\rm ser} > 2.5$)", sc["Bulge/Compact (n_ser > 2.5)"]["d_ssfr"], sc["Bulge/Compact (n_ser > 2.5)"]["d_asymmetry"], "#dc2626", "P"),
    ]

    y = np.arange(len(rows))[::-1]
    for ax in (axL, axR):
        ax.axvline(0.0, color="#64748b", lw=0.9, ls="--", zorder=1)
        ax.grid(True, axis="x", ls=":", lw=0.45, color="#cbd5e1", zorder=0)
        for sep_y in [11.5, 7.5, 3.5]:
            ax.axhline(sep_y, color="#e2e8f0", lw=0.8, zorder=0)

    # Full-sample reference bands
    full_ss = au["theta_ge_2.0"]["d_ssfr"]["diff"]
    full_as = au["theta_ge_2.0"]["d_asymmetry"]["diff"]
    axL.axvline(full_ss, color="#0284c7", lw=0.9, ls=":", alpha=0.7, zorder=1)
    axR.axvline(full_as, color="#dc2626", lw=0.9, ls=":", alpha=0.7, zorder=1)

    for idx, (lbl, ds, da, col, mk) in enumerate(rows):
        yi = y[idx]
        # 95% CI = 1.96 * SE
        axL.errorbar(
            ds["diff"], yi, xerr=1.96 * ds["se"],
            fmt=mk, ms=4.8, color=col, ecolor=col, elinewidth=1.15, capsize=2.2, zorder=5,
        )
        axR.errorbar(
            da["diff"], yi, xerr=1.96 * da["se"],
            fmt=mk, ms=4.8, color=col, ecolor=col, elinewidth=1.15, capsize=2.2, zorder=5,
        )

    axL.set_yticks(y)
    axL.set_yticklabels([r[0] for r in rows], fontsize=7.8)
    axL.set_xlim(-0.015, 0.165)
    axR.set_xlim(-0.012, 0.075)
    axL.set_xlabel(r"Double-differential $\Delta\log\,\mathrm{sSFR}_{\rm phys} - \Delta\log\,\mathrm{sSFR}_{\rm null}$ (dex, 95% CI)")
    axR.set_xlabel(r"Double-differential $\Delta A_{\rm phys} - \Delta A_{\rm null}$ (95% CI)")
    axL.set_title("(a) Star-Formation Enhancement Across Splits & Controls", fontweight="bold", pad=6)
    axR.set_title("(b) VIS Tidal Asymmetry Across Identical Splits & Controls", fontweight="bold", pad=6)

    fig.savefig(HERE / "fig_controls.pdf", bbox_inches="tight", dpi=300)
    plt.close(fig)
    print(f"Wrote {HERE / 'fig_controls.pdf'}", flush=True)


def main() -> None:
    setup_style()
    res = json.loads((HERE / "results.json").read_text(encoding="utf-8"))
    make_fig_profiles(res)
    make_fig_controls(res)


if __name__ == "__main__":
    main()
