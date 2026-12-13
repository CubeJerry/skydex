# Companion Code & Manuscript: Kirkwood-Gap Yarkovsky Spin Shadows

Companion reproduction package and standalone ApJ-Letters / PSJ-style manuscript for Skydex entry **`gaia-dr4-kirkwood-yarkovsky-spin-shadows`** (`https://skydex.org/gaia-dr4-kirkwood-yarkovsky-spin-shadows`).

## Contents

- `paper.pdf` — Compiled 6-page publication-formatted research manuscript.
- `paper.tex` — Standalone LaTeX manuscript (builds `paper.pdf` via `pdflatex`).
- `fig_sawtooth.pdf`, `fig_physics.pdf` — Publication vector PDF figures embedded in `paper.pdf`.
- `analyze.py` — Single-source-of-truth statistical analysis script (blind resonance scan, 9-resonance opacity spectrum, unbinned MLE 4-cavity Boltzmann/exponential fits, 300-iteration bootstrap 95% CIs, 2D `(a_p, D)` Stochastic-YORP turnover MLE, diurnal `cos ε = sin |β|` scaling, super-halo excision, independent ground-based verification, and AstDyS-complete NEA spin-flux budget).
- `fetch_catalogs.py` — End-to-end public-archive downloader (ESA Gaia DR4 TAP `gaiadr4.sso_source`, AstDyS-2 `all.syn` + `all.famrec`, IRSA NEOWISE `neowisesbpropv2`, Zenodo 22812438 Ďurech+2026, VizieR `J/A+A/643/A59` Ďurech+2020 pure ATLAS).
- `make_figures.py` — Publication vector figure generator regenerating `fig_sawtooth.pdf` and `fig_physics.pdf` directly from `results.json`.
- `results.json` — Complete audited statistical outputs, profiles, MLE parameters, and 300-iteration bootstrap 95% confidence intervals.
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
