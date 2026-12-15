# Group 11 | STAT 380, Section 002
North Atlantic cyclone frequency and intensity, 1980–2025

## Clean run
Select [Download ZIP](https://github.com/aditikumar2157/STAT380-Atlantic-Cyclones/archive/refs/heads/main.zip) and extract the whole ZIP. Open a terminal in the extracted folder. Use Python 3.12.
Create an environment with `python -m venv .venv` (use python3 if needed).
Activate with `source .venv/bin/activate` on macOS/Linux or `.venv\Scripts\activate.bat` in Windows Command Prompt.

    python -m pip install -r requirements.txt
    python run.py

Only installation needs internet. No keys, R, LaTeX or manual preparation are needed.
Open output/Atlantic_Cyclones.pdf. Reruns overwrite outputs. No random steps.
Before submitting, one member should repeat these steps and check for 10 pages and “HC3 cross-checks passed” at the end of output/checks.txt.

## Files
- `snapshot.py` contains all rows for the six fields used from [NOAA IBTrACS v04r01 North Atlantic](https://www.ncei.noaa.gov/data/international-best-track-archive-for-climate-stewardship-ibtracs/v04r01/access/csv/ibtracs.NA.list.v04r01.csv), downloaded December 15, 2026. Each run verifies the embedded data checksum and writes `raw.csv.gz` locally. The live archive changes over time.
- analysis.py cleans tracks, fits models, independently checks HC3 intervals with statsmodels and generates figures and numeric tables. report.py assembles fixed narrative and rounded table text with regenerated graphics. If changing inputs or methods, update the displayed values against the CSVs.
- output/table1.csv through table5.csv contain full precision results. Table 5 alternates count and median. Figures 1–5 correspond to count, median, peak, 96 and diagnostics PNGs.
- storms.csv contains peak winds in knots, Atlantic tropical peak (blank if unavailable) and track length in rows by season/SID. seasons.csv includes strict and wind (restricted count and median), valid wind count, 64 and 96 (inclusive counts), share (percent reaching 96) and maximum.
- models.csv keys concatenate outcome and first year. Slopes are per decade. low/high are HC3 95% bounds. rho is Spearman correlation. checks.txt records sample sizes, exclusions and cluster/HAC estimates (intercept and slope, slope bounds, p). Leave-one-out CSVs index slopes by omitted season.
- Expect 743 storms, 46 seasons, 31 storms each in 2005 and 2020 and 82.5 kt median in 1998.
- Software documentation: https://python.org, https://numpy.org, https://pandas.pydata.org, https://scipy.org, https://statsmodels.org, https://matplotlib.org, https://reportlab.com
