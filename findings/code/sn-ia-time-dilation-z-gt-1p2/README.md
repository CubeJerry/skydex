# Supporting files: sn-ia-time-dilation-z-gt-1p2

Everything here was produced from public data (Pantheon+ and DES-SN5YR GitHub releases, retrieved 2026-12-11).

| File | What it is |
|---|---|
| `recompute.py` | Recomputes the exponents, the systematic sum, the combination and the plotted points from the tables (standard library only). It does not refit light curves. |
| `hst_per_object.csv` | One row per Pantheon+ HST supernova at z > 1.2 (19 rows; `measurable` marks the 15 used). Columns are explained in `note_archive_README.txt`. |
| `note_summary.json` | Stored numbers of the full analysis. |
| `des_width_persn.csv` | DES supernovae behind the binned points of the plot: `lnw` is ln(width relative to z = 0), `e` its error, `nband` the number of bands. |
| `known_check_log.csv` | Literature check with status per source. |
| `research_note.pdf` | Two-page research note (draft of 2026-12-11). |
| `note_archive_README.txt` | README of the note's supporting archive: public inputs, run order, seeds. |
| `scripts/` | The analysis scripts of that archive. |

Differences from the note's supporting archive: the figure PNG is not repeated (it is in the PDF); the tables sit in this folder instead of `tables/`; in two scripts a comment was shortened and the code left unchanged (`scripts/sntd_common.py`: one comment shortened; code unchanged; `scripts/sntd_ref.py`: docstring shortened (comparison with another analysis removed); code unchanged).

The analysis code was written and run with an AI coding assistant under the author's direction.
