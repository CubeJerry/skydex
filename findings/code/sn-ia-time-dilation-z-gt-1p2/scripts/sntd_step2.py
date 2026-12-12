"""Step 2: the exponent from the HST supernovae at z > 1.2, alone and combined with DES.
-> results/sn_time/hst_fit.csv, results/sn_time/step2.json
"""
import json
import os
import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar
from sntd_common import DATA, OUT
import sntd_hst_fit as H
import sntd_hst_sim as HS

LC = os.path.join(OUT, "des_lc.npz"); GP = os.path.join(OUT, "des_gp.csv")
PHOT = os.path.join(OUT, "hst_phot.csv")
SIG_LNW = 0.10      # intrinsic scatter of ln(width) among Type Ia supernovae, from the DES fits (Step 1)
pp = pd.read_csv(os.path.join(DATA, "pantheon", "Pantheon+SH0ES.dat"), sep=r"\s+")
P19 = set(pp[pp.zHEL > 1.2].CID.str.lower())
sne = pd.read_csv(os.path.join(OUT, "hst_sne.csv")).set_index("sn")


def flag(df):
    df = df.copy()
    df["in_pantheon"] = df.sn.str.lower().isin(P19)
    df["zerr"] = df.sn.map(sne.zerr)
    df["e_lnw"] = df.e_q * df.delta
    # "a width can be measured": at least 2 degrees of freedom, fit not at a grid edge, and the width known to better than 25%
    df["measurable"] = (df.dof >= 2) & (~df.edge.astype(bool)) & (df.e_lnw < 0.25)
    return df


def mean_b(d, sig=SIG_LNW, free=False):
    """Weighted mean of the per-supernova exponents with the intrinsic width scatter added (in exponent units)."""
    q = d.q.values; e = d.e_q.values; lev = d.delta.values

    def est(s):
        w = 1 / (e ** 2 + (s / lev) ** 2)
        b = np.sum(w * q) / np.sum(w)
        return b, 1 / np.sqrt(np.sum(w)), 0.5 * np.sum(w * (q - b) ** 2 - np.log(w)), np.sum(w * (q - b) ** 2)
    if free:
        sig = minimize_scalar(lambda s: est(s)[2], bounds=(0, 0.6), method="bounded").x
    b, eb, _, chi2 = est(sig)
    return dict(b=float(b), e=float(eb), sig=float(sig), n=len(q), chi2=float(chi2))


res = {}
df = flag(H.main(PHOT, LC, GP, os.path.join(OUT, "hst_fit.csv")))
df.to_csv(os.path.join(OUT, "hst_fit.csv"), index=False, float_format="%.5g")
hi = df[(df.z > 1.2) & ~df.sn.isin(["colfax2", "colfax3"])]
p19 = hi[hi.in_pantheon]
use = p19[p19.measurable]
res["n_pantheon_z>1.2"] = len(p19); res["n_measurable"] = len(use)
res["b_hst_19"] = mean_b(use)
res["b_hst_19_free_scatter"] = mean_b(use, free=True)
res["b_hst_19_all_fitted"] = mean_b(p19[np.isfinite(p19.e_q) & ~p19.edge.astype(bool)])
res["b_hst_specz_only"] = mean_b(use[use.zerr <= 0.005])
res["b_hst_photz_only"] = mean_b(use[use.zerr > 0.005]) if (use.zerr > 0.005).sum() > 1 else None
extra = hi[~hi.in_pantheon & hi.measurable]
res["b_hst_with_extras"] = mean_b(pd.concat([use, extra])); res["extras"] = extra.sn.tolist()
res["b_hst_z>1.5"] = mean_b(use[use.z > 1.5])
lo = df[(df.z > 0.9) & (df.z <= 1.2) & df.measurable]
res["b_hst_z0.9-1.2_check"] = mean_b(lo)
# bootstrap over the HST supernovae
rng = np.random.default_rng(5)
bs = [mean_b(use.iloc[rng.integers(0, len(use), len(use))])["b"] for _ in range(2000)]
res["b_hst_19"]["e_boot"] = float(np.std(bs))
# jackknife: largest single-object influence
jk = [mean_b(use.drop(i))["b"] for i in use.index]
res["b_hst_19"]["jackknife_range"] = [float(min(jk)), float(max(jk))]
# uncertainty from the finite DES reference sample: bootstrap the DES supernovae behind the references
bref = []
for k in range(25):
    d2 = flag(H.main(PHOT, LC, GP, None, boot=k, nmc=0))
    d2 = d2[d2.sn.isin(use.sn)].set_index("sn").loc[use.sn]
    d2["e_q"] = use.e_q.values
    bref.append(mean_b(d2.reset_index())["b"])
res["b_hst_19"]["e_reference"] = float(np.std(bref))
# variants
for name, kw in (("lever arm from pooled reference redshifts", dict(pool_lever=True)), ("tolerance 2%", dict(tol=0.02)),
                 ("tolerance 7%", dict(tol=0.07))):
    d2 = flag(H.main(PHOT, LC, GP, None, nmc=0, **kw))
    d2 = d2[d2.sn.isin(use.sn)].set_index("sn").loc[use.sn]
    d2["e_q"] = use.e_q.values
    res["variant: " + name] = mean_b(d2.reset_index())
# simulations: HST supernovae and DES references both generated with b_inj
sim = {}
for b_inj in (0.0, 1.0):
    tag = os.path.join(OUT, "sim", f"keep_b{b_inj:.0f}")
    LIBs = H.build_library(tag + ".npz", tag + "_gp.csv")
    out = []
    for seed in range(30):
        ph = HS.simulate(b_inj, seed)
        rows = []
        for sn, p in ph.groupby("sn"):
            r = H.fit_sn(p, LIBs, nmc=25, seed=seed)
            if r is not None:
                r["sn"] = sn; rows.append(r)
        d2 = flag(pd.DataFrame(rows))
        d2 = d2[d2.measurable]
        if len(d2) > 3:
            m = mean_b(d2); out.append((m["b"], m["e"], len(d2)))
    out = np.array(out)
    sim[f"b{b_inj:.0f}"] = dict(mean=float(out[:, 0].mean()), std=float(out[:, 0].std()), mean_formal=float(out[:, 1].mean()),
                                n_meas=float(out[:, 2].mean()), nreal=len(out), values=out[:, 0].tolist())
res["sim"] = sim
json.dump(res, open(os.path.join(OUT, "step2.json"), "w"), indent=1, default=float)
pd.set_option("display.width", 250)
print(hi[["sn", "z", "zerr", "in_pantheon", "q", "e_q", "delta", "e_lnw", "npts", "nbands", "dof", "ndet", "n_rise", "n_fall", "measurable"]].to_string())
print(json.dumps({k: v for k, v in res.items() if k != "sim"}, indent=1, default=float))
print({k: {a: b for a, b in v.items() if a != "values"} for k, v in sim.items()})
