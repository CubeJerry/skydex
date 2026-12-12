"""Download the small public files for Steps 2 and 3 (Pantheon+ HST photometry; Gomez et al. superluminous catalogue)."""
import json
import os
import sys
import time
import sntd_fetch as F
from sntd_common import DATA

pp = "https://raw.githubusercontent.com/PantheonPlusSH0ES/DataRelease/main/Pantheon%2B_Data/"
d = os.path.join(DATA, "pantheon")
lst = json.load(open(sys.argv[1]))           # GitHub directory listing of PS1_HST_COMBINED_TEXT_DS17
for e in lst:
    if e["size"] > 0:
        F.fetch(pp + "1_DATA/photometry/PS1_HST_COMBINED_TEXT_DS17/" + e["name"], os.path.join(d, "hst", e["name"]), max_bytes=1e5)
F.fetch(pp + "4_DISTANCES_AND_COVAR/Pantheon%2BSH0ES.dat", os.path.join(d, "Pantheon+SH0ES.dat"), max_bytes=1e6)

sl = "https://raw.githubusercontent.com/gmzsebastian/SLSNe/main/"
d = os.path.join(DATA, "slsne")
for f in ("slsne/ref_data/sne_data.txt", "slsne/ref_data/filter_reference.txt", "slsne/ref_data/use_names.txt", "README.md", "LICENSE.md"):
    F.fetch(sl + f, os.path.join(d, os.path.basename(f)), max_bytes=1e5)
names = [l.split()[0] for l in open(os.path.join(d, "sne_data.txt")).read().splitlines()[1:] if l.strip()]
for k, n in enumerate(names):
    r = F.fetch(sl + f"slsne/ref_data/supernovae/{n}/{n}.txt", os.path.join(d, "phot", n + ".txt"), max_bytes=4e5)
    if r is None:
        print("missing", n)
    time.sleep(0.05)
print("total", F.total() / 1e6, "MB")
