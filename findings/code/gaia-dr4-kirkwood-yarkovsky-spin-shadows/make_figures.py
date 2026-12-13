#!/usr/bin/env python3
"""
Publication vector figure generator for:
  "Kirkwood-Gap Yarkovsky Spin Shadows: A 28-sigma Sawtooth Wave Across
   53,481 Gaia DR4 Asteroid Spin Poles and Direct Measurement of
   Stochastic-YORP Reorientation"
  (Skydex ID: gaia-dr4-kirkwood-yarkovsky-spin-shadows)

Reads results.json produced by analyze.py and writes two publication-grade
vector PDF figures consumed by paper.tex:
  - fig_sawtooth.pdf  (Two-panel main-belt sawtooth wave + blind resonance scan)
  - fig_physics.pdf   (Three-panel cos(eps) law, NEOWISE D turnover, forest controls)

Usage:
  python3 findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/make_figures.py
"""
from __future__ import annotations

import json
import pathlib

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent


def setup_style() -> None:
    mpl.rcParams.update({
        "font.family": "serif",
        "font.serif": ["Times New Roman", "Nimbus Roman", "DejaVu Serif"],
        "mathtext.fontset": "stix",
        "font.size": 8.2,
        "axes.labelsize": 8.6,
        "axes.titlesize": 8.8,
        "xtick.labelsize": 7.6,
        "ytick.labelsize": 7.6,
        "legend.fontsize": 6.8,
        "axes.linewidth": 0.75,
        "xtick.major.width": 0.7,
        "ytick.major.width": 0.7,
        "xtick.direction": "in",
        "ytick.direction": "in",
        "xtick.top": True,
        "ytick.right": True,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    })


