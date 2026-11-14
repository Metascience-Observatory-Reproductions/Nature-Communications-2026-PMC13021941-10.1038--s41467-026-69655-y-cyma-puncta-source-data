"""Look for other columns of the Source Data workbook that lie on the same streams.

Every run of 10 or more numeric cells in a column of every sheet (41467_2026_69655_MOESM6_ESM.xlsx, 29
sheets; put the file in sources/), read top to bottom and bottom to top, is tested for an affine
image (a + b*draw, any a and b) of any 10 consecutive draws of
  - MATLAB rng(0); randn   (first 16,000 values, matlab_randn_seed0.csv), and
  - MATLAB rng(0); rand    (= MT19937 seed 5489, first 16,000 values).
A window matches when the first 10 values fit to 1e-6 of their range. Output: screen/scan_columns.txt.
"""
import csv
from pathlib import Path

import numpy as np
import openpyxl

HERE = Path(__file__).resolve().parent
K = 10
zn = np.array([float(r["randn"]) for r in csv.DictReader(open(HERE / "matlab_randn_seed0.csv"))])
zu = np.random.RandomState(5489).random_sample(16000)


def windows(v, z):
    W = np.lib.stride_tricks.sliding_window_view(z, K)
    vd = v[:K] - v[0]
    if np.ptp(v[:K]) == 0:
        return []
    zd = W - W[:, :1]
    with np.errstate(all="ignore"):
        b = (vd[1:][None, :] * zd[:, 1:]).sum(1) / (zd[:, 1:] ** 2).sum(1)
        res = np.abs(vd[1:][None, :] - b[:, None] * zd[:, 1:]).max(1)
    return np.nonzero(res < np.ptp(v[:K]) * 1e-6)[0].tolist()


wb = openpyxl.load_workbook(HERE / "sources" / "41467_2026_69655_MOESM6_ESM.xlsx", read_only=True, data_only=True)
lines, tested, hits = [], 0, 0
for ws in wb:
    rows = list(ws.iter_rows(values_only=True))
    for j in range(max(len(r) for r in rows)):
        run, runs = [], []
        for r in rows:
            x = r[j] if j < len(r) else None
            if isinstance(x, (int, float)) and not isinstance(x, bool):
                run.append(float(x))
            else:
                if len(run) >= K:
                    runs.append(run)
                run = []
        if len(run) >= K:
            runs.append(run)
        for run in runs:
            v = np.array(run)
            for name, z in (("matlab randn seed 0", zn), ("matlab rand seed 0 (MT19937 5489)", zu)):
                for way, vv in (("down", v), ("up", v[::-1])):
                    tested += 1
                    h = windows(vv, z)
                    if h:
                        hits += 1
                        lines.append(f"HIT  sheet '{ws.title}' column {openpyxl.utils.get_column_letter(j + 1)} "
                                     f"({len(run)} values, read {way}): {name}, 0-based start {h[:3]}")
lines.append(f"tested {tested} (column run x generator x direction) combinations; {hits} windows matched")
(HERE / "screen").mkdir(exist_ok=True)
(HERE / "screen" / "scan_columns.txt").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
