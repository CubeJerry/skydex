---
parent: xmm40d
id: symplectic-100myr-dynamics
title: "Corrected JPL DE441 200-Myr dynamics: strictly detached eTNO (25/25 Detached, zero secular diffusion, q = 37.6-41.0 AU, 25/25 survive)"
kind: refinement
author: Nassim Louissi (@OortCloudd)
date: 2026-12-12
summary: "JPL DE441 rerun (fixing prior plan94 planetary drift that pumped e_N to 0.112): 25/25 clones are strictly Detached (10-Myr med da=0.48 AU, max 0.52 AU; 200-Myr med 0.54 AU) with 25/25 survival, q in 37.61-41.04 AU, d_min_N=8.38 AU, and P_omega=22.9 Myr."
reproduce:
  command: "python3 findings/code/xmm40d/verify_xmm40d.py --live-de441"
  files:
    - path: findings/code/xmm40d/hybrid_symplectic.c
      label: "Democratic Heliocentric symplectic + adaptive DOPRI5 C integrator (exact JPL DE441 GMs + a_N guard)"
    - path: findings/code/xmm40d/dynamics_100myr_summary.json
      label: "Derived 47-obs JPL DE441 fit, +-10 Myr MMR scan, and +-100 Myr 25-clone secular stability metrics"
  data_inputs: "5-opposition JPL DE441 N-body orbit fit & covariance matrix from XMM40D W84+X05 astrometry (47 obs); live JPL Horizons DE441 barycentric vectors (Sun+inner+JSUN)"
images:
  figure: findings/assets/xmm40d/xmm40d_100myr_dynamics.webp
  figure_caption: "Corrected JPL DE441 200-Myr dynamics (25 clones): (A) strictly bounded semi-major axis (a in 96.20-96.81 AU, zero secular diffusion); (B) elevated perihelion q in 37.61-41.04 AU (22/25 strictly > 38 AU); (C) non-Kozai prograde omega circulation (~8.6 cycles, P_omega = 22.92 Myr) with H_K conserved to 0.85%; (D) Gladman+2008 10-Myr test (25/25 strictly Detached, max 0.52 AU vs 1.5 AU threshold)."
