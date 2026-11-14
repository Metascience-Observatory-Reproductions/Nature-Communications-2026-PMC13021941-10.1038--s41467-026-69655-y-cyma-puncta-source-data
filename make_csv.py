"""Transcribe sheet 'Fig 36' of the Source Data file (41467_2026_69655_MOESM6_ESM.xlsx, Supplementary
file 6 of the paper) into fig36.csv, keeping the sheet's row numbers and every populated cell.

Put the Source Data file in sources/ first (it is not redistributed with this repository):
    python make_csv.py
Columns: sheet_row, then the cells of columns A, G, H, I, K, L, titled as in the sheet.
"""
import csv
from pathlib import Path

import openpyxl

HERE = Path(__file__).resolve().parent
ws = openpyxl.load_workbook(HERE / "sources" / "41467_2026_69655_MOESM6_ESM.xlsx", read_only=True,
                            data_only=True)["Fig 36"]
rows = list(ws.iter_rows(values_only=True))
# sheet header cells: A1 'Figure S36m', G1 'Figure 36n', G2 'raw data', K2 'mean', L2 'error bar'
cols = [("Figure S36m", 0), ("Figure 36n raw data (col 1)", 6), ("Figure 36n raw data (col 2)", 7),
        ("Figure 36n raw data (col 3)", 8), ("mean", 10), ("error bar", 11)]


def num(x):
    return "" if not isinstance(x, (int, float)) else repr(float(x))


with open(HERE / "fig36.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["sheet_row"] + [c for c, _ in cols])
    for i, r in enumerate(rows, start=1):
        if i < 3:
            continue
        w.writerow([i] + [num(r[j]) if j < len(r) else "" for _, j in cols])
print("wrote fig36.csv:", len(rows) - 2, "rows")
