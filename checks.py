"""Consistency checks on Supplementary Fig. 36n (sheet 'Fig 36') that need no generator, except check 3
which uses the stream file matlab_randn_seed0.csv. Prints numbered observations; see README.md.
"""
import csv
import re
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
T = list(csv.DictReader(open(HERE / "fig36.csv", encoding="utf-8")))
names = ["Figure 36n raw data (col 1)", "Figure 36n raw data (col 2)", "Figure 36n raw data (col 3)"]
cols = [np.array([float(r[n]) for r in T if r[n] != ""]) for n in names]
mean_k = [float(r["mean"]) for r in T if r["mean"] != ""]
err_l = [float(r["error bar"]) for r in T if r["error bar"] != ""]
fr = [float(r["Figure S36m"]) for r in T if r["Figure S36m"] != ""]

print("1. The sheet's own summary cells equal the mean and SD of the three columns")
for k, c in enumerate(cols):
    print(f"   col {k + 1}: n={len(c)}; mean {float(c.mean())!r} vs sheet K{3 + k} {mean_k[k]!r} (diff {c.mean() - mean_k[k]:.1e}); "
          f"SD(n-1) {float(c.std(ddof=1))!r} vs sheet L{3 + k} {err_l[k]!r} (diff {c.std(ddof=1) - err_l[k]:.1e}); SD(n) {c.std():.6f}")

print("\n2. Column lengths against the cell counts the paper gives")
print("   Fig. 1f legend (Methods/legend): 'total number of cells: 821, 420, 135, 151, and 140'")
print("   Supplementary Fig. 36 caption: '1st and 2nd column data are same as Fig. 1f. For 3rd column, total 462 cells'")
print("   lengths here:", [len(c) for c in cols], "->", "equal to 821, 420, 462" if [len(c) for c in cols] == [821, 420, 462] else "DIFFERENT")

print("\n3. The three columns are consecutive stretches of one randn stream")
z = np.array([float(r["randn"]) for r in csv.DictReader(open(HERE / "matlab_randn_seed0.csv"))])
pars = [(9798, -0.197, 0.33), (10619, 0.3216, 0.62), (11039, -0.217, 0.23)]
ends = []
for k, (c, (off, a, b)) in enumerate(zip(cols, pars)):
    zz = z[off:off + len(c)]
    slope, icpt = np.polyfit(zz, c, 1)
    print(f"   col {k + 1}: draws {off + 1}-{off + len(c)} (1-based); least-squares fit value = {icpt:.6f} + {slope:.6f}*draw, "
          f"max |value - ({a} + {b}*draw)| = {np.abs(c - (a + b * zz)).max():.1e}; "
          f"mean of the draws {zz.mean():.4f}, SD {zz.std(ddof=1):.4f}")
    ends.append((off, off + len(c)))
print("   gaps between blocks:", [ends[i + 1][0] - ends[i][1] for i in range(2)], "draws; draws before column 1:", ends[0][0])

print("\n4. Significant digits stored")
ndig = []
for r in T:
    for n in names:
        s = r[n]
        if s:
            m = re.sub(r"[-.]|e.*$", "", s).lstrip("0")
            ndig.append(len(m.rstrip("0")) if "." in s else len(m))
print(f"   {len(ndig)} values; digits needed to print them: max {max(ndig)}, share with 15 or 14 = "
      f"{np.mean([d >= 14 for d in ndig]):.2f} (consistent with a 15-significant-digit export)")

print("\n5. Shape of the three columns (per-cell skewness of pixel intensities, per the Supplementary Fig. 36 caption)")
print("   The paper (Results; SI Notes 5): cells with puncta show positive skewness, cells without are 'near zero'; "
      "42% of anaerobic cells had puncta (peer-review reply).")
for k, c in enumerate(cols):
    ks = stats.kstest(c, "norm", args=(c.mean(), c.std(ddof=1)))
    sw = stats.shapiro(c)
    print(f"   col {k + 1}: sample skewness {stats.skew(c):+.3f}, excess kurtosis {stats.kurtosis(c):+.3f}, "
          f"min {c.min():.3f}, max {c.max():.3f}, share > 0: {np.mean(c > 0):.3f}; "
          f"KS vs fitted normal p={ks.pvalue:.2f}; Shapiro-Wilk p={sw.pvalue:.2f}")

print("\n6. Per-image fractions in column A ('Figure S36m')")
f10, last = np.array(fr[:-1]), fr[-1]
print(f"   {len(f10)} per-image fractions + one more value; unweighted mean of the {len(f10)} = {float(f10.mean())!r}; "
      f"last cell = {last!r}; equal: {abs(f10.mean() - last) < 1e-15}; unweighted SD(n-1) = {f10.std(ddof=1):.4f}")
print("   caption: 'Means and error bars (s.d.) ... weighed by the cell counts'; the reply to reviewers quotes 5.4 +- 3.8% for "
      "this condition; per-image cell counts are not in the file, so the weighted value cannot be recomputed.")