plot:
  mode: timeseries
  x_label: Time from present (Myr)
  y_label: Barycentric Perihelion q (AU)
  y_suffix: " AU"
  x_min: -100
  x_max: 100
  y_min: 36.5
  y_max: 42.0
  y_ref: 38.0
  series:
    - label: "Nominal q(t) [AU]"
      color: "#0f766e"
      style: line
      points:
        - [-100.0, 39.480]
        - [-97.5, 40.040]
        - [-95.0, 39.390]
        - [-92.5, 38.910]
        - [-90.0, 39.400]
        - [-87.5, 40.030]
        - [-85.0, 39.440]
        - [-82.5, 38.910]
        - [-80.0, 39.370]
        - [-77.5, 40.040]
        - [-75.0, 39.530]
        - [-72.5, 38.960]
        - [-70.0, 39.320]
        - [-67.5, 40.010]
        - [-65.0, 39.630]
        - [-62.5, 38.970]
        - [-60.0, 39.220]
        - [-57.5, 39.970]
        - [-55.0, 39.710]
        - [-52.5, 38.980]
        - [-50.0, 39.160]
        - [-47.5, 39.940]
        - [-45.0, 39.690]
        - [-42.5, 38.870]
        - [-40.0, 39.150]
        - [-37.5, 40.040]
        - [-35.0, 39.490]
        - [-32.5, 38.760]
        - [-30.0, 39.450]
        - [-27.5, 40.020]
        - [-25.0, 39.940]
        - [-22.5, 39.670]
        - [-20.0, 39.610]
        - [-17.5, 39.780]
        - [-15.0, 39.850]
        - [-12.5, 39.760]
        - [-10.0, 39.820]
        - [-7.5, 39.140]
        - [-5.0, 39.080]
        - [-2.5, 40.020]
        - [0.0, 39.970]
        - [2.5, 39.150]
        - [5.0, 39.120]
        - [7.5, 39.910]
        - [10.0, 40.010]
        - [12.5, 39.210]
        - [15.0, 39.070]
        - [17.5, 39.820]
        - [20.0, 40.090]
        - [22.5, 39.370]
        - [25.0, 39.060]
        - [27.5, 39.640]
        - [30.0, 40.150]
        - [32.5, 39.490]
        - [35.0, 39.000]
        - [37.5, 39.530]
        - [40.0, 40.170]
        - [42.5, 39.590]
        - [45.0, 39.020]
        - [47.5, 39.450]
        - [50.0, 40.160]
        - [52.5, 39.750]
        - [55.0, 39.120]
        - [57.5, 39.340]
        - [60.0, 40.070]
        - [62.5, 39.960]
        - [65.0, 39.240]
        - [67.5, 39.210]
        - [70.0, 39.900]
        - [72.5, 40.140]
        - [75.0, 39.430]
        - [77.5, 39.140]
        - [80.0, 39.700]
        - [82.5, 40.220]
        - [85.0, 39.670]
        - [87.5, 39.150]
        - [90.0, 39.490]
        - [92.5, 40.190]
        - [95.0, 39.900]
        - [97.5, 39.240]
        - [100.0, 39.330]
    - label: "25-clone min q(t) [AU]"
      color: "#dc2626"
      style: line
      points:
        - [-100.0, 38.760]
        - [-97.5, 38.300]
        - [-95.0, 37.650]
        - [-92.5, 38.380]
        - [-90.0, 38.570]
        - [-87.5, 37.730]
        - [-85.0, 37.900]
        - [-82.5, 38.420]
        - [-80.0, 38.480]
        - [-77.5, 37.970]
        - [-75.0, 38.350]
        - [-72.5, 38.570]
        - [-70.0, 38.430]
        - [-67.5, 38.420]
        - [-65.0, 38.260]
        - [-62.5, 38.740]
        - [-60.0, 38.700]
        - [-57.5, 38.770]
        - [-55.0, 38.440]
        - [-52.5, 38.960]
        - [-50.0, 38.280]
        - [-47.5, 38.090]
        - [-45.0, 38.690]
        - [-42.5, 38.830]
        - [-40.0, 38.370]
        - [-37.5, 38.490]
        - [-35.0, 38.740]
        - [-32.5, 38.760]
        - [-30.0, 39.060]
        - [-27.5, 38.880]
        - [-25.0, 38.540]
        - [-22.5, 39.390]
        - [-20.0, 39.030]
        - [-17.5, 38.590]
        - [-15.0, 38.610]
        - [-12.5, 39.600]
        - [-10.0, 39.550]
        - [-7.5, 39.090]
        - [-5.0, 38.940]
        - [-2.5, 39.910]
        - [0.0, 39.970]
        - [2.5, 38.960]
        - [5.0, 39.050]
        - [7.5, 39.320]
        - [10.0, 39.460]
        - [12.5, 38.880]
        - [15.0, 38.770]
        - [17.5, 38.970]
        - [20.0, 39.290]
        - [22.5, 38.840]
        - [25.0, 38.260]
        - [27.5, 38.410]
        - [30.0, 39.180]
        - [32.5, 38.890]
        - [35.0, 38.630]
        - [37.5, 38.930]
        - [40.0, 38.910]
        - [42.5, 38.880]
        - [45.0, 38.690]
        - [47.5, 38.580]
        - [50.0, 38.080]
        - [52.5, 39.020]
        - [55.0, 38.810]
        - [57.5, 38.380]
        - [60.0, 38.020]
        - [62.5, 38.520]
        - [65.0, 38.670]
        - [67.5, 38.560]
        - [70.0, 38.420]
        - [72.5, 38.380]
        - [75.0, 38.440]
        - [77.5, 38.320]
        - [80.0, 38.270]
        - [82.5, 38.350]
        - [85.0, 38.440]
        - [87.5, 38.420]
        - [90.0, 38.410]
        - [92.5, 38.270]
        - [95.0, 38.080]
        - [97.5, 38.030]
        - [100.0, 38.140]
    - label: "25-clone max q(t) [AU]"
      color: "#2563eb"
      style: line
      points:
        - [-100.0, 40.740]
        - [-97.5, 40.700]
        - [-95.0, 40.660]
        - [-92.5, 40.540]
        - [-90.0, 40.750]
        - [-87.5, 40.540]
        - [-85.0, 40.550]
        - [-82.5, 40.500]
        - [-80.0, 40.580]
        - [-77.5, 40.590]
        - [-75.0, 40.490]
        - [-72.5, 40.420]
        - [-70.0, 40.370]
        - [-67.5, 40.710]
        - [-65.0, 40.380]
        - [-62.5, 40.510]
        - [-60.0, 40.290]
        - [-57.5, 40.770]
        - [-55.0, 40.270]
        - [-52.5, 40.500]
        - [-50.0, 40.490]
        - [-47.5, 40.730]
        - [-45.0, 40.320]
        - [-42.5, 40.460]
        - [-40.0, 40.170]
        - [-37.5, 40.610]
        - [-35.0, 40.490]
        - [-32.5, 40.330]
        - [-30.0, 40.500]
        - [-27.5, 40.490]
        - [-25.0, 40.610]
        - [-22.5, 40.200]
        - [-20.0, 40.210]
        - [-17.5, 40.220]
        - [-15.0, 40.390]
        - [-12.5, 40.590]
        - [-10.0, 40.630]
        - [-7.5, 40.480]
        - [-5.0, 40.240]
        - [-2.5, 40.150]
        - [0.0, 39.970]
        - [2.5, 39.240]
        - [5.0, 39.170]
        - [7.5, 40.110]
        - [10.0, 40.140]
        - [12.5, 40.130]
        - [15.0, 40.300]
        - [17.5, 40.390]
        - [20.0, 40.350]
        - [22.5, 40.450]
        - [25.0, 40.380]
        - [27.5, 40.440]
        - [30.0, 40.380]
        - [32.5, 40.520]
        - [35.0, 40.240]
        - [37.5, 40.320]
        - [40.0, 40.240]
        - [42.5, 40.550]
        - [45.0, 40.230]
        - [47.5, 40.390]
        - [50.0, 40.410]
        - [52.5, 40.280]
        - [55.0, 40.180]
        - [57.5, 40.170]
        - [60.0, 40.370]
        - [62.5, 40.510]
        - [65.0, 40.430]
        - [67.5, 40.530]
        - [70.0, 40.560]
        - [72.5, 40.500]
        - [75.0, 40.380]
        - [77.5, 40.440]
        - [80.0, 40.410]
        - [82.5, 40.330]
        - [85.0, 40.250]
        - [87.5, 40.240]
        - [90.0, 40.990]
        - [92.5, 40.650]
        - [95.0, 40.330]
        - [97.5, 40.150]
        - [100.0, 40.820]
