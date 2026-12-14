---
parent: gaia-dr4-runaway-bow-shocks
id: figures-and-diagnostics
title: "Discovery Mosaic & Population Diagnostics: Six Bow-Shock Cutouts, Mach Turn-On Curve, and G/K Null Comparison"
kind: follow-up
author: Jerry Jiaheng Chen (@CubeJerry)
date: "2026-12-14"
summary: >-
  Native skydex.org rendering of both multi-panel discovery figures: the six-panel AllWISE 22/12 µm
  bow-shock mosaic (with Gaia DR4 LSR vectors and Wilkin 1996 fits) and the Mach turn-on curve plus
  11×–20× OB vs. windless G/K null control.
images:
  figures:
    - src: findings/assets/gaia-dr4-runaway-bow-shocks/mosaic_discoveries.webp
      caption: "Six-panel showcase of newly identified Gaia DR4 runaway bow shocks in AllWISE 22 µm (W4) and 12 µm (W3), with Gaia DR4 3D LSR velocity vectors (green arrows) and continuous 2D Wilkin (1996) parabolic ridge fits (cyan dashed arcs)."
    - src: findings/assets/gaia-dr4-runaway-bow-shocks/diagnostics_population.webp
      caption: "A: Mean crescent-to-velocity alignment <cos(PA_W4 − PA_LSR)> vs. LSR tangential speed showing the sharp turn-on across the warm-ISM sound speed (c_s ≈ 6–10 km/s), collapse under raw heliocentric proper motions, and null alignment in windless G/K dwarfs. B: 10.7×–20.4× higher 22 µm crescent detection rate in supersonic OB/WR stars (N = 670) than supersonic windless G/K dwarfs (N = 300)."
evidence:
  - label: Mosaic panels
    value: "6 newly identified bow shocks: TYC 9025-1369-1 (W4, SNR 72.7), HD 190427 (b = +7.9°), HD 224436 (b = −5.0°), HD 142758 (B1Ia), LS I +61 266 (W3), HD 302505 (W3)"
  - label: Mach turn-on
    value: "+0.46σ (<4.5 km/s) → +1.92σ (4.5–8 km/s) → +4.15σ (8–12 km/s); raw PM collapses walkaways to +0.00σ"
  - label: Windless G/K null
    value: "28.5% vs. 2.7% at SNR ≥ 3 (10.7×, Fisher p = 2.33e-25); 20.4% vs. 1.0% at SNR ≥ 5 (20.4×, p = 1.60e-20)"
---

## Discovery Figures

Skydex parent-finding prose does not render inline Markdown image tags, so both multi-panel discovery figures from `findings/assets/gaia-dr4-runaway-bow-shocks/` are presented natively below (click either figure or the thumbnails above to inspect full resolution).

### 1. Six-Panel AllWISE Bow-Shock Discovery Mosaic

![Six-panel showcase of newly identified Gaia DR4 runaway bow shocks in AllWISE 22 µm (W4) and 12 µm (W3) with Gaia DR4 LSR velocity vectors (green) and continuous Wilkin (1996) fits (cyan)](findings/assets/gaia-dr4-runaway-bow-shocks/mosaic_discoveries.webp)

- **Top row (Tier-1A uncatalogued, AllWISE W4 22 µm):** `TYC 9025-1369-1` (`v = 67.2 km/s`, `R₀ = 19.9″ [0.33 pc]`, `ΔPA_W = +14.9°`, `ΔPA_grid = +1.1°`, `SNR = 72.7`), high-latitude `HD 190427` (`b = +7.94°`, `v = 28.0 km/s`, `R₀ = 47.5″ [0.45 pc]`, `ΔPA_W = +6.5°`, `SNR = 10.4`), and wide crescent + cavity `HD 224436` (`b = −5.03°`, `v = 29.1 km/s`, `R₀ = 60.9″ [0.80 pc]`, `ΔPA_W = +8.9°`, `SNR = 8.9`).
- **Bottom row (Tier-1A W4 + Tier-1B high-resolution W3 12 µm):** B1Ia supergiant `HD 142758` (`v = 47.7 km/s`, `R₀ = 34.0″ [0.63 pc]`, `ΔPA_W = +2.0°`, `SNR = 3.4`), plus independent 12 µm W3 arcs around `LS I +61 266` (`v = 56.4 km/s`, `R₀ = 15.3″ [0.17 pc]`, `ΔPA_W = +12.1°`, `SNR = 24.6`) and `HD 302505` (`v = 26.9 km/s`, `R₀ = 16.8″ [0.23 pc]` in W3 vs. `17.1″` in W4, `ΔPA_W3 = +2.3°`, `SNR = 58.6`).

### 2. Mach-Number Turn-On & Supersonic Windless G/K Null Control

![Panel A: Mean 22 µm crescent alignment vs. Gaia DR4 LSR speed showing the sharp turn-on across c_s ≈ 6–10 km/s and collapse under raw heliocentric PM. Panel B: 10.7×–20.4× OB/WR excess over 300 supersonic windless G/K dwarfs](findings/assets/gaia-dr4-runaway-bow-shocks/diagnostics_population.webp)

- **Panel A (Hydrodynamic sound-speed turn-on & 3D rotation ablation):** Alignment is consistent with zero below `4.5 km/s` (`+0.46σ`), rises at `4.5–8.0 km/s` (`+1.92σ`), and jumps sharply to `+4.15σ` (`25` upstream vs. `4` downstream) at `8.0–12.0 km/s` across the warm-ISM sound speed (`c_s ≈ 6–10 km/s`). Replacing 3D Galactic-rotation-subtracted LSR velocities with raw heliocentric proper motions (red `×` markers) collapses walkaway alignment to exactly `+0.00σ` and halves supersonic alignment (`+5.44σ → +2.72σ`).
- **Panel B (Windless G/K dwarf control):** Identical AllWISE W4 scanning of `300` supersonic Galactic-plane G/K dwarfs yields null alignment (`+0.44σ`) and a `10.7×` to `20.4×` lower coherent 22 µm crescent rate across every SNR and alignment cut (`2.7%` vs. `28.5%` at `SNR ≥ 3`, Fisher `p = 2.33e-25`; `0.67%` vs. `8.7%` aligned within `45°` at `SNR ≥ 4`, `p = 4.39e-8`).
