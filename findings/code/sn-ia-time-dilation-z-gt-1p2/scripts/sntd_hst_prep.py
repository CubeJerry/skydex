"""Parse the Pantheon+ HST supernova photometry (SNANA text files) into one table, with filter mean wavelengths.
-> results/sn_time/hst_phot.csv, results/sn_time/hst_sne.csv
"""
import glob
import os
import re
import numpy as np
import pandas as pd
import sntd_fetch as F
from sntd_common import DATA, OUT

d = os.path.join(DATA, "pantheon")
BASE = "https://raw.githubusercontent.com/PantheonPlusSH0ES/DataRelease/main/Pantheon%2B_Data/2_CALIBRATION/filters/"
# letter -> (filter name, throughput file), from kcor_PS1_HST_ADAMRECAL.input
MAP = {}
path = None
for line in open(os.path.join(d, "kcor_PS1_HST_ADAMRECAL.input")):
    if line.startswith("FILTPATH:"):
        path = line.split()[1].split("/")[-1]
    if line.startswith("FILTER:"):
        p = line.split()
        name, letter = p[1].rsplit("/", 1)
        MAP[letter] = (name if len(name) > 1 else p[2].replace(".dat", ""), path + "/" + p[2])
MAP = {k: (re.sub(r"-[A-Z]$", "", v[0]), v[1]) for k, v in MAP.items()}

rows, sne = [], []
for f in sorted(glob.glob(os.path.join(d, "hst", "*.[dD][aA][tT]"))):
    txt = open(f).read()
    name = re.search(r"SNID:\s*(\S+)", txt).group(1)
    z = float(re.search(r"REDSHIFT_HELIO:\s*([\d.]+)", txt).group(1))
    ze = re.search(r"REDSHIFT_HELIO:\s*[\d.]+\s*\+-\s*([\d.]+)", txt)
    pk = re.search(r"SEARCH_PEAKMJD:\s*([\d.]+)", txt)
    n = 0
    for line in txt.splitlines():
        if line.startswith("OBS:"):
            p = line.split()
            rows.append(dict(sn=name, mjd=float(p[1]), flt=p[2], flux=float(p[4]), err=float(p[5])))
            n += 1
    sne.append(dict(sn=name, z=z, zerr=float(ze.group(1)) if ze else np.nan, search_pkmjd=float(pk.group(1)) if pk else np.nan,
                    nobs=n, file=os.path.basename(f)))
ph = pd.DataFrame(rows); sn = pd.DataFrame(sne)
used = sorted(ph.flt.unique())
lam = {}
for L in used:
    name, fp = MAP[L]
    out = os.path.join(d, "filters", fp.replace("/", "__"))
    F.fetch(BASE + fp, out, max_bytes=4e5)
    a = np.loadtxt(out, comments="#", usecols=(0, 1))
    a = a[np.argsort(a[:, 0])]
    lam[L] = np.trapezoid(a[:, 0] * a[:, 1], a[:, 0]) / np.trapezoid(a[:, 1], a[:, 0])
ph["filter"] = [MAP[L][0] for L in ph.flt]
ph["lam_obs"] = [lam[L] for L in ph.flt]
ph = ph.merge(sn[["sn", "z"]], on="sn")
ph.to_csv(os.path.join(OUT, "hst_phot.csv"), index=False, float_format="%.6g")
sn.to_csv(os.path.join(OUT, "hst_sne.csv"), index=False)
print({L: (MAP[L][0], round(lam[L])) for L in used})
print(len(sn), "supernovae;", (sn.z > 1.2).sum(), "at z > 1.2; total", F.total() / 1e6, "MB")
