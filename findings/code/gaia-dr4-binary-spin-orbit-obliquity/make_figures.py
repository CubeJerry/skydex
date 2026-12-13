#!/usr/bin/env python3
"""
Generate publication vector figures for paper.tex (and compressed Skydex preview
if desired) directly from results.json produced by analyze.py:
  - fig_obliquity.pdf : 2-panel flagship figure
      (a) Median projected rotation speed vbroad vs. pure astrometric sin(i_orb)
          for circular (e<0.15), intermediate (0.25-0.45), and high-e (e>=0.60)
          above-Kraft-Break binaries (Teff >= 6800 K), plus combined ground-based
          APOGEE DR17 + GALAH DR4 + Glebocki+2005 circular confirmation.
      (b) Exact hierarchical 3D spin-orbit obliquity <psi>(e) across 8 fine
          eccentricity bins with profile-likelihood 95% CIs, continuous unbinned
          MLE fits (exponential decay & 2-population mixture), matched single-star
          prior check, ground-based 3D obliquity points, and bottom sub-strip
          comparing Keplerian RV_amp positive control vs. sin(2 Omega) null!
  - fig_controls.pdf  : 2-panel verification figure
      (a) Forest plot of partial/Spearman spin-orbit alignment across 3 independent
          ground-based spectrographs, companion classes (primordial M-dwarf,
          MS+MS, zero-SB2 fluxratio<0.01), disjoint splits, and null controls.
      (b) Model-free centrifugal breakup-velocity proof (fraction of face-on
          sin i_orb < 0.35 stars violating Roche breakup if aligned) + hierarchical
          triple (nss_resolved_pair) vs. isolated vs. optical_pair eccentricity/obliquity.

Usage:
  python3 findings/code/gaia-dr4-binary-spin-orbit-obliquity/make_figures.py
"""
from __future__ import annotations

import json
import math
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent


def vmf_mean_psi_deg(kappa: float) -> float:
    if kappa < 1e-4:
        return 90.0
    x64, w64 = np.polynomial.legendre.leggauss(64)
    u64 = 0.5 * (x64 + 1.0)
    e2k = math.exp(-2.0 * kappa) if kappa < 350.0 else 0.0
    mu = np.clip(1.0 + np.log(np.maximum(u64 + (1.0 - u64) * e2k, 1e-300)) / kappa, -1.0, 1.0)
    return float(np.sum(0.5 * w64 * np.rad2deg(np.arccos(mu))))


