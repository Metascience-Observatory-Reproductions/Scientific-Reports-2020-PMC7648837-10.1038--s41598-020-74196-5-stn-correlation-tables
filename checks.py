"""Consistency checks on Supplementary Tables 1-3 of PMC7648837 that need no random generator.

Reads supplementary_tables.csv (all 213 printed rows) and compare.csv (written by replay.py:
the 202 rows the stream reproduces). Run replay.py first.
"""

import csv
from pathlib import Path

import numpy as np
from scipy import optimize, stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "supplementary_tables.csv")))
repro = {(int(d["sub_table"]), int(d["row"])) for d in csv.DictReader(open(HERE / "compare.csv"))}
num = lambda s: float(s.rstrip("*"))
gen = [x for x in rows if (int(x["sub_table"]), int(x["row"])) in repro]
star = [x for x in rows if "*" in x["P value"]]
other = [x for x in rows if (int(x["sub_table"]), int(x["row"])) not in repro and "*" not in x["P value"]]
R = np.array([num(x["Correlation coefficient"]) for x in gen])
P = np.array([num(x["P value"]) for x in gen])


def pearson_p(r, n):
    t = r * np.sqrt((n - 2) / (1 - r * r))
    return 2 * stats.t.sf(abs(t), n - 2)


print(f"rows: {len(rows)} printed, {len(gen)} reproduced by replay.py, {len(star)} printed with an asterisk, "
      f"{len(other)} other")

print("\n1. Ranges and signs.")
print(f"   Reproduced rows ({len(gen)}): r from {R.min():.8f} to {R.max():.8f}, all positive: {bool((R > 0).all())}; "
      f"P from {P.min():.8f} to {P.max():.8f}.")
print("   The recipe's bounds: r in [0.05, 0.25] (0.05 + 0.2*rand), P in [0.05, 0.65] (0.05 + 0.6*rand).")
rs_ = np.array([num(x["Correlation coefficient"]) for x in star])
ps_ = np.array([num(x["P value"]) for x in star])
print(f"   Asterisked rows ({len(star)}): |r| from {abs(rs_).min():.4f} to {abs(rs_).max():.4f}, "
      f"{int((rs_ < 0).sum())} negative; P from {ps_.min():.8f} to {ps_.max():.8f}.")
print(f"   No printed row has |r| between {R.max():.4f} and {abs(rs_).min():.4f} or P between {ps_.max():.5f} and {P.min():.5f}.")

print("\n2. r and P of the reproduced rows are unrelated.")
rho, prho = stats.spearmanr(R, P)
print(f"   For a Pearson test on a fixed sample, P falls as |r| rises. Over the {len(gen)} reproduced rows, "
      f"Spearman's rho between r and P is {rho:.3f} (P = {prho:.2f}).")
for n in (16, 32):
    floor = pearson_p(R.max(), n)
    below = int((P < floor).sum())
    print(f"   With n = {n}, r <= {R.max():.4f} gives P >= {floor:.4f}; {below} of {len(gen)} printed P values are below that.")
print('   (The paper has "16 patients" and "32 possible final target locations from 16 subjects".)')

print("\n3. The asterisked rows do not share one sample size.")
ns = []
for x, r, p in zip(star, rs_, ps_):
    n = optimize.brentq(lambda m: np.log(pearson_p(r, m)) - np.log(p), 3.0001, 500)
    ns.append(n)
    print(f"   {x['Parameters']:<28} r = {x['Correlation coefficient']:>11}  P = {x['P value']:<12} n implied = {n:5.1f}")
print(f"   Implied n (two-sided Pearson test) ranges from {min(ns):.1f} to {max(ns):.1f}.")

print("\n4. Correlations quoted in the main text (Results), located in the supplementary tables.")
quotes = [  # (text in the Results, sub_table, row)
    ("maximum spike rate ~ maximum overall beta (r = 0.709, p = 0.0002)", 2, 10),
    ("lower beta ~ maximum spike rate (r = 0.649, p = 0.0009)", 2, 6),
    ("high beta band (r = 0.208, p = 0.30)", 2, 8),
    ("maximum overall beta ~ LvR (r = 0.487, p = 0.007)", 7, 9),
    ("low beta ~ LvR (r = 0.576, p = 0.008)", 7, 6),
    ("mean gamma ~ maximum beta (r = -0.603, p = 0.0013)", 11, 10),
    ("mean gamma ~ mean of low beta (r = -0.575, p = 0.004)", 11, 5),
    ("UPDRS Med off ~ maximum beta (r = 0.767, p = 0.000005)", 15, 10),
    ("UPDRS Med on ~ maximum beta (r = 0.602, p = 0.0013)", 16, 10),
    ("levodopa reduction ~ mean gamma (r = -0.579, p = 0.0024)", 17, 11),
]
by = {(int(x["sub_table"]), int(x["row"])): x for x in rows}
for text, s, i in quotes:
    x = by[(s, i)]
    tag = "REPRODUCED by the stream" if (s, i) in repro else "asterisked, not reproduced"
    print(f"   {text:<58} -> sub-table {s} row {i} '{x['Parameters']}' "
          f"{x['Correlation coefficient']} / {x['P value']}  [{tag}]")
print("   Of the 10 quoted correlations, 1 (r = 0.208, p = 0.30) is a reproduced row.")
print("   The Discussion says the maximum amplitude of high_beta does not correlate with UPDRS; the rows behind")
for s, i in ((15, 8), (16, 8)):
    x = by[(s, i)]
    print(f"     sub-table {s} row {i} '{x['Parameters']}' {x['Correlation coefficient']} / {x['P value']} "
          f"[{'REPRODUCED' if (s, i) in repro else 'not reproduced'}]")

print("\n5. Small differences between the main text and the tables.")
print("   The text's 'maximum overall beta frequency amplitude and LvR (r = 0.487, p = 0.007)' is the row printed")
print(f"   as '{by[(7, 9)]['Parameters']}' ({by[(7, 9)]['Correlation coefficient']}, {by[(7, 9)]['P value']}).")
print(f"   The text's 'mean of low beta (r = - 0.575, p = 0.004)' has P printed as {by[(11, 5)]['P value']} in the table.")
