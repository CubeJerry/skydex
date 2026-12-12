"""Two-page research note on the z > 1.2 time-dilation result, built with matplotlib only.
Reads results/sn_time/note/hst_per_object.csv and note_summary.json (sntd_note_table.py) and the stored DES
per-supernova widths.  -> results/sn_time/note/sn_time_dilation_z_gt_1p2.pdf, width_vs_redshift_note.png
"""
import json
import os
import re
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath
from sntd_common import OUT

NOTE = os.path.join(OUT, "note")
T = pd.read_csv(os.path.join(NOTE, "hst_per_object.csv"))
S = json.load(open(os.path.join(NOTE, "note_summary.json")))
V = S["validation"]
plt.rcParams.update({"pdf.fonttype": 42, "font.family": "DejaVu Serif", "axes.linewidth": 0.6, "mathtext.fontset": "dejavuserif"})
PW, PH = 8.27, 11.69                 # A4, inches
ML, MR, MT, MB = 0.62, 0.62, 0.5, 0.5
TW = PW - ML - MR
INK, GREY = "#111111", "#555555"
BLUE, DBLUE, ORANGE = "#5b9bd8", "#0e3d7e", "#d9541e"
_cache = {}


_mfig = plt.figure(figsize=(1, 1), dpi=600)      # high dpi: glyph advances are not rounded to whole pixels
_mrend = _mfig.canvas.get_renderer()
_mtext = _mfig.text(0, 0, "")


def width_in(s, size, weight="normal", style="normal"):
    """Rendered width of a string in inches (measured with the renderer, so mathtext is exact)."""
    key = (s, size, weight, style)
    if key not in _cache:
        if not s.strip():
            _cache[key] = size * 0.32 / 72.0
        else:
            _mtext.set_text(s); _mtext.set_fontsize(size); _mtext.set_weight(weight); _mtext.set_style(style)
            _cache[key] = _mtext.get_window_extent(_mrend).width / 600.0
    return _cache[key]


def wrap(text, size, width, first=0.0, weight="normal"):
    """Greedy word wrap by measured width. `first` = space already used on the first line (inches).
    Mathtext tokens ($...$) must not contain spaces."""
    lines, cur, used = [], "", first
    sp = width_in("a a", size, weight) - 2 * width_in("a", size, weight)
    for w in text.split():
        ww = width_in(w, size, weight)
        if cur and used + sp + ww > width:
            lines.append(cur); cur, used = w, ww
        else:
            cur = (cur + " " + w) if cur else w
            used += (sp if cur != w else 0) + ww
    if cur:
        lines.append(cur)
    return lines


class Page:
    def __init__(self):
        self.fig = plt.figure(figsize=(PW, PH))
        self.y = MT                      # inches from the top

    def text(self, x, s, size=8.4, weight="normal", style="normal", color=INK, ha="left"):
        self.fig.text((ML + x) / PW, 1 - self.y / PH, s, fontsize=size, weight=weight, style=style, color=color, ha=ha, va="top")

    def para(self, s, size=8.1, lead=None, indent=0.0, bullet=None, gap=0.05, color=INK, lh=1.32, weight="normal"):
        step = size * lh / 72.0
        x0 = indent
        if bullet:
            self.text(indent, bullet, size, color=color); x0 = indent + 0.13
        first = 0.0
        if lead:
            self.text(x0, lead, size, weight="bold", color=color)
            first = width_in(lead, size, "bold") + 0.07
        lines = wrap(s, size, TW - x0 - 0.04, first, weight)
        for k, ln in enumerate(lines):
            self.text(x0 + (first if k == 0 else 0), ln, size, color=color, weight=weight)
            self.y += step
        self.y += gap

    def head(self, s, size=9.6):
        self.y += 0.05
        self.text(0, s, size, weight="bold")
        self.y += size * 1.45 / 72.0

    def rule(self, lw=0.5):
        self.fig.add_artist(plt.Line2D([ML / PW, (PW - MR) / PW], [1 - self.y / PH] * 2, color=INK, lw=lw))

    def footer(self, n):
        self.fig.text(0.5, 0.28 / PH, f"{n} / 2", fontsize=7.5, color=GREY, ha="center")


