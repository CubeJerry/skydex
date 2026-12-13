# Companion Code & Manuscript: Kirkwood-Gap Yarkovsky Spin Shadows

Companion reproduction package and standalone ApJ-Letters / PSJ-style manuscript for Skydex entry **`gaia-dr4-kirkwood-yarkovsky-spin-shadows`** (`https://skydex.org/gaia-dr4-kirkwood-yarkovsky-spin-shadows`).

## Contents

- `paper.pdf` — Compiled 9-page publication-formatted research manuscript.
- `paper.tex` — Standalone LaTeX manuscript (builds `paper.pdf` via `pdflatex`).
- `fig_sawtooth.pdf`, `fig_physics.pdf` — Publication vector PDF figures embedded in `paper.pdf` (4-cavity sawtooth + blind scan; secular `|⟨cos ε⟩_Ω|` quality-matched scaling, NEOWISE `D` turnover, adversarial controls).
- `analyze.py` — Single-source-of-truth statistical analysis script (Gaia DR4 signed `spin_period` convention + `pole_lat2` check, strict NEOWISE `'D' in fit_code` audit + 5-point Gauss-Hermite `DIAMETER_ERR` EIV & IVW sensitivity, blind resonance scan + 2,000-replicate 11-covariate quality-aware global parametric null simulation + `0.04 AU` spatial block-permutation alignment test, 9-resonance empirical spin-filtering spectrum, unbinned MLE 4-cavity Boltzmann/exponential + strictly out-of-fold reference-conditioned symmetric/asymmetric spin-sense reliability MLE + 2,000-iteration individual and `0.02/0.04 AU` spatial block-bootstrap 95% CIs, 2D `(a_p, D)` empirical turnover + 500-replicate non-nested `M0` parametric bootstrap, deterministic Strang-splitting 4-cavity finite-age 1D PDE `g_M(x, L_k)` calibration with `nx = 400` grid convergence, `v_Y10` sweep & continuous `S/2` replenishment sensitivity, direct cavity-width-resolved finite-age PDE (`M4`), secular `|⟨cos ε⟩_Ω|` quality-matched scaling, super-halo excision, deduplicated multi-survey + strictly zero-Gaia replication, and direct unfactorized individual-asteroid NEOWISE boundary-flux proxy wall asymmetries).
- `fetch_catalogs.py` — End-to-end public-archive downloader (ESA Gaia DR4 TAP `gaiadr4.sso_source`, AstDyS-2 `all.syn` + `all.famrec`, IRSA NEOWISE `neowisesbpropv2`, Zenodo 22812438 Ďurech+2026 `results.txt`, VizieR `J/A+A/643/A59` Ďurech+2020 pure ATLAS).
- `make_figures.py` — Publication vector figure generator regenerating `fig_sawtooth.pdf` and `fig_physics.pdf` directly from `results.json`.
- `results.json` — Complete audited statistical outputs, profiles, MLE parameters, 2,000-iteration individual and spatial block-bootstrap 95% CIs, 2,000-replicate 11-covariate null sim & spatial block permutation, non-nested `M0` parametric bootstrap, OOF reference-conditioned symmetric/asymmetric reliability MLE, NEOWISE EIV sensitivity, 4-cavity PDE calibration (`nx = 200/400` convergence & continuous replenishment) & `M4` direct PDE, and unfactorized wall-flux proxy.
- `resonance_summary.csv` — Machine-readable summary table of all 9 main-belt mean-motion resonances.

## Quick Verification (<10 s)

Audits `results.json` and runs a live ESA Gaia DR4 TAP verification of the exact 55,539 spin-inversion row count and Eos/Koronis Yarkovsky sign calibration:

```bash
python3 findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/analyze.py --verify-live
```

## Full End-to-End Rebuild from Public Archives

Re-downloads all five public archives (~235 MB local cache, kept outside git), recomputes every statistic and bootstrap interval from scratch, regenerates both vector figures, and recompiles `paper.pdf`:

```bash
python3 findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/fetch_catalogs.py
python3 findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/analyze.py
python3 findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows/make_figures.py
cd findings/code/gaia-dr4-kirkwood-yarkovsky-spin-shadows && pdflatex paper.tex && pdflatex paper.tex
```

## Dependencies

- Python 3.10+ with `numpy`, `scipy`, `requests`, and `matplotlib` (for figure regeneration).
- `pdflatex` with standard TeX Live packages (`geometry`, `mathptmx`, `amsmath`, `amssymb`, `booktabs`, `graphicx`, `natbib`, `hyperref`, `xcolor`, `microtype`).