evidence:
  - label: Ephemeris correction (DE441)
    value: "Live JPL Horizons DE441 (a_N = 30.06941 AU, stable in 30.052-30.081 AU, e_N <= 0.0129 over 200 Myr); fixes prior plan94 bug that pumped e_N to 0.1124 & a_N to 30.424 AU"
  - label: Gladman+2008 10-Myr test (1.5 AU)
    value: "25/25 (100%) strictly Detached: nominal 0.2142 AU, median 0.4841 AU (p16-p84: 0.214-0.502 AU, full range 0.2085-0.5183 AU); backward 10 Myr also 25/25 < 1.5 AU (med 0.4679 AU)"
  - label: Zero secular a-diffusion (200 Myr)
    value: "Fwd 100-Myr median delta-a = 0.4933 AU (nom 0.2439 AU) vs 0.4841 AU at 10 Myr; full 200-Myr median 0.5417 AU (nom 0.5819 AU, max 0.6096 AU; a strictly in 96.20-96.81 AU)"
  - label: 200-Myr survival & Neptune clearance
    value: "25/25 backward (-100 Myr) & 25/25 forward (+100 Myr) survive bound; min Neptune distance 8.38 AU (0 close encounters)"
  - label: Perihelion elevation (200 Myr)
    value: "q in 37.61-41.04 AU across all 25 clones (nominal 38.76-40.23 AU; 22/25 stay strictly > 38.0 AU for all 200 Myr)"
  - label: Secular & Kozai-Lidov (200 Myr)
    value: "No Kozai lock: omega directly completes 7.3-9.8 full prograde cycles (25/25 clones; P_omega = 22.92 Myr, P_Omega = 36.23 Myr, P_varpi = 60.93 Myr); H_K conserved to 0.85%"
  - label: Neptune MMR audit (10 Myr)
    value: "0/25 permanently locked across 5:1 to 6:1 MMRs (2-kyr sampling); 2/25 show brief sticking near 23:4 (96.49 AU) and 3/25 near 6:1 (99.27 AU)"
  - label: Integrator conservation & cross-check
    value: "max |dE/E| = 2.16e-06, max |dL/L| = 1.48e-08 (dt = 150 d for +-100 Myr; 9.44e-07 / 1.99e-10 at dt = 100 d for +-10 Myr); +200 kyr independently verified with SciPy DOP853 (rtol = 1e-11)"
---

