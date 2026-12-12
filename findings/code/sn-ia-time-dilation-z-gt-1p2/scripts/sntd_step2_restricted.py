"""Step 2, restricted sample: only supernovae with a spectroscopic redshift (host or supernova) and with
detections on both the rise and the decline.  -> results/sn_time/step2_restricted.json

Spectroscopic redshift ("secure"): quoted redshift error <= 0.005 in the Pantheon+ photometry file.  The CANDELS and
CLASH objects were checked against Riess et al. 2018 (Table 2, read through ar5iv) and Rodney et al. 2014 (Table 3):
  Primo 1.550 host spectrum; wilson 1.914 host spectrum; rutledge 1.614 +- 0.005 host grism (single line)  -> secure
  carter 1.54 +- 0.04 supernova grism spectrum; washington 1.33 +- 0.02 grism -> spectroscopic but imprecise
    (used only in the "including low-precision grism redshifts" variant)
  geta 1.70 +- 0.04 photometric; colfax 2.26 +0.02/-0.10 photometric; stone 1.80 +- 0.02 listed as spectroscopic
    in one table and photometric in another -> excluded.
The GOODS (Riess et al. 2004, 2007) and SCP (Suzuki et al. 2012) objects have quoted errors of 0.0005-0.005; their
sources were not checked individually.
Rise and decline: at least N_DET detections (S/N > 3) in the bands used, of which at least 1 before the fitted peak
(more than 3 reference days before) and at least 2 after it (more than 10 reference days after).
"""
import json
import os
import numpy as np
import pandas as pd
from sntd_common import OUT

SIG = 0.10
h = pd.read_csv(os.path.join(OUT, "hst_fit.csv"))
h = h[(h.z > 1.2) & h.in_pantheon]
S2 = json.load(open(os.path.join(OUT, "step2.json")))
c0, c1 = S2["sim"]["b0"]["mean"], S2["sim"]["b1"]["mean"]


def mean_b(d):
    w = 1 / (d.e_q ** 2 + (SIG / d.delta) ** 2)
    b = np.sum(w * d.q) / np.sum(w)
    raw = dict(b_raw=float(b), err=float(1 / np.sqrt(np.sum(w))), n=int(len(d)), chi2=float(np.sum(w * (d.q - b) ** 2)),
               sne=d.sn.tolist(), z_median=float(d.z.median()), z_max=float(d.z.max()))
    raw["b"] = float((b - c0) / (c1 - c0)); raw["stat"] = float(raw["err"] / (c1 - c0))
    rng = np.random.default_rng(3)
    bs = []
    for _ in range(2000):
        s = d.iloc[rng.integers(0, len(d), len(d))]
        ww = 1 / (s.e_q ** 2 + (SIG / s.delta) ** 2); bs.append(np.sum(ww * s.q) / np.sum(ww))
    raw["boot"] = float(np.std(bs))
    return raw


out = {}
spec = h.zerr <= 0.005
out["all_measurable (as before)"] = mean_b(h[h.measurable])
out["spectroscopic redshift, measurable"] = mean_b(h[h.measurable & spec])
for N in (6, 8, 10):
    m = h.measurable & spec & (h.ndet >= N) & (h.n_rise >= 1) & (h.n_fall >= 2)
    out[f"spectroscopic redshift, >= {N} detections spanning rise and decline"] = mean_b(h[m])
m = h.measurable & (spec | h.sn.isin(["carter", "washington"])) & (h.ndet >= 8) & (h.n_rise >= 1) & (h.n_fall >= 2)
out["including low-precision grism redshifts, >= 8 detections spanning rise and decline"] = mean_b(h[m])
m = h.measurable & (h.ndet >= 8) & (h.n_rise >= 1) & (h.n_fall >= 2)
out["any redshift, >= 8 detections spanning rise and decline"] = mean_b(h[m])
out["excluded_for_redshift"] = h[h.measurable & ~spec].sn.tolist()
out["excluded_for_no_rise_detection"] = h[h.measurable & spec & (h.n_rise < 1)].sn.tolist()
json.dump(out, open(os.path.join(OUT, "step2_restricted.json"), "w"), indent=1)
for k, v in out.items():
    if isinstance(v, dict):
        print(f"{k}: b = {v['b']:.3f} +- {v['stat']:.3f} (raw {v['b_raw']:.3f}, bootstrap {v['boot']:.3f}), n = {v['n']}, median z {v['z_median']:.2f}, max z {v['z_max']:.2f}: {', '.join(v['sne'])}")
    else:
        print(k, v)
