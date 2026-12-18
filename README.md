# Group 11 | STAT 380

## North Atlantic Cyclone Frequency and Intensity, 1980–2025

This repository contains the data, analysis scripts, and reproducibility materials for our STAT 380 group project examining changes in North Atlantic tropical cyclone frequency and intensity from 1980 through 2025.

## Reproducing the Analysis

The analysis and final report can be reproduced by following the steps below.

### 1. Download the repository

Download the project using the [Download ZIP](https://github.com/aditikumar2157/STAT380-Atlantic-Cyclones/archive/refs/heads/main.zip) link and extract the ZIP file. Open a terminal in the extracted project folder.

Python 3.12 is required.

### 2. Create and activate a virtual environment

Create the environment:

```bash
python -m venv .venv
```

Use `python3` instead of `python` if needed.

Activate the environment :

- **macOS/Linux:**
  ```bash
  source .venv/bin/activate
  ```
- **Windows Command Prompt:**
  ```bash
  .venv\Scripts\activate.bat
  ```

### 3. Install dependencies and run the analysis

Run the following commands:

```bash
python -m pip install -r requirements.txt
python run.py
```

An internet connection is required only to install the dependencies. No API keys, R, LaTeX, or additional manual preparation are required.

### 4. View the generated report

After the script finishes, the final report is available at:

`output/Atlantic_Cyclones.pdf`

Running the workflow again regenerates the outputs and overwrites existing files. The analysis does not involve randomized steps.

### Reproducibility Checks

The workflow includes checks to verify the generated results. A successful run should produce a 10-page PDF report and display **"HC3 cross-checks passed"** at the end of `output/checks.txt`. These checks provide confirmation that the report was generated and the independent HC3 validation was completed successfully.

## Project Files and Outputs

### Source Files

- **`snapshot.py`** stores the data used in the analysis for the six selected fields from the [NOAA IBTrACS v04r01 North Atlantic dataset](https://www.ncei.noaa.gov/data/international-best-track-archive-for-climate-stewardship-ibtracs/v04r01/access/csv/ibtracs.NA.list.v04r01.csv), downloaded on December 15, 2026. Each run verifies the embedded data checksum and writes `raw.csv.gz` locally. The live NOAA archive may change over time.
- **`analysis.py`** cleans the storm-track data, fits the statistical models, independently checks HC3 confidence intervals using statsmodels, and generates the figures and numerical tables.
- **`report.py`** assembles the final report using the project narrative, rounded table values, and regenerated figures.
- **`run.py`** runs the complete workflow.
- **`requirements.txt`** lists the Python dependencies needed to reproduce the analysis.

### Data and Results

- **`storms.csv`** contains storm-level peak wind speeds in knots, Atlantic tropical peak wind speeds (blank when unavailable), and track lengths measured in observations for each season and storm ID.
- **`seasons.csv`** contains seasonal summaries, including strict and wind-restricted storm counts and medians, valid wind observation counts, inclusive counts at the 64- and 96-knot thresholds, the percentage of storms reaching 96 knots, and maximum wind speed.
- **`output/table1.csv` through `table5.csv`** contain the full-precision analytical results. Table 5 alternates between storm counts and median values.
- **`output/models.csv`** contains model results. Keys combine the outcome and first year of the analysis period. Slopes are reported per decade, `low` and `high` represent HC3 95% confidence interval bounds, and `rho` represents Spearman's rank correlation.
- **`output/checks.txt`** records sample sizes, exclusions, and cluster/HAC estimates, including intercepts, slopes, slope confidence interval bounds, and p-values. Leave-one-out CSV files report slope estimates after omitting each season individually.

### Figures

Figures 1–5 correspond to the following analyses:

1. Storm counts by season.
2. Median peak wind speed by season.
3. Peak wind speed by season.
4. Storm counts reaching the 96-knot threshold.
5. Model diagnostic results.

## Key Results

The analysis includes 743 storms across 46 seasons. The highest seasonal storm counts were 31 storms in both 2005 and 2020. The highest median peak wind speed was 82.5 knots in 1998.

## Software and Documentation

The analysis uses Python and the following libraries:

- [Python](https://python.org)
- [NumPy](https://numpy.org)
- [pandas](https://pandas.pydata.org)
- [SciPy](https://scipy.org)
- [statsmodels](https://statsmodels.org)
- [Matplotlib](https://matplotlib.org)
- [ReportLab](https://reportlab.com)