def f2(v, e):
    return f"{v:.2f} ± {e:.2f}"


def draw_figure(ax, fs=7.6):
    per = pd.read_csv(os.path.join(OUT, "des_width_persn.csv"))
    bD, bC = S["des"]["b"], S["combined"]["b"]
    eC = float(np.hypot(S["combined"]["stat"], S["combined"]["sys"]))
    x = 1 + per.z.values; y = np.exp(per.lnw.values)
    ax.scatter(x, y, s=3.5, color=BLUE, alpha=0.32, lw=0, zorder=2, label=f"DES supernovae ({len(per)}), one point each")
    edges = np.array([1.07, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.86])
    mx, my, me = [], [], []
    for a, b in zip(edges[:-1], edges[1:]):
        k = (x >= a) & (x < b)
        if k.sum() >= 8:
            mx.append(np.exp(np.log(x[k]).mean())); my.append(per.lnw.values[k].mean()); me.append(per.lnw.values[k].std(ddof=1) / np.sqrt(k.sum()))
    mx, my, me = map(np.array, (mx, my, me))
    ax.errorbar(mx, np.exp(my), yerr=[np.exp(my) - np.exp(my - me), np.exp(my + me) - np.exp(my)], fmt="s", ms=4.6, color=DBLUE, mec="white", mew=0.6,
                elinewidth=1.0, zorder=6, label="DES, mean in redshift bins")
    m = T[T.measurable]
    hy = (1 + m.z_reference) ** bD * m.width_ratio; he = (1 + m.z_reference) ** bD * m.width_ratio_err
    for sec, mfc, lab in ((True, ORANGE, "HST, secure spectroscopic redshift"), (False, "white", "HST, photometric or low-precision redshift")):
        k = (m.secure_redshift == sec).values
        ax.errorbar(1 + m.z[k], hy[k], yerr=he[k], fmt="o", ms=4.8, color=ORANGE, mfc=mfc, mec=ORANGE, mew=1.0, elinewidth=0.9, zorder=5, label=f"{lab} ({k.sum()})")
    xx = np.linspace(1.03, 3.45, 200)
    ax.plot(xx, xx, color=INK, lw=1.0, ls=(0, (5, 2)), zorder=3, label="b = 1")
    ax.plot(xx, np.ones_like(xx), color=INK, lw=1.0, ls=(0, (1, 2)), zorder=3, label="b = 0")
    ax.plot(xx, xx ** bC, color=ORANGE, lw=1.1, zorder=4, label=f"fit, DES + HST: b = {bC:.2f} ± {eC:.2f}")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xticks([1.1, 1.25, 1.5, 2, 2.5, 3]); ax.set_xticklabels(["1.1", "1.25", "1.5", "2", "2.5", "3"]); ax.set_xticks([], minor=True)
    ax.set_yticks([0.75, 1, 1.5, 2, 3, 4]); ax.set_yticklabels(["0.75", "1", "1.5", "2", "3", "4"]); ax.set_yticks([], minor=True)
    ax.set_xlim(1.04, 3.45); ax.set_ylim(0.66, 4.6)
    ax.tick_params(labelsize=fs, width=0.5, length=2.5)
    ax.set_xlabel("1 + z", fontsize=fs + 0.6); ax.set_ylabel("observer-frame width relative to z = 0", fontsize=fs + 0.6)
    ax.grid(True, color="#e3e3e3", lw=0.5); ax.set_axisbelow(True)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    ax.legend(loc="upper left", fontsize=fs - 0.5, frameon=False, handlelength=2.0, labelspacing=0.32, ncol=2, columnspacing=1.2)