def wilson_ci(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    if n <= 0:
        return 0.0, 0.0
    p = k / n
    d = 1.0 + z * z / n
    c = (p + z * z / (2.0 * n)) / d
    h = z * math.sqrt((p * (1.0 - p) + z * z / (4.0 * n)) / n) / d
    return max(0.0, c - h), min(1.0, c + h)


def fisher_z_ci(r: float, n: int, zcrit: float = 1.959964) -> tuple[float, float]:
    if n <= 3 or r is None:
        return 0.0, 0.0
    r_c = max(-0.999, min(0.999, r))
    zr = 0.5 * math.log((1.0 + r_c) / (1.0 - r_c))
    se = 1.0 / math.sqrt(n - 3)
    return math.tanh(zr - zcrit * se), math.tanh(zr + zcrit * se)


def main() -> None:
    res = json.loads((HERE / "results.json").read_text(encoding="utf-8"))

    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 8.5,
        "axes.labelsize": 9.0,
        "axes.titlesize": 9.3,
        "xtick.labelsize": 8.0,
        "ytick.labelsize": 8.0,
        "legend.fontsize": 6.8,
        "axes.linewidth": 0.8,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    })

    # =========================================================================
    # FIGURE 1: 2-Panel Flagship Figure (fig_obliquity.pdf)
    # =========================================================================
    fig = plt.figure(figsize=(11.2, 4.75))
    gs = fig.add_gridspec(2, 2, height_ratios=[3.2, 1.0], width_ratios=[1.0, 1.15], hspace=0.08, wspace=0.26)
    ax1 = fig.add_subplot(gs[:, 0])
    ax2 = fig.add_subplot(gs[0, 1])
    ax2b = fig.add_subplot(gs[1, 1], sharex=ax2)

    # --- Panel (a): Median vbroad vs sin(i_orb) ---
    sc = res["sini_curves_by_ecc"]
    c_cir = sc["gaia_hot68_e_lt_015"]
    c_mid = sc["gaia_hot68_e_025_045"]
    c_ecc = sc["gaia_hot68_e_ge_060"]
    c_gnd = sc["ground_hot_e_lt_025"]

    # Geometric perfect-alignment reference line: v(sin i) = sqrt((v_eq * sin i)^2 + 7^2)
    s_line = np.linspace(0.15, 0.99, 100)
    if c_cir:
        v_eq_ref = c_cir[-1]["med_v"] / c_cir[-1]["med_sini"]
        ax1.plot(s_line, np.sqrt((v_eq_ref * s_line) ** 2 + 7.0**2), ls=":", lw=1.2, color="#0284c7", alpha=0.65,
                 label=rf"Exact $\psi=0^\circ$ geometry ($v_{{\rm eq}}\sin i_{{\rm orb}}$)")

    ax1.errorbar(
        [p["med_sini"] for p in c_cir], [p["med_v"] for p in c_cir], yerr=[p["se_v"] for p in c_cir],
        fmt="o-", ms=5.0, lw=1.6, color="#0284c7", capsize=2.2, zorder=6,
        label=f"Gaia DR4 circular $e<0.15$ ($N={sum(p['n'] for p in c_cir):,}$)",
    )
    ax1.errorbar(
        [p["med_sini"] for p in c_mid], [p["med_v"] for p in c_mid], yerr=[p["se_v"] for p in c_mid],
        fmt="s-", ms=4.5, lw=1.3, color="#d97706", capsize=2.0, zorder=5,
        label=f"Gaia DR4 moderate $0.25\\leq e<0.45$ ($N={sum(p['n'] for p in c_mid):,}$)",
    )
    ax1.errorbar(
        [p["med_sini"] for p in c_ecc], [p["med_v"] for p in c_ecc], yerr=[p["se_v"] for p in c_ecc],
        fmt="^-", ms=4.8, lw=1.4, color="#dc2626", capsize=2.0, zorder=5,
        label=f"Gaia DR4 high-$e$ $e\\geq 0.60$ ($N={sum(p['n'] for p in c_ecc):,}$)",
    )
    if c_gnd:
        ax1.errorbar(
            [p["med_sini"] for p in c_gnd], [p["med_v"] for p in c_gnd], yerr=[p["se_v"] for p in c_gnd],
            fmt="D--", ms=4.3, lw=1.1, mfc="white", mec="#059669", color="#059669", capsize=2.0, zorder=7,
            label=f"APOGEE+Glebocki $v\\sin i$ ($e<0.25$, $N={sum(p['n'] for p in c_gnd):,}$)",
        )

    ax1.set_xlim(0.12, 1.02)
    ax1.set_ylim(10.0, 114.0)
    ax1.set_xlabel(r"Pure Astrometric Orbital Inclination $\sin i_{\rm orb}$")
    ax1.set_ylabel(r"Median Projected Rotation Speed $v_{\rm broad}$ or $v\sin i$ (km s$^{-1}$)")
    ax1.set_title(r"(a) Direct Spin–Orbit Projection ($T_{\rm eff} \geq 6{,}800$ K)", fontweight="bold", pad=6)
    ax1.grid(True, ls=":", lw=0.45, color="#cbd5e1", zorder=0)
    ax1.legend(loc="upper left", fontsize=6.6, frameon=True, framealpha=0.96, edgecolor="#cbd5e1")

    # --- Panel (b) top: 3D Spin-Orbit Obliquity <psi>(e) ---
    ebins = res["ecc_bins_hot6800"]
    cm = res["continuous_models_hot6800"]
    ax2.axhline(90.0, color="#64748b", lw=1.0, ls="--", zorder=1)
    ax2.text(0.02, 87.2, "3D Isotropy ($90^\\circ$)", fontsize=7.0, color="#475569", style="italic", va="top")
    ax2.axvspan(0.55, 0.90, color="#fee2e2", alpha=0.45, zorder=0)

    e_grid = np.linspace(0.0, 0.88, 120)
    k0 = cm["exp_decay"]["kappa_0"]
    ec = cm["exp_decay"]["e_c"]
    psi_exp = [vmf_mean_psi_deg(k0 * math.exp(-ev / ec)) for ev in e_grid]
    ax2.plot(e_grid, psi_exp, color="#0369a1", lw=1.5, ls="-.", zorder=4,
             label=rf"Smooth exp. MLE ($\kappa_0={k0:.1f}$, $e_c={ec:.2f}$)")

    # Two-population mixture mean psi(e) = (1 - f_iso(e))*psi_core + f_iso(e)*90
    mix = cm["two_pop_mixture"]
    f_iso_g = 1.0 / (1.0 + np.exp(-(e_grid - mix["e_50"]) / mix["width_w"]))
    psi_mix = (1.0 - f_iso_g) * mix["psi_core_deg"] + f_iso_g * 90.0
    ax2.plot(e_grid, psi_mix, color="#7c3aed", lw=1.9, ls="-", zorder=5,
             label=rf"2-pop. mixture ($\psi_0\lesssim 4^\circ$, $e_{{50}}={mix['e_50']:.2f}$)")

    # Binned vMF MLE points with asymmetric profile-likelihood 95% CIs
    ex = [b["med_e"] for b in ebins]
    ey = [b["vmf_mle"]["mean_psi_deg"] for b in ebins]
    ylo = [max(0.0, b["vmf_mle"]["mean_psi_deg"] - b["vmf_mle"]["ci95_mean_psi_deg"][0]) for b in ebins]
    yhi = [max(0.0, b["vmf_mle"]["ci95_mean_psi_deg"][1] - b["vmf_mle"]["mean_psi_deg"]) for b in ebins]
    ax2.errorbar(
        ex, ey, yerr=[ylo, yhi], fmt="o", ms=5.2, color="#0284c7", ecolor="#0284c7",
        elinewidth=1.2, capsize=2.4, zorder=6,
        label=f"Gaia DR4 vMF MLE (95% CI, $N={res['counts']['clean_hot6800']:,}$)",
    )

    # Single-star-fixed prior check
    sfix = res.get("single_star_calibration", {}).get("ecc_bins_fixed_single_prior", [])
    if sfix:
        ax2.plot(
            [0.5 * (b["e_lo"] + min(b["e_hi"], 0.85)) for b in sfix],
            [b["mean_psi_deg"] for b in sfix],
            "s", ms=4.0, mfc="white", mec="#475569", zorder=5,
            label="Matched single-star $v_{\\rm eq}$ prior check",
        )

    # Ground-based uncensored hot vMF MLE (APOGEE + Glebocki, e<0.25 & e>=0.50)
    gc = res["ground_validation_hot"].get("UNCENSORED_APOGEE_GLEBOCKI_HOT", {})
    g_pts_x, g_pts_y, g_lo, g_hi = [], [], [], []
    for k_e, x_pos in [("e_lt_025", 0.12), ("e_ge_050", 0.62)]:
        vm = gc.get(k_e, {}).get("vmf_mle")
        if vm:
            g_pts_x.append(x_pos)
            g_pts_y.append(vm["mean_psi_deg"])
            g_lo.append(max(0.0, vm["mean_psi_deg"] - vm["ci95_mean_psi_deg"][0]))
            g_hi.append(max(0.0, vm["ci95_mean_psi_deg"][1] - vm["mean_psi_deg"]))
    if g_pts_x:
        ax2.errorbar(
            g_pts_x, g_pts_y, yerr=[g_lo, g_hi], fmt="D", ms=5.0, color="#059669", ecolor="#059669",
            elinewidth=1.1, capsize=2.5, zorder=7,
            label=f"APOGEE+Glebocki MLE ($N={gc.get('n_total', 0):,}$)",
        )

    ax2.set_xlim(-0.01, 0.87)
    ax2.set_ylim(0.0, 96.0)
    ax2.set_ylabel(r"Mean 3D Obliquity $\langle\psi\rangle$ (deg)")
    ax2.set_title(r"(b) 3D Spin–Orbit Obliquity Law $\langle\psi\rangle(e)$ & Controls", fontweight="bold", pad=6)
    ax2.grid(True, ls=":", lw=0.45, color="#cbd5e1", zorder=0)
    ax2.legend(loc="lower right", fontsize=6.3, frameon=True, framealpha=0.96, edgecolor="#cbd5e1")
    plt.setp(ax2.get_xticklabels(), visible=False)

    # --- Panel (b) bottom strip: Positive RV_amp control vs Spin r_part vs 2Omega null ---
    ax2b.axhline(0.0, color="#64748b", lw=0.8, ls="--", zorder=1)
    ax2b.plot(ex, [b["rho_rv_pos_ctrl"] for b in ebins], "s-", ms=3.8, lw=1.1, color="#059669", label=r"Keplerian $\mathrm{RV}_{\rm amp}$ (+ctrl)")
    ax2b.plot(ex, [b["r_partial"] for b in ebins], "o-", ms=4.0, lw=1.3, color="#0284c7", label=r"Spin $r_{\rm partial}$")
    ax2b.plot(ex, [b["rho_null_2omega"] for b in ebins], "^:", ms=3.6, lw=0.9, color="#dc2626", label=r"Node null $\sin 2\Omega$")
    ax2b.set_ylim(-0.12, 0.62)
    ax2b.set_yticks([0.0, 0.2, 0.4])
    ax2b.set_xlabel("Orbital Eccentricity $e$")
    ax2b.set_ylabel(r"Corr. $\rho, r$")
    ax2b.grid(True, ls=":", lw=0.45, color="#cbd5e1", zorder=0)
    ax2b.legend(loc="upper right", ncol=3, fontsize=6.0, frameon=True, framealpha=0.94, handlelength=1.4, columnspacing=0.7)

    out1 = HERE / "fig_obliquity.pdf"
    fig.savefig(out1, format="pdf", bbox_inches="tight", metadata={"Creator": "make_figures.py"})
    plt.close(fig)
    print(f"Wrote {out1.name} ({out1.stat().st_size:,} bytes)")

    # =========================================================================
    # FIGURE 2: Independent Verification Forest Plot & Breakup Proof (fig_controls.pdf)
    # =========================================================================
    fig2, (ax3, ax4) = plt.subplots(1, 2, figsize=(11.2, 4.55), gridspec_kw={"width_ratios": [1.38, 1.0], "wspace": 0.30})

    sp = res["disjoint_splits_hot6800"]
    cc = res["companion_and_metallicity_hot6800"]
    gv = res["ground_validation_hot"]
    gn = res["geometric_node_null_hot6800"]
    sa = res["slow_rotator_forensic_audit"]

    forest_rows = [
        # Ground-based confirmations (zero Gaia RVS)
        ("Ground combined ($e<0.25$)", gv["COMBINED_UNIQUE_HOT"]["e_lt_025"]["rho"], gv["COMBINED_UNIQUE_HOT"]["e_lt_025"]["n"], "#059669", "D"),
        ("APOGEE DR17 IR ($e<0.25$)", gv["APOGEE_DR17"]["e_lt_025"]["rho"], gv["APOGEE_DR17"]["e_lt_025"]["n"], "#059669", "D"),
        ("GALAH DR4 optical ($e<0.25$)", gv["GALAH_DR4"]["e_lt_025"]["rho"], gv["GALAH_DR4"]["e_lt_025"]["n"], "#059669", "D"),
        ("Glebocki+05 echelle (all)", gv["Glebocki2005"]["all_hot"]["rho"], gv["Glebocki2005"]["all_hot"]["n"], "#059669", "P"),
        None,
        # Companion classes & SB2-immune splits (e < 0.25, partial r)
        ("Gaia DR4 $e<0.10$ ($r_{\\rm part}$)", ebins[0]["r_partial"], ebins[0]["n"], "#0284c7", "o"),
        ("Zero-SB2 $F_2/F_1<0.01$ ($e<0.25$)", sp["zero_sb2_fr_lt_001"]["r_partial"], sp["zero_sb2_fr_lt_001"]["n"], "#0284c7", "o"),
        ("Primordial M-dwarf $M_2<0.45\\,M_\\odot$", cc["primordial_mdwarf_m2_lt_045"]["circular_e_lt_025"]["r_partial"], cc["primordial_mdwarf_m2_lt_045"]["circular_e_lt_025"]["n"], "#0369a1", "o"),
        ("Long period $P\\geq 800$ d ($e<0.25$)", sp["long_period_P_ge_800d"]["r_partial"], sp["long_period_P_ge_800d"]["n"], "#0369a1", "o"),
        ("Ultra-precise $\\sigma_i<2^\\circ$ ($e<0.25$)", sp["ultra_precise_ie_lt_2deg_sig_gt_50"]["r_partial"], sp["ultra_precise_ie_lt_2deg_sig_gt_50"]["n"], "#0ea5e9", "s"),
        ("Ecliptic North ($e<0.25$)", sp["ecliptic_north"]["r_partial"], sp["ecliptic_north"]["n"], "#0ea5e9", "s"),
        ("Ecliptic South ($e<0.25$)", sp["ecliptic_south"]["r_partial"], sp["ecliptic_south"]["n"], "#0ea5e9", "s"),
        None,
        # Null controls
        ("High-$e$ $e\\geq 0.60$ ($\\sigma_i<2.5^\\circ$, $r_{\\rm part}$)", sp["high_ecc_null_e_ge_060_ie_lt_2p5"]["r_partial"], sp["high_ecc_null_e_ge_060_ie_lt_2p5"]["n"], "#dc2626", "^"),
        ("APOGEE+Glebocki ($e\\geq 0.50$)", gv["UNCENSORED_APOGEE_GLEBOCKI_HOT"]["e_ge_050"]["rho"], gv["UNCENSORED_APOGEE_GLEBOCKI_HOT"]["e_ge_050"]["n"], "#dc2626", "D"),
        ("Cool MS $<5{,}800$ K (RV$<6$, dark)", sa["cool_ms_lt_5800K_rv_lt_6_fr_lt_002"]["r_partial"], sa["cool_ms_lt_5800K_rv_lt_6_fr_lt_002"]["n"], "#dc2626", "v"),
        ("Node null $\\sin 2\\Omega$ ($e<0.25$)", gn["sin_2omega_rho"], gn["n"], "#64748b", "^"),
        ("Node null $\\cos 2\\Omega$ ($e<0.25$)", gn["cos_2omega_rho"], gn["n"], "#64748b", "^"),
    ]

    ax3.axvline(0.0, color="#64748b", lw=1.0, ls="--", zorder=1)
    ypos, ylbls = [], []
    y = len(forest_rows)
    for item in forest_rows:
        if item is None:
            ax3.axhline(y + 0.15, color="#e2e8f0", lw=0.8)
            y -= 0.7
            continue
        lbl, rval, nval, col, mk = item
        if rval is None:
            y -= 1.0
            continue
        lo, hi = fisher_z_ci(rval, nval)
        ax3.errorbar(rval, y, xerr=[[rval - lo], [hi - rval]], fmt=mk, ms=4.5, color=col, ecolor=col, elinewidth=1.1, capsize=2.0, zorder=5)
        ax3.text(0.585, y, f"{rval:+.3f} ({nval:,})", ha="right", va="center", fontsize=6.6, color="#334155")
        ypos.append(y)
        ylbls.append(lbl)
        y -= 1.0
    ax3.set_yticks(ypos)
    ax3.set_yticklabels(ylbls, fontsize=7.0)
    ax3.set_xlim(-0.22, 0.595)
    ax3.set_ylim(y + 0.3, len(forest_rows) + 0.85)
    ax3.set_xlabel(r"Spin–Orbit Correlation ($\rho$ or partial $r$, 95% CI)")
    ax3.set_title("(a) Independent Instruments, SB2-Free Splits & Nulls", fontweight="bold", pad=6)
    ax3.grid(True, axis="x", ls=":", lw=0.45, color="#cbd5e1", zorder=0)

    # --- Panel (b): Model-Free Centrifugal Breakup-Limit Proof ---
    bk = res["breakup_limit_test_hot6800"]
    b_labels = ["Circular\n($e < 0.25$)", "Intermediate\n($0.25 \\leq e < 0.50$)", "Eccentric\n($e \\geq 0.50$)"]
    b_keys = ["e_lt_025", "e_025_050", "e_ge_050"]
    b_vals = [bk[k]["frac_roche_pct"] for k in b_keys]
    b_lo, b_hi = [], []
    for k in b_keys:
        lo, hi = wilson_ci(bk[k]["k_roche"], bk[k]["n"])
        b_lo.append(bk[k]["frac_roche_pct"] - 100.0 * lo)
        b_hi.append(100.0 * hi - bk[k]["frac_roche_pct"])
    x_pos = np.arange(3)
    colors_b = ["#0284c7", "#d97706", "#dc2626"]
    ax4.bar(x_pos, b_vals, width=0.55, color=colors_b, alpha=0.85, edgecolor="#1e293b", linewidth=0.7, zorder=3)
    ax4.errorbar(x_pos, b_vals, yerr=[b_lo, b_hi], fmt="none", ecolor="#0f172a", elinewidth=1.2, capsize=3.5, zorder=4)
    for xp, val, hi_e, k in zip(x_pos, b_vals, b_hi, b_keys):
        ax4.text(xp, val + hi_e + 0.65, f"{val:.1f}%\n({bk[k]['k_roche']}/{bk[k]['n']})", ha="center", va="bottom", fontsize=7.2, fontweight="bold", color="#0f172a")

    ax4.set_xticks(x_pos)
    ax4.set_xticklabels(b_labels, fontsize=7.8)
    ax4.set_ylim(0, max(v + h for v, h in zip(b_vals, b_hi)) + 7.2)
    ax4.set_ylabel(r"Face-On Exceeding Roche Breakup (%)")
    ax4.set_title("(b) Model-Free Breakup Proof of High-$e$ Misalignment", fontweight="bold", pad=6)
    p25 = bk.get("fisher_p_ge025_roche", bk["fisher_p_roche"])
    or25 = bk.get("odds_ratio_ge025_vs_cir", bk["odds_ratio_ecc_vs_cir"])
    p50 = bk["fisher_p_roche"]
    or50 = bk["odds_ratio_ecc_vs_cir"]
    exp25 = int(math.floor(math.log10(p25)))
    man25 = p25 / (10.0 ** exp25)
    ax4.text(
        0.5, 0.95,
        rf"$e\geq 0.25$ vs. $e<0.25$: OR = {or25:.2f}× (Fisher $p = {man25:.1f}\times 10^{{{exp25}}}$)"
        + "\n"
        + rf"$e\geq 0.50$ vs. $e<0.25$: OR = {or50:.2f}× (Fisher $p = {p50:.4f}$)",
        transform=ax4.transAxes, ha="center", va="top", fontsize=6.9,
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#f8fafc", edgecolor="#cbd5e1"),
    )
    ax4.grid(True, axis="y", ls=":", lw=0.45, color="#cbd5e1", zorder=0)

    out2 = HERE / "fig_controls.pdf"
    fig2.savefig(out2, format="pdf", bbox_inches="tight", metadata={"Creator": "make_figures.py"})
    plt.close(fig2)
    print(f"Wrote {out2.name} ({out2.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
