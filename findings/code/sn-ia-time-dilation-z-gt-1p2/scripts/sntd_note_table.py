"""Tables for the research note on the z > 1.2 result: one row per HST supernova, and the summary numbers.
Reads only stored results in results/sn_time/.  -> results/sn_time/note/hst_per_object.csv, note_summary.json
"""
import json
import os
import re
import numpy as np
import pandas as pd
from sntd_common import OUT

NOTE = os.path.join(OUT, "note")
os.makedirs(NOTE, exist_ok=True)
# redshift source: CANDELS/CLASH objects from Riess et al. 2018 (Table 2) and Rodney et al. 2014 (Table 3);
# GOODS and SCP objects: quoted error in the Pantheon+ photometry file, original source not checked one by one
ZSRC = {"Primo": "host spectrum", "wilson": "host spectrum", "rutledge": "host grism (one line)", "carter": "SN grism, ±0.04",
        "washington": "grism, ±0.02", "geta": "photometric, ±0.04", "stone": "±0.02; spec. or phot. (tables disagree)",
        "colfax": "photometric, +0.02/−0.10"}
WHY_NOT = {"Thoth": "no detection before peak; width and date trade off (width error 63%)",
           "Inanna": "7 points in 4 bands: 1 degree of freedom",
           "Mcguire": "width uncertain by 34% (limit 25%)",
           "Sasquatch": "no detection before peak (width error 70%)"}
h = pd.read_csv(os.path.join(OUT, "hst_fit.csv"))
h = h[(h.z > 1.2) & h.in_pantheon].sort_values("z")
rows = []
for r in h.itertuples():
    bands = []
    for tok in r.bands.split(";"):
        m = re.match(r"(.+?):(\d+)pt>DES-(.)@z([\d.]+)", tok)
        bands.append(f"{m.group(1).replace('NIC3.', '').replace('(NIC2)', 'n')}({m.group(2)})")
    secure = r.zerr <= 0.005
    cover = bool(r.measurable and (r.ndet >= 8) and (r.n_rise >= 1) and (r.n_fall >= 2))
    ratio = np.exp(r.q * r.delta)
    rows.append(dict(name=r.sn, z=r.z, z_err=r.zerr, redshift_source=ZSRC.get(r.sn, f"spectroscopic (quoted error {r.zerr:g})"),
                     secure_redshift=bool(secure), bands_points=" ".join(bands), n_points=int(r.npts), n_detections=int(r.ndet),
                     n_det_before_peak=int(r.n_rise), n_det_after_peak=int(r.n_fall), z_reference=round(r.zref, 3),
                     expected_ratio_b1=round(float(np.exp(r.delta)), 3), width_ratio=round(float(ratio), 3),
                     width_ratio_err=round(float(ratio * r.e_q * r.delta), 3), exponent_q=round(r.q, 3), exponent_q_err=round(r.e_q, 3),
                     measurable=bool(r.measurable), coverage_sample=bool(cover and secure), why_not_measurable=WHY_NOT.get(r.sn, "")))
t = pd.DataFrame(rows)
t.to_csv(os.path.join(NOTE, "hst_per_object.csv"), index=False)

S = json.load(open(os.path.join(OUT, "summary.json")))
H = S["step2_hst"]; R = H["restricted"]; sim = H["sim"]
slope = sim["b1"] - sim["b0"]
cal = lambda b: (b - sim["b0"]) / slope
sel = json.load(open(os.path.join(OUT, "hst_selection_sim.json")))
ded = json.load(open(os.path.join(OUT, "step1_dedilate.json")))
r1 = json.load(open(os.path.join(OUT, "step1_real.json")))
ws = json.load(open(os.path.join(OUT, "within_band_slopes_sim.json")))
m = t[t.measurable]
out = dict(
    hst_all=dict(n=int(len(m)), z_min=float(m.z.min()), z_max=float(m.z.max()), z_median=float(m.z.median()), b=H["b"], stat=H["stat"], sys=H["sys"],
                 b_raw=H["b_raw"], bootstrap=H["stat_boot"], sys_terms=H["sys_terms"]),
    hst_secure=dict(n=R["spectroscopic redshift, measurable"]["n"], z_max=R["spectroscopic redshift, measurable"]["z_max"],
                    b=R["spectroscopic redshift, measurable"]["b"], stat=R["spectroscopic redshift, measurable"]["stat"]),
    hst_secure_coverage=dict(n=R["spectroscopic redshift, >= 8 detections spanning rise and decline"]["n"],
                             z_max=R["spectroscopic redshift, >= 8 detections spanning rise and decline"]["z_max"],
                             b=R["spectroscopic redshift, >= 8 detections spanning rise and decline"]["b"],
                             stat=R["spectroscopic redshift, >= 8 detections spanning rise and decline"]["stat"],
                             sne=R["spectroscopic redshift, >= 8 detections spanning rise and decline"]["sne"]),
    hst_z_gt_1p5=dict(n=H["z_gt_1p5"]["n"], b=cal(H["z_gt_1p5"]["b"]), stat=H["z_gt_1p5"]["e"] / slope),
    des=dict(n=S["step1_ref"]["n_sn"], z_min=S["step1_ref"]["zmin"], z_max=S["step1_ref"]["zmax"], b=S["step1_ref"]["b"], stat=S["step1_ref"]["stat"],
             sys=S["step1_ref"]["sys"]),
    combined=dict(n=S["combined"]["n_sn"], b=S["combined"]["b"], stat=S["combined"]["stat"], sys=S["combined"]["sys"]),
    validation=dict(
        injected_real_des={k: v["ref_b"] for k, v in ded.items()},
        des_sim=dict(b0=S["step1_ref"]["calibration"]["c0"], b0_sd=S["step1_ref"]["calibration"]["sd0"], b1=S["step1_ref"]["calibration"]["c1"],
                     b1_sd=S["step1_ref"]["calibration"]["sd1"]),
        hst_sim=sim,
        selection={k: dict(pass_fraction=v["pass_fraction_of_detected"], b_measured=v.get("b_measured"), x1_mean=v.get("x1_fit_mean_passed"))
                   for k, v in sel.items() if k != "real_19"},
        real_x1=sel["real_19"],
        overlap_z09_12=dict(n=H["check_z09_12"]["n"], b=H["check_z09_12"]["b"], err=H["check_z09_12"]["e"]),
        within_filter_slopes=dict(real=r1["within_band_slope"]["real"], shuffled_sd=r1["within_band_slope"]["shuffled_std"],
                                  sim_b0=ws["keep_b0"], sim_b1=ws["keep_b1"])),
    not_measurable={k: v for k, v in WHY_NOT.items()})
json.dump(out, open(os.path.join(NOTE, "note_summary.json"), "w"), indent=1, default=float)
pd.set_option("display.width", 250)
print(t[["name", "z", "redshift_source", "bands_points", "n_points", "z_reference", "expected_ratio_b1", "width_ratio", "width_ratio_err", "exponent_q", "exponent_q_err", "measurable", "coverage_sample"]].to_string())
for k in ("hst_all", "hst_secure", "hst_secure_coverage", "hst_z_gt_1p5", "des", "combined"):
    v = out[k]; print(k, v["n"], round(v["b"], 3), round(v["stat"], 3), round(v.get("sys", float("nan")), 3))
