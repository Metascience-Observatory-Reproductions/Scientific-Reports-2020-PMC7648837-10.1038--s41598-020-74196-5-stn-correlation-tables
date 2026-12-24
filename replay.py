"""Regenerate the non-significant rows of Supplementary Tables 1-3 of PMC7648837 from MATLAB's
default random stream, and compare every cell with the published supplementary PDF.

Paper: Koirala N. et al., "Mapping of subthalamic nucleus using microelectrode recordings during
deep brain stimulation", Scientific Reports 10, 19241 (2020). https://doi.org/10.1038/s41598-020-74196-5

MATLAB's `rand` in a fresh session (or after `rng('default')`) is the Mersenne Twister seeded
with 5489, and each double is built from two 32-bit outputs exactly as NumPy's legacy
`RandomState.random_sample` builds it. So `np.random.RandomState(5489).random_sample()` gives
the same doubles as MATLAB's `rand`. `replay.m` is the MATLAB / GNU Octave version.

Input:  supplementary_tables.csv  (all 213 rows of the supplementary PDF, as printed)
Output: compare.csv               (published, generated and diff for every reproduced cell)
Run:    python replay.py          (needs only numpy; exits non-zero if any cell fails)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def sci(d):
    return "0" if d == 0 else f"{d:.2e}"


# --- the generating recipe ------------------------------------------------------------------
rs = np.random.RandomState(5489)             # MATLAB: rng('default'), or a fresh session
r = 0.05 + 0.2 * rs.random_sample(204)       # MATLAB: r = 0.05 + 0.2*rand(204,1)  'Correlation coefficient'
p = 0.05 + 0.6 * rs.random_sample(204)       # MATLAB: p = 0.05 + 0.6*rand(204,1)  'P value'

# Sub-tables (numbered 1-20 in the order they are printed) in the order they take values,
# with the printed rows (1-based) that are filled. The rows left out are the asterisked ones.
ORDER = [
    (1, range(1, 13)),                        # Table 1, "Vs Mean_SR"
    (2, [1, 2, 3, 4, 5, 7, 8, 9, 11, 12]),    # Table 1, "Vs Max_SR"
    (4, range(1, 13)),                        # Table 1, "Vs ISI"
    (5, range(1, 13)),                        # Table 1, "Vs BI"
    (7, [1, 2, 3, 4, 5, 7, 8, 10, 11, 12]),   # Table 1, "Vs LvR"
    (3, range(1, 13)),                        # Table 1, "Vs Mean_RMS"
    (6, range(1, 13)),                        # Table 1, "Vs Max_RMS"
    (12, range(1, 11)),                       # Table 2, "Vs Max_Gamma"
    (11, [1, 2, 3, 4, 6, 7, 8, 9]),           # Table 2, "Vs Mean_Gamma"
    (10, range(1, 13)),                       # Table 2, "Vs Max_Beta" and "Vs Mean_Beta"
    (9, range(1, 11)),                        # Table 2, "Vs Mean_low"
    (8, range(1, 11)),                        # Table 2, "Vs Max_low"
    (13, range(1, 11)),                       # Table 2, "Vs Mean_alpha"
    (14, range(1, 11)),                       # Table 2, "Vs Max_alpha"
    (15, [1, 2, 3, 4, 5, 7, 8, 9, 11, 12]),   # Table 3, "Vs Med_OFF"
    (16, [1, 2, 3, 4, 5, 7, 8, 9, 11, 12]),   # Table 3, "Vs Med_ON"
    (17, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12]),  # Table 3, "Vs LDOPA"
    (18, range(1, 8)),                        # Table 3, spike parameters "Vs LDOPA"
    (19, range(1, 8)),                        # Table 3, spike parameters "Vs Med_ON"
    (20, range(1, 8)),                        # Table 3, spike parameters "Vs Med_OFF"
]

# --- compare with the published tables -------------------------------------------------------
pub = {(int(x["sub_table"]), int(x["row"])): x for x in csv.DictReader(open(HERE / "supplementary_tables.csv"))}


def same(printed, g):
    """The PDF prints 8 decimals with trailing zeros dropped (0.1593763 = 0.15937630)."""
    return f"{g:.8f}".rstrip("0") == printed.rstrip("0")


out, n_ok, n = [], 0, 0
k = 0
for sub, rows in ORDER:
    for row in rows:
        x = pub[(sub, row)]
        rec = {"page": x["page"], "table": x["table"], "sub_table": sub, "row": row,
               "Parameters": x["Parameters"], "draw_r": k + 1, "draw_p": 204 + k + 1}   # MATLAB 1-based draw numbers
        for col, g in (("Correlation coefficient", r[k]), ("P value", p[k])):
            printed = x[col]
            ok = same(printed, g)
            n_ok += ok
            n += 1
            key = "correlation_coefficient" if col.startswith("Corr") else "p_value"
            rec[f"{key}_published"] = printed
            rec[f"{key}_generated"] = repr(float(g))
            rec[f"{key}_diff"] = sci(float(printed.rstrip("*")) - float(g))
            if not ok:
                print(f"MISMATCH sub-table {sub} row {row} {col}: printed {printed}, generated {g:.8f}")
        out.append(rec)
        k += 1

out.sort(key=lambda d: (d["sub_table"], d["row"]))
with open(HERE / "compare.csv", "w", newline="") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

starred = [x for x in pub.values() if "*" in x["P value"]]
print("Supplementary Tables 1-3 (41598_2020_74196_MOESM1_ESM.pdf): 213 rows in 20 sub-tables")
print(f"rows filled from the stream: {k} (MATLAB draws 1-{k} for r, {205}-{204 + k} for p)")
print(f"rows not filled (printed with an asterisk): {len(starred)}")
print(f"largest |published - generated|: {max(abs(float(d[c + '_diff'])) for d in out for c in ('correlation_coefficient', 'p_value')):.2e}")
print(f"{n_ok} of {n} published values (r and P of {k} rows) reproduced exactly to 8 decimals (the PDF drops trailing zeros).")
sys.exit(0 if n_ok == n else 1)