def make_fig_sawtooth(res: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(7.15, 4.85), sharex=True,
        gridspec_kw={"height_ratios": [1.58, 1.0], "hspace": 0.08},
    )

    gaps_major = [
        (2.145, 2.160, r"$\nu_6$", "#dc2626"),
        (2.490, 2.514, "3:1", "#0f172a"),
        (2.815, 2.835, "5:2", "#0f172a"),
        (2.948, 2.968, "7:3", "#0f172a"),
        (3.265, 3.292, "2:1", "#0f172a"),
    ]
    for a1, a2, _, col in gaps_major:
        ax1.axvspan(a1, a2, color=col, alpha=0.10, zorder=0)
        ax2.axvspan(a1, a2, color=col, alpha=0.10, zorder=0)
        ax1.axvline(0.5 * (a1 + a2), color=col, lw=0.75, ls="--", alpha=0.55, zorder=1)
        ax2.axvline(0.5 * (a1 + a2), color=col, lw=0.75, ls="--", alpha=0.55, zorder=1)

    ax1.axvline(2.705, color="#64748b", lw=0.65, ls=":", alpha=0.6, zorder=1)
    ax2.axvline(2.705, color="#64748b", lw=0.65, ls=":", alpha=0.6, zorder=1)
    for a_tr, lbl_tr, y_tr in [(2.257, "7:2", 1.2), (3.030, "9:4", -4.6), (3.075, "11:5", -4.6)]:
        ax2.axvline(a_tr, color="#94a3b8", lw=0.55, ls=":", alpha=0.55, zorder=0)
        ax2.text(a_tr, y_tr, lbl_tr, ha="center", va="center", fontsize=6.2, color="#64748b")

    # Panel (a): Sawtooth wave
    ax1.axhline(50.0, color="#64748b", lw=0.8, ls="-.", alpha=0.75, zorder=1)

    em = res["cavity_mle"]["gaia_bg_all"]["exp_shadow"]
    f0, A_e, lam_s = em["f0"], em["A"], em["lam_s_au"]
    cavs = [(2.150, 2.502), (2.502, 2.825), (2.825, 2.958), (2.958, 3.278)]
    for ci, (aL, aR) in enumerate(cavs):
        ag = np.linspace(aL + 0.004, aR - 0.004, 120)
        ym = 100.0 * (f0 + 0.5 * A_e * (np.exp(-(aR - ag) / lam_s) - np.exp(-(ag - aL) / lam_s)))
        lbl = rf"4-cavity MLE ($\lambda_s = {lam_s:.3f}$ AU, $\Delta 2\ln\mathcal{{L}}={em['d2lnL_vs_null']:.0f}$)" if ci == 0 else None
        ax1.plot(ag, ym, color="#0369a1", lw=1.65, zorder=3, label=lbl)

    prof_g = res["profiles"]["gaia_bg_all"]
    ax1.errorbar(
        [r["a_med"] for r in prof_g], [r["f_pro_pct"] for r in prof_g],
        yerr=[r["se_pct"] for r in prof_g],
        fmt="o", ms=3.8, mfc="#0284c7", mec="#0c4a6e", mew=0.5,
        ecolor="#0284c7", elinewidth=0.9, capsize=1.6, zorder=5,
        label=f"Gaia DR4 pure background (N = {res['samples']['gaia_bg_total']:,}, 117 families removed)",
    )

    prof_d = res["profiles"]["durech2026_bg"]
    ax1.errorbar(
        [r["a_med"] for r in prof_d], [r["f_pro_pct"] for r in prof_d],
        yerr=[r["se_pct"] for r in prof_d],
        fmt="D", ms=3.1, mfc="#f59e0b", mec="#92400e", mew=0.45,
        ecolor="#d97706", elinewidth=0.75, capsize=1.3, alpha=0.88, zorder=4,
        label=f"Ďurech & Hanuš (2026) multi-survey BG (N = {res['samples']['durech2026_bg_unambiguous']:,})",
    )

    prof_n = res["profiles"]["obliquity_null_lt15"]
    ax1.errorbar(
        [r["a_med"] for r in prof_n], [r["f_pro_pct"] for r in prof_n],
        yerr=[r["se_pct"] for r in prof_n],
        fmt="s", ms=3.2, mfc="white", mec="#64748b", mew=0.8,
        ecolor="#94a3b8", elinewidth=0.75, capsize=1.3, zorder=2,
        label=r"Diurnal null $|\beta| < 15^\circ$ ($\cos\varepsilon \to 0$)",
    )

    # Top labels cleanly separated from (a) and model curves
    for a_lbl, txt_lbl, col, y_lbl in [
        (2.192, r"$\nu_6$ edge", "#b91c1c", 83.0),
        (2.502, "3:1\n(2.502)", "#0f172a", 93.4),
        (2.705, "8:3", "#475569", 91.5),
        (2.825, "5:2\n(2.825)", "#0f172a", 93.4),
        (2.958, "7:3\n(2.958)", "#0f172a", 93.4),
        (3.278, "2:1\n(3.278)", "#0f172a", 93.4),
    ]:
        ax1.text(a_lbl, y_lbl, txt_lbl, ha="center", va="top", fontsize=6.7, fontweight="bold", color=col,
                 bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.80))

    ax1.text(2.132, 92.5, "(a)", fontsize=9.2, fontweight="bold", ha="left", va="top",
             bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.85))
    ax1.set_ylabel(r"Prograde Spin Fraction $f_{\rm pro}$ (%)")
    ax1.set_ylim(11.5, 95.5)
    ax1.set_xlim(2.12, 3.40)
    ax1.legend(loc="lower center", ncol=2, frameon=True, framealpha=0.94, edgecolor="#cbd5e1", bbox_to_anchor=(0.51, 0.015))
    ax1.grid(True, axis="y", ls=":", lw=0.45, alpha=0.45)

    # Panel (b): Blind step-detector scan
    curve = res["blind_scan"]["curve"]
    ax2.plot([c[0] for c in curve], [c[1] for c in curve], color="#0f172a", lw=1.25, zorder=3,
             label=r"Blind step $z(a_p)$ ($\pm 0.05$ AU)")
    ax2.fill_between([c[0] for c in curve], 0, [max(0.0, c[1]) for c in curve], color="#0284c7", alpha=0.14, zorder=2)
    ax2.axhline(0.0, color="#64748b", lw=0.7, zorder=1)
    ax2.axhline(4.0, color="#dc2626", lw=0.75, ls="--", alpha=0.75, zorder=2, label=r"$+4\sigma$ threshold")

    # Clean non-overlapping callouts for all 5 detected resonances
    ann_specs = {
        "3:1": (2.598, 16.0, "3:1 (+15.1σ)"),
        "8:3": (2.605, 8.2,  "8:3 (+5.7σ)"),
        "5:2": (2.725, 12.6, "5:2 (+13.6σ)"),
        "7:3": (3.085, 14.0, "7:3 (+12.1σ)"),
    }
    for pk in res["blind_scan"]["peaks"]:
        nm = pk["nearest_mmr"]
        if nm in ann_specs and abs(pk["offset_au"]) <= 0.015:
            ax2.plot(pk["a_peak_au"], pk["z"], "o", ms=4.0, color="#dc2626", zorder=5)
            xt, yt, txt_a = ann_specs[nm]
            ax2.annotate(
                txt_a, xy=(pk["a_peak_au"], pk["z"]), xytext=(xt, yt),
                fontsize=6.6, fontweight="bold", color="#991b1b", ha="center", va="center",
                arrowprops=dict(arrowstyle="->", lw=0.7, color="#991b1b", shrinkA=2, shrinkB=3),
            )
    # Highlight 2:1 cliff (+9.2σ at 3.278 AU from ±0.09 AU opacity window)
    ax2.plot(3.278, 9.2, "o", ms=4.0, color="#dc2626", zorder=5)
    ax2.annotate(
        "2:1 (+9.2σ)", xy=(3.278, 9.2), xytext=(3.178, 10.6),
        fontsize=6.6, fontweight="bold", color="#991b1b", ha="center", va="center",
        arrowprops=dict(arrowstyle="->", lw=0.7, color="#991b1b", shrinkA=2, shrinkB=3),
    )

    ax2.text(2.132, 17.3, "(b)", fontsize=9.2, fontweight="bold", ha="left", va="top")
    ax2.set_xlabel(r"Proper Semi-Major Axis $a_p$ (AU)")
    ax2.set_ylabel(r"Blind Cliff $z$-score ($\sigma$)")
    ax2.set_ylim(-6.5, 18.6)
    ax2.legend(loc="upper left", bbox_to_anchor=(0.045, 0.99), frameon=True, framealpha=0.92, edgecolor="#cbd5e1", fontsize=6.4)
    ax2.grid(True, axis="y", ls=":", lw=0.45, alpha=0.45)

    fig.subplots_adjust(left=0.075, right=0.985, top=0.975, bottom=0.095, hspace=0.08)
    out = HERE / "fig_sawtooth.pdf"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print(f"Wrote {out.name} ({out.stat().st_size:,} bytes)")


