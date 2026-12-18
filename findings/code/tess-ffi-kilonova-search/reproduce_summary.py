#!/usr/bin/env python3
"""
Reproduces all summary statistics, multi-messenger 3-sigma limits, empirical
AT 2017gfo recovery horizons (D_50), stellar-mass-normalized 90% CL rate limits,
and volumetric 90% CL kilonova rate upper limits from the companion CSV tables.
"""
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent

def interp_d50(d_grid: np.ndarray, e_grid: np.ndarray) -> float:
    if e_grid.max() < 0.5 or e_grid.min() > 0.5:
        return float("nan")
    idx = int(np.where(e_grid < 0.5)[0][0])
    if idx == 0:
        return float("nan")
    return float(d_grid[idx - 1] + (0.5 - e_grid[idx - 1]) / (e_grid[idx] - e_grid[idx - 1]) * (d_grid[idx] - d_grid[idx - 1]))

def main() -> None:
    # 1. Blind Primary Mission (S1-S26) Summary
    b = pd.read_csv(HERE / "blind_s1_s26_results.csv")
    sec = pd.read_csv(HERE / "blind_sector_exposure.csv")
    b_live = b[b["status"] != "fetch_fail"].merge(
        sec[["sector", "raw_days", "valid_t0_days"]], on="sector", how="left"
    )
    b_live["raw_yr"] = b_live["raw_days"] / 365.25
    b_live["eff_yr"] = b_live["valid_t0_days"] / 365.25
    b_ok = b[b["status"] == "ok"]

    print("=== 1. BLIND PRIMARY MISSION SWEEP (TESS S1-S26, D <= 45 Mpc, logM >= 10, |b| >= 15 deg) ===")
    print(f"Target pairs: {len(b)} | Live pairs: {len(b_live)} ({len(b_live)/len(b)*100:.1f}%) "
          f"[ok={len(b_ok)}, quiet no_valid_window={(b['status']=='no_valid_window').sum()}, fetch_fail={(b['status']=='fetch_fail').sum()}]")
    print(f"Unique live galaxies: {b_live['PGC'].nunique()} | Total unique stellar mass: {(10.0**b_live.drop_duplicates('PGC')['logM']).sum():.3e} M_sun")
    print(f"Raw live exposure: {b_live['raw_yr'].sum():.2f} gal-yr | Exact searchable t0 exposure: {b_live['eff_yr'].sum():.2f} gal-yr ({b_live['valid_t0_days'].mean():.2f} d/sector)")
    print(f"Raw Strict-v5 triggers: {int((b_live['pass_v5']==1).sum())} (all vetted & rejected) | Recorded displaced-sky null hits: {int((b_ok['ctrl_pass']==1).sum())}/{len(b_ok)}")

    # 2. Unbiased Pixel-Level Calibration & 90% CL Rate Limits
    inj = pd.read_csv(HERE / "injection_calibration.csv")
    print("\n=== 2. BLIND 90% CL KILONOVA RATE UPPER LIMITS (N=0 SURVIVORS, POISSON 2.303) ===")
    for mode in ["blind_on_nucleus_0px", "blind_off_nucleus_2px"]:
        print(f"  [{mode}]")
        for model, grp in inj[inj["mode"] == mode].groupby("model"):
            grp = grp.sort_values("D_mpc")
            d_g, e_g = grp["D_mpc"].to_numpy(), grp["eff"].to_numpy()
            d50 = interp_d50(d_g, e_g)
            eps_i = np.interp(b_live["D_mpc"].to_numpy(), d_g, e_g, left=e_g[0], right=0.0)
            m10_yr = float(np.sum(eps_i * (10.0 ** (b_live["logM"].to_numpy() - 10.0)) * b_live["eff_yr"].to_numpy()))
            r90_m10 = 2.302585 / m10_yr
            r90_cos = 2.302585 / (m10_yr * 1e10 / 2.6e8 / 1e9)
            r90_hec = 2.302585 / (m10_yr * 1e10 / 3.137e8 / 1e9)
            print(f"    {model:22s} | D50={d50:4.1f} Mpc | R90_M* < {r90_m10:.4f} yr^-1 (10^10 M_sun)^-1 "
                  f"| cosmic(2.6e8) < {r90_cos:,.0f} | local(3.14e8) < {r90_hec:,.0f} Gpc^-3 yr^-1")

    print("\n=== 3. UNBIASED KNOWN-t0 O4 GW (S250818k S95) RECOVERY EFFICIENCY ===")
    for model, grp in inj[inj["mode"] == "known_t0_s95_unbiased"].groupby("model"):
        grp = grp.sort_values("D_mpc")
        d50 = interp_d50(grp["D_mpc"].to_numpy(), grp["eff"].to_numpy())
        pts = ", ".join(f"{int(d)}Mpc:{e*100:.0f}%" for d, e in zip(grp["D_mpc"], grp["eff"]))
        print(f"  {model:22s} | D50={d50:5.1f} Mpc | {pts}")

    # 4. Multi-Messenger Limits
    mm = pd.read_csv(HERE / "o4_gw_sgrb_results.csv")
    print("\n=== 4. MULTI-MESSENGER KNOWN-t0 UPPER LIMITS (O4 GW + FERMI sGRBs) ===")
    for ev, grp in mm[mm["status"] == "ok"].groupby("event"):
        raw_hits = int((grp["pass_cand"] == 1).sum())
        ctrl_hits = int((grp["ctrl_pass"] == 1).sum())
        extra = ""
        if ev == "S250818k":
            d100 = grp[grp["D_Mpc"] <= 100.0]
            m_lim = (d100["T_3sig_lim"] - 5.0 * np.log10(d100["D_Mpc"] * 1e5)).median()
            extra = f" | D<=100: {len(d100)} hosts, med M_3sig > {m_lim:.2f}"
        print(f"  {ev:14s}: {len(grp):3d} live hosts | med T_3sig > {grp['T_3sig_lim'].median():.2f} "
              f"(range {grp['T_3sig_lim'].min():.2f}-{grp['T_3sig_lim'].max():.2f}) | raw_hits={raw_hits} | ctrl={ctrl_hits}{extra}")

    sw = pd.read_csv(HERE / "swift_grb_results.csv")
    print(f"\n=== 5. SWIFT GRBs (2018-2026) ===")
    print(f"Total rows: {len(sw)} | Unique GRBs checked: {sw['name'].nunique()}")

if __name__ == "__main__":
    main()