def f3(v, e):
    return f"{v:.3f} ± {e:.3f}"


def page1():
    p = Page()
    p.para("Cosmological time dilation at 1.2 < z < 2.3 from the light-curve widths of HST Type Ia supernovae in public photometry",
           size=12.6, gap=0.05, lh=1.2, weight="bold")
    p.text(0, "Ashar Ahmed Fazal", 9.0); p.text(TW, "11 December 2026 · research note, draft", 8.2, color=GREY, ha="right")
    p.y += 0.19
    p.rule(); p.y += 0.07
    a, c = S["hst_all"], S["hst_secure_coverage"]
    p.para(f"Fifteen Hubble Space Telescope Type Ia supernovae at z = {a['z_min']:.2f}–{a['z_max']:.2f}, compared at matched rest wavelength with Dark "
           f"Energy Survey supernovae at z ≈ 0.2–0.5, have observer-frame light-curve widths that scale as $(1+z)^b$ with b = {a['b']:.3f} ± {a['stat']:.3f} (stat) "
           f"± {a['sys']:.3f} (sys); the seven with secure spectroscopic redshifts and both rise and decline observed (z ≤ {c['z_max']:.2f}) give "
           f"b = {c['b']:.3f} ± {c['stat']:.3f} (stat). No supernova template enters the width measurement.", lead="Result.", size=8.5, gap=0.06)
    p.rule(); p.y += 0.04

    p.head("1. Data")
    p.para("Pantheon+ photometry of HST-discovered SNe Ia (Scolnic et al. 2022; Brout et al. 2022), github.com/PantheonPlusSH0ES/DataRelease, main branch "
           "retrieved 2026-12-11: Pantheon+_Data/1_DATA/photometry/PS1_HST_COMBINED_TEXT_DS17 (flux against observer MJD), filter curves from "
           "2_CALIBRATION/filters, object list from 4_DISTANCES_AND_COVAR/Pantheon+SH0ES.dat. The 19 supernovae of that table with z > 1.2 are the sample. "
           "Fifteen have a measurable width (at least 2 degrees of freedom, best fit inside the search grid, width known to better than 25%; Table 1). "
           "Four do not: Thoth and Sasquatch (no detection before peak, so width and date of peak are degenerate), Inanna (7 points in 4 bands, one degree "
           "of freedom) and Mcguire (width uncertain by 34%).", lead="HST targets.")
    p.para("DES-SN5YR light curves (Sánchez et al. 2024), github.com/des-science/DES-SN5YR, main branch retrieved 2026-12-11 (the 'DES-Dovekie' "
           "re-release; original release Zenodo 10.5281/zenodo.12720778): 0_DATA/DES-SN5YR_DES, scene-modelling fluxes in g, r, i, z against observer MJD. "
           "Used: the 2,946 candidates with a spectroscopic redshift 0.01 < z < 1.3 that are spectroscopically confirmed SNe Ia, or have SuperNNova "
           "P(Ia) > 0.5, or belong to the DES cosmology sample. The SALT3.DOVEKIE model from the same repository serves for simulations and for a "
           "signal-to-noise selection, never to measure a width.", lead="Reference set.")

    p.head("2. Method")
    b = S["hst_all"]; terms = list(b["sys_terms"].values())
    p.para("(i) A supernova at redshift z observed in a filter of mean wavelength λ shows rest wavelength λ/(1+z); supernovae observed in a different "
           "filter $\\lambda_r$ show the same rest wavelength at $1+z_{\\mathrm{ref}}=(1+z)\\,\\lambda_r/\\lambda$. Their photometry, each light curve divided by its own peak flux and counted "
           "from its own date of peak, is pooled within ±4% in rest wavelength (±3% inside DES; at least 10 supernovae) and reduced to a binned-median "
           "curve $R(t)$, kept in the observer frame of the reference supernovae. "
           "(ii) Peak flux and date of each DES supernova-band come from a Gaussian-process fit to its own points. References are limited to bands in "
           "which a standard SN Ia at that redshift and noise level would reach peak S/N > 15, and their times are counted from the supernova's peak in "
           "its filter nearest rest-frame 4400 Å, which preserves the relative timing of the filters. "
           "(iii) Each HST supernova is fitted in all usable bands (rest 3000–7200 Å) at once with $F_f(t)=A_f\\,R_f((t-T_0)/w_f)$, $w_f=(\\lambda_f/\\lambda_{r,f})^{q}$: "
           "one date $T_0$ and one exponent $q$ per supernova, one amplitude per band. The references lie at $z_{\\mathrm{ref}}$ ≈ 0.2–0.5, so the lever arm "
           "$(1+z)/(1+z_{\\mathrm{ref}})$ is 1.7–2.4. "
           "(iv) The width ratio $W/W_{\\mathrm{ref}}$ is thus a direct observer-frame comparison with expectation $[(1+z)/(1+z_{\\mathrm{ref}})]^{b}$; b is the mean of $q$ weighted by "
           "the measurement error (the larger of profile-likelihood and Monte Carlo) plus an intrinsic scatter of 0.10 in ln(width), calibrated on "
           f"simulated HST data sets (which return {V['hst_sim']['b0']:.2f} for b = 0 and {V['hst_sim']['b1']:.2f} for b = 1). "
           f"(v) Statistical error: {b['stat']:.3f} from the weighted mean including the intrinsic term; a bootstrap over the 15 objects gives {b['bootstrap']:.3f}; "
           "removing any one object moves b between 1.05 and 1.09. "
           f"(vi) Systematic budget, {b['sys']:.3f} in quadrature: selection by SALT fits that assume time dilation {terms[5]:.3f} (simulated, Section 4); finite "
           f"DES reference sample {terms[0]:.3f} (bootstrap of DES supernovae); HST-to-DES filter wavelengths {terms[3]:.3f} (1.5% assumed); calibration on "
           f"simulations {terms[1]:.3f}; matching tolerance and lever-arm definition {terms[2]:.3f}; DES target-versus-reference offset {terms[4]:.3f}.", gap=0.02)

    fh = 3.05
    top = p.y
    ax = p.fig.add_axes([(ML + 0.42) / PW, 1 - (top + fh) / PH + 0.34 / PH, (TW - 0.5) / PW, (fh - 0.40) / PH])
    draw_figure(ax)
    p.y = top + fh + 0.06
    p.para("Figure 1. Light-curve width against 1+z. DES: days between half-peak flux on the rise and on the decline (Gaussian-process curve), divided by "
           "the width the fit assigns to that rest wavelength at z = 0 (wavelength term fitted together with b). HST: width relative to DES supernovae of "
           f"the same rest wavelength, times $(1+z_{{\\mathrm{{ref}}}})^{{{S['des']['b']:.2f}}}$, the stretch measured for those DES supernovae. Error bars: 1σ measurement errors, "
           "without intrinsic scatter.", size=7.4, color=GREY, gap=0)
    print("page 1 ends at %.2f in of %.2f" % (p.y, PH))
    return p.fig


