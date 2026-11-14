"""Regenerate the 'raw data' columns of Supplementary Fig. 36n in the Source Data file of Park et al.
(2026), Nat. Commun. 17, 2855, "Spatiotemporal organization of membrane protein controls bacterial
extracellular electron transfer" (https://doi.org/10.1038/s41467-026-69655-y), and compare every cell.

The three columns hold 821, 420 and 462 values. Each is a constant plus a constant times a standard-normal
draw from MATLAB's default generator, taken one after another from one stream:

    rng(0)                                  % Mersenne Twister, seed 0 (MATLAB maps it to 5489)
    z  = randn(11501, 1);                   % draws 1-9798 are not used by these columns
    c1 = -0.197  + 0.33 * z(9799:10619);    % 821 values   (sheet column G)
    c2 =  0.3216 + 0.62 * z(10620:11039);   % 420 values   (sheet column H)
    c3 = -0.217  + 0.23 * z(11040:11501);   % 462 values   (sheet column I)

MATLAB's `randn` is a ziggurat transform of the Mersenne Twister stream and has no NumPy equivalent, so
its values are read from matlab_randn_seed0.csv: the first 16,000 values of `rng(0); randn(16000,1)`,
exported from MATLAB R2026b. replay.m calls `randn` itself when run in MATLAB.

The sheet stores 15 significant digits. A cell counts as reproduced when published and generated values
agree to within 0.6 of one unit in the 15th significant digit (the largest deviation seen is 0.56; it is
the floating-point error of `a + b*z` where the result is small). Writes compare.csv (published, exact
generated value, diff = published - generated); exits non-zero unless every cell is reproduced.
"""
import csv
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# column of fig36.csv -> (0-based stream position of its first value, a, b, n)
BLOCKS = {
    "Figure 36n raw data (col 1)": (9798, -0.197, 0.33, 821),
    "Figure 36n raw data (col 2)": (10619, 0.3216, 0.62, 420),
    "Figure 36n raw data (col 3)": (11039, -0.217, 0.23, 462),
}
TOL_UNITS = 0.6   # in units of the 15th significant digit of the published value


def unit15(x):
    """One unit in the 15th significant digit of x."""
    return 10.0 ** (math.floor(math.log10(abs(x))) - 14)


def main():
    z = np.array([float(r["randn"]) for r in csv.DictReader(open(HERE / "matlab_randn_seed0.csv"))])
    table = list(csv.DictReader(open(HERE / "fig36.csv", encoding="utf-8")))
    out = [{"sheet_row": r["sheet_row"]} for r in table]
    ok = n = exact15 = 0
    worst = 0.0
    for name, (off, a, b, cnt) in BLOCKS.items():
        gen = a + b * z[off:off + cnt]
        k = 0
        for i, r in enumerate(table):
            pub = r[name]
            tag = "Figure 36n " + name.split("(")[1].rstrip(")")
            if pub == "":
                out[i].update({f"{tag}_published": "", f"{tag}_generated": "", f"{tag}_diff": ""})
                continue
            p, g = float(pub), float(gen[k])
            k += 1
            d = p - g
            units = abs(d) / unit15(p)
            worst = max(worst, units)
            n += 1
            ok += units <= TOL_UNITS
            exact15 += float(f"{g:.15g}") == p
            out[i].update({f"{tag}_published": pub, f"{tag}_generated": repr(g),
                           f"{tag}_diff": "0" if d == 0 else f"{d:.2e}"})
        assert k == cnt, (name, k, cnt)
        print(f"{name}: {cnt} values, stream positions {off + 1}-{off + cnt} (1-based)")
    with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(out[0]))
        w.writeheader()
        w.writerows(out)
    print(f"\n{exact15} of {n} equal to the generated value rounded to 15 significant digits; "
          f"largest deviation {worst:.2f} units of the 15th digit")
    print(f"{ok} of {n} cells reproduced at the printed (15-digit) precision "
          f"(columns 'Figure 36n raw data', sheet rows 3-464).")
    sys.exit(0 if ok == n else 1)


main()