def make_fig_physics(res: dict) -> None:
    fig = plt.figure(figsize=(7.25, 3.05))
    # Explicit non-overlapping panel axes leaving generous room for Panel (c) labels!
    ax1 = fig.add_axes([0.070, 0.165, 0.225, 0.785])
    ax2 = fig.add_axes([0.365, 0.165, 0.240, 0.785])
    ax3 = fig.add_axes([0.765, 0.165, 0.222, 0.785])

    # --- Panel (a): Secular orbit-averaged |<cos eps>_Omega| = sin|beta| cos(i_p) ---
    sc = res["secular_coseps_scaling"]
    xc = np.array([0.5 * (r["coseps_lo"] + r["coseps_hi"]) for r in sc])
    y_raw = np.array([r["raw_delta_pct"] for r in sc])
    e_raw = np.array([r["raw_se_pct"] for r in sc])
    y_hq = np.array([r["quality_matched_delta_pct"] for r in sc])
    e_hq = np.array([r["quality_matched_se_pct"] for r in sc])
    y_dec = np.array([r["deconv_delta_pct"] for r in sc])
    e_dec = np.array([r["deconv_se_pct"] for r in sc])

    ax1.axhline(0.0, color="#94a3b8", lw=0.75, ls="--", zorder=1)
    xg = np.linspace(0.0, 1.02, 50)
    w_r = 1.0 / np.maximum(0.5, e_raw) ** 2
    slope_r = float(np.sum(w_r * xc * y_raw) / np.sum(w_r * xc * xc))
    ax1.plot(xg, slope_r * xg, color="#0284c7", lw=1.05, ls="-", alpha=0.70, zorder=2)

    w_h = 1.0 / np.maximum(0.5, e_hq) ** 2
    slope_h = float(np.sum(w_h * xc * y_hq) / np.sum(w_h * xc * xc))
    ax1.plot(xg, slope_h * xg, color="#0f766e", lw=1.05, ls="--", alpha=0.80, zorder=2)

    ax1.errorbar(xc, y_raw, yerr=e_raw, fmt="o", ms=3.7, mfc="#0284c7", mec="#0c4a6e", ecolor="#0284c7", lw=0.9, capsize=1.5, zorder=4, label="Gaia BG (raw)")
    ax1.errorbar(xc + 0.015, y_hq, yerr=e_hq, fmt="s", ms=3.2, mfc="#14b8a6", mec="#134e4a", ecolor="#0f766e", lw=0.85, capsize=1.4, zorder=5, label=r"Quality-matched ($\mathrm{fl}{=}0, N_t{\geq}40$)")
    ax1.errorbar(xc - 0.015, y_dec, yerr=e_dec, fmt="^", ms=3.2, mfc="white", mec="#d97706", ecolor="#d97706", lw=0.75, capsize=1.3, alpha=0.85, zorder=3, label=r"Purity-deconvolved ($\Delta/q$)")

    ax1.text(0.04, 54.0, "(a)", fontsize=8.8, fontweight="bold", ha="left", va="top")
    ax1.set_xlabel(r"Secular $|\langle\cos\varepsilon\rangle_\Omega| = \sin|\beta|\cos i_p$")
    ax1.set_ylabel(r"Stacked 4-Gap Jump $\Delta f_{\rm pro}$ (%)")
    ax1.set_xlim(0.0, 1.06)
    ax1.set_ylim(-18, 57)
    ax1.legend(loc="lower right", frameon=True, framealpha=0.92, edgecolor="#cbd5e1", fontsize=5.4)
    ax1.grid(True, ls=":", lw=0.45, alpha=0.45)

    # --- Panel (b): NEOWISE Diameter D turnover (spin-polarity coherence) ---
    dg0 = res["diameter_scaling"]["gaia_bg_flags0"]
    dd26 = res["diameter_scaling"]["durech2026_bg"]
    t2 = res["turnover_2d_mle"]["gaia_bg_flags0_neowise"]["M2_yark_yorp_turnover"]
    D_pk = t2["D_peak_km"]
    ci_pk = t2.get("D_peak_ci95_km", [9.1, 13.5])

    ax2.axvspan(ci_pk[0], ci_pk[1], color="#7c3aed", alpha=0.12, zorder=0)
    ax2.axvline(D_pk, color="#6d28d9", lw=0.95, ls="--", zorder=1)
    ax2.annotate(
        rf"$D_{{\rm pk}} = {D_pk:.1f}$ km" + "\n(coherence\ncrossover)",
        xy=(D_pk, 17.0), xytext=(2.05, 13.5),
        fontsize=6.1, color="#5b21b6", ha="left", va="bottom",
        arrowprops=dict(arrowstyle="->", lw=0.7, color="#6d28d9", shrinkA=2, shrinkB=2),
    )

    ax2.errorbar(
        [r["D_med"] for r in dg0], [r["delta_pct"] for r in dg0], yerr=[r["se_pct"] for r in dg0],
        fmt="o-", ms=3.8, mfc="#0284c7", mec="#0c4a6e", color="#0284c7", lw=1.0, capsize=1.6, zorder=4,
        label=r"Gaia BG ($\mathrm{flags}=0$)",
    )
    ax2.errorbar(
        [r["D_med"] for r in dd26], [r["delta_pct"] for r in dd26], yerr=[r["se_pct"] for r in dd26],
        fmt="D--", ms=3.1, mfc="#f59e0b", mec="#92400e", color="#d97706", lw=0.9, capsize=1.5, zorder=3,
        label="Ďurech+26 BG",
    )

    ax2.text(1.85, 53.8, "(b)", fontsize=8.8, fontweight="bold", ha="left", va="top")
    ax2.set_xscale("log")
    ax2.set_xlabel(r"NEOWISE Diameter $D$ (km)")
    ax2.set_ylabel(r"Stacked 4-Gap Jump $\Delta f_{\rm pro}$ (%)")
    ax2.set_xlim(1.7, 62.0)
    ax2.set_ylim(10, 56)
    ax2.set_xticks([2, 5, 10, 20, 50])
    ax2.xaxis.set_major_formatter(mpl.ticker.ScalarFormatter())
    ax2.xaxis.set_minor_formatter(mpl.ticker.NullFormatter())
    ax2.legend(loc="upper right", frameon=True, framealpha=0.92, edgecolor="#cbd5e1", fontsize=6.1)
    ax2.grid(True, ls=":", lw=0.45, alpha=0.45)

    # --- Panel (c): Adversarial controls & independent confirmations forest plot ---
    st = res["stacked_four_gaps"]
    items = [
        ("Gaia All Belt (53.5k)", st["gaia_all_belt"], "#0369a1"),
        ("Gaia Pure BG (36.1k)", st["gaia_bg_all"], "#0284c7"),
        ("Gaia BG flags=0 (19.6k)", st["gaia_bg_flags0"], "#0284c7"),
        ("Super-Halo Void (22.4k)", st["gaia_bg_super_halo_void"], "#0284c7"),
        (r"High-Inc $\sin i_p \geq 0.22$", st["gaia_bg_high_inc_022"], "#0284c7"),
        (r"High-Ecc $e_p \geq 0.20$", st["gaia_bg_high_ecc_020"], "#0284c7"),
        ("C-type (5–15 km)", st["gaia_bg_C_type_5_15km"], "#0f766e"),
        ("S-type (5–15 km)", st["gaia_bg_S_type_5_15km"], "#0f766e"),
        ("Ďurech+26 BG (13.6k)", st["durech2026_bg_all"], "#d97706"),
        ("Ďurech+26 0%-Gaia", st["durech2026_bg_zero_gaia"], "#d97706"),
        ("Pure ATLAS 0%-Gaia", st["durech2020_pure_atlas_bg"], "#d97706"),
        (r"Null: $|\beta|<15^\circ$ (Gaia)", st["null_obliquity_gaia_lt15"], "#dc2626"),
        ("Null: Transp. MMRs", st["null_transparent_mmrs"], "#dc2626"),
        ("Null: Mid-Zone Cuts", st["null_midzone_fake_cuts"], "#dc2626"),
    ]
    ys = np.arange(len(items))[::-1]
    ax3.axvline(0.0, color="#64748b", lw=0.85, ls="--", zorder=1)
    ax3.axhline(2.5, color="#cbd5e1", lw=0.75, ls="-", zorder=1)
    for y_pos, (_, d, col) in zip(ys, items):
        val = d["delta_pct"]
        err = 1.96 * d["se_pct"]
        ax3.errorbar(val, y_pos, xerr=err, fmt="o", ms=3.2, color=col, ecolor=col, elinewidth=1.0, capsize=1.5, zorder=3)
    ax3.set_yticks(ys)
    ax3.set_yticklabels([it[0] for it in items], fontsize=6.2)
    ax3.set_xlabel(r"Stacked $\Delta f_{\rm pro}$ (% $\pm$ 95% CI)")
    ax3.set_xlim(-18, 60)
    ax3.set_ylim(-0.8, len(items) - 0.1)
    ax3.text(-16.0, len(items) - 0.45, "(c)", fontsize=8.8, fontweight="bold", ha="left", va="top")
    ax3.grid(True, axis="x", ls=":", lw=0.45, alpha=0.45)

    out = HERE / "fig_physics.pdf"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print(f"Wrote {out.name} ({out.stat().st_size:,} bytes)")


def main() -> None:
    setup_style()
    res = json.loads((HERE / "results.json").read_text(encoding="utf-8"))
    make_fig_sawtooth(res)
    make_fig_physics(res)


if __name__ == "__main__":
    main()