## Erratum (2026-12-12)
- The initial `2026-12-10` version of this follow-up initialized the outer planets with Astropy's `builtin` (`ERFA plan94`) analytical ephemeris, which introduces significant initial position/velocity errors on Uranus (`-0.127 AU`) and Neptune (`-0.108 AU`, `11.75 m/s` — first diagnosed by J. Wolk and S. Shapley in their `ELS25A` audits). Over `200 Myr`, those erroneous initial velocities destabilized the giant-planet simulation itself, pumping Neptune's eccentricity to `e_N = 0.1124` and semi-major axis to `a_N = 30.424 AU` and artificially scattering `XMM40D` into a false "borderline weakly-diffusing" classification (`6/25` Detached, `Delta_a_10Myr = 1.79 AU`, `Delta_a_200Myr = 9.36 AU`, `d_min_N = 6.14 AU`).
- All orbit fits and `±10 Myr` / `±100 Myr` integrations have been completely re-run from scratch using live **JPL Horizons DE441** barycentric state vectors and exact DE440/DE441 GMs, with a hard `30.02 <= a_Neptune <= 30.12 AU` runtime guard built into both `hybrid_symplectic.c` and `verify_xmm40d.py`. Across the entire `200 Myr`, Neptune now remains rock-steady in `a_N in [30.052, 30.081] AU` and `e_N in [0.0086, 0.0129]`.

## Corrected Findings (JPL DE441)
- **Strict Gladman et al. (2008) 10-Myr forward classification (`1.5 AU` absolute max-min threshold, 25 covariance clones from the 47-obs DE441 fit, `dt = 100 d`, `2-kyr` sampling):** `XMM40D` is **unambiguously a Strictly Detached Extreme TNO**. **`25/25` (`100%`) covariance clones stay far below the `1.5 AU` threshold**: nominal `a_max - a_min = 0.2142 AU`, ensemble median **`0.4841 AU`** (`p16-p84: 0.214-0.502 AU`, full range **`0.2085-0.5183 AU`**). Backward over `[-10, 0] Myr`, **`25/25` clones** likewise stay `< 1.5 AU` (nominal `0.5078 AU`, median `0.4679 AU`, range `0.201-0.511 AU`). Zero clones are permanently locked in any Neptune mean-motion resonance (`0/25` across `5:1` to `6:1` up to 7th order), with only brief transient sticking in `2/25` clones near `23:4` (`a_res = 96.49 AU`, visible as the clean ~`0.4 AU` step in the nominal curve) and `3/25` near `6:1` (`99.27 AU`).
- **200-Myr survival & complete absence of secular random-walk diffusion (`[-100, +100] Myr`, 25 clones, `dt = 150 d`):** **`25/25` backward and `25/25` forward survive bound** with zero close planetary encounters (**`d_min(Neptune) = 8.38 AU`**). Unlike the spurious `sqrt(t)` random walk seen under `plan94`, under true JPL DE441 `XMM40D` shows **zero secular semi-major-axis diffusion**: forward `100-Myr` median `Delta_a` is **`0.4933 AU`** (nominal `0.2439 AU`, range `0.224-0.550 AU`), essentially unchanged from `10 Myr` (`0.4841 AU`), and even across the entire **`200-Myr` span** median `Delta_a` is just **`0.5417 AU`** (nominal `0.5819 AU`, full range **`0.229-0.610 AU`**, all 25 clones confined within `a in [96.20, 96.81] AU`). Perihelion remains stably elevated in **`q = 37.61-41.04 AU`** across all 25 clones (nominal `38.76-40.23 AU`; **`22/25` clones strictly `> 38.0 AU`** across the entire `200 Myr`).
- **Directly resolved apsidal circulation (no Kozai-Lidov lock):** Over `200 Myr` (zero extrapolation), argument of perihelion `omega` directly completes **`7.3-9.8` full prograde revolutions** across `25/25` clones (`9.45` cycles nominal; median **`P_omega = 22.92 Myr`**), node `Omega` completes `~5.5` retrograde cycles (**`P_Omega = 36.23 Myr`**), and longitude of perihelion `varpi = Omega + omega` completes `~3.2` prograde cycles (**`P_varpi = 60.93 Myr`**). The Kozai integral `H_K = sqrt(1 - e^2) cos(i)` is conserved to `0.85%` while inclination oscillates smoothly within `19.77-26.46 deg`.
- **Independent integrator cross-check & figure:** Integrating the nominal DE441 5-body + `XMM40D` state forward `+200 kyr` with SciPy `DOP853` (`rtol = 1e-11`, `atol = 1e-13`) matches `hybrid_symplectic.c` closely (`a_N in [30.0564, 30.0747] AU`, `e_N in [0.00864, 0.01285]`, `a_XMM40D in [96.558, 96.757] AU`, `Delta_a = 0.199 AU`). Updated 4-panel summary figure at `findings/assets/xmm40d/xmm40d_100myr_dynamics.webp`.
