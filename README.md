# Reproducing data in "Spatiotemporal organization of membrane protein controls bacterial extracellular electron transfer" with a random number generator

**Summary**

- 1,703 cells in the Source Data file (sheet `Fig 36`, columns G, H and I, labelled "raw data" under "Figure 36n") are reproduced by `a + b * randn` from MATLAB's default generator, `rng(0)`.
- The three columns (821, 420 and 462 values) are consecutive stretches of one `randn` stream: draws 9,799 to 11,501, with no gap between them.
- The paper does not say these values were simulated. The Supplementary Fig. 36 caption describes the plot as "Skewness corresponding to three conditions in (n)", measured per cell on microscope images.
- The sheet's own "mean" and "error bar" cells equal the mean and SD of the three columns, and the column lengths equal the paper's cell counts (821, 420, 462).

## Paper

Youngchan Park, Tianlei Yan, Zhiheng Zhao, Bing Fu, Muwen Yang, Farshid Salimijazi, Buz Barstow, Peng Chen. "Spatiotemporal organization of membrane protein controls bacterial extracellular electron transfer". *Nature Communications* 17, 2855 (2026). DOI: [10.1038/s41467-026-69655-y](https://doi.org/10.1038/s41467-026-69655-y). Europe PMC: [PMC13021941](https://europepmc.org/article/PMC/PMC13021941).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table or Dataset

The values are in Supplementary file 6 (Source Data, `41467_2026_69655_MOESM6_ESM.xlsx`), sheet `Fig 36`: `Figure S36m` (column A), `Figure 36n` / `raw data` (columns G, H, I, 821, 420 and 462 values) and `mean` / `error bar` (columns K, L). The paper's Results say: "when anaerobically grown cells that contain CymA puncta were re-introduced to aerobic growth, the CymA puncta dissipated, and CymA became uniformly distributed across the cell envelope (Supplementary Fig. 36)."

The Supplementary Information (Supplementary Fig. 36 caption; not in the article XML) says: "m, Fraction of cells showing CymAPmC puncta ... 1st and 2nd column data are same as Fig. 1f. For 3rd column, total 462 cells in different 10 images were counted. ... m, Skewness corresponding to three conditions in (n). Means (open circle) and error bars (s.d.)." Its Supplementary Notes 5 define the quantity: "we used the skewness of fluorescence pixel intensity distribution among all the image pixels of each cell." The Fig. 1f legend gives the cell counts: "total number of cells: 821, 420, 135, 151, and 140; for columns 1–5, respectively". Data availability: "The source data underlying Figs. 1, 2, 4, 5, and Supplementary Figs. 2, 3, 4, 7, 9, 10, 13, 14, 15, 16, 17, 18, 19, 20, 22, 23, 26, 27, 28, 29, 31, 32, 34, and 36 are provided in a Source Data file." The only software sentence in the Methods is "We used custom-written MATLAB code to analyze the tracking movies"; the Code availability statement says "MATLAB codes for data analysis are included in Supplementary Code 1".

I found no mention of simulated, random, synthetic, illustrative or example values for these columns in the article XML or the Supplementary Information. The peer-review file mentions simulations only where a reviewer suggests them for diffusion modes, unrelated to Supplementary Fig. 36.

## Finding

```matlab
rng(0);                                   % MATLAB default Mersenne Twister, seed 0
z  = randn(11501, 1);                     % draws 1-9798 are not used by these columns
c1 = -0.197  + 0.33 * z(9799:10619);      % 821 values   sheet column G
c2 =  0.3216 + 0.62 * z(10620:11039);     % 420 values   sheet column H
c3 = -0.217  + 0.23 * z(11040:11501);     % 462 values   sheet column I
```

- **Distribution.** Each column is a normal distribution with its own centre and spread: (-0.197, 0.33), (0.3216, 0.62), (-0.217, 0.23). These are the roundest values that reproduce every cell; the least-squares fits to the published cells give the same numbers to six decimals (`checks.py`, 3).
- **Stream.** The blocks follow each other in the order G, H, I. The 9,798 draws before column G are not found in any other column of the workbook (`screen/scan_columns.txt`).
- **Precision.** The sheet stores 15 significant digits. 1,653 of the 1,703 cells equal the generated value rounded to 15 digits; the other 50 differ by at most 0.56 of one unit in the 15th digit. `replay.py` counts a cell as reproduced within 0.6 of that unit.
- **Derived columns.** None: the values are the direct output of the recipe. The sheet's `mean` and `error bar` cells are summaries of the columns (`checks.py`, 1).
- The paper does not say the values were simulated or drawn at random.

Run `python replay.py` (NumPy plus `matlab_randn_seed0.csv`) or `octave --no-gui --quiet replay.m`. Both end with:

```
1703 of 1703 cells reproduced at the printed (15-digit) precision (columns 'Figure 36n raw data', sheet rows 3-464).
```

## Published vs generated values

<table>
<tr><th rowspan="2">sheet row (col 1 / 2 / 3)</th><th colspan="2">Figure 36n raw data, col 1 (G)</th><th colspan="2">col 2 (H)</th><th colspan="2">col 3 (I)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>3</td><td>-0.0355488928574751</td><td>-0.0355488928574751</td><td>-1.38674454879391</td><td>-1.38674454879391</td><td>-0.456138445018842</td><td>-0.456138445018842</td></tr>
<tr><td>4</td><td>-0.311572422674961</td><td>-0.311572422674961</td><td>-0.0892760763769673</td><td>-0.0892760763769673</td><td>-0.379931531936815</td><td>-0.379931531936815</td></tr>
<tr><td>5</td><td>-0.0877164021094371</td><td>-0.0877164021094371</td><td>0.720833691049247</td><td>0.720833691049247</td><td>-0.244413374674402</td><td>-0.244413374674401</td></tr>
<tr><td>6</td><td>-0.47806747908719</td><td>-0.47806747908719</td><td>0.901754433247125</td><td>0.901754433247125</td><td>0.281967463915824</td><td>0.281967463915824</td></tr>
<tr><td>7</td><td>-0.398514113848864</td><td>-0.398514113848864</td><td>-0.562813049775529</td><td>-0.562813049775529</td><td>-0.303625072047278</td><td>-0.303625072047278</td></tr>
<tr><td colspan="7">…</td></tr>
<tr><td>822 / 421 / 463</td><td>0.260241875163245</td><td>0.260241875163245</td><td>0.151603161573395</td><td>0.151603161573395</td><td>-0.353134424562573</td><td>-0.353134424562573</td></tr>
<tr><td>823 / 422 / 464</td><td>0.00269219309085367</td><td>0.00269219309085367</td><td>0.0876770073941483</td><td>0.0876770073941483</td><td>-0.0729154446452899</td><td>-0.0729154446452899</td></tr>
</table>

Generated values are shown to 15 significant digits. In sheet row 5 of column 3, published and generated differ in the last digit (...402 vs ...401): this is one of the 50 cells within 0.56 of a unit of the 15th digit. All 1,703 pairs are in `compare.csv`.

## Supporting observations

Run `python checks.py` (output reproduced in part here).

1. **The sheet's summaries are those of these columns.** `mean` (K3:K5) = -0.17940, 0.29121, -0.22002 and `error bar` (L3:L5) = 0.31405, 0.58500, 0.21920 equal the mean and sample SD (n-1) of the three columns, to 1e-15.
2. **Counts agree with the paper.** The column lengths 821 and 420 equal the first two cell counts of the Fig. 1f legend, and 462 equals the "total 462 cells" in the Supplementary Fig. 36 caption.
3. **Consecutive draws.** Columns start at draws 9,799, 10,620 and 11,040 and end at 10,619, 11,039 and 11,501: gaps of 0 draws.
4. **Shape.** The columns are close to normal: sample skewness +0.033, -0.105, +0.057; Shapiro-Wilk p = 0.97, 0.81, 0.17. The paper says cells with puncta show positive skewness and cells without are "near zero", and the peer-review file's reply (Reply 2-2) gives 42 ± 14% of anaerobic cells with puncta; column 2 (the anaerobic condition) has mean +0.29, but the column's own sample skewness is -0.105. I could not establish what shape real per-cell skewness values would have.
5. **Per-image fractions (column A).** The last cell, 0.06657017158457457, is the unweighted mean of the ten per-image fractions above it. The caption says means are "weighed by the cell counts" and the reply to reviewers quotes 5.4 ± 3.8% for this condition; the per-image cell counts are not in the file, so the weighted value cannot be recomputed.

## Not explained

- **Draws 1 to 9,798.** The stream is used from draw 9,799. No other column of the workbook matches any window of this stream or of `rng(0); rand` (`scan_columns.py`, 632 column-run, generator and direction combinations tested). Something drew 9,798 values before the three columns, or the program started later in a longer session.
- **The constants.** (-0.197, 0.33), (0.3216, 0.62) and (-0.217, 0.23) are not stated anywhere. They are close to, but not equal to, the columns' sample means and SDs (-0.179/0.314, 0.291/0.585, -0.220/0.219), as expected when a sample is drawn from a distribution with these parameters.
- **Why the values are in the file.** Column A (per-image fractions) and the sheets for other figures do not match any generator. How these three columns came to hold normal draws is not explained by the paper or its Supplementary Code. The code's `yp_skewness_cal.m` computes skewness from pixel intensities with `skewness()`; no file in Supplementary Code 1 seeds `rng` or generates values like these.
- **Fractions.** The 5.4 ± 3.8% in the reply to reviewers is not recomputed (see 5 above).

## Open checks

- The raw imaging data are "available upon request", so per-cell skewness cannot be recomputed here.
- `matlab_randn_seed0.csv` was exported from MATLAB R2026b by the screening tool; MATLAB itself was not available for this write-up, so `replay.m` has been run only under Octave (with the CSV). A MATLAB user can run `replay.m` unchanged: it compares `randn` with the CSV and then reproduces every cell.
- Whether the plotted Supplementary Fig. 36n uses these cells was not checked against the figure image.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- Stream positions are 1-based here (the screen's 0-based offsets are 9798, 10619 and 11039). `rng(0)` seeds MATLAB's Mersenne Twister with 5489; `randn` is a ziggurat transform of its 32-bit words and has no NumPy or Octave equivalent, so the stream is stored in `matlab_randn_seed0.csv` (first 16,000 values, exported from MATLAB R2026b, release 26.2.0.3433840).
- The generated kit table under "Generator details" shows "—" for reproduced values because the kit cannot replay MATLAB streams; the replay above does it from the exported stream. Its 0-based positions (9798-10618, 10619-11038, 11039-11500) are the same blocks as the 1-based 9,799-10,619, 10,620-11,039 and 11,040-11,501 used here.
- Octave's `randn` is a different transform, so under Octave `replay.m` reads the CSV instead of calling `randn`.
- The 0.6-unit tolerance covers floating-point error in `a + b*z` where the result is much smaller than `b*z` (cancellation).

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2026_69655_MOESM6_ESM.xlsx [Fig 36], column 'Figure 36n' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 9798–10618 | — of 821 |
| F1B2 | 41467_2026_69655_MOESM6_ESM.xlsx [Fig 36], column '-0.456138445018842' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 11039–11500 | — of 462 |
| F1B3 | 41467_2026_69655_MOESM6_ESM.xlsx [Fig 36], column '-1.38674454879391' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 10619–11038 | — of 420 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `fig36.csv` | sheet `Fig 36` transcribed (sheet rows 3-823; columns A, G, H, I, K, L), made by `make_csv.py` |
| `matlab_randn_seed0.csv` | first 16,000 values of `rng(0); randn(16000,1)` (MATLAB R2026b) |
| `replay.py` | regenerates the 1,703 cells with NumPy and compares them; writes `compare.csv`; exit code 1 on any mismatch |
| `replay.m` | the same recipe in MATLAB / GNU Octave |
| `checks.py` | the supporting observations above |
| `scan_columns.py`, `screen/scan_columns.txt` | search of every numeric column of the workbook for the same streams (needs `sources/`) |
| `make_csv.py` | transcription script (needs `sources/41467_2026_69655_MOESM6_ESM.xlsx`) |
| `compare.csv` | published, generated and diff for every cell |
| `requirements.txt` | `numpy`, `scipy`, `openpyxl` |
| `sources/` | local copies of the Source Data file, SI PDFs and Supplementary Code (not committed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements). "This research is supported by NIH Grant GM154669; early studies were supported by NIH Grant GM109993."
