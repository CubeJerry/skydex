"""Archival raw-data fetch blueprint for candidates/spherex_w5_cepheus_ob3_ice_protostars/.

Documents the exact public NASA/IRSA TAP, IRSA SPLICES, and Harvard CfA VizieR endpoints
used to build catalog.csv, neowise_visits.csv, and spherex_l2_photometry.csv directly from
raw public archives (zero credentials required).
"""
from __future__ import annotations

import json
import urllib.parse
import urllib.request

IRSA_TAP = "https://irsa.ipac.caltech.edu/TAP/sync"
VIZIER_CFA = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"

TARGETS = [
    ("j230958", "WISEA J230958.16+623211.5", 347.4923451, 62.5365297),
    ("j230512", "WISEA J230512.58+615241.5", 346.3024301, 61.8781969),
    ("ctrl_j230958_1", "WISEA J230947.12+623257.8", 347.4463487, 62.5494058),
    ("ctrl_j230958_2", "WISEA J231018.04+623144.5", 347.5751799, 62.5290328),
    ("ctrl_j230512_1", "WISEA J230443.93+614919.4", 346.1830446, 61.8220591),
    ("ctrl_j230512_2", "WISEA J230515.04+615729.3", 346.3126872, 61.9581529),
]


def query_irsa_tap(adql: str) -> str:
    data = urllib.parse.urlencode({"QUERY": adql, "FORMAT": "csv"}).encode("utf-8")
    req = urllib.request.Request(IRSA_TAP, data=data, method="POST")
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read().decode("utf-8")


def show_archive_queries() -> None:
    print("# Exact NASA/IRSA archival TAP queries used to generate the bundled tables:")
    for slug, desig, ra, dec in TARGETS[:2]:
        print(f"\n## {desig} ({slug})")
        print("-- 1. AllWISE + CatWISE2020 + IRSA SPLICES check:")
        print(f"SELECT * FROM allwise_p3as_psd WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{dec},0.0017))=1")
        print(f"SELECT * FROM catwise_2020 WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{dec},0.007))=1")
        print(f"SELECT * FROM spherex_splices_v1 WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{dec},0.0017))=1")
        print("-- 2. NEOWISE-R single-exposure photometry:")
        print(f"SELECT ra,dec,mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,qual_frame,qi_fact,saa_sep,moon_masked,cc_flags,ph_qual,nb,na FROM neowiser_p1bs_psd WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{dec},0.00084))=1")
        print("-- 3. NASA SPHEREx DR1 Level-2 spectral-image cutout manifest (spherex.obscore):")
        print(f"SELECT obs_id, energy_bounds_lower, energy_bounds_upper, t_min, access_url FROM spherex.obscore WHERE CONTAINS(POINT('ICRS',{ra},{dec}),s_region)=1 AND dataproduct_type='image'")


if __name__ == "__main__":
    show_archive_queries()