def page2():
    p = Page()
    p.head("3. Results")
    p.para("Table 1. The 15 measurable HST supernovae. $W/W_{\\mathrm{ref}}$: measured observer-frame width relative to the DES reference; last column: its "
           "expectation for b = 1, $(1+z)/(1+z_{\\mathrm{ref}})$.", size=7.6, color=GREY, gap=0.03)
    cols = [("Supernova", 0.0), ("z", 0.74), ("Redshift source", 1.12), ("Set", 2.72), ("HST bands (points used)", 3.04), ("$z_{\\mathrm{ref}}$", 5.25),
            ("$W/W_{\\mathrm{ref}}$", 5.67), ("b = 1", 6.52)]
    fs = 7.0; step = 0.134
    p.rule(0.6); p.y += 0.035
    for name, x in cols:
        p.text(x, name, fs, weight="bold")
    p.y += step + 0.01
    p.rule(0.3); p.y += 0.035
    for r in T[T.measurable].itertuples():
        if r.redshift_source.startswith("spectroscopic"):
            src = f"spec., σ(z) = {r.z_err:g} ᵃ"
        elif r.name == "stone":
            src = "σ(z) = 0.02; spec. or phot. ᵇ"
        else:
            src = r.redshift_source.replace("±", "σ(z) = ")
        toks = []
        for tok in r.bands_points.split():
            m = re.match(r"(.+)\((\d+)\)", tok)
            toks.append((m.group(1).replace("F110Wn", "N110W").replace("F160Wn", "N160W"), int(m.group(2))))
        med = [t for t in toks if t[0] in ("F127M", "F139M", "F153M")]
        if len(toks) > 4 and med:
            toks = [t for t in toks if t not in med]
            bands = ", ".join(f"{a} {n}" for a, n in toks) + f", +{len(med)} medium"
        else:
            bands = ", ".join(f"{a} {n}" for a, n in toks)
        flag = ("S" if r.secure_redshift else "–") + ("C" if r.coverage_sample else "")
        vals = [r.name, f"{r.z:.3f}", src, flag, bands, f"{r.z_reference:.2f}", f2(r.width_ratio, r.width_ratio_err), f"{r.expected_ratio_b1:.2f}"]
        for (name, x), v in zip(cols, vals):
            p.text(x, v, fs)
        p.y += step
    p.y += 0.01
    p.rule(0.6); p.y += 0.04
    p.para("Set: S = secure redshift (quoted error ≤ 0.005); C = also in the coverage subset (at least 8 detections with S/N > 3, at least 1 of them "
           "more than 3 reference days before the fitted peak and at least 2 more than 10 days after it). N110W, N160W = NICMOS F110W, F160W; "
           "'medium' = single points in F127M, F139M, F153M. ᵃ Quoted error in the Pantheon+ file (GOODS and SCP objects; original source not "
           "checked one by one). Other sources: Riess et al. 2018, Table 2; Rodney et al. 2014, Table 3. ᵇ Listed as spectroscopic in one table "
           "of Riess et al. 2018 and as photometric (host) in another. $z_{\\mathrm{ref}}$: points-weighted mean redshift of the DES references. "
           "Errors: measurement only.", size=7.0, color=GREY, gap=0.08)

    p.para("Table 2. Exponent b in width ∝ $(1+z)^{b}$.", size=7.6, color=GREY, gap=0.03)
    c2 = [("Sample", 0.0), ("N", 3.55), ("Redshift range", 4.1), ("b ± stat ± sys", 5.2)]
    p.rule(0.6); p.y += 0.035
    for name, x in c2:
        p.text(x, name, fs + 0.3, weight="bold")
    p.y += step + 0.02
    p.rule(0.3); p.y += 0.035
    a, s10, s7, z15, d, c = S["hst_all"], S["hst_secure"], S["hst_secure_coverage"], S["hst_z_gt_1p5"], S["des"], S["combined"]
    rows = [("HST, z > 1.2, all measurable", a["n"], f"{a['z_min']:.2f}–{a['z_max']:.2f}", f"{a['b']:.3f} ± {a['stat']:.3f} ± {a['sys']:.3f}"),
            ("HST, secure redshift (S)", s10["n"], f"1.23–{s10['z_max']:.2f}", f3(s10["b"], s10["stat"])),
            ("HST, secure redshift and coverage (SC)", s7["n"], f"1.24–{s7['z_max']:.2f}", f3(s7["b"], s7["stat"])),
            ("HST, z > 1.5", z15["n"], "1.54–2.26", f3(z15["b"], z15["stat"])),
            ("DES alone (filter pairs at matched rest wavelength)", f"{d['n']:,}", f"{d['z_min']:.2f}–{d['z_max']:.2f}", f"{d['b']:.3f} ± {d['stat']:.3f} ± {d['sys']:.3f}"),
            ("DES + HST combined", f"{c['n']:,}", f"{d['z_min']:.2f}–2.26", f"{c['b']:.3f} ± {c['stat']:.3f} ± {c['sys']:.3f}")]
    for row in rows:
        for (name, x), v in zip(c2, row):
            p.text(x, str(v), fs + 0.3)
        p.y += step + 0.006
    p.y += 0.01
    p.rule(0.6); p.y += 0.04
    p.para("HST subsets carry the systematic budget of the full HST sample. Combination: weights from the statistical errors, systematics treated "
           "as common.", size=7.0, color=GREY, gap=0.04)

    p.head("4. Validation")
    inj = V["injected_real_des"]; sel = V["selection"]; ws = V["within_filter_slopes"]
    B = dict(size=8.0, bullet="•", gap=0.022, lh=1.3)
    p.para(f"Injected exponent on real DES light curves (every date compressed by $(1+z)^\\delta$ about a fixed epoch, pipeline unchanged): δ = 0, 0.5, 1 return "
           f"b = {inj['0.0']:.3f}, {inj['0.5']:.3f}, {inj['1.0']:.3f}; expected 1, 0.5, 0.", **B)
    p.para(f"Simulations (SALT3 on the real epochs and errors, time axis stretched by $(1+z)^b$): DES returns {V['des_sim']['b0']:.2f} ± {V['des_sim']['b0_sd']:.2f} "
           f"for b = 0 and {V['des_sim']['b1']:.2f} ± {V['des_sim']['b1_sd']:.2f} for b = 1 (20 data sets each); HST returns {V['hst_sim']['b0']:.2f} ± "
           f"{V['hst_sim']['b0_sd']:.2f} and {V['hst_sim']['b1']:.2f} ± {V['hst_sim']['b1_sd']:.2f} (30 each).", **B)
    pf = [sel[k]["pass_fraction"] for k in ("0.0", "0.25", "0.5", "0.75", "1.0")]
    bm = [sel[k]["b_measured"] for k in ("0.25", "0.5", "0.75", "1.0")]
    p.para(f"Selection: 1,140 simulated objects per case on the real HST epochs, fitted with SALT3 assuming time dilation and cut at $|x_1|<3$, $|c|<0.3$, "
           f"$\\sigma(x_1)<1.5$, fit probability > 0.001. For true b = 0, 0.25, 0.5, 0.75, 1 the pass fractions are {pf[0] * 100:.1f}%, {pf[1] * 100:.0f}%, {pf[2] * 100:.0f}%, "
           f"{pf[3] * 100:.0f}%, {pf[4] * 100:.0f}% and the survivors measure b = –, {bm[0]:.2f}, {bm[1]:.2f}, {bm[2]:.2f}, {bm[3]:.2f}: bias –, {bm[0] - 0.25:+.2f}, "
           f"{bm[1] - 0.5:+.2f}, {bm[2] - 0.75:+.2f}, {bm[3] - 1:+.3f}. Survivors of b ≤ 0.75 have mean fitted $x_1$ ≤ −{abs(sel['0.75']['x1_mean']):.1f}; the real 19 have "
           f"{V['real_x1']['x1_mean']:+.2f} ± {V['real_x1']['x1_sd'] / np.sqrt(19):.2f}.", **B)
    o = V["overlap_z09_12"]
    p.para(f"Overlap with DES: {o['n']} HST supernovae at 0.9 < z < 1.2, analysed identically, give b = {o['b']:.2f} ± {o['err']:.2f}.", **B)
    p.para("Within a single DES filter (no cross-filter matching), ln(width) against ln(1+z) has slopes " + ", ".join(f"{v:+.2f}".replace("-", "−") for v in ws["real"])
           + " (g, r, i, z); simulated b = 1: " + ", ".join(f"{v:+.2f}".replace("-", "−") for v in ws["sim_b1"]) + "; simulated b = 0: "
           + ", ".join(f"{v:+.2f}".replace("-", "−") for v in ws["sim_b0"]) + ".", **B)

    p.head("5. Limitations")
    p.para("Small sample: 15 objects, 7 in the cleanest subset, one above z = 2.", **B)
    p.para("Redshifts and classification: washington, carter, geta, stone and colfax lack a secure spectroscopic redshift; colfax (z = 2.26) is photometric, "
           "so with secure redshifts the measurement ends at z = 1.91. The CANDELS/CLASH objects were classified photometrically with time-dilated templates, "
           "and the Pantheon+ table requires a SALT fit with normal stretch; the selection simulation bounds this effect but does not remove it.", **B)
    p.para("Photometry: several HST programmes and three instruments (ACS, NICMOS, WFC3) are compared with DECam. Filter mean wavelengths are assumed "
           "accurate to 1.5% relative to DES; a 1% error in a wavelength ratio moves b by about 0.02.", **B)
    p.para("The SALT3 fit in the selection simulation is the author's implementation, not SNANA; the photometric classifier is represented only by the "
           "fit-probability cut.", **B)
    p.para("A drift of intrinsic stretch with redshift cannot be separated from b and is not in the HST budget: the drift model of Nicolas et al. (2021) "
           "would raise b by about 0.03–0.04 between z ≈ 0.3 and z ≈ 1.5 (author's estimate).", **B)
    p.para("Prior work: no published fit of the exponent from light-curve widths restricted to z > 1.2 was found. Searched: arXiv abstracts (API); "
           "INSPIRE and OpenAlex lists of papers citing White et al. (2024) and Lewis & Brewer (2023); INSPIRE full-text queries; web searches; and the text "
           "(first 100,000 characters, via ar5iv) of Riess et al. 2001, 2004, 2007, 2018, Rodney et al. 2012, 2014 and Jones et al. 2013, which apply the "
           "$(1+z)$ stretch without testing it. Published width tests reach z ≈ 0.8 (Goldhaber et al. 2001) and z ≈ 1.1 (White et al. 2024); Dhawan et al. "
           "(2024) note spectral ages consistent with time dilation for one lensed supernova at z = 1.95. Not searched: NASA ADS full text, journals "
           "outside arXiv, Rubin et al. 2013, Suzuki et al. 2012, Graur et al. 2014. The normal SALT stretches of these supernovae in Pantheon+ already "
           "imply b ≈ 1; what is added here is an explicit, template-free exponent with its validation.", **B)

    p.y += 0.04
    p.rule(0.4); p.y += 0.05
    p.para("The analysis code was written and run with an AI coding assistant under the author's direction. Code and tables are available on request.",
           size=7.8, color=GREY, gap=0)
    print("page 2 ends at %.2f in of %.2f" % (p.y, PH))
    return p.fig


if __name__ == "__main__":
    f1, f2_ = page1(), page2()
    out = os.path.join(NOTE, "sn_time_dilation_z_gt_1p2.pdf")
    with PdfPages(out, metadata={"Title": "Cosmological time dilation at 1.2 < z < 2.3 from the light-curve widths of HST Type Ia supernovae", "Author": "Ashar Ahmed Fazal"}) as pdf:
        pdf.savefig(f1); pdf.savefig(f2_)
    # the figure alone, for the supporting archive
    fig = plt.figure(figsize=(7.0, 3.6))
    ax = fig.add_axes([0.085, 0.13, 0.9, 0.84])
    draw_figure(ax, fs=8.2)
    fig.savefig(os.path.join(NOTE, "width_vs_redshift_note.png"), dpi=200)
    print(out, os.path.getsize(out))
